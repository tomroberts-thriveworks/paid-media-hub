# New campaigns: shared DEFAULT tracking (2026-12-16)

Replaces the 18-number NICE ticket (`nice_ticket_tier2_tier34_2026-12-10.md`, not submitted).
New campaigns use the existing Google default NICE numbers instead of their own.

## The numbers (already in Paid Search Mapping, row 33 "Paid Search (Default)")
| Use | NICE number | Name | NICE ID |
|---|---|---|---|
| Website pool (LP) | 833-966-4286 | Paid Search - GGL - DEFAULT - LP | 10597447 |
| Call asset (EXT) | 833-966-4278 | Paid Search - GGL - DEFAULT - EXT | 10597447 |

## CallRail: build once (Tom)
1. **Website pool** "Paid Search - GGL - DEFAULT - LP": Create Number > Website pool, forwards to **833-966-4286**.
   - Source: Landing Params = `tw_pool=ggl_default` (a custom tag only the new campaigns carry, so it can't collide with the existing per-campaign `utm_campaign=<id>` pools).
   - Recording on, text off, opt out of message routing, per the SOP.
2. **EXT** "Paid Search - GGL - DEFAULT - EXT": Create Number > Somewhere else > Google Ads Assets, 804 area code, forwards to **833-966-4278**. Recording on, text off.
3. Send me the EXT's CallRail number; it becomes the call asset on every new campaign.
4. First check CallRail doesn't already have numbers forwarding to 833-966-4286 / 4278; if it does, reuse them.

## Google Ads: per new campaign (me, when each is built)
- Campaign tracking template = the account template plus `&tw_pool=ggl_default`:
  `{lpurl}?campaignid={campaignid}&adgroupid={adgroupid}&creative={creative}&matchtype={matchtype}&network={network}&device={device}&keyword={keyword}&utm_campaign={campaignid}&utm_source=google&utm_medium=cpc&tw_pool=ggl_default&gclid={gclid}&wbraid={wbraid}&gbraid={gbraid}`
- Call asset = the shared DEFAULT EXT CallRail number.
- Mapping sheet: add a row per campaign (ID + name) with the DEFAULT LP/EXT numbers in the LP and EXT columns, so spend still maps to the right channel.

## Trade-off
NICE reports these calls as "Paid Search (Default)", not by campaign. Campaign-level call results then come from CallRail (pool visitor + gclid) and the Event 4 upload, not from NICE number. Fine for testing; a campaign that becomes a long-term fixture can still get its own numbers later.

## Campaigns that would use it
Tier 2 and Tier 3 Tier 4 TalkTherapy Broad / Phrase / Virtual (6), PMax Virtual x3 (Psychiatry, TalkTherapy, TalkTherapy Tier 3 Tier 4), Oregon.
