# Email 2 (New Year) - DM and AFM, prepared 28 Dec 2026

Status: templates uploaded, both workflows PUBLISHED on 28 Dec (no triggers), nobody enrolled, nothing sent to contacts.

| | DM | AFM |
|---|---|---|
| Location | `mA3yKHItaqx0eBOgEPcY` | `XUSPyJZ6UXtqvRVTwWbX` |
| Workflow | `c45b3cd6-a3b5-4342-aef4-4ab891770a10` | `060e2448-64ff-4650-9c22-42b1ae20c930` |
| Template A | `6b321b4c5e2c46045f3b25aa` | `6b321b4f586ed1668f78b9c2` |
| Template B | `6b321b4d586ed1668f78b9af` | `6b321b5036f234cb740286d6` |
| Template C | `6b321a68ef708b28cf60163b` | `6b321b514c0b207aac80ed86` |
| Tag | `camp dm xmas #2 dec 2026` | `camp xmas #2 dec 2026` |
| Tag when skipped | same + ` - skipped` | same + ` - skipped` |

Flow: tag, drip 14/min, skip DND / invalid / hard-bounced, split 33/33/34, email. Mon-Fri 08:00-17:00 contact time.

Checks: body text equals the source PDF; every PDF link is present; stored HTML equals the files in
`dm/2026-12-xmas02` and `afm/2026-12-xmas02` (GHL adds its own Outlook font tags to AFM). Outlook: six tests reached the inbox and look right.

## Greeting fix, 28 Dec

`{{#if contact.first_name}}` left "Hi ," for contacts without a first name. The three AFM templates now use
`Hi {{default contact.first_name "there"}},`. Rendered tests: "Hi there," in A, B and C without a name.
The same syntax gave "Hi Serhii," with a name in a separate technical test.
DM Email 2 has no name greeting. The CR Email 02 template `6b2babf6ac96b5bea7b41b0e` got the same fix.
The paused CR campaigns still hold the old greeting.

## Sending rule from the user, 28 Dec: workflows only, no campaigns

- The API adds contacts to a workflow one by one, so the user adds them in bulk in the GHL interface.
- DM: tag `camp dm xmas #1 dec 2026`, without tag `invalid email/bounced` (13,432 of 15,795; the workflow does not skip that tag).
- AFM: tag `camp xmas #1 dec 2026` (16,621).
- CR: workflow `0993b8db-5c5c-4a82-8d48-4047f80b1502`, layout C, 15/min, tag `camp #2 jan 2027`.
  Start with old group 3 (no Email 02 sent yet, 12,801): tag `camp #1 for all dec 2026`, without tags
  `camp:cr-hist02:filtered-out` and `camp:cr-hist03`.
- CR old group 2: 2,181 contacts already got Email 02 on 24 Dec before the pause (campaign stats). They carry no tag,
  so do not add this group to the workflow until they are identified. Group 1 (5,818) also got Email 02.
- CR campaign group 2 was resumed on 28 Dec and paused again within minutes; no contact messages found.
  Do not resume CR campaign groups 2-4: they would overlap with the workflow.

## Email 1, state on 28 Dec

- 24 Dec: contacts were enrolled in both Email 1 workflows from the GHL interface (DM 7,803, AFM 9,328).
- The 23 Dec campaigns do not tag contacts, so many people received Email 1 twice.
  Estimate from samples: DM about 6,000, AFM about 3,400. Not an exact count.
- Not reached by Email 1: DM 12,284 contacts mailed in December without an open in 60 days, plus up to 21,164
  older or never mailed; AFM about 6,900 mailed in Nov/Dec, plus 28,653 cold unverified.
- Use one tagged workflow per email from now on, not a campaign beside a workflow.

## Subject and preheader test, live since 29 Dec 2026 (AFM 10:47 UTC, DM 10:51 UTC)

Before this, DM used one subject in all three branches, and AFM repeated subject A on the plain letter C.
The user had already replaced the DM plain letter with a second copy of layout B. Plain letters register far fewer opens
with the same subject (AFM C 15.1% against A 25.0%), so branch C now uses layout B in both accounts.
Body text and H1 are unchanged. The step preheader ends with 40 invisible spacers. On 29 Dec the old preheader was
still in the template HTML as well; it was removed from the five live templates on 30 Dec (see the last section).

| Branch | Subject | Preheader | Template |
|---|---|---|---|
| DM A (control) | Who would you ask if you knew they’d say yes? | Three conversations I’ll remember from 2026, and one I hope you’ll have in 2027. | `6b321b4c5e2c46045f3b25aa` |
| DM B | “They’d never have the time” | Did you catch yourself thinking that about someone you’d love to work with in 2027? | `6b321b4d586ed1668f78b9af` |
| DM C | My conversation with Mo Gawdat about happiness | Plus Sir Martin Sorrell on advertising and Sir Richard Harpin on building a business. | `6b321b4d586ed1668f78b9af` |
| AFM A (control) | 300 metres in 42 minutes. A personal best. | Where global brands plan to spend in 2027 and why the sequel matters. | `6b321b4f586ed1668f78b9c2` |
| AFM B | What if your Christmas ad had a second episode? | Same characters, same red trainers. How one advert becomes a short series. | `6b321b5036f234cb740286d6` |
| AFM C | Only 37% expect bigger media budgets in 2027 | Yet 88% plan to spend more on creators and influencers. Where AI video fits in. | `6b321b5036f234cb740286d6` |

New step ids keep the test statistics apart from the 28 Dec sends:

- DM: `a1d0c2d4-1229-4a01-8a01-0d0d20261229`, `b2d0c2d4-1229-4b02-8b02-0d0d20261229`, `c3d0c2d4-1229-4c03-8c03-0d0d20261229`
- AFM: `a1f0c2d4-1229-4a01-8a01-0afd20261229`, `b2f0c2d4-1229-4b02-8b02-0afd20261229`, `c3f0c2d4-1229-4c03-8c03-0afd20261229`

Read the result with `get-campaign-stats` (`workflow-campaigns`, `subSourceId` = step id) about a day after the last send.
Differences under 2-3 points are noise. B against C is the clean pair (same layout); A also has a different design.

## CR Email 02: subject test for the remaining contacts, prepared 29 Dec 2026

- 29 Dec: the user added 5,626 contacts of old group 3 to workflow `0993b8db-5c5c-4a82-8d48-4047f80b1502` (one subject). Left alone.
- New workflow `558b963f-fd46-4f8b-b4a7-09342c69413c`, "CRS Email 02 of 06 — Backup power — Subject test A/B/C (30 Dec 2026)":
  published, no triggers, 15/min, Mon-Fri 08:00-17:00 London. For the remaining 7,202 contacts.
- Audience filter: tag `camp #1 for all dec 2026`, without `camp #2 jan 2027`, `camp:cr-hist03`, `camp:cr-hist02:filtered-out`.
- First step blocks anyone with one of those three excluded tags (gets `camp:crs-e02:duplicate-blocked`, no email).
- One template, `6b2babf6ac96b5bea7b41b0e`, in all branches; only subject and preheader differ. H1 and body unchanged.

| Branch | Subject | Preheader | Step id |
|---|---|---|---|
| A (control) | Would your freezer stay on in a power cut? | Even a fully charged battery can leave your kitchen without power. | `a1c0c2d4-1230-4a01-8a01-0c0e20261230` |
| B | It’s 7 pm. Your battery app says 80%. | The street lights go out. Your freezer could switch off too. | `b2c0c2d4-1230-4b02-8b02-0c0e20261230` |
| C | Which 3 things would you keep on in a power cut? | Tell us yours. We’ll explain what it would take to power them. | `c3c0c2d4-1230-4c03-8c03-0c0e20261230` |

## Click-rate layouts, live since 30 Dec 2026 01:10 UTC

Result of the 29 Dec subject test (read 30 Dec 01:00 UTC):

| | A | B | C |
|---|---|---|---|
| DM opens / clicks / sent | 66.3% / 25 / 1,931 | 64.1% / 20 / 2,016 | 67.0% / 39 / 1,997 |
| AFM opens / clicks / sent | 20.8% / 11 / 1,783 | 18.2% / 14 / 1,722 | 18.0% / 14 / 1,802 |

Cause of the low click rate on a phone (390 px): the first content link in DM sat 609 px down and there was no button;
in AFM the first link after the logo was at about 1,000 px and the only button at 1,538-1,637 px. New layouts keep the body text word for word and add links and button labels only.

| | Subject (both branches) | Control 30% | New layout 70% |
|---|---|---|---|
| DM | My conversation with Mo Gawdat about happiness | `d4d0c2d4-1230-4d04-8d04-0d0d20261230`, template `6b321b4d586ed1668f78b9af` | `e5d0c2d4-1230-4e05-8e05-0d0d20261230`, template `6b3458d7bd76fb2af66f0fbc` |
| AFM | 300 metres in 42 minutes. A personal best. | `d4f0c2d4-1230-4d04-8d04-0afd20261230`, template `6b321b4f586ed1668f78b9c2` | `e5f0c2d4-1230-4e05-8e05-0afd20261230`, template `6b345909014422170bfd97b9` |

- The 29 Dec branches stay in the split at 0% so contacts already waiting on those steps still get their email.
- At launch the DM image was loaded from i.ytimg.com and the AFM player was HTML only. Both changed on 30 Dec, see below.
- CR workflow `558b963f-fd46-4f8b-b4a7-09342c69413c`: subject test kept, all branches now use template `6b3459455304646bdbd3e4e5`
  (option boxes and "Tell us the three things" open the form).
- CR started 30 Dec 08:58 UTC: 773 contacts (opened after 30 Sep, no Email 2 yet) entered through the trigger "Start tag added"
  on tag `start:crs-e02-abc`. Do not reuse that tag: adding it to a contact enrols the contact in the workflow.
- Until 09:05 UTC the box links and "Tell us the three things" in CR were not tracked by GHL (new `utm_content` values were left
  as direct links), so clicks on them in roughly the first 90 emails are missing from the statistics. They now use the
  addresses of `c_hero_button` and `c_inline`, which GHL tracks. For future changes: check one delivered email for `email-tracking` links.
- Sources: `dm/2026-12-xmas02/build_ctr.py`, `afm/2026-12-xmas02/build_ctr.py`, `cr/2026-12-email02/build_ctr.py`.

## Images and technical pass, live since 30 Dec 2026, 11:52-12:01 UTC

Copy, links and `utm_content` are unchanged. Workflows were not touched, only the templates.

- DM video: cover moved from i.ytimg.com to the GHL file server (11:52 UTC).
- AFM player: two images from the showreel on afmcreatorstudio.com. A leaping man with a play button on top, and one character
  in three scenes after "...even that shade of red consistent". Both link to addresses GHL already tracks.
  Frames with third-party brand marks were left out. The 30% control has no images, so it shows whether images change opens.
- All five templates, `tools/harden_email.py`: template's own hidden preheader removed (the workflow step adds one, so every email
  had two), Google Fonts link removed, Outlook padding for buttons, image heights, Office and colour-scheme metadata.
- `build_ctr.py` writes the files without this pass. Run `python3 tools/harden_email.py <file>` after every rebuild.
- GHL adds its own Outlook font wrappers to a template on save unless it contains the comment `outlook-fixes-applied`,
  so stored AFM and CR HTML differs from the files here by those wrappers only.
- A template sent outside a workflow step with a preheader now has no preheader.

| Template | Uploaded (UTC) | Baseline just before (sent / opened / clicked) |
|---|---|---|
| AFM player `6b345909014422170bfd97b9` | 11:57:50 | 2,256 / 470 (20.91%) / 39 (1.73%) |
| AFM control `6b321b4f586ed1668f78b9c2` | 12:01:06 | 981 / 211 (21.51%) / 10 (1.02%) |
| DM video `6b3458d7bd76fb2af66f0fbc` | 11:52:42 cover, 11:59:36 rest | 2,297 / 309 (13.46%) / 52 (2.27%) |
| DM control `6b321b4d586ed1668f78b9af` | 12:00:25 | 913 / 165 (18.07%) / 21 (2.30%) |
| CR `6b3459455304646bdbd3e4e5` | 11:58:39 | 11:47: 1,391 sent, A 82/462, B 74/423, C 80/506 opened |

Checked: Chromium at 700 and 375 px, without media queries and with images off (no sideways scroll); one delivered email per
template. Not checked: real Outlook, Gmail app, Apple Mail, dark mode.

Authentication: SPF, DKIM and DMARC records exist for all three sending subdomains. AFM mails in Gmail pass SPF and DKIM
and carry one-click unsubscribe. Open gap: CR sends from certifiedflippa.com while the brand is certifiedrenewables.com
(waits for DNS of `send.certifiedrenewables.com`).

## 31 Dec 2026, batches started 10:09 UTC

- DM: queue from 30 Dec finished. No clean warm audience left for Email 2: in two samples of 100 recent openers
  without Email 2, 92 and 78 had Email DND; the rest was mostly invalid.
- AFM: queue from 30 Dec finished by 09:51 UTC. Workflow `060e2448` now has a trigger, tag `start:afm-xmas02`
  (added with an empty queue; emails and split unchanged). Started 366 contacts: got Email 1, not Email 2,
  opened something since 30 Sep, no Email DND, valid, not hard-bounced.
- CR: started 165 `.uk` contacts from old group 3 with tag `start:crs-e02-abc`. 75 tagged `risky` left out,
  9 more left out as invalid address or not a real `.uk` domain.
- Not started, no opens since 30 Sep: AFM about 2,320 (tag `camp xmas #1 dec 2026`, without `camp xmas #2 dec 2026`),
  CR about 6,260 (old group 3, mostly not UK).
- The CR workflow does not skip addresses GHL marks invalid: filter `Valid email = true` before adding.

### New Year version and wider send, 31 Dec, from 10:13 UTC

- All five live templates now carry a "Happy New Year 2027" strip (`tools/new_year.py`): plain HTML and CSS, no new
  images or links, body text unchanged. After any template rebuild run `harden_email.py`, then `new_year.py`.
- AFM: started the remaining 2,312 usable contacts (Email 1 without Email 2), tag `start:afm-xmas02`.
  Not started: 14 with Email DND, 4 invalid. No Email 2 audience is left in AFM.
- CR: started 434 contacts from old group 3 that are valid, not `risky` and opened something since 1 May 2026,
  tag `start:crs-e02-abc`. About 5,700 are left: `risky` or no opens since May, mostly not UK.
- DM: workflow `c45b3cd6` now has a trigger, tag `start:dm-xmas02` (emails and 30/70 split unchanged).
  Started 1,128 contacts from the November list (`camp #1 for all nov 2026`): valid, no Email DND, not bounced,
  not `risky`, opened something since 1 May 2026. This corrects the note above that DM had no audience left:
  about 10,200 more valid November contacts have not opened since May; part of them have Email DND.
- DM, colder contacts (approved by the owner), 12:36-12:43 UTC: 7,591 of them are usable (they also got
  `camp #3 for all nov 2026`, no Email DND, not a role address). Started the 2,673 with the most recent opens
  (10-30 April 2026). 4,918 were not started.

### DM Email 2 paused, 31 Dec, about 13:10 UTC

- Cold contacts pulled the rate down: between 12:34 and the pause, 409 emails brought 2 opens. Workflow `c45b3cd6` is a
  draft now; 2,244 cold contacts are parked in it. Publishing it again resumes them, so do that only on the owner's word.
- Totals at the pause: video cover 6,445 sent, 11.42% opens, 1.93% clicks; lighter layout 2,756 sent, 13.70%, 2.11%.
- AFM finished: 11,698 sent, 14.23% (images) and 13.43% (no images); the difference is noise.

## Email 3, prepared 31 Dec 2026, nothing sent

| | DM | AFM |
|---|---|---|
| Source | `dm/2027-01-xmas03` | `afm/2027-01-xmas03` |
| Template | `6b366520c95b40a33869addd` | `6b36654026afcecb5d3ddc58` |
| Workflow (DRAFT) | `e5ab8233-7460-440d-a984-d96d51da4adc` | `6c46aa56-0e45-4385-89ff-ea399070b698` |
| Start tag | `start:dm-xmas03` | `start:afm-xmas03` |
| Tag when sent | `camp dm xmas #3 jan 2027` | `camp xmas #3 jan 2027` |
| Subject A | What would you love to show me next Christmas? | Your next video brief is in the comments |
| Subject B | Did you ever get round to that idea? | Those red trainers don’t exist |
| Subject C | My dream for 2027 | 80% of major brands used AI to create content |

- First wave: got Email 2 and last opened on 30-31 Dec, when Microsoft scanners registered few opens. DM 888 clean contacts,
  AFM 1,678 (before removing Email DND). Wider waves only if this one does well.
- Body text equals the PDFs. Added words: the DM buttons "Reply and tell me" (opens a reply) and "Watch my AI tour of China".
- The DM playlist link from the PDF works. Build with `build.py`, then `tools/harden_email.py`.
