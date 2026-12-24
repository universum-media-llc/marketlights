"""Install MarketLights as an app (3 Dec 2026).

Plain words: this makes the website installable like a phone or computer app. It writes the app
description files (manifests), copies the app icons, adds a tiny "service worker" (required by browsers;
it only shows the last page if the internet is down, it never keeps prices stale), and puts a small
"Install the app" strip at the top of every page. Chrome/Edge/Android: one tap opens the browser's own
Install window. iPhone/iPad: the strip shows the two Apple steps (Share, then Add to Home Screen).
The strip hides itself once the app is installed, and for 30 days after the visitor closes it.
"""
import json
import os
import shutil

ICONS = ["app-icon-192.png", "app-icon-512.png", "app-icon-maskable-512.png", "app-apple-touch-icon.png"]
NAME = {"en": "MarketLights", "es": "MarketLights", "fr": "MarketLights"}
DESC = {"en": "Daily traffic lights for crypto, stocks, gold, oil, the dollar and rates.",
        "es": "Semáforos diarios para cripto, bolsa, oro, petróleo, el dólar y los tipos.",
        "fr": "Feux quotidiens pour la crypto, les actions, l'or, le pétrole, le dollar et les taux."}

SW = """// MarketLights service worker: always fetch fresh pages; only if the network fails, show the last copy.
const C = 'ml-v1';
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || r.mode !== 'navigate' || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(res => { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); return res; })
    .catch(() => caches.match(r).then(m => m || caches.match('/'))));
});
"""

HEAD = ('<link rel="manifest" href="{mf}">\n<link rel="apple-touch-icon" href="/app-apple-touch-icon.png">\n'
        '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-title" content="MarketLights">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n')

T = {
    "en": {"bar": "Use MarketLights like an app: one tap from your home screen. Free.", "short": "MarketLights as an app. Free.", "btn": "Install the app", "close": "Close",
           "ios_t": "Add MarketLights to your home screen", "ios1": "Tap the <b>Share</b> button", "ios2": "Choose <b>Add to Home Screen</b>",
           "gen_t": "Install MarketLights", "gen1": "Open the browser menu <b>⋮</b>", "gen2": "Choose <b>Install app</b> or <b>Add to Home screen</b>", "ok": "Got it"},
    "es": {"bar": "Usa MarketLights como una app: a un toque desde tu pantalla de inicio. Gratis.", "short": "MarketLights como app. Gratis.", "btn": "Instalar la app", "close": "Cerrar",
           "ios_t": "Añade MarketLights a tu pantalla de inicio", "ios1": "Toca el botón <b>Compartir</b>", "ios2": "Elige <b>Añadir a pantalla de inicio</b>",
           "gen_t": "Instalar MarketLights", "gen1": "Abre el menú del navegador <b>⋮</b>", "gen2": "Elige <b>Instalar app</b> o <b>Añadir a pantalla de inicio</b>", "ok": "Entendido"},
    "fr": {"bar": "Utilisez MarketLights comme une appli : à un geste depuis votre écran d'accueil. Gratuit.", "short": "MarketLights en appli. Gratuit.", "btn": "Installer l'appli", "close": "Fermer",
           "ios_t": "Ajoutez MarketLights à votre écran d'accueil", "ios1": "Touchez le bouton <b>Partager</b>", "ios2": "Choisissez <b>Sur l'écran d'accueil</b>",
           "gen_t": "Installer MarketLights", "gen1": "Ouvrez le menu du navigateur <b>⋮</b>", "gen2": "Choisissez <b>Installer l'application</b> ou <b>Ajouter à l'écran d'accueil</b>", "ok": "Compris"},
}

CSS = """<style>
#mlapp{display:none;align-items:center;gap:12px;flex-wrap:wrap;justify-content:center;padding:9px 14px;background:linear-gradient(90deg,#1b1e22,#23272c);border-bottom:1px solid var(--gl,#3a3f46);font:600 14.5px/1.35 Inter,system-ui,sans-serif;color:#e9edf1}
#mlapp.on{display:flex}
#mlapp .s{display:none}
@media(max-width:600px){#mlapp{flex-wrap:nowrap;gap:9px;padding:7px 10px;font-size:14px}#mlapp .l{display:none}#mlapp .s{display:inline;flex:1}#mlapp img{width:26px;height:26px}#mlapp .go{padding:7px 12px;font-size:13.5px;white-space:nowrap}}
#mlapp img{width:30px;height:30px;border-radius:7px}
#mlapp button{font:800 14px Inter,system-ui,sans-serif;border-radius:999px;cursor:pointer}
#mlapp .go{background:#34d37a;color:#0c1410;border:0;padding:8px 16px}
#mlapp .x{background:none;border:0;color:#9aa3ad;font-size:20px;line-height:1;padding:2px 6px}
#mlappm{position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.6);display:none;align-items:center;justify-content:center;padding:18px}
#mlappm.on{display:flex}
#mlappm>div{background:#1b1e22;border:2.5px solid #c9a24a;border-radius:16px;max-width:380px;width:100%;padding:20px 22px;color:#e9edf1;font:15px/1.45 Inter,system-ui,sans-serif}
#mlappm h3{margin:0 0 12px;font-size:18px}
#mlappm ol{margin:0 0 16px;padding-left:22px}#mlappm li{margin:8px 0}
#mlappm svg{vertical-align:-4px}
#mlappm button{font:800 14.5px Inter,system-ui,sans-serif;background:#34d37a;color:#0c1410;border:0;border-radius:999px;padding:9px 18px;cursor:pointer}
</style>"""

JS = """<script>
(function(){
  var L = __T__;
  var lang = (document.documentElement.lang || 'en').slice(0, 2); var t = L[lang] || L.en;
  if ('serviceWorker' in navigator) { window.addEventListener('load', function(){ navigator.serviceWorker.register('/sw.js').catch(function(){}); }); }
  var standalone = window.matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var K = 'ml_app_closed', ev = null;
  function closedRecently(){ try { if ((+localStorage.getItem('ml_views') || 0) < 2) return true; var v = +localStorage.getItem(K); return v && (Date.now() - v) < 30 * 864e5; } catch (e) { return false; } }
  if (standalone) return;
  var bar = document.createElement('div'); bar.id = 'mlapp';
  bar.innerHTML = '<img src="/app-icon-192.png" alt=""><span class="l">' + t.bar + '</span><span class="s">' + t.short + '</span><button class="go" type="button">' + t.btn + '</button><button class="x" type="button" aria-label="' + t.close + '">×</button>';
  var share = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#4fa3ff" stroke-width="2"><path d="M12 3v12M7 8l5-5 5 5"/><rect x="4" y="11" width="16" height="10" rx="2"/></svg>';
  var m = document.createElement('div'); m.id = 'mlappm';
  m.innerHTML = '<div role="dialog" aria-modal="true"><h3></h3><ol><li></li><li></li></ol><button type="button">' + t.ok + '</button></div>';
  function help(){
    m.querySelector('h3').textContent = ios ? t.ios_t : t.gen_t;
    var li = m.querySelectorAll('li');
    li[0].innerHTML = ios ? t.ios1 + ' ' + share : t.gen1; li[1].innerHTML = ios ? t.ios2 : t.gen2;
    m.classList.add('on');
  }
  m.addEventListener('click', function(e){ if (e.target === m || e.target.tagName === 'BUTTON') m.classList.remove('on'); });
  bar.querySelector('.go').addEventListener('click', function(){
    if (ev) { ev.prompt(); ev.userChoice.then(function(c){ if (c.outcome === 'accepted') bar.classList.remove('on'); }); ev = null; } else help();
  });
  bar.querySelector('.x').addEventListener('click', function(){ bar.classList.remove('on'); try { localStorage.setItem(K, Date.now()); } catch (e) {} });
  window.addEventListener('beforeinstallprompt', function(e){ e.preventDefault(); ev = e; });
  function install(){ if (ev) { ev.prompt(); ev.userChoice.then(function(c){ if (c.outcome === 'accepted') bar.classList.remove('on'); }); ev = null; } else help(); }
  window.mlInstall = install;
  document.addEventListener('click', function(e){ var a = e.target.closest && e.target.closest('a[href$="#install"]'); if (a) { e.preventDefault(); install(); } });
  window.addEventListener('appinstalled', function(){ bar.classList.remove('on'); });
  function mount(){ document.body.insertBefore(bar, document.body.firstChild); document.body.appendChild(m); if (!closedRecently()) bar.classList.add('on'); }
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
</script>"""


def apply(here):
    dist = os.path.join(here, "dist")
    for f in ICONS:
        p = os.path.join(here, f)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(dist, f))
    for lang in ("en", "es", "fr"):
        base = "/" if lang == "en" else f"/{lang}/"
        mf = {"name": NAME[lang], "short_name": "MarketLights", "description": DESC[lang], "lang": lang,
              "id": base, "start_url": base + "?source=app", "scope": "/", "display": "standalone",
              "background_color": "#121416", "theme_color": "#121416",
              "icons": [{"src": "/app-icon-192.png", "sizes": "192x192", "type": "image/png"},
                        {"src": "/app-icon-512.png", "sizes": "512x512", "type": "image/png"},
                        {"src": "/app-icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
        name = "manifest.webmanifest" if lang == "en" else f"manifest-{lang}.webmanifest"
        json.dump(mf, open(os.path.join(dist, name), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(dist, "sw.js"), "w").write(SW)
    js = JS.replace("__T__", json.dumps(T, ensure_ascii=False))
    n = 0
    for root, _d, files in os.walk(dist):
        for fn in files:
            if not fn.endswith(".html") or fn == "404.html" and False:
                continue
            fp = os.path.join(root, fn)
            rel = os.path.relpath(fp, dist).replace(os.sep, "/")
            if rel.startswith("embed/"):
                continue  # the widget shown on other sites gets no install strip
            h = open(fp, encoding="utf-8").read()
            if 'rel="manifest"' in h or "</head>" not in h:
                continue
            lang = "es" if rel.startswith("es/") else "fr" if rel.startswith("fr/") else "en"
            mfh = "/manifest.webmanifest" if lang == "en" else f"/manifest-{lang}.webmanifest"
            h = h.replace("</head>", HEAD.format(mf=mfh) + CSS + "\n</head>", 1).replace("</body>", js + "\n</body>", 1)
            open(fp, "w", encoding="utf-8").write(h)
            n += 1
    return n
