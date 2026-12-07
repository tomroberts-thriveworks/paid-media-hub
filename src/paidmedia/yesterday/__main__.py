"""python -m paidmedia.yesterday [--date YYYY-MM-DD] [--complete 0.9] [--min-spend 50]

Morning check of the previous day (read-only). Bookings* = Event 1 + Event 4; CPB = spend / Bookings*.
Run after ~2pm ET. The upload script sends Event 4 once a day at 10:48am for the previous day,
and Event 1 at 10:48pm (bookings to ~5pm) and 10:48am (the rest); Google shows uploads ~3h later.
Before then the previous day is missing nearly all Event 4. The report shows the raw count, an estimate (raw / --complete), and
compares with the same day last week and the 7 days before (both final).
It also checks the offline upload log per source, so a missed upload isn't read as a bad day.
Writes data/yesterday/yesterday_<date>.csv.
"""
import argparse
import csv
import datetime as dt
import os
from collections import defaultdict
from zoneinfo import ZoneInfo

from ..google_ads.rest import AdsClient
from .check import COMPLETE, cpb, estimate, flags, upload_status

BOOKINGS = ("Event 1", "Event 4")


def money(x):
    return "-" if x is None else f"${x:,.0f}"


def main():
    p = argparse.ArgumentParser(prog="python -m paidmedia.yesterday")
    p.add_argument("--date", help="day to check (default: yesterday, Eastern time)")
    p.add_argument("--complete", type=float, default=COMPLETE,
                   help="share of the day's bookings assumed in (default 0.9)")
    p.add_argument("--min-spend", type=float, default=50, help="hide campaigns below this spend")
    a = p.parse_args()
    c = AdsClient()
    cid = c.customer_ids[0]
    tz = [r["customer"]["timeZone"] for r in c.search(cid, "SELECT customer.time_zone FROM customer")][0]
    day = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(ZoneInfo(tz)).date() - dt.timedelta(days=1)
    lw, start = day - dt.timedelta(days=7), day - dt.timedelta(days=7)
    end = day - dt.timedelta(days=1)   # prior 7 days: day-7 .. day-1 (all final by now)

    names, m = {}, defaultdict(lambda: [0.0, 0, 0.0])          # (campaign id, date) -> cost, clicks, bk
    w = f"segments.date BETWEEN '{start}' AND '{day}'"
    for r in c.search(cid, f"SELECT campaign.id, campaign.name, segments.date, metrics.cost_micros, metrics.clicks "
                           f"FROM campaign WHERE {w} AND metrics.cost_micros > 0"):
        k = (r["campaign"]["id"], r["segments"]["date"])
        names[k[0]] = r["campaign"]["name"]
        m[k][0] += int(r["metrics"].get("costMicros", 0)) / 1e6
        m[k][1] += int(r["metrics"].get("clicks", 0))
    acts = ",".join(f"'{b}'" for b in BOOKINGS)
    for r in c.search(cid, f"SELECT campaign.id, campaign.name, segments.date, segments.conversion_action_name, "
                           f"metrics.all_conversions FROM campaign WHERE {w} "
                           f"AND segments.conversion_action_name IN ({acts})"):
        k = (r["campaign"]["id"], r["segments"]["date"])
        names.setdefault(k[0], r["campaign"]["name"])
        m[k][2] += float(r["metrics"].get("allConversions", 0))

    summ = defaultdict(list)
    # Per upload source (API, web upload...). The per-conversion-action summary trails by ~a day.
    for r in c.search(cid, "SELECT offline_conversion_upload_client_summary.client, "
                           "offline_conversion_upload_client_summary.daily_summaries "
                           "FROM offline_conversion_upload_client_summary"):
        s = r["offlineConversionUploadClientSummary"]
        summ[s.get("client", "?").replace("GOOGLE_ADS_", "").replace("_", " ").lower()] += s.get("dailySummaries", [])
    uploads = upload_status(summ, str(day))

    def agg(ids, d0, d1):
        t = [0.0, 0, 0.0]
        for (i, d), v in m.items():
            if i in ids and str(d0) <= d <= str(d1):
                t = [t[0] + v[0], t[1] + v[1], t[2] + v[2]]
        return t

    allids = set(names)
    brand = {i for i in allids if "_BRD_" in names[i].upper()}
    groups = [("All", allids), ("Non-brand", allids - brand), ("Brand", brand)]
    y, l = agg(allids, day, day), agg(allids, lw, lw)
    print(f"Yesterday check: {day:%a %b %d, %Y} ({tz})")
    now = dt.datetime.now(ZoneInfo(tz))
    print(f"Bookings*: 'est' = raw / {a.complete}. The previous day's Event 4 is uploaded at 10:48am and shows "
          f"in Google ~3h later; run after ~2pm ET (now {now:%-I:%M%p}).")
    if day == now.date() - dt.timedelta(days=1) and now.hour < 14:
        print("  ! Before ~2pm ET: this morning's upload may not be in Google yet, so bookings read low.")
    for name, (ok, bad) in uploads.items():
        print(f"  Uploaded that day via {name}: {ok} rows (all conversion actions)" + (f", {bad} failed" if bad else ""))
    for warn in flags(y[2], l[2], uploads):
        print(f"  ! {warn}")

    print(f"\n{'':10}{'Spend':>10}{'Bk raw':>8}{'Bk est':>8}{'CPB est':>9} | {'Same day LW':>22} | {'Prior 7d avg/day':>24}")
    for g, ids in groups:
        Y, L, P = agg(ids, day, day), agg(ids, lw, lw), agg(ids, start, end)
        e = estimate(Y[2], a.complete)
        print(f"{g:10}{money(Y[0]):>10}{Y[2]:>8.1f}{e:>8.1f}{money(cpb(Y[0], e)):>9} | "
              f"{money(L[0]):>8} {L[2]:>5.1f}bk {money(cpb(L[0], L[2])):>6} | "
              f"{money(P[0] / 7):>8} {P[2] / 7:>5.1f}bk {money(cpb(P[0], P[2])):>8}")

    rows = []
    for i in allids:
        Y, P = agg({i}, day, day), agg({i}, start, end)
        e = estimate(Y[2], a.complete)
        rows.append([names[i], round(Y[0], 2), Y[1], round(Y[0] / Y[1], 2) if Y[1] else None, round(Y[2], 2),
                     round(e, 2), round(cpb(Y[0], e), 2) if e else None, round(P[0] / 7, 2), round(P[2] / 7, 2),
                     round(cpb(P[0], P[2]), 2) if P[2] else None])
    rows.sort(key=lambda r: -r[1])
    print(f"\n{'Campaign':46}{'Spend':>9}{'vs 7d':>7}{'CPC':>7}{'Bk est':>7}{'CPB est':>9}{'CPB 7d':>8}")
    for r in rows:
        if r[1] < a.min_spend:
            continue
        vs = f"{r[1] / r[7] - 1:+.0%}" if r[7] else "new"
        print(f"{r[0][:45]:46}{money(r[1]):>9}{vs:>7}{('$%.2f' % r[3]) if r[3] else '-':>7}{r[5]:>7.1f}"
              f"{money(r[6]):>9}{money(r[9]):>8}")
    print("CPB on one day is noisy for small campaigns; use it for big moves, not fine-tuning.")

    os.makedirs("data/yesterday", exist_ok=True)
    path = f"data/yesterday/yesterday_{day}.csv"
    with open(path, "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["campaign", "spend", "clicks", "cpc", "bookings_raw", "bookings_est", "cpb_est",
                     "prior7_spend_per_day", "prior7_bookings_per_day", "prior7_cpb"])
        wr.writerows(rows)
    print(f"\nCSV: {path}")


main()
