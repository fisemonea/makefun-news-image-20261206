#!/usr/bin/env python3
"""Render a 1024x1024 Sunday world-news digest poster (split editorial layout)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "entry.png"
W = H = 1024

# Palette: burgundy rail + stone page + region tints
RAIL = (110, 22, 36)
RAIL_DEEP = (86, 16, 28)
PAGE = (244, 239, 230)
INK = (22, 18, 16)
MUTED = (88, 78, 70)
GOLD = (196, 154, 78)
GOLD_SOFT = (212, 186, 122)
LEAD_FG = (252, 247, 238)
LEAD_MUTED = (232, 214, 196)
RULE = (210, 198, 180)

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
IBM = FONT_DIR / "IBM Plex Serif"
BARLOW = FONT_DIR / "Barlow"
PLAYFAIR = FONT_DIR / "Playfair Display" / "PlayfairDisplay-VariableFont_wght.ttf"

# Region accent colors (tags and ticks only)
REGION_COLORS = {
    "PAKISTAN": (166, 90, 24),
    "CHINA": (163, 36, 36),
    "GULF / IRAN": (20, 110, 122),
    "ISRAEL": (36, 72, 140),
    "YEMEN / SAUDI": (140, 64, 28),
    "DIPLOMACY": (138, 108, 36),
}


def font_var(path: Path, size: int, weight: int = 700) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size=size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def f_serif(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "IBMPlexSerif-Bold.ttf" if bold else "IBMPlexSerif-Regular.ttf"
    p = IBM / name
    if not p.exists():
        p = Path(
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
            if bold
            else "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
        )
    return ImageFont.truetype(str(p), size=size)


def f_serif_medium(size: int) -> ImageFont.FreeTypeFont:
    p = IBM / "IBMPlexSerif-SemiBold.ttf"
    if p.exists():
        return ImageFont.truetype(str(p), size=size)
    return f_serif(size, bold=True)


def f_sans(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    names = {
        "regular": "Barlow-Regular.ttf",
        "medium": "Barlow-Medium.ttf",
        "semibold": "Barlow-SemiBold.ttf",
        "bold": "Barlow-Bold.ttf",
    }
    p = BARLOW / names.get(weight, "Barlow-Regular.ttf")
    if not p.exists():
        bold = weight in {"semibold", "bold"}
        p = Path(
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
            if bold
            else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
        )
    return ImageFont.truetype(str(p), size=size)


def f_display(size: int, weight: int = 700) -> ImageFont.FreeTypeFont:
    if PLAYFAIR.exists():
        return font_var(PLAYFAIR, size, weight=weight)
    return f_serif(size, bold=True)


def wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        trial = w if not cur else f"{cur} {w}"
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, font, x, y, max_width, fill, line_gap=4, max_lines=None, anchor_top=True):
    lines = wrap(draw, text, font, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    yy = y
    for line in lines:
        draw.text((x, yy), line, font=font, fill=fill)
        bbox = draw.textbbox((0, 0), line, font=font)
        yy += (bbox[3] - bbox[1]) + line_gap
    return yy


def letter_space(draw, text, font, x, y, fill, tracking=2.2):
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=font, fill=fill)
        cx += draw.textlength(ch, font=font) + tracking
    return cx


def main():
    img = Image.new("RGB", (W, H), PAGE)
    d = ImageDraw.Draw(img)

    rail_w = 392
    # Left rail
    d.rectangle([0, 0, rail_w, H], fill=RAIL)
    # subtle deeper strip at the inner edge
    d.rectangle([rail_w - 6, 0, rail_w, H], fill=RAIL_DEEP)

    pad = 28
    text_w = rail_w - pad * 2 - 6

    # Small kicker
    kicker_f = f_sans(12, "bold")
    letter_space(d, "SUNDAY WORLD DIGEST", kicker_f, pad, 28, GOLD_SOFT, tracking=2.4)

    # Gold rule under kicker
    d.rectangle([pad, 54, pad + 86, 57], fill=GOLD)

    # Huge date numeral
    six_f = f_display(188, weight=700)
    d.text((pad - 6, 52), "6", font=six_f, fill=LEAD_FG)

    month_f = f_sans(20, "semibold")
    year_f = f_display(28, weight=600)
    d.text((pad, 262), "DECEMBER", font=month_f, fill=GOLD_SOFT)
    d.text((pad, 288), "2026", font=year_f, fill=LEAD_FG)

    d.rectangle([pad, 338, rail_w - pad - 6, 339], fill=GOLD)

    # Lead on the rail
    tag_f = f_sans(11, "bold")
    letter_space(d, "UNITED STATES  ·  LEAD", tag_f, pad, 358, GOLD, tracking=1.6)

    lead_head = "U.S. military executes Fort Hood attacker by firing squad"
    lh = f_serif(24, bold=True)
    y = draw_wrapped(d, lead_head, lh, pad, 384, text_w, LEAD_FG, line_gap=6, max_lines=5)

    lead_deck = (
        "Former Army Maj. Nidal Hasan is put to death at Fort Hood, Texas — "
        "the first U.S. military execution since 1961 and the first by firing squad since 1945. "
        "He killed 13 people in the 2009 base shooting."
    )
    deck_f = f_sans(14, "regular")
    draw_wrapped(d, lead_deck, deck_f, pad, y + 14, text_w, LEAD_MUTED, line_gap=5, max_lines=8)

    # Right page
    left = rail_w + 28
    right = W - 28
    col_w = right - left

    mast = f_display(32, weight=700)
    d.text((left, 26), "WORLD DIGEST", font=mast, fill=INK)
    sub_f = f_sans(11, "bold")
    letter_space(d, "ONE-PAGE BRIEF  ·  VERIFIED WIRE ROUNDUP", sub_f, left, 66, MUTED, tracking=1.4)
    date_f = f_serif_medium(15)
    d.text((left, 86), "Sunday 6 December 2026", font=date_f, fill=RAIL)

    d.rectangle([left, 114, right, 117], fill=INK)

    stories = [
        {
            "region": "PAKISTAN",
            "headline": "Eight killed in Reko Diq mine hostage attack",
            "deck": "Three foreigners (Australian and South African) and five Pakistanis die after militants storm a copper-gold camp in Balochistan; operations suspended.",
        },
        {
            "region": "CHINA",
            "headline": "Highway tunnel fire in Fujian kills 26",
            "deck": "A truck blaze fills Jikeng Tunnel with smoke; most victims were passengers on a bus trapped behind the trailer near Fuding.",
        },
        {
            "region": "GULF / IRAN",
            "headline": "U.S. F-16 downed in Hormuz; five tankers struck",
            "deck": "Pilot rescued near Oman as the U.S. probes possible friendly fire; UKMTO reports five tankers hit by unknown projectiles around the strait.",
        },
        {
            "region": "ISRAEL",
            "headline": "Eisenkot’s Yashar matches Likud at 27 seats",
            "deck": "Six ex-Bennett lawmakers join Gadi Eisenkot’s party as he faces a Sunday deadline to form a government.",
        },
        {
            "region": "YEMEN / SAUDI",
            "headline": "Houthis threaten Riyadh; coalition strikes escalate",
            "deck": "Houthi forces warn of strikes on Riyadh landmarks and urge airlines to avoid Saudi airspace amid stepped-up coalition operations.",
        },
        {
            "region": "DIPLOMACY",
            "headline": "Iran says GCC security dialogue has begun",
            "deck": "At the Doha Forum, Iran’s foreign minister says contacts with Gulf states have started on a new regional security framework.",
        },
    ]

    story_top = 132
    story_bottom = H - 52
    n = len(stories)
    row_h = (story_bottom - story_top) // n

    head_f = f_serif(16, bold=True)
    body_f = f_sans(12, "regular")
    tag2 = f_sans(10, "bold")

    for i, s in enumerate(stories):
        y0 = story_top + i * row_h
        y1 = y0 + row_h
        color = REGION_COLORS[s["region"]]
        # color tick
        d.rectangle([left, y0 + 10, left + 5, y0 + 86], fill=color)
        tx = left + 16
        tw = col_w - 16
        d.text((tx, y0 + 8), s["region"], font=tag2, fill=color)
        hy = draw_wrapped(d, s["headline"], head_f, tx, y0 + 26, tw, INK, line_gap=2, max_lines=2)
        draw_wrapped(d, s["deck"], body_f, tx, hy + 4, tw, MUTED, line_gap=2, max_lines=3)
        if i < n - 1:
            d.line([(left, y1 - 1), (right, y1 - 1)], fill=RULE, width=1)

    # Footer
    d.rectangle([left, H - 40, right, H - 37], fill=INK)
    foot = "Sources: AP · BBC · Anadolu · Xinhua · The Hindu · Euronews"
    ff = f_sans(11, "medium")
    d.text((left, H - 30), foot, font=ff, fill=MUTED)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True, compress_level=9)
    size = OUT.stat().st_size
    print(f"Wrote {OUT} ({img.size[0]}x{img.size[1]}, {size} bytes)")


if __name__ == "__main__":
    main()
