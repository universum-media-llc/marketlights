"""Universum dashboard: collects every number into stats/dashboard.json.

Sources (each one is optional and can fail on its own):
  - Websites: stats/visitors*.json, written just before by stats.py (Cloudflare Web Analytics)
  - Gumroad:  sales and money per product          (secret GUMROAD_TOKEN)
  - YouTube:  subscribers, views, latest videos    (secret YOUTUBE_KEY)

Rule: a source that fails keeps its LAST GOOD numbers, with the date they are from.
Nothing is ever blank. A source down for more than 30 hours is listed in "alerts".
Never fails the workflow.
"""
import json, os, sys, urllib.request, urllib.parse
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATS = os.path.join(HERE, "stats")
PRIV = os.environ.get("DASH_DIR", os.path.join(HERE, "private"))
os.makedirs(PRIV, exist_ok=True)
OUT = os.path.join(PRIV, "dashboard.json")
BKK = timezone(timedelta(hours=7))
NOW = datetime.now(BKK)
STAMP = NOW.strftime("%Y-%m-%d %H:%M")

YT_CHANNEL = "UCKanY35q1AgLNlIKEcxxXHQ"   # The Mental Architect
SITES = [("MarketLights", "marketlights.net", "visitors.json"),
         ("Sovereign Check", "sovereigncheck.com", "visitors_sovereign.json"),
         ("The Mental Architect", "thementalarchitect.org", "visitors_tma.json")]
STALE_HOURS = 30


def get_json(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "universum-dashboard"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def load(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return default


# ---------- websites ----------
def websites():
    out = []
    for name, host, fname in SITES:
        j = load(os.path.join(STATS, fname), {})
        if not j or j.get("error") or "yesterday" not in j:
            raise_or = j.get("error") if j else "file missing"
            out.append({"name": name, "host": host, "error": str(raise_or)[:150]})
            continue
        y, t, w = j.get("yesterday", {}), j.get("today_so_far", {}), j.get("last_7_days", {})
        m = j.get("last_30_days", {})
        out.append({
            "name": name, "host": host, "as_of": j.get("updated_bangkok"),
            "yesterday": y.get("visits", 0), "today": t.get("visits", 0),
            "week": w.get("visits", 0), "month": m.get("visits", 0),
            "views_week": w.get("page_views", 0),
            "countries": (w.get("countries") or [])[:4],
            "sources": (w.get("sources") or [])[:4],
            "pages": (w.get("pages") or [])[:4],
        })
    return out


# ---------- Gumroad ----------
def gumroad():
    tok = os.environ.get("GUMROAD_TOKEN", "").strip()
    if not tok:
        raise RuntimeError("GUMROAD_TOKEN secret not set yet")
    base = "https://api.gumroad.com/v2/"
    prods = get_json(base + "products?" + urllib.parse.urlencode({"access_token": tok}))
    if not prods.get("success"):
        raise RuntimeError("Gumroad refused the token")
    since = (NOW - timedelta(days=30)).strftime("%Y-%m-%d")
    sales, page = [], None
    for _ in range(10):  # at most 10 pages of sales
        q = {"access_token": tok, "after": since}
        if page:
            q["page_key"] = page
        s = get_json(base + "sales?" + urllib.parse.urlencode(q))
        sales += s.get("sales", [])
        page = s.get("next_page_key")
        if not page:
            break
    yday = (NOW - timedelta(days=1)).date()
    today = NOW.date()
    week0 = NOW.date() - timedelta(days=7)

    def day(x):
        try:
            return datetime.fromisoformat(x["created_at"].replace("Z", "+00:00")).astimezone(BKK).date()
        except Exception:
            return None

    def money(x):
        return (x.get("price") or 0) / 100.0

    per = {}
    for x in sales:
        d = day(x)
        k = x.get("product_name") or "?"
        p = per.setdefault(k, {"yesterday": 0, "today": 0, "week": 0, "month": 0, "usd_month": 0.0})
        p["month"] += 1
        p["usd_month"] += money(x)
        if d == yday:
            p["yesterday"] += 1
        if d == today:
            p["today"] += 1
        if d and d >= week0:
            p["week"] += 1
    products = []
    for pr in prods.get("products", []):
        if not pr.get("published", True):
            continue
        n = pr.get("name", "?")
        s = per.get(n, {"yesterday": 0, "today": 0, "week": 0, "month": 0, "usd_month": 0.0})
        products.append({"name": n, "all_time_sales": pr.get("sales_count", 0),
                         "all_time_usd": round((pr.get("sales_usd_cents") or 0) / 100.0, 2), **s})
    products.sort(key=lambda p: (-p["month"], -p["all_time_sales"]))
    tot = lambda k: sum(p[k] for p in products)
    return {"as_of": STAMP, "yesterday": tot("yesterday"), "today": tot("today"), "week": tot("week"),
            "month": tot("month"), "usd_month": round(sum(p["usd_month"] for p in products), 2),
            "products": products[:8],
            "note": "Gumroad shares sales and money; page views and downloads are only on gumroad.com/analytics"}


# ---------- YouTube ----------
def youtube():
    key = os.environ.get("YOUTUBE_KEY", "").strip()
    if not key:
        raise RuntimeError("YOUTUBE_KEY secret not set yet")
    base = "https://www.googleapis.com/youtube/v3/"
    ch = get_json(base + "channels?" + urllib.parse.urlencode({"part": "statistics", "id": YT_CHANNEL, "key": key}))
    st = ch["items"][0]["statistics"]
    up = "UU" + YT_CHANNEL[2:]
    pl = get_json(base + "playlistItems?" + urllib.parse.urlencode(
        {"part": "contentDetails", "playlistId": up, "maxResults": 8, "key": key}))
    ids = [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
    vids = []
    if ids:
        v = get_json(base + "videos?" + urllib.parse.urlencode(
            {"part": "snippet,statistics", "id": ",".join(ids), "key": key}))
        for it in v.get("items", []):
            s = it.get("statistics", {})
            vids.append({"title": it["snippet"]["title"][:80],
                         "published": it["snippet"]["publishedAt"][:10],
                         "views": int(s.get("viewCount", 0)), "likes": int(s.get("likeCount", 0)),
                         "comments": int(s.get("commentCount", 0))})
    return {"as_of": STAMP, "subscribers": int(st.get("subscriberCount", 0)),
            "views": int(st.get("viewCount", 0)), "videos": int(st.get("videoCount", 0)),
            "latest": vids}


def main():
    prev = load(OUT, {})
    hist = load(os.path.join(PRIV, "dashboard_history.json"), {})
    out = {"updated": STAMP, "alerts": []}
    for key, fn in (("websites", websites), ("gumroad", gumroad), ("youtube", youtube)):
        try:
            out[key] = fn()
            out[key + "_ok"] = STAMP
        except Exception as e:
            msg = str(e)[:160]
            print("dashboard:", key, "failed:", msg, file=sys.stderr)
            out[key] = prev.get(key)              # last good numbers stay
            out[key + "_ok"] = prev.get(key + "_ok")
            out[key + "_error"] = msg
            ok = out[key + "_ok"]
            try:
                age = (NOW.replace(tzinfo=None) - datetime.strptime(ok, "%Y-%m-%d %H:%M")).total_seconds() / 3600
            except Exception:
                age = 999
            if age > STALE_HOURS:
                out["alerts"].append(f"{key}: {msg}" + (f" (last good {ok})" if ok else ""))
    # a website file can carry its own error while the others are fine
    for s in out.get("websites") or []:
        if s.get("error"):
            old = next((p for p in (prev.get("websites") or []) if p.get("host") == s["host"] and not p.get("error")), None)
            if old:
                s.update({k: v for k, v in old.items()})
                s["stale"] = True
            out["alerts"].append(f"{s['name']} visits: {s.get('error', 'missing')}")
    # daily history for YouTube growth (subscribers and views per day)
    yt = out.get("youtube")
    if yt and out.get("youtube_ok") == STAMP:
        hist[NOW.strftime("%Y-%m-%d")] = {"subs": yt["subscribers"], "views": yt["views"]}
    days = sorted(hist)[-60:]
    hist = {d: hist[d] for d in days}
    yd = (NOW - timedelta(days=1)).strftime("%Y-%m-%d")
    if yt and yd in hist and NOW.strftime("%Y-%m-%d") in hist:
        a, b = hist[yd], hist[NOW.strftime("%Y-%m-%d")]
        yt["subs_change"] = b["subs"] - a["subs"]
        yt["views_change"] = b["views"] - a["views"]
    os.makedirs(STATS, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    with open(os.path.join(PRIV, "dashboard_history.json"), "w") as fh:
        json.dump(hist, fh, indent=1)
    print("dashboard ok:", {k: bool(out.get(k)) for k in ("websites", "gumroad", "youtube")}, "alerts:", out["alerts"])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("dashboard skipped:", e, file=sys.stderr)
