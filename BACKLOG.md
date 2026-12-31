# Backlog: email marketing (DM + AFM)

Tasks agreed with Serhii to do later. Newest first.

## Hygiene workflows in place (26 Nov 2026), for reference

- DM `DM | Utility - Set Email DND (tag action:email-dnd)`: add tag `action:email-dnd` to any contacts (bulk is fine) → Email DND, score −100, tag removed. Use it instead of per-contact DND.
- DM `DM | Hygiene - Bounce suppression (2 strikes)`: Mailgun `failed` → 1st time `status:bounce-1`; 2nd time `status:hard-bounced` + `invalid email/bounced` + Email DND + score −100 + remove good/risky/hot lead/warm lead.
- DM `Mark invalid emails (validator bad/undeliverable)` (was "Mark bounced emails as invalid"): now only validator tags `bad` / `undeliverable` → `invalid email/bounced` + Email DND. The any-bounce trigger and `unknown_deliverability` trigger were removed.
- DM seeds: 235 warm-up inboxes (`trunk-rocky` replies) tagged `status:seed` + Email DND.
- AFM `AFM | Hygiene - Bounce suppression (2 strikes)`: same logic as DM.

## Audit status (12-point checklist), 3 Dec 2026

1. Exclude bounced + email DND - done (2-strike bounce suppression, guards in every campaign).
2. AFM bounce suppression workflow - done.
3. Seeds + role addresses suppressed - done.
4. Replies into GHL - done via BCC (closed 4 Dec; inbox connection not needed).
5. GHL calendars - open: AFM "Schedule an Appointment" is active but has no team member and no meeting location; waiting on Danilo's developer. DM stays reply-first.
6. Customer replied workflow - done in DM, AFM and (3 Dec) Certified Renewables: `CR | Email - Customer replied -> Pipeline + task for Ben` + `CR | Hygiene - Opt-out by reply -> Email DND`.
7. Non-opener cut-off - rule set 3 Dec: every new native campaign excludes GHL segment `unengaged_last_5_campaigns` (DM 8,696, CR 216, AFM 0 because AFM sends by workflow). BearingPoint exempt at Danilo's request.
8. SPF/DKIM/DMARC - closed 4 Dec by Serhii (DNS changes skipped). SPF ok on all three. DMARC: DM p=none without rua (add rua), AFM p=none with rua (move to quarantine after 2 clean weeks), CR p=quarantine. DNS changes are registrar-side.
9. Scoring on replies/bookings - done; open-based hot/warm tags deleted 2 Dec.
10. One UTM + tag scheme - done for new campaigns; legacy tag clean-up partly done (hot/warm removed).
11. Fixed links + test send before each campaign - done 4 Dec: scheduled task "Email pre-send QA (DM, AFM, CR)" runs Mon-Fri 07:57 and 12:57 London. It checks new or scheduled campaigns and templates updated in the last 26 h in all three sub-accounts (subject, sender, unsubscribe link, links, merge fallbacks). It test-sends every A/B version to Serhii's GHL user and pauses a campaign only if the subject or unsubscribe link is missing. Needs the GHL connector added to the task in claude.ai.
12. Reporting - done: live scorecard https://claude.ai/artifact/LmM55KigHjzzAqZMGSvWSr and `reports/2026-11-monthly-email-report.md`.

- BearingPoint tracked CTA page ready: `dm/2026-12-bearingpoint/cta-page-email-danilo-bearingpoint.html` (GHL blocks mailto: as trigger-link/redirect target and HTML uploads, so it must be pasted into a funnel step /email-danilo-bearingpoint). Then switch template D's email CTA to that URL.

## 3 Dec 2026 - done

- Results (GHL stats): DM BearingPoint 5,843 sent, open 54.2%, click 1.31%, bounce 0.65%, 0 complaints, 1 unsub; by variant clicks D 1.78% > A 1.37% > C 1.25% > B plain 0.83%. AFM #5 rerun 18,993 sent, open 56.8%, click 31.5% (scanner/booking-trigger inflated), bounce 0.3%. CR Cold Outreach #2 45,987 sent, open 14.6%, click 1.08%, bounce 0.6%, 11 replies.
- DM: native Email Campaign `DM | BearingPoint partnership Dec 2026 - D (remaining list, batched)` scheduled from 3 Dec 11:45 London: everyone without the BearingPoint tag and without suppression/cold/possibly_deliverable tags (estimate 36,349 before DND), 400 every 30 min, 08:00-17:00 Mon-Fri.
- CR: Codex workflow `Historia Email 02 - Solar & Battery A/B/C` reviewed (Ofgem Jan 2027 cap figures checked: GBP 1,723 -> 2,166) and published; 300-contact pilot resumed. Remaining 65,346 eligible need a UI bulk 'Add to workflow' (API has no filter-based enrolment).
- Native Email Campaigns accept tag-exclusion audiences (custom_segment) and batch sending: use them for big single-version sends instead of tagging contacts one page at a time.

## 2 Dec 2026 - done

- DM BearingPoint campaign launched (workflow `DM | BearingPoint partnership Dec 2026 - A/B/C/D`, 25% each, Drip 10/min): 8,083 contacts enrolled (target was 7,000; extra came from a UI bulk add of active readers). First 100 were the oldest cold leads: 15 of them blocked by GHL as invalid addresses, so cold leads (`cold leads 1-1000`) and `possibly_deliverable` are excluded from later batches.
- DM tags `hot lead` (28,924 contacts) and `warm lead` (41,299) deleted from the location (open-based, misleading). Nothing published used them.
- AFM sender changed to Danilo McGarry `danilo@mail.afmcreatorstudio.com` on the six current templates (R2 B1/B2/D, Email 03 A/B/C). Next AFM campaign workflow: use the same address on every email step.
- Live scorecard: https://claude.ai/artifact/LmM55KigHjzzAqZMGSvWSr (DM BearingPoint by variant, pipelines, AFM latest campaign; loads from GHL on open).
- Still manual: connect hi@ (DM, Danilo's user) and alex@ (AFM, Alex's user) mailboxes in GHL - Settings > Profile > Integrations (Google / Microsoft), per user. No API for it.

## 1 Dec 2026 - done

- Rerun campaigns (AFM #5 rerun, DM All #4 rerun) were sending old template copies. Fixed in place, mid-send (~10k remaining sends): AFM - trigger link on all calendar links, BCC on mailto:alex@, Instagram/LinkedIn removed, greeting fallback, UTM `2026-12-afm-01-rerun`; DM - credential "Former Head of AI Fortune 100 companies", BCC on mailto:hi@, greeting fallback, UTM `2026-12-dm-all-01-rerun`.
- Left-company auto-replies -> `status:left-company` + Email DND (AFM + DM workflows).
- Out-of-office -> `status:ooo` for 14 days; maternity/parental/sabbatical -> `status:ooo-long` for 90 days (AFM + DM). No DND.
- Reply filters extended (Thanksgiving closure, "responses may be delayed", French left-company). GHL phrase match is word-based: "autres horizons" does not match "dautres horizons".
- AFM book-click workflow now creates the opportunity in **New Lead** ("clicked to book (unverified)"), not Hot Lead; 314 click-created Hot Leads moved to New Lead. Hot Lead now = replies + manual.
- DM drafted: AI Email CTA Tracking, Click on the trigger link, vsl campaign sent, Manual Workflow Removal (0 runs/30 days), warm lead / hot lead score labels (open-based).
- AFM round-2 test (16,129 sends, human booking clicks >= 2 min after send): B1 control 0.25%, D plain letter 0.15%, B2 new subject 0.13%; 0 human replies. B1 format is the AFM default.

## Still open from the audit

- DM: Customer replied → pipeline + task (copy of the AFM workflow; owner to confirm).
- DM: rebuild scoring on intent; switch off the open-based scoring workflows.
- Reply-to on both brands to an address on the mail. subdomain so replies land in GHL Conversations.
- DM #3 live email copies still show the old credential line (needs DM token or paste in UI).
- Campaign skeleton workflow (pre-send guard correctly wired) to clone for every send.
- Monthly report: replies, opportunities, meetings per campaign.
- DMARC rua on both mail. subdomains; then p=quarantine; DKIM 2048-bit.

## Out-of-office classifier with a temporary tag (both accounts, AFM first)

Agreed 26 Nov 2026. Not built yet.

- Trigger: Customer replied (email) and the body contains auto-reply phrases ("out of office", "automatic reply", "annual leave", "on leave", "away from the office", "back on", ...).
- Add tag `status:ooo` and set custom field `OOO since` = today. **No DND.**
- Wait: 90 days if the text mentions maternity / parental leave / sabbatical, otherwise 14 days.
- Then remove `status:ooo`, so the contact gets campaigns again.
- Re-entry on, so a later auto-reply starts a new pause.
- The "Customer replied" workflow removes `status:ooo` early when a human reply arrives.
- Campaign guard (pre-send if/else) skips contacts with `status:ooo` while the tag is on.
- Separate branch, permanent: "left the company" / "no longer with" / "no longer work" → tag `status:left-company` + Email DND + engagement score to 0.
- Limitation: GHL cannot read the return date from the text, so the wait is fixed (14 / 90 days).

## Standing sending rule (Serhii, 16 Dec 2026) — all three accounts

- We do not follow the day-by-day schedule in Danilo's documents. The cap is ~10,000 emails/day per account and there must be a send every working day.
- One email at a time: keep sending the current email every day until every contact in the list has had it, then start the next email.
- Order: the contacts whose last email is the OLDEST go first.
- GHL "Last Activity" is NOT a reliable proxy: email-campaign sends do not update it (16 Dec: ~8.5k CR campaign sends, only 50 contacts with activity that day).
  Use the send-date groups we can see (workflow tags) instead, and prefer workflows over email campaigns because workflows tag every recipient.
