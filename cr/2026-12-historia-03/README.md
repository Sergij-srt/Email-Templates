# CR | Historia Email 03 — Heat pump / gas standing charges (Dec 2026)

Copy: supplied by Serhii word for word on 10 Dec 2026. Layout: the Historia 02 C2 premium system
(best CR click rate this week, 2.33% CTR on wave 2), without the solar hero photo.

| | |
|---|---|
| Template A/C | `6b1a76ee51daacca0f65a037` "CR \| Historia 03 - Heat pump (gas standing charges)" (premium) |
| Template B | `6b1a788531487a525260820d` "CR \| Historia 03 - B plain (Heat pump)" (same copy, plain letter) |
| Workflow | `94eaeeca-2ab8-4b32-8da2-98f090aff18f` "Historia Email 03 — Heat pump / gas standing charges (Dec 2026)", published 10 Dec |
| Trigger | tag `camp:cr-hist03:go` OR tag `camp:cr-hist03:start` (second trigger added 12:55 UTC) |
| Steps | tag `camp:cr-hist03` → drip 18/min → guard (bounce tags, `camp:cr-hist02:wave2-skipped`) → A/B/C split 34/33/33 → email; failed guard → tag `camp:cr-hist03:skipped` |
| Window | Mon–Fri 08:00–17:00 (account tz) → max ~9,720/day, under the 10,000/day cap |
| Sender | Certified Renewables <info@send.certifiedflippa.com> |
| Subject | Gas standing charges may disappear. Heating bills won't. |
| Preview | The Government has announced a change for 2027. Here is what it could mean for your home. |
| UTM | `utm_campaign=crs_historia_email_03_heat_pump`, `utm_content=hp1_{hero_button,inline,main_button,logo,footer_site}` |

## Audience and order (Serhii: "start from contacts that received the email Monday–Wednesday")

Unsubscribed (DND) and bounce-tagged contacts excluded at tagging time and again by the guard.

1. Wave 1 recipients (`camp #1 for all dec 2026` without `camp:cr-hist02:filtered-out`), sent Mon–Tue: ~19,660
2. Wave 2 non-risky (`camp:cr-hist02:wave2` without `risky`), Tue: ~5,316
3. Risky (`camp:cr-hist02:wave2-risky-go`), Wed–Thu: ~5,412

Total ~30.4k → about 3.3 sending days at 18/min.

## Fact check (10 Dec 2026)

- Gas standing charges: Treasury announced at the 28 Oct 2026 Budget that Ofgem will remove them "in 2027 or as soon as possible after", with costs moving into the unit rate (gov.uk, MSE, ITV).
- Boiler Upgrade Scheme: £7,500 for air-to-water heat pumps; £9,000 uplift for off-gas-grid homes on oil/LPG in England and Wales, 21 Jul 2026 – 31 Mar 2027 (Ofgem, Energy Saving Trust).

QA: `qa/heat-pump-375.png`, `qa/heat-pump-1280.png` (no horizontal overflow). Upload verified against the previewUrl (40 preheader spacers, 7 tracked links, visible text identical).

## A/B/C test (added 10 Dec ~10:05 UTC at Serhii's request)

| Path | Step id | Layout | Subject |
|---|---|---|---|
| A 34% | `63cb8fee` | premium | Gas standing charges may disappear. Heating bills won't. |
| B 33% | `5e41cdbe` | plain letter, same copy | same as A |
| C 33% | `473619f0` | premium | What scrapping gas standing charges means for your heating bill |

A vs B isolates layout, A vs C isolates subject. The first 18 sends (before the split) all went through A.
Stats: `get-campaign-stats` source `workflow-campaigns`, sourceId `94eaeeca-2ab8-4b32-8da2-98f090aff18f`, subSourceId = step id.

## Enrolment log (10 Dec)

- ~10:00–10:30 UTC: 820 contacts tagged `camp:cr-hist03:go` via MCP agents (newest-first and oldest-first ends of phase 1).
  356 of them were tagged while the workflow was briefly in draft for the A/B/C edit, so the tag trigger never fired:
  they carry `camp:cr-hist03:go` but not `camp:cr-hist03`. Lesson: never toggle a tag-triggered workflow to draft while tagging runs.
- MCP tagging costs ~23k tokens per 100 contacts (search page ~8k + tag response ~15k with full tag history), so 30k contacts is
  not workable that way. The env's GHL token is AFM's and may not be used for CR.
- 12:55 UTC: second trigger `camp:cr-hist03:start` added so a GHL UI bulk action (Smart List → select all → Add Tag) can enrol
  everyone, including the 356. Contacts already in the workflow will not re-enter (allowReEntry false).
- 12:55 UTC stats: sent 456, delivered 454, bounce 0.44%, 0 complaints, 0 clicks yet. B 127 sent / 10.3% open, C 157 sent / 7.0% open.
- 11 Dec 07:35 UTC: 11,090 enrolled (UI bulk action via `camp:cr-hist03:start`), 4,244 through the drip. Sent 4,195, bounce 0.91%,
  0 complaints, CTR 0.31%. A 1,413 sent / 4 clicks / 16.5% open; B 1,370 / 4 / 13.1%; C 1,412 / 5 / 15.8%: no winner yet.

## 16 Dec: remaining contacts via email campaigns (plain variant B, the test leader)

| Campaign | Audience (custom segment) | Count | Schedule |
|---|---|---|---|
| `6b225d4586c04b1580952567` remaining wave 1 | `camp #1 for all dec 2026` AND NOT `filtered-out`, `camp:cr-hist03` (both tag ids), `hard bouced`, `hard bounced`, `invalid email/bounced` (frozen) | 12,801 | 1,200/h, 09–17 London, from 16 Dec 10:00 |
| `6b225d4695b3a007c0a1adca` remaining wave 2 | `camp:cr-hist02:wave2` AND NOT `wave2-skipped`, `camp:cr-hist03`, bounce tags (resolved at send) | 10,685 | 1,200/h, from Thu 17 Dec 13:00 |

Template `6b1a788531487a525260820d` (plain), subject and preview as in the workflow, from Certified Renewables <info@send.certifiedflippa.com>.
Daily volume stays under ~9.6k. Content verified against `email-heat-pump-b-plain.html` (visible text identical, 3 tracked links).
AFM: no send on 16 Dec (Serhii: wait for new copy from Danilo).
