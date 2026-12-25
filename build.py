import re
"""Build MarketLights: compute today's readings and write dist/index.html.

Run after fresh data is in ../data (live_light.py downloads it):  python3 build.py
Uses the adopted Main Light rules from backtest2.py.
"""
import json, os, sys, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import backtest2 as B
import i18n as I18N

ASSETS = [  # name, tick, data file, uses crypto fear & greed, backtest start, show Main Light, section, unit
    ("Bitcoin", "BTC", "cm_btc.csv", True, "2018-01-01", True, "crypto", "usd"),
    ("Ethereum", "ETH", "cm_eth.csv", True, "2018-01-01", True, "crypto", "usd"),
    ("Solana", "SOL", "cm_sol.csv", True, "2021-01-01", True, "crypto", "usd"),
    ("S&P 500", "SPX", "fred:SP500", False, "2018-01-01", True, "stocks", "pts"),
    ("Nasdaq", "NDQ", "fred:NASDAQCOM", False, "2018-01-01", True, "stocks", "pts"),
    ("Dow Jones", "DJI", "fred:DJIA", False, "2018-01-01", True, "stocks", "pts"),
    ("Gold", "PAXG", "cm_paxg.csv", False, "2020-09-01", True, "metals", "usd"),
    ("Silver", "XAG", "metal:XAG", False, "2018-01-01", True, "metals", "usd"),
    ("Platinum", "XPT", "metal:XPT", False, "2018-01-01", True, "metals", "usd"),
    ("Palladium", "XPD", "metal:XPD", False, "2018-01-01", True, "metals", "usd"),
    ("Brent Oil", "BRENT", "fred:DCOILBRENTEU", False, "2018-01-01", True, "energy", "usd"),
    ("WTI Oil", "WTI", "fred:DCOILWTICO", False, "2018-01-01", True, "energy", "usd"),
    ("Natural Gas", "NGAS", "fred:DHHNGSP", False, "2018-01-01", True, "energy", "usd"),
]
UNIT_NOTE = {"XAG": "per troy ounce", "XPT": "per troy ounce", "XPD": "per troy ounce", "SPX": "index points", "NDQ": "index points", "DJI": "index points", "PAXG": "per troy ounce",
             "BRENT": "per barrel", "WTI": "per barrel", "NGAS": "per million BTU (Henry Hub)"}


def load_fred(sid, since="2010-01-01"):
    """A FRED daily series as {date: value}; blanks, '.' and non-positive values (WTI went negative in April 2020) are skipped."""
    import csv as _c
    out = {}
    for r in _c.DictReader(open(B.D + f"fred_{sid}.csv")):
        d = r.get("observation_date") or r.get("DATE")
        v = B._num(r.get(sid))
        if d and v is not None and d >= since:
            out[d] = v
    return out


def load_metal(sym, since="2010-01-01"):
    """Daily metal prices: a one-time history file (history_xag.csv…) plus the prices we add ourselves every day."""
    import csv as _c
    out = {}
    sp = os.path.join(HERE, "history_" + sym.lower() + ".csv")  # one-time history file in the repo root
    if os.path.exists(sp):
        for r in _c.DictReader(open(sp)):
            d = r.get("Date") or r.get("date"); v = B._num(r.get("Close") or r.get("close"))
            if d and v is not None and d >= since:
                out[d] = v
    try:
        out.update({d: v for d, v in json.load(open(os.path.join(HERE, "dist", "metals_hist.json"))).get(sym, {}).items() if v})
    except Exception:
        pass
    return out


def update_metals_hist():
    """Add today's silver/platinum/palladium spot (from gold-api.com via live_light.py) to our own daily history."""
    try:
        now = json.load(open(B.D + "metals_now.json"))
    except Exception:
        now = {}
    hp = os.path.join(HERE, "dist", "metals_hist.json")
    try:
        mh = json.load(open(hp))
    except Exception:
        mh = {}
    nowdt = dt.datetime.now(dt.timezone.utc); today = nowdt.strftime("%Y-%m-%d")
    for sym in ("XAG", "XPT", "XPD"):
        if now.get(sym) and nowdt.weekday() < 5:  # metals trade on weekdays; skip weekend repeats
            mh.setdefault(sym, {})[today] = round(float(now[sym]), 4)
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    json.dump(mh, open(hp, "w"))
    return mh


def last_obs(sid):
    """(date, value) of the newest observation of a FRED series, or (None, None)."""
    try:
        s = load_fred(sid, "1990-01-01"); d = max(s); return d, s[d]
    except Exception:
        return None, None

SENT = {
    "Falling": "Downtrend with a strong US dollar behind it. Risk is high.",
    "Bottoming": "Still in a downtrend, but selling looks exhausted. A bottom may be forming; not confirmed yet.",
    "Consolidating": "Moving sideways. No clear direction for now.",
    "Rising": "Uptrend: price is above its key averages.",
    "Overheated": "Rising too fast. The risk of a pullback is high.",
}

def rsi_series(c):
    out = [None] * len(c); g = l = 0.0
    for i in range(1, len(c)):
        ch = c[i] - c[i - 1]; gg, ll = max(ch, 0), max(-ch, 0)
        if i <= 14:
            g += gg; l += ll
            if i == 14:
                g /= 14; l /= 14; out[i] = 100 - 100 / (1 + g / l) if l else 100
        else:
            g = (g * 13 + gg) / 14; l = (l * 13 + ll) / 14
            out[i] = 100 - 100 / (1 + g / l) if l else 100
    return out

def swings(vals, k):
    lows, highs = [], []
    for i in range(k, len(vals) - k):
        w = vals[i - k:i + k + 1]
        if vals[i] == min(w): lows.append(vals[i])
        if vals[i] == max(w): highs.append(vals[i])
    return lows, highs

def merge(levels_sorted, gap=0.015):
    out = []
    for v in levels_sorted:
        if not out or abs(v / out[-1] - 1) > gap:
            out.append(v)
    return out

def levels(vals, price, k):
    lows, highs = swings(vals, k)
    sup = merge(sorted({v for v in lows if v < price * 0.995}, reverse=True))[:2]
    res = merge(sorted({v for v in highs if v > price * 1.005}))[:2]
    if not sup and min(vals) < price * 0.995:
        sup = [min(vals)]
    return sup, res

def rsi_word(r):
    return "oversold" if r <= 30 else "overbought" if r >= 70 else "neutral"

def fng_word(f):
    return ("Extreme fear" if f <= 24 else "Fear" if f <= 44 else "Neutral" if f <= 55 else "Greed" if f <= 75 else "Extreme greed")


# Exchange rates (units of each currency per 1 US dollar), Federal Reserve FRED daily series.
FX_SERIES = {"EUR": ("DEXUSEU", True), "GBP": ("DEXUSUK", True), "AUD": ("DEXUSAL", True),
             "THB": ("DEXTHUS", False), "JPY": ("DEXJPUS", False), "KRW": ("DEXKOUS", False),
             "CNY": ("DEXCHUS", False), "INR": ("DEXINUS", False), "BRL": ("DEXBZUS", False),
             "MXN": ("DEXMXUS", False), "CAD": ("DEXCAUS", False), "CHF": ("DEXSZUS", False),
             "SGD": ("DEXSIUS", False)}
def fx_rates():
    import urllib.request, csv as _c, io
    cache = os.path.join(HERE, "fx.json")
    rates, last = {}, ""
    for cur, (sid, inverted) in FX_SERIES.items():
        try:
            key = os.environ.get("FRED_API_KEY", "").strip()
            start = (dt.date.today() - dt.timedelta(days=40)).isoformat()
            txt = None
            if key:  # official FRED API when the key is set; same CSV layout as the public link
                try:
                    url = ("https://api.stlouisfed.org/fred/series/observations?series_id=" + sid +
                           "&api_key=" + key + "&file_type=json&observation_start=" + start)
                    obs = json.loads(urllib.request.urlopen(url, timeout=30).read().decode())["observations"]
                    txt = "observation_date," + sid + "\n" + "".join(f"{o['date']},{o['value']}\n" for o in obs)
                except Exception as e:
                    print("fx api fail", cur, str(e).replace(key, "***")[:120])
            if not txt:
                txt = urllib.request.urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd=" + start,
                                             timeout=30).read().decode()
            rows = [r for r in _c.reader(io.StringIO(txt))][1:]
            rows = [r for r in rows if len(r) == 2 and r[1] not in ("", ".")]
            v = float(rows[-1][1]); rates[cur] = 1 / v if inverted else v; last = max(last, rows[-1][0])
        except Exception as e:
            print("fx fail", cur, e)
    if len(rates) == len(FX_SERIES):
        json.dump({"rates": rates, "date": last}, open(cache, "w"))
        return rates, last
    if os.path.exists(cache):
        c = json.load(open(cache)); c["rates"].update(rates); return c["rates"], c["date"]
    return rates, last

def cot_data(gold, weeks=110):
    """Weekly big-speculator net bets on gold (CFTC, contracts of 100 oz -> tonnes) + the gold price that week."""
    try:
        rows = json.load(open(B.D + "cot_gold.json"))
    except Exception:
        return None
    gd = sorted(gold)
    import bisect
    out = {"d": [], "t": [], "p": []}
    for d, net in rows[-weeks:]:
        i = bisect.bisect_right(gd, d) - 1
        if i < 0:
            continue
        out["d"].append(d); out["t"].append(round(net * 100 / 32150.7)); out["p"].append(round(gold[gd[i]], 1))
    return out if len(out["d"]) > 20 else None


def liquidity_data(btc, since="2020-06-01"):
    """US net liquidity, weekly: Fed balance sheet (WALCL) - Treasury cash account (WTREGEN) - reverse repo (RRPONTSYD),
    in trillions of dollars, with the Bitcoin price that week and US money supply M2 growth."""
    try:
        fed = load_fred("WALCL", since); tga = load_fred("WTREGEN", "2019-01-01"); rrp = load_fred("RRPONTSYD", "2019-01-01")
    except Exception:
        return None
    import bisect
    def last(series, d):
        ks = sorted(series); i = bisect.bisect_right(ks, d) - 1
        return series[ks[i]] if i >= 0 else None
    bd = sorted(btc)
    out = {"d": [], "t": [], "b": []}
    for d in sorted(fed):
        g, r = last(tga, d), last(rrp, d)
        i = bisect.bisect_right(bd, d) - 1
        if g is None or r is None or i < 0:
            continue
        out["d"].append(d); out["t"].append(round((fed[d] - g) / 1e6 - r / 1e3, 3)); out["b"].append(round(btc[bd[i]]))
    if len(out["d"]) < 30:
        return None
    try:
        m2 = load_fred("M2SL", "2018-01-01"); ks = sorted(m2)
        out["m2"] = round((m2[ks[-1]] / m2[ks[-13]] - 1) * 100, 1); out["m2d"] = ks[-1]
        out["m"] = [round(last(m2, d) / 1e3, 2) if last(m2, d) else None for d in out["d"]]  # trillions, monthly value in force that week
    except Exception:
        pass
    return out


def debt_data():
    """US debt and bonds (FRED, quarterly): debt-to-GDP, total debt, 10-year yield vs nominal GDP growth,
    and federal interest payments as a share of federal receipts."""
    try:
        dg = load_fred("GFDEGDQ188S", "1966-01-01"); debt = load_fred("GFDEBTN", "1966-01-01")
        gdp = load_fred("GDP", "1965-01-01"); y10 = load_fred("DGS10", "1966-01-01")
        intr = load_fred("A091RC1Q027SBEA", "1966-01-01"); rec = load_fred("FGRECPT", "1966-01-01")
    except Exception:
        return None
    gk = sorted(gdp)
    growth = {gk[i]: (gdp[gk[i]] / gdp[gk[i - 4]] - 1) * 100 for i in range(4, len(gk))}
    def qavg(series, q):  # average of daily values inside the quarter starting at q
        y, m = int(q[:4]), int(q[5:7]); m2 = m + 3; y2 = y + (m2 > 12); m2 = m2 - 12 if m2 > 12 else m2
        end = f"{y2}-{m2:02d}-01"; v = [series[d] for d in series if q <= d < end]
        return sum(v) / len(v) if v else None
    out = {"q": [], "dg": [], "y": [], "g": [], "i": []}
    for q in sorted(dg):
        if q < "1970-01-01":
            continue
        yv = qavg(y10, q); gv = growth.get(q); iv = (intr[q] / rec[q] * 100) if q in intr and q in rec and rec[q] else None
        out["q"].append(q); out["dg"].append(round(dg[q], 1)); out["y"].append(round(yv, 2) if yv is not None else None)
        out["g"].append(round(gv, 2) if gv is not None else None); out["i"].append(round(iv, 1) if iv is not None else None)
    if len(out["q"]) < 40:
        return None
    lastg = max(growth); ks = sorted(y10); yd = ks[-1]
    # nominal growth: average of the last 4 quarters' year-on-year growth, so one odd quarter does not swing the light
    gl = [growth[k] for k in sorted(growth)[-4:]]
    g_now = sum(gl) / len(gl)
    y_now = y10[yd]
    lastd = max(debt); lasti = max(k for k in intr if k in rec)
    gap = y_now - g_now
    # live debt clock: latest Treasury "debt to the penny" figure and its growth per second over about a year
    clock = None
    try:
        import json as _j
        rows = sorted(_j.load(open(B.D + "debt_penny.json")))
        dl, vl = rows[-1]
        import datetime as _dt
        target = (_dt.date.fromisoformat(dl) - _dt.timedelta(days=365)).isoformat()
        old = [r for r in rows if r[0] <= target]
        if old:
            d0, v0 = old[-1]
        else:
            ks = sorted(debt); d0, v0 = ks[-5], debt[ks[-5]] * 1e6; dl2, vl2 = ks[-1], debt[ks[-1]] * 1e6
        secs = (_dt.date.fromisoformat(dl) - _dt.date.fromisoformat(d0)).days * 86400 if old else (_dt.date.fromisoformat(dl2) - _dt.date.fromisoformat(d0)).days * 86400
        rate = ((vl - v0) if old else (vl2 - v0)) / secs
        clock = {"date": dl, "debt": round(vl), "per_sec": round(rate, 2), "src": "treasury"}
    except Exception as e:
        print("no debt clock from Treasury", e)
        ks = sorted(debt)
        if len(ks) > 5:
            import datetime as _dt
            secs = (_dt.date.fromisoformat(ks[-1]) - _dt.date.fromisoformat(ks[-5])).days * 86400
            clock = {"date": ks[-1], "debt": round(debt[ks[-1]] * 1e6), "per_sec": round((debt[ks[-1]] - debt[ks[-5]]) * 1e6 / secs, 2), "src": "fred"}
    try:
        pop = load_fred("POPTHM", "2020-01-01"); clock and clock.update(pop=pop[max(pop)] * 1000)
    except Exception:
        pass
    if clock:
        clock["int_per_sec"] = round(intr[max(intr)] * 1e9 / (365.25 * 86400), 2)
    out["now"] = {"dg": round(dg[max(dg)], 1), "dgq": max(dg), "debt": round(debt[lastd] / 1e6, 2), "debtq": lastd,
                  "y10": round(y_now, 2), "y10d": yd, "g": round(g_now, 2), "gq": lastg, "gap": round(gap, 2),
                  "int": round(intr[lasti] / rec[lasti] * 100, 1), "intq": lasti,
                  "light": "g" if gap < -0.5 else ("a" if gap <= 0.5 else "r")}
    out["clock"] = clock
    return out


def load_fred_any(sid, since="1960-01-01"):
    """A FRED series as {date: value}, keeping zero and negative values (yield spreads, stress indexes)."""
    import csv as _c
    out = {}
    for r in _c.DictReader(open(B.D + f"fred_{sid}.csv")):
        d = r.get("observation_date") or r.get("DATE"); v = (r.get(sid) or "").strip()
        try:
            x = float(v)
        except ValueError:
            continue
        if d and d >= since:
            out[d] = x
    return out


def recession_data():
    """Recession watch (FRED): 10y-2y yield curve, Sahm-rule unemployment signal, St. Louis Fed financial stress index.
    Monthly series from 1980 (month-end values) plus the latest readings and a light."""
    try:
        yc = load_fred_any("T10Y2Y", "1980-01-01"); sahm = load_fred_any("SAHMREALTIME", "1980-01-01"); st = load_fred_any("STLFSI4", "1993-01-01")
    except Exception:
        return None
    def month_end(series):
        m = {}
        for d in sorted(series):
            m[d[:7]] = series[d]
        return m
    ym, sm, tm = month_end(yc), month_end(sahm), month_end(st)
    months = sorted(set(ym) | set(sm))
    out = {"d": [k + "-01" for k in months], "yc": [ym.get(k) for k in months], "sahm": [sm.get(k) for k in months], "st": [round(tm[k], 2) if k in tm else None for k in months]}
    if len(months) < 60:
        return None
    ycd, sd, td = max(yc), max(sahm), max(st)
    y, s_, f = yc[ycd], sahm[sd], st[td]
    sy = 2 if y < 0 else (1 if y < 0.5 else 0)
    ss = 2 if s_ >= 0.5 else (1 if s_ >= 0.3 else 0)
    sf = 2 if f > 1 else (1 if f > 0 else 0)
    score = sy + ss + sf
    light = "r" if (2 in (sy, ss, sf) or score >= 3) else ("a" if score >= 1 else "g")
    out["now"] = {"yc": round(y, 2), "ycd": ycd, "ycs": sy, "sahm": round(s_, 2), "sahmd": sd, "sahms": ss,
                  "st": round(f, 2), "std": td, "sts": sf, "light": light}
    return out


def realrate_data(gold):
    """What moves gold: the 10-year real interest rate (TIPS yield, DFII10) and expected inflation (T10YIE),
    weekly for two years, with the gold price that week."""
    try:
        rr = load_fred_any("DFII10", "2023-06-01"); be = load_fred_any("T10YIE", "2023-06-01")
    except Exception:
        return None
    import bisect, datetime as _dt
    rk, bk, gk = sorted(rr), sorted(be), sorted(gold)
    end = _dt.date.fromisoformat(rk[-1]); out = {"d": [], "r": [], "p": [], "b": []}
    for w in range(104, -1, -1):
        d = (end - _dt.timedelta(days=7 * w)).isoformat()
        i, j, k = bisect.bisect_right(rk, d) - 1, bisect.bisect_right(bk, d) - 1, bisect.bisect_right(gk, d) - 1
        if i < 0 or k < 0:
            continue
        out["d"].append(d); out["r"].append(round(rr[rk[i]], 2)); out["p"].append(round(gold[gk[k]]))
        out["b"].append(round(be[bk[j]], 2) if j >= 0 else None)
    if len(out["d"]) < 30:
        return None
    ago = rk[bisect.bisect_right(rk, (end - _dt.timedelta(days=91)).isoformat()) - 1]
    out["now"] = {"r": rr[rk[-1]], "rd": rk[-1], "r3": rr[ago], "b": be[bk[-1]], "bd": bk[-1]}
    return out


def fx_data():
    """Euro, yen and peso against the US dollar (FRED, daily noon rates), one year, plus 30-day change."""
    out = {}
    for code, sid, inv in (("EUR", "DEXUSEU", False), ("JPY", "DEXJPUS", True), ("MXN", "DEXMXUS", True)):
        try:
            x = load_fred(sid, "2024-06-01")
        except Exception:
            continue
        ks = sorted(x)[-260:]
        if len(ks) < 40:
            continue
        v = [x[k] for k in ks]
        # value of one unit of the currency in US dollars goes up when the currency strengthens
        strength = [(1 / y if inv else y) for y in v]
        out[code] = {"d": ks[::5] + ([ks[-1]] if (len(ks) - 1) % 5 else []), "v": [round(y, 4) for y in (v[::5] + ([v[-1]] if (len(ks) - 1) % 5 else []))],
                     "now": v[-1], "date": ks[-1], "inv": inv, "chg30": strength[-1] / strength[-22] - 1}
    return out or None


def rainbow_data(price):
    """Power-law fit of Bitcoin's whole daily history: log10(price) = a*log10(days since 3 Jan 2009) + b."""
    import math
    G = dt.date(2009, 1, 3)
    ds = sorted(d for d in price if price[d] and price[d] > 0)
    xs = [math.log10((dt.date.fromisoformat(d) - G).days) for d in ds]; ys = [math.log10(price[d]) for d in ds]
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); b = my - a * mx
    lo, hi, k = -0.55, 0.85, 9
    step = (hi - lo) / k
    band = lambda d: max(0, min(k - 1, int(((math.log10(price[d]) - (a * math.log10((dt.date.fromisoformat(d) - G).days) + b)) - lo) / step)))
    ev = []
    for yr, kind in (("2015", "low"), ("2017", "high"), ("2018", "low"), ("2021", "high"), ("2022", "low"), ("2024", "high"), ("2025", "high")):
        yd = [d for d in ds if d.startswith(yr)]
        if not yd:
            continue
        d = (max if kind == "high" else min)(yd, key=lambda x: price[x])
        ev.append({"date": d, "price": round(price[d]), "kind": kind, "band": band(d)})
    ev = [e for e in ev if not (e["date"].startswith("2024"))]  # 2025 record replaces the 2024 high
    return {"a": round(a, 6), "b": round(b, 6), "lo": lo, "step": round(step, 6), "k": k, "since": ds[0], "events": ev,
            "now": {"date": ds[-1], "price": round(price[ds[-1]], 2), "band": band(ds[-1])}}


def compare_data(prices, dollar_rows, days=760):
    """Daily closes on stock-market days for the Compare page: crypto, gold, US dollar and stock funds."""
    import csv as _c
    ser = {k: v for k, v in prices.items()}
    ser["USD"] = {d: v for d, v in dollar_rows}
    for key, sid in (("SPX", "SP500"), ("NDQ", "NASDAQCOM"), ("DJI", "DJIA"), ("US10Y", "DGS10")):
        fp = os.path.join(B.D, f"fred_{sid}.csv")
        if os.path.exists(fp):
            try:
                rows = {r["observation_date"]: float(r[sid]) for r in _c.DictReader(open(fp)) if r.get(sid) not in (None, "", ".")}
                if len(rows) > 500:
                    ser[key] = rows
            except Exception as e:
                print("compare: skip", sid, e)
    cal = sorted(ser["SPX"]) if "SPX" in ser else sorted(ser["USD"])
    last = min(max(v) for k, v in ser.items() if k != "USD")  # newest date all daily markets have reached (the dollar index lags a week; it is carried forward)
    cal = [d for d in cal if d <= last][-days:]
    out = {}
    for k, s in ser.items():
        keys = sorted(s); i = 0; prev = None; vals = []
        for d in cal:
            while i < len(keys) and keys[i] <= d:
                prev = s[keys[i]]; i += 1
            vals.append(None if prev is None else float(f"{prev:.6g}"))
        if sum(v is not None for v in vals) > len(cal) * 0.5:
            out[k] = vals
    return {"dates": cal, "series": out}


def main():
    fng_dates = sorted(B.FNG)
    fng_now = B.FNG[fng_dates[-1]] if fng_dates else None
    fng_week = B.FNG.get(fng_dates[-8]) if len(fng_dates) > 8 else None
    dollar_strong = B.DOLLAR_STRONG[max(B.DOLLAR_STRONG)]
    mh = update_metals_hist()
    out = []
    HIST = {}
    PRICES = {}
    for name, tick, f, use_fng, start, light, section, unit in ASSETS:
        try:
            price, mvrv = ((load_fred(f[5:]), {}) if f.startswith("fred:") else (load_metal(f[6:]), {}) if f.startswith("metal:") else B.load_cm(f))
            if len(price) < 400:
                raise ValueError("not enough history")
        except Exception as e:  # a missing source never breaks the whole page
            print("skip", name, e); continue
        PRICES[tick] = price
        start = next(d for d in sorted(price) if d >= start)  # stock markets are closed on 1 January
        r = B.run(price, mvrv, use_fng, start, "dollar")
        dates = sorted(price); c = [price[d] for d in dates]
        p = c[-1]; rs = rsi_series(c)[-1]
        s50 = sum(c[-50:]) / 50; s200 = sum(c[-200:]) / 200
        trend = ("Uptrend (above both averages)" if p > s50 and p > s200 else
                 "Downtrend (below both averages)" if p < s50 and p < s200 else "Sideways (between averages)")
        cross = "50-day above 200-day" if s50 > s200 else "50-day below 200-day"
        ath = max(c)
        # calendar windows (stocks and oil trade ~5 days a week, crypto 7): pick by date, not by row count
        last_day = dt.date.fromisoformat(dates[-1])
        def ago(k):  # index of the last row on or before k calendar days ago
            t = (last_day - dt.timedelta(days=k)).isoformat(); j = len(dates) - 1
            while j > 0 and dates[j] > t:
                j -= 1
            return j
        d_sup, d_res = levels(c[ago(180):], p, 5)
        wd = []
        for j in range(0, 2000):
            t = (last_day - dt.timedelta(days=7 * j)).isoformat()
            if t < dates[0]:
                break
            k = ago(7 * j)
            if not wd or wd[-1] != dates[k]:
                wd.append(dates[k])
        wd = wd[::-1]; wc = [price[d] for d in wd]; nw = len(wc)
        w_sup, w_res = levels(wc[-104:], p, 2)
        low365 = min(c[ago(365):]); hi365 = max(c[ago(365):])
        mk = max((d for d in mvrv if d <= dates[-1]), default=None)
        rp = price[mk] / mvrv[mk] if mk else None  # realized price = price / MVRV on the newest day that has both
        phases = [s["phase"] for s in r["series"]]
        since = dates[-1]
        for s in reversed(r["series"]):
            if s["phase"] != phases[-1]:
                break
            since = s["date"]
        per = next(iter(r["periods"])); S = r["periods"][per]["stats"]; st = r["periods"][per]["strategy"]
        n = len(c); i120 = ago(120)
        spark = [round(v, 4) for v in c[i120:]]
        avg50 = [round(sum(c[i - 49:i + 1]) / 50, 4) for i in range(i120, n)]
        avg200 = [round(sum(c[i - 199:i + 1]) / 200, 4) for i in range(i120, n)]
        low2y = min(c[ago(730):])
        wspark = [round(v, 4) for v in wc[-104:]]; wdates = wd[-104:]
        wavg50 = [round(sum(wc[i - 49:i + 1]) / 50, 4) if i >= 49 else None for i in range(nw - 104, nw)]
        wavg200 = [round(sum(wc[i - 199:i + 1]) / 200, 4) if i >= 199 else None for i in range(nw - 104, nw)]
        hist_start = max(0, next((i for i, d in enumerate(wd) if d >= "2015-01-01"), 0))
        HIST[tick] = {"start": wd[hist_start], "w": [round(v, 4) for v in wc[hist_start:]]}
        out.append({
            "name": name, "tick": tick, "light": light, "section": section, "unit": unit, "unit_note": UNIT_NOTE.get(tick, ""), "source": f.split(":")[0] if ":" in f else "cm",
            "phase": r["latest"]["phase"], "since": since,
            "sentence": SENT[r["latest"]["phase"]], "price": p, "date": dates[-1], "rsi": rs, "rsi_word": rsi_word(rs),
            "trend": trend, "cross": cross, "sma50": s50, "sma200": s200, "ath": ath, "from_ath": p / ath - 1,
            "support_d": d_sup, "resist_d": d_res, "support_w": w_sup, "resist_w": w_res,
            "low365": low365, "high365": hi365, "realized": rp, "spark": spark, "spark_dates": dates[i120:], "avg50": avg50, "avg200": avg200, "wspark": wspark, "wdates": wdates, "wavg50": wavg50, "wavg200": wavg200, "low2y": low2y,
            "chg30": p / c[ago(30)] - 1, "chg7": p / c[ago(7)] - 1,
            "bt_period": per, "bt_bottom_up90": S["Bottoming"].get("up90"), "bt_all_up90": S["All days"].get("up90"),
            "bt_tool": st["tool_growth"], "bt_hold": st["hold_growth"], "bt_tool_dd": st["tool_drawdown"], "bt_hold_dd": st["hold_drawdown"],
        })
    COL = {"Falling": "red", "Overheated": "red", "Bottoming": "red", "Consolidating": "amber", "Rising": "green"}
    SECTIONS = [("crypto", "Crypto"), ("stocks", "Stocks"), ("metals", "Metals"), ("energy", "Energy")]
    parts = []
    for key, label in SECTIONS:
        cs = {COL[a["phase"]] for a in out if a["light"] and a["section"] == key}
        if cs:
            parts.append((key, cs.pop() if len(cs) == 1 else "mixed"))
    btc = out[0]
    A = {a["tick"]: a for a in out}
    # stock-market fear (VIX), interest rates and inflation, all from FRED (never fatal)
    vd, vv = last_obs("VIXCLS")
    vix = None
    if vv is not None:
        vw = "calm" if vv < 15 else "normal" if vv < 20 else "nervous" if vv < 30 else "fearful"
        vix = {"val": vv, "date": vd, "word": vw}
        try:  # 2 years of daily VIX closes for the chart (FRED VIXCLS)
            vs = load_fred("VIXCLS", (dt.date.fromisoformat(vd) - dt.timedelta(days=731)).isoformat()); vk = sorted(vs)
            vix["series"] = {"dates": vk, "vals": [round(vs[d], 2) for d in vk]}
        except Exception as e:
            print("vix series failed:", e)
    rates = {}
    try:
        y = load_fred("DGS10", "2015-01-01"); yd = sorted(y); yv = [y[d] for d in yd]
        y1 = next(y[d] for d in reversed(yd) if d <= (dt.date.fromisoformat(yd[-1]) - dt.timedelta(days=365)).isoformat())
        rates["y10"] = {"val": yv[-1], "date": yd[-1], "avg200": sum(yv[-200:]) / 200, "year_ago": y1}
    except Exception as e:
        print("no 10y", e)
    fd, fv = last_obs("DFF")
    if fv is not None:
        rates["fed"] = {"val": fv, "date": fd}
    try:
        cpi = load_fred("CPIAUCSL", "2015-01-01"); cd = sorted(cpi)
        rates["cpi"] = {"yoy": cpi[cd[-1]] / cpi[cd[-13]] - 1, "date": cd[-1]}
    except Exception as e:
        print("no cpi", e)
    if "fed" in rates and "cpi" in rates:
        real = rates["fed"]["val"] - rates["cpi"]["yoy"] * 100
        rates["real"] = real
        rates["money"] = "expensive" if real > 1 else "cheap" if real < 0 else "neutral"
    # two years of monthly history for the small charts in the rate tiles
    try:
        def monthly(series, fn=lambda v: v):
            m = {}
            for d in sorted(series):
                m.setdefault(d[:7], []).append(series[d])
            ks = sorted(m)[-25:]
            return {"m": ks, "v": [round(fn(sum(m[k]) / len(m[k])), 3) for k in ks]}
        if "y10" in rates:
            rates["y10"]["hist"] = monthly(load_fred("DGS10", "2023-01-01"))
        if "fed" in rates:
            fh = monthly(load_fred_any("DFF", "2023-01-01")); rates["fed"]["hist"] = fh
            if len(fh["v"]) > 7:
                rates["fed"]["six_ago"] = fh["v"][-7]
        if "cpi" in rates:
            cpi2 = load_fred("CPIAUCSL", "2022-01-01"); ck = sorted(cpi2)
            yo = {ck[i][:7]: (cpi2[ck[i]] / cpi2[ck[i - 12]] - 1) * 100 for i in range(12, len(ck))}
            ks = sorted(yo)[-25:]; rates["cpi"]["hist"] = {"m": ks, "v": [round(yo[k], 2) for k in ks]}
    except Exception as e:
        print("no rate history", e)
    # silver, platinum, palladium: live spot from gold-api.com (price only; we keep our own daily history)
    metals = []
    for sym, nm in (("XAG", "Silver"), ("XPT", "Platinum"), ("XPD", "Palladium")):
        h = mh.get(sym, {})
        if not h:
            continue
        ds = sorted(h); pv = h[ds[-1]]
        wk = [d for d in ds if d <= (dt.date.fromisoformat(ds[-1]) - dt.timedelta(days=7)).isoformat()]
        metals.append({"tick": sym, "name": nm, "price": pv, "date": ds[-1], "chg7": (pv / h[wk[-1]] - 1) if wk else None, "days": len(ds)})
    silver_price = next((m["price"] for m in metals if m["tick"] == "XAG"), None)
    metals = [m for m in metals if m["tick"] not in A]  # these already have a full card with a light
    silver = {"price": A["XAG"]["price"]} if "XAG" in A else ({"price": silver_price} if silver_price else None)
    ctx = {"fng": fng_now, "fng_word": fng_word(fng_now), "btc_rsi": btc["rsi"], "btc_rsi_word": btc["rsi_word"],
           "btc_from_ath": btc["from_ath"], "btc_rp": btc["realized"], "btc_vs_rp": (btc["price"] / btc["realized"] - 1) if btc["realized"] else None,
           "dollar_strong": dollar_strong, "vix": vix["val"] if vix else None, "vix_word": vix["word"] if vix else None}
    if "SPX" in A:
        ctx["sp_from_ath"] = A["SPX"]["from_ath"]
    if "PAXG" in A:
        ctx["gold_from_ath"] = A["PAXG"]["from_ath"]
        ctx["gs_ratio"] = A["PAXG"]["price"] / silver["price"] if silver else None
    if "BRENT" in A:
        ctx["brent"] = A["BRENT"]["price"]; ctx["brent_chg30"] = A["BRENT"]["chg30"]
    if rates.get("money"):
        ctx.update(money=rates["money"], fed=rates["fed"]["val"], cpi=rates["cpi"]["yoy"])
    lead = I18N.lead("en", parts)
    notes = I18N.notes("en", ctx)
    note = notes["crypto"]
    import base64, csv as _csv
    lp = os.path.join(HERE, "logos.json")  # coin icons supplied by the owner, as data URIs
    logos = json.load(open(lp)) if os.path.exists(lp) else {}
    drows = [(r["observation_date"], float(r["DTWEXBGS"])) for r in _csv.DictReader(open(B.D + "dollar.csv")) if r.get("DTWEXBGS") not in (None, "", ".")]
    dol = [v for _, v in drows]
    dollar_val, dollar_avg = dol[-1], sum(dol[-200:]) / 200
    n = 520  # about two years of trading days
    def _ma(k, i): return round(sum(dol[i - k + 1:i + 1]) / k, 3) if i >= k - 1 else None
    st = max(0, len(dol) - n)
    dollar_series = {"dates": [d for d, _ in drows[st:]], "vals": [round(v, 3) for v in dol[st:]],
                     "ma50": [_ma(50, i) for i in range(st, len(dol))], "ma200": [_ma(200, i) for i in range(st, len(dol))]}
    data = {"logos": logos, "hist": HIST, "dollar_series": dollar_series, "dollar_val": dollar_val, "dollar_avg": dollar_avg, "updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "data_date": out[0]["date"],
            "fng": fng_now, "fng_word": fng_word(fng_now), "fng_week": fng_week, "dollar_strong": dollar_strong,
            "lead": lead, "note": note, "notes": notes, "vix": vix, "rates": rates, "metals": metals, "assets": out}
    data["fx"], data["fx_date"] = fx_rates()
    data["fx_rates"] = data["fx"]  # flat rates per 1 USD; "fx" is reused below for the dollar history panel
    def _safe(name, fn):
        # one bad data source must never stop the whole page: that panel is left out for the day
        try:
            return fn()
        except Exception as e:
            print("panel skipped:", name, repr(e))
            return None
    data["cot"] = _safe("cot", lambda: cot_data(PRICES["PAXG"]) if "PAXG" in PRICES else None)
    data["liq"] = _safe("liq", lambda: liquidity_data(PRICES["BTC"]) if "BTC" in PRICES else None)
    data["debt"] = _safe("debt", debt_data)
    data["rec"] = _safe("rec", recession_data)
    data["rr"] = _safe("rr", lambda: realrate_data(PRICES["PAXG"]) if "PAXG" in PRICES else None)
    data["fx"] = _safe("fx", fx_data)
    tpl = open(os.path.join(HERE, "template.html")).read()
    blob = json.dumps(data).replace("</", "<\\/")
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    import pages as _pg
    import share as _share
    _shot = {}
    for _lg in ("en", "es", "fr"):
        try:
            _shot[_lg] = _share.draw(HERE, data, _lg)
        except Exception as e:
            print("share picture FAILED", _lg, e)
    def page_html(d, lang):
        h = tpl
        try:
            import tour as _tour, home as _home
            h = h.replace("<!--SHARE-->", "")
            h = h.replace("<!--PICKER-->", _tour.picker(lang) + _home.block(lang, d, _share.bar(lang, data["data_date"])))
            if lang in _shot:
                h = h.replace("https://marketlights.net/og.png", f"https://marketlights.net/{_shot[lang]}?v={data['data_date']}")
        except Exception as e:
            print("share bar FAILED", e)
        h = (h.replace("/*DATA*/null", json.dumps(d).replace("</", "<\\/")).replace("</body>", _pg.CALC_WIDGET + "\n</body>")
             .replace("<!--TOOLBAR-->", _pg.toolbar("/")).replace("<!--LANGS-->", I18N.switcher(lang)).replace("</head>", I18N.hreflang() + "\n</head>", 1))
        if lang != "en":
            h = h.replace('<a href="/" class="on">Overview</a>', f'<a href="/{lang}/" class="on">Overview</a>', 1)
        return I18N.static_html(h, lang)
    data["T"] = {}; data["lang"] = "en"; data["locale"] = "en-GB"; data["colour_words"] = I18N.COLOUR["en"]
    open(os.path.join(HERE, "dist", "index.html"), "w").write(page_html(data, "en"))
    for lg in ("es", "fr"):
        os.makedirs(os.path.join(HERE, "dist", lg), exist_ok=True)
        open(os.path.join(HERE, "dist", lg, "index.html"), "w").write(page_html(I18N.localize(data, lg, parts, ctx), lg))
    json.dump(data, open(os.path.join(HERE, "dist", "data.json"), "w"), indent=1)
    data["rainbow"] = rainbow_data(PRICES["BTC"])
    data["cmp"] = compare_data(PRICES, drows)  # only for the Compare page (kept out of the homepage)
    import pages
    extra = pages.write_all(HERE, data)
    try:  # Spanish and French copies of every tool page
        import page_i18n
        tslugs = [u.strip("/") for u in extra if u != "/"]
        extra = list(extra) + page_i18n.translate_all(HERE, tslugs, tslugs + ["guides", "gold", "bitcoin", "ethereum", "sp500", "oil", "widget", "track-record"])
        try:  # guide articles in three languages
            import guides
            extra += guides.write_all(HERE, open(os.path.join(HERE, "template.html")).read(), page_i18n.Dict(), tslugs + ["guides", "gold", "bitcoin", "ethereum", "sp500", "oil", "widget", "track-record"])
            tslugs = tslugs + ["guides"]
        except Exception as e:
            print("guides FAILED", e)
        try:  # market news notes in three languages (news.py, news_items.py)
            import news
            extra += news.write_all(HERE, open(os.path.join(HERE, "template.html")).read(), page_i18n.Dict(), tslugs + ["news", "gold", "bitcoin", "ethereum", "sp500", "oil", "widget", "track-record"])
            tslugs = tslugs + (["news"] if news.NEWS else [])
        except Exception as e:
            print("news FAILED", e)
        try:  # market pages (gold first), three languages
            import market_pages
            MS = ["gold", "bitcoin", "ethereum", "sp500", "oil"]
            extra += market_pages.write_all(HERE, open(os.path.join(HERE, "template.html")).read(), data, page_i18n.Dict(), tslugs + MS + ["widget", "track-record"])
            try:
                extra += market_pages.write_more(HERE, open(os.path.join(HERE, "template.html")).read(), data, page_i18n.Dict(), tslugs + MS + ["widget", "track-record"])
            except Exception as e:
                print("more market pages FAILED", e)
            tslugs = tslugs + MS
            try:  # free widget for other websites
                import widget
                extra += widget.write_all(HERE, open(os.path.join(HERE, "template.html")).read(), data, page_i18n.Dict(), tslugs + ["widget"])
                tslugs = tslugs + ["widget"]
                import track
                extra += track.write_all(HERE, open(os.path.join(HERE, "template.html")).read(), data, page_i18n.Dict(), tslugs + ["track-record"])
                tslugs = tslugs + ["track-record"]
            except Exception as e:
                print("widget FAILED", e)
        except Exception as e:
            print("market pages FAILED", e)
        for lg in ("es", "fr"):  # the translated homepages link to the translated tool pages
            hp = os.path.join(HERE, "dist", lg, "index.html")
            h = open(hp).read()
            h = re.sub(r'href="/(' + "|".join(map(re.escape, tslugs)) + r')/(#[^"]*)?"', lambda m: f'href="/{lg}/{m.group(1)}/{m.group(2) or ""}"', h)
            open(hp, "w").write(h)
    except Exception as e:
        print("tool page translation FAILED", e)
    # Google AdSense: account magussoloman@gmail.com, payee Universum Media LLC. Code on every page,
    # plus ads.txt so only our account can sell ads on this site.
    ADS_ID = "ca-pub-2538570996138469"
    ads_tag = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADS_ID}" crossorigin="anonymous"></script>'
    for root, _dirs, files in os.walk(os.path.join(HERE, "dist")):
        for fn in files:
            if fn.endswith(".html"):
                fp = os.path.join(root, fn); h = open(fp).read()
                if ADS_ID not in h and "</head>" in h and os.sep + "embed" not in root:  # no ads inside the widget shown on other sites
                    open(fp, "w").write(h.replace("</head>", ads_tag + "\n</head>", 1))
    try:  # one colour per market on every page (asset_colors.py)
        import asset_colors
        _ac = asset_colors.tag()
        for root, _dirs, files in os.walk(os.path.join(HERE, "dist")):
            for fn in files:
                if fn.endswith(".html") and os.sep + "embed" not in root:
                    fp = os.path.join(root, fn); h = open(fp).read()
                    if "market names in their colours" not in h and "</body>" in h:
                        open(fp, "w").write(h.replace("</body>", _ac + "\n</body>", 1))
    except Exception as e:
        print("market colours FAILED", e)
    try:  # social share picture (og.png, kept in the repository)
        import shutil
        shutil.copy(os.path.join(HERE, "og.png"), os.path.join(HERE, "dist", "og.png"))
        shutil.copy(os.path.join(HERE, "sc-logo.png"), os.path.join(HERE, "dist", "sc-logo.png"))  # Sovereign Check goldfinch logo
    except Exception as e:
        print("og image missing", e)
    open(os.path.join(HERE, "dist", "ads.txt"), "w").write("google.com, pub-2538570996138469, DIRECT, f08c47fec0942fa0\n")
    open(os.path.join(HERE, "dist", "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: https://marketlights.net/sitemap.xml\n")
    import shutil as _sh  # the private Grinder no longer lives on this site: remove any old copy
    _sh.rmtree(os.path.join(HERE, "dist", "grinder"), ignore_errors=True)
    try:  # install as an app: manifests, icons, service worker, "Install the app" strip on every page
        import pwa
        print("app strip on", pwa.apply(HERE), "pages")
    except Exception as e:
        print("app install FAILED", e)
    try:  # phone tab bar on every page
        import home
        home.apply(HERE)
    except Exception as e:
        print("tab bar FAILED", e)
    extra = list(extra) + ["/es/", "/fr/"]
    urls = "".join(f'<url><loc>https://marketlights.net{u}</loc><lastmod>{out[0]["date"]}</lastmod><changefreq>{"daily" if u in ("/", "/convert/", "/es/", "/fr/") else "monthly"}</changefreq></url>' for u in extra)
    open(os.path.join(HERE, "dist", "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + '</urlset>\n')
    print(note)
    for a in out:
        print(a["name"], a["phase"], "since", a["since"], "S", [round(x) for x in a["support_d"]], "R", [round(x) for x in a["resist_d"]], "wS", [round(x) for x in a["support_w"]], "wR", [round(x) for x in a["resist_w"]])

if __name__ == "__main__":
    main()
