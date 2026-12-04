"""Second original houses sheet (original_houses2.png): brick manor, seaside
cottage, Tudor house, tall narrow house, A-frame cabin, gardener's cottage,
garden shed. Same rules as the other sheets: 3/4 top-down, reference-style
front gables (pitch ~0.8, long ridge), coloured outlines, light top-left."""
from housekit import *  # noqa: F401,F403
import pixelkit as pk

random.seed(42)

ROSE = ramp("5a2836", "c87890", "e09aac", "f2bcc8", "ffe0e6")     # stucco
LEMON = ramp("5a4a1a", "c8a83e", "e2c862", "f2e08a", "fff4c0")    # clapboard
OLIVE = ramp("1e2414", "4a5a2a", "66783a", "8a9c4e", "bccc78")    # roof
REDBRICK = ramp("3a1418", "8a3a30", "a8503c", "c66e50", "e09a78")
CHAR = ramp("181826", "3e3e56", "56566e", "76768e", "a8a8be")     # dark slate roof
CABBAGE = ramp("1a3014", "3e6a2a", "5e9a3a", "8cc458", "c8e890")


def wall(x, y, w, h, tex, m, outline=None):
    tex(x, y, w, h, m)
    box(x, y, w, h, (outline or m)[0])
    shade_right(x, y, w, h, m, 3)


def columns(xs, top, ground, m=WHITE):
    for cx_ in xs:
        rect(cx_ - 1, top, 6, 2, m[3]); box(cx_ - 1, top, 6, 2, m[0])           # capital
        rect(cx_, top + 2, 4, ground - top - 4, m[2])
        vline(cx_, top + 2, ground - top - 4, m[4])
        vline(cx_ + 3, top + 2, ground - top - 4, m[1])
        box(cx_, top + 2, 4, ground - top - 4, m[0])
        rect(cx_ - 1, ground - 3, 6, 3, m[3]); box(cx_ - 1, ground - 3, 6, 3, m[0])  # base


def steps(cx, ground, w, m=STONE, n=2):
    for k in range(n):
        sw = w + k * 4
        rect(cx - sw // 2, ground + k * 3, sw, 3, m[3 - k])
        hline(cx - sw // 2, ground + k * 3, sw, m[4])
        box(cx - sw // 2, ground + k * 3, sw, 3, m[0])


def veg_bed(x, ground, w, rows=2):
    """Raised vegetable bed seen from above: plank edge, soil, cabbages."""
    h = rows * 6 + 4
    y = ground - h
    rect(x, y, w, h, (74, 46, 32, 255))
    for r in range(rows):
        for k in range(x + 4, x + w - 4, 7):
            cy = y + 4 + r * 6
            for ox, oy, c in ((0, 0, CABBAGE[2]), (1, 0, CABBAGE[3]), (-1, 0, CABBAGE[2]), (0, -1, CABBAGE[3]),
                              (0, 1, CABBAGE[1]), (1, 1, CABBAGE[1]), (-1, -1, CABBAGE[4]), (2, 0, CABBAGE[1])):
                px(k + ox, cy + oy, c)
    box(x, y, w, h, WOOD[0])
    hline(x + 1, y + 1, w - 2, WOOD[3])
    rect(x, ground - 3, w, 3, WOOD[1]); box(x, ground - 3, w, 3, WOOD[0])


G1, G2 = 224, 416

# --- 1. Brick manor: symmetrical, columned entry, chimneys both sides ---
x, w, G = 16, 144, G1
cx = x + w // 2
cast_shadow(x, G, w, 190)
wy = G - 86
wall(x, wy, w, 86, tex_brick, REDBRICK)
for qx in (x, x + w - 5):                               # stone quoins
    for k in range(wy, G - 4, 8):
        rect(qx, k, 5 if (k // 8) % 2 else 4, 4, STONE[3])
        box(qx, k, 5 if (k // 8) % 2 else 4, 4, STONE[1])
hline(x, G - 46, w, STONE[3]); hline(x, G - 45, w, STONE[1])  # string course
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 56, wy, CHAR, pat_brick(REDBRICK), finial=MUSTARD)
chimney_on(r, x + 14, 12, 18, REDBRICK)
chimney_on(r, x + w - 26, 12, 18, REDBRICK)
window(cx - 7, G - 104, 14, 12, WHITE)
for wx in (cx - 30, cx + 12):
    window(wx, G - 82, 18, 18, WHITE, curtains=CREAM, header=STONE, shutters=NAVY)
for wx in (x + 12, x + 34, x + w - 52, x + w - 30):
    window(wx, G - 36, 18, 20, WHITE, curtains=CREAM, header=STONE, box_flowers=PINK)
door(cx - 9, G - 34, 18, 34, NAVY, trim=WHITE, glass=True)
gable_3q(cx, G - 40, 20, 14, 8, CHAR, pat_stucco(CREAM), finial=None)   # portico
columns((cx - 18, cx + 14), G - 38, G)
steps(cx, G, 30)
wall_lamp(cx - 24, G - 30)
wall_lamp(cx + 19, G - 30)
bush(x - 6, G - 12, 16, 12, LEAF, None)
bush(x + w - 10, G - 12, 16, 12, LEAF, None)
grime(x, G, w)

# --- 2. Seaside cottage: white clapboard, navy roof, porthole ----------
x, w, G = 192, 88, G1
cx = x + w // 2
cast_shadow(x, G, w, 140)
wy = G - 60
wall(x, wy, w, 60, tex_clapboard, WHITE)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 40, wy, NAVY, pat_clapboard(WHITE), finial=MUSTARD)
chimney_on(r, x + 12, 10, 14, STONE, tex=tex_stone)
for yy in range(G - 70, G - 51):                        # brass porthole
    for xx in range(cx - 9, cx + 10):
        dd = math.hypot(xx - cx, yy - (G - 61))
        if dd <= 9:
            c = MUSTARD[0] if dd > 8 else (MUSTARD[3] if dd > 6 and xx + yy < cx + G - 61 else
                                          MUSTARD[2] if dd > 6 else
                                          (HOUSEGLASS[4] if (xx - cx) + (yy - G + 61) in (-4, -3) else
                                           HOUSEGLASS[3] if yy > G - 61 else HOUSEGLASS[2]))
            px(xx, yy, c)
for k in range(-6, 7, 6):                               # bolts
    px(cx + k, G - 70, MUSTARD[4])
door(cx - 8, G - 32, 16, 32, MUSTARD, trim=NAVY, glass=True)
window(x + 10, G - 34, 18, 16, NAVY, box_flowers=PINK)
window(x + w - 28, G - 34, 18, 16, NAVY, box_flowers=PINK)
awning(x + 8, G - 42, 22, NAVY, WHITE)
awning(x + w - 30, G - 42, 22, NAVY, WHITE)
# lifebuoy by the door
lx, ly = cx + 14, G - 28
for yy in range(ly - 5, ly + 6):
    for xx in range(lx - 5, lx + 6):
        dd = math.hypot(xx - lx, yy - ly)
        if 2.5 < dd <= 5:
            seg = int((math.atan2(yy - ly, xx - lx) + math.pi) / (math.pi / 2)) % 2
            px(xx, yy, NAVY[0] if dd > 4.4 else (BERRY[3] if seg else WHITE[3]))
picket_fence(x - 6, G + 8, 30)
picket_fence(x + w - 22, G + 8, 30)
grime(x, G, w)

# --- 3. Tudor house: stone ground floor, jettied timber upper floor ----
x, w, G = 308, 124, G1
cx = x + w // 2
cast_shadow(x - 2, G, w + 4, 180)
BEAMS = [x - 2, x + 18, x + 40, x + 60, x + 82, x + 102, x + w - 1]


def tudor(xx, yy):
    if any(b <= xx < b + 3 for b in BEAMS) or yy % 34 in (0, 1, 2):
        return WOOD[1] if (xx in BEAMS or yy % 34 == 0) else WOOD[0]
    return pat_stucco(CREAM)(xx, yy)


wall(x, G - 40, w, 40, tex_stone, STONE)
uy = G - 92
for yy in range(uy, G - 40):                            # upper floor, 2px wider each side
    for xx in range(x - 2, x + w + 2):
        px(xx, yy, tudor(xx, yy))
for k in range(18):                                     # cross braces in end panels
    for (bx, sgn) in ((x + 1, 1), (x + w - 4, -1)):
        px(bx + sgn * k, G - 42 - k, WOOD[0])
        px(bx + sgn * k + sgn, G - 42 - k, WOOD[1])
box(x - 2, uy, w + 4, 52, WOOD[0])
shade_right(x - 2, uy, w + 4, 52, CREAM, 3)
rect(x - 3, G - 41, w + 6, 3, WOOD[1]); hline(x - 3, G - 41, w + 6, WOOD[3]); box(x - 3, G - 41, w + 6, 3, WOOD[0])
overlay(x, G - 38, w, 3, (40, 20, 50, 110))             # jetty shadow
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 8, 58, uy, SHAKE, tudor, pitch=0.9, finial=WOOD)
chimney_on(r, x + w - 30, 12, 20, BRICK)
window(cx - 8, G - 112, 16, 14, WOOD, curtains=PINK)
for wx in (x + 24, x + 64, x + 86):
    window(wx, G - 82, 14, 18, WOOD, curtains=CREAM)
bay_window(x + 10, G - 34, 34, 22, STONE, SHAKE, frame=WOOD)
door(x + 62, G - 34, 16, 34, OLIVE, arch=True, trim=STONE)
window(x + 88, G - 30, 22, 16, WOOD, box_flowers=PINK, curtains=CREAM)
wall_lamp(x + 82, G - 30)
ivy(x + 1, G, 30, 10, flowers=PINK)
grime(x, G, w)
bush(x + w + 2, G - 14, 18, 14, LEAF, MUSTARD)

# ======================================================== row 2
# --- 4. Tall narrow house: three storeys, rose stucco, balcony ---------
x, w, G = 18, 64, G2
cx = x + w // 2
cast_shadow(x, G, w, 170)
wy = G - 104
wall(x, wy, w, 104, tex_stucco, ROSE)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 80, wy, OLIVE, pat_stucco(ROSE), pitch=1.0, depth=30, finial=MUSTARD)
chimney_on(r, x + w - 18, 10, 14)
window(cx - 7, G - 100, 14, 14, WHITE, curtains=PINK)
door(cx - 7, G - 74, 14, 22, WHITE, glass=True)          # balcony door
rect(x + 10, G - 52, w - 20, 3, WOOD[3])                 # balcony floor
box(x + 10, G - 52, w - 20, 3, WOOD[0])
for bx in range(x + 11, x + w - 10, 3):                  # railing
    vline(bx, G - 60, 8, NAVY[2])
hline(x + 10, G - 61, w - 20, NAVY[3]); hline(x + 10, G - 60, w - 20, NAVY[1])
bush(x + 12, G - 58, 8, 6, LEAF, PINK)
bush(x + w - 20, G - 58, 8, 6, LEAF, MUSTARD)
overlay(x + 10, G - 49, w - 20, 3, (40, 20, 50, 80))
window(x + 8, G - 40, 16, 16, WHITE, box_flowers=PINK)
door(x + w - 26, G - 32, 16, 32, OLIVE, trim=WHITE, glass=True)
house_number(x + w - 18, G - 41, "21")
grime(x, G, w)

# --- 5. A-frame cabin: roof nearly to the ground, glass gable, deck ----
x, w, G = 110, 104, G2
cx = x + w // 2
cast_shadow(x, G, w, 160)
wall(x + 6, G - 22, w - 12, 22, tex_vboards, WOOD)
r = roof_3q(cx, G, w // 2 + 4, 14, G - 22, RUST, pat_vboards(WOOD), pitch=1.55, depth=40, finial=STONE)
gy0, gy1 = G - 98, G - 34                                # triangular window wall
for yy in range(gy0, gy1):
    hh = r.face_half(yy) - 6
    if hh < 2:
        continue
    for xx in range(int(cx - hh), int(cx + hh) + 1):
        if xx % 10 == cx % 10 or (yy - gy0) % 14 == 0:
            c = WOOD[1]
        else:
            c = HOUSEGLASS[3] if yy > G - 50 else HOUSEGLASS[2]
            if (xx - yy) % 19 in (0, 1):
                c = HOUSEGLASS[4]
        px(xx, yy, c)
    px(int(cx - hh) - 1, yy, WOOD[0])
    px(int(cx + hh) + 1, yy, WOOD[0])
hline(int(cx - r.face_half(gy1 - 1) + 6), gy1, int(2 * (r.face_half(gy1 - 1) - 6)) + 1, WOOD[0])
for k in range(4):                                       # warm lamp glow inside
    overlay(cx - 10 + k * 2, G - 46 + k * 2, 20 - k * 4, 10 - k * 2, (255, 210, 120, 28))
door(cx - 9, G - 32, 18, 32, TEAL, trim=WHITE, glass=True)
rect(x - 2, G - 6, w + 4, 6, WOOD[3])                    # deck
for k in range(G - 6, G - 1, 2):
    hline(x - 2, k, w + 4, WOOD[2])
hline(x - 2, G - 6, w + 4, WOOD[4])
box(x - 2, G - 6, w + 4, 7, WOOD[0])
woodpile(x + w - 20, G - 16, 16, 2)
grime(x + 6, G, w - 12)

# --- 6. Gardener's cottage: sage stucco, clay roof, glass lean-to, beds -
x, w, G = 248, 100, G2
cx = x + w // 2
cast_shadow(x, G, w + 30, 140)
wy = G - 60
wall(x, wy, w, 60, tex_stucco, SAGE)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 42, wy, CLAY, pat_stucco(SAGE), finial=MUSTARD)
chimney_on(r, x + 14, 10, 14)
window(cx - 9, G - 66, 18, 14, WOOD, curtains=PINK)
door(cx - 8, G - 32, 16, 32, CLAY, trim=WOOD, glass=True)
window(x + 10, G - 32, 20, 16, WOOD, box_flowers=MUSTARD, shutters=CLAY)
window(x + w - 30, G - 32, 20, 16, WOOD, box_flowers=PINK, shutters=CLAY)
lx0, lw = x + w + 2, 30                                  # glass lean-to on the right
for yy in range(G - 44, G):
    for xx in range(lx0, lx0 + lw):
        slope_y = G - 46 + (xx - lx0) * 10 // lw
        if yy < slope_y:
            continue
        if xx in (lx0, lx0 + lw - 1) or (xx - lx0) % 10 == 0 or yy in (slope_y, G - 22):
            c = WHITE[2]
        else:
            c = GHGLASS[3] if yy < G - 22 else GHGLASS[2]
        px(xx, yy, c)
for k in range(lw):
    px(lx0 + k, G - 47 + k * 10 // lw, WHITE[0])
box(lx0, G - 22, lw, 22, WHITE[0])
vline(lx0 + lw - 1, G - 37, 37, WHITE[0])
for k in range(3):
    bush(lx0 + 2 + k * 9, G - 18, 8, 8, LEAF, (PINK, MUSTARD, PLUM)[k])
veg_bed(x - 6, G + 18, 46)
veg_bed(x + 56, G + 18, 46)
grime(x, G, w)

# --- 7. Garden shed: little plank gable, tools, watering can -----------
x, w, G = 410, 52, G2
cx = x + w // 2
cast_shadow(x, G, w, 90)
wy = G - 34
wall(x, wy, w, 34, tex_vboards, SAGE)
r = roof_3q(cx, G, w // 2 + 5, 28, wy, SHAKE, pat_vboards(SAGE), finial=None)
window(cx - 5, G - 44, 10, 8, WOOD)
door(cx - 9, G - 28, 18, 28, WOOD, trim=None)
for k in range(16):                                      # Z brace on the door
    px(cx - 7 + k, G - 6 - k * 16 // 16, WOOD[0])
for tx_, h_ in ((x + w + 4, 22), (x + w + 8, 18)):       # rake + spade leaning on the wall
    vline(tx_, G - h_, h_, WOOD[1])
    vline(tx_ + 1, G - h_, h_, WOOD[3])
hline(x + w + 2, G - 22, 5, STONE[2])
rect(x + w + 7, G - 21, 4, 4, STONE[2]); box(x + w + 7, G - 21, 4, 4, STONE[0])
rect(x - 12, G - 8, 8, 8, TEAL[2]); hline(x - 12, G - 8, 8, TEAL[3]); box(x - 12, G - 8, 8, 8, TEAL[0])  # watering can
for k in range(5):
    px(x - 4 + k, G - 6 - k, TEAL[1])
pk.d.arc([x - 12, G - 13, x - 5, G - 5], 180, 360, fill=TEAL[0])
grime(x, G, w)

save_sheet("original_houses2", 440)
