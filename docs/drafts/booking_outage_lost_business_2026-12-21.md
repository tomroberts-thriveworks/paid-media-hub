# Booking-flow outage: estimated lost Google Ads business (as of 2026-12-21 11:40am ET)

Outage window: campaigns paused 2026-12-17 9:43am ET -> still down. Brand re-enabled from Dec 18 (spending, 0 bookings).

## Baselines (all campaigns incl. brand; Bookings* = Event 1 + Event 4, API all_conversions)
- Weekday: Dec 7-11 (clean, pre goal bug) $50.6K/day, 192 bookings/day. Dec 16 (after tightening) $52.5K, 159.
- Weekend: Dec 12-13 $11.1K/day, 35 bookings/day.
- Intraday: ~22% of weekday spend / ~26% of bookings happen before 9:43am; ~38% / ~42% before 11:40am.
- Holiday factor (bookings vs early-Dec weekday, from Dec 2025): Dec 17 ~0.83, Dec 18-19 ~0.46, weekend ~0.73, Dec 22-23 ~0.3 (spend also cut then, so confounded).

## Estimate by day
| Day | Actual spend / bookings | Unspent spend | Lost bookings: no holiday adj (159-192/weekday) | Holiday-adjusted |
|---|---|---|---|---|
| Thu Dec 17 (from 9:43am) | $5.0K / 12 | $45.6K | 147-180 | ~133 |
| Fri Dec 18 | $1.6K (brand) / 0 | $49.0K | 159-192 | ~81 |
| Sat Dec 19 | $1.8K (brand) / 0 | $9.3K | 35 | ~26 |
| Sun Dec 20 | $2.3K (brand) / 0 | $8.8K | 35 | ~26 |
| Mon Dec 21 (to 11:40am) | $1.6K (brand) / 0 | $17.6K | 67-81 | ~34 |
| **Total** | **$12.3K / 12** | **~$130K** | **443-523** | **~300** |

Central estimate: ~375 lost Google Ads bookings (range ~300-520), ~$130K of planned spend not deployed.
Ongoing cost per additional day: weekday ~$50K spend, ~160-190 bookings (holiday-week realistic ~70-90); weekend day ~$11K, ~25-35 bookings.

## Caveats
- Google Ads-attributed bookings only; organic, direct and other channels also lost bookings and aren't counted.
- Holiday factor uses last year's pattern; last year's booking tracking differed, so only the ratios are used.
- Brand spent $7.3K Dec 18-21 with 0 recorded bookings.
