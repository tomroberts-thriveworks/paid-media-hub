# Project status and decisions
- Owner/user: Tom Roberts, Sr. Growth Marketing Manager, paid media. ~95% of use is Tom's; needs management + reporting access.
- Order: Google Ads first, then Microsoft Ads, then Meta Ads.
- **Decision (2026-11-09): audit first, no dashboard yet.** Read-only API pulls -> local files -> written findings. Dashboard only if something earns recurring use.
- Google Cloud: Google Ads API enabled; OAuth client (Desktop app) created. Client secret/refresh token/developer token are NOT in chat or repo; generate and store in local .env on the company laptop.
- Developer token: Explorer access GRANTED (~2,880 ops/day cap, verify); Basic access applied for, pending. Plan around the cap: wide search_stream queries, cache locally.
- Currently on a personal browser/device; company laptop arrives later this week. Everything portable via git + .env.example + SETUP.md. Hold credentials and real data pulls until the laptop.
- Never store PHI/client-level data; aggregate ad data only.
- Next: update naming parser for real names; account-map audit; conversion setup audit; refresh-token helper script (for laptop).

## Cloud API setup (2026-11-09)
- Running the audit in the cloud session (user decision), not waiting for laptop.
- Network secrets: googleads.googleapis.com -> `developer-token` header; oauth2.googleapis.com -> Basic auth with the **Web application** OAuth client (Desktop client's secret was exposed in a screenshot; that client is to be deleted).
- Env vars: GOOGLE_ADS_REFRESH_TOKEN (from OAuth Playground, own credentials), GOOGLE_ADS_LOGIN_CUSTOMER_ID, GOOGLE_ADS_CUSTOMER_IDS.
- Allowed domains: googleads.googleapis.com, oauth2.googleapis.com.
- Next: `PYTHONPATH=src python -m paidmedia.audit check`, then pull campaigns + conversion_actions, fix first-run issues, full pull, then deep structure review (user's first priority).
- When moving to the laptop: revoke this refresh token, create a new one there.

## Negative keyword decisions
- **2026-11-13: Tom is creating a new shared negative keyword list, applied to all campaigns, starting with `kid`/`kids` and `sex`.**
  Basis: 30-day search term review (Oct 14 - Nov 12, 2026, PMax + Search; account CPB $222):
  - `kids` (broad): ~1,600 terms, ~$4.2k, 6.5 Bookings* (~$644 CPB), ~92% Search. `kid`: ~$120, 0 Bookings*.
  - `sex` (broad): ~1,700 terms, ~$2.4k, 3.5 Bookings* (~$690 CPB). Booked terms were real sex-therapy intent ("sex therapist michigan", "christian sex therapist").
  - Broad `sex` also blocks "same sex couples/marriage counseling" and "sex abuse therapist" (~$90/30d). Small spend, but these are real services; phrase negatives (`sex therapist`, `sex therapy`, `sex addiction`, `sex counseling`) would spare them.
  - Not covered by `kids`: child / children / teen / pediatric terms (~$15k/30d, CPB ~$316). Still undecided.
- List created 2026-11-13: "All campaigns (potential future test)" (shared set 12312649365), attached to 89/90 campaigns (all except 1 paused Demand Gen). Members: broad `sex`, `kid`, `kids` (added by Tom); phrase `sex therapist`, `sex therapists`, `sex therapy`, `sex addiction`, `sex counseling` (added via API). The phrase ones are redundant while broad `sex` stays.
- **Revisit later (test, don't just leave excluded):** both themes had some real demand and bookings, just at 2-3x CPB. Possible tests: a dedicated child/teen or sex-therapy campaign with its own landing page, budget cap and tCPA; or re-open in states with child/sex-therapy clinician supply. Check first: minimum client age and which clinicians offer sex therapy.
- Other candidates from the same review, not yet actioned: medication-lookup phrases (`side effects`, `vs`, `uses`, `used for`, `what are`, `stages of grief`, autism levels, etc.); `what is` (PMax only; it blocks booking Search terms); competitor names leaking into PMax (blue umbrella psychiatry, emerald psychiatry). Keep bare drug names: they booked at a ~$156 CPB in PMax.
- Account facts: the ACCOUNT_LEVEL negative list is empty; the "| Exclude Everywhere" shared lists are what's attached to all PMax + Search campaigns. "GGL_NBD_PMAX_TalkTherapy | Universal Keyword Negative" (756 terms, includes phrase `therapy`/`therapist`) is attached to nothing; don't attach it as is.

## API access in the cloud session (2026-11-13)
- The proxy breaks the `Authorization` header to googleads.googleapis.com. What works: POST oauth2.googleapis.com/token with only grant_type=refresh_token + refresh token (proxy adds client auth), then call v23 `googleAds:search` with `?access_token=` plus the `login-customer-id` header. The repo client (`src/paidmedia/google_ads/rest.py`) does this in cloud mode since 2026-11-24 (no GOOGLE_ADS_DEVELOPER_TOKEN set); tested with `python -m paidmedia.audit check`.

## Brand restructure (2026-11-13)
- Tom moved `thriveworks` [exact] into its own ad group "Brand - Thrivewors Keyword" (GGL_BRD_GSE_National; 1 keyword, 1 RSA enabled + approved). At check time, `thriveworks` [exact] was still ENABLED in "Brand - Thriveworks EM" too (duplicate).
- Holding for now: splitting `thriveworks counseling` and the misspellings (thrivework / thrive work) into their own groups; moving the ambiguous `thrive …` keywords (~$17k/30d, mostly non-brand or other-practice traffic) out of brand.

## GGL_NBD_GSE_ExactMatch_Tier 1 target raise (2026-11-13)
- Tom plans to take it off portfolio "TW Non-brand | EM Tier 1 Only | tCPA | Account Goals" (only campaign in that portfolio; tCPA $36) and raise the target.
- Baseline, Oct 14 - Nov 12: $44.3k spend; bids on account-level goals (1,008 conv: 796 CallRail local click-to-calls, 145 phone calls, 66 Event 1) = $44 per bidding conversion, already above the $36 target. Bookings* 224 (E1 66 / E4 158) -> CPB $198 vs $265 for all non-brand Search; Event 1-only CPB $672, also among the best. Search IS 16%, 84% lost to rank, 0% to budget ($4,800/day budget).
- Same setup on GGL_NBD_GSE_ExactMatch_Tier 1_PsychMedication (portfolio tCPA $38, CPB $205).
- Judge the change on Bookings* CPB, not the campaign's own CPA.

## Sheet vs account location audit (2026-11-16)
TT/NP Spending Recos tabs are meant to track what's on/off by state. Checked against enabled Google campaigns with spend (Nov 9-15):
- **Targeting matches the sheet** for TT broad, TT PMax, TT exact, brand (27 states), NP broad, NP PMax and NP exact (T1/T2). 0 state-level mismatches.
- **Mismatch: Demand Gen.** The sheet says TalkTherapy Demand Gen is ON for NC, SC, VA; the only Demand Gen campaign is paused.
- **Out-of-state serving:** $70k of $776k (9%), Oct 17-Nov 15, came from users outside the campaign's target states, at $313 CPB vs $230 in-state. Mostly from 5 campaigns set to "Presence or interest" (BroadMatch T3T4, SC, NC, PA; PMax TalkTherapy V2 and T3T4); the rest use "Presence". Biggest out-of-state users: TN, NM, MD, AL, OH (sheet off or paused for most channels). Recommend switching those to Presence.
- Not checked: Bing, Meta, ChatGPT, ZocDoc columns (no API access yet).
- **2026-11-16: switched 6 campaigns from "Presence or interest" to "Presence"** via API (Tom approved): BroadMatch_Tier 3 Tier 4, BroadMatch_South Carolina, BroadMatch_Tier 1_Pennsylvania, BroadMatch_Tier 1_North Carolina, PMAX_TalkTherapy V2, PMAX_TalkTherapy Tier 3 Tier 4. All enabled campaigns are now Presence. Change history (Oct 18-Nov 16) showed no location-target edits in these campaigns, so the out-of-state baseline wasn't caused by old targeting. Baseline: $70k/30d out-of-state at $313 CPB. Re-check ~Nov 30: out-of-state share, total Bookings*, CPB.

## Tier 1 rebuild (decided 2026-11-17)
- Two new campaigns, one match type each: `GGL_NBD_GSE_Tier 1_TalkTherapy_Phrase` (city/location keywords) and `GGL_NBD_GSE_Tier 1_TalkTherapy_Broad` (service/specialty keywords). They sit alongside the state-only campaigns (Geo_ / BroadMatch_), which stay for volume.
- States = TT Tier 1 per the spend calculator: FL, GA, MA, NC, NJ, PA, SC, TX, VA (drops IL, MI vs ExactMatch_Tier 1).
- Each campaign needs the full Paid Search Campaign Launch SOP (2 NICE numbers, CallRail pool + EXT, swap ticket, mapping sheets, workflow keyed on campaign ID, since utm_campaign={campaignid}).
- Draft keywords from ExactMatch_Tier 1 history: Phrase 27 city ad groups / 121 kws; Broad 16 ad groups / 157 kws (keep rule: >=1,000 impr or >=3 Bookings* in 90d). 12 kids/sex keywords dropped (blocked by the "All campaigns" negative list).
- Routing: add Phrase campaign city names as negatives on the Broad campaign (and consider on state campaigns), otherwise broad keywords compete for city searches.

## Region PsychMedication changes (2026-11-23)
- Region's role (per Tom's team): broad + phrase layer for any state with at least 3 psychiatry providers; EM Tier 1 Psych = exact match for the highest-supply psych states.
- **2026-11-23, via API (Tom approved):** AI Max turned OFF on GGL_NBD_GSE_Region_PsychMedication_LC (PMax expected to pick up the expansion traffic). Added states FL, NC, NM, DE, IN, LA, ID, OK (open psychiatry capacity per NP utilization). Region now targets 22 states; CO, OH, OR are still excluded (reason unknown, left as is).
- Baseline before the change (Aug 19 - Nov 22): AI Max-matched terms in Region $6.8k at $236 CPB vs $250 for keyword-matched terms. Re-check ~Dec 7: Region spend mix by state, CPB, and whether PMax psych volume rose.
- California held: the paused GGL_NBD_GSE_Psych_GEO_California ($1,000/day budget) should be audited and relaunched instead.
- Psychologist keywords always belong in therapy campaigns, not psychiatry (Tom, 2026-11-23).
- Drafts (not built): psych EM catch-all breakout and Region city phrase ad groups (34 cities, 204 phrase keywords), Google Sheet "Psych Exact Match (T1 and T2) ad group breakout draft".

## California psych relaunch prep (2026-11-23)
- GGL_NBD_GSE_Psych_GEO_California (ID 22470345054) last ran Oct 15, 2025. Jul-Oct 2025 (after Event 4 tracking started): $10.3k, 63 Bookings*, ~$163 CPB. Audit: Google Sheet "CA Psych relaunch audit (GGL_NBD_GSE_Psych_GEO_California)".
- **2026-11-23, via API (Tom approved), campaign still PAUSED:** budget $1,000 -> $300/day; bidding Target ROAS portfolio "TW Non-Brand California Psych" (1.1) -> Maximize conversions; campaign goal set to "CG: Event 1 & Event 4"; ad-group tROAS (payer groups) and $110 tCPA (Service - Psychiatry) cleared; Service - Child/Psychiatry enabled; 41 keywords paused (psychologist/therapy intent, plus "psychiatrist near me accepting new patients" and "psychiatrist for teens near me" broad); "psychiatrist newport news" removed; 12 phrase negatives (kaiser, medi cal, medi-cal, molina, psicologo/psicólogo(s), psychologist, psychology, therapist, counseling); 35 ads moved from /book-online/ and /psychiatry/ to /find-help/psychiatry-care/ (insurance-page ads unchanged); 16 office-city ad groups "Loc - {City}, CA" with 6 phrase keywords each (HEALTH_IN_PERSONALIZED_ADS exemption requested) and one RSA copied from Service - Psychiatry.
- Before enabling: CA call center hours (schedule is in ET, runs ~5am-5pm PT weekdays), Carelon/Lucet CA network, CA min patient age, ad copy fixes + in-network plan count, call asset 855-470-2956 / NICE / CallRail / channel mapping, psych sitelinks, which CA offices have psychiatry providers.
- **2026-11-23 (later), via API (Tom approved): ENABLED** (serving, learning). Also paused Payers - Carelon and Payers - Lucet; fixed RSA headlines in 15 ads ("Psychiatry & Psychiatry", "Find an Carelon/Medicare", "Psychiatrists Who Accepts UHC"; "360+/585+ Plans In-Network" -> "Most Insurance Accepted"). Kept: ET ad schedule (Tom OK'd), all phone numbers as-is, paused campaign sitelinks. Open: CA minimum patient age (Child group enabled); which CA offices have psychiatry providers (city groups left on; psych is mostly online).
- **2026-11-24, via API (Tom asked):** day 1 (Nov 23) spent $439, 18 clicks, $24.40 avg CPC, 0 Bookings*. Added a $10 CPC cap: new portfolio "TW Non-Brand CA Psych | Max Conv | $10 CPC cap" (Maximize conversions, cpc_bid_ceiling $10), campaign moved onto it. Paused 56 of 69 Service - Psychiatry keywords (no 2025 bookings, plus "mental health psychiatrist" broad at $41 CPC); 13 left. Negatives: stanford, mental health clinic, mental health facility/facilities.
- **2026-11-24, via API (Tom approved):** payer groups de-duplicated: 57 keywords paused (same wording in exact/phrase, accept/take/accepting variants); 3-4 phrase-led keywords left per payer group (Aetna, Anthem, BCBS, Cigna, Humana, Medicare, Tricare, UHC).
- **2026-11-30:** Tom paused the campaign for a tracking issue (under investigation). Google Ads side checked: no campaign-level tracking template or URL suffix (same as Region, which tracks); account template sends utm_campaign={campaignid} and gclid; auto-tagging on. Suspects are downstream: channel mapping / CallRail pool for campaign ID 22470345054 (audit finding #15).
- After launch: add tCPA (~$200) once ~30 bookings; watch EM T1 Psych CA CPB (baseline $296, Aug 24-Nov 22).

## Michigan exact/phrase test (2026-11-24)
- Geo_Michigan traffic fell from ~4,000 clicks/mo (Q1) to 1,200-2,600 (Apr-Oct); bookings held (73 Jan, 85 Oct). Causes: "find a therapist" [phrase] (Q1: 3,682 clicks, 56 Bookings*) did not serve Jul-Oct and is back at 32% IS; ~70% IS lost to rank with tCPA $200 vs ~$244 actual CPB; everything consolidated into Service - Psychology. Draft: Google Sheet "Michigan (GGL_NBD_GSE_Geo_Michigan) restructure draft".
- **2026-11-24, via API (Tom asked):** added 32 ad groups alongside the 8 existing live ones (left unchanged): 9 "EM | ..." exact groups (31 keywords with 3+ Bookings* in Q1 or last 90d), 12 "PH | ..." phrase groups (all 57 keep keywords) and 11 "PH | Loc: {City}, MI" groups (9 offices + Lansing, Kalamazoo; 6 phrase kws each). RSAs copied from the matching live groups. AI Max search-term matching disabled on all 32 new groups (campaign-level AI Max still on). Not changed: tCPA $200, budget, schedule (weekdays only).
- **2026-11-24 (Tom asked):** removed all 118 paused ad groups in Geo_Michigan (none had impressions in the last 30 days). Campaign now has 40 ad groups, all enabled (8 original + 32 new).
- Compare new vs old groups after 2-3 weeks: clicks, impression share, CPB.

## Negative keyword funneling script (2026-11-27)
- `PYTHONPATH=src python -m paidmedia.negatives` (dry run; `--apply`, `--no-validate`, `--editor-csv`). Config in `src/paidmedia/negatives/themes.py`: theme word lists (with plurals/spellings, since negatives don't use close variants) and a per-campaign priority order. Rules: phrase negatives for higher-priority themes' words (cities and carriers negate each other); PH groups get their EM twin's keywords as exact negatives; recent search terms that leaked into the wrong theme become exact negatives; never blocks a group's own keywords.
- Managed groups: Geo_Michigan "EM | / PH |" test groups (32) and all enabled groups in Psych_GEO_California (27). Michigan priority: city > insurance > christian > identity > ADHD > trauma > anxiety/depression > child/teen > family > couples > psychologist > therapist > counseling. California: city > carriers > child > teen > psychiatry.
- **2026-11-27 applied (Tom asked):** 1,000 of 1,449 Michigan negatives. Stopped by the developer token's daily operation limit ("Explorer access"; validate-only calls count too). Remaining 449 Michigan + 573 California: re-run after the daily reset (midnight Pacific) with `--apply --no-validate`, or import `data/negatives/editor_import_<date>.csv` in Google Ads Editor (no API quota).
- **2026-11-30:** remaining 451 Michigan + 575 California negatives applied (`--apply --no-validate`); re-run finds 0 to add. All 2,024 in place.
- Account-wide rollout will need Basic access for the developer token (Explorer allows only a few thousand operations a day) or Editor imports.

## Week of Nov 23 review (2026-11-30; Thanksgiving week, Nov 26-27 low)
- Brand (GGL_BRD_GSE_National): AI Max turned off in the UI Nov 23 08:58; Nov 25 bidding moved to Manual CPC, campaign/ad-group negatives removed, keyword bids edited (UI). Impressions ~15k/day -> ~300/day; Bookings* ~9/day -> <1/day. Nov 9-22: brand-keyword matches 27.9 Bookings* ($124 CPB), AI Max matches 27.6 ($186) - half of brand's bookings were non-brand searches via AI Max.
- Account: Nov 16-22 $156k / 690 Bookings* ($226); Nov 23-29 $100k / 395 ($254). Mon-Tue vs prior Mon-Tue: -50 Bookings*, ~16 from brand.
- CA psych: Nov 23-27 $2,037, 131 clicks, 0 Bookings* (15 calls); CPC cap $10 on the portfolio is NOT being honored (clicks up to $51; "psychiatric help" [phrase] $257 on 5 clicks Nov 27). Event 1/4 are offline uploads (UPLOAD_CLICKS), so recent days undercount.
- Region: 8 new states Nov 23-27 = 383 clicks, $2.6k, 9 Bookings* ($290); FL 3, NC 3.5, IN 1.5, LA 1, OK/ID/NM/DE 0 yet.
- Michigan Nov 25-29: new EM groups 20 impr, new PH groups 264 impr / 15 clicks; old groups 1,374 impr / 82 clicks. Duplicate keywords in the old groups keep winning the auctions.

## ExactMatch_Tier 1 restructure (2026-12-02, via API, Tom asked)
- Goal: tight exact layer, 5-10 keywords per ad group; high-volume terms in their own groups; low-volume exact keywords paused so Phrase picks them up.
- Before: 21 enabled groups / 646 exact keywords (Therapy Grouped 235, Child/Teen Grouped 121, Marriage/Couples Grouped 86). After: 36 enabled groups / 214 exact keywords, max 10 per group, every group has an ad.
- Single-term groups (kept Tom's existing: Therapist Near Me [+ therapists near me], Couples Therapy, Marriage Counseling Near Me, Therapy) plus new: Relationship Counseling, Couples Counseling, Child Therapist, Child Psychologist, Psychologist Near Me, Counseling Near Me, EMDR Therapy, Christian Counseling (each ~300+ clicks/90d).
- Themed groups (top keywords by Bookings* then clicks; keep if 1+ booking, 15+ clicks, or a new gap keyword): CBT, Christian, DBT, EFT, EMDR, Humana, Tricare, Child, Teen, Counseling, Couples, Marriage, Divorce, Family, Find a Therapist, Mental Health, Psychologist, ADHD, Addiction, Anxiety & Depression (renamed from Special - Depression), Grief/Loss, plus reopened Trauma, Anger, LGBTQ. Added 32 gap keywords (13 top search terms not covered, e.g. "black therapist near me", "psychotherapist", and anxiety/trauma/anger/LGBTQ theme keywords).
- Paused: 639 keyword instances (low volume; none had 3+ Bookings* in 90d) and 4 emptied groups (Therapy Grouped, Child/Teen Grouped, Marriage/Couples Grouped, Payers - UHC [3 kws, 0 bookings; Phrase has a UHC group]).
- Phrase campaign: all 214 ExactMatch_Tier 1 exact keywords added as campaign-level exact negatives; Phrase's 17 "EM |" theme groups paused (would be blocked; ExactMatch_Tier 1 is now the exact layer). Same for Broad (Tom asked): 214 exact negatives added, its 17 "EM |" groups paused; Broad = 17 "BR |" groups.

## Tier 1 TalkTherapy search-term negatives (2026-12-02, via API, Tom approved)
- Campaign-level negatives on Tier 1_TalkTherapy_Phrase, _Broad and _Virtual (24 total): phrase "open path collective", "associated behavioral", "next steps worldwide", "sunrise canyon", "clarvida", "bon secours", "certificate"; exact [greenville mental health greenville sc] (exact, not phrase, so generic "greenville mental health" searches still serve).
- Ad-group negative phrase "tx" on PH | Loc: Midlothian, VA (Midlothian TX searches were matching).
- Skipped "inexpensive"/"cheap" (Tom's call).
- Noted: all three Tier 1 TalkTherapy budgets raised $400 -> $1,000 and ExactMatch_Tier 1 $4,800 -> $6,000 in the web UI on 2026-12-01 ~14:15.

## Tier 1 TalkTherapy -> Maximize clicks test (2026-12-02, via API, Tom approved)
- Phrase, Broad, Virtual switched from Max conversions (tCPA $250) to Maximize clicks with campaign CPC caps: Phrase $8, Broad $6 (kept below Phrase so Phrase/exact win overlap), Virtual $8.
- Why: tCPA with no booking history was bidding $20-37 CPCs on Phrase/Broad (Dec 2 avg $11.84 / $10.52 vs EM T1 $5.14). The portfolio Max conv cap leaked in CA, so we're testing Max clicks. Revisit target CPA at ~30 Bookings* per campaign.
- 2026-12-02 11:57 ET: Broad moved back to Max conversions, tCPA $250, from the separate "Performance Analysis" session at Tom's request (Max clicks pulled informational/off-target terms, impressions 6.5k -> 18.2k). Phrase and Virtual stay on Max clicks at $8. Don't switch Broad back without Tom.
- Budgets read after the switch: Phrase $1,000, Broad $3,000, Virtual $2,000 (Tom raised Broad and Virtual in the web UI on Dec 2; intentional).

## Talk-only psychiatry exclusions + Tier 1 TT search-term negatives (2026-12-02, DONE)
- Finding: all 12 general negative lists are already on the Tier 1 TalkTherapy campaigns. The gap is that no list blocks common psych drug names: "We Don't Prescribe" only has non-prescribed drugs (xanax, ketamine, suboxone...), "Psychiatry Terms | Exclude Talk-Only" (shared set 11726907623, on 22 talk-only campaigns; not on brand or the 3 PsychMedication campaigns) only had 7 terms.
- Decision (Tom): therapy campaigns must not match any psychiatry/medication terms; those go to psychiatry landing pages.
- Prepared (API write blocked by session permission check; Tom to post): 70 phrase terms for the Psychiatry Terms list (antidepressants, anxiolytics, ADHD stimulants, mood stabilizers/antipsychotics, ssri/snri, meds/prescription/dosage/mg/side effects, pmhnp, psych np, medication management). File: data/negatives/psychiatry_list_additions_2026-12-02.txt (local, gitignored).
- Prepared campaign negatives (30): Phrase/Broad/Virtual phrase "what is", "provider directory", "list of doctors", geode health, salience health, new directions mental health, homeward bound, emergence health network, mosaic pediatric therapy; Broad "symptoms"; Phrase exact [aetna], [cvs com aetna]. File: data/negatives/editor_import_2026-12-02_t1tt.csv.
- Done: Tom posted the original 60-row Editor file (incl. the 9 drug names + "side effects" at campaign level on Phrase/Broad/Virtual). 70 terms added to the Psychiatry Terms list via API (Tom asked); list now 77 phrase terms, covering all 22 talk-only campaigns.
- Virtual stays on Max clicks for now (Tom).

## Tier 1 TalkTherapy tighten-up (2026-12-02, Tom asked)
- Insurance qualifier rule (Tom): every insurance keyword must say therapy/counseling/psychologist/psychiatrist. Paused 26 Phrase "PH | Ins -" keywords without one ("take humana", "accept aetna", "covered by cigna"...), which were matching provider-directory searches. Enabled left: Aetna 8, Cigna 8, UHC/Optum 21, BCBS 16, Humana 7. EM T1 Payers groups already qualified.
- EMDR 12-mo history (Dec 2025-Nov 2026, non-brand search terms containing "emdr"): 10.8k clicks, $41.9k, 285 Bookings*, CPB $147 vs non-brand $235. Service-intent terms CPB $144; bare "emdr" $200; informational ("what is emdr") $299 on small volume. April 2026 spike (CPB $53); excluding April, ~$178.
- Behavioral health 12-mo: 11.3k clicks, $47.9k, 139 Bookings*, CPB $345 (worse than non-brand); heavy on other facilities' names (sentara, burrell, monarch, oceans...) and urgent care/facility searches.
- Separation scope (Tom): rules apply to GENERAL groups only; theme groups (EMDR, Christian, etc.) and city groups may stay mixed for now, split later if volume justifies.
- Done (API): 122 phrase ad-group negatives on 14 general groups. Therapist groups (PH/BR Svc - Therapist, Virtual EM | Svc - Therapist, EM T1 Service - Therapy / Therapist Near Me / Find a Therapist) exclude counselor/counseling/counselling/counsellor/councillor(s)/psychologist(s)/psychology/psychological. Counseling groups (PH/BR/Virtual Svc - Counseling, EM T1 Counseling Near Me) exclude therapy/therapist(s)/psychologist(s)/psychology/psychological. Psychologist groups (PH/BR/Virtual Svc - Psychologist, EM T1 Psychologist Near Me) exclude therapy/therapist(s)/counselor(s)/counseling/counselling. Moved [councillors near me] from EM T1 Find a Therapist to EM T1 Service - Counseling.
- Tom decisions: Mental Health groups stay mixed; [therapist counselor near me] and [therapist psychologist near me] stay (real two-word searches) - so EM T1 Service - Counseling / Service - Psychologist got the cross-negatives minus "therapist" (12 added).
- Volume (12 mo, non-brand): psychotherapy/psychotherapist 2,589 clk (~216/mo), $12.5k, 43 Bookings*, CPB $293; head terms psychotherapy, psychotherapist, psychotherapist near me, psychotherapy near me; many practice names. Online/virtual: therapy 74 clk/mo (CPB $277), counseling 39/mo ($194), psychologist 3/mo ($209) - too thin to split Virtual & Online.
- Superseded list: Mental Health groups, EM T1 Service - Counseling and Service - Psychologist (contain mixed keywords), psychotherapy placement, Virtual & Online.
- Earlier note: most Tier 1 groups mix the words (all 45 PH | Loc groups have T+C+P keywords), so it needs group splits, not just negatives. Plan pending Tom's decisions.

## Tier 1 TT: Psychotherapy + Behavioral Health groups (2026-12-02, via API, Tom asked)
- New enabled groups (ad copied from the Therapist group with psychotherapy / behavioral health wording, URL find-help/individual-therapy/): PH | Svc - Psychotherapy (6 phrase), BR | Svc - Psychotherapy (3 broad), Virtual EM | Svc - Psychotherapy (4 exact), EM T1 EM | Service - Psychotherapy (5 exact); PH | Svc - Behavioral Health (6 phrase), BR | Svc - Behavioral Health (4 broad), EM T1 EM | Service - Behavioral Health (5 exact).
- Moved (paused at old location): psychotherapy keywords out of the Psychologist groups (PH/BR/Virtual/EM T1); behavioral health keywords out of the Mental Health groups (PH/BR/EM T1).
- Negatives: psychotherapy/psychotherapist(s) on the 16 general Therapist/Counseling/Psychologist groups; PH/BR Psychotherapy groups exclude therapy/therapist/counseling/psychologist words + practice names (deep eddy, gulf coast/suffolk/quad city psychotherapy); BH groups exclude facility names (sentara, burrell, highland rivers, monarch, holcomb, oceans, carelon, comprehensive behavioral) + urgent care/inpatient/residential/hospital/facility/crisis/detox/rehab/jobs/careers/psychiatric/psychiatrist; "behavioral health" phrase negative on all 84 other enabled Phrase/Broad groups; 12 new EM T1 exact keywords added as exact negatives on Phrase and Broad.
- Dropped "behavioral health clinic" keywords: Google flagged them under Recreational Drugs policy (not exempted).
- Ads in review at creation.

## Tier 1 TT search-term check #2 negatives (2026-12-02 ~4pm ET, via API, Tom approved)
- 30 phrase campaign negatives x Phrase/Broad/Virtual (90): how to deal/treat/help/cure/get rid/stop/overcome/relax/heal/cope/control/get out, examples, worksheet, resources, what does, stand for; desta, blackbird health, true counseling, highland rivers, new directions, pillars, merakey, phoenix mental health, jefferson mental health, blue ridge behavioral; inpatient, residential, urgent care. Plain "how to" deliberately not blocked ("how to find a therapist near me").
- Why: Virtual exact keywords were close-variant matching "how to" depression/anger searches ([get help for depression], [anger management]); Broad had 149 open informational terms and several other-practice names.
- Open: Phrase Loc groups are getting person-name and street-address searches (may be Thriveworks clinicians/offices) - Tom to check before any blocking. Virtual spend is concentrated in EMDR/DBT exact on Max clicks ($1,746 on Dec 2, 1 Bookings* since launch) - watch.

## Tier 1 TT Virtual -> Manual CPC (2026-12-03, via API, Tom approved)
- Virtual switched from Maximize clicks ($8 cap) to Manual CPC (no enhanced CPC). Why: Max clicks bought cheap EMDR/DBT exact clicks ($1,746 on Dec 2, 1 Bookings* since launch) and almost none of the top-converting general terms.
- Tiered keyword bids (Tom: highest on top converters): $7 therapist near me, therapy near me, therapist, therapists near me, therapy, marriage counseling; $6 psychologist near me, couples therapy, counseling, counseling near me, family therapy (near me); $4.50 emdr therapy, dbt therapy, cbt, grief counseling, anger management, child/pediatric therapist, ocd therapist near me, mental health therapist near me, christian counseling, psychotherapy (near me), children psychologist, therapy for teens, teen counseling; $3 everything else (incl. emdr, psychotherapist, mental health doctors near me, online/telehealth terms). Ad group default bids $3.
- 90-day account data: [therapist near me] is the top converter (5,006 clk, 166 Bookings*, CPB $150); [therapy near me] 50 Bookings*, CPB $183. Neither was in Virtual.
- New group EM | Svc - Therapist Near Me (Tom asked for its own group): [therapist near me], [therapy near me], [therapists near me] at $7, copy of the Virtual Therapist ad (path Therapy/Near Me), counseling/psychologist/psychotherapy negatives. Old copies paused in EM | Svc - Therapist.
- Same day, Tom: don't let spend drop, bid more on top converters. Raised tiers: $7->$10, $6->$8, $4.50->$5.50, $3->$3.50 (80 keywords). Watch overlap with EM T1 (same exact keywords, overlapping non-office geos): higher Virtual bids can pull traffic from EM T1 rather than add new.
- Review bids every 2-3 days on CPB.

## Tier 1 TT Broad -> portfolio with CPC cap (2026-12-03 ~4:50pm ET, via API, Tom asked)
- Broad hit its $3,000 budget by 4pm at $10.04 avg CPC (Dec 2: $4.40); single clicks $30-62; BR | Svc - Behavioral Health was the top spender ($779, 69 clk, $11.29 CPC).
- New portfolio "TW Non-brand | Tier 1 TalkTherapy Broad | tCPA $250 | E1+E4 | $10 cap" (biddingStrategies/12374759252): Max conversions, target CPA $250, CPC ceiling $10. Broad attached. Verified goal unchanged: campaign-level custom goal 6454999336 (E1+E4), 0 biddable account goals.
- Same evening, Tom: lowered cap $10 -> $6 to match other campaigns' averages (EM T1 ~$4.90-6.90, Broad Dec 2 $4.40); portfolio renamed "... | $6 cap".
- Watch: the CA Max-conversions portfolio cap leaked before (clicks above cap); EM T1's $13-cap portfolio is holding (avg $6.90). Check Broad's max CPCs tomorrow.
- BR | Svc - Behavioral Health left enabled (pause recommended, not decided).
- **Conversion timing (Tom):** Bookings* are uploaded offline and show in the interface 24-48h late. Judge CPB only on days at least 2 days old.

## Michigan state restructure: exact + phrase, no broad (2026-12-04, via API, Tom approved)
- Structure rule (Tom): state campaigns get EM (exact) + PH (phrase) ad groups for the top keywords and phrase only for the rest. No broad; the Tier campaigns cover broad. EM groups exist so CPA targets can be raised on key terms when we want more traffic.
- Keep or remove EM exact keywords by **search volume, not performance** (Tom). Keyword Planner is blocked (explorer-access dev token), so MI volume was estimated from EM T1 exact impressions x Michigan share (8.7%) / ~15% IS.
- Paused 8 old groups (all 33 broad keywords plus duplicate phrase): Service - Psychology, Service - Couples, Service - Child/Teen Psychology, Payers - Insurances, Special - Trauma, Special - Depression, Apprch - DBT, Apprch - EMDR. Also paused the EM | Ins group (no exact volume).
- EM keeps 13 exact keywords: therapist near me (new; est. ~9k/mo), marriage counseling, therapist, couples therapy, psychologist, therapists near me, counseling, child psychologist, child psychologist near me, dbt therapy near me, family counseling near me, trauma therapy, christian psychologist near me. Paused 17 low-volume EM exact keywords; their PH versions stay live.
- Added phrase keywords: best therapist near me, therapist that accept aetna, therapists near me that take medicare.
- Added 13 exact negatives in the matching PH groups so exact searches route to EM.
- EM ad-group tCPA $240 (campaign stays Max conv $200 on E1+E4).
- Watch: the old groups held the conversion history, so expect about a week of learning. PH Loc CPCs ($34 Troy, $18 Psychologist): consider a portfolio CPC cap after a week.
- **Open: ExactMatch Tier 1 overlap.** EM T1 has the same exact keywords and serves Michigan ($3.5k/29d of MI user spend). It has been winning those auctions; the Michigan EM groups got about $11 since Nov 24. Proposed: exclude Michigan from EM T1 (awaiting Tom).

## Pennsylvania state restructure: exact + phrase, no broad (2026-12-04, via API, Tom asked)
- Campaign GGL_NBD_GSE_BroadMatch_Tier 1_Pennsylvania (23634570361). Same rules as Michigan. EM keywords chosen by estimated PA volume (EM T1 exact impressions x PA share 7.4% / ~15% IS, cross-checked with the PA campaign's own exact-query impressions).
- Built 38 new groups (12 EM + 26 PH), 241 keywords, one RSA each (copied from the existing PA ads by theme):
  - General groups separated (therapist/therapy vs counseling vs psychologist), with phrase cross-negatives; a separate Mixed group holds two-word mixes (counseling psychologist, psychologist and therapist, ...).
  - New Psychotherapy groups; Mental Health groups stay mixed; insurance keywords all carry a therapy word.
  - 7 city groups for PA offices: Philadelphia, Pittsburgh, Allentown, Bethlehem, Bensalem, Media (uses "media pa"), Wyomissing & Reading.
  - Exact negatives in each PH group for its EM twin. EM ad-group tCPA $290 (campaign $240).
  - Left out: online-therapy terms (the Virtual campaign covers them), "anxiety and depression doctors" (psychiatry intent), the bare phrase "counselor".
  - Not in EM (near-zero exact volume): find a couples therapist (PA's top converter, 31 bk/90d), mental health counseling services, mental therapist. They are phrase only.
- Old groups (121 broad + 22 phrase): Others - Mental Health, Service - Child/Kid/Pediatric, Service - Counseling, Service - Couples, Service - Psychology, Service - Family, Payers - Insurance. **Paused 2026-12-04 ~5:05pm ET** after all 38 new ads were approved.
- Same open item as Michigan: EM T1 serves PA users ($2.8k/29d) with the same exact keywords. Exclusion on hold (Tom).

## PMax Psychiatry: therapy + informational negatives (2026-12-03/04)
- 2026-12-03 11:46 (API, not from this session): 11 phrase negatives on GGL_NBD_PMAX_Psychiatry (22191979658): therapist, therapy, counseling, counselor, couples, marriage, marital, relationship, psychologists, psychology, psychotherapy. Effect: searches with therapy words fell from 7% of insight clicks (Dec 1-2) to 2% (Dec 3-4). Spend unchanged (~$7.3-7.6k/day on a $6k budget).
- Dec 3-4 search-term insights: informational drug/condition searches ("wellbutrin side effects", "lexapro vs zoloft", "stages of grief", "levels of autism", bare drug names) were >=36% of categorized clicks with 0 conversions; provider intent ("psychiatrist near me", city + psychiatrist) was 15% of clicks with 18 of 31 conversions.
- **2026-12-04 ~1:30pm ET, via API (Tom approved): 81 campaign negatives added.**
  - 6 phrase for the gaps (negatives don't match plurals/variants): psychologist, therapists, counselors, counselling, psychotherapist, couple.
  - 15 informational phrase: side effects, vs, versus, list, uses, dosage, mg, withdrawal, what is, stages, levels, level, symptoms, signs, traits.
  - 60 exact drug names (the drug names from the Psychiatry Terms list plus gabapentin, doxepin, propranolol, antidepressant(s), ssri, snri). Exact so "lexapro psychiatrist near me" still serves.
- tCPA stays $250 (Tom). Watch: spend vs the $6k budget, Bookings* CPB from Dec 5 onward (judge from Dec 7).

## Region PsychMedication CPC cap + psychiatry/therapy separation (2026-12-04 ~2pm ET, via API, Tom approved)
- Why: Region hit its $4,300 budget by noon Dec 4 at a $10.25 avg CPC (Dec 1-3: $8.45-8.96). "online psychiatrist" broad was $3k of $4.4k at $10.67 CPC (was $7.51). No CPC changes had been made to Region before this; the Dec 3 fixes were only recommendations.
- New portfolio "TW Non-brand | Region PsychMedication | tCPA $250 | E1+E4 | $9 cap" (biddingStrategies/12372899004), Region attached. Goal verified: campaign-level custom goal 6454999336 (E1+E4).
- Search terms, Region Nov 21-Dec 4 (visible $18.4k): psychiatry/medication 56% ($325 CPB); therapy/psychologist 17% ($708); names/places/misc 14% ($530); unspecified mental health 10% ($300); generic doctor/medical 3% ($611).
- **Rule (Tom): strict separation.** Psychiatry campaigns never match therapy words, mixed searches included ("psychiatrist and therapist near me" goes to the therapy campaigns). Google doesn't separate these, so keep the negatives current.
  - Shared list "Therapy Terms | Exclude Psych-only Campaigns" (11722879266, on all 11 psych campaigns incl. paused TX/VA/GA psych) +20 phrase terms: therapy, therapies, therapist, counseling, counselling, counsellor, psychologist(s), psychology, psychotherapy, psychotherapist(s), couples, couple, marriage, marital, relationship, emdr, dbt, cbt. It already had counselor(s), therapists, child/kids/children('s), anger management.
  - Paused 22 enabled keywords containing those words in Region (incl. psychiatric therapist, therapist near me virtual, therapist and psychiatrist near me), EM T1 Psych and EM T2 Psych. The paused TX/VA/GA psych campaigns still contain ~150 mixed keywords; the list blocks them if those campaigns are re-enabled.
  - Generic medical: 19 campaign negatives on each of the 4 enabled psych campaigns (Region, PMax Psychiatry, EM T1 Psych, EM T2 Psych): exact [doctors near me], [doctor office near me], [primary care], [family doctor near me]...; phrase "urgent care", "esa letter". Not in a shared list because the account is at the 20-list limit.
  - Person-name searches NOT blocked: may be Thriveworks providers; Tom to check against the roster.

## Weekly search-term check (built 2026-12-04, Tom asked)
- Run weekly: `PYTHONPATH=src python -m paidmedia.searchterms` (dry run; `--days 7`, `--campaign TEXT`, `--min-cost 20`, `--apply`). Excludes the last 2 days (conversion lag). Writes data/searchterms/report_<date>.csv (every term with intent and verdict) and plan_<date>.csv (drafted negatives).
- Classifies each search term (PMax: search-term insight categories, clicks only): psychiatry / therapy / mixed / generic medical / informational / jobs / provider name / mental health / other. Rules in src/paidmedia/searchterms/classify.py; tests in tests/test_searchterms.py.
  - Psychiatry campaigns: therapy and mixed terms are wrong campaign, so the therapy word goes on "Therapy Terms | Exclude Psych-only Campaigns".
  - Talk-only campaigns: psychiatry and mixed terms are wrong campaign, so the psychiatry word goes on "Psychiatry Terms | Exclude Talk-Only Campaigns".
  - Generic medical, informational and jobs terms become campaign negatives. Exception: off-target terms with a booking are skipped.
  - Provider names are listed for review only.
  - Care-seeking questions ("how to get an adhd prescription", "how to find a psychiatrist") are not informational.
- Skips terms already blocked by a campaign or shared-list negative (whole-word match, no close variants).
- First run (Nov 26-Dec 2): 39 drafted. 33 informational on the 3 PMax campaigns ("how to", "symptoms", "stages", "vs", "what is", "level(s)", "traits", ...); 4 for the talk-only Psychiatry list (psych, gabapentin, doxepin, propranolol); Texas "urgent care"; SC "vs". Region's $1.8k of therapy-word spend that week is already blocked by today's list. Not applied yet.

## Tier 1 TT: Phrase + Virtual onto the Broad portfolio, BH paused, Phrase cleanup (2026-12-06, Tom approved)
Dec 1-3 (most conversions in): Broad $8.2K / 22.5 Bookings* / $366 CPB; Phrase $6.6K / 6.3 / $1,043; Virtual $6.1K / 4.7 / $1,292.
Tom cut budgets Dec 6 (Phrase $2.5K->$1.5K, Broad $3K->$1.5K, Virtual $3K) and lowered Virtual EMDR bids.
- DONE via API: Phrase (24470038974) and Virtual moved to portfolio 12374759252 "TW Non-brand | Tier 1 TalkTherapy Broad | tCPA $250 | E1+E4 | $6 cap", next to Broad. All three verified: Maximize conversions, campaign goal 6454999336 (E1+E4).
- DONE via API: paused PH | Svc - Behavioral Health ($1.85K, 0 bookings) and BR | Svc - Behavioral Health.
- Phrase cleanup (rule from Tom: phrase search terms should mainly contain the keyword words; Broad covers the rest). 89% of Phrase's visible Dec 1-6 spend ($2.3K of $2.6K) was on terms with words that aren't in the group's keywords.
  Drafted 1,694 ad-group phrase negatives across 68 groups: 909 words that belong to another group (routes the term there), 463 generic words (dr, services, clinic, treatment, what, does, online/virtual...), 265 state/city words in non-location groups, 59 other words with $10+ or 3+ clicks.
  Never blocked: the group's own keyword words and close variants (therapist/therapists, counselor/counseling...), location groups' own state, price words (affordable, cheap, low cost), insurance words in Ins groups, any word with a booking.
  APPLIED via API 2026-12-07 ~1:50pm ET (1,694 ad-group phrase negatives; 909 other-group, 463 generic, 265 location, 57 costly).
- Virtual REVERTED 2026-12-07 ~1:55pm ET (Tom: only test Phrase on target CPA for now): back to Manual CPC, no enhanced CPC, keyword bids as stored. On the portfolio (from Dec 6 6:34pm) it nearly stopped serving: ~15 impressions/hour vs ~400 before.
- Phrase on the portfolio, first weekday (Dec 7, to 1pm): $793, 230 clicks, $3.45 CPC, 6.4K impressions vs ~$1K / 480 clicks / $2.08 / 18.8K the Friday before: the bidder is buying fewer, pricier clicks. Judge on bookings from Dec 8's 11am email. Budgets as of Dec 7 morning (Tom): Phrase $2.5K, Broad $3K, Virtual $3K.
- Bookings from the upload sheet: Sat Dec 5 Phrase $2,854 / 1, Virtual $1,897 / 0; Sun Dec 6 Phrase $1,671 / 0, Virtual $1,863 / 0; Broad 10 ($159) and 2 ($715).

## Brand outage: pure "thriveworks" keywords not serving (Nov 24 - Dec 3; Google issue)
- GGL_BRD_GSE_National: [thriveworks] exact (Keyword group) and the EM group's thriveworks / thriveworks counseling / thrivework keywords got ~0 impressions Nov 24 - Dec 3. Tom: an account-side serving issue that Google was looking into; no campaign changes in change history.
- Back from Dec 4: brand $749 (Dec 4), $1,714 (Dec 5, 7.0 Bookings* so far), $1,998 (Dec 6). CPC fell ($3.60 -> $2.90): the jump is volume, not price. About back to the pre-Nov 23 level ($1-2K/day, ~9 Bookings*/day).
- Treat Nov 24 - Dec 3 brand numbers (and any account totals that include brand) as an outage, not a baseline. Other Search and PMax campaigns didn't pick up the brand traffic.
- Open: negatives for login / log in / portal / patient portal (existing clients, ~$100-180/day); brand budget $2.5K vs ~$2K/day spend.

## Conversion lag check (2026-12-07; after Google support's reply)
- Bookings* counted by conversion date (all_conversions_by_conversion_date, the API version of "Conversions (by conv. time)") are as incomplete as by click date for recent days, so switching columns doesn't help.
- Snapshot pulled Dec 4 ~6pm ET vs now: Dec 2 was already 100% in, Dec 3 ~90% (113.7 -> 126.3), Dec 4 0% (same day). In practice a day is ~90% in by the next evening and complete by day 2.
- Upload logs: CORRECTED same day. The API's upload summaries have one row per day per source, timestamped when Google tallies the day (~22:48 for the web upload), so they can't show how many uploads ran; Tom sees several a day in the UI. Two sources: Google Ads API (~80-110 rows/day) and web upload (~270-300 rows/day). The per-conversion-action summary trails ~1 day; use offline_conversion_upload_client_summary.
- Weekend days are normally ~10-25 Bookings* (Nov 7-22), so low Sat/Sun numbers aren't lag.
- Account tracking template already passes campaignid, adgroupid, keyword and gclid; Google's Final URL suffix suggestion would duplicate it. click_view (gclid -> campaign/ad group/keyword, one day per query) only helps if joined to our own booking records; do that join inside the booking system and bring only aggregates here (HIPAA).

## Yesterday check (built 2026-12-07)
- `PYTHONPATH=src python -m paidmedia.yesterday [--date YYYY-MM-DD] [--complete 0.9] [--min-spend 50]`, read-only. Run after ~2pm ET: Event 4 for the previous day is only uploaded at 10:48am (see the upload sheet test).
- Previous day spend, clicks, CPC and Bookings* (raw, and est = raw / 0.9) by campaign and for all / non-brand / brand, against the same day last week and the prior 7-day average (both final). Flags a missing or failed nightly upload for Event 1 / Event 4, and Bookings* under half the same day last week. Writes data/yesterday/yesterday_<date>.csv.
- First run (Sun Dec 6) flagged a missing upload; false alarm (it read the per-conversion-action summary, which trails a day). Now uses the per-source summary, which shows API and web uploads on Dec 6. Sunday's 8.3 Bookings* on $9.1K is low but weekends are normally ~10-25. Same-day-last-week comparisons are weak this week (Thanksgiving weekend).

## Upload sheet -> campaign match test (2026-12-07)
- Upload sheet "Google Ads Offline Conversions Master Log" (tabs Event1, Event2, Event4, Event5; columns: Google Click ID, Conversion Time, Conversion Name, Value, Currency, Script_Sent_At; no patient fields).
- Send timing: the upload script runs at 10:48, 16:48 and 22:48 and only sends bookings at least ~6 hours old: bookings up to ~5pm go at 22:48, evening bookings the next morning at 10:48, the 16:48 run rarely has any. That holdback is most of why the current day is blank.
- Test on Dec 4 (98 Event 4 + 31 Event 1 rows; some early-morning Event 1 rows not pulled): 129/129 click IDs matched to a campaign via click_view (looked back to Nov 13). 92% of bookings were same-day clicks; the rest 1-21 days. Per-campaign counts match Google's Dec 4 numbers by conversion date (e.g. PMax Psychiatry 25 vs 25.0, Region 13 vs 13.9, EM T1 10 vs 10.6).
- Click-ID rows were kept in the session scratchpad only, never in the repo.
- Sat Dec 5 test: 28/28 matched (Google: 27.0). Phrase $2,854 / 1 Bookings*; Virtual $1,897 / 0; Broad $1,588 / 10 ($159); brand $1,714 / 6; total $11.0K / 28 ($393).
- Timing: Event 4 (~70% of Bookings*) is sent once a day, at 10:48 the next morning; Event 1 at 22:48 (bookings to ~5pm) and 10:48 (the rest). So the previous day is complete in the sheet after the 10:48 run: pull at ~11am ET. In Google it shows ~3h after upload, so ~2pm ET. Before 10:48 the previous day is missing nearly all Event 4. Run the yesterday check after ~2pm, or match from the sheet from ~11am.

## Daily bookings email: Google Ads script (built 2026-12-07, not yet installed)
- `scripts/google_ads/daily_bookings_email.js`: runs inside Google Ads, daily at 11am account time (after the 10:48am upload). Emails yesterday and the day before: spend, Event 1, Event 4, Bookings* and CPB by campaign, plus All / Non-brand / Brand. Bookings come from the upload sheet by Conversion Time (rows are in upload order, so it filters by date), matched to campaigns with click_view (walks back up to 45 days). Read-only; click IDs stay in Google, the email has totals only.
- Tested offline against Dec 5-6 data with mocked Ads/Sheets calls: reproduces the by-hand match (Sun 30 Bookings* / $304 CPB; Sat 28 / $393).
- To install (Tom): Google Ads > Tools > Bulk actions > Scripts, paste, set RECIPIENTS, authorize, run Preview (PREVIEW = true logs only), then PREVIEW = false and schedule daily 11:00.

## PMax Psychiatry therapy blocking check (2026-12-07)
- PMax actual search terms with cost are in the API (campaign_search_term_view); the weekly check now uses them instead of category labels (clicked terms only; ~2 min per run).
- Therapy/mixed share of PMax Psychiatry's visible spend: Nov 30 29% ($1,580), Dec 1 30%, Dec 2 27%, Dec 3 8% (therapy negatives added that day), Dec 4 0.1% ($5), Dec 7 0%. Blocking works. Category-label view still shows ~1% therapy: those are Google's group labels, not real searches.
- Nov 29 - Dec 5, therapy searches had 16 Bookings* on $4,139 (CPB ~$259). Kept blocked per Tom's strict separation rule; Broad/Phrase/EM therapy campaigns should pick these up.
- Remaining leak, Dec 4 + Dec 7 visible: other practices' names and person names ~1/3 ("other" $1,641, provider names $550). Person names: Tom to check against the roster. Weekly run also drafts broad informational phrases (how to, what does, why...): ~$100/week; "how to"/"how do" would also block care-seeking searches ("how to get adhd medication"), so not recommended.

## Unqualified search-term cut, clean set (2026-12-07 ~3pm ET, via API, Tom approved)
Goal: lower CPA by cutting search terms that don't qualify. Based on 30 days of visible terms: $353,814 / 1,468 Bookings* = $241 CPB. Search spend comes from search_term_view; PMax from campaign_search_term_view.
- APPLIED: 918 campaign-level negatives across 26 enabled non-brand Search+PMax campaigns (510 EXACT, 408 PHRASE), skipping anything already blocked.
  - Therapy campaigns, informational PHRASE: what is/are/does, symptoms, signs of, vs/versus, stages of, quotes, worksheet(s), definition, meaning, examples of, quiz.
  - Psych campaigns, bare drug-name searches: EXACT.
  - Everywhere: generic medical EXACT; jobs/other services PHRASE (primary care, career counseling/counselor/coach/advisor, esa letter).
  - Evidence: 116 terms, $2,084 in 30 days, 0 Bookings*. "urgent care" was dropped because it had 3.5 bookings.
- DRAFT, not applied: other-practice-name negatives, in docs/drafts/practice_negatives_draft_2026-12-07.csv. No single practice reached $150 in 30 days (the most was $125), because spend is a long tail of 860 terms totalling $9.4K and 24.8 Bookings*. Patterns:
  - PHRASE "psychiatric services" (psych): $479, 0 bk, nothing booked would be blocked.
  - PHRASE "and wellness" (therapy): $435, 0 bk, nothing booked would be blocked.
  - Named "clinic" practices with 0 bk, as EXACT: 97 psych terms ($1,097) and 73 therapy terms ($674). A PHRASE "clinic" negative would block "adhd/mental health clinic near me", which booked.
  - Not proposed: "associates" (psych $226 CPB, therapy $426) and "pllc" (~$400).

## Practice-name phrase negatives (2026-12-08, via API, Tom approved)
- APPLIED: campaign-level PHRASE "and wellness" on all 22 enabled non-brand therapy campaigns. No enabled keyword contains the phrase, so it doesn't block any of our own keywords.
- APPLIED: PHRASE "psychiatric services" on 3 psych campaigns: ExactMatch_Tier 1_PsychMedication, Region_PsychMedication_LC and PMAX_Psychiatry.
  - Also added to ExactMatch_Tier 2_PsychMedication, then removed right away, because that campaign bids on "psychiatric services near me".
  - Geo campaigns also have "psychiatric services" keywords. They are therapy-typed, so they got only "and wellness".
- Evidence (30 days): "psychiatric services" $479, 0 Bookings*; "and wellness" $435, 0 Bookings*. The named-clinic exact list in docs/drafts/ is still not applied.

## Insurance ad groups: non-therapy search terms (2026-12-08, via API, Tom asked)
Scope: the 6 enabled insurance ad groups. Payers - Insurance in Geo_Florida, Geo_Virginia and BroadMatch_Tier 1_North Carolina; Payers - All Insurances in Region_PsychMedication_LC; PH | Ins - Insurance & Carriers in Geo_Michigan (created Nov 24) and BroadMatch_Tier 1_Pennsylvania (created Dec 4).
30 days: 3,475 search terms, about $1.8K, 9.2 Bookings*. 2,363 terms contain a therapy, mental-health or psych-drug word and are kept. 1,111 have none, with $471 cost and 0 Bookings*.
- APPLIED: 139 campaign-level EXACT negatives for insurance-only searches: carrier names, "doctors/pcp that accept X", provider search, agents, phone numbers. Region_PsychMedication 76, Geo_Florida 36, Geo_Virginia 21, BroadMatch NC 6.
  - Left out: terms that name a competitor (headway, telemynd), a person, or a mental-health org (geode).
- NOT applied, for review:
  - Other healthcare and mental-health org names, about 290 terms and $194. Listed in docs/drafts/insurance_adgroup_orgs_review_2026-12-08.csv. That file also has Spanish therapy searches such as "psicólogos cerca de mi", which should be kept.
  - Person names, about 590 terms and $198, and street addresses and phone numbers, 34 terms and $36. These may be Thriveworks providers or offices, so Tom should check them against the roster. The list stays in the session scratchpad, not the repo.
- Michigan and PA PH Ins ad groups are new and small: $41 and $18 so far.

## Insurance ad groups, part 2: the groups missed earlier (2026-12-08, via API, Tom asked)
- The first pass searched ad-group names for "insurance" and so missed the "PH | Ins - <carrier>" and "Payers - <carrier>" groups. All 28 enabled insurance groups in enabled campaigns are now covered.
- Remaining 22 groups: 2,021 terms in 30 days; 536 have no therapy word ($182, 0 Bookings*).
- APPLIED: 340 more campaign EXACT negatives for insurance-only searches. Texas 124, Tier 1 Phrase 121, Region Psych 61, Virginia 19, Florida 11, Georgia 4.
  - Kept: Aetna "resources for living" (its EAP), "united healthcare calm", headway, and person/org names.
  - Total across both passes: 479.
- Where the insurance groups are:
  - Tier 1 Phrase, built Nov 30: PH | Ins - Aetna, Cigna, Humana, UnitedHealthcare & Optum, Blue Cross Blue Shield. "PH | Ins - BCBS regional plans" (Anthem, Florida Blue, Highmark, CareFirst, Horizon, IBX) was created but never enabled.
  - Tier 1 Phrase has no groups for Medicare, Tricare, Carelon/Lucet, Medicaid plans or the state plans (Sentara, Priority Health...).
  - MI (Nov 24) and PA (Dec 4) each got one combined "PH | Ins - Insurance & Carriers" group, not one per carrier. MI "EM | Ins" is paused (no exact volume).
  - Other states keep the older "Payers - X" groups: TX BCBS/Humana/Tricare/Medicare, VA Sentara/CareFirst/Medicare/Insurance, GA Medicare, FL Aetna/Insurance, NC Insurance; plus Region Psych Anthem/Medicare/All, and EM T1-T4 Humana/Tricare/UHC/BCBS.
  - Per-carrier groups need the in-network carrier list (none in the repo).

## Per-carrier insurance groups: Tier 1 Phrase + 9 state campaigns (2026-12-08, via API, Tom approved)
- Carriers we market (site logo bar): BCBS, Cigna, Aetna, Humana, Medicare, UnitedHealthcare. Per Tom, these run in every state, so they go in the tier and state campaigns.
- BUILT, all ad groups PAUSED until their ads are approved: 55 groups, 914 phrase keywords, 55 RSAs. Keyword list: docs/drafts/insurance_carrier_groups_draft_2026-12-08.csv.
  - Tier 1 Phrase: + PH | Ins - Medicare, with 8 keywords (medicare therapist/therapy/counseling/counselor/psychologist/mental health/couples therapy/marriage counseling). The other 5 carriers were already there.
  - FL, GA, MA, MI, VA, TX, PA, SC, NC: PH | Ins - Aetna / Cigna / Humana / Medicare / UnitedHealthcare & Optum / Blue Cross Blue Shield.
  - Keywords per carrier: the 8 carrier+service phrases, plus 5 reversed forms ("therapist that accepts X", "therapists near me that accept X", "therapy covered by X", "counselor/psychologist that accepts X"). Every keyword has a therapy word.
  - UHC variants: unitedhealthcare, uhc, optum. BCBS variants: bcbs, blue cross. Local Blue plans: florida blue (FL), anthem (VA, GA), highmark / independence / capital blue cross (PA).
  - Ads: the Tier 1 Phrase carrier RSA plus state headlines ("Aetna Therapists in Texas", "Therapists in Texas") and a state description. Final URL is the carrier page; Medicare uses /insurance-self-pay/ (Tom). Paths are Insurance/<carrier>.
  - No cross-carrier negatives, because every keyword includes its carrier name.
  - Existing exact negatives from the "EM Negatives | Exclude on Tier 1 States" list and campaign lists still route [therapy covered by humana] and [therapists near me that accept blue cross blue shield] to EM T1. That is expected.
- NEXT, once the ads are approved:
  - Enable the 55 groups.
  - Pause the old groups for these six carriers: TX Payers - BCBS/Humana/Medicare, FL Payers - Aetna, GA and VA Payers - Medicare.
  - In the combined groups (FL/VA/NC Payers - Insurance, MI/PA PH | Ins - Insurance & Carriers), pause the six-carrier keywords. Their other plans stay live: Tricare, Sentara, CareFirst, Priority Health, UPMC, Florida Blue (FL group; also in the new BCBS group) and generic "insurance".
- Open: Tier 1 Phrase carrier groups also serve these states (overlap, like EM T1).
- **2026-12-09, via API (Tom approved): all 55 ads APPROVED, all 55 groups ENABLED.**
  - Paused 6 old groups: TX Payers - BCBS / Humana / Medicare, FL Payers - Aetna, GA Payers - Medicare, VA Payers - Medicare.
  - Paused 40 six-carrier keywords in the combined groups: FL Payers - Insurance 14 (incl. 6 Florida Blue), NC Payers - Insurance 4, VA Payers - Insurance 3 (incl. anthem), MI PH | Ins 7, PA PH | Ins 12.
  - Still live in those groups: Tricare West (FL, NC, VA, PA), MI anthem + Priority Health (MI's new BCBS group has no anthem keywords), PA UPMC, generic "insurance" phrases, and FL "caring therapists davie" (a broad keyword with no carrier in an insurance group).
  - Resource names for undo: session scratchpad build/paused_old.json.

## Search-term review: Tier 1 TT campaigns + new MI/PA groups (2026-12-09, Nov 24-Dec 8, read-only)
Bookings for Dec 7-8 are still filling in (upload lag), so CPBs here run a little high.
| Scope | Clicks | Spend | Bookings* | CPB | Terms visible |
|---|---|---|---|---|---|
| Tier 1 TT Broad | 4,711 | $19,896 | 66.6 | $299 | 41% |
| Tier 1 TT Phrase | 6,359 | $15,770 | 24.3 | $649 | 30% |
| Tier 1 TT Virtual (from Dec 1) | 3,391 | $21,124 | 11.7 | $1,803 | 94% |
| Michigan new EM/PH groups | 272 | $1,921 | 10.0 | $192 | 33% |
| Pennsylvania new EM/PH groups (from Dec 4) | 414 | $3,703 | 9.6 | $384 | 48% |
- Search terms are mostly on target. Visible spend on therapy-intent terms: Virtual 94%, Broad ~70%, MI/PA ~85%.
  - Not yet blocked, zero-booking, non-therapy terms (>=$5): 217 terms, $2,048 in total. These are competitor names, person names and vague mental-health searches.
  - Phrase had $1,050 on terms that the Dec 7 cleanup now blocks.
- The CPA problem is Virtual's ad groups, not junk terms:
  - EM | Apprch - EMDR: $7,262 / 1 Bookings*. "emdr therapy" alone is $5,652 for 1,147 clicks and 0 Bookings*.
  - EM | Svc - Therapist Near Me: $3,663 / 1 (in-person intent; EM T1 also covers these terms).
  - EM | Apprch - CBT & DBT: $2,876 / 1.
  - EM | Svc - Marriage & Couples: $1,848 / 5.7 ($324 CPB).
  - Dec 8: Virtual spent $4,973 against its $3K budget.
- **Tom (2026-12-09): hold all Virtual changes; needs more data.** Re-check Virtual by ad group once Dec 9+ bookings are in.
- Proposed (awaiting Tom): pause Virtual EMDR, CBT & DBT and Therapist Near Me (~$1.7K/day, ~3 Bookings* in 8 days); add exact negatives for clear competitor names (headway, thrivecare, new directions mental health, bluebonnet trails, spindletop, ...). Person names: roster check.

## Tier 1 TT Phrase routing check after the Dec 7 cleanup (2026-12-09, read-only)
- Tom: keep Broad broad for now; for Phrase, make sure search terms land in the right ad groups.
- Dec 8-9 (Dec 9 partial): $2,897 spend, of which $1,043 has visible search terms.
  - About 95% of visible spend sits in the ad group whose keywords match the term (city terms in the city group, the service/specialty word in its group).
  - The ~5% flagged were mostly ties between two groups ("children's trauma therapy": Trauma vs Child). No clear misroutes.
  - Terms with words outside the group's keywords: 71% of visible spend, down from 89% on Dec 1-6. Most are harmless (cities, modifiers, the other service word in Loc groups).
- **APPLIED 2026-12-09 via API (Tom approved):** 135 more ad-group phrase negatives (85 other-group words, 29 generic, 14 location, 7 costly), covering $135 of Dec 8-9 visible spend. Same rules as Dec 7: never the group's own keyword words, price words or anything that booked. List: scratchpad ph/plan2.json. Then removed "men" from PH | Spec - Anger Management (Tom: keep men's anger management), so 134 remain.
- Phrase on the tCPA portfolio: impressions down from ~48-54K/day (Dec 3-4) to ~15K (Dec 7-8); spend ~$2K/day.

## Restructured states: spend check, Michigan tCPA raise, campaigns still on account goals (2026-12-09)
- Weekday spend per day, pre-restructure (Nov 2-20) vs after (Dec 7-9):
  - Michigan: ~$590-1,085 down to ~$354 (budget $2,000). CPB ~$212. Search IS 24%, 76% lost to rank.
  - Pennsylvania: ~$1,130-1,690 vs ~$1,437 (budget $1,600). CPB ~$499 (Dec 7-9 bookings still filling in). 76% lost to rank.
- **APPLIED via API (Tom: raise tCPAs if spend hasn't increased):** Michigan campaign tCPA $200 -> $240; 8 EM ad-group tCPAs $240 -> $290. PH groups use the campaign target.
  - Pennsylvania held: spend is back near pre-Thanksgiving levels and close to budget.
  - Michigan's EM groups also lose exact auctions to EM T1 (open item: exclude MI/PA from EM T1).
- Campaigns still bidding on ACCOUNT goals instead of E1+E4 (account default includes Event 1, Phone Call, and CallRail / mobile / smart click-to-calls; Event 4 is not in it):
  - GGL_NBD_GSE_ExactMatch_Tier 1: $47.9K/30d. Portfolio "EM Tier 1 Only | tCPA | Account Goals", tCPA $50. 970 "conversions", of which 763 are CallRail click-to-calls. E1+E4: 232.8 = $206 CPB.
  - GGL_NBD_GSE_ExactMatch_Tier 1_PsychMedication: $19.4K. Portfolio "EM Tier 1 Psychiatry | Account Goals", tCPA $38. 470 conversions. E1+E4: 99.4 = $195 CPB.
  - GGL_NBD_GSE_Geo_Massachusetts: $7.4K. Campaign tCPA $40. 180 conversions. E1+E4: 15 = $490 CPB.
  - The 4 GGL_NBD_GSE_Geo_USA_Therapy_LC campaigns are also on account goals, but are enabled with $0 spend in 30 days.
  - Proposed (awaiting Tom): move to custom goal 6454999336 (E1+E4) with E1+E4-based targets. Expect a learning reset.
  - **Tom (2026-12-09): leave EM Tier 1 and EM Tier 1 Psych on account goals for now; change Massachusetts.**
  - **APPLIED via API:** Geo_Massachusetts moved to campaign-level goal "CG: Event 1 & Event 4" (6454999336); tCPA $40 -> $250 (E1+E4 basis; recent CPB $490, so expect lower spend). Verified.
  - Note: the repo client always sends partialFailure, which conversionGoalCampaignConfigs:mutate rejects, so this call was sent directly.

## Texas restructure draft (2026-12-10, not built)
- GGL_NBD_GSE_Geo_Texas (18607585805), 90 days (Sep 11-Dec 9): $145.6K, 581.7 Bookings*, CPB $250. Max Conversions, no target CPA, $4,400/day budget.
- Broad drives it: 163 broad keywords = $103.0K / 402.4 bookings ($256); 121 phrase = $20.8K / 92.7 ($224).
- Office-city searches (38 Texas office cities) = 32% of visible search-term impressions, 45% of visible cost, 68% of search-term bookings (all_conversions, Event 1/4).
- Texas = 24% of ExactMatch Tier 1 impressions (user location), so EM groups here overlap EM T1 like MI/PA.
- Draft: 42 new groups (11 EM, 19 PH themes, 12 PH Loc metro groups), 612 keywords (44 exact). EM picked by volume (est. Texas searches >= 2,500 / 90d from EM T1 x 24% / 15% IS). Online/virtual terms left out. Every converting Texas keyword is covered except "behaviour analyst".
- Keep: 6 PH | Ins carrier groups and Payers - Tricare. Pause the other 20 old groups after new ads are approved.
- File: docs/drafts/texas_restructure_draft_2026-12-10.csv. (updated to what was built).
- BUILT 2026-12-10 (Tom: "we basically break even in texas, fine testing pausing broad"; make sure insurance is covered):
  - 31 new PH groups created PAUSED (19 themes, 12 Loc metro groups, Ins - General Insurance), 574 phrase keywords, 1 RSA each (PA templates, "Pennsylvania" -> "Texas"). Cross-negatives on Find a Therapist / Counseling / Psychologist. No target CPA added.
  - EM groups NOT built: the shared list "EM Negatives | Exclude on Tier 1 States" (2,474 exact) already sends those exact searches to ExactMatch_Tier 1, so they would be blocked (same as the Tier 1 Phrase/Broad decision).
  - Dropped 2 keywords blocked by the "All campaigns" broad negatives: "kids therapist" (kids), "same sex couples counseling" (sex).
  - Insurance: 148 phrase keywords added to the live PH | Ins carrier groups and Payers - Tricare (e.g. "therapy that takes X", "therapists that take X", "couples therapy X", "marriage counseling X", "tricare therapy"). Visible Texas insurance searches the groups missed (90d): Tricare $975 / 19 bookings, BCBS $519, general insurance $407, Medicare $337.
  - Pending (background script tx/switch.py): when all 31 ads are approved, enable the 31 groups and pause the 20 old groups (all 163 broad keywords). Keeps: 6 PH | Ins carrier groups, Payers - Tricare. Paused list saved in scratchpad tx/paused_old.json.

## Florida restructure (2026-12-10, built paused)
- GGL_NBD_GSE_Geo_Florida (12079161569), 90 days (Sep 11-Dec 9): $98.1K, 368.2 Bookings*, CPB $266. Max Conversions, tCPA $240, budget $2,500/day.
- Broad 185 keywords = $67.7K / 269.4 bookings ($251); phrase 33 = $17.6K / 64.8 ($272).
- Office-city searches (14 FL offices) = 33% of visible search-term cost, 49% of search-term bookings.
- Draft (same template as Texas): 30 PH groups (21 themes incl. Person-Centered & Humanistic, Parenting, Insomnia; 8 Loc metro groups; Ins - General Insurance), 400 phrase keywords. No EM groups (FL has the "EM Negatives | Exclude on Tier 1 States" list). Every converting FL keyword covered.
- Insurance: same 14 phrasing patterns as Texas for each carrier (+ Florida Blue), Tricare extras into Payers - Insurance. Missed visible FL insurance searches (90d): general insurance $380, Tricare $330, others ~$380; 1 booking total.
- Plan on switch: pause 19 old groups (all broad), plus the broad "caring therapists davie" in Payers - Insurance. Keep 6 PH | Ins groups and Payers - Insurance (Tricare West).
- File: docs/drafts/florida_restructure_draft_2026-12-10.csv. Awaiting Tom.

- **BUILT 2026-12-10 (Tom approved "build Florida the same way"):** 30 PH groups created PAUSED (402 phrase kws, 1 RSA each from the PA template with "Florida", no tCPA, no EM groups - EM Negatives list routes exact to EM T1). Dropped 6 kws blocked by existing negatives: "where can i find a therapist", "how to find a therapist", "where to find a therapist", "kids therapist", "somatic therapy", "same sex couples counseling".
  - Insurance (live now): 151 phrase kws added to the 6 PH | Ins carrier groups (incl. Florida Blue variants in BCBS) and Tricare phrasings to Payers - Insurance.
  - Pending switch on ad approval: enable the 30 new groups; pause all other enabled groups except PH | Ins -* and Payers - Insurance; pause broad "caring therapists davie" in Payers - Insurance. List saved to scratchpad fl/paused_old.json.
- **Texas switch APPLIED 2026-12-10 ~17:06:** all 31 ads approved; 31 new PH groups enabled; 20 old groups paused (all broad kws with them): Apprch - Christian/DBT/EMDR; Service - Adolescent, Adult, Child/Kid/Pediatric, Child/Psychology, Family, Individual, Marriage, Near Me, Psychology, Relationship, Teen, Therapy; Special - Anxiety, Grief/Loss, LGBTQ, Men, Trauma. PH | Ins groups and Payers - Tricare kept. Reversal list: scratchpad tx/paused_old.json. Judge from ~Dec 17 vs $250 CPB.

## Call-tracking audit + NICE request (2026-12-10, read-only)
- Florida switch STOPPED at Tom's request ("hold off"): 30 new FL groups stay paused, old groups/broad still live, 151 insurance phrases already live. Resume with scratchpad fl/switch.py when Tom says.
- Audit of 23 live campaigns vs CallRail export + Paid Search Mapping: `docs/drafts/tracking_audit_2026-12-10.md`. Key: Tier 1 Virtual pool landing param has a "Virtual: " prefix (no calls tracked); Tier 1 Broad + Virtual pools forward to their EXT NICE numbers; PMAX T3T4 sheet row has B2B numbers; PA BroadMatch row has no numbers; EXT NICE missing from sheet for EM T1/T2/T1 Psych/T2 Psych/SC; NC EXT wrong in sheet; MA has two pools on one utm; Brand has no call asset; text on for FL/GA/MI EXT.
- 2026-12-10: Tom fixed the Tier 1 Virtual pool landing param in CallRail (now `utm_campaign=24470038992`). Carlos confirmed the Tier 1 NICE numbers are live: Phrase 1/2 = 855-973-6600/7422, Broad 1/2 = 855-973-6925/7596, Virtual 1/2 = 855-973-7227/7711 ("1" = pool, "2" = EXT, matches Paid Search Mapping). To do in CallRail: Broad pool forward 855-973-7596 -> 855-973-6925; Virtual pool forward 855-973-7711 -> 855-973-7227; then swap QA.
- B2B-reserved states (no paid D2C): KS, CA, AK, OK, NM; NY cleared. Still spending Dec: Region PsychMedication LC in OK + NM, ExactMatch T1 PsychMedication in CA (not yet changed, awaiting Tom). CO + NY EXT NICE numbers confirmed in sheets; Tom building CallRail EXT. NY EXT built 2026-12-10: "GGL_NBD_GSE_Geo_New York - EXT" 804-637-3649 -> NICE 855-601-7195 (Google Ads Assets, recording on, text off); not yet attached as a call asset. CO EXT built 2026-12-10: "Paid Search - GGL_NBD_GSE_Geo_Colorado - EXT" 804-835-6132 -> NICE 855-778-5531 (Google Ads Assets, recording on, text off); not yet attached.
- Colorado + New York restructure drafted (not built): `docs/drafts/colorado_newyork_restructure_draft_2026-12-10.md` (+ CSV). CO pool NICE 833-966-4281 confirmed correct.
- Insurance carriers by state (from thriveworks.com dropdown, Tom 2026-12-10): `docs/context/insurance_by_state_2026-12-10.md`. NY: Highmark BCBS WNY only, no traditional Medicare, Tricare East out-of-network.
- New state campaign candidates (TT utilization vs coverage): `docs/drafts/new_state_campaigns_2026-12-10.md`. Recommend Colorado, Oregon, New York; next New Mexico, Nevada.
- Paused campaigns with live CallRail numbers: `docs/drafts/paused_campaign_tracking_2026-12-10.csv`.
- NICE ticket draft (18 numbers): Tier 2 + Tier 3 Tier 4 TalkTherapy Broad/Phrase/Virtual, plus Virtual versions of PMax Psychiatry, TalkTherapy, TalkTherapy T3T4 (Tom approved 2026-12-10; Tom to submit): `docs/drafts/nice_ticket_tier2_tier34_2026-12-10.md`.

## Colorado + New York restructure build (2026-12-10, Tom approved: $1,500/day each, tCPA $250 on E1+E4, Kaiser + Tricare West in CO, PMax unchanged)
- **Colorado (15151357663), built, campaign still PAUSED:** 32 new PH groups (19 service/specialty, 6 location, 7 carrier groups incl. Kaiser Permanente and Tricare West), one ad each, 635 phrase keywords + cross-negatives. 9 old enabled groups paused. Dropped "kids therapist" and "same sex couples counseling" (blocked by account negatives). Exact searches stay with EM Tier 2 via the existing EM negative list.
- **New York (22369838553), partial, campaign still PAUSED:** 41 groups (25 PH + 16 EM) and 41 ads created. Keywords NOT added yet: Explorer API daily write quota hit ~11:34 AM PT. Pending: 418 phrase + 132 exact keywords + 18 phrase negatives, and pausing 53 old groups. Editor import with exactly these rows: docs/drafts/ny_editor_import_2026-12-10.csv.
- **Completed 2026-12-10/11:** Tom imported the NY Editor file (418 phrase + 132 exact + 18 negatives; 53 old groups paused), switched NY goal to E1+E4, swapped both call assets to CallRail EXT (CO 804-835-6132, NY 804-637-3649) and enabled both campaigns. Dec 11 via API: CO budget 15328426775 $500 to $1,500 and portfolio 11958660374 tCPA $230 to $250; NY moved off ROAS portfolio 11510090330 to standard Max Conversions tCPA $250 on new standalone budget 16175479126 ($1,500); old NY budget 14517887279 and ROAS portfolio now unused.
- **Ad fix 2026-12-11:** CO and NY "PH | Ins - UnitedHealthcare & Optum" ads were disapproved (Destination not working): my build used /insurance/unitedhealthcare/. Changed both to /insurance/united-healthcare-optum/ (the URL every other UHC ad uses); back in review. All other 71 CO/NY ads approved.

## Florida switch + Massachusetts CPC cap (2026-12-11, Tom approved)
- **Florida switch applied:** all 30 new FL ads approved; 30 new groups enabled, 18 old groups paused (with their broad keywords) plus "caring therapists davie". Carrier groups and "Payers - Insurance" stay live. Undo list: scratchpad fl/paused_old.json. Judge from ~Dec 18 against $266 CPB.
- **Massachusetts CPC cap:** after the Dec 9 switch to E1+E4 with a $250 standard tCPA, avg CPC jumped from ~$5 (Sep-Dec 8 avg $5.08) to $16.84 / $20.63 / $25.01 (Dec 9-11), ~$2K/day on a $1,000 budget, 1 booking. Moved the campaign to new portfolio TARGET_CPA 12384706131 ("...Massachusetts tCPA $250 CPC cap $10"): target $250, CPC bid ceiling $10.
- **$10 CPC cap added to Colorado and Michigan (Dec 11, Tom approved):** Colorado portfolio 11958660374 now tCPA $250 + $10 ceiling. Michigan moved from standard Max Conv tCPA $240 to new portfolio TARGET_CPA 12386369158 ("...Michigan tCPA $240 CPC cap $10"); its 8 EM ad-group targets ($290) kept. Dec 11 partial-day CPCs before the cap: CO $11.28, MI $11.00.
- **Florida $10 CPC cap (Dec 11, Tom approved):** moved from standard Max Conv tCPA $240 to new portfolio TARGET_CPA ("GGL_NBD_GSE_Geo_Florida tCPA $240 CPC cap $10"), target unchanged. Recent avg CPC $7-10.
- **Texas $10 CPC cap (Dec 11, Tom approved):** added $10 ceiling to its own portfolio 11871328392 ("TW Non-Brand | Texas | MaxConv | Custom Goals", Texas only). Note: that portfolio already carries a $250 target CPA (earlier notes said "no target" - wrong). Avg CPC Sep-Dec 9 $6.97; Dec 4-11 $7.12-9.52.

## Weekend / off-hours control (checked 2026-12-11, read-only)
- Weekends are controlled by **campaign ad schedules** (account time zone America/New_York), not a script or rule: no campaign status changes on weekends in the last 30 days of change history (only Tom/API changes).
- Weekdays only: FL, GA, MI, VA, BroadMatch T3T4 (8-18); TX + all 3 PMax (8-19); MA, CO (8-22); NY (8-19/20, Thu 10-19); Region PsychMedication (8-17); PA, SC (9-18); NC (9-22); 4 Geo_USA_Therapy_LC (7-21, not spending).
- Run weekends (Mon-Fri 8-23, Sat-Sun 8-18): EM Tier 1, Tier 2, T3T4, T1 Psych, T2 Psych, and Tier 1 Phrase/Broad/Virtual. Brand runs 24/7.
- **2026-12-11 (Tom approved): weekend on for all search campaigns, PMax stays weekday-only.** Added Sat + Sun 8am-6pm ET schedules (same as Tier 1) to 13 weekday-only search campaigns: FL, GA, MI, VA, TX, MA, CO, NY, PA, SC, NC, BroadMatch T3T4, Region PsychMedication. Weekday hours unchanged. Skipped the 4 non-spending Geo_USA_Therapy_LC. 26 criteria; resource names in scratchpad wk/weekend_added.json (remove those to revert).
- Scripts and automated rules aren't visible through the API; a holiday-pause script may exist (Tools > Bulk actions > Scripts).

## Target CPA increases on sub-$250 campaigns (2026-12-13, Tom approved)
Basis: Dec 5-11 Bookings* CPB (bookings complete). Non-brand $251.7K / 803 / $313.
- Exact Match Tier 3 Tier 4 ($215 CPB): $200 to $220.
- South Carolina ($222): $240 to $265; ad group Child/Kid/Pediatric $190 to $210.
- Exact Match Tier 2 ($229): $200 to $220. Therapist Near Me $300 to $330; Therapy Grouped $200 to $220. Six leftover overrides at $15/$38 (Christian, EMDR, Shreveport, Child/Teen Grouped, Addiction, Grief/Loss: ~$30/week, starved) set to $220.
- BroadMatch Tier 3 Tier 4 ($229): $200 to $220; Child/Kid/Pediatric $150 to $165.
- Exact Match Tier 2 Psych ($233): $200 to $220.
- Michigan ($204): portfolio 12386369158 $240 to $265 ($10 cap kept); 8 EM groups $290 to $320.
- Texas ($249): portfolio 11871328392 $250 to $275 ($10 cap kept).
- Not changed: New York ($210 on 2 bookings, live since Dec 11; $250 target set Dec 11).
- Tier 1 Phrase since its Dec 7 tCPA switch (Dec 7-11): $8.7K / 34.0 / $254 CPB (Dec 1-6: $11.7K / 9.3 / $1,258). Broad Dec 7-11: $14.6K / 44.1 / $331. Both on shared portfolio 12374759252 ($250, $6 cap), losing 82-88% IS to rank; Phrase spend sliding ($2.1K to $1.2K/day). Recommendation pending Tom.

## Exact Match Tier 1 + Tier 1 Psych moved to E1+E4 (2026-12-13, Tom approved, $250 target)
- Before: both on account goals (click-to-calls, CallRail calls, website calls, directions + Event 1; no Event 4), bidding on ~4x real bookings (e.g. EM T1 Dec 10: 53.3 "conversions" vs 14.6 Bookings*). Targets $50 (EM T1) / $38 (Psych).
- Now: campaign-level custom goal 6454999336 (E1+E4) on both. Portfolio 11842035263 (EM T1) and 11839984687 (Psych) target $250 (set to $350 first from a typo, corrected to $250 within minutes); CPC caps kept ($15 / $16). Renamed "... | tCPA $250 | E1+E4 | $15 cap" / "$16 cap".
- 9 ad-group overrides set to the campaign target (were $38-85, set against the old goal): EM T1 Christian, Child Therapist, Marriage Counseling Near Me, Couples Therapy, Behavioral Health, Therapist Near Me; Psych Psychiatry, Psychiatrist Near Me, Psychiatrist. Now $250.
- Baseline Dec 5-11: EM T1 $17.4K / 61.8 / $282 CPB; Psych $5.7K / 22.5 / $253. 30-day: $206 / $195. Expect a ~1 week learning period; judge from ~Dec 21.

## New-campaign call tracking: shared DEFAULT numbers (2026-12-16, Tom)
- Tom: skip per-campaign NICE + CallRail setup. New campaigns use "Paid Search - GGL - DEFAULT - LP" 833-966-4286 and "- EXT" 833-966-4278 (NICE ID 10597447; already in Paid Search Mapping row 33). 18-number NICE ticket superseded, not submitted.
- Plan (docs/drafts/new_campaign_tracking_default_2026-12-16.md): one CallRail website pool keyed on custom landing param `tw_pool=ggl_default` (forward 4286) + one Google Ads Assets EXT (forward 4278). New campaigns get a campaign tracking template = account template + `&tw_pool=ggl_default`, and the shared EXT as call asset. Mapping row per campaign with DEFAULT numbers.
- **2026-12-29 (Tom, final): new campaigns use CallRail's default Google website swap (no custom pool or tw_pool tracking template needed). Call assets (and location/call assets) use the DEFAULT EXT 804-429-2209 ("Paid Search - GGL - DEFAULT - EXT", forwards to NICE 833-966-4278, recording on, texts off, source Google Ads Assets).**
- 2026-12-16: Tom submitted the DEFAULT numbers to CallRail; waiting on CallRail to complete the ticket adding the swap numbers. Confirm the pool's landing param before building templates.

## Goal bug fixed: call categories still biddable on EM T1, EM T1 Psych, Massachusetts (2026-12-16)
- Cause (my API switches Dec 9 MA, Dec 13 EM T1/Psych): set campaign custom goal 6454999336 (E1+E4) but left the campaign's 5 standard goal categories biddable (PHONE_CALL_LEAD web + call-from-ads, BOOK_APPOINTMENT web, CONTACT call-from-ads, QUALIFIED_LEAD web). The bidder counted CallRail click-to-calls + website Phone Calls on top of E1+E4.
- Effect: EM T1 Dec 14 = 101 "conversions" vs 21 bookings; with the $250 target (old $50 x ~4.3 = ~$217/booking) it bid up: $3.1K/day to $12.1K (Mon) / $12.0K (Tue), CPC ~$7 to ~$11.50. EM T1 Psych $1.0K to $4.0K/day. Same bug explains MA's Dec 9-11 CPC spike ($5 to $17-25) and $2K/day since.
- Fixed 2026-12-16 ~1pm ET: 15 categories set non-biddable. All enabled spending campaigns now have 0 biddable standard categories (only the 4 non-spending Geo_USA_Therapy_LC remain on account goals).
- Lesson for API goal switches: set goal_config_level CAMPAIGN + custom goal AND set every campaign_conversion_goal biddable=false; verify with metrics.conversions by conversion_action the next day.

## Target tightening after the Dec 14-15 overspend (2026-12-16, Tom approved)
Mon Dec 14: $74.6K / 213 Bookings* vs ~$50K/day the week before (mostly the goal bug above).
- EM Tier 1: portfolio 11842035263 $250 to $225, CPC cap $15 to $10 (renamed "... tCPA $225 | E1+E4 | $10 cap"); its 6 ad-group targets to $225. 30-day CPB $224.
- EM Tier 1 Psych: portfolio 11839984687 $250 to $200, cap $16 to $10; 3 ad-group targets to $200. 30-day CPB $196.
- EM Tier 2: back to $200 (from $220); Therapist Near Me $330 to $300; other overrides $220 to $200.
- South Carolina: back to $240 (from $265); Child/Kid/Pediatric $210 to $190.
- PMax Psychiatry $250 to $225 (Mon CPB $335; Dec 5-11 $297). PMax TalkTherapy Tier 3 Tier 4 $250 to $225 (Mon $328; Dec 5-11 $292).
- Unchanged: Massachusetts ($250 + $10 cap; watch after the goal fix), PMax TalkTherapy V2 ($210), Tier 1 Broad/Phrase portfolio, Virtual (hold).

## Push spend up in NY, Texas, Colorado (2026-12-16, Tom asked)
- Dec 14-16: all three rank-limited, 0% lost to budget. TX IS 32% (68% lost rank), $1.5K/day vs $4.4K budget, CPB $183 after switch. CO IS 11%, ~$370/day vs $1.5K, 0 bookings since relaunch. NY IS 13%, ~$550/day vs $1.5K, CPB $305 (2 days).
- Texas portfolio 11871328392: $275 to $325, CPC cap $10 to $15.
- Colorado portfolio 11958660374: $250 to $325, cap $10 to $15; its 32 ad-group targets $250 to $325.
- New York: campaign $250 to $325 (standard strategy, no cap); its 41 ad-group targets $250 to $325.
- Watch: spend should rise over 2-3 days; if CPB climbs past ~$300, step back to $300.

## Booking-flow pause + Virtual tCPA + NY push + Massachusetts terms (2026-12-17)
- **All campaigns paused by Tom 9:43am ET** (web UI) for a booking-flow issue: 25 campaigns incl. Brand and all 3 PMax. Only the 4 non-spending Geo_USA_Therapy_LC remain enabled. Re-enable the same 25 when the flow is fixed.
- **Virtual (24470038992): Manual CPC to Maximize Conversions, tCPA $500** (Tom). Campaign goal E1+E4, 0 biddable categories (verified). Earlier portfolio attempt (Dec 6-7, $250 + $6 cap) nearly stopped serving; this one has no cap. Budget $3,000.
- **New York: target $325 to $500** (campaign + 41 ad groups), to get spend to $1K+/day (Tom). Budget $1,500. It was rank-limited (IS 13%, 87% lost rank, ~$550-735/day).
- **Massachusetts search terms (Nov 17-Dec 16): $18.7K, 15.5 bookings, $1,207 CPB** (prior 90 days: $3.7K, 12, $307). Not restructured: 162 broad + 123 phrase keywords.
  - "Others - Mental Health" (broad): $7.7K / 1 booking, matching local agencies and navigational searches (CHD, BHN, MHA, Advocates, CCBC, Manet, DMH, street addresses, phone-number searches). "Service - Psychology": $4.5K / 3.5.
  - Only 37% of spend has visible terms; visible: $6.9K / 4 bookings; non-therapy terms $4.5K / 1.
  - Recommended: pause "Others - Mental Health" (and its broad keywords), then restructure MA like TX/FL.

## Massachusetts restructure (2026-12-17, campaign paused for booking-flow issue)
- Campaign GGL_NBD_GSE_Geo_Massachusetts (12079161578) rebuilt on the Colorado template; built while paused, ready to re-enable with the other 24 campaigns.
- 26 new phrase groups: 19 service/specialty (copied from Colorado, minus 'mental health near me', 'mental healthcare provider', 'mental specialist'), 6 location groups (Boston Metro, MetroWest, Worcester & Leominster, Attleboro, Salem, Springfield & Amherst), PH | Ins - General Insurance (no Tricare) and PH | Ins - Harvard Pilgrim & Tufts (new, -> /insurance-self-pay/).
- 6 existing PH | Ins carrier groups extended with Colorado phrasings + BCBS of Massachusetts terms.
- Totals now enabled: 32 groups, 704 phrase keywords, 18 ad-group phrase negatives, 32 ads (26 new in review, 6 approved). No keywords blocked by existing negatives.
- Paused all 15 old broad groups incl. Others - Mental Health ($7.7K/1 booking in 30d). List: scratchpad ma/paused_old.json.
- Bidding unchanged: portfolio tCPA $250, $10 CPC cap, E1+E4 only (call categories off since Dec 16). Budget $1,000/day.

## Booking-flow outage estimate (2026-12-21)
- Estimate in docs/drafts/booking_outage_lost_business_2026-12-21.md: Dec 17 9:43am -> Dec 21 11:40am, ~$130K planned spend not deployed, ~375 lost Google Ads bookings (range ~300-520). Ongoing: weekday ~$50K / 70-190 bookings, weekend ~$11K / 25-35.
- Brand is ENABLED again since Dec 18: $7.3K spent Dec 18-21, 0 bookings recorded.

## Tier 1 Psych restructure + Psych Phrase build (2026-12-29, Tom approved)
- Draft: docs/drafts/tier1_psych_restructure_draft_2026-12-29.md (+ .csv).
- ExactMatch_Tier 1_PsychMedication (23197002879): 18 new exact groups created PAUSED with one ad each (copied from the top Service - Psychiatry ad) and 121 exact kws; 2 kws added to the existing Psychiatrist / Psychiatrist Near Me groups. Switch once ads approve: enable the 18, pause EM | Service - Psychiatry and the enabled EM | Loc: city groups (pauses the 182 dropped kws). State: scratchpad psy/em_state.json.
- New GGL_NBD_GSE_Tier 1_Psych_Phrase (24680612147), PAUSED: 23 groups, 270 phrase kws, 23 ads; budget $1,000; new portfolio "TW Non-brand | Tier 1 Psych Phrase | tCPA $200 | E1+E4 | $10 cap"; goal = custom E1+E4 with all 5 standard categories biddable=false (verified 0 biddable); geo = TT Tier 1 9 states; schedule, language, 12 shared negative lists, 141 campaign negatives + 123 EM exact negatives, sitelinks/logo/images copied from EM Tier 1 Psych; call asset = DEFAULT EXT 804-429-2209.
- Dropped "child psychiatrist" (blocked by "child" in Therapy Terms | Exclude Psych-only).
- 2026-12-29: Psych Phrase ENABLED (Tom). Tom: do not exclude the Tier 1 states from Region_PsychMedication_LC yet.

## Tier 2 replication (2026-12-29, Tom asked; partly built, API daily quota hit ~10am PT)
- Geo: Tier 2 TalkTherapy = EM Tier 2 states minus SC (already in Tier 1 TT): AL, AR, CO, CT, IN, LA, MO, OH, TN. Tier 2 Psych = EM Tier 2 Psych states: AZ, AR, CO, CT, DE, DC, ID, IL, MI. Office cities from the CallRail/NICE sheet "K Working - GBP" tab (scratchpad t2/offices.json).
- EM Tier 2 (23019175118) restructured to the EM Tier 1 group set: 25 new groups PAUSED w/ ads, 16 same-named groups reused (tightened: 127 kws paused, 35 re-enabled, 175 added), extra T2 performers (2+ bookings) added by theme, city kws into Loc - SC/AR/LA. Special - Men/Women/Parenting kept. Until the switch, 76 kws ($2.1K/6 bookings per 90d) sit only in the paused new groups.
- EM Tier 2 Psych (23206449100): 11 new groups PAUSED (new EM Tier 1 Psych set, minus city groups), 72 kws; Spanish kept.
- Switch checklist (all 3 exact campaigns): docs/drafts/exact_match_switch_checklist_2026-12-29.md.
- New portfolios: "TW Non-brand | Tier 2 TalkTherapy | tCPA $250 | E1+E4 | $6 cap", "TW Non-brand | Tier 2 Psych Phrase | tCPA $200 | E1+E4 | $10 cap".
- GGL_NBD_GSE_Tier 2_TalkTherapy_Phrase (24680644754), PAUSED: settings, 12 lists, 483 criteria (incl. 259 EM Tier 2 exact negatives), assets + DEFAULT EXT, E1+E4 goal, 80 groups + 80 ads built (25 non-city copied from Tier 1 Phrase + 55 office-city groups). KEYWORDS NOT YET ADDED.
- Not yet built: Tier 2 TalkTherapy Broad ($1,000), Virtual ($750, tCPA $500, 56 office cities excluded), Tier 2 Psych Phrase ($500). Builder resumes from scratchpad t2/new_state.json after the quota resets (midnight PT).
- 34 of 55 city groups have no city landing page in the account; they use the state page or /find-help/individual-therapy/.

## Tier 2 replication, day 2 (2026-12-30 ~4:30am PT)
- All new ads approved. Exact switch done via API: EM Tier 1 Psych (18 new groups on; Service - Psychiatry + 35 city groups paused; 123 live kws), EM Tier 2 (28 on incl. 3 reused; 12 old paused; 273 live kws), EM Tier 2 Psych (11 on; Service - Psychiatry paused; 80 live kws).
- Tier 2 TalkTherapy Phrase (24680644754) build complete, still PAUSED: 776 phrase kws + 1,825 ad-group cross-negatives (copied from Tier 1 Phrase groups).
- Quota note: the Explorer token's daily cap is ~2,880 operations (not request size). Day 2 used it on the switch + Phrase keywords/negatives. Still to build after the next reset: Tier 2 TalkTherapy Broad, Virtual, Tier 2 Psych Phrase (~1,500-2,000 ops, fits in one day).

## Search-term review Dec 20-27 (2026-12-30, Tom approved negatives; NOT yet applied)
- Visible non-brand $47.4K / 181 bookings ($262); ~84% on therapy/psychiatry intent. Zero-booking core terms = holiday noise, not blocked.
- Approved: 14 practice names (incl. lyra; Tom: not in Lyra network) -> Competitor Terms list; gabapentin, propranolol, doxepin, psych -> Psychiatry Terms | Exclude Talk-Only; "independent health" on NY; "mediator"/"mediation" on Colorado; how to/how do/why/what are/what does on 3 PMax + Region Psych. 37 rows: docs/drafts/search_term_negatives_2026-12-30.csv.
- Tom (2026-12-30): add these after the next quota reset, before the Tier 2 Broad/Virtual/Psych Phrase builds.
- Blocked by API quota: the Explorer limit (~2,880/day) counts READ requests as well as changes, and was exhausted ~4:50am PT (retry in ~17.7h). Keep reads lean on build days.

## New-campaign SOP steps under the DEFAULT-number setup (2026-12-30)
- SOP (Inbound/Online SOP doc, Paid Search Campaign Launch): with DEFAULT numbers, skip NICE ticket, CallRail pool/EXT, swap ticket and workflow branch. Still required: a Paid Search Mapping row per campaign (A-E only; F-K blank because each number may appear once and the DEFAULT numbers sit on the "Paid Search (Default)" row). Online Channel Mapping maps Google paid search at channel level (no per-campaign row); Marketing Channel tab already has the DEFAULT number names.
- Added 2026-12-30 (Tom approved): rows 51-52 for GGL_NBD_GSE_Tier 1_Psych_Phrase (24680612147) and GGL_NBD_GSE_Tier 2_TalkTherapy_Phrase (24680644754). To add after tonight's build: Tier 2 TalkTherapy Broad, Virtual, Tier 2 Psych Phrase.

## Microsoft Ads: copy restructured campaigns (planned 2026-12-30, build after Google quota reset)
- Source: Tom's Microsoft Ads export 2026-12-30 (30 campaigns; active: Brand, BNG_NBD_GSE_ExactMatch_Tier 1 [exact, 6 groups], BNG_NRD_BSE_National-Tier1 [phrase, 6 groups, BudgetPaused]).
- Update: National-Tier1 (keep name) <- Tier 1 TT Phrase; ExactMatch_Tier 1 <- EM T1; ExactMatch_Tier 1_PsychMedication, ExactMatch_Tier 2, ExactMatch_Tier 2_PsychMedication <- restructured EM; Geo_Texas, Geo_Florida, BSE_Geo_Michigan/_Pennsylvania/_Massachusetts/_Colorado <- state restructures. Psych groups in the two Tier 1 campaigns get paused; live campaigns keep serving (add new groups active, pause replaced ones). Existing call extensions stay.
- Create (paused, call ext = Bing default 855-634-0967): BNG_NBD_GSE_Tier 1_Psych_Phrase, BNG_NBD_GSE_Tier 2_TalkTherapy_Phrase, BNG_NBD_GSE_Geo_New York. Tier 2 Psych Phrase only once built in Google.
- Not in Microsoft: Broad, Virtual (Tom). Google still gets Tier 2 TT Broad + Virtual + Tier 2 Psych Phrase tonight (Tom).
- Output: Microsoft bulk upload file for Tom to import.

## Tier 2 builds finished + negatives applied (2026-12-31 ~4:30am PT)
- 41 search-term negatives added (18 on shared lists, 23 campaign-level) as approved 2026-12-30.
- Built PAUSED, verified (E1+E4 goal at campaign level, 0 biddable standard categories, call asset 804-429-2209): GGL_NBD_GSE_Tier 2_TalkTherapy_Broad (24692686009, $1,000, 18 groups, Tier 2 TT portfolio $250/$6 cap), GGL_NBD_GSE_Tier 2_TalkTherapy_Virtual (24681522366, $750, 20 groups, tCPA $500, 56 office cities excluded), GGL_NBD_GSE_Tier 2_Psych_Phrase (24681522687, $500, 24 groups, 246 kws, portfolio $200/$10 cap). Tier 2 TT Phrase (24680644754) was completed 2026-12-30. All four Tier 2 campaigns still paused, awaiting Tom.
- Paid Search Mapping rows 53-55 added for Broad, Virtual, Psych Phrase.
- 2026-12-31: Tom turned on all four Tier 2 campaigns (enabled via API). Tier 2 TT Phrase ads approved; Broad, Virtual, Psych Phrase ads still in review at enable time.

## Microsoft Ads bulk files built (2026-12-31)
- docs/drafts/microsoft_ads_restructure_2026-12-31.zip: microsoft_ads_restructure_main.csv (21,988 rows) + microsoft_ads_restructure_switch.csv (12 rows). Microsoft bulk format (UTF-16 tab-delimited, Format Version 6.0, same columns as Tom's export); existing entities by their [ID], new ones by negative reference IDs.
- Main: 4 new PAUSED campaigns (Tier 1 Psych Phrase $150/tCPA $200, Tier 2 TT Phrase $150/$250, Tier 2 Psych Phrase $100/$200, Geo New York $150/$250; MaxConversions; states 4080-4129 Microsoft IDs, NY=4116 inferred from the postal-code ID sequence; schedules from Google; negative-list associations copied from Bing EM Tier 1 (TT) / EM Tier 1 Psych (psych); new Call Ad Extension (855) 634-0967 = Bing default). 11 existing campaigns updated: 552 new groups + 552 RSAs, 6,398 kws, 10,769 ad-group negatives, 3,014 campaign negatives (Google negatives not already in Bing), 21 same-name groups reused, 242 old groups paused in the 9 paused campaigns. Campaign status/bids/geo/call extensions on existing campaigns untouched.
- Switch file: pauses the 6 old groups in each live campaign (BNG_NBD_GSE_ExactMatch_Tier 1, BNG_NRD_BSE_National-Tier1); upload after the new ads pass editorial review.
- Not set by the file: campaign conversion goal (set E1+E4 in the UI on the 4 new campaigns, matching the "ConvAction = E1E4" campaigns).

## Spend vs distance to offices (distance_view, Aug 19 - Nov 16, 2026; non-brand)
- Distance from the user to the nearest location asset (cumulative buckets differenced): 41% of spend within 5 mi, 71% within 10 mi, 84% within 15 mi, 98% within 40 mi.
- CPB is flat across distance: $245-$273 in every band (Event 1-only CPB also flat, $760-$1,200, no trend). Same pattern for PMax and Search separately.
- Conclusion: spend is concentrated near offices, but near-office traffic books at the same efficiency as distant traffic, so an office-exclusion duplicate isn't supported on efficiency. The open question is incrementality (would near-office bookings happen anyway via GBP/organic?), which needs a geo holdout, not a duplicate campaign.
- Double-check (2026-11-17): distance_view total ($2,518k) reconciles with enabled non-brand spend ($2,523k); buckets are cumulative. CPC falls with distance ($4.90 at 1-5 mi, $3.44 at 20-25 mi, $2.71 at 35-40 mi, $1.02 at 40+ mi) while CPB stays flat, so Google is bidding up near offices because conversion rates are higher there. Every enabled campaign has location asset sets attached, so there's no internal control; the planned Tier 1 Virtual campaign (location assets excluded) is the first clean comparison.
- City report (geographic_view, 90d non-brand, $2.10M with city): spread across 13.9k cities; top 25 = 20% of spend, top 100 = 39%. CPB flat by city size ($249-$262 in every rank band). Top cities: Houston, San Antonio, Jacksonville, Philadelphia, Virginia Beach.
- Office vs non-office cities (90d non-brand, $2.10M with city; office cities from the SiteID Phone Numbers tab matched to the 340 active location-asset store codes, 16 codes unmapped): 262 office cities = 45% of spend and 46% of Bookings*, CPB $254, CPC $4.81. The other 13,654 cities = 55% of spend, CPB $259, CPC $3.83.
