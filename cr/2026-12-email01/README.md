# CRS | Email 01 of 06 — "Will solar pay for itself before you move?" (Dec 2026 – Jan 2027 series)

Source: Danilo's document `CRS_December_to_January_2027` (6 emails: day 1, 4, 8, 12, 16, 21). This folder is email 01.
Copy kept as written; two typo fixes only (repeated "during winter months"; "1,000's" -> "1,000s").

On 16 Dec Serhii stopped the running Historia 03 sends (email campaigns `6b225d4586c04b1580952567` and `6b225d4695b3a007c0a1adca` paused)
and asked for email 01 in three templates, launched today for a first batch of ~5,000.

## Layouts (A/B/C, same subject, preview and copy)

| | Template | Layout | Images |
|---|---|---|---|
| A | `6b22863281691484b635ee7a` | premium editorial: serif headline, whitespace, hairline rules, one dark CTA band | logo only |
| B | `6b2285d57e239b507f46e1cc` | plain letter (Historia 03 test leader) | none |
| C | `6b228672ee9692197d74cb8c` | premium light: forest hero with the two-estimate comparison | logo only |

Serhii asked mid-build for no images except the logo (deliverability), so the hero photo and the badge image were removed; trust marks are live text.
Premium without images, per current guidance: single column, generous whitespace, max two typefaces, restrained palette with one accent,
live-text CTAs and trust copy, ~70/30 text-to-image (HubSpot, Benchmark, Tabular, SitePoint).

Checks: SpamAssassin 0.0 on all three (no rule hits); widths 375/1280 without horizontal overflow (`qa/`); HTML 5–17 KB (Gmail clip 102 KB);
link domains certifiedrenewables.com, google.com (reviews), which.co.uk, tel:, mailto:; full footer with company, address, unsubscribe.
UTM `utm_campaign=crs_email01_solar_payback`, `utm_content=<a|b|c>_<element>`.

## Send

- **Today's batch: GHL email campaign `6b2286ae1cf7024392068954`** (A/B/C content test; version B doc `6b2286c6fbfdd9dbe246d485`, C doc `6b2287135c6af65beec2a155`).
  Audience: tag `camp:cr-hist03` (both ids, i.e. got Historia 03 on 10–15 Dec, not today) AND segment `engaged_last_30_days`
  AND NOT `hard bouced` / `hard bounced` / `invalid email/bounced` = 7,030. Test size 71% (~1,663 per version) sent 16 Dec 13:20 London;
  after 20 h the click-rate winner goes to the remaining ~2,040 (17 Dec ~09:20). Sender Ben at Certified Renewables <info@send.certifiedflippa.com>.
- **Workflow for later batches: `73ba74a6-aa16-44ba-b71d-29900b03eae5`**, published: tag `camp:crs-e01:go` -> tag `camp:crs-e01` -> drip 18/min ->
  bounce guard -> split 34/33/33 -> templates A/B/C. Enrol via GHL UI bulk "Add Tag". Exclude anyone who got today's campaign.
- Why a campaign for today: enrolling 5k contacts in a workflow needs per-contact tagging through the MCP; a campaign with a tag segment does not.

## Result of the test group (16 Dec, 14:00 UTC, 40 min after send) and decision

| Version | Sent | Delivered | Open | Clicks | CTR | Bounce |
|---|---|---|---|---|---|---|
| A premium editorial | 1,648 | 1,638 | 21.2% | 14 | 0.85% | 0.61% |
| B plain letter | 1,654 | 1,647 | 32.7% | 25 | 1.52% | 0.42% |
| **C premium light** | 1,660 | 1,654 | 26.5% | **79** | **4.78%** | 0.36% |

Variation stats: campaign sourceIds A `VtCSt3skIiFR3e76Ws3j`, B `uem1fj9b4Kf6B7FTHDZY`, C `nyx22CovKK7TKtYfCLiu` (`get-campaign-stats` source `email-campaigns`).

**Decision (Serhii):** C layout for all templates of the series; workflow `73ba74a6` set to C 100% (A/B paths at 0%).
Subject and preview were identical in all three versions, so "B's subject/preheader" = the series' own subject/preview lines from Danilo's document.
Emails 02–06 are to be built in the C layout: forest hero with headline + the email's key offer as a two-box comparison + CTA, letter body,
reviews block, live-text trust marks, logo as the only image.
