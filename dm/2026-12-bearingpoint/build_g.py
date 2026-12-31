"""Follow-up G (10 Dec 2026): short, guide-first follow-up to campaign recipients who opened
most recently (lastEmailOpenedDate before today, newest first).

One job: get the click. The free guide "How to Scale Your AI Program" is the only main action
(trigger link 4wNLS2dI30s0NVDCz6ue -> tag eng:clicked-guide, +3). Replying stays as the soft option.
Short letter, CTA above the fold, the same CTA repeated once in the P.S.
"""
from pathlib import Path

import build_premium as bp

OUT = Path(__file__).parent
GUIDE = "{{trigger_link.4wNLS2dI30s0NVDCz6ue}}"
NAME = "How to Scale Your AI Program"
PREVIEW = "The methods behind over $2B in enterprise value, free."


def build():
    hi = bp.para('Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">'
                 '{{contact.first_name}}</span>{{/if}},')
    panel = (f'<tr><td bgcolor="{bp.MAROON}" class="g" style="background-color:{bp.MAROON};padding:30px 40px 28px;">'
             + bp.eyebrow("Free guide", bp.PINK)
             + f'<h1 class="h1" style="margin:0 0 12px;{bp.fs(32, 38, 700, "#ffffff")}letter-spacing:-0.5px;">'
               f'<span style="color:#ffffff;">{NAME}</span></h1>'
             + f'<p style="margin:0 0 24px;{bp.fs(17, 26, 400, bp.SOFT)}">The methods from 20 years of AI transformation '
               f'work that created over $2B in enterprise value.</p>'
             + bp.button(GUIDE, "Get the free guide&nbsp;&rarr;", bp.RED, "#ffffff", size=18)
             + f'<p style="margin:12px 0 0;{bp.fs(13, 19, 400, "#c9aaa6")}text-align:center;">Free. No call, no obligation.</p>'
             + '</td></tr>')
    letter = (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:32px 40px 8px;">'
              + hi
              + bp.para("A quick follow-up to my note about joining BearingPoint as their Global Ambassador.")
              + bp.para("If you are working out how to move AI from pilots to measurable business results, "
                        f"I have put my approach into a free guide, <strong>{NAME}</strong>.")
              + bp.para(f'<a href="{GUIDE}" target="_blank" style="color:{bp.DEEP};text-decoration:underline;'
                        f'font-weight:700;">Get your free copy here&nbsp;&rarr;</a>')
              + bp.para("And if you would rather talk it through, just reply to this email.")
              + '</td></tr>')
    sig = (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;'
           f'padding:8px 40px 34px;">'
           f'<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:8px 0 0;"><tr>'
           f'<td width="78" valign="middle" style="width:78px;padding:0 14px 0 0;">'
           f'<img src="{bp.FACE}" width="64" height="80" alt="Danilo McGarry" style="display:block;width:64px;height:80px;'
           f'border:0;border-radius:8px;{bp.fs(12, 16, 700)}"></td>'
           f'<td valign="middle"><p style="margin:0 0 2px;{bp.fs(19, 24, 700, "#000000")}">Danilo McGarry</p>'
           f'<p style="margin:0;{bp.fs(14, 20, 400, bp.TAUPE)}">Global BearingPoint Ambassador</p></td></tr></table>'
           + bp.para(f'<strong>P.S.</strong> The guide is free and takes a minute to get: '
                     f'<a href="{GUIDE}" target="_blank" style="color:{bp.DEEP};text-decoration:underline;font-weight:700;">'
                     f'{NAME}&nbsp;&rarr;</a>', "margin:22px 0 0;")
           + '</td></tr>')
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
<title>{NAME}</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch><o:AllowPNG/></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important;}}
u + #body a{{color:inherit;text-decoration:none;}}
@media only screen and (max-width:620px){{
.wrap{{padding:0!important}}
.g{{padding-left:22px!important;padding-right:22px!important}}
.h1{{font-size:28px!important;line-height:34px!important}}
.hide-sm{{display:none!important}}
}}
</style>
</head>
<body id="body" style="margin:0;padding:0;width:100%;background-color:{bp.CANVAS};-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{bp.CANVAS};">{PREVIEW}{pre_pad}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{bp.CANVAS}" style="background-color:{bp.CANVAS};">
<tr><td class="wrap" align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;">
{bp.header("g")}
{panel}
{letter}
{sig}
{bp.footer()}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


if __name__ == "__main__":
    html = build()
    assert html.count(GUIDE) >= 4
    (OUT / "variant-g-guide-followup.html").write_text(html)
    print("variant-g-guide-followup.html", len(html.encode()), "bytes")
