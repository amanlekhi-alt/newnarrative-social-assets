"""24 Dec 2026: Year-end audit before 2027 (website, brand, business, marketing), 8-slide carousel + story.
Offer: a free Website / Brand / Business / Marketing Audit by New Narrative (Aman, 24 Dec 2026).
Same system as posts_w4b.py: white buttons and shapes (brighten) and an animated cover feed_01.mp4.
Run: python3 posts_audit.py  → renders into ../out/<folder>/
"""
import sys, shutil
from posts import *
from posts_w2 import text_slide
from kit import *
from posts_w4 import cover_cta
from posts_w4b import LIST_CSS

TOTAL = 8
FOLDER = "2026-12-24-year-end-audit-before-2027"

def list_slide(th, n, label, lines, items, shape):
    lis = "".join(f'<div class="it"><span class="n">{num}</span><div><div class="t">{t}</div><div class="x">{x}</div></div></div>'
                  for num, t, x in items)
    inner = LIST_CSS + body(f'<span class="small">{label}</span>' + headline(lines, 104) + f'<div class="ls">{lis}</div>',
                            bottom=100, gap=40)
    return frame(th, n, TOTAL, inner, shape)

def offer_cta(th, n):
    """Closing slide: the free-audit offer, a DM button and the website."""
    lm = "colour" if th["g"] == T["charcoal"] else "mono"
    tags = "".join(f'<span class="chip">{t}</span>' for t in ["Website", "Brand", "Business", "Marketing"])
    inner = body(headline([[("r", "Book your")], [("b", "free audit.")]], 150) +
                 f'<div style="display:flex;flex-wrap:wrap;gap:14px">{tags}</div>' +
                 f'<span class="pill" style="background:{th["fg"]};color:{th["g"]}">DM us “AUDIT”'
                 f'<span class="dot" style="background:{th["g"]};color:{th["fg"]}">{ARROW}</span></span>'
                 f'<span class="url">www.newnarrative.studio</span>', top=380, gap=48)
    foot = (f'<div class="foot" style="bottom:88px;align-items:flex-end">{logo(96, lm, th["fg"])}'
            f'<span class="small" style="opacity:.8">Brand · Web · Social</span></div>')
    return frame(th, n, TOTAL, inner + foot, sparkle(th["fg"], 300, "right:-70px;top:150px"))

def build():
    A = dict(g=T["charcoal"], fg=T["marigold"]); B = dict(g=T["marigold"], fg=T["charcoal"])
    s2 = lambda c: sparkle(c, 130, "right:88px;top:240px")
    f, st = cover_cta(A, TOTAL, [[("i", "Audit your")], [("r", "business before")], [("b", "2027 begins.")]],
                      "Year-end audit", "Get a free audit",
                      sparkle(T["marigold"], 360, "right:-110px;top:140px"),
                      sparkle(T["marigold"], 440, "right:-130px;top:300px"), size=140)
    s = [f,
         text_slide(B, 2, TOTAL, [[("r", "December is")], [("b", "audit month.")]],
                    "Before the new year starts, check what’s working and what’s quietly costing you customers. Four audits, three checks each.",
                    s2(B["fg"]), 150),
         list_slide(A, 3, "Audit 01", [[("r", "Your")], [("b", "website")]], [
             ("01", "Speed on a phone", "Open it on mobile data. If it takes more than a few seconds, people leave."),
             ("02", "The first screen", "Does it say what you do, who it’s for and what to do next?"),
             ("03", "Every button and form", "Tap each one. Send yourself a test enquiry and see if it arrives.")], s2(A["fg"])),
         list_slide(B, 4, "Audit 02", [[("r", "Your")], [("b", "brand")]], [
             ("01", "One look everywhere", "Same logo, colours and fonts on your site, Instagram, WhatsApp and packaging."),
             ("02", "One voice", "Does your bio, website and caption copy sound like the same business?"),
             ("03", "Still current?", "If your visuals look like 2018, customers may think your business is stuck there too.")], s2(B["fg"])),
         list_slide(A, 5, "Audit 03", [[("r", "Your")], [("b", "business")]], [
             ("01", "Google profile & reviews", "Hours, photos and services up to date. Reply to every review."),
             ("02", "Offers and prices", "Is it clear what you sell, who it’s for and roughly what it costs?"),
             ("03", "Enquiry to sale", "How fast do you reply? Who follows up when someone goes quiet?")], s2(A["fg"])),
         list_slide(B, 6, "Audit 04", [[("r", "Your")], [("b", "marketing")]], [
             ("01", "Where customers came from", "Instagram, Google, ads or referrals. Ask, then count."),
             ("02", "What the spend returned", "Ad money and time in, enquiries and sales out, channel by channel."),
             ("03", "What to stop", "Drop the channel or post type that did nothing this year.")], s2(B["fg"])),
         text_slide(A, 7, TOTAL, [[("r", "Free audit")], [("b", "by New Narrative.")]],
                    "Website, brand, business or marketing. Pick one, send us your link and we’ll review it and tell you what to fix first, before 2027 begins.",
                    s2(A["fg"]), 130, label="Website · Brand · Business · Marketing"),
         offer_cta(A, 8)]
    assert len(s) == TOTAL
    return FOLDER, s, st

if __name__ == "__main__":
    from w4_effects import brighten, animate_cover
    folder, slides, story = build()
    slides = [brighten(h) for h in slides]; story = brighten(story)
    if (OUT / folder).exists(): shutil.rmtree(OUT / folder)
    jobs = [(h, OUT / folder / f"feed_{i+1:02d}.jpg", FEED) for i, h in enumerate(slides)]
    jobs.append((story, OUT / folder / "story_01.jpg", STORY))
    render(jobs); print("rendered", len(jobs))
    if "--no-video" not in sys.argv:
        animate_cover(slides[0], OUT / folder / "feed_01.mp4"); print("video", folder)
