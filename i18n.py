"""MarketLights in three languages: English (main), Spanish (/es/) and French (/fr/).

STATIC  — text written in template.html / the tools bar / the calculator (replaced in the built HTML, text nodes only)
T       — short texts the page script writes (looked up in the browser with t('English text'))
The sentences built in build.py (lead, section notes, outlook) are written here per language.
"""
import copy

LANGS = ("en", "es", "fr")
LOCALE = {"en": "en-GB", "es": "es-ES", "fr": "fr-FR"}
LABEL = {"en": "EN", "es": "ES", "fr": "FR"}
FLAG = {"en": "🇬🇧", "es": "🇪🇸", "fr": "🇫🇷"}

def P(*pairs):
    return {e: (s, f) for e, s, f in pairs}

# ---------------------------------------------------------------- head
HEAD = {
    "es": {"title": "MarketLights · Semáforos diarios para cripto, bolsa, oro y petróleo",
           "desc": "Todo el mercado de un vistazo: cripto, bolsa, oro, plata, petróleo, el dólar y los tipos de interés, cada uno con un semáforo diario y explicado en palabras sencillas.",
           "og": "MarketLights: todo el mercado de un vistazo"},
    "fr": {"title": "MarketLights · Feux tricolores quotidiens pour la crypto, la bourse, l'or et le pétrole",
           "desc": "Tout le marché en un coup d'œil : crypto, bourse, or, argent, pétrole, le dollar et les taux d'intérêt, chacun avec un feu quotidien et des explications simples.",
           "og": "MarketLights : tout le marché en un coup d'œil"},
}

# ---------------------------------------------------------------- static page text
STATIC = P(
    ("Overview", "Resumen", "Aperçu"), ("Crypto", "Cripto", "Crypto"), ("Stocks", "Bolsa", "Bourse"),
    ("Commodities", "Materias primas", "Matières premières"), ("Dollar &amp; Rates", "Dólar y tipos", "Dollar et taux"), ("Debt &amp; Recession", "Deuda y recesión", "Dette et récession"),
    ("Compare", "Comparar", "Comparer"), ("Guides", "Guías", "Guides"), ("Gold Today", "Oro hoy", "L'or aujourd'hui"), ("Bitcoin Today", "Bitcoin hoy", "Le Bitcoin aujourd'hui"), ("Ethereum Today", "Ethereum hoy", "L'Ethereum aujourd'hui"), ("S&P 500 Today", "S&P 500 hoy", "S&P 500 aujourd'hui"), ("Oil Today", "Petróleo hoy", "Le pétrole aujourd'hui"), ("Free Widget", "Widget gratis", "Widget gratuit"), ("Track Record", "Historial", "Historique"), ("S&amp;P 500 Today", "S&amp;P 500 hoy", "S&amp;P 500 aujourd'hui"), ("About", "Quiénes somos", "À propos"), ("Contact", "Contacto", "Contact"),
    ("Updated", "Actualizado", "Mis à jour"), ("Date &amp; time", "Fecha y hora", "Date et heure"), ("Last update", "Última actualización", "Dernière mise à jour"), ("Your time zone", "Tu zona horaria", "Votre fuseau horaire"),
    ("Lights &amp; charts", "Luces y gráficos", "Feux et graphiques"), ("Daily close", "Cierre diario", "Clôture du jour"),
    ("Next update", "Próxima actualización", "Prochaine mise à jour"), ("Every day 02:20 UTC", "Cada día 02:20 UTC", "Chaque jour 02:20 UTC"),
    ("Live price", "Precio en vivo", "Prix en direct"), ("Every 15 seconds", "Cada 15 segundos", "Toutes les 15 secondes"),
    ("Your Currency", "Tu moneda", "Votre devise"), ("Exchange rate", "Tipo de cambio", "Taux de change"),
    ("What changes", "Qué cambia", "Ce qui change"), ("Every price on the page", "Todos los precios de la página", "Tous les prix de la page"),
    ("Green: Favourable", "Verde: favorable", "Vert : favorable"), ("rising", "subiendo", "en hausse"),
    ("Amber: Caution", "Ámbar: precaución", "Orange : prudence"),
    ("sideways: wait for confirmation", "lateral: espera confirmación", "latéral : attendre une confirmation"),
    ("Red: Danger", "Rojo: peligro", "Rouge : danger"), ("falling, possible bottom or overheated", "cayendo, posible suelo o sobrecalentado", "en baisse, creux possible ou surchauffe"),
    ("Full Colour Guide ↓", "Guía completa de colores ↓", "Guide complet des couleurs ↓"),
    ("CRYPTO Market Mood · Fear &amp; Greed, 0–100", "Ánimo del mercado CRIPTO · Miedo y codicia, 0–100", "Humeur du marché CRYPTO · Peur et avidité, 0–100"),
    ("Extreme fear", "Miedo extremo", "Peur extrême"), ("Extreme greed", "Codicia extrema", "Avidité extrême"),
    ("Stock-Market Fear · VIX", "Miedo en la bolsa · VIX", "Peur en bourse · VIX"), ("Calm", "Calma", "Calme"), ("Fear", "Miedo", "Peur"),
    ("Precious Metals", "Metales preciosos", "Métaux précieux"), ("Energy", "Energía", "Énergie"),
    ("US DOLLAR Index", "Índice del DÓLAR", "Indice du DOLLAR"), ("Open Dollar Chart", "Abrir gráfico del dólar", "Ouvrir le graphique du dollar"),
    ("Advertisement", "Publicidad", "Publicité"), ("Colour Guide", "Guía de colores", "Guide des couleurs"),
    ("Every colour on this page means one thing only.", "Cada color de esta página significa una sola cosa.", "Chaque couleur de cette page a un seul sens."),
    ("Traffic Light", "Semáforo", "Feu tricolore"), ("Green: favourable", "Verde: favorable", "Vert : favorable"), (". Rising.", ". Subiendo.", ". En hausse."),
    ("Amber: caution", "Ámbar: precaución", "Orange : prudence"),
    (". Possible bottom or sideways; wait for confirmation.", ". Posible suelo o lateral; espera confirmación.", ". Creux possible ou latéral ; attendre une confirmation."),
    ("Red: danger", "Rojo: peligro", "Rouge : danger"), (". Falling or overheated.", ". Cayendo o sobrecalentado.", ". En baisse ou en surchauffe."),
    ("Grey dashed: not rated", "Gris discontinuo: sin calificar", "Gris pointillé : non noté"),
    (". Too volatile for a signal.", ". Demasiado volátil para dar señal.", ". Trop volatil pour un signal."),
    ("Trend &amp; Chart Lines", "Tendencia y líneas del gráfico", "Tendance et lignes du graphique"),
    ("Green: uptrend", "Verde: tendencia alcista", "Vert : tendance haussière"),
    (". Price above its 50-day average. Also the positive sign.", ". Precio por encima de su media de 50 días. También la señal positiva.", ". Prix au-dessus de sa moyenne à 50 jours. Aussi le signal positif."),
    ("Red: downtrend", "Rojo: tendencia bajista", "Rouge : tendance baissière"),
    (". Price below its 50-day average. Also the negative sign.", ". Precio por debajo de su media de 50 días. También la señal negativa.", ". Prix sous sa moyenne à 50 jours. Aussi le signal négatif."),
    ("Pink dotted: 50-day average", "Rosa punteado: media de 50 días", "Rose pointillé : moyenne à 50 jours"),
    ("(50d). Medium-term trend.", "(50d). Tendencia a medio plazo.", "(50j). Tendance à moyen terme."),
    ("Grey dashed: 200-day average", "Gris discontinuo: media de 200 días", "Gris pointillé : moyenne à 200 jours"),
    ("(200d). Long-term trend, the most watched line.", "(200d). Tendencia a largo plazo, la línea más vigilada.", "(200j). Tendance à long terme, la ligne la plus suivie."),
    ("Price Levels", "Niveles de precio", "Niveaux de prix"), ("Green: support", "Verde: soporte", "Vert : support"),
    (". A floor where buyers stepped in before. A close below it is a negative sign.", ". Un suelo donde antes entraron compradores. Un cierre por debajo es una señal negativa.", ". Un plancher où des acheteurs sont déjà intervenus. Une clôture en dessous est un signal négatif."),
    ("Red: resistance", "Rojo: resistencia", "Rouge : résistance"),
    (". A ceiling where sellers stepped in before. A close above it is a positive sign.", ". Un techo donde antes entraron vendedores. Un cierre por encima es una señal positiva.", ". Un plafond où des vendeurs sont déjà intervenus. Une clôture au-dessus est un signal positif."),
    ("Purple: where price sits", "Morado: dónde está el precio", "Violet : où se situe le prix"),
    (". Pale = near its 2-year low; dark = near its record.", ". Claro = cerca de su mínimo de 2 años; oscuro = cerca de su récord.", ". Clair = près de son plus bas sur 2 ans ; foncé = près de son record."),
    ("Rose: distance from the record", "Rosa: distancia al récord", "Rose : distance au record"),
    (". How far price is below its all-time high.", ". Cuánto está el precio por debajo de su máximo histórico.", ". De combien le prix est sous son plus haut historique."),
    ("RSI &amp; Market Mood", "RSI y ánimo del mercado", "RSI et humeur du marché"),
    ("Soft blue: oversold", "Azul suave: sobrevendido", "Bleu doux : survendu"),
    (". RSI below 30: sold hard, often near a bounce.", ". RSI por debajo de 30: muy vendido, a menudo cerca de un rebote.", ". RSI sous 30 : fortement vendu, souvent proche d'un rebond."),
    ("Soft orange: overbought", "Naranja suave: sobrecomprado", "Orange doux : suracheté"),
    (". RSI above 70: bought hard, often near a pullback.", ". RSI por encima de 70: muy comprado, a menudo cerca de un retroceso.", ". RSI au-dessus de 70 : fortement acheté, souvent proche d'un repli."),
    ("Mood bar", "Barra de ánimo", "Barre d'humeur"), ("red = extreme fear", "rojo = miedo extremo", "rouge = peur extrême"),
    ("green = extreme greed", "verde = codicia extrema", "vert = avidité extrême"),
    ("Dollar green: the US dollar box", "Verde dólar: la caja del dólar", "Vert dollar : la case du dollar"),
    ('. Arrow up and "Strong" = a headwind for crypto and gold; arrow down and "Weak" = a tailwind.', '. Flecha arriba y "Fuerte" = viento en contra para cripto y oro; flecha abajo y "Débil" = viento a favor.', '. Flèche vers le haut et « Fort » = vent contraire pour la crypto et l\'or ; flèche vers le bas et « Faible » = vent porteur.'),
    ("Information and education only, not financial advice.", "Solo información y educación, no es asesoramiento financiero.", "Information et éducation uniquement, pas un conseil financier."),
    ("Market Lights", "Market Lights", "Market Lights"), ("Unit Converter", "Conversor de unidades", "Convertisseur d'unités"),
    ("Privacy Policy", "Privacidad", "Confidentialité"), ("Terms &amp; Disclaimer", "Términos y aviso legal", "Conditions et avertissement"),
    # tools bar + calculator
    ("Metals", "Metales", "Métaux"), ("Everyday", "Día a día", "Au quotidien"),
    ("Bitcoin Rainbow Chart", "Gráfico arcoíris de Bitcoin", "Graphique arc-en-ciel du Bitcoin"),
    ("Bitcoin Signal Today", "Señal de Bitcoin hoy", "Signal Bitcoin du jour"),
    ("Bitcoin DCA Calculator", "Calculadora DCA de Bitcoin", "Calculateur DCA Bitcoin"),
    ("Crypto Profit Calculator", "Calculadora de ganancias cripto", "Calculateur de profits crypto"),
    ("Compare Markets: Crypto vs Stocks vs Gold", "Comparar mercados: cripto, bolsa y oro", "Comparer les marchés : crypto, bourse et or"),
    ("Compare Markets", "Comparar mercados", "Comparer les marchés"),
    ("Gold Price per Gram", "Precio del oro por gramo", "Prix de l'or au gramme"), ("Silver Price per Gram", "Precio de la plata por gramo", "Prix de l'argent au gramme"),
    ("Zakat Calculator", "Calculadora de zakat", "Calculateur de zakat"), ("Troy Ounce to Grams", "Onza troy a gramos", "Once troy en grammes"),
    ("Currency Converter", "Conversor de divisas", "Convertisseur de devises"), ("Percentage Calculator", "Calculadora de porcentajes", "Calculateur de pourcentage"),
    ("Rule of Three", "Regla de tres", "Règle de trois"), ("Kg to Lbs", "Kg a libras", "Kg en livres"), ("All Unit Converters", "Todos los conversores", "Tous les convertisseurs"),
    ("Calculator", "Calculadora", "Calculatrice"),
    ("Tap any number on the page to bring it in. Keyboard works too: Enter = equals, Esc = clear.", "Toca cualquier número de la página para traerlo. También funciona el teclado: Enter = igual, Esc = borrar.", "Touchez un nombre de la page pour l'ajouter. Le clavier marche aussi : Entrée = égal, Échap = effacer."),
)

LONG = {  # long footer paragraphs, matched on their first words
    "The lights describe market conditions": (
        "Las luces describen el estado del mercado a partir de datos públicos de precios; no son instrucciones para comprar, vender o mantener. Los resultados pasados, incluidos nuestros backtests, no garantizan resultados futuros. Los precios de cripto, bolsa y materias primas pueden caer con fuerza. Decide por tu cuenta y, si lo necesitas, consulta a un asesor autorizado.",
        "Les feux décrivent l'état du marché à partir de données de prix publiques ; ce ne sont pas des instructions pour acheter, vendre ou conserver. Les résultats passés, y compris nos backtests, ne garantissent pas les résultats futurs. Les prix de la crypto, des actions et des matières premières peuvent chuter fortement. Décidez par vous-même et, si besoin, consultez un conseiller agréé."),
    "Data: Coin Metrics": (
        "Datos: Coin Metrics (precios, línea de coste medio), Alternative.me (miedo y codicia cripto), Reserva Federal de St. Louis FRED (índice del dólar, S&amp;P 500, Nasdaq, Dow Jones, VIX, petróleo Brent y WTI, gas natural, tipos de interés e inflación), gold-api.com (plata, platino, paladio). Los precios están en dólares y se convierten a tu moneda al último tipo de cambio; los índices bursátiles se muestran en puntos y nunca se convierten. El ORO se sigue con el token PAXG, respaldado por oro físico. Se actualiza una vez al día.",
        "Données : Coin Metrics (prix, ligne de coût moyen), Alternative.me (peur et avidité crypto), Réserve fédérale de St. Louis FRED (indice du dollar, S&amp;P 500, Nasdaq, Dow Jones, VIX, pétrole Brent et WTI, gaz naturel, taux d'intérêt et inflation), gold-api.com (argent, platine, palladium). Les prix sont en dollars et convertis dans votre devise au dernier taux ; les indices boursiers sont affichés en points et jamais convertis. L'OR est suivi via le jeton PAXG, adossé à de l'or physique. Mis à jour une fois par jour."),
}

# ---------------------------------------------------------------- texts written by the page script
T = P(
    ("rising", "subiendo", "en hausse"), ("falling", "bajando", "en baisse"), ("flat", "estable", "stable"),
    ("Liquidity: is money flowing into markets?", "Liquidez: ¿está entrando dinero en los mercados?", "Liquidité : l'argent entre-t-il sur les marchés ?"),
    ("US liquidity is {dir}: {t} trillion dollars, {c} in 3 months (to {d}). Bitcoin in the same 3 months: {b}.",
     "La liquidez en EE. UU. está {dir}: {t} billones de dólares, {c} en 3 meses (hasta el {d}). Bitcoin en esos mismos 3 meses: {b}.",
     "La liquidité américaine est {dir} : {t} billions de dollars, {c} en 3 mois (au {d}). Bitcoin sur ces mêmes 3 mois : {b}."),
    ("US money supply (M2): {m} in a year.", "Masa monetaria de EE. UU. (M2): {m} en un año.", "Masse monétaire américaine (M2) : {m} sur un an."),
    ("Liquidity here = the US central bank balance sheet, minus the Treasury cash account and reverse repos: the money the system leaves in the markets. When it rises, Bitcoin and stocks have often risen with it, sometimes weeks or months later; when it falls, they often struggle. A loose link, not a rule. Source: US Federal Reserve (FRED), weekly.",
     "Liquidez aquí = el balance del banco central de EE. UU., menos la cuenta de caja del Tesoro y las recompras inversas: el dinero que el sistema deja en los mercados. Cuando sube, Bitcoin y la bolsa a menudo han subido con ella, a veces semanas o meses después; cuando baja, suelen sufrir. Un vínculo flojo, no una regla. Fuente: Reserva Federal de EE. UU. (FRED), semanal.",
     "Liquidité ici = le bilan de la banque centrale américaine, moins le compte de trésorerie du Trésor et les prises en pension inversées : l'argent que le système laisse sur les marchés. Quand elle monte, Bitcoin et les actions ont souvent monté avec elle, parfois des semaines ou des mois plus tard ; quand elle baisse, ils peinent souvent. Un lien lâche, pas une règle. Source : Réserve fédérale américaine (FRED), hebdomadaire."),
    ("US net liquidity (trillion $)", "Liquidez neta de EE. UU. (billones de $)", "Liquidité nette américaine (billions de $)"),
    ("Bitcoin price (log scale)", "Precio de Bitcoin (escala logarítmica)", "Prix du Bitcoin (échelle logarithmique)"),
    ("Move the mouse or your finger over the chart to read the values.", "Pasa el ratón o el dedo por el gráfico para leer los valores.", "Passez la souris ou le doigt sur le graphique pour lire les valeurs."),
    ("Net bets (tonnes)", "Apuestas netas (toneladas)", "Paris nets (tonnes)"), ("Liquidity", "Liquidez", "Liquidité"),
    ("1 year", "1 año", "1 an"), ("2 years", "2 años", "2 ans"), ("3 years", "3 años", "3 ans"), ("All", "Todo", "Tout"),
    ("US money supply M2 (trillion $)", "Masa monetaria M2 de EE. UU. (billones de $)", "Masse monétaire M2 américaine (billions de $)"),
    ("Who is selling gold?", "¿Quién vende oro?", "Qui vend de l'or ?"),
    ("Big speculators hold net bets of {t} tonnes on rising gold ({d}), their highest in six months.",
     "Los grandes especuladores tienen apuestas netas de {t} toneladas a que el oro sube ({d}), su nivel más alto en seis meses.",
     "Les grands spéculateurs détiennent des paris nets de {t} tonnes sur la hausse de l'or ({d}), leur plus haut niveau en six mois."),
    ("Big speculators hold net bets of {t} tonnes on rising gold ({d}), {c} since their six-month high of {h} tonnes ({hd}). Gold price in the same weeks: {p}.",
     "Los grandes especuladores tienen apuestas netas de {t} toneladas a que el oro sube ({d}), {c} desde su máximo de seis meses de {h} toneladas ({hd}). Precio del oro en esas mismas semanas: {p}.",
     "Les grands spéculateurs détiennent des paris nets de {t} tonnes sur la hausse de l'or ({d}), {c} depuis leur plus haut de six mois de {h} tonnes ({hd}). Prix de l'or sur ces mêmes semaines : {p}."),
    ("Big speculators = hedge funds and other managed money trading gold futures in New York, often with borrowed money. When they sell in a hurry, the price can fall even while long-term buyers keep buying. Source: US CFTC, Commitments of Traders (weekly, public data).",
     "Grandes especuladores = fondos de cobertura y otros gestores que operan futuros de oro en Nueva York, a menudo con dinero prestado. Cuando venden con prisa, el precio puede caer aunque los compradores de largo plazo sigan comprando. Fuente: CFTC de EE. UU., Commitments of Traders (semanal, datos públicos).",
     "Grands spéculateurs = fonds spéculatifs et autres gérants qui négocient des contrats à terme sur l'or à New York, souvent avec de l'argent emprunté. Quand ils vendent dans l'urgence, le prix peut baisser même si les acheteurs de long terme continuent d'acheter. Source : CFTC américaine, Commitments of Traders (hebdomadaire, données publiques)."),
    ("Gold price", "Precio del oro", "Prix de l'or"),
    ("Big speculators: net bets on gold (tonnes)", "Grandes especuladores: apuestas netas al oro (toneladas)", "Grands spéculateurs : paris nets sur l'or (tonnes)"),
    ("Danger", "Peligro", "Danger"), ("Caution", "Precaución", "Prudence"), ("Favourable", "Favorable", "Favorable"),
    ("Falling", "Cayendo", "En baisse"), ("Possible bottom", "Posible suelo", "Creux possible"), ("Sideways", "Lateral", "Latéral"),
    ("Rising", "Subiendo", "En hausse"), ("Overheated", "Sobrecalentado", "En surchauffe"),
    ("Not rated", "Sin calificar", "Non noté"), ("Too volatile for a signal", "Demasiado volátil para dar señal", "Trop volatil pour un signal"),
    ("Close", "Cierre", "Clôture"), ('US debt and bonds', 'Deuda y bonos de EE. UU.', 'Dette et obligations américaines'), ('In this section', 'En esta sección', 'Dans cette section'), ('Euro', 'Euro', 'Euro'), ('Japanese yen', 'Yen japonés', 'Yen japonais'), ('Mexican peso', 'Peso mexicano', 'Peso mexicain'), ('Stronger', 'Más fuerte', 'Plus fort'), ('Weaker', 'Más débil', 'Plus faible'), ('Steady', 'Estable', 'Stable'), ('1 US dollar buys {v} {c}.', '1 dólar estadounidense compra {v} {c}.', '1 dollar américain achète {v} {c}.'), ('1 {c} buys {v} US dollars.', '1 {c} compra {v} dólares estadounidenses.', '1 {c} achète {v} dollars américains.'), ('The {c} is {p} against the dollar in 30 days ({d}).', 'El {c} está {p} frente al dólar en 30 días ({d}).', 'Le {c} est à {p} face au dollar sur 30 jours ({d}).'), ('Last year', 'Último año', 'Dernière année'), ('Currencies against the dollar', 'Divisas frente al dólar', 'Devises face au dollar'), ("Green = the currency got stronger against the US dollar in the last 30 days, red = weaker. The small chart shows the currency's strength over a year.", 'Verde = la divisa se ha fortalecido frente al dólar en los últimos 30 días, rojo = se ha debilitado. El pequeño gráfico muestra su fortaleza durante un año.', "Vert = la devise s'est renforcée face au dollar sur les 30 derniers jours, rouge = affaiblie. Le petit graphique montre sa force sur un an."), ('about flat', 'casi sin cambios', 'quasi stable'), ('What moves gold: the real interest rate', 'Lo que mueve el oro: el tipo de interés real', "Ce qui fait bouger l'or : le taux d'intérêt réel"), ('The 10-year US interest rate after inflation is {r}%, {dir} {c} points in 3 months. Falling real rates usually help gold; rising ones weigh on it. Markets expect inflation of {b}% a year over the next 10 years.', 'El tipo de interés de EE. UU. a 10 años descontada la inflación es {r}%, {dir} {c} puntos en 3 meses. Los tipos reales a la baja suelen ayudar al oro; al alza, le pesan. Los mercados esperan una inflación del {b}% anual en los próximos 10 años.', "Le taux américain à 10 ans après inflation est de {r} %, {dir} de {c} points en 3 mois. Des taux réels en baisse aident souvent l'or ; en hausse, ils le freinent. Les marchés attendent une inflation de {b} % par an sur les 10 prochaines années."), ('Real rate = the 10-year inflation-protected US Treasury yield (TIPS). Expected inflation = the 10-year breakeven rate. Source: US Federal Reserve (FRED), weekly. A tendency, not a rule.', 'Tipo real = rendimiento del bono del Tesoro de EE. UU. a 10 años protegido contra la inflación (TIPS). Inflación esperada = tasa de inflación implícita a 10 años. Fuente: Reserva Federal de EE. UU. (FRED), semanal. Una tendencia, no una regla.', "Taux réel = rendement à 10 ans du Trésor américain indexé sur l'inflation (TIPS). Inflation attendue = point mort d'inflation à 10 ans. Source : Réserve fédérale américaine (FRED), hebdomadaire. Une tendance, pas une règle."), ('Real interest rate, 10 years (%)', 'Tipo de interés real, 10 años (%)', "Taux d'intérêt réel, 10 ans (%)"), ('Real rate', 'Tipo real', 'Taux réel'), ('Expected inflation, 10 years (%)', 'Inflación esperada, 10 años (%)', 'Inflation attendue, 10 ans (%)'), ('Expected inflation', 'Inflación esperada', 'Inflation attendue'), ('US national debt, right now', 'Deuda nacional de EE. UU., ahora mismo', 'Dette nationale américaine, en ce moment'), ('Starts from the US Treasury figure of {d} and adds the average growth of the past year, second by second. An estimate between official updates.', 'Parte de la cifra del Tesoro de EE. UU. del {d} y suma el crecimiento medio del último año, segundo a segundo. Una estimación entre actualizaciones oficiales.', "Part du chiffre du Trésor américain du {d} et ajoute la croissance moyenne de l'année écoulée, seconde par seconde. Une estimation entre deux mises à jour officielles."), ('Per person in the US', 'Por persona en EE. UU.', 'Par habitant aux États-Unis'), ('Growing by', 'Crece', 'Augmente de'), ('a second', 'por segundo', 'par seconde'), ('Interest paid since you opened this page', 'Intereses pagados desde que abriste esta página', "Intérêts payés depuis l'ouverture de cette page"), ('Last 2 years', 'Últimos 2 años', '2 dernières années'), ('Rising', 'Subiendo', 'En hausse'), ('Falling', 'Bajando', 'En baisse'), ('Mixed', 'Mixto', 'Mitigé'), ('Cutting', 'Bajando tipos', 'En baisse'), ('Hiking', 'Subiendo tipos', 'En hausse'), ('On hold', 'Sin cambios', 'Inchangé'), ('Six months ago: {v}%.', 'Hace seis meses: {v}%.', 'Il y a six mois : {v} %.'), ('Near target', 'Cerca del objetivo', 'Proche de la cible'), ('Above target', 'Por encima del objetivo', 'Au-dessus de la cible'), ('Target: 2% (dashed line).', 'Objetivo: 2% (línea discontinua).', 'Cible : 2 % (ligne pointillée).'), ('Tap any button to jump to its section and see the details.', 'Toca cualquier botón para ir a su sección y ver los detalles.', 'Touchez un bouton pour aller à sa section et voir les détails.'), ('Low', 'Bajo', 'Faible'), ('High', 'Alto', 'Élevé'), ('OK', 'OK', 'OK'), ('Warning', 'Alerta', 'Alerte'), ('Recession watch', 'Vigilancia de recesión', 'Surveillance de la récession'), ('Three signals that have warned before most US recessions. Recession risk now: {w}.', 'Tres señales que han avisado antes de la mayoría de las recesiones de EE. UU. Riesgo de recesión ahora: {w}.', "Trois signaux qui ont prévenu avant la plupart des récessions américaines. Risque de récession aujourd'hui : {w}."), ('Recession risk', 'Riesgo de recesión', 'Risque de récession'), ('Green: no signal. Amber: one signal on watch. Red: at least one clear warning.', 'Verde: ninguna señal. Ámbar: una señal en vigilancia. Rojo: al menos una alerta clara.', 'Vert : aucun signal. Ambre : un signal sous surveillance. Rouge : au moins une alerte nette.'), ('Yield curve', 'Curva de tipos', 'Courbe des taux'), ('10-year minus 2-year US rate. Below zero (inverted) has come before most US recessions; the recession often starts after it turns positive again.', 'Tipo a 10 años menos tipo a 2 años de EE. UU. Por debajo de cero (invertida) ha precedido a la mayoría de las recesiones; la recesión suele empezar cuando vuelve a ser positiva.', 'Taux à 10 ans moins taux à 2 ans américains. Sous zéro (inversée), elle a précédé la plupart des récessions ; la récession commence souvent quand elle redevient positive.'), ('10-year rate minus 2-year rate, in points ({d}).', 'Tipo a 10 años menos tipo a 2 años, en puntos ({d}).', 'Taux à 10 ans moins taux à 2 ans, en points ({d}).'), ('Jobs (Sahm rule)', 'Empleo (regla de Sahm)', 'Emploi (règle de Sahm)'), ('How far US unemployment (3-month average) has risen above its low of the past year. 0.5 points or more has marked the start of every US recession since 1970.', 'Cuánto ha subido el paro de EE. UU. (media de 3 meses) por encima de su mínimo del último año. 0,5 puntos o más ha marcado el inicio de todas las recesiones de EE. UU. desde 1970.', "De combien le chômage américain (moyenne sur 3 mois) a monté au-dessus de son plus bas de l'année passée. 0,5 point ou plus a marqué le début de chaque récession américaine depuis 1970."), ('Rise in unemployment, in points ({d}). Warning at 0.5.', 'Subida del paro, en puntos ({d}). Alerta en 0,5.', 'Hausse du chômage, en points ({d}). Alerte à 0,5.'), ('Financial stress', 'Estrés financiero', 'Stress financier'), ('St. Louis Fed index of stress in markets (rates, spreads, volatility). Zero = normal; above zero = more stress than usual; above 1 = high stress, as in 2008 and 2020.', 'Índice de estrés de los mercados de la Fed de St. Louis (tipos, diferenciales, volatilidad). Cero = normal; por encima de cero = más estrés de lo habitual; por encima de 1 = estrés alto, como en 2008 y 2020.', "Indice de stress des marchés de la Fed de St. Louis (taux, écarts, volatilité). Zéro = normal ; au-dessus de zéro = plus de stress que d'habitude ; au-dessus de 1 = stress élevé, comme en 2008 et 2020."), ('Zero is normal ({d}).', 'Cero es normal ({d}).', 'Zéro est normal ({d}).'), ('Recession signals since 1980', 'Señales de recesión desde 1980', 'Signaux de récession depuis 1980'), ('Source: US Federal Reserve (FRED): 10-year minus 2-year Treasury rate, Sahm rule real-time indicator, St. Louis Fed Financial Stress Index. Monthly. Signals, not predictions; not financial advice.', 'Fuente: Reserva Federal de EE. UU. (FRED): tipo del Tesoro a 10 años menos 2 años, indicador en tiempo real de la regla de Sahm, Índice de Estrés Financiero de la Fed de St. Louis. Mensual. Señales, no predicciones; no es asesoramiento financiero.', 'Source : Réserve fédérale américaine (FRED) : taux du Trésor à 10 ans moins 2 ans, indicateur en temps réel de la règle de Sahm, indice de stress financier de la Fed de St. Louis. Mensuel. Des signaux, pas des prédictions ; pas un conseil financier.'), ('Yield curve: 10-year minus 2-year (below 0 = inverted)', 'Curva de tipos: 10 años menos 2 años (bajo 0 = invertida)', 'Courbe des taux : 10 ans moins 2 ans (sous 0 = inversée)'), ('Jobs: Sahm rule (0.5 = recession signal)', 'Empleo: regla de Sahm (0,5 = señal de recesión)', 'Emploi : règle de Sahm (0,5 = signal de récession)'), ('Financial stress (0 = normal)', 'Estrés financiero (0 = normal)', 'Stress financier (0 = normal)'), ('Stress', 'Estrés', 'Stress'), ('Silver', 'Plata', 'Argent'), ('Platinum', 'Platino', 'Platine'), ('Palladium', 'Paladio', 'Palladium'), ('Gas', 'Gas', 'Gaz'), ('rates_low', 'bajos', 'bas'), ('rates_normal', 'normales', 'normaux'), ('rates_high', 'altos', 'élevés'), ('Interest rates', 'Tipos de interés', "Taux d'intérêt"), ("<b>Dots</b> = each market's light (green good, amber caution, red danger). <b>Interest rates</b> = the US central bank rate minus inflation: low means cheap borrowing, high means expensive. <b>US dollar</b> = above or below its 200-day average; a strong dollar usually weighs on crypto and gold. <b>Liquidity</b> = money flowing into markets. <b>Bonds</b> = whether the bond market is worried about US debt. <b>Recession risk</b> = three warning signals (see Recession watch). Word colours: green = good for markets, amber = watch, red = headwind. Gold circles <b>i</b> and <b>?</b> anywhere on the page: tap them for an explanation.", '<b>Puntos</b> = la luz de cada mercado (verde bien, ámbar precaución, rojo peligro). <b>Tipos de interés</b> = el tipo del banco central de EE. UU. menos la inflación: bajos significa crédito barato, altos significa caro. <b>Dólar</b> = por encima o por debajo de su media de 200 días; un dólar fuerte suele pesar sobre las criptos y el oro. <b>Liquidez</b> = dinero que entra en los mercados. <b>Bonos</b> = si al mercado de bonos le preocupa la deuda de EE. UU. <b>Riesgo de recesión</b> = tres señales de alerta (ver Vigilancia de recesión). Colores de las palabras: verde = bueno para los mercados, ámbar = atención, rojo = viento en contra. Círculos dorados <b>i</b> y <b>?</b> en toda la página: tócalos para ver una explicación.', "<b>Points</b> = le feu de chaque marché (vert bien, ambre prudence, rouge danger). <b>Taux d'intérêt</b> = le taux de la banque centrale américaine moins l'inflation : bas signifie crédit bon marché, élevés signifie cher. <b>Dollar</b> = au-dessus ou en dessous de sa moyenne à 200 jours ; un dollar fort pèse souvent sur les cryptos et l'or. <b>Liquidité</b> = l'argent qui entre sur les marchés. <b>Obligations</b> = si le marché obligataire s'inquiète de la dette américaine. <b>Risque de récession</b> = trois signaux d'alerte (voir Surveillance de la récession). Couleurs des mots : vert = bon pour les marchés, ambre = vigilance, rouge = vent contraire. Cercles dorés <b>i</b> et <b>?</b> partout sur la page : touchez-les pour une explication."), ('US debt is {dg}% of the economy. The bond market is {w}: the 10-year yield is {gap} points below growth plus inflation.', 'La deuda de EE. UU. es el {dg}% de la economía. El mercado de bonos está {w}: el rendimiento a 10 años está {gap} puntos por debajo del crecimiento más la inflación.', "La dette américaine représente {dg} % de l'économie. Le marché obligataire est {w} : le rendement à 10 ans est {gap} points en dessous de la croissance plus l'inflation."), ('US debt is {dg}% of the economy. The bond market is {w}: the 10-year yield is {gap} points above growth plus inflation.', 'La deuda de EE. UU. es el {dg}% de la economía. El mercado de bonos está {w}: el rendimiento a 10 años está {gap} puntos por encima del crecimiento más la inflación.', "La dette américaine représente {dg} % de l'économie. Le marché obligataire est {w} : le rendement à 10 ans est {gap} points au-dessus de la croissance plus l'inflation."), ('Debt & Bonds', 'Deuda y bonos', 'Dette et obligations'), ('Calm', 'Tranquilo', 'Calme'), ('Watch', 'Atento', 'Vigilance'), ('Worried', 'Preocupado', 'Inquiet'), ('below', 'por debajo de', 'en dessous de'), ('above', 'por encima de', 'au-dessus de'), ("If investors feared the US debt, they would demand a 10-year yield above the economy's growth plus inflation. Yield more than 0.5 points below = calm; within 0.5 points = watch; more than 0.5 points above = worried.", 'Si los inversores temieran la deuda de EE. UU., exigirían un rendimiento a 10 años por encima del crecimiento más la inflación. Rendimiento más de 0,5 puntos por debajo = tranquilo; a menos de 0,5 puntos = atento; más de 0,5 puntos por encima = preocupado.', "Si les investisseurs craignaient la dette américaine, ils exigeraient un rendement à 10 ans supérieur à la croissance plus l'inflation. Rendement plus de 0,5 point en dessous = calme ; à moins de 0,5 point = vigilance ; plus de 0,5 point au-dessus = inquiet."), ('US debt is {dg}% of the economy. The bond market is {w}: the 10-year yield is {gap} points {dir} growth plus inflation.', 'La deuda de EE. UU. es el {dg}% de la economía. El mercado de bonos está {w}: el rendimiento a 10 años está {gap} puntos {dir} el crecimiento más la inflación.', "La dette américaine représente {dg} % de l'économie. Le marché obligataire est {w} : le rendement à 10 ans est {gap} points {dir} la croissance plus l'inflation."), ('US debt vs the economy', 'Deuda de EE. UU. frente a la economía', "Dette américaine face à l'économie"), ('Debt: {v} trillion dollars ({q}). Above 100% is what many economists call the danger zone.', 'Deuda: {v} billones de dólares ({q}). Por encima del 100% es lo que muchos economistas llaman la zona de peligro.', "Dette : {v} billions de dollars ({q}). Au-dessus de 100 %, c'est ce que beaucoup d'économistes appellent la zone de danger."), ('Bond market worry', 'Preocupación del mercado de bonos', 'Inquiétude du marché obligataire'), ('10-year yield {y}% vs economy growth + inflation {g}%.', 'Rendimiento a 10 años {y}% frente a crecimiento + inflación {g}%.', 'Rendement à 10 ans {y} % contre croissance + inflation {g} %.'), ('Interest bill', 'Factura de intereses', 'Facture des intérêts'), ('{c} cents of every dollar the US government takes in go to interest ({q}).', '{c} centavos de cada dólar que ingresa el gobierno de EE. UU. se van en intereses ({q}).', "{c} cents de chaque dollar perçu par l'État américain partent en intérêts ({q})."), ('US debt and bonds since 1970', 'Deuda y bonos de EE. UU. desde 1970', 'Dette et obligations américaines depuis 1970'), ('Source: US Federal Reserve (FRED): federal debt to GDP, nominal GDP, 10-year Treasury yield, federal interest payments and receipts. Quarterly; the latest figures are one to two quarters behind. Not financial advice.', 'Fuente: Reserva Federal de EE. UU. (FRED): deuda federal sobre PIB, PIB nominal, rendimiento del bono a 10 años, pagos de intereses e ingresos federales. Trimestral; las últimas cifras van uno o dos trimestres atrasadas. No es asesoramiento financiero.', 'Source : Réserve fédérale américaine (FRED) : dette fédérale sur PIB, PIB nominal, rendement à 10 ans, intérêts et recettes fédérales. Trimestriel ; les derniers chiffres ont un à deux trimestres de retard. Pas un conseil financier.'), ('10 years', '10 años', '10 ans'), ('30 years', '30 años', '30 ans'), ('Debt as % of the economy (GDP)', 'Deuda como % de la economía (PIB)', "Dette en % de l'économie (PIB)"), ('Debt/GDP', 'Deuda/PIB', 'Dette/PIB'), ('10-year yield (solid) vs growth + inflation (dashed)', 'Rendimiento a 10 años (continuo) frente a crecimiento + inflación (discontinuo)', 'Rendement à 10 ans (plein) contre croissance + inflation (pointillé)'), ('10-year yield', 'Rendimiento a 10 años', 'Rendement à 10 ans'), ('Growth + inflation', 'Crecimiento + inflación', 'Croissance + inflation'), ('Interest as % of government income', 'Intereses como % de los ingresos del gobierno', "Intérêts en % des recettes de l'État"), ('Interest', 'Intereses', 'Intérêts'), ('Bonds', 'Bonos', 'Obligations'), ("The light is worked out once a day from each day's final price (the close), so it does not flicker with every move. The live price changes every few seconds. Crypto days close at midnight UTC; stocks, oil and gas at the US market close.", 'La luz se calcula una vez al día con el precio final de cada día (el cierre), para que no cambie con cada movimiento. El precio en vivo cambia cada pocos segundos. Las criptos cierran a medianoche UTC; acciones, petróleo y gas al cierre del mercado de EE. UU.', 'Le feu est calculé une fois par jour à partir du prix final de chaque jour (la clôture), pour ne pas changer à chaque mouvement. Le prix en direct change toutes les quelques secondes. Les cryptos clôturent à minuit UTC ; actions, pétrole et gaz à la clôture du marché américain.'), ("Price the light uses", "Precio que usa la luz", "Prix utilisé par le feu"), ("in 7 days", "en 7 días", "en 7 jours"),
    ("LIVE", "EN VIVO", "DIRECT"), ("See the chart", "Ver el gráfico", "Voir le graphique"), ("Price right now", "Precio ahora mismo", "Prix en ce moment"), ("vs close", "vs cierre", "vs clôture"),
    ("since close", "desde el cierre", "depuis la clôture"),
    ("in 24h", "en 24 h", "sur 24 h"),
    ("per troy ounce", "por onza troy", "par once troy"), ("Price only", "Solo precio", "Prix seul"),
    ("Light once we have enough history", "Luz cuando tengamos suficiente historial", "Feu dès que l'historique suffira"),
    ("Spot", "Contado", "Comptant"), ("vs spot below", "vs contado abajo", "vs comptant ci-dessous"),
    ("Metals", "Metales", "Métaux"), ("Energy", "Energía", "Énergie"), ("Crypto", "Cripto", "Crypto"), ("Stocks", "Bolsa", "Bourse"),
    ("Precious Metals", "Metales preciosos", "Métaux précieux"),
    ("Money", "Dinero", "Argent"), ("US dollar", "Dólar", "Dollar"), ("strong", "fuerte", "fort"), ("weak", "débil", "faible"),
    ("cheap", "barato", "bon marché"), ("expensive", "caro", "cher"), ("neutral", "neutral", "neutre"), ("not rated", "sin calificar", "non noté"),
    ("Record", "Récord", "Record"), ("2-yr low", "Mín. 2 años", "Plus bas 2 ans"),
    ("Daily Close", "Cierre diario", "Clôture du jour"), ("30 days", "30 días", "30 jours"), ("Trend", "Tendencia", "Tendance"),
    ("Uptrend", "Alcista", "Haussière"), ("Downtrend", "Bajista", "Baissière"),
    ("RSI · 14 Days", "RSI · 14 días", "RSI · 14 jours"), ("Oversold", "Sobrevendido", "Survendu"), ("Neutral", "Neutral", "Neutre"),
    ("Overbought", "Sobrecomprado", "Suracheté"), ("From Its Record", "Desde su récord", "Depuis son record"),
    ("Support", "Soporte", "Support"), ("Resistance", "Resistencia", "Résistance"), ("Weekly", "Semanal", "Hebdo"),
    ("none below in the last six months", "ninguno debajo en los últimos seis meses", "aucun en dessous sur six mois"),
    ("none above in the last six months", "ninguna encima en los últimos seis meses", "aucune au-dessus sur six mois"),
    ("none nearby", "ninguno cerca", "aucun à proximité"), ("Key Readings", "Lecturas clave", "Indicateurs clés"),
    ("RSI · 14 days", "RSI · 14 días", "RSI · 14 jours"), ("50-day average", "Media de 50 días", "Moyenne à 50 jours"),
    ("200-day average", "Media de 200 días", "Moyenne à 200 jours"), ("price above", "precio encima", "prix au-dessus"),
    ("price below", "precio debajo", "prix en dessous"), ("Average-cost line", "Línea de coste medio", "Ligne de coût moyen"),
    ("50-day vs 200-day", "50 días vs 200 días", "50 jours vs 200 jours"), ("above", "encima", "au-dessus"), ("below", "debajo", "en dessous"),
    ("Outlook", "Perspectiva", "Perspective"), ("Since", "Desde el", "Depuis le"),
    ("Positive sign", "Señal positiva", "Signal positif"), ("Negative sign", "Señal negativa", "Signal négatif"),
    ("a daily close above resistance R1 at", "un cierre diario por encima de la resistencia R1 en", "une clôture au-dessus de la résistance R1 à"),
    ("a daily close below support S1 at", "un cierre diario por debajo del soporte S1 en", "une clôture sous le support S1 à"),
    ("price is near recent highs; no resistance above", "el precio está cerca de máximos recientes; sin resistencia encima", "le prix est proche de ses récents sommets ; aucune résistance au-dessus"),
    ("no support below in the last six months", "sin soporte debajo en los últimos seis meses", "aucun support en dessous sur six mois"),
    ("Backtest", "Backtest", "Backtest"),
    ("after possible-bottom days, price was higher 90 days later {a}% of the time (all days {b}%).",
     "tras los días de posible suelo, el precio estaba más alto 90 días después el {a}% de las veces (todos los días {b}%).",
     "après les jours de creux possible, le prix était plus haut 90 jours plus tard {a} % du temps (tous les jours {b} %)."),
    ("Not rated: Solana swings too wildly for our light. In our 2021–2026 test, simply holding it beat the signals by far, so we show only its levels.",
     "Sin calificar: Solana se mueve demasiado para nuestra luz. En nuestra prueba 2021–2026, simplemente mantenerla superó con mucho a las señales, así que solo mostramos sus niveles.",
     "Non noté : Solana bouge trop pour notre feu. Dans notre test 2021–2026, la simple détention a largement battu les signaux, nous montrons donc seulement ses niveaux."),
    ("Not rated · levels only", "Sin calificar · solo niveles", "Non noté · niveaux seulement"),
    ("Price Chart", "Gráfico de precio", "Graphique du prix"), ("Daily", "Diario", "Quotidien"), ("Enlarge", "Ampliar", "Agrandir"),
    ("Price above 50-avg (uptrend)", "Precio sobre media 50 (alcista)", "Prix au-dessus de la moy. 50 (hausse)"),
    ("Price below 50-avg (downtrend)", "Precio bajo media 50 (bajista)", "Prix sous la moy. 50 (baisse)"),
    ("50 average", "Media 50", "Moyenne 50"), ("200 average", "Media 200", "Moyenne 200"),
    ("In Detail", "En detalle", "En détail"),
    ("LAST 120 DAYS · DAILY", "ÚLTIMOS 120 DÍAS · DIARIO", "120 DERNIERS JOURS · QUOTIDIEN"),
    ("LAST 2 YEARS · WEEKLY", "ÚLTIMOS 2 AÑOS · SEMANAL", "2 DERNIÈRES ANNÉES · HEBDO"),
    ("50-DAY AVG", "MEDIA 50 DÍAS", "MOY. 50 J"), ("200-DAY AVG", "MEDIA 200 DÍAS", "MOY. 200 J"),
    ("50-WEEK AVG", "MEDIA 50 SEM.", "MOY. 50 SEM."), ("200-WEEK AVG", "MEDIA 200 SEM.", "MOY. 200 SEM."),
    ("POINT OR TAP FOR VALUES", "SEÑALA O TOCA PARA VER VALORES", "POINTEZ OU TOUCHEZ POUR LES VALEURS"), ("PRICE", "PRECIO", "PRIX"),
    ("Strong", "Fuerte", "Fort"), ("Weak", "Débil", "Faible"),
    ("Above its 200-day average ({v}): a headwind for crypto and gold.", "Por encima de su media de 200 días ({v}): viento en contra para cripto y oro.", "Au-dessus de sa moyenne à 200 jours ({v}) : vent contraire pour la crypto et l'or."),
    ("Below its 200-day average ({v}): a tailwind for crypto and gold.", "Por debajo de su media de 200 días ({v}): viento a favor para cripto y oro.", "Sous sa moyenne à 200 jours ({v}) : vent porteur pour la crypto et l'or."),
    ("Yesterday's close", "Cierre de ayer", "Clôture d'hier"), ("Today's close", "Cierre de hoy", "Clôture du jour"), ("Daily close", "Cierre diario", "Clôture du jour"),
    ("Every day", "Cada día", "Chaque jour"), ("your time", "tu hora", "votre heure"), ("US dollar · no conversion", "Dólar · sin conversión", "Dollar · sans conversion"),
    ("(a week ago {v})", "(hace una semana {v})", "(il y a une semaine {v})"),
    ("US 10-Year Yield", "Bono de EE. UU. a 10 años", "Taux US à 10 ans"), ("US Central Bank Rate", "Tipo de la Reserva Federal", "Taux de la Réserve fédérale"),
    ("US Inflation", "Inflación de EE. UU.", "Inflation US"),
    ("{dir} from {v}% a year ago.", "{dir} desde {v}% hace un año.", "{dir} par rapport à {v} % il y a un an."), ("up", "sube", "en hausse"), ("down", "baja", "en baisse"),
    ("Above its 200-day average: borrowing is getting dearer.", "Por encima de su media de 200 días: pedir prestado se encarece.", "Au-dessus de sa moyenne à 200 jours : emprunter devient plus cher."),
    ("Below its 200-day average: borrowing is getting cheaper.", "Por debajo de su media de 200 días: pedir prestado se abarata.", "Sous sa moyenne à 200 jours : emprunter devient moins cher."),
    ("The Federal Reserve's overnight rate, the base price of money.", "El tipo a un día de la Reserva Federal, el precio base del dinero.", "Le taux au jour le jour de la Réserve fédérale, le prix de base de l'argent."),
    ("Prices in {m} vs a year earlier.", "Precios de {m} frente a un año antes.", "Prix de {m} par rapport à un an plus tôt."),
    ("With the bank rate {pos} inflation, money is", "Con el tipo {pos} de la inflación, el dinero está", "Avec le taux {pos} de l'inflation, l'argent est"),
    ("above", "encima", "au-dessus"),
    ("calm", "en calma", "calme"), ("VIX: last 5 days", "VIX: últimos 5 días", "VIX : 5 derniers jours"), ("52-week high", "Máximo 52 semanas", "Plus haut 52 sem."), ("52-week low", "Mínimo 52 semanas", "Plus bas 52 sem."), ("Previous close", "Cierre anterior", "Clôture précédente"), ("1 Month", "1 mes", "1 mois"), ("6 Months", "6 meses", "6 mois"), ("1 Year", "1 año", "1 an"), ("2 Years", "2 años", "2 ans"), ("Above 30 = fear · below 15 = calm", "Más de 30 = miedo · menos de 15 = calma", "Au-dessus de 30 = peur · sous 15 = calme"), ("normal", "normal", "normal"), ("nervous", "nerviosa", "nerveuse"), ("fearful", "con miedo", "craintive"),
    ("index points", "puntos de índice", "points d'indice"), ("per barrel", "por barril", "par baril"),
    ("per million BTU (Henry Hub)", "por millón de BTU (Henry Hub)", "par million de BTU (Henry Hub)"),
    ("Prices in {u}", "Precios en {u}", "Prix en {u}"),
    (" (not money: no currency conversion)", " (no es dinero: sin conversión de moneda)", " (pas de l'argent : aucune conversion)"),
    (". Daily closes from the Federal Reserve's FRED, usually one trading day behind; no live price.", ". Cierres diarios de FRED (Reserva Federal), normalmente con un día de retraso; sin precio en vivo.", ". Clôtures quotidiennes de FRED (Réserve fédérale), généralement avec un jour de retard ; pas de prix en direct."),
    ("Real gold, priced per troy ounce. The live price is the world spot price of gold. The daily light and history use <b>PAX Gold (PAXG)</b>, a token backed 1:1 by London gold, which can sit slightly below spot.",
     "Oro real, por onza troy. El precio en vivo es el precio spot mundial del oro. La luz diaria y el historial usan <b>PAX Gold (PAXG)</b>, un token respaldado 1:1 por oro de Londres, que puede quedar un poco por debajo del spot.",
     "Or réel, à l'once troy. Le prix en direct est le prix spot mondial de l'or. Le feu quotidien et l'historique utilisent <b>PAX Gold (PAXG)</b>, un jeton adossé 1:1 à l'or de Londres, qui peut être légèrement sous le spot."),
    ("Close ✕", "Cerrar ✕", "Fermer ✕"), ("✕ Close", "✕ Cerrar", "✕ Fermer"), ("What is this?", "¿Qué es esto?", "Qu'est-ce que c'est ?"),
    ("Gold", "Oro", "Or"), ("Silver", "Plata", "Argent"), ("Platinum", "Platino", "Platine"), ("Palladium", "Paladio", "Palladium"),
    ("Spot price per troy ounce. History: daily closes from Stooq; today's price from gold-api.com, refreshed every minute.",
     "Precio al contado por onza troy. Historial: cierres diarios de Stooq; precio de hoy de gold-api.com, actualizado cada minuto.",
     "Prix comptant par once troy. Historique : clôtures quotidiennes de Stooq ; prix du jour de gold-api.com, actualisé chaque minute."),
    ("Price", "Precio", "Prix"), ("from price", "desde el precio", "du prix"), ("US DOLLAR", "DÓLAR", "DOLLAR"), ("Index: Chart", "Índice: gráfico", "Indice : graphique"),
    ("6 Months", "6 meses", "6 mois"), ("1 Year", "1 año", "1 an"), ("2 Years", "2 años", "2 ans"),
    ("Above 200-day average (strong)", "Encima de la media de 200 días (fuerte)", "Au-dessus de la moyenne à 200 jours (fort)"),
    ("Below 200-day average (weak)", "Debajo de la media de 200 días (débil)", "Sous la moyenne à 200 jours (faible)"),
    ("dollar_note", "El índice amplio del dólar (Reserva Federal) mide el dólar frente a las monedas de los principales socios comerciales de EE. UU. Un <b style=\"color:var(--usd)\">dólar fuerte</b> (por encima de su media de 200 días) suele ser viento en contra para cripto y oro; un dólar débil, viento a favor. Se actualiza a diario, con un día de retraso.",
     "L'indice large du dollar (Réserve fédérale) mesure le dollar face aux devises des principaux partenaires commerciaux des États-Unis. Un <b style=\"color:var(--usd)\">dollar fort</b> (au-dessus de sa moyenne à 200 jours) a souvent été un vent contraire pour la crypto et l'or ; un dollar faible, un vent porteur. Mis à jour chaque jour, avec un jour de retard."),
    ("trend_expl", "Compara el precio de hoy con sus medias de 50 y 200 días. Por encima de ambas = tendencia alcista; por debajo de ambas = bajista. La de 200 días es la línea de largo plazo más vigilada.",
     "Compare le prix du jour à ses moyennes à 50 et 200 jours. Au-dessus des deux = tendance haussière ; en dessous des deux = baissière. La moyenne à 200 jours est la ligne de long terme la plus suivie."),
    ("rsi_expl", "El RSI mide lo rápido que se ha movido el precio en 14 días, de 0 a 100. Por debajo de 30 = sobrevendido (muy vendido, a menudo cerca de un rebote). Por encima de 70 = sobrecomprado (muy comprado, a menudo cerca de un retroceso).",
     "Le RSI mesure la vitesse du mouvement du prix sur 14 jours, de 0 à 100. Sous 30 = survendu (fortement vendu, souvent proche d'un rebond). Au-dessus de 70 = suracheté (fortement acheté, souvent proche d'un repli)."),
)

# ---------------------------------------------------------------- sentences built in build.py
NAMES = P(("Bitcoin", "Bitcoin", "Bitcoin"), ("Ethereum", "Ethereum", "Ethereum"), ("Solana", "Solana", "Solana"),
          ("S&P 500", "S&P 500", "S&P 500"), ("Nasdaq", "Nasdaq", "Nasdaq"), ("Dow Jones", "Dow Jones", "Dow Jones"),
          ("Gold", "Oro", "Or"), ("Brent Oil", "Petróleo Brent", "Pétrole Brent"), ("WTI Oil", "Petróleo WTI", "Pétrole WTI"),
          ("Natural Gas", "Gas natural", "Gaz naturel"), ("Silver", "Plata", "Argent"), ("Platinum", "Platino", "Platine"), ("Palladium", "Paladio", "Palladium"))
SENT = P(
    ("Downtrend with a strong US dollar behind it. Risk is high.", "Tendencia bajista con un dólar fuerte detrás. El riesgo es alto.", "Tendance baissière avec un dollar fort derrière. Le risque est élevé."),
    ("Still in a downtrend, but selling looks exhausted. A bottom may be forming; not confirmed yet.", "Sigue en tendencia bajista, pero la venta parece agotada. Puede estar formándose un suelo; aún sin confirmar.", "Toujours en tendance baissière, mais la vente semble épuisée. Un creux se forme peut-être ; pas encore confirmé."),
    ("Moving sideways. No clear direction for now.", "Movimiento lateral. Sin dirección clara por ahora.", "Mouvement latéral. Pas de direction claire pour l'instant."),
    ("Uptrend: price is above its key averages.", "Tendencia alcista: el precio está por encima de sus medias clave.", "Tendance haussière : le prix est au-dessus de ses moyennes clés."),
    ("Rising too fast. The risk of a pullback is high.", "Sube demasiado rápido. El riesgo de retroceso es alto.", "Hausse trop rapide. Le risque de repli est élevé."),
)
WORDS = P(("oversold", "sobrevendido", "survendu"), ("overbought", "sobrecomprado", "suracheté"), ("neutral", "neutral", "neutre"),
          ("Extreme fear", "Miedo extremo", "Peur extrême"), ("Fear", "Miedo", "Peur"), ("Neutral", "Neutral", "Neutre"),
          ("Greed", "Codicia", "Avidité"), ("Extreme greed", "Codicia extrema", "Avidité extrême"),
          ("Uptrend (above both averages)", "Alcista (encima de ambas medias)", "Haussière (au-dessus des deux moyennes)"),
          ("Downtrend (below both averages)", "Bajista (debajo de ambas medias)", "Baissière (sous les deux moyennes)"),
          ("Sideways (between averages)", "Lateral (entre las medias)", "Latérale (entre les moyennes)"),
          ("50-day above 200-day", "50 días encima de 200 días", "50 jours au-dessus de 200 jours"),
          ("50-day below 200-day", "50 días debajo de 200 días", "50 jours sous 200 jours"))
SECTION = {"en": {"crypto": "Crypto", "stocks": "Stocks", "metals": "Metals", "energy": "Energy"},
           "es": {"crypto": "Cripto", "stocks": "Bolsa", "metals": "Metales", "energy": "Energía"},
           "fr": {"crypto": "Crypto", "stocks": "Bourse", "metals": "Métaux", "energy": "Énergie"}}
COLOUR = {"en": {"green": "green", "amber": "amber", "red": "red", "mixed": "mixed"},
          "es": {"green": "verde", "amber": "ámbar", "red": "rojo", "mixed": "mixto"},
          "fr": {"green": "vert", "amber": "orange", "red": "rouge", "mixed": "mitigé"}}


def tr(table, text, lang):
    if lang == "en" or text not in table:
        return text
    return table[text][0 if lang == "es" else 1]


def lead(lang, parts):
    head = {"en": "Today: ", "es": "Hoy: ", "fr": "Aujourd'hui : "}[lang]
    return head + " · ".join(f"{SECTION[lang][k]} {COLOUR[lang][c]}" for k, c in parts) + "."


def pct(x):
    return f"{abs(x) * 100:.0f}"


def notes(lang, c):
    """c: numbers gathered in build.py. Returns {section: sentence} in the chosen language."""
    n = {}
    fw = tr(WORDS, c["fng_word"], lang); rw = tr(WORDS, c["btc_rsi_word"], lang)
    ds = c["dollar_strong"]
    if lang == "en":
        n["crypto"] = (f"Crypto mood is {fw.lower()} ({c['fng']}), Bitcoin's RSI is {c['btc_rsi']:.0f} ({rw}) and it trades {pct(c['btc_from_ath'])}% below its record. "
                       + ((f"It is still {c['btc_vs_rp']*100:.0f}% above its average-cost line of ${c['btc_rp']:,.0f}. " if c['btc_vs_rp'] >= 0 else f"It is {abs(c['btc_vs_rp'])*100:.0f}% below its average-cost line of ${c['btc_rp']:,.0f}. ") if c.get("btc_rp") else "")
                       + ("The US dollar is strong, a headwind for crypto and gold." if ds else "The US dollar is weak, a tailwind for crypto and gold."))
    elif lang == "es":
        n["crypto"] = (f"El ánimo cripto es de {fw.lower()} ({c['fng']}), el RSI de Bitcoin es {c['btc_rsi']:.0f} ({rw}) y cotiza un {pct(c['btc_from_ath'])}% por debajo de su récord. "
                       + ((f"Aún está un {c['btc_vs_rp']*100:.0f}% por encima de su línea de coste medio de ${c['btc_rp']:,.0f}. " if c['btc_vs_rp'] >= 0 else f"Está un {abs(c['btc_vs_rp'])*100:.0f}% por debajo de su línea de coste medio de ${c['btc_rp']:,.0f}. ") if c.get("btc_rp") else "")
                       + ("El dólar está fuerte, viento en contra para cripto y oro." if ds else "El dólar está débil, viento a favor para cripto y oro."))
    else:
        n["crypto"] = (f"L'humeur crypto est à la {fw.lower()} ({c['fng']}), le RSI du Bitcoin est à {c['btc_rsi']:.0f} ({rw}) et il cote {pct(c['btc_from_ath'])} % sous son record. "
                       + ((f"Il reste {c['btc_vs_rp']*100:.0f} % au-dessus de sa ligne de coût moyen de ${c['btc_rp']:,.0f}. " if c['btc_vs_rp'] >= 0 else f"Il est {abs(c['btc_vs_rp'])*100:.0f} % en dessous de sa ligne de coût moyen de ${c['btc_rp']:,.0f}. ") if c.get("btc_rp") else "")
                       + ("Le dollar est fort, un vent contraire pour la crypto et l'or." if ds else "Le dollar est faible, un vent porteur pour la crypto et l'or."))
    if c.get("sp_from_ath") is not None:
        vx = c.get("vix")
        if lang == "en":
            n["stocks"] = f"The S&P 500 is {pct(c['sp_from_ath'])}% below its record" + (f" and the stock-market fear gauge (VIX) is {vx:.0f}: {c['vix_word']}." if vx else ".")
        elif lang == "es":
            n["stocks"] = f"El S&P 500 está un {pct(c['sp_from_ath'])}% por debajo de su récord" + (f" y el medidor de miedo de la bolsa (VIX) marca {vx:.0f}: {tr(T, c['vix_word'], lang)}." if vx else ".")
        else:
            n["stocks"] = f"Le S&P 500 est {pct(c['sp_from_ath'])} % sous son record" + (f" et la jauge de peur de la bourse (VIX) est à {vx:.0f} : {tr(T, c['vix_word'], lang)}." if vx else ".")
    if c.get("gold_from_ath") is not None:
        r = c.get("gs_ratio")
        if lang == "en":
            n["metals"] = f"Gold is {pct(c['gold_from_ath'])}% below its record" + (f"; one ounce of gold buys {r:.0f} ounces of silver." if r else ".")
        elif lang == "es":
            n["metals"] = f"El oro está un {pct(c['gold_from_ath'])}% por debajo de su récord" + (f"; una onza de oro compra {r:.0f} onzas de plata." if r else ".")
        else:
            n["metals"] = f"L'or est {pct(c['gold_from_ath'])} % sous son record" + (f" ; une once d'or achète {r:.0f} onces d'argent." if r else ".")
    if c.get("brent") is not None:
        up = c["brent_chg30"] >= 0
        if lang == "en":
            n["energy"] = f"Brent oil is ${c['brent']:,.2f} a barrel, {'up' if up else 'down'} {pct(c['brent_chg30'])}% in 30 days."
        elif lang == "es":
            n["energy"] = f"El petróleo Brent está a ${c['brent']:,.2f} el barril, {'sube' if up else 'baja'} un {pct(c['brent_chg30'])}% en 30 días."
        else:
            n["energy"] = f"Le pétrole Brent est à ${c['brent']:,.2f} le baril, {'en hausse' if up else 'en baisse'} de {pct(c['brent_chg30'])} % sur 30 jours."
    if c.get("money"):
        mw = tr(T, c["money"], lang)
        if lang == "en":
            n["rates"] = f"Money is {mw}: the US central bank rate is {c['fed']:.2f}% and inflation is {c['cpi']*100:.1f}% a year. " + ("The US dollar is strong." if ds else "The US dollar is weak.")
        elif lang == "es":
            n["rates"] = f"El dinero está {mw}: el tipo de la Reserva Federal es {c['fed']:.2f}% y la inflación {c['cpi']*100:.1f}% anual. " + ("El dólar está fuerte." if ds else "El dólar está débil.")
        else:
            n["rates"] = f"L'argent est {mw} : le taux de la Réserve fédérale est de {c['fed']:.2f} % et l'inflation de {c['cpi']*100:.1f} % sur un an. " + ("Le dollar est fort." if ds else "Le dollar est faible.")
    return n


def localize(data, lang, parts, ctx):
    """A copy of the page data with every built sentence in `lang`, plus the script's dictionary."""
    d = copy.deepcopy(data)
    d["lang"] = lang; d["locale"] = LOCALE[lang]
    d["lead"] = lead(lang, parts)
    d["notes"] = notes(lang, ctx)
    d["colour_words"] = COLOUR[lang]
    d["T"] = {} if lang == "en" else {k: v[0 if lang == "es" else 1] for k, v in T.items()}
    if lang != "en":
        for a in d["assets"]:
            a["name"] = tr(NAMES, a["name"], lang)
            a["sentence"] = tr(SENT, a["sentence"], lang)
            for k in ("rsi_word", "trend", "cross"):
                a[k] = tr(WORDS, a[k], lang)
        for m in d.get("metals", []):
            m["name"] = tr(NAMES, m["name"], lang)
        d["fng_word"] = tr(WORDS, d["fng_word"], lang)
    return d


def static_html(html, lang):
    """Translate the fixed texts of a built page (text between tags only, never inside the script)."""
    if lang == "en":
        return html
    k = html.find('<script id="data"')
    head, tail = (html[:k], html[k:]) if k > 0 else (html, "")
    i = 0 if lang == "es" else 1
    for en in sorted(STATIC, key=len, reverse=True):
        head = head.replace(">" + en + "<", ">" + STATIC[en][i] + "<").replace("> " + en + "<", "> " + STATIC[en][i] + "<")  # also after an inline tag
    tail = tail.replace("</svg>Calculator</button>", "</svg>" + STATIC["Calculator"][i] + "</button>")  # the calculator sits after the data script
    for en in ("Calculator", "Tap any number on the page to bring it in. Keyboard works too: Enter = equals, Esc = clear."):
        tail = tail.replace(">" + en + "<", ">" + STATIC[en][i] + "<")
    for start, tt in LONG.items():
        a = head.find(start)
        if a > 0:
            b = head.find("</p>", a)
            head = head[:a] + tt[i] + head[b:]
    h = HEAD[lang]
    import re
    head = re.sub(r"<title>.*?</title>", "<title>" + h["title"].replace("&", "&amp;") + "</title>", head, 1, re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + h["desc"], head, 1)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + h["desc"], head, 1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + h["og"], head, 1)
    head = head.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    head = head.replace('<link rel="canonical" href="https://marketlights.net/">', f'<link rel="canonical" href="https://marketlights.net/{lang}/">', 1)
    head = head.replace('<meta property="og:url" content="https://marketlights.net/">', f'<meta property="og:url" content="https://marketlights.net/{lang}/">', 1)
    return head + tail


def hreflang():
    return ('<link rel="alternate" hreflang="en" href="https://marketlights.net/">'
            '<link rel="alternate" hreflang="es" href="https://marketlights.net/es/">'
            '<link rel="alternate" hreflang="fr" href="https://marketlights.net/fr/">'
            '<link rel="alternate" hreflang="x-default" href="https://marketlights.net/">')


def switcher(lang):
    url = {"en": "/", "es": "/es/", "fr": "/fr/"}
    return '<nav class="langs" aria-label="Language">' + "".join(
        f'<a href="{url[l]}" hreflang="{l}" lang="{l}"{" class=\"on\" aria-current=\"page\"" if l == lang else ""}><span aria-hidden="true">{FLAG[l]}</span>{LABEL[l]}</a>' for l in LANGS) + "</nav>"
