"""Market news notes for /news/ (oldest first). Each note is our own write-up from the original sources listed.
Fields: slug, date (YYYY-MM-DD), img (Unsplash photo id, alt) or None, sources [(name, url)], en/es/fr (title, description, HTML body)."""

NEWS = [
 {"slug": "fed-and-bank-of-japan-raise-rates-december-2026",
  "date": "2026-12-23",
  "img": ("photo-1777061421355-ca7ebbbe3fc3", "US dollar, Japanese yen and other banknotes"),
  "sources": [("Federal Reserve: FOMC statement, 9 Dec 2026", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm"),
              ("Federal Reserve: implementation note, 9 Dec 2026", "https://www.federalreserve.gov/monetarypolicy/files/monetary20261209a1.pdf"),
              ("Bank of Japan: change in the guideline for money market operations, 18 Dec 2026", "https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf")],
  "en": ("The Fed and the Bank of Japan Both Raised Rates in December: What It Means",
         "The US Federal Reserve raised rates to 4–4.25% on 9 December and the Bank of Japan to about 1.5% on 18 December. What the two moves mean for the dollar, the yen, gold and Bitcoin.",
         """<p class="lead">Two of the world's biggest central banks raised interest rates within ten days of each other. Both moves were small, a quarter of a percentage point each, but they point the same way: money is getting more expensive, not cheaper.</p>
<h2 class="disp">What happened</h2>
<ul><li><b>United States, 9 December:</b> the Federal Reserve raised its key rate by 0.25 points to a range of <b>4% to 4.25%</b>. All 12 voting members agreed. The rate the Fed pays banks on their reserves went up to 4.15% from 10 December.</li>
<li><b>Japan, 18 December:</b> the Bank of Japan raised its key rate from about 1.25% to <b>about 1.5%</b>, effective 21 December. The vote was 7 to 2: two board members wanted to wait. It is Japan's highest rate since 1995.</li></ul>
<h2 class="disp">Why it matters</h2>
<p>When a central bank raises rates, saving in that currency pays more and borrowing costs more. That usually helps the currency and weighs on assets that pay no interest, such as gold and Bitcoin, because holding them now "costs" more in lost interest.</p>
<p>The gap between the two countries is the key number. A US rate around 4.1% against a Japanese rate of 1.5% leaves a gap of about 2.6 points. As long as that gap stays wide, investors are paid to hold dollars rather than yen, so the yen tends to stay weak even when Japan raises rates. Japan would need several more hikes, or the Fed would need to cut, for that to change.</p>
<h2 class="disp">A worked example</h2>
<p>Take $10,000 parked for a year. In a US money-market account near the Fed rate it earns roughly $400. The same amount in yen at Japan's rate earns roughly $150. That $250 difference is why big money keeps flowing to the dollar, and why the dollar and US rates matter so much for every other market on this site.</p>
<h2 class="disp">What to watch on MarketLights</h2>
<p>Check the <a href="/#rates">Dollar &amp; Rates</a> section for the US 10-year yield and the dollar index. Then compare with the lights for <a href="/gold/">gold</a> and <a href="/bitcoin/">Bitcoin</a>: rising rates and a strong dollar have often lined up with amber or red lights for both. The next US decision is due at the Fed's late-January meeting.</p>"""),
  "es": ("La Fed y el Banco de Japón subieron los tipos en diciembre: qué significa",
         "La Reserva Federal subió los tipos al 4–4,25% el 9 de diciembre y el Banco de Japón a cerca del 1,5% el 18 de diciembre. Qué significan ambas subidas para el dólar, el yen, el oro y Bitcoin.",
         """<p class="lead">Dos de los mayores bancos centrales del mundo subieron los tipos de interés con diez días de diferencia. Las dos subidas fueron pequeñas, un cuarto de punto cada una, pero apuntan en la misma dirección: el dinero se encarece, no se abarata.</p>
<h2 class="disp">Qué pasó</h2>
<ul><li><b>Estados Unidos, 9 de diciembre:</b> la Reserva Federal subió su tipo de referencia 0,25 puntos, hasta un rango del <b>4% al 4,25%</b>. Los 12 miembros con voto estuvieron de acuerdo. El tipo que la Fed paga a los bancos por sus reservas subió al 4,15% desde el 10 de diciembre.</li>
<li><b>Japón, 18 de diciembre:</b> el Banco de Japón subió su tipo de referencia de cerca del 1,25% a <b>cerca del 1,5%</b>, con efecto desde el 21 de diciembre. La votación fue de 7 a 2: dos miembros querían esperar. Es el tipo más alto de Japón desde 1995.</li></ul>
<h2 class="disp">Por qué importa</h2>
<p>Cuando un banco central sube los tipos, ahorrar en esa moneda rinde más y pedir prestado cuesta más. Eso suele favorecer a la moneda y pesar sobre los activos que no pagan intereses, como el oro y Bitcoin, porque tenerlos «cuesta» más en intereses perdidos.</p>
<p>La diferencia entre los dos países es la cifra clave. Un tipo en EE. UU. de alrededor del 4,1% frente a un 1,5% en Japón deja una diferencia de unos 2,6 puntos. Mientras esa diferencia siga siendo amplia, a los inversores les compensa tener dólares en lugar de yenes, por lo que el yen tiende a seguir débil aunque Japón suba los tipos. Harían falta varias subidas más en Japón, o recortes de la Fed, para que eso cambie.</p>
<h2 class="disp">Un ejemplo con números</h2>
<p>Piense en 10.000 dólares guardados durante un año. En una cuenta del mercado monetario de EE. UU., cerca del tipo de la Fed, ganan unos 400 dólares. La misma cantidad en yenes, al tipo de Japón, gana unos 150 dólares. Esa diferencia de 250 dólares explica por qué el gran dinero sigue yendo al dólar, y por qué el dólar y los tipos de EE. UU. pesan tanto en todos los demás mercados de esta web.</p>
<h2 class="disp">Qué mirar en MarketLights</h2>
<p>Revise la sección <a href="/#rates">Dólar y tipos</a> para ver el bono a 10 años de EE. UU. y el índice del dólar. Después compárelo con los semáforos del <a href="/gold/">oro</a> y de <a href="/bitcoin/">Bitcoin</a>: tipos al alza y un dólar fuerte han coincidido a menudo con luces ámbar o rojas en ambos. La próxima decisión de EE. UU. llegará en la reunión de la Fed de finales de enero.</p>"""),
  "fr": ("La Fed et la Banque du Japon ont toutes deux relevé leurs taux en décembre : ce que cela signifie",
         "La Réserve fédérale a relevé ses taux à 4–4,25 % le 9 décembre et la Banque du Japon à environ 1,5 % le 18 décembre. Ce que ces deux hausses signifient pour le dollar, le yen, l'or et le Bitcoin.",
         """<p class="lead">Deux des plus grandes banques centrales du monde ont relevé leurs taux d'intérêt à dix jours d'intervalle. Les deux hausses sont modestes, un quart de point chacune, mais elles vont dans le même sens : l'argent devient plus cher, pas moins cher.</p>
<h2 class="disp">Ce qui s'est passé</h2>
<ul><li><b>États-Unis, 9 décembre :</b> la Réserve fédérale a relevé son taux directeur de 0,25 point, à une fourchette de <b>4 % à 4,25 %</b>. Les 12 membres votants étaient d'accord. Le taux que la Fed verse aux banques sur leurs réserves est passé à 4,15 % à partir du 10 décembre.</li>
<li><b>Japon, 18 décembre :</b> la Banque du Japon a relevé son taux directeur d'environ 1,25 % à <b>environ 1,5 %</b>, à compter du 21 décembre. Le vote a été de 7 contre 2 : deux membres voulaient attendre. C'est le taux le plus élevé du Japon depuis 1995.</li></ul>
<h2 class="disp">Pourquoi c'est important</h2>
<p>Quand une banque centrale relève ses taux, épargner dans cette monnaie rapporte davantage et emprunter coûte plus cher. Cela soutient en général la monnaie et pèse sur les actifs qui ne rapportent pas d'intérêts, comme l'or et le Bitcoin, car les détenir « coûte » davantage en intérêts perdus.</p>
<p>L'écart entre les deux pays est le chiffre clé. Un taux américain d'environ 4,1 % face à un taux japonais de 1,5 % laisse un écart d'environ 2,6 points. Tant que cet écart reste large, les investisseurs sont payés pour détenir des dollars plutôt que des yens : le yen tend donc à rester faible même quand le Japon relève ses taux. Il faudrait plusieurs nouvelles hausses au Japon, ou des baisses de la Fed, pour que cela change.</p>
<h2 class="disp">Un exemple chiffré</h2>
<p>Prenez 10 000 dollars placés pendant un an. Sur un compte monétaire américain proche du taux de la Fed, ils rapportent environ 400 dollars. La même somme en yens, au taux japonais, rapporte environ 150 dollars. Cet écart de 250 dollars explique pourquoi les gros capitaux continuent d'aller vers le dollar, et pourquoi le dollar et les taux américains comptent autant pour tous les autres marchés de ce site.</p>
<h2 class="disp">Que surveiller sur MarketLights</h2>
<p>Consultez la section <a href="/#rates">Dollar et taux</a> pour le rendement américain à 10 ans et l'indice du dollar. Comparez ensuite avec les feux de l'<a href="/gold/">or</a> et du <a href="/bitcoin/">Bitcoin</a> : des taux en hausse et un dollar fort ont souvent coïncidé avec des feux orange ou rouges pour les deux. La prochaine décision américaine est attendue lors de la réunion de la Fed de fin janvier.</p>"""),
 },
 {"slug": "us-pce-inflation-november-2026",
  "date": "2026-12-24",
  "img": ("photo-1542838132-92c53300491e", "Fresh vegetables on supermarket shelves"),
  "sources": [("US Bureau of Economic Analysis: Personal Income and Outlays, November 2026 (23 Dec 2026)", "https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026"),
              ("US Bureau of Economic Analysis: Personal Income and Outlays, October 2026 (25 Nov 2026)", "https://bea.gov/news/2026/personal-income-and-outlays-october-2026"),
              ("Federal Reserve: FOMC statement, 9 Dec 2026", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm")],
  "en": ("US Inflation Stays Near 3.8% as Core Prices Climb: What the Fed's Favourite Gauge Says",
         "The PCE price index, the inflation measure the Federal Reserve watches most, rose 3.8% in the year to November 2026, and core prices sped up to 3.4%. What it means for rates, the dollar, gold and Bitcoin.",
         """<p class="lead">The inflation number the Federal Reserve cares about most came out on 23 December, and it did not bring the relief many hoped for. Prices rose slowly in November itself, but over the full year inflation is still running near 3.8%, almost double the Fed's 2% goal, and the "core" measure moved up again.</p>
<h2 class="disp">What happened</h2>
<ul><li><b>Headline inflation:</b> the PCE price index rose <b>0.1%</b> in November and <b>3.8%</b> from November 2025, the same yearly pace as in October, according to the US Bureau of Economic Analysis (BEA).</li>
<li><b>Core inflation</b> (without food and energy, which jump around a lot): up <b>0.2%</b> on the month and <b>3.4%</b> on the year, up from 3.3% in October.</li>
<li><b>Households:</b> personal income rose 0.3% and spending rose 0.4%. After inflation, spending was up 0.3%. The saving rate was 4.2%.</li></ul>
<h2 class="disp">Why it matters</h2>
<p>The Fed uses this index, not the better-known CPI, to judge whether it is meeting its 2% target. On 9 December it raised its key rate to 4%–4.25% because inflation was too high. A core reading that is still rising tells the Fed its job is not done, which keeps the door open to another hike rather than a cut.</p>
<p>Higher or "higher for longer" interest rates tend to support the dollar and make assets that pay no interest, such as gold and Bitcoin, less attractive in comparison. Stocks can also feel the pressure, because borrowing costs more for companies and future profits are worth less today.</p>
<h2 class="disp">A worked example</h2>
<p>A basket of groceries and bills that cost $200 in November 2025 now costs about <b>$207.60</b> (3.8% more). Now take $10,000 in savings earning about 4% a year, close to the Fed's rate: that is roughly $400 of interest. But 3.8% inflation eats about $380 of buying power. Your real gain is only about <b>$20</b>. That thin margin is why savers, and the Fed, watch this number so closely.</p>
<h2 class="disp">What to watch on MarketLights</h2>
<p>Look at the <a href="/#rates">Dollar &amp; Rates</a> section for the 10-year Treasury yield and the dollar index: sticky inflation usually pushes both up. Then compare the lights for <a href="/gold/">gold</a>, <a href="/bitcoin/">Bitcoin</a> and the <a href="/sp500/">S&amp;P 500</a>. The next big tests are the December jobs and CPI reports in January, ahead of the Fed's meeting at the end of that month.</p>"""),
  "es": ("La inflación de EE. UU. sigue cerca del 3,8% y la subyacente sube: qué dice el indicador favorito de la Fed",
         "El índice de precios PCE, la medida de inflación que más vigila la Reserva Federal, subió un 3,8% en el año hasta noviembre de 2026, y la subyacente se aceleró al 3,4%. Qué significa para los tipos, el dólar, el oro y Bitcoin.",
         """<p class="lead">El dato de inflación que más le importa a la Reserva Federal se publicó el 23 de diciembre y no trajo el alivio que muchos esperaban. Los precios subieron poco en noviembre, pero en el conjunto del año la inflación sigue cerca del 3,8%, casi el doble del objetivo del 2% de la Fed, y la medida «subyacente» volvió a subir.</p>
<h2 class="disp">Qué pasó</h2>
<ul><li><b>Inflación general:</b> el índice de precios PCE subió un <b>0,1%</b> en noviembre y un <b>3,8%</b> respecto a noviembre de 2025, el mismo ritmo anual que en octubre, según la Oficina de Análisis Económico de EE. UU. (BEA).</li>
<li><b>Inflación subyacente</b> (sin alimentos ni energía, que oscilan mucho): un <b>0,2%</b> en el mes y un <b>3,4%</b> en el año, frente al 3,3% de octubre.</li>
<li><b>Hogares:</b> la renta personal subió un 0,3% y el gasto un 0,4%. Descontada la inflación, el gasto creció un 0,3%. La tasa de ahorro fue del 4,2%.</li></ul>
<h2 class="disp">Por qué importa</h2>
<p>La Fed usa este índice, y no el conocido IPC, para juzgar si cumple su objetivo del 2%. El 9 de diciembre subió su tipo de referencia al 4%–4,25% porque la inflación era demasiado alta. Una subyacente que todavía sube le indica a la Fed que su trabajo no ha terminado, lo que mantiene abierta la puerta a otra subida en lugar de un recorte.</p>
<p>Unos tipos más altos, o altos durante más tiempo, suelen apoyar al dólar y hacen menos atractivos, en comparación, los activos que no pagan intereses, como el oro y Bitcoin. Las bolsas también pueden notar la presión, porque endeudarse cuesta más a las empresas y los beneficios futuros valen menos hoy.</p>
<h2 class="disp">Un ejemplo con números</h2>
<p>Una cesta de compra y facturas que costaba 200 dólares en noviembre de 2025 cuesta ahora unos <b>207,60 dólares</b> (un 3,8% más). Ahora piense en 10.000 dólares de ahorro que rinden cerca de un 4% al año, próximo al tipo de la Fed: son unos 400 dólares de intereses. Pero una inflación del 3,8% se come unos 380 dólares de poder de compra. La ganancia real es de solo unos <b>20 dólares</b>. Ese margen tan estrecho explica por qué los ahorradores, y la Fed, siguen este dato tan de cerca.</p>
<h2 class="disp">Qué mirar en MarketLights</h2>
<p>Revise la sección <a href="/#rates">Dólar y tipos</a> para ver el rendimiento del bono a 10 años y el índice del dólar: una inflación persistente suele empujar ambos al alza. Después compare los semáforos del <a href="/gold/">oro</a>, de <a href="/bitcoin/">Bitcoin</a> y del <a href="/sp500/">S&amp;P 500</a>. Las próximas grandes pruebas serán los datos de empleo y de IPC de diciembre, que se publican en enero, antes de la reunión de la Fed de finales de ese mes.</p>"""),
  "fr": ("L'inflation américaine reste proche de 3,8 % et l'inflation sous-jacente grimpe : ce que dit l'indicateur préféré de la Fed",
         "L'indice des prix PCE, la mesure de l'inflation que la Réserve fédérale suit de plus près, a augmenté de 3,8 % sur un an en novembre 2026, et l'inflation sous-jacente a accéléré à 3,4 %. Ce que cela signifie pour les taux, le dollar, l'or et le Bitcoin.",
         """<p class="lead">Le chiffre d'inflation qui compte le plus pour la Réserve fédérale a été publié le 23 décembre, et il n'a pas apporté le soulagement espéré. Les prix ont peu augmenté en novembre, mais sur l'ensemble de l'année l'inflation reste proche de 3,8 %, presque le double de l'objectif de 2 % de la Fed, et la mesure « sous-jacente » a encore progressé.</p>
<h2 class="disp">Ce qui s'est passé</h2>
<ul><li><b>Inflation globale :</b> l'indice des prix PCE a augmenté de <b>0,1 %</b> en novembre et de <b>3,8 %</b> par rapport à novembre 2025, le même rythme annuel qu'en octobre, selon le Bureau d'analyse économique américain (BEA).</li>
<li><b>Inflation sous-jacente</b> (hors alimentation et énergie, très volatiles) : <b>0,2 %</b> sur le mois et <b>3,4 %</b> sur un an, contre 3,3 % en octobre.</li>
<li><b>Ménages :</b> le revenu personnel a progressé de 0,3 % et les dépenses de 0,4 %. Corrigées de l'inflation, les dépenses ont augmenté de 0,3 %. Le taux d'épargne était de 4,2 %.</li></ul>
<h2 class="disp">Pourquoi c'est important</h2>
<p>La Fed utilise cet indice, et non l'IPC plus connu, pour juger si elle atteint son objectif de 2 %. Le 9 décembre, elle a relevé son taux directeur à 4 %–4,25 % parce que l'inflation était trop élevée. Une inflation sous-jacente qui continue de monter lui indique que son travail n'est pas terminé, ce qui laisse la porte ouverte à une nouvelle hausse plutôt qu'à une baisse.</p>
<p>Des taux plus élevés, ou élevés plus longtemps, soutiennent en général le dollar et rendent moins attrayants, par comparaison, les actifs qui ne rapportent pas d'intérêts, comme l'or et le Bitcoin. Les actions peuvent aussi en souffrir, car emprunter coûte plus cher aux entreprises et les bénéfices futurs valent moins aujourd'hui.</p>
<h2 class="disp">Un exemple chiffré</h2>
<p>Un panier de courses et de factures qui coûtait 200 dollars en novembre 2025 coûte maintenant environ <b>207,60 dollars</b> (3,8 % de plus). Prenez maintenant 10 000 dollars d'épargne rapportant environ 4 % par an, proche du taux de la Fed : cela fait environ 400 dollars d'intérêts. Mais une inflation de 3,8 % grignote environ 380 dollars de pouvoir d'achat. Le gain réel n'est que d'environ <b>20 dollars</b>. Cette marge très mince explique pourquoi les épargnants, et la Fed, suivent ce chiffre de si près.</p>
<h2 class="disp">Que surveiller sur MarketLights</h2>
<p>Consultez la section <a href="/#rates">Dollar et taux</a> pour le rendement américain à 10 ans et l'indice du dollar : une inflation tenace pousse souvent les deux à la hausse. Comparez ensuite les feux de l'<a href="/gold/">or</a>, du <a href="/bitcoin/">Bitcoin</a> et du <a href="/sp500/">S&amp;P 500</a>. Les prochains grands tests seront les chiffres de l'emploi et de l'IPC de décembre, publiés en janvier, avant la réunion de la Fed de la fin de ce mois.</p>"""),
 },
]
