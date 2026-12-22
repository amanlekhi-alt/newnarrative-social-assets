"""Week 4–5 (23 Dec 2026 – 5 Jan 2027): AI tools, websites, funnels and business building.
Every cover and story carries an action CTA to www.newnarrative.studio.
Run: python3 posts_w4.py [p25 p26 …]  → renders into ../out/<folder>/
"""
import sys
from posts import *  # frame, body, step_slide, cta_slide, chip, swipe_foot, FEED, STORY, OUT
from posts_w2 import text_slide, stat_slide
from kit import *

SITE = "newnarrative.studio"

def cta_pill(th, action, size=32):
    return (f'<span class="pill" style="background:{th["fg"]};color:{th["g"]};font-size:{size}px;height:86px">'
            f'{action}<span style="opacity:.55;font-weight:500">·</span><span style="font-weight:500">{SITE}</span>'
            f'<span class="dot" style="background:{th["g"]};color:{th["fg"]};width:62px;height:62px">{ARROW}</span></span>')

def cover_cta(th, total, lines, chip_label, action, shapes_feed, shapes_story, size=140):
    feed = frame(th, 1, total, body(chip(chip_label) + headline(lines, size) + cta_pill(th, action), bottom=200, gap=52)
                 + swipe_foot(th), shapes_feed)
    story = frame(th, 0, 0, body(chip(chip_label) + headline(lines, size + 10) + cta_pill(th, action, 32), bottom=520, gap=60) +
                  swipe_foot(th, STORY, "See post"), shapes_story, STORY, label="NEW POST")
    return feed, story

def steps_run(s, A, B, start, total, steps, first=None, shape=None):
    first = first or A
    for i, (num, tl, txt) in enumerate(steps):
        th = first if i % 2 == 0 else (B if first is A else A)
        s.append(step_slide(th, start + i, total, num, tl, txt, (shape or asterisk)(th["fg"], 130, "right:88px;top:250px")))

def prompt_slide(th, n, total, num, use, lines, prompt):
    card = (f'<div style="background:{T["paper"]};color:{T["ink"]};border-radius:30px;padding:44px 48px;'
            f'font-size:36px;line-height:1.38;letter-spacing:-.01em">{prompt}</div>')
    inner = body(f'<span class="small">Prompt {num} · {use}</span>' + headline(lines, 112) + card, bottom=150, gap=44)
    return frame(th, n, total, inner, sparkle(th["fg"], 130, "right:88px;top:250px"))

def spk(c, f=(360, "right:-110px;top:140px"), st=(440, "right:-130px;top:300px")):
    return sparkle(c, f[0], f[1]), sparkle(c, st[0], st[1])

def ast(c):
    return asterisk(c, 400, "right:-130px;top:130px"), asterisk(c, 480, "right:-150px;top:290px")

def sl(c):
    return seal(c, 440, style="right:-170px;top:120px"), seal(c, 520, style="right:-180px;top:300px")

# =====================================================================
def p25():
    """The AI tools behind our studio — Signature (charcoal + marigold)."""
    A = dict(g=T["charcoal"], fg=T["marigold"]); B = dict(g=T["marigold"], fg=T["charcoal"])
    total = 9; s = []
    f, st = cover_cta(A, total, [[("i", "The AI tools")], [("r", "behind")], [("b", "our studio.")]], "AI tools",
                      "Work smarter with us", *spk(T["marigold"]))
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "Tools don’t")], [("b", "do the work.")]],
                        "They clear the repetitive parts, so more of our time goes into ideas and craft. Here’s the stack we actually use.",
                        sparkle(T["charcoal"], 150, "right:88px;top:230px"), 140))
    steps_run(s, A, B, 3, total, [
        ("01", [[("b", "Claude")], [("r", "to think & write")]], "Research summaries, first drafts, briefs and small internal tools. A person edits every word."),
        ("02", [[("b", "Figma")], [("r", "to design")]], "Wireframes, UI and brand systems. AI helps us explore faster. A designer makes the final call."),
        ("03", [[("b", "Canva")], [("r", "for brand kits")]], "Client brand kits and templates, so teams make on-brand posts without starting from zero."),
        ("04", [[("b", "n8n")], [("r", "to automate")]], "Workflows that run on their own. One cuts out product photos and makes metal variants for a jewellery brand."),
        ("05", [[("b", "ElevenLabs")], [("r", "for original audio")]], "Original music and voice for our videos, so we never borrow audio we don’t own."),
        ("06", [[("b", "Notion")], [("r", "to run it all")]], "Content calendars, client pillars and reports in one workspace the whole team can see."),
    ], first=B)
    s.append(cta_slide(A, 9, total, [[("r", "Want AI in")], [("b", "your workflow?")]], T["marigold"], T["charcoal"],
                       sparkle(T["marigold"], 300, "right:-70px;top:150px")))
    return "2026-12-23-the-ai-tools-behind-our-studio", s, st

def p26():
    """What a sales funnel actually is — Charcoal + sky."""
    A = dict(g=T["charcoal"], fg=T["sky"]); B = dict(g=T["sky"], fg=T["charcoal"])
    total = 9; s = []
    f, st = cover_cta(A, total, [[("i", "What a sales")], [("r", "funnel")], [("b", "actually is.")]], "Funnels 101",
                      "Fix your funnel", *spk(T["sky"]))
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "A funnel is just")], [("b", "the path to a sale.")]],
                        "Someone hears of you, checks you out, trusts you, buys and comes back. Your job is to make each step easy.",
                        sparkle(T["charcoal"], 150, "right:88px;top:230px"), 130))
    steps_run(s, A, B, 3, total, [
        ("01", [[("r", "Get")], [("b", "found")]], "Reels, Google, ads and referrals. This is where strangers first meet your brand."),
        ("02", [[("r", "Show what")], [("b", "you do")]], "Your profile and website should say what you do, who it’s for and the price range, in seconds."),
        ("03", [[("r", "Build")], [("b", "trust")]], "Reviews, work samples and a real face behind the brand. People buy from people they believe."),
        ("04", [[("r", "Make it")], [("b", "easy to buy")]], "One clear next step: a WhatsApp button, a booking link or a checkout that works on a phone."),
        ("05", [[("r", "Bring them")], [("b", "back")]], "Follow up, say thank you, ask for a review. Repeat customers are the easiest sales you’ll make."),
    ])
    s.append(text_slide(A, 8, total, [[("i", "Find")], [("b", "the leak.")]],
                        "Where do people drop off? Fix that step first. More traffic into a leaky funnel just means more leaks.",
                        sparkle(T["sky"], 150, "right:88px;top:230px"), 150))
    s.append(cta_slide(B, 9, total, [[("r", "Need a funnel")], [("b", "that converts?")]], T["charcoal"], T["sky"],
                       sparkle(T["charcoal"], 300, "right:-70px;top:150px")))
    return "2026-12-24-what-a-sales-funnel-actually-is", s, st

def p27():
    """Five things to fix before 2027 — Editorial light (linen / ink, marigold seal)."""
    A = dict(g=T["linen"], fg=T["ink"]); B = dict(g=T["ink"], fg=T["linen"])
    total = 7; s = []
    f, st = cover_cta(A, total, [[("i", "Five things")], [("r", "to fix before")], [("b", "2027.")]], "Year-end reset",
                      "Plan your 2027", *sl(T["marigold"]), size=150)
    s.append(f)
    for i, (num, tl, txt) in enumerate([
        ("01", [[("r", "Update your")], [("b", "Google profile")]], "New hours, new photos, current services. It’s often the first thing a customer sees."),
        ("02", [[("r", "Check")], [("b", "every link")]], "Bio link, website buttons, WhatsApp link. Tap each one on your own phone."),
        ("03", [[("r", "Clear")], [("b", "old offers")]], "Take down expired sale banners and last year’s prices from your site and highlights."),
        ("04", [[("r", "Rewrite")], [("b", "your bio")]], "One line on what you do, who it’s for and where. Then one clear next step."),
        ("05", [[("b", "Back up"), ("r", "everything")]], "Website, design files, customer lists. Keep a copy somewhere you control."),
    ]):
        th = B if i % 2 == 0 else A
        s.append(step_slide(th, i + 2, total, num, tl, txt, asterisk(T["marigold"], 130, "right:88px;top:250px")))
    s.append(cta_slide(A, 7, total, [[("r", "Want us to")], [("b", "do the reset?")]], T["ink"], T["linen"],
                       seal(T["marigold"], 380, style="right:-110px;top:120px")))
    return "2026-12-25-five-things-to-fix-before-2027", s, st

def p28():
    """Instagram limits unlabelled AI posts — Pink + ink."""
    A = dict(g=T["pink"], fg=T["ink"]); B = dict(g=T["ink"], fg=T["pink"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "Using AI images?")], [("r", "Label them or")], [("b", "lose reach.")]], "Platform update",
                      "Create with us", *spk(T["ink"]))
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "What changed")], [("b", "on 2 December.")]],
                        "Instagram said realistic AI content without a label gets restricted reach and won’t be recommended to new audiences.",
                        sparkle(T["pink"], 150, "right:88px;top:230px"), 130))
    s.append(text_slide(A, 3, total, [[("r", "Keep doing it,")], [("b", "lose more.")]],
                        "Profiles that repeatedly post undisclosed realistic AI content lose recommendation eligibility too.",
                        sparkle(T["ink"], 150, "right:88px;top:230px"), 140))
    steps_run(s, A, B, 4, total, [
        ("01", [[("r", "Label")], [("b", "realistic AI")]], "If it could pass for a real photo or video, turn on the AI label when you post."),
        ("02", [[("r", "Stylised")], [("b", "is fine")]], "Cartoons, illustrations and clearly digital art don’t need a label. Nor do minor AI edits."),
        ("03", [[("r", "Heed")], [("b", "the warning")]], "Instagram now warns you before posting if your file carries AI signals. Don’t skip past it."),
        ("04", [[("r", "Flagged?")], [("b", "Fix it")]], "Add the label to get back into recommendations, or ask for a review if it’s a mistake."),
    ], first=B)
    s.append(cta_slide(A, 8, total, [[("r", "Use AI")], [("b", "and keep trust.")]], T["ink"], T["pink"],
                       sparkle(T["ink"], 300, "right:-70px;top:150px")))
    return "2026-12-26-label-ai-or-lose-reach", s, st

def p29():
    """Above the fold — Cobalt + white."""
    A = dict(g=T["cobalt"], fg=T["white"]); B = dict(g=T["white"], fg=T["cobalt"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "What goes")], [("r", "above the fold")], [("b", "on your homepage.")]], "Website basics",
                      "Build your website", *ast(T["white"]))
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "Above the fold")], [("b", "= the first screen.")]],
                        "It’s everything a visitor sees before they scroll. On a phone that’s very little space, so every word has a job.",
                        asterisk(T["cobalt"], 150, "right:88px;top:230px"), 130))
    steps_run(s, A, B, 3, total, [
        ("01", [[("r", "A headline that")], [("b", "says what you do")]], "“Bridal wear made to measure in Jaipur” beats “Welcome to our world”."),
        ("02", [[("r", "Who")], [("b", "it’s for")]], "Name your customer. People stay when they recognise themselves."),
        ("03", [[("r", "One")], [("b", "proof point")]], "A rating, a known client or your years in business. Real ones only."),
        ("04", [[("r", "One clear")], [("b", "button")]], "“Book a fitting” or “Shop the collection”. One main action, not five."),
        ("05", [[("r", "A real")], [("b", "image")]], "Your product, your space or your team. Not a stock photo of a handshake."),
    ])
    s.append(cta_slide(B, 8, total, [[("r", "Want a homepage")], [("b", "that works?")]], T["cobalt"], T["white"],
                       asterisk(T["cobalt"], 340, "right:-90px;top:140px")))
    return "2026-12-27-what-goes-above-the-fold", s, st

def p30():
    """WhatsApp sales funnel — Triad (charcoal / lime)."""
    A = dict(g=T["charcoal"], fg=T["lime"]); B = dict(g=T["lime"], fg=T["charcoal"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "Turn WhatsApp")], [("r", "into a")], [("b", "sales funnel.")]], "WhatsApp funnels",
                      "Set up your funnel", *spk(T["lime"]))
    s.append(f)
    s.append(stat_slide(B, 2, total, "91%", [[("r", "of online Indians")], [("b", "chat with businesses")]],
                        "every week, according to a 2025 Kantar study cited by Meta.",
                        "Source: Meta newsroom, May 2026", ""))
    steps_run(s, A, B, 3, total, [
        ("01", [[("r", "Set up the")], [("b", "business app")]], "Profile, catalogue, address, hours and a link to your website. Fill in every field."),
        ("02", [[("r", "Add a")], [("b", "chat button")]], "On your website, Instagram bio and Google profile. Every chat should start with one tap."),
        ("03", [[("r", "Save")], [("b", "quick replies")]], "Prices, delivery, timelines. Save the answers you type ten times a day."),
        ("04", [[("r", "Try")], [("b", "Business AI")]], "Meta’s Business AI answers customers in Indian languages, for eligible businesses. You can take over any chat."),
        ("05", [[("r", "Label")], [("b", "every lead")]], "New, interested, paid, repeat. Labels show you who to follow up with today."),
    ])
    s.append(cta_slide(A, 8, total, [[("r", "Set up WhatsApp")], [("b", "that sells.")]], T["lime"], T["charcoal"],
                       sparkle(T["lime"], 300, "right:-70px;top:150px")))
    return "2026-12-28-turn-whatsapp-into-a-sales-funnel", s, st

def p31():
    """Landing page not converting — Tangerine + ink."""
    A = dict(g=T["tangerine"], fg=T["ink"]); B = dict(g=T["ink"], fg=T["tangerine"])
    total = 8; s = []
    pent = [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)]
    f, st = cover_cta(A, total, [[("i", "Why your")], [("r", "landing page")], [("b", "isn’t converting.")]], "Conversion notes",
                      "Fix your page", pentomino(T["ink"], 110, pent, "right:-90px;top:140px"),
                      pentomino(T["ink"], 140, pent, "right:-120px;top:300px"))
    s.append(f)
    s.append(stat_slide(B, 2, total, "3×", [[("r", "faster pages")], [("b", "convert more")]],
                        "Pages that load in one second convert about three times as well as pages that take five.",
                        "Source: Portent, cited by Shopify", ""))
    s.append(stat_slide(A, 3, total, "83%", [[("r", "of landing page")], [("b", "visits are mobile")]],
                        "Yet desktop visits still convert 8% better. Close that gap by designing for the phone first.",
                        "Source: Unbounce Conversion Benchmark Report, cited by Shopify", ""))
    steps_run(s, A, B, 4, total, [
        ("01", [[("r", "Too many")], [("b", "form fields")]], "Ask for a name and a number. Every extra field is another reason to leave."),
        ("02", [[("r", "No single")], [("b", "next step")]], "One page, one goal, one button. Hide the menu if you can."),
        ("03", [[("r", "Slow on")], [("b", "mobile data")]], "Compress images, drop autoplay video and test on your phone, not office Wi-Fi."),
        ("04", [[("r", "The offer")], [("b", "is buried")]], "Say what they get and why now, on the first screen."),
    ], first=B, shape=lambda c, sz, stl: pentomino(c, 44, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], stl))
    s.append(cta_slide(A, 8, total, [[("r", "Want a page")], [("b", "that converts?")]], T["ink"], T["tangerine"],
                       pentomino(T["ink"], 110, pent, "right:-60px;top:140px")))
    return "2026-12-29-why-your-landing-page-isnt-converting", s, st

def p32():
    """AI prompts for business owners — Charcoal + sky."""
    A = dict(g=T["charcoal"], fg=T["sky"]); B = dict(g=T["sky"], fg=T["charcoal"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "5 AI prompts")], [("r", "every business")], [("b", "owner needs.")]], "Save these",
                      "Work smarter with us", sparkle(T["sky"], 360, "right:-110px;top:140px") +
                      seal(T["marigold"], 190, "Copy & paste", T["ink"], "left:640px;top:250px;transform:rotate(-10deg)", 28),
                      sparkle(T["sky"], 440, "right:-130px;top:300px") +
                      seal(T["marigold"], 220, "Copy & paste", T["ink"], "left:600px;top:470px;transform:rotate(-10deg)", 32))
    s.append(f)
    prompts = [
        ("01", "Bio", [[("r", "Write a")], [("b", "better bio")]], "Write 5 Instagram bio options for [business] in [city]. Under 150 characters each: what we do, who it’s for and one next step."),
        ("02", "FAQ", [[("r", "Find your")], [("b", "real FAQs")]], "List the 15 questions a first-time customer asks before buying [product/service]. Group them by price, process and trust."),
        ("03", "Content", [[("r", "Plan a month")], [("b", "of posts")]], "Give me 20 post ideas for [business] that teach something useful. No sales posts. Format: hook + one-line idea."),
        ("04", "Reviews", [[("r", "Read your")], [("b", "reviews")]], "Here are my last 20 reviews: [paste]. What do customers praise most, and what do they complain about? Quote them."),
        ("05", "Competitors", [[("r", "Size up")], [("b", "competitors")]], "Compare these three websites: [links]. For each: what do they promise, who is it for and what’s missing?"),
    ]
    for i, (num, use, tl, pr) in enumerate(prompts):
        s.append(prompt_slide(B if i % 2 == 0 else A, i + 2, total, num, use, tl, pr))
    s.append(text_slide(B, 7, total, [[("r", "AI drafts.")], [("b", "You decide.")]],
                        "Check every fact and number, and rewrite it in your own voice before anything goes out.",
                        sparkle(T["charcoal"], 150, "right:88px;top:230px"), 150))
    s.append(cta_slide(A, 8, total, [[("r", "Want AI set up")], [("b", "for your team?")]], T["sky"], T["charcoal"],
                       sparkle(T["sky"], 300, "right:-70px;top:150px")))
    return "2026-12-30-ai-prompts-for-business-owners", s, st

def p33():
    """Plan 2027 on one page — Signature (charcoal + marigold)."""
    A = dict(g=T["charcoal"], fg=T["marigold"]); B = dict(g=T["marigold"], fg=T["charcoal"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "Plan your 2027")], [("r", "marketing on")], [("b", "one page.")]], "New Year’s Eve",
                      "Plan 2027 with us", *spk(T["marigold"]))
    s.append(f)
    steps_run(s, A, B, 2, total, [
        ("01", [[("r", "One")], [("b", "goal")]], "A number you can count: enquiries a month, orders a month or revenue."),
        ("02", [[("r", "One")], [("b", "customer")]], "Who buys from you most, and what problem they come to you with."),
        ("03", [[("r", "One offer")], [("b", "to push")]], "The product or service you want to be known for this year."),
        ("04", [[("r", "Two or three")], [("b", "channels")]], "Where your customer already is. Do them well before you add more."),
        ("05", [[("r", "A monthly")], [("b", "budget")]], "Time and money. Decide it now so you don’t have to decide it every week."),
        ("06", [[("r", "One number")], [("b", "to check weekly")]], "Leads, sales or bookings. Look at it every Monday morning."),
    ], first=B)
    s.append(cta_slide(A, 8, total, [[("r", "Want help")], [("b", "with the plan?")]], T["marigold"], T["charcoal"],
                       sparkle(T["marigold"], 300, "right:-70px;top:150px")))
    return "2026-12-31-plan-your-2027-on-one-page", s, st

def p34():
    """Package your service — Editorial light (linen / ink, marigold seal)."""
    A = dict(g=T["linen"], fg=T["ink"]); B = dict(g=T["ink"], fg=T["linen"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "Package your")], [("r", "service so")], [("b", "it sells.")]], "Business building",
                      "Shape your offer", *sl(T["marigold"]), size=150)
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "People buy")], [("b", "packages.")]],
                        "“Logo design” is vague. “Brand starter kit: logo, colours, fonts and 10 templates” is easy to say yes to.",
                        asterisk(T["marigold"], 150, "right:88px;top:230px"), 150))
    for i, (num, tl, txt) in enumerate([
        ("01", [[("r", "Name")], [("b", "the outcome")]], "Lead with what they get: “a website ready to take bookings”, not “web development”."),
        ("02", [[("r", "Fix")], [("b", "the scope")]], "List exactly what’s included, how many revisions and the timeline."),
        ("03", [[("r", "Offer")], [("b", "three tiers")]], "Basic, standard, premium. Many buyers choose the middle, so build that one first."),
        ("04", [[("r", "Show the")], [("b", "price range")]], "“Starts at” filters out the wrong enquiries and saves both sides time."),
        ("05", [[("r", "Add a")], [("b", "start date")]], "A clear start date or limited slots make it easier to decide now."),
    ]):
        th = A if i % 2 == 0 else B
        s.append(step_slide(th, i + 3, total, num, tl, txt, asterisk(T["marigold"], 130, "right:88px;top:250px")))
    s.append(cta_slide(B, 8, total, [[("r", "Want help")], [("b", "shaping it?")]], T["linen"], T["ink"],
                       seal(T["marigold"], 380, style="right:-110px;top:120px")))
    return "2027-01-01-package-your-service-so-it-sells", s, st

def p35():
    """Template or custom website — Cobalt + white."""
    A = dict(g=T["cobalt"], fg=T["white"]); B = dict(g=T["white"], fg=T["cobalt"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "Template or")], [("r", "custom")], [("b", "website?")]], "Website basics",
                      "Start your website", *ast(T["white"]), size=160)
    s.append(f)
    s.append(text_slide(B, 2, total, [[("i", "Pick a")], [("b", "template if…")]],
                        "You’re just starting, the budget is small and you need to be online this month. A good template beats no website.",
                        asterisk(T["cobalt"], 150, "right:88px;top:230px"), 150))
    s.append(text_slide(A, 3, total, [[("i", "Go")], [("b", "custom if…")]],
                        "You sell online, your brand has to stand out, or you need bookings, logins or integrations a template can’t handle.",
                        asterisk(T["white"], 150, "right:88px;top:230px"), 150))
    steps_run(s, A, B, 4, total, [
        ("01", [[("r", "Either way:")], [("b", "mobile first")]], "Most visitors are on a phone. Check every page there first."),
        ("02", [[("r", "Your own")], [("b", "domain")]], "yourbrand.com, not a free subdomain. It’s the address you’ll print everywhere."),
        ("03", [[("r", "Logins")], [("b", "in your name")]], "Keep the access to your domain, hosting and site with you, not just your developer."),
        ("04", [[("r", "Room")], [("b", "to grow")]], "Can you add pages, products or a blog later without starting over?"),
    ], first=B)
    s.append(cta_slide(A, 8, total, [[("r", "Not sure")], [("b", "which one?")]], T["white"], T["cobalt"],
                       asterisk(T["white"], 340, "right:-90px;top:140px")))
    return "2027-01-02-template-or-custom-website", s, st

def p36():
    """The sale is in the follow-up — Tangerine + ink."""
    A = dict(g=T["tangerine"], fg=T["ink"]); B = dict(g=T["ink"], fg=T["tangerine"])
    total = 8; s = []
    pent = [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)]
    f, st = cover_cta(A, total, [[("i", "The sale is")], [("r", "in the")], [("b", "follow-up.")]], "Funnels",
                      "Automate follow-ups", pentomino(T["ink"], 110, pent, "right:-90px;top:140px"),
                      pentomino(T["ink"], 140, pent, "right:-120px;top:300px"), size=160)
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "Quiet doesn’t")], [("b", "mean no.")]],
                        "Most people who go silent just got busy. A polite, well-timed follow-up brings many of them back.",
                        pentomino(T["tangerine"], 60, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], "right:88px;top:250px"), 140))
    steps_run(s, A, B, 3, total, [
        ("01", [[("r", "Same day:")], [("b", "say thanks")]], "“Thanks for asking about [service]. Here’s the brochure. Any questions, just reply here.”"),
        ("02", [[("r", "Day 2:")], [("b", "answer the doubt")]], "Send one review or work sample that matches exactly what they asked about."),
        ("03", [[("r", "Day 5:")], [("b", "make it easy")]], "“Would a quick 10-minute call help you decide?”"),
        ("04", [[("r", "Day 10:")], [("b", "last nudge")]], "“Shall I keep this open for you, or close it for now?” A clear question gets a reply."),
        ("05", [[("r", "After the sale:")], [("b", "ask for a review")]], "Send your Google review link on the day they’re happy, not a month later."),
    ], shape=lambda c, sz, stl: pentomino(c, 44, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], stl))
    s.append(cta_slide(A, 8, total, [[("r", "Want follow-ups")], [("b", "on autopilot?")]], T["ink"], T["tangerine"],
                       pentomino(T["ink"], 110, pent, "right:-60px;top:140px")))
    return "2027-01-03-the-sale-is-in-the-follow-up", s, st

def p37():
    """Automate the boring parts — Triad (charcoal / lime)."""
    A = dict(g=T["charcoal"], fg=T["lime"]); B = dict(g=T["lime"], fg=T["charcoal"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "Automate")], [("r", "the boring")], [("b", "parts.")]], "AI automation",
                      "Automate with us", *spk(T["lime"]), size=170)
    s.append(f)
    s.append(text_slide(B, 2, total, [[("r", "Do it every week?")], [("b", "Automate it.")]],
                        "Five workflows worth setting up first. Each one saves time every single week.",
                        asterisk(T["charcoal"], 150, "right:88px;top:230px"), 130))
    steps_run(s, A, B, 3, total, [
        ("01", [[("r", "New enquiry")], [("b", "→ sheet + alert")]], "Website and Instagram leads land in one sheet, and you get an alert the moment one arrives."),
        ("02", [[("r", "Product photo")], [("b", "→ clean cut-out")]], "Backgrounds removed and colour variants made automatically. We built this for a jewellery brand."),
        ("03", [[("r", "Payment")], [("b", "→ thank-you")]], "A confirmation and thank-you message goes out the moment someone pays."),
        ("04", [[("r", "Delivered")], [("b", "→ review ask")]], "A review link is sent a few days after the order arrives."),
        ("05", [[("r", "Monday")], [("b", "→ weekly report")]], "Last week’s leads, sales and top posts, in your inbox before you start work."),
    ])
    s.append(cta_slide(A, 8, total, [[("r", "Want these")], [("b", "built for you?")]], T["lime"], T["charcoal"],
                       sparkle(T["lime"], 300, "right:-70px;top:150px")))
    return "2027-01-04-automate-the-boring-parts", s, st

def p38():
    """Six pages every business website needs — Pink + ink."""
    A = dict(g=T["pink"], fg=T["ink"]); B = dict(g=T["ink"], fg=T["pink"])
    total = 8; s = []
    f, st = cover_cta(A, total, [[("i", "6 pages")], [("r", "every business")], [("b", "website needs.")]], "Website basics",
                      "Build your website", *spk(T["ink"]))
    s.append(f)
    steps_run(s, A, B, 2, total, [
        ("01", [[("b", "Home")]], "What you do, who it’s for and one clear next step, all on the first screen."),
        ("02", [[("b", "Services"), ("r", "or shop")]], "Each service with what’s included, who it’s for and a starting price."),
        ("03", [[("b", "About")]], "The people and the story. This is where trust gets built."),
        ("04", [[("b", "Work"), ("r", "or reviews")]], "Real projects and real customer words. Proof beats promises."),
        ("05", [[("b", "Contact")]], "Phone, WhatsApp, address, map and hours. One tap to reach you."),
        ("06", [[("b", "FAQ")]], "Answer the questions you get every day. It helps customers, Google and AI search."),
    ], first=B)
    s.append(cta_slide(A, 8, total, [[("r", "Ready to")], [("b", "build yours?")]], T["ink"], T["pink"],
                       sparkle(T["ink"], 300, "right:-70px;top:150px")))
    return "2027-01-05-six-pages-every-business-website-needs", s, st

POSTS4 = dict(p25=p25, p26=p26, p27=p27, p28=p28, p29=p29, p30=p30, p31=p31,
              p32=p32, p33=p33, p34=p34, p35=p35, p36=p36, p37=p37, p38=p38)

if __name__ == "__main__":
    keys = sys.argv[1:] or list(POSTS4)
    jobs = []
    for k in keys:
        folder, slides, story = POSTS4[k]()
        for i, h in enumerate(slides):
            jobs.append((h, OUT / folder / f"feed_{i+1:02d}.jpg", FEED))
        jobs.append((story, OUT / folder / "story_01.jpg", STORY))
    render(jobs)
    print("rendered", len(jobs))
