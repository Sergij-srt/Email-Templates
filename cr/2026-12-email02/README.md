# CRS | Email 02 of 06: "Would your freezer stay on in a power cut?"

Source: Danilo's `CRS_December_to_January_2027_2.pdf`, day 4. Body copy word for word (checked against the PDF). Layout C, as agreed for the whole series; logo is the only image.
Template `6b2babf6ac96b5bea7b41b0e`, prepared 23 Dec 2026, scheduled the same day (see below).

Words not in the document (UI only): "Your free backup consultation", the two boxes "Backup option 1 / 2", "Free / No obligation / No salespeople", trust marks, signature, footer.
Sender in the template is still `info@send.certifiedflippa.com`; change it once `send.certifiedrenewables.com` exists.

## Send (scheduled 23 Dec, user decided not to wait for the new domain)

Order = order in which contacts got Email 01. Audiences frozen at scheduling and disjoint; bounce tags excluded. London time, 09:00-17:00. No sending on 25 Dec, 28 Dec, 1 Jan.

| Group | Campaign | Got Email 01 | Est. | Start | Rate |
|---|---|---|---|---|---|
| 1 | `6b2bd2d4eff78134df10d2a2` (src `gfumJixDZxs63wQrj504`) | 16-17 Dec | 5,818 | Wed 23 Dec 14:15 | 1,200/h |
| 2 | `6b2bd2d55e614edb50ade6d4` (src `ikB9mi0oMbyq3oEtA5ki`) | 17-18 Dec | 10,685 | Thu 24 Dec 11:00 | 1,100/h |
| 3 | `6b2bd3444a77c45d7764fd9e` (src `Z9uaXkP58iEY207wmXlP`) | 18-21 Dec | 12,801 | Tue 29 Dec 12:00 | 1,100/h |
| 4 | `6b2bd345c791533e849872fc` (src `gpXsJBCz48AUSaP2wrwJ`) | 22-23 Dec | not estimated, ~14k | Wed 30 Dec 15:00 | 1,100/h |

Groups 1 and 4 split on `engaged_last_30_days` as of 23 Dec, so about 1,200 contacts from the 16-17 Dec send are now in group 4.
If the new sender domain is ready before 29 Dec, pause groups 3 and 4 and reschedule them with the new sender.

## 28 Dec 2026: campaigns replaced by a workflow

Groups 2-4 stay paused (user: workflows only). Workflow `0993b8db-5c5c-4a82-8d48-4047f80b1502`; see
`research/2026-12-xmas-audit/EMAIL-02.md`. Greeting is now `Hi {{default contact.first_name "there"}},`.
