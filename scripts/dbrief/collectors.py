"""Coletores, um por fonte. Cada um devolve {indicador_id: [(data, valor), ...]}.

Nenhum coletor interpreta ou estima: só lê o que a fonte publica. Falhas sobem
como exceção e são isoladas pelo orquestrador (as demais fontes seguem).
"""
from __future__ import annotations

import base64
import csv
import io
import json
import re
import time
from datetime import date, datetime, timedelta, timezone
from typing import Callable

import requests

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
TIMEOUT = 60

Points = list[tuple[date, float]]


def _session() -> requests.Session:
    s = requests.Session()
    s.headers["User-Agent"] = UA
    return s


def _get(s: requests.Session, url: str, **kw) -> requests.Response:
    last = None
    for attempt in range(3):
        try:
            r = s.get(url, timeout=TIMEOUT, **kw)
            if r.status_code in (429, 500, 502, 503, 504):
                last = RuntimeError(f"HTTP {r.status_code} em {url.split('?')[0]}")
                time.sleep(5 * (attempt + 1))
                continue
            r.raise_for_status()
            return r
        except requests.RequestException as exc:
            last = exc
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"falha após 3 tentativas: {last}")


def br_number(text: str) -> float:
    """'3.066,58' -> 3066.58"""
    return float(text.strip().replace(".", "").replace(",", "."))


# --------------------------------------------------------------------- BCB
def bcb_ptax(start: date, end: date) -> dict[str, Points]:
    s = _session()
    url = ("https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"
           "CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)")
    params = {"@dataInicial": f"'{start:%m-%d-%Y}'", "@dataFinalCotacao": f"'{end:%m-%d-%Y}'",
              "$format": "json", "$select": "cotacaoVenda,dataHoraCotacao"}
    rows = _get(s, url, params=params).json()["value"]
    pts = [(date.fromisoformat(r["dataHoraCotacao"][:10]), float(r["cotacaoVenda"])) for r in rows]
    return {"ptax_venda": pts}


def bcb_sgs(series_code: int, start: date, end: date) -> Points:
    s = _session()
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{series_code}/dados"
    params = {"formato": "json", "dataInicial": f"{start:%d/%m/%Y}", "dataFinal": f"{end:%d/%m/%Y}"}
    rows = _get(s, url, params=params).json()
    return [(datetime.strptime(r["data"], "%d/%m/%Y").date(), float(r["valor"])) for r in rows]


def bcb_selic(start: date, end: date) -> dict[str, Points]:
    return {"selic_meta": bcb_sgs(432, start, end)}


def bcb_ipca(start: date, end: date) -> dict[str, Points]:
    """IPCA (IBGE) via SGS: 13522 = acumulado em 12 meses, 433 = variação mensal.
    A data de cada ponto é o 1º dia do mês de referência."""
    return {"ipca_12m": bcb_sgs(13522, start, end), "ipca_mensal": bcb_sgs(433, start, end)}


# --------------------------------------------------------------------- B3
def b3_ibovespa(start: date, end: date) -> dict[str, Points]:
    s = _session()
    pts: Points = []
    for year in range(start.year, end.year + 1):
        payload = json.dumps({"index": "IBOVESPA", "language": "pt-br", "year": str(year)},
                             separators=(",", ":"))
        b64 = base64.b64encode(payload.encode()).decode()
        url = f"https://sistemaswebb3-listados.b3.com.br/indexStatisticsProxy/IndexCall/GetPortfolioDay/{b64}"
        data = _get(s, url).json()
        for row in data["results"]:
            day = int(row["day"])
            for m in range(1, 13):
                v = row.get(f"rateValue{m}")
                if v:
                    pts.append((date(year, m, day), br_number(v)))
        time.sleep(1)
    return {"ibovespa": pts}


# --------------------------------------------------------------------- EUA
def fred_sp500(start: date, end: date, api_key: str) -> dict[str, Points]:
    if not api_key:
        raise RuntimeError("FRED_API_KEY ausente")
    s = _session()
    r = _get(s, "https://api.stlouisfed.org/fred/series/observations",
             params={"series_id": "SP500", "api_key": api_key, "file_type": "json",
                     "observation_start": start.isoformat(), "observation_end": end.isoformat()})
    pts = [(date.fromisoformat(o["date"]), float(o["value"]))
           for o in r.json()["observations"] if o["value"] not in (".", "")]
    return {"sp500": pts}


def nyfed_effr(start: date, end: date) -> dict[str, Points]:
    s = _session()
    url = "https://markets.newyorkfed.org/api/rates/unsecured/effr/search.json"
    rows = _get(s, url, params={"startDate": start.isoformat(), "endDate": end.isoformat()}).json()["refRates"]
    eff, sup, inf = [], [], []
    for r in rows:
        d = date.fromisoformat(r["effectiveDate"])
        eff.append((d, float(r["percentRate"])))
        if r.get("targetRateTo") is not None:
            sup.append((d, float(r["targetRateTo"])))
            inf.append((d, float(r["targetRateFrom"])))
    return {"fed_funds_efetiva": eff, "fed_funds_alvo_sup": sup, "fed_funds_alvo_inf": inf}


def treasury_10y(start: date, end: date) -> dict[str, Points]:
    s = _session()
    pts: Points = []
    for year in range(start.year, end.year + 1):
        url = (f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
               f"daily-treasury-rates.csv/{year}/all")
        r = _get(s, url, params={"type": "daily_treasury_yield_curve",
                                 "field_tdr_date_value": str(year), "page": "", "_format": "csv"})
        for row in csv.DictReader(io.StringIO(r.text)):
            v = row.get("10 Yr", "").strip()
            if v:
                pts.append((datetime.strptime(row["Date"], "%m/%d/%Y").date(), float(v)))
        time.sleep(1)
    return {"treasury_10a": pts}


def eia_brent(start: date, end: date) -> dict[str, Points]:
    import xlrd  # instalado no executor

    s = _session()
    r = _get(s, "https://www.eia.gov/dnav/pet/hist_xls/RBRTEd.xls")
    book = xlrd.open_workbook(file_contents=r.content)
    sheet = book.sheet_by_name("Data 1")
    pts: Points = []
    for i in range(sheet.nrows):
        a, b = sheet.cell_value(i, 0), sheet.cell_value(i, 1)
        if isinstance(a, float) and isinstance(b, float):
            d = xlrd.xldate_as_datetime(a, book.datemode).date()
            if start <= d <= end:
                pts.append((d, b))
    if not pts:
        raise RuntimeError("planilha EIA sem dados no período (layout mudou?)")
    return {"brent_spot": pts}


# --------------------------------------------------------------------- Ouro
def nasdaq_gld(start: date, end: date) -> dict[str, Points]:
    """Fechamento diário do ETF GLD (SPDR Gold Shares) pela API pública da Nasdaq.

    Referência do ouro escolhida em 21/10/2026: LBMA, goldprice.org e Yahoo bloqueiam
    o executor do GitHub (teste de fontes, rodada 6). Uma requisição só; sempre busca
    ~400 dias para que YTD e 12 meses existam mesmo sem carga histórica. O pregão do
    dia corrente (Nova York) é descartado, pois pode estar incompleto.
    """
    from zoneinfo import ZoneInfo

    s = _session()
    s.headers["Accept"] = "application/json"
    today_ny = datetime.now(ZoneInfo("America/New_York")).date()
    frm = min(start, end - timedelta(days=400))
    r = _get(s, "https://api.nasdaq.com/api/quote/GLD/historical",
             params={"assetclass": "etf", "fromdate": frm.isoformat(),
                     "todate": end.isoformat(), "limit": 9999})
    data = (r.json() or {}).get("data") or {}
    rows = ((data.get("tradesTable") or {}).get("rows")) or []
    pts: Points = []
    for row in rows:
        d = datetime.strptime(row["date"], "%m/%d/%Y").date()
        if d >= today_ny:
            continue
        pts.append((d, float(row["close"].replace("$", "").replace(",", ""))))
    if not pts:
        raise RuntimeError("Nasdaq GLD sem dados (resposta vazia ou layout mudou)")
    return {"ouro_gld": sorted(pts)}


# --------------------------------------------------------------------- Bitcoin
def coinbase_btc(start: date, end: date) -> dict[str, Points]:
    """Candle diário UTC; o valor é o fechamento (00:00 UTC do dia seguinte).
    O candle do dia corrente (incompleto) é descartado."""
    s = _session()
    today_utc = datetime.now(timezone.utc).date()
    pts: dict[date, float] = {}
    cur = start
    while cur <= end:
        stop = min(cur + timedelta(days=290), end)
        r = _get(s, "https://api.exchange.coinbase.com/products/BTC-USD/candles",
                 params={"granularity": 86400, "start": f"{cur}T00:00:00Z", "end": f"{stop}T23:59:59Z"})
        for t, _low, _high, _open, close, _vol in r.json():
            d = datetime.fromtimestamp(t, tz=timezone.utc).date()
            if d < today_utc:
                pts[d] = float(close)
        cur = stop + timedelta(days=1)
        time.sleep(1)
    return {"bitcoin": sorted(pts.items())}


# --------------------------------------------------------------------- Banco Mundial
WB_PAGE = "https://www.worldbank.org/en/research/commodity-markets"
WB_FALLBACK = ("https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/"
               "related/CMO-Historical-Data-Monthly.xlsx")


def parse_wb_fertilizers(content: bytes) -> Points:
    """Planilha 'Monthly Indices' do Pink Sheet: coluna 'Fertilizers' (2010 = 100).
    Linhas '2026M10' viram 01/10/2026."""
    import openpyxl  # import tardio: só esta fonte precisa

    wb = openpyxl.load_workbook(io.BytesIO(content), read_only=True, data_only=True)
    rows = list(wb["Monthly Indices"].iter_rows(values_only=True))
    col = None
    for r in rows[:12]:
        for i, v in enumerate(r):
            if isinstance(v, str) and v.strip().lower().startswith("fertilizers"):
                col = i
    if col is None:
        raise RuntimeError("coluna 'Fertilizers' não encontrada no Pink Sheet")
    out: Points = []
    for r in rows:
        if r and isinstance(r[0], str) and re.fullmatch(r"\d{4}M\d{2}", r[0]) and isinstance(r[col], (int, float)):
            out.append((date(int(r[0][:4]), int(r[0][5:]), 1), float(r[col])))
    if not out:
        raise RuntimeError("Pink Sheet sem valores de fertilizantes")
    return out


def worldbank_fertilizers(start: date) -> dict[str, Points]:
    s = _session()
    url = WB_FALLBACK
    try:
        m = re.search(r'https://thedocs\.worldbank\.org/[^"\']+CMO-Historical-Data-Monthly\.xlsx', _get(s, WB_PAGE).text)
        if m:
            url = m.group(0)
    except Exception:  # noqa: BLE001 — a página pode falhar; o link conhecido segue valendo
        pass
    pts = parse_wb_fertilizers(_get(s, url).content)
    return {"fertilizantes_bm": [p for p in pts if p[0] >= start]}


# --------------------------------------------------------------------- Notícias Agrícolas
NA = "https://www.noticiasagricolas.com.br/cotacoes"
NA_CEPEA = {
    "boi_gordo_sp": f"{NA}/boi-gordo/boi-gordo-indicador-esalq-bmf",
    "bezerro_ms": f"{NA}/boi-gordo/indicador-bezerro-esalq-bmf-bovespa-ms",
    "soja_paranagua": f"{NA}/soja/soja-indicador-cepea-esalq-porto-paranagua",
    "milho_cepea": f"{NA}/milho/indicador-cepea-esalq-milho",
}
NA_SCOT = f"{NA}/boi-gordo/boi-gordo-scot-consultoria"
SCOT_ROWS = {"GO Reg. Sul": "boi_comum_go_sul", "TO Sul": "boi_comum_to_sul"}

_TABLE = re.compile(r'<table class="cot-fisicas">(.*?)</table>', re.S)
_TD = re.compile(r"<td[^>]*>(.*?)</td>", re.S)
_TH = re.compile(r"<th[^>]*>(.*?)</th>", re.S)
_TAG = re.compile(r"<[^>]+>")


def _clean(x: str) -> str:
    return re.sub(r"\s+", " ", _TAG.sub("", x)).strip()


def parse_na_closes(html: str) -> Points:
    """Tabelas 'cot-fisicas' com cabeçalho Data | Valor: devolve (data, valor)."""
    out: Points = []
    for t in _TABLE.findall(html):
        heads = [_clean(h) for h in _TH.findall(t)]
        if not heads or heads[0] != "Data":
            continue
        cells = [_clean(c) for c in _TD.findall(t)]
        for i in range(0, len(cells) - 1, len(heads)):
            if re.fullmatch(r"\d{2}/\d{2}/\d{4}", cells[i]):
                out.append((datetime.strptime(cells[i], "%d/%m/%Y").date(), br_number(cells[i + 1])))
    return out


def parse_na_scot(html: str) -> tuple[date, dict[str, float]]:
    """Tabela da Scot (Município | à vista | 30 dias | vaca). Devolve data de
    fechamento e preço bruto à vista para as praças de interesse."""
    idx = html.find("Município")
    if idx < 0:
        raise RuntimeError("tabela da Scot não encontrada")
    fech = re.findall(r"Fechamento:\s*(\d{2}/\d{2}/\d{4})", html[:idx])
    if not fech:
        raise RuntimeError("data de fechamento da Scot não encontrada")
    ref = datetime.strptime(fech[-1], "%d/%m/%Y").date()
    start = html.rfind("<table", 0, idx)
    table = html[start: html.find("</table>", idx)]
    header = _clean(table[: table.find("</tr>")])
    if "à vista" not in header:
        raise RuntimeError(f"cabeçalho inesperado na tabela da Scot: {header[:120]}")
    vals: dict[str, float] = {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S):
        cells = [_clean(c) for c in _TD.findall(tr)]
        if len(cells) >= 2 and cells[0] in SCOT_ROWS:
            vals[SCOT_ROWS[cells[0]]] = br_number(cells[1])
    missing = set(SCOT_ROWS.values()) - set(vals)
    if missing:
        raise RuntimeError(f"praças ausentes na tabela da Scot: {sorted(missing)}")
    return ref, vals


def na_cepea_recent() -> dict[str, Points]:
    s = _session()
    out: dict[str, Points] = {}
    for ind, url in NA_CEPEA.items():
        out[ind] = parse_na_closes(_get(s, url).text)
        time.sleep(1.5)
    return out


def na_cepea_backfill(start: date, end: date, only: list[str] | None = None,
                      log: Callable[[str], None] = print) -> dict[str, Points]:
    """Uma consulta por dia útil por indicador (página por data)."""
    s = _session()
    out: dict[str, Points] = {k: [] for k in NA_CEPEA if not only or k in only}
    days = [start + timedelta(n) for n in range((end - start).days + 1)]
    days = [d for d in days if d.weekday() < 5]
    for ind in out:
        for n, d in enumerate(days):
            try:
                pts = parse_na_closes(_get(s, f"{NA_CEPEA[ind]}/{d.isoformat()}").text)
                out[ind].extend(p for p in pts if p[0] == d)
            except Exception as exc:  # noqa: BLE001
                log(f"[backfill] {ind} {d}: {exc}")
            if n % 50 == 0:
                log(f"[backfill] {ind}: {n}/{len(days)}")
            time.sleep(1.0)
    return out


# Datagro, reposição Nelore macho (R$/kg vivo, por estado), via Notícias Agrícolas.
NA_DATAGRO_MACHO = f"{NA}/boi-gordo/reposicao-nelore-macho"
DATAGRO_ROWS = {("Tocantins", "Bezerro"): "bezerro_to"}
_FECH = re.compile(r'class="fechamento">\s*Fechamento:\s*(\d{2}/\d{2}/\d{4})')


def parse_na_datagro(html: str) -> dict[str, Points]:
    """Cada bloco 'Fechamento: dd/mm/aaaa' seguido de uma tabela Estado | Desmama |
    Bezerro | Garrote | Boi Magro. Devolve os pontos das células de interesse."""
    out: dict[str, Points] = {v: [] for v in DATAGRO_ROWS.values()}
    marks = list(_FECH.finditer(html))
    for k, m in enumerate(marks):
        d = datetime.strptime(m.group(1), "%d/%m/%Y").date()
        chunk = html[m.end(): marks[k + 1].start() if k + 1 < len(marks) else len(html)]
        t = _TABLE.search(chunk)
        if not t:
            continue
        heads = [_clean(h) for h in _TH.findall(t.group(1))]
        if not heads or heads[0] != "Estado":
            raise RuntimeError(f"cabeçalho inesperado na tabela Datagro: {heads}")
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t.group(1), re.S):
            cells = [_clean(c) for c in _TD.findall(tr)]
            for (estado, col), ind in DATAGRO_ROWS.items():
                if cells and cells[0] == estado and col in heads:
                    out[ind].append((d, br_number(cells[heads.index(col)])))
    if not any(out.values()):
        raise RuntimeError("nenhum valor Datagro encontrado")
    return out


def na_datagro_recent() -> dict[str, Points]:
    return parse_na_datagro(_get(_session(), NA_DATAGRO_MACHO).text)


def na_datagro_backfill(start: date, end: date, log: Callable[[str], None] = print) -> dict[str, Points]:
    """Uma consulta por dia útil (página por data); fica só o ponto da própria data."""
    s = _session()
    out: dict[str, Points] = {v: [] for v in DATAGRO_ROWS.values()}
    days = [start + timedelta(n) for n in range((end - start).days + 1)]
    days = [d for d in days if d.weekday() < 5]
    for n, d in enumerate(days):
        try:
            for ind, pts in parse_na_datagro(_get(s, f"{NA_DATAGRO_MACHO}/{d.isoformat()}").text).items():
                out[ind].extend(p for p in pts if p[0] == d)
        except Exception as exc:  # noqa: BLE001
            log(f"[backfill datagro] {d}: {exc}")
        if n % 50 == 0:
            log(f"[backfill datagro] {n}/{len(days)}")
        time.sleep(1.0)
    return out


def na_scot_today() -> dict[str, Points]:
    s = _session()
    ref, vals = parse_na_scot(_get(s, NA_SCOT).text)
    return {k: [(ref, v)] for k, v in vals.items()}


# --------------------------------------------------------------------- Agro via notebook
# Desde 18/11/2026: o Notícias Agrícolas recusa (403) acessos vindos do GitHub Actions.
# O notebook do leitor (rede residencial) baixa as mesmas páginas e envia um .zip para
# data/agro_inbox/. Nomes dos arquivos: <tipo>__<AAAA-MM-DD|recente>.html, com tipo em
# AGRO_KINDS. O parse usa exatamente os mesmos parsers da coleta direta.
AGRO_KINDS = (*NA_CEPEA, "scot", "datagro", "brent_futuro")


# --------------------------------------------------------------------- Brent futuro (notebook)
# Desde 25/11/2026: o Brent spot da EIA sai uma vez por semana e chega ao Brief com 7–12 dias
# de atraso. O notebook baixa também o gráfico diário do Brent futuro (Yahoo Finance, BZ=F,
# 1º vencimento) junto com o agro; no Actions o Yahoo responde 429. Arquivo no pacote:
# brent_futuro__recente.json.
def parse_yahoo_chart(text: str) -> Points:
    """Fechamentos diários do endpoint v8/finance/chart do Yahoo.

    A data de cada barra é tirada no fuso da bolsa. Barras sem fechamento (null) são
    descartadas, e a barra do dia em curso também, se o pregão ainda não terminou
    (regularMarketTime antes do fim do período regular): só entra fechamento.
    """
    from zoneinfo import ZoneInfo

    data = json.loads(text)
    chart = data.get("chart") or {}
    if chart.get("error"):
        raise RuntimeError(f"Yahoo: {chart['error']}")
    res = (chart.get("result") or [None])[0]
    if not res or not res.get("timestamp"):
        raise RuntimeError("Yahoo: resposta sem série")
    meta = res.get("meta", {})
    tz = ZoneInfo(meta.get("exchangeTimezoneName") or "America/New_York")
    closes = res["indicators"]["quote"][0]["close"]

    def day_of(ts: int) -> date:
        dt = datetime.fromtimestamp(ts, tz)
        # barra marcada no início da sessão (noite anterior) pertence ao dia seguinte
        return (dt + timedelta(hours=12)).date() if dt.hour >= 12 else dt.date()

    pts: dict[date, float] = {}
    last_ts = None
    for ts, c in zip(res["timestamp"], closes):
        if c is None:
            continue
        pts[day_of(ts)] = round(float(c), 2)
        last_ts = ts
    rmt = meta.get("regularMarketTime")
    end = ((meta.get("currentTradingPeriod") or {}).get("regular") or {}).get("end")
    # Pregão em curso: a última barra começou antes da última negociação e o período ainda
    # não fechou, então o "fechamento" dela é o preço intradiário. Compara os timestamps
    # crus (04/12/2026: day_of(rmt) às 14h25 de NY caía no dia seguinte e o valor das 16h25
    # de Brasília entrou como fechamento).
    if pts and rmt and end and last_ts is not None and last_ts <= rmt < end:
        del pts[day_of(last_ts)]
    return sorted(pts.items())


def agro_from_inbox(zip_path: str, log: Callable[[str], None] = print) -> dict[str, Points]:
    import zipfile

    out: dict[str, set] = {k: set() for k in (*NA_CEPEA, *SCOT_ROWS.values(), *DATAGRO_ROWS.values(),
                                              "brent_futuro")}
    lidos, erros = 0, []
    with zipfile.ZipFile(zip_path) as z:
        for name in sorted(z.namelist()):
            base = name.rsplit("/", 1)[-1]
            m = re.fullmatch(r"(\w+?)__(recente|\d{4}-\d{2}-\d{2})\.(?:html|json)", base)
            if not m or m.group(1) not in AGRO_KINDS:
                continue
            kind, tag = m.groups()
            day = None if tag == "recente" else date.fromisoformat(tag)
            html = z.read(name).decode("utf-8", errors="replace")
            try:
                if kind == "brent_futuro":
                    out[kind].update(parse_yahoo_chart(html))
                elif kind in NA_CEPEA:
                    pts = parse_na_closes(html)
                    out[kind].update(p for p in pts if day is None or p[0] == day)
                elif kind == "scot":
                    ref, vals = parse_na_scot(html)
                    if day is None or ref == day:
                        for ind, v in vals.items():
                            out[ind].add((ref, v))
                else:
                    for ind, pts in parse_na_datagro(html).items():
                        out[ind].update(p for p in pts if day is None or p[0] == day)
                lidos += 1
            except Exception as exc:  # noqa: BLE001 — página sem tabela (feriado, dia sem cotação)
                erros.append(f"{base}: {exc}")
    for e in erros[:20]:
        log(f"[agro inbox] {e}")
    if not lidos:
        raise RuntimeError(f"nenhuma página do agro legível no pacote ({len(erros)} com erro)")
    log(f"[agro inbox] {lidos} páginas lidas, {len(erros)} sem dado")
    return {k: sorted(v) for k, v in out.items() if v}
