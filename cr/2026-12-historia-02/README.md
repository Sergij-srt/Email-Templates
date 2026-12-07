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
