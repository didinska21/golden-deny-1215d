"""Throne of Fluff - editorial cartoon, code-rendered deterministically.

A golden retriever sits like royalty in the middle of a teal sofa whose
centre cushion has exploded. Fluff forms a halo, a crown and drifts
across the floor while the dog, paws crossed over a scrap of torn
fabric, insists it was like that when he sat down.
Writes /output/entry.png (1024x1024).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor, downscaled at the end for clean edges
W = 1024

INK = (43, 32, 24)
WALL = (246, 231, 205)
WALL_SHADE = (238, 216, 182)
FLOOR = (196, 141, 96)
FLOOR_DARK = (172, 118, 76)
TEAL = (18, 110, 116)
TEAL_DARK = (12, 84, 92)
TEAL_LIGHT = (35, 138, 144)
TEAL_DEEP = (8, 62, 70)
GOLD = (232, 164, 66)
GOLD_LIGHT = (246, 196, 104)
GOLD_DARK = (196, 124, 38)
CREAM = (252, 238, 210)
FLUFF = (255, 252, 246)
FLUFF_SHADE = (232, 226, 214)
PINK = (226, 140, 130)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, W * S), WALL)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def ellipse(self, x0, y0, x1, y1, fill, outline=None, width=1):
        self.d.ellipse(box(x0, y0, x1, y1), fill=fill,
                       outline=outline, width=int(sc(width)))

    def rrect(self, x0, y0, x1, y1, r, fill, outline=None, width=1):
        self.d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r),
                                 fill=fill, outline=outline,
                                 width=int(sc(width)))

    def poly(self, seq, fill, outline=None, width=1):
        self.d.polygon(pts(seq), fill=fill, outline=outline,
                       width=int(sc(width)))

    def line(self, seq, fill, width=3, joint="curve"):
        self.d.line(pts(seq), fill=fill, width=int(sc(width)), joint=joint)

    def arc(self, x0, y0, x1, y1, a0, a1, fill, width=3):
        self.d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill,
                   width=int(sc(width)))

    def pieslice(self, x0, y0, x1, y1, a0, a1, fill):
        self.d.pieslice(box(x0, y0, x1, y1), a0, a1, fill=fill)


def fluff_blob(c, cx, cy, r, rng, squash=0.78, outline=True):
    """One irregular fibrous puff: jittered blob + inner fibre strokes."""
    n = 26
    ring = []
    wob = [rng.uniform(0.86, 1.12) for _ in range(n)]
    for i in range(n):
        ang = 2 * math.pi * i / n
        rr = r * (wob[i] * 0.5 + wob[(i + 1) % n] * 0.5)
        ring.append((cx + rr * math.cos(ang),
                     cy + rr * squash * math.sin(ang)))
    c.poly(ring, FLUFF, outline=(205, 196, 180) if outline else None,
           width=2.2)
    for _ in range(max(3, int(r / 9))):
        a = rng.uniform(0, 2 * math.pi)
        x0 = cx + r * 0.55 * math.cos(a)
        y0 = cy + r * 0.42 * math.sin(a)
        x1 = cx + r * rng.uniform(0.05, 0.3) * math.cos(a + 0.7)
        y1 = cy + r * rng.uniform(0.05, 0.25) * math.sin(a + 0.7)
        c.line([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - r * 0.08),
                (x1, y1)], FLUFF_SHADE, width=2.4)
    # a couple of stray fibres escaping the silhouette
    for _ in range(3):
        a = rng.uniform(0, 2 * math.pi)
        x0 = cx + r * 0.9 * math.cos(a)
        y0 = cy + r * 0.7 * math.sin(a)
        x1 = cx + r * rng.uniform(1.15, 1.45) * math.cos(a + rng.uniform(-0.4, 0.4))
        y1 = cy + r * rng.uniform(0.85, 1.1) * math.sin(a + rng.uniform(-0.4, 0.4))
        c.line([(x0, y0), (x1, y1)], (240, 234, 222), width=2.0)


def fluff_drift(c, cx, cy, spread, count, rmin, rmax, rng, squash=0.6):
    for _ in range(count):
        x = cx + rng.gauss(0, spread)
        y = cy + rng.gauss(0, spread * 0.32)
        fluff_blob(c, x, y, rng.uniform(rmin, rmax), rng, squash=squash)


def room(c):
    d = c.d
    d.rectangle(box(0, 0, W, 800), fill=WALL)
    # soft wall panels / picture-frame hint, kept quiet behind the gag
    c.rrect(56, 64, 300, 300, 10, WALL_SHADE)
    c.rrect(724, 64, 968, 300, 10, WALL_SHADE)
    c.rrect(76, 84, 280, 280, 8, (250, 240, 218))
    c.rrect(744, 84, 948, 280, 8, (250, 240, 218))
    # little framed portrait of a cushion, intact and innocent (left)
    c.rrect(128, 150, 228, 222, 22, TEAL)
    c.line([(128, 186), (228, 186)], TEAL_DARK, width=4)
    # right frame: a halo ring, foreshadowing
    c.arc(790, 120, 902, 232, 0, 360, (214, 178, 110), width=9)
    # floor
    d.rectangle(box(0, 800, W, W), fill=FLOOR)
    for i, y in enumerate(range(824, 1024, 44)):
        c.line([(0, y), (W, y - 10)], FLOOR_DARK, width=3)
    for x in range(90, 1024, 190):
        c.line([(x, 800), (x - 46, 1024)], FLOOR_DARK, width=3)
    # rug under the sofa
    c.ellipse(90, 812, 934, 962, (158, 74, 62))
    c.ellipse(128, 828, 896, 946, (178, 92, 74))
    c.ellipse(180, 844, 844, 930, (158, 74, 62))


def sofa(c):
    # backrest
    c.rrect(96, 318, 928, 660, 64, TEAL, outline=TEAL_DEEP, width=6)
    # back cushions: two survivors leaning away from the blast
    c.rrect(128, 348, 400, 612, 44, TEAL_LIGHT, outline=TEAL_DEEP, width=5)
    c.rrect(624, 348, 896, 612, 44, TEAL_LIGHT, outline=TEAL_DEEP, width=5)
    c.line([(150, 392), (378, 392)], TEAL, width=5)
    c.line([(646, 392), (874, 392)], TEAL, width=5)
    # centre back cushion: deflated, sagging into a V behind the dog
    c.poly([(398, 360), (626, 360), (596, 560), (512, 612), (428, 560)],
           TEAL_DARK, outline=TEAL_DEEP, width=5)
    # seat base
    c.rrect(96, 618, 928, 806, 40, TEAL, outline=TEAL_DEEP, width=6)
    # surviving seat cushions, squashed flat at the edges
    c.rrect(128, 622, 386, 716, 30, TEAL_LIGHT, outline=TEAL_DEEP, width=5)
    c.rrect(638, 622, 896, 716, 30, TEAL_LIGHT, outline=TEAL_DEEP, width=5)
    # the exploded centre seat: two torn halves peeled apart
    c.poly([(386, 640), (500, 668), (472, 742), (372, 724), (352, 672)],
           TEAL_DARK, outline=TEAL_DEEP, width=5)
    c.poly([(638, 640), (524, 668), (552, 742), (652, 724), (672, 672)],
           TEAL_DARK, outline=TEAL_DEEP, width=5)
    # torn seam teeth along the rip
    rng = random.Random(41)
    for side in (-1, 1):
        for i in range(7):
            t = i / 6
            x = 512 + side * (14 + 118 * t)
            y = 676 + 58 * t
            c.poly([(x, y), (x + side * rng.uniform(10, 24), y + 8),
                    (x, y + 18)], TEAL_LIGHT, outline=TEAL_DEEP, width=2)
    # arms
    c.rrect(52, 500, 196, 812, 58, TEAL, outline=TEAL_DEEP, width=6)
    c.rrect(828, 500, 972, 812, 58, TEAL, outline=TEAL_DEEP, width=6)
    c.ellipse(52, 478, 196, 586, TEAL_LIGHT, outline=TEAL_DEEP, width=6)
    c.ellipse(828, 478, 972, 586, TEAL_LIGHT, outline=TEAL_DEEP, width=6)
    # skirt + legs
    c.rrect(120, 786, 904, 838, 18, TEAL_DARK, outline=TEAL_DEEP, width=5)
    for x in (168, 824):
        c.poly([(x, 838), (x + 34, 838), (x + 26, 884), (x + 8, 884)],
               (92, 58, 36), outline=INK, width=3)


def dog(c):
    rng = random.Random(7)
    # tail sweeping out to the right, tip buried in fluff later
    c.poly([(640, 700), (790, 742), (836, 706), (792, 662), (668, 648)],
           GOLD, outline=INK, width=5)
    for i in range(5):
        x = 690 + i * 30
        c.line([(x, 676 + i * 4), (x + 34, 700 + i * 5)], GOLD_DARK,
               width=4)
    # haunches: big seated base, wider than the ruined cushion
    c.ellipse(300, 540, 724, 806, GOLD, outline=INK, width=6)
    # hind paws splayed at the front corners
    for cx in (338, 686):
        c.ellipse(cx - 62, 742, cx + 62, 812, GOLD_LIGHT, outline=INK,
                  width=5)
        for dx in (-30, 0, 30):
            c.line([(cx + dx, 762), (cx + dx, 796)], GOLD_DARK, width=4)
    # torso rising proud and upright
    c.poly([(386, 760), (398, 470), (452, 392), (572, 392), (626, 470),
            (638, 760)], GOLD, outline=INK, width=6)
    # cream chest bib with jagged fur edge
    bib = [(512, 414)]
    for i in range(9):
        t = i / 8
        bib.append((452 + 10 * math.sin(t * 9), 470 + 250 * t))
    bib.append((512, 748))
    for i in range(8, -1, -1):
        t = i / 8
        bib.append((572 - 10 * math.sin(t * 9), 470 + 250 * t))
    c.poly(bib, CREAM, outline=(214, 176, 120), width=3)
    # shoulder shading strokes
    for i in range(6):
        y = 500 + i * 38
        c.line([(404, y), (436, y + 26)], GOLD_DARK, width=4)
        c.line([(620, y), (588, y + 26)], GOLD_DARK, width=4)
    # front legs: left planted straight, right crossed over it, casual
    c.rrect(428, 600, 492, 792, 30, GOLD_LIGHT, outline=INK, width=5)
    c.ellipse(420, 762, 506, 816, GOLD_LIGHT, outline=INK, width=5)
    for dx in (-22, 8):
        c.line([(464 + dx, 782), (464 + dx, 808)], GOLD_DARK, width=4)
    # crossed leg, diagonal, paw resting on a scrap of torn fabric
    c.poly([(560, 606), (612, 622), (540, 788), (486, 772)],
           GOLD, outline=INK, width=5)
    # the scrap: teal fabric triangle pinned under the crossed paw
    c.poly([(452, 806), (560, 782), (596, 830), (500, 852), (446, 838)],
           TEAL, outline=TEAL_DEEP, width=4)
    c.line([(470, 812), (566, 806)], TEAL_LIGHT, width=4)
    for i in range(5):
        x = 462 + i * 26
        c.line([(x, 838), (x - 8, 856)], TEAL_LIGHT, width=3)
    c.ellipse(462, 766, 552, 820, GOLD_LIGHT, outline=INK, width=5)
    for dx in (-24, 4, 30):
        c.line([(508 + dx, 788), (508 + dx, 812)], GOLD_DARK, width=4)
    # ears first (behind head): long floppy, darker, wavy lower edge
    for side in (-1, 1):
        cx = 512 + side * 148
        ear = [(cx - side * 30, 238), (cx + side * 58, 262),
               (cx + side * 66, 392)]
        for i in range(5):
            t = i / 4
            ear.append((cx + side * (58 - 96 * t),
                        428 + 16 * math.sin(t * 12)))
        ear.append((cx - side * 44, 360))
        c.poly(ear, GOLD_DARK, outline=INK, width=5)
        for i in range(4):
            x = cx + side * (34 - i * 18)
            c.line([(x, 292), (x + side * 8, 392)], (168, 102, 30),
                   width=4)
    # head: big, slightly tilted regally (drawn level, features offset)
    c.ellipse(352, 168, 672, 478, GOLD, outline=INK, width=6)
    # forehead tuft spikes
    for dx, h in ((-70, 34), (-26, 48), (22, 44), (66, 30)):
        c.poly([(512 + dx - 22, 196), (512 + dx, 196 - h),
                (512 + dx + 24, 198)], GOLD, outline=INK, width=4)
    # cheek fur strokes
    for side in (-1, 1):
        for i in range(3):
            y = 372 + i * 28
            x = 512 + side * 132
            c.line([(x, y), (x + side * 26, y + 14)], GOLD_DARK, width=4)
    # muzzle
    c.ellipse(424, 338, 600, 470, CREAM, outline=(214, 176, 120),
              width=3)
    # nose, with one incriminating fluff tuft stuck to it (drawn later)
    c.rrect(470, 352, 554, 404, 24, (52, 38, 34), outline=INK, width=4)
    c.ellipse(488, 362, 522, 380, (120, 102, 96))
    c.line([(512, 404), (512, 428)], INK, width=5)
    # the smirk: asymmetric, curling up on the viewer's right
    c.arc(452, 396, 540, 462, 18, 96, INK, width=6)
    c.arc(508, 392, 584, 456, 6, 78, INK, width=6)
    c.line([(576, 424), (592, 410)], INK, width=6)
    # tongue tip peeking at the smirk corner, unbothered
    c.ellipse(548, 432, 586, 466, PINK, outline=INK, width=3)
    # eyes: half-lidded, pupils slid sideways (away from the evidence)
    for cx in (448, 576):
        c.ellipse(cx - 34, 282, cx + 34, 330, (255, 255, 255),
                  outline=INK, width=4)
        c.ellipse(cx + 6, 292, cx + 30, 322, INK)  # pupil glancing right
        c.ellipse(cx + 12, 296, cx + 20, 305, (255, 255, 255))
        # heavy upper lid cutting the eye in half
        c.pieslice(cx - 36, 274, cx + 36, 334, 180, 360, GOLD)
        c.line([(cx - 36, 304), (cx + 36, 304)], INK, width=6)
        c.arc(cx - 36, 274, cx + 36, 334, 180, 360, INK, width=4)
    # raised brows: innocent surprise, clearly rehearsed
    c.arc(404, 238, 492, 292, 196, 338, INK, width=7)
    c.arc(532, 230, 620, 284, 202, 344, INK, width=7)
    # blush of pure innocence
    c.ellipse(388, 344, 440, 376, (240, 178, 140))
    c.ellipse(588, 344, 640, 376, (240, 178, 140))
    return rng


def explosion(c):
    rng = random.Random(99)
    # halo ring of fluff behind the head, like a saint of denial
    for i in range(11):
        a = 2 * math.pi * i / 11
        x = 512 + 252 * math.cos(a)
        y = 300 + 218 * math.sin(a)
        if y > 470:
            continue
        fluff_blob(c, x, y, rng.uniform(30, 52), rng)
    # radial burst from the torn seat, behind the dog's hips
    for i in range(26):
        a = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(150, 330)
        x = 512 + dist * math.cos(a)
        y = 668 + dist * 0.52 * math.sin(a)
        if 360 < x < 664 and 470 < y < 760:
            continue
        fluff_blob(c, x, y, rng.uniform(22, 48), rng)
    # drifts on the surviving cushions and arms
    fluff_drift(c, 240, 640, 90, 9, 20, 42, rng)
    fluff_drift(c, 784, 640, 90, 9, 20, 42, rng)
    fluff_drift(c, 124, 512, 44, 6, 18, 36, rng)
    fluff_drift(c, 900, 512, 44, 6, 18, 36, rng)
    # airborne puffs escaping to the corners
    for x, y, r in ((120, 150, 30), (904, 140, 32),
                    (92, 360, 24), (936, 352, 26)):
        fluff_blob(c, x, y, r, rng)
    # torn cushion flaps peeled outward, visible beside the hips
    for side in (-1, 1):
        bx = 512 + side * 196
        c.poly([(bx, 618), (bx + side * 118, 656), (bx + side * 92, 736),
                (bx + side * 20, 716), (bx - side * 16, 664)],
               TEAL_DARK, outline=TEAL_DEEP, width=5)
        for i in range(4):
            t = i / 3
            x = bx + side * (96 - 60 * t)
            y = 664 + 62 * t
            c.poly([(x, y), (x + side * 26, y + 10), (x, y + 22)],
                   TEAL_LIGHT, outline=TEAL_DEEP, width=2)
        fluff_drift(c, bx + side * 66, 676, 34, 5, 18, 34, rng)
    # floor drifts spilling toward the viewer
    fluff_drift(c, 250, 876, 130, 12, 24, 52, rng)
    fluff_drift(c, 774, 876, 130, 12, 24, 52, rng)
    fluff_drift(c, 512, 902, 170, 10, 20, 44, rng)


def torn_cushion_front(c):
    """The undeniable evidence: two big ripped cushion halves peeled
    open either side of the dog, stuffing geysering out of the seams."""
    rng = random.Random(555)
    for side in (-1, 1):
        cx = 512 + side * 252
        # deflated fabric shell, sagging open like a burst pod
        c.poly([(cx - side * 96, 596), (cx + side * 84, 628),
                (cx + side * 104, 736), (cx + side * 30, 792),
                (cx - side * 78, 760), (cx - side * 104, 668)],
               TEAL_DARK, outline=TEAL_DEEP, width=6)
        # inner lining showing through the rip, mostly buried in stuffing
        c.poly([(cx - side * 62, 636), (cx + side * 48, 656),
                (cx + side * 60, 718), (cx + side * 10, 748),
                (cx - side * 50, 728), (cx - side * 70, 676)],
               (132, 184, 182), outline=TEAL_DEEP, width=4)
        # cushion piping along the surviving outer edge
        c.arc(cx - 108, 600, cx + 108, 800,
              300 if side < 0 else 160, 80 if side < 0 else 240,
              TEAL_LIGHT, width=7)
        # jagged seam teeth along the torn inner edge
        for i in range(6):
            t = i / 5
            x = cx - side * (84 - 26 * t)
            y = 626 + 128 * t
            c.poly([(x, y), (x - side * 34, y + 12), (x, y + 26)],
                   TEAL_LIGHT, outline=TEAL_DEEP, width=3)
        # stuffing erupting from the opening toward the dog
        fluff_drift(c, cx - side * 16, 692, 58, 11, 26, 50, rng)
        fluff_blob(c, cx - side * 92, 640, 36, rng)
        fluff_blob(c, cx - side * 104, 716, 32, rng)
    # mound of stuffing heaped under the front paws
    fluff_drift(c, 512, 818, 120, 7, 22, 40, rng)


def on_the_dog(c):
    rng = random.Random(1234)
    # crown of fluff perched between the ears
    for x, y, r in ((452, 158, 34), (512, 138, 42), (572, 158, 34),
                    (482, 172, 26), (544, 172, 26)):
        fluff_blob(c, x, y, r, rng)
    # tufts stuck to ears, shoulder, crossed paw and tail tip
    fluff_blob(c, 372, 420, 30, rng)
    fluff_blob(c, 656, 408, 28, rng)
    fluff_blob(c, 414, 540, 26, rng)
    fluff_blob(c, 540, 780, 24, rng)
    fluff_blob(c, 822, 700, 38, rng)
    # the giveaway: one puff stuck right on the nose
    fluff_blob(c, 548, 352, 21, rng, squash=0.85)
    # a few single fibres floating in front
    for x, y in ((300, 300), (716, 286), (640, 180), (384, 196),
                 (252, 520), (776, 540)):
        fluff_blob(c, x, y, rng.uniform(12, 18), rng)


def caption(c):
    # editorial strip along the bottom
    c.d.rectangle(box(0, 936, W, W), fill=(250, 243, 226))
    c.line([(0, 936), (W, 936)], INK, width=5)
    text = "IT WAS LIKE THAT WHEN I SAT DOWN."
    font = None
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(path):
            font = ImageFont.truetype(path, int(sc(44)))
            break
    if font is None:
        try:
            font = ImageFont.load_default(size=int(sc(44)))
        except TypeError:
            font = ImageFont.load_default()
    bbox = c.d.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    c.d.text(((W * S - tw) / 2 - bbox[0], sc(980) - th / 2 - bbox[1]),
             text, font=font, fill=INK)


def main():
    c = Canvas()
    room(c)
    sofa(c)
    explosion(c)   # halo + burst behind / around the dog
    dog(c)
    torn_cushion_front(c)
    on_the_dog(c)  # crown, stuck tufts, nose puff
    caption(c)
    img = c.img.resize((W, W), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)


if __name__ == "__main__":
    main()
