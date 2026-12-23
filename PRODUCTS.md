# Atomic Dream Labs: Shopify merch product plan

Store: Atomic Dream Labs, admin https://admin.shopify.com/store/0kajuc-es (account email atomic.dream.labs@gmail.com)
Prepared: Dec 22, 2026. Nothing has been uploaded to Shopify, published, or connected to a print provider yet. No sales figures are claimed here.

## Brand material reused

I searched /workspace and /cursor/stores for ADL logos, brand assets and earlier merch notes. I found no dedicated ADL logo file and no earlier merch notes. The closest real brand material is the **ADL Nexus** site workspace (`/workspace/repos/atomicdreamlabs`). Copies are in `brand-assets/`:

- Pixel-art **lab bot sprites** (`assets/sprites/unit/*.png`). The waving, idle and trophy bots are used in design 02.
- The site's **pixel style and fonts**: Press Start 2P for headings and VT323 for body text (`src/styles.css`).
- The site **palette**: cream #e6e1d6, navy #0f0f23, cyan #22d3ee and violet #8b5cf6 from the README badges, plus gold #efc84a and sage #6b8f72 from `public/favicon.svg`.
- The pixel-art office share images (`public/og.jpg`, `public/x-banner.jpg`) set the mood. They are not printed.

The atom mark, the torus wireframes and all layouts are new drawings made for this merch.

**ADL rules followed:** no propulsion, thrust or energy claims anywhere. W0 = 0.08 does not appear on any design or in any product text. "Closed Finite Loop" and the torus picture refer to the closed-torus idea as artwork only, with no physics claim.

## Designs (print-ready, 300 DPI PNG)

| # | File | Size (px / in) | Background | Best on |
|---|------|----------------|-----------|---------|
| 01 | designs/01-atom-wordmark-tee-hoodie.png | 4500x5400 / 15x18 | transparent | dark shirts and hoodies |
| 02 | designs/02-lab-bot-crew-badge-tee.png | 4500x5400 / 15x18 | transparent outside the navy badge | any shirt color |
| 03 | designs/03-torus-closed-loop-poster-18x24.png | 5400x7200 / 18x24 | full navy artwork | poster print |
| 04 | designs/04-atom-wordmark-mug-wrap-11oz.png | 2700x1050 / 9x3.5 | transparent | white 11 oz mug |
| 05 | designs/05-atom-round-sticker.png | 1800x1800 / 6x6 | transparent outside the circle | sticker |
| 06 | designs/06-torus-ring-tee.png | 4200x4800 / 14x16 | transparent | dark shirts |

Contact sheet of all six: `contact-sheet.png`
Simple flat garment previews (drawings, not photos): `mockups/preview-*.png`
Generator scripts: `source/make_designs.py`, `source/make_contact_sheet.py`, `source/make_csv.py`

Before production, check each file against the print provider's template for the chosen blank. Print areas differ by provider and product.

## Products

Suggested retail prices are proposals only. Base costs, shipping and margin have not been checked, because no print provider is connected yet. Check them before publishing.

| Product | Type | Suggested price | Design | Options |
|---------|------|-----------------|--------|---------|
| Atomic Dream Labs Atom Wordmark Tee | T-Shirt | $26.00 (2XL $28.00) | 01 Atom Wordmark | S to 2XL; Black, Navy |
| Atomic Dream Labs Atom Wordmark Hoodie | Hoodie | $46.00 (2XL $49.00) | 01 Atom Wordmark | S to 2XL; Black, Navy |
| Atomic Dream Labs Lab Bot Crew Tee | T-Shirt | $26.00 (2XL $28.00) | 02 Lab Bot Crew | S to 2XL; Black, Navy, White |
| Atomic Dream Labs Closed Finite Loop Tee | T-Shirt | $26.00 (2XL $28.00) | 06 Torus Ring | S to 2XL; Black, Navy |
| Atomic Dream Labs Closed Finite Loop Poster (18x24) | Poster | $24.00 | 03 Closed Finite Loop poster | 18x24 in |
| Atomic Dream Labs Atom Wordmark Mug (11 oz) | Mug | $17.00 | 04 Atom Wordmark Wrap | 11 oz |
| Atomic Dream Labs Atom Round Sticker | Sticker | $4.00 (3x3 in), $6.00 (5.5x5.5 in) | 05 Atom Round Sticker | 3x3 in, 5.5x5.5 in |

### Descriptions (as written in the CSV)

- **Atom Wordmark Tee:** A cyan atom mark over the Atomic Dream Labs wordmark in a retro pixel font, with a small TEXAS line underneath. Printed on the front. Made to order and printed when you buy it. Best on dark shirt colors, because the cream and gold lettering is light.
- **Atom Wordmark Hoodie:** The Atomic Dream Labs atom wordmark on a pullover hoodie: a cyan atom, cream and gold pixel lettering, and a small TEXAS line. Printed on the front. Made to order and printed when you buy it. Best on dark hoodie colors.
- **Lab Bot Crew Tee:** Three pixel-art lab bots from the Atomic Dream Labs office, set in a navy badge with a cyan pixel border under the words LAB BOT CREW. The badge has its own dark background, so it works on light or dark shirts. Made to order and printed when you buy it.
- **Closed Finite Loop Tee:** A glowing wireframe torus (a ring shape) with a small atom in its center, above the words CLOSED FINITE LOOP and the Atomic Dream Labs name. Printed on the front. Made to order and printed when you buy it. Best on dark shirt colors.
- **Closed Finite Loop Poster (18x24):** An 18 x 24 inch poster: a wireframe torus floating in a pixel star field, with CLOSED FINITE LOOP in large pixel lettering and the Atomic Dream Labs name at the top. Frame not included. Made to order and printed when you buy it.
- **Atom Wordmark Mug (11 oz):** An 11 oz white ceramic mug with a cyan atom on each side of the Atomic Dream Labs wordmark, so the design shows from either side. Made to order and printed when you buy it.
- **Atom Round Sticker:** A round kiss-cut sticker with a cream border: a cyan atom on navy, with ATOMIC DREAM LABS and LAB BOT CREW in pixel lettering. Made to order and printed when you buy it.

## Shopify CSV import: `products.csv`

- It uses Shopify's standard product CSV columns and has 7 products with 49 variant rows.
- Every product is set to **Status = draft** and **Published = FALSE**, so importing it lists nothing publicly.
- `Variant Fulfillment Service` is `manual` and inventory tracking is blank. After a print-on-demand app is connected, switch fulfillment to that app.
- **Images must be uploaded separately.** The `Image Src` column holds local file paths such as `designs/01-atom-wordmark-tee-hoodie.png`. Shopify only accepts public image URLs there, so it will skip these. Either delete the `Image Src` values before importing and add images in the admin afterwards, or upload the PNGs to Shopify Files (or another host) and replace the paths with the resulting URLs.
- For product photos, use the print provider's mockup generator once it is connected. The flat previews in `mockups/` are placeholders.

## Still needed before anything can sell

1. **Print-on-demand connection.** Install a POD app (Printful or Printify) on the store with the account email atomic.dream.labs@gmail.com, then create each product in that app from these designs and sync it to Shopify. Not done: signing up was out of scope for this step. William earlier said Printful should use this email.
2. **Shopify subscription.** The store is on a free trial with about 2 days left as of Dec 22. Selling stays locked until a paid plan starts (the $1 intro subscription). This needs William's approval because it costs money and needs a payment method.
3. **Payments.** Set up Shopify Payments (or another payment provider) with business and bank details so checkout can take money and pay out. William would provide the bank account.
4. **Store basics.** Shipping settings or POD shipping profiles, a refund and return policy, a contact email (atomic.dream.labs@gmail.com), and sales tax settings.
5. **Upload designs and review.** Upload the PNGs, check the mockups, confirm prices against POD base costs, then change products from draft to active.

## Note on other files in this folder

Another worker also saved a separate merch set here: `designs/adl-*.png`, `designs/adl-merch-contact-sheet.png`, `designs/mockups/`, plus its own plan `designs/products.md` and CSV `designs/shopify-products.csv` (24 draft products). I left them untouched. This plan and `products.csv` refer only to `designs/01-...` through `designs/06-...` and `contact-sheet.png`. Import only one of the two CSVs, or the store will get duplicate, overlapping products. Note that the other set's "Torus / Coherence" design and descriptions include the words COHERENCE DRIVE. That is the project name, not a propulsion claim, but review it before listing.
