"""Market news notes (/news/ and /news/<slug>/) in English, Spanish and French.

Each note is OUR OWN short write-up of one market event, built from the original free sources
(central banks, government statistics, company releases, exchanges). Every note lists its sources.
Notes live in news_items.py (oldest first); the list page shows the newest first.
"""
import os
import guides as _g

INDEX = {
    "en": ("Market News: What Moved and Why", "Short notes on the market events that matter, from the original sources, and what they mean for the MarketLights traffic lights.", "Market news", "What moved the markets and why, in plain words, from the original sources.", "Read →"),
    "es": ("Noticias del mercado: qué se movió y por qué", "Notas breves sobre los hechos que mueven los mercados, desde las fuentes originales, y qué significan para los semáforos de MarketLights.", "Noticias del mercado", "Qué movió los mercados y por qué, con palabras sencillas, desde las fuentes originales.", "Leer →"),
    "fr": ("Actualité des marchés : ce qui a bougé et pourquoi", "De courtes notes sur les événements qui comptent pour les marchés, d'après les sources d'origine, et leur sens pour les feux MarketLights.", "Actualité des marchés", "Ce qui a fait bouger les marchés et pourquoi, en mots simples, d'après les sources d'origine.", "Lire →"),
}
SRC = {"en": "Sources", "es": "Fuentes", "fr": "Sources"}
MORE = {"en": "More market news", "es": "Más noticias del mercado", "fr": "Plus d'actualité des marchés"}
LATEST = {"en": "Latest market news", "es": "Última noticia del mercado", "fr": "Dernière actualité des marchés"}
LINK = {"en": "Market news: what moved and why →", "es": "Noticias del mercado: qué se movió y por qué →", "fr": "Actualité des marchés : ce qui a bougé et pourquoi →"}
MONTHS = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec", "es": "ene feb mar abr may jun jul ago sep oct nov dic", "fr": "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc."}

try:
    from news_items import NEWS
except Exception:
    NEWS = []


def _date(d, lang):
    y, m, day = d.split("-")
    return f"{int(day)} {MONTHS[lang].split()[int(m) - 1]} {y}"


def _img(pid, alt, w, h, big):
    if not pid:
        return ""
    src = f"https://images.unsplash.com/{pid}?w={w}&h={h}&fit=crop&auto=format&q=72"
    if big:
        return (f"<figure style='margin:0 0 20px'><img src='{src}' alt='{alt}' width='{w}' height='{h}' "
                f"style='width:100%;height:auto;display:block;border-radius:16px' fetchpriority='high'>"
                f"<figcaption style='font-size:14px;color:var(--mute,#9AA3B2);margin-top:6px'>Photo: Unsplash</figcaption></figure>")
    return f"<img src='{src}' alt='{alt}' width='{w}' height='{h}' loading='lazy'>"


def _ld(t, d, lang, n):
    import json as _j
    p = "" if lang == "en" else "/" + lang
    return '<script type="application/ld+json">' + _j.dumps({"@context": "https://schema.org", "@type": "NewsArticle", "headline": t, "description": d,
        "inLanguage": lang, "datePublished": n["date"], "mainEntityOfPage": f"https://marketlights.net{p}/news/{n['slug']}/",
        "image": f"https://images.unsplash.com/{n['img'][0]}?w=1200&h=560&fit=crop" if n.get("img") else "https://marketlights.net/og.png",
        "author": {"@type": "Organization", "name": "MarketLights", "url": "https://marketlights.net/"},
        "publisher": {"@type": "Organization", "name": "Universum Media LLC"}}, ensure_ascii=False) + "</script>"


def write_all(here, tpl, D, slugs):
    """Write /news/ and /news/<slug>/ in EN/ES/FR. Returns the list of URL paths (none if there are no notes yet)."""
    if not NEWS:
        return []
    import pages, page_i18n
    dist = os.path.join(here, "dist")
    made = []
    items = sorted(NEWS, key=lambda n: n["date"], reverse=True)
    for lang in ("en", "es", "fr"):
        p = "" if lang == "en" else "/" + lang
        title, desc, h1, intro, more = INDEX[lang]
        cards = "".join(f'<a class="gcard" href="{p}/news/{n["slug"]}/">{_img((n.get("img") or ("", ""))[0], (n.get("img") or ("", ""))[1], 480, 280, False)}'
                        f'<div><span style="display:inline-block;margin:0 0 8px;padding:4px 12px;border-radius:999px;background:rgba(255,210,74,.14);border:2.5px solid #ffd24a;color:#ffd24a;font:700 15px Inter,sans-serif">📅 {_date(n["date"], lang)}</span><h2 class="disp">{n[lang][0]}</h2><p>{n[lang][1]}</p><span>{more}</span></div></a>' for n in items)
        body = _g.CSS + f'<div class="prose guide"><h1 class="disp">{h1}</h1><p class="lead">{intro}</p></div><div class="glist">{cards}</div>'
        out_pages = [("news", f"{title} · MarketLights", desc, body)]
        for n in items:
            t, d, b = n[lang]
            pic = _img((n.get("img") or ("", ""))[0], (n.get("img") or ("", ""))[1], 1200, 560, True)
            src = "".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{s}</a></li>' for s, u in n.get("sources", []))
            others = "".join([f'<li><a href="{p}/news/{o["slug"]}/">{o[lang][0]}</a> <span style="color:var(--mute)">· {_date(o["date"], lang)}</span></li>' for o in items if o is not n][:8])
            body = (_g.CSS + f'<style>.newsart{{display:block!important;max-width:780px}}.newsart>*{{max-width:100%}}.newsart h1{{margin:4px 0 16px}}.newsart h2{{margin:28px 0 10px}}.newsart p,.newsart li{{font-size:17px;line-height:1.65}}</style><article class="prose guide newsart"><span style="display:inline-block;margin:0 0 8px;padding:4px 12px;border-radius:999px;background:rgba(255,210,74,.14);border:2.5px solid #ffd24a;color:#ffd24a;font:700 15px Inter,sans-serif">📅 {_date(n["date"], lang)}</span><h1 class="disp">{t}</h1>{pic}{b}'
                    + (f'<h2 class="disp">{SRC[lang]}</h2><ul>{src}</ul>' if src else "")
                    + f'<p style="margin-top:26px;color:var(--mute)"><i>{_g.NOTE[lang]}</i></p>'
                    + (f'<h2 class="disp">{MORE[lang]}</h2><ul>{others}</ul>' if others else "")
                    + f'<p><a href="{p}/news/">{h1} →</a></p></article>' + _ld(t, d, lang, n))
            out_pages.append((f"news/{n['slug']}", f"{t} · MarketLights", d, body))
        for slug, t, d, b in out_pages:
            html = pages.shell(tpl, t, d, f"/{slug}/", b)
            html = page_i18n.localize_page(html, slug, lang, D, slugs)
            if lang != "en":
                html = html.replace('href="/#', f'href="/{lang}/#')
            out = os.path.join(dist, *([lang] if lang != "en" else []), slug)
            os.makedirs(out, exist_ok=True)
            open(os.path.join(out, "index.html"), "w").write(html)
            made.append(f"{p}/{slug}/")
    return made
