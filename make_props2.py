"""Second original props sheet (original_props2.png): fountain, statue, rose
arch, scarecrow, laundry line, chicken coop, water pump, beehives, rowboat,
dock, picnic table, campfire, pumpkin patch, wheelbarrow, chalkboard sign."""
from pixelkit import *  # noqa: F401,F403
import pixelkit as pk

random.seed(55)

WATER = ramp("14284a", "28507e", "3e74a6", "64a0cc", "b0dcf0")
PUMPKIN = ramp("4a1a08", "a8481a", "d8701e", "f09a3a", "ffd08a")
VERDI = ramp("1a3a36", "2e6a5e", "48907c", "6ebc9e", "b4e8cc")    # verdigris bronze
IRON = ramp("16161e", "2e2e3c", "464656", "626276", "9494a8")
HONEY = ramp("4a2a08", "b06a14", "e0a024", "f4c850", "fff0a0")
BERRY = ramp("2a0e1e", "7a2440", "a63a58", "cc5e74", "f0949e")
CHALK = ramp("101814", "1e2a24", "2c3a32", "50604e", "e8ece0")


def ellipse_fill(cx, cy, rx, ry, fn):
    for yy in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for xx in range(int(cx - rx) - 1, int(cx + rx) + 2):
            v = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
            if v <= 1:
                c = fn(xx, yy, v)
                if c:
                    px(xx, yy, c)


def post(x, top, ground, m=WOOD, w=3):
    rect(x, top, w, ground - top, m[2])
    vline(x, top, ground - top, m[3])
    vline(x + w - 1, top, ground - top, m[1])
    box(x - 1, top, w + 2, ground - top, m[0])


def wheel(cx, cy, r, m=WOOD, rim=IRON):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            dd = math.hypot(xx - cx, yy - cy)
            if dd <= r:
                if dd > r - 1:
                    c = rim[0]
                elif dd > r - 2.4:
                    c = rim[3] if (xx - cx) + (yy - cy) < 0 else rim[1]
                elif dd < 1.6:
                    c = m[3]
                else:
                    a = math.atan2(yy - cy, xx - cx)
                    c = m[2] if abs(((a / (math.pi / 3)) % 1) - 0.5) > 0.36 else None
                if c:
                    px(xx, yy, c)


def cylinder(cx, top_y, bottom_y, rx, ry, tex):
    """Round wall seen from 3/4: textured front, curved bottom edge."""
    for xx in range(cx - rx, cx + rx + 1):
        dx = (xx - cx) / rx
        by = bottom_y - ry + round(ry * math.sqrt(max(0, 1 - dx * dx)))
        for yy in range(top_y, by + 1):
            c = tex(xx, yy)
            if dx > 0.55:
                c = mix(c, (30, 20, 40, 255), 0.35)
            elif dx < -0.6:
                c = mix(c, (255, 255, 255, 255), 0.12)
            px(xx, yy, c)
        px(xx, by, mix(tex(xx, by), (20, 10, 20, 255), 0.6))


G1, G2 = 108, 196

# --- Fountain: round stone basin, column, upper bowl, spray -------------
cx, G = 44, G1
cast_shadow(cx - 34, G, 68, 30)
rx, ry, top_y = 32, 10, G - 22
cylinder(cx, top_y, G - 1, rx, ry, pat_stone(STONE))
ellipse_fill(cx, top_y, rx, ry, lambda x_, y_, v: STONE[0] if v > 0.86 else (STONE[4] if y_ < top_y - 4 and v > 0.6 else STONE[3]))
ellipse_fill(cx, top_y + 1, rx - 5, ry - 3, lambda x_, y_, v: WATER[1] if v > 0.8 and y_ < top_y else
             (WATER[3] if (x_ * 3 + y_ * 5) % 13 == 0 else WATER[2]))
rect(cx - 3, G - 46, 6, 26, STONE[2])                     # column
vline(cx - 3, G - 46, 26, STONE[4]); vline(cx + 2, G - 46, 26, STONE[1])
box(cx - 4, G - 46, 8, 26, STONE[0])
ellipse_fill(cx, G - 47, 11, 4, lambda x_, y_, v: STONE[0] if v > 0.75 else (WATER[3] if y_ < G - 47 else STONE[2]))
for k in range(-1, 2):                                     # jet
    vline(cx + k, G - 56, 9, WATER[4] if k == 0 else WATER[3])
for side in (-1, 1):                                       # arcs falling into the basin
    for t in range(16):
        xx = cx + side * (8 + t)
        yy = G - 50 + int(0.09 * t * t * 1.6)
        px(xx, yy, WATER[4] if t % 3 else WATER[3])
        px(xx, yy + 1, WATER[3])
for k in range(10):                                        # splashes
    px(cx - 24 + random.randrange(48), top_y - 1 + random.randrange(4), WATER[4])

# --- Statue: stone plinth with a verdigris globe -----------------------
x, G = 90, G1
cast_shadow(x, G, 26, 56)
rect(x, G - 18, 26, 18, STONE[2]); tex_stone(x, G - 18, 26, 18, STONE); box(x, G - 18, 26, 18, STONE[0])
rect(x - 2, G - 22, 30, 4, STONE[3]); hline(x - 2, G - 22, 30, STONE[4]); box(x - 2, G - 22, 30, 4, STONE[0])
rect(x + 5, G - 30, 16, 8, STONE[2]); box(x + 5, G - 30, 16, 8, STONE[0])
pk.pixel_text(x + 4, G - 13, "1820", STONE[0])
gcx, gcy, gr = x + 13, G - 42, 11
for yy in range(gcy - gr, gcy + gr + 1):
    for xx in range(gcx - gr, gcx + gr + 1):
        dd = math.hypot(xx - gcx, yy - gcy)
        if dd <= gr:
            lt = -(xx - gcx) * 0.6 - (yy - gcy) * 0.8
            c = VERDI[0] if dd > gr - 1 else VERDI[4] if lt > 7 else VERDI[3] if lt > 1 else VERDI[2] if lt > -5 else VERDI[1]
            if abs(yy - gcy) < 1 or abs((xx - gcx) - (yy - gcy) * 0.3) < 0.7:
                c = mix(c, VERDI[0], 0.5)                   # meridian bands
            px(xx, yy, c)
for k in range(-gr - 2, gr + 3):                           # ring
    yy = gcy + round(k * 0.35)
    px(gcx + k, yy - 1, MUSTARD[3] if k < 0 else MUSTARD[2])
    px(gcx + k, yy, MUSTARD[1])
vline(gcx, gcy + gr, 4, VERDI[1])

# --- Rose arch: lattice posts, round arch, climbing roses --------------
x, G = 132, G1
cast_shadow(x, G, 44, 56)
for px_ in (x, x + 38):
    rect(px_, G - 40, 6, 40, WHITE[2])
    for yy in range(G - 40, G, 4):
        hline(px_, yy, 6, WHITE[1])
    vline(px_ + 2, G - 40, 40, WHITE[1]); box(px_, G - 40, 6, 40, WHITE[0])
for a in range(0, 181, 3):
    r_ = math.radians(a)
    for rr in range(19, 23):
        xx = round(x + 22 + math.cos(r_) * rr)
        yy = round(G - 40 - math.sin(r_) * rr * 0.9)
        px(xx, yy, WHITE[0] if rr in (19, 22) else WHITE[3])
for _ in range(70):                                        # leafy clumps + roses
    a = math.radians(random.uniform(-15, 195))
    if random.random() < 0.6:
        xx, yy = round(x + 22 + math.cos(a) * 21), round(G - 40 - math.sin(a) * 19)
    else:
        xx, yy = random.choice((x + 3, x + 41)) + random.randint(-3, 3), G - random.randint(4, 40)
    for ox, oy, c in ((0, 0, LEAF[2]), (1, 0, LEAF[1]), (-1, 0, LEAF[3]), (0, -1, LEAF[3]), (0, 1, LEAF[1])):
        px(xx + ox, yy + oy, c)
for _ in range(22):
    a = math.radians(random.uniform(-10, 190))
    if random.random() < 0.65:
        xx, yy = round(x + 22 + math.cos(a) * 21), round(G - 40 - math.sin(a) * 19)
    else:
        xx, yy = random.choice((x + 3, x + 41)) + random.randint(-2, 2), G - random.randint(6, 38)
    px(xx, yy, PINK[3]); px(xx + 1, yy, PINK[2]); px(xx, yy + 1, PINK[2]); px(xx + 1, yy + 1, PINK[1])
    px(xx, yy - 1, PINK[4]) if random.random() < 0.4 else None

# --- Scarecrow: cross post, sack head, straw hat, patched shirt --------
cx, G = 204, G1
cast_shadow(cx - 10, G, 20, 50)
post(cx - 1, G - 44, G)
rect(cx - 16, G - 34, 32, 3, WOOD[2]); box(cx - 16, G - 34, 32, 3, WOOD[0])
rect(cx - 9, G - 33, 18, 16, BERRY[2])                    # shirt
vline(cx - 9, G - 33, 16, BERRY[3]); box(cx - 9, G - 33, 18, 16, BERRY[0])
rect(cx + 2, G - 28, 5, 5, MUSTARD[2]); box(cx + 2, G - 28, 5, 5, MUSTARD[0])  # patch
for sx_ in (cx - 17, cx + 15):                             # straw hands
    for k in range(4):
        px(sx_ + random.randint(-1, 1), G - 33 + k, THATCH[3])
for k in range(5):
    px(cx - 7 + k * 3, G - 17 + k % 2, THATCH[3])
ellipse_fill(cx, G - 40, 7, 6, lambda x_, y_, v: CREAM[0] if v > 0.8 else (CREAM[3] if x_ < cx else CREAM[2]))
px(cx - 3, G - 41, CREAM[0]); px(cx + 2, G - 41, CREAM[0])
hline(cx - 2, G - 37, 5, CREAM[0])
rect(cx - 12, G - 47, 24, 3, THATCH[3]); box(cx - 12, G - 47, 24, 3, THATCH[0])  # hat brim
rect(cx - 6, G - 53, 12, 6, THATCH[2]); hline(cx - 6, G - 53, 12, THATCH[4]); box(cx - 6, G - 53, 12, 6, THATCH[0])
hline(cx - 6, G - 49, 12, BERRY[2])

# --- Laundry line: two posts, sagging rope, clothes --------------------
x, G = 232, G1
cast_shadow(x, G, 76, 40)
post(x, G - 40, G)
post(x + 72, G - 40, G)
line = {}
for xx in range(x + 2, x + 73):
    t = (xx - x - 2) / 70
    line[xx] = G - 38 + round(6 * math.sin(t * math.pi))
    px(xx, line[xx], (200, 190, 170, 255))
for (cx0, cw, ch, m, kind) in ((x + 8, 14, 16, NAVY, "shirt"), (x + 26, 18, 20, WHITE, "sheet"),
                               (x + 48, 10, 14, PINK, "sock"), (x + 60, 10, 12, MUSTARD, "shirt")):
    ty = line[cx0 + cw // 2] + 1
    if kind == "sheet":
        for yy in range(ty, ty + ch):
            for xx in range(cx0, cx0 + cw):
                c = m[3] if (xx - cx0) % 6 < 3 else m[2]
                px(xx, yy + (1 if (xx - cx0) % 6 in (2, 3) and yy == ty + ch - 1 else 0), c)
        box(cx0, ty, cw, ch, m[0])
    elif kind == "shirt":
        rect(cx0, ty, cw, ch, m[2]); vline(cx0 + 1, ty, ch, m[3])
        rect(cx0 - 3, ty, 3, 6, m[2]); rect(cx0 + cw, ty, 3, 6, m[2])
        box(cx0, ty, cw, ch, m[0]); box(cx0 - 3, ty, 3, 6, m[0]); box(cx0 + cw, ty, 3, 6, m[0])
        hline(cx0 + 3, ty, cw - 6, m[1])
    else:
        rect(cx0, ty, 4, ch, m[2]); rect(cx0, ty + ch - 4, 7, 4, m[2]); box(cx0, ty, 4, ch, m[0])
        box(cx0, ty + ch - 4, 7, 4, m[0])
    px(cx0 + 1, ty - 1, WOOD[1]); px(cx0 + cw - 2, ty - 1, WOOD[1])      # pegs

# --- Chicken coop on legs + ramp + chickens ---------------------------
x, G = 324, G1
cast_shadow(x, G, 40, 44)
for lx in (x + 2, x + 34):
    rect(lx, G - 12, 4, 12, WOOD[1]); box(lx, G - 12, 4, 12, WOOD[0])
rect(x, G - 34, 40, 22, WOOD[2]); tex_vboards(x, G - 34, 40, 22, WOOD); box(x, G - 34, 40, 22, WOOD[0])
shade_right(x, G - 34, 40, 22, WOOD, 3)
rect(x + 14, G - 24, 10, 10, (34, 22, 20, 255)); box(x + 14, G - 24, 10, 10, WOOD[0])   # hatch
gable_3q(x + 20, G - 34, 24, 14, 10, RUST, pat_vboards(WOOD), finial=None, ridge_cap=False)
for k in range(14):                                         # ramp
    px(x + 15 + k, G - 13 + k * 12 // 14, WOOD[3])
    px(x + 15 + k, G - 12 + k * 12 // 14, WOOD[1])


def chicken(hx_, hy_, flip=False):
    s_ = -1 if flip else 1
    ellipse_fill(hx_, hy_, 4, 3, lambda x_, y_, v: WHITE[1] if v > 0.8 else (WHITE[4] if y_ < hy_ else WHITE[3]))
    px(hx_ + 4 * s_, hy_ - 3, WHITE[3]); px(hx_ + 4 * s_, hy_ - 2, WHITE[3]); px(hx_ + 5 * s_, hy_ - 3, WHITE[1])
    px(hx_ + 5 * s_, hy_ - 4, (210, 50, 40, 255)); px(hx_ + 6 * s_, hy_ - 2, MUSTARD[3])
    px(hx_ - 4 * s_, hy_ - 2, WHITE[1])
    px(hx_, hy_ + 3, MUSTARD[2]); px(hx_ + 2 * s_, hy_ + 3, MUSTARD[2])


chicken(x + 48, G - 4)
chicken(x + 6, G + 2, True)

# --- Water pump: iron pump on a stone base, bucket --------------------
x, G = 384, G1
cast_shadow(x, G, 22, 34)
rect(x, G - 8, 22, 8, STONE[2]); tex_stone(x, G - 8, 22, 8, STONE); box(x, G - 8, 22, 8, STONE[0])
rect(x - 1, G - 11, 24, 3, STONE[3]); box(x - 1, G - 11, 24, 3, STONE[0])
rect(x + 7, G - 34, 7, 23, IRON[2]); vline(x + 8, G - 34, 23, IRON[3]); box(x + 7, G - 34, 7, 23, IRON[0])
rect(x + 6, G - 37, 9, 3, IRON[3]); box(x + 6, G - 37, 9, 3, IRON[0])
rect(x + 14, G - 28, 6, 3, IRON[2]); box(x + 14, G - 28, 6, 3, IRON[0])      # spout
for k in range(10):                                          # handle
    px(x + 6 - k, G - 34 - k // 2, IRON[1])
    px(x + 6 - k, G - 33 - k // 2, IRON[3])
px(x + 18, G - 24, WATER[4]); px(x + 18, G - 21, WATER[3])
rect(x + 15, G - 18, 8, 7, WOOD[2]); hline(x + 15, G - 18, 8, WATER[3]); box(x + 15, G - 18, 8, 7, WOOD[0])

# --- Beehives: stacked box hives with lids, bees ----------------------
x, G = 420, G1
cast_shadow(x, G, 46, 30)
for k, hx_ in enumerate((x, x + 24)):
    for j in range(2 + k % 2):
        by_ = G - 8 - j * 8
        rect(hx_, by_, 20, 8, WHITE[2] if j % 2 == 0 else CREAM[3])
        hline(hx_, by_, 20, WHITE[4])
        box(hx_, by_, 20, 8, WHITE[0])
    ty = G - 8 - (2 + k % 2) * 8
    rect(hx_ - 2, ty + 3, 24, 5, SLATE[2]); hline(hx_ - 2, ty + 3, 24, SLATE[4]); box(hx_ - 2, ty + 3, 24, 5, SLATE[0])
    rect(hx_ + 7, G - 3, 6, 2, (30, 20, 20, 255))
    rect(hx_ + 1, G - 2, 18, 2, WOOD[1])
for _ in range(9):
    bx_, by_ = x + random.randrange(-4, 50), G - random.randrange(28, 46)
    px(bx_, by_, HONEY[3]); px(bx_ + 1, by_, IRON[0]); px(bx_, by_ - 1, WHITE[4])

# ======================================================== row 2
# --- Rowboat: pointed hull seen from above, seats, oars ---------------
cx, G = 38, G2
cast_shadow(cx - 26, G, 52, 16)
L, B = 28, 9
hull_top = G - 14
for yy in range(hull_top - B, hull_top + B + 6):
    for xx in range(cx - L, cx + L + 1):
        u = (xx - cx) / L
        half = B * (1 - abs(u) ** 2.2)
        dy = yy - hull_top
        if abs(dy) <= half:                                  # deck (inside)
            edge = abs(dy) > half - 2
            c = WOOD[3] if edge and dy < 0 else WOOD[1] if edge else (WOOD[2] if (yy % 3) else WOOD[1])
            px(xx, yy, c)
        elif half - 0.5 > 0 and half < dy <= half + 5:       # hull side below
            c = TEAL[2] if dy < half + 3 else TEAL[1]
            if dy > half + 4:
                c = TEAL[0]
            px(xx, yy, c)
for sx_ in (cx - 10, cx + 8):
    rect(sx_, hull_top - 6, 4, 13, WOOD[3]); box(sx_, hull_top - 6, 4, 13, WOOD[0])
for side in (-1, 1):                                         # oars resting across the hull
    for k in range(20):
        xx, yy = cx - 4 - k, hull_top + side * (2 + k * 7 // 20)
        px(xx, yy, WOOD[3]); px(xx, yy + 1, WOOD[0])
    bx_, by_ = cx - 26, hull_top + side * 9
    rect(bx_ - 2, by_ - 1, 6, 3, WOOD[3]); box(bx_ - 2, by_ - 1, 6, 3, WOOD[0])

# --- Dock: plank platform with posts ----------------------------------
x, G = 82, G2
cast_shadow(x, G, 66, 14)
rect(x, G - 26, 66, 20, WOOD[2])
for yy in range(G - 26, G - 6):
    for xx in range(x, x + 66):
        k = (xx - x) % 11
        c = WOOD[0] if k == 10 else WOOD[3] if k == 0 else WOOD[2]
        if k not in (0, 10) and (xx * 7 + yy * 3) % 29 == 0:
            c = WOOD[1]
        px(xx, yy, c)
box(x, G - 26, 66, 20, WOOD[0])
rect(x, G - 6, 66, 4, WOOD[1]); hline(x, G - 6, 66, WOOD[2]); box(x, G - 6, 66, 4, WOOD[0])
for px_ in (x + 2, x + 30, x + 60):
    rect(px_, G - 3, 4, 4, WOOD[1]); box(px_, G - 3, 4, 4, WOOD[0])
    rect(px_, G - 30, 4, 6, WOOD[2]); hline(px_, G - 30, 4, WOOD[4]); box(px_, G - 30, 4, 6, WOOD[0])
for k in range(10):                                          # coiled rope
    a = k * 0.9
    px(x + 50 + round(math.cos(a) * (2 + k * 0.3)), G - 16 + round(math.sin(a) * (1 + k * 0.2)), (200, 176, 130, 255))

# --- Picnic table: plank top, benches, cloth --------------------------
x, G = 160, G2
cast_shadow(x, G, 48, 20)
for by_ in (G - 22, G - 8):                                  # benches (back, front)
    rect(x + 2, by_, 44, 4, WOOD[3]); hline(x + 2, by_, 44, WOOD[4]); box(x + 2, by_, 44, 4, WOOD[0])
    for lx in (x + 5, x + 40):
        vline(lx, by_ + 4, 4, WOOD[0])
rect(x, G - 18, 48, 8, WOOD[2])
for k in range(x, x + 48, 8):
    vline(k, G - 18, 8, WOOD[1])
box(x, G - 18, 48, 8, WOOD[0])
rect(x + 12, G - 18, 24, 8, BERRY[3])                        # checked cloth
for yy in range(G - 18, G - 10):
    for xx in range(x + 12, x + 36):
        if ((xx // 3) + (yy // 2)) % 2 == 0:
            px(xx, yy, WHITE[3])
rect(x + 20, G - 20, 8, 4, WOOD[3]); box(x + 20, G - 20, 8, 4, WOOD[0])   # basket
for lx in (x + 4, x + 41):
    rect(lx, G - 10, 3, 6, WOOD[1]); box(lx, G - 10, 3, 6, WOOD[0])

# --- Campfire: stone ring, crossed logs, flames -----------------------
cx, G = 228, G2
soft_circle(cx, G - 10, 16, blend(FIRE[3], 35))
for a in range(0, 360, 36):
    r_ = math.radians(a)
    sx_, sy_ = cx + round(math.cos(r_) * 11), G - 6 + round(math.sin(r_) * 4)
    rect(sx_ - 2, sy_ - 1, 5, 3, STONE[3] if a > 180 else STONE[2]); box(sx_ - 2, sy_ - 1, 5, 3, STONE[0])
for k in range(14):
    px(cx - 7 + k, G - 4 - k // 3, WOOD[1]); px(cx - 7 + k, G - 3 - k // 3, WOOD[0])
    px(cx + 7 - k, G - 4 - k // 3, WOOD[2]); px(cx + 7 - k, G - 3 - k // 3, WOOD[0])
for yy in range(G - 20, G - 4):                              # flames
    t = (G - 4 - yy) / 16
    half = 6 * (1 - t) ** 0.8
    for xx in range(round(cx - half), round(cx + half) + 1):
        wob = math.sin(yy * 0.9 + xx * 0.5)
        if abs(xx - cx) <= half * (0.75 + 0.25 * wob):
            k = 4 if abs(xx - cx) < half * 0.3 and t < 0.6 else 3 if abs(xx - cx) < half * 0.6 else 2
            px(xx, yy, FIRE[k])
px(cx + 3, G - 24, FIRE[3]); px(cx - 2, G - 27, FIRE[2])

# --- Pumpkin patch: pumpkins, leaves, curly vines --------------------
x, G = 262, G2
for _ in range(30):
    lx, ly = x + random.randrange(0, 56), G - random.randrange(2, 18)
    ellipse_fill(lx, ly, 3, 2, lambda x_, y_, v: LEAF[1] if v > 0.7 else LEAF[3] if y_ < ly else LEAF[2])
for (pcx, pcy, pr) in ((x + 12, G - 6, 7), (x + 30, G - 10, 6), (x + 46, G - 5, 8), (x + 24, G - 2, 5)):
    for yy in range(pcy - pr, pcy + pr):
        for xx in range(pcx - pr - 2, pcx + pr + 3):
            v = ((xx - pcx) / (pr + 2)) ** 2 + ((yy - pcy) / pr) ** 2
            if v <= 1:
                rib = abs(((xx - pcx) / (pr + 2) * 2.5) % 1 - 0.5) > 0.42
                lt = -(xx - pcx) * 0.5 - (yy - pcy)
                c = PUMPKIN[0] if v > 0.85 else PUMPKIN[1] if rib else PUMPKIN[4] if lt > pr * 0.9 else \
                    PUMPKIN[3] if lt > 0 else PUMPKIN[2]
                px(xx, yy, c)
    vline(pcx, pcy - pr - 2, 3, LEAF[1]); px(pcx + 1, pcy - pr - 2, LEAF[2])

# --- Wheelbarrow: tray with soil + flowers, front wheel, handles -----
x, G = 332, G2
cast_shadow(x, G, 42, 18)
wheel(x + 6, G - 6, 6)
for yy in range(G - 20, G - 8):                              # tray (trapezoid)
    t = (yy - (G - 20)) / 12
    x0 = x + 4 + round(t * 4)
    x1 = x + 34 - round(t * 3)
    for xx in range(x0, x1):
        c = RUST[2] if yy > G - 16 else (60, 38, 26, 255)
        if yy == G - 16:
            c = RUST[3]
        px(xx, yy, c)
    px(x0, yy, RUST[0]); px(x1, yy, RUST[0])
hline(x + 4, G - 20, 31, RUST[0]); hline(x + 8, G - 8, 24, RUST[0])
bush(x + 8, G - 26, 12, 8, LEAF, PINK)
bush(x + 20, G - 25, 12, 8, LEAF, MUSTARD)
for k in range(10):                                          # handles + leg
    px(x + 32 + k, G - 13 + k // 4, WOOD[2]); px(x + 32 + k, G - 12 + k // 4, WOOD[0])
vline(x + 30, G - 8, 8, WOOD[0])

# --- Chalkboard sandwich sign -----------------------------------------
x, G = 386, G2
cast_shadow(x, G, 22, 30)
for k in range(28):                                          # A-frame legs
    px(x + k // 7, G - 28 + k, WOOD[1]); px(x + 21 - k // 7, G - 28 + k, WOOD[1])
rect(x + 2, G - 28, 18, 20, CHALK[2]); box(x + 2, G - 28, 18, 20, WOOD[1]); box(x + 1, G - 29, 20, 22, WOOD[0])
pk.pixel_text(x + 4, G - 25, "TEA", CHALK[4])
for k in range(3):
    hline(x + 5, G - 18 + k * 3, 6 + (k * 5) % 7, CHALK[3])
px(x + 15, G - 15, PINK[3]); px(x + 16, G - 15, PINK[3]); px(x + 15, G - 14, PINK[3])

# --- Flower cart: little wooden cart full of pots ---------------------
x, G = 424, G2
cast_shadow(x, G, 48, 26)
rect(x, G - 20, 40, 10, WOOD[2]); tex_planks(x, G - 20, 40, 10, WOOD); box(x, G - 20, 40, 10, WOOD[0])
rect(x, G - 24, 40, 4, WOOD[3]); box(x, G - 24, 40, 4, WOOD[0])
for k, fl in enumerate((PINK, MUSTARD, PLUM, WHITE, PINK)):
    pxx = x + 2 + k * 8
    rect(pxx, G - 28, 6, 5, BRICK[2]); box(pxx, G - 28, 6, 5, BRICK[0])
    bush(pxx - 1, G - 35, 8, 8, LEAF, fl)
wheel(x + 10, G - 6, 6)
wheel(x + 32, G - 6, 6)
for k in range(10):
    px(x + 40 + k, G - 16 - k // 3, WOOD[2]); px(x + 40 + k, G - 15 - k // 3, WOOD[0])

save_sheet("original_props2", 206)
