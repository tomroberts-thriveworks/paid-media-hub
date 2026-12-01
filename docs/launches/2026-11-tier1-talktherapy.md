# Tier 1 Talk Therapy launch: 3 campaigns (created 2026-11-17, PAUSED)
SOP: "SOP- Attribution for Online Channel Mapping and COE calls" > PAUSED SEARCH CAMPAIGN LAUNCH SOP.
Tracking: the account-level template sends `utm_campaign={campaignid}`, so the CallRail landing parameter for each pool is `utm_campaign=<Campaign ID>`.

| Campaign | Campaign ID | CallRail landing param | Pool / NICE name | Call asset name |
|---|---|---|---|---|
| GGL_NBD_GSE_Tier 1_TalkTherapy_Phrase | 24470038974 | utm_campaign=24470038974 | Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Phrase | Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Phrase - EXT |
| GGL_NBD_GSE_Tier 1_TalkTherapy_Broad | 24470038980 | utm_campaign=24470038980 | Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Broad | Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Broad - EXT |
| GGL_NBD_GSE_Tier 1_TalkTherapy_Virtual | 24470038992 | utm_campaign=24470038992 | Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Virtual | Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Virtual - EXT |

## NICE numbers (received 2026-11-20)
Confirmed 2026-11-20: "1" = pool number (CallRail pool and workflow branch forward here), "2" = call-asset number (the " - EXT" CallRail number forwards here).

| Campaign | NICE 1 (pool) | NICE 2 (call asset / EXT) |
|---|---|---|
| GGL_NBD_GSE_Tier 1_TalkTherapy_Phrase | 855-973-6600 | 855-973-7422 |
| GGL_NBD_GSE_Tier 1_TalkTherapy_Broad | 855-973-6925 | 855-973-7596 |
| GGL_NBD_GSE_Tier 1_TalkTherapy_Virtual | 855-973-7227 | 855-973-7711 |

## Built (via API)
- All 3: Search only (no partners/display), English, 9 TT Tier 1 states (FL GA MA NC NJ PA SC TX VA) on Presence, ad schedule copied from ExactMatch_Tier 1 (M-F 8-23, Sa-Su 8-18), the same 12 shared negative lists as ExactMatch_Tier 1, Maximize Conversions with no target.
- Phrase / Broad: account-level goals (same as ExactMatch_Tier 1); "All Locations Practices" location group attached.
- Virtual: campaign goal "CG: Event 1 & Event 4"; no location group; account-level Business Profile locations excluded (LOCATION_SYNC). The account-level "All Locations Practices" static group can't be excluded via API. Check location-asset impressions after launch.
- Placeholder budgets: Phrase $150/day, Broad $1,500/day, Virtual $300/day.

## Still to do in Google Ads
- [ ] Keywords + ad groups (draft: Phrase 27 city ad groups / 121 kws; Broad 16 ad groups / 157 kws). Virtual keyword set TBD.
- [ ] City-name negatives on Broad
- [ ] RSAs per ad group (Virtual: virtual-only copy + online counseling LP)
- [ ] Campaign assets: image + logo (ExactMatch_Tier 1 has 16 images + logo), sitelinks/callouts come from account level
- [x] (2026-11-30) Call asset per campaign = the CallRail "- EXT" number above (same settings as ExactMatch_Tier 1: US, call conversion action 6794623911, resource-level reporting); verified ENABLED on all 3
- [ ] Final budgets / tCPA; observation audiences (ExactMatch_Tier 1 has 18) if wanted

## SOP checklist (per campaign x3)
- [x] (2026-11-17) Step 2: NICE ticket for 2 numbers per campaign (pool + call asset) = 6 total. Path: Request a Service > WFM Request/Issues > Nice New Phone Number. G-chat Carlos Cardona.
- [x] (2026-11-20) Marketing Channel tab: 6 rows added at rows 2706-2711 (point_of_contact = name above, state = Other, Paid Search (Nonbrand) (Search)); D resolves to "Paid Search", E = 1
- [x] (2026-11-20) Step 3: CallRail pool, 804 for all 3, names GGL_NBD_GSE_Tier 1_TalkTherapy_<Phrase|Broad|Virtual> (On my website > Google Ad Pool > Landing page param above), 804 area code, forward to NICE pool number (or 855-204-2767 until ready), recording ON, delete auto-text, opt out of message routing, then turn texting OFF
- [x] (2026-11-20) CallRail support ticket: New Swap Target Bulk Request listing all 3 pools (one ticket). Waiting on CallRail.
- [?] (Tom: "CallRail finalized" 2026-11-30; confirm each item) After CallRail closes ticket: set forward-to NICE number; "TBDXYZ" landing-param reset trick; QA in a fresh browser with ?utm_campaign=<ID>
- [x] (2026-11-30) CallRail call asset numbers (Somewhere else > Google Ads Assets, 804):
  - GGL_NBD_GSE_Tier 1_TalkTherapy_Phrase - EXT: 804-373-2461 -> 855-973-7422
  - GGL_NBD_GSE_Tier 1_TalkTherapy_Broad - EXT: 804-373-4902 -> 855-973-7596
  - GGL_NBD_GSE_Tier 1_TalkTherapy_Virtual - EXT: 804-696-5489 -> 855-973-7711
- [x] Online Channel Mapping tab: not needed. No Google campaign has its own row; paid search maps through the generic "Paid Search (Nonbrand) (Search)" row (checked 2026-11-30)
- [x] (2026-11-30) Step 6: Paid Search Mapping tab (marketing_channel_mapping): rows 47-49 under ExactMatch_Tier 1; F = NICE 1 (pool), J = NICE 2 (EXT), names in G/K, State = National
- [ ] Step 7: CallRail Workflow branch: Landing contains utm_campaign ID > Dial NICE pool number (not EXT)
- [ ] Enable campaigns; pause ExactMatch_Tier 1 ~2 weeks later

## SOP audit (2026-11-30)
Verified:
- Campaigns paused; names/IDs as above; Search only; Presence; 9 states; schedule; 12 shared negative lists; AI Max off; no campaign-level tracking template (account template sends utm_campaign={campaignid} + gclid).
- Marketing Channel tab: all 6 rows present (now rows 2711-2716; rows were inserted above since Nov 20), D = Paid Search, E = 1.
- Paid Search Mapping: rows 47-49; each of the 6 NICE numbers appears only once in F-M.
- Call assets: 3 CallRail EXT numbers attached and enabled.
- Phrase/Broad: "All Locations Practices (Update EVERY Launch)" location group attached. Virtual: account Business Profile locations excluded.
Not verifiable from here (Tom to confirm): CallRail post-ticket steps (forward-to NICE, TBDXYZ reset, QA swap with ?utm_campaign=<ID>), CallRail workflow branch (Step 7), NICE numbers ringing to main IVR 10597447 MainEntry_PROD (NICE Numbers log last updated Oct 21, before these numbers).
Gaps:
- No ad groups, keywords or ads yet.
- No campaign images/logo (ExactMatch_Tier 1 has 16 images + logo; account has logo, 20 sitelinks, 13 callouts, 2 snippets).
- Phrase/Broad bid on account-level goals (calls/directions, like ExactMatch_Tier 1); Virtual on CG: Event 1 & Event 4. Decide before launch.
- Location group name says "Update EVERY Launch": check it includes all current offices.

## Build (2026-11-30, via API, campaigns PAUSED)
Structure = "tight" themed groups: EM | (exact, top keywords) + PH | (phrase) or BR | (broad) twins.
- Phrase (24470038974): 45 city pairs "EM/PH | Loc: City, ST" (PH = all 416 drafted phrase kws, EM = top 3 by 90d clicks), 17 theme pairs "EM/PH | <theme>" (same themes as Broad, phrase), 6 "PH | Ins - <carrier>" groups PAUSED (108 kws) until the coverage list. 130 RSAs: one city template per city (Therapists in / Counseling in {City}, Providers Across {ST}, city page URL; Augusta -> /find-counselor/, no city page) and theme ads copied from ExactMatch_Tier 1.
- Broad (24470038980): 17 theme pairs "EM/BR | <theme>" (88 broad kws, 34 exact). 45 campaign-level phrase city negatives (from the draft's "Broad city negatives" tab). No geo or insurance groups.
- Virtual (24470038992): exact only for now (Tom 2026-11-30: test exact, branch into phrase later; overlap with Broad is OK). 17 theme groups (top 3 keywords each) + "EM | Virtual & Online" (24 online/virtual/telehealth kws, /online-counseling/). Same 9 states, 138 office cities excluded as locations. Ad copy = theme ads minus in-person/near-you lines.
- Conversion goal: all 3 on "CG: Event 1 & Event 4" (Phrase/Broad changed from account-level goals).
- Negative funneling: configured in src/paidmedia/negatives/themes.py (T1_TIERS: city > insurance > virtual > christian > lgbtq > anger > addiction > grief > emdr > cbt > trauma > anx/dep > child > teen > family > couples > psychologist > mental health > therapist > counseling). 8,113 ad-group negatives (Phrase 6,869, Broad 1,244) exceed the API's daily Explorer limit -> Google Ads Editor import file data/negatives/editor_import_2026-11-30.csv.

## Changes after build (2026-11-30)
- Removed the 45 "EM | Loc" exact city groups (Tom: ad-group CPA targets would spread too thin); each city is one "PH | Loc" group.
- Enabled the 5 carriers Tom cleared for all states: Aetna, Cigna, Humana, UnitedHealthcare & Optum, Blue Cross Blue Shield. "PH | Ins - BCBS regional plans" stays PAUSED (state-specific plans).
- Negatives file regenerated: 6,979 rows (Phrase 5,591 + Broad 1,244 funneling/twins + 144 insurance negatives from the draft's "Insurance negatives" tab on the 6 Ins groups).
- Location assets: account-level Business Profile locations (1,842 synced) apply to every campaign unless a campaign attaches a location group. Phrase and Broad use "All Locations Practices (Update EVERY Launch)" (325), same as ExactMatch_Tier 1; Virtual excludes them. Other groups exist: Tier 1 locations (81), Tier 1 & 2 (235), Tier 2 (171), Do Not Spend (66).

## Before enabling (2026-12-01)
- [x] (2026-12-01) Negatives imported via Editor by Tom; verified Phrase 5,735 / Broad 1,244 ad-group negatives, script dry run = 0 missing
- [x] (2026-12-01) All keywords approved; ads approved except Addiction ads = approved (limited), ADDICTION_SERVICES, same as ExactMatch_Tier 1
- [x] (2026-12-01) 16 images + logo linked from ExactMatch_Tier 1 on all 3
- [ ] CallRail confirmations (forward-to, TBDXYZ reset, QA swap, workflow branch) and NICE -> main IVR
- [ ] Decide overlap with ExactMatch_Tier 1 / Geo / BroadMatch campaigns
- [ ] Budgets (placeholders: Phrase $150, Broad $1,500, Virtual $300)

## Launch (2026-12-01, via API, Tom approved)
- Budgets set to $400/day each; all 3 campaigns ENABLED, serving status SERVING / ELIGIBLE (only reason: Addiction ads limited by policy).
- CallRail tested by Tom 2026-12-01: OK. NICE -> main IVR confirmation from Carlos still open.
- ExactMatch_Tier 1: paused all 31 enabled "EM | Loc:" ad groups (Nov spend $4,046). 24 have a matching Phrase city group; 7 do not: Bethlehem PA ($61), Fort Lauderdale FL ($69), Cypress TX ($24), Toms River NJ ($70), Not a TW City ($30) - partly covered by Phrase/Broad/Virtual theme groups; Grand Rapids MI ($122) and Joliet IL ($112) are outside the 9 states (Grand Rapids has PH | Loc in Geo_Michigan). 21 ExactMatch_Tier 1 ad groups (service/specialty/payer) still enabled.
- Watch: Phrase city groups pick up the city traffic; ExactMatch_Tier 1 service groups vs Phrase/Broad theme groups (same keywords) - decide in ~1 week.

## Day-1 fix (2026-12-02)
- Bidding goal bug: the custom goal "CG: Event 1 & Event 4" was attached, but the 5 account-default goal categories (PHONE_CALL_LEAD website/call-from-ads, BOOK_APPOINTMENT, CONTACT, QUALIFIED_LEAD) were still biddable on all 3 campaigns, so calls counted as conversions (Virtual's 3 "conversions" on day 1 were calls). Region/Michigan have none biddable. Set biddable=false on all 15 (via API, Tom flagged). Lesson: when switching a campaign to a custom goal via API, also turn off its campaign_conversion_goal rows.
- Day 1 to midday: Phrase $391 / 39 clicks ($10.03 CPC), Broad $343 / 46 ($7.46), Virtual $337 / 22 ($15.30). Worst clicks: "telehealth therapist" [exact] $147, "accept humana" [phrase] $118, "therapist" [exact] $78, "online therapy for teens" [exact] $66.
- 2026-12-02 (Tom): target CPA $250 set on all 3 (Maximize conversions, campaign level). Rationale: the Event 1 + Event 4 goal already has account-wide data. Watch CPCs and spend over the next 2-3 days.
