"""Visitor numbers from Cloudflare Web Analytics for marketlights.net, thementalarchitect.org and sovereigncheck.com.

Runs in the GitHub robot. Needs the secret CF_API_TOKEN (read-only,
Account Analytics Read). Writes stats/visitors.json (marketlights.net)
stats/visitors_tma.json (thementalarchitect.org) and stats/visitors_sovereign.json
(sovereigncheck.com). Never fails the build.
"""
import json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone

ACCOUNT = "1998600d9d36fb8587f7f2db46eb9bfa"
SITES = [("marketlights.net", "visitors.json"), ("thementalarchitect.org", "visitors_tma.json"),
         ("sovereigncheck.com", "visitors_sovereign.json")]
HOST = SITES[0][0]
BKK = timezone(timedelta(hours=7))
STATS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stats")

PARTS = {
 "total": ("limit:1", "count sum{visits}"),
 "countries": ("limit:6,orderBy:[sum_visits_DESC]", "sum{visits} dimensions{countryName}"),
 "pages": ("limit:6,orderBy:[count_DESC]", "count dimensions{requestPath}"),
 "sources": ("limit:6,orderBy:[sum_visits_DESC]", "sum{visits} dimensions{refererHost}"),
 "devices": ("limit:4,orderBy:[sum_visits_DESC]", "sum{visits} dimensions{deviceType}"),
}


def gql(token, query):
    body = json.dumps({"query": query}).encode()
    req = urllib.request.Request("https://api.cloudflare.com/client/v4/graphql", data=body,
                                 headers={"Authorization": "Bearer " + token,
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        j = json.load(r)
    if j.get("errors"):
        raise RuntimeError("; ".join(e.get("message", "?") for e in j["errors"]))
    return j["data"]["viewer"]["accounts"][0]["x"]


def part(token, name, filt):
    args, fields = PARTS[name]
    q = ('{viewer{accounts(filter:{accountTag:"%s"}){x:rumPageloadEventsAdaptiveGroups(%s,filter:%s){%s}}}}'
         % (ACCOUNT, args, filt, fields))
    return gql(token, q)


def ask(token, start, end):
    u = lambda d: d.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    base = 'datetime_geq:"%s",datetime_lt:"%s"' % (u(start), u(end))
    filt = "{" + base + ',requestHost:"' + HOST + '"}'
    try:
        part(token, "total", filt)
    except Exception as e:
        raise RuntimeError("host filter failed: " + str(e)[:200])
    res, errs = {}, []
    for name in PARTS:
        try:
            res[name] = part(token, name, filt)
        except Exception as e:
            res[name] = []
            errs.append(name + ": " + str(e)[:120])
    t = res["total"][0] if res["total"] else {"count": 0, "sum": {"visits": 0}}
    d = lambda x, k: (x.get("dimensions") or {}).get(k)
    out = {
        "visits": t["sum"]["visits"], "page_views": t["count"],
        "countries": [[d(x, "countryName"), x["sum"]["visits"]] for x in res["countries"]],
        "pages": [[d(x, "requestPath"), x["count"]] for x in res["pages"]],
        "sources": [[d(x, "refererHost") or "direct", x["sum"]["visits"]] for x in res["sources"]],
        "devices": [[d(x, "deviceType"), x["sum"]["visits"]] for x in res["devices"]],
    }
    if errs:
        out["errors"] = errs
    if len(errs) == len(PARTS):
        raise RuntimeError(errs[0])
    return out


def run(host, fname):
    global HOST
    HOST = host
    OUT = os.path.join(STATS_DIR, fname)
    token = os.environ.get("CF_API_TOKEN", "").strip()
    now = datetime.now(BKK)
    today = now.replace(hour=0, minute=0, second=0, microsecond=0)
    out = {"site": HOST, "updated_bangkok": now.strftime("%Y-%m-%d %H:%M"),
           "note": "Cloudflare Web Analytics. Days are Bangkok days."}
    if not token:
        out["error"] = "CF_API_TOKEN secret missing"
    else:
        try:
            ranges = {"yesterday": (today - timedelta(days=1), today),
                      "today_so_far": (today, now),
                      "last_7_days": (today - timedelta(days=7), today),
                      "last_30_days": (today - timedelta(days=30), today)}
            for k, (s, e) in ranges.items():
                out[k] = ask(token, s, e)
                out[k]["from"] = s.strftime("%Y-%m-%d %H:%M")
                out[k]["to"] = e.strftime("%Y-%m-%d %H:%M")
        except Exception as ex:  # never break the site build
            out["error"] = str(ex)[:300]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print("stats", HOST + ":", out.get("error") or {k: out[k]["visits"] for k in out if isinstance(out[k], dict)})


def main():
    for host, fname in SITES:
        try:
            run(host, fname)
        except Exception as e:
            print("stats skipped for", host + ":", e, file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("stats skipped:", e, file=sys.stderr)
