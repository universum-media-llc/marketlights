"""Homepage helpers (3 Dec 2026): an "I want to…" question picker and a guided tour, EN/ES/FR.

Plain words: under the tool bar, a row of question buttons takes people straight to the right place.
The last button, "Show me around", starts a 9-step tour that highlights each part of the page with a
short bubble (Next / Back / Skip). First-time visitors get a small offer to take the tour; it never
shows again once they skip or finish it.
"""
import json

LI = {"en": 0, "es": 1, "fr": 2}
Q = [("/bitcoin/", "₿", ("Is Bitcoin cheap now?", "¿Está barato Bitcoin ahora?", "Le Bitcoin est-il bon marché ?")),
     ("/sp500/", "📈", ("Are stocks rising?", "¿Sube la bolsa?", "La Bourse monte-t-elle ?")),
     ("/gold/", "🥇", ("Gold price today", "Precio del oro hoy", "Prix de l'or aujourd'hui")),
     ("#recwrap", "⚠️", ("Is a recession coming?", "¿Viene una recesión?", "Une récession arrive-t-elle ?")),
     ("#debt", "🏛️", ("How big is US debt?", "¿Cuánto debe EE. UU.?", "Quelle est la dette américaine ?")),
     ("#rates", "💵", ("Dollar, rates & inflation", "Dólar, tipos e inflación", "Dollar, taux et inflation")),
     ("#toolbar", "🧮", ("Calculators", "Calculadoras", "Calculateurs")),
     ("/guides/how-the-lights-work/", "🚦", ("How do the lights work?", "¿Cómo funcionan los semáforos?", "Comment marchent les feux ?"))]
T = {"title": ("What do you want to know?", "¿Qué quieres saber?", "Que voulez-vous savoir ?"),
     "tour": ("Show me around", "Enséñame la web", "Faites-moi visiter"),
     "next": ("Next", "Siguiente", "Suivant"), "back": ("Back", "Atrás", "Retour"), "skip": ("Skip", "Saltar", "Passer"), "done": ("Done", "Listo", "Terminé"),
     "offer": ("New here? Take the 1-minute tour.", "¿Nuevo aquí? Haz la visita de 1 minuto.", "Nouveau ici ? Faites la visite d'une minute."),
     "offer_go": ("Start the tour", "Empezar la visita", "Commencer la visite")}
STEPS = [
    ("#board", ("The whole market in one look", "Todo el mercado de un vistazo", "Tout le marché en un coup d'œil"),
     ("Every market gets one light a day: green = rising, amber = caution or possible bottom, red = falling or overheated. Tap any button to jump to its details.",
      "Cada mercado recibe una luz al día: verde = subiendo, ámbar = precaución o posible suelo, rojo = cayendo o sobrecalentado. Toca cualquier botón para ir a sus detalles.",
      "Chaque marché reçoit un feu par jour : vert = en hausse, orange = prudence ou creux possible, rouge = en baisse ou en surchauffe. Touchez un bouton pour voir le détail.")),
    ("#crypto", ("Crypto", "Cripto", "Crypto"),
     ("Bitcoin, Ethereum and Solana: light, live price, trend, momentum and where support and resistance sit.",
      "Bitcoin, Ethereum y Solana: luz, precio en vivo, tendencia, impulso y dónde están los soportes y resistencias.",
      "Bitcoin, Ethereum et Solana : feu, prix en direct, tendance, élan, supports et résistances.")),
    ("#stocks", ("Stocks", "Bolsa", "Actions"),
     ("The S&P 500, Nasdaq and Dow Jones, plus the VIX fear index.", "El S&P 500, el Nasdaq y el Dow Jones, más el índice del miedo VIX.", "Le S&P 500, le Nasdaq et le Dow Jones, plus l'indice de la peur VIX.")),
    ("#commodities", ("Gold, metals and energy", "Oro, metales y energía", "Or, métaux et énergie"),
     ("Gold, silver, platinum, palladium, oil and gas, plus who is selling gold and what moves it.",
      "Oro, plata, platino, paladio, petróleo y gas, además de quién vende oro y qué lo mueve.",
      "Or, argent, platine, palladium, pétrole et gaz, plus qui vend de l'or et ce qui le fait bouger.")),
    ("#rates", ("Dollar, rates and inflation", "Dólar, tipos e inflación", "Dollar, taux et inflation"),
     ("The forces behind every market: the US dollar, interest rates, inflation and money supply.",
      "Las fuerzas detrás de cada mercado: el dólar, los tipos de interés, la inflación y la cantidad de dinero.",
      "Les forces derrière chaque marché : le dollar, les taux d'intérêt, l'inflation et la masse monétaire.")),
    ("#debt", ("Debt and recession", "Deuda y recesión", "Dette et récession"),
     ("The live US debt clock and three recession warning signs, combined into one light.",
      "El reloj de la deuda de EE. UU. en vivo y tres señales de recesión, combinadas en una luz.",
      "L'horloge de la dette américaine en direct et trois signaux de récession, réunis en un feu.")),
    ("#toolbar", ("Free tools", "Herramientas gratis", "Outils gratuits"),
     ("Market pages, calculators and converters: gold per gram, Bitcoin DCA, currency converter and more.",
      "Páginas de mercados, calculadoras y conversores: oro por gramo, DCA de Bitcoin, conversor de divisas y más.",
      "Pages marchés, calculateurs et convertisseurs : or au gramme, DCA Bitcoin, convertisseur de devises et plus.")),
    (".sharebar", ("Share today's lights", "Comparte los semáforos de hoy", "Partagez les feux du jour"),
     ("Send today's picture to friends on WhatsApp, Telegram or X.", "Envía la imagen de hoy a tus amigos por WhatsApp, Telegram o X.", "Envoyez l'image du jour à vos amis par WhatsApp, Telegram ou X.")),
    ("#mlapp", ("Keep it one tap away", "Tenlo a un toque", "Gardez-le à portée de doigt"),
     ("Install MarketLights as an app on your phone or computer. Free. Information only, not financial advice.",
      "Instala MarketLights como app en tu móvil u ordenador. Gratis. Solo información, no asesoramiento financiero.",
      "Installez MarketLights comme une appli sur votre téléphone ou ordinateur. Gratuit. Information uniquement, pas un conseil financier.")),
]

CSS = """<style>
.qpick{margin:14px 0 0;padding:12px 14px;border:2.5px solid var(--gl);border-radius:12px;background:var(--panel)}
.qpick>b{display:block;font:800 15px Inter,sans-serif;color:#ffd24a;margin-bottom:9px}
.qpick .qs{display:flex;flex-wrap:wrap;gap:8px}
.qpick a,.qpick button{display:inline-flex;align-items:center;gap:7px;font:700 14.5px Inter,sans-serif;color:var(--ink);text-decoration:none;padding:8px 13px;border:2.5px solid var(--gl);border-radius:999px;background:transparent;cursor:pointer}
.qpick a:hover{border-color:#ffd24a;color:#ffd24a}
.qpick .tourbtn{background:#34d37a;color:#0c1410;border-color:#34d37a}
#tourhl{position:absolute;z-index:9998;border:3px solid #ffd24a;border-radius:14px;box-shadow:0 0 0 9999px rgba(0,0,0,.62);pointer-events:none;transition:all .25s}
#tourtip{position:absolute;z-index:9999;max-width:340px;background:#1b1e22;border:2.5px solid #c9a24a;border-radius:14px;padding:14px 16px;color:#e9edf1;font:15px/1.45 Inter,system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.5)}
#tourtip h4{margin:0 0 6px;font-size:17px;color:#ffd24a}#tourtip p{margin:0 0 12px}
#tourtip .tb{display:flex;gap:8px;align-items:center}#tourtip .tb span{margin-right:auto;color:#9aa3ad;font-size:13.5px}
#tourtip button{font:800 14px Inter,sans-serif;border-radius:999px;padding:7px 14px;cursor:pointer;border:2.5px solid #3a3f46;background:none;color:#e9edf1}
#tourtip .tn{background:#34d37a;color:#0c1410;border-color:#34d37a}
@media(max-width:760px){#touroffer{bottom:92px!important;right:12px;left:12px!important}}#touroffer{position:fixed;left:16px;bottom:16px;z-index:9000;display:none;gap:10px;align-items:center;background:#1b1e22;border:2.5px solid #c9a24a;border-radius:14px;padding:10px 12px;color:#e9edf1;font:600 14.5px Inter,system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.45)}
#touroffer.on{display:flex}#touroffer button{font:800 14px Inter,sans-serif;border-radius:999px;padding:7px 13px;cursor:pointer;border:0}
#touroffer .go{background:#34d37a;color:#0c1410}#touroffer .x{background:none;color:#9aa3ad;font-size:19px;padding:2px 6px}
@media(max-width:600px){#tourtip{max-width:calc(100vw - 24px)}#touroffer{left:10px;right:90px;bottom:12px;font-size:13.5px}}
</style>"""


def picker(lang):
    i = LI[lang]
    p = "" if lang == "en" else f"/{lang}"
    links = "".join(f'<a href="{(p + h) if h.startswith("/") else h}"><span aria-hidden="true">{e}</span>{t[i]}</a>' for h, e, t in Q)
    return (CSS + f'<div class="qpick" id="qpick"><b>{T["title"][i]}</b><div class="qs">{links}'
            f'<button type="button" class="tourbtn" data-tour>🧭 {T["tour"][i]}</button></div></div>' + script(lang))


def script(lang):
    i = LI[lang]
    steps = [{"s": s, "t": t[i], "p": d[i]} for s, t, d in STEPS]
    tx = {k: v[i] for k, v in T.items()}
    return ("<script>(function(){var S=" + json.dumps(steps, ensure_ascii=False) + ",X=" + json.dumps(tx, ensure_ascii=False) + ";"
            "var K='ml_tour_seen',hl,tip,k=0,list=[];"
            "function seen(){try{localStorage.setItem(K,'1')}catch(e){}}"
            "function end(){if(hl)hl.remove();if(tip)tip.remove();hl=tip=null;seen();}"
            "function show(n){k=n;var st=list[k],el=document.querySelector(st.s);if(!el){return n<list.length-1?show(n+1):end();}"
            "var r0=el.getBoundingClientRect();window.scrollTo({top:Math.max(0,r0.top+window.scrollY-90),behavior:'auto'});"
            "requestAnimationFrame(function(){setTimeout(function(){var r=el.getBoundingClientRect(),sy=window.scrollY,sx=window.scrollX;"
            "var h=Math.min(r.height,window.innerHeight*0.5);hl.style.cssText='left:'+(r.left+sx-6)+'px;top:'+(r.top+sy-6)+'px;width:'+(r.width+12)+'px;height:'+(h+12)+'px';"
            "tip.innerHTML='<h4>'+st.t+'</h4><p>'+st.p+'</p><div class=\"tb\"><span>'+(k+1)+' / '+list.length+'</span>'+(k?'<button type=\"button\" class=\"tbk\">'+X.back+'</button>':'<button type=\"button\" class=\"tsk\">'+X.skip+'</button>')+'<button type=\"button\" class=\"tn\">'+(k==list.length-1?X.done:X.next)+'</button></div>';"
            "var tw=Math.min(340,window.innerWidth-24),left=Math.max(12,Math.min(r.left+sx,sx+window.innerWidth-tw-12));"
            "var top=r.top+sy+h+14;if(r.top+h+14+tip.offsetHeight>window.innerHeight-10){top=Math.max(sy+10,r.top+sy-14-tip.offsetHeight);}"
            "if(top<sy+10){top=sy+window.innerHeight-tip.offsetHeight-12;}tip.style.left=left+'px';tip.style.top=top+'px';"
            "tip.querySelector('.tn').onclick=function(){k==list.length-1?end():show(k+1)};var b=tip.querySelector('.tbk');if(b)b.onclick=function(){show(k-1)};var s=tip.querySelector('.tsk');if(s)s.onclick=end;},60);});}"
            "function start(){var o=document.getElementById('touroffer');if(o)o.classList.remove('on');list=S.filter(function(x){var e=document.querySelector(x.s);return e&&e.offsetParent!==null;});if(!list.length)return;"
            "hl=document.createElement('div');hl.id='tourhl';tip=document.createElement('div');tip.id='tourtip';document.body.appendChild(hl);document.body.appendChild(tip);show(0);}"
            "document.addEventListener('keydown',function(e){if(e.key==='Escape'&&tip)end();});"
            "document.addEventListener('click',function(e){if(e.target.closest('[data-tour]')){e.preventDefault();start();}});"
            "window.addEventListener('load',function(){var s;try{s=localStorage.getItem(K)}catch(e){s='1'}if(s)return;var v=0;try{v=+localStorage.getItem('ml_views')||0}catch(e){}if(v<2)return;"
            "var o=document.createElement('div');o.id='touroffer';o.innerHTML='<span>🧭 '+X.offer+'</span><button type=\"button\" class=\"go\">'+X.offer_go+'</button><button type=\"button\" class=\"x\" aria-label=\"'+X.skip+'\">×</button>';"
            "document.body.appendChild(o);o.querySelector('.go').onclick=start;o.querySelector('.x').onclick=function(){o.classList.remove('on');seen();};setTimeout(function(){o.classList.add('on')},2500);});"
            "})();</script>")
