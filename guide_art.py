"""Original topic pictures for the guides (inline SVG, 1200x560). Drawn in code: no stock photos, no copyright issues.
ART[slug] -> SVG string. Used at the top of each guide."""
BG = "#121418"; CARD = "#1B1E24"; GOLD = "#E2B85C"; GRN = "#6FBF8E"; RED = "#D9776F"; AMB = "#E8A33D"; MUTE = "#9AA3B2"; TXT = "#E6E8EB"; LINE = "#2A2E36"
F = "font-family='Inter,Arial,sans-serif'"

def wrap(inner, title):
    return (f"<svg class='gart' style='width:100%;height:auto;display:block;margin:0 0 20px;border-radius:16px' viewBox='0 0 1200 560' role='img' aria-label='{title}' xmlns='http://www.w3.org/2000/svg'>"
            f"<rect width='1200' height='560' rx='28' fill='{BG}'/>"
            + "".join(f"<line x1='60' y1='{y}' x2='1140' y2='{y}' stroke='{LINE}' stroke-width='2'/>" for y in (140, 240, 340, 440))
            + inner + "</svg>")

def path(pts):
    return "M" + " L".join(f"{x},{y}" for x, y in pts)

def crash():
    pts = [(80,420),(160,360),(240,300),(320,220),(400,150),(450,120),(500,170),(560,230),(620,300),(680,350),(740,400),(790,450),(830,470),(880,430),(940,450),(1000,440),(1060,445),(1120,435)]
    s = f"<path d='{path(pts)}' fill='none' stroke='{RED}' stroke-width='10' stroke-linejoin='round' stroke-linecap='round'/>"
    s += f"<circle cx='450' cy='120' r='14' fill='{GOLD}'/><text x='450' y='92' {F} font-size='34' font-weight='800' fill='{GOLD}' text-anchor='middle'>TOP</text>"
    s += f"<circle cx='830' cy='470' r='14' fill='{AMB}'/><text x='830' y='525' {F} font-size='34' font-weight='800' fill='{AMB}' text-anchor='middle'>BOTTOM</text>"
    s += f"<rect x='900' y='380' width='230' height='110' rx='14' fill='none' stroke='{MUTE}' stroke-width='3' stroke-dasharray='10 8'/><text x='1015' y='370' {F} font-size='26' fill='{MUTE}' text-anchor='middle'>slow base</text>"
    s += f"<text x='640' y='210' {F} font-size='64' font-weight='900' fill='{RED}'>−80%</text>"
    return wrap(s, "Bitcoin price falling from a top to a bottom, then moving sideways")

def rsi():
    import math
    cx, cy, r = 600, 470, 330
    def arc(a0, a1, col):
        p0 = (cx + r*math.cos(math.radians(180-a0*1.8)), cy - r*math.sin(math.radians(180-a0*1.8)))
        p1 = (cx + r*math.cos(math.radians(180-a1*1.8)), cy - r*math.sin(math.radians(180-a1*1.8)))
        return f"<path d='M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}' fill='none' stroke='{col}' stroke-width='60'/>"
    s = arc(0, 30, GRN) + arc(30, 70, MUTE) + arc(70, 100, RED)
    a = math.radians(180 - 78*1.8)
    s += f"<line x1='{cx}' y1='{cy}' x2='{cx+260*math.cos(a):.1f}' y2='{cy-260*math.sin(a):.1f}' stroke='{TXT}' stroke-width='12' stroke-linecap='round'/><circle cx='{cx}' cy='{cy}' r='22' fill='{TXT}'/>"
    s += f"<text x='230' y='520' {F} font-size='34' font-weight='800' fill='{GRN}'>30 oversold</text><text x='970' y='520' {F} font-size='34' font-weight='800' fill='{RED}' text-anchor='end'>overbought 70</text>"
    s += f"<text x='600' y='70' {F} font-size='44' font-weight='900' fill='{GOLD}' text-anchor='middle'>RSI 78</text>"
    return wrap(s, "RSI gauge from 0 to 100 with oversold and overbought zones")

def sr():
    s = f"<rect x='60' y='120' width='1080' height='40' fill='{RED}' opacity='.25'/><text x='1130' y='110' {F} font-size='32' font-weight='800' fill='{RED}' text-anchor='end'>RESISTANCE</text>"
    s += f"<rect x='60' y='400' width='1080' height='40' fill='{GRN}' opacity='.25'/><text x='1130' y='480' {F} font-size='32' font-weight='800' fill='{GRN}' text-anchor='end'>SUPPORT</text>"
    pts = [(80,380),(170,300),(260,145),(330,230),(420,415),(500,300),(590,140),(660,260),(760,420),(850,330),(940,150),(1010,240),(1120,300)]
    s += f"<path d='{path(pts)}' fill='none' stroke='{GOLD}' stroke-width='10' stroke-linejoin='round'/>"
    for x, y in [(260,145),(590,140),(940,150)]: s += f"<circle cx='{x}' cy='{y}' r='12' fill='{RED}'/>"
    for x, y in [(420,415),(760,420)]: s += f"<circle cx='{x}' cy='{y}' r='12' fill='{GRN}'/>"
    return wrap(s, "Price bouncing between a support floor and a resistance ceiling")

def fng():
    import math
    cx, cy, r = 600, 480, 340
    cols = ["#B94A44", RED, AMB, "#9DBE6E", GRN]
    s = ""
    for i, c in enumerate(cols):
        a0, a1 = 180 - i*36, 180 - (i+1)*36
        p0 = (cx + r*math.cos(math.radians(a0)), cy - r*math.sin(math.radians(a0)))
        p1 = (cx + r*math.cos(math.radians(a1)), cy - r*math.sin(math.radians(a1)))
        s += f"<path d='M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}' fill='none' stroke='{c}' stroke-width='70'/>"
    a = math.radians(180 - 12*1.8)
    s += f"<line x1='{cx}' y1='{cy}' x2='{cx+270*math.cos(a):.1f}' y2='{cy-270*math.sin(a):.1f}' stroke='{TXT}' stroke-width='12' stroke-linecap='round'/><circle cx='{cx}' cy='{cy}' r='22' fill='{TXT}'/>"
    s += f"<text x='180' y='540' {F} font-size='36' font-weight='900' fill='{RED}'>FEAR</text><text x='1020' y='540' {F} font-size='36' font-weight='900' fill='{GRN}' text-anchor='end'>GREED</text>"
    s += f"<text x='600' y='70' {F} font-size='44' font-weight='900' fill='{GOLD}' text-anchor='middle'>Extreme fear · 12</text>"
    return wrap(s, "Fear and greed meter with the needle in extreme fear")

def steps():
    pts = [(80,200),(200,300),(300,420),(380,450),(460,400),(560,330),(660,250),(760,170),(850,120),(940,170),(1040,140),(1120,160)]
    s = f"<path d='{path(pts)}' fill='none' stroke='{MUTE}' stroke-width='8' stroke-linejoin='round'/>"
    for i, (x, y) in enumerate([(240,345),(330,430),(420,435)]):
        s += f"<circle cx='{x}' cy='{y}' r='26' fill='{GRN}'/><text x='{x}' y='{y+11}' {F} font-size='30' font-weight='900' fill='{BG}' text-anchor='middle'>B</text>"
    for x, y in [(760,170),(850,120),(1040,140)]:
        s += f"<circle cx='{x}' cy='{y}' r='26' fill='{RED}'/><text x='{x}' y='{y+11}' {F} font-size='30' font-weight='900' fill='{BG}' text-anchor='middle'>S</text>"
    s += f"<text x='330' y='520' {F} font-size='34' font-weight='800' fill='{GRN}' text-anchor='middle'>buy in steps</text><text x='900' y='70' {F} font-size='34' font-weight='800' fill='{RED}' text-anchor='middle'>sell in steps</text>"
    return wrap(s, "Price chart with buys in steps near the bottom and sells in steps near the top")

def goldbtc():
    s = f"<line x1='600' y1='130' x2='600' y2='470' stroke='{MUTE}' stroke-width='10'/><rect x='520' y='470' width='160' height='24' rx='8' fill='{MUTE}'/>"
    s += f"<line x1='280' y1='190' x2='920' y2='150' stroke='{MUTE}' stroke-width='10' stroke-linecap='round'/>"
    s += f"<polygon points='190,330 370,330 340,250 220,250' fill='{GOLD}'/><text x='280' y='305' {F} font-size='34' font-weight='900' fill='{BG}' text-anchor='middle'>GOLD</text>"
    s += f"<line x1='280' y1='190' x2='280' y2='250' stroke='{MUTE}' stroke-width='4'/><line x1='920' y1='150' x2='920' y2='210' stroke='{MUTE}' stroke-width='4'/>"
    s += f"<circle cx='920' cy='290' r='80' fill='{AMB}'/><text x='920' y='318' {F} font-size='84' font-weight='900' fill='{BG}' text-anchor='middle'>₿</text>"
    s += f"<text x='280' y='420' {F} font-size='32' font-weight='800' fill='{GOLD}' text-anchor='middle'>steady</text><text x='920' y='430' {F} font-size='32' font-weight='800' fill='{AMB}' text-anchor='middle'>volatile</text>"
    return wrap(s, "A gold bar and a Bitcoin coin on a balance scale")

def metals():
    s = ""
    for x, sym, name, col in [(280, "Ag", "Silver", "#C9CED6"), (600, "Pt", "Platinum", "#A9B4C2"), (920, "Pd", "Palladium", "#BFB3A2")]:
        s += f"<circle cx='{x}' cy='280' r='130' fill='{col}'/><circle cx='{x}' cy='280' r='108' fill='none' stroke='{BG}' stroke-width='4' opacity='.4'/>"
        s += f"<text x='{x}' y='310' {F} font-size='90' font-weight='900' fill='{BG}' text-anchor='middle'>{sym}</text>"
        s += f"<text x='{x}' y='470' {F} font-size='38' font-weight='800' fill='{TXT}' text-anchor='middle'>{name}</text>"
    return wrap(s, "Silver, platinum and palladium coins")

def oil():
    s = f"<rect x='140' y='160' width='260' height='330' rx='26' fill='{CARD}' stroke='{GOLD}' stroke-width='6'/>"
    for y in (230, 325, 420): s += f"<line x1='140' y1='{y}' x2='400' y2='{y}' stroke='{GOLD}' stroke-width='6'/>"
    s += f"<text x='270' y='130' {F} font-size='36' font-weight='900' fill='{GOLD}' text-anchor='middle'>OIL</text>"
    pts = [(480,380),(560,330),(630,360),(700,260),(770,300),(840,200),(910,260),(980,170),(1050,230),(1120,190)]
    s += f"<path d='{path(pts)}' fill='none' stroke='{AMB}' stroke-width='10' stroke-linejoin='round'/>"
    s += f"<text x='800' y='480' {F} font-size='34' font-weight='800' fill='{MUTE}' text-anchor='middle'>Brent · WTI</text>"
    return wrap(s, "An oil barrel next to a swinging price line")

def vix():
    pts = [(80,420),(200,410),(300,425),(400,400),(470,390),(520,140),(560,90),(610,250),(680,340),(760,380),(860,395),(960,405),(1120,400)]
    s = f"<path d='{path(pts)}' fill='none' stroke='{RED}' stroke-width='10' stroke-linejoin='round'/>"
    s += f"<line x1='60' y1='300' x2='1140' y2='300' stroke='{AMB}' stroke-width='4' stroke-dasharray='14 10'/><text x='1130' y='290' {F} font-size='28' font-weight='800' fill='{AMB}' text-anchor='end'>30 = fear</text>"
    s += f"<text x='560' y='70' {F} font-size='44' font-weight='900' fill='{RED}' text-anchor='middle'>VIX 80</text>"
    s += f"<text x='240' y='490' {F} font-size='30' font-weight='800' fill='{GRN}' text-anchor='middle'>calm</text><text x='560' y='510' {F} font-size='30' font-weight='800' fill='{RED}' text-anchor='middle'>panic spike</text>"
    return wrap(s, "VIX line jumping in a panic spike above the fear line")

def inflation():
    s = ""
    for i, (h, yr) in enumerate([(300, "Today"), (255, "5 years"), (222, "10 years")]):
        x = 230 + i*370
        w = 220 * h / 300
        s += f"<rect x='{x - w/2:.0f}' y='{460-h}' width='{w:.0f}' height='{h}' rx='16' fill='{GRN if i==0 else (AMB if i==1 else RED)}' opacity='.9'/>"
        s += f"<text x='{x}' y='{440-h/2+20:.0f}' {F} font-size='56' font-weight='900' fill='{BG}' text-anchor='middle'>$</text>"
        s += f"<text x='{x}' y='510' {F} font-size='34' font-weight='800' fill='{TXT}' text-anchor='middle'>{yr}</text>"
    s += f"<text x='600' y='80' {F} font-size='40' font-weight='900' fill='{GOLD}' text-anchor='middle'>Same money, less to buy</text>"
    return wrap(s, "A banknote shrinking over 10 years of inflation")

ART = {"anatomy-of-a-bitcoin-crash": crash, "rsi-explained": rsi, "support-and-resistance": sr, "fear-and-greed-index": fng,
       "buy-low-sell-high-in-steps": steps, "gold-vs-bitcoin": goldbtc, "silver-platinum-palladium": metals,
       "oil-prices-explained": oil, "what-the-vix-tells-you": vix, "inflation-and-your-savings": inflation}

def art(slug):
    f = ART.get(slug)
    return f() if f else ""
