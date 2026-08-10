-- soul.orbits — seed data
-- Idempotent: safe to re-run. Prices are VAT-inclusive EUR, in cents.

insert into vendors (name, slug, bio, status, commission_pct)
values (
  'Soul Orbits Studio',
  'soul-orbits-studio',
  'The house studio. Every reading here is calculated from real ephemeris data and written in plain language.',
  'house',
  0
)
on conflict (slug) do nothing;

with v as (select id from vendors where slug = 'soul-orbits-studio')
insert into products (vendor_id, type, slug, status, base_price_cents, requires_birth_data, requires_second_person, metadata)
select v.id, x.type, x.slug, 'active', x.price, x.birth, x.second, x.meta
from v, (values
  ('digital_report', 'mini-reading',      0::int,    true,  false, '{"category":"astrology","free":true,"pages":1,"order":0}'::jsonb),
  ('digital_report', 'natal-chart',       2900,      true,  false, '{"category":"astrology","pages":28,"order":1,"featured":true}'::jsonb),
  ('digital_report', 'solar-return',      2400,      true,  false, '{"category":"astrology","pages":18,"order":2}'::jsonb),
  ('digital_report', 'synastry',          3400,      true,  true,  '{"category":"astrology","pages":24,"order":3,"featured":true}'::jsonb),
  ('digital_report', 'transits-12-month', 3900,      true,  false, '{"category":"astrology","pages":32,"order":4}'::jsonb),
  ('digital_report', 'baby-natal',        2900,      true,  false, '{"category":"astrology","pages":22,"order":5}'::jsonb),
  ('digital_report', 'numerology',        1900,      true,  false, '{"category":"numerology","pages":16,"order":6}'::jsonb),
  ('physical',       'natal-art-poster',  4900,      true,  false, '{"category":"astrology","order":7,"featured":true,"print":"giclee 300gsm, 50x70cm"}'::jsonb),
  ('digital_report', 'the-whole-sky',     7900,      true,  false, '{"category":"bundles","order":8,"includes":["natal-chart","transits-12-month","numerology"]}'::jsonb)
) as x(type, slug, price, birth, second, meta)
on conflict (slug) do nothing;

-- ---------------------------------------------------------------------------
-- Translations
-- ---------------------------------------------------------------------------

insert into product_translations (product_id, locale, title, subtitle, description, whats_inside)
select p.id, t.locale, t.title, t.subtitle, t.description, t.whats_inside
from (values
  -- mini reading (free)
  ('mini-reading','en','Mini reading','Sun, Moon, Rising','Three placements and one thing worth sitting with. Free, and it arrives by email.','["Your Sun sign, and what it actually governs","Your Moon sign, and what it needs","Your Rising sign, when the birth time is known","One reflection drawn from the chart"]'),
  ('mini-reading','pt','Leitura mini','Sol, Lua, Ascendente','Três posições e uma coisa que vale a pena pensar. Gratuita, e chega por email.','["O teu signo solar, e o que governa de facto","O teu signo lunar, e do que precisa","O teu Ascendente, quando a hora é conhecida","Uma reflexão tirada do mapa"]'),
  ('mini-reading','es','Lectura mini','Sol, Luna, Ascendente','Tres posiciones y una cosa en la que vale la pena detenerse. Gratis, y llega por email.','["Tu signo solar, y lo que gobierna de verdad","Tu signo lunar, y lo que necesita","Tu Ascendente, cuando se conoce la hora","Una reflexión sacada de la carta"]'),

  -- natal chart
  ('natal-chart','en','The natal chart','The sky the moment you arrived','A full reading of your birth chart: every planet, the houses it falls in, and the aspects between them. Written as prose, not a table of keywords.','["All ten planets by sign and house","The angles: Ascendant, Midheaven, and what they set up","Major aspects, and the tension each one describes","Your North Node — the direction, not the destination","Chart wheel rendered for print"]'),
  ('natal-chart','pt','O mapa natal','O céu no momento em que chegaste','Uma leitura completa do teu mapa de nascimento: cada planeta, a casa em que cai, e os aspectos entre eles. Escrito em prosa, não numa tabela de palavras-chave.','["Os dez planetas por signo e casa","Os ângulos: Ascendente, Meio-do-Céu, e o que estabelecem","Aspectos maiores, e a tensão que cada um descreve","O teu Nodo Norte — a direcção, não o destino","Roda do mapa preparada para impressão"]'),
  ('natal-chart','es','La carta natal','El cielo del momento en que llegaste','Una lectura completa de tu carta de nacimiento: cada planeta, la casa en la que cae, y los aspectos entre ellos. Escrito en prosa, no en una tabla de palabras clave.','["Los diez planetas por signo y casa","Los ángulos: Ascendente, Medio Cielo, y lo que establecen","Aspectos mayores, y la tensión que describe cada uno","Tu Nodo Norte — la dirección, no el destino","Rueda de la carta preparada para imprimir"]'),

  -- solar return
  ('solar-return','en','Solar return','The year that starts on your birthday','A chart cast for the exact moment the Sun returns to where it was when you were born. It describes the twelve months that follow.','["The solar return chart, cast for your location","The house the year emphasises","Planets that dominate the next twelve months","Where this year differs from the last"]'),
  ('solar-return','pt','Revolução solar','O ano que começa no teu aniversário','Um mapa levantado para o momento exacto em que o Sol regressa à posição que tinha quando nasceste. Descreve os doze meses seguintes.','["O mapa de revolução solar, para a tua localização","A casa que o ano enfatiza","Planetas que dominam os próximos doze meses","Onde este ano difere do anterior"]'),
  ('solar-return','es','Revolución solar','El año que empieza en tu cumpleaños','Una carta levantada para el momento exacto en que el Sol vuelve a donde estaba cuando naciste. Describe los doce meses siguientes.','["La carta de revolución solar, para tu ubicación","La casa que el año enfatiza","Planetas que dominan los próximos doce meses","En qué se diferencia este año del anterior"]'),

  -- synastry
  ('synastry','en','Two charts','Synastry, without the verdict','What happens when two charts are laid over each other. We describe the dynamic — the ease and the friction — and stop short of telling you what to do about it.','["Both charts, read on their own first","Cross-aspects between the two","Where the ease is, and where it costs something","The composite midpoint chart","Written for any pairing, not only romantic ones"]'),
  ('synastry','pt','Dois mapas','Sinastria, sem veredicto','O que acontece quando dois mapas são sobrepostos. Descrevemos a dinâmica — a facilidade e o atrito — e paramos antes de te dizer o que fazer com isso.','["Ambos os mapas, lidos primeiro isoladamente","Aspectos cruzados entre os dois","Onde está a facilidade, e onde custa algo","O mapa composto de pontos médios","Escrito para qualquer par, não só românticos"]'),
  ('synastry','es','Dos cartas','Sinastría, sin veredicto','Lo que pasa cuando dos cartas se superponen. Describimos la dinámica — la facilidad y la fricción — y paramos antes de decirte qué hacer con ello.','["Ambas cartas, leídas primero por separado","Aspectos cruzados entre las dos","Dónde está la facilidad, y dónde cuesta algo","La carta compuesta de puntos medios","Escrito para cualquier pareja, no solo románticas"]'),

  -- transits
  ('transits-12-month','en','Twelve months of sky','Transits, month by month','Where the slow planets will touch your chart over the next year, and what each contact tends to ask of a person. Dated, so you can come back to it.','["Month-by-month outer planet transits","Saturn and Jupiter contacts, dated","Eclipses that fall on your angles","Retrograde windows that matter for your chart","What each transit tends to ask, not predict"]'),
  ('transits-12-month','pt','Doze meses de céu','Trânsitos, mês a mês','Onde os planetas lentos vão tocar o teu mapa no próximo ano, e o que cada contacto costuma pedir a uma pessoa. Com datas, para poderes voltar.','["Trânsitos dos planetas exteriores, mês a mês","Contactos de Saturno e Júpiter, datados","Eclipses que caem nos teus ângulos","Janelas de retrogradação que importam ao teu mapa","O que cada trânsito costuma pedir, não prever"]'),
  ('transits-12-month','es','Doce meses de cielo','Tránsitos, mes a mes','Dónde tocarán los planetas lentos tu carta durante el próximo año, y qué suele pedir cada contacto. Con fechas, para que puedas volver.','["Tránsitos de planetas exteriores, mes a mes","Contactos de Saturno y Júpiter, fechados","Eclipses que caen sobre tus ángulos","Ventanas de retrogradación que importan a tu carta","Lo que cada tránsito suele pedir, no predecir"]'),

  -- baby natal
  ('baby-natal','en','A chart for a new arrival','Written to be read years later','The same rigour as the natal report, written for a child — and for the adult who will hand it over one day. No predictions about who they will become.','["The full birth chart, calculated precisely","Temperament as the chart describes it","What tends to come easily, and what needs patience","Written to be given, with a page left blank for you","Chart wheel rendered for print"]'),
  ('baby-natal','pt','Um mapa para quem acaba de chegar','Escrito para ser lido anos depois','O mesmo rigor do relatório natal, escrito para uma criança — e para o adulto que um dia o vai entregar. Sem previsões sobre quem se vai tornar.','["O mapa de nascimento completo, calculado com precisão","O temperamento tal como o mapa o descreve","O que tende a vir com facilidade, e o que exige paciência","Escrito para ser oferecido, com uma página deixada em branco para ti","Roda do mapa preparada para impressão"]'),
  ('baby-natal','es','Una carta para quien acaba de llegar','Escrito para leerse años después','El mismo rigor que el informe natal, escrito para un niño — y para el adulto que algún día lo entregará. Sin predicciones sobre en quién se convertirá.','["La carta de nacimiento completa, calculada con precisión","El temperamento tal como lo describe la carta","Lo que suele venir con facilidad, y lo que exige paciencia","Escrito para regalarse, con una página en blanco para ti","Rueda de la carta preparada para imprimir"]'),

  -- numerology
  ('numerology','en','Life path','Numerology, kept honest','Your life path, expression and soul urge numbers, derived from your name and date of birth. We explain the arithmetic rather than hiding it.','["Life path number, and how it is calculated","Expression and soul urge numbers","Your personal year, and where it sits in the nine-year cycle","Master numbers, if your chart carries any","The arithmetic shown, so you can check it"]'),
  ('numerology','pt','Caminho de vida','Numerologia, mantida honesta','Os teus números de caminho de vida, expressão e impulso da alma, derivados do nome e da data de nascimento. Explicamos a aritmética em vez de a esconder.','["Número do caminho de vida, e como é calculado","Números de expressão e impulso da alma","O teu ano pessoal, e onde se situa no ciclo de nove anos","Números mestres, se o teu mapa tiver algum","A aritmética mostrada, para poderes conferir"]'),
  ('numerology','es','Camino de vida','Numerología, mantenida honesta','Tus números de camino de vida, expresión e impulso del alma, derivados de tu nombre y fecha de nacimiento. Explicamos la aritmética en vez de esconderla.','["Número del camino de vida, y cómo se calcula","Números de expresión e impulso del alma","Tu año personal, y dónde cae en el ciclo de nueve años","Números maestros, si tu carta lleva alguno","La aritmética a la vista, para que puedas comprobarla"]'),

  -- poster
  ('natal-art-poster','en','Natal chart, printed','Giclée, 50x70cm','Your chart drawn as fine hairline geometry and printed on 300gsm cotton stock. The same wheel an astrologer reads, made to hang on a wall.','["Your exact chart, not a decorative approximation","Giclée print, 300gsm cotton rag, 50x70cm","Champagne line on deep indigo, matched to the house palette","Ships rolled in a rigid tube, unframed","Made to order — allow a week"]'),
  ('natal-art-poster','pt','Mapa natal, impresso','Giclée, 50x70cm','O teu mapa desenhado em geometria de linha fina e impresso em papel de algodão de 300g. A mesma roda que um astrólogo lê, feita para ficar numa parede.','["O teu mapa exacto, não uma aproximação decorativa","Impressão giclée, algodão 300g, 50x70cm","Linha champanhe sobre índigo profundo, na paleta da casa","Enviado enrolado em tubo rígido, sem moldura","Feito por encomenda — conta uma semana"]'),
  ('natal-art-poster','es','Carta natal, impresa','Giclée, 50x70cm','Tu carta dibujada en geometría de línea fina e impresa en papel de algodón de 300g. La misma rueda que lee un astrólogo, hecha para colgar en una pared.','["Tu carta exacta, no una aproximación decorativa","Impresión giclée, algodón 300g, 50x70cm","Línea champán sobre índigo profundo, en la paleta de la casa","Se envía enrollada en tubo rígido, sin marco","Hecho por encargo — cuenta una semana"]'),

  -- bundle
  ('the-whole-sky','en','The whole sky','Natal, transits and numbers','The three long readings together, at less than the sum of them. Start with the chart, then the year ahead, then the numbers underneath.','["The natal chart, in full","Twelve months of transits, dated","The numerology life path reading","Delivered as one bound PDF","Saves EUR 8 against buying separately"]'),
  ('the-whole-sky','pt','O céu inteiro','Natal, trânsitos e números','As três leituras longas juntas, por menos do que a soma delas. Começa pelo mapa, depois o ano que vem, depois os números por baixo.','["O mapa natal, completo","Doze meses de trânsitos, com datas","A leitura numerológica do caminho de vida","Entregue num único PDF encadernado","Poupa 8 EUR face à compra em separado"]'),
  ('the-whole-sky','es','El cielo entero','Natal, tránsitos y números','Las tres lecturas largas juntas, por menos que su suma. Empieza por la carta, después el año que viene, después los números de debajo.','["La carta natal, completa","Doce meses de tránsitos, con fechas","La lectura numerológica del camino de vida","Se entrega en un único PDF encuadernado","Ahorra 8 EUR frente a comprarlas por separado"]')
) as t(slug, locale, title, subtitle, description, whats_inside)
join products p on p.slug = t.slug
on conflict (product_id, locale) do nothing;

-- ------------------------------------------------------------------
-- eclipse-reading (sazonal 2026-08) — bloco copiado de
-- products/eclipse-reading/seed-eclipse-reading.sql para manter o seed
-- como fonte única reaplicável.
-- ------------------------------------------------------------------

-- BirthHour — SKU: eclipse-reading (Leitura Pessoal dos Eclipses de Agosto 2026)
-- Colar no SQL editor do Supabase (mesmo padrão do seed.sql). Idempotente.
-- Preço: 12,00 EUR c/ IVA. Produto sazonal: desactivar depois de Setembro 2026
-- (update products set status='archived' where slug='eclipse-reading';)

with v as (select id from vendors where slug = 'soul-orbits-studio')
insert into products (vendor_id, type, slug, status, base_price_cents, requires_birth_data, requires_second_person, metadata)
select v.id, x.type, x.slug, 'active', x.price, x.birth, x.second, x.meta
from v, (values
  ('digital_report', 'eclipse-reading', 1200, true, false,
   '{"category":"astrology","pages":10,"order":2,"featured":true,"seasonal":"2026-08","delivery_hours":24}'::jsonb)
) as x(type, slug, price, birth, second, meta)
on conflict (slug) do nothing;

-- NOTA: aplicado ao projecto coboxlkegychnyigjaze em 2026-08-10 (via Claude/Cowork).
-- whats_inside é jsonb — o cast ::jsonb é necessário.
insert into product_translations (product_id, locale, title, subtitle, description, whats_inside)
select p.id, t.locale, t.title, t.subtitle, t.description, t.whats_inside::jsonb
from (values
  ('eclipse-reading','pt','Os teus eclipses de agosto','Onde os dois eclipses te tocam','Dois eclipses num mês — o solar total de dia 12 e o lunar de dia 28 — lidos contra o teu mapa natal, não contra o teu signo. Calculamos o momento exacto de cada eclipse, a casa do teu mapa onde cai, e os contactos que faz com os teus planetas. Escrito em prosa honesta: um eclipse não prevê nada; mostra-te onde olhar.','["A casa exacta do teu mapa onde cai cada eclipse","Os contactos aos teus planetas, com orbes reais","O arco entre os dois eclipses — o que abre e o que fecha","Três perguntas para o teu diário","Método à vista: horários exactos, Swiss Ephemeris, Placidus"]'),
  ('eclipse-reading','en','Your August eclipses','Where the two eclipses touch you','Two eclipses in one month — the total solar on the 12th and the lunar on the 28th — read against your natal chart, not your Sun sign. We compute the exact moment of each eclipse, the house of your chart it lands in, and the contacts it makes with your planets. Written in honest prose: an eclipse predicts nothing; it shows you where to look.','["The exact house of your chart each eclipse lands in","Contacts to your planets, with real orbs","The arc between the two — what opens and what closes","Three questions for your journal","Method in the open: exact timings, Swiss Ephemeris, Placidus"]'),
  ('eclipse-reading','es','Tus eclipses de agosto','Dónde te tocan los dos eclipses','Dos eclipses en un mes — el solar total del día 12 y el lunar del 28 — leídos contra tu carta natal, no contra tu signo. Calculamos el momento exacto de cada eclipse, la casa de tu carta donde cae, y los contactos que hace con tus planetas. Escrito en prosa honesta: un eclipse no predice nada; te muestra dónde mirar.','["La casa exacta de tu carta donde cae cada eclipse","Los contactos a tus planetas, con orbes reales","El arco entre los dos — lo que abre y lo que cierra","Tres preguntas para tu diario","Método a la vista: horarios exactos, Swiss Ephemeris, Placidus"]')
) as t(slug, locale, title, subtitle, description, whats_inside)
join products p on p.slug = t.slug
on conflict (product_id, locale) do nothing;
