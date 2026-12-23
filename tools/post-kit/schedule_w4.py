"""Builds the 23 Dec 2026 – 5 Jan 2027 schedule entries (AI tools, websites, funnels, business building)
and appends them to schedule.json. Carousels are 5 slides (posts_w4b.py), except the 24 Dec year-end audit (8 slides, posts_audit.py; added 24 Dec, later posts moved back a day). Carousel + story only: no Reels (Aman, 27 Nov 2026).
Every cover and story carries an action CTA to www.newnarrative.studio; captions repeat it.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW = "https://raw.githubusercontent.com/amanlekhi-alt/newnarrative-social-assets/main/"
FOOT = ("New Narrative is a branding and design studio in Jaipur: brand identity, website design & UI/UX, "
        "social media management, performance marketing and AI-assisted creative.\n\n"
        "Start a project at www.newnarrative.studio (link in bio) or DM us\n\n📍 Jaipur, India · Working with brands across India\n\n")
BASE_TAGS = "#NewNarrativeStudio #DesignStudioJaipur #JaipurBusiness #SmallBusinessIndia"

# date, folder slug, slides, in-app music suggestion, caption body, hashtags
POSTS = [
 ("2026-12-23", "the-ai-tools-behind-our-studio", 5, 'Ritviz, "Udd Gaye"',
  "The AI tools behind our studio 🤖\n\nClaude to think and write. Figma to design. Canva for client brand kits. n8n to automate. ElevenLabs for original audio. Notion to run it all.\n\nTools don't do the work. They clear the repetitive parts, so more of our time goes into ideas and craft. A person still makes every final call.\n\nWhich AI tool has actually saved you time this year?",
  "#AITools #AIForBusiness #DesignTools #Productivity"),
 ("2026-12-24", "year-end-audit-before-2027", 8, 'Ritviz, "Sage"',
  "Audit your business before 2027 begins 🔍\n\nWebsite, brand, business, marketing. Before the new year starts, check what's working and what's quietly costing you customers.\n\nWebsite: fast on a phone, a first screen that says what you do, and every button and form working.\nBrand: one look and one voice everywhere, and visuals that feel current.\nBusiness: an up-to-date Google profile, clear offers and prices, and follow-ups that actually happen.\nMarketing: know where customers came from, what the spend returned and what to stop.\n\nWant a second pair of eyes? Get a free Website / Brand / Business / Marketing Audit by New Narrative. DM us \"AUDIT\" and tell us which one you want.",
  "#BusinessAudit #BrandAudit #WebsiteAudit #MarketingAudit"),
 ("2026-12-25", "what-a-sales-funnel-actually-is", 5, 'Anuv Jain, "Baarishein"',
  "What a sales funnel actually is 🔻\n\nNo jargon: it's the path from stranger to customer. Get found. Show what you do. Build trust. Make it easy to buy. Bring them back.\n\nThen find the leak. Where do people drop off? Fix that step first, because more traffic into a leaky funnel just means more leaks.\n\nSave this and map your own funnel this week.",
  "#SalesFunnel #MarketingFunnel #DigitalMarketing #BusinessGrowth"),
 ("2026-12-26", "five-things-to-fix-before-2027", 5, 'Hall & Oates, "You Make My Dreams"',
  "Five things to fix before 2027 🎄\n\nA quiet week is the best time for a reset. Update your Google profile. Tap every link on your own phone. Clear old offers and last year's prices. Rewrite your bio. Back up everything somewhere you control.\n\nOne afternoon now saves a lot of small embarrassments next year.\n\nSeason's greetings from all of us at New Narrative.",
  "#YearEndReset #SmallBusinessTips #BusinessChecklist #NewYear2027"),
 ("2026-12-27", "label-ai-or-lose-reach", 5, 'Prateek Kuhad, "Kasoor"',
  "Using AI images? Label them or lose reach 🏷️\n\nOn 2 December 2026, Instagram said realistic AI content without a label will have its reach restricted and won't be recommended to new audiences. Profiles that keep posting undisclosed realistic AI content lose recommendations too.\n\nLabel anything that could pass for a real photo or video. Stylised art and minor AI edits don't need it. Don't skip the pre-post warning. If you get flagged, add the label or ask for a review.\n\nSend this to whoever posts for your brand.",
  "#InstagramUpdate #AIContent #AIImages #SocialMediaMarketing"),
 ("2026-12-28", "what-goes-above-the-fold", 5, 'The Local Train, "Aaoge Tum Kabhi"',
  "What goes above the fold on your homepage 🖥️\n\nThe first screen does most of the work. Put five things there: a headline that says what you do, who it's for, one real proof point, one clear button and a real image of your product, space or team.\n\nOpen your own site on your phone right now. Does the first screen pass?",
  "#WebsiteDesign #HomepageDesign #UXDesign #WebDesignTips"),
 ("2026-12-29", "turn-whatsapp-into-a-sales-funnel", 5, 'Seedhe Maut, "Nanchaku"',
  "Turn WhatsApp into a sales funnel 💬\n\n91% of online adults in India chat with a business every week (Kantar 2025, cited by Meta, May 2026).\n\nSet up the business app properly. Add a one-tap chat button everywhere. Save quick replies for the questions you answer daily. Try Meta's Business AI if your business is eligible. Label every lead so you know who to follow up with.\n\nYour customers are already on WhatsApp. Make it easy for them to buy there.",
  "#WhatsAppBusiness #WhatsAppMarketing #SalesFunnel #D2CIndia"),
 ("2026-12-30", "why-your-landing-page-isnt-converting", 5, 'Divine, "Mere Gully Mein"',
  "Why your landing page isn't converting 📉\n\nPages that load in one second convert about three times as well as pages that take five (Portent). 83% of landing page visits are on mobile, yet desktop still converts 8% better (Unbounce Conversion Benchmark Report). Both figures via Shopify.\n\nThe usual culprits: too many form fields, no single next step, slow on mobile data, and the offer buried below the fold.\n\nWhich one is your page guilty of?",
  "#LandingPage #ConversionRate #CRO #PerformanceMarketing"),
 ("2026-12-31", "ai-prompts-for-business-owners", 5, 'AP Dhillon, "Excuses"',
  "5 AI prompts every business owner needs 📋\n\nCopy, paste and fill in the [brackets]: a better Instagram bio, your real customer FAQs, a month of useful post ideas, what your reviews are really saying, and a quick read on three competitors.\n\nAI drafts. You decide. Check every fact and number, and rewrite it in your own voice before it goes out.\n\nSave this for your next planning session.",
  "#AIPrompts #ChatGPTPrompts #AIForBusiness #MarketingTips"),
 ("2027-01-01", "plan-your-2027-on-one-page", 5, 'Diljit Dosanjh, "Born to Shine"',
  "Plan your 2027 marketing on one page 🗓️\n\nOne goal you can count. One customer you understand. One offer to push. Two or three channels done well. A monthly budget of time and money. One number to check every Monday.\n\nIf it doesn't fit on one page, it won't get done. Happy New Year.",
  "#MarketingPlan #NewYear2027 #BusinessPlanning #Goals2027"),
 ("2027-01-02", "package-your-service-so-it-sells", 5, 'Ritviz, "Liggi"',
  "Package your service so it sells 📦\n\nPeople buy packages, not hours. \"Logo design\" is vague. \"Brand starter kit: logo, colours, fonts and 10 templates\" is easy to say yes to.\n\nName the outcome. Fix the scope. Offer three tiers. Show a starting price. Give it a start date.\n\nHere's to a 2027 full of offers that are easy to buy.",
  "#ServiceBusiness #OfferDesign #Entrepreneur #BusinessGrowth"),
 ("2027-01-03", "template-or-custom-website", 5, 'Prateek Kuhad, "Tum Jab Paas"',
  "Template or custom website? 🧩\n\nPick a template if you're just starting, the budget is small and you need to be online this month. Go custom if you sell online, your brand has to stand out, or you need bookings, logins or integrations.\n\nEither way: design for mobile first, use your own domain, keep every login in your name and leave room to grow.\n\nNot sure which one you need? Ask us.",
  "#WebsiteDevelopment #WebsiteDesign #WordPress #Shopify"),
 ("2027-01-04", "the-sale-is-in-the-follow-up", 5, 'Anuv Jain, "Gul"',
  "The sale is in the follow-up 📲\n\nQuiet doesn't mean no. Most people who go silent just got busy.\n\nSame day: say thanks. Day 2: send proof that answers their doubt. Day 5: offer a quick call. Day 10: ask if you should keep it open. After the sale: ask for a review while they're happy.\n\nSave these and set reminders, or automate them.",
  "#SalesTips #FollowUp #LeadGeneration #SalesFunnel"),
 ("2027-01-05", "automate-the-boring-parts", 5, 'King, "Maan Meri Jaan"',
  "Automate the boring parts ⚙️\n\nIf you do it every week, a workflow can probably do it for you. Five worth setting up first: new enquiries into one sheet with an alert, product photos into clean cut-outs, a thank-you the moment someone pays, a review request after delivery, and a weekly report every Monday.\n\nWe build these with n8n for our clients and our own brands.",
  "#Automation #AIAutomation #n8n #WorkSmarter"),
 ("2027-01-06", "six-pages-every-business-website-needs", 5, 'Seedhe Maut, "Namastute"',
  "6 pages every business website needs 🌐\n\nHome. Services or shop. About. Work or reviews. Contact. FAQ.\n\nThe FAQ is the one most sites skip, and it helps customers, Google and AI search all at once.\n\nHow many of the six does your site have?",
  "#WebsiteDesign #SmallBusinessWebsite #WebDesign #SEOTips"),
]

def entries():
    out = []
    for date, slug, n, music, body, tags in POSTS:
        folder = f"{date}-{slug}"
        # First carousel item is the animated cover (6 s MP4 loop); feed_01.jpg is its still fallback.
        feed = ["feed_01.mp4"] + [f"feed_{i:02d}.jpg" for i in range(2, n + 1)]
        out.append(dict(date=date, slug=slug, folder=folder, feed=feed, story="story_01.jpg",
                        tag_username="theamanlekhishow", music_suggestion=music,
                        caption=f"{body}\n\n{FOOT}{tags} {BASE_TAGS}",
                        feed_urls=[RAW + folder + "/" + f for f in feed],
                        first_slide_is_video=True,
                        cover_fallback_url=RAW + folder + "/feed_01.jpg",
                        story_url=RAW + folder + "/story_01.jpg",
                        post_time_ist="10:00"))
    return out

if __name__ == "__main__":
    p = ROOT / "schedule.json"; d = json.load(open(p))
    have = {e["date"] for e in d}
    d += [e for e in entries() if e["date"] not in have]
    json.dump(d, open(p, "w"), indent=2, ensure_ascii=False); print(len(d), "entries")
