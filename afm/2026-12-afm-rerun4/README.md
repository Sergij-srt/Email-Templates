# AFM - Email Campaign #3 December 2026 (Rerun #4 = re-send of #4 November)

Created 17 Dec 2026. Reruns go in order (Rerun #1 = #1 Nov, #2 = #2 Nov, #3 = #3 Nov), so the next is #4 November (`ed1394e9`, the
round-2 test: B1 control / B2 subject / D plain letter). It keeps the AFM domain warm until Danilo sends new copy.

| | |
|---|---|
| Workflow | `a99f23dc-2e0a-4a54-8e0d-29376aea36e8`, published, no trigger (add contacts with Bulk Actions -> Add to Workflow) |
| Tag | `camp #3 dec 2026 (rerun #4 nov)`; suppressed contacts get `... - skipped` |
| Steps | tag -> drip 14/min (~7,500/day in the 9 h window) -> guard (Email DND, invalid email, `status:hard-bounced`) -> split 33/33/34 |
| Templates | B1 `6b0945fa832f6a0312cfae20`, B2 `6b09460e38bdb25efe0526c4`, D `6b09460ea47910e3845009ac` (same as #4 Nov) |
| Sender | Danilo McGarry <info@mail.afmcreatorstudio.com> |
| Window | Mon–Fri 08:00–17:00, contact time zone; re-entry off |

Changes vs #4 Nov: drip 25 -> 14/min (AFM target 7–8k/day), re-entry off (it was on), dead-end Wait / Go To steps left out.

Audience: everyone who has NOT had #4 Nov and did not get Rerun #3 (which told the same "six weeks for a film" story on 14–15 Dec):
tag is not `camp #4 nov 2026`, tag is not `camp #2 dec 2026 (rerun #3 nov)`, not hard-bounced, not DND = **28,752** (17 Dec). ≈4 sending days.
Most of them got the original #3 Nov ("Six weeks for a film") in November, 3+ weeks ago; B2 and D use a different subject / format.

## 17 Dec: launched as an email campaign instead (Serhii: "запусти кампанією", 7k/day)

- Campaign `6b23a1ded553a077f59bc4df` (sourceId `nmSdlWgDIbvht7oFwd7Q`), content = template B1 `6b0945fa832f6a0312cfae20` (control, round-1 winner lineage).
  One version only: GHL A/B tests ignore batch limits, so a 3-way test would send the whole audience at once.
- Audience (frozen): NOT `camp #4 nov 2026` (`6paNG0qaDSXGFNM6dwEI`), NOT `camp #2 dec 2026(rerun #3)` (`GGWZrkVKn90vkED7w806`),
  NOT `status:hard-bounced` = **28,746**. Note: the Rerun #3 workflow's real tag is `camp #2 dec 2026(rerun #3)` (renamed in the UI),
  not `camp #2 dec 2026 (rerun #3 nov)` as in `afm/2026-12-afm-rerun3/README.md`.
- Batch 1,000/hour, 10:00–16:00 London, Mon–Fri = 7,000/day → 17, 18, 21, 22 Dec (+ ~700 on 23 Dec).
- The Rerun #4 workflow `a99f23dc` stays published but empty: do not add contacts to it while the campaign runs (they would get the email twice).
