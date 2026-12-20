"""
One-off announcement graphic in the brand style (grid template look): a headline, a short
subtitle, a bullet list, a call to action and a link.

Usage:
    python announce.py announcements/<name>.json out/<name>.png

JSON keys: kicker, headline, subtitle, list_title, items (list), why (optional), cta, link, size ([W, H], optional).
"""

import json
import sys

from PIL import Image, ImageDraw

from render import (GOLD, NAVY, SKY, NAME, SANS, SANS_BOLD, SANS_MEDIUM, SANS_SEMIBOLD,
                    font, fit, draw_block, clean_text)


def render(spec):
    W, H = spec.get("size", [1080, 1350])
    M = 90
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    step = 54
    for x in range(0, W + 1, step):
        d.line([(x, 0), (x, H)], fill=(19, 36, 62), width=1)
    for y in range(0, H + 1, step):
        d.line([(0, y), (W, y)], fill=(19, 36, 62), width=1)

    y = M
    # kicker pill
    fk = font(SANS_BOLD, 26)
    kt = clean_text(spec["kicker"])[0].upper()
    kw = fk.getlength(kt)
    d.rounded_rectangle([(M, y), (M + kw + 40, y + 48)], radius=24, fill=GOLD)
    d.text((M + 20, y + 9), kt, font=fk, fill=NAVY)
    d.text((M + kw + 64, y + 10), NAME, font=font(SANS_SEMIBOLD, 26), fill=SKY)
    y += 90

    # headline
    head = clean_text(spec["headline"])[0]
    fh, lines, lh, _ = fit(head, SANS_BOLD, W - 2 * M, 230, 66, 44, spacing=1.18)
    y = draw_block(d, lines, fh, lh, (M, y, W - 2 * M, len(lines) * lh), (255, 255, 255), valign="top")
    y += 14
    # subtitle
    sub = clean_text(spec["subtitle"])[0]
    fs, lines, lh, _ = fit(sub, SANS_MEDIUM, W - 2 * M, 130, 32, 24, spacing=1.35)
    y = draw_block(d, lines, fs, lh, (M, y, W - 2 * M, len(lines) * lh), SKY, valign="top")
    y += 34

    # list
    d.text((M, y), clean_text(spec["list_title"])[0], font=font(SANS_SEMIBOLD, 30), fill=GOLD)
    y += 56
    fi = font(SANS_MEDIUM, 32)
    for item in spec["items"]:
        t = clean_text(item)[0]
        d.ellipse([(M + 2, y + 13), (M + 16, y + 27)], fill=GOLD)
        d.text((M + 36, y), t, font=fi, fill=(255, 255, 255))
        y += 50

    # call to action box at the bottom
    box_h = 170
    by = H - M - box_h
    if spec.get("why"):
        from render import SERIF_ITALIC
        why = clean_text(spec["why"])[0]
        fw, lines, lh, _ = fit(why, SERIF_ITALIC, W - 2 * M, by - y - 60, 44, 30, spacing=1.25)
        draw_block(d, lines, fw, lh, (M, y + 20, W - 2 * M, by - y - 40), GOLD, align="center")
    d.rounded_rectangle([(M, by), (W - M, by + box_h)], radius=26, fill=GOLD)
    cta = clean_text(spec["cta"])[0]
    fc = font(SANS_BOLD, 44)
    d.text(((W - fc.getlength(cta)) / 2, by + 30), cta, font=fc, fill=NAVY)
    link = spec["link"]
    fl = font(SANS_SEMIBOLD, 34)
    d.text(((W - fl.getlength(link)) / 2, by + 100), link, font=fl, fill=NAVY)
    if y > by - 20:
        print("warning: list runs into the call-to-action box", file=sys.stderr)
    return img


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    render(spec).save(sys.argv[2])
    print(sys.argv[2])
