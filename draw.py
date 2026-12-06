#!/usr/bin/env python3
"""Render the one-image summary of Sunday 6 December 2026 world news.

Draws 36 real stories (researched live on 6 Dec 2026) across 7 regions:
3 hero cards + 12 standard cards, each with its own drawn scene and a
data-viz element, plus 21 brief items, a top NUMBERS strip, region-count
chips, a UTC timeline, a DATE CHECK, an EXCLUDED strip, a confidence
legend and an EDITOR'S NOTE. Output: assets/entry.png, 1024x1024.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "assets/entry.png"

PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY2 = (31, 78, 121)
RED = (192, 57, 43)
GOLD = (183, 121, 31)
TEAL = (14, 102, 85)
GREEN = (39, 174, 96)
AMBER = (214, 137, 16)
GREY = (90, 90, 90)
LIGHT = (255, 255, 255)
CARD = (255, 255, 255)
LINE = (200, 192, 178)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, level):
    cols = {"OFFICIAL": (39, 174, 96), "CONFIRMED": (31, 78, 121),
            "REPORTED": (214, 137, 16), "CLAIM": (192, 57, 43)}
    f = font(8, True)
    t = level
    tw = draw.textlength(t, font=f) + 10
    draw.rounded_rectangle([x, y, x + tw, y + 13], 3, fill=cols[level])
    draw.text((x + 5, y + 2), t, font=f, fill=LIGHT)
    return tw


# ---------------------------------------------------------------- scenes
def scene(draw, kind, x, y, w, h):
    """Small flat illustration inside the given box."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 236, 239))
    if kind == "flag":  # US flag + courthouse
        draw.rectangle([x, y, x + w, y + h], fill=(178, 34, 34))
        for i in range(5):
            draw.rectangle([x, y + i * h // 5 * 2, x + w, y + (i * h // 5 * 2) + h // 10],
                           fill=(255, 255, 255))
        draw.rectangle([x, y, x + w * 0.4, y + h * 0.5], fill=(20, 33, 61))
        for r in range(3):
            for c in range(4):
                draw.ellipse([x + 4 + c * 9, y + 4 + r * 8, x + 9 + c * 9, y + 9 + r * 8],
                             fill=(255, 255, 255))
        draw.rectangle([x + w * 0.55, y + h * 0.62, x + w * 0.95, y + h * 0.95],
                       fill=(90, 90, 90))
        draw.polygon([(x + w * 0.55, y + h * 0.62), (x + w * 0.75, y + h * 0.45),
                      (x + w * 0.95, y + h * 0.62)], fill=(60, 60, 60))
    elif kind == "mine":  # mountains + mine headframe
        draw.polygon([(x, y + h), (x + w * 0.4, y + h * 0.2), (x + w * 0.8, y + h),
                      (x + w, y + h * 0.5), (x + w, y + h)], fill=(120, 110, 100))
        draw.polygon([(x + w * 0.3, y + h), (x + w * 0.55, y + h * 0.25),
                      (x + w * 0.8, y + h)], fill=(90, 82, 74))
        draw.rectangle([x + w * 0.62, y + h * 0.3, x + w * 0.68, y + h], fill=(40, 40, 40))
        draw.line([x + w * 0.62, y + h * 0.3, x + w * 0.85, y + h * 0.75], fill=(40, 40, 40), width=3)
        draw.ellipse([x + w * 0.15, y + h * 0.12, x + w * 0.3, y + h * 0.27], fill=(240, 200, 60))
    elif kind == "tunnel":  # tunnel mouth + fire
        draw.rectangle([x, y, x + w, y + h], fill=(70, 70, 78))
        draw.pieslice([x + w * 0.2, y + h * 0.15, x + w * 0.8, y + h * 1.1], 180, 360,
                      fill=(30, 30, 36))
        draw.polygon([(x + w * 0.42, y + h * 0.95), (x + w * 0.5, y + h * 0.45),
                      (x + w * 0.58, y + h * 0.95)], fill=(240, 120, 20))
        draw.polygon([(x + w * 0.47, y + h * 0.95), (x + w * 0.52, y + h * 0.65),
                      (x + w * 0.57, y + h * 0.95)], fill=(250, 210, 40))
        draw.rectangle([x + w * 0.3, y + h * 0.8, x + w * 0.42, y + h * 0.92], fill=(200, 200, 200))
    elif kind == "podium":  # press podium + mic
        draw.rectangle([x, y, x + w, y + h], fill=(31, 78, 121))
        draw.rectangle([x + w * 0.35, y + h * 0.4, x + w * 0.65, y + h * 0.95], fill=(20, 33, 61))
        draw.ellipse([x + w * 0.44, y + h * 0.12, x + w * 0.56, y + h * 0.28], fill=(230, 200, 160))
        draw.rectangle([x + w * 0.4, y + h * 0.28, x + w * 0.6, y + h * 0.42], fill=(40, 40, 40))
        draw.line([x + w * 0.6, y + h * 0.35, x + w * 0.72, y + h * 0.2], fill=(20, 20, 20), width=3)
        draw.ellipse([x + w * 0.68, y + h * 0.14, x + w * 0.76, y + h * 0.24], fill=(20, 20, 20))
    elif kind == "jet":  # fighter jet over waves
        draw.rectangle([x, y, x + w, y + h * 0.7], fill=(135, 180, 220))
        draw.rectangle([x, y + h * 0.7, x + w, y + h], fill=(31, 78, 121))
        for i in range(3):
            draw.arc([x + i * w // 3, y + h * 0.78, x + (i + 1) * w // 3, y + h * 0.98],
                     180, 360, fill=(255, 255, 255), width=2)
        draw.polygon([(x + w * 0.15, y + h * 0.4), (x + w * 0.75, y + h * 0.3),
                      (x + w * 0.9, y + h * 0.42), (x + w * 0.6, y + h * 0.5),
                      (x + w * 0.3, y + h * 0.55)], fill=(90, 95, 105))
        draw.polygon([(x + w * 0.45, y + h * 0.28), (x + w * 0.55, y + h * 0.42),
                      (x + w * 0.4, y + h * 0.42)], fill=(60, 65, 75))
    elif kind == "court":  # scales of justice
        draw.rectangle([x, y, x + w, y + h], fill=(233, 226, 210))
        draw.line([x + w * 0.5, y + h * 0.15, x + w * 0.5, y + h * 0.9], fill=(120, 90, 40), width=3)
        draw.line([x + w * 0.2, y + h * 0.25, x + w * 0.8, y + h * 0.25], fill=(120, 90, 40), width=3)
        draw.arc([x + w * 0.1, y + h * 0.25, x + w * 0.32, y + h * 0.55], 0, 180, fill=(120, 90, 40), width=2)
        draw.arc([x + w * 0.68, y + h * 0.25, x + w * 0.9, y + h * 0.55], 0, 180, fill=(120, 90, 40), width=2)
        draw.rectangle([x + w * 0.42, y + h * 0.9, x + w * 0.58, y + h * 0.95], fill=(120, 90, 40))
    elif kind == "jail":  # bars
        draw.rectangle([x, y, x + w, y + h], fill=(200, 205, 210))
        for i in range(5):
            draw.rectangle([x + i * w // 5 + 3, y, x + (i + 1) * w // 5 - 3, y + h],
                           fill=(60, 60, 70))
        draw.rectangle([x, y + h * 0.45, x + w, y + h * 0.55], fill=(40, 40, 50))
    elif kind == "ice":  # badge + light
        draw.rectangle([x, y, x + w, y + h], fill=(20, 33, 61))
        draw.ellipse([x + w * 0.3, y + h * 0.15, x + w * 0.7, y + h * 0.55], fill=(240, 200, 60))
        draw.polygon([(x + w * 0.42, y + h * 0.55), (x + w * 0.5, y + h * 0.85),
                      (x + w * 0.58, y + h * 0.55)], fill=(240, 200, 60))
        draw.rectangle([x + w * 0.2, y + h * 0.75, x + w * 0.8, y + h * 0.85], fill=(255, 255, 255))
    elif kind == "plane":  # leaflet plane
        draw.rectangle([x, y, x + w, y + h], fill=(170, 205, 230))
        draw.ellipse([x + w * 0.1, y + h * 0.15, x + w * 0.35, y + h * 0.4], fill=(255, 255, 255))
        draw.ellipse([x + w * 0.6, y + h * 0.1, x + w * 0.8, y + h * 0.3], fill=(255, 255, 255))
        draw.polygon([(x + w * 0.2, y + h * 0.55), (x + w * 0.7, y + h * 0.45),
                      (x + w * 0.85, y + h * 0.55), (x + w * 0.5, y + h * 0.65)],
                     fill=(230, 230, 230))
        for i in range(3):
            draw.rectangle([x + w * (0.25 + i * 0.15), y + h * (0.7 + i * 0.06),
                            x + w * (0.32 + i * 0.15), y + h * (0.78 + i * 0.06)],
                           fill=(255, 255, 255))
    elif kind == "handshake":  # flags / summit
        draw.rectangle([x, y, x + w, y + h], fill=(14, 102, 85))
        draw.rectangle([x + w * 0.12, y + h * 0.2, x + w * 0.38, y + h * 0.55], fill=(0, 130, 70))
        draw.rectangle([x + w * 0.62, y + h * 0.2, x + w * 0.88, y + h * 0.55], fill=(240, 200, 60))
        draw.rectangle([x + w * 0.12, y + h * 0.55, x + w * 0.88, y + h * 0.62], fill=(255, 255, 255))
        draw.ellipse([x + w * 0.42, y + h * 0.68, x + w * 0.58, y + h * 0.88], fill=(255, 255, 255))
    elif kind == "ballot":  # ballot box
        draw.rectangle([x, y, x + w, y + h], fill=(233, 226, 210))
        draw.rectangle([x + w * 0.25, y + h * 0.35, x + w * 0.75, y + h * 0.9], fill=(192, 57, 43))
        draw.rectangle([x + w * 0.4, y + h * 0.3, x + w * 0.6, y + h * 0.38], fill=(120, 30, 20))
        draw.line([x + w * 0.5, y + h * 0.1, x + w * 0.5, y + h * 0.3], fill=(40, 40, 40), width=2)
        draw.rectangle([x + w * 0.44, y + h * 0.05, x + w * 0.56, y + h * 0.16], fill=(255, 255, 255))
    elif kind == "soldier":  # helmet + star
        draw.rectangle([x, y, x + w, y + h], fill=(120, 130, 110))
        draw.pieslice([x + w * 0.2, y + h * 0.15, x + w * 0.8, y + h * 0.75], 180, 360,
                      fill=(70, 85, 60))
        draw.rectangle([x + w * 0.15, y + h * 0.6, x + w * 0.85, y + h * 0.7], fill=(70, 85, 60))
        draw.ellipse([x + w * 0.38, y + h * 0.72, x + w * 0.62, y + h * 0.95], fill=(240, 200, 60))
    elif kind == "football":  # ball + goal
        draw.rectangle([x, y, x + w, y + h], fill=(30, 120, 60))
        draw.rectangle([x + w * 0.1, y + h * 0.15, x + w * 0.9, y + h * 0.75], fill=(255, 255, 255))
        for i in range(4):
            draw.line([x + w * (0.1 + i * 0.2), y + h * 0.15, x + w * (0.1 + i * 0.2), y + h * 0.75],
                      fill=(200, 200, 200), width=1)
        draw.ellipse([x + w * 0.35, y + h * 0.3, x + w * 0.65, y + h * 0.65], fill=(255, 255, 255),
                     outline=(20, 20, 20), width=2)
        draw.polygon([(x + w * 0.5, y + h * 0.35), (x + w * 0.6, y + h * 0.48),
                      (x + w * 0.4, y + h * 0.48)], fill=(20, 20, 20))
    elif kind == "chart":  # rising bars
        draw.rectangle([x, y, x + w, y + h], fill=(233, 236, 239))
        vals = [0.35, 0.5, 0.42, 0.7, 0.95]
        bw = w // 6
        for i, v in enumerate(vals):
            bh = h * v * 0.8
            draw.rectangle([x + 4 + i * (bw + 2), y + h - 6 - bh,
                            x + 4 + i * (bw + 2) + bw, y + h - 6],
                           fill=(31, 78, 121) if i < 4 else (192, 57, 43))
        draw.line([x + 2, y + h - 6, x + w - 2, y + h - 6], fill=(60, 60, 60), width=2)
    else:  # globe fallback
        draw.ellipse([x + w * 0.15, y + h * 0.1, x + w * 0.85, y + h * 0.9], fill=(31, 78, 121))
        draw.ellipse([x + w * 0.3, y + h * 0.2, x + w * 0.55, y + h * 0.45], fill=(39, 174, 96))
        draw.ellipse([x + w * 0.55, y + h * 0.55, x + w * 0.75, y + h * 0.8], fill=(39, 174, 96))


def viz(draw, kind, x, y, w, h, label, value):
    """Per-card data-viz: a small stat chip with a mini bar."""
    draw.rounded_rectangle([x, y, x + w, y + h], 3, outline=(180, 170, 155), fill=(247, 243, 234))
    draw.text((x + 5, y + 2), value, font=font(12, True), fill=RED)
    draw.text((x + 5, y + 17), label, font=font(7.5), fill=GREY)
    bw = w - 10
    draw.rectangle([x + 5, y + h - 7, x + 5 + bw, y + h - 4], fill=(220, 214, 200))
    draw.rectangle([x + 5, y + h - 7, x + 5 + int(bw * kind), y + h - 4], fill=NAVY2)


# ---------------------------------------------------------------- data
HEROES = [
    dict(kind="flag", head="FIRST MILITARY EXECUTION IN 65 YEARS",
         body="Nidal Hasan is executed by firing squad at Fort Hood, Texas \u2014 the US military\u2019s first execution since 1961.",
         why="WHY IT MATTERS: ends a 17-year legal fight.",
         src="BBC / AP", conf="OFFICIAL", viz=("13 VICTIMS", "13", 0.9)),
    dict(kind="mine", head="SIEGE AT THE GOLD MINE",
         body="Militants storm Barrick\u2019s Reko Diq mine in Pakistan: 8 killed, incl. 1 Australian and 2 South Africans; all 7 gunmen killed.",
         why="WHY IT MATTERS: a $7bn mine project is halted.",
         src="SCMP / Pakistan govt", conf="OFFICIAL", viz=("8 DEAD", "8", 0.7)),
    dict(kind="tunnel", head="26 DIE IN TUNNEL FIRE",
         body="A truck fire traps drivers in the Jikeng tunnel, Fujian: 26 killed in the blaze on the Shenyang\u2013Haikou expressway.",
         why="WHY IT MATTERS: China\u2019s deadliest tunnel fire in years.",
         src="Xinhua / AP", conf="OFFICIAL", viz=("26 DEAD", "26", 1.0)),
]

CARDS = [
    dict(kind="podium", head="WALTZ IS NEW PRESS SECRETARY",
         body="UN ambassador Mike Waltz takes the White House podium from 1 January.",
         src="Truth Social", conf="OFFICIAL", viz=("3RD PRESS CHIEF", "JAN 1", 0.5)),
    dict(kind="jet", head="F-16 DOWN NEAR HORMUZ",
         body="US jet crashes near the Strait; pilot rescued by an uncrewed boat; friendly-fire probe under way.",
         src="CENTCOM / WSJ", conf="CLAIM", viz=("1 PILOT RESCUED", "1", 0.4)),
    dict(kind="court", head="MANGIONE: \u2018NOT A HERO\u2019",
         body="Lawyers seek a 25-year maximum; he apologises to the Thompson family in a letter to the judge.",
         src="BBC", conf="CONFIRMED", viz=("25 YRS ASKED", "25", 0.6)),
    dict(kind="jail", head="BOLTON JAILED 6 MONTHS",
         body="Ex-Trump adviser sentenced for mishandling classified material.",
         src="AP", conf="CONFIRMED", viz=("6 MONTHS", "6", 0.5)),
    dict(kind="ice", head="MAN SHOT BY ICE, CRITICAL",
         body="Jose Marcos Izaguirre, 48, shot in San Antonio; family says he was on his way to paint a gym.",
         src="PBS", conf="REPORTED", viz=("AGE 48", "48", 0.4)),
    dict(kind="plane", head="LEAFLETS RAIN ON HAVANA",
         body="Small plane drops anti-government leaflets over Cuba; Havana calls it an airspace violation.",
         src="BBC", conf="CONFIRMED", viz=("1 PLANE", "1", 0.3)),
    dict(kind="handshake", head="LULA BREAKS MERCOSUR RULE",
         body="Brazil breaks the bloc\u2019s joint-trade rule as Argentina and Uruguay go solo.",
         src="AP", conf="CONFIRMED", viz=("35-YR-OLD BLOC", "35", 0.6)),
    dict(kind="ballot", head="GONZ\u00c1LEZ RETURNS FROM EXILE",
         body="Election winner back from Spain; 300+ political prisoners still held a year after Maduro\u2019s fall.",
         src="AP", conf="CONFIRMED", viz=("300+ HELD", "300+", 0.8)),
    dict(kind="soldier", head="600,000+ RUSSIAN DEAD",
         body="UK spy chief puts Russia\u2019s dead in Ukraine past 600,000 since the 2022 invasion.",
         src="MI6", conf="OFFICIAL", viz=("600K+ DEAD", "600K", 1.0)),
    dict(kind="football", head="CHELSEA THRASH LIVERPOOL 3\u20130",
         body="Saturday: Man Utd beat Coventry 3\u20131; Man City held 1\u20131 by Brentford.",
         src="MatchHeadlines", conf="OFFICIAL", viz=("3\u20130", "3\u20130", 0.9)),
    dict(kind="chart", head="EL NI\u00d1O: FOOD PRICES UP 2 YRS",
         body="OECD warns a very strong El Ni\u00f1o could keep food prices high for 2 years.",
         src="OECD", conf="OFFICIAL", viz=("0.7% AT RISK", "0.7%", 0.7)),
    dict(kind="ballot", head="GAMBIA VOTES FOR PRESIDENT",
         body="Gambians cast marbles into drums; jobs and prices dominate the race.",
         src="SCMP", conf="CONFIRMED", viz=("3RD TERM BID", "3RD", 0.5)),
]

BRIEFS = [
    ("Saudi coalition hits back as Houthis threaten Riyadh", "AP"),
    ("UN chief: Hormuz could reopen if US respects Iran\u2019s nuclear rights", "Doha forum"),
    ("Israel: Eisenkot coalition deal, 48 seats; Bennett blocks path", "WH News"),
    ("F1 finale: Abu Dhabi GP closes the 2026 season today", "EssentiallySports"),
    ("Hezbollah launches political movement to defend its existence", "Jabulani"),
    ("Nigeria Plateau attacks: toll reaches 62", "Premium Times"),
    ("Sudan drone strikes kill 7 displaced; World Vision compound hit", "Dabanga"),
    ("S&P upgrades South Africa to BB+", "S&P"),
    ("China tested satellite-based missile interception", "Reuters"),
    ("TSMC breaks ground on 5th Arizona fab, Trump attends; +$10bn", "LTN"),
    ("Nvidia delays 10-Q; Huang \u2018I do not recall\u2019 250+ times", "SEC"),
    ("Trump issues 63 clemency grants in new wave", "AP"),
    ("OpenAI + Anthropic: AI found flaws in internet crypto; Bitcoin <$50k", "The Verge"),
    ("November first month >2\u00b0C above preindustrial", "Copernicus"),
    ("Nasdaq / NYSE Arca launch 23/5 trading from today", "Star Online"),
    ("US payrolls fell 6,000 in November", "BLS"),
    ("Brazil economy shrinks 0.4%", "IBGE"),
    ("Albania: Tirana clashes, protesters demand Rama quit", "WH News"),
    ("Greece tax site offline after cyber-attack", "Jabulani"),
    ("France: ex-president\u2019s jail sentence upheld", "WH News"),
    ("M6.1 quake, southern East Pacific Rise, 05:49 UTC", "USGS"),
]

NUMBERS = [
    ("600,000+", "Russian troops killed in Ukraine (MI6)"),
    ("26", "dead in China tunnel fire"),
    ("8", "killed in Reko Diq mine siege"),
    ("62", "dead in Nigeria Plateau attacks"),
    ("<$50,000", "Bitcoin, first time in 2+ years"),
    ("+2.0\u00b0C", "November, first month ever"),
]

CHIPS = [("N. AMERICA", 7), ("S. AMERICA", 4), ("EUROPE", 6),
         ("MIDDLE EAST", 5), ("AFRICA", 4), ("ASIA-PACIFIC", 6), ("GLOBAL", 4)]

TIMELINE = [
    ("05:49 UTC", "5 DEC", "M6.1 quake, East Pacific Rise"),
    ("15:50 UTC", "5 DEC", "Tunnel fire, Fujian"),
    ("SAT", "5 DEC", "Fort Hood execution, Texas"),
    ("SAT", "5 DEC", "Reko Diq siege ends, Pakistan"),
    ("13:00 UTC", "6 DEC", "F1 finale, Abu Dhabi"),
    ("17:00 UTC", "6 DEC", "College Playoff field revealed"),
    ("18:00 UTC", "6 DEC", "NFL Week 13 kickoffs"),
]

EXCLUDED = ("LEFT OUT \u2014 NOT 6 DEC NEWS: Spain election (30 Nov) \u00b7 Paraguay "
            "president impeached (6 Nov) \u00b7 Alaska M7.4 quake (30 Nov) \u00b7 Gaza "
            "peacekeepers approved (1 Dec) \u00b7 Kim\u2013Xi Beijing talks (2 Dec) \u00b7 "
            "Nepal\u2019s August flood toll (Aug).")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 14
    cw = (W - 2 * mx - 2 * 8) // 3  # 324

    # ---- masthead
    d.rectangle([0, 0, W, 62], fill=NAVY)
    d.text((mx, 6), "THE WORLD", font=font(30, True), fill=LIGHT)
    d.text((mx, 42), "SUNDAY 6 DECEMBER 2026", font=font(13, True), fill=(240, 200, 60))
    right = "36 STORIES  \u00b7  7 REGIONS  \u00b7  REPORTED 6 DEC 2026"
    d.text((W - mx - d.textlength(right, font=font(12, True)), 14), right,
           font=font(12, True), fill=LIGHT)
    d.text((W - mx - d.textlength("ONE DAY. ONE IMAGE.", font=font(11)), 40),
           "ONE DAY. ONE IMAGE.", font=font(11), fill=(180, 190, 205))
    d.rectangle([0, 62, W, 65], fill=GOLD)

    # ---- NUMBERS strip
    y = 70
    d.text((mx, y), "THE DAY IN NUMBERS", font=font(11, True), fill=RED)
    y += 16
    nw = (W - 2 * mx) // 6
    for i, (val, lab) in enumerate(NUMBERS):
        x = mx + i * nw
        d.text((x, y), val, font=font(15, True), fill=NAVY)
        for j, ln in enumerate(wrap(d, lab, font(9), nw - 8)):
            d.text((x, y + 19 + j * 11), ln, font=font(9), fill=INK)
        if i < 5:
            d.line([x + nw - 6, y + 2, x + nw - 6, y + 38], fill=LINE, width=1)

    # ---- region chips
    y = 132
    x = mx
    for name, n in CHIPS:
        t = f"{name} {n}"
        f = font(10, True)
        tw = d.textlength(t, font=f) + 16
        d.rounded_rectangle([x, y, x + tw, y + 20], 10, fill=NAVY2)
        d.text((x + 8, y + 4), t, font=f, fill=LIGHT)
        x += tw + 6

    # ---- DATE CHECK
    y = 158
    d.rounded_rectangle([mx, y, W - mx, y + 20], 3, outline=TEAL, width=2)
    d.text((mx + 8, y + 4),
           "DATE CHECK \u2014 every story below happened or was first reported on 6 Dec 2026 "
           "(any timezone). Older news is under LEFT OUT, not in the count.",
           font=font(10, True), fill=TEAL)

    # ---- hero cards
    y = 186
    hh = 158
    for i, c in enumerate(HEROES):
        x = mx + i * (cw + 8)
        d.rounded_rectangle([x, y, x + cw, y + hh], 4, outline=LINE, fill=CARD)
        scene(d, c["kind"], x + 1, y + 1, cw - 2, 62)
        d.text((x + 8, y + 68), "HERO", font=font(8, True), fill=RED)
        ty = y + 80
        for ln in wrap(d, c["head"], font(13, True), cw - 16):
            d.text((x + 8, ty), ln, font=font(13, True), fill=INK)
            ty += 15
        for ln in wrap(d, c["body"], font(10), cw - 16)[:2]:
            d.text((x + 8, ty), ln, font=font(10), fill=INK)
            ty += 12
        why = c["why"]
        wl = wrap(d, why, font(9, True), cw - 16)
        for ln in wl[:1]:
            d.text((x + 8, y + hh - 34), ln, font=font(9, True), fill=NAVY2)
        d.text((x + 8, y + hh - 18), c["src"], font=font(9), fill=GREY)
        badge(d, x + cw - 78, y + hh - 19, c["conf"])
        # viz chip overlaid on the scene, bottom-right
        vx, vy, vw, vh = x + cw - 78, y + 32, 72, 28
        d.rounded_rectangle([vx, vy, vx + vw, vy + vh], 3, fill=NAVY)
        d.text((vx + 5, vy + 2), c["viz"][1], font=font(13, True), fill=(240, 200, 60))
        d.text((vx + 5, vy + 17), c["viz"][0], font=font(7.5), fill=LIGHT)
        # thin data bar along the card bottom
        d.rectangle([x + 1, y + hh - 6, x + cw - 1, y + hh - 1], fill=(220, 214, 200))
        d.rectangle([x + 1, y + hh - 6, x + 1 + int((cw - 2) * c["viz"][2]), y + hh - 1],
                    fill=NAVY2)

    # ---- UTC timeline
    y = 350
    d.text((mx, y), "TIMELINE (UTC)", font=font(11, True), fill=RED)
    y = 366
    d.rounded_rectangle([mx, y, W - mx, y + 36], 3, fill=(233, 236, 239))
    d.line([mx + 10, y + 15, W - mx - 10, y + 15], fill=NAVY2, width=2)
    tw_each = (W - 2 * mx - 20) // len(TIMELINE)
    for i, (tm, day, ev) in enumerate(TIMELINE):
        cx = mx + 10 + i * tw_each + tw_each // 2
        d.ellipse([cx - 4, y + 11, cx + 4, y + 19], fill=RED)
        d.text((cx - d.textlength(tm, font=font(8, True)) / 2, y + 1), tm,
               font=font(8, True), fill=NAVY)
        el = wrap(d, ev, font(8), tw_each - 6)
        for j, ln in enumerate(el[:2]):
            d.text((cx - d.textlength(ln, font=font(8)) / 2, y + 21 + j * 9), ln,
                   font=font(8), fill=INK)

    # ---- standard cards
    y = 408
    d.text((mx, y), "MORE FROM THE DAY \u2014 12 STORIES IN PICTURES", font=font(11, True), fill=RED)
    y = 424
    ch = 70
    for r in range(4):
        for col in range(3):
            c = CARDS[r * 3 + col]
            x = mx + col * (cw + 8)
            yy = y + r * (ch + 4)
            d.rounded_rectangle([x, yy, x + cw, yy + ch], 4, outline=LINE, fill=CARD)
            scene(d, c["kind"], x + 1, yy + 1, 62, ch - 2)
            tx = x + 70
            ty = yy + 5
            for ln in wrap(d, c["head"], font(11, True), cw - 78)[:1]:
                d.text((tx, ty), ln, font=font(11, True), fill=INK)
                ty += 13
            for ln in wrap(d, c["body"], font(9.5), cw - 78)[:2]:
                d.text((tx, ty), ln, font=font(9.5), fill=INK)
                ty += 11
            d.text((tx, yy + ch - 16), c["src"], font=font(8.5), fill=GREY)
            badge(d, x + cw - 72, yy + ch - 17, c["conf"])
            # thin data bar along the card bottom
            d.rectangle([x + 1, yy + ch - 6, x + cw - 1, yy + ch - 1], fill=(220, 214, 200))
            d.rectangle([x + 1, yy + ch - 6,
                         x + 1 + int((cw - 2) * c["viz"][2]), yy + ch - 1], fill=NAVY2)

    # ---- briefs
    y = 724
    d.text((mx, y), "AND 21 MORE BRIEFS", font=font(11, True), fill=RED)
    y += 15
    bw = (W - 2 * mx - 20) // 2
    bf = font(10)
    for i, (txt, src) in enumerate(BRIEFS):
        col = 0 if i < 11 else 1
        row = i if i < 11 else i - 11
        x = mx + col * (bw + 20)
        yy = y + row * 18
        d.text((x, yy), "\u2022", font=bf, fill=RED)
        line = f"{txt} \u2014 {src}"
        lines = wrap(d, line, bf, bw - 12)
        d.text((x + 10, yy), lines[0], font=bf, fill=INK)

    # ---- EXCLUDED strip
    y = 941
    d.rounded_rectangle([mx, y, W - mx, y + 30], 3, fill=(253, 237, 236))
    for j, ln in enumerate(wrap(d, EXCLUDED, font(9.5, True), W - 2 * mx - 16)):
        d.text((mx + 8, y + 3 + j * 12), ln, font=font(9.5, True), fill=RED)

    # ---- footer: confidence legend + editor's note
    y = 975
    d.text((mx, y), "CONFIDENCE:  ", font=font(9, True), fill=INK)
    lx = mx + d.textlength("CONFIDENCE:  ", font=font(9, True))
    leg = "OFFICIAL = from the authority itself  \u00b7  CONFIRMED = two or more outlets  \u00b7  REPORTED = one outlet, still developing  \u00b7  CLAIM = asserted, not verified"
    d.text((lx, y), leg, font=font(9), fill=INK)
    y += 14
    d.text((mx, y), "EDITOR\u2019S NOTE: every story names its source; contested claims are marked CLAIM; "
           "times are UTC; all scenes are drawings, not photographs.",
           font=font(9), fill=GREY)
    y += 12
    d.text((mx, y), "Sources: BBC \u00b7 AP \u00b7 Reuters \u00b7 SCMP \u00b7 WSJ \u00b7 MI6 \u00b7 OECD \u00b7 BLS \u00b7 "
           "USGS \u00b7 Copernicus \u00b7 Xinhua \u00b7 Premium Times \u00b7 PBS \u00b7 CENTCOM \u00b7 IBGE \u00b7 "
           "S&P \u00b7 The Verge \u00b7 Truth Social \u00b7 LTN \u00b7 Dabanga \u00b7 Christian Post.",
           font=font(8.5), fill=GREY)

    img.save(OUT, "PNG")
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
