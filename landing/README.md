# soul.orbits — Soul Map Snapshot landing

Static landing page for the free Soul Map Snapshot lead magnet.

## Files

- `index.html` — main page with hero + form
- `thanks.html` — post-submit confirmation
- `styles.css` — shared styles (brand-aligned)

## Deploy — Cloudflare Pages (free)

1. [dash.cloudflare.com](https://dash.cloudflare.com) → Workers & Pages → Create → Pages → **Connect to Git**
2. Authorize GitHub, pick repo `yugoribeiro-dot/soul.orbits`
3. Project name: `soul-orbits-snapshot`
4. Build settings:
   - **Framework preset:** None
   - **Build command:** (leave empty)
   - **Build output directory:** `landing`
   - **Root directory:** (leave empty)
5. Deploy
6. Custom domain (optional): connect `snapshot.soul.orbits` or use `*.pages.dev` for v1

## Form backend — Formspree

The form posts to a Formspree endpoint. To wire up:

1. [formspree.io](https://formspree.io) → new account (free tier: 50 submissions/month)
2. New form → name "soul-map-snapshot" → copy form ID
3. Replace `REPLACE_WITH_FORMSPREE_ID` in `index.html` with the real ID
4. Formspree sends each submission to your email; you generate the PDF manually (for now) and reply

When volume justifies (>30/week), wire up Cloudflare Worker that:
1. Receives form POST
2. Triggers `astro-transitos-pessoais` skill scripts to generate the Snapshot PDF
3. Sends PDF via Resend/Mailgun

## Customization

- Brand colors / typography: edit `styles.css` `:root` block
- Copy: edit `index.html` directly
- Trust signals: `.trust-row` section in `index.html`
