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
  ('eclipse-reading','pt',
   'Os teus eclipses de agosto',
   'Onde os dois eclipses te tocam',
   'Dois eclipses num mês — o solar total de dia 12 e o lunar de dia 28 — lidos contra o teu mapa natal, não contra o teu signo. Calculamos o momento exacto de cada eclipse, a casa do teu mapa onde cai, e os contactos que faz com os teus planetas. Escrito em prosa honesta: um eclipse não prevê nada; mostra-te onde olhar.',
   '["A casa exacta do teu mapa onde cai cada eclipse","Os contactos aos teus planetas, com orbes reais","O arco entre os dois eclipses — o que abre e o que fecha","Três perguntas para o teu diário","Método à vista: horários exactos, Swiss Ephemeris, Placidus"]'),
  ('eclipse-reading','en',
   'Your August eclipses',
   'Where the two eclipses touch you',
   'Two eclipses in one month — the total solar on the 12th and the lunar on the 28th — read against your natal chart, not your Sun sign. We compute the exact moment of each eclipse, the house of your chart it lands in, and the contacts it makes with your planets. Written in honest prose: an eclipse predicts nothing; it shows you where to look.',
   '["The exact house of your chart each eclipse lands in","Contacts to your planets, with real orbs","The arc between the two — what opens and what closes","Three questions for your journal","Method in the open: exact timings, Swiss Ephemeris, Placidus"]'),
  ('eclipse-reading','es',
   'Tus eclipses de agosto',
   'Dónde te tocan los dos eclipses',
   'Dos eclipses en un mes — el solar total del día 12 y el lunar del 28 — leídos contra tu carta natal, no contra tu signo. Calculamos el momento exacto de cada eclipse, la casa de tu carta donde cae, y los contactos que hace con tus planetas. Escrito en prosa honesta: un eclipse no predice nada; te muestra dónde mirar.',
   '["La casa exacta de tu carta donde cae cada eclipse","Los contactos a tus planetas, con orbes reales","El arco entre los dos — lo que abre y lo que cierra","Tres preguntas para tu diario","Método a la vista: horarios exactos, Swiss Ephemeris, Placidus"]')
) as t(slug, locale, title, subtitle, description, whats_inside)
join products p on p.slug = t.slug
on conflict (product_id, locale) do nothing;
