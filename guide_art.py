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
 "how-the-lights-work": ("photo-1557404763-69708cd8b9ce", "Traffic lights showing red and amber"),
 "how-to-read-the-gold-price": ("photo-1610375461246-83df859d849d", "Stacked gold bullion bars"),
 "bitcoin-cycles-explained": ("photo-1628151015968-3a4429e9ef04", "A gold Bitcoin coin on a table"),
 "dollar-rates-and-markets": ("photo-1542320728179-bda01e6f5c73", "Federal Reserve Bank building in San Francisco"),
 "us-debt-and-bonds-explained": ("photo-1520525003249-2b9cdda513bc", "The United States Capitol building in Washington"),
 "recession-signals-explained": ("photo-1498811008858-d95a730b2ffc", "A Sorry we're closed sign on a shop door"),
 "what-moves-the-gold-price": ("photo-1624365168785-c65be9114821", "Gold coins and gold bars"),
 "ethereum-explained": ("photo-1626162987518-4fee900a9323", "Silver Ether coins on a dark surface"),
 "solana-explained": ("photo-1590283603385-17ffb3a7f29f", "Crypto trading chart on a screen"),
 "bitcoin-halving-explained": ("photo-1518546305927-5a555bb7020d", "A gold-coloured Bitcoin coin"),
 "bitcoin-etfs-explained": ("photo-1761171720673-a056c26cab31", "A Bitcoin coin resting on a gold bar"),
 "stablecoins-explained": ("photo-1500496733680-167c3db69389", "A one US dollar banknote"),
 "self-custody-wallets": ("photo-1640161704729-cbe966a08476", "A pile of gold and silver bitcoin coins"),
 "candlestick-charts-explained": ("photo-1689732888407-310424e3a372", "A candlestick price chart on a dark screen"),
 "moving-averages-explained": ("photo-1745270917233-65e776a47547", "A rising stock chart with trend lines"),
 "golden-cross-and-death-cross": ("photo-1767424196045-030bbde122a4", "A hand holding a tablet showing a stock market chart"),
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


def thumb(slug):
    """Small photo for the guide cards on the /guides/ list."""
    a = ART.get(slug)
    if not a:
        return ""
    pid, alt = a
    return (f"<img src='https://images.unsplash.com/{pid}?w=480&h=280&fit=crop&auto=format&q=70' alt='{alt}' "
            f"width='480' height='280' loading='lazy'>")
