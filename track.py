"""Track record page /track-record/ (3 Dec 2026), EN/ES/FR.

Plain words: shows honestly how the lights did on past data, market by market, wins and losses.
Test rule: be invested on every day the light is not red, step out on red days. Compared with simply
holding. Numbers come straight from the same backtest shown on each card (no fees, no taxes).
"""
import os

LI = {"en": 0, "es": 1, "fr": 2}
NAMES = {"Gold": ("Oro", "Or"), "Brent Oil": ("Petróleo Brent", "Pétrole Brent"), "WTI Oil": ("Petróleo WTI", "Pétrole WTI"),
         "Natural Gas": ("Gas natural", "Gaz naturel")}
TX = {"title": ("Track Record: How the MarketLights Signals Did in the Past", "Historial: cómo funcionaron las señales de MarketLights en el pasado", "Historique : comment les signaux MarketLights ont fonctionné par le passé"),
      "desc": ("An honest test of the MarketLights traffic lights on past data for Bitcoin, Ethereum, stocks, gold and oil: wins, losses and the worst falls.",
               "Una prueba honesta de los semáforos de MarketLights con datos pasados de Bitcoin, Ethereum, bolsa, oro y petróleo: aciertos, fallos y las peores caídas.",
               "Un test honnête des feux MarketLights sur les données passées du Bitcoin, de l'Ethereum, des actions, de l'or et du pétrole : réussites, échecs et pires chutes."),
      "h1": ("Track record: how the lights did", "Historial: cómo les fue a los semáforos", "Historique : le bilan des feux"),
      "lead": ("We tested the lights on past data with one simple rule: stay invested on every day the light is not red, and step out on red days. Then we compared that with simply buying and holding. Here are all the results, good and bad.",
               "Probamos los semáforos con datos pasados con una regla sencilla: estar invertido todos los días en que la luz no está en rojo y salir los días rojos. Luego lo comparamos con simplemente comprar y mantener. Aquí están todos los resultados, buenos y malos.",
               "Nous avons testé les feux sur les données passées avec une règle simple : rester investi tous les jours où le feu n'est pas rouge, et sortir les jours rouges. Puis nous avons comparé avec le simple achat-conservation. Voici tous les résultats, bons et mauvais."),
      "sum": ("Following the lights beat buy-and-hold in {w} of {n} markets, and cut the worst fall in {d} of {n}.",
              "Seguir los semáforos superó a comprar y mantener en {w} de {n} mercados, y redujo la peor caída en {d} de {n}.",
              "Suivre les feux a battu l'achat-conservation sur {w} marchés sur {n}, et a réduit la pire chute sur {d} sur {n}."),
      "h_m": ("Market", "Mercado", "Marché"), "h_p": ("Period", "Periodo", "Période"),
      "h_t": ("Following the lights", "Siguiendo los semáforos", "En suivant les feux"), "h_h": ("Buy and hold", "Comprar y mantener", "Achat-conservation"),
      "h_g": ("$1 became", "$1 se convirtió en", "1 $ est devenu"), "h_d": ("worst fall", "peor caída", "pire chute"),
      "h_b": ("Up 90 days after a 'possible bottom'", "Arriba 90 días después de un 'posible suelo'", "En hausse 90 jours après un « creux possible »"),
      "h_a": ("vs any day", "vs cualquier día", "vs n'importe quel jour"),
      "read": ("How to read this", "Cómo leer esto", "Comment lire ceci"),
      "read_t": ("<b>$1 became</b> shows what one dollar grew to over the period. <b>Worst fall</b> is the biggest drop from a peak along the way: smaller is easier to live with. Green marks where the lights did better. The lights shine most at avoiding deep crashes; in steady bull markets (like US stocks) simply holding often did better. Past results do not guarantee future ones. No fees or taxes included. Information only, not financial advice.",
                 "<b>$1 se convirtió en</b> muestra en cuánto se convirtió un dólar durante el periodo. <b>Peor caída</b> es la mayor bajada desde un máximo por el camino: cuanto menor, más fácil de soportar. El verde marca dónde los semáforos lo hicieron mejor. Los semáforos destacan sobre todo evitando caídas profundas; en mercados alcistas estables (como la bolsa de EE. UU.) simplemente mantener a menudo fue mejor. Los resultados pasados no garantizan los futuros. Sin comisiones ni impuestos. Solo información, no asesoramiento financiero.",
                 "<b>1 $ est devenu</b> montre ce qu'un dollar est devenu sur la période. <b>Pire chute</b> est la plus forte baisse depuis un sommet en chemin : plus elle est faible, plus elle est supportable. Le vert indique où les feux ont fait mieux. Les feux brillent surtout pour éviter les krachs profonds ; dans les marchés haussiers réguliers (comme les actions américaines), conserver a souvent fait mieux. Les résultats passés ne garantissent pas les résultats futurs. Hors frais et impôts. Information uniquement, pas un conseil financier."),
      "more": ("How the lights work", "Cómo funcionan los semáforos", "Comment fonctionnent les feux")}


def body(data, lang):
    i = LI[lang]
    rows = ""; n = w = dd = 0
    for a in data["assets"]:
        if a.get("bt_tool") is None or a.get("bt_hold") is None:
            continue
        n += 1
        bt, bh, td, hd = a["bt_tool"], a["bt_hold"], a["bt_tool_dd"], a["bt_hold_dd"]
        win, dwin = bt > bh, td > hd + 0.005
        w += win; dd += dwin
        g = lambda ok: ' style="color:#34d37a;font-weight:800"' if ok else ""
        nm = a["name"] if i == 0 else NAMES.get(a["name"], (a["name"], a["name"]))[i - 1]
        bu = a.get("bt_bottom_up90"); al = a.get("bt_all_up90")
        rows += (f'<tr><td><b>{nm}</b></td><td>{a["bt_period"]}</td><td{g(win)}>${bt:,.2f}</td><td{g(dwin)}>{td * 100:.0f}%</td>'
                 f'<td>${bh:,.2f}</td><td>{hd * 100:.0f}%</td><td>{"" if bu is None else f"{bu * 100:.0f}%"} <span style="color:var(--mute)">/ {"" if al is None else f"{al * 100:.0f}%"}</span></td></tr>')
    p = "" if lang == "en" else f"/{lang}"
    summ = TX["sum"][i].replace("{w}", str(w)).replace("{n}", str(n)).replace("{d}", str(dd))
    return ('<style>.tr{max-width:980px}.trt{width:100%;border-collapse:collapse;font-size:15px}.trt th,.trt td{padding:9px 10px;border-bottom:1px solid var(--gl);text-align:left;vertical-align:top}'
            '.trt th{font-size:13.5px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}.trw{overflow-x:auto;border:2.5px solid var(--gl);border-radius:16px;background:var(--panel);padding:8px 12px;margin-top:18px}</style>'
            f'<div class="prose tr"><h1 class="disp">{TX["h1"][i]}</h1><p class="lead">{TX["lead"][i]}</p><p style="font-size:19px;font-weight:700">{summ}</p></div>'
            f'<div class="trw tr"><table class="trt"><thead><tr><th>{TX["h_m"][i]}</th><th>{TX["h_p"][i]}</th><th colspan="2">{TX["h_t"][i]}<br>{TX["h_g"][i]} · {TX["h_d"][i]}</th>'
            f'<th colspan="2">{TX["h_h"][i]}<br>{TX["h_g"][i]} · {TX["h_d"][i]}</th><th>{TX["h_b"][i]} <span style="text-transform:none">{TX["h_a"][i]}</span></th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<section class="prose tr" style="margin-top:26px"><h2 class="disp">{TX["read"][i]}</h2><p>{TX["read_t"][i]}</p>'
            f'<p><a href="{p}/guides/how-the-lights-work/">→ {TX["more"][i]}</a></p></section>')


def write_all(here, tpl, data, D, slugs):
    import pages, page_i18n
    dist = os.path.join(here, "dist"); made = []
    for lang in ("en", "es", "fr"):
        i = LI[lang]
        html = pages.shell(tpl, TX["title"][i] + " · MarketLights", TX["desc"][i], "/track-record/", body(data, lang))
        html = page_i18n.localize_page(html, "track-record", lang, D, slugs)
        if lang != "en":
            html = html.replace('href="/#', f'href="/{lang}/#')
        out = os.path.join(dist, *([lang] if lang != "en" else []), "track-record")
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w").write(html)
        made.append(("" if lang == "en" else "/" + lang) + "/track-record/")
    return made
