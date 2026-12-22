"""Topic photos for the guides. Free-licence photos from Unsplash (Unsplash License: free for commercial use,
no permission needed), shown from Unsplash's own image server. ART[slug] = (photo id, alt text)."""
ART = {
 "anatomy-of-a-bitcoin-crash": ("photo-1611974789855-9c2a0a7236a3", "Falling candlestick chart on a dark trading screen"),
 "rsi-explained": ("photo-1767424412548-1a1ac7f4b9bc", "Trading charts on a laptop and screens"),
 "support-and-resistance": ("photo-1649003515353-c58a239cf662", "Candlestick price chart with price levels"),
 "fear-and-greed-index": ("photo-1674156423391-a65ab2a435de", "Worried investor with his head in his hands at a computer"),
 "buy-low-sell-high-in-steps": ("photo-1772413438617-937e44f2642e", "Stacks of gold coins growing in steps with a green arrow"),
 "gold-vs-bitcoin": ("photo-1623227413711-25ee4388dae3", "A Bitcoin coin on top of gold nuggets"),
 "silver-platinum-palladium": ("photo-1641324115253-f66c552336cb", "Silver bars and silver coins"),
 "oil-prices-explained": ("photo-1516199423456-1f1e91b06f25", "Oil pump jack against a red sunset"),
 "what-the-vix-tells-you": ("photo-1770461846516-b7e5993a8e4f", "The New York Stock Exchange building on Wall Street"),
 "inflation-and-your-savings": ("photo-1526304640581-d334cdbbf45e", "A spread of US dollar banknotes"),
}

def art(slug):
    a = ART.get(slug)
    if not a:
        return ""
    pid, alt = a
    src = f"https://images.unsplash.com/{pid}?w=1200&h=560&fit=crop&auto=format&q=75"
    return (f"<figure style='margin:0 0 20px;grid-column:1/-1'><img src='{src}' alt='{alt}' width='1200' height='560' "
            f"style='width:100%;height:auto;display:block;border-radius:16px' fetchpriority='high'>"
            f"<figcaption style='font-size:14px;color:var(--mute,#9AA3B2);margin-top:6px'>Photo: Unsplash</figcaption></figure>")
