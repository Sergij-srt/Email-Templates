"""Round 3 (7 Dec 2026): premium redesign of two DM BearingPoint branches.

Same premium system as CR Historia 02 (hero image, dark hero panel, cards, stat band,
dark "what this means" panel, VML buttons, fluid header), in BearingPoint colours.

  A3 = premium layout + hero button            (replaces A2 in template A)
  C3 = premium layout + hero button + picker   (replaces C2 in template C)
  B2 (letter + picker) and D (letter control) stay as they are.

That gives a 2x2: layout (premium / letter) x one-click priority picker (yes / no).

Danilo's copy is verbatim from build.py. The one structural change: the announcement
sentence moves into the hero panel, so the body opens with the greeting and
"Throughout my career..." (the filler line "I have an exciting announcement to share
with you." is dropped because the hero already is the announcement).
"""
from pathlib import Path

from build import (BP_MAIL, IMG, P_CLOSE, P_JOIN, P_MEANS, P_OPEN, P_WHY, PREVIEW, PRIORITIES,
                   SUBJECT, page_link, press)

OUT = Path(__file__).parent
FACE = "https://files.leadconnectorhq.com/file/6b168799d8764cb089cab8b9/dm-danilo-face-240.jpg"
LOGO = "https://files.leadconnectorhq.com/file/6afab85077a01e46221fed8c/aimcgarry-logo-small-png-yyv9edw34auzpq3l-1.png"

RED, DEEP, MAROON, WARM, SAND, TAUPE, INK = "#FF3D47", "#D52B1E", "#330000", "#FAF8F7", "#E6DEDA", "#806659", "#1A1A1A"
PINK = "#ffb3b7"     # eyebrow on maroon (AA on #330000)
SOFT = "#e9d9d5"     # body text on maroon
CANVAS = "#f1ecea"
FONT = "'FS Albert',Calibri,Helvetica,Arial,sans-serif"


def fs(size, lh, weight=400, color=INK):
    return (f"color:{color};font-family:{FONT};font-size:{size}px;line-height:{lh}px;"
            f"font-weight:{weight};mso-line-height-rule:exactly;")


def eyebrow(text, color=DEEP, extra=""):
    return (f'<p style="margin:0 0 14px;{fs(12, 16, 700, color)}letter-spacing:2px;'
            f'text-transform:uppercase;{extra}">{text}</p>')


def para(text, extra="", color=INK, size=17, lh=27):
    return f'<p style="margin:0 0 18px;{fs(size, lh, 400, color)}{extra}">{text}</p>'


def button(href, label, bg, fg, border=None, height=56, size=18, vml_w=520):
    stroke = (f'strokecolor="{border}" strokeweight="1.5pt"' if border else 'stroke="f"')
    b = f"border:2px solid {border};" if border else ""
    pad = "15px 22px" if border else "17px 22px"
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" '
            f'style="border-collapse:separate;"><tr><td align="center" bgcolor="{bg}" '
            f'style="background-color:{bg};border-radius:6px;">'
            f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" '
            f'href="{href}" style="height:{height}px;v-text-anchor:middle;width:{vml_w}px;" arcsize="10%" {stroke} '
            f'fillcolor="{bg}"><w:anchorlock/><center style="color:{fg};font-family:Arial,sans-serif;font-size:{size}px;'
            f'font-weight:bold;">{label}</center></v:roundrect><![endif]-->'
            f'<!--[if !mso]><!--><a href="{href}" target="_blank" style="display:block;padding:{pad};{b}border-radius:6px;'
            f'{fs(size, 22, 700, fg)}text-decoration:none;text-align:center;">{label}</a><!--<![endif]-->'
            f'</td></tr></table>')


def header(v):
    return (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:14px 14px 0 0;'
            f'padding:18px 32px 16px;">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>'
            f'<td width="56" valign="middle" style="width:56px;padding:0 12px 0 0;">'
            f'<img src="{FACE}" width="44" height="55" alt="Danilo McGarry" style="display:block;width:44px;height:55px;'
            f'border:0;border-radius:8px;{fs(12, 16, 700)}"></td>'
            f'<td valign="middle"><p style="margin:0 0 2px;{fs(18, 22, 700, "#000000")}">Danilo McGarry</p>'
            f'<p style="margin:0;{fs(13, 18, 400, TAUPE)}">Global BearingPoint Ambassador</p></td>'
            f'<td class="hide-sm" width="150" align="right" valign="middle" style="width:150px;padding-left:12px;">'
            f'<img src="{LOGO}" width="140" alt="AI McGarry" style="display:block;width:100%;max-width:140px;height:auto;'
            f'border:0;{fs(14, 18, 700, "#000000")}"></td>'
            f'</tr></table></td></tr>'
            f'<tr><td height="4" bgcolor="{RED}" style="height:4px;line-height:4px;font-size:4px;background-color:{RED};">&nbsp;</td></tr>')


def hero(v):
    link = (f'<a href="{press(v + "-intro")}" target="_blank" style="color:#ffffff;text-decoration:underline;">'
            f'strategic partnership with BearingPoint</a>')
    return (f'<tr><td style="padding:0;font-size:0;line-height:0;" bgcolor="{WARM}">'
            f'<a href="{press(v + "-image")}" target="_blank" style="text-decoration:none;display:block;">'
            f'<img src="{IMG}" width="600" alt="BearingPoint partners with global AI and transformation leader Danilo McGarry. '
            f'Together, we help organizations close the gap between AI investment and business value." '
            f'style="display:block;width:100%;max-width:600px;height:auto;border:0;background-color:{SAND};{fs(15, 22)}"></a></td></tr>'
            f'<tr><td bgcolor="{MAROON}" class="g" style="background-color:{MAROON};padding:34px 40px 34px;">'
            + eyebrow("Partnership announcement", PINK)
            + f'<h1 class="h1" style="margin:0 0 14px;{fs(36, 42, 700, "#ffffff")}letter-spacing:-0.5px;">'
              f'<span style="color:#ffffff;">It&rsquo;s time to make AI pay.</span></h1>'
            + f'<p style="margin:0 0 26px;{fs(18, 27, 400, SOFT)}">Today, I&rsquo;m officially announcing my {link} '
              f'as their Global Ambassador.</p>'
            + button(page_link(v + "-early"), "Talk to me about AI at your organisation&nbsp;&rarr;", RED, "#ffffff", size=17)
            + f'<p style="margin:12px 0 0;{fs(13, 19, 400, "#c9aaa6")}text-align:center;">'
              f'Opens a short pre-written email to me. 30 seconds.</p>'
            + '</td></tr>')


def stat_band():
    """Two facts from Danilo's own copy. Two columns, sized to fit 320px even without media queries."""
    def cell(num, label):
        return (f'<td width="50%" valign="top" align="center" style="width:50%;padding:22px 8px 20px;text-align:center;">'
                f'<p style="margin:0;{fs(30, 34, 700, DEEP)}letter-spacing:-0.5px;">{num}</p>'
                f'<p style="margin:4px 0 0;{fs(12, 16, 700, TAUPE)}letter-spacing:1px;text-transform:uppercase;">{label}</p></td>')
    return (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:6px 40px 10px;">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{WARM}" '
            f'style="background-color:{WARM};border-radius:10px;border-top:3px solid {RED};"><tr>'
            + cell("15,000+", "professionals") + cell("70+", "countries")
            + '</tr></table>'
            + '</td></tr>')


def pull_quote(text):
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:8px 0 22px;">'
            f'<tr><td style="border-left:4px solid {RED};padding:4px 0 4px 18px;">'
            f'<p style="margin:0;{fs(26, 32, 700, MAROON)}letter-spacing:-0.3px;">{text}</p></td></tr></table>')


def priority_cards():
    rows = ""
    for i, (t, d) in enumerate(PRIORITIES, 1):
        rows += (f'<tr><td style="padding:0 0 12px;"><table role="presentation" width="100%" border="0" cellspacing="0" '
                 f'cellpadding="0" bgcolor="{WARM}" style="background-color:{WARM};border-radius:10px;'
                 f'border-left:4px solid {RED};"><tr>'
                 f'<td width="58" valign="top" style="width:58px;padding:18px 0 18px 18px;">'
                 f'<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr>'
                 f'<td align="center" valign="middle" width="38" height="38" bgcolor="{MAROON}" style="width:38px;height:38px;'
                 f'border-radius:19px;background-color:{MAROON};{fs(17, 38, 700, "#ffffff")}">{i}</td></tr></table></td>'
                 f'<td valign="top" style="padding:18px 18px 18px 6px;">'
                 f'<p style="margin:0 0 4px;{fs(17, 23, 700, "#000000")}">{t}</p>'
                 f'<p style="margin:0;{fs(15, 22, 400, "#4d3d38")}">{d}</p></td></tr></table></td></tr>')
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">{rows}</table>')


def picker(v):
    rows = ""
    for i, (t, _) in enumerate(PRIORITIES, 1):
        href = page_link(f"{v}-pick-{i}", extra=f"&amp;p={i}")
        rows += (f'<tr><td style="padding:0 0 8px;">'
                 + button(href, f"{i}.&nbsp; {t.rstrip('.')}&nbsp;&rarr;", "#ffffff", DEEP, border=DEEP, height=50, size=16, vml_w=470)
                 + '</td></tr>')
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" '
            f'style="background-color:#ffffff;border:2px solid {SAND};border-radius:12px;margin:6px 0 4px;"><tr>'
            f'<td style="padding:20px 20px 14px;">'
            f'<p style="margin:0 0 12px;{fs(18, 25, 700, "#000000")}">Which one matters most to you right now? Pick one:</p>'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">{rows}</table>'
            f'<p style="margin:4px 0 0;{fs(13, 19, 400, TAUPE)}">One click opens a pre-written email to me with your choice '
            f'filled in.</p></td></tr></table>')


def means_panel():
    paras = "".join(para(x, color=SOFT, size=16, lh=25) for x in P_MEANS[:2])
    return (f'<tr><td bgcolor="{MAROON}" class="g" style="background-color:{MAROON};padding:34px 40px 18px;">'
            + eyebrow("What this means for you", PINK) + paras
            + f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:0 0 18px;">'
              f'<tr><td style="border-left:3px solid {RED};padding:2px 0 2px 16px;">'
              f'<p style="margin:0;{fs(17, 26, 700, "#ffffff")}">{P_MEANS[2]}</p></td></tr></table>'
            + '</td></tr>')


def join_block(v):
    return (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:34px 40px 8px;">'
            + eyebrow("Join us")
            + para(P_JOIN)
            + para(f'Get in touch with me: <a href="{page_link(v + "-address")}" target="_blank" style="color:{DEEP};'
                   f'text-decoration:underline;font-weight:700;word-break:break-all;">{BP_MAIL}</a>')
            + button(page_link(v + "-button"), "Start a conversation with me&nbsp;&rarr;", DEEP, "#ffffff")
            + '<div style="height:12px;line-height:12px;font-size:12px;">&nbsp;</div>'
            + button(press(v + "-button"), "Read the official announcement", "#ffffff", MAROON, border=MAROON, height=52, size=16)
            + f'<p style="margin:14px 0 0;{fs(14, 21, 400, TAUPE)}text-align:center;">Takes 30 seconds: the email is '
              f'pre-written. Or simply reply to this one.</p>'
            + '</td></tr>')


def signature_block():
    close = "".join(para(x) for x in P_CLOSE)
    ps = para('<strong>P.S.</strong> Which of the three priorities matters most to your business in 2027? '
              'Just reply with 1, 2 or 3.', "margin:22px 0 0;")
    return (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;'
            f'padding:26px 40px 34px;">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" '
            f'style="border-top:1px solid {SAND};"><tr><td style="padding-top:24px;">' + close
            + f'<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:8px 0 0;"><tr>'
              f'<td width="78" valign="middle" style="width:78px;padding:0 14px 0 0;">'
              f'<img src="{FACE}" width="64" height="80" alt="Danilo McGarry" style="display:block;width:64px;height:80px;'
              f'border:0;border-radius:8px;{fs(12, 16, 700)}"></td>'
              f'<td valign="middle"><p style="margin:0 0 2px;{fs(19, 24, 700, "#000000")}">Danilo McGarry</p>'
              f'<p style="margin:0;{fs(14, 20, 400, TAUPE)}">Global BearingPoint Ambassador</p></td></tr></table>'
            + ps + '</td></tr></table></td></tr>')


def footer():
    return (f'<tr><td class="g" style="padding:24px 40px 30px;{fs(12, 19, 400, TAUPE)}text-align:center;">'
            f'Advertisement from Danilo McGarry, sent on behalf of Illimitato Limited.<br>'
            f'Unit 182, 54 Bloomfield Avenue, Belfast, Northern Ireland, BT5 5AD, United Kingdom.<br>'
            f'<a href="{{{{email.unsubscribe_link}}}}" style="color:{MAROON};text-decoration:underline;">Unsubscribe</a>'
            f'</td></tr>')


def build(v, with_picker, comment):
    greeting = para('Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">'
                    '{{contact.first_name}}</span>{{/if}},')
    story = (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:36px 40px 12px;">'
             + greeting + "".join(para(x) for x in P_OPEN[2:])
             + pull_quote("BearingPoint is different.")
             + para(P_WHY[0]) + '</td></tr>')
    why_rest = (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:22px 40px 10px;">'
                + "".join(para(x) for x in P_WHY[1:]) + '</td></tr>')
    prios = (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:6px 40px 26px;">'
             + eyebrow("Our three priorities for 2027") + priority_cards()
             + (picker(v) if with_picker else "") + '</td></tr>')
    pre_pad = "&#847;&zwnj;&nbsp;" * 40
    return f"""<!DOCTYPE html>
<html lang="en-GB" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no,address=no,email=no,date=no,url=no">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{SUBJECT}</title>
<!-- {comment} -->
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch><o:AllowPNG/></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important;}}
u + #body a{{color:inherit;text-decoration:none;}}
@media only screen and (max-width:620px){{
.wrap{{padding:0!important}}
.g{{padding-left:22px!important;padding-right:22px!important}}
.h1{{font-size:31px!important;line-height:37px!important}}
.hide-sm{{display:none!important}}
}}
</style>
</head>
<body id="body" style="margin:0;padding:0;width:100%;background-color:{CANVAS};-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{CANVAS};">{PREVIEW}{pre_pad}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CANVAS}" style="background-color:{CANVAS};">
<tr><td class="wrap" align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;border-collapse:collapse;">
{header(v)}
{hero(v)}
{story}
{stat_band()}
{why_rest}
{prios}
{means_panel()}
{join_block(v)}
{signature_block()}
{footer()}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


if __name__ == "__main__":
    for name, v, pk, c in (("variant-a3-premium.html", "a3", False, "BearingPoint round 3 / A3 = premium + hero button"),
                           ("variant-c3-premium-picker.html", "c3", True,
                            "BearingPoint round 3 / C3 = premium + hero button + priority picker")):
        html = build(v, pk, c)
        (OUT / name).write_text(html)
        print(name, len(html.encode()), "bytes")
