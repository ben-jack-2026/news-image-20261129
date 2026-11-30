#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Sum up 29 November's world news in one image"
(slug: news-image-20261129).

Draws a one-page newspaper-style infographic (1024x1024 PNG) summing
up the world news of Sunday, 29 November 2026.

Deterministic: no network, no randomness, no timestamps, fixed text.
Running it twice produces byte-identical output.

Usage:
    python3 main.py            # writes /output/entry.png (default)
    OUTPUT_PATH=out/entry.png python3 main.py

Requires Pillow. Fonts: DejaVu Serif / DejaVu Sans (searched in the
usual system locations, with a fallback to Pillow's built-in font).
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- data

DATE_LINE = "SUNDAY, 29 NOVEMBER 2026"
MASTHEAD = "THE WORLD TODAY"

LEAD = {
    "kicker": "SPAIN  ·  GENERAL ELECTION",
    "headline": "Spain swings right as PP and Vox win a majority",
    "summary": (
        "The conservative People's Party and Vox secured a parliamentary "
        "majority in Sunday's general election, and Prime Minister Pedro "
        "Sánchez conceded defeat."
    ),
}

STORIES = [
    {
        "kicker": "MIDDLE EAST",
        "headline": "Pakistan sends troops to Saudi Arabia",
        "summary": (
            "The deployment follows Houthi attacks on Jeddah and "
            "Saudi gas facilities."
        ),
    },
    {
        "kicker": "ENERGY  ·  GULF",
        "headline": "Tankers hit by mines in the Strait of Hormuz",
        "summary": (
            "Tankers were mined in the strait, the vital passage "
            "for the world's oil."
        ),
    },
    {
        "kicker": "UKRAINE WAR",
        "headline": "Russia says it downed 1,246 Ukrainian drones",
        "summary": (
            "Moscow claims 1,246 drones shot down; at least "
            "10 people were killed."
        ),
    },
    {
        "kicker": "GAZA",
        "headline": "Israel approves pilot Gaza stabilisation force",
        "summary": (
            "Israel gave the green light to a pilot force "
            "to stabilise Gaza."
        ),
    },
    {
        "kicker": "MYANMAR",
        "headline": "Myanmar airstrikes kill more than 60",
        "summary": (
            "Airstrikes killed over 60 people, including "
            "about 20 at a wedding."
        ),
    },
    {
        "kicker": "HEALTH",
        "headline": "Measles deaths fall to historic low",
        "summary": "The WHO reports measles deaths at their lowest level on record.",
    },
]

FOOTER = (
    "Sources: oneturn.news and gardnermagazine.com  ·  "
    "All stories from Sunday, 29 November 2026"
)

# ---------------------------------------------------------------- style

W, H = 1024, 1024
MARGIN = 48
CONTENT_W = W - 2 * MARGIN

PAPER = (255, 255, 255)
INK = (18, 18, 18)
GREY = (90, 90, 90)
ACCENT = (166, 25, 46)          # deep red, used only for kickers
RULE = (18, 18, 18)
HAIRLINE = (190, 190, 190)

FONT_PATHS = {
    "serif_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
    ],
    "serif": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
    ],
    "sans_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ],
}


def load_font(kind, size):
    for path in FONT_PATHS[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


# ---------------------------------------------------------------- helpers

def wrap(draw, text, font, max_width):
    """Word-wrap `text` to fit `max_width` pixels. Returns a list of lines."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_tracked(draw, x, y, text, font, fill, tracking=3):
    """Draw text with extra space between characters (for small caps labels)."""
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=font, fill=fill)
        cx += draw.textlength(ch, font=font) + tracking
    return cx


def text_width(draw, text, font, tracking=0):
    if tracking:
        return sum(draw.textlength(ch, font=font) + tracking for ch in text) - tracking
    return draw.textlength(text, font=font)


# ---------------------------------------------------------------- drawing

def build_image():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # thin outer frame
    draw.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # ---- masthead ----
    title_font = load_font("serif_bold", 66)
    date_font = load_font("sans_bold", 21)
    title_w = text_width(draw, MASTHEAD, title_font)
    draw.text(((W - title_w) / 2, 30), MASTHEAD, font=title_font, fill=INK)

    date_w = text_width(draw, DATE_LINE, date_font, tracking=4)
    draw_tracked(draw, (W - date_w) / 2, 112, DATE_LINE, date_font, GREY, tracking=4)

    draw.rectangle([MARGIN, 146, W - MARGIN, 152], fill=RULE)
    draw.rectangle([MARGIN, 157, W - MARGIN, 159], fill=RULE)

    # ---- lead story ----
    y = 178
    kicker_font = load_font("sans_bold", 19)
    draw.text((MARGIN, y), LEAD["kicker"], font=kicker_font, fill=ACCENT)

    y += 34
    head_font = load_font("serif_bold", 50)
    lines = wrap(draw, LEAD["headline"], head_font, CONTENT_W)
    assert len(lines) <= 2, "lead headline too long: %r" % (lines,)
    for line in lines:
        draw.text((MARGIN, y), line, font=head_font, fill=INK)
        y += 60

    y += 10
    sum_font = load_font("sans", 23)
    lines = wrap(draw, LEAD["summary"], sum_font, CONTENT_W)
    assert len(lines) <= 3, "lead summary too long: %r" % (lines,)
    for line in lines:
        draw.text((MARGIN, y), line, font=sum_font, fill=INK)
        y += 33

    # rule under the lead
    draw.rectangle([MARGIN, 462, W - MARGIN, 464], fill=RULE)

    # ---- story grid: 2 columns x 3 rows ----
    col_w = (CONTENT_W - 24) // 2
    col_x = [MARGIN, MARGIN + col_w + 24]
    row_y = [480, 636, 792]
    cell_h = 140

    cell_kicker = load_font("sans_bold", 15)
    cell_head = load_font("sans_bold", 25)
    cell_sum = load_font("sans", 19)

    for i, story in enumerate(STORIES):
        x = col_x[i % 2]
        y = row_y[i // 2]

        draw.text((x, y), story["kicker"], font=cell_kicker, fill=ACCENT)
        y += 26

        lines = wrap(draw, story["headline"], cell_head, col_w)
        assert len(lines) <= 2, "headline too long: %r" % (lines,)
        for line in lines:
            draw.text((x, y), line, font=cell_head, fill=INK)
            y += 31

        y += 4
        lines = wrap(draw, story["summary"], cell_sum, col_w)
        assert len(lines) <= 2, "summary too long: %r" % (lines,)
        for line in lines:
            draw.text((x, y), line, font=cell_sum, fill=(60, 60, 60))
            y += 26

        # hairline under each cell (except the last row)
        if i // 2 < 2:
            draw.line(
                [(x, row_y[i // 2] + cell_h + 6), (x + col_w, row_y[i // 2] + cell_h + 6)],
                fill=HAIRLINE,
                width=1,
            )

    # ---- footer ----
    draw.rectangle([MARGIN, 946, W - MARGIN, 947], fill=HAIRLINE)
    foot_font = load_font("sans", 16)
    foot_w = text_width(draw, FOOTER, foot_font)
    assert foot_w <= CONTENT_W, "footer too wide"
    draw.text(((W - foot_w) / 2, 960), FOOTER, font=foot_font, fill=GREY)

    return img


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    img = build_image()
    img.save(out_path, format="PNG", optimize=False)
    print("wrote %s (%dx%d)" % (out_path, W, H))
    return 0


if __name__ == "__main__":
    sys.exit(main())
