"""Spanish and French versions of the tool pages (/es/<slug>/, /fr/<slug>/).

How it works, in plain words:
- The English pages are built first, as always.
- Each page is copied into Spanish and French. Every paragraph, heading, label, button, menu
  item and page title is swapped for its translation from the dictionaries in tools_i18n_*.py
  (plus the homepage dictionaries in i18n.py).
- Numbers and month names are matched as placeholders, so "Daily close · 25 November 2026"
  still translates tomorrow, with tomorrow's date.
- Texts the page script writes later (results, live prices) are translated in the browser by a
  small helper that watches the page and swaps any text it knows.
- Anything without a translation simply stays in English, so a page never breaks.
"""
import json, os, re, subprocess, sys
try:
    from bs4 import BeautifulSoup, NavigableString, Comment
except ImportError:  # the build robot starts from a clean Python: install the HTML reader once
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "beautifulsoup4"], check=False)
    from bs4 import BeautifulSoup, NavigableString, Comment

import i18n as I
from tools_i18n_a import TR as _A
from tools_i18n_b import TR as _B
from tools_i18n_c import TR as _C
from tools_i18n_d import TR as _D
from tools_i18n_e import TR as _E

LANGS = ("es", "fr")
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
}
SHORT = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"],
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
}
NUM = r"\d+(?:[.,]\d+)*"


def _month_re(lang):
    words = sorted(MONTHS[lang] + SHORT[lang], key=len, reverse=True)
    return re.compile(r"(?<![A-Za-zÀ-ÿ])(" + "|".join(re.escape(w) for w in words) + r")(?![A-Za-zÀ-ÿ])")


MRE = {l: _month_re(l) for l in ("en", "es", "fr")}
TOKEN = re.compile(NUM)


def norm(s, lang):
    """Text with numbers -> {n} and month names -> {M}/{m} (long/short); returns (key, values)."""
    if "{" in s:  # texts that already hold placeholders are matched as they are
        return s, []
    vals = []
    def mrep(m):
        w = m.group(1)
        if w in MONTHS[lang]:
            vals.append(("M", MONTHS[lang].index(w))); return "{M}"
        vals.append(("m", SHORT[lang].index(w))); return "{m}"
    s = MRE[lang].sub(mrep, s)
    out, last = [], 0
    for m in TOKEN.finditer(s):
        out.append(s[last:m.start()]); out.append("{n}"); vals.append(("n", m.group(0))); last = m.end()
    out.append(s[last:])
    # keep the order of all placeholders as they appear
    key = "".join(out)
    order = [t for t in re.findall(r"\{[nMm]\}", key)]
    nums = [v for v in vals if v[0] == "n"]; mons = [v for v in vals if v[0] != "n"]
    seq, ni, mi = [], 0, 0
    for t in order:
        if t == "{n}":
            seq.append(nums[ni]); ni += 1
        else:
            seq.append(mons[mi]); mi += 1
    return key, seq


def canon(html):
    """One spelling for a piece of HTML, so the dictionary and the page match."""
    return BeautifulSoup(html, "html.parser").decode(formatter="minimal").strip()


def _plain(s):
    return BeautifulSoup(s, "html.parser").get_text()


class Dict:
    def __init__(self):
        self.exact = {l: {} for l in LANGS}
        self.norm = {l: {} for l in LANGS}
        rows = list(_A) + list(_B) + list(_C) + list(_D) + list(_E)
        rows.append(("The whole market in one look: crypto, stocks, gold, silver, oil, the dollar and interest rates, each with a daily traffic light and plain-words readings.", I.HEAD["es"]["desc"], I.HEAD["fr"]["desc"]))
        for en, (es, fr) in list(I.STATIC.items()) + list(I.T.items()):
            rows.append((en, es, fr))
        for en, es, fr in rows:
            for l, tr in (("es", es), ("fr", fr)):
                e, t = canon(en), canon(tr)
                self.exact[l].setdefault(e, t)
                ke, se = norm(e, "en")
                kt, st = norm(t, l)
                if se and len(se) == len(st) and ke not in self.norm[l]:
                    # translation placeholders in their own order, mapped back to the English order by kind+position
                    self.norm[l][ke] = (kt, [k for k, _ in st])

    def get(self, s, l):
        c = canon(s)
        if c in self.exact[l]:
            return self.exact[l][c]
        k, vals = norm(c, "en")
        hit = self.norm[l].get(k)
        if not hit or not vals:
            return None
        tpl, kinds = hit
        nums = [v for kk, v in vals if kk == "n"]; mons = [v for kk, v in vals if kk != "n"]
        if len(nums) != sum(1 for x in kinds if x == "n") or len(mons) != sum(1 for x in kinds if x != "n"):
            return None
        ni = iter(nums); mi = iter(mons)
        def rep(m):
            t = m.group(0)
            if t == "{n}":
                return next(ni)
            return (MONTHS if t == "{M}" else SHORT)[l][next(mi)]
        return re.sub(r"\{[nMm]\}", rep, tpl)

    def runtime(self, l):
        """Plain short texts for the in-browser helper (no HTML)."""
        import html as _h
        ex = {_h.unescape(k): _h.unescape(v) for k, v in self.exact[l].items() if "<" not in k and len(k) < 400 and k != v}
        nm = {_h.unescape(k): _h.unescape(v[0]) for k, v in self.norm[l].items() if "<" not in k and len(k) < 400}
        return {"x": ex, "n": nm, "M": MONTHS[l], "m": SHORT[l], "Me": MONTHS["en"], "me": SHORT["en"]}


INLINE = {'b', 'i', 'a', 'strong', 'em', 'br', 'span', 'small', 'code', 'sup', 'sub', 'abbr', 'u', 'mark', 'time', 'img'}
SKIP = ('script', 'style', 'svg', 'select', 'option', 'textarea', 'noscript')


def _blocks(soup):
    found = []
    for el in soup.body.find_all(True):
        if el.name in SKIP or el.find_parent(list(SKIP)):
            continue
        kids = [c for c in el.children if not isinstance(c, Comment)]
        if not any(isinstance(c, NavigableString) and re.search(r"[A-Za-z]{2}", str(c)) for c in kids):
            continue
        if all(isinstance(c, NavigableString) or (c.name in INLINE and not c.find(lambda x: x.name not in INLINE)) for c in kids):
            found.append(el)
    ids = set(map(id, found))
    return [el for el in found if not any(id(p) in ids for p in el.parents)]


RUNTIME_JS = r"""<script>/* in-page translation of texts written by the page script */
(function(){var D=window.__TR;if(!D)return;
var num=/\d+(?:[.,]\d+)*/g;function mre(a,b){var w=a.concat(b).sort(function(x,y){return y.length-x.length}).map(function(x){return x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')});return new RegExp('(^|[^A-Za-zÀ-ÿ])('+w.join('|')+')(?![A-Za-zÀ-ÿ])','g')}
var MR=mre(D.Me,D.me);
function tr(s){var t=s.trim();if(!t||!/[A-Za-z]{2}/.test(t))return null;if(D.x[t])return s.replace(t,D.x[t]);
var v=[];var k=t.replace(MR,function(m,p,w){var i=D.Me.indexOf(w);v.push(i>=0?['M',i]:['m',D.me.indexOf(w)]);return p+(i>=0?'{M}':'{m}')});
var nums=[];k=k.replace(num,function(n){nums.push(n);return'{n}'});var tpl=D.n[k];if(!tpl)return null;
var a=0,b=0;var out=tpl.replace(/\{[nMm]\}/g,function(p){if(p=='{n}')return nums[a++]==null?p:nums[a-1];var m=v[b++];return m?(m[0]=='M'?D.M[m[1]]:D.m[m[1]]):p});return s.replace(t,out)}
function walk(root){if(root.nodeType===3){var r=tr(root.nodeValue);if(r&&r!==root.nodeValue)root.nodeValue=r;return}
if(root.nodeType!==1||/^(SCRIPT|STYLE|TEXTAREA)$/.test(root.tagName))return;
['placeholder','aria-label','title'].forEach(function(a){var x=root.getAttribute&&root.getAttribute(a);if(x){var r=tr(x);if(r)root.setAttribute(a,r)}});
for(var c=root.firstChild;c;c=c.nextSibling)walk(c)}
var busy=false;new MutationObserver(function(ms){if(busy)return;busy=true;ms.forEach(function(m){if(m.type==='characterData')walk(m.target);else m.addedNodes.forEach(walk)});busy=false}).observe(document.body,{childList:true,subtree:true,characterData:true});
walk(document.body)})();</script>"""


def alternates(path):
    p = path if path.startswith("/") else "/" + path
    u = lambda l: "https://marketlights.net" + ("" if l == "en" else "/" + l) + p
    return "".join(f'<link rel="alternate" hreflang="{l}" href="{u(l)}">' for l in ("en", "es", "fr")) + f'<link rel="alternate" hreflang="x-default" href="{u("en")}">'


def switcher(path, lang):
    url = lambda l: ("" if l == "en" else "/" + l) + path
    return '<nav class="langs" aria-label="Language">' + "".join(
        f'<a href="{url(l)}" hreflang="{l}" lang="{l}"{" class=\"on\" aria-current=\"page\"" if l == lang else ""}><span aria-hidden="true">{I.FLAG[l]}</span>{I.LABEL[l]}</a>'
        for l in I.LANGS) + "</nav>"


def localize_page(html, slug, lang, D, slugs):
    path = f"/{slug}/"
    if lang == "en":  # English page: correct switcher + alternates only
        html = re.sub(r'<nav[^>]*class="langs"[^>]*>.*?</nav>', switcher(path, "en"), html, count=1, flags=re.S)
        return html.replace("</head>", alternates(path) + "\n</head>", 1)
    soup = BeautifulSoup(html, "html.parser")
    soup.html["lang"] = lang
    # whole paragraphs, headings, labels, buttons
    for el in _blocks(soup):
        inner = el.decode_contents(formatter="minimal").strip()
        t = D.get(inner, lang)
        if t is not None and t != inner:
            el.clear()
            for c in list(BeautifulSoup(t, "html.parser").contents):
                el.append(c)
    # loose text pieces, option labels, attributes
    for node in soup.body.find_all(string=True):
        if isinstance(node, Comment) or node.parent.name in ('script', 'style', 'textarea'):
            continue
        s = str(node)
        if re.search(r"[A-Za-z]{2}", s):
            t = D.get(s.strip(), lang)
            if t:
                node.replace_with(s.replace(s.strip(), BeautifulSoup(t, "html.parser").get_text()))
    for el in soup.find_all(attrs={"placeholder": True}) + soup.find_all(attrs={"aria-label": True}) + soup.find_all(attrs={"title": True}) + soup.find_all(attrs={"alt": True}):
        for a in ("placeholder", "aria-label", "title", "alt"):
            if el.get(a) and re.search(r"[A-Za-z]{2}", el[a]):
                t = D.get(el[a], lang)
                if t:
                    el[a] = _plain(t)
    # head: title, description, social cards
    if soup.title and soup.title.string:
        t = D.get(soup.title.string, lang) or D.get(soup.title.string.split(" · ")[0], lang)
        if t:
            soup.title.string = _plain(t) + (" · MarketLights" if " · " in soup.title.string and "MarketLights" not in t else "")
    for m in soup.find_all("meta"):
        if m.get("name") == "description" or m.get("property") in ("og:title", "og:description") or m.get("name") in ("twitter:title", "twitter:description"):
            c = m.get("content") or ""
            t = D.get(c, lang) or (D.get(c.split(" · ")[0], lang) and _plain(D.get(c.split(" · ")[0], lang)) + " · MarketLights")
            if t:
                m["content"] = _plain(t)
        if m.get("property") == "og:url":
            m["content"] = f"https://marketlights.net/{lang}{path}"
        if m.get("property") == "og:locale":
            m["content"] = I.LOCALE[lang].replace("-", "_")
    for ln in soup.find_all("link", rel="canonical"):
        ln["href"] = f"https://marketlights.net/{lang}{path}"
    # internal links stay in the same language
    for a in soup.find_all("a", href=True):
        h = a["href"]
        if a.find_parent("nav", class_="langs"):
            continue
        if h == "/":
            a["href"] = f"/{lang}/"
        else:
            m = re.match(r"^/([a-z0-9-]+)/(#.*)?$", h)
            if m and m.group(1) in slugs:
                a["href"] = f"/{lang}/{m.group(1)}/" + (m.group(2) or "")
    out = soup.decode(formatter="minimal")
    out = re.sub(r'<nav[^>]*class="langs"[^>]*>.*?</nav>', switcher(path, lang), out, count=1, flags=re.S)
    rt = "<script>window.__TR=" + json.dumps(D.runtime(lang), ensure_ascii=False).replace("</", "<\\/") + ";</script>" + RUNTIME_JS
    out = out.replace("</head>", alternates(path) + "\n</head>", 1)
    # the helper must load before the page scripts so it sees what they write
    k = out.find("<script", out.find("<body"))
    out = out[:k] + rt + "\n" + out[k:] if k > 0 else out.replace("</body>", rt + "\n</body>", 1)
    return out


def translate_all(here, slugs, link_slugs=None):
    D = Dict()
    link_slugs = link_slugs or slugs
    dist = os.path.join(here, "dist")
    made = []
    for slug in slugs:
        src = os.path.join(dist, slug, "index.html")
        if not os.path.exists(src):
            continue
        en = open(src).read()
        for lang in LANGS:
            os.makedirs(os.path.join(dist, lang, slug), exist_ok=True)
            open(os.path.join(dist, lang, slug, "index.html"), "w").write(localize_page(en, slug, lang, D, link_slugs))
            made.append(f"/{lang}/{slug}/")
        open(src, "w").write(localize_page(en, slug, "en", D, slugs))
    return made
