# MarketLights home redesign (Dec 2026): today's lights card, market cards with category frames,
# economy and tool cards, and a phone tab bar. Colour of every light = direction of the price.
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
IC = os.path.join(HERE, "icons")
LI = {"en": 0, "es": 1, "fr": 2}

def _svg(name, size, color=None):
    from icons_data import ICONS
    s = ICONS[name]
    s = re.sub(r"<\?xml[^>]*>", "", s)
    s = re.sub(r"<svg ", f'<svg width="{size}" height="{size}" aria-hidden="true" ', s, count=1)
    return s.replace("currentColor", color) if color else s

def _fi(n, size, color): return _svg(n + "-fill", size, color)

CAT = {"crypto": "#A855F7", "stocks": "#38BDF8", "metals": "#F5C542", "energy": "#2DD4BF",
       "econ": "linear-gradient(135deg,#f1f5f9,#64748b 45%,#e2e8f0 70%,#475569)", "tools": "#F472B6"}
CATN = {"crypto": ("Crypto", "Cripto", "Crypto"), "stocks": ("US stocks", "Bolsa EE. UU.", "Actions US"),
        "metals": ("Precious metals", "Metales preciosos", "Métaux précieux"), "energy": ("Energy", "Energía", "Énergie"),
        "econ": ("Economy", "Economía", "Économie"), "tools": ("Free tools", "Herramientas gratis", "Outils gratuits")}
T = {"today": ("Today's market lights", "Las luces del mercado hoy", "Les feux du marché aujourd'hui"),
     "rising": ("Rising", "Subiendo", "En hausse"), "side": ("Sideways", "Lateral", "Stable"), "falling": ("Falling", "Cayendo", "En baisse"),
     "d30": ("30 days", "30 días", "30 jours"), "d7": ("7 days", "7 días", "7 jours"),
     "cl": ("Close", "Cierre", "Clôture"),
     "bottom": ("Oversold · possible bottom", "Sobrevendido · posible suelo", "Survendu · creux possible"),
     "hot": ("Overheated", "Sobrecalentado", "Surchauffe"),
     "legend": ("Frame = type of market · Colour = today's direction", "Marco = tipo de mercado · Color = dirección de hoy", "Cadre = type de marché · Couleur = direction du jour"),
     "pic": ("Today's picture", "La imagen de hoy", "L'image du jour"),
     "markets": ("Markets", "Mercados", "Marchés"), "tab_today": ("Today", "Hoy", "Aujourd'hui"), "tab_tools": ("Tools", "Herram.", "Outils"),
     "tab_guides": ("Guides", "Guías", "Guides"), "tab_more": ("More", "Más", "Plus"), "tour": ("Take the tour", "Hacer el recorrido", "Visite guidée"),
     "lang": ("Language", "Idioma", "Langue"), "close": ("Close", "Cerrar", "Fermer")}

def tr(k, lang): return T[k][LI[lang]]

FLAG = ('<svg width="48" height="48" viewBox="0 0 44 44" aria-hidden="true"><defs><clipPath id="usfc"><circle cx="22" cy="22" r="22"/></clipPath></defs><g clip-path="url(#usfc)">'
        + "".join(f'<rect y="{i*44/7:.2f}" width="44" height="{44/14+0.1:.2f}" fill="#c8102e"/><rect y="{i*44/7+44/14:.2f}" width="44" height="{44/14+0.1:.2f}" fill="#fff"/>' for i in range(7))
        + '<rect width="22" height="22" fill="#1f3b8f"/></g></svg>')

def _stack(k, c1, c2, c3, edge):
    def coin(y):
        return (f'<ellipse cx="24" cy="{y+5}" rx="17" ry="6" fill="{c3}"/><rect x="7" y="{y-1}" width="34" height="6" fill="{c3}"/>'
                f'<ellipse cx="24" cy="{y-1}" rx="17" ry="6" fill="url(#cg{k})" stroke="{edge}" stroke-width="1"/>'
                f'<ellipse cx="24" cy="{y-1}" rx="11" ry="3.6" fill="none" stroke="{edge}" stroke-opacity=".55" stroke-width="1.2"/>')
    return (f'<svg width="48" height="48" viewBox="0 0 48 48" aria-hidden="true"><defs><linearGradient id="cg{k}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>' + coin(34) + coin(25) + coin(16) + "</svg>")

def _disc(inner, bg): return f'<span class="hlg" style="background:{bg}">{inner}</span>'

def logo(tick):
    if tick in ("BTC", "ETH", "SOL"): return f'<span class="hlg">{_svg(tick.lower(), 48)}</span>'
    if tick in ("SPX", "NDQ", "DJI"): return f'<span class="hlg">{FLAG}</span>'
    if tick == "PAXG": return _disc(_stack("au", "#fff1a8", "#d9a514", "#9c7408", "#7a5a05"), "#2a2410")
    if tick == "XAG": return _disc(_stack("ag", "#ffffff", "#b9c0c7", "#7d858d", "#5d646b"), "#22262b")
    if tick == "XPT": return _disc(_stack("pt", "#eef4f8", "#8fa3b3", "#5f7383", "#46586a"), "#1f252b")
    if tick == "XPD": return _disc(_stack("pd", "#e9e4dc", "#9a9184", "#6d655a", "#544d44"), "#25221e")
    if tick == "BRENT": return _disc(_fi("drop", 30, "#1b1b1b"), "#c9d3d8")
    if tick == "WTI": return _disc(_fi("drop", 30, "#e8eef0"), "#24323a")
    if tick == "NGAS": return _disc(_fi("flame", 30, "#ffa13d"), "#2e2414")
    return _disc("", "#333")

SHOWT = {"PAXG": "XAU", "NDQ": "NDX", "NGAS": "NG"}
LINK = {}  # every card opens its full detail box (#tick) on the home page
NAMES = {"Brent Oil": ("Brent oil", "Petróleo Brent", "Pétrole Brent"), "WTI Oil": ("WTI oil", "Petróleo WTI", "Pétrole WTI"),
         "Natural Gas": ("Natural gas", "Gas natural", "Gaz naturel"), "Gold": ("Gold", "Oro", "Or"), "Silver": ("Silver", "Plata", "Argent"),
         "Platinum": ("Platinum", "Platino", "Platine"), "Palladium": ("Palladium", "Paladio", "Palladium")}

def direction(a):
    """Colour = direction. Uses the light's phase, so the card always agrees with the rest of the site."""
    ph = a.get("phase")
    if ph in ("Falling", "Bottoming"): return "falling"
    if ph == "Rising": return "rising"
    if ph == "Overheated": return "rising"
    return "side"

DCOL = {"rising": ("#3ddc84", "rgba(61,220,132,.15)"), "side": ("#ffb020", "rgba(255,176,32,.15)"), "falling": ("#ff5c6a", "rgba(255,92,106,.15)")}

def _price(a):
    p = a.get("price") or 0
    u = "" if a.get("unit") == "pts" or a["tick"] in ("SPX", "NDQ", "DJI") else "$"
    # same rule as the cards and charts (money() in template.html): 0 decimals from 1,000, 2 from 10, else 3
    return u + (f"{p:,.0f}" if p >= 1000 else f"{p:,.2f}" if p >= 10 else f"{p:,.3f}")

RING = {"BTC": "#f7931a", "ETH": "#7f9cff", "SOL": "#b98aff", "PAXG": "#ffd24a", "XAG": "#e3e7ee", "XPT": "#6fe6d8", "XPD": "#ff7ac8",
        "SPX": "#3d7bff", "NDQ": "#22c1dc", "DJI": "#5ee07a", "BRENT": "#ff5a3c", "WTI": "#c98a3a", "NGAS": "#4fd1ff"}
MON = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec", "es": "ene feb mar abr may jun jul ago sep oct nov dic", "fr": "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc."}
def _cl(a, lang):
    d = a.get("date") or ""
    try:
        y, m, dd = d.split("-"); return f'{tr("cl", lang)} · {int(dd)} {MON[lang].split()[int(m) - 1]}'
    except Exception:
        return tr("cl", lang)
def _pp(a, small=False):
    return f'<span class="ppx{" s" if small else ""}" style="--rc:{RING.get(a["tick"], "#9aa0a6")}">{_price(a)}</span>'

def card(a, lang, pre):
    d = direction(a); col, bg = DCOL[d]
    c30 = (a.get("chg30") or 0) * 100; c7 = (a.get("chg7") or 0) * 100
    tag = tr("bottom", lang) if a.get("phase") == "Bottoming" else tr("hot", lang) if a.get("phase") == "Overheated" else ""
    nm = NAMES.get(a["name"], (a["name"],) * 3)[LI[lang]]
    href = LINK.get(a["tick"], "#" + a["tick"].lower())
    href = (pre + href) if href.startswith("/") else href
    ar = lambda v: "▲" if v > 0 else "▼" if v < 0 else "■"
    c7c = "#3ddc84" if c7 > 0.5 else "#ff5c6a" if c7 < -0.5 else "#c9cfd8"
    return (f'<a class="mcard" href="{href}" data-tick="{a["tick"].lower()}" style="--cc:{CAT[a["section"]]}"><span class="mh">{logo(a["tick"])}<span><b>{nm}</b><small>{SHOWT.get(a["tick"], a["tick"])}</small></span></span>'
            f'<span class="mcl">{_cl(a, lang)}</span><span class="mp">{_pp(a)}</span>'
            f'<span class="mc" style="color:{col}">{ar(c30)} {abs(c30):.1f}% <em>{tr("d30", lang)}</em></span>'
            f'<span class="m7" style="color:{c7c}">{ar(c7)} {abs(c7):.1f}% <em>{tr("d7", lang)}</em></span>'
            f'<span class="mpill" style="color:{col};background:{bg}">● {tr(d, lang)}</span>'
            + (f'<span class="mtag">{tag}</span>' if tag else "")
            + '</a>')

def _tile(bg, inner): return f'<svg width="56" height="56" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="{bg}"/>{inner}</svg>'
def _coin(cx, cy, r, c1, c2, t, tc):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c2}"/><circle cx="{cx}" cy="{cy-1.5}" r="{r}" fill="{c1}"/>'
            f'<text x="{cx}" y="{cy+r*0.38:.1f}" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="{r*1.15:.1f}" fill="{tc}">{t}</text>')
def _place(svg, x, y, size): return re.sub(r"<svg ", f'<svg x="{x}" y="{y}" ', re.sub(r'width="\d+" height="\d+"', f'width="{size}" height="{size}"', svg, count=1), count=1)

def econ_cards(lang, pre):
    L = LI[lang]
    items = [("#dollarbox", _tile("#0f2a1b", _coin(32, 32, 22, "#3ddc84", "#1f8a52", "$", "#06351c")), ("US dollar", "Dólar", "Dollar US"), ("Is the $ strong or weak?", "¿El $ está fuerte o débil?", "Le $ est-il fort ou faible ?")),
             ("#ratebox", _tile("#22173d", _place(_fi("percent", 44, "#c4b5fd"), 10, 10, 44)), ("Interest rates", "Tipos de interés", "Taux d'intérêt"), ("What money costs today", "Lo que cuesta el dinero hoy", "Le prix de l'argent aujourd'hui")),
             ("#recwrap", _tile("#2d1416", _place(_fi("trend-down", 46, "#ff6b6b"), 9, 9, 46)), ("Recession risk", "Riesgo de recesión", "Risque de récession"), ("The warning signs", "Las señales de alarma", "Les signaux d'alerte")),
             ("#debtbox", _tile("#16213a", _place(_fi("bank", 42, "#e5e7eb"), 11, 10, 42)), ("US debt", "Deuda de EE. UU.", "Dette US"), ("How big, how fast", "Cuánta y a qué ritmo", "Combien, et à quel rythme")),
             ("#liqbox", _tile("#0d2a33", _place(_fi("waves", 46, "#4dd0e1"), 9, 9, 46)), ("Liquidity", "Liquidez", "Liquidité"), ("Money in the system", "Dinero en el sistema", "L'argent dans le système"))]
    return "".join(f'<a class="scard" href="{h}" style="--cc:{CAT["econ"]}">{ic}<b>{n[L]}</b><small>{d[L]}</small></a>' for h, ic, n, d in items)

def tool_cards(lang, pre):
    L = LI[lang]
    rain = "".join(f'<path d="M{10+i*4} 46 a{22-i*4} {22-i*4} 0 0 1 {44-i*8} 0" fill="none" stroke="{c}" stroke-width="4"/>' for i, c in enumerate(["#ff4d4d", "#ff9f1a", "#ffd93b", "#3ddc84", "#3b82f6"]))
    btc = lambda s, x, y: _place(_svg("btc", s), x, y, s)
    tl = '<rect x="40" y="26" width="18" height="34" rx="6" fill="#111" stroke="#fff" stroke-width="1.5"/><circle cx="49" cy="33" r="4" fill="#ff4d5e"/><circle cx="49" cy="43" r="4" fill="#ffb020"/><circle cx="49" cy="53" r="4" fill="#3ddc84"/>'
    cal = '<rect x="34" y="34" width="26" height="24" rx="4" fill="#fff"/><rect x="34" y="34" width="26" height="8" rx="3" fill="#ef4444"/><text x="47" y="55" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="12" fill="#111">1st</text>'
    bar = ('<defs><linearGradient id="gbar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a0"/><stop offset="1" stop-color="#c9930e"/></linearGradient></defs>'
           '<path d="M10 46 L19 28 H45 L54 46 Z" fill="url(#gbar)" stroke="#8a6508" stroke-width="1.2"/><path d="M19 28 L23 21 H41 L45 28 Z" fill="#ffe98f" stroke="#8a6508" stroke-width="1.2"/>'
           '<text x="32" y="42" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="11" fill="#5a3d00">1 g</text>')
    kg = ('<text x="32" y="28" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="16" fill="#fff">kg</text>'
          '<text x="32" y="52" text-anchor="middle" font-family="Inter,Arial" font-weight="900" font-size="16" fill="#E8C25A">lb</text><path d="M14 36 h36 M44 32 l6 4 -6 4" stroke="#9aa3b2" stroke-width="2.5" fill="none"/>')
    sbar = bar.replace('gbar', 'sbar').replace('#fff0a0', '#ffffff').replace('#c9930e', '#8e99a8').replace('#8a6508', '#5b6573').replace('#ffe98f', '#e8edf3').replace('#5a3d00', '#2b323c')
    items = [("/bitcoin-dca-calculator/", _tile("#2a1d0b", btc(36, 6, 6) + cal), ("DCA calculator", "Calculadora DCA", "Calculateur DCA"), ("Buy a little every month", "Compra un poco cada mes", "Acheter un peu chaque mois")),
             ("/crypto-profit-calculator/", _tile("#0f2a1b", _place(_fi("chart-line-up", 44, "#3ddc84"), 10, 10, 44)), ("Profit calculator", "Calculadora de ganancias", "Calculateur de profit"), ("Did I win or lose?", "¿Gané o perdí?", "Gagné ou perdu ?")),
             ("/bitcoin-rainbow-chart/", _tile("#1a1d2b", rain + btc(18, 23, 34)), ("Rainbow chart", "Gráfico arcoíris", "Graphique arc-en-ciel"), ("Is Bitcoin cheap or dear?", "¿Bitcoin está barato o caro?", "Bitcoin est-il cher ?")),
             ("/bitcoin-signal-today/", _tile("#2a1d0b", btc(38, 4, 4) + tl), ("Bitcoin signal", "Señal de Bitcoin", "Signal Bitcoin"), ("Today's buy / wait light", "La luz de hoy: comprar o esperar", "Le feu du jour : acheter ou attendre")),
             ("/currency-converter/", _tile("#12233a", _coin(25, 30, 15, "#3ddc84", "#1f8a52", "$", "#06351c") + _coin(40, 38, 15, "#60a5fa", "#2563eb", "€", "#0b2a66")), ("Currency converter", "Conversor de divisas", "Convertisseur de devises"), ("$ € £ and 160 more", "$ € £ y 160 más", "$ € £ et 160 autres")),
             ("/gold-price-per-gram/", _tile("#2a2410", bar), ("Gold per gram", "Oro por gramo", "Or au gramme"), ("Price of 1 g of gold", "Precio de 1 g de oro", "Prix d'1 g d'or")),
             ("/zakat-calculator/", _tile("#0f2a22", _place(_fi("hand-coins", 46, "#5fd3a6"), 9, 9, 46)), ("Zakat calculator", "Calculadora de zakat", "Calculateur de zakat"), ("2.5% on gold and savings", "2,5 % sobre oro y ahorros", "2,5 % sur l'or et l'épargne")),
             ("/convert/", _tile("#1f2430", kg), ("Unit converter", "Conversor de unidades", "Convertisseur d'unités"), ("kg ⇄ lb, cm ⇄ in and more", "kg ⇄ lb, cm ⇄ in y más", "kg ⇄ lb, cm ⇄ in et plus")),
             ("/silver-price-per-gram/", _tile("#20252d", sbar), ("Silver per gram", "Plata por gramo", "Argent au gramme"), ("Price of 1 g of silver", "Precio de 1 g de plata", "Prix d'1 g d'argent")),
             ("/troy-ounce-to-grams/", _tile("#2a2410", _place(_fi("scales", 44, "#F5C542"), 10, 10, 44)), ("Troy ounce to grams", "Onza troy a gramos", "Once troy en grammes"), ("1 oz t = 31.1 g", "1 oz t = 31,1 g", "1 oz t = 31,1 g")),
             ("/kg-to-lbs/", _tile("#1f2430", _place(_fi("barbell", 44, "#c3cad4"), 10, 10, 44)), ("Kg to lbs", "Kg a libras", "Kg en livres"), ("Body weight and more", "Peso corporal y más", "Poids et plus")),
             ("/percentage-calculator/", _tile("#2a1530", _place(_fi("percent", 44, "#e58cf5"), 10, 10, 44)), ("Percentage calculator", "Calculadora de porcentajes", "Calculateur de pourcentage"), ("% of, % change, % off", "% de, % de cambio, descuento", "% de, variation, remise")),
             ("/rule-of-three-calculator/", _tile("#12233a", _place(_fi("equals", 44, "#7cb8ff"), 10, 10, 44)), ("Rule of three", "Regla de tres", "Règle de trois"), ("If A is B, then C is?", "Si A es B, ¿C es?", "Si A vaut B, C vaut ?")),
             ("/compare/", _tile("#0f2530", _place(_fi("chart-bar", 44, "#38BDF8"), 10, 10, 44)), ("Compare markets", "Comparar mercados", "Comparer les marchés"), ("Which one did best?", "¿Cuál fue mejor?", "Lequel a fait mieux ?")),
             ("/track-record/", _tile("#0f2a1b", _place(_fi("seal-check", 44, "#3ddc84"), 10, 10, 44)), ("Track record", "Historial", "Historique"), ("How right were our lights?", "¿Acertaron nuestras luces?", "Nos feux avaient-ils raison ?")),
             ("/widget/", _tile("#1f2430", _place(_fi("code", 44, "#ffd24a"), 10, 10, 44)), ("Free widget", "Widget gratis", "Widget gratuit"), ("Put the lights on your site", "Pon las luces en tu web", "Les feux sur votre site")),
             ("https://sovereigncheck.com" + ("/" if lang == "en" else "/" + lang + "/"), '<svg width="56" height="56" viewBox="0 0 64 64" aria-hidden="true"><image href="/sc-logo.png" width="64" height="64"/></svg>', ("Sovereign Check", "Sovereign Check", "Sovereign Check"), ("How free are you, really?", "¿Cuán libre eres de verdad?", "Êtes-vous vraiment libre\u00a0?"))]
    return "".join(f'<a class="scard" href="{h if h.startswith('http') else pre + h}" style="--cc:{CAT["tools"]}">{ic}<b>{n[L]}</b><small>{d[L]}</small></a>' for h, ic, n, d in items)

CSS = """<style>
.hm{margin-top:18px}
.hm h2.hs{font:700 30px "Barlow Semi Condensed",Inter,sans-serif;margin:26px 2px 12px;display:flex;align-items:center;gap:9px;text-transform:none;letter-spacing:0}
.hm h2.hs i{display:inline-block;width:14px;height:14px;border-radius:4px;background:var(--cc)}
.hm .lgd{font:600 17px Inter,sans-serif;color:#dde2e9;margin:-4px 2px 12px}
.tcard{background:#181b21;border:2.5px solid #2c3039;border-radius:22px;padding:18px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"th tsh";gap:10px 26px;align-items:end}
.tcard .th{grid-area:th}.tcard .tlist{grid-area:tp}.tcard .tsh{grid-area:tsh}
.tlist{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 10px}
.trow{display:grid;grid-template-columns:16px minmax(0,1fr) auto;gap:10px;align-items:center;background:#111317;border:2.5px solid #2c3039;border-radius:14px;padding:10px 12px;text-decoration:none;color:#fff}
.trow i{width:16px;height:16px;border-radius:50%}.trow b{display:block;font:800 18px Inter,sans-serif}.trow small{display:block;font:700 14.5px Inter,sans-serif;margin-top:2px}
.trow .tv{text-align:right}.trow .tv b{font-variant-numeric:tabular-nums}
html body .tsh{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:6px;padding:10px 16px;border:2.5px solid #ffd24a;border-radius:999px;background:rgba(255,210,74,.07);width:max-content;max-width:100%}html body .tsh span{font:800 17px Inter,sans-serif;color:#ffd24a;margin-right:4px}@media(max-width:560px){html body .tsh{border-radius:22px;justify-content:center;width:auto}html body .tsh span{width:100%;text-align:center;margin:0}}
html body .shi{width:48px!important;height:48px!important;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:#262a32;color:#fff!important;border:0;cursor:pointer;text-decoration:none;transition:transform .15s,filter .15s}html body .shi.s-wa{background:#25D366!important}html body .shi.s-fb{background:#1877F2!important}html body .shi.s-x{background:#000!important;box-shadow:inset 0 0 0 1.5px #5b616b}html body .shi.s-tg{background:#229ED9!important}html body .shi.s-ig{background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fd5949 45%,#d6249f 60%,#285AEB 90%)!important}html body .shi.s-cp{background:#3a3f4a!important}
html body .shi:hover{transform:scale(1.08);filter:brightness(1.1)}html body .shi.ok{box-shadow:0 0 0 3px #ffd24a}@media(max-width:560px){html body .tsh{gap:7px;padding:10px 8px}html body .tsh .shi{width:42px!important;height:42px!important}}@media(max-width:380px){html body .tsh{gap:5px}html body .tsh .shi{width:38px!important;height:38px!important}}
.tcard .sharebar{display:none!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px!important;margin:0!important}
.tcard .sharebar>span{grid-column:1/-1;font-size:15px!important}
.tcard .sharebar a,.tcard .sharebar button{justify-content:center;font-size:14px!important;padding:9px 6px!important;min-height:42px}
.tcard .sharebar>*:last-child{grid-column:span 2}.tcard .sharebar svg{width:18px!important;height:18px!important;flex:none}
.tcard h2{font:700 34px/1.15 "Barlow Semi Condensed",Inter,sans-serif;margin:0;color:#ffd24a;text-transform:none;letter-spacing:0}
.tcard .td{color:#c3cad4;font:700 18px Inter,sans-serif;margin:4px 0 14px}
.tcard .cnt{display:flex;flex-direction:column;gap:8px}.tcard .cnt .cntl{margin-bottom:2px}
.crow{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;align-items:center;background:#111317;border:2.5px solid #2c3039;border-left:4px solid var(--vc);border-radius:12px;padding:10px 12px}
.cpill{font:800 17px Inter,sans-serif;color:var(--vc);white-space:nowrap}
.cnames{font:700 16px/1.45 Inter,sans-serif;color:#eef0f2}.cnames a{color:#eef0f2;text-decoration:none;border-bottom:1px dotted #5b6270}.cnames small{display:block;font-size:15px;color:var(--vc);font-weight:700;margin-top:2px}.cnames i{color:#9aa3b2;font-style:normal}
@media(max-width:600px){.crow{grid-template-columns:1fr;gap:4px}}
.tcard img{width:100%;height:auto;border-radius:14px;border:2.5px solid #2c3039;display:block}
.tcard .sharebar{border-top:0;padding-top:0;margin-top:14px}
.mgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.mcard,.scard{display:flex;flex-direction:column;background:#181b21;border:3px solid transparent;border-radius:20px;padding:14px;text-decoration:none;color:var(--ink,#fff);
 background:linear-gradient(#181b21,#181b21) padding-box,var(--cc) border-box;transition:transform .12s}
.mcard:hover,.scard:hover{transform:translateY(-2px)}
.mh{display:flex;align-items:center;gap:11px}.mh b{display:block;font:800 18px Inter,sans-serif;line-height:1.15}.mh small{color:#9aa3b2;font:700 13.5px Inter,sans-serif}
.hlg{width:48px;height:48px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;flex:none;overflow:hidden}
.mp{font:800 26px Inter,sans-serif;margin:4px 0 6px;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.mcl{margin-top:13px;font:800 13px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#9aa3b2}
.ppx{display:inline-block;background:#fff;color:#111418;border:5px solid var(--rc,#9aa0a6);border-radius:999px;padding:2px 14px;font:700 21px/1.2 Inter,sans-serif;font-variant-numeric:tabular-nums;white-space:nowrap}
.ppx.s{border-width:3px;padding:1px 10px;font-size:16px}
.mc{font:800 16px Inter,sans-serif}.m7{font:700 14px Inter,sans-serif;margin-top:2px}.mc em,.m7 em{font-style:normal;color:#9aa3b2;font-weight:600}
.mpill{align-self:flex-start;margin-top:10px;font:800 14px Inter,sans-serif;border-radius:999px;padding:5px 11px}
.mtag{font:600 13.5px Inter,sans-serif;color:#c9cfd8;margin-top:7px}
.scard{gap:6px;padding:16px 14px}.scard svg{margin-bottom:6px}.scard b{font:800 17.5px Inter,sans-serif;line-height:1.2}.scard small{font:600 14.5px Inter,sans-serif;color:#b9c1cc;line-height:1.3}
body.home #toolbar,body.home #qpick,body.home #board,body.home .boardhint,body.home .boardleg{display:none!important}
.verd{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 10px;margin:2px 0 14px}.vline{display:flex;align-items:center;gap:10px;background:#111317;border:2.5px solid #2c3039;border-left:4px solid var(--vc);border-radius:12px;padding:10px 12px;min-width:0}.vline i{width:12px;height:12px;border-radius:50%;background:var(--vc);flex:none}.vline b{font:800 17px Inter,sans-serif;color:#fff}.vline em{font:700 16px Inter,sans-serif;font-style:normal;color:var(--vc);margin-left:auto;text-align:right}
@media(max-width:600px){.verd{grid-template-columns:1fr}}
.curtoast{position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:9999;background:#F5C542;color:#14161a;font:800 17px Inter,sans-serif;padding:12px 18px;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.5)}
.mltop{margin:18px 0 8px}.mltop .notebox{display:none!important}.mltop .key{margin:0 0 14px!important}.mltop .kguide{margin:-4px 0 12px;text-align:center}.mltop .infobar{margin-top:0}
@media(max-width:760px){.mltop .infobar{grid-template-columns:1fr!important;gap:10px!important}
 .mltop .key{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}
 .mltop .kb{flex-direction:column;justify-content:center;text-align:center;gap:6px;padding:10px 6px!important}.mltop .kb>span>span{display:none}.mltop .kb strong{font-size:14px;line-height:1.2}
 .mltop .bigcal,.mltop .minis,.mltop .infobar .box>.mini2{display:none!important}
 .mltop .update{font-size:20px!important}.mltop .notebox h1{font-size:26px!important}}
.topnav a{border:0!important;background:transparent!important;text-transform:none!important;letter-spacing:0!important;font:800 20px Inter,sans-serif!important;padding:6px 7px!important}
.topnav a:hover,.topnav a.on{color:#ffd24a!important}
@media(max-width:980px){.mgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:760px){.mgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.tcard{grid-template-columns:minmax(0,1fr);grid-template-areas:"th" "tsh";padding:16px}
 .tlist{grid-template-columns:minmax(0,1fr)}.trow b{font-size:17.5px}
 .tcard h2{font-size:26px}.tcard .td{margin-bottom:10px}
 .mcard,.scard{padding:12px}.mp{font-size:23px;margin-top:11px}.mh b{font-size:16.5px}.mh{gap:9px}.hlg{width:44px;height:44px}.hlg svg{width:44px;height:44px}
 .hm h2.hs{font-size:24px;margin-top:22px}}
</style>"""

def _rows(A, lang, pre):
    out = []
    for a in A:
        d = direction(a); col = DCOL[d][0]; c30 = (a.get("chg30") or 0) * 100
        nm = NAMES.get(a["name"], (a["name"],) * 3)[LI[lang]]
        st = tr("bottom", lang).split(" · ")[-1].capitalize() if a.get("phase") == "Bottoming" else tr(d, lang)
        href = LINK.get(a["tick"], "#" + a["tick"].lower()); href = (pre + href) if href.startswith("/") else href
        out.append(f'<a class="trow" href="{href}"><i style="background:{col}"></i><span class="tn"><b>{nm}</b><small style="color:{col}">{st}</small></span>'
                   f'<span class="tv"><b>{_pp(a, True)}</b><small style="color:{col}">{"▲" if c30 > 0 else "▼"} {abs(c30):.1f}% · {tr("d30", lang)}</small></span></a>')
    return "".join(out)

PIC = {"en": ("Today's picture", "Download today's picture", "Every market in one image. Save it or share it."),
       "es": ("Imagen del día", "Descargar la imagen del día", "Todos los mercados en una imagen. Guárdala o compártela."),
       "fr": ("Image du jour", "Télécharger l'image du jour", "Tous les marchés en une image. Enregistrez-la ou partagez-la.")}
PIC_CSS = """<style>
.mcard .chh{display:flex;align-items:center;gap:6px;margin-top:10px;font:800 15px Inter,sans-serif;color:#ffd24a}
.pcard{display:grid;grid-template-columns:260px minmax(0,1fr);gap:20px;align-items:center;margin:0 0 16px;padding:14px;border-radius:20px;
 background:linear-gradient(135deg,rgba(255,210,74,.16),rgba(255,210,74,.04));border:2px solid #ffd24a;text-decoration:none;color:#fff;scroll-margin-top:20px}
.pcard img{width:260px;height:auto;border-radius:12px;border:2.5px solid #3a3f4a;background:#0f1115}
.pcard b{display:block;font:800 24px/1.2 Inter,sans-serif;color:#ffd24a;margin-bottom:6px}
.pcard small{display:block;font:600 17px/1.4 Inter,sans-serif;color:#dfe3ea;margin-bottom:12px}
.pcard .pbtn{display:inline-flex;align-items:center;gap:10px;background:#ffd24a;color:#15161a;font:800 18px Inter,sans-serif;padding:12px 18px;border-radius:14px}
@media(max-width:520px){.pcard{grid-template-columns:1fr}.pcard img{width:100%;height:auto}.pcard .pbtn{width:100%;justify-content:center}}
</style>"""
def picture_card(lang, pic, date):
    t = PIC[lang]
    return (PIC_CSS + '''''' + f'<a class="pcard" id="picture" href="{pic}?v={date}" download="marketlights-{date}.png">'
            f'<img src="{pic}?v={date}" alt="{t[0]}" loading="lazy"><span><b>{t[0]}</b><small>{t[2]}</small>'
            f'<span class="pbtn">{_fi("download-simple", 22, "currentColor")}{t[1]}</span></span></a>')

SH = {"en": ("Share", "Copy link", "Download picture", "Link copied"), "es": ("Compartir", "Copiar enlace", "Descargar imagen", "Enlace copiado"),
      "fr": ("Partager", "Copier le lien", "Télécharger l'image", "Lien copié")}
FB_SVG = '<svg width="24" height="24" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor"><path d="M232,128a104.16,104.16,0,0,1-91.55,103.26,4,4,0,0,1-4.45-4V152h24a8,8,0,0,0,8-8.53,8.17,8.17,0,0,0-8.25-7.47H136V112a16,16,0,0,1,16-16h16a8,8,0,0,0,8-8.53A8.17,8.17,0,0,0,167.73,80H152a32,32,0,0,0-32,32v24H96a8,8,0,0,0-8,8.53A8.17,8.17,0,0,0,96.27,152H120v75.28a4,4,0,0,1-4.44,4A104.15,104.15,0,0,1,24.07,124.09c2-54,45.74-97.9,99.78-100A104.12,104.12,0,0,1,232,128Z"/></svg>'
IG_SVG = '<svg width="24" height="24" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor"><path d="M176,24H80A56.06,56.06,0,0,0,24,80v96a56.06,56.06,0,0,0,56,56h96a56.06,56.06,0,0,0,56-56V80A56.06,56.06,0,0,0,176,24ZM128,176a48,48,0,1,1,48-48A48.05,48.05,0,0,1,128,176Zm60-96a12,12,0,1,1,12-12A12,12,0,0,1,188,80Zm-28,48a32,32,0,1,1-32-32A32,32,0,0,1,160,128Z"/></svg>'
IGT = {"en": "Link copied. Paste it in Instagram.", "es": "Enlace copiado. Pégalo en Instagram.", "fr": "Lien copié. Collez-le dans Instagram."}


def share_row(lang, u, label=None):
    """Share capsule with brand-coloured buttons: WhatsApp, Facebook, X, Telegram, Instagram, copy link."""
    s = SH[lang]
    from urllib.parse import quote
    q = quote(u)
    b = lambda cls, href, ic, lab: f'<a class="shi {cls}" href="{href}" target="_blank" rel="noopener" aria-label="{lab}" title="{lab}">{ic}</a>'
    ig = (f'<button type="button" class="shi s-ig" aria-label="Instagram" title="Instagram" onclick="var u=\'{u}\';'
          f'if(navigator.share){{navigator.share({{url:u}}).catch(function(){{}})}}else{{navigator.clipboard&&navigator.clipboard.writeText(u);this.title=\'{IGT[lang]}\';this.classList.add(\'ok\');alert(\'{IGT[lang]}\')}}">{IG_SVG}</button>')
    return (f'<div class="tsh"><span>{label or s[0]}</span>'
            + b("s-wa", f"https://wa.me/?text={q}", _fi("whatsapp-logo", 24, "currentColor"), "WhatsApp")
            + b("s-fb", f"https://www.facebook.com/sharer/sharer.php?u={q}", FB_SVG, "Facebook")
            + b("s-x", f"https://x.com/intent/post?url={q}", _fi("x-logo", 22, "currentColor"), "X")
            + b("s-tg", f"https://t.me/share/url?url={q}", _fi("telegram-logo", 24, "currentColor"), "Telegram")
            + ig
            + f'<button type="button" class="shi s-cp" aria-label="{s[1]}" title="{s[1]}" onclick="navigator.clipboard&&navigator.clipboard.writeText(\'{u}\');this.title=\'{s[3]}\';this.classList.add(\'ok\')">{_fi("link", 24, "currentColor")}</button>'
            + '</div>')


def _share(lang, pic, date):
    return share_row(lang, "https://marketlights.net" + ("/" if lang == "en" else f"/{lang}/"))


MON = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec", "es": "ene feb mar abr may jun jul ago sep oct nov dic", "fr": "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc."}
def _date(s, lang):
    try:
        y, m, d = s.split("-"); return f"{int(d)} {MON[lang].split()[int(m)-1]} {y}"
    except Exception: return s


def _card_icons(html):
    return {h: ic for h, ic in re.findall(r'<a class="scard" href="([^"]+)"[^>]*>(<svg.*?</svg>)<b>', html, flags=re.S)}

def cur_js(lang):
    msg = ("All prices are now in", "Todos los precios ahora en", "Tous les prix sont maintenant en")[LI[lang]]
    return ("<script>(function(){function go(){try{if(typeof FX==='undefined'||FX.code==='USD')return;"
            "document.querySelectorAll('.mp').forEach(function(e){if(e.textContent.indexOf('$')>-1)e.textContent=moneyText(e.textContent);});"
            "var d=sessionStorage.getItem('ml_cur_done');if(d){sessionStorage.removeItem('ml_cur_done');"
            "var m=document.getElementById('markets');if(m)setTimeout(function(){m.scrollIntoView({behavior:'smooth'});},300);"
            "var t=document.createElement('div');t.className='curtoast';t.textContent='" + msg + " '+FX.code;document.body.appendChild(t);setTimeout(function(){t.remove();},4500);}}catch(e){}}"
            "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();</script>")


def econ_js():
    import json as _j
    I = _card_icons(econ_cards("en", ""))
    return ("<script>(function(){var I=" + _j.dumps(I) + ";function add(t,k){if(!t||t.querySelector('.ttl-ic'))return;var s=document.createElement('span');s.className='ttl-ic';s.innerHTML=I[k];t.prepend(s)}"
            "function go(){var r=document.querySelectorAll('#rates .rtile');if(r[1]){r[1].id='ratebox';add(r[1].querySelector('.k'),'#ratebox')}"
            "add(document.querySelector('#dollarbox .bh'),'#dollarbox');add(document.querySelector('#recwrap > h3'),'#recwrap');"
            "add(document.querySelector('#debtbox .bh'),'#debtbox');add(document.querySelector('#liqbox .bh'),'#liqbox')}"
            "go();setTimeout(go,1500);if(location.hash){var e=document.querySelector(location.hash);if(e)setTimeout(function(){e.scrollIntoView()},200)}})()</script>")

def logos_js(data):
    import json as _j
    return "<script>window.MLLOGO=" + _j.dumps({t: logo(t) for t in ("BTC","ETH","SOL","SPX","NDQ","DJI","PAXG","XAG","XPT","XPD","BRENT","WTI","NGAS")}) + ";</script>"

def verdict(lang, A):
    """One line per market group, same words and colours as the cards."""
    L = LI[lang]; out = []
    for sec in ("crypto", "stocks", "metals", "energy"):
        g = [a for a in A if a.get("section") == sec]
        if not g: continue
        ds = [direction(a) for a in g]
        d = max(("falling", "side", "rising"), key=lambda k: (ds.count(k), k == "side"))
        lab = tr(d, lang)
        if sum(a.get("phase") == "Bottoming" for a in g) * 2 > len(g): lab += " · " + tr("bottom", lang).split(" · ")[-1]
        elif sum(a.get("phase") == "Overheated" for a in g) * 2 > len(g): lab += " · " + tr("hot", lang).lower()
        c = DCOL[d][0]
        out.append(f'<div class="vline" style="--vc:{c}"><i></i><b>{CATN[sec][L]}</b><em>{lab}</em></div>')
    return '<div class="verd">' + "".join(out) + '</div>'


def block(lang, data, share_bar=""):
    L = LI[lang]; pre = "" if lang == "en" else f"/{lang}"
    A = data["assets"]
    n = {k: sum(1 for a in A if direction(a) == k) for k in ("rising", "side", "falling")}
    pic = "/today.png" if lang == "en" else f"/today-{lang}.png"
    date = data.get("data_date", "")
    def _nm(a):
        return f'<a href="#{a["tick"].lower()}">{NAMES.get(a["name"], (a["name"],) * 3)[L]}</a>'
    none = ("none today", "ninguno hoy", "aucun aujourd'hui")[L]
    def _row(k):
        g = [a for a in A if direction(a) == k]
        names = " · ".join(_nm(a) for a in g) or f"<i>{none}</i>"
        note = ""
        for ph, word in (("Bottoming", tr("bottom", lang)), ("Overheated", tr("hot", lang))):
            b = [a for a in g if a.get("phase") == ph]
            if b:
                who = ("all", "todos", "tous")[L] if len(b) == len(g) and len(g) > 1 else ", ".join(NAMES.get(a["name"], (a["name"],) * 3)[L] for a in b)
                note += f"<small>{who[0].upper() + who[1:]}: {word.lower()}</small>"
        return f'<div class="crow" style="--vc:{DCOL[k][0]};--vb:{DCOL[k][1]}"><span class="cpill">● {len(g)} {tr(k, lang)}</span><span class="cnames">{names}{note}</span></div>'
    cnt = "".join(_row(k) for k in ("rising", "side", "falling"))
    h = [CSS, logos_js(data), '<section class="hm">', picture_card(lang, pic, date), '</section><section class="hm" id="markets">',
         f'<div class="tcard"><div class="th"><h2>{tr("today", lang)}</h2><div class="td">{("Closing prices of ", "Precios al cierre del ", "Prix à la clôture du ")[L]}{_date(date, lang)}</div><div class="cnt"><b class="cntl">{(f"Our {len(A)} markets today:", f"Nuestros {len(A)} mercados hoy:", f"Nos {len(A)} marchés aujourd'hui :")[L]}</b>{cnt}</div></div>'
         f'{_share(lang, pic, date)}</div>',
         f'<p class="lgd" style="margin-top:14px">{tr("legend", lang)}</p>']
    for sec in ("crypto", "stocks", "metals", "energy"):
        cards = "".join(card(a, lang, pre) for a in A if a.get("section") == sec)
        if cards:
            h.append(f'<h2 class="hs" style="--cc:{CAT[sec]}"><i></i>{CATN[sec][L]}</h2><div class="mgrid">{cards}</div>')
    h.append(f'<h2 class="hs" style="--cc:{CAT["econ"]}"><i></i>{CATN["econ"][L]}</h2><div class="mgrid">{econ_cards(lang, pre)}</div>')
    h.append(f'<h2 class="hs" id="tools" style="--cc:{CAT["tools"]}"><i></i>{CATN["tools"][L]}</h2><div class="mgrid">{tool_cards(lang, pre)}</div>')
    h.append("</section><script>document.body.classList.add('home')</script>")
    return "".join(h)

# ---------- phone tab bar on every page ----------
TAB_CSS = """<style>
.tabbar{display:none}
@media(max-width:760px){
 body{padding-bottom:84px}
 #toolbar,.topnav,#qpick{display:none!important}
 .tabbar{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;left:0;right:0;bottom:0;z-index:60;background:rgba(15,17,21,.97);border-top:1px solid #2c3039;
  padding:7px 2px calc(8px + env(safe-area-inset-bottom));backdrop-filter:blur(8px)}
 .tabbar a,.tabbar button{display:flex;flex-direction:column;align-items:center;gap:3px;font:700 14px Inter,sans-serif;color:#aab3c0;text-decoration:none;background:none;border:0;padding:4px 0;cursor:pointer}
 .tabbar .on{color:#ffd24a}
 .msheet{position:fixed;inset:0;z-index:70;background:rgba(0,0,0,.6);display:none}
 .msheet.open{display:block}
 .msheet>div{position:absolute;left:0;right:0;bottom:0;background:#181b21;border-radius:22px 22px 0 0;padding:18px 18px calc(22px + env(safe-area-inset-bottom));max-height:80vh;overflow:auto}
 .msheet a{display:block;font:700 18px Inter,sans-serif;color:#fff;text-decoration:none;padding:13px 4px;border-bottom:1px solid #2c3039}
 .msheet .lg{display:flex;gap:10px;margin-top:14px}.msheet .lg a{border:2px solid #2c3039;border-radius:12px;padding:9px 14px;font-size:16px}
 .msheet .x{float:right;font:800 15px Inter,sans-serif;color:#ffd24a;background:none;border:0}
 .msheet>div>a{border:2.5px solid #3a4048;border-bottom:2.5px solid #3a4048;border-radius:14px;margin:9px 0;padding:12px 16px;font-size:18px}
 .msheet>div>a{display:flex;align-items:center;justify-content:space-between;gap:12px}.msheet>div>a>span{flex:1}.msheet .mic{display:inline-flex;flex:none;font-style:normal;opacity:.95}.msheet .mic svg{width:26px;height:26px;display:block}.msheet img.mlogo{width:34px;height:34px;border-radius:50%;margin:-4px -4px -4px 0}
 .msheet>div>a[href$="#picture"]{border-color:rgb(255,210,74)!important;color:rgb(255,210,74)!important;background:rgba(255,210,74,.10)}
 .msheet>div>a[href$="/news/"]{border-color:rgb(255,210,74)!important;color:rgb(255,210,74)!important;background:rgba(255,210,74,.10)}
 .msheet>div>a[href$="#install"]{border-color:rgb(52,211,122)!important;color:rgb(52,211,122)!important;background:rgba(52,211,122,.10)}
 .msheet>div>a[href$="/compare/"]{border-color:rgb(45,212,191)!important;color:rgb(45,212,191)!important;background:rgba(45,212,191,.10)}
 .msheet>div>a[href$="/track-record/"]{border-color:rgb(129,140,248)!important;color:rgb(129,140,248)!important;background:rgba(129,140,248,.10)}
 .msheet>div>a[href$="/widget/"]{border-color:rgb(251,146,60)!important;color:rgb(251,146,60)!important;background:rgba(251,146,60,.10)}
 .msheet>div>a[href$="/about/"]{border-color:rgb(148,163,184)!important;color:rgb(148,163,184)!important;background:rgba(148,163,184,.10)}
 .msheet>div>a[href$="/contact/"]{border-color:rgb(148,163,184)!important;color:rgb(148,163,184)!important;background:rgba(148,163,184,.10)}
 .msheet>div>a[href$="/privacy/"]{border-color:rgb(148,163,184)!important;color:rgb(148,163,184)!important;background:rgba(148,163,184,.10)}
 .msheet>div>a[href$="/news/"]{background:#ffd24a!important;color:#14161a!important}
 .msheet>div>a[href$="/news/"]::before{content:'';display:inline-block;width:9px;height:9px;border-radius:50%;background:#e5484d;margin-right:9px;vertical-align:2px}
 .msheet>div>a[href*="sovereigncheck.com"]{background:linear-gradient(135deg,#1a1508,#0d0d0d)!important;border-color:#d4af37!important;color:#e8c766!important}
 .msheet>div>b:first-of-type{display:block;margin-bottom:6px}
}
</style>"""

MORE = [("/news/", ("Market news", "Noticias del mercado", "Actualité des marchés"), "newspaper"), ("#install", ("Install the app", "Instalar la app", "Installer l'app"), "device-mobile"), ("/compare/", ("Compare markets", "Comparar mercados", "Comparer les marchés"), "chart-bar"), ("/track-record/", ("Track record", "Historial", "Historique"), "seal-check"),
        ("/widget/", ("Free widget", "Widget gratis", "Widget gratuit"), "code"), ("/about/", ("About", "Quiénes somos", "À propos"), "info"),
        ("/contact/", ("Contact", "Contacto", "Contact"), "envelope-simple"), ("/privacy/", ("Privacy", "Privacidad", "Confidentialité"), "lock-simple")]

def tabbar(lang, path):
    L = LI[lang]; pre = "" if lang == "en" else f"/{lang}"
    home = pre + "/"
    t = lambda ic, lab, href, on=False: f'<a href="{href}"{" class=on" if on else ""}>{_fi(ic, 24, "currentColor")}{lab}</a>'
    is_home = path in ("/", f"/{lang}/")
    more = "".join(f'<a href="{pre + h}"><span>{n[L]}</span><i class="mic">{_fi(ic, 26, "currentColor")}</i></a>' for h, n, ic in MORE) + '<a href="https://sovereigncheck.com' + ("/" if lang == "en" else "/" + lang + "/") + '"><span>Sovereign Check</span><img class="mic mlogo" src="/sc-logo.png" width="34" height="34" alt=""></a>'
    langs = '<div class="lg"><a href="/">English</a><a href="/es/">Español</a><a href="/fr/">Français</a></div>'
    return (TAB_CSS + "<script>try{localStorage.setItem('ml_views',(+localStorage.getItem('ml_views')||0)+1)}catch(e){}</script>" + '<nav class="tabbar" aria-label="Menu">' + t("house", tr("tab_today", lang), home, is_home)
            + t("chart-bar", tr("markets", lang), home + "#markets") + t("wrench", tr("tab_tools", lang), home + "#tools")
            + t("book-open", tr("tab_guides", lang), pre + "/guides/", path.endswith("/guides/"))
            + f'<button type="button" onclick="document.getElementById(\'msheet\').classList.add(\'open\')">{_fi("dots-three-outline", 24, "currentColor")}{tr("tab_more", lang)}</button></nav>'
            + f'<div class="msheet" id="msheet" onclick="if(event.target===this)this.classList.remove(\'open\')"><div><button type="button" class="x" onclick="this.closest(\'.msheet\').classList.remove(\'open\')">{tr("close", lang)}</button>'
            + f'<b style="font:800 20px Inter,sans-serif">MarketLights</b><a href="{home}#picture" style="color:#ffd24a"><span>{PIC[lang][1]}</span><i class="mic">{_fi("image", 26, "currentColor")}</i></a>{more}<b style="display:block;margin-top:16px;font:800 15px Inter,sans-serif;color:#aab3c0">{tr("lang", lang)}</b>{langs}</div></div>')

SKIN = """<style id="mlskin">
html body nav.topnav{gap:10px!important;margin-top:8px}html body nav.topnav a{font:700 16px Inter,sans-serif!important;padding:9px 18px!important;border:2.5px solid #3a4048!important;border-radius:999px!important;background:#1b1f24!important;color:#f2f3f5!important;letter-spacing:0!important;text-transform:none!important}html body nav.topnav a:hover,html body nav.topnav a.on,html body nav.topnav a#navpic{border-color:#ffd24a!important;color:#ffd24a!important}html body nav.topnav a#navpic{border-color:rgb(255,210,74)!important;color:rgb(255,210,74)!important;background:rgba(255,210,74,.10)!important}html body nav.topnav a#navpic:hover{background:rgba(255,210,74,.22)!important}html body nav.topnav a[href$="#crypto"]{border-color:rgb(168,85,247)!important;color:rgb(168,85,247)!important;background:rgba(168,85,247,.10)!important}html body nav.topnav a[href$="#crypto"]:hover{background:rgba(168,85,247,.22)!important}html body nav.topnav a[href$="#stocks"]{border-color:rgb(56,189,248)!important;color:rgb(56,189,248)!important;background:rgba(56,189,248,.10)!important}html body nav.topnav a[href$="#stocks"]:hover{background:rgba(56,189,248,.22)!important}html body nav.topnav a[href$="#commodities"]{border-color:rgb(245,197,66)!important;color:rgb(245,197,66)!important;background:rgba(245,197,66,.10)!important}html body nav.topnav a[href$="#commodities"]:hover{background:rgba(245,197,66,.22)!important}html body nav.topnav a[href$="#rates"]{border-color:rgb(34,197,94)!important;color:rgb(34,197,94)!important;background:rgba(34,197,94,.10)!important}html body nav.topnav a[href$="#rates"]:hover{background:rgba(34,197,94,.22)!important}html body nav.topnav a[href$="#debt"]{border-color:rgb(248,113,113)!important;color:rgb(248,113,113)!important;background:rgba(248,113,113,.10)!important}html body nav.topnav a[href$="#debt"]:hover{background:rgba(248,113,113,.22)!important}html body nav.topnav a[href$="/compare/"]{border-color:rgb(45,212,191)!important;color:rgb(45,212,191)!important;background:rgba(45,212,191,.10)!important}html body nav.topnav a[href$="/compare/"]:hover{background:rgba(45,212,191,.22)!important}html body nav.topnav a[href$="#tools"]{border-color:rgb(251,146,60)!important;color:rgb(251,146,60)!important;background:rgba(251,146,60,.10)!important}html body nav.topnav a[href$="#tools"]:hover{background:rgba(251,146,60,.22)!important}html body nav.topnav a[href$="/guides/"]{border-color:rgb(96,165,250)!important;color:rgb(96,165,250)!important;background:rgba(96,165,250,.10)!important}html body nav.topnav a[href$="/guides/"]:hover{background:rgba(96,165,250,.22)!important}html body nav.topnav a[href$="/about/"]{border-color:rgb(148,163,184)!important;color:rgb(148,163,184)!important;background:rgba(148,163,184,.10)!important}html body nav.topnav a[href$="/about/"]:hover{background:rgba(148,163,184,.22)!important}html body nav.topnav a[href$="/contact/"]{border-color:rgb(148,163,184)!important;color:rgb(148,163,184)!important;background:rgba(148,163,184,.10)!important}html body nav.topnav a[href$="/contact/"]:hover{background:rgba(148,163,184,.22)!important}html body nav.topnav a:is([href="/"],[href="/es/"],[href="/fr/"]){border-color:#eef0f2!important;color:#eef0f2!important;background:rgba(238,240,242,.08)!important}html body #rates h2.mtitle{color:rgb(34,197,94)!important}html body #debt h2.mtitle{color:rgb(248,113,113)!important}html body nav.topnav a#navsc{background:linear-gradient(135deg,#1a1508,#0d0d0d)!important;border-color:#d4af37!important;color:#e8c766!important}html body nav.topnav a#navsc:hover{background:#2a2210!important}.scban{margin:18px 0 6px;padding:20px 22px;border:2.5px solid #d4af37;border-radius:18px;background:linear-gradient(135deg,rgba(212,175,55,.13),rgba(13,13,13,.6));display:grid;gap:14px}.scban-brand{display:flex;align-items:center;gap:12px;margin-bottom:12px;text-decoration:none}.scban-brand img{width:56px;height:56px;border-radius:50%;flex:none}.scban-brand span{font:800 22px Cinzel,Georgia,serif;letter-spacing:.04em;color:#e8c766}.scban-t b{display:block;font:800 24px Inter,sans-serif;color:#e8c766;margin-bottom:6px}.scban-t p{margin:0 0 14px;font:500 16.5px/1.55 Inter,sans-serif;color:#e6e8eb}.scban-btn{display:inline-block;padding:12px 22px;border-radius:999px;background:#d4af37;color:#111!important;font:800 16px Inter,sans-serif;text-decoration:none}.scban-btn:hover{filter:brightness(1.08)}html body .scban .tsh{margin-top:0;border-color:#d4af37;background:rgba(212,175,55,.08)}html body .scban .tsh span{color:#e8c766}@media(max-width:560px){html body .scban{padding:18px 14px}html body .scban .tsh{gap:6px;padding:10px 6px;flex-wrap:nowrap;flex-direction:row}html body .scban .tsh{display:grid;grid-template-columns:repeat(6,auto);justify-content:center}html body .scban .tsh span{grid-column:1/-1}html body .scban .tsh .shi{width:min(42px,calc((100vw - 120px)/6))!important;height:min(42px,calc((100vw - 120px)/6))!important}}html body nav.topnav a#navapp{border-color:#34d37a!important;color:#34d37a!important;background:rgba(52,211,122,.10)!important}@media(display-mode:standalone){html body nav.topnav a#navapp{display:none!important}}html body nav.topnav a#navnews{background:#ffd24a!important;border-color:#ffd24a!important;color:#14161a!important;box-shadow:0 0 0 4px rgba(255,210,74,.2)!important}html body nav.topnav a#navnews::before{content:'';display:inline-block;width:8px;height:8px;border-radius:50%;background:#e5484d;margin-right:8px;vertical-align:1px}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;overflow-x:hidden}body{overflow-x:hidden}
img,svg,iframe,video,canvas,ins,table{max-width:100%}
.ticks span:first-child{transform:none!important}.ticks span:last-child{transform:translateX(-100%)!important}
.zones{display:grid!important;grid-template-columns:auto 1fr auto;gap:6px;margin-top:6px!important}
.zones span{min-width:0;white-space:nowrap;letter-spacing:0!important}.zones span:nth-child(2){text-align:center}.zones span:last-child{text-align:right}
@media(max-width:400px){.tile .zones span{font-size:13px!important}}
.thermo b{font-size:17px!important}.disp{line-height:1.18!important}sup.tm{font-size:.6em}.term,.asset{font-size:max(1em,14px)!important}small{font-size:max(14px,.85em)}.thermo .lab{font-size:15px!important}
.dnum{font-size:clamp(24px,7.6vw,58px)!important;overflow-wrap:anywhere}
@media(max-width:860px){
 .thermo{display:grid!important;grid-template-columns:1fr 1fr;grid-template-areas:"lo hi" "tube tube";row-gap:30px;align-items:start;padding:14px 14px 24px!important}
 .thermo>div:first-child{grid-area:lo;text-align:left}.thermo>div:last-child{grid-area:hi;text-align:right}
 .thermo>.tube{grid-area:tube;width:100%!important}
}
@media(max-width:760px){.fcalc-btn{bottom:calc(84px + env(safe-area-inset-bottom))!important}.fcalc{bottom:calc(140px + env(safe-area-inset-bottom))!important}.tabbar a,.tabbar button{font-size:13px!important}}
.coin.coinx{background:none!important;overflow:visible}.coin.coinx .hlg{width:100%!important;height:100%!important}.coin.coinx svg{width:100%!important;height:100%!important}
.ttl-ic{display:inline-flex;vertical-align:middle;width:34px;height:34px;margin-right:10px;flex:none}.ttl-ic svg{width:100%!important;height:100%!important;display:block}.ttl-ic.big{width:52px;height:52px;margin-right:14px}
.cntl{display:block;width:100%;font:800 18px Inter,sans-serif;color:#f2f3f5;margin:6px 0 2px}
html:not(.ads-preview) body:not(.ads-preview) .adwrap:not(:has(ins[data-ad-status="filled"])){display:none!important}
.mkstats small{font-size:15px!important;color:#eef0f2!important;font-weight:800!important}
.dtile .k,.rtile .k,.tile .k,.bh:not(.l2),html body .mood .lbl.bh,html body .chip .lbl.bh{font-size:17px!important}

#toolbar,#qpick{display:none!important}
.subnav{gap:6px 18px!important;margin:0 0 18px!important}
.subnav span{font:800 13px Inter,sans-serif!important;color:#9aa3b2!important}
.subnav a{border:0!important;background:none!important;padding:4px 0!important;border-radius:0!important;font:700 16px Inter,sans-serif!important;color:#f2f3f5!important;
 text-decoration:underline!important;text-decoration-color:var(--sc,#e3bb72)!important;text-decoration-thickness:2px!important;text-underline-offset:5px}
.subnav a::after{content:""!important}
.kw,.asset{text-transform:none!important;font-size:1em!important;letter-spacing:0!important;color:var(--kc,var(--ac,#ffd24a))!important}
.kw,.asset,.lab{background:none!important;border:0!important;padding:0!important;color:var(--ac,var(--lc,#fff))!important;font-weight:800!important;box-shadow:none!important}
.lab{color:var(--lc,#fff)!important}
.mhead{flex-direction:column!important;align-items:flex-start!important;gap:10px!important;padding-bottom:16px!important}
.mtitle{font-size:clamp(34px,4.2vw,46px)!important}
.mnote{flex:0 0 auto!important;font:600 20px/1.55 Inter,sans-serif!important;color:#eef1f5!important;margin:0!important;max-width:60em}
#crypto .mtitle{color:#A855F7!important}#stocks .mtitle{color:#38BDF8!important}#commodities .mtitle{color:#F5C542!important}#rates .mtitle,#debt .mtitle{color:#cbd5e1!important}
.topnav{gap:4px 6px!important}
.topnav a{font:800 20px Inter,sans-serif!important;padding:6px 7px!important}
.subnav span{font-size:15px!important}.subnav a{font-size:18px!important}
@media(max-width:760px){.mnote{font-size:18px!important}.mtitle{font-size:34px!important}}
/* one frame thickness everywhere (24 Dec 2026) */
:is(.box,.tile,.thermo,.pcard,.tcard,.crow,.kb,.mini2,.scban,.sig,.mood,.chip,.rtile,.dclock,.dtile,.chead,.gcard,.trow,.mkcard,.mkstats>div,.cotbox,.bigcal,.chartbox,.notebox,.updbox,.topnav a,.big-btn,.seg,.ghead):not(#x#x){border-width:2.5px!important}
</style>"""
TOOLS_LINK = {"en": "Free tools", "es": "Herramientas", "fr": "Outils"}
NEWS_LINK = {"en": "Market news", "es": "Noticias", "fr": "Actualité"}
APP_LINK = {"en": "📲 Install app", "es": "📲 Instalar app", "fr": "📲 Installer l'app"}
SCB = {"en": ("How free are you, really?", "Want more independence from your country, your bank and the system? Sovereign Check shows in 3 minutes how free you are to leave, and where you could go. Free and private: your answers never leave your phone.", "Take the free check →", "Share Sovereign Check"),
       "es": ("¿Cuán libre eres de verdad?", "¿Quieres más independencia de tu país, tu banco y el sistema? Sovereign Check te muestra en 3 minutos cuán libre eres para irte y adónde podrías ir. Gratis y privado: tus respuestas nunca salen de tu teléfono.", "Haz el test gratis →", "Compartir Sovereign Check"),
       "fr": ("Êtes-vous vraiment libre\u00a0?", "Vous voulez plus d'indépendance vis-à-vis de votre pays, de votre banque et du système ? Sovereign Check vous montre en 3 minutes à quel point vous êtes libre de partir, et où aller. Gratuit et privé : vos réponses ne quittent jamais votre téléphone.", "Faire le test gratuit →", "Partager Sovereign Check")}


def sc_banner(lang):
    t = SCB[lang]; u = "https://sovereigncheck.com" + ("/" if lang == "en" else f"/{lang}/")
    return (f'<div class="scban"><div class="scban-t"><a class="scban-brand" href="{u}" target="_blank" rel="noopener"><img src="/sc-logo.png" width="56" height="56" alt="Sovereign Check logo"><span>Sovereign Check</span></a><b>{t[0]}</b><p>{t[1]}</p>'
            f'<a class="scban-btn" href="{u}" target="_blank" rel="noopener">{t[2]}</a></div>'
            + share_row(lang, u, t[3]) + '</div>')

def reorder_home(h):
    """Verdict, colour key, date/time and currency go right after the picture, before the markets."""
    a = h.find('<div class="box notebox"'); b = h.find('<div class="infobar">', a); c = h.find('\n\n  </div>\n</header>', b)
    k = h.find('<div class="key">'); kg = h.find('<p class="kguide">', k); ke = h.find('</p>', kg) + 4
    m = h.find('<section class="hm" id="markets">')
    if min(a, b, c, k, kg, m) < 0 or not (a < b < c < k) or m > a:
        return h
    note, info, key = h[a:b], h[b:c], h[k:ke]
    h = h[:k] + h[ke:]
    h = h[:a] + h[c:]
    t = h.find('<p class="lgd"', m)
    if t < 0:
        return h[:m] + '<div class="mltop">' + note + key + info + '</div>' + h[m:]
    return h[:t] + '<div class="mltop">' + note + key + info + '</div>' + h[t:]


def apply(root):
    dist = os.path.join(root, "dist")
    n = 0
    global TICONS
    TICONS = _card_icons(tool_cards("en", ""))
    TICONS.update({"/bitcoin/": logo("BTC"), "/ethereum/": logo("ETH"), "/sp500/": logo("SPX"), "/gold/": logo("PAXG"), "/oil/": logo("BRENT"), "/silver-price-per-gram/": logo("XAG")})
    try:
        import json as _j
        LJS = logos_js(_j.load(open(os.path.join(dist, "data.json"))))
    except Exception:
        LJS = ""
    for dp, _, fs in os.walk(dist):
        if os.sep + "embed" in dp: continue
        for f in fs:
            if not f.endswith(".html"): continue
            p = os.path.join(dp, f); h = open(p).read()
            if 'class="tabbar"' in h or "</body>" not in h: continue
            rel = "/" + os.path.relpath(dp, dist).replace(os.sep, "/").strip(".").strip("/")
            rel = "/" if rel == "/" else rel + "/"
            lang = rel.split("/")[1] if rel.split("/")[1] in ("es", "fr") else "en"
            h = h.replace("</body>", tabbar(lang, rel) + (econ_js() if rel in ("/", "/es/", "/fr/") else "") + "\n</body>", 1)
            if rel in ("/", "/es/", "/fr/"):
                h = reorder_home(h)
            tk = "/" + "/".join(rel.strip("/").split("/")[1:] if lang != "en" else rel.strip("/").split("/")) + "/"
            if tk in TICONS:
                h = re.sub(r'(<h1[^>]*>)', lambda m: m.group(1) + '<span class="ttl-ic big">' + TICONS[tk] + '</span>', h, count=1)
            h = h.replace("</head>", SKIN + ("" if "window.MLLOGO" in h else LJS) + "</head>", 1)
            pre = "" if lang == "en" else "/" + lang
            gl = f'<a href="{pre}/guides/"'
            for x in ("about", "contact"):
                h = re.sub(r'(<nav class="topnav"[^>]*>.*?)<a href="' + pre + '/' + x + r'/"[^>]*>[^<]*</a>', r'\1', h, count=1, flags=re.S)
            m = re.search(r'<nav class="topnav"[^>]*>', h)
            if m and 'id="navpic"' not in h:
                h = h[:m.end()] + f'<a id="navpic" href="{pre}/#picture">{PIC[lang][0]}</a>' + h[m.end():]
            if 'class="topnav"' in h and gl in h:
                h = h.replace(gl, f'<a href="{pre}/#tools">{TOOLS_LINK[lang]}</a>' + gl, 1)
            if 'class="topnav"' in h and 'id="navnews"' not in h and os.path.isdir(os.path.join(dist, "news")):
                def _addnews(mm):
                    blk = mm.group(0)
                    lnk = f'<a id="navnews" href="{pre}/news/">{NEWS_LINK[lang]}</a>'
                    g = re.search(r'<a [^>]*href="' + pre + r'/guides/"[^>]*>[^<]*</a>', blk)
                    return blk[:g.end()] + lnk + blk[g.end():] if g else blk.replace("</nav>", lnk + "</nav>")
                h = re.sub(r'<nav[^>]*class="topnav"[^>]*>.*?</nav>', _addnews, h, count=1, flags=re.S)
            if 'class="topnav"' in h and 'id="navsc"' not in h:
                scu = "https://sovereigncheck.com" + ("/" if lang == "en" else f"/{lang}/")
                h = re.sub(r'(<nav[^>]*class="topnav"[^>]*>.*?)(</nav>)', lambda mm: mm.group(1) + f'<a id="navsc" href="{scu}" target="_blank" rel="noopener">Sovereign Check ↗</a><a id="navapp" href="#install">{APP_LINK[lang]}</a>' + mm.group(2), h, count=1, flags=re.S)
            if rel in ("/", "/es/", "/fr/") and 'class="scban"' not in h and '<div class="mltop">' in h:
                # order (24 Dec 2026): picture, today's lights, DATE & TIME, then Sovereign Check, then the markets
                i0 = h.find('<div class="mltop">'); i1 = h.find('<p class="lgd"', i0)
                if i1 > 0:
                    h = h[:i1] + sc_banner(lang) + h[i1:]
                else:
                    h = h.replace('<div class="mltop">', sc_banner(lang) + '<div class="mltop">', 1)
            open(p, "w").write(h); n += 1
    print("tab bar added to", n, "pages")
