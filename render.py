"""Render the front page for 'The World in One Day', 27 November 2026.

Draws a 1024x1024 newspaper front page with Pillow: a navy masthead,
a lead story, four more stories in two rows of two, a markets ticker
and a footer. Layout grid: masthead 0-130, lead 130-392, rows at
404-620 and 632-866, ticker 880-950, footer 950-1024. Every story on
the page was checked against reporting of 27 November 2026 (see
sources.md). Run: python3 render.py writes entry.png next to this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 250, 245)
INK = (17, 17, 17)
NAVY = (31, 45, 80)
RED = (158, 27, 27)
GRAY = (110, 110, 105)
LIGHT = (240, 237, 228)
RULE = (190, 186, 175)
GOLD = (176, 141, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, color, max_w, leading):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def center(draw, cx, y, text, fnt, color):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=color)


def draw_story(draw, x, y, w, kicker, headline, deck):
    """One story block: red square bullet, kicker, headline, deck."""
    draw.rectangle([x, y + 3, x + 10, y + 13], fill=RED)
    draw.text((x + 18, y), kicker, font=SANS_BOLD(17), fill=RED)
    y = draw_wrapped(draw, x, y + 28, headline, SERIF_BOLD(32), INK, w, 38)
    y = draw_wrapped(draw, x, y + 8, deck, SANS(19), INK, w, 25)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead
    draw.rectangle([0, 0, W, 130], fill=NAVY)
    center(draw, W // 2, 22, "The World in One Day",
           SERIF_BOLD(60), (255, 255, 255))
    draw.line([W // 2 - 210, 100, W // 2 + 210, 100], fill=GOLD, width=3)
    center(draw, W // 2, 106, "FRIDAY  ·  27 NOVEMBER 2026  ·  ONE DAY, ONE WORLD, ONE PAGE",
           SANS_BOLD(17), (220, 224, 235))

    # Lead story: Trump tells Putin to pull back
    draw.text((32, 148), "DIPLOMACY  ·  WASHINGTON", font=SANS_BOLD(18), fill=RED)
    y = draw_wrapped(draw, 32, 176, "TRUMP TO PUTIN:", SERIF_BOLD(58), INK, 640, 64)
    y = draw_wrapped(draw, 32, y, "PULL BACK", SERIF_BOLD(58), INK, 640, 64)
    draw_wrapped(draw, 32, y + 10,
                 "The US president urges Russia to end \u201call military "
                 "aggression\u201d across Europe, hoping for a quick deal "
                 "to end the war in Ukraine.",
                 SANS(21), INK, 640, 28)
    # Quote panel on the right of the lead
    draw.rectangle([700, 150, 992, 380], fill=LIGHT, outline=NAVY, width=2)
    draw.text((716, 158), "\u201c", font=SERIF_BOLD(72), fill=RED)
    draw_wrapped(draw, 724, 225,
                 "pull back all Military aggression against territories "
                 "throughout Europe",
                 SERIF(20), INK, 250, 25)
    draw.text((724, 340), "\u2014 Donald Trump, Truth Social",
              font=SANS(15), fill=GRAY)

    draw.line([32, 392, 992, 392], fill=RULE, width=2)

    # Row one: North Korea, New Zealand
    draw_story(draw, 32, 404, 464, "ASIA  ·  KYIV",
               "PYONGYANG PAUSES ARMS FOR MOSCOW",
               "Kyiv says North Korea has halted KN-23 missile and "
               "artillery shipments to Russia after a row over Moscow\u2019s "
               "outreach to Seoul.")
    draw.line([512, 404, 512, 614], fill=RULE, width=1)
    draw_story(draw, 528, 404, 464, "ELECTION  ·  WELLINGTON",
               "NEW ZEALAND LEFT HUNG",
               "The final count gives Luxon\u2019s coalition 65 of 130 "
               "seats \u2014 one short of a majority. The new Opportunity "
               "Party\u2019s seven MPs now hold the balance.")

    draw.line([32, 620, 992, 620], fill=RULE, width=2)

    # Row two: Gaza, AFP
    draw_story(draw, 32, 632, 464, "MIDDLE EAST  ·  GAZA",
               "GAZA STRIKES KILL 10",
               "A third night of Israeli strikes despite a year-old "
               "ceasefire kills a senior Hamas official; Hamas says it "
               "will discuss how to respond.")
    draw.line([512, 632, 512, 866], fill=RULE, width=1)
    draw_story(draw, 528, 632, 464, "MEDIA  ·  PARIS",
               "CYBERATTACK HITS AFP",
               "The global news agency takes its AFP Forum platform "
               "offline after an overnight intrusion; the attackers are "
               "still unknown.")

    # Markets ticker
    draw.rectangle([0, 880, W, 950], fill=RED)
    center(draw, W // 2, 905,
           "BANK OF KOREA LIFTS KEY RATE TO 3.25%  \u00b7  CHINA INDUSTRIAL "
           "PROFITS UP 20.1% IN OCTOBER",
           SANS_BOLD(18), (255, 255, 255))

    # Footer
    draw.line([32, 968, 992, 968], fill=RULE, width=1)
    center(draw, W // 2, 978, "THE WORLD IN ONE DAY \u2014 FRIDAY, 27 NOVEMBER 2026",
           SANS_BOLD(15), GRAY)
    center(draw, W // 2, 1000, "Sources: Reuters \u00b7 Dawn \u00b7 Al Jazeera \u00b7 Yonhap",
           SANS(14), GRAY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
