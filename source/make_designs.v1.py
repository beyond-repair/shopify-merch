
#!/usr/bin/env python3
"""Atomic Dream Labs merch graphics generator (print-ready, 300 DPI)."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/streams/shopify-merch"
OUT = os.path.join(ROOT, "designs")
BR = os.path.join(ROOT, "brand-assets")
os.makedirs(OUT, exist_ok=True)

PS = "/usr/share/fonts/truetype/sand-box/google/Press Start 2P/PressStart2P-Regular.ttf"
VT = "/usr/share/fonts/truetype/sand-box/google/VT323/VT323-Regular.ttf"

# Palette taken from the ADL Nexus site (repos/atomicdreamlabs)
INK = (17, 17, 16, 255)
NIGHT = (15, 15, 35, 255)       # #0f0f23 README badge background
CYAN = (34, 211, 238, 255)      # #22d3ee README badge accent
VIOLET = (139, 92, 246, 255)    # #8b5cf6 governance accent
CREAM = (230, 225, 214, 255)    # #e6e1d6
GOLD = (239, 200, 74, 255)      # favicon #efc84a
SAGE = (107, 143, 114, 255)     # favicon #6b8f72
BROWN = (90, 56, 36, 255)
CORAL = (184, 92, 74, 255)
MUTED = (138, 133, 128, 255)

def font(path, size): return ImageFont.truetype(path, size)

def text_w(draw, s, f, spacing=0):
    if not spacing:
        b = draw.textbbox((0, 0), s, font=f); return b[2] - b[0]
    return sum(draw.textlength(c, font=f) for c in s) + spacing * (len(s) - 1)

def ctext(draw, cx, y, s, f, fill, spacing=0, stroke=0, stroke_fill=None):
    """Draw text centered horizontally on cx, top at y. Returns height."""
    w = text_w(draw, s, f, spacing)
    x = cx - w / 2
    if spacing:
        for c in s:
            draw.text((x, y), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
            x += draw.textlength(c, font=f) + spacing
    else:
        b = draw.textbbox((0, 0), s, font=f)
        draw.text((x - b[0], y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    b = draw.textbbox((0, 0), s, font=f)
    return b[3] - b[1]

def pixel_text(s, size, fill, spacing=0, stroke=0, stroke_fill=None):
    """Render Press Start 2P text to its own RGBA image, tightly cropped."""
    f = font(PS, size)
    tmp = Image.new("RGBA", (10, 10)); d = ImageDraw.Draw(tmp)
    w = int(text_w(d, s, f, spacing)) + 4 * stroke + 40
    h = size * 2 + 4 * stroke + 40
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ctext(d, w / 2, 20 + stroke, s, f, fill, spacing, stroke, stroke_fill)
    return im.crop(im.getbbox())

def sprite(name, target_h):
    im = Image.open(os.path.join(BR, name)).convert("RGBA")
    im = im.crop(im.getbbox())
    # clean faint alpha fringe
    a = im.getchannel("A").point(lambda v: 0 if v < 40 else (255 if v > 200 else v))
    im.putalpha(a)
    scale = target_h / im.height
    return im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)

def sprite_with_outline(sp, px, color=CREAM):
    pad = px * 2
    base = Image.new("RGBA", (sp.width + 2 * pad, sp.height + 2 * pad), (0, 0, 0, 0))
    base.paste(sp, (pad, pad), sp)
    a = base.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    dil = a.filter(ImageFilter.MaxFilter(px * 2 + 1))
    out = Image.new("RGBA", base.size, color); out.putalpha(dil)
    out.alpha_composite(base)
    return out

def atom(size, orbit_color=CYAN, nucleus_color=GOLD, electron_color=CREAM, lw=None, orbits=3):
    """Original atom mark: nucleus + tilted elliptical orbits with electrons."""
    S = size * 2  # supersample
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = cy = S / 2
    rx, ry = S * 0.46, S * 0.17
    lw = lw or max(6, int(S * 0.018))
    for i in range(orbits):
        ang = 180 * i / orbits
        lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=orbit_color, width=lw)
        # electron on orbit
        t = math.radians(30 + 120 * i)
        ex, ey = cx + rx * math.cos(t), cy + ry * math.sin(t)
        er = S * 0.035
        ld.ellipse([ex - er, ey - er, ex + er, ey + er], fill=electron_color)
        lay = lay.rotate(ang, resample=Image.BICUBIC, center=(cx, cy))
        im.alpha_composite(lay)
    nr = S * 0.075
    d.ellipse([cx - nr, cy - nr, cx + nr, cy + nr], fill=nucleus_color)
    return im.resize((size, size), Image.LANCZOS)

def torus_wire(w, h, R=1.0, r=0.38, color=CYAN, lw=6, nu=14, nv=28, tilt=62, bg=None):
    """Original wireframe torus (ring) drawn in 3D projection."""
    SS = 2
    W, H = w * SS, h * SS
    im = Image.new("RGBA", (W, H), bg or (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    t = math.radians(tilt)
    pts = []
    for i in range(nv):
        ring = []
        for j in range(nu + 1):
            u = 2 * math.pi * i / nv; v = 2 * math.pi * j / nu
            x = (R + r * math.cos(v)) * math.cos(u)
            y = (R + r * math.cos(v)) * math.sin(u)
            z = r * math.sin(v)
            # rotate around x axis (tilt)
            y2 = y * math.cos(t) - z * math.sin(t)
            z2 = y * math.sin(t) + z * math.cos(t)
            ring.append((x, y2, z2))
        pts.append(ring)
    xs = [p[0] for rg in pts for p in rg]; ys = [p[1] for rg in pts for p in rg]
    sx = W * 0.92 / (max(xs) - min(xs)); sy = H * 0.92 / (max(ys) - min(ys)); s = min(sx, sy)
    ox = W / 2 - s * (max(xs) + min(xs)) / 2; oy = H / 2 - s * (max(ys) + min(ys)) / 2
    P = lambda p: (ox + s * p[0], oy + s * p[1])
    # rings around tube (u const) and around the hole (v const)
    for i in range(nv):
        d.line([P(p) for p in pts[i]], fill=color, width=lw * SS, joint="curve")
    for j in range(nu):
        loop = [pts[i][j] for i in range(nv)] + [pts[0][j]]
        d.line([P(p) for p in loop], fill=color, width=lw * SS, joint="curve")
    return im.resize((w, h), Image.LANCZOS)

def pixel_border(d, box, color, t, step):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y0 + t], fill=color); d.rectangle([x0, y1 - t, x1, y1], fill=color)
    d.rectangle([x0, y0, x0 + t, y1], fill=color); d.rectangle([x1 - t, y0, x1, y1], fill=color)
    # pixel corner notches
    for (cx, cy) in [(x0, y0), (x1 - step, y0), (x0, y1 - step), (x1 - step, y1 - step)]:
        d.rectangle([cx, cy, cx + step, cy + step], fill=color)

def save(im, name, dpi=300):
    p = os.path.join(OUT, name); im.save(p, dpi=(dpi, dpi)); print("saved", p, im.size, im.mode)

# ---------------- Design 1: Atom wordmark (tee / hoodie front) ----------------
def d1():
    W, H = 4500, 5400
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = atom(2900)
    im.alpha_composite(a, ((W - 2900) // 2, 120))
    d = ImageDraw.Draw(im)
    t1 = pixel_text("ATOMIC", 520, CREAM, spacing=40)
    t2 = pixel_text("DREAM LABS", 400, GOLD, spacing=30)
    y = 3150
    im.alpha_composite(t1, ((W - t1.width) // 2, y)); y += t1.height + 150
    # divider with pixel squares
    dw = 2600; x0 = (W - dw) // 2
    d.rectangle([x0, y, x0 + dw, y + 36], fill=CYAN)
    for k in range(3):
        d.rectangle([W // 2 - 60 + (k - 1) * 260 - 40, y - 30, W // 2 - 60 + (k - 1) * 260 + 100, y + 66], fill=(0, 0, 0, 0))
    y += 170
    im.alpha_composite(t2, ((W - t2.width) // 2, y)); y += t2.height + 190
    t3 = pixel_text("EST. TEXAS", 130, CYAN, spacing=40)
    im.alpha_composite(t3, ((W - t3.width) // 2, y))
    save(im, "01-atom-wordmark-tee-hoodie.png")
    return im

# ---------------- Design 2: Lab bot crew badge (tee, back or front) ----------------
def d2():
    W, H = 4500, 5400
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # badge panel
    m = 260
    d.rounded_rectangle([m, m, W - m, H - m], radius=220, fill=NIGHT)
    pixel_border(d, (m + 90, m + 90, W - m - 90, H - m - 90), CYAN, 40, 150)
    top = pixel_text("ATOMIC DREAM LABS", 210, GOLD, spacing=20)
    im.alpha_composite(top, ((W - top.width) // 2, 560))
    bots = [("sprite-unit-cheer.png", 1500), ("sprite-unit-idle.png", 1700), ("sprite-unit-trophy.png", 1500)]
    rendered = [sprite_with_outline(sprite(n, h), 26) for n, h in bots]
    gap = 120
    total = sum(b.width for b in rendered) + gap * 2
    x = (W - total) // 2; baseline = 3500
    for b in rendered:
        im.alpha_composite(b, (x, baseline - b.height)); x += b.width + gap
    # floor line
    d.rectangle([700, baseline + 40, W - 700, baseline + 76], fill=SAGE)
    big = pixel_text("LAB BOT", 560, CREAM, spacing=30)
    im.alpha_composite(big, ((W - big.width) // 2, baseline + 220))
    big2 = pixel_text("CREW", 560, CYAN, spacing=120)
    im.alpha_composite(big2, ((W - big2.width) // 2, baseline + 220 + big.height + 140))
    save(im, "02-lab-bot-crew-badge-tee.png")
    return im

# ---------------- Design 3: Torus ring poster ----------------
def d3():
    W, H = 5400, 7200  # 18x24 in
    im = Image.new("RGBA", (W, H), NIGHT); d = ImageDraw.Draw(im)
    # star field (deterministic)
    seed = 12345
    def rnd():
        nonlocal seed
        seed = (1103515245 * seed + 12345) % (2 ** 31); return seed / 2 ** 31
    for _ in range(420):
        x, y = rnd() * W, rnd() * H; s = 6 + rnd() * 14
        c = CREAM if rnd() > 0.25 else GOLD
        d.rectangle([x, y, x + s, y + s], fill=c[:3] + (int(90 + rnd() * 150),))
    pixel_border(d, (200, 200, W - 200, H - 200), CYAN, 36, 140)
    top = pixel_text("ATOMIC DREAM LABS", 230, GOLD, spacing=24)
    im.alpha_composite(top, ((W - top.width) // 2, 520))
    tw = torus_wire(4600, 3100, color=CYAN, lw=7)
    # glow
    glow = torus_wire(4600, 3100, color=VIOLET, lw=22).filter(ImageFilter.GaussianBlur(40))
    im.alpha_composite(glow, ((W - 4600) // 2, 1200))
    im.alpha_composite(tw, ((W - 4600) // 2, 1200))
    y = 4550
    l1 = pixel_text("CLOSED", 620, CREAM, spacing=60)
    im.alpha_composite(l1, ((W - l1.width) // 2, y)); y += l1.height + 200
    l2 = pixel_text("FINITE", 620, CREAM, spacing=60)
    im.alpha_composite(l2, ((W - l2.width) // 2, y)); y += l2.height + 200
    l3 = pixel_text("LOOP", 620, GOLD, spacing=200)
    im.alpha_composite(l3, ((W - l3.width) // 2, y)); y += l3.height + 260
    d.rectangle([W // 2 - 1200, y, W // 2 + 1200, y + 30], fill=VIOLET)
    y += 170
    sub = pixel_text("TORUS TOPOLOGY", 190, CYAN, spacing=40)
    im.alpha_composite(sub, ((W - sub.width) // 2, y))
    save(im, "03-torus-closed-loop-poster-18x24.png")
    return im

# ---------------- Design 4: Mug wrap ----------------
def d4():
    W, H = 2700, 1050  # 9 x 3.5 in, 11 oz mug wrap
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = atom(820)
    bot = sprite_with_outline(sprite("sprite-unit-wave.png", 760), 16)
    lock_w = 1250
    l1 = pixel_text("ATOMIC", 150, INK, spacing=16)
    l2 = pixel_text("DREAM LABS", 118, (150, 100, 10, 255), spacing=10)
    # two repeats across the wrap: [atom | wordmark] ... [bot | wordmark]
    def lockup(cx, cy):
        yy = cy - (l1.height + 40 + l2.height) // 2
        im.alpha_composite(l1, (int(cx - l1.width / 2), yy))
        im.alpha_composite(l2, (int(cx - l2.width / 2), yy + l1.height + 40))
    im.alpha_composite(a, (90, (H - 820) // 2))
    lockup(90 + 820 + 60 + l2.width / 2 + 10, H // 2)
    im.alpha_composite(bot, (W - 90 - bot.width, (H - bot.height) // 2 + 10))
    lockup(W - 90 - bot.width - 80 - l2.width / 2, H // 2)
    save(im, "04-atom-bot-mug-wrap-11oz.png")
    return im

# ---------------- Design 5: Die-cut sticker ----------------
def d5():
    S = 1800  # 6 x 6 in with bleed margin; circle ~5.3 in
    SS = 2
    im = Image.new("RGBA", (S * SS, S * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S * SS / 2
    R_out = S * SS * 0.47
    d.ellipse([c - R_out, c - R_out, c + R_out, c + R_out], fill=CREAM)           # white sticker border
    R_in = R_out - 70 * SS / 1
    d.ellipse([c - R_in, c - R_in, c + R_in, c + R_in], fill=NIGHT)
    R_ring = R_in - 60
    d.ellipse([c - R_ring, c - R_ring, c + R_ring, c + R_ring], outline=CYAN, width=22)
    im = im.resize((S, S), Image.LANCZOS)
    a = atom(900)
    im.alpha_composite(a, ((S - 900) // 2, 250))
    t1 = pixel_text("ATOMIC DREAM LABS", 92, GOLD, spacing=8)
    im.alpha_composite(t1, ((S - t1.width) // 2, 1230))
    t2 = pixel_text("LAB BOT CREW", 64, CREAM, spacing=14)
    im.alpha_composite(t2, ((S - t2.width) // 2, 1380))
    save(im, "05-atom-round-sticker.png")
    return im

# ---------------- Design 6: Torus ring tee (dark garments) ----------------
def d6():
    W, H = 4200, 4800  # 14 x 16 in
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    glow = torus_wire(3800, 2500, color=VIOLET, lw=20).filter(ImageFilter.GaussianBlur(36))
    tw = torus_wire(3800, 2500, color=CYAN, lw=8)
    im.alpha_composite(glow, ((W - 3800) // 2, 150))
    im.alpha_composite(tw, ((W - 3800) // 2, 150))
    # put a small atom in the torus hole
    a = atom(760, orbit_color=GOLD, nucleus_color=CREAM, electron_color=CYAN)
    im.alpha_composite(a, ((W - 760) // 2, 150 + 1250 - 380))
    y = 2850
    l1 = pixel_text("CLOSED FINITE LOOP", 230, CREAM, spacing=16)
    im.alpha_composite(l1, ((W - l1.width) // 2, y)); y += l1.height + 170
    d.rectangle([W // 2 - 1300, y, W // 2 + 1300, y + 28], fill=GOLD); y += 170
    l2 = pixel_text("ATOMIC DREAM LABS", 190, GOLD, spacing=18)
    im.alpha_composite(l2, ((W - l2.width) // 2, y))
    save(im, "06-torus-ring-tee.png")
    return im

if __name__ == "__main__":
    for f in (d1, d2, d3, d4, d5, d6):
        f()
