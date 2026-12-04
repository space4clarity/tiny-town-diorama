"""pixelkit: shared pixel-art drawing toolkit for the town sprite sheets.

Style rules: 16px grid, 3/4 top-down view, coloured (non-black) outlines,
5-step hue-shifted ramps per material, light from the top-left.
Scripts draw onto the shared 512x512 canvas `img` and crop when saving.
"""
import math
import random
from PIL import Image, ImageDraw

random.seed(7)
W, H = 512, 512
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)


def hx(s, a=255):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), a)


INK = (22, 8, 20, 255)  # plum-black that every outline leans toward


def _mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (a[3],)


def ramp(*cols):  # outline, dark, mid, light, highlight
    """Deepens the shadow end of each ramp for cozy-pixel contrast:
    outlines lean toward plum-black, darks lean toward the outline."""
    c = [hx(x) for x in cols]
    c[0] = _mix(c[0], INK, 0.4)
    c[1] = _mix(c[1], c[0], 0.3)
    c[2] = _mix(c[2], c[1], 0.12)
    return c


TEAL = ramp("2a1a33", "23606b", "2f8a8a", "4fb3a4", "8fdcc0")
CREAM = ramp("5a3328", "c9a27a", "ecd3a8", "f7e6c4", "fff6e0")
BRICK = ramp("3a1420", "7a2c2c", "a8443a", "c9654a", "e08a62")
WOOD = ramp("3a1a1a", "6b3a2a", "94573a", "b87a4e", "d9a46a")
SLATE = ramp("1e1830", "3b3a5c", "565a80", "7880a6", "a6b0cc")
STONE = ramp("2a2030", "5e5468", "82788a", "a59ca8", "c9c2c6")
RUST = ramp("2e0f14", "6e2222", "9a3626", "c25a30", "e0864a")
THATCH = ramp("4a2a14", "8a5a22", "b8862e", "d8ac4a", "f0d27a")
MUSTARD = ramp("3a2410", "9a6a14", "c8901e", "e6b43a", "f8dc78")
GLASS = ramp("142030", "1e3a52", "2a5470", "3e7690", "a8d8e8")   # window glass: dark
GHGLASS = ramp("2a3a5a", "3d6ea0", "5f9cc8", "9fd0ec", "e4f6ff")  # greenhouse glass: light
HOUSEGLASS = ramp("1e3048", "4a7ea8", "7cb4d8", "b0e0f4", "f0fcff")  # homes: light, sky-tinted
WINDOW_GLASS = None  # None = dark shop glass (GLASS); a sheet may set pixelkit.WINDOW_GLASS
FRAME_T = 2          # window frame thickness in px; homes use 3
LEAF = ramp("1c3020", "2e5a2e", "4a8a3a", "72b04a", "a8d86a")
WHITE = ramp("4a3a48", "b8b0b8", "ddd6d8", "f2eeee", "ffffff")
PINK = ramp("5a1a3a", "b04a6a", "e07a94", "f4a8b8", "ffd8e0")
SAGE = ramp("23301e", "4a6040", "6a8a58", "8fb070", "c0d898")
PLUM = ramp("2a1028", "5a2a5a", "7e3e78", "a65a98", "d088c0")
FIRE = ramp("5a1a0a", "c0401a", "f07a1e", "ffb040", "fff0a0")
NAVY = ramp("141830", "24305a", "34508a", "5478b0", "8cb0d8")


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        img.putpixel((x, y), c)


def rect(x, y, w, h, c):
    if w > 0 and h > 0:
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


def box(x, y, w, h, c):
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=c)


def hline(x, y, w, c):
    rect(x, y, w, 1, c)


def vline(x, y, h, c):
    rect(x, y, 1, h, c)


def blend(c, a):
    return (c[0], c[1], c[2], a)


def overlay(x, y, w, h, c):
    """Alpha-composite a translucent rectangle (shadows, glows, smoke)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle([x, y, x + w - 1, y + h - 1], fill=c)
    img.alpha_composite(layer)


def soft_circle(cx, cy, r, c):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    img.alpha_composite(layer)


# ---------------------------------------------------------------- textures
def tex_planks(x, y, w, h, m):
    rect(x, y, w, h, m[2])
    for r in range(y, y + h, 6):
        hline(x, r, w, m[3])
        hline(x, r + 4, w, m[1])
        hline(x, r + 5, w, m[0])
        for jx in range(x + (r * 7) % 23, x + w, 23):  # board joints
            vline(jx, r + 1, 4, m[1])
        for _ in range(w // 10):
            px(random.randrange(x, x + w), r + random.choice((1, 2)), m[1])
    wear(x, y, w, h, m, 30)


def tex_brick(x, y, w, h, m):
    rect(x, y, w, h, m[1])
    for i, r in enumerate(range(y, y + h, 5)):
        off = 0 if i % 2 == 0 else -5
        for bx in range(x + off, x + w, 10):
            x0, x1 = max(bx, x), min(bx + 9, x + w)
            shade = random.choice((m[2], m[2], m[3], m[1]))
            rect(x0, r, x1 - x0, 4, shade)
            hline(x0, r, x1 - x0, m[3] if shade != m[3] else m[4])
            hline(x0, r + 3, x1 - x0, mix(shade, m[1], 0.5))
    wear(x, y, w, h, m, 45)


def tex_stucco(x, y, w, h, m):
    rect(x, y, w, h, m[2])
    for _ in range(w * h // 18):
        px(random.randrange(x, x + w), random.randrange(y, y + h),
           random.choice((m[1], m[3], m[3])))
    wear(x, y, w, h, m, 55)


def tex_stone(x, y, w, h, m):
    rect(x, y, w, h, m[0])
    r = y
    while r < y + h:
        bh = random.choice((6, 7, 8))
        bx = x - random.randrange(0, 8)
        while bx < x + w:
            bw = random.randrange(9, 17)
            x0, x1 = max(bx, x), min(bx + bw - 1, x + w)
            y1 = min(r + bh - 1, y + h)
            shade = random.choice((m[1], m[2], m[2], m[3]))
            rect(x0, r, x1 - x0, y1 - r, shade)
            hline(x0, r, x1 - x0, m[3] if shade != m[3] else m[4])
            vline(x0, r + 1, y1 - r - 1, m[3] if shade != m[3] else m[4])
            hline(x0, y1 - 1, x1 - x0, mix(shade, m[0], 0.35))
            bx += bw
        r += bh
    wear(x, y, w, h, m, 35)


def wear(x, y, w, h, m, density=40):
    """Weathering: short grain streaks and chips that shift existing pixels
    lighter or darker, so flat surfaces get the reference's texture variety."""
    for _ in range(max(1, w * h // density)):
        sx, sy = random.randrange(x, x + w), random.randrange(y, y + h)
        tone, t = random.choice(((m[1], 0.4), (m[3], 0.35), (m[0], 0.25), (m[4], 0.2)))
        for i in range(random.randint(1, 5)):
            if sx + i < x + w and 0 <= sx + i < W and 0 <= sy < H:
                p = img.getpixel((sx + i, sy))
                if p[3]:
                    px(sx + i, sy, mix(p, tone, t))


def shade_right(x, y, w, h, m, cols=2):
    """Darken the right edge: light comes from the top-left."""
    overlay(x + w - cols, y, cols, h, blend(m[0], 70))


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (a[3],)


def shingle(m, xx, off, left=True, sp=7, tw=10):
    """One pixel of a chunky shingle roof. `off` counts up from the eave.
    Tiles are tw px wide, sp px tall, staggered, each with its own tone."""
    k, course = off % sp, off // sp
    sx = xx + (course % 2) * (tw // 2)
    tile, edge = sx // tw, sx % tw == 0
    h = (course * 31 + tile * 17) % 7
    if left:
        base, hi, lo = m[2], m[3], m[1]
    else:
        base, hi, lo = m[1], m[2], mix(m[1], m[0], 0.55)
    if h == 0:
        base = mix(base, hi, 0.55)
    elif h == 1:
        base = mix(base, lo, 0.6)
    elif h == 3:
        base = mix(base, (236, 176, 120, 255), 0.14)  # sun-warmed tile
    elif h == 4:
        base = mix(base, (70, 80, 130, 255), 0.14)    # cool, weathered tile
    n = (xx * 7 + off * 13 + tile * 3) % 29
    if n == 0 and 1 < k < sp - 1:
        return mix(base, lo, 0.7)                      # chip
    if n == 1 and 1 < k < sp - 1:
        return mix(base, hi, 0.5)                      # worn shine
    if k == 0:
        return lo
    if k == 1:
        return mix(base, lo, 0.45)
    if edge:
        return lo
    if k == sp - 1:
        return hi if h != 1 else base
    if k == sp - 2:
        if sx % tw in (1, 2) and h != 1:
            return m[4] if left else hi
        return mix(base, hi, 0.45)
    return base


def masked(draw_fn, x, y, w, h, taper, eave=4, outline=None):
    """Run draw_fn on a scratch layer, clip it to a hip-roof trapezoid
    (narrower at the top), then outline the sloped edges."""
    global img, d
    saved = img, d
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    draw_fn()
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(img.crop((x, y, x + w, y + h)), (x, y))  # drop strays outside the box
    img, d = saved
    body = max(h - eave, 1)
    for r in range(h):
        inset = round(taper * (1 - r / body)) if r < body else 0
        for xx in range(x, x + w):
            if xx < x + inset or xx > x + w - 1 - inset:
                layer.putpixel((xx, y + r), (0, 0, 0, 0))
        if outline:
            layer.putpixel((x + inset, y + r), outline)
            layer.putpixel((x + w - 1 - inset, y + r), outline)
    if outline:
        ImageDraw.Draw(layer).line([x + taper, y, x + w - 1 - taper, y], fill=outline)
    img.alpha_composite(layer)


def roof(x, y, w, h, m, taper=12):
    def paint():
        for yy in range(y, y + h - 5):
            for xx in range(x, x + w):
                px(xx, yy, shingle(m, xx, (y + h - 6) - yy))
        hline(x, y + 1, w, m[4])
        hline(x, y + 2, w, m[3])
        # thick eave: dark fascia / soffit under the last course
        rect(x, y + h - 5, w, 5, mix(m[1], m[0], 0.5))
        hline(x, y + h - 5, w, m[1])
        hline(x, y + h - 1, w, m[0])
        # light from the top-left: lit left slope, shaded right slope
        for r in range(h - 4):
            inset = round(taper * (1 - r / (h - 4)))
            for k in range(1, 3):
                px(x + inset + k, y + r, m[4] if k == 1 else m[3])
        overlay(x + w - taper - 8, y, taper + 8, h - 4, blend(m[0], 70))
    masked(paint, x, y, w, h, taper, outline=m[0])


def gable(cx, base_y, half, rm, wm, thick=5):
    """Front-facing gable: roof-band triangle with a planked wall inside."""
    peak = base_y - half
    for r in range(half + 1):
        y = peak + r
        ow = r + 2
        iw = r - thick
        hline(cx - ow, y, ow * 2 + 1, rm[2])
        if iw >= 0:
            c = wm[3] if (y - peak) % 4 == 0 else (wm[1] if (y - peak) % 4 == 3 else wm[2])
            hline(cx - iw, y, iw * 2 + 1, c)
            px(cx - iw - 1, y, rm[0])
            px(cx + iw + 1, y, rm[0])
        px(cx - ow, y, rm[0])
        px(cx + ow, y, rm[0])
        px(cx - ow + 1, y, rm[4])
        px(cx - ow + 2, y, rm[3])
        px(cx + ow - 1, y, rm[1])
        px(cx + ow - 2, y, rm[1])
    px(cx, peak - 1, rm[0])
    px(cx - 1, peak, rm[0])
    px(cx + 1, peak, rm[0])
    hline(cx - half - 2, base_y + 1, half * 2 + 5, rm[0])


def window(x, y, w, h, frame=WHITE, box_flowers=None, shutters=None,
           curtains=None, header=None, items=None):
    if header:  # lintel above the window
        rect(x - 2, y - 3, w + 4, 3, header[2])
        hline(x - 2, y - 3, w + 4, header[3])
        box(x - 2, y - 3, w + 4, 3, header[0])
    _window(x, y, w, h, frame, box_flowers, shutters)
    t = FRAME_T
    gx, gy, gw, gh = x + t, y + t, w - 2 * t, h - 2 * t
    if items:
        items(gx, gy + gh - 4, gw)
    if curtains:
        cw = max(2, gw // 5)
        for cx0, side in ((gx, 1), (gx + gw - cw, -1)):
            rect(cx0, gy, cw, gh, curtains[2])
            vline(cx0 if side > 0 else cx0 + cw - 1, gy, gh, curtains[3])
            vline(cx0 + cw - 1 if side > 0 else cx0, gy, gh, curtains[1])
            px(cx0 + (cw - 1 if side > 0 else 0), gy + gh // 2, curtains[0])
        hline(gx, gy, gw, curtains[1])
    # inset shadow: glass sits back inside the wall
    overlay(gx, gy, gw, 1, blend(GLASS[0], 140))
    overlay(gx, gy + 1, 1, gh - 1, blend(GLASS[0], 110))


def _window(x, y, w, h, frame=WHITE, box_flowers=None, shutters=None):
    if shutters:
        for sx in (x - 5, x + w + 1):
            rect(sx, y, 4, h, shutters[2])
            box(sx, y, 4, h, shutters[0])
            for r in range(y + 2, y + h - 1, 3):
                hline(sx + 1, r, 2, shutters[1])
    wg = WINDOW_GLASS or GLASS
    light = WINDOW_GLASS is not None
    t = FRAME_T
    rect(x, y, w, h, frame[2])
    box(x, y, w, h, frame[0])
    if t >= 3:  # thick frame: lit top/left rails, shaded bottom/right
        hline(x + 1, y + 1, w - 2, frame[3])
        vline(x + 1, y + 1, h - 2, frame[3])
        hline(x + 1, y + h - 2, w - 2, frame[1])
        vline(x + w - 2, y + 1, h - 2, frame[1])
    gx, gy, gw, gh = x + t, y + t, w - 2 * t, h - 2 * t
    rect(gx, gy, gw, gh, wg[2] if light else wg[1])
    rect(gx, gy + gh - max(2, gh // 3), gw, max(2, gh // 3), wg[3] if light else wg[2])
    for pxx, pyy in ((gx + 1, gy + 1), (gx + gw // 2 + 1, gy + 1)):  # one glint per pane
        for i in range(3):
            px(pxx + i, pyy + 3 - i, wg[4] if i < 2 else wg[3])
    vline(x + w // 2, gy, gh, frame[2])
    hline(gx, y + h // 2, gw, frame[2])
    hline(gx, gy, gw, wg[1] if light else wg[0])
    if t < 3:
        box(x + 1, y + 1, w - 2, h - 2, frame[1])
    rect(x - 2, y + h, w + 4, 2, frame[3])
    hline(x - 2, y + h + 1, w + 4, frame[1])
    box(x - 2, y + h, w + 4, 2, frame[0])
    if box_flowers:
        bx, by = x - 1, y + h + 2
        rect(bx, by, w + 2, 4, WOOD[2])
        hline(bx, by, w + 2, WOOD[3])
        box(bx, by, w + 2, 4, WOOD[0])
        for fx in range(bx + 1, bx + w + 1, 2):
            px(fx, by - 1, LEAF[2])
            px(fx + 1, by - 2, LEAF[3])
        for fx in range(bx + 2, bx + w, 3):
            px(fx, by - 2, box_flowers[3])
            px(fx, by - 3, box_flowers[2])


def arched_window(x, y, w, h, frame=STONE):
    window(x, y + w // 2, w, h - w // 2, frame)
    r = w // 2
    cx, cy = x + r, y + r
    for yy in range(y, y + r + 1):
        for xx in range(x, x + w):
            dist = math.hypot(xx - cx + 0.5, yy - cy)
            if dist <= r:
                px(xx, yy, frame[0] if dist > r - 1.2 else (frame[2] if dist > r - 2.2 else GLASS[1]))
    px(cx - 2, cy - 2, GLASS[4])


def door(x, y, w, h, m, arch=False, knob=MUSTARD, trim=None, glass=False):
    if trim:  # door frame: lit left post, shaded right post, lintel
        top = y - (w // 2 if arch else 3)
        rect(x - 2, top, w + 4, y + h - top, trim[2])
        vline(x - 2, top, y + h - top, trim[3])
        vline(x + w + 1, top, y + h - top, trim[1])
        box(x - 3, top - 1, w + 6, y + h - top + 1, trim[0])
    _door(x, y, w, h, m, arch, knob)
    if glass:  # small window in the upper door
        wg = WINDOW_GLASS or GLASS
        gx, gy, gw, gh = x + 3, y + 4, w - 6, max(6, h // 4)
        rect(gx - 1, gy - 1, gw + 2, gh + 2, m[1])
        rect(gx, gy, gw, gh, wg[2])
        rect(gx, gy + gh // 2, gw, gh - gh // 2, wg[3])
        px(gx + 1, gy + 1, wg[4])
        px(gx + 2, gy + 1, wg[4])
        vline(gx + gw // 2, gy, gh, m[1])
        box(gx - 1, gy - 1, gw + 2, gh + 2, m[0])
    overlay(x + 1, y + 1, w - 2, 2, blend(m[0], 110))  # recessed top
    overlay(x + 1, y + 3, 1, h - 4, blend(m[0], 80))


def _door(x, y, w, h, m, arch=False, knob=MUSTARD):
    rect(x, y, w, h, m[2])
    for vx in range(x + 3, x + w - 1, 3):
        vline(vx, y + 1, h - 1, m[1])
    hline(x, y + 1, w, m[3])
    box(x, y, w, h, m[0])
    if arch:
        r = w // 2
        cx = x + r
        for yy in range(y - r, y + 1):
            for xx in range(x, x + w):
                dist = math.hypot(xx - cx + 0.5, yy - y)
                if dist <= r:
                    px(xx, yy, m[0] if dist > r - 1.2 else m[3 if xx < cx else 2])
    px(x + w - 3, y + h // 2, knob[4])
    px(x + w - 3, y + h // 2 + 1, knob[1])
    rect(x - 2, y + h, w + 4, 3, STONE[3])
    hline(x - 2, y + h + 2, w + 4, STONE[1])
    box(x - 2, y + h, w + 4, 3, STONE[0])


def chimney_cap(x, y, w, c=STONE, glow=False):
    """Chimney cap seen from above-front (8px tall): a lit top face with the
    dark flue opening sunk into it, then the cap's front edge below."""
    rect(x - 2, y, w + 4, 5, c[3])                      # top face
    hline(x - 2, y, w + 4, c[4])
    flue = FIRE[2] if glow else (30, 14, 24, 255)
    rect(x + 1, y + 1, w - 2, 3, flue)                  # flue opening
    hline(x + 1, y + 1, w - 2, FIRE[3] if glow else c[1])  # lit far inner wall
    px(x + 1, y + 3, FIRE[4] if glow else c[0])
    box(x - 2, y, w + 4, 5, c[0])
    rect(x - 2, y + 5, w + 4, 3, c[2])                  # front edge of the cap
    hline(x - 2, y + 5, w + 4, c[3])
    vline(x - 2, y + 5, 3, c[3])
    vline(x + w + 1, y + 5, 3, c[1])
    box(x - 2, y + 4, w + 4, 4, c[0])
    overlay(x, y + 8, w, 2, blend(c[0], 120))           # cap shadow on the stack


def _scratch(draw_fn):
    """Run draw_fn on a blank layer and return that layer (img untouched)."""
    global img, d
    saved = img, d
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    try:
        draw_fn()
        return img
    finally:
        img, d = saved


def _shear(layer, y0, y1, offset):
    """Shift each row y of the layer sideways by offset(y) px (a lean)."""
    out = layer.copy()
    for yy in range(max(0, y0), min(H, y1)):
        dx = offset(yy)
        if dx:
            row = layer.crop((0, yy, W, yy + 1))
            out.paste((0, 0, 0, 0), (0, yy, W, yy + 1))
            out.paste(row, (dx, yy))
    return out


def _place(layer, dist=5, t=0.4):
    """Composite a part onto img with a drop shadow cast down-right (light
    from the top-left) onto whatever is already drawn there."""
    a = layer.getchannel("A")
    bb = a.getbbox()
    if not bb:
        return
    ap = a.load()
    near = {}
    for yy in range(bb[1], bb[3]):
        for xx in range(bb[0], bb[2]):
            if ap[xx, yy]:
                for k in range(1, dist + 1):
                    q = (xx + k, yy + k)
                    if q[0] < W and q[1] < H and not ap[q] and near.get(q, 99) > k:
                        near[q] = k
    for (xx, yy), k in near.items():
        darken_px(xx, yy, t - (k - 1) * 0.05)
    img.alpha_composite(layer)


def _outline(layer, c):
    """Repaint every opaque pixel that touches transparency with c."""
    a = layer.getchannel("A").load()
    lp = layer.load()
    edge = []
    for yy in range(H):
        for xx in range(W):
            if a[xx, yy]:
                for nx, ny in ((xx - 1, yy), (xx + 1, yy), (xx, yy - 1), (xx, yy + 1)):
                    if not (0 <= nx < W and 0 <= ny < H) or not a[nx, ny]:
                        edge.append((xx, yy))
                        break
    for q in edge:
        lp[q] = c


def _stack_faces(x, y, w, h, m, tex):
    """Front face (textured, lit left edge) + darker side face on the right."""
    side = max(3, w // 3)
    fw = w - side
    tex(x, y, w, h, m)
    for yy in range(y + h, y + h + 8):                   # textures overrun by a course
        for xx in range(x, x + w):
            if 0 <= xx < W and 0 <= yy < H:
                img.putpixel((xx, yy), (0, 0, 0, 0))
    vline(x + 1, y, h, m[3])                             # lit left edge
    for yy in range(y, y + h):                           # side face: same courses, darker
        for xx in range(x + fw, x + w):
            p = img.getpixel((xx, yy))
            if p[3]:
                px(xx, yy, mix(p, m[0], 0.45 if xx > x + fw else 0.25))
    vline(x + fw, y, h, m[0])                            # corner edge
    for r in range(4):                                   # soot below the cap
        for xx in range(x, x + w):
            if (xx + r) % 2 == 0 or r < 2:
                darken_px(xx, y + r, 0.35 - r * 0.07, (20, 10, 16))


def chimney(x, y, w, h, m=BRICK, cap=STONE, glow=False, base=None, lean=0,
            flash=None, tex=None):
    """Chimney drawn as a box: textured front face, darker right side face,
    soot under a 3D cap, and a shadow cast down-right onto what's behind.

    base: optional fn(column) -> bottom y, so the foot can follow a roof
    slope. lean: px the top drifts sideways (crooked stacks). flash: draw
    lead flashing along the foot in this ramp."""
    tex = tex or tex_brick
    bot = {xx: (base(xx) if base else y + h) for xx in range(x, x + w)}
    deepest = max(bot.values())

    def body():
        _stack_faces(x, y + 8, w, deepest - y - 8, m, tex)
        for xx in range(x, x + w):                       # clip the foot to the base
            for yy in range(bot[xx], deepest + 1):
                img.putpixel((xx, yy), (0, 0, 0, 0))
        _outline_box(x, y + 8, w, bot, m[0])
        if flash:  # lead flashing: a dull lip just above the foot
            fw = w - max(3, w // 3)
            for xx in range(x + 1, x + w - 1):
                b = bot[xx]
                px(xx, b - 2, flash[2] if xx < x + fw else flash[1])
                px(xx, b - 3, mix(flash[1], m[1], 0.5))

    layer = _scratch(body)
    if lean:
        span = deepest - y
        layer = _shear(layer, y - 2, deepest + 2,
                       lambda yy: round(lean * max(0, (deepest - yy) / span) ** 2))
        _outline(layer, m[0])
        sx = round(lean * ((deepest - y) / span) ** 2)
        layer.alpha_composite(_scratch(lambda: chimney_cap(x + sx, y, w, cap, glow)))
    else:
        layer.alpha_composite(_scratch(lambda: chimney_cap(x, y, w, cap, glow)))
    _place(layer)


def _outline_box(x, y, w, bot, c):
    vline(x, y, bot[x] - y, c)
    vline(x + w - 1, y, bot[x + w - 1] - y, c)
    for xx in range(x, x + w):
        px(xx, bot[xx] - 1, c)


def chimney_on(roof, x, w, rise, m=BRICK, cap=STONE, glow=False, lean=0, tex=None):
    """Plant a chimney ON a roof_3q slope (draw it after the roof): its foot
    follows the slope with lead flashing, its top `rise` px above the roof's
    back edge. Returns the chimney's top y (for smoke)."""
    yb_c, yf_c = roof.plane(x + w // 2)
    sink = max(8, (yf_c - yb_c) // 3)
    top = yb_c - rise
    chimney(x, top, w, yb_c + sink - top, m, cap, glow,
            base=lambda xx: yb_c + sink + (roof.plane(xx)[0] - yb_c) // 2,  # half the
            lean=lean, flash=cap, tex=tex)                     # true slope: reads planted
    return top + round(lean)


def stack(x, top, ground, w, bw, shoulder, m=STONE, cap=STONE, glow=False, tex=None):
    """Tall outside chimney: a narrow flue stack `w` wide over a wider firebox
    base `bw` wide, joined by a sloped, lit weathering shoulder at y=shoulder.
    Returns the top y (for smoke)."""
    tex = tex or tex_stone
    bx = x - (bw - w) // 2
    grow_l, grow_r = x - bx, bx + bw - x - w

    def span(yy):  # (left, right-exclusive) of the silhouette at row yy
        k = yy - shoulder + 1
        if k <= 0:
            return x, x + w
        return x - min(k, grow_l), x + w + min(k, grow_r)

    def body():
        y8 = top + 8
        _stack_faces(x, y8, w, shoulder - y8 + 1, m, tex)
        _stack_faces(bx, shoulder, bw, ground - shoulder, m, tex)
        for yy in range(y8, ground):
            l, r = span(yy)
            for xx in range(bx, bx + bw):
                if not l <= xx < r:
                    img.putpixel((xx, yy), (0, 0, 0, 0))
        for yy in range(shoulder, shoulder + max(grow_l, grow_r) + 1):  # sloped shoulder
            l, r = span(yy)
            for xx in range(l, x):
                px(xx, yy, m[4] if xx == l else m[3])
            for xx in range(x + w, r):
                px(xx, yy, m[1] if xx == r - 1 else m[2])
            px(x, yy, m[1])                              # flue meets the shoulder
        for xx in range(bx, bx + bw):                    # drip shadow under the shoulder
            if not x <= xx < x + w:
                darken_px(xx, shoulder + max(grow_l, grow_r) + 1, 0.3)

    layer = _scratch(body)
    _outline(layer, m[0])
    layer.alpha_composite(_scratch(lambda: chimney_cap(x, top, w, cap, glow)))
    _place(layer)
    return top


ICONS = {
    "bread": ["..XXXXX..", ".XoooooX.", "XoXoXoXoX", "XoooooooX", ".XXXXXXX."],
    "book": ["XXXX.XXXX", "XooXXXooX", "XooX.XooX", "XooX.XooX", "XXXXXXXXX"],
    "anvil": ["XXXXXXX..", ".XoooooXX", "..XXXXX..", "...XXX...", ".XXXXXXX."],
    "flower": ["..o.o....", ".oXo.....", "..oX..o..", "...X.oXo.", "..XX..X.."],
    "letter": ["XXXXXXXXX", "XX.....XX", "X.X...X.X", "X..XXX..X", "XXXXXXXXX"],
    "cup": ["..o.o....", ".XXXXXX..", ".XooooXXX", ".XooooX.X", "..XXXX..."],
}


def sign(x, y, icon, board=WOOD, ink=None, accent=None, hang=False):
    w, h = 15, 9
    if hang:
        vline(x + 3, y - 4, 4, STONE[0])
        vline(x + w - 4, y - 4, 4, STONE[0])
    rect(x, y, w, h, board[3])
    hline(x, y + h - 2, w, board[2])
    box(x, y, w, h, board[0])
    ink = ink or board[0]
    accent = accent or MUSTARD[3]
    for r, row in enumerate(ICONS[icon]):
        for c, ch in enumerate(row):
            if ch == "X":
                px(x + 3 + c, y + 2 + r, ink)
            elif ch == "o":
                px(x + 3 + c, y + 2 + r, accent)


def awning(x, y, w, m_a, m_b):
    for i, sx in enumerate(range(x, x + w, 4)):
        m = m_a if i % 2 == 0 else m_b
        rect(sx, y, 4, 6, m[2])
        hline(sx, y, 4, m[3])
        px(sx + 1, y + 6, m[2])
        px(sx + 2, y + 6, m[2])
        px(sx + 1, y + 7, m[1])
        px(sx + 2, y + 7, m[1])
    box(x, y, w, 6, m_a[0])
    overlay(x, y + 8, w, 3, (40, 20, 40, 70))


def bush(x, y, w, h, m=LEAF, flowers=None):
    d.ellipse([x, y, x + w - 1, y + h - 1], fill=m[2], outline=m[0])
    d.ellipse([x + 2, y + h // 2, x + w - 2, y + h - 2], fill=m[1])
    for _ in range(w * h // 3):
        bx = random.randrange(x, x + w)
        by = random.randrange(y, y + h)
        if ((bx - x - w / 2) / (w / 2)) ** 2 + ((by - y - h / 2) / (h / 2)) ** 2 <= 1:
            px(bx, by, random.choice((m[1], m[2], m[2], m[3])))
    for _ in range(w // 2):
        bx = random.randrange(x + 2, x + w - 2)
        by = random.randrange(y, y + h // 2)
        px(bx, by, m[4])
    if flowers:
        for _ in range(w // 3):
            px(random.randrange(x + 2, x + w - 2), random.randrange(y + 1, y + h - 2), flowers[3])


SHADOW = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # ground shadows, saved separately


def _to_shadow(draw):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw(ImageDraw.Draw(layer))
    SHADOW.alpha_composite(layer)


def ground_shadow(x, y, w):
    _to_shadow(lambda dr: (dr.rectangle([x, y, x + w - 1, y + 1], fill=(40, 20, 50, 110)),
                           dr.rectangle([x + 2, y + 2, x + w - 3, y + 3], fill=(40, 20, 50, 60))))


def grass_tufts(x, ground, w):
    """Little blades of grass growing up against the base of a wall."""
    for _ in range(max(2, w // 7)):
        gx = random.randrange(x, x + w)
        for b, hgt in enumerate(random.choice(((2, 3, 2), (3, 4), (2, 4, 3, 2)))):
            for k in range(hgt):
                px(gx + b, ground - 1 - k, (LEAF[1], LEAF[2], LEAF[2], LEAF[3])[min(k, 3)])
            px(gx + b, ground - hgt, LEAF[4] if b % 2 else LEAF[3])


def foundation(x, y, w, h=4):
    rect(x - 1, y, w + 2, h, STONE[2])
    hline(x - 1, y, w + 2, STONE[3])
    for sx in range(x + 3, x + w, 9):
        vline(sx, y + 1, h - 1, STONE[1])
    box(x - 1, y, w + 2, h, STONE[0])
    grass_tufts(x - 1, y + h, w + 2)


def pixel_text(x, y, text, c, shadow=None):
    for ch in text:
        glyph = FONT.get(ch, FONT[" "])
        for r, row in enumerate(glyph):
            for k, bit in enumerate(row):
                if bit == "#":
                    if shadow:
                        px(x + k + 1, y + r + 1, shadow)
                    px(x + k, y + r, c)
        x += 4


_GLYPHS = """
A .#. #.# ### #.# #.#|B ##. #.# ##. #.# ##.|C .## #.. #.. #.. .##|D ##. #.# #.# #.# ##.
E ### #.. ##. #.. ###|F ### #.. ##. #.. #..|G .## #.. #.# #.# .##|H #.# #.# ### #.# #.#
I ### .#. .#. .#. ###|J ..# ..# ..# #.# .#.|K #.# #.# ##. #.# #.#|L #.. #.. #.. #.. ###
M #.# ### ### #.# #.#|N ##. #.# #.# #.# #.#|O .#. #.# #.# #.# .#.|P ##. #.# ##. #.. #..
Q .#. #.# #.# ##. .##|R ##. #.# ##. #.# #.#|S .## #.. .#. ..# ##.|T ### .#. .#. .#. .#.
U #.# #.# #.# #.# ###|V #.# #.# #.# #.# .#.|W #.# #.# ### ### #.#|X #.# #.# .#. #.# #.#
Y #.# #.# .#. .#. .#.|Z ### ..# .#. #.. ###
"""
FONT = {" ": ["...", "...", "...", "...", "..."]}
for _g in _GLYPHS.replace("\n", "|").split("|"):
    if _g.strip():
        _k, *_rows = _g.split()
        FONT[_k] = _rows


def poly(points, c):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).polygon(points, fill=c)
    img.alpha_composite(layer)


def darken_px(x, y, t, toward=(40, 20, 50)):
    if 0 <= x < W and 0 <= y < H:
        p = img.getpixel((x, y))
        if p[3]:
            px(x, y, mix(p, toward + (255,), t))


# ------------------------------------------------------------ pixel patterns
def pat_planks(m):
    return lambda x, y: m[3] if y % 6 == 0 else (m[0] if y % 6 == 5 else (m[1] if y % 6 == 4 else m[2]))


def pat_batten(m):
    return lambda x, y: m[0] if x % 7 == 0 else (m[3] if x % 7 == 1 else (m[1] if x % 7 == 6 else m[2]))


def pat_clapboard(m):
    return lambda x, y: (m[1], mix(m[2], m[1], 0.4), m[2], m[2], m[2], m[3])[y % 6]


def pat_brick(m):
    def f(x, y):
        row = y // 5
        sx = x + (5 if row % 2 else 0)
        if y % 5 == 4 or sx % 10 == 0:
            return m[1]
        c = (m[2], m[2], m[3], m[1])[(sx // 10 * 7 + row * 13) % 4]
        return m[3] if y % 5 == 0 and c != m[3] else c
    return f


def pat_vboards(m):
    """Vertical boards, 6px wide: dark gap, lit left edge, shaded right edge,
    per-board tone, knots and grain. Uses absolute x/y so walls and gable
    faces line up seamlessly."""
    def f(x, y):
        board, pos = x // 6, x % 6
        if pos == 0:
            return m[0]
        base = (m[2], m[2], mix(m[2], m[3], 0.4), mix(m[2], m[1], 0.3))[(board * 7) % 4]
        if pos == 1:
            return mix(base, m[3], 0.6)
        if pos == 5:
            return mix(base, m[1], 0.6)
        if (board * 13 + (y // 11) * 7) % 9 == 0 and y % 11 in (4, 5) and pos in (2, 3):
            return m[0] if (y % 11 == 4) == (pos == 2) else m[1]        # knot
        if (x * 5 + y * 3) % 17 == 0 or (board * 3 + y) % 23 == 0:
            return mix(base, m[1], 0.45)                                 # grain
        return base
    return f


def tex_vboards(x, y, w, h, m):
    f = pat_vboards(m)
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            px(xx, yy, f(xx, yy))
    wear(x, y, w, h, m, 110)


def pat_logs(m):
    return lambda x, y: (m[3], m[2], m[2], m[1], m[1], m[0])[y % 6]


def pat_stucco(m):
    def f(x, y):
        n = (x * 73856093 ^ y * 19349663) % 29
        return m[1] if n == 0 else (m[3] if n < 4 else m[2])
    return f


def pat_stone(m):
    def f(x, y):
        row = y // 5
        if y % 5 == 0 or (x + row * 7) % 11 == 0:
            return m[0] if (x * 31 + row) % 3 else m[1]
        n = (x // 11 * 13 + row * 7) % 5
        return (m[1], m[2], m[2], m[3], m[2])[n]
    return f


def glass_plane(x, y, left, off):
    if off % 10 == 0 or x % 14 in (0, 1):
        return WHITE[3] if left else WHITE[1]
    if (x - off) % 23 in (0, 1):
        return GHGLASS[4]
    return (GHGLASS[3] if off > 6 else GHGLASS[2]) if left else (GHGLASS[2] if off > 6 else GHGLASS[1])


def pat_glass(x, y):
    if x % 8 == 0 or y % 8 == 0:
        return WHITE[3]
    return GHGLASS[3] if (x + y) % 11 == 0 else GHGLASS[2]


# ------------------------------------------------------------ structural parts
def cast_shadow(x, ground, w, height):
    """Light from the top-left: shadow falls down and to the right."""
    top = ground - int(height * 0.4)
    _to_shadow(lambda dr: (
        dr.polygon([(x - 1, ground - 2), (x + w + 1, ground - 2), (x + w + 9, ground + 5),
                    (x + 7, ground + 5)], fill=(40, 20, 50, 90)),
        dr.polygon([(x + w, top), (x + w + 9, top + 9), (x + w + 9, ground + 5), (x + w, ground)],
                   fill=(40, 20, 50, 42))))


def a_roof(cx, base_y, half, h, m, wall_fn, thick=7, finial=None):
    """Steep front-facing gable seen in 3/4: a thick shingled band whose
    left slope is lit and right slope is shaded, framing a sided gable wall."""
    for r in range(h + 1):
        yy = base_y - h + r
        ow = round(r * half / h)
        iw = ow - thick
        for xx in range(cx - ow, cx + ow + 1):
            dx = xx - cx
            if abs(dx) < iw:
                c = wall_fn(xx, yy)
                if abs(dx) >= iw - 2:  # shadow cast by the roof band
                    c = mix(c, m[0], 0.45 if dx > 0 else 0.3)
                elif abs(dx) >= iw - 4 and dx > 0:
                    c = mix(c, m[0], 0.2)
                px(xx, yy, c)
                continue
            k = (base_y - yy) % 4
            tick = (xx + ((base_y - yy) // 4) * 3) % 6 == 0
            if dx < 0:
                c = m[3] if k == 3 else (m[1] if (k == 0 or tick) else m[2])
            else:
                c = m[2] if k == 3 else (mix(m[1], m[0], 0.4) if (k == 0 or tick) else m[1])
            if abs(dx) == ow:
                c = m[0]
            elif dx < 0 and abs(dx) == ow - 1:
                c = m[4]
            elif abs(dx) == iw:
                c = m[0]
            px(xx, yy, c)
    hline(cx - half, base_y, half * 2 + 1, m[0])
    px(cx, base_y - h - 1, m[0])
    px(cx, base_y - h, m[4])
    if finial:
        vline(cx, base_y - h - 6, 5, finial[1])
        px(cx, base_y - h - 7, finial[4])


def text_board(cx, y, text, board=WOOD, ink=None):
    w = len(text) * 4 + 5
    x = cx - w // 2
    rect(x, y, w, 10, board[3])
    hline(x, y + 1, w, board[4])
    hline(x, y + 8, w, board[2])
    box(x, y, w, 10, board[0])
    pixel_text(x + 3, y + 3, text, ink or board[0], shadow=board[2])
    return x, w


def hanging_sign(wall_x, y, text, board=WOOD, ink=None, side=1):
    """Iron bracket out from the wall with a text board on two chains."""
    w = len(text) * 4 + 5
    arm = w + 4
    x0 = wall_x if side > 0 else wall_x - arm
    rect(x0, y, arm, 2, NAVY[1])
    hline(x0, y, arm, NAVY[0])
    bx = x0 + 2 if side > 0 else x0 + 2
    for cxn in (bx + 2, bx + w - 3):
        vline(cxn, y + 2, 3, NAVY[0])
    text_board(bx + w // 2, y + 5, text, board, ink)


def gutter(x, y, w, pipe_x=None, ground=None, m=STONE):
    rect(x, y, w, 2, m[2])
    hline(x, y, w, m[3])
    hline(x, y + 2, w, m[0])
    if pipe_x is not None:
        vline(pipe_x - 1, y, ground - y - 1, m[0])
        vline(pipe_x, y, ground - y - 1, m[3])
        vline(pipe_x + 1, y, ground - y - 1, m[1])
        vline(pipe_x + 2, y, ground - y - 1, m[0])
        for by in range(y + 10, ground - 4, 16):
            hline(pipe_x - 1, by, 4, m[0])
        rect(pipe_x - 1, ground - 3, 5, 2, m[2])
        box(pipe_x - 1, ground - 3, 5, 2, m[0])


def wall_lamp(x, y):
    soft_circle(x + 2, y + 4, 8, blend(FIRE[3], 45))
    hline(x - 1, y - 1, 5, NAVY[0])
    rect(x, y, 5, 7, FIRE[3])
    rect(x + 1, y + 1, 2, 3, FIRE[4])
    box(x, y, 5, 7, NAVY[0])
    hline(x, y + 7, 5, NAVY[1])


def ivy(x, ground, height, width, flowers=None):
    for _ in range(width // 3 + 2):
        vx, vy = x + random.randrange(width), ground - 2
        for _ in range(height):
            vy -= 1
            vx += random.choice((-1, 0, 0, 1))
            vx = max(x, min(x + width - 1, vx))
            px(vx, vy, LEAF[1])
            if random.random() < 0.55:
                for ox, oy in ((-1, 0), (1, 0), (0, -1)):
                    if random.random() < 0.6:
                        px(vx + ox, vy + oy, random.choice((LEAF[2], LEAF[3], LEAF[2])))
                if random.random() < 0.2:
                    px(vx + 1, vy - 1, LEAF[4])
            if flowers and random.random() < 0.06:
                px(vx, vy, flowers[3])
                px(vx + 1, vy, flowers[2])


def grime(x, ground, w, rows=6):
    """Damp, dirt and moss creeping up from the ground."""
    for r in range(rows):
        for xx in range(x, x + w):
            if random.random() < 0.55 - r * 0.09 and (xx + r) % 2 == 0:
                darken_px(xx, ground - 5 - r, 0.22)
    for _ in range(w // 8):
        mx_ = random.randrange(x, x + w)
        px(mx_, ground - 5, SAGE[2])
        px(mx_ + 1, ground - 5, SAGE[1])


def crack(x, y, m, length=6):
    for i in range(length):
        px(x, y + i, m[1])
        x += random.choice((-1, 0, 1))


def sack(x, y):
    rect(x + 1, y + 3, 10, 10, CREAM[3])
    rect(x + 3, y + 1, 6, 3, CREAM[2])
    vline(x + 8, y + 4, 8, CREAM[1])
    hline(x + 2, y + 11, 9, CREAM[1])
    hline(x + 3, y + 7, 5, CREAM[1])
    px(x + 4, y + 6, CREAM[4])
    d.rounded_rectangle([x, y + 2, x + 11, y + 13], radius=3, outline=CREAM[0])
    hline(x + 3, y + 3, 6, WOOD[1])


def woodpile(x, y, w, rows=3):
    for r in range(rows):
        off = 0 if r % 2 == 0 else 3
        for lx in range(x + off, x + w - 5, 6):
            d.ellipse([lx, y - (r + 1) * 6, lx + 5, y - r * 6 - 1], fill=WOOD[2], outline=WOOD[0])
            px(lx + 2, y - r * 6 - 4, WOOD[4])
            px(lx + 3, y - r * 6 - 3, WOOD[3])


def lean_to(x, y, w, drop, thick, ground, m, post=WOOD):
    """Single-slope shed roof against a side wall, open underneath."""
    rect(x, y + thick, w - 3, ground - y - thick, mix(WOOD[0], STONE[1], 0.3))
    for r in range(y + thick, ground, 4):
        hline(x, r, w - 3, mix(WOOD[0], WOOD[1], 0.5))
    overlay(x, y + thick, w - 3, 6, (30, 10, 20, 120))
    rect(x + w - 5, y + drop, 3, ground - y - drop, post[2])
    vline(x + w - 5, y + drop, ground - y - drop, post[3])
    box(x + w - 6, y + drop, 5, ground - y - drop, post[0])
    for xx in range(x, x + w):
        top = y + round(drop * (xx - x) / w)
        for r in range(thick):
            k = r % 4
            c = m[3] if k == 0 else (m[1] if k == 3 else m[2])
            if (xx + (r // 4) * 3) % 6 == 0 and k:
                c = m[1]
            if r == 0 or r == thick - 1:
                c = m[0]
            px(xx, top + r, c)
    vline(x + w - 1, y + drop, thick, m[0])


def lamp_post(x, ground):
    rect(x + 2, ground - 4, 8, 4, NAVY[1])
    box(x + 2, ground - 4, 8, 4, NAVY[0])
    rect(x + 4, ground - 46, 4, 42, NAVY[2])
    vline(x + 4, ground - 46, 42, NAVY[3])
    box(x + 4, ground - 46, 4, 42, NAVY[0])
    soft_circle(x + 6, ground - 54, 12, blend(FIRE[3], 50))
    rect(x + 1, ground - 60, 10, 12, FIRE[3])
    rect(x + 3, ground - 58, 6, 7, FIRE[4])
    vline(x + 6, ground - 60, 12, NAVY[1])
    box(x + 1, ground - 60, 10, 12, NAVY[0])
    poly([(x - 1, ground - 60), (x + 6, ground - 66), (x + 13, ground - 60)], NAVY[1])
    hline(x - 1, ground - 60, 15, NAVY[0])
    px(x + 6, ground - 68, NAVY[3])
    rect(x + 1, ground - 48, 10, 2, NAVY[1])


def fill_poly_tex(points, fn):
    """Fill a polygon pixel-by-pixel with a pattern function fn(x, y)."""
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(points, fill=255)
    bbox = mask.getbbox()
    if not bbox:
        return
    for yy in range(bbox[1], bbox[3]):
        for xx in range(bbox[0], bbox[2]):
            if mask.getpixel((xx, yy)):
                px(xx, yy, fn(xx, yy))


def gable_3q(cx, base_y, half, gh, depth, m, wall_fn, finial=None, bt=None, plane_fn=None,
             skirt=0, ridge_cap=True):
    """Front-facing gable in 3/4 top-down view.

    The gable triangle faces the viewer; behind it the two roof slopes run
    *up the screen* by `depth` px to a back ridge, so the roof has length.
    Shingle courses run parallel to the front slope. Left slope is lit.

    skirt: the roof's side eaves come down this many px BELOW base_y (the wall
    top), so the roof wraps over the upper wall like the reference; the wall
    already drawn below base_y shows through as the gable face."""
    keep_below = base_y if skirt else None
    base_y += skirt
    gh += skirt
    slope = gh / half
    bt = bt or max(7, round(2.2 * slope) + 5)  # roof thickness at the front edge
    sp = 7 if slope < 1.2 else 8
    cols = {}
    for xx in range(cx - half, cx + half + 1):
        dx = xx - cx
        t = 1 - abs(dx) / half
        yf = round(base_y - gh * t)
        yb = yf - depth
        cols[xx] = (yf, yb)
        left = dx < 0
        for yy in range(yb, base_y + 1):
            if yy < yf + bt - 3:  # roof slope: shingles run to the front edge
                off = yf + bt - 4 - yy
                c = plane_fn(xx, yy, left, off) if plane_fn else shingle(m, xx, off, left, sp)
            elif yy < yf + bt:  # thick dark eave / soffit under the roof edge
                j = yy - (yf + bt - 3)
                c = (m[0], mix(m[1], m[0], 0.6), mix(m[1], m[0], 0.3))[j]
            else:  # gable wall face
                j = yy - yf - bt
                if keep_below is not None and yy >= keep_below:
                    if yy == keep_below:  # repaint the old wall-top outline
                        px(xx, yy, wall_fn(xx, yy))
                    if j < 2:  # roof shadow on the existing wall
                        darken_px(xx, yy, 0.45)
                    elif j < 4 and not left:
                        darken_px(xx, yy, 0.2)
                    continue
                c = wall_fn(xx, yy)
                if j < 2:
                    c = mix(c, m[0], 0.45)
                elif j < 4 and not left:
                    c = mix(c, m[0], 0.2)
            px(xx, yy, c)
    # ridge running up the screen from the peak
    yf_c, yb_c = cols[cx]
    vline(cx, yb_c, yf_c - yb_c, m[0])
    vline(cx - 1, yb_c + 1, yf_c - yb_c - 1, m[4])
    # silhouette + eave lines, gap-filled for steep slopes
    for xx in range(cx - half, cx + half + 1):
        yf, yb = cols[xx]
        nbs = [cols[n] for n in (xx - 1, xx + 1) if n in cols]
        end_b = max([yb] + [nb - 1 for _, nb in nbs])
        vline(xx, yb, end_b - yb + 1, m[0])
    for xx in (cx - half, cx + half):
        yf, yb = cols[xx]
        vline(xx, yb, base_y - yb + 1, m[0])
    if keep_below is None:
        hline(cx - half, base_y, half * 2 + 1, m[0])
    else:  # outline only where the roof itself reaches the bottom
        for xx in range(cx - half, cx + half + 1):
            if cols[xx][0] + bt > base_y:
                px(xx, base_y, m[0])
    rw = 3 if half >= 50 else 2
    if ridge_cap and not plane_fn:  # flat row of cap tiles down the ridge
        for yy in range(yb_c, yf_c + bt - 3):
            k = (yy - yb_c) % 5
            for ox in range(-rw, rw + 1):
                if k == 0:
                    c = m[1]
                elif ox < 0:
                    c = m[3] if k < 3 else mix(m[3], m[2], 0.5)
                elif ox == 0:
                    c = m[2]
                else:
                    c = m[1] if k < 3 else mix(m[1], m[0], 0.4)
                px(cx + ox, yy, c)
            px(cx - rw - 1, yy, m[0])
            px(cx + rw + 1, yy, m[0])
        px(cx - 1, yb_c + 1, m[4])
    if finial:
        vline(cx, yb_c - 6, 6, finial[1])
        px(cx, yb_c - 7, finial[4])


PITCH = 0.8        # reference roofs: rise ~0.65-0.9 px per px across (~40 deg)
DEPTH_RATIO = 0.9  # ...and the ridge runs back ~0.9 x the half-width


def roof_3q(cx, ground, half, eave_h, wall_top, m, wall_fn, pitch=PITCH, depth=None, **kw):
    """Front-gable roof using the reference's proportions.

    eave_h: height of the side eaves above the ground (reference: ~40-50px).
    The roof wraps over any wall above that line. Returns a RoofInfo with the
    front apex y, back ridge-top y and face_half(y) = half-width of the
    visible gable face at row y (for placing windows/ornaments)."""
    base = ground - eave_h
    rise = round(half * pitch)
    depth = round(half * DEPTH_RATIO) if depth is None else depth
    skirt = max(0, base - wall_top)
    gable_3q(cx, base - skirt, half, rise - skirt, depth, m, wall_fn, skirt=skirt, **kw)
    apex = base - rise
    bt = kw.get("bt") or max(7, round(2.2 * pitch) + 5)

    class RoofInfo:
        pass
    info = RoofInfo()
    info.apex, info.top, info.base, info.m = apex, apex - depth, base, m

    def plane(xx):  # (back edge y, front eave y) of the roof at column xx
        t = 1 - abs(xx - cx) / half
        yf = round(base - rise * t)
        return yf - depth, yf
    info.plane = plane
    info.face_half = lambda y: (y - apex) / pitch - bt / pitch
    return info


def spire(cx, base_y, half, h, m, finial=None):
    """Pyramid roof seen from above-front: a big front face plus two
    narrow side faces, lit on the left."""
    tip = (cx, base_y - h)
    fl, fr = (cx - half + 6, base_y), (cx + half - 6, base_y)
    bl, br = (cx - half, base_y - 6), (cx + half, base_y - 6)

    def courses(lo, mid, hi):
        return lambda x, y: hi if (base_y - y) % 4 == 3 else (lo if (base_y - y) % 4 == 0 else mid)
    fill_poly_tex([tip, bl, fl], courses(m[2], m[3], m[4]))
    fill_poly_tex([tip, fr, br], courses(m[0], m[1], m[1]))
    fill_poly_tex([tip, fl, fr], courses(m[1], m[2], m[3]))
    for a, b in ((tip, bl), (bl, fl), (fl, fr), (fr, br), (br, tip)):
        d.line([a, b], fill=m[0])
    d.line([tip, fl], fill=m[4])
    d.line([tip, fr], fill=m[1])
    hline(fl[0], base_y, fr[0] - fl[0] + 1, m[0])
    if finial:
        vline(cx, tip[1] - 6, 6, finial[1])
        px(cx, tip[1] - 7, finial[4])


def ornament(cx, cy, kind, m=MUSTARD):
    """A single large, bold decoration for a gable face (about 16px)."""
    if kind == "wreath":
        for yy in range(cy - 8, cy + 9):
            for xx in range(cx - 8, cx + 9):
                dist = math.hypot(xx - cx, yy - cy)
                if 4.5 <= dist <= 8:
                    if dist > 7.2 or dist < 5.3:
                        c = LEAF[0]
                    else:
                        n = (xx * 7 + yy * 11) % 9
                        c = (LEAF[3] if yy < cy else LEAF[2]) if n > 2 else (LEAF[1] if n else m[3])
                        if n == 0 and (xx + yy) % 2:
                            c = m[2]                                 # berries
                    px(xx, yy, c)
        bow = ["0..0...0..0", "033300033330", ".02230322320", "..0220220...", "...02.20....", "..022..220..", "..00....00.."]
        for r, row in enumerate(bow):
            for k, ch in enumerate(row):
                if ch != ".":
                    px(cx - 5 + k, cy + 5 + r, m[int(ch)])
    elif kind == "star":
        pts = []
        for i in range(10):
            r = 8 if i % 2 == 0 else 3.4
            ang = math.radians(-90 + i * 36)
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        fill_poly_tex(pts, lambda x, y: m[3] if x < cx else (m[2] if y < cy + 2 else m[1]))
        d.polygon(pts, outline=m[0])
        d.line([(cx, cy - 7), (cx, cy + 3)], fill=m[1])
        px(cx - 2, cy - 2, m[4])
        px(cx - 1, cy - 4, m[4])
    elif kind == "moon":
        for yy in range(cy - 8, cy + 9):
            for xx in range(cx - 8, cx + 9):
                dd = math.hypot(xx - cx, yy - cy)
                bite = math.hypot(xx - cx - 4, yy - cy + 2)
                if dd <= 8 and bite > 6:
                    edge = dd > 7 or bite < 7
                    px(xx, yy, m[0] if edge else (m[4] if xx < cx - 4 and yy < cy else (m[3] if xx < cx - 1 else m[2])))


def dormer(cx, base_y, roof_m, wall_m, w=18, frame=WHITE):
    fx, fy, fh = cx - w // 2, base_y - 14, 14
    overlay(fx + w, fy + 4, 4, fh - 2, (40, 20, 50, 70))
    rect(fx, fy, w, fh, wall_m[2])
    box(fx, fy, w, fh, wall_m[0])
    window(fx + 4, fy + 3, w - 8, 10, frame)
    hline(fx - 1, base_y, w + 2, roof_m[0])
    gable_3q(cx, fy + 1, w // 2 + 3, 9, 5, roof_m, pat_planks(wall_m), bt=3)


def crate(x, y, m=WOOD):
    """Crate with its lid visible (top face) above the front face."""
    rect(x, y, 14, 5, m[3])
    hline(x, y + 2, 14, m[2])
    hline(x + 1, y + 1, 12, m[4])
    rect(x, y + 5, 14, 11, m[2])
    hline(x, y + 5, 14, m[4])
    for k in range(9):
        px(x + 2 + k, y + 6 + k, m[1])
    box(x + 1, y + 6, 12, 9, m[1])
    box(x, y, 14, 16, m[0])
    hline(x, y + 4, 14, m[1])


def barrel(x, y, m=WOOD):
    rect(x, y + 3, 12, 13, m[2])
    vline(x + 2, y + 3, 13, m[3])
    vline(x + 9, y + 3, 13, m[1])
    hline(x, y + 6, 12, STONE[1])
    hline(x, y + 12, 12, STONE[1])
    d.ellipse([x, y, x + 11, y + 5], fill=m[3], outline=m[0])
    d.ellipse([x + 2, y + 1, x + 9, y + 4], fill=m[2])
    d.rounded_rectangle([x, y, x + 11, y + 15], radius=2, outline=m[0])


def house(x, ground, w, roof_h, wall_h, roof_m, wall_tex, wall_m, overhang=4, taper=16):
    """Hip-roofed block standing on `ground`. Returns (roof_top_y, wall_top_y)."""
    y = ground - wall_h - roof_h
    wy = y + roof_h - 2
    wall_tex(x, wy, w, wall_h + 2, wall_m)
    box(x, wy, w, wall_h + 2, wall_m[0])
    shade_right(x, wy, w, wall_h + 2, wall_m, 3)
    roof(x - overhang, y, w + overhang * 2, roof_h, roof_m, taper=taper)
    overlay(x, y + roof_h, w, 3, blend(wall_m[0], 150))  # deep eave shadow
    overlay(x, y + roof_h + 3, w, 3, blend(wall_m[0], 70))
    foundation(x, ground - 4, w)
    return y, y + roof_h


def bread_items(gx, gy, gw):
    for bx in range(gx + 1, gx + gw - 5, 7):
        d.ellipse([bx, gy, bx + 5, gy + 3], fill=THATCH[3], outline=WOOD[1])
        px(bx + 2, gy + 1, THATCH[4])
    hline(gx, gy + 4, gw, WOOD[2])


def book_items(gx, gy, gw):
    cols = (PLUM, TEAL, BRICK, MUSTARD, NAVY)
    for i, bx in enumerate(range(gx + 1, gx + gw - 1, 2)):
        h = 3 + (i * 7) % 3
        rect(bx, gy + 4 - h, 2, h, cols[i % 5][2])
    hline(gx, gy + 4, gw, WOOD[1])


def clock(ccx, ccy, rr=10):
    for yy in range(ccy - rr - 1, ccy + rr + 2):
        for xx in range(ccx - rr - 1, ccx + rr + 2):
            dist = math.hypot(xx - ccx, yy - ccy)
            if dist <= rr + 0.5:
                c = MUSTARD[0] if dist > rr - 0.7 else (MUSTARD[2] if dist > rr - 2 else CREAM[3])
                px(xx, yy, c)
    for a in range(12):
        ang = a * math.pi / 6
        px(int(round(ccx + math.cos(ang) * (rr - 3))), int(round(ccy + math.sin(ang) * (rr - 3))), SLATE[1])
    vline(ccx, ccy - 6, 7, SLATE[0])
    hline(ccx, ccy, 5, SLATE[0])
    px(ccx, ccy, MUSTARD[1])


def save_sheet(name, h, w=W):
    """name.png = sprites only (no ground shadows, ready for a game map);
    name_shadows.png = the ground-shadow layer; name_preview.png = both, 2x."""
    sheet = img.crop((0, 0, w, h))
    shadows = SHADOW.crop((0, 0, w, h))
    sheet.save(f"{name}.png")
    shadows.save(f"{name}_shadows.png")
    preview = shadows.copy()
    preview.alpha_composite(sheet)
    preview.resize((w * 2, h * 2), Image.NEAREST).save(f"{name}_preview.png")
    print("saved", sheet.size)
