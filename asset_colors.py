"""One colour per market on every page (agreed with the owner, 25 Dec 2026).
Wherever a market's name appears in white or grey text on a dark background (titles, questions,
buttons, menus, footer links, guides, news), it is shown in that market's colour, the same colour
as its card on the home page. Text that already has its own colour, or sits on a light button, is left alone.
Runs in the browser, so it also covers text written by page scripts and the Spanish and French versions."""

COLORS = {"btc": "#f7931a", "eth": "#7f9cff", "sol": "#b98aff", "gold": "#ffd24a",
          "spx": "#3d7bff", "ndq": "#22c1dc", "dji": "#5ee07a"}

JS = r"""<script>/* market names in their colours */
(function(){
var C=%COLORS%,LG=(document.documentElement.lang||'en').slice(0,2);
var P=[['btc',/\b(Bitcoin|BITCOIN|BTC)\b/],['eth',/\b(Ethereum|ETHEREUM|Ether|ETH)\b/],['sol',/\b(Solana|SOLANA|SOL)\b/],
['spx',/(S&P\s?500|\bSPX\b)/],['ndq',/\b(Nasdaq|NASDAQ|NDX)\b/],['dji',/\b(Dow Jones|DOW JONES|DJI|DJIA)\b/],
['gold',LG==='fr'?/(?:^|[\s(«"])(Or|OR)(?=[\s,.:;!?»)]|$)|(?:[lLdD]['\u2019])(or|OR)\b/:LG==='es'?/\b(Oro|oro|ORO)\b/:/\b(Gold|gold|GOLD)\b/]];
var SKIP=/^(SCRIPT|STYLE|TEXTAREA|INPUT|SELECT|OPTION|svg|SVG|TITLE|NOSCRIPT|CODE|PRE)$/;
function rgb(s){var m=s&&s.match(/rgba?\(([^)]+)\)/);if(!m)return null;var p=m[1].split(',').map(parseFloat);return p.length>3&&p[3]===0?null:p}
function neutral(el){var c=rgb(getComputedStyle(el).color);if(!c)return false;var mx=Math.max(c[0],c[1],c[2]),mn=Math.min(c[0],c[1],c[2]);return mn>=140&&mx-mn<=40}
function darkBg(el){for(var e=el;e&&e.nodeType===1;e=e.parentElement){var cs=getComputedStyle(e);if(cs.backgroundImage&&cs.backgroundImage!=='none')return true;var b=rgb(cs.backgroundColor);if(b){return (0.299*b[0]+0.587*b[1]+0.114*b[2])<110}}return true}
function ok(el){for(var e=el;e&&e.nodeType===1;e=e.parentElement){if(SKIP.test(e.tagName)||e.classList.contains('acol')||e.hasAttribute('data-nocol')||e.closest&&e.closest('.tabbar,.langs,[contenteditable]'))return false;if(e===document.body)break}return neutral(el)&&darkBg(el)}
function first(t){var best=null;P.forEach(function(p){var m=p[1].exec(t);if(m){var w=m[1]||m[2]||m[3];var i=m.index+m[0].indexOf(w);if(best===null||i<best.i)best={i:i,w:w,k:p[0]}}});return best}
function doNode(n){var t=n.nodeValue;if(!t||t.length<2)return;var f=first(t);if(!f)return;var el=n.parentElement;if(!el||!ok(el))return;
var frag=document.createDocumentFragment(),rest=t,guard=0;while(rest&&guard++<20){var g=first(rest);if(!g){frag.appendChild(document.createTextNode(rest));break}
if(g.i)frag.appendChild(document.createTextNode(rest.slice(0,g.i)));var s=document.createElement('span');s.className='acol';s.style.setProperty('color',C[g.k],'important');s.style.setProperty('font','inherit','important');s.textContent=g.w;frag.appendChild(s);rest=rest.slice(g.i+g.w.length)}
n.parentNode.replaceChild(frag,n)}
function walk(root){if(!root)return;if(root.nodeType===3){doNode(root);return}if(root.nodeType!==1||SKIP.test(root.tagName)||root.classList&&root.classList.contains('acol'))return;
var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),a=[];while(w.nextNode())a.push(w.currentNode);a.forEach(doNode)}
function run(){walk(document.body)}
var q=null;function later(){if(q)return;q=setTimeout(function(){q=null;run()},350)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
setTimeout(run,1200);
new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var t=ms[i].target;if(!(t.classList&&t.classList.contains('acol'))){later();return}}}).observe(document.documentElement,{childList:true,subtree:true,characterData:true});
})();</script>"""


def tag():
    import json
    return JS.replace("%COLORS%", json.dumps(COLORS))
