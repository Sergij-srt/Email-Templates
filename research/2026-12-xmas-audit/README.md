# Audit of the 21–22 Dec sends (AFM, DM, CR) — 22 Dec 2026, ~14:30 UTC

## 1. Numbers as GHL reports them

| Send | Delivered | Open | Click | Bounce | Complaints |
|---|---|---|---|---|---|
| AFM Xmas #1 `c9ca52c0` A Cinematic | 2,276 | 59.3% | 537 (23.6%) | 0.22% | 0 |
| AFM B Studio (subject B) | 2,185 | 60.8% | 23 (1.05%) | 0.18% | 0 |
| AFM C Plain | 2,366 | 58.7% | 26 (1.10%) | 0.21% | 0 |
| DM Xmas #1 `28b98d5f` A Branded | 2,374 | 89.7% | 33 (1.39%) | 0.34% | 0 |
| DM B Personal note | 2,413 | 89.9% | 33 (1.37%) | 0.33% | 0 |
| DM C Plain | 2,524 | 89.5% | 38 (1.51%) | 0.28% | 0 |
| CR Email 01, subject-test winner, 21 Dec | 6,264 | 9.5% | 134 (2.14%) | 1.06% | 0 |
| CR Email 01, queue 3, 22 Dec (running) | 6,504 | 0.77% | 12 (0.18%) | 0.96% | 0 |

## 2. Those opens and clicks are machines

Send time (message export) joined to last click / last open per contact:

| Sample | n | Median delay | Spread |
|---|---|---|---|
| DM clicks, sends 11:55–14:19 on 22 Dec | 27 | ~30 s | 12–229 s |
| AFM clicks, sends 11:40–12:17 on 22 Dec | 40 | 27 s | 39 within 5.5 min, one at 16 min |
| DM opens (most recent 70 before 13:00) | 70 | ~12 s | 7–48 s |

- CR clicks land in bursts right after each hourly batch, none in between. No gmail or hotmail address among 728 clickers since 16 Dec.
- 32 of the 60 most recent `eng:clicked-guide` contacts also "clicked" the Christmas email. A trigger link is followed by scanners too.
- Inbound replies read: the ones listed since 16 Dec in the 20 newest threads per account were all auto-replies (out of office, left company, spam quarantine).
- Limits: samples, not every contact; GHL keeps only the LAST open/click; a human can click fast, but not 27 out of 27.

**Withdrawn conclusions:** CR C2 2.33%, CR layout C 4.78%, DM A3G/A6 "CTR doubled", "122 guide downloads", AFM "~6% human clicks".
None of them is evidence about people. The A/B/C "winners" were picked by scanner behaviour.

## 3. CR: why the open rate fell (rewritten 22 Dec, ~14:45 UTC)

**Not one bad filter: Microsoft 365 mailboxes stopped registering opens for CR.** Mail host (MX) of samples of 100 contacts each, newest-added first:

| Group (total) | Microsoft 365 | Google | Mimecast | Other |
|---|---|---|---|---|
| CR, last open 12 Oct-25 Nov, silent since (7,920) | 68% | 1% | 15% | 16% |
| CR, last open 26 Nov-15 Dec, silent since (4,391) | 85% | 1% | 4% | 10% |
| CR, opened since 16 Dec (3,128) | 18% | 63% | 0% | 19% |
| DM, opened on 22 Dec (5,118) | 84% | 1% | 6% | 9% |

- Same mailbox host, same day: DM (`mail.aifirstmaker.com`) registers opens at Microsoft, CR (`send.certifiedflippa.com`) mostly does not. That points at the CR sender, not the platform.
- SPF, DKIM and DMARC all pass (headers of the 22 Dec test in Gmail), so it is not an authentication fault.
- Best explanation: Microsoft puts CR in Junk or quarantine. NOT proven: needs a test to a real Microsoft 365 mailbox. A changed scanner policy at Microsoft is the alternative.
- DM and AFM send from the brand's domain. CR mail names certifiedrenewables.com but comes from certifiedflippa.com, a parked page.

History (GHL stats):

| Campaign | Sent | Open | Click |
|---|---|---|---|
| Aug #5 / Sep #1 / Sep #3 | 47-50k | 46.2 / 37.3 / 38.1% | 31.2 / 0.83 / 12.5% |
| Sep #6 / Oct #1 (25 Sep-5 Oct) | 47k | 8.4 / 9.5% | 0.87 / 0.86% |
| Oct #3 / Oct #4 | 47k | 42.6 / 43.4% | 0.74 / 0.69% |
| Nov #1 for All | 46,056 | 34.8% | 0.93% |
| Nov #2 for All (26 Nov-2 Dec, no filter) | 45,987 | 14.7% | 1.09% |
| Historia 02 + wave 2 | 30,110 | 17.5% | 0.86% |
| Email 01 (all parts except queue 3) | ~23,900 | ~15.5% | ~2.6% |

- The fall came with Nov #2, on the full list, before the 7 Dec filter. A similar dip on 25 Sep-5 Oct recovered by itself.
- What our segmentation did wrong: it cut one list into parts, so each number looks different (21-34% for recent openers, 0.77% for queue 3, built from people with no open in 30 days); 2,630 contacts from the November list have no December campaign tag, 991 of them opened since 1 Oct, and they include fresh solar/battery leads.
- Correction: "15,782 got no December email" was wrong; most of those got Historia 03.
- The list: 45,484 of the ~46k were added before 2 May 2025 in a cold company import. Consumer mailboxes: 218 gmail, 296 hotmail, 82 yahoo. This was equally true when opens were 40%, so it explains few enquiries, not the fall.

**Plan:** 1) test placement in a Microsoft mailbox; 2) new sending subdomain on certifiedrenewables.com (DNS at Hostinger), warmed up from openers and real leads; 3) no more never-opener queues from the old domain; 4) the 2,630 go first on the new one.
Queue 3 could not be paused by API (status "sent" while batches still drip, 409). It has to be paused in the GHL screen.

## 4. Email design findings (live versions)

- AFM: main button is labelled with a URL and sits at ~83% of the email; hero is a wristwatch, unrelated to the trainer story; Christmas is one faint row of
  snowflakes; Danilo's two IAB source links are missing; subject B is only on layout B, so the test cannot separate subject from layout; sender is Danilo, sign-off is the team.
- DM: A and B are nearly the same design with one shared subject, so the test cannot teach much; the only action is at ~78%, and a thank-you letter does not ask for a reply;
  the landing page opens on ranking copy and "Download Media Kit".
- CR: no Christmas element at all.

## 5. Drafts here (NOT uploaded)

`afm-xmas01-v3.html` (AFM; `afm_brand.py`), `dm-xmas01-v2.html`. Build: `build.py`, renders in `qa/`. v3 replaces v2, which used invented red, gold, cream and a serif.
v3 takes its colours, Inter Tight, pill buttons, labels and logo line from the live CSS of afmcreatorstudio.com. Danilo's body copy unchanged.
**23 Dec: AFM v3 approved by the user and live** as template `6b2ba2559655b113c539260d`, without the two "Reply with your pick" buttons (approval was on condition that the text is unchanged). Later the same day the user asked for B and C in brand colours too (`afm_brand_bc.py`): B light editorial `6b2baa993140af05a788e902` (subject B), C plain letter `6b2baa9a3140af05a788e91f`.
Workflow `c9ca52c0` is published with A dark / B light / C plain, 33/33/34. Body copy identical in all three.
Campaign `6b2ba2c03eda4a5a63ef7f1b`: up to 7,055 contacts, 1,200/h from 11:00 London on 23 Dec. Campaign sends do not add the tag "camp xmas #1 dec 2026", so exclude these recipients from later Xmas #1 sends.
New UI label that needs his OK: "Reply to Danilo" (DM). IAB links restored from his PDF; which URL belongs to which phrase is my reading.
Not tested in real Outlook/Gmail. Clients that ignore web fonts will show Arial.

## 6. What to measure from now on

Human replies; form/booking submissions; page events that need a person (button or form on the page, not the email click). Clicks under ~5 minutes after send are ignored.

## DM Christmas link fix, 23 Dec 2026

Danilo reported a wrong link on the "Watch me speak" button. It pointed to `danilomcgarry.com/speeches`; the document links "keynote showreel" to https://www.youtube.com/watch?v=tkoalJly9do, and that link had been dropped when the emails were built.
Fixed in campaign `6b2b8b45102231f9ffc73897` (paused 12:57, updated, tested, resumed 13:00 UTC) and in templates A `6b291b63abcc9a8b18155f41`, B `6b291b88a5b9a40f97f14954`, C `6b291b996d191294077ab981` (live copies in `dm-live/`). Button and "keynote showreel" both open the video. Visible text identical to before.
3,217 contacts had already received the old link. AFM Email 01 and CRS Email 02 links match their documents. CRS Email 01 (already sent) differs in one: the Google reviews link opens a Google search, the document links the Google Maps listing.
Lesson: before a send, compare every link annotation in the PDF with the email, not only the text.

### Video preview, 23 Dec 13:58 UTC
User approved an exception to "logo only": YouTube cover with a play button under the first sentence, linked to the video. In the campaign from about the 4,272nd contact on, and in template A. B and C keep text links only.
Clicks before: 47 of 4,256 delivered (1.10%).
