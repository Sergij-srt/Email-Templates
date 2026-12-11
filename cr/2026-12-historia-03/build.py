"""Certified Renewables - Historia Email 03, heat pump / gas standing charges (10 Dec 2026).

Copy supplied by Serhii word for word (subject, preview, body, CTA, sign-off, footer). Layout reuses the
Historia 02 C2 premium system (best CR click rate this week: 2.33% CTR), minus the solar hero photo:
forest hero panel with headline + CTA, the letter, two grant boxes, how-it-works band, second CTA,
trust badges, team sign-off, full footer.

Facts checked 10 Dec 2026: gas standing charges to be removed "in 2027 or as soon as possible after",
costs moving into the unit rate (gov.uk, 28 Oct 2026 Budget); BUS grant GBP 7,500, GBP 9,000 uplift for
off-gas-grid homes on oil/LPG in England and Wales until 31 March 2027 (Ofgem, Energy Saving Trust).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-historia-02"))
from build_premium import (fs, eyebrow, step, stat_box, LOGO, BADGES, FOREST, GREEN, LIME,  # noqa: E402
                           INK, MUTED, LINE)

OUT = Path(__file__).parent
URL = "https://certifiedrenewables.com/contact-renewable-energy-solutions-uk"
SITE = "https://certifiedrenewables.com/"
UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_historia_email_03_heat_pump"
KEY = "hp1"

SUBJECT = "Gas standing charges may disappear. Heating bills won't."
PREVIEW = "The Government has announced a change for 2027. Here is what it could mean for your home."
CTA = "Check my heat pump options for free &rarr;"


def href(el, base=URL):
    return f"{base}?{UTM}&amp;utm_content={KEY}_{el}"


def link(el, text):
    return f'<a href="{href(el)}" style="color:{GREEN};font-weight:700;text-decoration:underline;">{text}</a>'


def button(el, text, bg, fg):
    h = href(el)
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;"><tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:8px;">'
            f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{h}" style="height:56px;v-text-anchor:middle;width:520px;" arcsize="14%" stroke="f" fillcolor="{bg}"><w:anchorlock/><center style="color:{fg};font-family:Arial,sans-serif;font-size:17px;font-weight:bold;">{text}</center></v:roundrect><![endif]-->'
            f'<!--[if !mso]><!--><a href="{h}" style="display:block;padding:17px 20px;{fs(17, 22, 800, fg)}text-decoration:none;letter-spacing:0.2px;">{text}</a><!--<![endif]-->'
            f'</td></tr></table>')


BODY = [
    "The Government has announced plans to remove household gas standing charges. But there is an important detail behind the headline: those fixed costs are expected to move into the gas unit rate instead.",
    "So while some households may save, the real question remains: <b>how much energy does it take to heat your home, and could your heating system work more efficiently?</b>",
    "A well-designed air source heat pump can deliver several units of heat from one unit of electricity. Whether it is suitable, and how much it might cost to run, depends on your home, insulation and energy tariff.",
]
BODY2 = [
    "Certified Renewables can assess your home, explain any grants you may qualify for and provide a clear, free, no-obligation heat pump quotation. We can also explore whether solar and battery storage would complement your plans. "
    + link("inline", "Check your heat pump options") + ".",
]

STEPS = (step('01', 'Request a consultation', 'A few quick details about your home and how you heat it.')
         + step('02', 'We assess your home', 'Your property, insulation and tariff, plus any grants you may qualify for.')
         + step('03', 'Your clear quotation', 'Free and no-obligation, explained in plain English.'))


def page():
    pad = "&#847;&zwnj;&nbsp;" * 40
    p = lambda xs: "".join(f'<p style="margin:0 0 16px;">{x}</p>' for x in xs)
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
<!-- Historia 03 / heat pump -->
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch><o:AllowPNG/></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important;}}
u + #body a{{color:inherit;text-decoration:none;}}
@media only screen and (max-width:620px){{
.wrap{{padding:0!important}}
.g{{padding-left:22px!important;padding-right:22px!important}}
.h1{{font-size:29px!important;line-height:35px!important}}
.stack{{display:block!important;width:100%!important;padding:0!important}}
.hide-sm{{display:none!important}}
.logo{{max-width:170px!important}}
}}
</style>
</head>
<body id="body" style="margin:0;padding:0;width:100%;background-color:#e9efea;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#e9efea;">{PREVIEW}{pad}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#e9efea" style="background-color:#e9efea;">
<tr><td class="wrap" align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;border-collapse:collapse;">

<!-- header -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:14px 14px 0 0;padding:20px 32px 18px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
<td width="55%" valign="middle" style="width:55%;"><a href="{href('logo', SITE)}" style="text-decoration:none;"><img class="logo" src="{LOGO}" width="200" alt="Certified Renewables" style="display:block;width:100%;max-width:200px;height:auto;border:0;{fs(18, 22, 800, FOREST)}"></a></td>
<td class="hide-sm" align="right" valign="middle" style="{fs(11, 16, 700, MUTED)}letter-spacing:1.2px;text-transform:uppercase;">MCS certified installer<br><span style="color:{GREEN};">Heat pumps &middot; Solar &middot; Battery</span></td>
</tr></table></td></tr>

<!-- hero panel -->
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};border-top:4px solid {LIME};padding:38px 40px 36px;">
{eyebrow('A change announced for 2027', LIME, 'margin-bottom:12px;')}
<h1 class="h1" style="margin:0 0 14px;{fs(34, 40, 800, '#ffffff')}letter-spacing:-0.5px;">Gas standing charges may disappear. Heating bills won&rsquo;t.</h1>
<p style="margin:0 0 26px;{fs(17, 26, 400, '#d3e3d9')}">The fixed costs are expected to move into the gas unit rate. Here is what it could mean for your home.</p>
{button('hero_button', CTA, LIME, FOREST)}
<p style="margin:14px 0 0;{fs(13, 19, 400, '#9fbcae')}text-align:center;">&#10003; Free &nbsp;&nbsp; &#10003; No obligation &nbsp;&nbsp; &#10003; Grants explained</p>
</td></tr>

<!-- body -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:36px 40px 4px;{fs(17, 27, 400, INK)}">
<p style="margin:0 0 16px;">Hi{{{{#if contact.first_name}}}} <span style="text-transform:capitalize;">{{{{contact.first_name}}}}</span>{{{{/if}}}},</p>
{p(BODY)}
</td></tr>

<!-- grants -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:8px 40px 8px;">
{eyebrow('Heat pump grants available now', GREEN)}
{stat_box('&pound;7,500', 'England &amp; Wales', 'Eligible homes can receive <b>&pound;7,500</b> towards an air-to-water heat pump.')}
<div style="height:12px;line-height:12px;font-size:12px;">&nbsp;</div>
{stat_box('&pound;9,000', 'Until 31 March 2027', 'Qualifying <b>off-gas-grid</b> properties replacing <b>oil or LPG</b> heating may receive &pound;9,000.')}
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:26px 40px 26px;{fs(17, 27, 400, INK)}">
{p(BODY2)}
</td></tr>

<!-- how it works -->
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};padding:32px 34px 18px;">
{eyebrow('How it works', LIME, 'margin-bottom:20px;padding:0 6px;')}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
{STEPS}
</tr></table></td></tr>

<!-- second CTA -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:34px 40px 10px;">
{button('main_button', CTA, GREEN, '#ffffff')}
<p style="margin:12px 0 0;{fs(14, 21, 400, MUTED)}text-align:center;">Request your free engineer consultation and no-obligation quotation on our website.</p>
</td></tr>

<!-- trust -->
<tr><td bgcolor="#ffffff" class="g" align="center" style="background-color:#ffffff;padding:30px 40px 8px;">
{eyebrow('Certified, accredited and independently vetted', MUTED, 'letter-spacing:1.5px;text-align:center;margin-bottom:16px;')}
<img src="{BADGES}" width="520" alt="TrustMark &middot; RECC &middot; MCS certified &middot; NICEIC &middot; Which? Trusted Trader" style="display:block;width:100%;max-width:520px;height:auto;border:0;margin:0 auto;{fs(13, 19, 400, MUTED)}">
</td></tr>

<!-- signature -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;padding:26px 40px 34px;{fs(17, 27, 400, INK)}">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-top:1px solid {LINE};"><tr><td style="padding-top:22px;{fs(17, 27, 400, INK)}">
<p style="margin:0;">Kind regards,<br><b>The Certified Renewables Team</b></p>
</td></tr></table></td></tr>

<!-- footer -->
<tr><td class="g" style="padding:24px 40px 30px;{fs(12, 19, 400, MUTED)}text-align:center;">
<a href="{href('footer_site', SITE)}" style="color:{MUTED};text-decoration:underline;">www.certifiedrenewables.com</a> &nbsp;|&nbsp; <a href="tel:+442037527044" style="color:{MUTED};text-decoration:none;">0203 752 7044</a> &nbsp;|&nbsp; <a href="mailto:info@certifiedrenewables.com" style="color:{MUTED};text-decoration:none;">info@certifiedrenewables.com</a><br>
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
To stop receiving marketing emails, <a href="{{{{email.unsubscribe_link}}}}" style="color:{GREEN};text-decoration:underline;">unsubscribe</a>.
</td></tr>

</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


# ---- Variant B: plain letter, same copy (A/B/C test added 10 Dec at Serhii's request) ----
def plain():
    u = lambda el: f"{URL}?{UTM}&amp;utm_content=hp_b_{el}"
    a = lambda el, t: f'<a href="{u(el)}" style="color:#17583e;font-weight:700;text-decoration:underline;">{t}</a>'
    pad = "&#847;&#8204;&nbsp;" * 15
    paras = BODY + [
        "Eligible homes in England and Wales can receive &pound;7,500 towards an air-to-water heat pump. Qualifying off-gas-grid properties replacing oil or LPG heating may receive &pound;9,000 until 31 March 2027.",
        "Certified Renewables can assess your home, explain any grants you may qualify for and provide a clear, free, no-obligation heat pump quotation. We can also explore whether solar and battery storage would complement your plans. " + a("inline", "Check your heat pump options") + ".",
    ]
    body = "".join(f'<p style="margin:0 0 16px;">{x}</p>' for x in paras)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{SUBJECT}</title>
<style>@media only screen and (max-width:480px){{.wrap{{padding:0!important}}.gutter{{padding-left:20px!important;padding-right:20px!important}}}}</style>
</head>
<body style="margin:0;padding:0;background-color:#eef3ef;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none!important;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;">{PREVIEW}{pad}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#eef3ef">
<tr><td class="wrap" align="center" style="padding:16px 10px;">
<!--[if mso]><table role="presentation" width="560" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="max-width:560px;text-align:left;">
<tr><td class="gutter" style="border-top:4px solid #176044;padding:20px 26px 12px;color:#17583e;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:20px;font-weight:700;">Certified Renewables</td></tr>
<tr><td class="gutter" style="padding:3px 26px 22px;color:#23352d;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:25px;">
<p style="margin:0 0 16px;">Hi{{{{#if contact.first_name}}}} <span style="text-transform:capitalize;">{{{{contact.first_name}}}}</span>{{{{/if}}}},</p>{body}<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;margin:4px 0 0;"><tr><td align="center" bgcolor="#17583e" style="background-color:#17583e;border-radius:6px;"><a href="{u('button')}" style="display:block;padding:14px 22px;color:#ffffff;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:22px;font-weight:700;text-decoration:none;">CHECK MY HEAT PUMP OPTIONS FOR FREE</a></td></tr></table><p style="margin:10px 0 0;color:#4a6055;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:21px;">Request your free engineer consultation and no-obligation quotation on our website.</p>
<p style="margin:19px 0 0;">Kind regards,<br>The Certified Renewables Team</p>
</td></tr>
<tr><td class="gutter" bgcolor="#f4f7f4" style="padding:15px 26px 18px;border-top:1px solid #dce9e0;color:#4a6055;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:20px;">
<a href="{SITE}?{UTM}&amp;utm_content=hp_b_footer_site" style="color:#4a6055;text-decoration:underline;">www.certifiedrenewables.com</a> | 0203 752 7044 | info@certifiedrenewables.com<br>
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
To stop receiving marketing emails, <a href="{{{{email.unsubscribe_link}}}}" style="color:#17583e;text-decoration:underline;">unsubscribe</a>.
</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


if __name__ == "__main__":
    html = page()
    (OUT / "email-heat-pump.html").write_text(html)
    print(len(html.encode()), "bytes,", html.count("utm_content"), "tracked links")
    b = plain()
    (OUT / "email-heat-pump-b-plain.html").write_text(b)
    print("B", len(b.encode()), "bytes,", b.count("utm_content"), "tracked links")
