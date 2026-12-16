"""Certified Renewables - Email 01 of 06 (Dec 2026 - Jan 2027 series from Danilo): "Will solar pay for itself before you move?"

Copy: Danilo's document (CRS_December_to_January_2027), email 01, kept as written. Two typo fixes only:
"during winter months ... during winter months" (repeated phrase) and "1,000's" -> "1,000s".

Three layouts for an A/B/C test, built on what worked this month:
  A  premium editorial - logo is the only image: serif headline, whitespace, hairline rules, one dark CTA band
                        (16 Dec: Serhii asked for no images except the logo, for deliverability).
  B  plain letter   - the Historia 03 test leader (0.62% CTR, the only variant with replies).
  C  premium light  - forest hero with the "two estimates" comparison; logo only, trust marks as text.
Same subject, preview, copy and CTA in all three, so the test reads as layout only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-historia-02"))
from build_premium import (fs, eyebrow, card, step, LOGO, FOREST, GREEN, LIME,  # noqa: E402
                           INK, MUTED, CREAM, LINE)

OUT = Path(__file__).parent
URL = "https://certifiedrenewables.com/contact-renewable-energy-solutions-uk"
SITE = "https://certifiedrenewables.com/"
UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_email01_solar_payback"
GOOGLE = "https://www.google.com/search?q=Certified+Renewable+Solutions+Limited+Reviews"
WHICH = "https://trustedtraders.which.co.uk/businesses/certified-renewable-solutions-limited/"
TEL = "tel:+442037527044"
PHONE = "020 3752 7044"

SUBJECT = "Will solar pay for itself before you move?"
PREVIEW = "How being home at lunchtime could change your solar payback estimate."
CTA = "Request my free solar comparison &rarr;"

P1 = "Did you know that during the winter months your battery setup could be charging on off-peak electricity prices?"
P2 = "Then during sunnier days your battery could be charging off free energy from the sun."
P3 = "To us that is the best of both worlds that we would love to provide to all UK businesses and homes."
P4 = ("At Certified Renewables, we&rsquo;ll look at your roof, your tariff and your daily routine. Have your annual electricity use in kWh "
      "handy and ask us for two payback estimates, one for panels alone and one with a battery.")
GREETING = 'Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">{{contact.first_name}}</span>{{/if}},'


class V:
    def __init__(self, key):
        self.key = key

    def href(self, el, base=URL):
        return f"{base}?{UTM}&amp;utm_content={self.key}_{el}"

    def link(self, el, text, color=GREEN):
        return f'<a href="{self.href(el)}" style="color:{color};font-weight:700;text-decoration:underline;">{text}</a>'

    def button(self, el, text, bg, fg, border=None):
        h = self.href(el)
        b = f"border:2px solid {border};" if border else ""
        return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;"><tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:8px;{b}">'
                f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{h}" style="height:56px;v-text-anchor:middle;width:520px;" arcsize="14%" stroke="f" fillcolor="{bg}"><w:anchorlock/><center style="color:{fg};font-family:Arial,sans-serif;font-size:17px;font-weight:bold;">{text}</center></v:roundrect><![endif]-->'
                f'<!--[if !mso]><!--><a href="{h}" style="display:block;padding:17px 20px;{fs(17, 22, 800, fg)}text-decoration:none;">{text}</a><!--<![endif]-->'
                f'</td></tr></table>')


def head(title, tag):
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
<title>{title}</title>
<!-- CRS Email 01 / {tag} -->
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
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#e9efea;">{PREVIEW}{"&#847;&zwnj;&nbsp;" * 20}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#e9efea" style="background-color:#e9efea;">
<tr><td class="wrap" align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;border-collapse:collapse;">
"""


TAIL = """</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


def header(v):
    return f"""<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:14px 14px 0 0;padding:20px 32px 18px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
<td width="55%" valign="middle" style="width:55%;"><a href="{v.href('logo', SITE)}" style="text-decoration:none;"><img class="logo" src="{LOGO}" width="200" alt="Certified Renewables" style="display:block;width:100%;max-width:200px;height:auto;border:0;{fs(18, 22, 800, FOREST)}"></a></td>
<td class="hide-sm" align="right" valign="middle" style="{fs(11, 16, 700, MUTED)}letter-spacing:1.2px;text-transform:uppercase;">MCS certified installer<br><span style="color:{GREEN};">Solar &middot; Battery &middot; Heat pumps</span></td>
</tr></table></td></tr>
"""


def estimates():
    def box(n, title, text):
        return (f'<td class="stack" width="50%" valign="top" style="width:50%;padding:0 6px 12px;">'
                f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="background-color:#ffffff;border-radius:10px;border-top:4px solid {LIME};">'
                f'<tr><td style="padding:18px 18px 16px;">'
                f'<p style="margin:0 0 6px;{fs(12, 16, 800, GREEN)}letter-spacing:1.5px;text-transform:uppercase;">Estimate {n}</p>'
                f'<p style="margin:0 0 6px;{fs(19, 24, 800, FOREST)}">{title}</p>'
                f'<p style="margin:0;{fs(14, 20, 400, MUTED)}">{text}</p></td></tr></table></td>')
    return ('<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>'
            + box(1, "Panels alone", "What your roof could save on its own.")
            + box(2, "Panels + battery", "Free sun on brighter days, cheaper off-peak charging in winter.")
            + '</tr></table>')


def reviews(v, dark=False):
    c, m = (("#ffffff", "#b9cfc3") if dark else (FOREST, MUTED))
    return (f'<p style="margin:0 0 6px;{fs(20, 24, 800, "#f5b301")}letter-spacing:2px;">&#9733;&#9733;&#9733;&#9733;&#9733;</p>'
            f'<p style="margin:0 0 6px;{fs(17, 24, 800, c)}">We are helping 1,000s of customers</p>'
            f'<p style="margin:0;{fs(15, 22, 400, m)}"><a href="{GOOGLE}" style="color:{GREEN if not dark else LIME};font-weight:700;text-decoration:underline;">Check out our Google reviews</a>'
            '</p>')


def signature():
    return f"""<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;padding:26px 40px 34px;{fs(17, 27, 400, INK)}">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-top:1px solid {LINE};"><tr><td style="padding-top:22px;{fs(17, 27, 400, INK)}">
<p style="margin:0;">Best,<br><b>Ben</b><br><span style="color:{MUTED};">Certified Renewables</span></p>
</td></tr></table></td></tr>
"""


def footer(v):
    return f"""<tr><td class="g" style="padding:24px 40px 30px;{fs(12, 19, 400, MUTED)}text-align:center;">
<a href="{v.href('footer_site', SITE)}" style="color:{MUTED};text-decoration:underline;">www.certifiedrenewables.com</a> &nbsp;|&nbsp; <a href="{TEL}" style="color:{MUTED};text-decoration:none;">{PHONE}</a> &nbsp;|&nbsp; <a href="mailto:info@certifiedrenewables.com" style="color:{MUTED};text-decoration:none;">info@certifiedrenewables.com</a><br>
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
To stop receiving marketing emails, <a href="{{{{email.unsubscribe_link}}}}" style="color:{GREEN};text-decoration:underline;">unsubscribe</a>.
</td></tr>
"""


def phone_line(color=MUTED):
    return f'<p style="margin:12px 0 0;{fs(15, 22, 400, color)}text-align:center;">Or call us on <a href="{TEL}" style="color:{GREEN};font-weight:700;text-decoration:none;">{PHONE}</a></p>'


STEPS = (step('01', 'Share your details', 'Your roof, your tariff and your annual kWh, if you have it.')
         + step('02', 'We do the maths', 'Two payback estimates: panels alone, and with a battery.')
         + step('03', 'You compare', 'Clear figures, explained, with no pressure to go ahead.'))


def premium_c():
    v = V("c")
    return (head(SUBJECT, "C premium light") + header(v) + f"""
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};border-top:4px solid {LIME};padding:36px 34px 30px;">
<div style="padding:0 6px;">
{eyebrow('Your free solar comparison', LIME, 'margin-bottom:12px;')}
<h1 class="h1" style="margin:0 0 14px;{fs(34, 40, 800, '#ffffff')}letter-spacing:-0.5px;">Will solar pay for itself before you move?</h1>
<p style="margin:0 0 22px;{fs(17, 26, 400, '#d3e3d9')}">Ask us for two payback estimates, worked out for your roof, your tariff and your daily routine.</p>
</div>
{estimates()}
<div style="padding:10px 6px 0;">
{v.button('hero_button', CTA, LIME, FOREST)}
<p style="margin:14px 0 0;{fs(13, 19, 400, '#9fbcae')}text-align:center;">&#10003; Free &nbsp;&nbsp; &#10003; No obligation &nbsp;&nbsp; &#10003; No salespeople</p>
</div>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:36px 40px 12px;{fs(17, 27, 400, INK)}">
<p style="margin:0 0 16px;">{GREETING}</p>
<p style="margin:0 0 16px;">{P1}</p>
<p style="margin:0 0 16px;">{P2}</p>
<p style="margin:0 0 16px;">{P3}</p>
<p style="margin:0 0 16px;">{P4} {v.link('inline', 'Request your free solar comparison')}.</p>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:4px 40px 30px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CREAM}" style="background-color:{CREAM};border-radius:12px;border-left:4px solid {LIME};"><tr><td align="center" style="padding:22px 20px;text-align:center;">
{reviews(v)}
</td></tr></table></td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:0 40px 10px;">
{v.button('main_button', CTA, GREEN, '#ffffff')}
<div style="height:12px;line-height:12px;font-size:12px;">&nbsp;</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;"><tr><td align="center" style="border:2px solid {GREEN};border-radius:8px;">
<a href="{TEL}" style="display:block;padding:14px 20px;{fs(16, 22, 800, GREEN)}text-decoration:none;">Call {PHONE}</a></td></tr></table>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" align="center" style="background-color:#ffffff;padding:26px 40px 8px;">
{trust_text()}
</td></tr>
""" + signature() + footer(v) + TAIL)


def plain_b():
    v = V("b")
    a = lambda el, t: f'<a href="{v.href(el)}" style="color:#17583e;font-weight:700;text-decoration:underline;">{t}</a>'
    paras = [P1, P2, P3, P4,
             f'We are helping 1,000s of customers, check out our reviews here: <a href="{GOOGLE}" style="color:#17583e;font-weight:700;text-decoration:underline;">Google rating</a>.',
             f'<a href="{TEL}" style="color:#17583e;font-weight:700;text-decoration:underline;">Call {PHONE}</a> or {a("inline", "request your free solar comparison")}.']
    body = "".join(f'<p style="margin:0 0 16px;">{x}</p>' for x in paras)
    ff = "font-family:Arial,Helvetica,sans-serif;"
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{SUBJECT}</title>
<style>@media only screen and (max-width:480px){{.wrap{{padding:0!important}}.gutter{{padding-left:20px!important;padding-right:20px!important}}}}</style>
</head>
<body style="margin:0;padding:0;background-color:#eef3ef;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none!important;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;">{PREVIEW}{"&#847;&#8204;&nbsp;" * 15}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#eef3ef">
<tr><td class="wrap" align="center" style="padding:16px 10px;">
<!--[if mso]><table role="presentation" width="560" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="max-width:560px;text-align:left;">
<tr><td class="gutter" style="border-top:4px solid #176044;padding:20px 26px 12px;color:#17583e;{ff}font-size:14px;line-height:20px;font-weight:700;">Certified Renewables</td></tr>
<tr><td class="gutter" style="padding:3px 26px 22px;color:#23352d;{ff}font-size:16px;line-height:25px;">
<p style="margin:0 0 16px;">{GREETING}</p>{body}<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;margin:4px 0 0;"><tr><td align="center" bgcolor="#17583e" style="background-color:#17583e;border-radius:6px;"><a href="{v.href('button')}" style="display:block;padding:14px 22px;color:#ffffff;{ff}font-size:16px;line-height:22px;font-weight:700;text-decoration:none;">Request my free solar comparison &rarr;</a></td></tr></table>
<p style="margin:19px 0 0;">Best,<br>Ben<br>Certified Renewables</p>
</td></tr>
<tr><td class="gutter" bgcolor="#f4f7f4" style="padding:15px 26px 18px;border-top:1px solid #dce9e0;color:#4a6055;{ff}font-size:13px;line-height:20px;">
<a href="{v.href('footer_site', SITE)}" style="color:#4a6055;text-decoration:underline;">www.certifiedrenewables.com</a> | {PHONE} | info@certifiedrenewables.com<br>
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
To stop receiving marketing emails, <a href="{{{{email.unsubscribe_link}}}}" style="color:#17583e;text-decoration:underline;">unsubscribe</a>.
</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


SERIF = "Georgia,'Times New Roman',Times,serif"


def sfs(size, lh, weight=400, color=None):
    c = f"color:{color};" if color else ""
    return f"{c}font-family:{SERIF};font-size:{size}px;line-height:{lh}px;font-weight:{weight};mso-line-height-rule:exactly;"


def trust_text(color=MUTED):
    items = ["MCS certified", "TrustMark", "RECC", "NICEIC", f'<a href="{WHICH}" style="color:{color};text-decoration:underline;">Which? Trusted Trader</a>']
    return (f'<p style="margin:0;{fs(12, 20, 700, color)}letter-spacing:1.2px;text-transform:uppercase;text-align:center;">'
            + " &nbsp;&middot;&nbsp; ".join(items) + '</p>')


def rule(color=LINE, pad="0"):
    return f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td style="padding:{pad};"><div style="height:1px;line-height:1px;font-size:1px;background-color:{color};">&nbsp;</div></td></tr></table>'


def editorial_row(num, title, text):
    return (f'<tr><td style="padding:18px 0;border-top:1px solid {LINE};">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>'
            f'<td width="56" valign="top" style="width:56px;{sfs(28, 32, 400, GREEN)}">{num}</td>'
            f'<td valign="top"><p style="margin:0 0 4px;{fs(17, 24, 700, FOREST)}">{title}</p>'
            f'<p style="margin:0;{fs(15, 23, 400, MUTED)}">{text}</p></td></tr></table></td></tr>')


def premium_a():
    """A: editorial premium. Logo is the only image; hierarchy comes from a serif headline, whitespace and hairline rules."""
    v = V("a")
    return (head(SUBJECT, "A premium editorial (logo only)") + f"""
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:14px 14px 0 0;border-top:4px solid {LIME};padding:30px 48px 0;">
<a href="{v.href('logo', SITE)}" style="text-decoration:none;"><img class="logo" src="{LOGO}" width="180" alt="Certified Renewables" style="display:block;width:100%;max-width:180px;height:auto;border:0;{fs(18, 22, 800, FOREST)}"></a>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:40px 48px 8px;">
<p style="margin:0 0 18px;{fs(12, 16, 700, GREEN)}letter-spacing:2.5px;text-transform:uppercase;">Your free solar comparison</p>
<h1 class="h1" style="margin:0 0 20px;{sfs(38, 46, 400, FOREST)}letter-spacing:-0.3px;">Will solar pay for itself before you move?</h1>
<p style="margin:0 0 30px;{fs(18, 28, 400, MUTED)}">Two payback estimates for your home: one for panels alone, and one with a battery.</p>
{v.button('hero_button', CTA, FOREST, '#ffffff')}
<p style="margin:14px 0 0;{fs(13, 19, 400, MUTED)}text-align:center;">Free &nbsp;&middot;&nbsp; No obligation &nbsp;&middot;&nbsp; No salespeople</p>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:40px 48px 8px;">
{rule()}
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:28px 48px 8px;{fs(17, 28, 400, INK)}">
<p style="margin:0 0 18px;">{GREETING}</p>
<p style="margin:0 0 18px;">{P1}</p>
<p style="margin:0 0 18px;">{P2}</p>
<p style="margin:0 0 18px;">{P3}</p>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:8px 48px 8px;">
<p style="margin:0 0 6px;{fs(12, 16, 700, GREEN)}letter-spacing:2.5px;text-transform:uppercase;">The best of both worlds</p>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
{editorial_row('01', 'Winter: off-peak charging', 'Your battery can fill up when electricity is cheapest, then power your home at peak times.')}
{editorial_row('02', 'Sunnier days: free solar energy', 'Spare power from your panels charges the battery for the evening.')}
</table>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:20px 48px 8px;{fs(17, 28, 400, INK)}">
<p style="margin:0 0 18px;">{P4}</p>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:8px 48px 32px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CREAM}" style="background-color:{CREAM};border-radius:12px;"><tr><td style="padding:26px 28px;">
<p style="margin:0 0 4px;{fs(12, 16, 700, GREEN)}letter-spacing:2.5px;text-transform:uppercase;">What you&rsquo;ll receive</p>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
<tr><td style="padding:14px 0 12px;border-bottom:1px solid {LINE};"><p style="margin:0 0 2px;{sfs(22, 28, 400, FOREST)}">Estimate one &mdash; panels alone</p><p style="margin:0;{fs(15, 22, 400, MUTED)}">What your roof could save on its own.</p></td></tr>
<tr><td style="padding:14px 0 2px;"><p style="margin:0 0 2px;{sfs(22, 28, 400, FOREST)}">Estimate two &mdash; panels with a battery</p><p style="margin:0;{fs(15, 22, 400, MUTED)}">Free sun on brighter days, cheaper off-peak charging in winter.</p></td></tr>
</table></td></tr></table>
</td></tr>

<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};padding:36px 48px 34px;">
<p style="margin:0 0 10px;{fs(12, 16, 700, LIME)}letter-spacing:2.5px;text-transform:uppercase;">Ready when you are</p>
<p style="margin:0 0 24px;{sfs(26, 34, 400, '#ffffff')}">Have your annual kWh handy and we&rsquo;ll do the maths.</p>
{v.button('main_button', CTA, LIME, FOREST)}
<p style="margin:14px 0 0;{fs(15, 22, 400, '#b9cfc3')}text-align:center;">Or call us on <a href="{TEL}" style="color:#ffffff;font-weight:700;text-decoration:none;">{PHONE}</a></p>
</td></tr>

<tr><td bgcolor="#ffffff" class="g" align="center" style="background-color:#ffffff;padding:32px 48px 10px;text-align:center;">
{reviews(v)}
<div style="height:20px;line-height:20px;font-size:20px;">&nbsp;</div>
{trust_text()}
</td></tr>
""" + signature() + footer(v) + TAIL)


if __name__ == "__main__":
    for name, fn in [("email01-a-premium", premium_a), ("email01-b-plain", plain_b), ("email01-c-light", premium_c)]:
        h = fn()
        (OUT / f"{name}.html").write_text(h)
        print(name, len(h.encode()), "bytes,", h.count("utm_content"), "tracked links,", h.count("<img"), "images")
