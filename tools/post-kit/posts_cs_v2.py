"""Case-study series v2 — calm editorial layout (Aman, 8 Dec 2026: "too crumpled and noisy, give it breathing room").

Rules for this layout
  • One idea per slide: a big visual OR a big number, a short headline, one or two lines of copy.
  • Wide margins (112px), lots of empty space, no chips, sparkles, bordered lists or boxes.
  • Founder notes sit quietly at the bottom: a hairline rule and one italic line.
  • Palette: maroon + gold, and white + maroon (Swarna Mitra). Swap MAROON / GOLD per client.

Run: python3 posts_cs_v2.py   → ../out/cs2-<slug>-part-1/2/3/feed_XX.jpg (+ story_01.jpg per part)
"""
import pathlib
from kit import FONTFACES, logo, render, SP
from posts import FEED, STORY, OUT

HERE = pathlib.Path(__file__).resolve().parent
MAROON, GOLD, WHITE, CREAM = "#681F28", "#E4BC70", "#FFFFFF", "#FBF6EC"
DARK = dict(g=MAROON, fg=GOLD, soft="rgba(228,188,112,.62)", rule="rgba(228,188,112,.28)", panel="#561A22")
LIGHT = dict(g=WHITE, fg=MAROON, soft="rgba(104,31,40,.62)", rule="rgba(104,31,40,.2)", panel=CREAM)
M = 112  # side margin

CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
.slide{{position:relative;width:1080px;overflow:hidden;font-family:'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
.top{{position:absolute;left:{M}px;right:{M}px;top:84px;display:flex;justify-content:space-between;align-items:center;z-index:5}}
.n{{font-size:20px;font-weight:500;letter-spacing:.16em;font-variant-numeric:tabular-nums}}
.logo{{display:inline-flex;flex-direction:column;align-items:flex-start;line-height:1}}
.lrow{{display:flex;align-items:baseline;gap:.1em}}
.lnew{{font-family:'Playfair Display';font-style:italic;font-weight:800;font-size:.875em}}
.lnarr{{font-family:'Anton';font-size:1em;letter-spacing:.01em}}
.lstudio{{font-family:'Anton';font-size:.47em;letter-spacing:.04em;margin-left:2.2em;margin-top:.08em}}
.blk{{position:absolute;left:{M}px;right:{M}px;z-index:3}}
.lab{{font-size:19px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;margin-bottom:28px}}
.h{{text-transform:uppercase;letter-spacing:-.045em;line-height:1.0}}
.h .r{{font-weight:300}} .h .b{{font-weight:800}} .h .i{{font-weight:300;font-style:italic}}
.p{{font-size:30px;line-height:1.45;font-weight:400;max-width:820px;margin-top:30px}}
.note{{position:absolute;left:{M}px;right:{M}px;bottom:92px;z-index:3}}
.note .k{{font-size:16px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;margin:22px 0 12px}}
.note .q{{font-family:'Playfair Display';font-style:italic;font-size:34px;line-height:1.3}}
.hr{{height:1px;width:100%}}
.img{{position:absolute;left:{M}px;right:{M}px;border-radius:22px;overflow:hidden;z-index:2}}
.img img{{width:100%;height:100%;object-fit:cover;display:block}}
.big{{font-weight:200;letter-spacing:-.06em;line-height:.85;font-variant-numeric:tabular-nums}}
.cap{{font-size:17px;font-weight:500;letter-spacing:.18em;text-transform:uppercase;margin-top:26px}}
"""

def src(rel): return f"file://{HERE / rel}"

def page(th, inner, n=None, total=None, h=FEED, label=None):
    right = label or (f"{n:02d} — {total:02d}" if n else "")
    top = f'<div class="top" style="{"top:260px" if h == STORY else ""}">{logo(30, "mono", th["fg"])}<span class="n">{right}</span></div>'
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTFACES}{CSS}</style></head><body>"
            f"<div class='slide' style='height:{h}px;background:{th['g']};color:{th['fg']}'>{top}{inner}</div></body></html>")

def H(lines, size):
    """lines: list of (style, text); style r=light, b=bold, i=light italic."""
    return f'<div class="h" style="font-size:{size}px">' + "".join(f'<div class="{s}">{t}</div>' for s, t in lines) + "</div>"

def note(th, text):
    return (f'<div class="note"><div class="hr" style="background:{th["rule"]}"></div>'
            f'<div class="k" style="color:{th["soft"]}">Founder note</div><div class="q">{text}</div></div>')

def image(rel, top, h, pos="center", ground=None, fit="cover", pad=0):
    bg = f"background:{ground};" if ground else ""
    st = f"object-fit:{fit};object-position:{pos};" + (f"padding:{pad}px;" if pad else "")
    return f'<div class="img" style="top:{top}px;height:{h}px;{bg}"><img src="{src(rel)}" style="{st}"></div>'

# ---------------- slide types ----------------
def cover(th, total, kicker, lines, visual, h=FEED):
    if h == STORY:
        return page(th, visual + f'<div class="blk" style="bottom:450px"><div class="lab" style="color:{th["soft"]}">{kicker}</div>{H(lines, 84)}</div>'
                    f'<div class="blk" style="bottom:340px;font-size:18px;letter-spacing:.22em;text-transform:uppercase;color:{th["soft"]}">New post — tap to see</div>',
                    h=STORY, label="NEW POST")
    return page(th, visual + f'<div class="blk" style="bottom:110px"><div class="lab" style="color:{th["soft"]}">{kicker}</div>{H(lines, 84)}'
                f'<div class="cap" style="color:{th["soft"]};margin-top:40px">Swipe →</div></div>', 1, total)

def step(th, n, total, label, lines, para, visual="", fnote=None, text_top=None):
    """Visual on top, text below it; founder note pinned to the bottom."""
    top = text_top or (800 if visual else 300)
    body = f'<div class="blk" style="top:{top}px"><div class="lab" style="color:{th["soft"]}">{label}</div>{H(lines, 72)}'
    body += f'<p class="p" style="color:{th["soft"]}">{para}</p></div>' if para else "</div>"
    return page(th, visual + body + (note(th, fnote) if fnote else ""), n, total)

def stat(th, n, total, big, label, lines, para, source, fnote=None, size=300):
    body = (f'<div class="blk" style="top:250px"><div class="lab" style="color:{th["soft"]}">{label}</div>'
            f'<div class="big" style="font-size:{size}px">{big}</div></div>'
            f'<div class="blk" style="top:{700 if fnote else 760}px">{H(lines, 64)}<p class="p" style="color:{th["soft"]}">{para}</p>'
            f'<div class="cap" style="color:{th["soft"]}">{source}</div></div>')
    return page(th, body + (note(th, fnote) if fnote else ""), n, total)

def rows(th, items):
    """Quiet two-column rows, no borders: (key, value)."""
    return "".join(f'<div style="display:flex;gap:44px;margin-top:34px;font-size:29px;line-height:1.4">'
                   f'<span style="flex:none;width:170px;font-size:17px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;padding-top:8px;color:{th["soft"]}">{k}</span>'
                   f'<span>{v}</span></div>' for k, v in items)

def cta(th, n, total, lines, kicker):
    body = (f'<div class="blk" style="top:360px"><div class="lab" style="color:{th["soft"]}">{kicker}</div>{H(lines, 96)}'
            f'<p class="p" style="color:{th["soft"]}">DM us to start, or visit</p>'
            f'<div style="font-size:30px;font-weight:600;margin-top:6px;letter-spacing:.02em">newnarrative.studio</div></div>'
            f'<div class="blk" style="bottom:110px">{logo(84, "mono", th["fg"])}</div>')
    return page(th, body, n, total)

def chart(th, n, total, label, lines, weeks, lo, hi, para, source):
    W, Hh = 1080 - 2 * M, 360; k = len(weeks); gap = 8; bw = (W - gap * (k - 1)) / k; mx = max(v for _, v in weeks)
    bars = "".join(f'<rect x="{i*(bw+gap):.1f}" y="{Hh-max(2, v/mx*Hh):.1f}" width="{bw:.1f}" height="{max(2, v/mx*Hh):.1f}" '
                   f'fill="{th["fg"] if lo <= i <= hi else th["rule"]}" rx="3"/>' for i, (_, v) in enumerate(weeks))
    ticks = "".join(f'<text x="{(i*(bw+gap)):.1f}" y="{Hh+38}" fill="{th["soft"]}" font-size="17" letter-spacing="3" font-family="Inter">{t}</text>'
                    for i, (t, _) in enumerate(weeks) if t)
    svg = f'<svg width="{W}" height="{Hh+50}" viewBox="0 0 {W} {Hh+50}" style="position:absolute;left:{M}px;top:250px">{bars}{ticks}</svg>'
    body = (svg + f'<div class="blk" style="top:760px"><div class="lab" style="color:{th["soft"]}">{label}</div>{H(lines, 64)}'
            f'<p class="p" style="color:{th["soft"]}">{para}</p><div class="cap" style="color:{th["soft"]}">{source}</div></div>')
    return page(th, body, n, total)

def splitbars(th, n, total, label, lines, data, source):
    mx = max(v for _, v in data)
    b = "".join(f'<div style="margin-top:38px"><div style="display:flex;justify-content:space-between;font-size:26px;margin-bottom:14px">'
                f'<span>{k}</span><span style="font-variant-numeric:tabular-nums">{v:,}</span></div>'
                f'<div style="height:6px;background:{th["rule"]}"><div style="height:6px;width:{v/mx*100:.1f}%;background:{th["fg"]}"></div></div></div>'
                for k, v in data)
    body = (f'<div class="blk" style="top:250px"><div class="lab" style="color:{th["soft"]}">{label}</div>{H(lines, 72)}</div>'
            f'<div class="blk" style="top:560px">{b}<div class="cap" style="color:{th["soft"]};margin-top:48px">{source}</div></div>')
    return page(th, body, n, total)

# =====================================================================
SM = "assets/swarna-mitra/"
WEEKS = [("JUN", 41), ("", 35), ("", 35), ("", 102), ("", 97), ("JUL", 44), ("", 60), ("", 36), ("", 0),
         ("AUG", 69), ("", 617), ("", 1981), ("", 50), ("", 691), ("SEP", 617), ("", 957), ("", 1798), ("", 7508),
         ("OCT", 70), ("", 742), ("", 3111), ("", 119), ("NOV", 110), ("", 114), ("", 67), ("", 109)]

def part1():
    D, L = DARK, LIGHT; t = 10; s = []
    s.append(cover(D, t, "Case study 01 · Swarna Mitra · Part 1",
                   [("i", "How we built"), ("r", "a heritage"), ("b", "jewellery store.")], image(SM + "hero.png", 190, 470, "72% 30%")))
    s.append(step(L, 2, t, "01 — The brief", [("r", "Heritage craft,"), ("b", "modern shopper.")],
                  "925 silver jewellery from Trichy and Jaipur, founded in 2023 by Gopesh Sethi and Aman Lekhi. "
                  "The ask: a store that feels heritage and shops modern.",
                  image(SM + "grid_bust.png", 190, 500, "50% 45%"), "Write your brief in one line before you hire anyone.", 730))
    s.append(stat(D, 3, t, "3", "02 — Market research", [("r", "Stores studied,"), ("b", "page by page.")],
                  "Navigation, product grids, trust signals and customisation, compared side by side in Figma.",
                  "Leading Indian D2C jewellery brands", "Borrow the patterns, not the look.", size=340))
    s.append(step(L, 4, t, "03 — User research", [("r", "She shops"), ("b", "on her phone.")],
                  "96% of visits came from mobile, so every page was designed for the phone first.",
                  image(SM + "grid_portrait.png", 190, 500, "50% 25%"), "Check your site on your phone before your laptop.", 730))
    s.append(step(D, 5, t, "04 — Product research", [("r", "Everything within"), ("b", "two taps.")],
                  "Five shelves: rings, necklaces, earrings, bracelets and pendants. Customise and Book an appointment sit in the main menu.",
                  "", "If they can’t find it in two taps, it might as well not exist.", 300))
    sw = "".join(f'<div style="flex:1;display:flex;flex-direction:column;gap:18px"><div style="height:300px;border-radius:18px;background:{c}"></div>'
                 f'<span style="font-size:17px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:{LIGHT["soft"]}">{n}</span></div>'
                 for c, n in [("#6B1D24", "Maroon"), ("#D4A25A", "Antique gold"), ("#0E4D3A", "Emerald"), ("#EFE3CC", "Ivory")])
    s.append(step(L, 6, t, "05 — Brand language", [("i", "Traditional"), ("b", "& royal.")],
                  "Playfair Display SC for headings, Montserrat for reading, Great Vibes as a script accent.",
                  f'<div class="blk" style="top:210px;display:flex;gap:20px">{sw}</div>', "Lock the look before the layout.", 640))
    s.append(step(D, 7, t, "06 — The homepage", [("r", "A story,"), ("b", "not a catalogue.")],
                  "It opens on the promise, Heritage jewellery, for today, then signature pieces, collections and trust.",
                  image(SM + "homepage_top.png", 190, 500, "50% 0%"), "Tell visitors why you exist before you show what you sell.", 730))
    s.append(step(L, 8, t, "07 — Customisation", [("r", "Made"), ("b", "to order.")],
                  "A guided journey from first idea to finished heirloom, with Book an appointment for buyers who want to see the craft first.",
                  image(SM + "grid_model_necklace.png", 190, 500, "50% 55%"), "High-value buyers want a conversation. Give them a door.", 730))
    pages = ["Home", "Shop", "Collections", "Customise", "Book an appointment", "About", "Contact", "Jewellery guide", "Customer care", "Blog", "B2B"]
    cols = "".join(f'<div style="font-size:28px;line-height:1;padding:16px 0">{p}</div>' for p in pages)
    s.append(step(D, 9, t, "08 — What we designed", [("r", "Eleven pages,"), ("b", "one job each.")],
                  "", f'<div class="blk" style="top:520px;display:grid;grid-template-columns:1fr 1fr;column-gap:40px;color:{DARK["soft"]}">{cols}</div>',
                  "If you can’t name a page’s job, cut the page.", 250))
    s.append(cta(D, 10, t, [("i", "Building"), ("b", "a store?")], "Next — Part 2, the identity"))
    st = cover(D, 0, "Case study 01 · Part 1", [("i", "How we built"), ("r", "a heritage"), ("b", "jewellery store.")],
               image(SM + "hero.png", 420, 520, "72% 30%"), STORY)
    return s, st

def logo_pair(left_rel, right_rel, top, h, ground):
    one = lambda r, lab: (f'<div style="position:relative;border-radius:22px;background:{ground}">'
                          f'<img src="{src(r)}" style="position:absolute;inset:70px 46px 46px;width:calc(100% - 92px);height:calc(100% - 116px);object-fit:contain">'
                          f'<span style="position:absolute;left:30px;top:28px;font-size:16px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:{DARK["soft"]}">{lab}</span></div>')
    return (f'<div class="blk" style="top:{top}px;height:{h}px;display:grid;grid-template-columns:1fr 1fr;gap:20px">'
            f'{one(left_rel, "Before")}{one(right_rel, "After")}</div>')

def solo(rel, top, h, ground, label, lab_col, pad=70):
    return (f'<div class="img" style="top:{top}px;height:{h}px;background:{ground}">'
            f'<img src="{src(rel)}" style="position:absolute;inset:{pad+20}px {pad}px {pad}px;width:calc(100% - {2*pad}px);height:calc(100% - {2*pad+20}px);object-fit:contain">'
            f'<span style="position:absolute;left:30px;top:28px;font-size:16px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:{lab_col}">{label}</span></div>')

def part2():
    D, L = DARK, LIGHT; t = 8; s = []
    s.append(cover(D, t, "Case study 01 · Swarna Mitra · Part 2", [("i", "Small changes,"), ("b", "big difference.")],
                   logo_pair(SM + "old_logo_t.png", SM + "new_logo.png", 190, 520, DARK["panel"])))
    s.append(step(L, 2, t, "Where we started", [("r", "An ornate"), ("b", "first logo.")],
                  "Heavy filigree, decorative swash letters, and nothing to say what the brand sells.",
                  solo(SM + "old_logo_t.png", 190, 500, MAROON, "Before", DARK["soft"], 90), "Your first logo is a starting point, not a life sentence.", 730))
    s.append(step(D, 3, t, "Where we landed", [("r", "Same soul,"), ("b", "sharper signature.")],
                  "The same maroon and gold, a lotus crest around an S, and the name in classic serif capitals.",
                  solo(SM + "new_logo.png", 190, 500, CREAM, "After", LIGHT["soft"], 80), "Keep what customers recognise. Change the rest.", 730))
    stack = (f'<div class="blk" style="top:190px;height:500px;display:grid;grid-template-rows:1fr 1fr;gap:20px">'
             + "".join(f'<div style="position:relative;border-radius:22px;background:{MAROON}">'
                       f'<img src="{src(SM + r)}" style="position:absolute;inset:80px 60px 50px;width:calc(100% - 120px);height:calc(100% - 130px);object-fit:contain">'
                       f'<span style="position:absolute;left:30px;top:28px;font-size:16px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:{DARK["soft"]}">{lab}</span></div>'
                       for r, lab in [("old_wordtext_t.png", "Before"), ("new_wordtext.png", "After")]) + "</div>")
    s.append(step(L, 4, t, "Change 01", [("r", "Letters"), ("b", "you can read.")],
                  "Swash capitals became clean serif capitals. Still heritage, now legible on a phone or a price tag.",
                  stack, "If people can’t read your name, they can’t search for it.", 730))
    s.append(step(D, 5, t, "Change 02", [("r", "A mark that"), ("b", "stands alone.")],
                  "An S monogram in a lotus crest: the profile picture, the packaging seal, the favicon.",
                  solo(SM + "new_crest.png", 190, 500, CREAM, "The crest", LIGHT["soft"], 90), "Every brand needs a small version of itself.", 730))
    s.append(step(L, 6, t, "Change 03", [("r", "Say what"), ("b", "you sell.")],
                  "A line under the name, Pure Silver Jewelry, tells a new visitor the category in one look.",
                  solo(SM + "new_descriptor.png", 190, 500, MAROON, "The descriptor", DARK["soft"], 110), "Can a stranger tell what you sell from your logo alone?", 730))
    av = lambda r, lab, sc: (f'<div style="display:flex;flex-direction:column;align-items:center;gap:26px">'
                             f'<div style="width:300px;height:300px;border-radius:50%;background:{DARK["panel"]};display:grid;place-items:center;overflow:hidden">'
                             f'<img src="{src(SM + r)}" style="width:{sc};height:{sc};object-fit:contain"></div>'
                             f'<span style="font-size:16px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:{DARK["soft"]}">{lab}</span></div>')
    s.append(step(D, 7, t, "Change 04", [("r", "The profile"), ("b", "picture test.")],
                  "Instagram shows a logo about 110 pixels wide. The old wordmark blurs; the crest stays clear.",
                  f'<div class="blk" style="top:260px;display:flex;justify-content:center;gap:90px">{av("old_logo_t.png", "Before", "86%")}{av("new_crest.png", "After", "68%")}</div>',
                  "Check your logo at the size people actually see it.", 730))
    s.append(cta(D, 8, t, [("i", "Is your logo"), ("b", "working small?")], "Next — Part 3, social + performance"))
    st = cover(D, 0, "Case study 01 · Part 2", [("i", "Small changes,"), ("b", "big difference.")],
               logo_pair(SM + "old_logo_t.png", SM + "new_logo.png", 420, 520, DARK["panel"]), STORY)
    return s, st

def part3():
    D, L = DARK, LIGHT; t = 10; s = []
    s.append(cover(D, t, "Case study 01 · Swarna Mitra · Part 3",
                   [("i", "How we took"), ("r", "store traffic"), ("b", "60× in 3 months.")], image(SM + "grid_model_necklace.png", 190, 470, "50% 30%")))
    trio = (f'<div class="blk" style="top:190px;height:500px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">'
            + "".join(f'<div style="border-radius:22px;overflow:hidden"><img src="{src(SM + r)}" style="width:100%;height:100%;object-fit:cover;object-position:{p}"></div>'
                      for r, p in [("grid_bust.png", "50% 40%"), ("grid_portrait.png", "50% 20%"), ("grid_earring.png", "50% 40%")]) + "</div>")
    s.append(step(L, 2, t, "Content", [("r", "An editorial"), ("b", "feed.")],
                  "Warm maroons, gold light and close-ups of the craft, shot through our AI-assisted product photo pipeline.", trio, None, 750))
    s.append(page(D, f'<div class="blk" style="top:250px"><div class="lab" style="color:{D["soft"]}">Campaign calendar</div>{H([("r", "Planned around"), ("b", "the season.")], 72)}'
                  + rows(D, [("Wedding", "Shaadi, Sangeet, Mehendi, Haldi"), ("Diwali", "27 Sep – 30 Nov, gifting and gatherings"),
                             ("Formats", "Stories, Reels, grid carousels, stills"), ("Offers", "Welcome 10, Wedding15, Diwali15")]) + "</div>", 3, t))
    s.append(step(L, 4, t, "Ad creative", [("r", "Made to"), ("b", "stop the scroll.")],
                  "Product-first creatives for every festival moment, in the brand’s own maroon and gold. Shown: the Rakhi edit.",
                  image(SM + "rakhi_ad.png", 190, 500, "50% 50%"), None, 750))
    s.append(stat(D, 5, t, "16,756", "Meta ads", [("r", "Visits from"), ("b", "paid social.")],
                  "Store sessions from Facebook, Instagram, Audience Network and Threads ads, Aug–Nov 2026.", "Source: Shopify analytics", size=210))
    s.append(chart(L, 6, t, "Weekly store sessions, Jun–Nov 2026", [("r", "The campaigns,"), ("b", "week by week.")], WEEKS, 10, 20,
                   "About 50 visits a week before ads. 7,508 in the week of 28 September.", "Source: Shopify analytics · dark = campaign weeks"))
    s.append(splitbars(D, 7, t, "Where the visits came from", [("r", "Facebook led,"), ("b", "Instagram followed.")],
                       [("Facebook", 11478), ("Instagram", 3683), ("Audience Network", 1397), ("Threads", 62)], "Paid sessions, Aug–Nov 2026 · Shopify analytics"))
    s.append(stat(L, 8, t, "60×", "October 2026", [("r", "More monthly"), ("b", "store traffic.")],
                  "8,388 sessions in October, against an average of 139 a month from January to July.", "Source: Shopify analytics", size=300))
    s.append(step(D, 9, t, "What we learnt", [("r", "Traffic is"), ("b", "step one.")],
                  "Ads brought the right people to the store. The next brief is turning those visits into orders: faster checkout, "
                  "more trust on product pages, and retargeting the people who looked.", "", None, 300))
    s.append(cta(D, 10, t, [("i", "Want this"), ("b", "for your brand?")], "Case study 01 · complete"))
    st = cover(D, 0, "Case study 01 · Part 3", [("i", "How we took"), ("r", "store traffic"), ("b", "60× in 3 months.")],
               image(SM + "grid_model_necklace.png", 420, 520, "50% 30%"), STORY)
    return s, st

if __name__ == "__main__":
    jobs = []
    for k, fn in [("1", part1), ("2", part2), ("3", part3)]:
        slides, story = fn()
        d = OUT / f"cs2-swarna-mitra-part-{k}"
        for i, h in enumerate(slides, 1): jobs.append((h, d / f"feed_{i:02d}.jpg", FEED))
        jobs.append((story, d / "story_01.jpg", STORY))
    (SP / "build").mkdir(exist_ok=True)
    render(jobs)
    print("rendered", len(jobs))
