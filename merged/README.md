# Merged Atomic Dream Labs merch draft

Prepared Dec 22, 2026 (ET). This folder answers the governance review "Shopify merch drafts (Dec 22, 11:50 PM ET)" in `/workspace/streams/governance/REVIEWS.md`, which failed both earlier sets. William has not chosen a design set yet, so both earlier sets are kept unchanged. Nothing here has been imported, uploaded or published.

## Files

| File | What it is |
|---|---|
| `products-merged.md` | Merged product list, price ladder, design picks still open, sticker proposal |
| `shopify-products-merged.csv` | The one import CSV: 26 draft products, 265 variant rows |
| `alternatives-pending-william.csv` | Wordmark and torus alternatives, not for import as-is |
| `image-manifest.csv` | Handle to mockup file(s) to upload to Shopify Files later, with alt text |
| `adl-04-torus-closed-finite-loop-light-shirt.png`, `adl-04-torus-closed-finite-loop-dark-shirt.png` | Set B torus with COHERENCE DRIVE removed, 4500x5400, 300 DPI, transparent |
| `mockups/` | Mockups for the merged line and the alternatives |
| `merged-contact-sheet.png` | Contact sheet of the merged line, the additions and the alternatives |

## Superseded files (not for import)

- `../products.csv` (set A, 7 products) and `../designs/shopify-products.csv` (set B, 24 products) are superseded by `shopify-products-merged.csv`. Do not import either of them.
- The old files and their design PNGs were not edited or deleted.

## Review holes and fixes

1. **Two overlapping product lists.** Fixed by one merged list and CSV. Set B is the base (24 products). Set A's Lab Bot Crew tee and Closed Finite Loop poster are added (26 products). Both wordmarks and both torus designs are kept as labeled alternatives in `products-merged.md` and `alternatives-pending-william.csv`; the default is set B's Pixel Wordmark and set B's torus without COHERENCE DRIVE. William still picks one wordmark and one torus design. One price ladder is used: tee $28/$31, hoodie $49/$54, mug $18/$21, sticker $4/$5, poster $24. The Lab Bot Crew tee moves from set A's $26/$28 to $28/$31.
2. **Set A Image Src holds local paths.** Fixed: Image Src is blank on every row of the merged CSV and the alternatives CSV.
3. **Set B has no images and no alt text.** Fixed: `image-manifest.csv` lists the mockup (and optional artwork) files for each handle with alt text, to upload to Shopify Files later. Image Alt Text is filled on every product row.
4. **"Made to order and printed when you buy it" is not true yet.** Fixed: the sentence is removed from every description and SEO description in the merged CSV, the alternatives CSV and `products-merged.md`. Fulfillment stays manual and inventory policy is continue until a print-on-demand app is connected.
5. **Sticker-only orders lose money with free shipping.** Addressed as a proposal in `products-merged.md`: charge shipping on sticker-only orders, sell stickers as add-ons, or sell packs or sheets once costs are checked. The math uses only the review's figures. The shipping policy itself still needs a decision.
6. **Set B torus carries COHERENCE DRIVE.** Fixed by default: new light and dark versions without COHERENCE DRIVE are in this folder, and the merged CSV uses them, with titles renamed to "Closed Finite Loop Torus" and no COHERENCE DRIVE in descriptions, SEO text, tags or handles. The originals are kept. William can choose to keep the research name; that version is in the alternatives CSV.
7. **Pre-sale gates open.** Listed below; none are closed yet.

TEXAS: the set A Atom Wordmark's TEXAS line is verified-by-review (Atomic Dream Labs is in Conroe, Texas), so it is not treated as an error.

Minor notes from the review: stickers are described as kiss-cut everywhere in the merged files. The set A mug mockup shows only the wordmark because the atoms sit on the sides of the wrap.

## Gates still open before selling

1. William's approval of the $1/month intro subscription. The free trial ends around Dec 24, 2026. After the intro period, Basic is $29/month paid yearly or $39/month monthly, per the review.
2. Print-on-demand app connection (Printful or Printify), which needs William's approval. Account email: atomic.dream.labs@gmail.com. After connecting, switch fulfillment to that app, confirm base costs, and add fulfillment wording only if it is true.
3. Payments and bank details for Shopify Payments and payouts (William provides these).
4. Refund policy, plus shipping settings and sales tax.
5. Store contact email: atomic.dream.labs@gmail.com. The sender-email verification link expired on Dec 22 and needs redoing.
6. PayPal stays off at checkout.
7. William's pick of one wordmark and one torus design, and the sticker shipping decision.
8. Scrutinizer re-review of this merged draft, then a live check of the store, checkout and policies before anything goes active.
