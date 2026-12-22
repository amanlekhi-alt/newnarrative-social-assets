"""Week 4–5 (23 Dec 2026 – 5 Jan 2027), condensed to 5-slide carousels:
cover (with website CTA) → three content slides → CTA slide. Stories are unchanged.
Reuses the covers and CTA slides from posts_w4.py and rebuilds the middle slides as list slides.
Run: python3 posts_w4b.py [p25 …]  → renders into ../out/<folder>/
"""
import re, sys, shutil
from posts import *
from posts_w2 import text_slide, stat_slide
from kit import *
import posts_w4 as W

TOTAL = 5
LIST_CSS = """
<style>
.ls{display:flex;flex-direction:column;width:100%}
.ls .it{display:flex;gap:36px;align-items:flex-start;padding:34px 0;border-top:2px solid currentColor}
.ls .it:last-child{border-bottom:2px solid currentColor}
.ls .n{font-size:40px;font-weight:300;letter-spacing:-.03em;min-width:64px;font-variant-numeric:tabular-nums;line-height:1.15}
.ls .t{font-size:50px;font-weight:800;text-transform:uppercase;letter-spacing:-.045em;line-height:1.02}
.ls .x{font-size:31px;line-height:1.36;margin-top:12px;letter-spacing:-.01em;max-width:780px}
.ls.compact .it{padding:26px 0}.ls.compact .t{font-size:44px}.ls.compact .x{font-size:29px;margin-top:8px}
.pc{border-radius:30px;padding:34px 40px;font-size:31px;line-height:1.38;letter-spacing:-.01em}
.pc b{display:block;font-size:22px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;margin-bottom:12px}
</style>"""

def renum(html, n):
    return re.sub(r'<span class="count">\d\d / \d\d</span>', f'<span class="count">{n:02d} / {TOTAL:02d}</span>', html, count=1)

def list_slide(th, n, lines, items, shape, compact=False):
    lis = "".join(f'<div class="it"><span class="n">{num}</span><div><div class="t">{t}</div><div class="x">{x}</div></div></div>'
                  for num, t, x in items)
    inner = LIST_CSS + body(headline(lines, 104) + f'<div class="ls{" compact" if compact else ""}">{lis}</div>', bottom=100, gap=44)
    return frame(th, n, TOTAL, inner, shape)

def prompts_slide(th, n, lines, prompts, shape, para=None):
    cards = "".join(f'<div class="pc" style="background:{T["paper"]};color:{T["ink"]}"><b>Prompt {num} · {use}</b>{txt}</div>'
                    for num, use, txt in prompts)
    tail = f'<p class="para" style="font-size:34px">{para}</p>' if para else ""
    inner = LIST_CSS + body(headline(lines, 104) + cards + tail, bottom=110, gap=32)
    return frame(th, n, TOTAL, inner, shape)

def th(g, fg): return dict(g=T[g], fg=T[fg])

# post key -> (A, B, shape fn, middle-slide builder)
def mid(k, A, B, shp):
    s2 = lambda c: shp(c, 130, "right:88px;top:240px")
    if k == "p25": return [
        list_slide(B, 2, [[("i", "To think,")], [("b", "design & brand")]], [
            ("01", "Claude", "Research, first drafts, briefs and small internal tools. A person edits every word."),
            ("02", "Figma", "Wireframes, UI and brand systems. A designer makes the final call."),
            ("03", "Canva", "Client brand kits and templates, so teams post on-brand without starting from zero.")], s2(B["fg"])),
        list_slide(A, 3, [[("i", "To automate,")], [("b", "sound & run it")]], [
            ("04", "n8n", "Workflows that run on their own, like product-photo cut-outs for a jewellery brand."),
            ("05", "ElevenLabs", "Original music and voice, so we never borrow audio we don’t own."),
            ("06", "Notion", "Calendars, content pillars and reports in one shared workspace.")], s2(A["fg"])),
        text_slide(B, 4, TOTAL, [[("r", "Tools don’t")], [("b", "do the work.")]],
                   "They clear the repetitive parts, so more of our time goes into ideas and craft. A person makes every final call.", s2(B["fg"]), 140)]
    if k == "p26": return [
        list_slide(B, 2, [[("r", "The path")], [("b", "to a sale")]], [
            ("01", "Get found", "Reels, Google, ads and referrals. Where strangers first meet you."),
            ("02", "Show what you do", "What you do, who it’s for and the price range, in seconds."),
            ("03", "Build trust", "Reviews, work samples and a real face behind the brand.")], s2(B["fg"])),
        list_slide(A, 3, [[("r", "Then close")], [("b", "and repeat")]], [
            ("04", "Make it easy to buy", "One next step: a WhatsApp button, a booking link or a checkout that works on a phone."),
            ("05", "Bring them back", "Follow up, say thank you, ask for a review. Repeat customers are the easiest sales.")], s2(A["fg"])),
        text_slide(B, 4, TOTAL, [[("i", "Find")], [("b", "the leak.")]],
                   "Where do people drop off? Fix that step first. More traffic into a leaky funnel just means more leaks.", s2(B["fg"]), 150)]
    if k == "p27": return [
        list_slide(B, 2, [[("i", "Fix these")], [("b", "this week")]], [
            ("01", "Your Google profile", "New hours, new photos, current services. Often the first thing a customer sees."),
            ("02", "Every link", "Bio link, website buttons, WhatsApp link. Tap each one on your own phone."),
            ("03", "Old offers", "Take down expired sale banners and last year’s prices.")], s2(T["marigold"])),
        list_slide(A, 3, [[("i", "Then")], [("b", "tidy up")]], [
            ("04", "Your bio", "One line on what you do, who it’s for and where. Then one clear next step."),
            ("05", "Back up everything", "Website, design files, customer lists. Keep a copy somewhere you control.")], s2(T["marigold"])),
        text_slide(B, 4, TOTAL, [[("r", "One afternoon.")], [("b", "A cleaner 2027.")]],
                   "Pick a quiet day this week, open this list and tick it off. Small fixes add up.", s2(T["marigold"]), 130)]
    if k == "p28": return [
        text_slide(B, 2, TOTAL, [[("r", "What changed")], [("b", "on 2 December.")]],
                   "Instagram said realistic AI content without a label gets restricted reach and won’t be recommended to new audiences. Repeat offenders lose recommendations altogether.",
                   s2(B["fg"]), 130),
        list_slide(A, 3, [[("r", "What to")], [("b", "do now")]], [
            ("01", "Label realistic AI", "If it could pass for a real photo or video, turn on the AI label when you post."),
            ("02", "Stylised is fine", "Cartoons, illustrations, clearly digital art and minor AI edits don’t need a label.")], s2(A["fg"])),
        list_slide(B, 4, [[("r", "If you get")], [("b", "flagged")]], [
            ("03", "Heed the warning", "Instagram now warns you before posting if your file carries AI signals."),
            ("04", "Fix it", "Add the label to get back into recommendations, or ask for a review if it’s a mistake.")], s2(B["fg"]))]
    if k == "p29": return [
        text_slide(B, 2, TOTAL, [[("r", "Above the fold")], [("b", "= the first screen.")]],
                   "It’s everything a visitor sees before they scroll. On a phone that’s very little space, so every word has a job.", s2(B["fg"]), 130),
        list_slide(A, 3, [[("r", "Put these")], [("b", "on it")]], [
            ("01", "A headline that says what you do", "“Bridal wear made to measure in Jaipur” beats “Welcome to our world”."),
            ("02", "Who it’s for", "Name your customer. People stay when they recognise themselves."),
            ("03", "One proof point", "A rating, a known client or your years in business. Real ones only.")], s2(A["fg"])),
        list_slide(B, 4, [[("r", "Then make")], [("b", "them act")]], [
            ("04", "One clear button", "“Book a fitting” or “Shop the collection”. One main action, not five."),
            ("05", "A real image", "Your product, your space or your team. Not a stock photo of a handshake.")], s2(B["fg"]))]
    if k == "p30": return [
        stat_slide(B, 2, TOTAL, "91%", [[("r", "of online Indians")], [("b", "chat with businesses")]],
                   "every week, according to a 2025 Kantar study cited by Meta.", "Source: Meta newsroom, May 2026", ""),
        list_slide(A, 3, [[("r", "Set it up")], [("b", "properly")]], [
            ("01", "The business app", "Profile, catalogue, address, hours and a link to your website. Fill in every field."),
            ("02", "A one-tap chat button", "On your website, Instagram bio and Google profile."),
            ("03", "Quick replies", "Prices, delivery, timelines. Save the answers you type ten times a day.")], s2(A["fg"])),
        list_slide(B, 4, [[("r", "Then")], [("b", "scale it")]], [
            ("04", "Try Business AI", "Meta’s Business AI answers customers in Indian languages, for eligible businesses. You can take over any chat."),
            ("05", "Label every lead", "New, interested, paid, repeat. Labels show you who to follow up with today.")], s2(B["fg"]))]
    if k == "p31": return [
        stat_slide(B, 2, TOTAL, "3×", [[("r", "faster pages")], [("b", "convert more")]],
                   "Pages that load in one second convert about three times as well as pages that take five.", "Source: Portent, cited by Shopify", ""),
        stat_slide(A, 3, TOTAL, "83%", [[("r", "of landing page")], [("b", "visits are mobile")]],
                   "Yet desktop visits still convert 8% better. Close that gap by designing for the phone first.",
                   "Source: Unbounce Conversion Benchmark Report, cited by Shopify", ""),
        list_slide(B, 4, [[("r", "The usual")], [("b", "culprits")]], [
            ("01", "Too many form fields", "Ask for a name and a number. Nothing more."),
            ("02", "No single next step", "One page, one goal, one button."),
            ("03", "Slow on mobile data", "Compress images and test on your own phone."),
            ("04", "The offer is buried", "Say what they get and why now, on the first screen.")],
            pentomino(B["fg"], 44, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], "right:88px;top:240px"), compact=True)]
    if k == "p32": return [
        prompts_slide(B, 2, [[("r", "For your")], [("b", "profile & FAQs")]], [
            ("01", "Bio", "Write 5 Instagram bio options for [business] in [city]. Under 150 characters each: what we do, who it’s for and one next step."),
            ("02", "FAQ", "List the 15 questions a first-time customer asks before buying [product/service]. Group them by price, process and trust.")], s2(B["fg"])),
        prompts_slide(A, 3, [[("r", "For content")], [("b", "& reviews")]], [
            ("03", "Content", "Give me 20 post ideas for [business] that teach something useful. No sales posts. Format: hook + one-line idea."),
            ("04", "Reviews", "Here are my last 20 reviews: [paste]. What do customers praise most, and what do they complain about? Quote them.")], s2(A["fg"])),
        prompts_slide(B, 4, [[("r", "For")], [("b", "competitors")]], [
            ("05", "Competitors", "Compare these three websites: [links]. For each: what do they promise, who is it for and what’s missing?")],
            s2(B["fg"]), "AI drafts. You decide. Check every fact and number, and rewrite it in your own voice before anything goes out.")]
    if k == "p33": return [
        list_slide(B, 2, [[("i", "Decide")], [("b", "the focus")]], [
            ("01", "One goal", "A number you can count: enquiries, orders or revenue a month."),
            ("02", "One customer", "Who buys from you most, and the problem they come with."),
            ("03", "One offer to push", "The product or service you want to be known for this year.")], s2(B["fg"])),
        list_slide(A, 3, [[("i", "Then set")], [("b", "the system")]], [
            ("04", "Two or three channels", "Where your customer already is. Do them well before adding more."),
            ("05", "A monthly budget", "Time and money. Decide it now, not every week."),
            ("06", "One number to check", "Leads, sales or bookings. Look at it every Monday.")], s2(A["fg"])),
        text_slide(B, 4, TOTAL, [[("r", "One page.")], [("b", "One year.")]],
                   "If your plan doesn’t fit on one page, it won’t get done. Pin it where you’ll see it every Monday.", s2(B["fg"]), 150)]
    if k == "p34": return [
        text_slide(B, 2, TOTAL, [[("r", "People buy")], [("b", "packages.")]],
                   "“Logo design” is vague. “Brand starter kit: logo, colours, fonts and 10 templates” is easy to say yes to.", s2(T["marigold"]), 150),
        list_slide(A, 3, [[("r", "Build")], [("b", "the package")]], [
            ("01", "Name the outcome", "“A website ready to take bookings”, not “web development”."),
            ("02", "Fix the scope", "Exactly what’s included, how many revisions and the timeline."),
            ("03", "Offer three tiers", "Basic, standard, premium. Many buyers choose the middle, so build that one first.")], s2(T["marigold"])),
        list_slide(B, 4, [[("r", "Make it")], [("b", "easy to buy")]], [
            ("04", "Show the price range", "“Starts at” filters out the wrong enquiries and saves both sides time."),
            ("05", "Add a start date", "A clear start date or limited slots make it easier to decide now.")], s2(T["marigold"]))]
    if k == "p35": return [
        text_slide(B, 2, TOTAL, [[("i", "Pick a")], [("b", "template if…")]],
                   "You’re just starting, the budget is small and you need to be online this month. A good template beats no website.", s2(B["fg"]), 150),
        text_slide(A, 3, TOTAL, [[("i", "Go")], [("b", "custom if…")]],
                   "You sell online, your brand has to stand out, or you need bookings, logins or integrations a template can’t handle.", s2(A["fg"]), 150),
        list_slide(B, 4, [[("r", "Either")], [("b", "way")]], [
            ("01", "Mobile first", "Most visitors are on a phone. Check every page there."),
            ("02", "Your own domain", "yourbrand.com, not a free subdomain."),
            ("03", "Logins in your name", "Domain, hosting and site access stay with you."),
            ("04", "Room to grow", "Add pages, products or a blog later without starting over.")], s2(B["fg"]), compact=True)]
    if k == "p36":
        pent = lambda c: pentomino(c, 44, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], "right:88px;top:240px")
        return [
        text_slide(B, 2, TOTAL, [[("r", "Quiet doesn’t")], [("b", "mean no.")]],
                   "Most people who go silent just got busy. A polite, well-timed follow-up brings many of them back.", pent(B["fg"]), 140),
        list_slide(A, 3, [[("r", "The follow-up")], [("b", "plan")]], [
            ("01", "Same day: say thanks", "“Thanks for asking about [service]. Here’s the brochure. Any questions, just reply here.”"),
            ("02", "Day 2: answer the doubt", "Send one review or work sample that matches what they asked about."),
            ("03", "Day 5: make it easy", "“Would a quick 10-minute call help you decide?”")], pent(A["fg"])),
        list_slide(B, 4, [[("r", "Close")], [("b", "the loop")]], [
            ("04", "Day 10: last nudge", "“Shall I keep this open for you, or close it for now?” A clear question gets a reply."),
            ("05", "After the sale: ask for a review", "Send your Google review link on the day they’re happy, not a month later.")], pent(B["fg"]))]
    if k == "p37": return [
        list_slide(B, 2, [[("r", "Workflows")], [("b", "worth building")]], [
            ("01", "Enquiry → sheet + alert", "Website and Instagram leads land in one sheet, with an alert the moment one arrives."),
            ("02", "Photo → clean cut-out", "Backgrounds removed and colour variants made. We built this for a jewellery brand."),
            ("03", "Payment → thank-you", "A confirmation and thank-you goes out the moment someone pays.")], s2(B["fg"])),
        list_slide(A, 3, [[("r", "And two")], [("b", "more")]], [
            ("04", "Delivered → review ask", "A review link is sent a few days after the order arrives."),
            ("05", "Monday → weekly report", "Last week’s leads, sales and top posts, in your inbox before you start work.")], s2(A["fg"])),
        text_slide(B, 4, TOTAL, [[("r", "Do it every week?")], [("b", "Automate it.")]],
                   "If a task repeats every week, a workflow can probably do it. We build these with n8n for clients and our own brands.", s2(B["fg"]), 130)]
    if k == "p38": return [
        list_slide(B, 2, [[("r", "The")], [("b", "must-haves")]], [
            ("01", "Home", "What you do, who it’s for and one next step, on the first screen."),
            ("02", "Services or shop", "What’s included, who it’s for and a starting price."),
            ("03", "Contact", "Phone, WhatsApp, address, map and hours. One tap to reach you.")], s2(B["fg"])),
        list_slide(A, 3, [[("r", "The")], [("b", "trust-builders")]], [
            ("04", "About", "The people and the story. This is where trust gets built."),
            ("05", "Work or reviews", "Real projects and real customer words. Proof beats promises."),
            ("06", "FAQ", "Answers to everyday questions. It helps customers, Google and AI search.")], s2(A["fg"])),
        text_slide(B, 4, TOTAL, [[("r", "Count")], [("b", "yours.")]],
                   "How many of the six does your site have? Start with the one that’s missing.", s2(B["fg"]), 160)]

THEMES = dict(
    p25=("charcoal", "marigold", sparkle), p26=("charcoal", "sky", sparkle), p27=("linen", "ink", asterisk),
    p28=("pink", "ink", sparkle), p29=("cobalt", "white", asterisk), p30=("charcoal", "lime", asterisk),
    p31=("tangerine", "ink", None), p32=("charcoal", "sky", sparkle), p33=("charcoal", "marigold", sparkle),
    p34=("linen", "ink", asterisk), p35=("cobalt", "white", asterisk), p36=("tangerine", "ink", None),
    p37=("charcoal", "lime", asterisk), p38=("pink", "ink", sparkle))

def build(k):
    g, fg, shp = THEMES[k]
    A, B = th(g, fg), th(fg, g)
    folder, old, story = W.POSTS4[k]()
    slides = [renum(old[0], 1)] + mid(k, A, B, shp or asterisk) + [renum(old[-1], 5)]
    assert len(slides) == TOTAL
    return folder, slides, story

if __name__ == "__main__":
    # White buttons/shapes on every slide and story (w4_effects.brighten), plus an animated cover
    # feed_01.mp4 (seamless 6 s loop) that is posted as the first carousel item; feed_01.jpg stays as its fallback.
    from w4_effects import brighten, animate_cover
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    keys = args or list(THEMES)
    jobs, covers = [], []
    for k in keys:
        folder, slides, story = build(k)
        slides = [brighten(h) for h in slides]; story = brighten(story)
        if (OUT / folder).exists(): shutil.rmtree(OUT / folder)
        for i, h in enumerate(slides):
            jobs.append((h, OUT / folder / f"feed_{i+1:02d}.jpg", FEED))
        jobs.append((story, OUT / folder / "story_01.jpg", STORY))
        covers.append((slides[0], OUT / folder / "feed_01.mp4"))
    render(jobs)
    print("rendered", len(jobs))
    if "--no-video" not in sys.argv:
        for h, out in covers:
            animate_cover(h, out); print("video", out.parent.name)
