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
