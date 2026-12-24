"""Guide articles (/guides/ and /guides/<slug>/) in English, Spanish and French.

Each guide is written in all three languages here; the menus, footer and language switcher are
handled by pages.shell + page_i18n.localize_page, like every other page.
"""
import os

GUIDES = [
 {"slug": "how-the-lights-work",
  "en": ("How the MarketLights Traffic Lights Work", "What green, amber and red mean on MarketLights, which data sets each light, and how to use them without treating them as advice.",
   """<p class="lead">Every market on MarketLights gets one light a day: <b style="color:var(--grn)">green</b>, <b style="color:var(--amb)">amber</b> or <b style="color:var(--red)">red</b>. The light describes the market's condition from price data. It is not a buy or sell signal.</p>
<h2 class="disp">What each colour means</h2>
<ul><li><b style="color:var(--grn)">Green · Rising</b>: the price is above its 50-day and 200-day averages and is not overheated.</li>
<li><b style="color:var(--amb)">Amber · Caution or possible bottom</b>: the market is moving sideways, or it is still falling but selling looks exhausted.</li>
<li><b style="color:var(--red)">Red · Falling or overheated</b>: the trend is down, or the price has risen so fast that a pullback is common.</li></ul>
<h2 class="disp">What sets the light</h2>
<p>A fixed set of rules reads the same public data every day: the <b>trend</b> (price against its 50-day and 200-day averages), <b>momentum</b> (the 14-day RSI), the crypto <b>fear &amp; greed</b> mood, how far price sits from its long-run <b>average cost</b>, and the strength of the <b>US dollar</b>. Nobody changes a light by hand.</p>
<h2 class="disp">How we tested it</h2>
<p>We ran the rules on past data (2018–2026 for Bitcoin and Ethereum, 2020–2026 for gold) and show the results on each card. For example, after "possible bottom" days Bitcoin was higher 90 days later more often than on an average day. That is a tendency, not a promise.</p>
<h2 class="disp">How to use it</h2>
<p>Use the light as a quick summary of where a market stands, then read the details on the card: trend, RSI, support and resistance. Never invest money you cannot afford to lose, and if you need advice, speak to a licensed adviser.</p>"""),
  "es": ("Cómo funcionan los semáforos de MarketLights", "Qué significan el verde, el ámbar y el rojo en MarketLights, qué datos fijan cada luz y cómo usarlas sin tomarlas como consejo.",
   """<p class="lead">Cada mercado en MarketLights recibe una luz al día: <b style="color:var(--grn)">verde</b>, <b style="color:var(--amb)">ámbar</b> o <b style="color:var(--red)">roja</b>. La luz describe el estado del mercado a partir de datos de precio. No es una señal de compra o venta.</p>
<h2 class="disp">Qué significa cada color</h2>
<ul><li><b style="color:var(--grn)">Verde · Subiendo</b>: el precio está por encima de sus medias de 50 y 200 días y no está sobrecalentado.</li>
<li><b style="color:var(--amb)">Ámbar · Precaución o posible suelo</b>: el mercado va de lado, o sigue cayendo pero la venta parece agotada.</li>
<li><b style="color:var(--red)">Rojo · Cayendo o sobrecalentado</b>: la tendencia es bajista, o el precio ha subido tan rápido que suele venir un retroceso.</li></ul>
<h2 class="disp">Qué fija la luz</h2>
<p>Un conjunto fijo de reglas lee cada día los mismos datos públicos: la <b>tendencia</b> (el precio frente a sus medias de 50 y 200 días), el <b>impulso</b> (el RSI de 14 días), el ánimo cripto de <b>miedo y codicia</b>, lo lejos que está el precio de su <b>coste medio</b> de largo plazo y la fuerza del <b>dólar</b>. Nadie cambia una luz a mano.</p>
<h2 class="disp">Cómo lo probamos</h2>
<p>Aplicamos las reglas a datos pasados (2018–2026 para Bitcoin y Ethereum, 2020–2026 para el oro) y mostramos los resultados en cada tarjeta. Por ejemplo, tras los días de "posible suelo", Bitcoin estaba más alto 90 días después con más frecuencia que en un día cualquiera. Es una tendencia, no una promesa.</p>
<h2 class="disp">Cómo usarlo</h2>
<p>Usa la luz como un resumen rápido de dónde está un mercado y luego lee los detalles de la tarjeta: tendencia, RSI, soportes y resistencias. Nunca inviertas dinero que no puedas permitirte perder y, si necesitas consejo, habla con un asesor autorizado.</p>"""),
  "fr": ("Comment fonctionnent les feux de MarketLights", "Ce que signifient le vert, l'orange et le rouge sur MarketLights, quelles données fixent chaque feu et comment les utiliser sans les prendre pour un conseil.",
   """<p class="lead">Chaque marché sur MarketLights reçoit un feu par jour : <b style="color:var(--grn)">vert</b>, <b style="color:var(--amb)">orange</b> ou <b style="color:var(--red)">rouge</b>. Le feu décrit l'état du marché à partir des données de prix. Ce n'est pas un signal d'achat ou de vente.</p>
<h2 class="disp">Ce que signifie chaque couleur</h2>
<ul><li><b style="color:var(--grn)">Vert · En hausse</b> : le prix est au-dessus de ses moyennes à 50 et 200 jours et n'est pas en surchauffe.</li>
<li><b style="color:var(--amb)">Orange · Prudence ou creux possible</b> : le marché évolue latéralement, ou il baisse encore mais les ventes semblent s'épuiser.</li>
<li><b style="color:var(--red)">Rouge · En baisse ou en surchauffe</b> : la tendance est baissière, ou le prix a monté si vite qu'un repli est fréquent.</li></ul>
<h2 class="disp">Ce qui fixe le feu</h2>
<p>Un ensemble fixe de règles lit chaque jour les mêmes données publiques : la <b>tendance</b> (le prix face à ses moyennes à 50 et 200 jours), la <b>dynamique</b> (le RSI à 14 jours), l'humeur crypto <b>peur et avidité</b>, l'écart du prix avec son <b>coût moyen</b> de long terme et la force du <b>dollar</b>. Personne ne change un feu à la main.</p>
<h2 class="disp">Comment nous l'avons testé</h2>
<p>Nous avons appliqué les règles aux données passées (2018–2026 pour Bitcoin et Ethereum, 2020–2026 pour l'or) et montrons les résultats sur chaque carte. Par exemple, après les jours de « creux possible », Bitcoin était plus haut 90 jours plus tard plus souvent qu'un jour ordinaire. C'est une tendance, pas une promesse.</p>
<h2 class="disp">Comment l'utiliser</h2>
<p>Servez-vous du feu comme d'un résumé rapide de la situation d'un marché, puis lisez les détails de la carte : tendance, RSI, supports et résistances. N'investissez jamais de l'argent que vous ne pouvez pas vous permettre de perdre et, si vous avez besoin d'un conseil, consultez un conseiller agréé.</p>""")},
 {"slug": "how-to-read-the-gold-price",
  "en": ("How to Read the Gold Price: Ounces, Grams and Karats", "The gold price explained simply: troy ounces, price per gram, 24K vs 22K vs 18K, spot price versus shop price, and what moves gold.",
   """<p class="lead">The gold price you see in the news is the <b>spot price</b>: the world market price for one <b>troy ounce</b> of pure gold, in US dollars. Everything else is worked out from that one number.</p>
<h2 class="disp">Troy ounces and grams</h2>
<p>A troy ounce is <b>31.1035 grams</b>, about 10% heavier than the ounce used for food. To get the price per gram, divide the ounce price by 31.1035. A 1 kilogram bar holds 32.15 troy ounces.</p>
<h2 class="disp">Karats: how pure is it?</h2>
<p>Purity is measured out of 24 parts. <b>24K</b> is almost pure (99.9%), <b>22K</b> is 91.7% gold, <b>18K</b> is 75% and <b>14K</b> is 58.5%. A gram of 18K jewellery therefore contains three quarters of a gram of gold.</p>
<h2 class="disp">Spot price vs shop price</h2>
<p>Shops and dealers add their margin, making charges and local taxes, so you usually pay more than spot when you buy and receive less when you sell. Ask for the weight, the karat and the making charge separately, then compare with our <a href="/gold-price-per-gram/">gold price per gram</a>.</p>
<h2 class="disp">What moves gold</h2>
<ul><li><b>The US dollar</b>: gold often rises when the dollar weakens.</li>
<li><b>Interest rates</b>: when safe bonds pay more after inflation, gold often struggles.</li>
<li><b>Fear and central banks</b>: wars, crises and central-bank buying push gold up.</li>
<li><b>Speculators</b>: big funds trading gold futures with borrowed money can push the price sharply both ways. See "Who is selling gold?" on the <a href="/#commodities">Commodities</a> section.</li></ul>"""),
  "es": ("Cómo leer el precio del oro: onzas, gramos y quilates", "El precio del oro explicado fácil: onzas troy, precio por gramo, 24K frente a 22K y 18K, precio spot frente al de tienda y qué mueve el oro.",
   """<p class="lead">El precio del oro que ves en las noticias es el <b>precio spot</b>: el precio del mercado mundial por una <b>onza troy</b> de oro puro, en dólares. Todo lo demás se calcula a partir de ese número.</p>
<h2 class="disp">Onzas troy y gramos</h2>
<p>Una onza troy son <b>31.1035 gramos</b>, un 10% más que la onza que se usa para alimentos. Para el precio por gramo, divide el precio de la onza entre 31.1035. Un lingote de 1 kilogramo contiene 32.15 onzas troy.</p>
<h2 class="disp">Quilates: ¿qué pureza tiene?</h2>
<p>La pureza se mide sobre 24 partes. <b>24K</b> es casi puro (99.9%), <b>22K</b> es 91.7% oro, <b>18K</b> es 75% y <b>14K</b> es 58.5%. Por tanto, un gramo de joya de 18K contiene tres cuartos de gramo de oro.</p>
<h2 class="disp">Precio spot frente a precio de tienda</h2>
<p>Las tiendas y comerciantes añaden su margen, la mano de obra y los impuestos locales, así que al comprar sueles pagar más que el spot y al vender recibes menos. Pide por separado el peso, los quilates y la mano de obra, y compáralo con nuestro <a href="/gold-price-per-gram/">precio del oro por gramo</a>.</p>
<h2 class="disp">Qué mueve el oro</h2>
<ul><li><b>El dólar</b>: el oro suele subir cuando el dólar se debilita.</li>
<li><b>Los tipos de interés</b>: cuando los bonos seguros pagan más después de la inflación, el oro suele sufrir.</li>
<li><b>El miedo y los bancos centrales</b>: guerras, crisis y compras de bancos centrales empujan el oro al alza.</li>
<li><b>Los especuladores</b>: los grandes fondos que operan futuros de oro con dinero prestado pueden mover el precio con fuerza en ambos sentidos. Mira "¿Quién vende oro?" en la sección <a href="/#commodities">Materias primas</a>.</li></ul>"""),
  "fr": ("Comment lire le prix de l'or : onces, grammes et carats", "Le prix de l'or expliqué simplement : onces troy, prix au gramme, 24K, 22K et 18K, prix spot face au prix en boutique et ce qui fait bouger l'or.",
   """<p class="lead">Le prix de l'or annoncé aux informations est le <b>prix spot</b> : le prix du marché mondial pour une <b>once troy</b> d'or pur, en dollars américains. Tout le reste se calcule à partir de ce chiffre.</p>
<h2 class="disp">Onces troy et grammes</h2>
<p>Une once troy pèse <b>31.1035 grammes</b>, environ 10% de plus que l'once alimentaire. Pour le prix au gramme, divisez le prix de l'once par 31.1035. Un lingot de 1 kilogramme contient 32.15 onces troy.</p>
<h2 class="disp">Carats : quelle pureté ?</h2>
<p>La pureté se mesure sur 24 parts. <b>24K</b> est presque pur (99.9%), <b>22K</b> contient 91.7% d'or, <b>18K</b> 75% et <b>14K</b> 58.5%. Un gramme de bijou 18K contient donc trois quarts de gramme d'or.</p>
<h2 class="disp">Prix spot ou prix en boutique</h2>
<p>Les boutiques et négociants ajoutent leur marge, la façon et les taxes locales : à l'achat vous payez en général plus que le spot, à la vente vous recevez moins. Demandez séparément le poids, le carat et la façon, puis comparez avec notre <a href="/gold-price-per-gram/">prix de l'or au gramme</a>.</p>
<h2 class="disp">Ce qui fait bouger l'or</h2>
<ul><li><b>Le dollar</b> : l'or monte souvent quand le dollar faiblit.</li>
<li><b>Les taux d'intérêt</b> : quand les obligations sûres rapportent plus après inflation, l'or peine souvent.</li>
<li><b>La peur et les banques centrales</b> : guerres, crises et achats des banques centrales font monter l'or.</li>
<li><b>Les spéculateurs</b> : les grands fonds qui négocient des contrats à terme sur l'or avec de l'argent emprunté peuvent faire bouger le prix fortement dans les deux sens. Voir « Qui vend de l'or ? » dans la section <a href="/#commodities">Matières premières</a>.</li></ul>""")},
 {"slug": "bitcoin-cycles-explained",
  "en": ("Bitcoin Cycles Explained in Plain Words", "Why Bitcoin moves in boom-and-bust cycles: the halving, liquidity, fear and greed, and what past cycle tops and bottoms looked like.",
   """<p class="lead">Since 2012 Bitcoin has moved in rough <b>four-year cycles</b>: a big rise to a new record, a fall of 70% or more, a quiet bottom, and then a new rise. No cycle is guaranteed, but knowing the pattern helps you keep calm.</p>
<h2 class="disp">The halving</h2>
<p>About every four years the number of new bitcoins created per block is cut in half. Less new supply has, in past cycles, been followed by strong rises 12 to 18 months later. The most recent halving was in April 2024; the next is expected around 2028.</p>
<h2 class="disp">Liquidity: money in the system</h2>
<p>Bitcoin tends to do best when central banks and governments leave more money in the markets, and to struggle when that money is drained. You can follow this on our <a href="/#rates">Liquidity and M2 chart</a>. The link is loose and can lag by weeks or months.</p>
<h2 class="disp">Fear and greed</h2>
<p>Crowd mood swings from extreme fear near bottoms to extreme greed near tops. Extreme fear has often been a better time to look than extreme greed, because most sellers have already sold.</p>
<h2 class="disp">Tops and bottoms</h2>
<p>Past bottoms (2015, 2018, 2022) came after falls of 75–85% from the record. Past tops came with euphoria, record media attention and prices far above the long-term trend. The <a href="/bitcoin-rainbow-chart/">Bitcoin Rainbow Chart</a> shows where each past top and bottom sat.</p>
<h2 class="disp">What this means for you</h2>
<p>Many people buy in small amounts over time instead of guessing the bottom. Try it with our <a href="/bitcoin-dca-calculator/">DCA calculator</a>. Bitcoin can fall sharply at any time: never invest money you cannot afford to lose.</p>"""),
  "es": ("Los ciclos de Bitcoin explicados con palabras sencillas", "Por qué Bitcoin se mueve en ciclos de euforia y caída: el halving, la liquidez, el miedo y la codicia, y cómo fueron los techos y suelos pasados.",
   """<p class="lead">Desde 2012 Bitcoin se ha movido en <b>ciclos de unos cuatro años</b>: una gran subida hasta un nuevo récord, una caída del 70% o más, un suelo tranquilo y luego una nueva subida. Ningún ciclo está garantizado, pero conocer el patrón ayuda a mantener la calma.</p>
<h2 class="disp">El halving</h2>
<p>Más o menos cada cuatro años se reduce a la mitad la cantidad de bitcoins nuevos que se crean por bloque. En ciclos pasados, menos oferta nueva ha ido seguida de fuertes subidas entre 12 y 18 meses después. El último halving fue en abril de 2024; el siguiente se espera hacia 2028.</p>
<h2 class="disp">Liquidez: el dinero en el sistema</h2>
<p>Bitcoin suele ir mejor cuando los bancos centrales y los gobiernos dejan más dinero en los mercados, y sufrir cuando ese dinero se retira. Puedes seguirlo en nuestro <a href="/#rates">gráfico de liquidez y M2</a>. El vínculo es flojo y puede llegar con semanas o meses de retraso.</p>
<h2 class="disp">Miedo y codicia</h2>
<p>El ánimo de la gente oscila entre el miedo extremo cerca de los suelos y la codicia extrema cerca de los techos. El miedo extremo a menudo ha sido mejor momento para mirar que la codicia extrema, porque la mayoría de vendedores ya ha vendido.</p>
<h2 class="disp">Techos y suelos</h2>
<p>Los suelos pasados (2015, 2018, 2022) llegaron tras caídas del 75–85% desde el récord. Los techos pasados vinieron con euforia, máxima atención de los medios y precios muy por encima de la tendencia de largo plazo. El <a href="/bitcoin-rainbow-chart/">gráfico arcoíris de Bitcoin</a> muestra dónde quedó cada techo y suelo.</p>
<h2 class="disp">Qué significa para ti</h2>
<p>Mucha gente compra en pequeñas cantidades a lo largo del tiempo en lugar de adivinar el suelo. Pruébalo con nuestra <a href="/bitcoin-dca-calculator/">calculadora DCA</a>. Bitcoin puede caer con fuerza en cualquier momento: nunca inviertas dinero que no puedas permitirte perder.</p>"""),
  "fr": ("Les cycles du Bitcoin expliqués simplement", "Pourquoi le Bitcoin évolue par cycles d'euphorie et de chute : le halving, la liquidité, la peur et l'avidité, et à quoi ressemblaient les sommets et creux passés.",
   """<p class="lead">Depuis 2012, le Bitcoin évolue par <b>cycles d'environ quatre ans</b> : une forte hausse jusqu'à un nouveau record, une chute de 70% ou plus, un creux calme, puis une nouvelle hausse. Aucun cycle n'est garanti, mais connaître le schéma aide à garder son calme.</p>
<h2 class="disp">Le halving</h2>
<p>Environ tous les quatre ans, le nombre de nouveaux bitcoins créés par bloc est divisé par deux. Lors des cycles passés, cette baisse de l'offre nouvelle a été suivie de fortes hausses 12 à 18 mois plus tard. Le dernier halving a eu lieu en avril 2024 ; le prochain est attendu vers 2028.</p>
<h2 class="disp">La liquidité : l'argent dans le système</h2>
<p>Le Bitcoin se porte en général mieux quand les banques centrales et les États laissent plus d'argent sur les marchés, et peine quand cet argent est retiré. Vous pouvez le suivre sur notre <a href="/#rates">graphique liquidité et M2</a>. Le lien est lâche et peut avoir des semaines ou des mois de décalage.</p>
<h2 class="disp">Peur et avidité</h2>
<p>L'humeur de la foule va de la peur extrême près des creux à l'avidité extrême près des sommets. La peur extrême a souvent été un meilleur moment pour regarder que l'avidité extrême, car la plupart des vendeurs ont déjà vendu.</p>
<h2 class="disp">Sommets et creux</h2>
<p>Les creux passés (2015, 2018, 2022) sont arrivés après des chutes de 75 à 85% depuis le record. Les sommets passés sont venus avec l'euphorie, une attention médiatique record et des prix très au-dessus de la tendance de long terme. Le <a href="/bitcoin-rainbow-chart/">graphique arc-en-ciel du Bitcoin</a> montre où se situait chaque sommet et chaque creux.</p>
<h2 class="disp">Ce que cela signifie pour vous</h2>
<p>Beaucoup achètent par petites sommes au fil du temps au lieu de deviner le creux. Essayez avec notre <a href="/bitcoin-dca-calculator/">calculateur DCA</a>. Le Bitcoin peut chuter fortement à tout moment : n'investissez jamais de l'argent que vous ne pouvez pas vous permettre de perdre.</p>""")},
 {"slug": "dollar-rates-and-markets",
  "en": ("How the Dollar and Interest Rates Move Gold, Stocks and Crypto", "A plain guide to the US dollar index, the 10-year yield, the Fed rate, inflation and liquidity, and why they push gold, stocks and Bitcoin up or down.",
   """<p class="lead">Most big moves in gold, stocks and crypto start with two things: the <b>US dollar</b> and the <b>price of money</b>, which is interest rates. MarketLights shows both in the <a href="/#rates">Dollar &amp; Rates</a> section.</p>
<h2 class="disp">The US dollar index</h2>
<p>The dollar index measures the dollar against the currencies of the main US trading partners. A <b>strong, rising dollar</b> is usually a headwind for gold and crypto, which are priced in dollars. A <b>weakening dollar</b> often helps them.</p>
<h2 class="disp">Interest rates and the 10-year yield</h2>
<p>The <b>Fed rate</b> is the short-term rate set by the US central bank. The <b>10-year yield</b> is what the US government pays to borrow for ten years. When safe bonds pay more, money has less reason to sit in gold or take risks in tech stocks and crypto.</p>
<h2 class="disp">Real rates: cheap or expensive money</h2>
<p>What matters most is the rate <b>after inflation</b>. If the Fed rate is below inflation, money is cheap and savers lose value, which has usually helped gold and risk assets. If it is well above inflation, money is expensive. MarketLights shows this as "money cheap" or "money expensive".</p>
<h2 class="disp">Liquidity and M2</h2>
<p>Liquidity is the money the central bank system leaves in the markets; M2 is the total money supply. When both grow, assets have often risen with them, sometimes after a delay. See the <a href="/#rates">Liquidity chart</a>.</p>
<h2 class="disp">Putting it together</h2>
<p>A weak dollar, falling real rates and rising liquidity have often been a tailwind; the opposite a headwind. These links change over time, so use them as context, never as a rule.</p>"""),
  "es": ("Cómo el dólar y los tipos de interés mueven el oro, la bolsa y el cripto", "Guía sencilla del índice del dólar, el rendimiento a 10 años, el tipo de la Fed, la inflación y la liquidez, y por qué empujan el oro, la bolsa y Bitcoin.",
   """<p class="lead">La mayoría de los grandes movimientos del oro, la bolsa y el cripto empiezan con dos cosas: el <b>dólar</b> y el <b>precio del dinero</b>, es decir, los tipos de interés. MarketLights muestra ambos en la sección <a href="/#rates">Dólar y tipos</a>.</p>
<h2 class="disp">El índice del dólar</h2>
<p>El índice del dólar mide el dólar frente a las monedas de los principales socios comerciales de EE. UU. Un <b>dólar fuerte y al alza</b> suele frenar el oro y el cripto, que se cotizan en dólares. Un <b>dólar que se debilita</b> a menudo los ayuda.</p>
<h2 class="disp">Los tipos de interés y el rendimiento a 10 años</h2>
<p>El <b>tipo de la Fed</b> es el tipo a corto plazo que fija el banco central de EE. UU. El <b>rendimiento a 10 años</b> es lo que paga el gobierno de EE. UU. por pedir prestado a diez años. Cuando los bonos seguros pagan más, el dinero tiene menos motivos para quedarse en el oro o arriesgar en tecnológicas y cripto.</p>
<h2 class="disp">Tipos reales: dinero barato o caro</h2>
<p>Lo que más importa es el tipo <b>después de la inflación</b>. Si el tipo de la Fed está por debajo de la inflación, el dinero es barato y los ahorradores pierden valor, lo que normalmente ha ayudado al oro y a los activos de riesgo. Si está muy por encima, el dinero es caro. MarketLights lo muestra como "dinero barato" o "dinero caro".</p>
<h2 class="disp">Liquidez y M2</h2>
<p>La liquidez es el dinero que el sistema del banco central deja en los mercados; M2 es la masa monetaria total. Cuando ambas crecen, los activos a menudo han subido con ellas, a veces con retraso. Mira el <a href="/#rates">gráfico de liquidez</a>.</p>
<h2 class="disp">En resumen</h2>
<p>Un dólar débil, tipos reales a la baja y liquidez al alza a menudo han sido viento a favor; lo contrario, viento en contra. Estos vínculos cambian con el tiempo, así que úsalos como contexto, nunca como regla.</p>"""),
  "fr": ("Comment le dollar et les taux font bouger l'or, les actions et la crypto", "Un guide simple de l'indice du dollar, du rendement à 10 ans, du taux de la Fed, de l'inflation et de la liquidité, et de leur effet sur l'or, les actions et le Bitcoin.",
   """<p class="lead">La plupart des grands mouvements de l'or, des actions et de la crypto commencent par deux choses : le <b>dollar américain</b> et le <b>prix de l'argent</b>, c'est-à-dire les taux d'intérêt. MarketLights montre les deux dans la section <a href="/#rates">Dollar et taux</a>.</p>
<h2 class="disp">L'indice du dollar</h2>
<p>L'indice du dollar mesure le dollar face aux devises des principaux partenaires commerciaux des États-Unis. Un <b>dollar fort et en hausse</b> freine en général l'or et la crypto, cotés en dollars. Un <b>dollar qui faiblit</b> les aide souvent.</p>
<h2 class="disp">Les taux d'intérêt et le rendement à 10 ans</h2>
<p>Le <b>taux de la Fed</b> est le taux court fixé par la banque centrale américaine. Le <b>rendement à 10 ans</b> est ce que paie l'État américain pour emprunter sur dix ans. Quand les obligations sûres rapportent plus, l'argent a moins de raisons de rester dans l'or ou de prendre des risques sur les valeurs technologiques et la crypto.</p>
<h2 class="disp">Taux réels : argent bon marché ou cher</h2>
<p>Ce qui compte le plus, c'est le taux <b>après inflation</b>. Si le taux de la Fed est sous l'inflation, l'argent est bon marché et les épargnants perdent de la valeur, ce qui a en général aidé l'or et les actifs risqués. S'il est nettement au-dessus, l'argent est cher. MarketLights l'affiche comme « argent bon marché » ou « argent cher ».</p>
<h2 class="disp">Liquidité et M2</h2>
<p>La liquidité est l'argent que le système de la banque centrale laisse sur les marchés ; M2 est la masse monétaire totale. Quand les deux augmentent, les actifs ont souvent monté avec elles, parfois avec un décalage. Voir le <a href="/#rates">graphique de liquidité</a>.</p>
<h2 class="disp">En résumé</h2>
<p>Un dollar faible, des taux réels en baisse et une liquidité en hausse ont souvent été un vent porteur ; l'inverse, un vent contraire. Ces liens évoluent avec le temps : utilisez-les comme contexte, jamais comme une règle.</p>""")},
]

INDEX = {
    "en": ("Guides: Markets Explained in Plain Words", "Short, plain-language guides to the MarketLights traffic lights, the gold price, Bitcoin cycles, the dollar, interest rates and liquidity.", "Guides", "Short guides that explain the markets behind the lights, in plain words.", "Read the guide →"),
    "es": ("Guías: los mercados explicados con palabras sencillas", "Guías breves y sencillas sobre los semáforos de MarketLights, el precio del oro, los ciclos de Bitcoin, el dólar, los tipos de interés y la liquidez.", "Guías", "Guías breves que explican los mercados detrás de las luces, con palabras sencillas.", "Leer la guía →"),
    "fr": ("Guides : les marchés expliqués simplement", "De courts guides en mots simples sur les feux MarketLights, le prix de l'or, les cycles du Bitcoin, le dollar, les taux d'intérêt et la liquidité.", "Guides", "De courts guides qui expliquent les marchés derrière les feux, en mots simples.", "Lire le guide →"),
}
NOTE = {
    "en": "Information and education only, not financial advice.",
    "es": "Solo información y educación, no asesoramiento financiero.",
    "fr": "Information et éducation uniquement, pas un conseil financier.",
}
CSS = """<style>article.guide{display:block!important;max-width:780px}article.guide>*{max-width:100%}article.guide h1{margin:4px 0 16px}article.guide h2{margin:28px 0 10px}article.guide p,article.guide li{font-size:17px;line-height:1.65}.guide{max-width:760px}.guide .lead{font-size:18px;line-height:1.6}.guide h2{margin-top:30px}.guide ul{padding-left:20px;line-height:1.6}.guide li{margin:6px 0}
.glist{display:grid;gap:14px;margin-top:22px}.gcard{display:block;padding:18px 20px;border:2.5px solid var(--gl);border-radius:14px;background:var(--panel);text-decoration:none;color:var(--ink)}
.gcard{display:grid;grid-template-columns:220px 1fr;gap:18px;align-items:center}.gcard img{width:100%;height:130px;object-fit:cover;border-radius:10px;display:block}
@media(max-width:640px){.gcard{grid-template-columns:1fr;gap:12px}.gcard img{height:180px}}
.gcard h2{margin:0 0 6px;font-size:20px}.gcard p{margin:0 0 8px;color:var(--mute)}.gcard span{color:var(--amb);font-weight:700}</style>"""


def _pref(lang):
    return "" if lang == "en" else "/" + lang


from guides_extra import EXTRA as _EXTRA
GUIDES += _EXTRA
from guides_more import MORE as _MORE
GUIDES += _MORE
# Topic photo at the top of every guide and on its card (guide_art.py)
from guide_art import art as _art, thumb as _thumb
for _g in GUIDES:
    for _l in ("en", "es", "fr"):
        _t, _d, _b = _g[_l]
        if not _b.lstrip().startswith("<figure"):
            _g[_l] = (_t, _d, _art(_g["slug"]) + _b)


REL_T = {"en": "Live data for this guide", "es": "Datos en vivo de esta guía", "fr": "Données en direct pour ce guide"}
REL_N = {"/track-record/": ("Track record of the lights", "Historial de los semáforos", "Historique des feux"), "/": ("All markets today", "Todos los mercados hoy", "Tous les marchés aujourd'hui"), "/bitcoin/": ("Bitcoin Today", "Bitcoin hoy", "Le Bitcoin aujourd'hui"),
         "/gold/": ("Gold Today", "Oro hoy", "L'or aujourd'hui"), "/sp500/": ("S&P 500 Today", "S&P 500 hoy", "S&P 500 aujourd'hui"),
         "/oil/": ("Oil Today", "Petróleo hoy", "Le pétrole aujourd'hui"), "/#rates": ("Dollar & Rates", "Dólar y tipos", "Dollar et taux"),
         "/#debt": ("Debt & Recession", "Deuda y recesión", "Dette et récession"), "/gold-price-per-gram/": ("Gold Price per Gram", "Precio del oro por gramo", "Prix de l'or au gramme"),
         "/bitcoin-rainbow-chart/": ("Bitcoin Rainbow Chart", "Gráfico arcoíris de Bitcoin", "Graphique arc-en-ciel du Bitcoin"),
         "/bitcoin-signal-today/": ("Bitcoin Signal Today", "Señal de Bitcoin hoy", "Signal Bitcoin du jour"), "/currency-converter/": ("Currency Converter", "Conversor de divisas", "Convertisseur de devises")}
REL = {"how-the-lights-work": ["/track-record/", "/", "/bitcoin/", "/gold/", "/sp500/"], "how-to-read-the-gold-price": ["/gold/", "/gold-price-per-gram/"],
       "bitcoin-cycles-explained": ["/bitcoin/", "/bitcoin-rainbow-chart/", "/bitcoin-signal-today/"], "dollar-rates-and-markets": ["/#rates", "/sp500/", "/currency-converter/"],
       "us-debt-and-bonds-explained": ["/#debt", "/gold/"], "recession-signals-explained": ["/#debt", "/sp500/"], "what-moves-the-gold-price": ["/gold/", "/oil/", "/#rates"]}
LI3 = {"en": 0, "es": 1, "fr": 2}


def _related(slug, lang):
    links = REL.get(slug)
    if not links:
        return ""
    a = "".join(f'<a href="{h}" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 13px;border:2.5px solid var(--gl);border-radius:999px;text-decoration:none;font-weight:700">{REL_N[h][LI3[lang]]}</a>' for h in links)
    return f'<div style="margin-top:22px;padding:14px 16px;border:2.5px solid var(--gl);border-radius:14px;background:var(--panel)"><b style="display:block;margin-bottom:6px;color:#ffd24a">{REL_T[lang]}</b>{a}</div>'


def _ld(gt, gd, lang, slug):
    import json as _j
    p = "" if lang == "en" else "/" + lang
    return '<script type="application/ld+json">' + _j.dumps({"@context": "https://schema.org", "@type": "Article", "headline": gt, "description": gd, "inLanguage": lang,
        "mainEntityOfPage": f"https://marketlights.net{p}/guides/{slug}/", "image": "https://marketlights.net/og.png",
        "author": {"@type": "Organization", "name": "MarketLights", "url": "https://marketlights.net/"},
        "publisher": {"@type": "Organization", "name": "Universum Media LLC"}}, ensure_ascii=False) + "</script>"

try:
    from guide_dates import DATES as _GD
except Exception:
    _GD = {}
_GMON = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec", "es": "ene feb mar abr may jun jul ago sep oct nov dic", "fr": "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc."}
_GPUB = {"en": "Published", "es": "Publicado", "fr": "Publié"}


def _gdate(slug, lang):
    """Date badge for a guide (empty if the guide has no date yet)."""
    d = _GD.get(slug)
    if not d:
        return ""
    y, m, day = d.split("-")
    txt = f"{int(day)} {_GMON[lang].split()[int(m) - 1]} {y}"
    return (f'<span style="grid-column:1/-1;justify-self:start;width:max-content;display:inline-block;margin:0 0 8px;padding:4px 12px;border-radius:999px;background:rgba(255,210,74,.14);'
            f'border:2.5px solid #ffd24a;color:#ffd24a;font:700 15px Inter,sans-serif">\U0001F4C5 {_GPUB[lang]} {txt}</span>')


def _newslink(lang):
    """Link to /news/ on the guides list, once there are news notes."""
    try:
        import news
        if not news.NEWS:
            return ""
        p = "" if lang == "en" else "/" + lang
        last = sorted(news.NEWS, key=lambda x: x["date"])[-1]
        return (f'<a href="{p}/news/{last["slug"]}/" style="display:block;margin:6px 0 4px;padding:14px 18px;border:2px solid #ffd24a;border-radius:16px;background:rgba(255,210,74,.08);text-decoration:none">'
                f'<span style="display:block;font:800 15px Inter,sans-serif;color:#ffd24a">\U0001F4C5 {news.LATEST[lang]} · {news._date(last["date"], lang)}</span>'
                f'<span style="display:block;margin-top:4px;font:700 17px Inter,sans-serif;color:#f2f3f5">{last[lang][0]} →</span></a>'
                f'<p style="margin:6px 0 0"><a href="{p}/news/" style="font-weight:700;color:#ffd24a">{news.LINK[lang]}</a></p>')
    except Exception:
        return ""


def write_all(here, tpl, D, slugs):
    """Write /guides/ and /guides/<slug>/ in EN/ES/FR. Returns the list of URL paths."""
    import pages, page_i18n
    dist = os.path.join(here, "dist")
    made = []
    for lang in ("en", "es", "fr"):
        p = _pref(lang)
        title, desc, h1, intro, more = INDEX[lang]
        cards = "".join(f'<a class="gcard" href="{p}/guides/{g["slug"]}/">{_thumb(g["slug"])}<div>{_gdate(g["slug"], lang)}<h2 class="disp">{g[lang][0]}</h2><p>{g[lang][1]}</p><span>{more}</span></div></a>' for g in sorted(GUIDES, key=lambda x: _GD.get(x["slug"], ""), reverse=True))
        body = CSS + f'<div class="prose guide"><h1 class="disp">{h1}</h1><p class="lead">{intro}</p>{_newslink(lang)}</div><div class="glist">{cards}</div>'
        pages_out = [("guides", f"{title} · MarketLights", desc, body)]
        for g in GUIDES:
            gt, gd, gb = g[lang]
            others = "".join(f'<li><a href="{p}/guides/{o["slug"]}/">{o[lang][0]}</a></li>' for o in GUIDES if o is not g)
            body = CSS + f'<article class="prose guide">{_gdate(g["slug"], lang)}<h1 class="disp">{gt}</h1>{gb}{_related(g['slug'], lang)}<p style="margin-top:26px;color:var(--mute)"><i>{NOTE[lang]}</i></p><h2 class="disp">{INDEX[lang][2]}</h2><ul>{others}</ul></article>' + _ld(gt, gd, lang, g['slug'])
            pages_out.append((f"guides/{g['slug']}", f"{gt} · MarketLights", gd, body))
        for slug, t, d, b in pages_out:
            html = pages.shell(tpl, t, d, f"/{slug}/", b)
            html = page_i18n.localize_page(html, slug, lang, D, slugs)
            if lang != "en":  # links inside the guide text point to the same language
                html = html.replace('href="/#', f'href="/{lang}/#')
            out = os.path.join(dist, *([lang] if lang != "en" else []), slug)
            os.makedirs(out, exist_ok=True)
            open(os.path.join(out, "index.html"), "w").write(html)
            made.append(f"{p}/{slug}/")
    return made
