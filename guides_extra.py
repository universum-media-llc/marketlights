"""Three more guides (EN/ES/FR): US debt and bonds, recession signals, what moves gold.
Same structure as guides.GUIDES; added to it in guides.py."""

EXTRA = [
 {"slug": "us-debt-and-bonds-explained",
  "en": ("US Debt and Bonds Explained Simply", "What the US national debt is, why debt-to-GDP matters, how the bond market shows worry, and what the interest bill means for you.",
   """<p class="lead">The US government spends more than it collects in taxes, so it borrows by selling bonds (Treasuries). The total it owes is the <b>national debt</b>. Our <a href="/#debt">Debt &amp; Recession section</a> shows it live, second by second, from the US Treasury's own daily figure.</p>
<h2 class="disp">Why debt-to-GDP matters more than the dollar amount</h2>
<p>A big number on its own says little. What counts is debt compared with the size of the economy (GDP), the way a mortgage is judged against a salary. Many economists see more than 100% of GDP as a danger zone, because the interest bill can start to grow faster than the economy that has to pay it.</p>
<h2 class="disp">How the bond market shows worry</h2>
<p>If investors feared they would not be paid back in real terms, they would demand a 10-year interest rate higher than the economy's growth plus inflation. As long as the 10-year yield stays below growth plus inflation, the market is saying "calm". That is the test behind our <b>Bond market worry</b> light.</p>
<h2 class="disp">The interest bill</h2>
<p>Every dollar spent on interest is a dollar not spent on anything else. We show how many cents of every dollar the US government takes in go to interest. When that share climbs, governments face hard choices: higher taxes, lower spending, more borrowing, or letting inflation shrink the debt.</p>
<h2 class="disp">Why it matters to you</h2>
<ul><li><b>Inflation:</b> the easiest way to shrink a debt is to let prices rise, which hurts cash savings and fixed incomes.</li>
<li><b>Interest rates:</b> heavy borrowing can keep mortgage and loan rates higher for longer.</li>
<li><b>Gold and bitcoin:</b> many investors buy them as protection when they worry about debt and inflation.</li></ul>
<p>These are general explanations, not financial advice. Check the live numbers in the <a href="/#debt">Debt &amp; Recession section</a>.</p>"""),
  "es": ("La deuda y los bonos de EE. UU., explicados de forma sencilla", "Qué es la deuda nacional de EE. UU., por qué importa la deuda sobre el PIB, cómo muestra preocupación el mercado de bonos y qué significa la factura de intereses.",
   """<p class="lead">El gobierno de EE. UU. gasta más de lo que recauda en impuestos, así que se endeuda vendiendo bonos (del Tesoro). El total que debe es la <b>deuda nacional</b>. Nuestra <a href="/es/#debt">sección Deuda y recesión</a> la muestra en vivo, segundo a segundo, a partir de la cifra diaria del propio Tesoro de EE. UU.</p>
<h2 class="disp">Por qué importa más la deuda sobre el PIB que la cifra en dólares</h2>
<p>Una cifra grande por sí sola dice poco. Lo que cuenta es la deuda comparada con el tamaño de la economía (PIB), igual que una hipoteca se juzga frente a un sueldo. Muchos economistas consideran que más del 100% del PIB es zona de peligro, porque la factura de intereses puede crecer más rápido que la economía que tiene que pagarla.</p>
<h2 class="disp">Cómo muestra preocupación el mercado de bonos</h2>
<p>Si los inversores temieran no recuperar su dinero en términos reales, exigirían un tipo a 10 años por encima del crecimiento de la economía más la inflación. Mientras el rendimiento a 10 años siga por debajo del crecimiento más la inflación, el mercado dice "tranquilo". Esa es la prueba de nuestra luz de <b>Preocupación del mercado de bonos</b>.</p>
<h2 class="disp">La factura de intereses</h2>
<p>Cada dólar que se va en intereses es un dólar que no se gasta en otra cosa. Mostramos cuántos centavos de cada dólar que ingresa el gobierno de EE. UU. se van en intereses. Cuando esa parte sube, los gobiernos se enfrentan a decisiones difíciles: más impuestos, menos gasto, más deuda o dejar que la inflación reduzca la deuda.</p>
<h2 class="disp">Por qué te importa</h2>
<ul><li><b>Inflación:</b> la forma más fácil de reducir una deuda es dejar que suban los precios, lo que perjudica los ahorros en efectivo y las rentas fijas.</li>
<li><b>Tipos de interés:</b> un fuerte endeudamiento puede mantener altos los tipos de hipotecas y préstamos durante más tiempo.</li>
<li><b>Oro y bitcoin:</b> muchos inversores los compran como protección cuando les preocupan la deuda y la inflación.</li></ul>
<p>Son explicaciones generales, no asesoramiento financiero. Consulta las cifras en vivo en la <a href="/es/#debt">sección Deuda y recesión</a>.</p>"""),
  "fr": ("La dette et les obligations américaines, expliquées simplement", "Ce qu'est la dette nationale américaine, pourquoi le ratio dette/PIB compte, comment le marché obligataire montre son inquiétude et ce que signifie la facture des intérêts.",
   """<p class="lead">L'État américain dépense plus qu'il ne perçoit d'impôts : il emprunte donc en vendant des obligations (les Treasuries). Le total qu'il doit est la <b>dette nationale</b>. Notre <a href="/fr/#debt">section Dette et récession</a> l'affiche en direct, seconde par seconde, à partir du chiffre quotidien du Trésor américain lui-même.</p>
<h2 class="disp">Pourquoi le ratio dette/PIB compte plus que le montant en dollars</h2>
<p>Un grand chiffre seul dit peu de chose. Ce qui compte, c'est la dette comparée à la taille de l'économie (le PIB), comme on juge un crédit immobilier par rapport à un salaire. Beaucoup d'économistes voient au-delà de 100 % du PIB une zone de danger, car la facture des intérêts peut croître plus vite que l'économie qui doit la payer.</p>
<h2 class="disp">Comment le marché obligataire montre son inquiétude</h2>
<p>Si les investisseurs craignaient de ne pas être remboursés en termes réels, ils exigeraient un taux à 10 ans supérieur à la croissance de l'économie plus l'inflation. Tant que le rendement à 10 ans reste sous la croissance plus l'inflation, le marché dit « calme ». C'est le test de notre feu <b>Inquiétude du marché obligataire</b>.</p>
<h2 class="disp">La facture des intérêts</h2>
<p>Chaque dollar versé en intérêts est un dollar qui ne finance rien d'autre. Nous montrons combien de cents de chaque dollar perçu par l'État américain partent en intérêts. Quand cette part monte, les États font face à des choix difficiles : plus d'impôts, moins de dépenses, plus d'emprunts, ou laisser l'inflation réduire la dette.</p>
<h2 class="disp">Pourquoi cela vous concerne</h2>
<ul><li><b>Inflation :</b> le moyen le plus simple de réduire une dette est de laisser les prix monter, ce qui pénalise l'épargne en liquide et les revenus fixes.</li>
<li><b>Taux d'intérêt :</b> un endettement lourd peut maintenir plus longtemps des taux élevés pour les crédits.</li>
<li><b>Or et bitcoin :</b> beaucoup d'investisseurs les achètent pour se protéger quand la dette et l'inflation les inquiètent.</li></ul>
<p>Ce sont des explications générales, pas un conseil financier. Consultez les chiffres en direct dans la <a href="/fr/#debt">section Dette et récession</a>.</p>""")},

 {"slug": "recession-signals-explained",
  "en": ("Recession Signals Explained: Yield Curve, Jobs and Stress", "The three warning signs that have come before most US recessions, what each one measures, and how to read them on MarketLights.",
   """<p class="lead">No one can date a recession in advance, but three public signals have warned before most US recessions. Our <a href="/#debt">Recession watch</a> combines them into one light: green (no signal), amber (one on watch) or red (a clear warning).</p>
<h2 class="disp">1. The yield curve</h2>
<p>Normally, lending money for 10 years pays more than lending for 2 years. When the 2-year rate rises above the 10-year rate, the curve is <b>inverted</b>. That has happened before most US recessions since the 1970s. A detail many people miss: the recession often starts <i>after</i> the curve turns positive again, which is why we keep that stage on "watch".</p>
<h2 class="disp">2. Jobs: the Sahm rule</h2>
<p>Economist Claudia Sahm noticed that when the 3-month average unemployment rate rises 0.5 points or more above its low of the past year, the US has been in a recession every time since 1970. It is simple and quick, because job losses spread fast once they start.</p>
<h2 class="disp">3. Financial stress</h2>
<p>The St. Louis Fed's Financial Stress Index combines interest rates, credit spreads and volatility into one number. Zero is normal; above zero means more stress than usual; above 1 has marked crises such as 2008 and 2020.</p>
<h2 class="disp">How to use the signals</h2>
<ul><li>One signal alone can be a false alarm; several together deserve attention.</li>
<li>Signals are not timers: months can pass between a warning and a recession.</li>
<li>Markets often fall before a recession is announced, so watch the lights on stocks and crypto too.</li></ul>
<p>Signals, not predictions, and not financial advice. Live readings are in <a href="/#debt">Recession watch</a>.</p>"""),
  "es": ("Señales de recesión explicadas: curva de tipos, empleo y estrés", "Las tres señales de alerta que han precedido a la mayoría de las recesiones de EE. UU., qué mide cada una y cómo leerlas en MarketLights.",
   """<p class="lead">Nadie puede fechar una recesión por adelantado, pero tres señales públicas han avisado antes de la mayoría de las recesiones de EE. UU. Nuestra <a href="/es/#debt">Vigilancia de recesión</a> las combina en una luz: verde (ninguna señal), ámbar (una en vigilancia) o rojo (una alerta clara).</p>
<h2 class="disp">1. La curva de tipos</h2>
<p>Normalmente, prestar dinero a 10 años paga más que prestarlo a 2 años. Cuando el tipo a 2 años supera al de 10 años, la curva está <b>invertida</b>. Ha ocurrido antes de la mayoría de las recesiones de EE. UU. desde los años 70. Un detalle que muchos pasan por alto: la recesión suele empezar <i>después</i> de que la curva vuelva a ser positiva, por eso mantenemos esa fase en "atento".</p>
<h2 class="disp">2. Empleo: la regla de Sahm</h2>
<p>La economista Claudia Sahm observó que cuando la media de 3 meses de la tasa de paro sube 0,5 puntos o más por encima de su mínimo del último año, EE. UU. ha estado en recesión todas las veces desde 1970. Es sencilla y rápida, porque la destrucción de empleo se extiende deprisa una vez empieza.</p>
<h2 class="disp">3. Estrés financiero</h2>
<p>El Índice de Estrés Financiero de la Fed de St. Louis combina tipos de interés, diferenciales de crédito y volatilidad en un solo número. Cero es normal; por encima de cero, más estrés de lo habitual; por encima de 1 ha marcado crisis como las de 2008 y 2020.</p>
<h2 class="disp">Cómo usar las señales</h2>
<ul><li>Una señal sola puede ser una falsa alarma; varias juntas merecen atención.</li>
<li>Las señales no son cronómetros: pueden pasar meses entre una alerta y una recesión.</li>
<li>Los mercados suelen caer antes de que se anuncie una recesión, así que mira también las luces de la bolsa y las criptos.</li></ul>
<p>Señales, no predicciones, y no es asesoramiento financiero. Las lecturas en vivo están en <a href="/es/#debt">Vigilancia de recesión</a>.</p>"""),
  "fr": ("Les signaux de récession expliqués : courbe des taux, emploi et stress", "Les trois signaux d'alerte qui ont précédé la plupart des récessions américaines, ce que mesure chacun et comment les lire sur MarketLights.",
   """<p class="lead">Personne ne peut dater une récession à l'avance, mais trois signaux publics ont prévenu avant la plupart des récessions américaines. Notre <a href="/fr/#debt">Surveillance de la récession</a> les réunit en un feu : vert (aucun signal), orange (un sous surveillance) ou rouge (une alerte nette).</p>
<h2 class="disp">1. La courbe des taux</h2>
<p>Normalement, prêter à 10 ans rapporte plus que prêter à 2 ans. Quand le taux à 2 ans dépasse celui à 10 ans, la courbe est <b>inversée</b>. C'est arrivé avant la plupart des récessions américaines depuis les années 1970. Un détail souvent oublié : la récession commence souvent <i>après</i> que la courbe redevient positive, c'est pourquoi nous gardons cette phase en « vigilance ».</p>
<h2 class="disp">2. L'emploi : la règle de Sahm</h2>
<p>L'économiste Claudia Sahm a remarqué que lorsque la moyenne sur 3 mois du taux de chômage monte de 0,5 point ou plus au-dessus de son plus bas de l'année passée, les États-Unis ont été en récession à chaque fois depuis 1970. C'est simple et rapide, car les pertes d'emplois se propagent vite une fois lancées.</p>
<h2 class="disp">3. Le stress financier</h2>
<p>L'indice de stress financier de la Fed de St. Louis réunit taux d'intérêt, écarts de crédit et volatilité en un seul chiffre. Zéro est normal ; au-dessus de zéro, plus de stress que d'habitude ; au-dessus de 1, il a marqué des crises comme 2008 et 2020.</p>
<h2 class="disp">Comment utiliser les signaux</h2>
<ul><li>Un signal seul peut être une fausse alerte ; plusieurs ensemble méritent l'attention.</li>
<li>Les signaux ne sont pas des minuteries : des mois peuvent séparer une alerte d'une récession.</li>
<li>Les marchés baissent souvent avant l'annonce d'une récession : regardez aussi les feux des actions et des cryptos.</li></ul>
<p>Des signaux, pas des prédictions, et pas un conseil financier. Les relevés en direct sont dans la <a href="/fr/#debt">Surveillance de la récession</a>.</p>""")},

 {"slug": "what-moves-the-gold-price",
  "en": ("What Moves the Gold Price: Real Rates, the Dollar and Speculators", "The main forces behind gold: real interest rates, the US dollar, big speculators, central banks and fear, and where to watch each one live.",
   """<p class="lead">Gold pays no interest, so its price depends on what investors give up to hold it and on how much they fear for their money. Four forces explain most of its big moves. Our <a href="/#commodities">Commodities section</a> tracks them live.</p>
<h2 class="disp">1. Real interest rates</h2>
<p>The real rate is the interest rate after inflation. When it is high, cash and bonds pay well and gold looks less attractive; when it falls, gold usually gains. We show the 10-year US real rate (from inflation-protected Treasuries) next to the gold price in <b>What moves gold</b>.</p>
<h2 class="disp">2. The US dollar</h2>
<p>Gold is priced in dollars. A stronger dollar makes gold dearer for everyone else and often weighs on its price; a weaker dollar tends to help. That is why our top bar shows the dollar in red when it is strong.</p>
<h2 class="disp">3. Big speculators</h2>
<p>Every week the US regulator (CFTC) publishes how many futures contracts large speculators hold. When they pile into bets on rising gold, the move can run far; when they sell, prices often drop. See <b>Who is selling gold?</b>.</p>
<h2 class="disp">4. Central banks and fear</h2>
<p>Central banks buy gold to hold reserves outside the dollar, and investors buy it during crises, wars and debt worries. These flows can keep gold strong even when rates are high.</p>
<h2 class="disp">Putting it together</h2>
<p>No single force rules every year. Look at the light on gold, then check which forces push in the same direction. When rates fall, the dollar weakens and speculators buy at the same time, gold's tailwind is strongest.</p>
<p>General information, not financial advice.</p>"""),
  "es": ("Qué mueve el precio del oro: tipos reales, el dólar y los especuladores", "Las principales fuerzas detrás del oro: tipos de interés reales, el dólar, los grandes especuladores, los bancos centrales y el miedo, y dónde seguir cada una en vivo.",
   """<p class="lead">El oro no paga intereses, así que su precio depende de lo que los inversores dejan de ganar por tenerlo y de cuánto temen por su dinero. Cuatro fuerzas explican la mayoría de sus grandes movimientos. Nuestra <a href="/es/#commodities">sección de Materias primas</a> las sigue en vivo.</p>
<h2 class="disp">1. Los tipos de interés reales</h2>
<p>El tipo real es el tipo de interés descontada la inflación. Cuando es alto, el efectivo y los bonos pagan bien y el oro parece menos atractivo; cuando baja, el oro suele ganar. Mostramos el tipo real a 10 años de EE. UU. (de los bonos protegidos contra la inflación) junto al precio del oro en <b>Lo que mueve el oro</b>.</p>
<h2 class="disp">2. El dólar estadounidense</h2>
<p>El oro cotiza en dólares. Un dólar más fuerte encarece el oro para todos los demás y suele pesar sobre su precio; un dólar más débil tiende a ayudar. Por eso nuestra barra superior muestra el dólar en rojo cuando está fuerte.</p>
<h2 class="disp">3. Los grandes especuladores</h2>
<p>Cada semana el regulador de EE. UU. (CFTC) publica cuántos contratos de futuros tienen los grandes especuladores. Cuando se lanzan a apostar por la subida del oro, el movimiento puede llegar lejos; cuando venden, los precios suelen caer. Mira <b>¿Quién vende oro?</b>.</p>
<h2 class="disp">4. Los bancos centrales y el miedo</h2>
<p>Los bancos centrales compran oro para tener reservas fuera del dólar, y los inversores lo compran en crisis, guerras y temores por la deuda. Estos flujos pueden mantener fuerte el oro incluso con tipos altos.</p>
<h2 class="disp">En conjunto</h2>
<p>Ninguna fuerza manda todos los años. Mira la luz del oro y luego comprueba qué fuerzas empujan en la misma dirección. Cuando bajan los tipos, se debilita el dólar y los especuladores compran a la vez, el viento a favor del oro es máximo.</p>
<p>Información general, no asesoramiento financiero.</p>"""),
  "fr": ("Ce qui fait bouger le prix de l'or : taux réels, dollar et spéculateurs", "Les principales forces derrière l'or : taux d'intérêt réels, dollar américain, grands spéculateurs, banques centrales et peur, et où suivre chacune en direct.",
   """<p class="lead">L'or ne rapporte pas d'intérêts : son prix dépend de ce que les investisseurs perdent en le détenant et de leur peur pour leur argent. Quatre forces expliquent la plupart de ses grands mouvements. Notre <a href="/fr/#commodities">section Matières premières</a> les suit en direct.</p>
<h2 class="disp">1. Les taux d'intérêt réels</h2>
<p>Le taux réel est le taux d'intérêt après inflation. Quand il est élevé, l'épargne et les obligations rapportent bien et l'or paraît moins attrayant ; quand il baisse, l'or progresse souvent. Nous affichons le taux réel américain à 10 ans (des obligations indexées sur l'inflation) à côté du prix de l'or dans <b>Ce qui fait bouger l'or</b>.</p>
<h2 class="disp">2. Le dollar américain</h2>
<p>L'or est coté en dollars. Un dollar plus fort renchérit l'or pour tous les autres et pèse souvent sur son prix ; un dollar plus faible l'aide plutôt. C'est pourquoi notre barre du haut affiche le dollar en rouge quand il est fort.</p>
<h2 class="disp">3. Les grands spéculateurs</h2>
<p>Chaque semaine, le régulateur américain (CFTC) publie combien de contrats à terme détiennent les grands spéculateurs. Quand ils misent en masse sur la hausse de l'or, le mouvement peut aller loin ; quand ils vendent, les prix baissent souvent. Voir <b>Qui vend de l'or ?</b>.</p>
<h2 class="disp">4. Les banques centrales et la peur</h2>
<p>Les banques centrales achètent de l'or pour détenir des réserves hors du dollar, et les investisseurs en achètent pendant les crises, les guerres et les inquiétudes sur la dette. Ces flux peuvent garder l'or solide même avec des taux élevés.</p>
<h2 class="disp">En résumé</h2>
<p>Aucune force ne domine chaque année. Regardez le feu de l'or, puis vérifiez quelles forces poussent dans le même sens. Quand les taux baissent, que le dollar faiblit et que les spéculateurs achètent en même temps, le vent porteur de l'or est le plus fort.</p>
<p>Information générale, pas un conseil financier.</p>""")},
]
