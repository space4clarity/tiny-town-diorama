"""Compose a town landscape from the original sprite sheets.

Ground (grass, dirt paths, cobbled plaza, pond) and trees are painted here;
buildings, houses and props are cut from original_*.png (+ _shadows.png) and
depth-sorted by their foot line. Output: scene.png (1x) + scene_preview.png (2x).
"""
import math
import random

import numpy as np
from PIL import Image
from scipy import ndimage

random.seed(5)
rng = np.random.default_rng(5)
W, H = 870, 672


def hx(s):
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def rampc(*cs):
    return [hx(c) for c in cs]


GRASS = rampc("2a5232", "3e6c36", "4e803e", "62944a", "88b45e")
DIRT = rampc("4a3020", "7a5636", "9a7048", "b48a5a", "d0a874")
COB = rampc("3e3640", "6e6670", "8e8690", "aea6a8", "d0c8c4")
WATER = rampc("16294a", "245080", "3a70a4", "5c9cca", "b4e0f4")
LEAF = rampc("1a3622", "2c5a30", "447a38", "62a044", "9ccc62")
LEAF2 = rampc("1e3420", "3a5a26", "5a7c2e", "82a23a", "bcd068")   # yellow-green oak
PINE = rampc("10282a", "1e4a3a", "2e6648", "468a58", "78b478")
TRUNK = rampc("2a1a14", "5a3a26", "7a5232", "9a6e44", "c09060")
FLOWERS = [hx("fff4e0"), hx("f6d24a"), hx("f08aa0"), hx("b4a0f0")]

# ------------------------------------------------------------------ ground
noise_lo = ndimage.gaussian_filter(rng.random((H, W)), 22)
noise_mid = ndimage.gaussian_filter(rng.random((H, W)), 5)
noise_lo = (noise_lo - noise_lo.mean()) / noise_lo.std()
noise_mid = (noise_mid - noise_mid.mean()) / noise_mid.std()
field = noise_lo * 0.8 + noise_mid * 0.4 + rng.random((H, W)) * 0.3
ground = np.zeros((H, W, 3), np.uint8)
idx = np.digitize(field, [-0.9, 0.25, 1.35])            # 0..3 -> GRASS[1..4]
for k in range(4):
    ground[idx == k] = GRASS[min(4, k + 1)] if k < 3 else GRASS[3]
ground[(idx == 3) & (rng.random((H, W)) < 0.15)] = GRASS[4]


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        ground[y, x] = c


def grass_tuft(x, y):
    for ox, oy, c in ((0, 0, GRASS[1]), (1, 0, GRASS[1]), (-1, -1, GRASS[3]), (0, -1, GRASS[2]),
                      (2, -1, GRASS[3]), (-1, -2, GRASS[4]), (2, -2, GRASS[4]), (0, -2, GRASS[3])):
        put(x + ox, y + oy, c)


for _ in range(W * H // 420):
    grass_tuft(random.randrange(W), random.randrange(H))
for _ in range(W * H // 1600):                          # tiny flowers
    x, y = random.randrange(W), random.randrange(H)
    c = random.choice(FLOWERS)
    put(x, y, c)
    put(x, y + 1, GRASS[0])

# masks for paths / plaza / pond
from PIL import ImageDraw  # noqa: E402

path_img = Image.new("L", (W, H), 0)
pd = ImageDraw.Draw(path_img)
STREET = (236, 266)
pd.rectangle([0, STREET[0], W, STREET[1]], fill=255)
pd.rectangle([0, 456, W, 476], fill=255)                # lower lane
# door paths: (x center, y from, y to)
for (x, y0, y1) in ((88, 266, 456), (262, 266, 456), (612, 266, 456), (742, 266, 456),
                    (84, 476, 652), (556, 476, 652), (744, 476, 652), (450, 456, 500)):
    pd.rectangle([x - 8, y0, x + 8, y1], fill=255)
for (x, y) in ((88, 228), (250, 228), (428, 228), (586, 228), (770, 228)):   # shop thresholds
    pd.rectangle([x - 9, y, x + 9, STREET[0]], fill=255)
plaza_img = Image.new("L", (W, H), 0)
ImageDraw.Draw(plaza_img).rounded_rectangle([352, 262, 548, 460], 10, fill=255)
pond_img = Image.new("L", (W, H), 0)
ImageDraw.Draw(pond_img).ellipse([176, 506, 436, 650], fill=255)
ImageDraw.Draw(pond_img).ellipse([300, 540, 452, 662], fill=255)


def jitter(mask_img, amt=0.35, blur=1.3):
    m = np.array(mask_img, float) / 255
    m = ndimage.gaussian_filter(m + (rng.random(m.shape) - 0.5) * amt, blur)
    return m > 0.5


path = jitter(path_img)
plaza = jitter(plaza_img, 0.2, 0.8)
pond = jitter(pond_img, 0.5, 2.2)
path &= ~plaza & ~pond

# dirt
din = ndimage.distance_transform_edt(path)
dirt = np.zeros((H, W, 3), np.uint8)
dn = noise_mid + rng.random((H, W)) * 0.8
dirt[:] = DIRT[3]
dirt[dn > 1.0] = DIRT[4]
dirt[dn < -0.4] = DIRT[2]
dirt[din < 3] = DIRT[2]
dirt[din < 1.6] = DIRT[1]
ground[path] = dirt[path]
for _ in range(1800):                                  # pebbles
    x, y = random.randrange(W), random.randrange(H)
    if path[y, x] and din[y, x] > 3 and y + 1 < H:
        ground[y, x] = DIRT[4]
        ground[y + 1, x] = DIRT[1]
# grass blades leaning over path edges
edge = path & (din < 1.5)
ys, xs = np.nonzero(edge)
for i in rng.choice(len(ys), len(ys) // 9, replace=False):
    y, x = ys[i], xs[i]
    if y > 0 and not path[y - 1, x]:
        put(x, y, GRASS[3])
        put(x, y + 1, GRASS[2])

# cobbles
pin = ndimage.distance_transform_edt(plaza)
for y in range(H):
    row = y // 6
    for x in range(W):
        if not plaza[y, x]:
            continue
        if pin[y, x] < 2.5:
            ground[y, x] = COB[1] if pin[y, x] < 1.5 else COB[3]
            continue
        sx = (x + (row % 2) * 4) % 8
        sy = y % 6
        stone = ((x + (row % 2) * 4) // 8 * 7 + row * 13) % 5
        if sx == 0 or sy == 0:
            c = COB[1]
        elif sx == 7 or sy == 5:
            c = COB[2] if stone else COB[1]
        elif sx == 1 or sy == 1:
            c = COB[4] if stone % 2 == 0 else COB[3]
        else:
            c = COB[3] if stone in (0, 2) else COB[2]
            if stone == 4:
                c = tuple(int(a * 0.92 + b * 0.08) for a, b in zip(COB[2], DIRT[3]))
        ground[y, x] = c

# pond: sandy rim, wet edge, depth gradient, ripples
win = ndimage.distance_transform_edt(pond)
wout = ndimage.distance_transform_edt(~pond)
rim = (~pond) & (wout < 3.2)
ground[rim] = DIRT[3]
ground[(~pond) & (wout < 1.5)] = DIRT[2]
depth = np.clip(win / 22, 0, 1)
for y, x in zip(*np.nonzero(pond)):
    d = win[y, x]
    if d < 1.5:
        c = DIRT[0]
    elif d < 3:
        c = WATER[3]
    else:
        t = depth[y, x] + (noise_mid[y, x] * 0.08)
        c = WATER[2] if t < 0.45 else WATER[1]
    ground[y, x] = c
for _ in range(70):                                    # ripples / glints
    x, y = random.randrange(180, 450), random.randrange(510, 660)
    L = random.randint(2, 6)
    if all(0 <= x + k < W and pond[y, x + k] and win[y, x + k] > 4 for k in range(L)):
        ground[y, x:x + L] = WATER[4] if random.random() < 0.4 else WATER[3]
for (lx, ly) in ((228, 560), (246, 572), (380, 612), (398, 600), (350, 628), (262, 548)):  # lily pads
    for y in range(ly - 3, ly + 4):
        for x in range(lx - 5, lx + 6):
            v = ((x - lx) / 5) ** 2 + ((y - ly) / 3) ** 2
            if v <= 1 and not (x > lx and abs(y - ly) <= (x - lx) * 0.5):
                put(x, y, LEAF[1] if v > 0.7 else (LEAF[3] if y < ly else LEAF[2]))
    if random.random() < 0.5:
        put(lx - 1, ly - 1, FLOWERS[2])
        put(lx, ly - 1, FLOWERS[0])

scene = Image.fromarray(ground).convert("RGBA")
shadow_layer = np.zeros((H, W), np.uint8)
items = []   # (foot_y, image, x, y)


# ------------------------------------------------------------------ sprites
SHEETS = {n: (Image.open(f"original_{n}.png").convert("RGBA"),
              Image.open(f"original_{n}_shadows.png").convert("RGBA"))
          for n in ("buildings", "houses", "props")}


def place(sheet, box, x, foot, shadow=True):
    spr, sh = SHEETS[sheet]
    x0, y0, x1, y1 = box
    im = spr.crop(box)
    items.append((foot, im, x, foot - (y1 - y0)))
    if shadow:
        sb = sh.crop((x0, y0, x1 + 10, y1 + 6))
        a = np.array(sb)[:, :, 3]
        ty, tx = foot - (y1 - y0), x
        h_, w_ = a.shape
        ys0, xs0 = max(0, ty), max(0, tx)
        ys1, xs1 = min(H, ty + h_), min(W, tx + w_)
        if ys1 > ys0 and xs1 > xs0:
            sub = a[ys0 - ty:ys1 - ty, xs0 - tx:xs1 - tx]
            shadow_layer[ys0:ys1, xs0:xs1] = np.maximum(shadow_layer[ys0:ys1, xs0:xs1], sub)


B = {  # crop boxes on the sheets
    "bakery": (7, 36, 152, 231), "library": (152, 28, 316, 231), "forge": (325, 30, 470, 234),
    "lamp_b": (471, 150, 503, 228), "greenhouse": (7, 268, 150, 431),
    "thatch": (151, 270, 277, 431), "post": (279, 244, 421, 431), "postprops": (421, 395, 500, 428),
}
Hs = {"blue": (7, 44, 155, 238), "starter": (165, 96, 268, 240), "farm": (279, 70, 458, 235),
      "stone": (5, 258, 132, 433), "town": (138, 282, 280, 423), "cabin": (293, 258, 462, 427)}
P = {"well": (14, 30, 67, 115), "stall": (76, 48, 168, 115), "cart": (176, 73, 228, 116),
     "notice": (232, 57, 277, 115), "sign": (278, 57, 341, 115), "trough": (341, 85, 387, 115),
     "hay": (389, 70, 439, 117), "bales": (450, 86, 498, 115), "fence": (9, 162, 97, 191),
     "wall": (109, 165, 171, 191), "hedge": (180, 160, 236, 191), "planters": (248, 164, 300, 193),
     "stump": (307, 156, 334, 191), "logs": (334, 162, 359, 179), "barrels": (378, 158, 424, 193),
     "lamp": (432, 118, 451, 191), "bench": (451, 168, 495, 191)}

# row A: shops along the main street
place("buildings", B["bakery"], 18, 236)
place("buildings", B["library"], 172, 236)
place("buildings", B["post"], 356, 236)
place("buildings", B["forge"], 512, 237)
place("props", P["trough"], 655, 238)
place("buildings", B["greenhouse"], 700, 236)
# row B: houses + market plaza
place("houses", Hs["blue"], 14, 458)
place("houses", Hs["town"], 192, 456)
place("houses", Hs["starter"], 560, 458)
place("houses", Hs["farm"], 680, 456)
place("props", P["stall"], 362, 322)
place("props", P["notice"], 488, 318)
place("props", P["well"], 424, 404)
place("props", P["lamp"], 360, 446)
place("props", P["lamp"], 530, 446)
place("props", P["bench"], 476, 448)
place("props", P["planters"], 364, 360)
place("props", P["barrels"], 498, 372)
place("props", P["cart"], 300, 262)
place("props", P["sign"], 800, 300)
# row C: cottages, pond, farm bits
place("houses", Hs["stone"], 20, 656)
place("houses", Hs["cabin"], 470, 656)
place("buildings", B["thatch"], 680, 656)
place("props", P["stump"], 440, 612)
place("props", P["logs"], 444, 640)
place("props", P["hay"], 806, 640)
place("props", P["fence"], 150, 504)
place("props", P["hedge"], 600, 520)
place("props", P["wall"], 316, 500)
place("props", P["bales"], 820, 560)


# ------------------------------------------------------------------ trees
def tree_img(r, m=LEAF, seed=0):
    rnd = random.Random(seed)
    th = r // 2 + 7
    w, h = 2 * r + 8, 2 * r + th + 4
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    P_ = im.load()
    cx, cy = w // 2, r + 3
    tw = max(4, r // 3)
    tx0 = cx - tw // 2
    for y in range(cy + r // 2, h - 1):
        for x in range(tx0, tx0 + tw):
            t = (x - tx0) / max(1, tw - 1)
            c = TRUNK[3] if t < 0.3 else TRUNK[2] if t < 0.7 else TRUNK[1]
            if (y * 3 + x) % 7 == 0:
                c = TRUNK[1]
            P_[x, y] = c + (255,)
        P_[tx0 - 1, y] = TRUNK[0] + (255,)
        P_[tx0 + tw, y] = TRUNK[0] + (255,)
    for x in range(tx0 - 2, tx0 + tw + 2):            # root flare
        P_[x, h - 2] = (TRUNK[1] if tx0 <= x < tx0 + tw else TRUNK[0]) + (255,)
    clusters = []
    for _ in range(int(r * 0.8) + 4):
        a = rnd.random() * 2 * math.pi
        d = rnd.random() ** 0.6 * r * 0.6
        clusters.append((cx + math.cos(a) * d, cy + math.sin(a) * d * 0.85, r * 0.36 + rnd.random() * r * 0.12))
    clusters.sort(key=lambda c: c[1])
    mask = np.zeros((h, w), bool)
    col = np.zeros((h, w, 3), np.uint8)
    for (ux, uy, ur) in clusters:
        for y in range(int(uy - ur) - 1, int(uy + ur) + 2):
            for x in range(int(ux - ur) - 1, int(ux + ur) + 2):
                if 0 <= x < w and 0 <= y < h:
                    dx, dy = (x - ux) / ur, (y - uy) / ur
                    v = dx * dx + dy * dy
                    if v <= 1:
                        lc = -dx * 0.55 - dy * 0.75
                        g = -(x - cx) / r * 0.35 - (y - cy) / r * 0.7
                        L = lc * 0.6 + g * 0.8
                        if v > 0.78 and dy > 0.2:
                            k = 1
                        elif L > 0.8:
                            k = 4
                        elif L > 0.25:
                            k = 3
                        elif L > -0.35:
                            k = 2
                        else:
                            k = 1
                        col[y, x] = m[k]
                        mask[y, x] = True
    edge = mask & ~ndimage.binary_erosion(mask)
    col[edge] = m[0]
    for y, x in zip(*np.nonzero(mask)):
        P_[int(x), int(y)] = tuple(int(v) for v in col[y, x]) + (255,)
    return im


def pine_img(r, seed=0):
    rnd = random.Random(seed)
    tiers = 5
    hgt = int(r * 2.6)
    w, h = 2 * r + 6, hgt + 10
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    P_ = im.load()
    cx = w // 2
    for y in range(hgt - 4, h - 1):                    # trunk
        for x in range(cx - 2, cx + 2):
            P_[x, y] = (TRUNK[2] if x < cx else TRUNK[1]) + (255,)
        P_[cx - 3, y] = TRUNK[0] + (255,)
        P_[cx + 2, y] = TRUNK[0] + (255,)
    mask = np.zeros((h, w), bool)
    col = np.zeros((h, w, 3), np.uint8)
    for t in range(tiers):
        top = int(t * hgt / (tiers + 0.6))
        bot = int(top + hgt / tiers * 1.25)
        for y in range(top, min(bot, hgt)):
            f = (y - top) / max(1, bot - top)
            half = int(2 + f * r * (0.55 + 0.45 * (t + 1) / tiers))
            for x in range(cx - half, cx + half + 1):
                if 0 <= x < w:
                    dx = (x - cx) / max(1, half)
                    k = 3 if dx < -0.2 else 2 if dx < 0.35 else 1
                    if f > 0.85 and (x + t) % 3 == 0:
                        k = 1                              # ragged tier bottom
                    if dx < -0.6 and f < 0.6:
                        k = 4
                    col[y, x] = PINE[k]
                    mask[y, x] = True
    edge = mask & ~ndimage.binary_erosion(mask)
    col[edge] = PINE[0]
    for y, x in zip(*np.nonzero(mask)):
        P_[int(x), int(y)] = tuple(int(v) for v in col[y, x]) + (255,)
    return im


def add_tree(cx, foot, r, kind="oak", seed=None):
    seed = seed if seed is not None else random.randrange(10 ** 6)
    if kind == "pine":
        im = pine_img(r, seed)
    else:
        im = tree_img(r, LEAF2 if kind == "oak2" else LEAF, seed)
    x, y = cx - im.width // 2, foot - im.height + 1
    items.append((foot, im, x, y))
    sh = Image.new("L", (W, H), 0)                      # blob shadow
    ImageDraw.Draw(sh).ellipse([cx - r * 0.9 + 3, foot - r * 0.32, cx + r * 1.1 + 3, foot + r * 0.3], fill=95)
    np.maximum(shadow_layer, np.array(sh), out=shadow_layer)


# northern tree line (behind the shops)
for i, x in enumerate(range(-14, W + 30, 40)):
    add_tree(x + random.randint(-8, 8), 22 + random.randint(-6, 8), random.randint(26, 32),
             random.choice(("oak", "oak", "oak2", "pine")))
for i, x in enumerate(range(10, W, 38)):
    add_tree(x + random.randint(-6, 6), 58 + random.randint(0, 12), random.randint(20, 26),
             random.choice(("oak", "oak2", "pine")))
# gaps between houses / around the pond / edges
for (cx, foot, r, kind) in ((176, 432, 14, "oak"), (346, 440, 14, "oak2"), (671, 424, 11, "pine"),
                            (6, 540, 22, "pine"), (160, 580, 20, "oak"), (164, 664, 18, "oak2"),
                            (458, 548, 18, "oak"), (290, 690, 24, "oak"), (440, 700, 22, "oak2"),
                            (866, 500, 22, "pine"), (868, 640, 26, "oak"), (650, 616, 16, "oak2"),
                            (566, 512, 15, "oak"), (130, 500, 14, "oak2"), (620, 690, 22, "oak")):
    add_tree(cx, foot, r, kind)

# ------------------------------------------------------------------ composite
shadow_rgba = np.zeros((H, W, 4), np.uint8)
shadow_rgba[..., :3] = (40, 20, 50)
shadow_rgba[..., 3] = (shadow_layer.astype(int) * 0.95).clip(0, 255)
scene.alpha_composite(Image.fromarray(shadow_rgba))
for foot, im, x, y in sorted(items, key=lambda t: t[0]):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(im, (x, y), im)
    scene.alpha_composite(layer)

scene.save("scene.png")
scene.resize((W * 2, H * 2), Image.NEAREST).save("scene_preview.png")
print("saved scene", scene.size)
