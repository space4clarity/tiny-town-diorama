"""Draws an original residential-houses sprite sheet (original_houses.png).

Same rules as the town buildings: 16px grid, 3/4 top-down view, roofs about
half the building height with front gables receding up-screen, coloured
outlines, hue-shifted 5-step ramps, light from the top-left.
"""
from housekit import *  # noqa: F401,F403
import pixelkit as pk

G1, G2 = 224, 416

# --- 1. Blue clapboard family house: tall gable, full-width porch -------
x, w, G = 16, 128, G1
cast_shadow(x, G, w, 170)
wy = G - 80
tex_vboards(x, wy, w, 80, SKY)
box(x, wy, w, 80, SKY[0])
shade_right(x, wy, w, 80, SKY, 3)
foundation(x, G - 4, w)
for cx_ in (x + 3, x + w - 6):  # corner boards
    rect(cx_, wy, 3, 76, WHITE[3])
    vline(cx_ + 2, wy, 76, WHITE[1])
r = roof_3q(x + w // 2, G, w // 2 + 6, 50, wy, BERRY, pat_vboards(SKY), finial=MUSTARD)
chimney_on(r, x + 18, 12, 18)
window(x + w // 2 - 7, G - 92, 14, 12, WOOD, curtains=PINK)
window(x + w // 2 - 30, G - 72, 18, 18, WOOD, curtains=CREAM, header=WHITE)
window(x + w // 2 + 12, G - 72, 18, 18, WOOD, curtains=CREAM, header=WHITE)
ornament(x + w // 2, G - 66, "wreath", BERRY)
window(x + 14, wy + 50, 24, 18, WOOD, curtains=CREAM)
window(x + w - 38, wy + 50, 24, 18, WOOD, curtains=CREAM)
door(x + w // 2 - 8, wy + 46, 16, 30, BERRY, trim=WHITE, glass=True)
house_number(x + w // 2, wy + 35, "12")
porch(x, wy + 34, w, G, BERRY, WHITE, WOOD, gap=(x + w // 2 - 10, x + w // 2 + 10),
      posts=[x, x + 40, x + w - 43, x + w - 3])
wall_lamp(x + w // 2 + 13, wy + 50)
grime(x, G, w, 4)
flower_bed(x + 2, G + 10, 30, PINK)

# --- 2. Starter cottage: tiny, peach stucco, round window, picket fence --
x, w, G = 176, 80, G1
cast_shadow(x, G, w, 116)
wy = G - 48
tex_stucco(x, wy, w, 48, PEACH)
box(x, wy, w, 48, PEACH[0])
shade_right(x, wy, w, 48, PEACH, 3)
foundation(x, G - 4, w)
r = roof_3q(x + w // 2, G, w // 2 + 6, 38, wy, CLAY, pat_stucco(PEACH), finial=MUSTARD)
chimney_on(r, x + w - 24, 10, 14)
cxw, cyw = x + w // 2, G - 54  # round window in the gable
for yy in range(cyw - 7, cyw + 8):
    for xx in range(cxw - 7, cxw + 8):
        dist = math.hypot(xx - cxw, yy - cyw)
        if dist <= 7:
            c = TEAL[0] if dist > 6 else (WHITE[3] if dist > 4.5 else GLASS[3])
            if dist <= 4.5 and (xx == cxw or yy == cyw):
                c = WHITE[3]
            px(xx, yy, c)
px(cxw - 2, cyw - 2, GLASS[4])
door(x + w // 2 - 7, wy + 18, 14, 30, TEAL, arch=True, trim=CREAM)
window(x + 8, wy + 14, 16, 16, WOOD, box_flowers=MUSTARD, shutters=TEAL)
window(x + w - 24, wy + 14, 16, 16, WOOD, box_flowers=PINK, shutters=TEAL)
wall_lamp(x + w // 2 + 10, wy + 18)
grime(x, G, w, 4)
ivy(x + w - 14, G, 30, 10, flowers=MUSTARD)
picket_fence(x - 8, G + 10, 32)
picket_fence(x + w - 24, G + 10, 32)
stepping_stones(x + w // 2 - 5, G, 2)

# --- 3. Farmhouse: main gable + lower forward wing, bay window, porch --
x, w, G = 288, 160, G1
cast_shadow(x, G, w, 170)
wy = G - 72
tex_clapboard(x, wy, w, 72, CREAM)
box(x, wy, w, 72, CREAM[0])
shade_right(x, wy, w, 72, CREAM, 3)
foundation(x, G - 4, w)
r1 = roof_3q(x + 50, G, 56, 46, wy, SAGE, pat_clapboard(CREAM), finial=WOOD)
chimney_on(r1, x + 18, 12, 16)
window(x + 43, G - 78, 14, 12, WOOD, curtains=PINK)
window(x + 30, G - 62, 16, 14, WOOD, curtains=CREAM, header=WHITE)
window(x + 54, G - 62, 16, 14, WOOD, curtains=CREAM, header=WHITE)
r2 = roof_3q(x + 128, G, 38, 42, wy, SAGE, pat_clapboard(CREAM), depth=30, finial=WOOD)
window(x + 122, G - 58, 12, 12, WOOD, curtains=PINK)
bay_window(x + 110, G - 38, 36, 22, CREAM, SAGE)
window(x + 12, G - 27, 22, 16, WOOD, curtains=CREAM)
door(x + 52, G - 30, 16, 30, MUSTARD, trim=WHITE, glass=True)
porch(x, G - 40, 96, G, SAGE, WHITE, WOOD, gap=(x + 50, x + 70),
      posts=[x, x + 32, x + 93])
wall_lamp(x + 74, G - 26)
grime(x, G, w, 4)
# rocking chair on the porch, between the post and the door
rcx, rcy = x + 37, G - 13                      # seat front-left corner
rect(rcx + 1, rcy - 14, 9, 12, WOOD[0])          # back: frame + 3 slats
for k in range(3):
    vline(rcx + 2 + k * 3, rcy - 13, 10, WOOD[3] if k == 0 else WOOD[2])
hline(rcx + 1, rcy - 14, 9, WOOD[4])
rect(rcx, rcy - 2, 11, 3, WOOD[3])               # seat top face
hline(rcx, rcy - 2, 11, WOOD[4])
box(rcx, rcy - 2, 11, 3, WOOD[0])
rect(rcx + 1, rcy + 1, 9, 1, WOOD[1])            # seat front edge
vline(rcx + 1, rcy + 2, 3, WOOD[0])              # legs
vline(rcx + 9, rcy + 2, 3, WOOD[0])
d.arc([rcx - 3, rcy + 1, rcx + 13, rcy + 6], 20, 160, fill=WOOD[0])  # rocker
rect(rcx + 2, rcy - 4, 7, 2, PINK[2])            # cushion
hline(rcx + 2, rcy - 4, 7, PINK[3])
home_mailbox(x + w + 12, G)

# --- 4. Stone cottage: mossy steep roof, crooked chimney, ivy ------------
x, w, G = 16, 96, G2
cast_shadow(x, G, w, 140)
wy = G - 56
tex_stone(x, wy, w, 56, STONE)
box(x, wy, w, 56, STONE[0])
shade_right(x, wy, w, 56, STONE, 3)
foundation(x, G - 4, w)
r = roof_3q(x + w // 2, G, w // 2 + 8, 40, wy, MOSS, pat_stone(STONE), finial=None)
moss(x - 4, r.top, x + w + 4, G - 42, 38)
# crooked chimney: a fieldstone stack that bows to the right as it climbs
ct = chimney_on(r, x + w - 30, 12, 30, STONE, lean=4)
soft_circle(x + w - 20, ct - 6, 4, (200, 190, 210, 110))
door(x + w // 2 - 8, wy + 22, 16, 34, WOOD, arch=True, trim=STONE)
ornament(x + w // 2, G - 62, "moon", MUSTARD)
window(x + 10, wy + 16, 18, 16, WOOD, box_flowers=PLUM, header=STONE)
window(x + w - 28, wy + 16, 18, 16, WOOD, box_flowers=MUSTARD, header=STONE)
ivy(x + 1, G, 50, 14, flowers=PLUM)
ivy(x + w - 16, G, 34, 14)
grime(x, G, w, 6)
stepping_stones(x + w // 2 - 5, G, 3)
barrel(x + w + 4, G - 16)

# --- 5. Twin townhouses: two narrow attached houses, contrasting colours --
x, w, G = 144, 128, G2
cast_shadow(x, G, w, 150)
for i, (wall_m, roof_m, door_m, flw) in enumerate(((PEACH, PLUM, TEAL, PINK), (SAGE, SLATE, BERRY, MUSTARD))):
    hx_ = x + i * 64
    wy = G - 78
    (tex_stucco if i == 0 else tex_clapboard)(hx_, wy, 64, 78, wall_m)
    box(hx_, wy, 64, 78, wall_m[0])
    shade_right(hx_, wy, 64, 78, wall_m, 3)
    foundation(hx_, G - 4, 64)
for i, (wall_m, roof_m, door_m, flw) in enumerate(((PEACH, PLUM, TEAL, PINK), (SAGE, SLATE, BERRY, MUSTARD))):
    hx_ = x + i * 64
    wy = G - 78
    r = roof_3q(hx_ + 32, G, 35, 58, wy, roof_m, (pat_stucco if i == 0 else pat_clapboard)(wall_m),
                pitch=0.9, depth=32, finial=MUSTARD)
    chimney_on(r, hx_ + (10 if i == 0 else 44), 10, 14)
    window(hx_ + 23, wy + 6, 18, 18, WOOD, curtains=CREAM, header=WHITE, box_flowers=flw)
    door(hx_ + (10 if i == 0 else 38), wy + 46, 16, 32, door_m, trim=WHITE, glass=True)
    window(hx_ + (36 if i == 0 else 8), wy + 48, 18, 16, WOOD, box_flowers=flw)
    house_number(hx_ + (18 if i == 0 else 46), wy + 36, str(7 + i * 2))
    grime(hx_, G, 64, 4)
# shared party wall + downpipe between the two
rect(x + 62, G - 78, 4, 78, STONE[2])
box(x + 62, G - 78, 4, 78, STONE[0])
gutter(x + 63, G - 78, 0, pipe_x=x + 63, ground=G)
wall_lamp(x + 30, G - 30)
wall_lamp(x + 94, G - 30)

# --- 6. Log cabin: round-log walls, steep shake roof, porch, stone chimney -
x, w, G = 304, 112, G2
cast_shadow(x, G, w + 16, 150)
wy = G - 58
tex_logs(x, wy, w, 58, LOG)
box(x, wy, w, 58, LOG[0])
shade_right(x, wy, w, 58, LOG, 3)
foundation(x, G - 4, w)
roof_3q(x + w // 2, G, w // 2 + 8, 44, wy, SHAKE, pat_logs(LOG), finial=None)
window(x + w // 2 - 9, G - 82, 18, 14, LOG, curtains=BRICK)
ornament(x + w // 2, G - 56, "star", ENDGRAIN)
window(x + 12, G - 32, 20, 14, LOG, curtains=BRICK)
window(x + w - 32, G - 32, 20, 14, LOG, curtains=BRICK)
door(x + w // 2 - 8, G - 32, 16, 32, LOG, trim=SHAKE)
porch(x, G - 44, w, G, SHAKE, LOG, LOG, gap=(x + w // 2 - 10, x + w // 2 + 10),
      posts=[x, x + w - 3])
# outside stone chimney on the right: firebox base, sloped shoulder, flue
chx = x + w - 1
ct = stack(chx, G - 127, G, 12, 18, G - 84)
soft_circle(chx + 7, ct - 7, 5, (200, 190, 210, 130))
soft_circle(chx + 12, ct - 17, 7, (200, 190, 210, 80))
woodpile(x + w + 18, G - 1, 26, 3)
# ---- props column ----
flower_bed(466, G2 - 40, 40, PLUM)
picket_fence(466, G2, 40)

save_sheet("original_houses", 432)
