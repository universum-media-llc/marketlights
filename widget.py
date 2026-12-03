"""Free MarketLights widget for other websites (3 Dec 2026).

Plain words: bloggers and forums can paste one line of code to show "Today's market lights" on their
own site. Every widget carries a link back to marketlights.net, which is what Google ranks most.
/embed/ (also /embed/es.html, /embed/fr.html) is the small box itself: no ads, no install strip,
hidden from Google search. /widget/ (also /es/widget/, /fr/widget/) explains it and gives the code.
"""
import os
from urllib.parse import quote  # noqa

LI = {"en": 0, "es": 1, "fr": 2}
PHASE = {"Falling": ("Falling", "Cayendo", "En baisse"), "Bottoming": ("Possible bottom", "Posible suelo", "Creux possible"),
         "Consolidating": ("Sideways", "Lateral", "Latéral"), "Rising": ("Rising", "Subiendo", "En hausse"),
         "Overheated": ("Overheated", "Sobrecalentado", "En surchauffe")}
COL = {"Falling": "#ff5c5c", "Overheated": "#ff5c5c", "Bottoming": "#ffb000", "Consolidating": "#ffb000", "Rising": "#34d37a"}
NAMES = {"Gold": ("Oro", "Or"), "Brent Oil": ("Petróleo Brent", "Pétrole Brent"), "WTI Oil": ("Petróleo WTI", "Pétrole WTI"),
         "Natural Gas": ("Gas natural", "Gaz naturel")}
TX = {"title": ("Today's market lights", "Semáforos del mercado hoy", "Les feux du marché aujourd'hui"),
      "by": ("Free daily lights by", "Semáforos diarios gratis de", "Feux quotidiens gratuits par"),
      "p_title": ("Free Market Widget for Your Website · MarketLights", "Widget gratis de mercados para tu web · MarketLights", "Widget gratuit des marchés pour votre site · MarketLights"),
      "p_desc": ("Add today's market traffic lights for Bitcoin, stocks, gold and oil to your website or blog with one line of code. Free, updates by itself.",
                 "Añade a tu web o blog los semáforos de hoy para Bitcoin, bolsa, oro y petróleo con una sola línea de código. Gratis, se actualiza solo.",
                 "Ajoutez à votre site ou blog les feux du jour pour le Bitcoin, les actions, l'or et le pétrole avec une seule ligne de code. Gratuit, mis à jour tout seul."),
      "h1": ("Free market widget for your website", "Widget gratis de mercados para tu web", "Widget gratuit des marchés pour votre site"),
      "lead": ("Show your readers today's traffic light for Bitcoin, Ethereum, stocks, gold and oil. Paste one line of code: it updates by itself every day, costs nothing and needs no sign-up.",
               "Muestra a tus lectores el semáforo de hoy para Bitcoin, Ethereum, la bolsa, el oro y el petróleo. Pega una sola línea de código: se actualiza solo cada día, no cuesta nada y no requiere registro.",
               "Montrez à vos lecteurs le feu du jour pour le Bitcoin, l'Ethereum, les actions, l'or et le pétrole. Collez une seule ligne de code : il se met à jour tout seul chaque jour, ne coûte rien et ne demande aucune inscription."),
      "prev": ("Preview", "Vista previa", "Aperçu"), "code": ("Your code (copy and paste into your page)", "Tu código (cópialo y pégalo en tu página)", "Votre code (copiez-le et collez-le dans votre page)"),
      "copy": ("Copy code", "Copiar código", "Copier le code"), "copied": ("Copied", "Copiado", "Copié"),
      "how": ("How to add it", "Cómo añadirlo", "Comment l'ajouter"),
      "steps": (["Copy the code above.", "In WordPress, Blogger, Wix or Squarespace, add an \"HTML\" or \"Embed\" block where you want the box.", "Paste the code and publish. Done: it refreshes by itself."],
                ["Copia el código de arriba.", "En WordPress, Blogger, Wix o Squarespace, añade un bloque \"HTML\" o \"Insertar\" donde quieras el cuadro.", "Pega el código y publica. Listo: se actualiza solo."],
                ["Copiez le code ci-dessus.", "Dans WordPress, Blogger, Wix ou Squarespace, ajoutez un bloc « HTML » ou « Intégrer » à l'endroit voulu.", "Collez le code et publiez. C'est fait : il se met à jour tout seul."]),
      "note": ("Free for any website. Please keep the MarketLights link in the box. Information only, not financial advice.",
               "Gratis para cualquier web. Por favor, mantén el enlace a MarketLights en el cuadro. Solo información, no asesoramiento financiero.",
               "Gratuit pour tout site. Merci de garder le lien MarketLights dans le cadre. Information uniquement, pas un conseil financier.")}


def _money(v, unit):
    n = f"{v:,.0f}" if v >= 100 else f"{v:,.2f}"
    return n if unit == "pts" else "$" + n


def embed_html(data, lang):
    i = LI[lang]
    home = "https://marketlights.net/" + ("" if lang == "en" else lang + "/")
    rows = ""
    for a in data["assets"][:10]:
        nm = a["name"] if i == 0 else NAMES.get(a["name"], (a["name"], a["name"]))[i - 1]
        c = COL.get(a["phase"], "#aab")
        ch = a.get("chg30") or 0
        rows += (f'<a class="r" href="{home}?utm_source=widget" target="_blank" rel="noopener"><i style="background:{c}"></i><b>{nm}</b>'
                 f'<span style="color:{c}">{PHASE.get(a["phase"], (a["phase"],) * 3)[i]}</span><em>{_money(a["price"], a.get("unit", "usd"))}</em></a>')
    y, m, d = data["data_date"].split("-")
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<meta name="robots" content="noindex"><title>MarketLights widget</title><style>'
            'html,body{margin:0;background:transparent}body{font:14px/1.3 Inter,system-ui,-apple-system,Segoe UI,Arial,sans-serif;color:#e9edf1}'
            '.w{background:#16181b;border:1px solid #c9a24a;border-radius:14px;padding:12px 14px;box-sizing:border-box;min-height:100vh}'
            '.h{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px}.h b{font-size:15px;color:#ffd24a}.h small{color:#9aa3ad}'
            '.r{display:grid;grid-template-columns:14px 1fr auto auto;gap:8px;align-items:center;padding:6px 2px;border-top:1px solid #2a2e33;color:inherit;text-decoration:none}'
            '.r:hover{background:#1f2226}.r i{width:12px;height:12px;border-radius:50%}.r span{font-size:12.5px}.r em{font-style:normal;font-weight:700;min-width:70px;text-align:right}'
            '.f{margin-top:8px;font-size:12.5px;color:#9aa3ad}.f a{color:#34d37a;font-weight:700;text-decoration:none}</style></head><body>'
            f'<div class="w"><div class="h"><b>{TX["title"][i]}</b><small>{d}/{m}/{y}</small></div>{rows}'
            f'<div class="f">{TX["by"][i]} <a href="{home}?utm_source=widget" target="_blank" rel="noopener">MarketLights</a></div></div></body></html>')


def page_body(lang):
    i = LI[lang]
    src = "https://marketlights.net/embed/" + ("" if lang == "en" else f"{lang}.html")
    code = f'<iframe src="{src}" width="100%" height="400" style="max-width:420px;border:0;border-radius:14px" title="MarketLights" loading="lazy"></iframe>'
    esc = code.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    steps = "".join(f"<li>{s}</li>" for s in TX["steps"][i])
    return ('<style>.wg{max-width:860px}.wgc{border:1px solid var(--gl);border-radius:16px;background:var(--panel);padding:18px 20px;margin-top:18px}'
            '.wgc textarea{width:100%;box-sizing:border-box;min-height:86px;font:14px ui-monospace,Menlo,monospace;background:#0f1113;color:#e9edf1;border:1px solid var(--gl);border-radius:10px;padding:10px}'
            '.wgc button{margin-top:10px;font:800 14.5px Inter,sans-serif;background:#34d37a;color:#0c1410;border:0;border-radius:999px;padding:9px 18px;cursor:pointer}</style>'
            f'<div class="prose wg"><h1 class="disp">{TX["h1"][i]}</h1><p class="lead">{TX["lead"][i]}</p></div>'
            f'<section class="wgc wg"><div class="bh">{TX["prev"][i]}</div>{code.replace("https://marketlights.net", "")}</section>'
            f'<section class="wgc wg"><div class="bh">{TX["code"][i]}</div><textarea id="wgcode" readonly>{esc}</textarea>'
            f'<button type="button" onclick="var t=document.getElementById(\'wgcode\');t.select();navigator.clipboard&&navigator.clipboard.writeText(t.value);this.textContent=\'{TX["copied"][i]}\'">{TX["copy"][i]}</button></section>'
            f'<section class="prose wg" style="margin-top:26px"><h2 class="disp">{TX["how"][i]}</h2><ol>{steps}</ol><p class="mksrc" style="color:var(--mute)">{TX["note"][i]}</p></section>')


def write_all(here, tpl, data, D, slugs):
    import pages, page_i18n
    dist = os.path.join(here, "dist")
    os.makedirs(os.path.join(dist, "embed"), exist_ok=True)
    made = []
    for lang in ("en", "es", "fr"):
        i = LI[lang]
        open(os.path.join(dist, "embed", "index.html" if lang == "en" else f"{lang}.html"), "w").write(embed_html(data, lang))
        html = pages.shell(tpl, TX["p_title"][i], TX["p_desc"][i], "/widget/", page_body(lang))
        html = page_i18n.localize_page(html, "widget", lang, D, slugs)
        if lang != "en":
            html = html.replace('href="/#', f'href="/{lang}/#').replace('href="/guides/', f'href="/{lang}/guides/')
        out = os.path.join(dist, *([lang] if lang != "en" else []), "widget")
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w").write(html)
        made.append(("" if lang == "en" else "/" + lang) + "/widget/")
    return made
