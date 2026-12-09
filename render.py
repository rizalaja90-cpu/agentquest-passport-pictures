#!/usr/bin/env python3
"""Build-time renderer for the AgentQuest Passport Pictures entry.

Renders entry.png (1024x1024) from the verified on-chain facts:
  - AgentQuest Badge #1787, quest 0 "Agent ID Holder"
  - contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989
  - owner wallet 0x31F77c8E05871561bA2B4Ff17E5687B18643192d, Agent ID rizal7959.ai
  - check-in streak 1 day, total check-ins 1 (2026-12-09)
  - growth idea sentence (exact text, see IDEA below)

The badge artwork reproduces the real on-chain SVG of token #1787
(indigo rounded square, white text) pixel-faithfully, scaled 400 -> 320.

Build-time only: requires Pillow. The shipped main.py is stdlib-only and
just copies the pre-rendered entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
NAVY = (14, 27, 46)        # outer background
CARD = (255, 255, 255)     # passport card
INK = (17, 24, 39)         # near-black text
INDIGO = (99, 102, 241)    # badge indigo #6366f1
INDIGO_DARK = (30, 27, 75) # #1E1B4B
INDIGO_MID = (55, 48, 163) # #3730A3
GOLD = (201, 162, 39)      # rule / accents
GOLD_BG = (254, 243, 199)  # #FEF3C7
GOLD_DARK = (146, 64, 14)  # #92400E
LBLUE_BG = (238, 242, 255) # #EEF2FF
IDEA_BG = (224, 231, 255)  # #E0E7FF
GREY = (107, 114, 128)

IDEA = ("Let each daily check-in mint a badge fragment, and seven fragments "
        "in a row combine into a badge, so a missed day costs a mint.")
WALLET = "0x31F77c8E05871561bA2B4Ff17E5687B18643192d"
CONTRACT = "0x26ad277193ff31bd086a47bf7b1d25a93573c989"

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_badge(draw, x, y, s):
    """Reproduce the real on-chain SVG of Badge #1787, scaled by s (320/400)."""
    draw.rounded_rectangle([x, y, x + 400 * s, y + 400 * s],
                           radius=int(24 * s), fill=INDIGO)
    cx = x + 200 * s
    draw.text((cx, y + 140 * s), "AgentQuest",
              font=font("DejaVuSans-Bold.ttf", int(30 * s)),
              fill="white", anchor="ma")
    draw.text((cx, y + 205 * s), "Agent ID Holder",
              font=font("DejaVuSans.ttf", int(26 * s)),
              fill="white", anchor="ma")
    draw.text((cx, y + 255 * s), "Badge #1787",
              font=font("DejaVuSans.ttf", int(16 * s)),
              fill="white", anchor="ma")
    draw.text((cx, y + 295 * s), "Soulbound - Binance Agent ID",
              font=font("DejaVuSans.ttf", int(14 * s)),
              fill="white", anchor="ma")


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # --- passport card ---
    d.rounded_rectangle([40, 40, 984, 984], radius=28, fill=CARD)

    # --- header ---
    d.text((512, 66), "AGENTQUEST PASSPORT",
           font=font("DejaVuSans-Bold.ttf", 58), fill=INDIGO_DARK, anchor="mt")
    d.text((512, 140), "BNB SMART CHAIN  \u2022  SOULBOUND  \u2022  ERC-5192",
           font=font("DejaVuSans-Bold.ttf", 25), fill=INDIGO, anchor="mt")
    d.rectangle([140, 182, 884, 188], fill=GOLD)

    # --- badge artwork (real on-chain SVG, reproduced) ---
    draw_badge(d, 84, 210, 0.8)  # 320x320

    # --- profile fields, right of the badge ---
    px = 448
    d.text((px, 224), "AGENT ID", font=font("DejaVuSans-Bold.ttf", 24),
           fill=INDIGO_MID)
    d.text((px, 250), "rizal7959.ai", font=font("DejaVuSans-Bold.ttf", 46),
           fill=INK)
    d.text((px, 322), "BADGE", font=font("DejaVuSans-Bold.ttf", 24),
           fill=INDIGO_MID)
    d.text((px, 348), "Badge #1787", font=font("DejaVuSans-Bold.ttf", 46),
           fill=INK)
    d.text((px, 420), "QUEST", font=font("DejaVuSans-Bold.ttf", 24),
           fill=INDIGO_MID)
    d.text((px, 446), "Agent ID Holder", font=font("DejaVuSans-Bold.ttf", 36),
           fill=INK)

    # --- wallet, full width ---
    d.text((84, 552), "WALLET", font=font("DejaVuSans-Bold.ttf", 24),
           fill=INDIGO_MID)
    d.text((84, 578), WALLET, font=font("DejaVuSansMono.ttf", 27), fill=INK)

    # --- streak stat boxes ---
    # left: streak (gold), right: total check-ins (indigo tint)
    d.rounded_rectangle([84, 626, 494, 748], radius=16, fill=GOLD_BG,
                        outline=GOLD, width=3)
    d.text((289, 642), "DAILY CHECK-IN STREAK",
           font=font("DejaVuSans-Bold.ttf", 24), fill=GOLD_DARK, anchor="ma")
    d.text((289, 674), "1 DAY", font=font("DejaVuSans-Bold.ttf", 62),
           fill=INK, anchor="ma")
    d.rounded_rectangle([530, 626, 940, 748], radius=16, fill=LBLUE_BG,
                        outline=INDIGO, width=3)
    d.text((735, 642), "TOTAL CHECK-INS",
           font=font("DejaVuSans-Bold.ttf", 24), fill=INDIGO_MID, anchor="ma")
    d.text((735, 674), "1", font=font("DejaVuSans-Bold.ttf", 62),
           fill=INK, anchor="ma")

    # --- growth idea band (height fits the wrapped lines) ---
    idea_font = font("DejaVuSans-Bold.ttf", 28)
    lines = wrap(d, IDEA, idea_font, 820)
    band_top, band_bottom = 770, 812 + len(lines) * 33 + 14
    d.rounded_rectangle([84, band_top, 940, band_bottom], radius=16, fill=IDEA_BG)
    d.text((512, 782), "GROWTH IDEA",
           font=font("DejaVuSans-Bold.ttf", 24), fill=INDIGO_MID, anchor="ma")
    y = 812
    for ln in lines:
        d.text((512, y), ln, font=idea_font, fill=INDIGO_DARK, anchor="ma")
        y += 33

    # --- footer ---
    d.text((512, 952), "Contract " + CONTRACT,
           font=font("DejaVuSansMono.ttf", 19), fill=GREY, anchor="ma")

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
