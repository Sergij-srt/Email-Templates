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

## 3. CR audience is wrong for the offer

- `camp #1 for all dec 2026`: 30,402 contacts; 196 gmail, 207 hotmail, 49 yahoo, 43 btinternet; 2,277 with `.uk` in the address.
- First 1,000 recipients on 21 Dec: 1 consumer mailbox, 91 `.uk`; top domains Microsoft, L'Oreal, NBCUniversal, Red Hat, Verizon.
- The email sells home solar in the UK. 15 booking-form entries 7–22 Dec all came as direct web traffic; the 6 contacts opened had no campaign tags.
- Queue 3 was segmented (by me) as "NOT engaged in 30 days", so a ~1% open rate was built in.
- Sender domain `certifiedflippa.com` is a parked Hostinger page, not the brand domain.

## 4. Email design findings (live versions)

- AFM: main button is labelled with a URL and sits at ~83% of the email; hero is a wristwatch, unrelated to the trainer story; Christmas is one faint row of
  snowflakes; Danilo's two IAB source links are missing; subject B is only on layout B, so the test cannot separate subject from layout; sender is Danilo, sign-off is the team.
- DM: A and B are nearly the same design with one shared subject, so the test cannot teach much; the only action is at ~78%, and a thank-you letter does not ask for a reply;
  the landing page opens on ranking copy and "Download Media Kit".
- CR: no Christmas element at all.

## 5. Drafts here (NOT uploaded)

`afm-xmas01-v2.html`, `dm-xmas01-v2.html` (build: `build.py`, renders in `qa/`). Danilo's body copy unchanged. New UI labels that need his OK:
"Reply with your pick: opening 1 / 2" (AFM), "Reply to Danilo" (DM). IAB links restored from his PDF; which of the two URLs belongs to which phrase is my reading.
Not tested in real Outlook/Gmail.

## 6. What to measure from now on

Human replies; form/booking submissions; page events that need a person (button or form on the page, not the email click). Clicks under ~5 minutes after send are ignored.
