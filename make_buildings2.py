"""Second original buildings sheet (original_buildings2.png): inn, general
store, windmill, chapel, barn, fishmonger's shack. Same rules as the other
sheets: 3/4 top-down, reference-style front gables, coloured outlines,
light from the top-left."""
from housekit import *  # noqa: F401,F403
import pixelkit as pk

random.seed(77)

OLIVE = ramp("1e2414", "4a5a2a", "66783a", "8a9c4e", "bccc78")
CHAR = ramp("181826", "3e3e56", "56566e", "76768e", "a8a8be")
BARN = ramp("3a1014", "7e2226", "a2342e", "c4523e", "e48262")
DRIFT = ramp("22282e", "4e5a64", "6e7c86", "92a0a8", "c4d0d4")   # weathered boards
FISH = ramp("1e2a3a", "4a6a84", "7a9cb4", "a8c8dc", "e0f0f8")
LEMON = ramp("5a4a1a", "c8a83e", "e2c862", "f2e08a", "fff4c0")
APPLE = ramp("3a0c14", "8a1e22", "c03a32", "e0624a", "ffb090")


def wall(x, y, w, h, tex, m):
    tex(x, y, w, h, m)
    box(x, y, w, h, m[0])
    shade_right(x, y, w, h, m, 3)


def steps(cx, ground, w, m=STONE, n=2):
    for k in range(n):
        sw = w + k * 4
        rect(cx - sw // 2, ground + k * 3, sw, 3, m[3 - k])
        hline(cx - sw // 2, ground + k * 3, sw, m[4])
        box(cx - sw // 2, ground + k * 3, sw, 3, m[0])


def fish(x, y, m=FISH, left=True):
    """A 9px fish lying on its side."""
    body = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1),
            (1, 2), (2, 2), (3, 2), (4, 2), (5, 2)]
    for ox, oy in body:
        px(x + ox, y + oy, m[3] if oy == 0 else m[2] if oy == 1 else m[1])
    for ox, oy in ((7, 0), (7, 2), (8, 0), (8, 2), (7, 1)):
        px(x + ox, y + oy, m[1])
    px(x + 1, y + 1, m[0])
    px(x + 3, y, m[4])


G1, G2 = 224, 424

# --- 1. Inn: stone ground floor, plaster upper floor, hanging sign -----
x, w, G = 16, 140, G1
cx = x + w // 2
cast_shadow(x, G, w, 190)
wy = G - 88
wall(x, G - 40, w, 40, tex_stone, STONE)
wall(x, wy, w, 48, tex_stucco, CREAM)
rect(x - 1, G - 41, w + 2, 3, WOOD[2]); hline(x - 1, G - 41, w + 2, WOOD[3]); box(x - 1, G - 41, w + 2, 3, WOOD[0])
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 58, wy, CLAY, pat_stucco(CREAM), finial=MUSTARD)
chimney_on(r, x + 16, 12, 18)
chimney_on(r, x + w - 28, 12, 18)
window(cx - 8, G - 108, 16, 14, WOOD, curtains=PINK)
for wx in (cx - 34, cx - 9, cx + 16):
    window(wx, G - 84, 18, 18, WOOD, curtains=CREAM, shutters=NAVY, box_flowers=PINK)
door(cx - 10, G - 34, 20, 34, WOOD, arch=True, trim=STONE)
for wx in (x + 10, x + w - 38):
    window(wx, G - 32, 28, 18, WOOD, curtains=MUSTARD, items=None)
hanging_sign(x + w, G - 64, "INN", board=CREAM, ink=CLAY[0])
wall_lamp(cx - 18, G - 30)
wall_lamp(cx + 13, G - 30)
barrel(x - 12, G - 16)
ivy(x + 2, G, 26, 10)
grime(x, G, w)

# --- 2. General store: boardwalk, big display windows, awning ----------
x, w, G = 190, 120, G1
cx = x + w // 2
cast_shadow(x, G, w, 170)
wy = G - 76
wall(x, wy, w, 76, tex_clapboard, LEMON)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 54, wy, OLIVE, pat_clapboard(LEMON), finial=MUSTARD)
chimney_on(r, x + w - 24, 10, 14)
window(cx - 8, G - 84, 16, 12, WHITE)
text_board(cx, G - 60, "GENERAL STORE", board=CREAM, ink=OLIVE[0])


def goods(gx, gy, gw):
    for k in range(gx + 2, gx + gw - 4, 7):
        crate_c = random.choice((APPLE, MUSTARD, LEAF, CREAM))
        rect(k, gy - 4, 6, 4, WOOD[1]); box(k, gy - 4, 6, 4, WOOD[0])
        for ox in range(1, 5):
            px(k + ox, gy - 5, crate_c[2 + ox % 2])


for wx in (x + 8, x + w - 44):
    window(wx, G - 40, 36, 22, WHITE)
    goods(wx + 2, G - 20, 32)
door(cx - 9, G - 36, 18, 36, OLIVE, trim=WHITE, glass=True)
awning(x + 4, G - 50, 44, OLIVE, WHITE)
awning(x + w - 48, G - 50, 44, OLIVE, WHITE)
rect(x - 4, G - 4, w + 8, 6, WOOD[3])                    # boardwalk
for k in range(x - 4, x + w + 4, 6):
    vline(k, G - 4, 6, WOOD[1])
hline(x - 4, G - 4, w + 8, WOOD[4])
box(x - 4, G - 4, w + 8, 7, WOOD[0])
crate(x + w + 2, G - 14)
sack(x + w + 4, G - 26)
barrel(x - 14, G - 16)
grime(x, G, w, 3)

# --- 3. Windmill: tapered stone tower, cap, lattice sails --------------
cx, G = 410, G1
bw, tw, th = 60, 36, 112
cast_shadow(cx - bw // 2, G, bw, 160)
top = G - th
for yy in range(top, G):
    t = (yy - top) / th
    half = (tw + (bw - tw) * t) / 2
    for xx in range(round(cx - half), round(cx + half)):
        c = pat_stone(STONE)(xx, yy)
        rel = (xx - (cx - half)) / (2 * half)
        if rel > 0.72:
            c = mix(c, STONE[0], 0.38)
        elif rel < 0.15:
            c = mix(c, STONE[4], 0.2)
        px(xx, yy, c)
    px(round(cx - half) - 1, yy, STONE[0])
    px(round(cx + half), yy, STONE[0])
hline(cx - bw // 2, G - 1, bw, STONE[0])
foundation(cx - bw // 2, G - 4, bw)
door(cx - 8, G - 28, 16, 28, WOOD, arch=True, trim=STONE)
window(cx - 5, G - 64, 10, 12, WOOD)
window(cx - 4, G - 92, 8, 9, WOOD)
for yy in range(top - 22, top + 4):                       # conical cap
    t = (yy - (top - 22)) / 26
    half = 4 + t * (tw / 2 + 4)
    for xx in range(round(cx - half), round(cx + half) + 1):
        rel = (xx - (cx - half)) / (2 * half)
        k = 3 if rel < 0.3 else 2 if rel < 0.65 else 1
        if (yy - top) % 5 == 0:
            k = max(0, k - 1)
        px(xx, yy, CHAR[k])
    px(round(cx - half), yy, CHAR[0])
    px(round(cx + half), yy, CHAR[0])
hline(cx - tw // 2 - 4, top + 4, tw + 9, CHAR[0])
vline(cx, top - 28, 6, WOOD[1]); px(cx, top - 29, MUSTARD[3])
hub_x, hub_y = cx, top + 6
for ang in (40, 130, 220, 310):                           # four sails
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    for yy in range(hub_y - 72, hub_y + 73):
        for xx in range(hub_x - 72, hub_x + 73):
            dx, dy = xx - hub_x, yy - hub_y
            u = dx * ux + dy * uy
            v = dx * vx + dy * vy
            if 0 <= u <= 68 and -1.2 <= v <= 1.2:
                px(xx, yy, WOOD[0] if abs(v) > 0.6 else WOOD[2])
            elif 12 <= u <= 66 and 1.2 < v <= 13:
                if v > 12 or u > 65 or round(u) % 7 == 0 or abs(v - 7) < 0.5:
                    px(xx, yy, WOOD[1] if v < 12.5 else WOOD[0])
                else:
                    px(xx, yy, CREAM[3] if (ang in (130, 220)) == (u < 46) else CREAM[2])
for yy in range(hub_y - 3, hub_y + 4):                    # hub
    for xx in range(hub_x - 3, hub_x + 4):
        dd = math.hypot(xx - hub_x, yy - hub_y)
        if dd <= 3:
            px(xx, yy, WOOD[0] if dd > 2.2 else WOOD[3])
sack(cx + bw // 2 + 2, G - 14)
sack(cx + bw // 2 + 12, G - 14)

# ======================================================== row 2
# --- 4. Chapel: white nave, arched coloured windows, bell tower --------
x, w, G = 20, 88, G2
cx = x + w // 2
cast_shadow(x, G, w, 190)
wy = G - 70
wall(x, wy, w, 70, tex_clapboard, WHITE)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 50, wy, SLATE, pat_clapboard(WHITE), pitch=0.95, finial=None)
bx, bw_ = cx - 9, 18                                      # belfry on the ridge
btop = r.apex - 34
wall(bx, btop, bw_, 30, tex_clapboard, WHITE)
for yy in range(btop + 6, btop + 18):                     # arched opening + bell
    for xx in range(bx + 4, bx + bw_ - 4):
        if yy > btop + 9 or math.hypot(xx - cx + 0.5, yy - btop - 9) < 5:
            px(xx, yy, (30, 24, 40, 255))
for yy in range(btop + 10, btop + 17):
    half = 1 + (yy - btop - 10) * 0.5
    for xx in range(round(cx - half - 0.5), round(cx + half)):
        px(xx, yy, MUSTARD[3] if xx < cx else MUSTARD[2])
hline(cx - 3, btop + 17, 6, MUSTARD[1])
spire(cx, btop, 12, 24, SLATE, finial=MUSTARD)
for yy in range(G - 66, G - 52):                          # rose window
    for xx in range(cx - 7, cx + 8):
        dd = math.hypot(xx - cx, yy - (G - 59))
        if dd <= 7:
            ang_ = math.atan2(yy - (G - 59), xx - cx)
            c = WOOD[0] if dd > 6 else (WHITE[2] if dd < 1.5 or round(ang_ / (math.pi / 3) * 100) % 100 in range(-15, 16)
                                        else (BERRY[3], MUSTARD[3], TEAL[3])[int((ang_ + math.pi) / (2 * math.pi / 3)) % 3])
            px(xx, yy, c)
for wx in (x + 10, x + w - 20):
    arched_window(wx, G - 44, 10, 28, WHITE)
door(cx - 10, G - 36, 10, 36, BERRY, arch=True, trim=WHITE)
door(cx, G - 36, 10, 36, BERRY, arch=True)
steps(cx, G, 28)
bush(x - 8, G - 12, 14, 12, LEAF, PINK)
bush(x + w - 4, G - 12, 14, 12, LEAF, WHITE)
grime(x, G, w, 3)

# --- 5. Barn: red boards, white X doors, hayloft, dark roof ------------
x, w, G = 144, 132, G2
cx = x + w // 2
cast_shadow(x, G, w, 180)
wy = G - 74
wall(x, wy, w, 74, tex_vboards, BARN)
for qx in (x + 2, x + w - 5):
    rect(qx, wy, 3, 74, WHITE[3]); vline(qx + 2, wy, 74, WHITE[1])
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 8, 50, wy, CHAR, pat_vboards(BARN), finial=None)
vline(cx, r.top - 12, 12, STONE[1])                       # weathervane
hline(cx - 5, r.top - 10, 11, STONE[2])
for ox, oy in ((-3, -14), (-2, -14), (-1, -15), (0, -15), (1, -15), (2, -14), (3, -13)):
    px(cx + ox, r.top + oy, STONE[3])
dx0, dw0 = cx - 16, 32                                   # hayloft door
rect(dx0 + 6, G - 98, 20, 18, WOOD[2]); box(dx0 + 6, G - 98, 20, 18, WHITE[3])
for k in range(18):
    px(dx0 + 7 + k, G - 97 + k, WHITE[3])
rect(cx - 1, G - 104, 2, 6, WOOD[0])
hline(cx - 3, G - 104, 7, STONE[1])
for side in (0, 1):                                       # big X-braced doors
    ddx = dx0 + side * 16
    rect(ddx, G - 46, 16, 46, BARN[2])
    tex_vboards(ddx, G - 46, 16, 46, BARN)
    box(ddx, G - 46, 16, 46, WHITE[3])
    box(ddx + 1, G - 45, 14, 44, WHITE[1])
    for k in range(44):
        px(ddx + 1 + k * 14 // 44, G - 45 + k, WHITE[3])
        px(ddx + 14 - k * 14 // 44, G - 45 + k, WHITE[3])
hline(dx0 - 2, G - 48, dw0 + 4, WOOD[0])
for wx in (x + 14, x + w - 30):
    window(wx, G - 50, 16, 14, WHITE)
for (hx_, hy_) in ((x + w + 2, G - 12), (x + w + 2, G - 24), (x + w + 14, G - 12)):  # hay bales
    rect(hx_, hy_, 14, 12, THATCH[2]); rect(hx_, hy_, 14, 3, THATCH[3]); vline(hx_ + 4, hy_, 12, WOOD[1])
    vline(hx_ + 10, hy_, 12, WOOD[1]); box(hx_, hy_, 14, 12, THATCH[0])
grime(x, G, w)

# --- 6. Fishmonger's shack: weathered boards, nets, fish on ice --------
x, w, G = 330, 96, G2
cx = x + w // 2
cast_shadow(x, G, w, 140)
wy = G - 60
wall(x, wy, w, 60, tex_vboards, DRIFT)
foundation(x, G - 4, w)
r = roof_3q(cx, G, w // 2 + 6, 42, wy, SHAKE, pat_vboards(DRIFT), finial=None)
chimney_on(r, x + w - 22, 10, 12, STONE, tex=tex_stone)
window(cx - 7, G - 66, 14, 12, DRIFT)
text_board(cx, G - 50, "FISH", board=WHITE, ink=NAVY[1])
for wx in (x + 4,):                                       # net draped on the wall
    for yy in range(G - 42, G - 18):
        for xx in range(wx, wx + 24):
            sag = round(2 * math.sin((xx - wx) / 24 * math.pi))
            if (xx + yy) % 4 == 0 or (xx - yy) % 4 == 0:
                if yy > G - 42 + sag:
                    px(xx, yy, (190, 176, 140, 255))
    hline(wx, G - 42, 24, WOOD[1])
    for k in range(3):
        d.ellipse([wx + 3 + k * 8, G - 40, wx + 7 + k * 8, G - 36], fill=pk.FIRE[3], outline=WOOD[0])  # floats
door(cx - 8, G - 32, 16, 32, NAVY, trim=DRIFT)
rect(x + w - 40, G - 22, 36, 10, WOOD[2])                 # fish counter
tex_planks(x + w - 40, G - 22, 36, 10, WOOD)
box(x + w - 40, G - 22, 36, 10, WOOD[0])
rect(x + w - 42, G - 28, 40, 6, (220, 236, 244, 255))     # ice
box(x + w - 42, G - 28, 40, 6, FISH[1])
for k in range(4):
    fish(x + w - 40 + k * 9, G - 27 + k % 2)
for k in range(3):                                        # fish hanging from a rail
    fx_ = x + w - 36 + k * 11
    vline(fx_ + 4, G - 46, 4, WOOD[0])
    for oy in range(9):
        for ox in range(3):
            px(fx_ + 3 + ox, G - 42 + oy, FISH[3] if ox == 0 else FISH[2] if ox == 1 else FISH[1])
hline(x + w - 40, G - 46, 36, WOOD[1])
crate(x - 14, G - 14)
grime(x, G, w, 3)

save_sheet("original_buildings2", 436)
