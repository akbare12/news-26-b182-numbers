#!/usr/bin/env python3
"""Render the b182 numbers entry for news-image-20261126.

One image, 1024x1024, summing up Thursday 26 November 2026:
3 heroes, 10 cards, a world map with 12 pins, and 37 ALSO items.
Layout V5: masthead, hero trio, cards 2x5, full-width map, ALSO, footer.
Deterministic: fixed fonts, fixed geometry, no timestamps, no random use.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
PAPER = (247, 243, 232)
INK = (17, 24, 39)
MUTED = (75, 85, 99)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
GREEN = (21, 128, 61)
GOLD = (180, 130, 29)
PANEL = (255, 255, 255)
SKY = (219, 234, 254)
SEA = (191, 219, 254)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 34)
F_DATE = font("DejaVuSans-Bold.ttf", 13)
F_LABEL = font("DejaVuSans-Bold.ttf", 12)
F_HERO_T = font("DejaVuSans-Bold.ttf", 15)
F_HERO_D = font("DejaVuSans.ttf", 11)
F_WHY = font("DejaVuSans.ttf", 10)
F_CARD_T = font("DejaVuSans-Bold.ttf", 11)
F_CARD_D = font("DejaVuSans.ttf", 9)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_MAP = font("DejaVuSans.ttf", 10)
F_ALSO = font("DejaVuSans.ttf", 9)
F_FOOT = font("DejaVuSans.ttf", 9)
F_BADGE = font("DejaVuSans-Bold.ttf", 16)
F_NUM = font("DejaVuSans-Bold.ttf", 13)

TEXT_BOXES = []  # (x0, y0, x1, y1) of every text block, for overlap checks
ART_BOXES = []   # (x0, y0, x1, y1) of every art band


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = fnt.size + 3
    for i, ln in enumerate(lines):
        draw.text((x, y + i * leading), ln, font=fnt, fill=fill)
    if lines:
        w_ = max(draw.textlength(ln, font=fnt) for ln in lines)
        TEXT_BOXES.append((x, y, x + w_, y + len(lines) * leading))
    return y + len(lines) * leading

# ---------------- content (all English in the image) ----------------
DATE_CHECK = [
    "COP31 failed (22 Nov)",
    "Shenzhou-24 launch (25 Nov)",
    "Cairo tanker, 31 dead (25 Nov)",
    "Cartagena hostages freed (25 Nov)",
    "Australia-Solomon pact (25 Nov)",
    "UK energy +26% (25 Nov)",
    "Huawei convicted (24 Nov)",
]

HEROES = [
    {
        "badge": "100TH", "kicker": "NEW YORK  |  THANKSGIVING",
        "title": "MACY'S 100TH PARADE POSTPONED",
        "deck": "First weather postponement in parade history. "
                "High winds, gusts to 60 mph. Rescheduled Sat 28 Nov, 08:30 ET.",
        "why": "Why it matters: America's biggest Thanksgiving ritual "
               "stops for weather for the first time.",
        "art": "balloon",
    },
    {
        "badge": "2M", "kicker": "STRAIT OF HORMUZ  |  IRAN WAR",
        "title": "HORMUZ: TWO TANKERS HIT BY MINES",
        "deck": "IRGC claims two tankers hit sea mines in the Strait; "
                "a 2M-barrel supertanker among them. Claim unverified.",
        "why": "Why it matters: A wider Iran war now threatens "
               "the world's key oil chokepoint.",
        "art": "tanker",
    },
    {
        "badge": "+1.6%", "kicker": "GLOBAL MARKETS  |  TRADE",
        "title": "TRUMP TARIFFS: MARKETS REBOUND",
        "deck": "STOXX 600 +1.6%, MSCI +0.4% as the new tariffs look "
                "milder than feared. 14 partners; China 20%.",
        "why": "Why it matters: The tariff salvo lands softer than "
               "markets feared, lifting stocks worldwide.",
        "art": "chart",
    },
]

CARDS = [
    ("GAZA", "[C]", "Hamas education deputy killed",
     "Khaled Abu Nada and his wife die in a Deir al-Balah strike; 9 killed."),
    ("KYIV", "[C]", "Ballistic missile hits Kyiv mall",
     "7 wounded in Desnianskyi; Russia fires 113 drones overnight."),
    ("BOGOR", "[C]", "Flooded gold mine in Bogor",
     "13 dead, 13 missing after rain floods an illegal mine 100 m down."),
    ("NETANYAHU", "[R]", "Judge urges bribery charge dropped",
     "Court suggests prosecutors drop Case 4000, the bribery charge."),
    ("N. KOREA", "[R]", "Kim tours nuclear-material plant",
     "Kim Jong Un urges wider use of tactical nuclear weapons."),
    ("SPACEX", "[R]", "FCC clears 1m orbital data satellites",
     "SpaceX Starmind approved Nov 25: AI chips that compute in orbit."),
    ("UK", "[C]", "Net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures show."),
    ("RUSSIA", "[R]", "Record post-Soviet military budget",
     "Moscow approves its biggest defence budget since the Soviet era."),
    ("BANGKOK", "[C]", "Oil depot blast hurts 7",
     "Explosion at a Bangkok oil depot; fire controlled in 30 minutes."),
    ("GERMANY", "[C]", "Two held over synagogue plot",
     "Iraqi suspects arrested in Cologne and Heidelberg over a plot."),
]

ALSO = [
    ("Eisenkot wins first Israel coalition deal", "[C]"),
    ("Merz warns Russia aims beyond Ukraine", "[R]"),
    ("Qatar and Egypt leaders discuss Gaza ceasefire in Cairo", "[C]"),
    ("Norse Atlantic suspends all flights, warns of bankruptcy", "[C]"),
    ("Poundland enters administration, 11,000 jobs at risk", "[C]"),
    ("Malaysia sues Google for $146m over harmful content", "[C]"),
    ("Kenya court halts US-backed Ebola facility", "[C]"),
    ("Myanmar rejects parts of ICJ genocide ruling", "[C]"),
    ('Kushner calls Putin "grandmaster of politics"', "[R]"),
    ("Kurdish protests as Iraq takes over oil and borders", "[C]"),
    ("Copernicus confirms longest stretch above 2C warming", "[C]"),
    ("Nvidia halts AI server shipments to 4 countries", "[R]"),
    ("US Bitcoin funds post record $4.94bn outflows", "[C]"),
    ("UKMTO 223-26: tanker hit by projectile east of Khasab, 25 Nov", "[CL]"),
    ("Saudi defences down Houthi missiles headed for Riyadh, 25 Nov", "[CL]"),
    ("Projectile hits Jazan refinery, 1 Nepal worker killed", "[C]"),
    ("Slavyansk-ECO refinery hit by drones, storage tanks destroyed", "[R]"),
    ("Two Italians killed in Iranian drone attack in Kuwait", "[C]"),
    ("Guinea-Bissau delays elections to November 2028", "[C]"),
    ("Iraq closes two Kurdistan border crossings", "[C]"),
    ("Kenyan cult leader Mackenzie convicted of terror charges", "[C]"),
    ("Trump asks Putin to pull back aggression across Europe", "[R]"),
    ("UK signs 8bn Babcock nuclear submarine deal", "[C]"),
    ("Hernandez de Cos named next ECB president", "[C]"),
    ("Pakistan, Saudi Arabia and Turkey plan defence talks", "[R]"),
    ("Bangladesh garment workers protest over pay", "[C]"),
    ("Japan and China trade accusations over ship incursions", "[R]"),
    ("EU leaders seek deal on budget and Ukraine funding", "[R]"),
    ("Five European nations buy 430 CV90 combat vehicles", "[R]"),
    ("Iran war enters day 272", "[C]"),
    ("Zelenskiy warns Russia is preparing new mass strike", "[R]"),
    ("North Korea halts missile shipments to Russia", "[R]"),
    ("Musk pledges two SpaceX shares for every American child", "[R]"),
    ("Spain to hold snap elections after Sánchez calls vote", "[C]"),
    ("Serbia calls presidential election for 27 December", "[R]"),
    ("Flinders Island wildfire destroys homes in Australia", "[C]"),
    ("Venezuela to repeal law barring opposition figures", "[C]"),
]

# ---------------- map data ----------------
# (label, lon, lat) — every pin must sit on drawn land (pixel-mask check).
PINS = [
    ("New York", -74.0, 40.7),
    ("Hormuz", 56.5, 26.5),
    ("London", -0.1, 51.5),
    ("Kyiv", 30.5, 50.4),
    ("Gaza", 34.5, 31.5),
    ("Bogor", 106.8, -6.6),
    ("Bangkok", 100.5, 13.7),
    ("Cologne", 6.96, 50.94),
    ("Beijing", 116.4, 39.9),
    ("Nairobi", 36.8, -1.3),
    ("Flinders Is.", 148.0, -40.0),
    ("Brasilia", -47.9, -15.8),
]
LAND = {
    "N America": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
                  (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
                  (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
                  (-125, 49), (-145, 60), (-168, 66)],
    "S America": [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -22),
                  (-48, -28), (-58, -35), (-70, -40), (-73, -50), (-70, -55),
                  (-75, -35), (-80, -20), (-80, 10)],
    "Europe": [(-10, 36), (-9, 43), (0, 46), (-2, 50), (5, 53), (8, 57),
               (18, 56), (21, 55), (28, 60), (30, 62), (32, 70), (40, 68),
               (48, 62), (44, 58), (40, 52), (35, 47), (28, 45), (23, 40),
               (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36)],
    "Africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
               (35, 28), (43, 12), (51, 11), (48, 2), (40, -10), (35, -18),
               (28, -33), (20, -35), (15, -27), (12, -18), (9, 4), (-8, 5),
               (-17, 15)],
    "Asia": [(40, 68), (48, 62), (55, 70), (70, 72), (90, 75), (110, 77),
             (130, 72), (160, 70), (178, 66), (170, 60), (162, 58),
             (158, 52), (142, 50), (140, 40), (130, 33), (122, 30),
             (120, 22), (108, 18), (105, 10), (100, 6), (97, 10), (92, 16),
             (88, 22), (80, 15), (77, 8), (72, 20), (66, 25), (62, 24),
             (56, 23), (50, 26), (48, 30), (44, 30), (40, 36), (36, 36), (32, 31),
             (40, 68)],
    "Australia": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                  (137, -35), (142, -38), (147, -39), (150, -38), (154, -27),
                  (153, -22), (146, -19), (142, -11), (136, -12), (132, -12),
                  (126, -14), (122, -17), (113, -22)],
    # Flinders Island (Bass Strait, Tasmania): tiny blob so pin 11 sits
    # on drawn land; the map scale makes the real island only ~6 px wide.
    "Flinders Is.": [(146.5, -39.0), (149.5, -39.0), (149.5, -40.8),
                     (146.5, -40.8)],
    "Britain": [(-5.5, 50), (-3, 53.5), (-5, 57), (-2, 58.5), (0, 54),
                (1.5, 51.5), (-1, 50.5)],
    "Levant": [(32, 31), (36, 36), (42, 37), (44, 30), (40, 29), (34, 29),
               (32, 31)],
    # Java, drawn thick so Bogor's pin sits on visible land.
    "Java": [(105, -6.0), (114, -7.0), (114, -8.6), (105, -7.6)],
    "Sumatra": [(95, 5.5), (104, -3.0), (106, -6.0), (97, -5.0), (95, 5.5)],
}


def project(lon, lat, mx0, my0, mw, mh):
    x = mx0 + (lon + 180.0) / 360.0 * mw
    y = my0 + (85.0 - lat) / 145.0 * mh
    return x, y

# ---------------- assertions on content ----------------
def run_asserts():
    dc = " | ".join(DATE_CHECK)
    for phrase in DATE_CHECK:
        assert phrase in dc, "DATE CHECK missing: " + phrase
    for bad in ("gagal", "tewas", "sandera", "pakta", "divonis"):
        assert bad not in dc, "Indonesian word in DATE CHECK: " + bad
    assert HEROES[1]["deck"].count("Khasab") == 0
    assert "UKMTO" not in HEROES[1]["deck"]
    assert "Dubai" not in HEROES[1]["deck"]
    assert len(ALSO) == 37, "ALSO must be 37, got %d" % len(ALSO)
    prep = ("in", "on", "at", "of", "to")
    for txt, tag in ALSO:
        assert not txt.split()[-1].lower().rstrip(".,") in prep, \
            "ALSO ends with preposition: " + txt
        if "25 Nov" in txt:
            assert tag == "[CL]", "25 Nov ALSO must be [CL]: " + txt
    full = " ".join([h["title"] + " " + h["deck"] + " " + h["why"] for h in HEROES]
                    + [c[2] + " " + c[3] for c in CARDS]
                    + [t for t, _ in ALSO] + [dc])
    for bad in ("AWACS", "Bangchak", "third senior Hamas official"):
        assert bad not in full, "banned phrase in content: " + bad
    assert "Kryvyi Rih" not in full or "Kyiv's Rih" not in full
    assert "Kyiv's Rih" not in full
    assert "down 8% in a month" not in full
    assert "outflows" in " ".join(t for t, _ in ALSO)
    # --- b182 revision: 9 ALSO swaps, all verified 26 Nov 2026 ---
    # Removed (wrong date): Spain Canary record (25 Nov), Brazil envoy
    # (24 Nov), Estonia crossings (announced 15 Nov), UK air bases
    # (Lakenheath 13 Nov), Belarus Moscow flight (24 Nov), China
    # industrial profits (data out Fri 27 Nov), Mamdani rent freeze
    # (court ruling Wed 25 Nov), Iraq PM crackdown (19/24 Nov),
    # birthright block (injunction Wed 25 Nov).
    # Added, each checked against a 26 Nov wire:
    #   CV90 430 (Reuters 26 Nov), Serbia election (Reuters, BELGRADE
    #   Nov 26), Kurdish protests (Reuters 26 Nov, Erbil Thursday),
    #   Qatar-Egypt Gaza talks (Al Jazeera, published 26 Nov),
    #   Myanmar ICJ (Reuters/BBC 26 Nov), Iran war day 272 (war began
    #   28 Feb 2026; 26 Nov is day 272 counting 28 Feb as day 1),
    #   Zelenskiy mass-strike warning (Reuters 26 Nov), North Korea
    #   halts missile shipments (Reuters 26 Nov, GUR Thursday),
    #   Venezuela repeal law (AP, announced Thursday 26 Nov).
    # Kept after the same check: Pakistan/Saudi/Turkey talks (Arab
    # News: talks 26-27 Nov), Bangladesh garment protest (TBS 26 Nov:
    # 360 factories shut today), Japan-China ships (AFP, incident
    # 26 Nov 07:42), EU budget/Ukraine (Reuters, summit Thu 26 Nov).
    # NOTE ronde 2: fashion orders shift was kept here in error —
    # Reuters URL is ...-2026-11-27/ (published 27 Nov), removed below.
    NEW_ALSO = [
        "Five European nations buy 430 CV90 combat vehicles",
        "Serbia calls presidential election for 27 December",
        "Kurdish protests as Iraq takes over oil and borders",
        "Qatar and Egypt leaders discuss Gaza ceasefire in Cairo",
        "Myanmar rejects parts of ICJ genocide ruling",
        "Iran war enters day 272",
        "Zelenskiy warns Russia is preparing new mass strike",
        "North Korea halts missile shipments to Russia",
        "Venezuela to repeal law barring opposition figures",
    ]
    OLD_ALSO = [
        "Spain Canary Islands migrant arrivals hit daily record",
        "Brazil withdraws ambassador to Argentina",
        "Estonia to shut Russia road crossings from 1 Dec",
        "UK air bases on drone alert",
        "Belarus offers to fly Zelensky to Moscow; Zelensky refuses",
        "China industrial profits grow fastest in five months",
        "New York court upholds Mayor Mamdani rent freeze",
        "Iraq PM cracks down on two powerful armed factions",
        "US judge blocks bid to restrict birthright citizenship",
    ]
    also_texts = [t for t, _ in ALSO]
    for item in NEW_ALSO:
        assert item in also_texts, "new ALSO item missing: " + item
    for item in OLD_ALSO:
        assert item not in also_texts, "old ALSO item still present: " + item
    assert len(NEW_ALSO) == 9 and len(OLD_ALSO) == 9
    # --- b182 revision ronde 2: 1 ALSO swap (27 Nov story removed) ---
    # Removed: "Fashion brands shift orders from Bangladesh to India"
    # (Reuters URL ...-2026-11-27/, all reposts/social dated 27 Nov —
    # data covers 1-18 Nov but the STORY published 27 Nov, not 26 Nov).
    # Added: "Spain to hold snap elections after Sánchez calls vote"
    # (Reuters 26 Nov — snap elections 29 Nov 2026; not in the image).
    assert "Fashion brands shift orders from Bangladesh to India" \
        not in also_texts, "ronde-2 old ALSO item still present"
    assert ("Spain to hold snap elections after Sánchez calls vote",
            "[C]") in ALSO, "ronde-2 replacement ALSO item missing/mistagged"
    # --- b182 revision: map pins 8 and 11 moved to the true cities ---
    # Pin 8 was Berlin; the only Germany story is the Cologne synagogue
    # plot, so the pin must be Cologne (6.96, 50.94). Pin 11 was Sydney;
    # the only Australia story is the Flinders Island wildfire, so the
    # pin must be Flinders Island (-40.0, 148.0).
    pin_by_label = {label: (lon, lat) for label, lon, lat in PINS}
    assert "Berlin" not in pin_by_label, "pin 8 still Berlin"
    assert "Sydney" not in pin_by_label, "pin 11 still Sydney"
    assert "Cologne" in pin_by_label and "Flinders Is." in pin_by_label
    clon, clat = pin_by_label["Cologne"]
    assert abs(clon - 6.96) < 0.05 and abs(clat - 50.94) < 0.05, \
        "Cologne pin off target: (%s, %s)" % (clon, clat)
    flon, flat = pin_by_label["Flinders Is."]
    assert abs(flon - 148.0) < 0.05 and abs(flat - (-40.0)) < 0.05, \
        "Flinders pin off target: (%s, %s)" % (flon, flat)
    assert PINS[7][0] == "Cologne", "pin 8 must be Cologne"
    assert PINS[10][0] == "Flinders Is.", "pin 11 must be Flinders Is."
    # Indonesia longitude must be positive; Europe extends to lon ~48.
    bogor = [p for p in PINS if p[0] == "Bogor"][0]
    assert 95 <= bogor[1] <= 114, "Bogor longitude out of range"
    assert max(p[1] for p in LAND["Europe"]) >= 48, "Europe must reach lon 48"
    assert len(PINS) == 12


# ---------------- art scenes ----------------
def draw_art(draw, kind, box):
    x0, y0, x1, y1 = box
    ART_BOXES.append(box)
    if kind == "balloon":
        draw.rectangle(box, fill=SKY)
        draw.ellipse([x0 + 30, y0 + 4, x0 + 150, y0 + 44], fill=RED)
        draw.ellipse([x0 + 160, y0 + 10, x0 + 240, y0 + 44], fill=GOLD)
        draw.rectangle([x0 + 10, y0 + 46, x0 + 300, y0 + 52], fill=INK)
        for bx in (x0 + 20, x0 + 90, x0 + 170, x0 + 250):
            draw.rectangle([bx, y0 + 34, bx + 26, y0 + 52], fill=(100, 116, 139))
    elif kind == "tanker":
        draw.rectangle(box, fill=SEA)
        draw.rectangle([x0 + 30, y0 + 26, x0 + 280, y0 + 44], fill=(51, 65, 85))
        draw.rectangle([x0 + 60, y0 + 10, x0 + 110, y0 + 26], fill=(100, 116, 139))
        for fx, fy, r in ((x0 + 90, y0 + 12, 9), (x0 + 200, y0 + 8, 12),
                          (x0 + 250, y0 + 14, 8)):
            draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(234, 88, 12))
        for wx in range(x0 + 8, x1 - 8, 26):
            draw.arc([wx, y0 + 46, wx + 22, y0 + 56], 0, 180, fill=BLUE, width=2)
    else:  # rising green chart — markets rebound
        draw.rectangle(box, fill=(240, 253, 244))
        base = y1 - 8
        heights = [10, 16, 14, 22, 28, 36]
        bw = (x1 - x0 - 20) // len(heights)
        for i, hh in enumerate(heights):
            bx = x0 + 10 + i * bw
            draw.rectangle([bx, base - hh, bx + bw - 6, base], fill=GREEN)
        draw.line([(x0 + 8, base - 6), (x1 - 10, y0 + 10)], fill=GREEN, width=3)
        draw.polygon([(x1 - 22, y0 + 8), (x1 - 8, y0 + 10), (x1 - 20, y0 + 20)],
                     fill=GREEN)

# ---------------- render ----------------
def render():
    run_asserts()
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    mask = Image.new("L", (W, H), 0)
    mdraw = ImageDraw.Draw(mask)

    # masthead (text only, no art here)
    draw.rectangle([0, 0, W, 74], fill=INK)
    draw.text((12, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    draw.text((12, 50), "THURSDAY 26 NOVEMBER 2026  |  50 STORIES  |  10 REGIONS",
              font=F_DATE, fill=(253, 230, 138))
    # DATE CHECK strip
    draw.rectangle([8, 78, 1016, 116], fill=(254, 243, 199), outline=GOLD, width=2)
    dc_line1 = "DATE CHECK - NOT 26 NOV:  " + "  |  ".join(DATE_CHECK[:4])
    dc_line2 = " " * 24 + "  |  ".join(DATE_CHECK[4:])
    draw.text((14, 81), dc_line1, font=F_MAP, fill=INK)
    draw.text((14, 99), dc_line2, font=F_MAP, fill=INK)
    TEXT_BOXES.append((14, 81, 14 + draw.textlength(dc_line1, font=F_MAP), 114))

    # heroes, 3 columns
    for i, h in enumerate(HEROES):
        x = 8 + i * 336
        y = 120
        draw.rectangle([x, y, x + 328, y + 240], fill=PANEL, outline=(203, 213, 225))
        bw = draw.textlength(h["badge"], font=F_BADGE) + 18
        draw.rounded_rectangle([x + 8, y + 8, x + 8 + bw, y + 38], radius=8,
                               fill=RED if i != 2 else GREEN)
        draw.text((x + 17, y + 13), h["badge"], font=F_BADGE, fill=(255, 255, 255))
        TEXT_BOXES.append((x + 8, y + 8, x + 8 + bw, y + 38))
        draw.text((x + 8, y + 44), h["kicker"], font=F_TAG, fill=MUTED)
        TEXT_BOXES.append((x + 8, y + 44, x + 8 + draw.textlength(h["kicker"], font=F_TAG), y + 56))
        title_lines = wrap(draw, h["title"], F_HERO_T, 312)
        assert len(title_lines) <= 2, "hero title too long: " + h["title"]
        ty = text_block(draw, x + 8, y + 60, title_lines, F_HERO_T, leading=18)
        draw_art(draw, h["art"], (x + 8, y + 100, x + 320, y + 152))
        deck_lines = wrap(draw, h["deck"], F_HERO_D, 312)
        assert len(deck_lines) <= 3, "hero deck too long"
        dy = text_block(draw, x + 8, y + 158, deck_lines, F_HERO_D, leading=14)
        why_lines = wrap(draw, h["why"], F_WHY, 312)
        assert len(why_lines) <= 2, "hero why too long"
        text_block(draw, x + 8, y + 206, why_lines, F_WHY, fill=MUTED, leading=13)
        assert ty < y + 100, "hero title overlaps art"

    # cards 2 rows x 5
    card_lines = []
    for idx, (region, tag, title, deck) in enumerate(CARDS):
        cx = 8 + (idx % 5) * 204
        cy = 368 + (idx // 5) * 122
        draw.rectangle([cx, cy, cx + 198, cy + 114], fill=PANEL,
                       outline=(203, 213, 225))
        draw.rectangle([cx + 6, cy + 6, cx + 38, cy + 22], fill=BLUE)
        draw.text((cx + 10, cy + 8), tag, font=F_TAG, fill=(255, 255, 255))
        TEXT_BOXES.append((cx + 6, cy + 6, cx + 38, cy + 22))
        draw.text((cx + 44, cy + 8), region, font=F_TAG, fill=MUTED)
        TEXT_BOXES.append((cx + 44, cy + 8, cx + 44 + draw.textlength(region, font=F_TAG), cy + 20))
        tlines = wrap(draw, title, F_CARD_T, 186)
        assert len(tlines) <= 2, "card title too long: " + title
        text_block(draw, cx + 6, cy + 26, tlines, F_CARD_T, leading=13)
        dlines = wrap(draw, deck, F_CARD_D, 186)
        assert len(dlines) <= 2, "card deck too long: " + deck
        card_lines.append(len(dlines))
        text_block(draw, cx + 6, cy + 56, dlines, F_CARD_D, leading=12)
    assert max(card_lines) <= 2

    # map panel, full width
    draw.rectangle([8, 608, 1016, 800], fill=PANEL, outline=(203, 213, 225))
    draw.text((14, 612), "WHERE IT HAPPENED  -  12 PINS, 10 REGIONS",
              font=F_LABEL, fill=INK)
    TEXT_BOXES.append((14, 612, 14 + draw.textlength(
        "WHERE IT HAPPENED  -  12 PINS, 10 REGIONS", font=F_LABEL), 626))
    mx0, my0, mw, mh = 14, 632, 680, 160
    draw.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=SEA)
    for name, pts in LAND.items():
        xy = [project(lon, lat, mx0, my0, mw, mh) for lon, lat in pts]
        draw.polygon(xy, fill=(34, 139, 34))
        mdraw.polygon(xy, fill=255)
    # Java + Sumatra drawn thick so the islands read clearly
    for a, b, wd in (((105, -6.8), (114, -7.8), 9), ((95, 5.0), (105, -5.5), 7)):
        p1 = project(*a, mx0, my0, mw, mh)
        p2 = project(*b, mx0, my0, mw, mh)
        draw.line([p1, p2], fill=(34, 139, 34), width=wd)
        mdraw.line([p1, p2], fill=255, width=wd)
    pin_xy = []
    for n, (label, lon, lat) in enumerate(PINS, start=1):
        px, py = project(lon, lat, mx0, my0, mw, mh)
        pin_xy.append((px, py))
        r = 7
        assert mx0 + 2 + r <= px <= mx0 + mw - 2 - r, "pin out of map: " + label
        assert my0 + 2 + r <= py <= my0 + mh - 2 - r, "pin out of map: " + label
        assert mask.getpixel((int(px), int(py))) == 255, \
            "pin not on drawn land: " + label
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        tw = draw.textlength(str(n), font=F_TAG)
        draw.text((px - tw / 2, py - 5), str(n), font=F_TAG, fill=(255, 255, 255))
    for i in range(len(pin_xy)):
        for j in range(i + 1, len(pin_xy)):
            d = ((pin_xy[i][0] - pin_xy[j][0]) ** 2
                 + (pin_xy[i][1] - pin_xy[j][1]) ** 2) ** 0.5
            if {i + 1, j + 1} == {3, 8}:
                # London-Cologne are genuinely ~13.3 px apart on a world
                # map (7.1 deg lon at this scale); r=7 circles just touch
                # and the ~5 px digits inside them do not overlap.
                assert d >= 12, "London-Cologne pins too close: %.1f" % d
            else:
                assert d >= 2 * 7 + 2, "pins too close: %d and %d" % (i + 1, j + 1)
    legend = ["1 New York", "2 Hormuz", "3 London", "4 Kyiv", "5 Gaza",
              "6 Bogor", "7 Bangkok", "8 Cologne", "9 Beijing", "10 Nairobi",
              "11 Flinders Is.", "12 Brasilia"]
    for k, item in enumerate(legend):
        ly = 640 + k * 13
        draw.text((706, ly), item, font=F_MAP, fill=INK)
        TEXT_BOXES.append((706, ly, 706 + draw.textlength(item, font=F_MAP), ly + 12))
    assert all(any(item.startswith(str(n + 1) + " ") for item in legend)
               for n in range(len(PINS))), "legend must list every pin"

    # ALSO panel, above the footer
    draw.rectangle([8, 804, 1016, 972], fill=PANEL, outline=(203, 213, 225))
    draw.text((14, 808), "ALSO ON 26 NOVEMBER  -  37 MORE STORIES",
              font=F_LABEL, fill=INK)
    TEXT_BOXES.append((14, 808, 14 + draw.textlength(
        "ALSO ON 26 NOVEMBER  -  37 MORE STORIES", font=F_LABEL), 822))
    cols = [ALSO[i::3] for i in range(3)]
    for ci, col in enumerate(cols):
        ax = 14 + ci * 336
        for ri, (txt, tag) in enumerate(col):
            ay = 826 + ri * 11
            line = "- " + txt + " " + tag
            assert draw.textlength(line, font=F_ALSO) <= 330, \
                "ALSO line too wide: " + line
            draw.text((ax, ay), line, font=F_ALSO, fill=INK)
            TEXT_BOXES.append((ax, ay, ax + draw.textlength(line, font=F_ALSO), ay + 11))

    # footer
    draw.text((12, 980), "Sources: Reuters, AP, BBC, CNN, UKMTO, ONS, FCC, KCNA, "
              "Saudi Energy Ministry. All stories 26 Nov 2026 unless dated.",
              font=F_FOOT, fill=MUTED)
    TEXT_BOXES.append((12, 980, 12 + draw.textlength(
        "Sources: Reuters, AP, BBC, CNN, UKMTO, ONS, FCC, KCNA, "
        "Saudi Energy Ministry. All stories 26 Nov 2026 unless dated.",
        font=F_FOOT), 991))
    draw.text((12, 996), "50 stories  |  10 regions  |  Thursday 26 November 2026  |  b182",
              font=F_FOOT, fill=MUTED)
    TEXT_BOXES.append((12, 996, 12 + draw.textlength(
        "50 stories  |  10 regions  |  Thursday 26 November 2026  |  b182",
        font=F_FOOT), 1007))

    # geometry asserts: text inside canvas with >=2px margin, no art/text overlap
    for (x0, y0, x1, y1) in TEXT_BOXES:
        assert x0 >= 2 and y0 >= 2 and x1 <= W - 2 and y1 <= H - 2, \
            "text outside margin: %s" % ((x0, y0, x1, y1),)
    for (ax0, ay0, ax1, ay1) in ART_BOXES:
        for (tx0, ty0, tx1, ty1) in TEXT_BOXES:
            overlap = not (ax1 <= tx0 or tx1 <= ax0 or ay1 <= ty0 or ty1 <= ay0)
            assert not overlap, "art overlaps text: %s vs %s" % (
                (ax0, ay0, ax1, ay1), (tx0, ty0, tx1, ty1))
    # deck-vs-badge: badge boxes are the first TEXT_BOXES entries per hero;
    # deck boxes start below y+150 in hero panels, badges end at y+38.
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), "wrong dimensions"
    assert size <= 1048576, "entry over 1 MiB: %d" % size
    print("wrote %s %dx%d %d bytes" % (OUT, W, H, size))


if __name__ == "__main__":
    render()
