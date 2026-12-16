> **Superseded 2026-12-16:** new campaigns use the shared Google DEFAULT NICE numbers instead (see new_campaign_tracking_default_2026-12-16.md). Do not submit.

# NICE number request — Tier 2 / Tier 3 Tier 4 TalkTherapy + PMax Virtual (draft)

Submit at: Thriveworks Helpdesk > Request a Service > WFM Request/Issues > Nice New Phone Number
(https://help.thriveworks.com/support/catalog/items/152), then G-chat Carlos Cardona.

Per the SOP each campaign (Broad, Phrase and Virtual for Tier 2 and for Tier 3 Tier 4 = 6 campaigns, plus a Virtual version of each of the 3 live PMax campaigns = 9 campaigns) needs 2 NICE numbers: one for the CallRail website pool and one for the Google Ads call
asset ("- EXT"). Names mirror the live Tier 1 numbers (e.g. "Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Broad").

---

**Subject:** New NICE numbers — Paid Search Tier 2 / Tier 3 Tier 4 TalkTherapy and PMax Virtual campaigns (18 numbers)

Hi Carlos — please create the 18 phone numbers below for new Google paid search (non-brand) campaigns. Please set each
one up exactly as the existing "Paid Search - GGL_NBD_GSE_Tier 1_TalkTherapy_Broad" number is set up (main IVR / COE
inbound, same skill). We only need new numbers so we can pull data and analyze call volume by campaign.

1. Paid Search - GGL_NBD_GSE_Tier 2_TalkTherapy_Broad
2. Paid Search - GGL_NBD_GSE_Tier 2_TalkTherapy_Broad - EXT
3. Paid Search - GGL_NBD_GSE_Tier 2_TalkTherapy_Phrase
4. Paid Search - GGL_NBD_GSE_Tier 2_TalkTherapy_Phrase - EXT
5. Paid Search - GGL_NBD_GSE_Tier 3 Tier 4_TalkTherapy_Broad
6. Paid Search - GGL_NBD_GSE_Tier 3 Tier 4_TalkTherapy_Broad - EXT
7. Paid Search - GGL_NBD_GSE_Tier 3 Tier 4_TalkTherapy_Phrase
8. Paid Search - GGL_NBD_GSE_Tier 3 Tier 4_TalkTherapy_Phrase - EXT
9. Paid Search - GGL_NBD_GSE_Tier 2_TalkTherapy_Virtual
10. Paid Search - GGL_NBD_GSE_Tier 2_TalkTherapy_Virtual - EXT
11. Paid Search - GGL_NBD_GSE_Tier 3 Tier 4_TalkTherapy_Virtual
12. Paid Search - GGL_NBD_GSE_Tier 3 Tier 4_TalkTherapy_Virtual - EXT

Marketing channel: Paid Search (Nonbrand) (Search). State: National.

PMax Virtual versions (one per live PMax campaign):
13. Paid Search - GGL_NBD_PMAX_Psychiatry_Virtual
14. Paid Search - GGL_NBD_PMAX_Psychiatry_Virtual - EXT
15. Paid Search - GGL_NBD_PMAX_TalkTherapy_Virtual
16. Paid Search - GGL_NBD_PMAX_TalkTherapy_Virtual - EXT
17. Paid Search - GGL_NBD_PMAX_TalkTherapy Tier 3 Tier 4_Virtual
18. Paid Search - GGL_NBD_PMAX_TalkTherapy Tier 3 Tier 4_Virtual - EXT

Marketing channel for 13-18: Paid Search (Nonbrand) (PMAX). State: National.

Thank you!

---

## Remaining steps after the ticket (SOP "Launching a new paid search campaign")
1. Create the campaigns in Google Ads, paused, and note each Campaign ID (needed for the CallRail landing param and the
   Paid Search Mapping row).
2. Marketing Channel tab: one row per new number name (state "Other"/National, channel, drag the orange formulas).
3. CallRail: per campaign, a website pool (landing param `utm_campaign=<campaign id>`, no prefix, no spaces — the
   Tier 1 Virtual pool is broken by a "Virtual: " prefix), forwarding to its own NICE number; recording on, text off;
   then the swap-target bulk ticket to CallRail support; then a "- EXT" Google Ads Assets number forwarding to the EXT
   NICE number.
4. Paid Search Mapping tab: one row per campaign, pool NICE in H/I, EXT NICE in J/K, no CallRail numbers.
5. CallRail workflow branch for each `utm_campaign` dialing the pool NICE number.
6. Attach each "- EXT" number as the campaign's call asset in Google Ads; swap QA in a fresh browser before enabling.
