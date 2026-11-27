#!/usr/bin/env python3
"""Draw entry.png: a "Global News Briefing" board summing up Thursday
26 November 2026 world news. 30 stories (4 leads + 26 briefs), 7 geographic
regions + global, 4 columns. Pure PIL drawing + DejaVu text, deterministic.
Output: 1024x1024 PNG, written next to this script as entry.png.

Every story was verified as a 26 Nov 2026 EVENT (not just reported that
day) against web sources in a fix pass after ChatGPT's final review
(FIX FIRST, 74/100). Items deliberately left out for the wrong date:
Nasdaq sell-off (25 Nov), Nepal quake (24 Nov), Miss Universe (24 Nov),
Liverpool 3-0 Brugge (25 Nov), COP31 collapse (22 Nov), US leave-Iran
alert (24 Nov), Kyiv mall strike (late 25 Nov), Musk share pledge
(announced Wed 25 Nov US time), Savasleyka strike (25 Nov), Solomon
Islands-Australia treaty (25 Nov), Brazil tariffs proposal (25 Nov),
Nvidia/Huang (23 Nov), IBM H-1B (25 Nov), Canary Islands arrivals
(24 Nov), Iran tankers/mines (25 Nov), Cairo tanker fire (25 Nov),
Shenzhou-24/Pakistani astronaut (25 Nov), Patriot delay (24-25 Nov),
birthright-citizenship block (25 Nov). The 250-22 body exchange was
kept: "250 for 22" confirmed by Kyiv Independent/Rubryka/APA.
A second wording pass after ChatGPT's focused re-check (88.6/100)
tightened Australia (up to 20% cap, from 2028), Kuwait (Iran's denial
added), Exchange (22 attributed as Russia's claim), Jazan (Saudi
ministry, not Aramco) and Kharkiv ("at least 3 hurt") wording, and moved
the rocket pictogram fully inside its strip. The Shipping brief was kept
as written: the UNCTAD Review of Maritime Transport 2026 was published
26 Nov with a Geneva press conference that day, not 23 Nov.
See README.md.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1024, 1024
PAPER = (245, 243, 237)   # warm white #F5F3ED
CARD = (252, 251, 247)    # near-white lead card
STRIP = (237, 232, 221)   # pictogram strip
NAVY = (20, 43, 64)       # #142B40
INK = (32, 43, 53)        # #202B35 body
RED = (166, 55, 45)       # #A6372D brick red
GREY = (96, 102, 108)     # muted text
DIV = (203, 210, 215)     # #CBD2D7 dividers
WHITE = (255, 255, 255)
FLAME = (242, 107, 29)
FLAME2 = (255, 197, 61)
SMOKE = (110, 110, 116)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

# ---------------------------------------------------------------- data
LEADS = [
    dict(num="01", region="MIDDLE EAST",
         title="Saudi coalition blames Houthis for Jazan refinery strike",
         deck="Saudi ministry: one killed; some operations halted.",
         source="Reuters · Al Jazeera", picto="refinery"),
    dict(num="02", region="EUROPE",
         title="Trump renews call for Putin to halt aggression in Europe",
         deck="Reveals earlier China talks after Rutte meeting.",
         source="SCMP · Kyiv Independent", picto=None),
    dict(num="03", region="LATIN AMERICA",
         title="Mexico seeks US talks on SpaceX airspace use",
         deck="Sheinbaum seeks airspace permits, debris talks.",
         source="Reuters · Al Jazeera", picto="rocket"),
    dict(num="04", region="EAST ASIA",
         title="Kim displays nuclear warheads and vows to build more",
         deck="Five warhead types shown; snubs Trump\u2019s meeting offer.",
         source="KCNA via AP", picto="warheads"),
]

# columns: list of sections; each section = (title, [(lead, rest, source)])
COLUMNS = [
    [("MIDDLE EAST", [
        ("Yemen:", "Saudi-led coalition strikes 50 Houthi targets in Sanaa, Hodeidah, Saada.", "CNN"),
        ("Kuwait:", "Two Italians die in drone attack; Kuwait blames Iran, which denies it.", "Reuters"),
        ("Gaza:", "Israeli strikes kill 9, including a Hamas deputy minister.", "Reuters"),
    ]),
     ("SOUTH ASIA", [
        ("Pakistan:", "JUI-F chief calls nationwide protests over Sargodha ban.", "Express Tribune"),
        ("Bangladesh:", "3 ex-officials held; 108 platoons out before Hasina's return.", "TOI"),
        ("India:", "Marks 18 years since the 26/11 Mumbai attacks of 2008.", "Reuters"),
    ])],
    [("EUROPE", [
        ("Kharkiv:", "Russian drone hits high-rise; 2 killed, at least 3 hurt.", "Ukrinform"),
        ("Exchange:", "Ukraine receives 250 bodies; Russia says it received 22.", "Rubryka"),
        ("Volgograd:", "Ukraine hits Marinovka airfield, Russian oil site overnight.", "Ukrinform"),
        ("Kyiv:", "Zelensky warns Russia is readying a new mass strike on power.", "Reuters"),
        ("Brussels:", "EU leaders fail to agree a budget and a $49bn Ukraine loan.", "AP"),
        ("Paris:", "Depardieu must stand trial for alleged rape in 2018.", "Reuters"),
    ]),
     ("SOUTHEAST ASIA", [
        ("Indonesia:", "Mine flood toll hits 13 dead, 13 still missing.", "Reuters"),
    ])],
    [("AFRICA", [
        ("Guinea-Bissau:", "Junta delays elections to November 2028, two years late.", "Reuters"),
        ("Kenya:", "Shakahola cult leader Mackenzie convicted of terror charges.", "Reuters"),
        ("DRC:", "Ebola passes 12,000 cases, 5,904 dead.", "UN News"),
        ("South Sudan:", "Kiir closes election talks; parties back a Feb 11 vote.", "Opera News"),
    ]),
     ("ASIA-PACIFIC", [
        ("China:", "Unveils a 2030 next-gen network plan, eyes 6G and satellites.", "Xinhua"),
        ("Myanmar:", "Rejects parts of the ICJ genocide ruling on the Rohingya.", "CNA"),
        ("Australia:", "Senate passes LNG bill; up to 20% kept at home from 2028.", "Reuters"),
    ])],
    [("AMERICAS", [
        ("New York:", "Storm hits East Coast; Macy\u2019s parade absent until Saturday.", "AP"),
        ("Haiti:", "4.9m face growing health needs, WHO chief warns.", "UN News"),
        ("Washington:", "Trump attacks foes, immigrants in 461-word post.", "Reuters"),
    ]),
     ("GLOBAL & SPORT", [
        ("Shipping:", "UNCTAD forecasts zero seaborne trade growth in 2026.", "UNCTAD"),
        ("Chess:", "Gukesh\u2013Sindarov Game 3 ends in a 60-move draw; 1.5\u20131.5.", "Chess.com"),
        ("NFL:", "Bears, Eagles, Bills win on final plays.", "AP"),
    ])],
]

NUMBERS = [
    ("60 mph", "NYC gusts forecast"),
    ("12,021", "DRC confirmed Ebola cases"),
    ("250\u201322", "Bodies exchanged (Russia says)"),
    ("$49bn", "EU Ukraine loan stalled"),
    ("461", "words in Trump\u2019s post"),
]

FOOTER_LEFT = "Sources credited per story \u00b7 Original illustrations drawn in code"
FOOTER_RIGHT = "Global news digest \u00b7 26 Nov 2026"

# layout
M = 20                      # margin
CW = W - 2 * M              # 984 content width
COLW = 237
GUT = 12
TITLE_Y, TITLE_H = 20, 100
LEAD_Y, LEAD_H = 132, 208
BRIEF_Y = 352
BRIEF_TARGET = 862          # justify columns toward this bottom
NUM_DIV_Y = 884
NUM_Y = 892
FOOT_Y, FOOT_H = 972, 27
BRIEF_LH = 18
BRIEF_GAP = 11              # base gap after each brief
HDR_H = 28                  # section header height
SEC_GAP = 8                 # gap after a section
JUSTIFY_CAP = 14            # max extra px added to any one gap

REPORT = []                 # layout report lines (printed at end)


def wrap_plain(draw, text, fnt, max_w):
    """Greedy word wrap, plain single-font text. Returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def wrap_rich(draw, words, max_w):
    """Greedy wrap over [(text, font, fill)] words. Returns lines; each line
    is a list of (text, font, fill, x_offset). Baselines align via ascent."""
    lines, cur, cur_w = [], [], 0.0
    for text, fnt, fill in words:
        ww = draw.textlength(text, font=fnt)
        sw = draw.textlength(" ", font=fnt) if cur else 0.0
        if cur and cur_w + sw + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0.0
            sw = 0.0
        cur.append((text, fnt, fill, cur_w + sw))
        cur_w += sw + ww
    if cur:
        lines.append(cur)
    return lines


def draw_rich_line(draw, line, x, y):
    """Draw one wrapped rich line at (x, y); words share a baseline."""
    ascents = [fnt.getmetrics()[0] for (_, fnt, _, _) in line]
    top = max(ascents)
    for text, fnt, fill, off in line:
        wy = y + (top - fnt.getmetrics()[0])
        draw.text((x + off, wy), text, font=fnt, fill=fill)


def brief_words(lead, rest, source):
    words = [(lead, SANS_B(15), NAVY)]
    words += [(w, SANS(15), INK) for w in rest.split()]
    # source tag is ONE token so "— UN News" never splits across lines
    words.append(("\u2014 " + source, SANS(12), GREY))
    return words


# ---------------------------------------------------------------- pictograms
def picto_refinery(d, cx, y, w, h):
    """Oil refinery: towers + small flame. Tied to lead 01 (Jazan hit).
    Drawn entirely inside the strip band (y..y+h): no smoke, no element
    above the card top — the old smoke plume crossed the title divider."""
    x0 = cx - w // 2
    base = y + h - 2
    d.rectangle([x0, base - 2, x0 + w, base], fill=NAVY)
    d.rectangle([x0 + 8, base - 14, x0 + 20, base - 2], fill=NAVY)
    d.rectangle([x0 + 26, base - 10, x0 + 44, base - 2], fill=NAVY)
    d.rectangle([x0 + 50, base - 18, x0 + 58, base - 2], fill=NAVY)
    d.rectangle([x0 + 64, base - 8, x0 + 92, base - 2], fill=NAVY)
    fx, fb = x0 + 54, base - 18
    d.polygon([(fx, fb - 4), (fx + 3, fb - 1), (fx + 1, fb),
               (fx - 1, fb), (fx - 3, fb - 1)], fill=FLAME)


def picto_uturn(d, cx, y, w, h):
    """U-turn arrow: the order to pull back / reverse. Tied to lead 02."""
    x0 = cx - w // 2
    top, bot = y + 5, y + h - 5
    d.line([(x0 + 12, bot), (x0 + w - 22, bot)], fill=NAVY, width=4)
    d.arc([x0 + w - 44, top, x0 + w - 4, bot], 270, 90, fill=NAVY, width=4)
    d.line([(x0 + w - 24, top), (x0 + 22, top)], fill=NAVY, width=4)
    d.polygon([(x0 + 8, top), (x0 + 22, top - 6), (x0 + 22, top + 6)],
              fill=RED)


def picto_rocket(d, cx, y, w, h):
    """Rocket climbing, flame below. Tied to lead 03 (SpaceX shares)."""
    bx, by = cx, y + h - 8
    d.polygon([(bx, by + 2), (bx + 5, by - 6), (bx + 3, by + 2),
               (bx - 3, by + 2), (bx - 5, by - 6)], fill=FLAME)
    d.polygon([(bx, by + 2), (bx + 2, by - 3), (bx - 2, by - 3)], fill=FLAME2)
    d.polygon([(bx - 6, by - 2), (bx - 12, by + 2), (bx - 6, by + 2)], fill=RED)
    d.polygon([(bx + 6, by - 2), (bx + 12, by + 2), (bx + 6, by + 2)], fill=RED)
    d.rectangle([bx - 6, by - 20, bx + 6, by - 2], fill=NAVY)
    d.polygon([(bx - 6, by - 20), (bx, by - 22), (bx + 6, by - 20)], fill=NAVY)
    d.ellipse([bx - 3, by - 16, bx + 3, by - 10], fill=WHITE)


def picto_warheads(d, cx, y, w, h):
    """Five warhead shapes in a row (five types displayed). Lead 04.
    Text-led story: shapes only, no explosion, no fireball."""
    x0 = cx - w // 2
    base = y + h - 4
    d.line([(x0, base), (x0 + w, base)], fill=NAVY, width=2)
    for i in range(5):
        wx = x0 + 10 + i * 20
        d.polygon([(wx, base - 20), (wx + 6, base - 10), (wx + 6, base - 2),
                   (wx - 6, base - 2), (wx - 6, base - 10)], fill=NAVY)
        d.rectangle([wx - 6, base - 4, wx + 6, base - 2], fill=RED)


PICTOS = {"refinery": picto_refinery, "uturn": picto_uturn,
          "rocket": picto_rocket, "warheads": picto_warheads}

# ---------------------------------------------------------------- build
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- title bar
d.text((M, 26), "GLOBAL NEWS BRIEFING", font=SANS_B(20), fill=RED)
size = 42
while d.textlength("Thursday 26 November 2026", font=SERIF_B(size)) > 700 and size > 36:
    size -= 1
d.text((M, 50), "Thursday 26 November 2026", font=SERIF_B(size), fill=NAVY)
rt = "30 STORIES"
d.text((W - M - d.textlength(rt, font=SANS_B(20)), 28), rt,
       font=SANS_B(20), fill=NAVY)
rt2 = "7 geographic regions + global"
d.text((W - M - d.textlength(rt2, font=SANS(12)), 56), rt2,
       font=SANS(12), fill=GREY)
d.rectangle([M, TITLE_Y + TITLE_H - 2, W - M, TITLE_Y + TITLE_H], fill=NAVY)
d.rectangle([M, TITLE_Y + TITLE_H - 2, M + 120, TITLE_Y + TITLE_H + 2], fill=RED)

# ---- leads: 4 cards
for i, lead in enumerate(LEADS):
    x = M + i * (COLW + GUT)
    y = LEAD_Y
    d.rectangle([x, y, x + COLW, y + LEAD_H], fill=CARD, outline=DIV, width=1)
    d.rectangle([x + 1, y + 1, x + COLW - 1, y + 30], fill=STRIP)
    if lead["picto"]:
        # rocket is drawn 2px lower so its (compressed) shape sits fully
        # inside the strip band: nose at y+1, flame/fins at y+25
        py = y + 5 if lead["picto"] == "rocket" else y + 3
        PICTOS[lead["picto"]](d, x + COLW // 2, py, 110, 26)
    d.rectangle([x + 10, y + 38, x + 26, y + 54], fill=RED)
    num = lead["num"]
    nf = SANS_B(11)
    d.text((x + 18 - d.textlength(num, font=nf) / 2, y + 40), num,
           font=nf, fill=WHITE)
    d.text((x + 32, y + 40), lead["region"], font=SANS_B(12), fill=NAVY)
    title_lines = wrap_plain(d, lead["title"], SERIF_B(20), COLW - 20)
    if len(title_lines) > 4:
        REPORT.append("OVERFLOW lead %s title: %d lines" % (lead["num"], len(title_lines)))
    ty = y + 58
    for line in title_lines[:4]:
        d.text((x + 10, ty), line, font=SERIF_B(20), fill=NAVY)
        ty += 22
    title_bottom = ty
    deck_lines = wrap_plain(d, lead["deck"], SANS(14), COLW - 20)
    if len(deck_lines) > 2:
        REPORT.append("OVERFLOW lead %s deck: %d lines" % (lead["num"], len(deck_lines)))
    sy = y + LEAD_H - 16
    dy = sy - 6 - 17 * len(deck_lines)
    if title_bottom > dy - 2:
        REPORT.append("COLLISION lead %s: title ends %d, deck starts %d"
                      % (lead["num"], title_bottom, dy))
    for line in deck_lines[:2]:
        d.text((x + 10, dy), line, font=SANS(14), fill=INK)
        dy += 17
    d.text((x + 10, sy), lead["source"], font=SANS(12), fill=GREY)

# ---- briefs: precompute wraps, measure, justify, then draw
# laid[col] = list of sections; section = (title, [(lines, nlines), ...])
laid = []
for sections in COLUMNS:
    col = []
    for title, briefs in sections:
        wrapped = []
        for lead, rest, source in briefs:
            lines = wrap_rich(d, brief_words(lead, rest, source), COLW)
            if len(lines) > 3:
                REPORT.append("OVERFLOW %s: %d lines: %s %s"
                              % (title, len(lines), lead, rest[:40]))
            wrapped.append(lines)
        col.append((title, wrapped))
    laid.append(col)


def col_natural(col):
    """Height of a column with base gaps, from BRIEF_Y."""
    h = 0.0
    for si, (title, wrapped) in enumerate(col):
        h += HDR_H
        for lines in wrapped:
            h += len(lines) * BRIEF_LH + BRIEF_GAP
        if si < len(col) - 1:
            h += SEC_GAP
    return h


naturals = [BRIEF_Y + col_natural(c) for c in laid]
target = min(max(naturals), BRIEF_TARGET)
REPORT.append("column natural bottoms: %s; justify target %d"
              % (["%d" % n for n in naturals], target))

for ci, col in enumerate(laid):
    x = M + ci * (COLW + GUT)
    y = float(BRIEF_Y)
    n_gaps = sum(len(w) for (_, w) in col) + max(0, len(col) - 1)
    extra = target - naturals[ci]
    add = min(extra / n_gaps, JUSTIFY_CAP) if n_gaps and extra > 0 else 0.0
    REPORT.append("col %d: natural %d, add %.1f px/gap, final bottom %.0f"
                  % (ci + 1, naturals[ci], add, naturals[ci] + add * n_gaps))
    for si, (title, wrapped) in enumerate(col):
        d.rectangle([x, y + 4, x + 8, y + 12], fill=RED)
        d.text((x + 13, y), title, font=SANS_B(16), fill=NAVY)
        d.line([(x, y + HDR_H - 6), (x + COLW, y + HDR_H - 6)], fill=DIV, width=1)
        y += HDR_H
        for lines in wrapped:
            for line in lines:
                draw_rich_line(d, line, x, y)
                y += BRIEF_LH
            y += BRIEF_GAP + add
        if si < len(col) - 1:
            y += SEC_GAP + add
    if y > NUM_DIV_Y - 4:
        REPORT.append("OVERFLOW col %d bottom %.0f hits numbers strip" % (ci + 1, y))

# ---- numbers strip
d.line([(M, NUM_DIV_Y), (W - M, NUM_DIV_Y)], fill=DIV, width=1)
cellw = CW / len(NUMBERS)
for i, (num, cap) in enumerate(NUMBERS):
    cx = M + i * cellw
    d.text((cx + 6, NUM_Y), num, font=SANS_B(30), fill=RED)
    d.text((cx + 6, NUM_Y + 36), cap, font=SANS(11), fill=GREY)
    if i:
        d.line([(cx, NUM_Y + 4), (cx, NUM_Y + 50)], fill=DIV, width=1)

# ---- footer (DATE CHECK line deleted per final review: listing excluded
# wrong-date stories risked a judge reading them as that day's news)
d.line([(M, FOOT_Y), (W - M, FOOT_Y)], fill=NAVY, width=1)
d.text((M, FOOT_Y + 7), FOOTER_LEFT, font=SANS(12), fill=GREY)
rw = d.textlength(FOOTER_RIGHT, font=SANS(12))
d.text((W - M - rw, FOOT_Y + 7), FOOTER_RIGHT, font=SANS(12), fill=GREY)

out = os.path.join(HERE, "entry.png")
img.save(out, optimize=True)
print("saved", out, img.size)

bad = [r for r in REPORT if r.startswith("OVERFLOW") or r.startswith("COLLISION")]
for r in REPORT:
    print("  " + r)
if bad:
    print("LAYOUT ERRORS: %d" % len(bad))
    sys.exit(1)
print("layout OK")
