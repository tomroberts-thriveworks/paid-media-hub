# PMax search term deep dive (2026-12-03)

Read-only. No account changes. Window: Sep 3 - Dec 2, 2026 (90d), checked against the last 30d (Nov 3 - Dec 2).
Bookings* = Event 1 + Event 4 (all_conversions by action). Terms already blocked by current negatives are excluded from the candidate analysis.

## Setup
| Campaign | 90d spend | Bookings* | CPB | tCPA (Max conv) | States |
|---|---|---|---|---|---|
| GGL_NBD_PMAX_Psychiatry | $564k | 2,217 | $255 | $250 | CO, DC, FL, MI, NC, OH, PA, SC, TX, VA |
| GGL_NBD_PMAX_TalkTherapy V2 | $228k | 991 | $231 | $210 | CT, FL, GA, NJ, NC, SC, TX, VA |
| GGL_NBD_PMAX_TalkTherapy Tier 3 Tier 4 | $106k | 402 | $263 | $250 | AL, DC, IN, MS, MO |

- All three bid on the custom goal "CG: Event 1 & Event 4", so the bidder already optimizes toward Bookings*, not proxy conversions.
- 98% of PMax spend is on Search (Maps ~1.5%, YouTube ~0.2%).
- **Only ~50% of spend and Bookings* show up in the search term report** (same ratio in all 3 campaigns). Google hides the rest (low-volume terms). Everything below covers the visible half. Phrase/broad negatives also apply to the hidden half.
- Psych PMax spend fell sharply: $564k/90d but $137k in the last 30d.

## Finding 1: the query mix is flat; negatives are a small lever
- About 40k distinct paid terms in Psych PMax, 26k in TT V2, 13k in T3T4. Half of visible spend is spread over 1,900 / 1,100 / 550 terms.
- CPB by theme sits within ±20% of the campaign average for almost every theme: psychiatry, therapy, other-practice names, near me, couples, trauma, faith-based, insurance, drug names, Spanish.
- N-gram test (1-3 word phrases, Poisson vs campaign CPB): only 6 phrases in Psych and 3 in TT are significantly worse at p<0.05. Most watch-list items are city names (a geo question, and CPB is flat by city, see the Nov 17 analysis).
- Explanation: with Bookings*-based tCPA, the bidder already bids down queries that book poorly. CPB lands near the tCPA target whatever the query mix.
- All the clear junk combined (generic "mental health" exacts plus informational phrases) is $7.7k/90d of $452k visible (1.7%), at a $664 CPB. Removing it improves PMax CPB by ~1%.

## Finding 2: therapy-only queries in Psych PMax (the biggest PMax query lever)
- Therapy-only terms (therapy/counseling words, no psych words) = 24% of Psych PMax visible spend: $70k/90d at $268 CPB vs $245 for the rest; last 30d $16.4k at $296 vs $267.
- TT campaigns book the same therapy themes at ~$221-230 (TT V2 therapy terms $221; non-brand Search $216 on overlapping therapy terms).
- Psych PMax bids at $250 tCPA vs TT V2 at $210, so in the 5 shared states (FL, NC, SC, TX, VA) it can outbid the therapy campaign for therapy queries.
- The Psych Universal Negative list already blocks `therapy near me`, `therapist near me` and `psychologist` (phrase; those terms stopped spending in late Oct). Negatives don't match close variants, so `psychologists near me`, `psychology near me`, `trauma therapist near me`, `couples counseling`, `counseling near me`, etc. still serve.
- Proposed phrase negatives on Psych PMax only (e.g. add to "Therapy Terms | Exclude Psych-only Campaigns", currently 8 terms): `therapist`, `therapy`, `counseling`, `counselor`, `couples`, `marriage`, `marital`, `relationship`, `psychologists`, `psychology`, `psychotherapy`.
  - Visible 90d effect: blocks $70k / 262 Bookings* of therapy-only intent, plus $3.3k / 14.5 Bookings* of psych-intent collateral (e.g. "psychiatry and counseling"), which books well ($227).
  - This is routing, not waste: ~87 Bookings*/month are real. The gain depends on TT campaigns picking these queries up at ~$225. CO, MI, OH, PA, DC have no TT PMax, only TT Search where it runs.
  - Run as a test: before/after on Psych PMax CPB and spend, TT V2 / T3T4 / TT Search impression share and Bookings* on therapy queries, and total non-brand Bookings* and CPB in the 5 shared states vs the rest.
- Open: do therapy bookings from Psych PMax count toward psych goals anywhere? Psych landing pages for therapy searchers may also hurt show rate.

## Finding 3: PMax vs Search on the same query
- 42-48% of visible PMax spend is on terms that Search also bought. Overall CPB on those terms is the same ($239 PMax vs $241 Search for Psych; $232 vs $229 for TT).
- On Search-heavy head terms (>= $300 Search spend in 90d), PMax pays 40-75% higher CPC (e.g. "therapy near me" $7.95 vs $4.23; "couples therapy near me" $7.22 vs $4.86). It converts better, so CPB is only ~10-15% worse, on ~$31k/90d. Some head terms are PMax's best ("therapy near me" in TT V2: $108 CPB).
- Not worth a blanket exact-negative push. If tested, pick single terms where PMax is clearly worse with volume (e.g. TT PMax `therapist near me` $439/1.0 vs Search $159 CPB; `couples counseling near me` $428/1.0 vs Search $204).

## Low-risk hygiene list (all 3 PMax, $7.7k/90d, 11.6 Bookings*, $664 CPB)
- Exact: `mental health`, `mental health near me`, `mental health services`, `mental health services near me`, `mental health clinic`, `mental health clinic near me`, `mental health facilities near me`, `behavioral health`, `behavioral health near me`, `behavioral health services near me`.
- Phrase: `what is`, `how to`, `symptoms of`, `signs of`, `stages of grief`, `vs`, `definition`, `meaning`, `quiz`. (`what is` stays PMax-only: it blocks booking terms in Search, per Nov 13.)
- Watch (suggestive but noisy, p 0.02-0.06): Psych `today` ($1.0k, 0 Bookings*), `best psychiatrist` ($1.1k, 1), `pllc` ($2.7k, $500 CPB), `family counseling` ($1.0k, 0.5, covered by set A); TT V2 `counselors` ($2.6k, $459 CPB, mostly `counselors near me` $813/1.0).
- Keep: bare drug names (Psych $3.3k at $193 CPB), other-practice / competitor names (book at par overall), Spanish terms ($169 CPB in Psych).

## What moves PMax CPB more than query negatives
- tCPA targets: CPB tracks the target (TT V2 runs $231 vs a $210 target). Lowering a target trades volume for CPB more directly than negatives do.
- Cross-campaign routing (Finding 2).
- Conversion rate: landing page and asset fit (e.g. therapy searchers landing on psych pages).

## Method notes
- Negatives were matched without close variants: exact = equal; phrase = contiguous words; broad = all words present. Covers the 14 shared lists plus campaign-level negatives attached to the 3 campaigns.
- Scripts and raw pulls are in the session scratchpad, not the repo. API ops used: ~20 searchStream calls.
