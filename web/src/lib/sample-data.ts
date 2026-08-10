import type { Locale } from './i18n/config'
import type { ProductWithTranslation } from '@/types/database'
import en from '@/locales/catalogue.en.json'
import pt from '@/locales/catalogue.pt.json'
import es from '@/locales/catalogue.es.json'

type CatalogueEntry = {
  title: string
  subtitle: string
  description: string
  whats_inside: string[]
}

const catalogues: Record<Locale, Record<string, CatalogueEntry>> = { en, pt, es }

/**
 * Mirrors supabase/seed.sql so the catalogue renders before a database exists.
 * Keep the two in step; the SQL file is the source of truth once linked.
 */
const shape = [
  { slug: 'mini-reading', price: 0, type: 'digital_report', category: 'astrology', free: true, order: 0 },
  { slug: 'natal-chart', price: 2900, type: 'digital_report', category: 'astrology', featured: true, pages: 28, order: 1 },
  { slug: 'eclipse-reading', price: 1200, type: 'digital_report', category: 'astrology', featured: true, pages: 10, order: 2 },
  { slug: 'solar-return', price: 2400, type: 'digital_report', category: 'astrology', pages: 18, order: 2 },
  { slug: 'synastry', price: 3400, type: 'digital_report', category: 'astrology', featured: true, pages: 24, second: true, order: 3 },
  { slug: 'transits-12-month', price: 3900, type: 'digital_report', category: 'astrology', pages: 32, order: 4 },
  { slug: 'baby-natal', price: 2900, type: 'digital_report', category: 'astrology', pages: 22, order: 5 },
  { slug: 'numerology', price: 1900, type: 'digital_report', category: 'numerology', pages: 16, order: 6 },
  { slug: 'natal-art-poster', price: 4900, type: 'physical', category: 'astrology', featured: true, order: 7 },
  { slug: 'the-whole-sky', price: 7900, type: 'digital_report', category: 'bundles', order: 8 },
] as const

export function sampleProducts(locale: Locale): ProductWithTranslation[] {
  const catalogue = catalogues[locale] ?? catalogues.en

  return shape.map((entry) => {
    const copy = catalogue[entry.slug] ?? catalogues.en[entry.slug]
    return {
      id: entry.slug,
      vendor_id: 'soul-orbits-studio',
      type: entry.type,
      slug: entry.slug,
      status: 'active',
      base_price_cents: entry.price,
      currency: 'eur',
      billing_interval: null,
      requires_birth_data: true,
      requires_second_person: 'second' in entry ? Boolean(entry.second) : false,
      metadata: {
        category: entry.category,
        free: 'free' in entry ? entry.free : undefined,
        featured: 'featured' in entry ? entry.featured : undefined,
        pages: 'pages' in entry ? entry.pages : undefined,
        order: entry.order,
      },
      created_at: new Date(0).toISOString(),
      translation: {
        id: `${entry.slug}-${locale}`,
        product_id: entry.slug,
        locale,
        title: copy.title,
        subtitle: copy.subtitle,
        description: copy.description,
        whats_inside: copy.whats_inside,
      },
    } as ProductWithTranslation
  })
}
