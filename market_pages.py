"""Per-market pages, rebuilt every day from the homepage data. First one: /gold/ (EN, ES, FR).

Plain words: the page says today's gold light and why, the price and how it moved, where it stands
against its record, a 2-year chart, who is selling (big speculators, US CFTC data), a live spot price
that refreshes every minute, and links to the gold tools and guide.
"""
import os
import i18n as I

MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"],
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
}
PHASE = {
    "Falling": ("Falling", "Cayendo", "En baisse"), "Bottoming": ("Possible bottom", "Posible suelo", "Creux possible"),
    "Consolidating": ("Sideways", "Lateral", "Latéral"), "Rising": ("Rising", "Subiendo", "En hausse"),
    "Overheated": ("Overheated", "Sobrecalentado", "En surchauffe"),
}
ACT = {"Falling": ("RED · Danger", "ROJO · Peligro", "ROUGE · Danger"), "Overheated": ("RED · Danger", "ROJO · Peligro", "ROUGE · Danger"),
       "Bottoming": ("RED · Possible bottom", "ROJO · Posible suelo", "ROUGE · Creux possible"), "Consolidating": ("AMBER · Caution", "ÁMBAR · Precaución", "ORANGE · Prudence"),
       "Rising": ("GREEN · Favourable", "VERDE · Favorable", "VERT · Favorable")}
COLV = {"Falling": "var(--red)", "Overheated": "var(--red)", "Bottoming": "var(--red)", "Consolidating": "var(--amb)", "Rising": "var(--grn)"}
LI = {"en": 0, "es": 1, "fr": 2}

TX = {
    "title": ("Gold Price Today: Signal, Trend and Who Is Selling", "Precio del oro hoy: señal, tendencia y quién vende", "Prix de l'or aujourd'hui : signal, tendance et qui vend"),
    "desc": ("Today's gold price with a daily traffic light, its trend, distance from the record, a 2-year chart, the live spot price and who is selling: big speculators in gold futures.",
             "El precio del oro hoy con un semáforo diario, su tendencia, la distancia al récord, un gráfico de 2 años, el precio spot en vivo y quién vende: los grandes especuladores en futuros de oro.",
             "Le prix de l'or aujourd'hui avec un feu quotidien, sa tendance, l'écart avec le record, un graphique sur 2 ans, le prix spot en direct et qui vend : les grands spéculateurs sur les contrats à terme."),
    "h1": ("Gold Price Today", "Precio del oro hoy", "Prix de l'or aujourd'hui"),
    "intro": ("One clear daily reading for gold, updated automatically. Information only, not financial advice.",
              "Una lectura diaria clara del oro, actualizada sola. Solo información, no asesoramiento financiero.",
              "Une lecture quotidienne claire de l'or, mise à jour automatiquement. Information uniquement, pas un conseil financier."),
    "light": ("Today's light", "La luz de hoy", "Le feu du jour"),
    "live": ("Live spot price", "Precio spot en vivo", "Prix spot en direct"),
    "close": ("Daily close", "Cierre diario", "Clôture du jour"),
    "per": ("per troy ounce", "por onza troy", "par once troy"),
    "d7": ("7 days", "7 días", "7 jours"), "d30": ("30 days", "30 días", "30 jours"),
    "rec": ("From record", "Desde el récord", "Depuis le record"),
    "range": ("1-year range", "Rango de 1 año", "Fourchette sur 1 an"),
    "trend": ("Trend", "Tendencia", "Tendance"),
    "ratio": ("Gold/silver ratio", "Ratio oro/plata", "Ratio or/argent"),
    "ratio_s": ("ounces of silver per ounce of gold", "onzas de plata por onza de oro", "onces d'argent par once d'or"),
    "chart": ("Gold over 2 years (weekly close) with its 50-week average", "El oro en 2 años (cierre semanal) con su media de 50 semanas", "L'or sur 2 ans (clôture hebdomadaire) avec sa moyenne sur 50 semaines"),
    "who": ("Who is selling gold?", "¿Quién vende oro?", "Qui vend de l'or ?"),
    "why": ("What moves gold", "Qué mueve el oro", "Ce qui fait bouger l'or"),
    "why_t": ("Gold is priced in US dollars per troy ounce. It often rises when the dollar weakens, when real interest rates fall, and in times of fear, and it is pushed hard both ways by big speculators trading with borrowed money. Read the full guide: <a href=\"/guides/how-to-read-the-gold-price/\">How to read the gold price</a>.",
              "El oro se cotiza en dólares por onza troy. Suele subir cuando el dólar se debilita, cuando bajan los tipos de interés reales y en épocas de miedo, y los grandes especuladores que operan con dinero prestado lo empujan con fuerza en ambos sentidos. Lee la guía completa: <a href=\"/guides/how-to-read-the-gold-price/\">Cómo leer el precio del oro</a>.",
              "L'or est coté en dollars par once troy. Il monte souvent quand le dollar faiblit, quand les taux d'intérêt réels baissent et en période de peur, et les grands spéculateurs qui opèrent avec de l'argent emprunté le poussent fortement dans les deux sens. Lire le guide complet : <a href=\"/guides/how-to-read-the-gold-price/\">Comment lire le prix de l'or</a>."),
    "tools": ("Gold tools", "Herramientas de oro", "Outils or"),
    "since": ("since", "desde el", "depuis le"),
    "src": ("Daily light and history: PAX Gold (Coin Metrics), a token backed 1:1 by London gold, which can sit slightly below spot. Live price: world spot gold (Gold-API). Speculators: US CFTC, weekly.",
            "Luz diaria e historial: PAX Gold (Coin Metrics), un token respaldado 1:1 por oro de Londres, que puede quedar un poco por debajo del spot. Precio en vivo: oro spot mundial (Gold-API). Especuladores: CFTC de EE. UU., semanal.",
            "Feu quotidien et historique : PAX Gold (Coin Metrics), un jeton adossé 1:1 à l'or de Londres, qui peut être légèrement sous le spot. Prix en direct : or spot mondial (Gold-API). Spéculateurs : CFTC américaine, hebdomadaire."),
}
TRENDW = {"up": ("Uptrend (above both averages)", "Alcista (encima de ambas medias)", "Haussière (au-dessus des deux moyennes)"),
          "down": ("Downtrend (below both averages)", "Bajista (debajo de ambas medias)", "Baissière (sous les deux moyennes)"),
          "side": ("Sideways (between averages)", "Lateral (entre las medias)", "Latérale (entre les moyennes)")}
TOOLS = [("/gold-price-per-gram/", ("Gold Price per Gram", "Precio del oro por gramo", "Prix de l'or au gramme")),
         ("/silver-price-per-gram/", ("Silver Price per Gram", "Precio de la plata por gramo", "Prix de l'argent au gramme")),
         ("/zakat-calculator/", ("Zakat Calculator", "Calculadora de zakat", "Calculateur de zakat")),
         ("/troy-ounce-to-grams/", ("Troy Ounce to Grams", "Onza troy a gramos", "Once troy en grammes")),
         ("/guides/how-to-read-the-gold-price/", ("Guide: how to read the gold price", "Guía: cómo leer el precio del oro", "Guide : comment lire le prix de l'or"))]

CSS = """<style>.mk{max-width:860px}.mk .lead{color:var(--mute)}.mkcard{border:2.5px solid var(--gl);border-radius:16px;background:var(--panel);padding:18px 20px;margin-top:18px}
.mklight{display:flex;gap:14px;align-items:center;flex-wrap:wrap}.mklight b.pill{font:800 15px Inter,sans-serif;letter-spacing:.06em;padding:8px 14px;border-radius:999px;border:2px solid var(--pc);color:var(--pc)}
.mkstats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:14px}.mkstats div{border:2.5px solid color-mix(in srgb,var(--rc,#9aa0a6) 70%,transparent);border-radius:12px;padding:10px 12px}
.mkstats small{display:block;color:var(--mute);font-size:14px;text-transform:uppercase;letter-spacing:.06em}.mkstats b{font-size:20px}
.mkstats b.ppx{display:inline-block;margin-top:6px;background:#fff;color:#111418!important;border:5px solid var(--rc,#ffd24a);border-radius:999px;padding:2px 14px;font:700 20px/1.2 Inter,sans-serif!important;font-variant-numeric:tabular-nums;white-space:nowrap}
.mkcard svg{width:100%;height:auto;display:block}.mklinks{display:flex;flex-wrap:wrap;gap:8px}.mklinks a{padding:7px 12px;border:2.5px solid var(--gl);border-radius:999px;text-decoration:none;color:var(--ink);font-weight:700;font-size:14px}
.mksrc{font-size:14px;color:var(--mute)}</style>"""


def _day(d, lang):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[lang][int(m) - 1]} {y}"


def _money(v):
    return f"${v:,.0f}" if v >= 100 else f"${v:,.2f}"


def _pct(x):
    return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.1f}%"


def _chart(a):
    w, ds, avg = a["wspark"], a["wdates"], a.get("wavg50") or []
    W, H, L = 680, 200, len(w) - 1
    lo, hi = min(w + [v for v in avg if v]), max(w + [v for v in avg if v])
    X = lambda i: 56 + i * (W - 70) / L
    Y = lambda v: 14 + (hi - v) / ((hi - lo) or 1) * (H - 30)
    line = "".join(("M" if i == 0 else "L") + f"{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(w))
    av = "".join(("M" if (i == 0 or avg[i - 1] is None) else "L") + f"{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(avg) if v is not None)
    ticks = "".join(f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="10" y2="{H - 14}" stroke="rgba(255,255,255,.08)"/><text x="{X(i) + 4:.1f}" y="{H}" fill="#8a929c" font-size="11">{ds[i][:4]}</text>'
                    for i in range(1, len(ds)) if ds[i][:4] != ds[i - 1][:4])
    return (f'<svg viewBox="0 0 {W} {H + 6}" role="img" aria-label="gold 2y">{ticks}'
            f'<text x="0" y="{Y(hi) + 4:.1f}" fill="#8a929c" font-size="11">{_money(hi)}</text><text x="0" y="{Y(lo):.1f}" fill="#8a929c" font-size="11">{_money(lo)}</text>'
            f'<path d="{av}" fill="none" stroke="#8a929c" stroke-width="1.5" stroke-dasharray="5 4"/>'
            f'<path d="{line}" fill="none" stroke="#e8c45a" stroke-width="2.2"/><circle cx="{X(L):.1f}" cy="{Y(w[-1]):.1f}" r="4" fill="#e8c45a"/></svg>')


UPC, DNC, SDC = "#3ddc84", "#ff5c6a", "#ffb020"
def _cpct(x):
    c = UPC if x > 0.005 else DNC if x < -0.005 else "#c9cfd8"
    return f'<b style="color:{c}">{_pct(x)}</b>'

def _dircol(a):
    ph = a.get("phase")
    return DNC if ph in ("Falling", "Bottoming") else UPC if ph in ("Rising", "Overheated") else SDC

def _svgline(vals, dates, avgs, col, W=680, H=380):
    pts = [v for v in vals if v is not None]
    allv = pts + [v for av in avgs for v in av if v is not None]
    lo, hi = min(allv), max(allv); pad = (hi - lo) * 0.06 or 1; lo -= pad; hi += pad
    L = len(vals) - 1
    X = lambda i: 8 + i * (W - 150) / L
    Y = lambda v: 14 + (hi - v) / (hi - lo) * (H - 56)
    line = "".join(("M" if i == 0 else "L") + f"{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(vals))
    area = line + f"L{X(L):.1f} {H - 42}L{X(0):.1f} {H - 42}Z"
    grid = ""
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        grid += f'<line x1="8" x2="{W - 142}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="rgba(255,255,255,.07)"/><text x="{W - 136}" y="{Y(v) + 9:.1f}" fill="#c9cfd8" font-size="24" font-weight="700">{_money(v)}</text>'
    seen = set(); xt = ""
    for i, d in enumerate(dates):
        key = d[:7] if L < 200 else d[:4]
        if key in seen: continue
        seen.add(key)
        if i == 0: continue
        lab = MONTHS["en"][int(d[5:7]) - 1][:3] if L < 200 else d[:4]
        xt += f'<text x="{X(i):.1f}" y="{H - 4}" fill="#c9cfd8" font-size="24" font-weight="700" text-anchor="middle">{lab}</text>'
    avl = ""
    for av, c in zip(avgs, ("#d98cf0", "#c9cfd8")):
        d = "".join(("M" if (i == 0 or av[i - 1] is None) else "L") + f"{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(av) if v is not None)
        avl += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="6 5" opacity=".85"/>'
    gid = "g" + str(abs(hash((col, L))) % 10**6)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="price chart"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity=".35"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>'
            f'{grid}{xt}<path d="{area}" fill="url(#{gid})"/>{avl}<path d="{line}" fill="none" stroke="{col}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<circle cx="{X(L):.1f}" cy="{Y(vals[-1]):.1f}" r="6" fill="{col}" stroke="#111" stroke-width="2"/></svg>')

CHTX = {"t": ("Price chart", "Gráfico de precio", "Graphique du prix"), "d": ("120 days", "120 días", "120 jours"), "w": ("2 years", "2 años", "2 ans"),
        "l": ("Price", "Precio", "Prix"), "a50": ("50 average", "Media 50", "Moyenne 50"), "a200": ("200 average", "Media 200", "Moyenne 200"),
        "pic": ("Download today's picture of all markets", "Descargar la imagen del día de todos los mercados", "Télécharger l'image du jour de tous les marchés")}
BIGCSS = """<style>.mkchart .tabs{display:flex;gap:8px;margin:4px 0 10px}.mkchart .tabs button{font:800 16px Inter,sans-serif;padding:10px 18px;border-radius:12px;border:2px solid var(--gl);background:none;color:var(--ink);cursor:pointer}
.mkchart .tabs button.on{background:#ffd24a;border-color:#ffd24a;color:#15161a}.mkchart .lg{display:flex;flex-wrap:wrap;gap:14px;font:700 14px Inter,sans-serif;color:#c9cfd8;margin-top:8px}.mkchart .lg i{display:inline-block;width:22px;height:4px;border-radius:2px;margin-right:6px;vertical-align:middle}
.mkstats{grid-template-columns:1fr 1fr!important}.mkstats b{font-size:22px!important}.mkpic{display:flex;align-items:center;gap:12px;margin-top:14px;padding:14px 16px;border-radius:14px;border:2px solid #ffd24a;background:rgba(255,210,74,.08);color:#ffd24a;font:800 17px Inter,sans-serif;text-decoration:none}
@media(max-width:420px){.mkstats{grid-template-columns:1fr!important}}</style>"""

def bigchart(a, lang):
    i = LI[lang]; col = _dircol(a)
    d = _svgline(a["spark"], a["spark_dates"], [a.get("avg50") or [], a.get("avg200") or []], col)
    w = _svgline(a["wspark"], a["wdates"], [a.get("wavg50") or [], a.get("wavg200") or []], col)
    t = lambda k: CHTX[k][i]
    return (BIGCSS + f'<section class="mkcard mk mkchart"><div class="bh">{t("t")}</div>'
            f'<div class="tabs"><button type="button" class="on" data-v="d">{t("d")}</button><button type="button" data-v="w">{t("w")}</button></div>'
            f'<div data-p="d">{d}</div><div data-p="w" hidden>{w}</div>'
            f'<div class="lg"><span><i style="background:{col}"></i>{t("l")}</span><span><i style="background:#d98cf0"></i>{t("a50")}</span><span><i style="background:#c9cfd8"></i>{t("a200")}</span></div>'
            '<script>document.currentScript.parentNode.querySelectorAll(".tabs button").forEach(function(b){b.onclick=function(){var s=b.closest(".mkchart");s.querySelectorAll(".tabs button").forEach(function(x){x.classList.toggle("on",x===b)});s.querySelectorAll("[data-p]").forEach(function(p){p.hidden=p.dataset.p!==b.dataset.v})}})</script></section>')

def picbtn(lang):
    pre = "" if lang == "en" else "/" + lang
    return f'<a class="mkpic" href="{pre}/#picture">⬇ {CHTX["pic"][LI[lang]]}</a>'


def _cot_sentence(cot, lang):
    if not cot or len(cot.get("d", [])) < 20:
        return ""
    d, t, p = cot["d"], cot["t"], cot["p"]
    L = len(d) - 1; look = max(0, L - 26)
    hi = max(range(look, L + 1), key=lambda i: t[i])
    fmt = lambda x: ("+" if x >= 0 else "−") + f"{abs(x):.0f}%"
    if hi == L:
        en = "Big speculators hold net bets of {t} tonnes on rising gold ({d}), their highest in six months."
    else:
        en = "Big speculators hold net bets of {t} tonnes on rising gold ({d}), {c} since their six-month high of {h} tonnes ({hd}). Gold price in the same weeks: {p}."
    tpl = en if lang == "en" else I.T[en][LI[lang] - 1]
    return (tpl.replace("{t}", f"<b>{t[L]:,}</b>").replace("{d}", _day(d[L], lang)).replace("{c}", f"<b>{fmt((t[L] / t[hi] - 1) * 100)}</b>")
            .replace("{h}", f"{t[hi]:,}").replace("{hd}", _day(d[hi], lang)).replace("{p}", f"<b>{fmt((p[L] / p[hi] - 1) * 100)}</b>"))


LIVE_JS = """<script>
(async function () {
  const el = document.getElementById('mklive'); if (!el) return;
  const run = async () => { try { const r = await fetch('https://api.gold-api.com/price/XAU', {cache: 'no-store'}); const v = +(await r.json()).price;
    if (v > 0) el.textContent = '$' + v.toLocaleString('en-US', {maximumFractionDigits: 2}) + ' · ' + new Date().toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'}); } catch (e) {} };
  run(); setInterval(() => { if (!document.hidden) run(); }, 60000);
})();
</script>"""


def gold_body(data, lang):
    i = LI[lang]
    A = {a["tick"]: a for a in data["assets"]}
    a = A["PAXG"]
    tx = lambda k: TX[k][i]
    sent_en = a.get("sentence", "")
    sent = sent_en if lang == "en" else (I.SENT.get(sent_en, (sent_en, sent_en))[i - 1])
    tr = "up" if a["price"] > a["sma50"] > a["sma200"] or (a["price"] > a["sma50"] and a["price"] > a["sma200"]) else "down" if a["price"] < a["sma50"] and a["price"] < a["sma200"] else "side"
    xag = A.get("XAG")
    ratio = f'<div><small>{tx("ratio")}</small><b>{a["price"] / xag["price"]:.0f}</b><br><span class="mksrc">{tx("ratio_s")}</span></div>' if xag else ""
    stats = (f'<div><small>{tx("close")} · {_day(a["date"], lang)}</small><b class="ppx">{_money(a["price"])}</b><br><span class="mksrc">{tx("per")}</span></div>'
             f'<div><small>{tx("live")}</small><b id="mklive" class="ppx">…</b></div>'
             f'<div><small>{tx("d7")} / {tx("d30")}</small>{_cpct(a["chg7"])} / {_cpct(a["chg30"])}</div>'
             f'<div><small>{tx("rec")}</small><b style="color:#ff5c6a">{_pct(a["from_ath"])}</b><br><span class="mksrc">{_money(a["ath"])}</span></div>'
             f'<div><small>{tx("range")}</small><b>{_money(a["low365"])} – {_money(a["high365"])}</b></div>'
             f'<div><small>{tx("trend")}</small><b style="font-size:17px;color:{ {'up':UPC,'down':DNC,'side':SDC}[tr] }">{TRENDW[tr][i]}</b></div>' + ratio)
    ph = a["phase"]
    cot = _cot_sentence(data.get("cot"), lang)
    links = "".join(f'<a href="{h}">{t[i]}</a>' for h, t in TOOLS)
    return (CSS + f'<div class="prose mk"><h1 class="disp">{tx("h1")}</h1><p class="lead">{tx("intro")}</p></div>'
            f'<section class="mkcard mk"><div class="bh">{tx("light")}</div><div class="mklight" style="--pc:{COLV[ph]}"><b class="pill">{ACT[ph][i]}</b>'
            f'<span style="font-weight:700">{PHASE[ph][i]} · {tx("since")} {_day(a["since"], lang)}</span></div><p style="margin:10px 0 0">{sent}</p>' + picbtn(lang) + '</section>'
            + bigchart(a, lang) + f'<section class="mkcard mk"><div class="mkstats">{stats}</div></section>'
            + (f'<section class="mkcard mk"><div class="bh">{tx("who")}</div><p>{cot}</p><p><a href="/#commodities">→ {tx("who")}</a></p></section>' if cot else "")
            + f'<section class="prose mk" style="margin-top:26px"><h2 class="disp">{tx("why")}</h2><p>{tx("why_t")}</p></section>'
            f'<section class="mkcard mk"><div class="bh">{tx("tools")}</div><div class="mklinks">{links}</div><p class="mksrc" style="margin-top:12px">{tx("src")}</p></section>')


def write_all(here, tpl, data, D, slugs):
    import pages, page_i18n
    if not any(a["tick"] == "PAXG" for a in data.get("assets", [])):
        return []
    dist = os.path.join(here, "dist")
    made = []
    for lang in ("en", "es", "fr"):
        i = LI[lang]
        html = pages.shell(tpl, TX["title"][i] + " · MarketLights", TX["desc"][i], "/gold/", gold_body(data, lang), LIVE_JS)
        html = page_i18n.localize_page(html, "gold", lang, D, slugs)
        if lang != "en":
            html = html.replace('href="/#', f'href="/{lang}/#').replace('href="/guides/', f'href="/{lang}/guides/')
        out = os.path.join(dist, *([lang] if lang != "en" else []), "gold")
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w").write(html)
        made.append(("" if lang == "en" else "/" + lang) + "/gold/")
    return made


# ---- More market pages (3 Dec 2026): Bitcoin, Ethereum, S&P 500, Brent oil. Same layout as /gold/. ----
MKT = {
 "BTC": {"slug": "bitcoin", "col": "#f7931a", "live": "BTC-USD",
   "title": ("Bitcoin Price Today: Signal, Trend and Cycle", "Precio de Bitcoin hoy: señal, tendencia y ciclo", "Prix du Bitcoin aujourd'hui : signal, tendance et cycle"),
   "desc": ("Today's Bitcoin price with a daily traffic light, its trend, distance from the record, a 2-year chart and the live price. Is Bitcoin going up or down? One clear reading.",
            "El precio de Bitcoin hoy con un semáforo diario, su tendencia, la distancia al récord, un gráfico de 2 años y el precio en vivo. ¿Sube o baja Bitcoin? Una lectura clara.",
            "Le prix du Bitcoin aujourd'hui avec un feu quotidien, sa tendance, l'écart avec le record, un graphique sur 2 ans et le prix en direct. Le Bitcoin monte-t-il ou baisse-t-il ? Une lecture claire."),
   "h1": ("Bitcoin Price Today", "Precio de Bitcoin hoy", "Prix du Bitcoin aujourd'hui"),
   "why": ("Bitcoin moves in cycles of roughly four years, tied to its halving, global money supply and the mood of the crowd. It tends to rise when money is cheap and the dollar weakens, and to fall hard after euphoria. Read the guide: <a href=\"/guides/bitcoin-cycles-explained/\">Bitcoin cycles explained</a>.",
           "Bitcoin se mueve en ciclos de unos cuatro años, ligados a su halving, a la cantidad de dinero en el mundo y al ánimo del público. Suele subir cuando el dinero es barato y el dólar se debilita, y caer con fuerza después de la euforia. Lee la guía: <a href=\"/guides/bitcoin-cycles-explained/\">Los ciclos de Bitcoin explicados</a>.",
           "Le Bitcoin évolue par cycles d'environ quatre ans, liés à son halving, à la masse monétaire mondiale et à l'humeur de la foule. Il monte souvent quand l'argent est bon marché et que le dollar faiblit, et chute fortement après l'euphorie. Lire le guide : <a href=\"/guides/bitcoin-cycles-explained/\">Les cycles du Bitcoin expliqués</a>."),
   "tools": [("/bitcoin-signal-today/", ("Bitcoin Signal Today", "Señal de Bitcoin hoy", "Signal Bitcoin du jour")), ("/bitcoin-rainbow-chart/", ("Bitcoin Rainbow Chart", "Gráfico arcoíris de Bitcoin", "Graphique arc-en-ciel du Bitcoin")),
             ("/bitcoin-dca-calculator/", ("Bitcoin DCA Calculator", "Calculadora DCA de Bitcoin", "Calculateur DCA Bitcoin")), ("/crypto-profit-calculator/", ("Crypto Profit Calculator", "Calculadora de ganancias cripto", "Calculateur de profits crypto")),
             ("/ethereum/", ("Ethereum Today", "Ethereum hoy", "L'Ethereum aujourd'hui"))],
   "src": ("Daily light and history: Coin Metrics. Live price: Coinbase.", "Luz diaria e historial: Coin Metrics. Precio en vivo: Coinbase.", "Feu quotidien et historique : Coin Metrics. Prix en direct : Coinbase.")},
 "ETH": {"slug": "ethereum", "col": "#8c8cf7", "live": "ETH-USD",
   "title": ("Ethereum Price Today: Signal, Trend and Cycle", "Precio de Ethereum hoy: señal, tendencia y ciclo", "Prix de l'Ethereum aujourd'hui : signal, tendance et cycle"),
   "desc": ("Today's Ethereum price with a daily traffic light, its trend, distance from the record, a 2-year chart and the live price.",
            "El precio de Ethereum hoy con un semáforo diario, su tendencia, la distancia al récord, un gráfico de 2 años y el precio en vivo.",
            "Le prix de l'Ethereum aujourd'hui avec un feu quotidien, sa tendance, l'écart avec le record, un graphique sur 2 ans et le prix en direct."),
   "h1": ("Ethereum Price Today", "Precio de Ethereum hoy", "Prix de l'Ethereum aujourd'hui"),
   "why": ("Ethereum usually follows Bitcoin's cycle but swings harder both ways. It does best when crypto as a whole is rising and money is cheap. See <a href=\"/guides/bitcoin-cycles-explained/\">Bitcoin cycles explained</a>.",
           "Ethereum suele seguir el ciclo de Bitcoin, pero se mueve con más fuerza en ambos sentidos. Le va mejor cuando todo el mercado cripto sube y el dinero es barato. Mira <a href=\"/guides/bitcoin-cycles-explained/\">Los ciclos de Bitcoin explicados</a>.",
           "L'Ethereum suit souvent le cycle du Bitcoin mais varie plus fort dans les deux sens. Il réussit le mieux quand toute la crypto monte et que l'argent est bon marché. Voir <a href=\"/guides/bitcoin-cycles-explained/\">Les cycles du Bitcoin expliqués</a>."),
   "tools": [("/bitcoin/", ("Bitcoin Today", "Bitcoin hoy", "Le Bitcoin aujourd'hui")), ("/crypto-profit-calculator/", ("Crypto Profit Calculator", "Calculadora de ganancias cripto", "Calculateur de profits crypto")), ("/compare/", ("Compare Markets", "Comparar mercados", "Comparer les marchés"))],
   "src": ("Daily light and history: Coin Metrics. Live price: Coinbase.", "Luz diaria e historial: Coin Metrics. Precio en vivo: Coinbase.", "Feu quotidien et historique : Coin Metrics. Prix en direct : Coinbase.")},
 "SPX": {"slug": "sp500", "col": "#4f8df7", "live": None,
   "title": ("S&P 500 Today: Signal, Trend and Fear Index", "S&P 500 hoy: señal, tendencia e índice del miedo", "S&P 500 aujourd'hui : signal, tendance et indice de la peur"),
   "desc": ("Today's S&P 500 with a daily traffic light, its trend, distance from the record and a 2-year chart. Is the stock market going up or down? One clear reading.",
            "El S&P 500 hoy con un semáforo diario, su tendencia, la distancia al récord y un gráfico de 2 años. ¿Sube o baja la bolsa? Una lectura clara.",
            "Le S&P 500 aujourd'hui avec un feu quotidien, sa tendance, l'écart avec le record et un graphique sur 2 ans. La Bourse monte-t-elle ou baisse-t-elle ? Une lecture claire."),
   "h1": ("S&P 500 Today", "S&P 500 hoy", "S&P 500 aujourd'hui"),
   "why": ("The S&P 500 holds 500 of the largest US companies. It rises with company profits and falls when interest rates jump, recessions arrive or fear spikes (watch the VIX). Read <a href=\"/guides/recession-signals-explained/\">Recession signals explained</a> and <a href=\"/guides/dollar-rates-and-markets/\">the dollar, rates and markets</a>.",
           "El S&P 500 reúne 500 de las mayores empresas de EE. UU. Sube con los beneficios de las empresas y cae cuando suben los tipos de interés, llega una recesión o se dispara el miedo (mira el VIX). Lee <a href=\"/guides/recession-signals-explained/\">Señales de recesión explicadas</a> y <a href=\"/guides/dollar-rates-and-markets/\">el dólar, los tipos y los mercados</a>.",
           "Le S&P 500 regroupe 500 des plus grandes entreprises américaines. Il monte avec les bénéfices et baisse quand les taux grimpent, qu'une récession arrive ou que la peur s'envole (regardez le VIX). Lire <a href=\"/guides/recession-signals-explained/\">Les signaux de récession expliqués</a> et <a href=\"/guides/dollar-rates-and-markets/\">le dollar, les taux et les marchés</a>."),
   "tools": [("/compare/", ("Compare Markets", "Comparar mercados", "Comparer les marchés")), ("/percentage-calculator/", ("Percentage Calculator", "Calculadora de porcentajes", "Calculateur de pourcentage"))],
   "src": ("Daily light and history: FRED (Federal Reserve Bank of St. Louis), one trading day behind.", "Luz diaria e historial: FRED (Reserva Federal de St. Louis), un día hábil de retraso.", "Feu quotidien et historique : FRED (Réserve fédérale de Saint-Louis), avec un jour de bourse de retard.")},
 "BRENT": {"slug": "oil", "col": "#c58a5a", "live": None,
   "title": ("Oil Price Today: Brent Signal and Trend", "Precio del petróleo hoy: señal y tendencia del Brent", "Prix du pétrole aujourd'hui : signal et tendance du Brent"),
   "desc": ("Today's Brent oil price with a daily traffic light, its trend, distance from the record and a 2-year chart.",
            "El precio del petróleo Brent hoy con un semáforo diario, su tendencia, la distancia al récord y un gráfico de 2 años.",
            "Le prix du pétrole Brent aujourd'hui avec un feu quotidien, sa tendance, l'écart avec le record et un graphique sur 2 ans."),
   "h1": ("Oil Price Today (Brent)", "Precio del petróleo hoy (Brent)", "Prix du pétrole aujourd'hui (Brent)"),
   "why": ("Oil moves with world growth, OPEC+ supply decisions, wars and the dollar. Expensive oil feeds inflation, which can keep interest rates high. See <a href=\"/guides/dollar-rates-and-markets/\">the dollar, rates and markets</a>.",
           "El petróleo se mueve con el crecimiento mundial, las decisiones de producción de la OPEP+, las guerras y el dólar. El petróleo caro alimenta la inflación, que puede mantener altos los tipos de interés. Mira <a href=\"/guides/dollar-rates-and-markets/\">el dólar, los tipos y los mercados</a>.",
           "Le pétrole évolue avec la croissance mondiale, les décisions de production de l'OPEP+, les guerres et le dollar. Un pétrole cher nourrit l'inflation, ce qui peut maintenir les taux élevés. Voir <a href=\"/guides/dollar-rates-and-markets/\">le dollar, les taux et les marchés</a>."),
   "tools": [("/compare/", ("Compare Markets", "Comparar mercados", "Comparer les marchés")), ("/currency-converter/", ("Currency Converter", "Conversor de divisas", "Convertisseur de devises"))],
   "src": ("Daily light and history: FRED (Brent crude, US EIA), one trading day behind.", "Luz diaria e historial: FRED (crudo Brent, EIA de EE. UU.), un día hábil de retraso.", "Feu quotidien et historique : FRED (Brent, EIA américaine), avec un jour de bourse de retard.")},
}
MTX = {"intro": ("One clear daily reading, updated automatically. Information only, not financial advice.",
                 "Una lectura diaria clara, actualizada sola. Solo información, no asesoramiento financiero.",
                 "Une lecture quotidienne claire, mise à jour automatiquement. Information uniquement, pas un conseil financier."),
       "chart": ("2 years (weekly close) with its 50-week average", "2 años (cierre semanal) con su media de 50 semanas", "2 ans (clôture hebdomadaire) avec sa moyenne sur 50 semaines"),
       "why": ("What moves it", "Qué lo mueve", "Ce qui le fait bouger"), "tools": ("Related tools and pages", "Herramientas y páginas relacionadas", "Outils et pages liés"),
       "live": ("Live price", "Precio en vivo", "Prix en direct"), "rsi": ("Momentum (RSI 14)", "Impulso (RSI 14)", "Élan (RSI 14)"),
       "all": ("All markets on one page", "Todos los mercados en una página", "Tous les marchés sur une page"),
       "track": ("Track record of the lights", "Historial de los semáforos", "Historique des feux")}


def _live_js(prod):
    if not prod:
        return ""
    return ("<script>(async function(){const el=document.getElementById('mklive');if(!el)return;const run=async()=>{try{const r=await fetch('https://api.exchange.coinbase.com/products/"
            + prod + "/stats',{cache:'no-store'});const v=+(await r.json()).last;if(v>0)el.textContent='$'+v.toLocaleString('en-US',{maximumFractionDigits:v<100?2:0})+' · '+new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'});}catch(e){}};run();setInterval(()=>{if(!document.hidden)run();},30000);})();</script>")


def market_body(data, lang, tick):
    i = LI[lang]; m = MKT[tick]
    a = {x["tick"]: x for x in data["assets"]}[tick]
    sent_en = a.get("sentence", "")
    sent = sent_en if lang == "en" else (I.SENT.get(sent_en, (sent_en, sent_en))[i - 1])
    tr = "up" if (a["price"] > a["sma50"] and a["price"] > a["sma200"]) else "down" if a["price"] < a["sma50"] and a["price"] < a["sma200"] else "side"
    stats = (f'<div><small>{TX["close"][i]} · {_day(a["date"], lang)}</small><b class="ppx">{_money(a["price"])}</b></div>'
             + (f'<div><small>{MTX["live"][i]}</small><b id="mklive" class="ppx">…</b></div>' if m["live"] else "")
             + f'<div><small>{TX["d7"][i]} / {TX["d30"][i]}</small>{_cpct(a["chg7"])} / {_cpct(a["chg30"])}</div>'
             f'<div><small>{TX["rec"][i]}</small><b style="color:#ff5c6a">{_pct(a["from_ath"])}</b><br><span class="mksrc">{_money(a["ath"])}</span></div>'
             f'<div><small>{TX["range"][i]}</small><b>{_money(a["low365"])} – {_money(a["high365"])}</b></div>'
             f'<div><small>{TX["trend"][i]}</small><b style="font-size:17px;color:{ {'up':UPC,'down':DNC,'side':SDC}[tr] }">{TRENDW[tr][i]}</b></div>'
             + (f'<div><small>{MTX["rsi"][i]}</small><b>{a["rsi"]:.0f}</b></div>' if a.get("rsi") is not None else ""))
    ph = a["phase"]
    links = "".join(f'<a href="{h}">{t[i]}</a>' for h, t in m["tools"]) + f'<a href="/">{MTX["all"][i]}</a><a href="/track-record/">{MTX["track"][i]}</a>'
    chart = _chart(a).replace("#e8c45a", m["col"]).replace('aria-label="gold 2y"', f'aria-label="{m["slug"]} 2y"')
    return (CSS + f'<div class="prose mk"><h1 class="disp">{m["h1"][i]}</h1><p class="lead">{MTX["intro"][i]}</p></div>'
            f'<section class="mkcard mk"><div class="bh">{TX["light"][i]}</div><div class="mklight" style="--pc:{COLV[ph]}"><b class="pill">{ACT[ph][i]}</b>'
            f'<span style="font-weight:700">{PHASE[ph][i]} · {TX["since"][i]} {_day(a["since"], lang)}</span></div><p style="margin:10px 0 0">{sent}</p>' + picbtn(lang) + '</section>'
            + bigchart(a, lang) + f'<section class="mkcard mk"><div class="mkstats" style="--rc:{m.get('col', '#9aa0a6')}">{stats}</div></section>'
            f'<section class="prose mk" style="margin-top:26px"><h2 class="disp">{MTX["why"][i]}</h2><p>{m["why"][i]}</p></section>'
            f'<section class="mkcard mk"><div class="bh">{MTX["tools"][i]}</div><div class="mklinks">{links}</div><p class="mksrc" style="margin-top:12px">{m["src"][i]}</p></section>')


def write_more(here, tpl, data, D, slugs):
    import pages, page_i18n
    have = {x["tick"] for x in data.get("assets", [])}
    dist = os.path.join(here, "dist"); made = []
    for tick, m in MKT.items():
        if tick not in have:
            continue
        for lang in ("en", "es", "fr"):
            i = LI[lang]
            html = pages.shell(tpl, m["title"][i] + " · MarketLights", m["desc"][i], f'/{m["slug"]}/', market_body(data, lang, tick), _live_js(m["live"]))
            html = page_i18n.localize_page(html, m["slug"], lang, D, slugs)
            if lang != "en":
                html = html.replace('href="/#', f'href="/{lang}/#').replace('href="/guides/', f'href="/{lang}/guides/')
            out = os.path.join(dist, *([lang] if lang != "en" else []), m["slug"])
            os.makedirs(out, exist_ok=True)
            open(os.path.join(out, "index.html"), "w").write(html)
            made.append(("" if lang == "en" else "/" + lang) + f'/{m["slug"]}/')
    return made
