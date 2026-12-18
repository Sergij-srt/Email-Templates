"""Build the three A/B/C templates for the DM BearingPoint partnership announcement.

Copy is Danilo's text from "BearingPoint_Partnership_Newsletter.pdf", verbatim.
Only the layout and the position of the announcement image differ:
  A - announcement-first: image directly under the header (the doc's "main visual")
  B - plain letter: no bar, no image, no buttons; text links only
  C - brief: text-only body, priorities as cards, image next to the CTAs in "Join us"

Brand: BearingPoint palette from bearingpoint.com (red #FF3D47, deep red #D52B1E,
maroon #330000, warm greys #FAF8F7 / #E6DEDA, taupe #806659). Font stack follows
their site (FS Albert -> Calibri -> Helvetica -> Arial).
"""
from pathlib import Path

OUT = Path(__file__).parent
UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-dm-bearingpoint"
PRESS = "https://www.bearingpoint.com/en/about-us/news-and-media/press-releases/bearingpoint-partners-with-danilo-mcgarry/"
IMG = "https://files.leadconnectorhq.com/file/6b0fd990927691569c1b664a/dm-bearingpoint-announcement-1200.jpg"
PHOTO = "https://files.leadconnectorhq.com/file/6af482f0512d2edab6a04e58/danilo.png"
BP_MAIL = "ce-danilo.mcgarry@bearingpoint.com"
# BCC: a copy of every email written to Danilo's BearingPoint address lands in GHL
# Conversations, so the "Customer replied" workflow creates the task for Danilo.
MAILTO = (f"mailto:{BP_MAIL}?bcc=danilo@mail.aifirstmaker.com"
          "&amp;subject=Making%20AI%20pay%20-%20BearingPoint%20and%20Danilo%20McGarry")

# D: the email opens pre-filled, so the reader only adds one line and presses send.
MAILTO_D = (f"mailto:{BP_MAIL}?bcc=danilo@mail.aifirstmaker.com"
            "&amp;subject=Exploring%20AI%20value%20with%20BearingPoint"
            "&amp;body=Hi%20Danilo%2C%0D%0A%0D%0AI%27d%20like%20to%20explore%20how%20BearingPoint%20and%20you%20could%20help"
            "%20our%20organisation%20get%20more%20value%20from%20AI.%0D%0A%0D%0AOur%20main%20priority%20right%20now%3A%20"
            "%0D%0A%0D%0ABest%20regards%2C%0D%0A")

# Tracked page (GHL funnel step /email-danilo-bearingpoint, published 4 Dec 2026): GHL counts the
# click, then the page opens the same pre-written email (TO BearingPoint, BCC GHL).
PAGE_D = "https://go.danilomcgarry.com/email-danilo-bearingpoint"


def page_link(content, extra=""):
    return f"{PAGE_D}?c={content}{extra}&amp;{UTM}&amp;utm_content={content}"


SUBJECT = "A new partnership. A bigger mission. Let's make AI pay."
PREVIEW = "Why I've partnered with BearingPoint and what this means for your business."

RED, DEEP, MAROON, BG, SAND, TAUPE, INK = "#FF3D47", "#D52B1E", "#330000", "#FAF8F7", "#E6DEDA", "#806659", "#1A1A1A"
FONT = "'FS Albert',Calibri,Helvetica,Arial,sans-serif"


def press(content):
    return f"{PRESS}?{UTM}&amp;utm_content={content}"


def p(text, extra=""):
    return (f'<p style="margin:0 0 18px;font-family:{FONT};font-size:17px;line-height:27px;'
            f'mso-line-height-rule:exactly;color:{INK};{extra}">{text}</p>')


def h2(text):
    return (f'<p style="margin:30px 0 12px;font-family:{FONT};font-size:13px;line-height:18px;'
            f'font-weight:bold;letter-spacing:1.5px;text-transform:uppercase;color:{DEEP};">{text}</p>')


GREETING = p('Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">{{contact.first_name}}</span>{{/if}},')
H1 = (f'<h1 style="margin:0 0 22px;font-family:{FONT};font-size:34px;line-height:40px;'
      f'mso-line-height-rule:exactly;font-weight:bold;letter-spacing:-0.5px;color:#000000;">'
      f'It&rsquo;s time to make AI pay.</h1>')

P_OPEN = [
    "I have an exciting announcement to share with you.",
    "<strong>Today, I&rsquo;m officially announcing my strategic partnership with BearingPoint as their Global Ambassador.</strong>",
    "Throughout my career, I&rsquo;ve generated billions in enterprise value through AI by redesigning operating models, creating new revenue streams, improving profitability and fundamentally changing how businesses compete.",
    "But my ambition has always been to help more companies achieve these results.",
    "For years, I&rsquo;ve been searching for a consultancy that shares this mission and, more importantly, has the execution capabilities to deliver it at scale.",
    "I&rsquo;ve experienced first-hand the frustration of investing millions in consultancies that produce impressive presentations and recommendations but struggle to translate them into tangible business results.",
]
P_DIFFERENT = (f'<p style="margin:4px 0 22px;font-family:{FONT};font-size:22px;line-height:29px;'
               f'mso-line-height-rule:exactly;font-weight:bold;color:{MAROON};">BearingPoint is different.</p>')
P_WHY = [
    "What impressed me was their technical expertise, entrepreneurial culture, deep industry knowledge and, above all, their ability to execute complex AI transformations.",
    "With its strategic alliance partner, BearingPoint brings together over 15,000 professionals serving clients in more than 70 countries.",
    "Together, we have the opportunity to help businesses globally turn AI into a genuine competitive and financial advantage.",
]
PRIORITIES = [
    ("Making AI pay.", "Moving beyond experimentation to measurable financial returns, improved profitability and new revenue streams."),
    ("Sovereign and trusted AI.", "Helping businesses retain control over their data, technology and AI investments."),
    ("Redesigning operating models.", "Preparing businesses for a future where people and AI agents work together."),
]
P_MEANS = [
    "Over the coming months, we&rsquo;ll take you behind the scenes of BearingPoint&rsquo;s own AI transformation and bring some extraordinary customer success stories to life.",
    "We&rsquo;ll speak directly with executives leading these transformations, explore the challenges they&rsquo;ve overcome, examine the financial results and share practical lessons you can apply within your own organisation.",
    "No theoretical frameworks without evidence. No technology for the sake of technology. Just an honest exploration of how businesses can generate significant, sustainable value through AI.",
]
P_JOIN = "If you&rsquo;re interested in exploring how BearingPoint and I could help your organisation achieve greater value from AI, I&rsquo;d love to hear from you directly."
P_CLOSE = [
    "This partnership is an important step towards expanding my mission and helping more businesses achieve what&rsquo;s genuinely possible with AI.",
    "<strong>It&rsquo;s time to make AI pay.</strong>",
]


def priorities_list():
    rows = ""
    for i, (t, d) in enumerate(PRIORITIES, 1):
        rows += (f'<tr><td width="34" valign="top" style="width:34px;padding:0 0 14px;font-family:{FONT};'
                 f'font-size:20px;line-height:27px;font-weight:bold;color:{DEEP};">{i}.</td>'
                 f'<td valign="top" style="padding:0 0 14px;font-family:{FONT};font-size:17px;line-height:27px;'
                 f'mso-line-height-rule:exactly;color:{INK};"><strong>{t}</strong> {d}</td></tr>')
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;margin:0 0 6px;border-collapse:collapse;">{rows}</table>')


def priorities_cards():
    rows = ""
    for i, (t, d) in enumerate(PRIORITIES, 1):
        rows += (f'<tr><td style="padding:0 0 10px;"><table role="presentation" width="100%" cellpadding="0" '
                 f'cellspacing="0" border="0" bgcolor="{BG}" style="width:100%;border-collapse:collapse;'
                 f'background-color:{BG};border-left:4px solid {RED};"><tr>'
                 f'<td width="44" valign="top" style="width:44px;padding:16px 0 16px 16px;font-family:{FONT};'
                 f'font-size:26px;line-height:28px;font-weight:bold;color:{DEEP};">{i}</td>'
                 f'<td valign="top" style="padding:16px 18px 16px 6px;font-family:{FONT};font-size:16px;'
                 f'line-height:25px;mso-line-height-rule:exactly;color:{INK};"><strong style="display:block;'
                 f'font-size:17px;color:#000000;margin:0 0 2px;">{t}</strong>{d}</td></tr></table></td></tr>')
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;margin:0 0 10px;border-collapse:collapse;">{rows}</table>')


def image(content, caption=True, pad="0 0 24px"):
    cap = ""
    if caption:
        cap = (f'<p style="margin:10px 0 0;font-family:{FONT};font-size:14px;line-height:20px;">'
               f'<a href="{press(content + "-caption")}" target="_blank" style="color:{DEEP};'
               f'text-decoration:underline;font-weight:bold;">Read the official partnership announcement &rarr;</a></p>')
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;border-collapse:collapse;"><tr><td style="padding:{pad};">'
            f'<a href="{press(content)}" target="_blank" style="text-decoration:none;display:block;">'
            f'<img src="{IMG}" width="520" alt="BearingPoint partners with global AI and transformation leader '
            f'Danilo McGarry. Together, we help organizations close the gap between AI investment and business value." '
            f'style="display:block;width:100%;max-width:520px;height:auto;border:0;outline:none;'
            f'font-family:{FONT};font-size:15px;line-height:22px;color:{INK};background-color:{SAND};" /></a>{cap}'
            f'</td></tr></table>')


def ctas(v, label="Email Danilo at BearingPoint", mailto=MAILTO, note="Or simply reply to this email."):
    primary = (
        f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" '
        f'href="{mailto}" style="height:54px;v-text-anchor:middle;width:520px;" arcsize="6%" stroke="f" fillcolor="{DEEP}">'
        f'<w:anchorlock/><center style="color:#ffffff;font-family:Arial,sans-serif;font-size:17px;font-weight:bold;">'
        f'{label}</center></v:roundrect><![endif]-->'
        f'<!--[if !mso]><!--><a href="{mailto}" style="display:block;padding:16px 20px;background-color:{DEEP};'
        f'border-radius:3px;font-family:{FONT};font-size:17px;line-height:22px;font-weight:bold;color:#ffffff;'
        f'text-align:center;text-decoration:none;">{label}</a><!--<![endif]-->')
    secondary = (
        f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" '
        f'href="{press(v + "-button")}" style="height:52px;v-text-anchor:middle;width:520px;" arcsize="6%" '
        f'strokecolor="{MAROON}" strokeweight="1.5pt" fillcolor="#ffffff"><w:anchorlock/><center style="color:{MAROON};'
        f'font-family:Arial,sans-serif;font-size:16px;font-weight:bold;">Read the official announcement</center>'
        f'</v:roundrect><![endif]-->'
        f'<!--[if !mso]><!--><a href="{press(v + "-button")}" target="_blank" style="display:block;padding:14px 20px;'
        f'background-color:#ffffff;border:2px solid {MAROON};border-radius:3px;font-family:{FONT};font-size:16px;'
        f'line-height:22px;font-weight:bold;color:{MAROON};text-align:center;text-decoration:none;">'
        f'Read the official announcement</a><!--<![endif]-->')
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;border-collapse:separate;margin:4px 0 0;"><tr><td style="padding:0 0 12px;">{primary}'
            f'</td></tr><tr><td style="padding:0;">{secondary}</td></tr></table>'
            f'<p style="margin:14px 0 0;font-family:{FONT};font-size:14px;line-height:21px;color:{TAUPE};'
            f'text-align:center;">{note}</p>')


def contact_line(mailto=MAILTO):
    return p(f'Get in touch with me: <a href="{mailto}" style="color:{DEEP};text-decoration:underline;'
             f'font-weight:bold;white-space:nowrap;">{BP_MAIL}</a>')


def signature():
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;border-collapse:collapse;margin:26px 0 0;"><tr>'
            f'<td width="64" valign="middle" style="width:64px;padding:0 14px 0 0;"><img src="{PHOTO}" width="56" '
            f'height="70" alt="Danilo McGarry" style="display:block;width:56px;height:70px;border:0;border-radius:4px;" /></td>'
            f'<td valign="middle" style="font-family:{FONT};"><p style="margin:0 0 2px;font-size:18px;line-height:23px;'
            f'font-weight:bold;color:#000000;">Danilo McGarry</p><p style="margin:0;font-size:14px;line-height:20px;'
            f'color:{TAUPE};">Global BearingPoint Ambassador</p></td></tr></table>')


LOGO = "https://files.leadconnectorhq.com/file/6afab85077a01e46221fed8c/aimcgarry-logo-small-png-yyv9edw34auzpq3l-1.png"


def header():
    """DM brand bar (same as the other DM campaigns): face, name with caption, AI McGarry logo."""
    return (f'<tr><td class="pad brand" style="padding:8px 40px 20px;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;table-layout:fixed;border-collapse:collapse;"><tr>'
            f'<td class="brand-portrait-cell" width="58" valign="middle" style="width:58px;padding-right:10px;">'
            f'<img src="{PHOTO}" width="48" height="60" alt="Danilo McGarry" style="display:block;width:48px;height:60px;'
            f'border:0;border-radius:8px;" /></td>'
            f'<td valign="middle" style="font-family:{FONT};">'
            f'<p class="brand-name" style="margin:0 0 2px;font-size:19px;line-height:23px;font-weight:bold;color:#000000;">'
            f'Danilo McGarry</p>'
            f'<p class="brand-cap" style="margin:0;font-size:13px;line-height:18px;color:{TAUPE};">'
            f'Global BearingPoint Ambassador</p></td>'
            f'<td class="brand-logo-cell" width="32%" align="right" valign="middle" style="width:32%;padding-left:14px;">'
            f'<!--[if mso]><span style="color:#000000;font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:bold;">'
            f'AI McGarry</span><![endif]-->'
            f'<!--[if !mso]><!--><img class="brand-logo" src="{LOGO}" width="165" height="44" alt="AI McGarry" '
            f'style="display:block;width:165px;max-width:100%;height:auto;border:0;color:#000000;font:12px Arial,sans-serif;" />'
            f'<!--<![endif]--></td></tr></table></td></tr>')


def footer(terms=True):
    t = (f'&nbsp;&nbsp;&middot;&nbsp;&nbsp;<a href="https://danilomcgarry.com/terms" target="_blank" '
         f'style="color:{MAROON};text-decoration:underline;">Terms &amp; Privacy</a>') if terms else ""
    return (f'<tr><td class="pad" style="padding:26px 40px 34px;font-family:{FONT};font-size:12px;line-height:19px;'
            f'color:{TAUPE};">'
            f'<p style="margin:0 0 8px;">Advertisement from Danilo McGarry, sent on behalf of Illimitato Limited. '
            f'Unit 182, 54 Bloomfield Avenue, Belfast, Northern Ireland, BT5 5AD, United Kingdom.</p>'
            f'<p style="margin:0;"><a href="{{{{email.unsubscribe_link}}}}" style="color:{MAROON};text-decoration:underline;">'
            f'Unsubscribe</a>{t}</p></td></tr>')


def page(title_comment, body, bg=BG, terms=True):
    pre_pad = "&#847;&zwnj;&nbsp;" * 40
    return f"""<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<meta http-equiv="X-UA-Compatible" content="IE=edge" />
<meta name="x-apple-disable-message-reformatting" />
<meta name="format-detection" content="telephone=no,address=no,email=no,date=no,url=no" />
<meta name="color-scheme" content="light" />
<meta name="supported-color-schemes" content="light" />
<title>{SUBJECT}</title>
<!-- {title_comment} -->
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch><o:AllowPNG/></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
a[x-apple-data-detectors]{{color:inherit !important;text-decoration:none !important;}}
@media screen and (max-width:620px){{.pad{{padding-left:22px !important;padding-right:22px !important;}}.hide-sm{{display:none !important;}}h1{{font-size:29px !important;line-height:35px !important;}}.brand{{padding-top:4px !important;padding-bottom:16px !important;}}}}
@media only screen and (max-width:480px){{.brand-portrait-cell{{width:50px !important;}}.brand-portrait-cell img{{width:40px !important;height:auto !important;}}.brand-name{{font-size:17px !important;line-height:21px !important;}}.brand-cap{{font-size:12px !important;line-height:16px !important;}}.brand-logo-cell{{width:120px !important;padding-left:8px !important;}}.brand-logo{{width:120px !important;height:auto !important;}}}}
</style>
</head>
<body style="margin:0;padding:0;width:100%;background-color:{bg};-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div style="display:none;max-height:0;max-width:0;overflow:hidden;opacity:0;font-size:1px;line-height:1px;color:{bg};mso-hide:all;">{PREVIEW}{pre_pad}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{bg}" style="width:100%;background-color:{bg};border-collapse:collapse;">
<tr><td align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;border-collapse:collapse;">
{header()}
<tr><td class="pad" bgcolor="#ffffff" style="padding:6px 40px 36px;background-color:#ffffff;border-top:4px solid {RED};">
{body}
</td></tr>
{footer(terms)}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
"""


def body_common_head():
    return H1 + GREETING + "".join(p(x) for x in P_OPEN)


def why_block():
    return "".join(p(x) for x in P_WHY)


def means_block():
    return h2("What this means for you") + "".join(p(x) for x in P_MEANS)


def close_block():
    return "".join(p(x) for x in P_CLOSE) + signature()


def variant_a():
    body = (image("a-image", caption=False, pad="24px 0 28px") + body_common_head() + P_DIFFERENT + why_block()
            + h2("Our three priorities for 2027") + priorities_list() + means_block()
            + h2("Join us") + p(P_JOIN) + contact_line() + ctas("a") + '<div style="height:26px;line-height:26px;">&nbsp;</div>'
            + close_block())
    return page("BearingPoint announcement / A - announcement-first (image under header)", body)


PLAIN = "font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#222222;"


def pp(text, extra=""):
    return f'<p style="margin:0 0 15px;{PLAIN}{extra}">{text}</p>'


def plink(href, text, blank=True):
    t = ' target="_blank"' if blank else ""
    return f'<a href="{href}"{t} style="color:#1155CC;text-decoration:underline;">{text}</a>'


def variant_b():
    """B - plain letter: looks like a personal email typed in Gmail. No bar, no image, no buttons.

    Same words as the other variants; the press release and the email CTA are plain text links.
    """
    announce = ("Today, I&rsquo;m officially announcing my strategic partnership with BearingPoint as their "
                "Global Ambassador.")
    prio = "".join(pp(f"{i}. <b>{t}</b> {d}", "margin:0 0 8px;") for i, (t, d) in enumerate(PRIORITIES, 1))
    body = (pp('Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">{{contact.first_name}}</span>{{/if}},')
            + pp(P_OPEN[0]) + pp(announce) + "".join(pp(x) for x in P_OPEN[2:])
            + pp("<b>BearingPoint is different.</b>") + "".join(pp(x) for x in P_WHY)
            + pp("Our three priorities for 2027:", "margin:0 0 8px;") + prio + '<div style="height:7px;line-height:7px;">&nbsp;</div>'
            + "".join(pp(x) for x in P_MEANS) + pp(P_JOIN)
            + pp("Get in touch with me: " + plink(MAILTO, BP_MAIL, blank=False))
            + pp("The official announcement is here: " + plink(press("b-text"), "BearingPoint partners with Danilo McGarry"))
            + pp("Or simply reply to this email.")
            + "".join(pp(x.replace("<strong>", "").replace("</strong>", "")) for x in P_CLOSE)
            + pp("Danilo McGarry<br />Global BearingPoint Ambassador", "margin:0 0 28px;")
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
<!-- BearingPoint announcement / B - plain letter (no bar, no image, text links) -->
</head>
<body style="margin:0;padding:0;background-color:#ffffff;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;font-size:1px;line-height:1px;color:#ffffff;mso-hide:all;">{PREVIEW}{"&#847;&zwnj;&nbsp;" * 40}</div>
<div style="max-width:600px;padding:16px;">
{body}
</div>
</body>
</html>
"""


def variant_c():
    body = ('<div style="height:26px;line-height:26px;">&nbsp;</div>' + body_common_head() + P_DIFFERENT + why_block()
            + h2("Our three priorities for 2027") + priorities_cards() + means_block()
            + h2("Join us") + p(P_JOIN) + contact_line() + image("c-image", caption=False, pad="4px 0 18px") + ctas("c")
            + '<div style="height:26px;line-height:26px;">&nbsp;</div>' + close_block())
    return page("BearingPoint announcement / C - brief (priority cards, image next to the CTAs)", body)


def variant_d():
    """D - optimised for clicks and inbox placement (one letter, not part of the A/B/C split).

    Inbox: opens like a personal letter (greeting first, no big headline or image above the text),
    white canvas, one external link domain besides the unsubscribe (bearingpoint.com), and a P.S.
    that invites a one-word reply - replies are the strongest signal for Gmail's Primary tab.
    Clicks: a contextual link to the announcement in the second paragraph (first screen on mobile),
    the image right after the announcement instead of at the end, buttons unchanged (doc order).
    """
    link = (f'<a href="{press("d-intro")}" target="_blank" style="color:{DEEP};text-decoration:underline;">'
            f'strategic partnership with BearingPoint</a>')
    announce = f"<strong>Today, I&rsquo;m officially announcing my {link} as their Global Ambassador.</strong>"
    ps = p('<strong>P.S.</strong> Which of the three priorities matters most to your business in 2027? '
           'Just reply with 1, 2 or 3.', "margin:26px 0 0;")
    body = ('<div style="height:20px;line-height:20px;">&nbsp;</div>' + GREETING + p(P_OPEN[0]) + p(announce)
            + image("d-image", caption=False, pad="4px 0 26px") + "".join(p(x) for x in P_OPEN[2:])
            + P_DIFFERENT + why_block() + h2("Our three priorities for 2027") + priorities_list() + means_block()
            + h2("Join us") + p(P_JOIN) + contact_line(page_link("d-address"))
            + ctas("d", label="Start a conversation with me &rarr;", mailto=page_link("d-button"),
                   note="Takes 30 seconds: the email is pre-written. Or simply reply to this one.") + '<div style="height:26px;line-height:26px;">&nbsp;</div>'
            + close_block() + ps)
    return page("BearingPoint announcement / D - optimised (letter-first, early link, reply P.S.)", body,
                bg="#ffffff", terms=False)


# ---- Round 2 (7 Dec 2026): every branch is built on D; each tests one click lever. ----
# 2x2 design: early button (yes/no) x one-click priority picker (yes/no).
#   A2 = D + early button        B2 = D + priority picker
#   C2 = D + both                D  = control (unchanged)
# All buttons go to the tracked page, so GHL counts every press as a click.

def early_cta(v):
    """Compact primary button on the first screen, right after the announcement image."""
    href = page_link(f"{v}-early")
    btn = (f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" '
           f'href="{href}" style="height:50px;v-text-anchor:middle;width:520px;" arcsize="6%" stroke="f" fillcolor="{DEEP}">'
           f'<w:anchorlock/><center style="color:#ffffff;font-family:Arial,sans-serif;font-size:16px;font-weight:bold;">'
           f'Talk to me about AI at your organisation &rarr;</center></v:roundrect><![endif]-->'
           f'<!--[if !mso]><!--><a href="{href}" style="display:block;padding:15px 20px;background-color:{DEEP};'
           f'border-radius:3px;font-family:{FONT};font-size:16px;line-height:21px;font-weight:bold;color:#ffffff;'
           f'text-align:center;text-decoration:none;">Talk to me about AI at your organisation &rarr;</a><!--<![endif]-->')
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;border-collapse:separate;margin:0 0 8px;"><tr><td style="padding:0;">{btn}</td></tr></table>'
            f'<p style="margin:0 0 26px;font-family:{FONT};font-size:13px;line-height:19px;color:{TAUPE};text-align:center;">'
            f'Opens a short pre-written email to me. 30 seconds.</p>')


def priority_picker(v):
    """One-click picker under the three priorities: each option is a tracked link to the page,
    which opens the pre-written email with that priority already filled in (p=1..3)."""
    rows = ""
    for i, (t, _) in enumerate(PRIORITIES, 1):
        href = page_link(f"{v}-pick-{i}", extra=f"&amp;p={i}")
        rows += (f'<tr><td style="padding:0 0 8px;"><a href="{href}" style="display:block;padding:13px 16px;'
                 f'background-color:#ffffff;border:2px solid {DEEP};border-radius:3px;font-family:{FONT};font-size:16px;'
                 f'line-height:21px;font-weight:bold;color:{DEEP};text-decoration:none;">'
                 f'<span style="color:{MAROON};">{i}.</span>&nbsp; {t.rstrip(".")} &rarr;</a></td></tr>')
    return (f'<p style="margin:10px 0 10px;font-family:{FONT};font-size:17px;line-height:26px;font-weight:bold;'
            f'color:#000000;">Which one matters most to you right now? Pick one:</p>'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;border-collapse:separate;margin:0 0 6px;">{rows}</table>'
            f'<p style="margin:2px 0 24px;font-family:{FONT};font-size:13px;line-height:19px;color:{TAUPE};">'
            f'One click opens a pre-written email to me with your choice filled in.</p>')


def variant_d2(v, early, picker, comment):
    link = (f'<a href="{press(v + "-intro")}" target="_blank" style="color:{DEEP};text-decoration:underline;">'
            f'strategic partnership with BearingPoint</a>')
    announce = f"<strong>Today, I&rsquo;m officially announcing my {link} as their Global Ambassador.</strong>"
    ps = p('<strong>P.S.</strong> Which of the three priorities matters most to your business in 2027? '
           'Just reply with 1, 2 or 3.', "margin:26px 0 0;")
    body = ('<div style="height:20px;line-height:20px;">&nbsp;</div>' + GREETING + p(P_OPEN[0]) + p(announce)
            + image(v + "-image", caption=False, pad="4px 0 " + ("16px" if early else "26px"))
            + (early_cta(v) if early else "")
            + "".join(p(x) for x in P_OPEN[2:])
            + P_DIFFERENT + why_block() + h2("Our three priorities for 2027") + priorities_list()
            + (priority_picker(v) if picker else "") + means_block()
            + h2("Join us") + p(P_JOIN) + contact_line(page_link(v + "-address"))
            + ctas(v, label="Start a conversation with me &rarr;", mailto=page_link(v + "-button"),
                   note="Takes 30 seconds: the email is pre-written. Or simply reply to this one.")
            + '<div style="height:26px;line-height:26px;">&nbsp;</div>' + close_block() + ps)
    return page(comment, body, bg="#ffffff", terms=False)


def variant_a2():
    return variant_d2("a2", True, False, "BearingPoint round 2 / A2 = D + early button")


def variant_b2():
    return variant_d2("b2", False, True, "BearingPoint round 2 / B2 = D + one-click priority picker")


def variant_c2():
    return variant_d2("c2", True, True, "BearingPoint round 2 / C2 = D + early button + priority picker")


if __name__ == "__main__":
    for name, fn in (("variant-a-announcement-first.html", variant_a),
                     ("variant-b-plain.html", variant_b),
                     ("variant-c-brief.html", variant_c),
                     ("variant-d-optimised.html", variant_d),
                     ("variant-a2-d-early-button.html", variant_a2),
                     ("variant-b2-d-priority-picker.html", variant_b2),
                     ("variant-c2-d-early-and-picker.html", variant_c2)):
        html = fn()
        (OUT / name).write_text(html)
        print(name, len(html.encode()), "bytes")
