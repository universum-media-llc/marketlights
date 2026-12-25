"""Daily share picture + share buttons (3 Dec 2026).

Plain words: every update draws a fresh picture "Today's lights" (1200x630) with every market's light,
price and 30-day change, in English, Spanish and French (today.png, today-es.png, today-fr.png).
The homepage gets a row of share buttons (WhatsApp, Telegram, X, copy link, download the picture) and
uses the picture as its preview when the link is shared. People share pictures, not links.
"""
import os
import subprocess
import sys

PHASE = {"Falling": ("Falling", "Cayendo", "En baisse"), "Bottoming": ("Possible bottom", "Posible suelo", "Creux possible"),
         "Consolidating": ("Sideways", "Lateral", "Latéral"), "Rising": ("Rising", "Subiendo", "En hausse"),
         "Overheated": ("Overheated", "Sobrecalentado", "En surchauffe")}
COL = {"Falling": (255, 92, 92), "Overheated": (255, 92, 92), "Bottoming": (255, 92, 92), "Consolidating": (255, 176, 0), "Rising": (52, 211, 122)}
LI = {"en": 0, "es": 1, "fr": 2}
MON = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
       "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"],
       "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]}
TX = {"title": ("Today's market lights", "Los semáforos del mercado hoy", "Les feux du marché aujourd'hui"),
      "d30": ("30 days", "30 días", "30 jours"),
      "foot": ("marketlights.net · free daily lights · not financial advice", "marketlights.net · semáforos diarios gratis · no es asesoramiento financiero",
               "marketlights.net · feux quotidiens gratuits · pas un conseil financier"),
      "share": ("Share today's lights", "Comparte los semáforos de hoy", "Partager les feux du jour"),
      "copy": ("Copy link", "Copiar enlace", "Copier le lien"), "copied": ("Copied", "Copiado", "Copié"),
      "pic": ("Download today's picture", "Descargar la imagen de hoy", "Télécharger l'image du jour"),
      "msg": ("Today's market lights for crypto, stocks, gold and oil, free:", "Los semáforos de hoy para cripto, bolsa, oro y petróleo, gratis:",
              "Les feux du jour pour la crypto, les actions, l'or et le pétrole, gratuit :")}


def _pil():
    try:
        import PIL  # noqa
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow"], check=False)


NAMES = {"Gold": ("Oro", "Or"), "Silver": ("Plata", "Argent"), "Platinum": ("Platino", "Platine"), "Palladium": ("Paladio", "Palladium"), "Brent Oil": ("Petróleo Brent", "Pétrole Brent"), "WTI Oil": ("Petróleo WTI", "Pétrole WTI"),
         "Natural Gas": ("Gas natural", "Gaz naturel")}


def _money(v, unit="usd"):
    n = f"{v:,.0f}" if v >= 100 else f"{v:,.2f}"
    return n if unit == "pts" else "$" + n


def draw(here, data, lang):
    _pil()
    from PIL import Image, ImageDraw, ImageFont
    i = LI[lang]
    fb = os.path.join(here, "share-font-bold.otf"); fr = os.path.join(here, "share-font-regular.otf")
    F = lambda p, s: ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default(s)
    assets = data["assets"]; per = (len(assets) + 1) // 2
    W, H = 1200, 172 + per * 78 + 60
    im = Image.new("RGB", (W, H), (18, 20, 22)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 8], fill=(201, 162, 74))
    # little traffic light logo
    d.rounded_rectangle([48, 40, 148, 86], radius=23, fill=(40, 44, 49), outline=(201, 162, 74), width=3)
    for j, c in enumerate([(255, 92, 92), (255, 176, 0), (52, 211, 122)]):
        d.ellipse([60 + j * 28, 51, 84 + j * 28, 75], fill=c)
    d.text((166, 36), "MarketLights", font=F(fb, 44), fill=(240, 242, 245))
    y, m, dd = data["data_date"].split("-")
    day = ("Close of ", "Cierre del ", "Clôture du ")[i] + f"{int(dd)} {MON[lang][int(m) - 1]} {y}"
    d.text((W - 48, 46), day, font=F(fr, 28), fill=(170, 178, 188), anchor="ra")
    d.text((48, 108), TX["title"][i], font=F(fb, 36), fill=(255, 210, 74))
    colw, top, rowh = (W - 96 - 40) // 2, 172, 78
    for k, a in enumerate(assets):
        cx = 48 + (k // per) * (colw + 40); cy = top + (k % per) * rowh
        c = COL.get(a["phase"], (170, 178, 188))
        d.rounded_rectangle([cx, cy, cx + colw, cy + rowh - 12], radius=14, fill=(30, 33, 37), outline=(58, 63, 70), width=2)
        d.ellipse([cx + 16, cy + 17, cx + 48, cy + 49], fill=c)
        # one colour per market (same as the site, see asset_colors.py / home.py RING)
        mcol = {"BTC": "#f7931a", "ETH": "#7f9cff", "SOL": "#b98aff", "SPX": "#3d7bff", "NDQ": "#22c1dc", "DJI": "#5ee07a", "PAXG": "#ffd24a",
                "XAG": "#dfe4ea", "XPT": "#6fe6d8", "XPD": "#ff7ac8", "BRENT": "#ff5a3c", "WTI": "#c98a3a", "NGAS": "#4fd1ff"}.get(a.get("tick"), "#f0f2f5")
        mcol = tuple(int(mcol[j:j + 2], 16) for j in (1, 3, 5))
        d.text((cx + 64, cy + 12), a["name"] if i == 0 else NAMES.get(a["name"], (a["name"], a["name"]))[i - 1], font=F(fb, 25), fill=mcol)
        d.text((cx + 64, cy + 41), PHASE.get(a["phase"], (a["phase"],) * 3)[i], font=F(fr, 19), fill=c)
        d.text((cx + colw - 16, cy + 12), _money(a["price"], a.get("unit", "usd")), font=F(fb, 24), fill=(240, 242, 245), anchor="ra")
        ch = a.get("chg30") or 0
        d.text((cx + colw - 16, cy + 42), ("+" if ch >= 0 else "−") + f"{abs(ch) * 100:.1f}% · {TX['d30'][i]}", font=F(fr, 18),
               fill=(52, 211, 122) if ch >= 0 else (255, 92, 92), anchor="ra")
    d.text((W // 2, H - 30), TX["foot"][i], font=F(fr, 21), fill=(150, 158, 168), anchor="mm")
    name = "today.png" if lang == "en" else f"today-{lang}.png"
    im.save(os.path.join(here, "dist", name), optimize=True)
    return name


def bar(lang, date):
    i = LI[lang]
    url = "https://marketlights.net/" + ("" if lang == "en" else lang + "/")
    pic = "/today.png" if lang == "en" else f"/today-{lang}.png"
    msg = TX["msg"][i]
    ic = lambda p: f'<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">{p}</svg>'
    wa = ic('<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.8-1.1-4.6-4-4.8-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.2.1.6-.1 1.1z"/>')
    tg = ic('<path d="M21.9 4.3 18.7 19.4c-.2 1-.9 1.3-1.7.8l-4.8-3.5-2.3 2.2c-.3.3-.5.5-1 .5l.3-4.9 8.9-8c.4-.3-.1-.5-.6-.2L6.5 13.2 1.8 11.7c-1-.3-1-1 .2-1.5l18.5-7.1c.9-.3 1.6.2 1.4 1.2z"/>')
    xx = ic('<path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.2-8.3L1.8 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/>')
    from urllib.parse import quote
    t = quote(msg + " " + url)
    css = ("<style>.sharebar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:14px;padding-top:12px;border-top:1px solid var(--gl,#3a3f46)}"
           ".sharebar>span{font:800 14px Inter,sans-serif;color:#ffd24a;margin-right:4px}"
           ".sharebar a,.sharebar button{display:inline-flex;align-items:center;gap:7px;font:700 14px Inter,sans-serif;color:var(--ink);text-decoration:none;padding:7px 13px;"
           "border:1px solid var(--gl,#3a3f46);border-radius:999px;background:var(--panel);cursor:pointer}.sharebar a:hover,.sharebar button:hover{border-color:#ffd24a}"
           ".sharebar .wa{color:#25d366}.sharebar .tg{color:#2aa3e0}</style>")
    return (css + f'<div class="sharebar"><span>{TX["share"][i]}</span>'
            f'<a class="wa" href="https://wa.me/?text={t}" target="_blank" rel="noopener">{wa}WhatsApp</a>'
            f'<a class="tg" href="https://t.me/share/url?url={quote(url)}&amp;text={quote(msg)}" target="_blank" rel="noopener">{tg}Telegram</a>'
            f'<a href="https://x.com/intent/post?text={t}" target="_blank" rel="noopener">{xx}X</a>'
            f'<button type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText(\'{url}\').then(()=>{{this.textContent=\'{TX["copied"][i]}\'}})">{TX["copy"][i]}</button>'
            f'<a href="{pic}?v={date}" download="marketlights-{date}.png">{TX["pic"][i]}</a></div>')
