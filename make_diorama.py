"""Build diorama.html: packs every sprite (+ its ground shadow) from the
original_* sheets, plus generated trees / bushes / rocks / flowers, into one
atlas, and injects it (base64 PNG + JSON) into diorama_template.html.
Re-run after changing any sheet."""
import base64
import io
import json
import math
import random

import numpy as np
from PIL import Image, ImageDraw

SRC = {n: (Image.open(f"original_{n}.png").convert("RGBA"),
           Image.open(f"original_{n}_shadows.png").convert("RGBA"))
       for n in ("buildings", "buildings2", "houses", "houses2", "props", "props2")}

# (id, label, category, sheet, crop box, glow points [(x,y) rel. to crop])
CATALOG = [
    ("bakery", "Bakery", "Buildings", "buildings", (7, 36, 152, 231), []),
    ("library", "Library", "Buildings", "buildings", (152, 28, 316, 231), []),
    ("forge", "Forge", "Buildings", "buildings", (325, 30, 470, 234), []),
    ("greenhouse", "Florist", "Buildings", "buildings", (7, 268, 150, 431), []),
    ("thatch", "Thatched Cottage", "Buildings", "buildings", (151, 270, 277, 431), []),
    ("post", "Post Office", "Buildings", "buildings", (279, 244, 421, 431), []),
    ("blue", "Blue House", "Houses", "houses", (7, 44, 155, 238), []),
    ("starter", "Starter Cottage", "Houses", "houses", (165, 96, 268, 240), []),
    ("farm", "Farmhouse", "Houses", "houses", (279, 70, 458, 235), []),
    ("stone", "Stone Cottage", "Houses", "houses", (5, 258, 132, 433), []),
    ("town", "Townhouses", "Houses", "houses", (138, 282, 280, 423), []),
    ("cabin", "Log Cabin", "Houses", "houses", (293, 258, 462, 427), []),
    ("manor", "Brick Manor", "Houses", "houses2", (8, 27, 169, 233), []),
    ("seaside", "Seaside Cottage", "Houses", "houses2", (184, 90, 291, 235), []),
    ("tudor", "Tudor House", "Houses", "houses2", (298, 31, 454, 230), []),
    ("narrow", "Tall House", "Houses", "houses2", (10, 259, 91, 422), []),
    ("aframe", "A-Frame Cabin", "Houses", "houses2", (104, 266, 221, 422), []),
    ("gardener", "Gardener's Cottage", "Houses", "houses2", (240, 270, 382, 437), []),
    ("shed", "Garden Shed", "Houses", "houses2", (396, 333, 475, 422), []),
    ("well", "Well", "Props", "props", (14, 30, 67, 115), []),
    ("stall", "Market Stall", "Props", "props", (76, 48, 168, 115), []),
    ("cart", "Hand Cart", "Props", "props", (176, 73, 228, 116), []),
    ("notice", "Notice Board", "Props", "props", (232, 57, 277, 115), []),
    ("sign", "Signpost", "Props", "props", (278, 57, 341, 115), []),
    ("trough", "Trough", "Farm", "props", (341, 85, 387, 115), []),
    ("hay", "Haystack", "Farm", "props", (389, 70, 439, 117), []),
    ("bales", "Hay Bales", "Farm", "props", (450, 86, 498, 115), []),
    ("fence", "Rail Fence", "Farm", "props", (9, 162, 97, 191), []),
    ("wall", "Stone Wall", "Props", "props", (109, 165, 171, 191), []),
    ("hedge", "Hedge", "Props", "props", (180, 160, 236, 191), []),
    ("planters", "Planters", "Props", "props", (248, 164, 300, 193), []),
    ("stump", "Stump & Axe", "Props", "props", (307, 156, 334, 191), []),
    ("logs", "Log Pile", "Props", "props", (334, 162, 359, 179), []),
    ("barrels", "Barrels & Crates", "Props", "props", (378, 158, 424, 193), []),
    ("lamp", "Lamp Post", "Props", "props", (432, 118, 451, 191), [(9, 6)]),
    ("bench", "Bench", "Props", "props", (451, 168, 495, 191), []),
    ("mailbox", "Post Box & Bench", "Props", "buildings", (421, 395, 500, 428), []),
    ("inn", "Inn", "Buildings", "buildings2", (2, 28, 175, 229), []),
    ("store", "General Store", "Buildings", "buildings2", (175, 49, 330, 229), []),
    ("windmill", "Windmill", "Buildings", "buildings2", (354, 62, 468, 229), []),
    ("chapel", "Chapel", "Buildings", "buildings2", (8, 257, 122, 433), []),
    ("barn", "Barn", "Buildings", "buildings2", (134, 229, 308, 427), []),
    ("fishshack", "Fishmonger", "Buildings", "buildings2", (312, 286, 437, 430), []),
    ("fountain", "Fountain", "Props", "props2", (8, 48, 81, 111), []),
    ("statue", "Globe Statue", "Props", "props2", (85, 51, 121, 111), []),
    ("arch", "Rose Arch", "Props", "props2", (127, 44, 182, 111), []),
    ("laundry", "Laundry Line", "Props", "props2", (228, 64, 312, 111), []),
    ("rowboat", "Rowboat", "Props", "props2", (6, 168, 71, 200), []),
    ("dock", "Dock", "Props", "props2", (79, 162, 152, 200), []),
    ("picnic", "Picnic Table", "Props", "props2", (157, 165, 210, 201), []),
    ("campfire", "Campfire", "Props", "props2", (211, 165, 248, 206), []),
    ("chalk", "Chalkboard", "Props", "props2", (383, 163, 411, 199), []),
    ("flowercart", "Flower Cart", "Props", "props2", (420, 157, 478, 200), []),
    ("scarecrow", "Scarecrow", "Farm", "props2", (183, 51, 224, 111), []),
    ("coop", "Chicken Coop", "Farm", "props2", (317, 46, 380, 117), []),
    ("pump", "Water Pump", "Farm", "props2", (380, 66, 411, 111), []),
    ("hives", "Beehives", "Farm", "props2", (414, 60, 472, 111), []),
    ("pumpkins", "Pumpkin Patch", "Farm", "props2", (258, 173, 324, 202), []),
    ("barrow", "Wheelbarrow", "Farm", "props2", (328, 166, 378, 200), []),
]

sprites = []   # (id, label, cat, sprite_img, shadow_img, glows)
for sid, label, cat, sheet, box, glows in CATALOG:
    spr, sh = SRC[sheet]
    x0, y0, x1, y1 = box
    im = spr.crop(box)
    shadow = sh.crop((x0, y0, x1 + 10, y1 + 6))
    sprites.append((sid, label, cat, im, shadow, glows))

# ---------------------------------------------------------------- nature
src = open("make_scene.py", encoding="utf-8").read()
ns = {"math": math, "random": random, "np": np, "Image": Image}
exec("from scipy import ndimage\n" + src[src.index("def hx("):src.index("# ---------------------------------------------------------------- ground")]
     if "# ---------------------------------------------------------------- ground" in src else
     "from scipy import ndimage\n" + src[src.index("def hx("):src.index("# ------------------------------------------------------------------ ground")], ns)
exec(src[src.index("def tree_img("):src.index("def add_tree(")], ns)


def blob_shadow(w, h, r, foot_x):
    """Shadow image the same size as the sprite (+10, +6): ellipse at foot."""
    im = Image.new("RGBA", (w + 10, h + 6), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([foot_x - r * 0.9 + 3, h - 1 - r * 0.32, foot_x + r * 1.1 + 3, h - 1 + r * 0.3],
                               fill=(40, 20, 50, 95))
    return im


for i, (kind, r) in enumerate((("oak", 18), ("oak", 24), ("oak", 30), ("oak2", 20), ("oak2", 28),
                                ("pine", 18), ("pine", 24), ("pine", 30))):
    im = ns["pine_img"](r, 100 + i) if kind == "pine" else \
        ns["tree_img"](r, ns["LEAF2"] if kind == "oak2" else ns["LEAF"], 100 + i)
    bb = im.getbbox()
    im = im.crop((0, 0, im.width, bb[3]))
    label = {"oak": "Oak", "oak2": "Birch", "pine": "Pine"}[kind] + " " + ("S" if r < 21 else "M" if r < 27 else "L")
    sprites.append((f"tree{i}", label, "Nature", im, blob_shadow(im.width, im.height, r, im.width // 2), []))

# small nature bits drawn with the kit (onto its 512 canvas, then cropped)
import pixelkit as pk  # noqa: E402
from pixelkit import LEAF, PINK, MUSTARD, PLUM, STONE, WHITE, bush, px, mix  # noqa: E402

pk.random.seed(9)


def kit_piece(fn, box):
    pk.img.paste((0, 0, 0, 0), (0, 0, pk.W, pk.H))
    fn()
    im = pk.img.crop(box)
    bb = im.getbbox()
    return im.crop((bb[0], bb[1], bb[2], bb[3]))


def rocks():
    for (cx, cy, rx, ry) in ((20, 20, 9, 6), (32, 23, 6, 4), (12, 25, 4, 3)):
        for yy in range(cy - ry, cy + ry + 1):
            for xx in range(cx - rx, cx + rx + 1):
                v = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
                if v <= 1 and yy <= cy + ry - 1:
                    edge = v > 0.75
                    lit = (xx - cx) / rx + (yy - cy) / ry < -0.5
                    px(xx, yy, STONE[0] if edge else STONE[4] if lit else
                       STONE[3] if (xx - cx) < 0 and yy < cy else STONE[2] if yy < cy + 2 else STONE[1])


def flowers():
    rnd = random.Random(4)
    for _ in range(26):
        x, y = rnd.randrange(4, 36), rnd.randrange(14, 26)
        px(x, y + 1, (46, 90, 48, 255))
        px(x, y, (78, 132, 62, 255))
        c = rnd.choice((PINK[3], MUSTARD[3], WHITE[3], PLUM[3]))
        px(x, y - 1, c)
        px(x - 1, y - 1, mix(c, (0, 0, 0, 255), 0.2))


def mushrooms():
    for (cx, cy) in ((10, 20), (17, 22), (24, 19)):
        pk.rect(cx - 1, cy, 2, 3, WHITE[3])
        for xx in range(cx - 3, cx + 4):
            pk.vline(xx, cy - 2 + (abs(xx - cx) == 3), 2, (200, 60, 50, 255))
        px(cx - 1, cy - 2, WHITE[4])
        px(cx + 1, cy - 1, WHITE[4])


for sid, label, fn in (("bush1", "Bush", lambda: bush(4, 4, 26, 20, LEAF, None)),
                       ("bush2", "Rose Bush", lambda: bush(4, 4, 24, 18, LEAF, PINK)),
                       ("bush3", "Yellow Bush", lambda: bush(4, 4, 30, 22, LEAF, MUSTARD)),
                       ("rocks", "Rocks", rocks),
                       ("flowers", "Wildflowers", flowers),
                       ("mush", "Mushrooms", mushrooms)):
    im = kit_piece(fn, (0, 0, 48, 40))
    r = im.width // 2
    sprites.append((sid, label, "Nature", im, blob_shadow(im.width, im.height, r * 0.9, im.width // 2), []))

# ---------------------------------------------------------------- night glow
from scipy import ndimage as _nd  # noqa: E402

GLASS_C = {c[:3] for ramp_ in (pk.HOUSEGLASS, pk.GLASS, pk.GHGLASS) for c in ramp_[2:]}
LAMP_C = {pk.FIRE[3][:3], pk.FIRE[4][:3]}


def glow_parts(im, cat):
    a = np.array(im)
    rgb = [tuple(p) for p in a[:, :, :3].reshape(-1, 3)]
    opaque = a[:, :, 3].reshape(-1) > 0
    glass = np.array([o and c in GLASS_C for c, o in zip(rgb, opaque)]).reshape(a.shape[:2])
    lamp = np.array([o and c in LAMP_C for c, o in zip(rgb, opaque)]).reshape(a.shape[:2])
    pts = []
    lab, n = _nd.label(_nd.binary_dilation(lamp, iterations=1))
    for k in range(1, n + 1):
        ys, xs = np.nonzero((lab == k) & lamp)
        if len(ys) >= 4:
            pts.append([int(xs.mean()), int(ys.mean()), int(min(20, 6 + len(ys) ** 0.5 * 2))])
    if cat == "Nature":
        return None, pts
    m = glass | lamp
    if not m.any():
        return None, pts
    g = np.zeros_like(a)
    g[m] = (255, 206, 120, 255)
    g[lamp] = (255, 236, 170, 255)
    return Image.fromarray(g), pts


glows = {}
for (sid, label, cat, im, sh, _) in sprites:
    glows[sid] = glow_parts(im, cat)

# ---------------------------------------------------------------- pack atlas
AW = 1024
x = y = row_h = 0
rects = []
cells = []
for (sid, label, cat, im, sh, _) in sprites:
    parts = (im, sh) + ((glows[sid][0],) if glows[sid][0] is not None else ())
    for part in parts:
        w, h = part.size
        if x + w + 1 > AW:
            x, y, row_h = 0, y + row_h + 1, 0
        cells.append((part, x, y))
        rects.append((x, y, w, h))
        x += w + 1
        row_h = max(row_h, h)
atlas = Image.new("RGBA", (AW, y + row_h + 1), (0, 0, 0, 0))
for part, ax, ay in cells:
    atlas.paste(part, (ax, ay))
meta = []
ri = 0
for (sid, label, cat, im, sh, _) in sprites:
    gim, pts = glows[sid]
    s_, d_ = rects[ri], rects[ri + 1]
    ri += 2
    g_ = None
    if gim is not None:
        g_ = rects[ri]
        ri += 1
    meta.append({"id": sid, "name": label, "cat": cat, "s": s_, "d": d_, "g": g_, "lights": pts})

buf = io.BytesIO()
atlas.save(buf, "PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
html = open("diorama_template.html", encoding="utf-8").read()
html = html.replace("__ATLAS_PNG__", b64).replace("__ATLAS_META__", json.dumps(meta))
open("diorama.html", "w", encoding="utf-8").write(html)
print(f"atlas {atlas.size}, {len(meta)} sprites, html {len(html) // 1024} KB")

# ---------------------------------------------------------------- PWA build
# A separate phone-friendly copy (touch controls, installable, offline) in
# pwa/. diorama.html above is left exactly as it was.
import os  # noqa: E402

PWA = "pwa"
os.makedirs(f"{PWA}/icons", exist_ok=True)
VERSION = __import__("hashlib").md5(b64.encode()).hexdigest()[:8]

head = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Tiny Town">"""
sw_reg = """<script>
if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
  window.addEventListener("load", () => navigator.serviceWorker.register("sw.js"));
}
</script>"""
page = open("diorama_pwa_template.html", encoding="utf-8").read()
page = (page.replace("__ATLAS_PNG__", b64).replace("__ATLAS_META__", json.dumps(meta))
        .replace("<!--PWA_HEAD-->", head).replace("<!--PWA_SW-->", sw_reg))
open(f"{PWA}/index.html", "w", encoding="utf-8").write(page)

manifest = {
    "name": "Tiny Town Diorama",
    "short_name": "Tiny Town",
    "description": "Build a little pixel-art town diorama.",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "any",
    "background_color": "#1c1a24",
    "theme_color": "#1c1a24",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
open(f"{PWA}/manifest.webmanifest", "w", encoding="utf-8").write(json.dumps(manifest, indent=2))

open(f"{PWA}/sw.js", "w", encoding="utf-8").write(f"""// Offline cache for Tiny Town Diorama. The cache name changes whenever the
// art changes, so a rebuilt game replaces the old one on the next visit.
const CACHE = "tiny-town-{VERSION}";
const FILES = ["./", "index.html", "manifest.webmanifest", "icons/icon-192.png",
               "icons/icon-512.png", "icons/icon-maskable-512.png", "icons/apple-touch-icon.png"];
self.addEventListener("install", e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
}});
self.addEventListener("activate", e => {{
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
}});
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET") return;
  e.respondWith(caches.match(e.request, {{ignoreSearch: true}}).then(hit => hit || fetch(e.request).then(res => {{
    if (res.ok && new URL(e.request.url).origin === location.origin) {{
      const copy = res.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy));
    }}
    return res;
  }}).catch(() => caches.match("index.html"))));
}});
""")


def make_icon(size, safe):
    """A little diorama block with a cottage and a tree, pixel-scaled."""
    base = 64                                   # draw at 64px, scale up crisply
    im = Image.new("RGBA", (base, base), (28, 26, 36, 255))
    dr = ImageDraw.Draw(im)
    pad = round(base * (1 - safe) / 2)
    bw, bx = base - 2 * pad - 4, pad + 2
    top, face = base - pad - 22, 7
    dr.rectangle([bx, top, bx + bw - 1, top + 12], fill=(78, 128, 62, 255))
    dr.rectangle([bx, top, bx + bw - 1, top], fill=(98, 148, 74, 255))
    dr.rectangle([bx, top + 13, bx + bw - 1, top + 13 + face - 3], fill=(122, 86, 54, 255))
    dr.rectangle([bx, top + 13 + face - 2, bx + bw - 1, top + 13 + face], fill=(92, 58, 34, 255))
    dr.rectangle([bx, top, bx + bw - 1, top + 13 + face], outline=(40, 24, 18, 255))
    pick = {m[0]: m for m in sprites}
    for sid, cx_, foot, k in (("starter", 0.42, top + 10, 0.30), ("tree1", 0.80, top + 10, 0.42)):
        spr = pick[sid][3]
        w_, h_ = max(1, round(spr.width * k)), max(1, round(spr.height * k))
        small = spr.resize((w_, h_), Image.NEAREST)
        im.alpha_composite(small, (round(bx + bw * cx_ - w_ / 2), foot - h_))
    return im.resize((size, size), Image.NEAREST)


make_icon(192, 0.92).save(f"{PWA}/icons/icon-192.png")
make_icon(512, 0.92).save(f"{PWA}/icons/icon-512.png")
make_icon(512, 0.72).save(f"{PWA}/icons/icon-maskable-512.png")
make_icon(180, 0.86).convert("RGB").save(f"{PWA}/icons/apple-touch-icon.png")
open(f"{PWA}/.nojekyll", "w").close()
print(f"pwa/ built (cache {VERSION})")
