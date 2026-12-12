# Mireya Sanya — Shopify theme (demo v0.1)

A custom Online Store 2.0 Shopify theme for Mireya Sanya, a Mumbai couture and occasion-wear label. Dark editorial look in the Newsreader typeface, built from the approved mockup. Photos are royalty-free Unsplash stand-ins, and many details are placeholders until the brand sends real content.

- **Ready-to-wear** pieces show a price, a size picker (XS–XXL) and a **Custom measurements** option that adds a note to the order.
- **Couture / bridal** pieces (tag `price-on-request`) show "Price on request" and send people to the appointment page or WhatsApp instead of the cart.
- **Bespoke page** has a booking form that emails the store owner (Shopify's built-in contact form).
- Every section is editable in the Shopify theme editor (text, images, links, order).

`preview/` holds a static copy of the four main pages for showing the design before a store exists. It is not uploaded to Shopify.

## Layout

```
layout/      theme.liquid, password.liquid
sections/    header, footer, hero, intro, tiles, featured collection, image-with-text,
             call to action, steps, booking form, rich text, FAQ, size chart, contact form,
             and the main-* page sections
snippets/    product-card, media-slot (image or labelled placeholder), icon, whatsapp-link, meta-tags
templates/   JSON templates (index, collection, product, page, page.bespoke, cart, search …)
assets/      theme.css, theme.js
config/      settings_schema.json (brand colour, WhatsApp number, Instagram)
setup/       products.csv — 14 demo products with photos to import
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

### Set up the store content

1. **Products:** Admin → Products → Import → upload `setup/products.csv` (14 demo pieces with photos). The three couture pieces have price 0 and the tag `price-on-request`, so the theme hides the price and cart button.
2. **Collections:** Admin → Products → Collections → create four *automated* collections ("Product tag is equal to"):
   | Title | Handle | Tag |
   |---|---|---|
   | New in | `new-in` | `new-in` |
   | Ready to wear | `ready-to-wear` | `ready-to-wear` |
   | Couture | `couture` | `couture` |
   | Bridal | `bridal` | `bridal` |
3. **Pages:** Admin → Online Store → Pages → Add page, and pick the **Theme template** on the right:
   | Title | URL handle | Template |
   |---|---|---|
   | Bespoke | `bespoke` | `bespoke` |
   | About | `about` | `about` |
   | Contact | `contact` | `contact` |
   | FAQ | `faq` | `faq` |
   | Size guide | `size-guide` | `size-guide` |
4. **Policies:** Settings → Policies → create the refund, shipping, privacy and terms policies (Shopify offers templates). They use the theme's styling automatically.
5. **Menus:** Online Store → Navigation.
   - Main menu: New in → `/collections/new-in`, Ready to wear → `/collections/ready-to-wear`, Couture → `/collections/couture`, Bridal → `/collections/bridal`, Bespoke → `/pages/bespoke`, The house → `/pages/about`.
   - Footer menu: Size guide, FAQ, Contact us, Shipping policy, Refund policy.
6. **Theme settings** (Customize → Theme settings): logo, favicon, WhatsApp number (with +91) and Instagram link.

### Demo photos

Sections that show pictures have an image picker and a **Demo image URL** field. Until a real photo is uploaded, the demo URL (an Unsplash photo) is shown. Uploading a picture in the editor replaces it. Credits are in `CREDITS.md`.

### Logo

Theme settings → Brand → **Logo** (header), **Footer logo** and **Logo height**. A white or light logo on a transparent background works best on the black header. Without a logo the store name shows as a serif wordmark.

## Content we need from the brand

Logo (SVG or PNG), campaign photo or film for the hero, 3–4 photos per product (front, back, detail, in motion), collection photos, bridal portrait, embroidery close-up, the real product list with prices and sizes, fabric / care / fit notes, lead time, shipping and returns policy, showroom address and hours, WhatsApp number, Instagram link.

## Domain and Cloudflare

Not needed. Shopify hosts the site, its CDN and SSL. If the brand's domain already uses Cloudflare for DNS, keep it there and point it at Shopify (an `A` record for `@` to `23.227.38.65` and a `CNAME` for `www` to `shops.myshopify.com`) with the Cloudflare proxy turned **off** (grey cloud, "DNS only"), as Shopify recommends.
