"""Draw the front page for Sunday 6 December 2026 and save entry.png.

A single 1024x1024 newspaper front: masthead, one lead story with a
drawn panel, four short stories in a grid, and a dark ticker band
along the bottom. Every story names its source and the date
6 December 2026. Everything is drawn with PIL, no network, no
randomness, so repeated runs write identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (163, 22, 33)
GREY = (90, 86, 76)
BAND = (24, 24, 28)
SEA = (28, 42, 66)
DUSK = (52, 58, 84)
MOON = (235, 228, 200)
FOAM = (210, 220, 235)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, max_w, lines, fnt, fill=INK, gap=6):
    """Draw wrapped lines starting at (x, y); return the y below them."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def rule(draw, y, weight=2, color=INK, x0=36, x1=988):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    right = W - mx

    # Masthead, shrunk to fit the page width.
    name = "THE SUNDAY LEDGER"
    name_size = 84
    while name_size > 40:
        name_f = font(SERIF_B, name_size)
        nw = d.textlength(name, font=name_f)
        if nw <= right - mx:
            break
        name_size -= 2
    d.text(((W - nw) / 2, 30), name, font=name_f, fill=INK)
    date_f = font(SANS_B, 21)
    dateline = "SUNDAY, 6 DECEMBER 2026  |  ONE DAY, ONE PAGE"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 128), dateline, font=date_f, fill=GREY)
    rule(d, 158, 6)
    rule(d, 168, 2)

    # Lead story.
    kick_f = font(SANS_B, 20)
    d.text((mx, 186), "STRAIT OF HORMUZ", font=kick_f, fill=RED)
    head_f = font(SERIF_B, 46)
    headline = "F-16 DOWN OVER HORMUZ, PILOT RESCUED BY DRONE BOAT"
    y = block(d, mx, 214, right - mx,
              wrap(d, headline, head_f, right - mx), head_f, gap=4)
    deck_f = font(SERIF, 21)
    deck = ("The U.S. jet went down off Oman on Friday and its pilot was "
            "picked up by an unmanned Navy boat. Iran says its air defences "
            "shot the jet down and seized the rescue craft.")
    y = block(d, mx, y + 6, right - mx,
              wrap(d, deck, deck_f, right - mx), deck_f, gap=4)
    src_f = font(SANS, 15)
    d.text((mx, y + 2), "ASSOCIATED PRESS  --  6 DECEMBER 2026",
           font=src_f, fill=GREY)

    # Drawn panel: the strait at dusk, a parachute over the water and
    # the unmanned rescue boat below it.
    px0, py0, px1, py1 = mx, 404, right, 574
    d.rectangle([px0, py0, px1, py1], fill=DUSK)
    d.ellipse([px0 + 760, py0 + 22, px0 + 800, py0 + 62], fill=MOON)
    # Sea.
    d.rectangle([px0, py0 + 108, px1, py1], fill=SEA)
    for wx in range(0, px1 - px0, 46):
        d.line([px0 + wx, py0 + 128, px0 + wx + 26, py0 + 128],
               fill=FOAM, width=2)
        d.line([px0 + wx + 12, py0 + 152, px0 + wx + 34, py0 + 152],
               fill=FOAM, width=2)
    # Parachute canopy and shroud lines over the water.
    cx = px0 + 300
    d.pieslice([cx - 52, py0 + 18, cx + 52, py0 + 86], 180, 360,
               fill=(240, 236, 224))
    d.pieslice([cx - 30, py0 + 18, cx + 30, py0 + 86], 180, 360,
               fill=RED)
    for dx in (-46, -24, 0, 24, 46):
        d.line([cx + dx, py0 + 52, cx + dx // 3, py0 + 96],
               fill=(240, 236, 224), width=2)
    d.ellipse([cx - 6, py0 + 94, cx + 6, py0 + 106], fill=INK)
    # Rescue boat: dark hull, white cabin, mast light, small wake.
    bx0, by0 = px0 + 620, py0 + 128
    d.polygon([(bx0, by0), (bx0 + 150, by0), (bx0 + 132, by0 + 20),
               (bx0 + 18, by0 + 20)], fill=INK)
    d.rectangle([bx0 + 52, by0 - 16, bx0 + 98, by0], fill=(240, 236, 224))
    d.line([bx0 + 75, by0 - 34, bx0 + 75, by0 - 16], fill=INK, width=3)
    d.ellipse([bx0 + 71, by0 - 40, bx0 + 79, by0 - 32], fill=(240, 214, 120))
    d.line([bx0 - 30, by0 + 26, bx0 + 180, by0 + 26], fill=FOAM, width=2)
    cap_f = font(SANS, 15)
    cap = "THE STRAIT OF HORMUZ AFTER THE RESCUE."
    cw = d.textlength(cap, font=cap_f)
    d.rectangle([px0 + 4, py1 - 30, px0 + 12 + cw, py1 - 6], fill=SEA)
    d.text((px0 + 8, py1 - 26), cap, font=cap_f, fill=(255, 255, 255))
    rule(d, 590, 2)

    # Four short stories in a two-by-two grid, each with its source.
    stories = [
        ("SAUDI ARABIA",
         "COALITION DOWNS MISSILE AIMED AT RIYADH",
         "Saudi defences stopped a Houthi missile bound for the capital "
         "early on Saturday.",
         "ASSOCIATED PRESS  --  6 DECEMBER 2026"),
        ("PAKISTAN",
         "GUNMEN STRIKE MINE CAMP IN BALOCHISTAN",
         "Militants hit Barrick's Reko Diq copper project early on "
         "Saturday.",
         "WION  --  6 DECEMBER 2026"),
        ("UNITED STATES",
         "AGENT CRITICALLY INJURES MAN IN TEXAS SHOOTING",
         "A U.S. immigration agent critically injured a man in a shooting "
         "in Texas, officials said.",
         "ASSOCIATED PRESS  --  6 DECEMBER 2026"),
        ("GAZA",
         "FLOODING SWAMPS TENT CAMPS, HEALTH RISKS RISE",
         "Heavy rain flooded displacement camps across Gaza, raising "
         "disease risks for families in tents.",
         "ASSOCIATED PRESS  --  6 DECEMBER 2026"),
    ]
    col_w = (right - mx - 28) // 2
    s_head = font(SERIF_B, 22)
    s_deck = font(SERIF, 16)
    s_src = font(SANS, 13)
    row_y = [606, 748]
    for idx, (kick, head, deck_txt, src) in enumerate(stories):
        cx = mx if idx % 2 == 0 else mx + col_w + 28
        cy = row_y[idx // 2]
        d.text((cx, cy), kick, font=kick_f, fill=RED)
        hy = block(d, cx, cy + 26, col_w,
                   wrap(d, head, s_head, col_w), s_head, gap=2)
        dy = block(d, cx, hy + 2, col_w,
                   wrap(d, deck_txt, s_deck, col_w), s_deck, gap=3)
        d.text((cx, dy + 2), src, font=s_src, fill=GREY)
    rule(d, 738, 1, GREY)
    d.line([mx + col_w + 14, 606, mx + col_w + 14, 876], fill=GREY, width=1)

    # Dark ticker band along the bottom.
    d.rectangle([mx, 892, right, 968], fill=BAND)
    tick_f = font(SANS_B, 15)
    tick = ("TUNNEL FIRE KILLS 26   |   JAPAN EYES $18.8B HOUSEHOLD SUPPORT"
            "   |   GAZA RAINS FLOOD CAMPS")
    tw = d.textlength(tick, font=tick_f)
    d.text(((W - tw) / 2, 918), tick, font=tick_f, fill=(240, 236, 224))
    foot_f = font(SANS, 15)
    foot = "THE SUNDAY LEDGER  --  SUMMING UP SUNDAY 6 DECEMBER 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 984), foot, font=foot_f, fill=GREY)

    # Thin frame around the whole page to hold the composition together.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
