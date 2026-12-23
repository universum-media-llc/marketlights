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
]
