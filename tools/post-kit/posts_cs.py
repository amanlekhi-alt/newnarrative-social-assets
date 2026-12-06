"""Case-study series — three posts per project, rendered from the New Narrative design system.

  Part 1  carousel  Website: research (market, user, product) → IA → brand → UI → build
  Part 2  single    The client's logo, alone (the middle tile of the grid row)
  Part 3  carousel  Social + performance: content system → campaigns → growth (real figures only)

Every project is a dict in PROJECTS; add one and run:
  python3 posts_cs.py swarna-mitra      → ../out/case-study-<slug>-part-1 / -part-2 / -part-3
Figures must come from the client's own analytics (Shopify, Meta, GA…). Never invent a number.
"""
import sys, pathlib
from posts import *          # frame, body, cta_slide, chip, swipe_foot, FEED, STORY, OUT
from posts_w2 import stat_slide
from kit import *

HERE = pathlib.Path(__file__).resolve().parent
# Case-study palette (Aman, 6 Dec 2026): maroon + white only. Maroon = Swarna Mitra logo ground.
MAROON = "#681F28"
GOLD = "#E4BC70"   # gold from the new Swarna Mitra logo
A = dict(g=MAROON, fg=GOLD, acc=GOLD)               # maroon ground, gold type
B = dict(g=T["white"], fg=MAROON, acc=MAROON)       # white ground, maroon type and shapes
L = dict(g=T["white"], fg=MAROON, acc=MAROON)       # white ground for image-led slides
def rgba(hexc, a):
    h = hexc.lstrip("#"); return f"rgba({int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)},{a})"

CS_CSS = """
<style>
.card{position:absolute;left:88px;right:88px;border-radius:30px;overflow:hidden;z-index:2;background:#111}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.cap{font-size:22px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;opacity:.75}
.tags{display:flex;flex-wrap:wrap;gap:14px}
.tag{display:inline-flex;align-items:center;height:56px;padding:0 26px;border-radius:999px;border:2.5px solid currentColor;font-size:25px;font-weight:500}
.kv{display:grid;grid-template-columns:auto 1fr;column-gap:40px;row-gap:22px;font-size:34px;line-height:1.3;width:100%}
.kv b{font-weight:800;text-transform:uppercase;letter-spacing:-.02em;font-size:26px;padding-top:6px;opacity:.8}
.bars{display:flex;flex-direction:column;gap:26px;width:100%}
.bar .lab{display:flex;justify-content:space-between;font-size:30px;margin-bottom:10px}
.bar .lab b{font-weight:800;font-variant-numeric:tabular-nums}
.bar .tr{height:34px}
.bar .tr i{display:block;height:100%}
.grid2{position:absolute;left:88px;right:88px;display:grid;gap:18px;z-index:2}
.grid2 div{border-radius:30px;overflow:hidden}
.grid2 img{width:100%;height:100%;object-fit:cover;display:block}
.series{font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
</style>"""

def img(rel, pos="center"):
    return f'<img src="file://{HERE / rel}" style="object-position:{pos}">'

def card(rel, top, h, pos="center", extra=""):
    return f'<div class="card" style="top:{top}px;height:{h}px;{extra}">{img(rel, pos)}</div>'

def tags(items, filled=(), th=None):
    th = th or A
    def one(t):
        st = f' style="background:{th["fg"]};border-color:{th["fg"]};color:{th["g"]}"' if t in filled else ""
        return f'<span class="tag"{st}><span>{t}</span></span>'
    return '<div class="tags">' + "".join(one(t) for t in items) + "</div>"

def fr(th, n, total, inner, shapes=""):
    return frame(th, n, total, CS_CSS + inner, shapes)

# ---------- slide types ----------
def cover(th, total, part, lines, image, pos, series):
    inner = (card(image, 190, 470, pos) +
             body(f'<span class="series">{series}</span>' + chip(part) + headline(lines, 128), bottom=190, gap=30) +
             swipe_foot(th))
    return fr(th, 1, total, inner, sparkle(th["acc"], 180, "right:40px;top:570px;z-index:3"))

def text_img(th, n, total, label, lines, para, image, pos="center", img_h=520, size=104, shape=""):
    inner = (card(image, 190, img_h, pos) +
             body(f'<span class="small">{label}</span>' + headline(lines, size) + f'<p class="para">{para}</p>',
                  bottom=110, gap=30))
    return fr(th, n, total, inner, shape)

def text_only(th, n, total, label, lines, html, shape="", size=120):
    inner = body(f'<span class="small">{label}</span>' + headline(lines, size) + html, bottom=130, gap=44)
    return fr(th, n, total, inner, shape)

def chart_slide(th, n, total, label, lines, weeks, hi_from, hi_to, note, src):
    """weeks: list of (label, value). Bars inside [hi_from, hi_to] get the accent colour."""
    W, H = 904, 420; n_ = len(weeks); gap = 6; bw = (W - gap * (n_ - 1)) / n_; mx = max(v for _, v in weeks)
    rects = []
    for i, (lab, v) in enumerate(weeks):
        h = max(3, v / mx * (H - 40)); x = i * (bw + gap)
        col = th["acc"] if hi_from <= i <= hi_to else rgba(th["fg"], .22)
        rects.append(f'<rect x="{x:.1f}" y="{H-h:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{col}"/>')
    ticks = "".join(f'<text x="{(0 if i == 0 else i*(bw+gap)+bw/2):.1f}" y="{H+40}" fill="{th['fg']}" font-size="22" text-anchor="{'start' if i == 0 else 'middle'}" '
                    f'font-family="Inter" opacity=".7">{lab}</text>' for i, (lab, _) in enumerate(weeks) if lab)
    svg = f'<svg width="{W}" height="{H+50}" viewBox="0 0 {W} {H+50}">{"".join(rects)}{ticks}</svg>'
    inner = body(f'<span class="small">{label}</span>' + headline(lines, 100) + svg +
                 f'<p class="para" style="font-size:32px">{note}</p>'
                 f'<span class="cap">{src}</span>', bottom=100, gap=34)
    return fr(th, n, total, inner)

def bars_slide(th, n, total, label, lines, rows, para, src):
    mx = max(v for _, v in rows)
    b = "".join(f'<div class="bar"><div class="lab"><span>{k}</span><b>{v:,}</b></div>'
                f'<div class="tr" style="background:{rgba(th["fg"], .14)}"><i style="width:{v/mx*100:.1f}%;background:{th["acc"]}"></i></div></div>' for k, v in rows)
    inner = body(f'<span class="small">{label}</span>' + headline(lines, 110) + f'<div class="bars">{b}</div>' +
                 f'<p class="para" style="font-size:32px">{para}</p><span class="cap">{src}</span>', bottom=110, gap=44)
    return fr(th, n, total, inner, sparkle(th["acc"], 150, "right:88px;top:230px"))

def big_stat(th, n, total, big, lines, para, src, size=300):
    inner = (body(f'<div class="num" style="font-size:{size}px">{big}</div>', top=250, gap=0) +
             body(f'<div class="rule" style="background:{th["fg"]}"></div>' + headline(lines, 112) +
                  f'<p class="para">{para}</p><span class="cap">{src}</span>', bottom=140, gap=40))
    return fr(th, n, total, inner)

def founder_note(th, text):
    return (f'<div style="display:flex;gap:22px;align-items:flex-start;width:100%;padding:24px 28px;border-radius:20px;'
            f'background:{th["fg"]};color:{th["g"]}">'
            f'<span style="flex:none;font-size:20px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;padding-top:7px">Founder note</span>'
            f'<span style="font-size:29px;line-height:1.3;font-weight:600">{text}</span></div>')

def pointer_slide(th, n, total, label, lines, points, note, image=None, pos="center"):
    """Same structure on every step: image, label, headline, three numbered pointers, founder note."""
    pts = "".join(f'<li style="display:flex;gap:26px;padding:13px 0;border-top:2px solid {rgba(th["fg"], .25)}">'
                  f'<b style="font-weight:800;min-width:44px;font-variant-numeric:tabular-nums">{i+1:02d}</b>'
                  f'<span>{t}</span></li>' for i, t in enumerate(points))
    lst = f'<ol style="list-style:none;width:100%;font-size:28px;line-height:1.28">{pts}</ol>'
    top = card(image, 190, 330, pos) if image else ""
    inner = top + body(f'<span class="small">{label}</span>' + headline(lines, 92) + lst,
                       top=560, gap=20) + body(founder_note(th, note), bottom=80, gap=0)
    return fr(th, n, total, inner)

def story_for(th, part, lines, image, pos, series):
    """1080x1920 story announcing a case-study post; text inside the 250/340px safe zones."""
    inner = (CS_CSS + card(image, 400, 540, pos) +
             body(f'<span class="series">{series}</span>' + chip(part) + headline(lines, 128), bottom=500, gap=30) +
             swipe_foot(th, STORY, "See post"))
    return frame(th, 0, 0, inner, sparkle(th["acc"], 190, "right:40px;top:840px;z-index:3"), STORY, label="NEW POST")

def panel(rel, ground, label, pad=60, fit="contain", lab_col=None):
    lab_col = lab_col or GOLD
    pt = pad + 34   # leave a clear band at the top for the label
    return (f'<div style="position:relative;border-radius:30px;overflow:hidden;background:{ground}">'
            f'<img src="file://{HERE / rel}" style="position:absolute;left:{pad}px;right:{pad}px;top:{pt}px;bottom:{pad}px;'
            f'width:calc(100% - {2*pad}px);height:calc(100% - {pt+pad}px);object-fit:{fit}">'
            f'<span style="position:absolute;left:24px;top:22px;font-size:20px;font-weight:800;letter-spacing:.14em;'
            f'text-transform:uppercase;color:{lab_col}">{label}</span></div>')

def compare(left, right, top, h, cols="1fr 1fr"):
    return (f'<div style="position:absolute;left:88px;right:88px;top:{top}px;height:{h}px;display:grid;'
            f'grid-template-columns:{cols};gap:18px;z-index:2">{left}{right}</div>')

def rebrand_cover(th, total, part, lines, visual, series):
    inner = (visual + body(f'<span class="series">{series}</span>' + chip(part) + headline(lines, 128), bottom=190, gap=30) +
             swipe_foot(th))
    return fr(th, 1, total, inner, sparkle(th["acc"], 180, "right:40px;top:570px;z-index:3"))

def pointer_visual(th, n, total, label, lines, points, note, visual):
    """pointer_slide, but with any visual block (compare panels, circles) in the 190-520 band."""
    pts = "".join(f'<li style="display:flex;gap:26px;padding:13px 0;border-top:2px solid {rgba(th["fg"], .25)}">'
                  f'<b style="font-weight:800;min-width:44px;font-variant-numeric:tabular-nums">{i+1:02d}</b>'
                  f'<span>{t}</span></li>' for i, t in enumerate(points))
    lst = f'<ol style="list-style:none;width:100%;font-size:28px;line-height:1.28">{pts}</ol>'
    inner = visual + body(f'<span class="small">{label}</span>' + headline(lines, 92) + lst,
                          top=560, gap=20) + body(founder_note(th, note), bottom=80, gap=0)
    return fr(th, n, total, inner)

def avatar(rel, ground, label, size=250, scale="78%", lab_col=None):
    lab_col = lab_col or GOLD
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px">'
            f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{ground};display:grid;place-items:center;overflow:hidden">'
            f'<img src="file://{HERE / rel}" style="width:{scale};height:{scale};object-fit:contain"></div>'
            f'<span style="font-size:20px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:{lab_col}">{label}</span></div>')

def logo_post(p):
    """Part 2: the client's logo alone, on its own brand ground."""
    inner = (f'<div style="position:absolute;inset:0;display:grid;place-items:center">'
             f'<img src="file://{HERE / p["logo"]}" style="width:{p.get("logo_w", 860)}px;display:block"></div>')
    return page(inner, p["logo_ground"], "#fff", FEED)

def series_cta(th, n, total, lines, nxt):
    lm = "mono"
    inner = body(f'<span class="small">{nxt}</span>' + headline(lines, 140) +
                 f'<span class="pill" style="background:{th["fg"]};color:{th["g"]}">DM us to start'
                 f'<span class="dot" style="background:{th["g"]};color:{th["fg"]}">{ARROW}</span></span>'
                 f'<span class="url">www.newnarrative.studio</span>', top=360, gap=52)
    foot = (f'<div class="foot" style="bottom:88px;align-items:flex-end">{logo(96, lm, th["fg"])}'
            f'<span class="small" style="opacity:.8">Brand · Web · Social</span></div>')
    return fr(th, n, total, inner + foot, sparkle(th["acc"], 300, "right:-70px;top:150px"))

# =====================================================================
SM = "assets/swarna-mitra/"
WEEKS = [("JUN", 41), ("", 35), ("", 35), ("", 102), ("", 97), ("JUL", 44), ("", 60), ("", 36), ("", 0),
         ("AUG", 69), ("", 617), ("", 1981), ("", 50), ("", 691), ("SEP", 617), ("", 957), ("", 1798), ("", 7508),
         ("OCT", 70), ("", 742), ("", 3111), ("", 119), ("NOV", 110), ("", 114), ("", 67), ("", 109)]

def swarna_mitra():
    series = "Case study 01 · Swarna Mitra"
    # ---------------- Part 1: website (founder-focused: what we did + a founder note per step) ----------------
    t1 = 10; s1 = []
    s1.append(cover(A, t1, "Part 1 · The website",
                    [[("i", "How we built")], [("r", "a heritage")], [("b", "jewellery store.")]],
                    SM + "hero.png", "70% 30%", series))
    s1.append(pointer_slide(B, 2, t1, "01 · The brief",
        [[("r", "Heritage craft,")], [("b", "modern shopper.")]],
        ["Swarna Mitra: 925 sterling silver heritage jewellery, founded in 2023 by Gopesh Sethi and Aman Lekhi",
         "Temple jewellery from Trichy meets Polki, Kundan and Meenakari from Jaipur",
         "The ask: a Shopify store that feels like heritage and shops like a modern brand"],
        "Write your brief in one line before you hire anyone.",
        image=SM + "grid_bust.png", pos="50% 40%"))
    s1.append(pointer_slide(A, 3, t1, "02 · Market research",
        [[("r", "Study the")], [("b", "category first.")]],
        ["Captured three leading Indian D2C jewellery stores in Figma, page by page",
         "Compared navigation, product grids and collection pages",
         "Noted every trust signal and how each one handles customisation"],
        "Study the stores your customers already buy from. Borrow the patterns, not the look.",
        image=SM + "homepage_iterations.png", pos="50% 20%"))
    s1.append(pointer_slide(B, 4, t1, "03 · User research",
        [[("r", "She shops")], [("b", "on her phone.")]],
        ["96% of store visits came from mobile: 17,561 of 18,289 sessions, Aug–Oct 2026",
         "Every page designed mobile-first, with big product images",
         "One clear action per screen: shop, customise or book"],
        "Check your site on your phone before your laptop. That is where your customer is.",
        image=SM + "grid_portrait.png", pos="50% 25%"))
    s1.append(pointer_slide(A, 5, t1, "04 · Product research",
        [[("r", "Two menus,")], [("b", "one clear path.")]],
        ["Mapped the range into five shelves: rings, necklaces, earrings, bracelets, pendants",
         "Compared a flat menu with one grouped under Shop",
         "Put Customise and Book an appointment in the main menu"],
        "If a customer can’t find it in two taps, it might as well not exist.",
        image=SM + "ia.png", pos="50% 0%"))
    s1.append(pointer_slide(B, 6, t1, "05 · Brand language",
        [[("i", "Traditional")], [("b", "& royal.")]],
        ["Deep maroon and antique gold, taken from the jewellery itself",
         "Playfair Display SC for headings, Montserrat for reading, Great Vibes as a script accent",
         "A full stylescape signed off before a single page was drawn"],
        "Lock the look before the layout. It saves rounds of revisions later.",
        image=SM + "stylescape_type.png", pos="0% 50%"))
    s1.append(pointer_slide(A, 7, t1, "06 · The homepage",
        [[("r", "A story,")], [("b", "not a catalogue.")]],
        ["Opens on the promise: Heritage jewellery, for today",
         "Signature pieces, top selects and shop by collection, in that order",
         "Trust before the scroll ends: craft, 925 silver, gifting and real stores"],
        "Tell visitors why you exist before you show them what you sell.",
        image=SM + "homepage_top.png", pos="50% 0%"))
    s1.append(pointer_slide(B, 8, t1, "07 · Customisation",
        [[("r", "Made to")], [("b", "order.")]],
        ["A step-by-step journey from first idea to finished heirloom",
         "Book an appointment for buyers who want to see the craft first",
         "Common questions answered on the page, before anyone has to ask"],
        "High-value buyers want a conversation. Give them a door to knock on.",
        image=SM + "custom_top.png", pos="50% 0%"))
    s1.append(text_only(A, 9, t1, "08 · What we designed",
        [[("r", "A full store")], [("b", "on Shopify.")]],
        tags(["Home", "Shop", "Collections", "Customise", "Book an appointment", "About", "Contact",
              "Jewellery guide", "Customer care", "Blog", "B2B"], ("Customise", "Book an appointment"), A) +
        '<p class="para">Built on Shopify. Live at swarnamitra.store.</p>' +
        founder_note(A, "Every page needs one job. If you can’t name it, cut the page."),
        sparkle(GOLD, 170, "right:88px;top:220px")))
    s1.append(series_cta(A, 10, t1, [[("i", "Building")], [("b", "a store?")]], "Case study 01 · Next: the logo"))

    # ---------------- Part 2: the identity (old logo → new logo) ----------------
    MR = MAROON; CREAM = "#FBF6EC"
    t2 = 8; s2 = []
    s2.append(rebrand_cover(A, t2, "Part 2 · The identity",
        [[("i", "Small changes,")], [("b", "big difference.")]],
        compare(panel(SM + "old_logo_t.png", "#4F161E", "Before", 34),
                panel(SM + "new_logo.png", "#4F161E", "After", 50), 190, 470),
        series))
    s2.append(pointer_visual(B, 2, t2, "Where we started",
        [[("r", "An ornate")], [("b", "first logo.")]],
        ["Heavy filigree above and below the name",
         "Decorative swash letters that blur at small sizes",
         "Nothing in the logo said what the brand sells"],
        "Your first logo is a starting point, not a life sentence.",
        compare(panel(SM + "old_logo_t.png", MR, "Old identity", 36), "", 190, 330, "1fr")))
    s2.append(pointer_visual(A, 3, t2, "Where we landed",
        [[("r", "Same soul,")], [("b", "sharper signature.")]],
        ["Kept the maroon and gold customers already know",
         "Added a lotus crest around an S monogram",
         "Rebuilt the name in classic serif capitals, with a descriptor underneath"],
        "Keep what customers already recognise. Change what holds you back.",
        compare(panel(SM + "new_logo.png", CREAM, "New identity", 24, lab_col=MR), "", 190, 330, "1fr")))
    s2.append(pointer_visual(B, 4, t2, "Change 01",
        [[("r", "Letters you")], [("b", "can read.")]],
        ["Swash capitals replaced with clean, classic serif capitals",
         "Reads at a glance on a phone, a gift box or a price tag",
         "Still feels heritage through the serifs and the gold"],
        "If people can’t read your name, they can’t search for it.",
        '<div style="position:absolute;left:88px;right:88px;top:190px;height:330px;display:grid;grid-template-rows:1fr 1fr;gap:14px;z-index:2">'
        + panel(SM + "old_wordtext_t.png", MR, "Before", 18) + panel(SM + "new_wordtext.png", MR, "After", 26) + "</div>"))
    s2.append(pointer_visual(A, 5, t2, "Change 02",
        [[("r", "A mark that")], [("b", "stands alone.")]],
        ["An S monogram inside a lotus crest",
         "Works on its own as a profile picture, packaging seal or favicon",
         "The full lockup comes out only when there is room"],
        "Every brand needs a small version of itself.",
        compare(panel(SM + "new_crest.png", CREAM, "The crest", 40, lab_col=MR), "", 190, 330, "1fr")))
    s2.append(pointer_visual(B, 6, t2, "Change 03",
        [[("r", "Say what")], [("b", "you sell.")]],
        ["A descriptor line under the name: Pure Silver Jewelry",
         "New visitors know the category in one look",
         "It backs up the 925 silver promise on every touchpoint"],
        "Can a stranger tell what you sell from your logo alone? If not, add a line.",
        compare(panel(SM + "new_descriptor.png", MR, "The descriptor", 60), "", 190, 330, "1fr")))
    s2.append(pointer_visual(A, 7, t2, "Change 04",
        [[("r", "The profile")], [("b", "picture test.")]],
        ["Instagram shows your logo in a small circle, about 110 pixels wide",
         "The old wordmark shrinks into an unreadable strip",
         "The new crest stays clear at the same size"],
        "Check your logo at the size people actually see it.",
        '<div style="position:absolute;left:88px;right:88px;top:200px;height:320px;display:flex;justify-content:center;gap:110px;z-index:2">'
        + avatar(SM + "old_logo_t.png", "#4F161E", "Before", scale="86%") + avatar(SM + "new_crest.png", "#4F161E", "After", scale="70%") + "</div>"))
    s2.append(series_cta(A, 8, t2, [[("i", "Is your logo")], [("b", "working small?")]], "Case study 01 · Next: social + performance"))

    # ---------------- Part 3: social + performance ----------------
    t3 = 10; s3 = []
    s3.append(cover(A, t3, "Part 3 · Social + performance",
                    [[("i", "How we took")], [("r", "store traffic")], [("b", "60× in 3 months.")]],
                    SM + "grid_model_necklace.png", "50% 30%", series))
    s3.append(fr(L, 2, t3,
        '<div class="grid2" style="top:190px;height:500px;grid-template-columns:1fr 1fr 1fr">'
        f'<div>{img(SM+"grid_bust.png")}</div><div>{img(SM+"grid_portrait.png","50% 20%")}</div>'
        f'<div>{img(SM+"grid_earring.png")}</div></div>' +
        body('<span class="small">Content system</span>' + headline([[("r", "An editorial")], [("b", "feed.")]], 112) +
             '<p class="para">Rich maroons, warm gold light, close-ups that show the craft. Product shots come '
             'from our AI-assisted photo pipeline, so a new piece is ready to post the day it lands.</p>',
             bottom=110, gap=30)))
    s3.append(text_only(B, 3, t3, "Campaign calendar",
        [[("r", "Planned around")], [("b", "the season.")]],
        '<div class="kv">'
        '<b>Wedding</b><span>Shaadi, Sangeet, Mehendi, Haldi. Red-themed curated edits.</span>'
        '<b>Diwali</b><span>27 Sep – 30 Nov. Festive gatherings, gifting, party looks.</span>'
        '<b>Formats</b><span>Story line with link, Reels, 3-6-9 grid carousels and stills.</span>'
        '<b>Offers</b><span>Welcome 10 on first order. Wedding15 and Diwali15 above ₹30,000.</span></div>',
        asterisk(MAROON, 130, "right:88px;top:220px"), 108))
    s3.append(text_img(A, 4, t3, "Ad creative",
        [[("r", "Made to")], [("b", "stop the scroll.")]],
        "Product-first creatives for each festival moment, in the brand’s own maroon and gold. "
        "Shown: the Rakhi gifting edit.",
        SM + "rakhi_ad.png", "50% 50%", 520, 104))
    s3.append(big_stat(B, 5, t3, "16,756", [[("r", "visits from")], [("b", "Meta ads")]],
        "Paid sessions on the store from Facebook, Instagram, Audience Network and Threads ads, Aug–Nov 2026.",
        "Source: Shopify analytics, UTM-tagged paid sessions"))
    s3.append(chart_slide(A, 6, t3, "Weekly store sessions, Jun–Nov 2026",
        [[("r", "The campaigns,")], [("b", "week by week.")]],
        WEEKS, 10, 20,
        "About 50 visits a week before ads. 7,508 in the week of 28 September, as the Diwali season campaign began.",
        "Source: Shopify analytics · highlighted = Meta campaign weeks"))
    s3.append(bars_slide(A, 7, t3, "Where the visits came from",
        [[("r", "Facebook led,")], [("b", "Instagram followed.")]],
        [("Facebook", 11478), ("Instagram", 3683), ("Audience Network", 1397), ("Threads", 62)],
        "Paid sessions by Meta placement, Aug–Nov 2026.", "Source: Shopify analytics, utm_source"))
    s3.append(stat_slide(B, 8, t3, "60×", [[("r", "more monthly")], [("b", "store traffic")]],
        "8,388 sessions in October 2026, against an average of 139 a month from January to July.",
        "Source: Shopify analytics", asterisk(MAROON, 130, "right:88px;top:230px")))
    s3.append(text_only(A, 9, t3, "What we learnt",
        [[("r", "Traffic is")], [("b", "step one.")]],
        '<p class="para">Ads brought the right people to the store. The next brief is turning those visits into '
        'orders: faster checkout, more trust on product pages and retargeting the people who looked.</p>',
        sparkle(GOLD, 170, "right:88px;top:220px")))
    s3.append(series_cta(A, 10, t3, [[("i", "Want this")], [("b", "for your brand?")]], "Case study 01 · complete"))

    st1 = story_for(A, "Part 1 · The website", [[("i", "How we built")], [("r", "a heritage")], [("b", "jewellery store.")]],
                    SM + "hero.png", "72% 30%", series)
    return dict(slug="swarna-mitra", part1=s1, part2=s2, part3=s3, story1=st1,
                logo=SM + "logo_wordmark.png", logo_ground="#681F28", logo_w=900)

PROJECTS = {"swarna-mitra": swarna_mitra}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(PROJECTS)
    jobs = []
    for k in keys:
        p = PROJECTS[k]()
        base = f"case-study-{p['slug']}"
        for i, h in enumerate(p["part1"], 1): jobs.append((h, OUT / f"{base}-part-1" / f"feed_{i:02d}.jpg", FEED))
        if p.get("story1"): jobs.append((p["story1"], OUT / f"{base}-part-1" / "story_01.jpg", STORY))
        if p.get("part2"):
            for i, h in enumerate(p["part2"], 1): jobs.append((h, OUT / f"{base}-part-2" / f"feed_{i:02d}.jpg", FEED))
        else:
            jobs.append((logo_post(p), OUT / f"{base}-part-2" / "feed_01.jpg", FEED))
        for i, h in enumerate(p["part3"], 1): jobs.append((h, OUT / f"{base}-part-3" / f"feed_{i:02d}.jpg", FEED))
    (SP / "build").mkdir(exist_ok=True)
    render(jobs)
    print("rendered", len(jobs))
