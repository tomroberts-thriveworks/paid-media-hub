# PMax vs distance to offices — case for Virtual PMax (2026-12-10)

Source: Google Ads distance_view (distance from the user to the nearest location asset), Sep 11 - Dec 9, 2026.
Bookings* = Event 1 + Event 4 (all three PMax campaigns bid on that goal, so goal conversions = bookings).
Bands are differences of Google's cumulative buckets.

| Campaign | 90d spend | CPB | <5 mi | 5-10 | 10-15 | 15-25 | 25-40 | 40+ |
|---|---|---|---|---|---|---|---|---|
| PMax Psychiatry | $560K | $255 | 43% | 29% | 12% | 9% | 5% | 2% |
| PMax TalkTherapy V2 | $233K | $231 | 43% | 30% | 13% | 8% | 4% | 2% |
| PMax TalkTherapy T3T4 | $117K | $258 | 35% | 30% | 13% | 15% | 4% | 2% |

CPB by band (Psychiatry / TalkTherapy V2 / T3T4):
- <5 mi: $252 / $218 / $296; 5-10: $268 / $241 / $261; 10-15: $256 / $238 / $218;
  15-25: $259 / $254 / $236; 25-40: $215 / $231 / $237; 40+: $230 / $277 / $186.

CPC by band falls with distance: Psychiatry $3.95 (<5 mi) -> $2.60 (15-25) -> $2.14 (25-40);
TalkTherapy V2 $2.72 -> $1.68 -> $1.32.

## Read
- 72-86% of PMax spend lands within 15 miles of an office, because every PMax campaign has location assets and Google
  bids up where conversion rates are highest.
- Bookings away from offices cost the same or less (CPB flat to lower past 15 miles), and clicks are 35-50% cheaper.
  Far-from-office demand is under-served, not unprofitable.
- Psychiatry is the strongest candidate: largest budget, medication management is mostly telehealth, and 84% of its spend
  is within 15 miles.
- Caveat: the far bands are small (8-21% of spend), so their CPBs rest on fewer bookings, and some far bookings may be
  virtual-visit clients reached by the in-person campaigns anyway. A separate campaign is the clean test.

## Proposed test (not built)
- GGL_NBD_PMAX_Psychiatry_Virtual and GGL_NBD_PMAX_TalkTherapy_Virtual: no location assets, virtual/telehealth creative and
  landing pages, excluding the same office-area locations Tier 1 Virtual uses (138 negative locations), same states as
  the in-person PMax.
- Judge on CPB vs the in-person PMax and on whether the in-person PMax spend/bookings drop (cannibalization).
- Tier 1 Virtual (Search, same design) is at $2,097 CPB after 9 days, but its CallRail pool wasn't tracking website calls
  until today's fix, so it isn't a fair read yet.
- Needs 4 NICE numbers (pool + EXT each), listed as optional in the NICE ticket draft.
