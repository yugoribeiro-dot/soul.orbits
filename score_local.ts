/** Scores the article files with the exact rubric that runs in production. */
import { readdirSync, readFileSync } from "node:fs";
import { scoreArticle, fixList } from "./web/supabase/functions/_shared/article-quality.ts";

const SEG: Record<string, any> = {
  pt: { home: "/pt", shop: "/pt/loja", calc: "/pt/mapa-astral", num: "/pt/numerologia", blog: "/pt/blog", reports: "/pt/relatorios" },
  en: { home: "", shop: "/shop", calc: "/birth-chart", num: "/numerology", blog: "/blog", reports: "/reports" },
  es: { home: "/es", shop: "/es/tienda", calc: "/es/carta-astral", num: "/es/numerologia", blog: "/es/blog", reports: "/es/informes" },
  br: { home: "/br", shop: "/br/loja", calc: "/br/mapa-astral", num: "/br/numerologia", blog: "/br/blog", reports: "/br/relatorios" },
};
const SLUGS = ["natal-chart","solar-return","synastry","transits-12-month","baby-natal","numerology","numerology-full","personal-year","natal-art-poster","the-whole-sky","birthday-ritual","natal-sky-wallpaper","monthly-sky","your-year","saturn-return","your-cities","founder-report"];
const POSTS: Record<string,string[]> = {
  pt: ["numerologia-nome-de-empresa","eclipses-agosto-2026","mapa-astral-guia-completo","numerologia-guia-completo","astrocartografia-o-que-e","melhor-data-para-casar-astrologia","mercurio-retrogrado-2026-datas","mercury-retrograde-without-panic","what-a-natal-chart-can-tell-you","why-birth-time-matters","melhores-calculadoras-mapa-astral-gratis","como-se-calcula-o-ascendente","numerologia-do-nome-como-se-calcula","ano-pessoal-numerologia-como-calcular","alternativas-astro-seek-astro-com","sinastria-o-que-e-compatibilidade","tabela-de-ascendentes-quanto-cada-signo-demora","casas-astrologicas-o-que-sao","presente-para-quem-gosta-de-astrologia","aspectos-astrologicos-o-que-sao","signo-solar-vs-ascendente-diferenca","revolucao-solar-o-que-e","calendario-lunar-2026","signo-lunar-como-saber","qual-o-ascendente-de-cada-signo","numero-do-destino-como-calcular","melhor-data-para-casar-2027"],
  en: ["mercury-retrograde-without-panic","what-a-natal-chart-can-and-cannot-tell-you","why-the-exact-birth-time-matters","the-pattern-alternative","astrocartography-lines"],
  br: ["mercurio-retrogrado-2026-datas","melhor-data-para-casar-astrologia","numerologia-guia-completo","astrocartografia-o-que-e","numerologia-nome-de-empresa","melhor-app-de-astrologia","eclipses-agosto-2026","mapa-astral-guia-completo","alternativas-astro-seek-astro-com","co-star-em-portugues-alternativa","personare-ou-astrolink-qual-escolher","numerologia-do-nome-como-calcular","ano-pessoal-numerologia-como-calcular","sinastria-o-que-e-compatibilidade","tabela-de-ascendentes-quanto-cada-signo-demora","casas-astrologicas-o-que-sao","presente-para-quem-gosta-de-astrologia","revolucao-solar-o-que-e","calendario-lunar-2026","mapa-astral-sem-hora-de-nascimento","signo-lunar-como-saber","qual-o-ascendente-de-cada-signo","numero-do-destino-como-calcular","melhor-data-para-casar-2027","transito-de-saturno-pelas-casas"],
  es: ["mercurio-retrogrado-2026-datas","eclipses-agosto-2026","mercury-retrograde-without-panic","what-a-natal-chart-can-tell-you","why-birth-time-matters","numerologia-del-nombre-como-se-calcula","alternativas-astro-seek-astro-com","sinastria-que-es-compatibilidad","tabla-de-ascendentes-cuanto-tarda-cada-signo","casas-astrologicas-que-son","regalo-para-quien-le-gusta-la-astrologia","carta-astral-guia-completa","numerologia-guia-completa","astrocartografia-que-es","mejor-fecha-para-casarse-astrologia","revolucion-solar-que-es","calendario-lunar-2026","carta-astral-sin-hora-de-nacimiento"],
};
// The newer free tools, per locale (added 2026-08: sky, electional, rectify,
// brand numerology, astrocartography).
const TOOLS: Record<string, string[]> = {
  pt: ["/pt/ceu-de-hoje", "/pt/melhores-datas", "/pt/descobrir-hora-de-nascimento", "/pt/numerologia-da-marca", "/pt/astrocartografia"],
  br: ["/br/ceu-de-hoje", "/br/melhores-datas", "/br/descobrir-hora-de-nascimento", "/br/numerologia-da-marca", "/br/astrocartografia"],
  es: ["/es/cielo-de-hoy", "/es/mejores-fechas", "/es/descubrir-hora-de-nacimiento", "/es/numerologia-de-marca", "/es/astrocartografia"],
  en: ["/sky-today", "/best-dates", "/birth-time-finder", "/brand-numerology", "/astrocartography"],
};
const paths = (l: string) => {
  const s = SEG[l];
  return [s.home || "/", s.shop, s.calc, s.num, s.blog, `${s.home}/legal`,
    ...(TOOLS[l] ?? []),
    ...SLUGS.map((x) => `${s.reports}/${x}`), ...(POSTS[l] ?? []).map((x) => `${s.blog}/${x}`)];
};

for (const file of readdirSync("articles").filter((f) => f.endsWith(".md"))) {
  const raw = readFileSync(`articles/${file}`, "utf8");
  const split = raw.indexOf("\n---\n");
  const meta = JSON.parse(raw.slice(0, split));
  const body = raw.slice(split + 5).trim();
  const card = scoreArticle({
    title: meta.title, slug: meta.slug, seoTitle: meta.seo_title,
    seoDescription: meta.seo_description, bodyMd: body,
    targetQuery: meta.targetQuery, validPaths: paths(meta.locale),
  });
  console.log(`\n=== ${file} — ${card.total}/100  (SEO ${card.groups.seo}/25 AEO ${card.groups.aeo}/30 GEO ${card.groups.geo}/25 VOZ ${card.groups.voice}/20)`);
  console.log(`    ${card.stats.words} palavras · ${card.stats.questionH2} perguntas · ${card.stats.internalLinks} links · ${card.stats.faqItems} FAQ`);
  const f = fixList(card);
  if (f) console.log(f); else console.log("    tudo passa.");
}
