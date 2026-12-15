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
# EMT Dashboard > Paid Media (Wkly). Week-of dates start 12/31/2023; last (partial) week dropped.
DTC = "2587,2589,2585,2643,2754,2731,2718,2517,2173,2534,2444,2493,2668,1990,2659,2784,2710,2603,2730,2724,2669,2719,2476,2826,2890,2819,2714,2582,2430,2605,2231,2644,2662,2538,1479,2548,2368,2154,1300,2373,2863,3010,2664,2978,3038,2790,3038,2989,3046,2903,2932,2806,2722,2761,2526,2821,2777,2620,2632,2769,2291,2793,2522,2685,2624,2149,2794,2752,2858,2730,2577,2652,2769,2512,2388,2646,2543,2643,2729,2574,2594,2600,2518,2811,2666,2754,1592,2537,2461,2202,1017,2219,3307,3031,2712,2664,2811,2711,2840,2617,2752,2698,2821,2781,2691,2703,2633,2437,2679,2459,2556,2486,2422,2532,2611,2556,2567,2307,2730,2866,2843,2805,2851,2914,3020,2991,2883,2710,2969,3040,2874,2855,2793,2784,2709,2729,2756,2483,1648,2805,2713"
GGL = "369,361,304,391,384,381,370,374,540,490,576,510,586,509,423,572,536,468,610,664,486,606,478,632,577,421,614,640,695,618,522,576,721,581,512,654,599,616,736,668,690,667,706,713,647,768,457,650,706,621,161,551,971,839,762,789,810,833,900,776,881,863,893,874,847,836,798,627,849,697,738,754,758,722,854,833,826,734,814,847,836,807,879,876,977,883,779,839,892,1002,879,927,868,883,752,659,781,642,403,821,982"
dtc = [int(x) for x in DTC.split(",")]          # weeks from 3/31/2024
ggl = [int(x) for x in GGL.split(",")]          # weeks from 1/5/2025
start_dtc = dt.date(2024, 3, 31); start_ggl = dt.date(2025, 1, 5)
off = (start_ggl - start_dtc).days // 7
dtc25 = dtc[off:]; weeks = [start_ggl + dt.timedelta(weeks=i) for i in range(len(dtc25))]
assert len(dtc25) == len(ggl), (len(dtc25), len(ggl))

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
 "Meta (BTL)":      [75,75,80,85,90,90,95,100,105,110,110,113],
 "Microsoft Ads":   orig["Microsoft Ads"],
 "CTV / YouTube test": [0,0,0,0,50,50,50,0,0,0,0,0],
 "Apple Maps ads":  [5]*12,
}
tot_orig = sum(sum(v) for v in orig.values()); tot_plan = sum(sum(v) for v in plan.values())
assert tot_orig == tot_plan, (tot_orig, tot_plan)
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
 "2) Meta is the biggest gap. Our insurance-based competitors run 14-40x more ads than we do. I want $100k in January and a path to $300k a month by year end, which would need Marcos's sign-off beyond the BTL budget.\n"
 "3) Microsoft gets to $50k in January at about a $200 CPB by mirroring Google.\n"
 "4) A CTV/YouTube incrementality test, funded by moving Reddit and Google BTL dollars.\n"
 "5) It costs no more than the BTL lines already in the 2027 budget: LinkedIn and Reddit money moves to Meta and the test."))
rows = [
 ("Google", "Core engine, but CPCs limit growth. Ceiling ~$1.5M/month at ~$250 CPB."),
 ("Meta  #1", "Biggest gap vs. competitors. $100k in Jan → target $300k/month by Dec 2027."),
 ("Microsoft  #2", "$50k in Jan at ~$200 CPB. Mirror the Google build."),
 ("CTV / YouTube  #3", "$50k/month × 3 months geo test for brand growth."),
 ("Budget", "Same total as the 2027 BTL lines: LinkedIn + Reddit → Meta and the CTV test."),
]
for i, (h, b) in enumerate(rows):
    y = 1.45 + i*1.07
    card(s, 0.6, y, 12.1, 0.92, fill=PALE if i % 2 == 0 else MINT)
    text(s, h, 0.9, y, 3.0, 0.92, 20, TEAL, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    text(s, b, 4.0, y, 8.5, 0.92, 18, INK, anchor=MSO_ANCHOR.MIDDLE)

# 3. Performance
s = new(title="Total first bookings have been flat for two years", notes=(
 "This is weekly first bookings since January 2025 from the EMT dashboard. The top line is all DTC first bookings; the bottom is first bookings attributed to Google.\n"
 "Total DTC has sat around 2,500-3,000 a week the whole time. Google's attributed share has more than doubled, from ~370 to ~900 a week. Part of that is better tracking (parameter persistence, Event 1 setup), so I wouldn't read it as all new demand.\n"
 "The point: Google is doing more of the work, but the total isn't growing. To grow the total we need new audiences, not just more of the same search demand.\n"
 "Dips are holiday weeks (Thanksgiving, Christmas, July 4)."))
cd = CategoryChartData(); cd.categories = [w.strftime("%b %y") if w.day <= 7 and w.month in (1,4,7,10) else "" for w in weeks]
cd.add_series("All DTC first bookings", dtc25); cd.add_series("Google first bookings (ROI)", ggl)
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(0.6), Inches(1.4), Inches(8.9), Inches(5.4), cd); gf.name = "Weekly first bookings"
ch = gf.chart; ch.has_title = False; ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
ch.legend.font.size = Pt(12); ch.font.size = Pt(11); ch.font.name = BODY; ch.font.color.rgb = H(SLATE)
va = ch.value_axis; va.has_major_gridlines = True; va.major_gridlines.format.line.color.rgb = H("E3E8E7"); va.tick_labels.number_format = "#,##0"; va.tick_labels.number_format_is_linked = False; va.minimum_scale = 0; va.maximum_scale = 3500; va.format.line.fill.background()
ca = ch.category_axis; ca.tick_labels.font.size = Pt(10); ca.format.line.color.rgb = H("C9D3D1"); ca.has_major_gridlines = False
from pptx.oxml.ns import qn
for ser, col in zip(ch.plots[0].series, ["257DE0", "F47230"]):
    ser.format.line.color.rgb = H(col); ser.format.line.width = Pt(2.25); ser.smooth = False; ser.marker.style = XL_MARKER_STYLE.NONE
# tick every 13 weeks
ca._element.get_or_add_tickLblSkip = None
ax = ca._element
for tag, val in (("c:tickLblSkip", "1"), ("c:tickMarkSkip", "13")):
    e = ax.find(qn(tag))
    if e is None:
        from lxml import etree; e = etree.SubElement(ax, qn(tag))
    e.set("val", val)
avg = lambda a: round(sum(a)/len(a), -1)
stat(s, 9.85, 1.5, 2.9, f"~{avg(dtc25[:13]):,.0f}", "DTC first bookings/week, Q1 2025")
stat(s, 9.85, 3.25, 2.9, f"~{avg(dtc25[-13:]):,.0f}", "DTC first bookings/week, last 13 weeks")
stat(s, 9.85, 5.0, 2.9, f"{avg(ggl[-13:])/avg(ggl[:13]):.1f}x", f"Google first bookings/week: {avg(ggl[:13]):,.0f} → {avg(ggl[-13:]):,.0f}", color=CORAL)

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
         "New growth has to come from audiences that aren't searching yet: Meta, Microsoft, CTV/YouTube."],
     0.95, 4.4, 11.4, 2.0, 18, INK, bullets=True, space=10)

# 5. Budget
s = new(title="2027 BTL budget: same total, moved to what scales", notes=(
 "This is the BTL budget from the 2027 tab, for the lines I own, re-cut by channel and month.\n"
 "Same total as the current lines. What moves: LinkedIn's $210k and the $40k Apple doesn't need go to Meta. Reddit's $50k plus the $100k Google BTL set-aside fund a $150k CTV/YouTube test, $50k a month for three months. Apple Maps ads at about $5k a month. Microsoft stays as budgeted; it already covers $50k+ a month.\n"
 "Meta also has $25k/month ATL, so Meta total starts at $100k in January.\n"
 "Two things to flag: getting Meta to $300k/month by December needs about $160k/month more than this plan. My proposal is that we pull it from Google ATL only when Meta's cost per booking beats Google's at the margin, and that needs Marcos's approval.\n"
 "Also, my BTL lines total about $2.05M, and with the partnership lines the BTL line items add up to about $2.36M, above the $2M BTL total. We should reconcile that."))
hdr = ["$k / month"] + MONTHS + ["2027"]
trows = [hdr]
for name, v in plan.items():
    trows.append([name] + [f"{x:,.0f}" if x else "–" for x in v] + [f"{sum(v):,.0f}"])
tot = [sum(col) for col in zip(*plan.values())]
trows.append(["BTL total"] + [f"{x:,.0f}" for x in tot] + [f"{sum(tot):,.0f}"])
trows.append(["Meta incl. $25k ATL"] + [f"{x:,.0f}" for x in meta_total] + [f"{sum(meta_total):,.0f}"])
t = table(s, trows, 0.6, 1.4, 12.1, [2.3] + [0.69]*12 + [1.52], "Budget table", size=12, rowh=0.44)
for r in (5, 6):
    for c in range(len(hdr)):
        cell = t.cell(r, c); cell.fill.solid(); cell.fill.fore_color.rgb = H(MINT if r == 5 else ROSE)
        for p in cell.text_frame.paragraphs:
            for rr in p.runs: rr.font.bold = True
card(s, 0.6, 4.75, 5.9, 2.05)
text(s, "What moved", 0.85, 4.9, 5.4, 0.4, 16, TEAL, bold=True, font=HEAD)
text(s, ["LinkedIn $210k + Apple $40k → Meta", "Reddit $50k + Google BTL $100k → CTV/YouTube test", "Apple Maps ads: $5k/month", "Microsoft: as budgeted"], 0.85, 5.3, 5.4, 1.5, 14, INK, bullets=True, space=4)
card(s, 6.8, 4.75, 5.9, 2.05, fill=ROSE)
text(s, "Beyond the BTL budget", 7.05, 4.9, 5.4, 0.4, 16, CORAL, bold=True, font=HEAD)
text(s, ["Meta to $300k/month by Dec 2027 needs ~$160k/month more", "Fund from Google ATL when Meta's CPB beats Google's at the margin", "Needs Marcos's approval"], 7.05, 5.3, 5.4, 1.5, 14, INK, bullets=True, space=4)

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

# 7. Creative engine
s = new(title="Scaling Meta runs on creative", notes=(
 "Spend on Meta is limited by creative more than budget. Ads fatigue, and the algorithm needs fresh variations to find new people.\n"
 "My ask: at least 4 new videos a month once we're at $100k a month, plus static and cut-down variations, rising as spend rises. We'll also launch the untested assets already in the account in January.\n"
 "Process: Paid media writes the brief from performance data, creative produces with AI tools in the loop, review and approval happens in the shared Claude doc that Abby, Joe and I discussed, then launch and a weekly readout of what won.\n"
 "Visibility: every request lives in Asana, so leadership can see request volume, production velocity and output."))
cols = [
 ("Volume & velocity", TEAL, ["4+ new videos/month at $100k/month spend", "Plus statics and cut-downs per video", "Scale output with spend", "Launch untested account assets in Jan"]),
 ("Process", TEAL, ["Brief from performance data (Paid Media)", "Produce with AI in the loop (Creative)", "Review + approve in shared Claude doc", "Launch → weekly readout of winners"]),
 ("Tools & visibility", TEAL, ["AI tools: [confirm with Abby/Joe]", "Asana: every request tracked", "Leadership sees volume, velocity, output", "Compliance review built into approval"]),
]
for i, (h, c, items) in enumerate(cols):
    x = 0.6 + i*4.1
    card(s, x, 1.45, 3.9, 4.6, fill=PALE)
    circle_num(s, x+0.3, 1.7, i+1)
    text(s, h, x+0.85, 1.68, 2.9, 0.5, 18, c, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    text(s, items, x+0.3, 2.45, 3.35, 3.5, 15, INK, bullets=True, space=10)
card(s, 0.6, 6.25, 12.1, 0.6, fill=MINT)
text(s, "Brief → Produce → Review (Claude doc) → Launch → Read out — all tracked in Asana", 0.9, 6.25, 11.5, 0.6, 16, TEAL, bold=True, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)

# 8. AI creative examples
s = new(title="What AI-made creative looks like now", notes=(
 "These are our latest AI-generated ads, with Melanie's feedback already applied. The point is that we can make many more variations, faster and cheaper, which is what Meta needs to scale.\n"
 "[Tom: drop in 3 examples and say what changed after feedback.]"))
for i in range(3):
    x = 0.6 + i*4.1
    card(s, x, 1.45, 3.9, 4.9, fill=YELLOW, name=f"Placeholder ad {i+1}")
    text(s, f"Drop in AI ad example {i+1}", x, 3.4, 3.9, 0.5, 16, SLATE, align=PP_ALIGN.CENTER)
    text(s, "Caption: concept + what changed after feedback", x+0.25, 5.75, 3.4, 0.5, 12, SLATE, align=PP_ALIGN.CENTER)
text(s, "Placeholder: add the latest AI ads (couldn't find them in Drive)", 0.6, 6.5, 12.1, 0.4, 12, CORAL)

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

# 10. CTV / YouTube
s = new(title="CTV / YouTube: a real test of brand growth", notes=(
 "Search captures demand; it doesn't create it. If we want the total line on slide 3 to move, we need to reach people before they search.\n"
 "Competitors are already there: BetterHelp and Talkspace run national TV, and Rula launched a national campaign this year.\n"
 "The test: at least $50k a month for three months, in matched test and control markets. I'll design and read it out with my geo-lift tool, built on Meta's open-source GeoLift. We measure total first bookings and brand search in test vs. control, not platform-reported conversions.\n"
 "It's funded by moving the Reddit and Google BTL dollars. If it works, it's the case for a bigger brand budget in 2028."))
stat(s, 0.6, 1.5, 3.9, "$150k", "Test budget: $50k/month × 3 months")
stat(s, 4.7, 1.5, 3.9, "Geo test", "Matched test vs. control markets")
stat(s, 8.8, 1.5, 3.9, "Total", "Measured on total first bookings + brand search")
card(s, 0.6, 3.5, 5.9, 3.0, fill=MINT)
text(s, "Why now", 0.85, 3.65, 5.4, 0.4, 18, TEAL, bold=True, font=HEAD)
text(s, ["Search captures demand; it doesn't create it", "BetterHelp and Talkspace run national TV", "Rula launched a national campaign in 2026"], 0.85, 4.15, 5.4, 2.3, 15, INK, bullets=True, space=8)
card(s, 6.8, 3.5, 5.9, 3.0)
text(s, "How we run it", 7.05, 3.65, 5.4, 0.4, 18, TEAL, bold=True, font=HEAD)
text(s, ["Funded by Reddit + Google BTL budget", "Designed and read out with our GeoLift-based tool", "Pass → case for a bigger brand budget"], 7.05, 4.15, 5.4, 2.3, 15, INK, bullets=True, space=8)

# 11. Apple + not now
s = new(title="Smaller bets and what we're not doing", notes=(
 "Apple Maps ads look inexpensive; I'd set aside about $5k a month. I'm on a call with Apple this afternoon and will update this.\n"
 "Not now: Reddit restricts mental-health targeting and looks like a lower opportunity. LinkedIn is a B2B channel and the budget does more on Meta. ChatGPT ads don't accept telehealth right now. We'll revisit if any of that changes."))
card(s, 0.6, 1.5, 5.9, 4.9, fill=MINT)
text(s, "Apple Maps ads", 0.9, 1.7, 5.3, 0.5, 22, TEAL, bold=True, font=HEAD)
text(s, "~$5k/month", 0.9, 2.3, 5.3, 0.8, 40, TEAL, bold=True, font=HEAD)
text(s, ["Looks inexpensive; local intent near our offices", "Call with Apple this afternoon", "[Update after the call]"], 0.9, 3.4, 5.3, 2.5, 16, INK, bullets=True, space=8)
card(s, 6.8, 1.5, 5.9, 4.9)
text(s, "Not now", 7.1, 1.7, 5.3, 0.5, 22, SLATE, bold=True, font=HEAD)
for i, (h, b) in enumerate([("Reddit", "Restricts mental-health targeting; lower upside"), ("LinkedIn", "B2B reach; dollars do more on Meta"), ("ChatGPT", "Not accepting telehealth ads today")]):
    y = 2.45 + i*1.25
    text(s, h, 7.1, y, 5.3, 0.45, 18, INK, bold=True)
    text(s, b, 7.1, y+0.45, 5.3, 0.6, 15, SLATE)

# 12. What this requires
s = new(title="What this needs from each team", notes=(
 "This is the slide I most want to discuss. Here's what the plan requires so each of you can plan for it.\n"
 "[Tom: confirm owners. I assigned Creative to Abby and Joe based on Melanie's note; the rest are by function.]"))
asks = [
 ("Creative", "Abby, Joe", ["4+ Meta videos/month from January", "AI-assisted production", "Claude doc review/approval; Asana tracking"]),
 ("Brand & compliance", "[owner]", ["Fast review lane for Meta creative", "CTV/YouTube creative for the test (Q2)"]),
 ("Leadership & finance", "Kabir, Marcos", ["Approve the BTL reallocation", "Rule for moving Google ATL to Meta when CPB beats Google"]),
 ("Paid media", "Tom", ["Weekly CPB readout across channels", "Microsoft build, Meta launch, geo test design"]),
]
for i, (h, who, items) in enumerate(asks):
    x = 0.6 + (i % 2)*6.2; y = 1.45 + (i // 2)*2.75
    card(s, x, y, 5.9, 2.5, fill=PALE if i in (0, 3) else MINT)
    text(s, h, x+0.3, y+0.18, 3.6, 0.45, 20, TEAL, bold=True, font=HEAD)
    text(s, who, x+3.6, y+0.22, 2.0, 0.4, 14, YELLOW if "[" in who else SLATE, align=PP_ALIGN.RIGHT) if "[" not in who else text(s, who, x+3.6, y+0.22, 2.0, 0.4, 14, CORAL, align=PP_ALIGN.RIGHT)
    text(s, items, x+0.3, y+0.8, 5.3, 1.6, 15, INK, bullets=True, space=6)

out = os.path.join(os.path.dirname(__file__), "2027-btl-deck.pptx")
d.prs.save(out); print("saved", out, d.state["n"], "slides", "BTL total", tot_plan)
