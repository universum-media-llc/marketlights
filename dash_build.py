"""Builds the private dashboard page (dash/index.html) and the daily picture (dash/today.png)
from stats/dashboard.json. Never fails the workflow."""
import json, os, sys, html
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PRIV = os.environ.get("DASH_DIR", os.path.join(HERE, "private"))
SRC = os.path.join(PRIV, "dashboard.json")
OUTDIR = os.path.join(PRIV, "site")
FONT_B = os.path.join(HERE, "share-font-bold.otf")
FONT_R = os.path.join(HERE, "share-font-regular.otf")
GOLD, GREEN, RED, MUTED, TEXT, BG, CARD = "#E2B85C", "#6FBF8E", "#D9776F", "#9AA3B2", "#E6E8EB", "#121418", "#1B1E24"

def fnum(n):
    try:
        n = float(n)
    except Exception:
        return "—"
    if abs(n) >= 1000:
        return f"{n/1000:.1f}k".replace(".0k", "k")
    return f"{n:,.0f}" if n == int(n) else f"{n:,.2f}"

def esc(x):
    return html.escape(str(x))

# ---------------- page ----------------
def page(d):
    sites, g, yt = d.get("websites") or [], d.get("gumroad"), d.get("youtube")
    def stale(key):
        e = d.get(key + "_error")
        return f'<div class="st">Showing numbers from {esc(d.get(key+"_ok") or "—")} · {esc(e)}</div>' if e else ""
    tiles = []
    tv = sum(s.get("yesterday", 0) for s in sites if not s.get("error"))
    tiles.append(("Website visits", tv, "yesterday, all sites"))
    if g: tiles.append(("Sales", g.get("yesterday", 0), f'yesterday · ${fnum(g.get("usd_month",0))} in 30 days'))
    if yt: tiles.append(("YouTube subscribers", yt.get("subscribers", 0),
                          (f'{yt["subs_change"]:+d} since yesterday' if "subs_change" in yt else "total")))
    top = "".join(f'<div class="t"><small>{esc(a)}</small><b>{fnum(b)}</b><i>{esc(c)}</i></div>' for a, b, c in tiles)
    srows = ""
    for s in sites:
        if s.get("error") and "yesterday" not in s:
            srows += f'<div class="r"><b>{esc(s["name"])}</b><span class="bad">no data yet: {esc(s["error"])}</span></div>'
            continue
        extra = " ".join(f'{esc(c)} {v}' for c, v in s.get("countries", [])[:3])
        src = " · ".join(f'{esc(c)} {v}' for c, v in s.get("sources", [])[:3])
        srows += (f'<div class="r"><b>{esc(s["name"])}{" (old)" if s.get("stale") else ""}</b>'
                  f'<div class="n"><span>Yesterday <em>{s.get("yesterday",0)}</em></span><span>Today <em>{s.get("today",0)}</em></span>'
                  f'<span>7 days <em>{s.get("week",0)}</em></span><span>30 days <em>{s.get("month",0)}</em></span></div>'
                  f'<small>Countries (7 days): {extra or "—"}</small><small>Came from: {src or "—"}</small></div>')
    gsec = '<div class="r"><span class="bad">Waiting for the Gumroad key.</span></div>'
    if g:
        gsec = (f'<div class="n"><span>Yesterday <em>{g["yesterday"]}</em></span><span>Today <em>{g["today"]}</em></span>'
                f'<span>7 days <em>{g["week"]}</em></span><span>30 days <em>{g["month"]} · ${fnum(g["usd_month"])}</em></span></div>')
        gsec += "".join(f'<div class="r"><b>{esc(p["name"])}</b><small>30 days: {p["month"]} sold · ${fnum(p["usd_month"])} · all time {p["all_time_sales"]}</small></div>'
                        for p in g.get("products", []))
    ysec = '<div class="r"><span class="bad">Waiting for the YouTube key.</span></div>'
    if yt:
        ch = (f' ({yt["views_change"]:+d} since yesterday)' if "views_change" in yt else "")
        ysec = (f'<div class="n"><span>Subscribers <em>{fnum(yt["subscribers"])}</em></span><span>Views <em>{fnum(yt["views"])}</em></span>'
                f'<span>Videos <em>{yt["videos"]}</em></span></div><small>Total views{ch}</small>')
        ysec += "".join(f'<div class="r"><b>{esc(v["title"])}</b><small>{v["published"]} · {v["views"]} views · {v["likes"]} likes · {v["comments"]} comments</small></div>'
                        for v in yt.get("latest", []))
    alerts = "".join(f'<div class="al">⚠ {esc(a)}</div>' for a in d.get("alerts", []))
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Universum · numbers</title>
<style>body{{margin:0;background:{BG};color:{TEXT};font:16px/1.45 Inter,system-ui,sans-serif}}main{{max-width:560px;margin:0 auto;padding:16px}}
h1{{font-size:22px;margin:4px 0}}h2{{font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:{GOLD};margin:22px 0 8px}}
.up{{color:{MUTED};font-size:14px}}.top{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}}
.t{{background:{CARD};border-radius:14px;padding:12px}}.t small{{display:block;color:{MUTED};font-size:14px;font-weight:700}}.t b{{font-size:30px}}.t i{{display:block;font-style:normal;color:{MUTED};font-size:14px}}
.r{{background:{CARD};border-radius:12px;padding:10px 12px;margin:8px 0}}.r b{{display:block}}.r small,.sec>small{{display:block;color:{MUTED};font-size:14px}}
.n{{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14px;color:{MUTED};margin:4px 0}}.n em{{font-style:normal;color:{TEXT};font-weight:800;font-size:17px}}
.bad{{color:{RED};font-size:14px}}.st{{color:{GOLD};font-size:14px;margin:4px 0}}.al{{background:#3a2422;color:#f0c4bf;border-radius:10px;padding:8px 10px;margin:8px 0;font-size:14px}}
img{{width:100%;border-radius:14px;margin-top:18px}}</style></head><body><main>
<h1>Universum · your numbers</h1><div class="up">Updated {esc(d.get("updated",""))} Bangkok time · updates 3 times a day</div>
{alerts}<div class="top">{top}</div>
<h2>Websites</h2>{stale("websites")}{srows}
<h2>Gumroad</h2>{stale("gumroad")}<div class="sec">{gsec}</div>
<h2>YouTube · The Mental Architect</h2>{stale("youtube")}<div class="sec">{ysec}</div>
<img src="today.png" alt="Today's picture"></main></body></html>"""

# ---------------- picture ----------------
def font(path, size, fallback):
    for p in (path, fallback):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

def picture(d, out):
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    B = lambda s: font(FONT_B, s, "/usr/share/fonts/opentype/inter/Inter-Bold.otf")
    R = lambda s: font(FONT_R, s, "/usr/share/fonts/opentype/inter/Inter-Regular.otf")
    dr.text((60, 50), "Universum · yesterday", font=B(56), fill=TEXT)
    dr.text((60, 122), f"Updated {d.get('updated','')} Bangkok", font=R(32), fill=MUTED)
    y = 190
    def card(h):
        nonlocal y
        dr.rounded_rectangle((40, y, W - 40, y + h), 28, fill=CARD)
        top = y; y += h + 22
        return top
    sites = d.get("websites") or []
    t = card(110 + 92 * max(1, len(sites)))
    dr.text((70, t + 26), "WEBSITE VISITS", font=B(30), fill=GOLD)
    dr.text((W - 330, t + 30), "yday   7 days", font=R(28), fill=MUTED)
    yy = t + 92
    for s in sites:
        dr.text((70, yy), s["name"], font=R(40), fill=TEXT)
        if "yesterday" in s:
            dr.text((W - 330, yy - 4), str(s["yesterday"]), font=B(48), fill=TEXT)
            dr.text((W - 190, yy), str(s.get("week", 0)), font=R(40), fill=MUTED)
        else:
            dr.text((W - 330, yy), "no data", font=R(36), fill=RED)
        yy += 92
    g = d.get("gumroad")
    t = card(200)
    dr.text((70, t + 26), "GUMROAD SALES", font=B(30), fill=GOLD)
    if g:
        dr.text((70, t + 80), f"{g['yesterday']} yesterday", font=B(52), fill=GREEN if g["yesterday"] else TEXT)
        dr.text((70, t + 146), f"30 days: {g['month']} sale{'s' if g['month']!=1 else ''} · ${fnum(g['usd_month'])}", font=R(34), fill=MUTED)
    else:
        dr.text((70, t + 90), "Waiting for the Gumroad key", font=R(38), fill=MUTED)
    yt = d.get("youtube")
    t = card(200)
    dr.text((70, t + 26), "YOUTUBE", font=B(30), fill=GOLD)
    if yt:
        ch = yt.get("subs_change")
        dr.text((70, t + 80), f"{fnum(yt['subscribers'])} subscribers" + (f"  {ch:+d}" if ch is not None else ""),
                font=B(52), fill=TEXT)
        vc = yt.get("views_change")
        dr.text((70, t + 146), f"{fnum(yt['views'])} views" + (f" · {vc:+d} since yesterday" if vc is not None else ""),
                font=R(34), fill=MUTED)
    else:
        dr.text((70, t + 90), "Waiting for the YouTube key", font=R(38), fill=MUTED)
    al = d.get("alerts") or []
    if al and y < H - 120:
        dr.text((60, y), ("⚠ " + al[0])[:58], font=R(30), fill=RED)
        y += 46
    im = im.crop((0, 0, W, min(H, y + 30)))
    im.save(out)

def main():
    d = json.load(open(SRC, encoding="utf-8"))
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page(d))
    with open(os.path.join(OUTDIR, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\nDisallow: /\n")
    picture(d, os.path.join(OUTDIR, "today.png"))
    print("dashboard page and picture built")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("dashboard build skipped:", e, file=sys.stderr)
