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
DM Email 2 has no name greeting. Paused CR Email 02 groups 2-4 still have the old greeting: their stored HTML
carries GHL tracking links, so an edit has to be tested on one group first. CR has 113 mailable contacts without a name.

## Email 1, state on 28 Dec

- 24 Dec: contacts were enrolled in both Email 1 workflows from the GHL interface (DM 7,803, AFM 9,328).
- The 23 Dec campaigns do not tag contacts, so many people received Email 1 twice.
  Estimate from samples: DM about 6,000, AFM about 3,400. Not an exact count.
- Not reached by Email 1: DM 12,284 contacts mailed in December without an open in 60 days, plus up to 21,164
  older or never mailed; AFM about 6,900 mailed in Nov/Dec, plus 28,653 cold unverified.
- Use one tagged workflow per email from now on, not a campaign beside a workflow.
