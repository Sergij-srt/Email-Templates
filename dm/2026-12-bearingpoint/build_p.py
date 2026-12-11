"""Round 6 (8 Dec 2026): P = plain personal letter, tuned for clicks.

Hypothesis: a plain letter (no images, no buttons, no colour blocks) looks like a 1:1 email, so
Gmail is more likely to file it under Primary and it reads less like marketing.
Copy is Danilo's, verbatim, as in round-1 B. Differences from round-1 B:
  - the CTA links go to the tracked CTA page (round-1 B used a raw mailto:, which click tracking
    does not count), so P's clicks are comparable with A3/A4;
  - an early text link right after the announcement sentence;
  - a clickable P.S.
"""
from pathlib import Path

from build import BP_MAIL, P_CLOSE, P_JOIN, P_MEANS, P_OPEN, P_WHY, PREVIEW, PRIORITIES, SUBJECT, page_link, pp, press


def plink(href, text):
    return f'<a href="{href}" target="_blank" style="color:#1155CC;text-decoration:underline;">{text}</a>'


def variant_p():
    v = "p"
    announce = ("Today, I&rsquo;m officially announcing my strategic partnership with BearingPoint as their "
                "Global Ambassador.")
    prio = "".join(pp(f"{i}. <b>{t}</b> {d}", "margin:0 0 8px;") for i, (t, d) in enumerate(PRIORITIES, 1))
    body = (pp('Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">{{contact.first_name}}</span>{{/if}},')
            + pp(P_OPEN[0]) + pp(announce)
            + pp("If you&rsquo;d like to talk about AI at your organisation, "
                 + plink(page_link(v + "-early"), "you can write to me here") + " (the email is pre-written, 30 seconds).")
            + "".join(pp(x) for x in P_OPEN[2:])
            + pp("<b>BearingPoint is different.</b>") + "".join(pp(x) for x in P_WHY)
            + pp("Our three priorities for 2027:", "margin:0 0 8px;") + prio + '<div style="height:7px;line-height:7px;">&nbsp;</div>'
            + "".join(pp(x) for x in P_MEANS) + pp(P_JOIN)
            + pp("Get in touch with me: " + plink(page_link(v + "-address"), BP_MAIL))
            + pp("The official announcement is here: " + plink(press(v + "-text"), "BearingPoint partners with Danilo McGarry"))
            + pp("Or simply reply to this email.")
            + "".join(pp(x.replace("<strong>", "").replace("</strong>", "")) for x in P_CLOSE)
            + pp("Danilo McGarry<br />Global BearingPoint Ambassador", "margin:0 0 18px;")
            + pp("P.S. Which of the three priorities matters most to your business in 2027? Just reply with 1, 2 or 3, or "
                 + plink(page_link(v + "-ps"), "tell me in one click") + ".", "margin:0 0 28px;")
            + f'<p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:11px;line-height:17px;color:#888888;">'
              f'Advertisement from Danilo McGarry, sent on behalf of Illimitato Limited. Unit 182, 54 Bloomfield Avenue, '
              f'Belfast, Northern Ireland, BT5 5AD, United Kingdom. '
              f'<a href="{{{{email.unsubscribe_link}}}}" style="color:#888888;text-decoration:underline;">Unsubscribe</a></p>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<meta name="x-apple-disable-message-reformatting" />
<title>{SUBJECT}</title>
<!-- BearingPoint round 6 / P - plain letter, tracked links, early link + clickable P.S. -->
</head>
<body style="margin:0;padding:0;background-color:#ffffff;">
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#888888;">{PREVIEW}{"&#847;&zwnj;&nbsp;" * 40}</div>
<div style="max-width:600px;padding:16px;">
{body}
</div>
</body>
</html>
"""


if __name__ == "__main__":
    html = variant_p()
    (Path(__file__).parent / "variant-p-plain-click.html").write_text(html)
    print(len(html.encode()), "bytes")
