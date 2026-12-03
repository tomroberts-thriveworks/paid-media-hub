# Data sources reviewed (2026-11-09, via Google Drive connector)
Note: the connector returned tab structure and sample rows only, not full tables. Anything quantitative needs a CSV export.

## 1. EMT Dashboard (management reporting workbook) - only the SOP tab reviewed
- Nearly every data tab is updated manually (download + "drag formula"), by Diego Spaudo (backup Kaitlin; Bing backup Melanie; Marketing x BizOps x COE workbook owned by Afton Boyd).
- Weekly (Monday): GA, GA transactional traffic, GA email submissions, Trans. web traffic, Qual vs Unq calls, Qualified (no availability) calls, First-time callers [IB & OB], Paid Social reporting, All emails, TT vs Psych first bookings.
- Daily M-F: **SEM Ads** (cost downloaded from Google), **SEM Ads 2.0** (checks conversion action "Local search ad click..." present; purpose unclear), Conversion action by Day, All Calls [IB only], ROI tracker, PSG, Appts, **BING Ads** (cost downloaded from Bing).
- QA for SEM tabs: ensure BRD and NBRD campaigns show and ad cost isn't missing.
- Status-checker column showed 0 / #N/A / "52" for several weekly tabs while current week is 45 -> some tabs may be stale/broken (unverified).
- **PSG** (paid search Google granular, Looker table built by Nolan via marketing channel mapping sheet): about 90% close to trusted data. Location-asset phone numbers are shared across campaigns, so internal data cannot tie a call to a campaign. Only ONLINE bookings and WEBSITE phone calls+bookings attribute accurately by campaign.
- **Appts** (AMD = business appointment database): 10-15% of first bookings/new sessions have unknown marketing/master channel. The **ROI Tracker** re-proportions these and is the best source for bookings/new sessions by channel (has state, most channels).
- **All Calls [IB only]**: new-client calls by phone number, master/marketing channel, state.

## 2. Optimization Tracker ("TW Copy: Thriveworks Locations + Optimization Tracker") - only tab "Old, Location targeting"
- Aug-Dec 2024 history of state-level location bid adjustments and conversion value rules.
- Value rule multipliers by state moved 0.5 -> removed -> 1.05-1.25 by Dec 2024 (e.g. GA 1.15, FL/NC/TX 1.25 on 12/12/2024). Location bid adjustments were mostly removed 12/3/2024.
- UNKNOWN whether value rules are still live. Check in account; they affect reported conversion value and value-based bidding.
- Real campaign names seen: GGL_NBD_GSE_Geo_<FullStateName>, GGL_NBD_GSE_Psych_GEO_Texas, GGL_NBD_GSE_Geo_USA_Therapy_LC, GGL_NBD_GSE_Geo_USA_LC, GGL_BRD_GSE_National, GGL_NBD_GSE_Geo _USA_P_Broad_LC, GGL_NBD_GSE_Region_PsychMedication_LC. (Full state names, "Psych", "LC" suffix: parser must handle.)
- Melanie's own framing: a rough starting point, built on fractional time.

## 3. Marketing Ad Spend Decision Calculator (~40 tabs; owner taehwan@)
- Tabs: TT/NP Spending Recos (tCPA tiers "$240 TCPA" and "$205 TCPA", keyed to LTV:CAC "High L:C"), LTV Cac (All States 1.87, VA 3.32), TT & NP (headcount, brand on/off, psychiatrist present), TT Board Callout, Hiring Recos/Model, Geo Expansion Matrix, Affiliate (VeryWell tiers/CPL), Blackout for B2B, Jun-25 State Update, utilization/intake-slot/headcount/first-booking data tabs for TT and NP, PS Ad Spend Regression, State List.
- Cross-check candidates once API is live: **John's Daily Paid Report** (state x day Google Ads spend + first bookings, ~4.7k rows) and **GGL First Bookings By Service** (weekly first bookings by state, channel, tactic, ~9.5k rows).
- Discrepancies vs onboarding guide: tCPA $240/$205 vs guide $200/$250; LTV:CAC all-states 1.87 vs guide 1.99 (date/definition unknown).

## State tiers (source of truth: Marketing Ad Spend Decision Calculator, tabs "TT Spending Recos" / "NP Spending Recos"; read 2026-11-16)
Tiers are supply tiers and differ by service line. The sheet also routes each state to campaigns; the account matched the sheet's routing when checked.
- **Talk Therapy Tier 1:** FL, GA, MA, NC, NJ, PA, SC, TX, VA
- **TT Tier 2:** CO, CT, IL, MI. **TT Tier 3:** AL, AR, AZ, LA, MD, MS, OH, OR, TN. **TT Tier 4:** DC, DE, IN, ME, MO, MT, NM, RI, WA. Blackout for B2B / do not spend: the rest.
- **Psychiatry Tier 1:** FL, NC, TX, VA. **NP Tier 2:** CA, GA, MA, NJ, PA. **NP Tier 3:** DE, IL, MD, MI, SC. **NP Tier 4:** AZ, CO, CT, DC, ID, IN, LA, NM, OH, OK, TN.
- Campaign names don't track tiers: GGL_NBD_GSE_ExactMatch_Tier 1 = TT Tier 1 minus SC, plus IL and MI (Tier 2). SC exact sits in ExactMatch_Tier 2. PMAX_TalkTherapy V2 = TT Tier 1 minus MA and PA, plus CT.
- Broad talk therapy Search is PAUSED for NJ and IL per the sheet (NJ is covered by PMax V2; IL has no broad or PMax).

## Conversion timing
- Bookings* (Event 1 + Event 4) are offline conversion uploads and appear in Google Ads 24-48 hours after the click/booking (Tom, 2026-12-03). The last 2 days always look short on bookings; judge CPB only on days at least 2 days old.
