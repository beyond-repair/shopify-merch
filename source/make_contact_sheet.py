
#!/usr/bin/env python3
"""Contact sheet + simple garment previews for the ADL merch designs."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = "/workspace/streams/shopify-merch"
D = os.path.join(ROOT, "designs")
MK = os.path.join(ROOT, "mockups")
os.makedirs(MK, exist_ok=True)
PS = "/usr/share/fonts/truetype/sand-box/google/Press Start 2P/PressStart2P-Regular.ttf"
VT = "/usr/share/fonts/truetype/sand-box/google/VT323/VT323-Regular.ttf"

ITEMS = [
    ("01-atom-wordmark-tee-hoodie.png", "01  Atom Wordmark", "Tee / Hoodie (dark colors)", (28, 30, 38)),
    ("02-lab-bot-crew-badge-tee.png", "02  Lab Bot Crew", "Tee (any color)", (45, 48, 56)),
    ("03-torus-closed-loop-poster-18x24.png", "03  Closed Finite Loop", "Poster 18x24 in", (60, 60, 66)),
    ("04-atom-wordmark-mug-wrap-11oz.png", "04  Atom Wordmark Wrap", "Mug 11 oz (white)", (225, 225, 228)),
    ("05-atom-round-sticker.png", "05  Atom Round Sticker", "Die-cut sticker ~5.3 in", (120, 124, 132)),
    ("06-torus-ring-tee.png", "06  Torus Ring", "Tee (dark colors)", (28, 30, 38)),
]

def tile(fname, bg, w, h):
    im = Image.open(os.path.join(D, fname)).convert("RGBA")
    t = Image.new("RGBA", (w, h), bg + (255,))
    im.thumbnail((int(w * 0.9), int(h * 0.9)), Image.LANCZOS)
    t.alpha_composite(im, ((w - im.width) // 2, (h - im.height) // 2))
    return t.convert("RGB")

cols, rows = 3, 2
tw, th = 760, 900
pad, head, cap = 40, 150, 110
W = cols * tw + (cols + 1) * pad
H = head + rows * (th + cap) + (rows + 1) * pad
sheet = Image.new("RGB", (W, H), (15, 15, 35))
d = ImageDraw.Draw(sheet)
f_title = ImageFont.truetype(PS, 52)
f_sub = ImageFont.truetype(VT, 44)
f_lab = ImageFont.truetype(PS, 30)
f_cap = ImageFont.truetype(VT, 40)
title = "ATOMIC DREAM LABS  MERCH DESIGNS"
d.text(((W - d.textlength(title, font=f_title)) / 2, 40), title, font=f_title, fill=(239, 200, 74))
sub = "Print-ready 300 DPI artwork. Backgrounds shown only to display transparent areas."
d.text(((W - d.textlength(sub, font=f_sub)) / 2, 105), sub, font=f_sub, fill=(34, 211, 238))
for i, (fn, lab, use, bg) in enumerate(ITEMS):
    r, c = divmod(i, cols)
    x = pad + c * (tw + pad)
    y = head + pad + r * (th + cap + pad)
    sheet.paste(tile(fn, bg, tw, th), (x, y))
    d.rectangle([x - 3, y - 3, x + tw + 2, y + th + 2], outline=(34, 211, 238), width=3)
    d.text((x, y + th + 16), lab, font=f_lab, fill=(230, 225, 214))
    d.text((x, y + th + 58), use, font=f_cap, fill=(170, 170, 180))
out = os.path.join(ROOT, "contact-sheet.png")
sheet.save(out)
print("saved", out, sheet.size)

# ---- simple flat previews (not photos) ----
def tee_preview(fname, body, name, scale=0.62, top=0.27):
    Wp, Hp = 1200, 1400
    im = Image.new("RGB", (Wp, Hp), (235, 235, 238))
    d = ImageDraw.Draw(im)
    outline = tuple(max(0, c - 30) for c in body)
    # tee silhouette
    pts = [(380, 150), (500, 110), (700, 110), (820, 150), (1080, 300), (960, 520), (860, 470),
           (860, 1280), (340, 1280), (340, 470), (240, 520), (120, 300)]
    d.polygon(pts, fill=body, outline=outline)
    d.pieslice([500, 60, 700, 200], 0, 180, fill=(235, 235, 238), outline=outline)
    art = Image.open(os.path.join(D, fname)).convert("RGBA")
    bb = art.getbbox(); art = art.crop(bb)
    aw = int(520 * scale / 0.62); art.thumbnail((aw, int(aw * 1.2)), Image.LANCZOS)
    im.paste(art, ((Wp - art.width) // 2, int(Hp * top)), art)
    p = os.path.join(MK, name); im.save(p); print("saved", p)

tee_preview("01-atom-wordmark-tee-hoodie.png", (28, 30, 38), "preview-01-atom-wordmark-tee.png", 0.55, 0.22)
tee_preview("02-lab-bot-crew-badge-tee.png", (28, 30, 38), "preview-02-lab-bot-crew-tee.png", 0.60, 0.22)
tee_preview("06-torus-ring-tee.png", (20, 22, 40), "preview-06-torus-ring-tee.png", 0.62, 0.24)

def hoodie_preview(fname, name):
    Wp, Hp = 1200, 1400
    body = (24, 26, 34); outline = (10, 10, 16)
    im = Image.new("RGB", (Wp, Hp), (235, 235, 238)); d = ImageDraw.Draw(im)
    d.polygon([(360, 230), (300, 120), (900, 120), (840, 230), (1100, 330), (1040, 900), (930, 880),
               (930, 1300), (270, 1300), (270, 880), (160, 900), (100, 330)], fill=body)
    d.polygon([(420, 130), (600, 330), (780, 130), (720, 100), (480, 100)], fill=(34, 36, 46))
    d.rounded_rectangle([420, 1000, 780, 1200], radius=30, outline=(60, 62, 74), width=6)
    art = Image.open(os.path.join(D, fname)).convert("RGBA"); art = art.crop(art.getbbox())
    art.thumbnail((440, 520), Image.LANCZOS)
    im.paste(art, ((Wp - art.width) // 2, 380), art)
    p = os.path.join(MK, name); im.save(p); print("saved", p)

hoodie_preview("01-atom-wordmark-tee-hoodie.png", "preview-01-atom-wordmark-hoodie.png")

def mug_preview(name):
    Wp, Hp = 1400, 1000
    im = Image.new("RGB", (Wp, Hp), (235, 235, 238)); d = ImageDraw.Draw(im)
    # handle behind body (right side)
    d.ellipse([960, 330, 1300, 720], fill=(252, 252, 252), outline=(190, 190, 196), width=5)
    d.ellipse([1040, 410, 1220, 640], fill=(235, 235, 238), outline=(190, 190, 196), width=5)
    d.rounded_rectangle([200, 200, 1060, 860], radius=50, fill=(252, 252, 252), outline=(200, 200, 205), width=4)
    art = Image.open(os.path.join(D, "04-atom-wordmark-mug-wrap-11oz.png")).convert("RGBA")
    face = art.crop((770, 0, 1930, art.height)); face = face.crop(face.getbbox())  # center wordmark of the wrap
    face.thumbnail((740, 420), Image.LANCZOS)
    im.paste(face, (200 + (860 - face.width) // 2, 200 + (660 - face.height) // 2), face)
    d.ellipse([200, 160, 1060, 250], fill=(240, 240, 242), outline=(200, 200, 205), width=4)
    p = os.path.join(MK, name); im.save(p); print("saved", p)

mug_preview("preview-04-atom-wordmark-mug.png")
