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

## Roll-out order for the rest of the list (oldest last email first, ~10k/day)

Workflow `73ba74a6` (C 100%) drips 15/min on Thu 17 Dec (≈8.1k + ~2k campaign winner remainder ≈ 10k), back to 18/min from Fri.
Enrol by adding tag `camp:crs-e01:go` (GHL UI bulk action), groups in this order; tagging all at once is fine, the drip keeps the daily cap and order:

1. `camp:cr-hist02:wave2` AND NOT `camp:cr-hist03` AND NOT `camp:cr-hist02:wave2-skipped` — last email Historia 02, 8–10 Dec — 10,685
2. `camp #1 for all dec 2026` AND NOT `camp:cr-hist02:filtered-out` AND NOT `camp:cr-hist03` — last email Historia 02, 7–8 Dec — 12,801
   (≈3,587 of them got Historia 03 by email campaign on 16 Dec and cannot be told apart: campaigns do not tag)
3. `camp:cr-hist03` AND Last Email Opened before 16 Nov 2026 (or never) — Historia 03 by workflow, 10–15 Dec, not in today's Email 01 batch — ≈12.8k
Total ≈36k → about 4 sending days, then Email 02.

### 16 Dec evening: roll-out switched to email campaigns (no tagging)

Serhii asked me to do the enrolment myself; tagging ~36k contacts through the MCP is not workable (~23k tokens per 100 contacts),
so the three queues run as batch email campaigns from template C (`6b228672ee9692197d74cb8c`, content verified: 20 / 7 / 1 img, text identical).
Workflow `73ba74a6` stays published but empty (for small manual batches).

| Queue | Campaign | Audience (resolved at send time) | Est. | Schedule (London) |
|---|---|---|---|---|
| 1 | `6b22f31745ebd0d68d30da42` (src `Nt3q8SghldA2aAEBLJzK`) | wave2 AND NOT hist03 / wave2-skipped / bounce tags | 10,685 | Thu 17 Dec 09:00, 900/h (≈8.1k Thu, rest Fri morning) |
| 2 | `6b22f31ce049df1d37dd5414` (src `82t1wtpQKCgRC04iI9Zt`) | Dec list AND NOT filtered-out / hist03 / bounce tags | 12,801 | Fri 18 Dec 12:00, 1,000/h (≈6k Fri, ≈7k Mon) |
| 3 | `6b22f31dc56a3a7c483f1cf5` (src `we1IE0kknQTXMqrg6uJI`) | hist03 AND NOT engaged_last_30_days AND NOT bounce tags | 13,092 | Tue 22 Dec 09:00, 1,100/h (≈9.9k Tue, rest Wed) |

Daily totals: Thu ≈8.1k + ~2k A/B/C winner remainder; Fri ≈8.6k; Mon ≈7k; Tue ≈9.9k; Wed ≈3.2k → then Email 02.

### 17 Dec: all traffic on C
Serhii: keep C (4.78% CTR) for every Email 01 send. The A/B/C campaign showed A as `isWinner` before the 09:20 winner send, so it was
paused at 08:52 London, versions A and B were overwritten with the C content (verified: text identical, 7 tracked links, 1 image),
and the campaign was resumed. The ~2,040 remainder therefore receives C whichever version GHL picks. Workflow `73ba74a6` = C 100%;
queue campaigns 1–3 = C only. Per-version stats from 17 Dec onward mix test (layout A/B) and remainder (layout C) under the A/B ids.

### 18 Dec: subject/preheader test on queue 2 (layout C everywhere)
Queue 1 open rate was 11.7% (corporate/risky audience). Serhii asked for 3 subject/preheader versions of C.
Old queue 2 campaign `6b22f31ce049df1d37dd5414` is PAUSED (do not resume: it would double-send). Replaced by
`6b24fae978b5ded752e497a2` (same audience, frozen; emailContent A/B with per-version subjects; campaign-level preview text cleared so each
version shows its own HTML preheader):

| Version | Subject | Preheader | File |
|---|---|---|---|
| A (control) | Will solar pay for itself before you move? | How being home at lunchtime could change your solar payback estimate. | `email01-c-light.html` |
| B | Cheaper winter charging for your battery? | Off-peak at night, free sun on brighter days. See what it could save you. | `email01-c-v2.html` |
| C | Two numbers worth knowing before winter | Panels alone vs panels with a battery: what each could save at your address. | `email01-c-v3.html` |

Test 50% (~6.4k, ~2.1k each) Fri 18 Dec 12:00 London; winner by open rate to the remaining ~6.4k at Mon 21 Dec 09:00 (testDuration 248,400 s).
Queue 3 (Tue 22 Dec) can take the winning subject/preheader: pause, edit, reschedule on Monday.

> **22 Dec correction:** the A/B/C and subject-test click results above are scanner clicks, not people; the audience is mostly global corporate addresses. See `research/2026-12-xmas-audit/README.md`.

## Final count, 23 Dec 11:05 UTC (`get-campaign-stats`)

Serhii re-sent the document (`CRS_December_to_January_2027_2.pdf`): text identical to the 16 Dec version.

| Send | Sent | Delivered |
|---|---|---|
| A/B/C test 16 Dec + remainder 17 Dec | 6,985 | 6,957 |
| Queue 1 (17–18 Dec) | 10,601 | 10,489 |
| Queue 2 (18–21 Dec) | 12,687 | 12,566 |
| Queue 3 (22–23 Dec) | 12,992 | 12,844 |
| **Email 01 total** | **43,265** | **42,856** |

Separate: `6b2a29f48d5af30a6a52358f` "Email 01 D" (776 sent 23 Dec, 4.64% bounce), launched by another AI agent of Serhii's; its body copy is not Danilo's text.
All Email 01 queues are finished. The three paused campaigns must stay paused.
