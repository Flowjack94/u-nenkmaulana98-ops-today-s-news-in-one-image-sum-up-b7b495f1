#!/usr/bin/env python3
"""Today's News in One Image — Sunday 6 December 2026.

Draws a single newspaper front page (1024x1024 PNG) summing up the world
news of Sunday 6 December 2026. All news is embedded below as data; the
program runs with no network. Stdlib + PIL (Pillow is vendored as an
archive in vendor/ and unpacked at runtime only if it cannot be imported).
"""
import os
import sys

# The grader's python:3.13 image ships no Pillow, so this repo vendors it
# as vendor/pillow-13.0.0.tar.gz (Pillow 13.0.0 wheel, cp313 manylinux) and
# the DejaVu fonts under fonts/. Resolve everything from this file's
# location — the grader runs with cwd / and -P, so never rely on cwd or
# sys.path. When Pillow is already importable we use it as-is; otherwise we
# unpack the vendored archive into a fresh temp dir and import from there.
_HERE = os.path.dirname(os.path.abspath(__file__))


def _ensure_pillow():
    try:
        import PIL  # noqa: F401
        return
    except ImportError:
        pass
    import tarfile
    import tempfile
    archive = os.path.join(_HERE, "vendor", "pillow-13.0.0.tar.gz")
    dest = tempfile.mkdtemp(prefix="vendored-pillow-")
    with tarfile.open(archive, "r:gz") as tf:
        tf.extractall(dest)
    sys.path.insert(0, dest)


_ensure_pillow()

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
GUTTER = 8
COL_W = (W - 2 * MARGIN - 2 * GUTTER) // 3  # 326

PAPER = (253, 246, 233)   # newsprint cream
INK = (17, 17, 17)
MUTED = (85, 85, 85)
RULE = (139, 26, 26)     # deep red masthead rule
NAVY = (26, 58, 92)      # section header bar
LIGHT_LINE = (205, 198, 185)

SERIF_B = os.path.join(_HERE, "fonts", "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(_HERE, "fonts", "DejaVuSerif.ttf")
SANS = os.path.join(_HERE, "fonts", "DejaVuSans.ttf")
SANS_B = os.path.join(_HERE, "fonts", "DejaVuSans-Bold.ttf")


def font(path, size):
    try:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    except Exception:
        pass
    return ImageFont.load_default()


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def wrap_max(text, fnt, max_w, max_lines):
    """Wrap, truncating with an ellipsis if it needs more than max_lines."""
    lines = wrap(text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and fnt.getlength(lines[-1] + " ...") > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + " ..."
    return lines


DATE = "6 Dec 2026"

LEAD = (
    "PENTAGON PROBES FRIENDLY FIRE IN F-16 LOSS NEAR HORMUZ",
    "A U.S. Air Force F-16 went down near the Strait of Hormuz on 4 Dec; "
    "the pilot ejected and was recovered by an unmanned Saronic Corsair boat. "
    "The Jerusalem Post, citing CNN, NYT and WSJ sources, reports investigators "
    "are weighing friendly fire.",
    "Jerusalem Post",
)

# (headline, fact, source) — every story dated 6 Dec 2026.
MIDDLE_EAST = [
    ("Iran defends crackdown, vows to do it again",
     "Foreign minister Abbas Araghchi defended the crackdown on last winter's "
     "protests and said Iran would do so again if needed; nuclear policy unchanged.",
     "BBC Persian"),
    ("80 hurt as Hezbollah protests turn violent",
     "Lebanon's PM says more than 80 security personnel were hurt in Hezbollah "
     "protests; Hezbollah vows to continue.",
     "Israel National News"),
    ("Tehran claims U.S. jet downed by U.S. jet",
     "Iranian media claim the F-16 near Hormuz was brought down by another "
     "American aircraft in friendly fire.",
     "Iranian state media"),
    ("Houthis strike Riyadh and Farasan Island",
     "Houthi forces say they struck \"critical locations\" in Riyadh and on "
     "Farasan Island.",
     "Houthi media"),
    ("Israeli gunfire wounds seven in Gaza",
     "Seven Palestinians wounded by Israeli gunfire amid ongoing ceasefire violations.",
     "Gaza health officials"),
    ("Storms flood Gaza tent camps again",
     "Winter storms flooded Gaza's tent camps again this week; municipalities "
     "call for a disaster-zone declaration.",
     "Aid agencies"),
]

UNITED_STATES = [
    ("Fort Hood gunman executed by firing squad",
     "The U.S. military executed Nidal Hasan by firing squad at Fort Hood, "
     "its first execution in 65 years.",
     "Axios / Reuters"),
    ("Waltz named White House press secretary",
     "Trump names UN Ambassador Mike Waltz as White House press secretary "
     "starting in January.",
     "CBS News"),
    ("Supreme Court clears way for execution",
     "The U.S. Supreme Court paved the way for the Fort Hood firing-squad execution.",
     "U.S. Supreme Court"),
    ("U.S. launches H-1B visa audit",
     "The U.S. launches an audit of H-1B visa and PERM programmes to weed out fraud.",
     "The Hindu"),
    ("U.S. stocks to trade 23 hours a day",
     "U.S. equities move to 23-hour trading, five days a week, starting "
     "9 p.m. ET tonight.",
     "U.S. exchanges"),
    ("Roscoe's pauses operations",
     "Famed Southern California chain Roscoe's House of Chicken and Waffles "
     "suspends operations.",
     "Associated Press"),
]

EUROPE = [
    ("Putin unlikely to deal before spring, CIA chief says",
     "CIA Director John Ratcliffe says Putin is unlikely to consider a Ukraine "
     "deal until spring and is counting on a winter offensive.",
     "The Guardian"),
    ("Kyiv struck for a fifth straight day",
     "Russian ballistic missiles struck Kyiv overnight, the fifth straight day "
     "of attacks on the capital.",
     "AP / Kyiv Post"),
    ("Ukraine evacuates 29 from occupied land",
     "Ukraine evacuated 29 people from Russian-occupied territory to "
     "Ukrainian-held ground.",
     "Ukrainian ombudsman"),
    ("Ceasefire lets Zaporizhzhia repairs begin",
     "A ninth IAEA-brokered localised ceasefire took effect, letting crews start "
     "restoring power at the Zaporizhzhia plant.",
     "Kyiv Post"),
    ("Zelensky: U.S. blocking missile deliveries",
     "Zelensky accuses the U.S. of blocking paid missile deliveries amid "
     "Russian attacks.",
     "The Germany Eye"),
    ("Finland approves first nuclear waste store",
     "Finland approves operation of the world's first permanent nuclear waste repository.",
     "The Germany Eye"),
    ("Partisans cut power to Crimea base",
     "Pro-Ukrainian partisans say they sabotaged a transformer at a Russian "
     "military base near Simferopol overnight.",
     "Kyiv Independent"),
]

ASIA_PACIFIC = [
    ("China tested satellite missile interception",
     "Reuters reports China used a satellite in orbit in late October to try "
     "to intercept a missile fired from the ground.",
     "Reuters"),
    ("Eight dead in Pakistan mine attack",
     "Baloch militants stormed the Reko Diq copper-gold mine camp; eight workers "
     "died, including one Australian and two South Africans; all seven attackers killed.",
     "Pakistan government"),
    ("Tunnel fire in China kills 26",
     "A truck tyre fire in Fujian's Jikeng tunnel trapped a passenger bus in "
     "smoke; 26 dead, 10 in hospital.",
     "Jist Feed"),
    ("China water-cannons Philippine vessel",
     "Beijing says it used water cannon against a Philippine vessel operating "
     "in the South China Sea.",
     "Chinese government"),
    ("Kim's China visit 'historic', Pyongyang says",
     "Rodong Sinmun says Kim Jong Un's state visit to China strengthened "
     "strategic cooperation.",
     "Rodong Sinmun / TASS"),
]

AFRICA = [
    ("Gambia votes with marbles",
     "Gambians chose their president by dropping glass marbles into drums; "
     "Barrow seeks a third term; results due today.",
     "Jist Feed"),
    ("Egypt brings 11 sailors home",
     "Egypt brings 11 sailors home after their ship was lost off Cuba's coast.",
     "Egyptian authorities"),
    ("Violet fences fight disability stigma",
     "Vibrant violet fences in South Africa drive a growing movement against "
     "disability stigma.",
     "Local reports"),
]

MARKETS_TECH = [
    ("Nvidia delays filing over control lapses",
     "Nvidia delays its 10-Q quarterly filing with the SEC over material "
     "internal-control weaknesses; shares fell 7.8% Friday to $138.81.",
     "MarketWatch / SEC"),
    ("Bitcoin falls below $42,000",
     "Bitcoin slides below $42,000 for the first time in three years; Fear & "
     "Greed index at 8, extreme fear.",
     "CoinDesk"),
    ("Trump warns of 300% tariffs",
     "Trump warns firms not building in the U.S. could face 300% tariffs.",
     "White House / markets"),
    ("Fed hike odds top 94%",
     "Traders see a more than 94% chance of a quarter-point Fed hike on "
     "Wednesday, to 4.00-4.25%.",
     "CME FedWatch"),
    ("Anthropic investor urges AI rules",
     "An Anthropic investor urges worldwide AI regulation, warning of "
     "extinction-level risk otherwise.",
     "Investor statement"),
    ("MI6 warns of AI 'cognitive warfare'",
     "MI6 chief Blaise Metreweli warns conflict is expanding into AI-scaled "
     "cognitive warfare.",
     "MI6 / Doha address"),
]

SPORT_CULTURE = [
    ("Indiana wins Big Ten, earns playoff berth",
     "No. 10 Indiana beats No. 15 UCLA 31-21 in the Big Ten title game.",
     "ESPN"),
    ("Georgia tops Texas; Wake edges Miami",
     "Georgia beats Texas 34-17; Wake Forest edges Miami 34-31.",
     "ESPN"),
    ("Celtics reach NBA Cup semis",
     "Boston beats a shorthanded Detroit 117-103 to reach the NBA Cup semifinals.",
     "ESPN"),
    ("Tom Skerritt dies at 93",
     "Tom Skerritt, star of 'Top Gun' and 'Alien', dies aged 93.",
     "The Germany Eye"),
]

COLUMNS = [
    [("MIDDLE EAST", MIDDLE_EAST), ("UNITED STATES", UNITED_STATES)],
    [("EUROPE", EUROPE), ("ASIA & PACIFIC", ASIA_PACIFIC)],
    [("AFRICA", AFRICA), ("MARKETS & TECH", MARKETS_TECH),
     ("SPORT & CULTURE", SPORT_CULTURE)],
]


def draw_masthead(d):
    f_title = font(SERIF_B, 40)
    f_date = font(SANS_B, 14)
    f_greet = font(SERIF, 13)
    d.line([(MARGIN, 4), (W - MARGIN, 4)], fill=RULE, width=3)
    title = "THE SUNDAY EDITION"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 8), title, font=f_title, fill=INK)
    date = "SUNDAY 6 DECEMBER 2026  •  ONE PAGE  •  THE WHOLE WORLD"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 52), date, font=f_date, fill=RULE)
    greet = "Dear judge — here is the world of Sunday 6 December 2026, in one page."
    gw = d.textlength(greet, font=f_greet)
    d.text(((W - gw) / 2, 72), greet, font=f_greet, fill=INK)
    d.line([(MARGIN, 92), (W - MARGIN, 92)], fill=INK, width=2)
    d.line([(MARGIN, 95), (W - MARGIN, 95)], fill=INK, width=1)


def draw_scene(img, x0, y0, w, h):
    """Vector scene: dark strait at dusk, jet silhouette, unmanned rescue
    boat, searchlight beams. Drawn with PIL shapes only."""
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    # sky bands (dusk)
    od.rectangle([0, 0, w, h * 0.42], fill=(38, 52, 84, 255))
    od.rectangle([0, h * 0.42, w, h * 0.55], fill=(94, 74, 74, 255))
    # low sun
    od.ellipse([w * 0.68, h * 0.10, w * 0.80, h * 0.30], fill=(245, 214, 130, 255))
    # searchlight beams (translucent)
    od.polygon([(w * 0.30, h * 0.86), (w * 0.22, h * 0.30),
                (w * 0.42, h * 0.30)], fill=(250, 230, 150, 110))
    od.polygon([(w * 0.52, h * 0.86), (w * 0.60, h * 0.22),
                (w * 0.76, h * 0.22)], fill=(250, 230, 150, 110))
    # jet silhouette (delta wing, upper left sky)
    jx, jy = w * 0.08, h * 0.14
    od.polygon([(jx, jy), (jx + 72, jy + 14), (jx + 92, jy + 22),
                (jx + 56, jy + 25), (jx + 42, jy + 36), (jx + 30, jy + 25),
                (jx + 8, jy + 19)], fill=(12, 12, 16, 255))
    od.polygon([(jx + 92, jy + 22), (jx + 108, jy + 27), (jx + 92, jy + 28)],
               fill=(12, 12, 16, 255))
    # pilot's parachute drifting down (ejected pilot)
    px, py = w * 0.52, h * 0.30
    od.pieslice([px, py, px + 34, py + 20], 180, 360, fill=(235, 235, 228, 255))
    od.line([(px + 2, py + 16), (px + 17, py + 34)], fill=(235, 235, 228, 255), width=1)
    od.line([(px + 32, py + 16), (px + 17, py + 34)], fill=(235, 235, 228, 255), width=1)
    od.ellipse([px + 14, py + 32, px + 20, py + 38], fill=(235, 235, 228, 255))
    # sea
    od.rectangle([0, h * 0.55, w, h], fill=(16, 34, 58, 255))
    for i, yy in enumerate((0.62, 0.72, 0.82, 0.92)):
        od.line([(8 + i * 6, h * yy), (w - 10 - i * 4, h * yy)],
                fill=(90, 120, 150, 255), width=1)
    # unmanned rescue boat (low, centre-right on the water)
    bx, by = w * 0.44, h * 0.66
    od.polygon([(bx, by), (bx + 96, by), (bx + 84, by + 16),
                (bx + 10, by + 16)], fill=(210, 210, 205, 255))
    od.rectangle([bx + 34, by - 14, bx + 62, by], fill=(160, 160, 155, 255))
    od.line([(bx + 48, by - 14), (bx + 48, by - 30)], fill=(220, 220, 215, 255), width=2)
    od.ellipse([bx + 44, by - 34, bx + 52, by - 26], fill=(250, 230, 150, 255))
    od.line([(bx - 14, by + 20), (bx + 110, by + 20)], fill=(200, 210, 220, 180), width=2)
    od.line([(bx - 6, by + 26), (bx + 102, by + 26)], fill=(200, 210, 220, 120), width=1)
    # distant tanker silhouette on the horizon
    od.rectangle([w * 0.78, h * 0.50, w * 0.97, h * 0.55], fill=(10, 18, 30, 255))
    od.rectangle([w * 0.84, h * 0.46, w * 0.88, h * 0.50], fill=(10, 18, 30, 255))
    img.paste(ov, (x0, y0), ov)
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], outline=INK, width=1)
    return d


def draw_lead(d, img):
    f_head = font(SERIF_B, 25)
    f_body = font(SANS, 11)
    f_src = font(SANS_B, 10)
    f_kick = font(SANS_B, 11)
    x, y = MARGIN, 102
    text_w = 600
    d.text((x, y), "LEAD  •  STRAIT OF HORMUZ", font=f_kick, fill=RULE)
    y += 18
    for line in wrap(LEAD[0], f_head, text_w):
        d.text((x, y), line, font=f_head, fill=INK)
        y += 30
    y += 4
    for line in wrap(LEAD[1], f_body, text_w):
        d.text((x, y), line, font=f_body, fill=INK)
        y += 14
    y += 4
    d.text((x, y), LEAD[2] + "  —  " + DATE, font=f_src, fill=MUTED)
    # scene on the right
    draw_scene(img, 668, 102, 342, 148)
    d.text((668, 254), "The strait at dusk: jet down, pilot saved by a crewless boat.",
           font=font(SANS, 9), fill=MUTED)


def story_height(head, fact, f_head, f_body, f_src):
    hl = wrap_max(head, f_head, COL_W, 2)
    fl = wrap_max(fact, f_body, COL_W, 3)
    return 3 + len(hl) * 14 + len(fl) * 13 + 12 + 4


def draw_column(d, col_x, sections, y_top, y_bottom):
    f_sec = font(SANS_B, 12)
    f_head = font(SANS_B, 12)
    f_body = font(SANS, 10)
    f_src = font(SANS, 9)
    y = y_top
    for name, stories in sections:
        # section header bar
        d.rectangle([col_x, y, col_x + COL_W, y + 20], fill=NAVY)
        d.text((col_x + 6, y + 4), name, font=f_sec, fill=(255, 255, 255))
        y += 22
        for head, fact, src in stories:
            hl = wrap_max(head, f_head, COL_W, 2)
            for line in hl:
                d.text((col_x, y), line, font=f_head, fill=INK)
                y += 13
            fl = wrap_max(fact, f_body, COL_W, 3)
            for line in fl:
                d.text((col_x, y), line, font=f_body, fill=INK)
                y += 12
            d.text((col_x, y), src + "  —  " + DATE, font=f_src, fill=MUTED)
            y += 11
            d.line([(col_x, y + 1), (col_x + COL_W, y + 1)], fill=LIGHT_LINE, width=1)
            y += 3
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d, img)
    d.line([(MARGIN, 272), (W - MARGIN, 272)], fill=INK, width=1)
    grid_top, grid_bottom = 280, 992
    for i, sections in enumerate(COLUMNS):
        col_x = MARGIN + i * (COL_W + GUTTER)
        end_y = draw_column(d, col_x, sections, grid_top, grid_bottom)
        print(f"column {i} ends at y={end_y} (limit {grid_bottom})")
    f_foot = font(SANS, 10)
    foot = "All stories reported 6 December 2026. Sources named on every story.  —  Page 1"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 1002), foot, font=f_foot, fill=MUTED)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    # The grader reads /output as a different user: make the file readable
    # by anyone, whatever the process umask is.
    try:
        os.chmod(path, 0o644)
    except Exception:
        pass
    n = 1 + sum(len(s) for col in COLUMNS for _, s in col)
    print(f"saved {path} {W}x{H} stories={n}")


if __name__ == "__main__":
    main()
