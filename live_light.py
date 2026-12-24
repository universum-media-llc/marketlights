"""Daily Main Light reading for Bitcoin, Ethereum, Solana and gold (PAX Gold).

Usage: put backtest2.py next to this file, then run:  python3 live_light.py
Downloads fresh data into ./data/ and prints one markdown table row per asset.
Rules are the adopted ones (Falling needs a strong US dollar). Change nothing here without
re-running the backtest.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)
CM = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets={a}&metrics={m}&frequency=1d&start_time={s}&page_size=10000&format=csv"
GET = {
    "cm_btc.csv": CM.format(a="btc", m="PriceUSD,CapMVRVCur", s="2014-01-01"),
    "cm_eth.csv": CM.format(a="eth", m="PriceUSD,CapMVRVCur", s="2016-01-01"),
    "cm_sol.csv": CM.format(a="sol", m="PriceUSD", s="2019-01-01"),
    "cm_paxg.csv": CM.format(a="paxg", m="PriceUSD", s="2019-01-01"),
    "fng.csv": "https://api.alternative.me/fng/?limit=0&format=csv",
    "dollar.csv": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTWEXBGS",
}
# Each core file is checked after download. A bad or empty download is retried 4 times;
# if it still fails, the last good copy (kept in cache/, committed by the workflow) is used,
# so one bad day at a data source never stops the whole update.
import time, shutil
CACHE = os.path.join(HERE, "cache")
os.makedirs(CACHE, exist_ok=True)

# FRED downloads. With the FRED_API_KEY secret set, use the official FRED API (more reliable from
# GitHub's servers); otherwise, or if the API fails, use the public CSV link as before.
# Both return the same CSV layout: "observation_date,<SERIES>" then one "date,value" row per day.
def fred_csv(sid, start=None, timeout=25):
    import urllib.request, urllib.parse, json as _j
    key = os.environ.get("FRED_API_KEY", "").strip()
    if key:
        try:
            q = {"series_id": sid, "api_key": key, "file_type": "json"}
            if start:
                q["observation_start"] = start
            url = "https://api.stlouisfed.org/fred/series/observations?" + urllib.parse.urlencode(q)
            obs = _j.loads(urllib.request.urlopen(url, timeout=timeout).read().decode())["observations"]
            if len(obs) > 1:
                return "observation_date," + sid + "\n" + "".join(f"{o['date']},{o['value']}\n" for o in obs)
        except Exception as e:
            print("fred api", sid, "failed:", str(e).replace(key, "***")[:120])
    try:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}" + (f"&cosd={start}" if start else "")
        return urllib.request.urlopen(url, timeout=timeout).read().decode()
    except Exception as e:
        print("fred csv", sid, "failed:", str(e)[:120])
        return None


def _good(path):
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            head = fh.read(300)
            lines = sum(1 for _ in fh)
        return "," in head and not head.lstrip().startswith("<") and lines > 50
    except OSError:
        return False

for f, url in GET.items():
    dst = os.path.join(DATA, f)
    for attempt in range(5):
        if f == "dollar.csv":  # FRED: API with key when available
            _t = fred_csv("DTWEXBGS", timeout=90)
            if _t:
                open(dst, "w").write(_t)
        else:
            subprocess.run(["curl", "-s", "-L", "-m", "90", "-o", dst, url])
        if _good(dst):
            break
        print("retry", f, attempt + 1)
        time.sleep(20)
    if _good(dst):
        shutil.copy(dst, os.path.join(CACHE, f))
    elif _good(os.path.join(CACHE, f)):
        print("WARNING", f, "download failed, using the last good copy")
        shutil.copy(os.path.join(CACHE, f), dst)
    else:
        sys.exit(f"{f}: download failed and there is no saved copy")

# Stock indexes and the 10-year US yield for the Compare page (US Federal Reserve FRED). Never fatal.
_fred_t0 = time.time()  # all FRED downloads together get at most 6 minutes
for sid in ("SP500", "NASDAQCOM", "DJIA", "DGS10", "VIXCLS", "DCOILWTICO", "DCOILBRENTEU", "DHHNGSP", "CPIAUCSL", "DFF", "WALCL", "WTREGEN", "RRPONTSYD", "M2SL", "GFDEGDQ188S", "GFDEBTN", "GDP", "A091RC1Q027SBEA", "FGRECPT", "T10Y2Y", "SAHMREALTIME", "STLFSI4", "POPTHM", "DFII10", "T10YIE", "DEXUSEU", "DEXJPUS", "DEXMXUS"):
    _dst = os.path.join(DATA, f"fred_{sid}.csv")
    _ok = False
    for _try in range(0 if time.time() - _fred_t0 > 360 else 2):  # FRED sometimes hangs on GitHub servers
        _t = fred_csv(sid)
        if _t:
            open(_dst, "w").write(_t)
        try:
            with open(_dst, encoding="utf-8", errors="ignore") as _fh:
                _txt = _fh.read()
            _ok = "," in _txt[:200] and not _txt.lstrip().startswith("<") and _txt.count("\n") > 5
        except OSError:
            _ok = False
        if _ok:
            break
        time.sleep(2)
    if _ok:
        shutil.copy(_dst, os.path.join(CACHE, f"fred_{sid}.csv"))
        print("fred", sid, "ok")
    elif os.path.exists(os.path.join(CACHE, f"fred_{sid}.csv")):
        shutil.copy(os.path.join(CACHE, f"fred_{sid}.csv"), _dst)
        print("fred", sid, "FAILED, using the last good copy")
    else:
        print("fred", sid, "FAILED")

# Silver, platinum and palladium spot prices (gold-api.com, free, no key). Never fatal.
import json
metals = {}
for sym in ("XAG", "XPT", "XPD"):
    try:
        r = subprocess.run(["curl", "-s", "-m", "30", f"https://api.gold-api.com/price/{sym}"], capture_output=True, text=True)
        v = float(json.loads(r.stdout)["price"])
        if v > 0:
            metals[sym] = v
    except Exception as e:
        print("metal", sym, "FAILED", e)
json.dump(metals, open(os.path.join(DATA, "metals_now.json"), "w"))
print("metals", metals)

# Daily history for silver, platinum and palladium: COMEX/NYMEX futures closes from Yahoo Finance
# (SI=F, PL=F, PA=F), close to the spot price. Written to history_xag/xpt/xpd.csv, which build.py reads.
# Never fatal: if Yahoo refuses, the metals simply stay price-only (no light), as before.
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
for sym, yt in (("XAG", "SI=F"), ("XPT", "PL=F"), ("XPD", "PA=F")):
    rows = []
    for host in ("query1", "query2"):
        try:
            r = subprocess.run(["curl", "-s", "-m", "60", "-A", UA,
                                f"https://{host}.finance.yahoo.com/v8/finance/chart/{yt}?range=10y&interval=1d"],
                               capture_output=True, text=True)
            res = json.loads(r.stdout)["chart"]["result"][0]
            from datetime import datetime, timezone
            for t, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"]):
                if c is not None and c > 0:
                    rows.append((datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d"), round(c, 3)))
            if len(rows) > 400:
                break
        except Exception as e:
            print("history", sym, host, "FAILED", e)
            rows = []
    if len(rows) > 400:
        with open(os.path.join(HERE, f"history_{sym.lower()}.csv"), "w") as fh:
            fh.write("Date,Close\n" + "".join(f"{d},{c}\n" for d, c in dict(rows).items()))
        print("history", sym, len(rows), "rows, last", rows[-1])
    else:
        print("history", sym, "not available today")


# Big speculators' net position in COMEX gold futures (US CFTC "Commitments of Traders", disaggregated,
# managed money). US government data: public domain. Weekly. Never fatal.
try:
    from urllib.parse import urlencode
    q = urlencode({"$limit": "2000", "$order": "report_date_as_yyyy_mm_dd ASC", "cftc_contract_market_code": "088691",
                   "$where": "report_date_as_yyyy_mm_dd >= '2021-01-01'",
                   "$select": "report_date_as_yyyy_mm_dd,m_money_positions_long_all,m_money_positions_short_all"})
    r = subprocess.run(["curl", "-s", "-m", "60", "https://publicreporting.cftc.gov/resource/72hh-3qpy.json?" + q], capture_output=True, text=True)
    cot = [[x["report_date_as_yyyy_mm_dd"][:10], int(x["m_money_positions_long_all"]) - int(x["m_money_positions_short_all"])] for x in json.loads(r.stdout)]
    if len(cot) > 50:
        json.dump(cot, open(os.path.join(DATA, "cot_gold.json"), "w"))
    print("cot gold", len(cot), "weeks, last", cot[-1] if cot else None)
except Exception as e:
    print("cot gold FAILED", e)

os.environ["BT_DATA"] = DATA + "/"
sys.path.insert(0, HERE)
import backtest2 as B

assets = [("Bitcoin", "cm_btc.csv", True, "2018-01-01"), ("Ethereum", "cm_eth.csv", True, "2018-01-01"),
          ("Solana", "cm_sol.csv", True, "2021-01-01"), ("Gold (PAX Gold)", "cm_paxg.csv", False, "2020-09-01")]
fng_today = B.FNG[max(B.FNG)] if B.FNG else None
dollar_today = B.DOLLAR_STRONG[max(B.DOLLAR_STRONG)]
for name, f, use_fng, st in assets:
    r = B.run(*B.load_cm(f), use_fng, st, "dollar")
    L = r["latest"]
    rp = f"{L['realized_price']:,.0f}" if L["realized_price"] else "-"
    print(f"| {L['date']} | {name} | {L['phase']} | {L['price']:,.2f} | {L['rsi']:.0f} | {fng_today if use_fng else '-'} | {'strong' if dollar_today else 'weak'} | {rp} |")

# US national debt to the penny (US Treasury, fiscaldata.treasury.gov, public domain, daily). Never fatal.
try:
    r = subprocess.run(["curl", "-s", "-m", "60", "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny?sort=-record_date&page%5Bsize%5D=400&fields=record_date,tot_pub_debt_out_amt"], capture_output=True, text=True)
    rows = [[x["record_date"], float(x["tot_pub_debt_out_amt"])] for x in __import__("json").loads(r.stdout)["data"]]
    if len(rows) > 50:
        with open(os.path.join(DATA, "debt_penny.json"), "w") as fh:
            __import__("json").dump(rows, fh)
    print("debt to the penny", len(rows))
except Exception as e:
    print("debt to the penny FAILED", e)
