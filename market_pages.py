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
       "Bottoming": ("AMBER · Caution", "ÁMBAR · Precaución", "ORANGE · Prudence"), "Consolidating": ("AMBER · Caution", "ÁMBAR · Precaución", "ORANGE · Prudence"),
       "Rising": ("GREEN · Favourable", "VERDE · Favorable", "VERT · Favorable")}
COLV = {"Falling": "var(--red)", "Overheated": "var(--red)", "Bottoming": "var(--amb)", "Consolidating": "var(--amb)", "Rising": "var(--grn)"}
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

CSS = """<style>.mk{max-width:860px}.mk .lead{color:var(--mute)}.mkcard{border:1px solid var(--gl);border-radius:16px;background:var(--panel);padding:18px 20px;margin-top:18px}
.mklight{display:flex;gap:14px;align-items:center;flex-wrap:wrap}.mklight b.pill{font:800 15px Inter,sans-serif;letter-spacing:.06em;padding:8px 14px;border-radius:999px;border:2px solid var(--pc);color:var(--pc)}
.mkstats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:14px}.mkstats div{border:1px solid var(--gl);border-radius:12px;padding:10px 12px}
.mkstats small{display:block;color:var(--mute);font-size:12px;text-transform:uppercase;letter-spacing:.06em}.mkstats b{font-size:20px}
.mkcard svg{width:100%;height:auto;display:block}.mklinks{display:flex;flex-wrap:wrap;gap:8px}.mklinks a{padding:7px 12px;border:1px solid var(--gl);border-radius:999px;text-decoration:none;color:var(--ink);font-weight:700;font-size:14px}
.mksrc{font-size:12.5px;color:var(--mute)}</style>"""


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
    stats = (f'<div><small>{tx("close")} · {_day(a["date"], lang)}</small><b>{_money(a["price"])}</b><br><span class="mksrc">{tx("per")}</span></div>'
             f'<div><small>{tx("live")}</small><b id="mklive">…</b></div>'
             f'<div><small>{tx("d7")} / {tx("d30")}</small><b>{_pct(a["chg7"])}</b> / <b>{_pct(a["chg30"])}</b></div>'
             f'<div><small>{tx("rec")}</small><b>{_pct(a["from_ath"])}</b><br><span class="mksrc">{_money(a["ath"])}</span></div>'
             f'<div><small>{tx("range")}</small><b>{_money(a["low365"])} – {_money(a["high365"])}</b></div>'
             f'<div><small>{tx("trend")}</small><b style="font-size:15px">{TRENDW[tr][i]}</b></div>' + ratio)
    ph = a["phase"]
    cot = _cot_sentence(data.get("cot"), lang)
    links = "".join(f'<a href="{h}">{t[i]}</a>' for h, t in TOOLS)
    return (CSS + f'<div class="prose mk"><h1 class="disp">{tx("h1")}</h1><p class="lead">{tx("intro")}</p></div>'
            f'<section class="mkcard mk"><div class="bh">{tx("light")}</div><div class="mklight" style="--pc:{COLV[ph]}"><b class="pill">{ACT[ph][i]}</b>'
            f'<span style="font-weight:700">{PHASE[ph][i]} · {tx("since")} {_day(a["since"], lang)}</span></div><p style="margin:10px 0 0">{sent}</p>'
            f'<div class="mkstats">{stats}</div></section>'
            f'<section class="mkcard mk"><div class="bh">{tx("chart")}</div>{_chart(a)}</section>'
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
