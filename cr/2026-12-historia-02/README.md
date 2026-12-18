# CR · Historia Email 02 (solar + battery): A/B/C test

Workflow: **Historia Email 02** (`3350b385…`), location `2AXJ8oBA7rR8yz7j0Sg9`.

| Step | Template ID | Version | Notes |
|---|---|---|---|
| A | `6b0ffb0468e98c8bfa0e5c1b` | **A2 premium**: January price cap angle | `build_premium.py` → `email-a2-premium.html` |
| B | (unchanged) | **Plain control**: best click rate in round 1 (0.86%) | `build.py` → `email-b.html` |
| C | `6b0ffb1168e98c8bfa0e5eca` | **C2 premium**: personal estimate angle | `build_premium.py` → `email-c2-premium.html` |

Templates A and C were replaced in place on 2026-12-07, so the workflow steps did not need to change.
Round-2 results = current step stats minus `baseline-2026-12-07.json`.
UTM `utm_content` = `path_{a2|c2}_{logo|hero_image|hero_button|inline|main_button|ps}`.

## Premium build QA (2026-12-07)
- Rendered in Chromium at 320/375/414/600/1280 px, each with normal, images-off and `<style>`-stripped (Gmail app style) views. All 30 combinations had no horizontal overflow and no broken images. Screenshots are in `qa/`.
- Outlook: VML `roundrect` buttons, longhand font properties, `mso-line-height-rule`, and a 600px ghost table.
- Images-off: the headline, CTA and stat are live text on solid colours, and every image has alt text.
- Size: HTML about 21 KB (Gmail clips at 102 KB). Images total about 140 KB and are hosted on files.leadconnectorhq.com.
- SpamAssassin score 0.0. SPF, DKIM (selector k1) and DMARC (p=quarantine) on send.certifiedflippa.com all pass. Every link returns 200.
- Not tested: real Outlook/Apple Mail/WebKit clients (no Litmus here). Designed emails may land in Gmail's Promotions tab.

## Audience filter (2026-12-07, ~11:10 UTC)
Opens since the restart stayed near 0% and the queue was mostly corporate mailboxes tagged `risky`.
The workflow was paused (set to draft), then republished as version 13 with a new if/else step placed after the drip and before the A/B/C split:

- **Eligible**: the contact has none of the tags `hard bouced`, `hard bounced`, `invalid email/bounced` or `risky`, AND the email contains `.uk` or a consumer mailbox domain (gmail, googlemail, hotmail, outlook, live, msn, yahoo, btinternet, sky.com, icloud, me.com, aol, virginmedia, ntlworld, talktalk). These contacts go on to the split.
- **Everyone else** gets the tag `camp:cr-hist02:filtered-out` and leaves the workflow. Nobody is deleted, so the tag can be removed later to re-target these contacts.

Audience estimate across the `camp #1 for all dec 2026` tag (30,402 contacts): 15,948 have no `risky` tag, and 1,817 of those are UK or consumer addresses.
"Did not engage in the last 5 campaigns" matched only 113 contacts, and that segment cannot be used as a workflow condition, so it was left out.

## Wave 2: contacts held back by the filter (2026-12-07 evening)
`risky` does not mean undeliverable. Across the whole list, which is about 60% `risky`, the bounce rate has been 0.7–0.9%.
The contacts tagged `camp:cr-hist02:filtered-out` are therefore sent a slower, lighter version through a separate workflow, so the wave 1 stats stay clean.

- Workflow **Historia Email 02 — Wave 2 (corporate + risky, careful)**, `f36972c8-8790-4d88-9be7-fc704066441a`. Published with no trigger; contacts enter only through a bulk add.
- Steps: tag `camp:cr-hist02:wave2` → drip 15/min (half of wave 1's rate) → skip contacts tagged bounced/invalid (they get `camp:cr-hist02:wave2-skipped`) → branch on `risky`:
  - `risky` contacts get the plain email B only (lightest version, fewest images);
  - not-`risky` contacts are split 50/50 between B (plain) and C2 (personal estimate).
- Window: Mon–Fri, 08:00–17:00.
- Enrolment is staged, with a check between stages:
  1. `filtered-out` contacts without `risky`: 4,479.
  2. Next day, only if stage 1 has bounces under 2% and almost no complaints: `filtered-out` contacts with `risky`: 4,255.

## Wave 2 stage 2 setup (2026-12-09 ~00:00 UTC)
Stage 1 (non-risky, 5,316 enrolled) results: bounce ~1.0%, 0 complaints, 0 unsubscribes. CTR was C2 2.33% (60/2574) vs B 0.64% (17/2649).
- The non-risky split is now **C2 80 / B 20**.
- The `risky` branch is now a **pilot split**:
  - 12% get plain B;
  - 13% get **C light** (`email-c-light-risky.html`, template `6b1898cc6d585febb52af679`; the personal-estimate copy without images; `utm_content=path_c_risky_*`; SpamAssassin 0.0);
  - 75% get the tag `camp:cr-hist02:wave2-risky-hold` and no email.
- Release the held 75% only if the pilot has bounces under 3% and 0 complaints.
- Workflow version 5, republished.

## Wave 2 risky pilot: C light switched to a booking CTA (9 Dec 2026)

- Template `6b1898cc6d585febb52af679` was updated in place. Workflow step `7320acd6` loads the template at send time, so the workflow itself did not change.
- The main button and the inline link now go to the phone-call booking widget for the free quote (calendar `aLbBuImkPIOBlWMzrvAV`, the same one embedded on the site). The URL carries `first_name`, `last_name` and `email` merge fields so the form can be prefilled.
  - **Prefill is not verified**: Playwright couldn't reach the form step. The copy therefore doesn't promise prefilled details.
  - Phone is left out because a `+` in a query string turns into a space.
- The P.S. still links to the site's contact page (`path_c_risky_ps`).
- New `utm_content` values: `path_c_risky_book_inline` and `path_c_risky_book_button`.
- Source: `email-c-light-booking.html`. Renders: `qa/c-light-booking-{375,1280}.png`, with no overflow at either width.
- Success metric: bookings in calendar `aLbBuImkPIOBlWMzrvAV` from contacts tagged `camp:cr-hist02:wave2`, not clicks (most clicks come from scanners).

## Wave 2 risky contacts: C2 premium, staged (9 Dec 2026)

The user asked for every risky contact to get the C2 premium template, which was the CTR winner at 2.33%. They agreed to a 25% stage first and the rest after a bounce check.

- **Workflow `f36972c8`, version 8, republished:**
  - The risky split `b0c5b42a` now sends 100% to step `7320acd6`. That step uses the C2 premium template `6b0ffb1168e98c8bfa0e5eca`, the same one non-risky Path C uses.
  - The B plain and Hold paths are set to 0% and kept for history.
- **New trigger:** tag added `camp:cr-hist02:wave2-risky-go`. Contacts are enrolled by tagging them through the API (bulk tag update).
- **Audience:** `risky` + `camp:cr-hist02:filtered-out`, without `camp:cr-hist02:wave2`. That is 5,412 contacts on 9 Dec. These are the contacts the wave 2 plan intended, not all 33.5k risky contacts in the location.
  - **Stage 1:** 1,353 contacts (25%), newest by dateAdded first.
  - **Stage 2:** the remaining ~4,059, only if stage 1 bounces stay under 3% with no complaints. Enrol them the same way, by tagging `camp:cr-hist02:wave2-risky-go`.
- C light (`6b1898cc…`, booking CTA) is no longer in use.
- **Stage 1 result (14:30 UTC, 9 Dec)**, 1,349 sent:
  - delivered 1,332; bounce 1.26% (17); complaints 0; unsubscribes 0;
  - opens 9.6%; clicks 8 (0.6%); replies 2.
- **Stage 2** was enrolled at about 14:35 UTC: 4,059 contacts, 41 batches, 0 errors.
  - All 5,412 contacts in the audience now have the `wave2-risky-go` tag, and the filter shows 0 left.
  - At 15/min, the send finishes around 11:00 UTC on Thu 10 Dec, because it only runs Mon–Fri 08:00–17:00.
