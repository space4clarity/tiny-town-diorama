"""Original town props in the same 3/4 top-down style as the building sheets:
well, market stall, hand cart, notice board, signpost, trough, haystack,
fences, stone wall, hedge, planters, stump, barrels/crates, lamp, bench,
pumpkin patch. Output: original_props.png (+ _shadows, _preview)."""
from pixelkit import *
import pixelkit as pk

random.seed(33)

HAY = ramp("4a3010", "a07a2a", "c8a040", "e2c060", "f6e09a")
WATER = ramp("14284a", "28507e", "3e74a6", "64a0cc", "b0dcf0")
APPLE = ramp("3a0c14", "8a1e22", "c03a32", "e0624a", "ffb090")
CARROT = ramp("4a1a08", "b04a14", "e0761e", "f4a040", "ffd890")
CABBAGE = ramp("1a3014", "3e6a2a", "5e9a3a", "8cc458", "c8e890")
PUMPKIN = ramp("4a1a08", "a8481a", "d8701e", "f09a3a", "ffd08a")
HEDGE = ramp("142a18", "2a5030", "3e7040", "5a9450", "9cc878")
PAPER = ramp("6a5a48", "c8b898", "e8dcc0", "f6eedc", "ffffff")


def ellipse_fill(cx, cy, rx, ry, fn):
    for yy in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for xx in range(int(cx - rx) - 1, int(cx + rx) + 2):
            v = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
            if v <= 1:
                c = fn(xx, yy, v)
                if c:
                    px(xx, yy, c)


def wheel(cx, cy, r, m=WOOD, rim=STONE):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            dd = math.hypot(xx - cx, yy - cy)
            if dd <= r:
                if dd > r - 1:
                    c = rim[0]
                elif dd > r - 2.5:
                    c = rim[3] if (xx - cx) + (yy - cy) < 0 else rim[1]
                elif dd < 2:
                    c = m[3] if dd < 1 else m[0]
                else:
                    a = math.atan2(yy - cy, xx - cx)
                    spoke = min(abs(((a / (math.pi / 3)) % 1) - 0.5) for _ in [0]) > 0.38
                    c = (m[2] if (xx - cx) < 0 else m[1]) if spoke else None
                if c:
                    px(xx, yy, c)


def post(x, top, ground, m=WOOD, w=3):
    rect(x, top, w, ground - top, m[2])
    vline(x, top, ground - top, m[3])
    vline(x + w - 1, top, ground - top, m[1])
    box(x - 1, top, w + 2, ground - top, m[0])


def plank_top(x, y, w, h, m=WOOD):
    """Planks seen from above (running left-right)."""
    for yy in range(y, y + h):
        k = (yy - y) % 4
        for xx in range(x, x + w):
            c = m[0] if k == 3 else (m[3] if k == 0 else m[2])
            if k != 3 and (xx * 7 + (yy // 4) * 13) % 23 == 0:
                c = m[1]
            px(xx, yy, c)
    box(x, y, w, h, m[0])


G1, G2 = 112, 188

# --- Well: stone ring, dark water, little shingled roof, crank + bucket ---
cx, G = 40, G1
cast_shadow(cx - 20, G, 40, 60)
rx, ry, top_y = 18, 7, G - 24
for yy in range(top_y, G):                       # cylinder front
    for xx in range(cx - rx, cx + rx + 1):
        dx = (xx - cx) / rx
        if abs(dx) <= 1:
            c = pat_stone(STONE)(xx, yy)
            if dx > 0.55:
                c = mix(c, STONE[0], 0.35)
            elif dx < -0.6:
                c = mix(c, STONE[4], 0.15)
            px(xx, yy, c)
for xx in range(cx - rx, cx + rx + 1):           # rounded bottom outline
    dx = (xx - cx) / rx
    by = G - 1 - ry + round(ry * math.sqrt(max(0, 1 - dx * dx)))
    for yy in range(by + 1, G):
        img.putpixel((xx, yy), (0, 0, 0, 0))
    px(xx, by, STONE[0])
vline(cx - rx, top_y, G - ry - top_y, STONE[0])
vline(cx + rx, top_y, G - ry - top_y, STONE[0])
ellipse_fill(cx, top_y, rx, ry, lambda x_, y_, v: STONE[0] if v > 0.82 else
             (STONE[3] if v > 0.45 and y_ <= top_y else STONE[2] if v > 0.45 else None))
ellipse_fill(cx, top_y + 1, rx - 5, ry - 3, lambda x_, y_, v: WATER[0] if v > 0.6 or y_ < top_y
             else (WATER[2] if (x_ + y_) % 5 else WATER[3]))
post(cx - rx + 2, G - 54, top_y + 3)
post(cx + rx - 5, G - 54, top_y + 3)
hline(cx - rx + 2, G - 46, rx * 2 - 4, WOOD[1])   # crank axle
hline(cx - rx + 2, G - 47, rx * 2 - 4, WOOD[3])
vline(cx + rx + 1, G - 47, 6, STONE[1])            # crank handle
hline(cx + rx + 1, G - 42, 4, STONE[2])
vline(cx, G - 45, 12, (120, 100, 80, 255))         # rope
rect(cx - 3, G - 33, 7, 6, WOOD[2])                # bucket
hline(cx - 3, G - 33, 7, WOOD[3])
box(cx - 3, G - 33, 7, 6, WOOD[0])
hline(cx - 3, G - 31, 7, STONE[1])
gable_3q(cx, G - 54, 24, 16, 10, RUST, pat_planks(WOOD), finial=None)

# --- Market stall: striped canopy seen from above, produce crates -------
x, w, G = 84, 76, G1
cast_shadow(x, G, w, 70)
post(x + 2, G - 50, G)
post(x + w - 5, G - 50, G)
rect(x, G - 22, w, 22, WOOD[2])                    # counter front
tex_vboards(x, G - 22, w, 22, WOOD)
box(x, G - 22, w, 22, WOOD[0])
shade_right(x, G - 22, w, 22, WOOD, 3)
plank_top(x - 2, G - 30, w + 4, 8)                 # counter top
for i, (m, kind) in enumerate(((APPLE, "round"), (CARROT, "long"), (CABBAGE, "big"), (APPLE, "round"))):
    bx = x + 4 + i * 18
    rect(bx, G - 33, 15, 6, WOOD[1])               # crate
    hline(bx, G - 33, 15, WOOD[3])
    box(bx, G - 33, 15, 6, WOOD[0])
    for k in range(5 if kind != "big" else 3):
        if kind == "round":
            ox, oy = 2 + (k % 3) * 4, -2 - (k // 3) * 3
            ellipse_fill(bx + ox + 1, G - 33 + oy, 2, 2, lambda x_, y_, v, m=m: m[0] if v > 0.7 else (m[3] if x_ < bx + ox + 1 else m[2]))
            px(bx + ox, G - 34 + oy, m[4])
        elif kind == "long":
            ox = 1 + k * 3
            for t in range(5):
                px(bx + ox + t // 2, G - 37 + t, m[2] if t < 4 else m[1])
                px(bx + ox + 1 + t // 2, G - 37 + t, m[1])
            px(bx + ox, G - 38, LEAF[3])
            px(bx + ox - 1, G - 39, LEAF[2])
        else:
            ox = 3 + k * 4
            ellipse_fill(bx + ox, G - 36, 3, 3, lambda x_, y_, v, ox=ox: m[0] if v > 0.75 else (m[3] if (x_ + y_) % 3 == 0 else m[2]))
canopy_y = G - 62
for k in range(14):                                # canopy: sloping plane, stripes run down it
    yy = canopy_y + k
    ins = (13 - k) // 3
    for xx in range(x - 6 + ins, x + w + 6 - ins):
        stripe = ((xx - (x - 6)) // 8) % 2
        m = PINK if stripe == 0 else WHITE
        c = m[3] if k < 5 else m[2]
        if xx >= x + w - 2:
            c = mix(c, m[0], 0.3)
        px(xx, yy, c)
    px(x - 6 + ins, yy, PINK[0])
    px(x + w + 5 - ins, yy, PINK[0])
hline(x - 6 + 4, canopy_y, w + 12 - 8, PINK[0])
for sx in range(x - 6, x + w + 6, 8):              # scalloped front valance
    m = PINK if ((sx - (x - 6)) // 8) % 2 == 0 else WHITE
    rect(sx, canopy_y + 14, 8, 3, m[2])
    hline(sx + 1, canopy_y + 17, 6, m[2])
    hline(sx + 2, canopy_y + 18, 4, m[1])
    px(sx, canopy_y + 16, m[0])
hline(x - 6, canopy_y + 14, w + 12, PINK[0])
overlay(x, canopy_y + 19, w, 4, (40, 20, 50, 70))
text_board(x + w // 2, G - 18, "FRESH", board=CREAM, ink=APPLE[1])

# --- Hand cart: plank bed with sacks, big spoked wheel, handles ----------
x, G = 178, G1
cast_shadow(x, G, 44, 30)
rect(x + 30, G - 18, 18, 2, WOOD[1])               # handles
hline(x + 30, G - 19, 18, WOOD[3])
box(x + 30, G - 19, 18, 3, WOOD[0])
rect(x, G - 22, 36, 8, WOOD[2])                    # bed side
tex_planks(x, G - 22, 36, 8, WOOD)
box(x, G - 22, 36, 8, WOOD[0])
plank_top(x, G - 28, 36, 6)
sack(x + 3, G - 38)
sack(x + 15, G - 38)
vline(x + 33, G - 14, 14, WOOD[0])                 # back leg
wheel(x + 12, G - 9, 9)

# --- Notice board: two posts, little roof, pinned papers ----------------
x, G = 238, G1
cast_shadow(x, G, 36, 50)
post(x + 2, G - 44, G)
post(x + 31, G - 44, G)
rect(x, G - 40, 36, 24, WOOD[1])
tex_planks(x + 1, G - 39, 34, 22, WOOD)
box(x, G - 40, 36, 24, WOOD[0])
for (nx, ny, nw, nh, c) in ((x + 4, G - 37, 10, 12, PAPER), (x + 16, G - 36, 9, 8, PAPER),
                            (x + 26, G - 38, 7, 10, CREAM), (x + 15, G - 26, 12, 7, PAPER)):
    rect(nx, ny, nw, nh, c[2])
    hline(nx, ny, nw, c[3])
    box(nx, ny, nw, nh, c[0])
    for k in range(ny + 3, ny + nh - 1, 2):
        hline(nx + 2, k, nw - 4, c[1])
    px(nx + nw // 2, ny + 1, APPLE[2])
a_roof(x + 18, G - 44, 22, 8, RUST, pat_planks(WOOD), thick=4)

# --- Signpost: post with two arrow boards ------------------------------
x, G = 306, G1
cast_shadow(x, G, 4, 40)
post(x, G - 50, G, w=4)
for (y, dirn, txt) in ((G - 46, 1, "TOWN"), (G - 34, -1, "FARM")):
    bw = 28
    bx = x + 4 if dirn > 0 else x - bw
    pts = ([(bx, y), (bx + bw - 4, y), (bx + bw, y + 4), (bx + bw - 4, y + 8), (bx, y + 8)] if dirn > 0 else
           [(bx + 4, y), (bx + bw, y), (bx + bw, y + 8), (bx + 4, y + 8), (bx, y + 4)])
    fill_poly_tex(pts, lambda x_, y_, y=y: WOOD[3] if y_ == y + 1 else WOOD[2])
    d.polygon(pts, outline=WOOD[0])
    pixel_text(bx + (3 if dirn > 0 else 7), y + 2, txt, WOOD[0])

# --- Water trough: plank box on legs, water surface visible -----------
x, G = 344, G1
cast_shadow(x, G, 40, 24)
for lx in (x + 2, x + 34):
    rect(lx, G - 5, 4, 5, WOOD[1]); box(lx, G - 5, 4, 5, WOOD[0])
tex_planks(x, G - 17, 40, 12, WOOD)
box(x, G - 17, 40, 12, WOOD[0])
shade_right(x, G - 17, 40, 12, WOOD, 3)
for bx in (x + 4, x + 33):
    vline(bx, G - 17, 12, STONE[1])                 # iron bands
    vline(bx + 1, G - 17, 12, STONE[3])
rect(x - 1, G - 25, 42, 8, WOOD[3])                # rim (top face)
hline(x - 1, G - 25, 42, WOOD[4])
rect(x + 2, G - 23, 36, 5, WATER[2])
hline(x + 2, G - 23, 36, WATER[1])
hline(x + 2, G - 22, 36, mix(WATER[1], WATER[2], 0.5))
for k in range(4, 34, 9):
    hline(x + 2 + k, G - 20, 3, WATER[4])
box(x - 1, G - 25, 42, 8, WOOD[0])
box(x + 1, G - 24, 38, 6, WOOD[1])

# --- Haystack: domed mound with straw streaks --------------------------
cx, G = 414, G1
cast_shadow(cx - 22, G, 44, 34)
def hay_px(x_, y_, v):
    if v > 0.9:
        return HAY[0]
    nx, ny = (x_ - cx) / 22, (y_ - (G - 14)) / 15
    light = -nx * 0.6 - ny * 0.8 + (1 - v) * 0.5      # dome lit from top-left
    c = HAY[4] if light > 0.75 else HAY[3] if light > 0.3 else HAY[2] if light > -0.25 else HAY[1]
    if (x_ * 5 + (y_ // 3) * 7) % 6 == 0:              # straw streaks
        c = mix(c, HAY[0], 0.35)
    elif (x_ * 3 + y_) % 11 == 0:
        c = mix(c, HAY[4], 0.4)
    return c


ellipse_fill(cx, G - 14, 22, 15, hay_px)
for xx in range(cx - 21, cx + 22):                  # flat bottom
    vline(xx, G - 1, 2, (0, 0, 0, 0))
    px(xx, G - 2, HAY[0])
for k in range(8):                                  # loose straws on the ground
    sx = cx - 24 + random.randrange(48)
    hline(sx, G - 1 + random.randrange(2), random.randint(2, 4), HAY[3])
pk.d.line([cx + 8, G - 36, cx + 18, G - 4], fill=WOOD[0])   # pitchfork handle
pk.d.line([cx + 9, G - 36, cx + 19, G - 4], fill=WOOD[2])
for t in (-2, 0, 2):
    vline(cx + 7 + t, G - 40, 4, STONE[2])
hline(cx + 5, G - 36, 6, STONE[1])

# --- Hay bales (stackable) ----------------------------------------------
x, G = 452, G1
for (bx, by) in ((x, G - 12), (x + 22, G - 12), (x + 11, G - 24)):
    rect(bx, by, 22, 12, HAY[2])
    for yy in range(by, by + 12):
        for xx in range(bx, bx + 22):
            if (xx * 3 + yy * 5) % 7 == 0:
                px(xx, yy, HAY[1])
            elif (xx + yy * 2) % 9 == 0:
                px(xx, yy, HAY[3])
    rect(bx, by, 22, 3, HAY[3])                    # top face
    hline(bx, by, 22, HAY[4])
    vline(bx + 6, by, 12, WOOD[1])                 # twine
    vline(bx + 15, by, 12, WOOD[1])
    overlay(bx + 18, by + 3, 4, 9, blend(HAY[0], 80))
    box(bx, by, 22, 12, HAY[0])
cast_shadow(x, G, 44, 24)

# ======================================================== row 2
# --- Rail fence run + gate ---------------------------------------------
x, G = 12, G2
for i in range(4):
    fx = x + i * 18
    post(fx, G - 20, G, w=4)
    rect(fx - 1, G - 22, 6, 3, WOOD[3])            # post top
    box(fx - 1, G - 22, 6, 3, WOOD[0])
for ry_ in (G - 16, G - 9):
    rect(x + 4, ry_, 50, 3, WOOD[2])
    hline(x + 4, ry_, 50, WOOD[3])
    box(x + 4, ry_, 50, 3, WOOD[0])
    for i in range(1, 3):
        post(x + i * 18, G - 20, G, w=4)
ground_shadow(x, G, 58)
gx = x + 58                                         # gate (slightly open, diagonal brace)
rect(gx, G - 18, 22, 3, WOOD[2]); box(gx, G - 18, 22, 3, WOOD[0])
rect(gx, G - 8, 22, 3, WOOD[2]); box(gx, G - 8, 22, 3, WOOD[0])
for k in range(20):
    px(gx + 1 + k, G - 7 - k * 9 // 20, WOOD[3])
    px(gx + 1 + k, G - 6 - k * 9 // 20, WOOD[0])
post(gx + 20, G - 22, G, w=4)
rect(gx + 19, G - 24, 6, 3, WOOD[3]); box(gx + 19, G - 24, 6, 3, WOOD[0])
px(gx + 2, G - 13, STONE[3])                       # latch

# --- Stone wall segment: top face visible, capstones -------------------
x, G = 112, G2
cast_shadow(x, G, 56, 22)
tex_stone(x, G - 16, 56, 16, STONE)
box(x, G - 16, 56, 16, STONE[0])
shade_right(x, G - 16, 56, 16, STONE, 3)
for cx_ in range(x - 1, x + 56, 8):                # capstones (top face + front lip)
    cw = 9 if cx_ + 9 <= x + 57 else x + 57 - cx_
    rect(cx_, G - 21, cw, 5, STONE[3])
    hline(cx_, G - 21, cw, STONE[4])
    hline(cx_, G - 17, cw, STONE[1])
    box(cx_, G - 21, cw, 5, STONE[0])
grass_tufts(x, G, 56)
ivy(x + 40, G, 16, 8)

# --- Hedge: clipped hedge with a lumpy rounded top and shaded side ----
x, G, hw = 182, G2, 52
cast_shadow(x, G, hw, 28)
tops = {xx: G - 24 + round(1.5 * math.sin(xx * 0.7) + math.sin(xx * 0.31)) for xx in range(x, x + hw)}
for xx in range(x, x + hw):
    for yy in range(tops[xx], G):
        k = yy - tops[xx]
        r_ = (xx * 7 + yy * 13) % 11
        c = HEDGE[3] if k < 6 else HEDGE[2]
        if k < 2:
            c = HEDGE[4] if r_ % 3 else HEDGE[3]
        elif r_ == 0:
            c = HEDGE[4] if k < 6 else HEDGE[3]
        elif r_ in (3, 7):
            c = HEDGE[2] if k < 6 else HEDGE[1]
        if k == 6:
            c = HEDGE[1] if xx % 3 else HEDGE[2]
        if k > 14:
            c = mix(c, HEDGE[0], (k - 14) * 0.06)
        if xx >= x + hw - 6:
            c = mix(c, HEDGE[0], 0.35)
        px(xx, yy, c)
    px(xx, tops[xx], HEDGE[0])
vline(x, tops[x], G - tops[x], HEDGE[0])
vline(x + hw - 1, tops[x + hw - 1], G - tops[x + hw - 1], HEDGE[0])
hline(x, G - 1, hw, HEDGE[0])
for xx in range(x + 1, x + hw - 1):
    for yy in range(min(tops[xx - 1], tops[xx + 1]), tops[xx]):
        px(xx, yy, HEDGE[0])
bush(x + 6, G - 9, 10, 8, HEDGE, PINK)

# --- Planter boxes with flowers ----------------------------------------
x, G = 250, G2
for i, fl in enumerate((PINK, MUSTARD)):
    bx = x + i * 26
    cast_shadow(bx, G, 22, 16)
    rect(bx, G - 10, 22, 10, WOOD[2])
    tex_planks(bx, G - 10, 22, 10, WOOD)
    box(bx, G - 10, 22, 10, WOOD[0])
    rect(bx, G - 13, 22, 3, (70, 44, 30, 255))   # soil
    box(bx, G - 13, 22, 3, WOOD[0])
    bush(bx + 1, G - 22, 20, 11, LEAF, fl)

# --- Tree stump with axe + chopped logs -------------------------------
cx, G = 320, G2
cast_shadow(cx - 12, G, 24, 20)
rect(cx - 11, G - 12, 22, 12, WOOD[2])
tex_planks(cx - 11, G - 12, 22, 12, WOOD)
for xx in range(cx - 11, cx + 11):                  # bark streaks
    if xx % 3 == 0:
        vline(xx, G - 12, 12, WOOD[1])
box(cx - 11, G - 12, 22, 12, WOOD[0])
ellipse_fill(cx, G - 13, 11, 4, lambda x_, y_, v: WOOD[0] if v > 0.85 else
             ((200, 146, 74, 255) if int(math.sqrt(v) * 4) % 2 else (230, 180, 106, 255)))
pk.d.line([cx - 2, G - 15, cx + 9, G - 30], fill=WOOD[0], width=2)   # axe handle
pk.d.line([cx - 1, G - 15, cx + 9, G - 29], fill=WOOD[3])
rect(cx - 5, G - 18, 6, 4, STONE[2]); hline(cx - 5, G - 18, 6, STONE[4]); box(cx - 5, G - 18, 6, 4, STONE[0])
woodpile(cx + 16, G - 12, 22, 2)

# --- Barrels + crates group -------------------------------------------
x, G = 380, G2
cast_shadow(x, G, 44, 26)
barrel(x, G - 18)
barrel(x + 14, G - 18)
crate(x + 28, G - 14)
crate(x + 28, G - 28)

# --- Lamp post, bench ---------------------------------------------------
lamp_post(440, G2)
x, G = 452, G2
cast_shadow(x, G, 40, 14)
rect(x, G - 12, 40, 4, WOOD[3])                    # seat top
hline(x, G - 12, 40, WOOD[4])
rect(x, G - 8, 40, 2, WOOD[1])
box(x, G - 12, 40, 6, WOOD[0])
rect(x, G - 22, 40, 6, WOOD[2])                    # backrest
hline(x, G - 22, 40, WOOD[3])
hline(x, G - 19, 40, WOOD[1])
box(x, G - 22, 40, 6, WOOD[0])
for lx in (x + 3, x + 34):
    vline(lx, G - 16, 4, STONE[0])
    rect(lx, G - 6, 3, 6, STONE[1]); box(lx, G - 6, 3, 6, STONE[0])

save_sheet("original_props", 200)
