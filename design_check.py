"""MarketLights design check. Run against a local build before EVERY publish:
    python3 design_check.py http://localhost:8765
Fails (exit 1) if any page breaks the agreed design rules (claude/marketlights-design-rules.md)."""
import asyncio, sys
from playwright.async_api import async_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765").rstrip("/")
PAGES = ["/", "/es/", "/fr/", "/compare/", "/fr/compare/", "/es/compare/", "/gold/", "/bitcoin-rainbow-chart/", "/guides/", "/news/", "/es/bitcoin-dca-calculator/"]

JS = r"""() => {
  const bad = [];
  const vis = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  // 1. no readable text smaller than 13px
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const small = new Set();
  while (walker.nextNode()) { const n = walker.currentNode, e = n.parentElement;
    if (!e || !n.textContent.trim() || !vis(e) || e.closest('svg, script, style, .ad, ins, .qtip, .coin, .info')) continue;
    const fs = parseFloat(getComputedStyle(e).fontSize); if (fs < 12.5) small.add(e.tagName.toLowerCase() + '.' + (e.className || '').toString().split(' ')[0] + ' ' + fs + 'px "' + n.textContent.trim().slice(0, 30) + '"'); }
  small.forEach((s) => bad.push('TEXT TOO SMALL: ' + s));
  // 2. all topic titles (level 2) identical size
  const l2 = [...document.querySelectorAll('.l2')].filter(vis).map((h) => getComputedStyle(h).fontSize);
  if (new Set(l2).size > 1) bad.push('TOPIC TITLES NOT UNIFORM: ' + [...new Set(l2)].join(', '));
  // 3. every sub-heading or feature-box title is a level-2 title
  document.querySelectorAll('.msub, .chsec').forEach((h) => { if (vis(h) && !h.classList.contains('l2')) bad.push('SUBHEADING WITHOUT L2 STYLE: ' + h.textContent.trim()); });
  // 4. all box titles (level 3) identical size
  const l3 = [...document.querySelectorAll('.tile .k, .rtile .k, .dtile .k, .bh:not(.l2)')].filter(vis).map((h) => getComputedStyle(h).fontSize);
  if (new Set(l3).size > 1) bad.push('BOX TITLES NOT UNIFORM: ' + [...new Set(l3)].join(', '));
  // 5. every visible section is in the top menu
  const nav = [...document.querySelectorAll('nav.topnav a')].map((a) => a.getAttribute('href') || '');
  document.querySelectorAll('.msec').forEach((s) => { if (!s.hidden && !nav.some((h) => h.endsWith('#' + s.id))) bad.push('SECTION NOT IN TOP MENU: #' + s.id); });
  // 6. every section with topics has its "In this section" links
  document.querySelectorAll('.msec').forEach((s) => { if (!s.hidden && s.querySelectorAll('.l2').length && !s.querySelector('.subnav')) bad.push('SECTION WITHOUT TOPIC LINKS: #' + s.id); });
  // 7. every hover chart has a visible hint
  document.querySelectorAll('.cotbox, .card .figwrap, #rb_chart').forEach((b) => { if (vis(b) && b.querySelector('svg, canvas') && !b.querySelector('.chhint') && !(b.nextElementSibling && b.nextElementSibling.classList.contains('chhint')) && !(b.parentElement && b.parentElement.querySelector(':scope > .chhint'))) bad.push('CHART WITHOUT HOVER HINT: ' + (b.id || b.className)); });
  // 8. section comments big enough
  document.querySelectorAll('.mnote').forEach((m) => { if (vis(m) && parseFloat(getComputedStyle(m).fontSize) < 16.5) bad.push('SECTION COMMENT TOO SMALL'); });
  // 9. one colour per market (rule of 25 Dec 2026): no market name left in white or grey text
  const MK = /\b(Bitcoin|Ethereum|Solana|Nasdaq|Dow Jones|Silver|silver|Plata|plata|Platinum|Platino|Platine|Palladium|Paladio|Oil|oil|Brent|WTI|Crypto|crypto|Cripto|cripto|Dollar|dollar)\b|S&P 500|Pétrole|pétrole|Petróleo|petróleo|Dólar|dólar/;
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (tw.nextNode()) { const t = tw.currentNode, e = t.parentElement;
    if (!MK.test(t.nodeValue) || !e || e.closest('script, style, svg, option, select, title, textarea, input, .acol, .tabbar, .langs') || !vis(e)) continue;
    const c = getComputedStyle(e).color.match(/\d+/g).map(Number), mx = Math.max(c[0], c[1], c[2]), mn = Math.min(c[0], c[1], c[2]);
    if (mn >= 140 && mx - mn <= 40) bad.push('MARKET NAME NOT IN ITS COLOUR: "' + t.nodeValue.trim().slice(0, 40) + '"'); }
  // 10. the market colours are the agreed palette (asset_colors.py), nothing else
  const PAL = ['rgb(247, 147, 26)', 'rgb(127, 156, 255)', 'rgb(185, 138, 255)', 'rgb(255, 210, 74)', 'rgb(61, 123, 255)', 'rgb(34, 193, 220)', 'rgb(94, 224, 122)',
               'rgb(111, 230, 216)', 'rgb(255, 122, 200)', 'rgb(255, 90, 60)', 'rgb(201, 138, 58)', 'rgb(79, 209, 255)', 'rgb(133, 187, 101)', 'rgb(168, 85, 247)'];
  document.querySelectorAll('.acol').forEach((x) => { if (x.classList.contains('acol-xag')) { if (!getComputedStyle(x).backgroundImage.includes('gradient')) bad.push('SILVER NOT METALLIC: ' + x.textContent); return; }
    const c = getComputedStyle(x).color; if (!PAL.includes(c)) bad.push('MARKET COLOUR OUTSIDE THE PALETTE: ' + x.textContent + ' ' + c); });
  // 11. every capsule in the More menu has its icon on the right; Sovereign Check has its logo
  document.querySelectorAll('#msheet > div > a').forEach((a) => { if (!a.querySelector('.mic')) bad.push('MORE MENU CAPSULE WITHOUT ICON: ' + a.textContent.trim()); });
  const scm = document.querySelector('#msheet a[href*="sovereigncheck.com"]'); if (scm && !scm.querySelector('img[src*="sc-logo"]')) bad.push('SOVEREIGN CHECK WITHOUT LOGO IN MORE MENU');
  // 12. Sovereign Check banner: logo shown, share buttons on one row
  const sb = document.querySelector('.scban');
  if (sb) { const lg = sb.querySelector('.scban-brand img'); if (!lg || !lg.complete || !lg.naturalWidth) bad.push('SOVEREIGN CHECK BANNER WITHOUT LOGO');
    const rows = new Set([...sb.querySelectorAll('.shi')].map((x) => Math.round(x.getBoundingClientRect().top))); if (rows.size > 1) bad.push('SHARE BUTTONS ON ' + rows.size + ' ROWS'); }
  return bad;
}"""


async def main():
    fails = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for w in (1300, 412, 390, 360):
            for path in PAGES:
                pg = await b.new_page(viewport={"width": w, "height": 900})
                try:
                    await pg.goto(BASE + path, wait_until="networkidle", timeout=30000)
                except Exception:
                    await pg.goto(BASE + path, wait_until="load", timeout=30000)
                await pg.wait_for_timeout(1800)  # let the market-colour script run
                bad = await pg.evaluate(JS)
                for x in bad[:400]:
                    print(f"[{w}px {path}] {x}")
                fails += len(bad)
                await pg.close()
        await b.close()
    print("DESIGN CHECK:", "PASS" if not fails else f"FAIL ({fails} problems)")
    sys.exit(1 if fails else 0)

asyncio.run(main())
