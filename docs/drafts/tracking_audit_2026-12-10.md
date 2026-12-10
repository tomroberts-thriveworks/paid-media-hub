# Paid search call-tracking audit — 2026-12-10

Sources: CallRail active-numbers export (2026-12-10), Google Ads API (campaigns, tracking templates, call assets),
`marketing_channel_mapping` > Paid Search Mapping + Online Channel Mapping tabs. Checklist: SOP "Paid search campaign
checklist (existing campaign)". Not checkable from here: CallRail workflow branches, live number-swap QA in a browser,
NICE-side routing.

Tracking template: account-level `utm_campaign={campaignid}` (+ campaign-level overrides on GA, VA, NC, PA that also add
`utm_campaignstate=XX`). Online Channel Mapping maps Google paid search by gclid/google at channel level — no per-campaign
row is needed there, so the per-campaign checks below are CallRail + Paid Search Mapping.

## 1. Live campaigns (23 with spend in the last 30 days)

Clean (pool + EXT exist, separate NICE numbers, sheet matches): PMAX Psychiatry, PMAX TalkTherapy V2, Region
PsychMedication LC, Geo Texas, BroadMatch Tier 3 Tier 4, Tier 1 TalkTherapy Phrase, ExactMatch Tier 3 Tier 4,
Geo Virginia (EXT program is named "BroadMatch_Tier 1_Virginia - EXT" but routes to the Geo Virginia EXT NICE number).

### Fix — affects attribution
| Campaign | 30d spend | Issue | Fix |
|---|---|---|---|
| Tier 1 TalkTherapy **Virtual** | $25.7K | CallRail pool landing param is `Virtual: utm_campaign=24470038992` — the "Virtual: " prefix never matches a URL, so the pool shows "No calls yet!". Website calls from Virtual aren't being tracked to Virtual. Pool also forwards to the EXT NICE number (855-973-7711) instead of its own (855-973-7227). | Edit landing param to `utm_campaign=24470038992`; forward to 855-973-7227. Re-do the TBDXYZ save quirk, then swap QA. |
| Tier 1 TalkTherapy **Broad** | $23.0K | Pool forwards to the EXT NICE number 855-973-7596; sheet says pool NICE is 855-973-6925. Pool and EXT calls are indistinguishable. | Forward pool to 855-973-6925. |
| PMAX TalkTherapy **Tier 3 Tier 4** | $47.5K | Paid Search Mapping row has the **B2B PMAX** numbers (855-208-5147 / 855-303-0178). Actual: pool → 855-302-8070, EXT → 855-302-8484. Calls likely mis-attributed to B2B. | Correct sheet H/I and J/K. |
| BroadMatch Tier 1 **Pennsylvania** | $23.9K | Paid Search Mapping row has no phone numbers at all. Pool is the state program "NB Search - PA" (utm_campaignstate=PA → 833-966-4283); EXT → 855-601-4004. | Add 833-966-4283 (pool) and 855-601-4004 (EXT) to the row. Check 833-966-4283 isn't still on the old Geo_Pennsylvania row (each number once). |
| **ExactMatch Tier 1** | $49.4K | EXT NICE 855-302-5446 missing from sheet (J/K blank). | Add to J/K. |
| **ExactMatch Tier 2** | $42.9K | EXT NICE 855-302-5627 missing from sheet. | Add to J/K. |
| ExactMatch Tier 1 **Psych** | $19.5K | EXT NICE 855-302-5651 missing from sheet. | Add to J/K. |
| ExactMatch Tier 2 **Psych** | $7.1K | EXT NICE 855-302-5652 missing from sheet. | Add to J/K. |
| BroadMatch **South Carolina** | $23.3K | EXT NICE 855-601-4208 missing from sheet; pool number is labeled "NB Search - T2" in the sheet. | Add EXT; fix the label. |
| BroadMatch Tier 1 **North Carolina** | $19.5K | Sheet J has 855-302-4488 (old NC_desktop pool); actual EXT routes to 855-601-3864. | Replace J/K. |
| Geo **Massachusetts** | $9.2K | Two CallRail pools both use `utm_campaign=12079161578`: "NB Search - MA" and "BroadMatch_Tier 1_ Massachusetts" (the paused BroadMatch MA campaign is 23608393847). Both forward to 833-966-4254, so no money is lost, but CallRail picks one arbitrarily. | Repoint the BroadMatch MA pool to 23608393847 (or retire it). |
| **Brand** National | $35.9K | No call asset in Google Ads. Sheet lists an EXT (833-966-4256 "BR - EXT") but there's no active CallRail EXT program for it. | Decide if Brand should have a call asset; if yes, build the EXT per SOP. |

### Hygiene
- Text messaging is **On** for the Florida, Georgia and Michigan EXT programs (SOP: off).
- GA and PA pools key on `utm_campaignstate=GA/PA`, not `utm_campaign=<id>`; VA's landing param is just `12169705175`. All work today, but they don't match the SOP standard, and the PA/GA pool would also catch any other campaign carrying that state param.
- Paid Search Mapping puts most pool NICE numbers in column F ("Catch All") rather than H/I as the SOP says; consistent, so I didn't flag it per row.

## 2. Paused campaigns with numbers still active in CallRail

Full list: `docs/drafts/paused_campaign_tracking_2026-12-10.csv` (45 paused campaigns with 12-month spend, bookings,
CPB, last spend date, CallRail pool/EXT status, mapping row).

- Most paused state campaigns still have their CallRail **pool** active and a Paid Search Mapping row, and several
  pools logged calls this week (returning visitors with an old utm_campaign session). They have **no EXT program**
  (no call asset), so a relaunch needs an EXT built — or reuse the current pattern.
- Ready to relaunch as-is (pool + EXT + sheet): New Jersey ($245 CPB), California ($294), South Carolina old Geo ($213),
  NC mobile ($231) / desktop ($260), BroadMatch B2B Focus ($259), PMAX B2B Focus ($324), the OFFHOURS campaigns
  ($490–$1,822 CPB — not worth it).
- Strong history but would need an EXT: Pennsylvania old Geo ($194, but replaced by BroadMatch PA), Mississippi ($191),
  Arkansas ($203), Delaware ($163, small), Tennessee ($217), Ohio ($220), Indiana ($222), New Mexico ($222), Oklahoma ($226),
  Connecticut ($235), Maryland ($235), Iowa ($238), Louisiana ($240).
- Note "Tier" = supply tier; many of these states are now served by the ExactMatch / BroadMatch Tier 2 and Tier 3 Tier 4
  campaigns, so relaunching a state campaign would overlap them.
- Cleanup candidates (active numbers, nothing to relaunch): "NB Search - MN" (`utm_campaign=notinuse`), "BR - LP (OLD)"
  (`TBDTBDUNUSEDTOLLFREE`), "BroadMatch_Tier 2 - EXT" (617-874-4741, not on any campaign), DemandGen pool ($10.8K CPB).

## 3. NICE number request — Tier 2 and Tier 3 Tier 4 TalkTherapy (draft)

See `docs/drafts/nice_ticket_tier2_tier34_2026-12-10.md`.
