"""Draws the original town-buildings sprite sheet (original_buildings.png).

Style rules: 16px grid, 3/4 top-down view, coloured (non-black) outlines,
5-step hue-shifted ramps per material, light from the top-left.
"""
from pixelkit import *  # noqa: F401,F403
import pixelkit as pk

# ================================================================ buildings
# Roofs take ~50-60% of each building's height: in 3/4 top-down view you
# look down onto the roof, so it reads larger than the wall below it.
G1, G2 = 224, 424

def HOUSE_GLASS(xx, yy, cx, cy):
    g = pk.HOUSEGLASS if hasattr(pk, "HOUSEGLASS") else GLASS
    if (xx - cx) + (yy - cy) in (-3, -2):
        return g[4]
    return g[3] if yy > cy else g[2]


# --- 1. Bakery: two storeys under one big front gable, shopfront --------
x, w, G = 16, 112, G1
cast_shadow(x, G, w, 160)
wy = G - 76
tex_stucco(x, wy, w, 76, CREAM)
box(x, wy, w, 76, CREAM[0])
shade_right(x, wy, w, 76, CREAM, 3)
foundation(x, G - 4, w)
cx = x + w // 2
r = roof_3q(cx, G, w // 2 + 6, 52, wy, TEAL, pat_stucco(CREAM), finial=MUSTARD)
chimney_on(r, x + w - 28, 10, 16)
window(cx - 6, G - 84, 12, 10, WHITE)
window(cx - 26, G - 70, 18, 14, WHITE, curtains=PINK, header=WOOD)
window(cx + 8, G - 70, 18, 14, WHITE, curtains=PINK, header=WOOD)
text_board(cx, wy + 29, "BAKERY", board=CREAM, ink=TEAL[0])
awning(x + 6, wy + 40, 34, PINK, WHITE)
awning(x + 74, wy + 40, 32, PINK, WHITE)
window(x + 8, wy + 50, 30, 18, WHITE, box_flowers=PINK, items=bread_items)
window(x + 76, wy + 50, 28, 18, WHITE, box_flowers=PINK, items=bread_items)
door(x + 49, wy + 46, 16, 30, TEAL, trim=WHITE)
wall_lamp(x + 68, wy + 50)
crack(x + 14, wy + 34, CREAM, 4)
grime(x, G, w)
sack(x + w + 3, G - 14)
sack(x + w + 15, G - 14)
sack(x + w + 9, G - 22)

# --- 2. Library: one big stone gable hall + clock tower at its side ----
x, w, G = 160, 144, G1
cast_shadow(x, G, w, 170)
tx, tw, ty = x + 2, 40, G - 128                   # tower (behind the hall roof)
tex_stone(tx, ty, tw, G - ty, STONE)
box(tx, ty, tw, G - ty, STONE[0])
shade_right(tx, ty, tw, G - ty, STONE, 4)
rect(tx - 3, ty - 4, tw + 6, 5, STONE[3])          # cornice
hline(tx - 3, ty - 4, tw + 6, STONE[4])
box(tx - 3, ty - 4, tw + 6, 5, STONE[0])
spire(tx + tw // 2, ty - 4, 26, 46, SLATE, finial=MUSTARD)
clock(tx + tw // 2, ty + 18)
arched_window(tx + tw // 2 - 6, ty + 36, 12, 22, STONE)
arched_window(tx + tw // 2 - 5, G - 52, 10, 26, STONE)
book_items(tx + tw // 2 - 3, G - 32, 6)
hx0, hw = x + 36, 108                              # the hall
cx = hx0 + hw // 2
wy = G - 80
tex_stone(hx0, wy, hw, 80, STONE)
box(hx0, wy, hw, 80, STONE[0])
shade_right(hx0, wy, hw, 80, STONE, 3)
overlay(hx0, wy, 3, 80, (40, 20, 50, 70))          # tower shadow edge
foundation(x, G - 4, w)
r = roof_3q(cx, G, hw // 2 + 6, 50, wy, SLATE, pat_stone(STONE), finial=MUSTARD)
rcy = G - 72                                       # big rose window
for yy in range(rcy - 8, rcy + 9):
    for xx in range(cx - 8, cx + 9):
        dist = math.hypot(xx - cx, yy - rcy)
        if dist <= 8:
            ang = math.atan2(yy - rcy, xx - cx)
            if dist > 7:
                c = STONE[0]
            elif dist > 5.6:
                c = STONE[3]
            elif dist < 1.5 or round(ang / (math.pi / 4) * 100) % 100 in range(-12, 13):
                c = STONE[3]                       # tracery spokes
            else:
                c = (PLUM[3], MUSTARD[3], TEAL[3], PLUM[2])[int((ang + math.pi) / (math.pi / 2)) % 4]
            px(xx, yy, c)
px(cx - 3, rcy - 4, (255, 250, 230, 255))
text_board(cx, G - 56, "LIBRARY", board=CREAM, ink=PLUM[1])
for wx in (cx - 40, cx - 24, cx + 14, cx + 30):
    arched_window(wx, G - 42, 10, 30, STONE)
    book_items(wx + 2, G - 18, 6)
door(cx - 12, G - 34, 12, 34, PLUM, arch=True, trim=STONE)
door(cx, G - 34, 12, 34, PLUM, arch=True)
wall_lamp(cx - 18, G - 38)
wall_lamp(cx + 13, G - 38)
ivy(x + 3, G, 40, 10)
ivy(hx0 + hw - 16, G, 32, 12)
grime(x, G, w)
bush(x - 8, G - 12, 16, 12, SAGE, MUSTARD)

# --- 3. Forge: long barn roof receding up-screen, lean-to, woodpile -----
x, w, G = 336, 96, G1
wy = G - 64
cast_shadow(x, G, w + 40, 150)
tex_planks(x, wy, w, 26, WOOD)
tex_stone(x, wy + 26, w, 38, STONE)
hline(x, wy + 26, w, WOOD[0])
for bx in range(x, x + w, 24):
    rect(bx, wy, 3, 26, WOOD[1])
    vline(bx, wy, 26, WOOD[3])
box(x, wy, w, 64, WOOD[0])
shade_right(x, wy, w, 64, WOOD, 3)
foundation(x, G - 4, w)
lean_to(x + w, wy + 8, 40, 12, 8, G, RUST)
woodpile(x + w + 2, G - 1, 32, 3)
# chimney rises through the lit left slope; drawn first so the slope's
# shingles overlap its base along the roof line
r = roof_3q(x + w // 2, G, w // 2 + 8, 50, wy, RUST, pat_batten(WOOD), finial=STONE)
ct = chimney_on(r, x + 22, 14, 22, STONE, glow=True)
soft_circle(x + 29, ct - 6, 5, (200, 190, 210, 150))
soft_circle(x + 35, ct - 16, 7, (200, 190, 210, 110))
soft_circle(x + 43, ct - 28, 9, (200, 190, 210, 70))
hx0, hy0 = x + w // 2 - 9, wy - 14
rect(hx0, hy0, 18, 22, WOOD[1])
for k in range(0, 18, 3):
    vline(hx0 + k, hy0, 22, WOOD[2])
vline(hx0 + 9, hy0, 22, WOOD[0])
for k in range(9):
    px(hx0 + k, hy0 + 2 + k * 2, WOOD[3])
    px(hx0 + 17 - k, hy0 + 2 + k * 2, WOOD[3])
box(hx0, hy0, 18, 22, WOOD[0])
rect(x + w // 2 - 2, hy0 - 8, 4, 5, WOOD[2])
box(x + w // 2 - 2, hy0 - 8, 4, 5, WOOD[0])
vline(x + w // 2, hy0 - 3, 4, STONE[0])
window(x + w // 2 - 32, wy + 8, 16, 13, WOOD, header=WOOD)
window(x + w // 2 + 16, wy + 8, 16, 13, WOOD, header=WOOD)
dx, dyy, dw, dh = x + 33, wy + 28, 30, 36
rect(dx, dyy, dw, dh, hx("1e0a0c"))
hcx, hcy = dx + dw // 2, dyy + dh - 6
for yy in range(dyy + 1, dyy + dh):
    for xx in range(dx + 1, dx + dw - 1):
        dist = math.hypot((xx - hcx) * 0.8, yy - hcy) + ((xx + yy) % 2) * 1.5
        c = (FIRE[4] if dist < 5 else FIRE[3] if dist < 9 else FIRE[2] if dist < 15
             else FIRE[1] if dist < 23 else FIRE[0] if dist < 31 else None)
        if c:
            px(xx, yy, c)
rect(hcx - 9, dyy + dh - 16, 14, 3, hx("1e0a0c"))
rect(hcx - 5, dyy + dh - 13, 6, 4, hx("1e0a0c"))
rect(hcx - 8, dyy + dh - 9, 12, 2, hx("1e0a0c"))
hline(hcx - 9, dyy + dh - 16, 14, FIRE[2])
box(dx, dyy, dw, dh, WOOD[0])
rect(dx - 3, dyy - 4, dw + 6, 5, WOOD[2])
hline(dx - 3, dyy - 4, dw + 6, WOOD[3])
box(dx - 3, dyy - 4, dw + 6, 5, WOOD[0])
for k, (inset, a) in enumerate(((0, 50), (4, 60), (8, 70))):
    overlay(dx - 6 + inset, dyy + dh + k * 2, dw + 12 - inset * 2, 2, blend(FIRE[3], a))
hanging_sign(x, wy + 30, "FORGE", board=WOOD, ink=hx("2a1010"), side=1)
barrel(x + w - 26, G - 16)
grime(x, G, w)
lamp_post(480, G1)

# --- 4. Greenhouse florist: tall glass hip roof, receding glass porch ---
x, w, G = 16, 112, G2
RH = 56
y, wy = G - 58 - RH, G - 58
cast_shadow(x, G, w, 114)


roof_3q(x + w // 2, G, w // 2 + 6, 58, wy, WHITE, pat_glass, plane_fn=glass_plane, bt=4, depth=44)
rect(x, wy, w, 40, GHGLASS[1])
pi = 2
while pi < w - 10:
    pw = random.choice((10, 12, 14))
    ph = random.choice((14, 18, 24))
    bush(x + pi, wy + 38 - ph, min(pw, w - pi - 2), ph, random.choice((LEAF, SAGE)))
    pi += pw - 2
overlay(x, wy, w, 40, blend(GHGLASS[3], 90))
for i in range(0, w + 1, 14):
    vline(min(x + i, x + w - 1), wy, 40, WHITE[2])
hline(x, wy + 20, w, WHITE[2])
tex_planks(x, wy + 40, w, 18, SAGE)
box(x, wy, w, 58, WHITE[0])
shade_right(x, wy, w, 58, WHITE, 3)
foundation(x, G - 4, w)
gable_3q(x + w // 2, wy + 22, 16, 14, 8, WHITE, pat_glass, bt=3)  # glass porch
door(x + w // 2 - 9, wy + 26, 18, 32, SAGE, trim=WHITE)
text_board(x + w // 2, wy + 2, "FLORIST", board=WHITE, ink=LEAF[1])
for hx_ in (x + 14, x + w - 22):
    vline(hx_ + 4, wy, 6, WOOD[0])
    d.ellipse([hx_, wy + 6, hx_ + 8, wy + 12], fill=WOOD[2], outline=WOOD[0])
    bush(hx_ - 2, wy + 2, 12, 8, LEAF, PINK)
    for k in range(4):
        px(hx_ + 1 + k * 2, wy + 12 + k % 2 * 2, LEAF[2])
for px_, col in ((x + 6, PINK), (x + 28, MUSTARD), (x + w - 44, PLUM), (x + w - 22, PINK)):
    rect(px_, G - 8, 16, 8, BRICK[2])
    d.ellipse([px_, G - 10, px_ + 15, G - 6], fill=BRICK[3], outline=BRICK[0])
    box(px_, G - 8, 16, 8, BRICK[0])
    bush(px_, G - 19, 16, 11, LEAF, col)
crate(x + w + 4, G - 16)
bush(x + w + 4, G - 24, 14, 9, LEAF, MUSTARD)

# --- 5. Thatched cottage: thatch front gable, timber frame, outside chimney
STRAW = [mix(c, WOOD[2], 0.3) for c in THATCH[:4]] + [THATCH[4]]


def thatch_plane(xx, yy, left, off):
    """Straw thatch on a slope: shaggy layered courses with ragged lower
    edges and dense straw streaks running down the fall line."""
    m = STRAW
    rag = (xx * 5 + (off // 10) * 3) % 3            # ragged course edge
    k = (off + rag) % 10
    if k == 0:
        return m[0]
    if k == 1:
        return mix(m[0], m[1], 0.5)
    h = (xx * 37 + ((off + rag) // 10) * 11) % 9
    c = m[2] if h < 4 else (m[3] if h < 7 else m[1])
    if (xx * 3 + (off // 3) * 5) % 4 == 0:
        c = mix(c, m[1], 0.6)                         # straw streak
    elif (xx * 11 + off) % 7 == 0:
        c = mix(c, m[4], 0.5)                         # lit straw
    if k >= 8:
        c = mix(c, m[4], 0.25)                        # course lip catches light
    return c if left else mix(c, m[0], 0.32)


def thatch_ridge(r, cx):
    """Thick block-cut ridge running back from the apex, with crossed rods."""
    m = STRAW
    for yy in range(r.top, r.apex + 4):
        for ox in range(-5, 6):
            c = m[3] if ox < 0 else m[2] if ox == 0 else m[1]
            if ox in (-5, 5):
                c = m[0]
            elif ((yy - r.top) + ox) % 8 == 0 or ((yy - r.top) - ox) % 8 == 0:
                c = WOOD[1]                            # crossed liggers
            px(cx + ox, yy, c)
    for ox in range(-5, 6):                            # scalloped front end
        px(cx + ox, r.apex + 4 + (abs(ox) < 3), m[0])


x, w, G = 160, 96, G2
wy = G - 64
cx = x + w // 2
BEAMS = (x, x + 30, x + 63, x + w - 3)


def timber(xx, yy):
    if any(b <= xx < b + 3 for b in BEAMS) or G - 41 <= yy < G - 38:
        return WOOD[2] if (xx in BEAMS or yy == G - 41) else WOOD[1]
    return pat_stucco(CREAM)(xx, yy)


cast_shadow(x, G, w + 12, 150)
for yy in range(wy, G):
    for xx in range(x, x + w):
        px(xx, yy, timber(xx, yy))
for k in range(27):                               # diagonal braces
    for o in (0, 1):
        px(x + 3 + k, G - 41 + 1 - k * 22 // 27 + o, WOOD[1])
        px(x + 66 + k, G - 62 + k * 22 // 27 + o, WOOD[1])
wear(x, wy, w, 64, CREAM, 50)
box(x, wy, w, 64, WOOD[0])
shade_right(x, wy, w, 64, CREAM, 3)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 46, wy, STRAW, timber, plane_fn=thatch_plane, bt=10)
thatch_ridge(r, cx)
cxw, cyw = cx, G - 60                             # round attic window
for yy in range(cyw - 9, cyw + 10):
    for xx in range(cxw - 9, cxw + 10):
        dist = math.hypot(xx - cxw, yy - cyw)
        if dist <= 9:
            c = WOOD[0] if dist > 8 else (WOOD[2] if dist > 6.5 else HOUSE_GLASS(xx, yy, cxw, cyw))
            if dist <= 6.5 and (xx == cxw or yy == cyw):
                c = WOOD[2]
            px(xx, yy, c)
chx = x + w - 2
ct = stack(chx, r.plane(chx + 6)[0] - 16, G, 12, 18, G - 44)
soft_circle(chx + 7, ct - 7, 4, (200, 190, 210, 120))
soft_circle(chx + 11, ct - 15, 6, (200, 190, 210, 70))
door(cx - 8, G - 30, 16, 30, LEAF, arch=True, trim=WOOD)
window(x + 10, G - 28, 14, 14, WOOD, box_flowers=MUSTARD, curtains=CREAM)
window(x + 70, G - 28, 14, 14, WOOD, box_flowers=PINK, curtains=CREAM)
wall_lamp(cx + 12, G - 26)
ivy(x + 1, G, 36, 10, flowers=PINK)
grime(x, G, w)

# --- 6. Post office: brick, one big gable roof, banner, canopy ----------
x, w, G = 288, 128, G2
cast_shadow(x, G, w, 170)
wy = G - 84
tex_brick(x, wy, w, 84, BRICK)
box(x, wy, w, 84, BRICK[0])
shade_right(x, wy, w, 84, BRICK, 3)
foundation(x, G - 4, w)
r = roof_3q(x + w // 2, G, w // 2 + 6, 50, wy, MUSTARD, pat_brick(BRICK), finial=NAVY)
chimney_on(r, x + w - 30, 10, 16)
arched_window(x + w // 2 - 6, G - 94, 12, 14, WHITE)
for wx in (x + w // 2 - 24, x + w // 2 + 6):
    window(wx, G - 74, 18, 16, WHITE, curtains=CREAM, header=STONE)
rect(x + 18, wy + 30, w - 36, 12, NAVY[2])
hline(x + 18, wy + 31, w - 36, NAVY[3])
box(x + 18, wy + 30, w - 36, 12, NAVY[0])
label = "POST OFFICE"
pixel_text(x + w // 2 - len(label) * 2 + 1, wy + 34, label, CREAM[4], shadow=NAVY[0])
window(x + 12, wy + 52, 24, 20, WHITE, shutters=NAVY, header=STONE)
window(x + w - 36, wy + 52, 24, 20, WHITE, shutters=NAVY, header=STONE)
door(x + w // 2 - 12, wy + 52, 12, 32, NAVY, trim=STONE)
door(x + w // 2, wy + 52, 12, 32, NAVY)
# canopy: top surface visible, front edge below it
cy0 = wy + 44
rect(x + w // 2 - 19, cy0, 38, 5, NAVY[3])
hline(x + w // 2 - 19, cy0 + 2, 38, NAVY[2])
rect(x + w // 2 - 20, cy0 + 5, 40, 3, NAVY[1])
box(x + w // 2 - 20, cy0, 40, 8, NAVY[0])
for bx in (x + w // 2 - 16, x + w // 2 + 14):
    for k in range(4):
        px(bx + (k if bx > x + w // 2 else -k + 2), cy0 + 8 + k, NAVY[0])
overlay(x + w // 2 - 16, cy0 + 8, 32, 2, (30, 10, 30, 90))
wall_lamp(x + w // 2 - 24, wy + 56)
wall_lamp(x + w // 2 + 19, wy + 56)
grime(x, G, w)
crack(x + 6, wy + 60, BRICK, 5)
# mailbox: rounded lid seen from above, front face with slot
mx, my = x + w + 8, G - 24
rect(mx, my + 4, 14, 12, NAVY[2])
vline(mx + 1, my + 4, 12, NAVY[3])
d.ellipse([mx, my, mx + 13, my + 7], fill=NAVY[3], outline=NAVY[0])
hline(mx + 3, my + 2, 6, NAVY[4])
rect(mx + 3, my + 9, 8, 2, NAVY[0])
box(mx, my + 4, 14, 12, NAVY[0])
rect(mx + 5, my + 16, 4, 8, NAVY[1])
box(mx + 5, my + 16, 4, 8, NAVY[0])
ground_shadow(mx - 1, G, 18)

# --- bench (seat top visible) + crate -----------------------------------
bx, by = 456, G2 - 24
ground_shadow(bx, G2, 42)
for lx in (bx + 3, bx + 34):
    rect(lx, by - 1, 3, 25, NAVY[1])
    vline(lx, by - 1, 25, NAVY[0])
    px(lx + 1, by - 1, NAVY[3])
for r in range(2):  # backrest slats
    rect(bx, by + r * 4, 40, 3, WOOD[3])
    hline(bx, by + r * 4 + 2, 40, WOOD[1])
    box(bx, by + r * 4, 40, 3, WOOD[0])
rect(bx - 1, by + 9, 42, 6, WOOD[3])  # seat, seen from above
for k in range(0, 6, 2):
    hline(bx - 1, by + 9 + k, 42, WOOD[4] if k == 0 else WOOD[2])
rect(bx - 1, by + 15, 42, 2, WOOD[1])
box(bx - 1, by + 9, 42, 8, WOOD[0])
crate(440, G2 - 16)

save_sheet("original_buildings", 432)
