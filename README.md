# Mireya Sanya — Shopify theme (demo v0.1)

A custom Online Store 2.0 Shopify theme for Mireya Sanya, a Mumbai couture and occasion-wear label. Dark editorial look, built from the approved mockup. All photos and many details are placeholders until the brand sends real content.

- **Ready-to-wear** pieces show a price, a size picker (XS–XXL) and a **Custom measurements** option that adds a note to the order.
- **Couture / bridal** pieces (tag `price-on-request`) show "Price on request" and send people to the appointment page or WhatsApp instead of the cart.
- **Bespoke page** has a booking form that emails the store owner (Shopify's built-in contact form).
- Every section is editable in the Shopify theme editor (text, images, links, order).

`preview/` holds a static copy of the four main pages for showing the design before a store exists. It is not uploaded to Shopify.

## Layout

```
layout/      theme.liquid, password.liquid
sections/    header, footer, hero, intro, tiles, featured collection, image-with-text,
             call to action, steps, booking form, and the main-* page sections
snippets/    product-card, media-slot (image or labelled placeholder), icon, whatsapp-link, meta-tags
templates/   JSON templates (index, collection, product, page, page.bespoke, cart, search …)
assets/      theme.css, theme.js
config/      settings_schema.json (brand colour, WhatsApp number, Instagram)
setup/       products.csv — 8 sample products to import
preview/     static HTML demo (not part of the theme)
```

## Getting it onto a Shopify store

Shopify has no permanent free plan. Two ways to get a store without paying yet:

1. **Free development store (recommended for the demo).** Sign up for a free Shopify Partner account at <https://www.shopify.com/partners>, then in the Partner Dashboard choose **Stores → Add store → Create development store** ("to test and build"). It is free with no time limit and is password protected, so you share the password with the owner. It can't take real orders; when the brand is ready, transfer it to them and they pick a paid plan.
2. **Shopify free trial.** Start a trial at <https://www.shopify.com/in>. After the trial a paid plan is needed (check <https://www.shopify.com/in/pricing> for current Indian prices and intro offers). Best if the brand owner opens it in their own name so billing is theirs.

### Upload the theme

Option A — **GitHub integration** (no command line): Shopify admin → **Online Store → Themes → Add theme → Connect from GitHub**, pick `nili09/mireyawebsite` and the `main` branch. Changes pushed to GitHub then show up in Shopify automatically.

Option B — **Shopify CLI**:

```bash
npm install -g @shopify/cli
shopify theme push --store your-store.myshopify.com --unpublished   # opens a browser to log in
shopify theme dev  --store your-store.myshopify.com                 # live local preview
```

### Set up the store content (about 15 minutes)

1. **Products:** Admin → Products → Import → upload `setup/products.csv`. The two couture pieces have price 0 and the tag `price-on-request`, so the theme hides the price and cart button.
2. **Collections:** Admin → Products → Collections → Create three *automated* collections:
   - "New in" (handle `new-in`): product tag is equal to `new-in`
   - "Ready to wear" (handle `ready-to-wear`): product tag is equal to `ready-to-wear`
   - "Couture" (handle `couture`): product tag is equal to `couture`
3. **Bespoke page:** Admin → Online Store → Pages → Add page, title "Bespoke", and set **Theme template** to `bespoke`. Its URL must be `/pages/bespoke`.
4. **Menus:** Online Store → Navigation.
   - Main menu: New in → `/collections/new-in`, Ready to wear → `/collections/ready-to-wear`, Couture → `/collections/couture`, Bridal → `/pages/bespoke`, Bespoke → `/pages/bespoke`.
   - Footer menu: Shipping, Returns and exchanges, Size guide, Contact us (link to policy pages or simple pages).
5. **Theme settings** (Customize → Theme settings): add the WhatsApp number (with +91) and Instagram link.
6. **Publish** the theme, and keep the store password on while it's a demo.

## Content we need from the brand

Logo (SVG or PNG), campaign photo or film for the hero, 3–4 photos per product (front, back, detail, in motion), collection photos, bridal portrait, embroidery close-up, the real product list with prices and sizes, fabric / care / fit notes, lead time, shipping and returns policy, showroom address and hours, WhatsApp number, Instagram link.

## Domain and Cloudflare

Not needed. Shopify hosts the site, its CDN and SSL. If the brand's domain already uses Cloudflare for DNS, keep it there and point it at Shopify (an `A` record for `@` to `23.227.38.65` and a `CNAME` for `www` to `shops.myshopify.com`) with the Cloudflare proxy turned **off** (grey cloud, "DNS only"), as Shopify recommends.
