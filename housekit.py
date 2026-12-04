"""Shared house parts: materials, clapboard/log walls, porch, fence,
mailbox, house number, bay window, flower bed, stepping stones, moss."""
from pixelkit import *  # noqa: F401,F403
import pixelkit as pk

pk.WINDOW_GLASS = HOUSEGLASS  # homes: light glass ...
pk.FRAME_T = 3                # ... in thick wooden frames

random.seed(21)

# ------------------------------------------------------------ new materials
SKY = ramp("1e2a48", "5274a4", "76a0cc", "9cc0e2", "d0e4f4")     # clapboard
PEACH = ramp("5a2a28", "c8806a", "e8a888", "f6c8a8", "ffe4cc")   # stucco
LOG = ramp("2e1810", "5a3420", "7e4a2c", "a0663a", "c88a52")     # log walls
SHAKE = ramp("2a1a14", "6a4430", "8c603e", "b07e50", "d8a46a")   # wood shingles
MOSS = ramp("1e2a1a", "46643a", "6a8c50", "94b064", "c8d888")    # mossy roof
BERRY = ramp("2a0e1e", "7a2440", "a63a58", "cc5e74", "f0949e")   # roof
CLAY = ramp("3a1410", "8a3a22", "b4552e", "d47a44", "f0a868")
ENDGRAIN = ramp("4a2a14", "a06a34", "c8924a", "e0b46a", "f4d898")

FONT.update({  # digits for house numbers
    "0": [".#.", "#.#", "#.#", "#.#", ".#."], "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["##.", "..#", ".#.", "#..", "###"], "3": ["##.", "..#", ".#.", "..#", "##."],
    "4": ["#.#", "#.#", "###", "..#", "..#"], "5": ["###", "#..", "##.", "..#", "##."],
    "6": [".##", "#..", "##.", "#.#", ".#."], "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": [".#.", "#.#", ".#.", "#.#", ".#."], "9": [".#.", "#.#", ".##", "..#", "##."],
})


# ------------------------------------------------------------ new parts
def tex_clapboard(x, y, w, h, m):
    """Overlapping horizontal boards: lit lower lip, shadow under each lap."""
    rect(x, y, w, h, m[2])
    for r in range(y, y + h, 6):
        hline(x, r, w, m[1])
        hline(x, r + 1, w, mix(m[2], m[1], 0.4))
        hline(x, r + 5, w, m[3])
    for _ in range(w * h // 60):
        px(random.randrange(x, x + w), random.randrange(y, y + h), m[3])
    wear(x, y, w, h, m, 35)


def tex_logs(x, y, w, h, m, ends=ENDGRAIN):
    for r in range(y, y + h, 6):
        hline(x, r, w, m[3])
        hline(x, r + 1, w, m[2])
        hline(x, r + 2, w, m[2])
        hline(x, r + 3, w, m[1])
        hline(x, r + 4, w, m[1])
        hline(x, r + 5, w, m[0])
        for _ in range(w // 24):  # knots
            kx = random.randrange(x + 4, x + w - 4)
            px(kx, r + 2, m[0])
            px(kx + 1, r + 2, m[1])
        for ex in (x - 3, x + w - 3):  # log ends poking out at the corners
            if r + 5 <= y + h:
                d.ellipse([ex, r, ex + 5, r + 5], fill=ends[2], outline=ends[0])
                px(ex + 2, r + 2, ends[1])
                px(ex + 1, r + 1, ends[4])
    wear(x, y, w, h, m, 30)


def porch(x, top_y, w, ground, roof_m, post_m=WHITE, deck_m=WOOD, gap=None, posts=None):
    """Covered front porch in 3/4: roof top visible, deck top visible."""
    # deck: top face with planks, front edge below it
    rect(x - 2, ground - 7, w + 4, 5, deck_m[3])
    for k in range(ground - 7, ground - 2, 2):
        hline(x - 2, k, w + 4, deck_m[2])
    hline(x - 2, ground - 7, w + 4, deck_m[4])
    rect(x - 2, ground - 2, w + 4, 3, deck_m[1])
    box(x - 2, ground - 7, w + 4, 8, deck_m[0])
    # posts
    posts = posts or [x, x + w - 3]
    for p in posts:
        rect(p, top_y + 11, 3, ground - 7 - top_y - 11, post_m[2])
        vline(p, top_y + 11, ground - 7 - top_y - 11, post_m[4])
        vline(p + 2, top_y + 11, ground - 7 - top_y - 11, post_m[1])
        box(p - 1, top_y + 11, 5, ground - 7 - top_y - 11, post_m[0])
    # railing, leaving a gap for the steps
    ry = ground - 17
    for xx in range(x, x + w):
        if gap and gap[0] <= xx < gap[1]:
            continue
        if any(p - 1 <= xx <= p + 3 for p in posts):
            continue
        px(xx, ry, post_m[3])
        px(xx, ry + 1, post_m[1])
        if xx % 4 == 0:
            vline(xx, ry + 2, 8, post_m[2])
            px(xx + 1, ry + 2, post_m[0])
    # roof: hipped, sloping tile plane (12px deep) seen from above, then a
    # thick fascia board whose underside catches a little bounce light
    rt, rh = top_y - 4, 12
    for k in range(rh):
        yy = rt + k
        ins = (rh - 1 - k) // 2                      # hipped ends
        x0, x1 = x - 4 + ins, x + w + 4 - ins
        for xx in range(x0, x1):
            if xx < x0 + 1 or xx >= x1 - 1:
                c = roof_m[0]
            elif xx < x - 4 + 7 - k // 2 and k < rh - 1:
                c = shingle(roof_m, xx, rh - 1 - k, True, sp=4, tw=8)  # lit left hip
                c = mix(c, roof_m[4], 0.2)
            elif xx >= x + w + 4 - 7 + k // 2 and k < rh - 1:
                c = mix(shingle(roof_m, xx, rh - 1 - k, False, sp=4, tw=8), roof_m[0], 0.35)
            else:
                c = shingle(roof_m, xx, rh - 1 - k, True, sp=4, tw=8)
            px(xx, yy, c)
        if k == 0:
            hline(x0, yy, x1 - x0, roof_m[0])
    hline(x - 3 + (rh - 1) // 2, rt + 1, w + 6 - (rh - 1), roof_m[3])   # ridge highlight
    fy = rt + rh                                      # fascia
    rect(x - 4, fy, w + 8, 4, post_m[2])
    hline(x - 4, fy, w + 8, post_m[4])
    hline(x - 4, fy + 3, w + 8, post_m[1])
    box(x - 4, fy - 1, w + 8, 5, post_m[0])
    overlay(x + w - 4, rt, 8, rh + 4, blend(roof_m[0], 60))
    for k in range(7):                                # shaded porch ceiling
        overlay(x, fy + 4 + k, w, 1, (30, 14, 40, 70 - k * 9))
    for p in posts:                                   # post capitals + bases
        rect(p - 2, fy + 4, 7, 2, post_m[3])
        box(p - 2, fy + 4, 7, 2, post_m[0])
        rect(p - 2, ground - 10, 7, 3, post_m[2])
        hline(p - 2, ground - 10, 7, post_m[3])
        box(p - 2, ground - 10, 7, 3, post_m[0])
    if gap:  # steps down from the deck, top faces visible
        sx, sw = gap[0] - 2, gap[1] - gap[0] + 4
        for k, c in enumerate((deck_m[3], deck_m[2])):
            rect(sx - k * 2, ground + 1 + k * 3, sw + k * 4, 3, c)
            hline(sx - k * 2, ground + 1 + k * 3, sw + k * 4, deck_m[4])
            box(sx - k * 2, ground + 1 + k * 3, sw + k * 4, 3, deck_m[0])


def picket_fence(x, ground, w, m=WHITE):
    ground_shadow(x, ground, w)
    for ry in (ground - 10, ground - 5):
        rect(x, ry, w, 2, m[1])
        hline(x, ry, w, m[2])
    for fx in range(x, x + w - 1, 4):
        rect(fx, ground - 12, 3, 12, m[3])
        vline(fx, ground - 12, 12, m[4])
        vline(fx + 2, ground - 12, 12, m[1])
        px(fx + 1, ground - 13, m[3])
        px(fx, ground - 12, m[0])
        px(fx + 2, ground - 12, m[0])
        px(fx + 1, ground - 14, m[0])
        hline(fx, ground - 1, 3, m[0])


def home_mailbox(x, ground, m=BERRY):
    rect(x + 5, ground - 14, 3, 14, WOOD[2])
    vline(x + 5, ground - 14, 14, WOOD[3])
    box(x + 4, ground - 14, 5, 14, WOOD[0])
    rect(x, ground - 22, 13, 8, m[2])
    d.ellipse([x, ground - 25, x + 12, ground - 18], fill=m[3], outline=m[0])
    hline(x + 3, ground - 24, 6, m[4])
    box(x, ground - 21, 13, 8, m[0])
    rect(x + 13, ground - 26, 2, 8, BRICK[3])  # flag
    rect(x + 13, ground - 26, 4, 3, BRICK[3])
    box(x + 13, ground - 26, 4, 3, BRICK[0])
    ground_shadow(x, ground, 16)


def house_number(cx, y, num, board=WHITE, ink=NAVY):
    text_board(cx, y, num, board=board, ink=ink[1])


def bay_window(x, y, w, h, wall_m, roof_m, frame=WHITE):
    """Window box that sticks out from the wall: small roof top visible."""
    overlay(x + w, y + 2, 4, h + 6, (40, 20, 50, 70))
    rect(x, y, w, h + 6, wall_m[2])
    box(x, y, w, h + 6, wall_m[0])
    window(x + 3, y + 3, w - 6, h - 2, frame, curtains=CREAM)
    for r in range(6):  # sloped roof cap seen from above
        c = roof_m[3] if r % 3 == 0 else (roof_m[1] if r % 3 == 2 else roof_m[2])
        hline(x - 2 + r // 3, y - 6 + r, w + 4 - (r // 3) * 2, c)
    box(x - 2, y - 6, w + 4, 6, roof_m[0])
    hline(x - 2, y - 5, w + 4, roof_m[4])


def flower_bed(x, ground, w, flowers=PINK):
    rect(x, ground - 4, w, 4, hx("5a3a2a"))
    hline(x, ground - 4, w, hx("7a5236"))
    box(x, ground - 4, w, 4, WOOD[0])
    bush(x, ground - 12, w, 10, LEAF, flowers)


def stepping_stones(x, ground, n=3):
    for i in range(n):
        sx, sy = x + (i % 2) * 3, ground + 2 + i * 5
        d.ellipse([sx, sy, sx + 9, sy + 4], fill=STONE[3], outline=STONE[0])
        hline(sx + 2, sy + 1, 4, STONE[4])


def moss(xa, ya, xb, yb, n):
    """Raised moss cushions: lit yellow-green top, mid body, dark underside."""
    LIME = (214, 226, 128, 255)
    for _ in range(n):
        mx_, my_ = random.randrange(xa, xb), random.randrange(ya, yb)
        cw = random.choice((3, 4, 5))
        cells = []
        for ox in range(cw):
            top = 0 if 0 < ox < cw - 1 else 1
            for oy in range(top, 3):
                cells.append((mx_ + ox, my_ + oy, oy - top, ox))
        def on_roof(a, b):
            if not (0 <= a < W and 0 <= b + 1 < H):
                return False
            q = img.getpixel((a, b + 1))
            return q[3] and q[1] > q[0] + 8 and q[1] > q[2] + 8   # green tile below
        if not all(img.getpixel((a, b))[3] and on_roof(a, b) for a, b, _, _ in cells
                   if 0 <= a < W and 0 <= b < H) or not all(0 <= a < W and 0 <= b < H for a, b, _, _ in cells):
            continue
        for a, b, k, ox in cells:
            c = (MOSS[4] if ox < cw - 1 else MOSS[3]) if k == 0 else (MOSS[3] if k == 1 else MOSS[1])
            px(a, b, c)
        if random.random() < 0.5:
            px(mx_ + 1, my_, LIME)
        for ox in range(cw):                     # contact shadow on the tiles
            darken_px(mx_ + ox, my_ + 3, 0.3)
