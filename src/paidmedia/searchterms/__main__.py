"""python -m paidmedia.searchterms [--days 7] [--campaign TEXT] [--min-cost 20] [--apply]

Weekly search-term check. For every enabled Search campaign it classifies the
search terms (psychiatry / therapy / mixed / generic medical / informational /
jobs / provider name / mental health / other), flags terms in the wrong campaign
type or off target, and drafts negatives that aren't already in place:
- wrong campaign type -> phrase word on the shared list for that type
  (therapy words -> "Therapy Terms | Exclude Psych-only Campaigns",
   psychiatry words -> "Psychiatry Terms | Exclude Talk-Only Campaigns")
- generic medical / informational / jobs -> campaign negative
- provider names -> listed for review only (may be Thriveworks providers)
Performance Max search terms come from campaign_search_term_view (actual searches, with cost).

Dry run by default. Writes data/searchterms/report_<date>.csv and plan_<date>.csv.
--apply validates with Google, then adds the planned negatives.
Bookings* = Event 1 + Event 4. The last 2 days are excluded (offline conversion lag).
"""
import argparse
import csv
import datetime as dt
import os
from collections import defaultdict

from ..google_ads.rest import AdsClient
from .classify import SHARED_LIST, blocked, campaign_type, classify, verdict

BOOKINGS = ("Event 1", "Event 4")


def q(client, cid, s):
    return list(client.search(cid, s))


def load_negatives(client, cid, campaign_ids):
    """Campaign-level + shared-list negatives per campaign id, and shared list ids by name."""
    neg = defaultdict(set)
    ids = ",".join(campaign_ids)
    for r in q(client, cid, f"SELECT campaign.id, campaign_criterion.keyword.text, campaign_criterion.keyword.match_type "
                            f"FROM campaign_criterion WHERE campaign.id IN ({ids}) AND campaign_criterion.negative = TRUE "
                            f"AND campaign_criterion.type = 'KEYWORD'"):
        k = r["campaignCriterion"]["keyword"]
        neg[r["campaign"]["id"]].add((k["text"], k["matchType"]))
    lists = {r["sharedSet"]["name"]: r["sharedSet"]["id"] for r in q(
        client, cid, "SELECT shared_set.id, shared_set.name FROM shared_set "
                     "WHERE shared_set.type = 'NEGATIVE_KEYWORDS' AND shared_set.status = 'ENABLED'")}
    members = defaultdict(set)
    for r in q(client, cid, "SELECT shared_set.id, shared_criterion.keyword.text, shared_criterion.keyword.match_type "
                            "FROM shared_criterion WHERE shared_set.type = 'NEGATIVE_KEYWORDS'"):
        k = r["sharedCriterion"]["keyword"]
        members[r["sharedSet"]["id"]].add((k["text"], k["matchType"]))
    on = defaultdict(set)
    for r in q(client, cid, f"SELECT campaign.id, shared_set.id FROM campaign_shared_set WHERE campaign.id IN ({ids}) "
                            f"AND campaign_shared_set.status = 'ENABLED' AND shared_set.type = 'NEGATIVE_KEYWORDS'"):
        on[r["campaign"]["id"]].add(r["sharedSet"]["id"])
        neg[r["campaign"]["id"]] |= members[r["sharedSet"]["id"]]
    return neg, lists, members, on


def search_rows(client, cid, start, end, campaign_filter):
    """[(campaign id, name, channel, term, clicks, cost, bookings)]"""
    camps = {r["campaign"]["id"]: (r["campaign"]["name"], r["campaign"]["advertisingChannelType"]) for r in q(
        client, cid, "SELECT campaign.id, campaign.name, campaign.advertising_channel_type FROM campaign "
                     "WHERE campaign.status = 'ENABLED' AND campaign.advertising_channel_type IN "
                     "('SEARCH', 'PERFORMANCE_MAX')")}
    if campaign_filter:
        camps = {k: v for k, v in camps.items() if campaign_filter.lower() in v[0].lower()}
    agg = defaultdict(lambda: [0, 0.0, 0.0])
    search_ids = [k for k, v in camps.items() if v[1] == "SEARCH"]
    if search_ids:
        w = f"campaign.id IN ({','.join(search_ids)}) AND segments.date BETWEEN '{start}' AND '{end}'"
        for r in q(client, cid, f"SELECT campaign.id, search_term_view.search_term, metrics.clicks, metrics.cost_micros "
                                f"FROM search_term_view WHERE {w}"):
            a = agg[(r["campaign"]["id"], r["searchTermView"]["searchTerm"])]
            a[0] += int(r["metrics"].get("clicks", 0))
            a[1] += int(r["metrics"].get("costMicros", 0)) / 1e6
        names = ",".join(f"'{b}'" for b in BOOKINGS)
        for r in q(client, cid, f"SELECT campaign.id, search_term_view.search_term, segments.conversion_action_name, "
                                f"metrics.all_conversions FROM search_term_view WHERE {w} "
                                f"AND segments.conversion_action_name IN ({names})"):
            agg[(r["campaign"]["id"], r["searchTermView"]["searchTerm"])][2] += float(r["metrics"].get("allConversions", 0))
    pmax_ids = [k for k, v in camps.items() if v[1] == "PERFORMANCE_MAX"]
    if pmax_ids:
        # Performance Max: actual search terms with cost (campaign_search_term_view); clicked terms only
        # (a week is ~70k terms, mostly impressions-only, and classifying them all takes too long).
        w = f"campaign.id IN ({','.join(pmax_ids)}) AND segments.date BETWEEN '{start}' AND '{end}'"
        for r in q(client, cid, f"SELECT campaign.id, campaign_search_term_view.search_term, metrics.clicks, "
                                f"metrics.cost_micros FROM campaign_search_term_view WHERE {w} AND metrics.clicks > 0"):
            a = agg[(r["campaign"]["id"], r["campaignSearchTermView"]["searchTerm"])]
            a[0] += int(r["metrics"].get("clicks", 0))
            a[1] += int(r["metrics"].get("costMicros", 0)) / 1e6
        names = ",".join(f"'{b}'" for b in BOOKINGS)
        for r in q(client, cid, f"SELECT campaign.id, campaign_search_term_view.search_term, "
                                f"segments.conversion_action_name, metrics.all_conversions FROM campaign_search_term_view "
                                f"WHERE {w} AND segments.conversion_action_name IN ({names})"):
            agg[(r["campaign"]["id"], r["campaignSearchTermView"]["searchTerm"])][2] += float(
                r["metrics"].get("allConversions", 0))
    return [(k, camps[k][0], camps[k][1], t, *v) for (k, t), v in agg.items()]


def main():
    p = argparse.ArgumentParser(prog="python -m paidmedia.searchterms")
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--campaign", help="only campaigns whose name contains this text")
    p.add_argument("--min-cost", type=float, default=20.0,
                   help="draft a negative only if its terms cost at least this much (or 10+ clicks)")
    p.add_argument("--apply", action="store_true", help="add the planned negatives (default: dry run)")
    a = p.parse_args()
    client = AdsClient()
    cid = client.customer_ids[0]
    end = dt.date.today() - dt.timedelta(days=2)
    start = end - dt.timedelta(days=a.days - 1)
    rows = search_rows(client, cid, start, end, a.campaign)
    neg, lists, members, on = load_negatives(client, cid, sorted({r[0] for r in rows}) or ["0"])

    report, plan = [], defaultdict(lambda: {"cost": 0.0, "clicks": 0, "bk": 0.0, "terms": []})
    summary = defaultdict(lambda: defaultdict(lambda: [0.0, 0, 0.0]))
    for camp_id, name, ch, term, clicks, cost, bk in rows:
        ctype = campaign_type(name)
        intent, trig = classify(term)
        v, text, match, where = verdict(ctype, intent, trig, term)
        is_blocked = blocked(term, neg[camp_id])
        s = summary[name][v if v != "ok" else intent]
        s[0] += cost; s[1] += clicks; s[2] += bk
        report.append([name, ctype, ch, term, intent, v, clicks, round(cost, 2), round(bk, 2),
                       "yes" if is_blocked else "", f"{text} [{match}]" if text else ""])
        if text and not is_blocked:
            target = where if where.startswith("list:") else f"campaign:{camp_id}:{name}"
            # off-target terms that produced bookings go to review, not auto-negatives
            if v == "off_target" and bk >= 1:
                continue
            pl = plan[(target, text, match)]
            pl["cost"] += cost; pl["clicks"] += clicks; pl["bk"] += bk; pl["terms"].append(term)

    keep = {k: v for k, v in plan.items() if v["cost"] >= a.min_cost or v["clicks"] >= 10}
    print(f"Search terms {start} to {end} ({a.days}d, excluding the last 2 days for conversion lag)\n")
    for name in sorted(summary, key=lambda n: -sum(x[0] for x in summary[n].values())):
        tot = sum(x[0] for x in summary[name].values())
        bad = {k: v for k, v in summary[name].items() if k in ("wrong_campaign", "off_target", "review")}
        if not tot and not bad:
            continue
        parts = ", ".join(f"{k} ${v[0]:,.0f} ({v[2]:.1f} bk)" for k, v in sorted(bad.items()))
        print(f"{name}: ${tot:,.0f} visible" + (f" | {parts}" if parts else " | clean"))
    print(f"\nDrafted negatives (not already in place, >= ${a.min_cost:.0f} or 10 clicks): {len(keep)}")
    for (target, text, match), v in sorted(keep.items(), key=lambda x: -x[1]["cost"])[:40]:
        print(f"  {target.split(':')[-1][:48]:48} {text} [{match}]  ${v['cost']:,.0f}, {v['clicks']} clk, "
              f"{v['bk']:.1f} bk  e.g. {', '.join(v['terms'][:3])}")
    reviews = sorted((r for r in report if r[5] == "review"), key=lambda r: -r[7])[:15]
    if reviews:
        print("\nReview (possible provider names, not blocked):")
        for r in reviews:
            print(f"  {r[0][:40]:40} {r[3]}  ${r[7]:,.0f}, {r[8]} bk")

    os.makedirs("data/searchterms", exist_ok=True)
    rpath, ppath = f"data/searchterms/report_{dt.date.today()}.csv", f"data/searchterms/plan_{dt.date.today()}.csv"
    with open(rpath, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["campaign", "campaign_type", "channel", "search_term", "intent", "verdict", "clicks", "cost",
                    "bookings", "already_blocked", "suggested_negative"])
        w.writerows(sorted(report, key=lambda r: (r[0], -r[7])))
    with open(ppath, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["target", "negative", "match", "cost", "clicks", "bookings", "example_terms"])
        for (target, text, match), v in sorted(keep.items(), key=lambda x: -x[1]["cost"]):
            w.writerow([target, text, match, round(v["cost"], 2), v["clicks"], round(v["bk"], 2), "; ".join(v["terms"][:5])])
    print(f"\nReport: {rpath}\nPlan: {ppath}")

    if not a.apply:
        print("Dry run: nothing changed (add --apply to add the drafted negatives).")
        return
    R = f"customers/{cid}"
    shared_ops, camp_ops = [], []
    for (target, text, match) in keep:
        if target.startswith("list:"):
            sid = lists.get(target[5:])
            if sid and (text, match) not in members[sid]:
                shared_ops.append({"create": {"sharedSet": f"{R}/sharedSets/{sid}",
                                              "keyword": {"text": text, "matchType": match}}})
        else:
            camp_ops.append({"create": {"campaign": f"{R}/campaigns/{target.split(':')[1]}", "negative": True,
                                        "keyword": {"text": text, "matchType": match}}})
    for svc, ops in (("sharedCriteria", shared_ops), ("campaignCriteria", camp_ops)):
        for i in range(0, len(ops), 250):
            client.mutate(cid, svc, ops[i:i + 250], validate_only=True)
    for svc, ops in (("sharedCriteria", shared_ops), ("campaignCriteria", camp_ops)):
        for i in range(0, len(ops), 250):
            client.mutate(cid, svc, ops[i:i + 250], validate_only=False)
    print(f"APPLIED {len(shared_ops)} shared-list and {len(camp_ops)} campaign negatives. "
          f"Log them in docs/context/project-status.md.")


main()
