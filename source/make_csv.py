
#!/usr/bin/env python3
"""Build products.csv in Shopify's product CSV import format. All products are drafts."""
import csv, os
OUT = "/workspace/streams/shopify-merch/products.csv"
COLS = ["Handle","Title","Body (HTML)","Vendor","Product Category","Type","Tags","Published",
 "Option1 Name","Option1 Value","Option2 Name","Option2 Value","Option3 Name","Option3 Value",
 "Variant SKU","Variant Grams","Variant Inventory Tracker","Variant Inventory Policy","Variant Fulfillment Service",
 "Variant Price","Variant Compare At Price","Variant Requires Shipping","Variant Taxable","Variant Barcode",
 "Image Src","Image Position","Image Alt Text","Gift Card","SEO Title","SEO Description",
 "Variant Image","Variant Weight Unit","Cost per item","Status"]

APPAREL_SIZES = ["S", "M", "L", "XL", "2XL"]
DARK = ["Black", "Navy"]

P = [
 dict(handle="adl-atom-wordmark-tee", title="Atomic Dream Labs Atom Wordmark Tee", type="T-Shirt",
  cat="Apparel & Accessories > Clothing > Clothing Tops > T-Shirts", tags="atomic dream labs, tee, atom, pixel art, logo",
  body="<p>A cyan atom mark over the Atomic Dream Labs wordmark in a retro pixel font, with a small TEXAS line underneath. Printed on the front. Made to order and printed when you buy it.</p><p>Best on dark shirt colors, because the cream and gold lettering is light.</p>",
  design="designs/01-atom-wordmark-tee-hoodie.png", alt="Cyan atom mark above ATOMIC DREAM LABS wordmark",
  opts=[("Size", APPAREL_SIZES), ("Color", DARK)], price={"S":"26.00","M":"26.00","L":"26.00","XL":"26.00","2XL":"28.00"}, grams=200, sku="ADL-TEE-ATOM"),
 dict(handle="adl-atom-wordmark-hoodie", title="Atomic Dream Labs Atom Wordmark Hoodie", type="Hoodie",
  cat="Apparel & Accessories > Clothing > Clothing Tops > Hoodies", tags="atomic dream labs, hoodie, atom, pixel art, logo",
  body="<p>The Atomic Dream Labs atom wordmark on a pullover hoodie: a cyan atom, cream and gold pixel lettering, and a small TEXAS line. Printed on the front. Made to order and printed when you buy it.</p><p>Best on dark hoodie colors.</p>",
  design="designs/01-atom-wordmark-tee-hoodie.png", alt="Cyan atom mark above ATOMIC DREAM LABS wordmark",
  opts=[("Size", APPAREL_SIZES), ("Color", DARK)], price={"S":"46.00","M":"46.00","L":"46.00","XL":"46.00","2XL":"49.00"}, grams=600, sku="ADL-HOOD-ATOM"),
 dict(handle="adl-lab-bot-crew-tee", title="Atomic Dream Labs Lab Bot Crew Tee", type="T-Shirt",
  cat="Apparel & Accessories > Clothing > Clothing Tops > T-Shirts", tags="atomic dream labs, tee, pixel art, robot, lab bot crew",
  body="<p>Three pixel-art lab bots from the Atomic Dream Labs office, set in a navy badge with a cyan pixel border under the words LAB BOT CREW. The badge has its own dark background, so it works on light or dark shirts. Made to order and printed when you buy it.</p>",
  design="designs/02-lab-bot-crew-badge-tee.png", alt="Pixel-art lab bots in a navy badge reading LAB BOT CREW",
  opts=[("Size", APPAREL_SIZES), ("Color", ["Black", "Navy", "White"])], price={"S":"26.00","M":"26.00","L":"26.00","XL":"26.00","2XL":"28.00"}, grams=200, sku="ADL-TEE-BOTS"),
 dict(handle="adl-torus-ring-tee", title="Atomic Dream Labs Closed Finite Loop Tee", type="T-Shirt",
  cat="Apparel & Accessories > Clothing > Clothing Tops > T-Shirts", tags="atomic dream labs, tee, torus, closed finite loop, pixel art",
  body="<p>A glowing wireframe torus (a ring shape) with a small atom in its center, above the words CLOSED FINITE LOOP and the Atomic Dream Labs name. Printed on the front. Made to order and printed when you buy it.</p><p>Best on dark shirt colors.</p>",
  design="designs/06-torus-ring-tee.png", alt="Wireframe torus with atom, CLOSED FINITE LOOP, ATOMIC DREAM LABS",
  opts=[("Size", APPAREL_SIZES), ("Color", DARK)], price={"S":"26.00","M":"26.00","L":"26.00","XL":"26.00","2XL":"28.00"}, grams=200, sku="ADL-TEE-TORUS"),
 dict(handle="adl-closed-finite-loop-poster", title="Atomic Dream Labs Closed Finite Loop Poster (18x24)", type="Poster",
  cat="Home & Garden > Decor > Artwork > Posters, Prints, & Visual Artwork > Posters", tags="atomic dream labs, poster, torus, closed finite loop, wall art",
  body="<p>An 18 x 24 inch poster: a wireframe torus floating in a pixel star field, with CLOSED FINITE LOOP in large pixel lettering and the Atomic Dream Labs name at the top. Frame not included. Made to order and printed when you buy it.</p>",
  design="designs/03-torus-closed-loop-poster-18x24.png", alt="Poster with wireframe torus and CLOSED FINITE LOOP lettering",
  opts=[("Size", ["18x24 in"])], price={"18x24 in":"24.00"}, grams=150, sku="ADL-POST-TORUS"),
 dict(handle="adl-atom-wordmark-mug", title="Atomic Dream Labs Atom Wordmark Mug (11 oz)", type="Mug",
  cat="Home & Garden > Kitchen & Dining > Tableware > Drinkware > Mugs", tags="atomic dream labs, mug, atom, pixel art",
  body="<p>An 11 oz white ceramic mug with a cyan atom on each side of the Atomic Dream Labs wordmark, so the design shows from either side. Made to order and printed when you buy it.</p>",
  design="designs/04-atom-wordmark-mug-wrap-11oz.png", alt="Mug wrap with cyan atoms on both sides of the ATOMIC DREAM LABS wordmark",
  opts=[("Size", ["11 oz"])], price={"11 oz":"17.00"}, grams=400, sku="ADL-MUG-ATOM"),
 dict(handle="adl-atom-round-sticker", title="Atomic Dream Labs Atom Round Sticker", type="Sticker",
  cat="Arts & Entertainment > Hobbies & Creative Arts > Arts & Crafts > Art & Crafting Materials > Embellishments & Trims > Stickers",
  tags="atomic dream labs, sticker, atom, pixel art",
  body="<p>A round kiss-cut sticker with a cream border: a cyan atom on navy, with ATOMIC DREAM LABS and LAB BOT CREW in pixel lettering. Made to order and printed when you buy it.</p>",
  design="designs/05-atom-round-sticker.png", alt="Round sticker with cyan atom and ATOMIC DREAM LABS lettering",
  opts=[("Size", ["3x3 in", "5.5x5.5 in"])], price={"3x3 in":"4.00", "5.5x5.5 in":"6.00"}, grams=10, sku="ADL-STK-ATOM"),
]

rows = []
for p in P:
    (o1n, o1v) = p["opts"][0]
    o2 = p["opts"][1] if len(p["opts"]) > 1 else None
    combos = [(a, b) for a in o1v for b in (o2[1] if o2 else [None])]
    for i, (a, b) in enumerate(combos):
        r = {c: "" for c in COLS}
        r["Handle"] = p["handle"]
        if i == 0:
            r.update({"Title": p["title"], "Body (HTML)": p["body"], "Vendor": "Atomic Dream Labs",
                      "Product Category": p["cat"], "Type": p["type"], "Tags": p["tags"], "Published": "FALSE",
                      "Gift Card": "FALSE", "SEO Title": p["title"],
                      "SEO Description": p["body"].split("</p>")[0].replace("<p>", "")[:320], "Status": "draft"})
        r["Option1 Name"] = o1n; r["Option1 Value"] = a
        if o2: r["Option2 Name"] = o2[0]; r["Option2 Value"] = b
        sku = p["sku"] + "-" + a.replace(" ", "").replace("x", "X") + (("-" + b[:3].upper()) if b else "")
        r["Variant SKU"] = sku
        r["Variant Grams"] = str(p["grams"])
        r["Variant Inventory Tracker"] = ""      # POD: stock is held by the print provider
        r["Variant Inventory Policy"] = "deny"
        r["Variant Fulfillment Service"] = "manual"  # switch to the POD app's service after connecting it
        r["Variant Price"] = p["price"][a]
        r["Variant Requires Shipping"] = "TRUE"; r["Variant Taxable"] = "TRUE"
        r["Variant Weight Unit"] = "g"
        if i == 0:
            r["Image Src"] = p["design"]; r["Image Position"] = "1"; r["Image Alt Text"] = p["alt"]
        rows.append(r)

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print("wrote", OUT, len(rows), "variant rows,", len(P), "products")
