#!/usr/bin/env python3
"""Build the news-image-20261206 front page (PIL, DejaVu fonts).

Draws a 1024x1024 newspaper front page for Sunday 6 December 2026:
one lead story (Gambia election) plus four smaller stories, an ALSO
strip and a sources footer. All facts were verified from live news
reports in this session (see NOTES.md). Run:

    python3 build_image.py            # writes entry.png in this dir
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (247, 243, 234)
NAVY = (22, 35, 63)
GOLD = (212, 175, 55)
RED = (178, 34, 34)
INK = (24, 24, 24)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, width, fill=INK, leading=1.22):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def kicker(draw, x, y, text, color):
    draw.text((x, y), text, font=font(SANSB, 26), fill=color)
    return y + 34


# ---- small flat illustrations -------------------------------------------

def ill_gambia(draw, x, y, w, h):
    """Ballot drum with coloured marbles."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 238, 245),
                   outline=NAVY, width=3)
    # drum
    dx, dy, dw, dh = x + 28, y + 62, 154, 96
    draw.rectangle([dx, dy + 18, dx + dw, dy + dh], fill=(44, 62, 80))
    draw.ellipse([dx, dy, dx + dw, dy + 36], fill=(70, 90, 110))
    draw.ellipse([dx + 18, dy + 6, dx + dw - 18, dy + 30], fill=(30, 44, 62))
    # marbles dropping in
    for mx, my, c in [(x + 92, y + 14, (178, 34, 34)),
                      (x + 128, y + 32, (212, 175, 55)),
                      (x + 64, y + 38, (34, 120, 90))]:
        draw.ellipse([mx, my, mx + 22, my + 22], fill=c,
                     outline=WHITE, width=2)
    draw.text((x + 16, y + h - 28), "Marbles, not ballots",
              font=font(SANS, 19), fill=NAVY)


def ill_israel(draw, x, y, w, h):
    """Knesset building under a blue sky (fits a 134x102 box)."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 236, 248),
                   outline=NAVY, width=3)
    draw.rectangle([x, y, x + w, y + 40], fill=(135, 180, 225))
    draw.ellipse([x + w - 44, y + 6, x + w - 12, y + 38], fill=GOLD)
    # building
    bx, by = x + 16, y + 56
    draw.rectangle([bx, by, bx + 102, by + 40], fill=(245, 240, 225),
                   outline=NAVY, width=3)
    draw.polygon([(bx + 6, by), (bx + 51, by - 18), (bx + 96, by)],
                 fill=(178, 34, 34))
    for i in range(5):
        cx = bx + 12 + i * 18
        draw.rectangle([cx, by + 10, cx + 9, by + 36], fill=NAVY)


def ill_fujian(draw, x, y, w, h):
    """Tunnel mouth with flame and smoke (fits a 134x102 box)."""
    draw.rectangle([x, y, x + w, y + h], fill=(40, 40, 46),
                   outline=NAVY, width=3)
    draw.ellipse([x + 14, y + 18, x + w - 14, y + h - 8], fill=(18, 18, 22))
    # flame
    fx = x + w // 2
    draw.polygon([(fx - 28, y + 92), (fx - 5, y + 46), (fx + 7, y + 72),
                  (fx + 25, y + 40), (fx + 31, y + 92)],
                 fill=(240, 140, 30))
    draw.polygon([(fx - 14, y + 92), (fx, y + 64), (fx + 14, y + 92)],
                 fill=(250, 210, 60))
    # smoke puffs
    for sx, sy, r in [(x + 20, y + 8, 11), (x + 42, y + 4, 9),
                      (x + w - 34, y + 8, 10)]:
        draw.ellipse([sx, sy, sx + r * 2, sy + r * 2], fill=(150, 150, 150))


def ill_waltz(draw, x, y, w, h):
    """Press podium with microphones and US flag stripes (fits 134x102)."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 238, 245),
                   outline=NAVY, width=3)
    # flag stripes top
    for i, c in enumerate([(178, 34, 34), WHITE, (178, 34, 34), WHITE]):
        draw.rectangle([x + 14, y + 10 + i * 9, x + 58, y + 19 + i * 9],
                       fill=c)
    draw.rectangle([x + 14, y + 10, x + 34, y + 28], fill=NAVY)
    # podium
    px, py = x + 44, y + 62
    draw.polygon([(px, py), (px + 52, py), (px + 44, py + 34),
                  (px + 8, py + 34)], fill=(44, 62, 80))
    draw.rectangle([px - 5, py - 6, px + 57, py + 3], fill=NAVY)
    # mics
    for mx in (px + 13, px + 39):
        draw.line([(mx, py - 6), (mx - 6, py - 30)], fill=INK, width=4)
        draw.ellipse([mx - 12, py - 38, mx, py - 26], fill=INK)


def ill_f16(draw, x, y, w, h):
    """Jet over sea waves (fits a 134x102 box)."""
    draw.rectangle([x, y, x + w, y + h], fill=(210, 228, 240),
                   outline=NAVY, width=3)
    draw.ellipse([x + w - 46, y + 8, x + w - 10, y + 44], fill=GOLD)
    # jet silhouette
    jx, jy = x + 16, y + 48
    draw.polygon([(jx, jy + 14), (jx + 76, jy + 8), (jx + 94, jy + 14),
                  (jx + 76, jy + 20), (jx, jy + 20)], fill=(60, 70, 90))
    draw.polygon([(jx + 40, jy + 8), (jx + 52, jy - 10), (jx + 62, jy + 8)],
                 fill=(60, 70, 90))
    draw.polygon([(jx + 40, jy + 20), (jx + 52, jy + 36), (jx + 62, jy + 20)],
                 fill=(60, 70, 90))
    # sea
    for wy in (y + h - 26, y + h - 14):
        draw.arc([x + 8, wy - 6, x + w - 8, wy + 10], 0, 180,
                 fill=(22, 80, 140), width=4)


# ---- page ----------------------------------------------------------------

def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((28, 14), "THE WORLD TODAY", font=font(SERIF, 62), fill=WHITE)
    d.text((28, 82), "SUNDAY  6  DECEMBER  2026",
           font=font(SANSB, 34), fill=GOLD)
    d.text((800, 16), "ONE DAY", font=font(SANSB, 30), fill=WHITE)
    d.text((800, 50), "FIVE STORIES", font=font(SANSB, 30), fill=WHITE)
    d.text((800, 84), "ONE PAGE", font=font(SANSB, 30), fill=WHITE)
    d.rectangle([0, 132, W, 142], fill=RED)

    # ---- lead story ----
    lx, ly, lw, lh = 24, 158, 976, 248
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=WHITE, outline=INK, width=3)
    ill_gambia(d, lx + 14, ly + 14, 210, lh - 28)
    tx = lx + 242
    y = ly + 16
    y = kicker(d, tx, y, "THE GAMBIA  •  ELECTION", RED)
    y = draw_text_block(d, tx, y, "Gambia votes as Barrow",
                        font(SERIF, 40), lw - 260)
    y = draw_text_block(d, tx, y - 4, "seeks a third term",
                        font(SERIF, 40), lw - 260)
    y = draw_text_block(
        d, tx, y + 4,
        "More than 1.1 million voters dropped marbles into drums "
        "on Saturday; results are due on Sunday.",
        font(SANS, 25), lw - 260, fill=(50, 50, 50))
    d.text((tx, ly + lh - 32), "Source: Reuters, AP — 6 December 2026",
           font=font(SANS, 22), fill=GREY)

    # ---- 2x2 grid ----
    cards = [
        ("ISRAEL  •  POLITICS", (22, 35, 63),
         "Deadline day for Eisenkot",
         "He must tell President Herzog by Sunday if his coalition "
         "can replace Netanyahu.",
         "Source: Jerusalem Post, AP — 6 Dec 2026", ill_israel),
        ("CHINA  •  DISASTER", (178, 34, 34),
         "Fujian tunnel fire kills 26",
         "The blaze trapped vehicles behind a truck; most "
         "of the dead were on a bus.",
         "Source: Xinhua, CCTV — 6 Dec 2026", ill_fujian),
        ("U.S.  •  POLITICS", (120, 30, 90),
         "Trump picks Waltz for podium",
         "Mike Waltz takes the White House podium on 1 January, "
         "after the Signal chat row.",
         "Source: CNN, NPR — 6 Dec 2026", ill_waltz),
        ("U.S.  •  MILITARY", (22, 80, 140),
         "Jet down near Hormuz; pilot rescued",
         "The jet went down on Friday near the Strait of Hormuz; "
         "a drone boat rescued the pilot.",
         "Source: Wall Street Journal — 6 Dec 2026", ill_f16),
    ]
    gx, gy = 24, 420
    cw, ch, gap = 480, 252, 12
    for i, (kick, kc, head, body, src, ill) in enumerate(cards):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=WHITE, outline=INK,
                    width=3)
        d.rectangle([cx, cy, cx + cw, cy + 8], fill=kc)
        y = cy + 16
        y = kicker(d, cx + 16, y, kick, kc)
        # headline (left) + illustration (right), body full width below
        hy = y
        for line in wrap(d, head, font(SERIF, 32), cw - 32 - 150)[:3]:
            d.text((cx + 16, hy), line, font=font(SERIF, 32), fill=INK)
            hy += 40
        ill(d, cx + cw - 150, cy + 50, 134, 102)
        by = max(hy, cy + 50 + 102) + 8
        by = draw_text_block(d, cx + 16, by, body, font(SANS, 20),
                             cw - 32, fill=(50, 50, 50))
        d.text((cx + 16, cy + ch - 28), src, font=font(SANS, 18), fill=GREY)

    # ---- ALSO strip ----
    ay = 944
    d.rectangle([24, ay, 1000, ay + 44], fill=NAVY)
    d.text((36, ay + 9),
           "ALSO  •  INDIA: Modi closes the police chiefs' conference in "
           "Tirupati.",
           font=font(SANSB, 21), fill=WHITE)
    d.text((28, 996),
           "Sources: Reuters, AP, JPost, Xinhua, CNN, WSJ, "
           "PMO India — Sunday 6 Dec 2026, as reported that day.",
           font=font(SANS, 19), fill=GREY)
    return img


def main():
    img = build()
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
