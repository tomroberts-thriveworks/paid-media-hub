"""Build the 2027 growth-beyond-Google offsite deck. Run: python docs/strategy/build_btl_deck.py"""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "audit"))
import deck_helpers as d
from deck_helpers import *
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_LEGEND_POSITION

FOOT = "2027 growth beyond Google | Offsite | Draft"
YELLOW = "FFF4C2"

def new(dark=False, title=None, notes=""):
    s = d.prs.slides.add_slide(d.BLANK); d.state["n"] += 1
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = H(TEAL if dark else WHITE)
    if not dark:
        if title: text(s, title, 0.6, 0.35, 12.1, 0.9, 30, TEAL, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE, name="Title")
        text(s, FOOT, 0.6, 7.0, 6, 0.3, 10, SLATE, name="Footer")
        text(s, str(d.state["n"]), 12.2, 7.0, 0.6, 0.3, 10, SLATE, align=PP_ALIGN.RIGHT, name="Slide number")
    if notes: s.notes_slide.notes_text_frame.text = notes
    return s

def k(v): return f"${v:,.0f}k" if v else "–"

# ---------------- data ----------------
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
# 2027 budget (Marketing Budget.xlsx, "2027" tab, Orig. Budget), $k
orig = {
 "Microsoft Ads": [67,60,65,59,61,60,62,63,63,57,51,46],
 "Meta (BTL)":    [60,63,66,69,73,77,80,84,89,80,72,65],
 "Google (BTL)":  [0,0,0,0,50,50,0,0,0,0,0,0],
 "Apple Ads":     [0,0,0,0,50,50,0,0,0,0,0,0],
 "Reddit":        [0,0,0,0,50,0,0,0,0,0,0,0],
 "LinkedIn":      [0,0,0,0,0,30,30,30,30,30,30,30],
}
META_ATL = [25]*12
plan = {
 "Meta (BTL)":      [75,75,75,65,65,65,65,65,65,70,70,72.8],
 "Microsoft Ads":   orig["Microsoft Ads"],
 "CTV test":        [0,0,0,0,50,50,50,0,0,0,0,0],
 "Google Ads (YouTube test)": [0,0,0,0,0,0,0,30,30,30,0,0],
 "Apple Maps ads":  [5]*12,
 "B2B paid media (held)": orig["LinkedIn"],
}
tot_orig = sum(sum(v) for v in orig.values()); tot_plan = sum(sum(v) for v in plan.values())
assert abs(tot_orig - tot_plan) < 1, (tot_orig, tot_plan)
meta_total = [a+b for a, b in zip(plan["Meta (BTL)"], META_ATL)]

# ---------------- slides ----------------
# 1. Title
s = new(dark=True, notes="Goal for the next 20 minutes: show where I want paid media to go in 2027 beyond Google, what it costs, and what I need from each of you to get there. I'll keep it to the decisions and the asks; detail is in the backup doc.")
text(s, "Growing beyond Google", 0.8, 2.3, 11.5, 1.2, 48, WHITE, bold=True, font=HEAD)
text(s, "2027 below-the-line plan: where we're going and what it takes", 0.8, 3.5, 11.5, 0.7, 22, "CFE3E0")
text(s, "Tom Roberts | Paid Media | Marketing offsite", 0.8, 5.6, 11.5, 0.5, 16, "CFE3E0")

# 2. TL;DR
s = new(title="The short version", notes=(
 "If you remember one slide, it's this one.\n"
 "1) Google is our engine but it's getting expensive to grow. I think it tops out around $1.5M a month at close to a $250 cost per booking.\n"
 "2) Meta is the biggest gap. Our insurance-based competitors run 14-40x more ads than we do. I want $100k in January and a path to $300k a month by year end.\n"
 "3) Microsoft gets to $50k in January at about a $200 CPB by mirroring Google.\n"
 "4) Two separate incrementality tests in 2027: CTV at $50k a month for May-Jul, then YouTube at $30k a month for Aug-Oct under Google Ads, which is a placeholder until I design that test. Together they size a brand budget for 2028.\n"
 "5) It costs no more than the BTL lines already in the 2027 budget. The $210k for B2B paid media stays held."))
rows = [
 ("Google", "Core engine, but CPCs limit growth. Ceiling ~$1.5M/month at ~$250 CPB."),
 ("Meta  #1", "Biggest gap vs. competitors. $100k in Jan → target $300k/month by Dec 2027."),
 ("Microsoft  #2", "$50k in Jan at ~$200 CPB. Mirror the Google build."),
 ("CTV  #3", "$50k/month May–Jul geo test ($150k) to size a 2028 brand budget."),
 ("YouTube  #4", "$30k/month Aug–Oct under Google Ads ($90k placeholder); test design TBD."),
 ("Budget", "Same total as the 2027 BTL lines; $210k B2B hold unchanged."),
]
for i, (h, b) in enumerate(rows):
    y = 1.4 + i*0.92
    card(s, 0.6, y, 12.1, 0.8, fill=PALE if i % 2 == 0 else MINT)
    text(s, h, 0.9, y, 3.0, 0.8, 20, TEAL, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    text(s, b, 4.0, y, 8.5, 0.8, 18, INK, anchor=MSO_ANCHOR.MIDDLE)

# 4. Why beyond Google
s = new(title="Why we need to grow beyond Google", notes=(
 "Our impression share on non-brand search is low, 15-30%. That sounds like room to grow, but 70-85% of what we miss is lost on ad rank, which in practice means bids. It isn't a budget cap.\n"
 "CPCs are up 63% year over year. If we want twice the bookings from Google, we'd likely have to pay roughly twice the CPC, which doubles cost per booking unless conversion rate improves.\n"
 "I think Google can get to about $1.5M a month at close to a $250 CPB. Past that, the next dollar works harder somewhere else."))
stat(s, 0.6, 1.5, 2.85, "15–30%", "Non-brand impression share")
stat(s, 3.67, 1.5, 2.85, "70–85%", "Of lost share is ad rank, not budget")
stat(s, 6.74, 1.5, 2.85, "+63%", "CPC year over year ($4.19 → $6.81)", color=CORAL)
stat(s, 9.81, 1.5, 2.85, "~$1.5M", "Monthly Google ceiling at ~$250 CPB")
card(s, 0.6, 3.6, 12.1, 2.9, fill=MINT)
text(s, "What that means", 0.95, 3.8, 11.4, 0.5, 20, TEAL, bold=True, font=HEAD)
text(s, ["Doubling Google bookings ≈ doubling CPCs → roughly double the cost per booking, unless conversion rate rises.",
         "Google stays the core. We keep pushing it toward ~$1.5M/month as CPB allows.",
         "New growth has to come from audiences that aren't searching yet: Meta, Microsoft, CTV, YouTube."],
     0.95, 4.4, 11.4, 2.0, 18, INK, bullets=True, space=10)

# 5. Budget
s = new(title="2027 BTL budget: same total, moved to what scales", notes=(
 "This is the BTL budget from the 2027 tab, for the lines I own, re-cut by channel and month.\n"
 "Same total as the current lines. What moves: Reddit's $50k and the $40k Apple doesn't need, together with some of Meta, fund the CTV test ($50k a month, May-Jul) on the CTV line and a YouTube placeholder ($30k a month, Aug-Oct) on the Google BTL line. I still need to design the YouTube test to confirm $30k a month can read. Apple Maps ads at about $5k a month. Microsoft stays as budgeted. The $210k for B2B paid media stays held, Jun-Dec.\n"
 "Meta: $75k BTL plus $25k ATL is $100k a month for January to March. That's the prove-it window: at a $200 CPB it's about 500 bookings a month, plenty to read. After that BTL holds at $65-73k unless results earn more.\n"
 f"Getting Meta to $300k/month by December needs about ${300-meta_total[-1]:.0f}k/month more than this plan. My proposal is that we pull it from Google ATL only when Meta's cost per booking beats Google's at the margin.\n"
 "Also, my BTL lines total about $2.05M, and with the partnership lines the BTL line items add up to about $2.36M, above the $2M BTL total. We should reconcile that."))
hdr = ["$k / month"] + MONTHS + ["2027"]
trows = [hdr]
for name, v in plan.items():
    trows.append([name] + [f"{x:,.0f}" if x else "–" for x in v] + [f"{sum(v):,.0f}"])
tot = [sum(col) for col in zip(*plan.values())]
trows.append(["BTL total"] + [f"{x:,.0f}" for x in tot] + [f"{sum(tot):,.0f}"])
trows.append(["Meta incl. $25k ATL"] + [f"{x:,.0f}" for x in meta_total] + [f"{sum(meta_total):,.0f}"])
t = table(s, trows, 0.6, 1.4, 12.1, [2.3] + [0.69]*12 + [1.52], "Budget table", size=11, rowh=0.37)
n = len(trows)
for r in (n-2, n-1):
    for c in range(len(hdr)):
        cell = t.cell(r, c); cell.fill.solid(); cell.fill.fore_color.rgb = H(MINT if r == n-2 else ROSE)
        for p in cell.text_frame.paragraphs:
            for rr in p.runs: rr.font.bold = True
card(s, 0.6, 4.95, 5.9, 1.9)
text(s, "What moved", 0.85, 5.05, 5.4, 0.4, 16, TEAL, bold=True, font=HEAD)
text(s, ["YouTube test sits under Google Ads ($30k/month, Aug–Oct)", "Reddit $50k + Apple $40k + part of Meta fund the tests", "Meta: $100k/month Jan–Mar incl. ATL to prove $200 CPB", "Microsoft as budgeted; $210k B2B hold unchanged"], 0.85, 5.45, 5.4, 1.4, 13, INK, bullets=True, space=4)
card(s, 6.8, 4.95, 5.9, 1.9, fill=ROSE)
text(s, "Beyond the BTL budget", 7.05, 5.05, 5.4, 0.4, 16, CORAL, bold=True, font=HEAD)
text(s, [f"Meta to $300k/month by Dec 2027 needs ~${300-meta_total[-1]:.0f}k/month more", "Fund from Google ATL when Meta's CPB beats Google's at the margin"], 7.05, 5.45, 5.4, 1.4, 13, INK, bullets=True, space=4)

# 6. Meta
s = new(title="Meta is our biggest gap", notes=(
 "These are live US ads in Meta's Ad Library on December 14. Grow runs 403, Headway 287, Rula 143. We run 10. Headway more than doubled in under two weeks.\n"
 "Ad counts aren't spend, but they show how much creative competitors are testing, and you only run that many ads if the channel is working.\n"
 "What we learned in 2026: lead forms plus calling the leads didn't work. About 4% of leads booked, and by Oct-Nov the median time to first call was 8-9 hours. So history isn't a guide.\n"
 "2027 runs Meta like Google: send people straight to online booking, send Event 1 and Event 4 back to Meta when the user accepts marketing cookies, and scale weekly on cost per booking."))
cd = CategoryChartData(); comp = [("Grow Therapy",403),("Headway",287),("Rula",143),("BetterHelp",99),("Talkspace",54),("Thriveworks",10)]
cd.categories = [c for c, _ in comp]; cd.add_series("Live ads", [v for _, v in comp])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.4), Inches(6.3), Inches(5.3), cd); gf.name = "Meta live ads"
ch = gf.chart; style_chart(ch, "Live US Meta ads, Dec 14 (Meta Ad Library)", "9DB8B4", "#,##0"); ch.category_axis.reverse_order = True
ch.category_axis.tick_labels.font.size = Pt(13); ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
pt = ch.plots[0].series[0].points[5]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = H(CORAL)
for i in range(3):
    p = ch.plots[0].series[0].points[i]; p.format.fill.solid(); p.format.fill.fore_color.rgb = H(TEAL)
text(s, "Teal = insurance-based competitors closest to us", 0.6, 6.7, 6.3, 0.3, 11, SLATE)
card(s, 7.2, 1.4, 5.5, 1.5, fill=ROSE)
text(s, "2026: lead forms didn't work", 7.45, 1.52, 5.0, 0.4, 16, CORAL, bold=True, font=HEAD)
text(s, ["~4% of leads became bookings", "Median time to first call: 8–9 hours (Oct–Nov)"], 7.45, 1.95, 5.0, 0.9, 14, INK, bullets=True, space=2)
card(s, 7.2, 3.1, 5.5, 1.75, fill=MINT)
text(s, "2027: run it like Google", 7.45, 3.22, 5.0, 0.4, 16, TEAL, bold=True, font=HEAD)
text(s, ["Direct to website booking", "Event 1 + Event 4 sent back to Meta (with marketing consent)", "Scale weekly on cost per booking"], 7.45, 3.65, 5.0, 1.2, 14, INK, bullets=True, space=2)
card(s, 7.2, 5.05, 5.5, 1.65)
text(s, "Target", 7.45, 5.17, 5.0, 0.4, 16, TEAL, bold=True, font=HEAD)
text(s, ["$100k in January", "$300k/month by end of 2027, if CPB holds"], 7.45, 5.6, 5.0, 1.0, 14, INK, bullets=True, space=2)

# 9. Microsoft
s = new(title="Microsoft: mirror Google, scale on CPB", notes=(
 "Microsoft will always be a smaller channel, but it's search intent at a lower CPC.\n"
 "We spent about $30k in November, $18k of it brand. The goal is $50k in January at about a $200 cost per booking, roughly 250 bookings a month.\n"
 "The plan is simple: replicate the Google structure, and as each restructured Google campaign goes live, import it into Microsoft so both accounts stay on the same build. Then scale on performance.\n"
 "The budget already covers it: $46-67k a month is in the plan."))
stat(s, 0.6, 1.5, 3.9, "~$30k", "November spend ($18k brand / $12k non-brand)")
stat(s, 4.7, 1.5, 3.9, "$50k", "January spend goal")
stat(s, 8.8, 1.5, 3.9, "~$200", "Target cost per booking (~250/month)")
steps = ["Replicate the current Google structure", "Import each restructured Google campaign as it goes live", "Scale weekly on cost per booking, same rules as Google"]
for i, st in enumerate(steps):
    y = 3.6 + i*1.0
    circle_num(s, 0.8, y+0.15, i+1, d=0.5)
    text(s, st, 1.55, y, 11, 0.8, 20, INK, anchor=MSO_ANCHOR.MIDDLE)

# 10. CTV and YouTube: two separate tests
s = new(title="CTV and YouTube: two tests to size the 2028 budget", notes=(
 "These are test-and-learn plays, not scale channels yet. We run two clean, separate tests in 2027 so we go into 2028 budgeting with a real number for what video is worth.\n"
 "Why: search captures demand; it doesn't create it. To grow total bookings we need to reach people before they search. BetterHelp and Talkspace run national TV, and Rula launched a national campaign this year.\n"
 "CTV is its own line: $50k a month for May-Jul, $150k total.\n"
 "YouTube sits under Google Ads: a $30k-a-month placeholder for Aug-Oct, $90k total. I still need to design that test to confirm $30k a month is enough to read.\n"
 "They run back to back so each readout is clean. I'll design and read out both with my geo-lift tool, built on Meta's open-source GeoLift, measuring total first bookings and brand search in test vs. control markets, not platform-reported conversions.\n"
 "Both readouts land in time for 2028 planning."))
tests = [
 ("CTV", "$150k", "$50k/month, May–Jul", MINT, ["Budget line: CTV – BTL", "Streaming TV in matched test markets", "Closest to how competitors buy brand (national TV)"]),
 ("YouTube", "$90k", "$30k/month, Aug–Oct (placeholder)", PALE, ["Budget line: under Google Ads", "Runs in Google Ads alongside search", "Test design TBD: confirm $30k/month can read"]),
]
for n, (h, big, sub, fill, items) in enumerate(tests):
    x = 0.6 + n*6.2
    card(s, x, 1.4, 5.9, 3.75, fill=fill)
    text(s, h, x+0.3, 1.55, 5.3, 0.5, 24, TEAL, bold=True, font=HEAD)
    text(s, big, x+0.3, 2.1, 2.6, 0.8, 40, TEAL, bold=True, font=HEAD)
    text(s, sub, x+2.75, 2.1, 2.9, 0.8, 15, SLATE, anchor=MSO_ANCHOR.MIDDLE)
    text(s, items, x+0.3, 3.15, 5.3, 1.9, 15, INK, bullets=True, space=8)
card(s, 0.6, 5.35, 12.1, 1.45)
text(s, "Both tests", 0.9, 5.47, 3.0, 0.4, 18, TEAL, bold=True, font=HEAD)
text(s, ["Run back to back so each readout is clean", "Geo-lift: matched test vs. control markets (our GeoLift-based tool)"], 0.9, 5.9, 5.8, 0.9, 14, INK, bullets=True, space=4)
text(s, ["Measured on total first bookings + brand search", "Readouts feed 2028 budget planning"], 6.9, 5.9, 5.6, 0.9, 14, INK, bullets=True, space=4)

# 11. Apple + not now
s = new(title="Smaller bets, holds and what we're not doing", notes=(
 "Apple Maps ads look inexpensive; I'd set aside about $5k a month. I'm on a call with Apple this afternoon and will update this.\n"
 "Not now: Reddit restricts mental-health targeting and looks like a lower opportunity. The $210k under LinkedIn is held for B2B paid media later in the year; the plan comes with the new B2B hire. ChatGPT ads don't accept telehealth right now. We'll revisit if any of that changes."))
card(s, 0.6, 1.5, 5.9, 4.9, fill=MINT)
text(s, "Apple Maps ads", 0.9, 1.7, 5.3, 0.5, 22, TEAL, bold=True, font=HEAD)
text(s, "~$5k/month", 0.9, 2.3, 5.3, 0.8, 40, TEAL, bold=True, font=HEAD)
text(s, ["Looks inexpensive; local intent near our offices", "Call with Apple this afternoon", "[Update after the call]"], 0.9, 3.4, 5.3, 2.5, 16, INK, bullets=True, space=8)
card(s, 6.8, 1.5, 5.9, 4.9)
text(s, "Held or not now", 7.1, 1.7, 5.3, 0.5, 22, SLATE, bold=True, font=HEAD)
for i, (h, b) in enumerate([("Reddit", "Restricts mental-health targeting; lower upside"), ("B2B paid media", "$210k held Jun–Dec; plan TBD with B2B hire"), ("ChatGPT", "Not accepting telehealth ads today")]):
    y = 2.45 + i*1.25
    text(s, h, 7.1, y, 5.3, 0.45, 18, INK, bold=True)
    text(s, b, 7.1, y+0.45, 5.3, 0.6, 15, SLATE)

# 12. What this requires
s = new(title="What this needs from each team", notes=(
 "This is the slide I most want to discuss. Here's what the plan requires so each team can plan for it."))
asks = [
 ("Leadership & finance", ["Approve the BTL reallocation", "Agree the rule for moving Google ATL to Meta when Meta's CPB beats Google's"]),
 ("Brand & compliance", ["Fast review lane for new Meta ads", "Sign off on the CTV and YouTube test plans"]),
 ("Paid media", ["Weekly CPB readout across Google, Microsoft and Meta", "Microsoft build, Meta launch, CTV and YouTube test designs and readouts"]),
]
for i, (h, items) in enumerate(asks):
    x = 0.6 + i*4.1
    card(s, x, 1.45, 3.9, 4.9, fill=PALE if i != 1 else MINT)
    text(s, h, x+0.3, 1.7, 3.3, 0.5, 20, TEAL, bold=True, font=HEAD)
    text(s, items, x+0.3, 2.45, 3.3, 3.7, 16, INK, bullets=True, space=12)

out = os.path.join(os.path.dirname(__file__), "2027-btl-deck.pptx")
d.prs.save(out); print("saved", out, d.state["n"], "slides", "BTL total", tot_plan)
