"""Certified Renewables - Historia Email 02, variant C2 "premium" (Personal Estimate).

Serhii's feedback on 7 Dec 2026: the plain C letter is too simple and does not hook anyone.
C2 keeps C's facts, subject and angle and gives it a premium layout:
  - logo header, full-width photo of a home with solar (from certifiedrenewables.com, Gemini mark cropped off);
  - dark-green hero panel with the headline and a lime CTA, so it still looks designed with images off;
  - "What's in your estimate" cards, the Ofgem price-cap fact (checked 3 Dec 2026), 3-step "how it works";
  - a second full-width CTA, the accreditation strip (TrustMark, RECC, MCS/NICEIC, Which? Trusted Trader), signature and P.S.
Images are hosted in GHL media storage (files.leadconnectorhq.com).
"""
from pathlib import Path

OUT = Path(__file__).parent
URL = "https://certifiedrenewables.com/contact-renewable-energy-solutions-uk"
UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_historia_email_02_solar_battery"
HERO = "https://files.leadconnectorhq.com/file/6b16787a1ce1619c6b2b271e/cr-hero-solar-home-1200.jpg"
LOGO = "https://files.leadconnectorhq.com/file/6b16787a1ce1619c6b2b276f/cr-logo-800.png"
BADGES = "https://files.leadconnectorhq.com/file/6b16787b808efbdca43b1db1/cr-trust-badges.jpg"

F = "'Helvetica Neue',Helvetica,Arial,sans-serif"
FOREST = "#0d3b2c"   # hero panel / footer
GREEN = "#1c7a4a"    # links, numbers
LIME = "#a6e22e"     # brand lime, CTA on dark
INK = "#1f2d27"
MUTED = "#5b6b63"
CREAM = "#f3f6f1"
LINE = "#e2e9e3"


def href(el):
    return f"{URL}?{UTM}&amp;utm_content=path_c2_{el}"


def link(el, text, color=GREEN):
    return f'<a href="{href(el)}" style="color:{color};font-weight:700;text-decoration:underline;">{text}</a>'


def button(el, text, bg, fg, width_pct="100%"):
    return (f'<table role="presentation" width="{width_pct}" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;">'
            f'<tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:8px;">'
            f'<a href="{href(el)}" style="display:block;padding:17px 24px;color:{fg};font:800 18px/22px {F};'
            f'text-decoration:none;letter-spacing:0.2px;">{text}</a></td></tr></table>')


def card(num, title, text):
    return (f'<tr><td style="padding:0 0 12px;">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CREAM}" style="background-color:{CREAM};border-radius:10px;border-left:4px solid {LIME};">'
            f'<tr><td width="58" valign="top" style="width:58px;padding:18px 0 18px 18px;">'
            f'<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr><td align="center" valign="middle" width="38" height="38" bgcolor="{FOREST}" '
            f'style="width:38px;height:38px;border-radius:19px;background-color:{FOREST};color:{LIME};font:800 17px/38px {F};">{num}</td></tr></table></td>'
            f'<td valign="top" style="padding:18px 18px 18px 6px;">'
            f'<p style="margin:0 0 4px;color:{FOREST};font:800 17px/23px {F};">{title}</p>'
            f'<p style="margin:0;color:{MUTED};font:15px/22px {F};">{text}</p></td></tr></table></td></tr>')


def step(num, title, text):
    return (f'<td class="stack" width="33%" valign="top" style="width:33%;padding:0 6px;">'
            f'<p style="margin:0 0 8px;color:{LIME};font:800 30px/32px {F};">{num}</p>'
            f'<p style="margin:0 0 4px;color:#ffffff;font:800 15px/20px {F};">{title}</p>'
            f'<p style="margin:0 0 16px;color:#b9cfc3;font:14px/20px {F};">{text}</p></td>')


TITLE = "Would solar and a battery save you money?"
PREVIEW = "Get an estimate based on your roof, electricity use and tariff."
PAD = "&#847;&zwnj;&nbsp;" * 40

HTML = f"""<!DOCTYPE html>
<html lang="en-GB" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no,address=no,email=no,date=no,url=no">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{TITLE}</title>
<!-- Historia 02 / C2 premium -->
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch><o:AllowPNG/></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important;}}
@media only screen and (max-width:620px){{
.wrap{{padding:0!important}}
.g{{padding-left:22px!important;padding-right:22px!important}}
.h1{{font-size:30px!important;line-height:36px!important}}
.stack{{display:block!important;width:100%!important;padding:0!important}}
.stackp{{display:block!important;width:auto!important;padding:2px 20px 20px!important;text-align:center!important}}
.hide-sm{{display:none!important}}
.logo{{width:170px!important;height:auto!important}}
}}
</style>
</head>
<body style="margin:0;padding:0;width:100%;background-color:#e9efea;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#e9efea;">{PREVIEW}{PAD}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#e9efea" style="background-color:#e9efea;">
<tr><td class="wrap" align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;border-collapse:collapse;">

<!-- header -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:14px 14px 0 0;padding:20px 32px 18px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
<td valign="middle"><a href="{href('logo')}" style="text-decoration:none;"><img class="logo" src="{LOGO}" width="200" height="59" alt="Certified Renewables" style="display:block;width:200px;height:auto;border:0;color:{FOREST};font:800 18px/22px {F};"></a></td>
<td class="hide-sm" align="right" valign="middle" style="color:{MUTED};font:700 11px/16px {F};letter-spacing:1.2px;text-transform:uppercase;">MCS certified installer<br><span style="color:{GREEN};">Solar &middot; Battery &middot; Heat pumps</span></td>
</tr></table></td></tr>

<!-- hero image -->
<tr><td style="padding:0;font-size:0;line-height:0;" bgcolor="{FOREST}"><a href="{href('hero_image')}" style="text-decoration:none;display:block;"><img src="{HERO}" width="600" alt="A brick home with a full roof of black solar panels under a clear blue sky" style="display:block;width:100%;max-width:600px;height:auto;border:0;background-color:{FOREST};color:#ffffff;font:15px/22px {F};"></a></td></tr>

<!-- hero panel -->
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};padding:34px 40px 36px;">
<p style="margin:0 0 12px;color:{LIME};font:800 12px/16px {F};letter-spacing:2px;text-transform:uppercase;">Your free personal solar estimate</p>
<h1 class="h1" style="margin:0 0 14px;color:#ffffff;font:800 34px/40px {F};letter-spacing:-0.5px;">See what solar could save at your address</h1>
<p style="margin:0 0 26px;color:#d3e3d9;font:17px/26px {F};">Based on your roof, your electricity use and your tariff. Real figures for your home, explained in plain English.</p>
{button('hero_button', 'Get my free estimate &rarr;', LIME, FOREST)}
<p style="margin:14px 0 0;color:#9fbcae;font:13px/19px {F};text-align:center;">&#10003; Free &nbsp;&nbsp; &#10003; No obligation &nbsp;&nbsp; &#10003; Honest advice on whether your roof is suitable</p>
</td></tr>

<!-- body -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:36px 40px 8px;color:{INK};font:17px/27px {F};">
<p style="margin:0 0 16px;">Hi{{{{#if contact.first_name}}}} <span style="text-transform:capitalize;">{{{{contact.first_name}}}}</span>{{{{/if}}}},</p>
<p style="margin:0 0 16px;">How much could solar and a battery save you? It depends on three things: how much your roof can generate, when you use electricity and what you pay for it. {link('inline', 'Get the figures for your home')}.</p>
<p style="margin:0 0 28px;">That&rsquo;s exactly what our free estimate works out for you.</p>
<p style="margin:0 0 14px;color:{GREEN};font:800 12px/16px {F};letter-spacing:2px;text-transform:uppercase;">What&rsquo;s in your estimate</p>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
{card(1, 'What your roof could generate', 'We look at your roof&rsquo;s size, direction and shading to estimate how much electricity your panels could produce.')}
{card(2, 'How much you&rsquo;d use at home', 'We match it to when your household actually uses electricity, with and without a battery to store it for the evening.')}
{card(3, 'What a suitable system would cost', 'Clear figures, explained, so you can compare them with what you pay for electricity today.')}
</table>
</td></tr>

<!-- price cap fact -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:16px 40px 34px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border:2px solid {LINE};border-radius:12px;">
<tr><td class="stack" width="42%" valign="middle" align="center" style="width:42%;padding:22px 10px 18px;">
<p style="margin:0;color:{FOREST};font:800 40px/44px {F};letter-spacing:-1px;">&pound;2,166</p>
<p style="margin:4px 0 0;color:{MUTED};font:700 12px/16px {F};letter-spacing:1px;text-transform:uppercase;">a year from 1 Jan 2027</p></td>
<td class="stackp" valign="middle" style="padding:20px 22px 20px 6px;color:{INK};font:15px/22px {F};">
Ofgem&rsquo;s price cap for a typical household on a standard variable tariff rises from <b>&pound;1,723</b> to <b>&pound;2,166</b> a year. Every unit your panels generate is one you don&rsquo;t buy.</td></tr></table>
</td></tr>

<!-- how it works -->
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};padding:32px 34px 18px;">
<p style="margin:0 0 20px;padding:0 6px;color:{LIME};font:800 12px/16px {F};letter-spacing:2px;text-transform:uppercase;">How it works</p>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
{step('01', 'Tell us about your home', 'A few quick details about your property and your bills.')}
{step('02', 'We do the maths', 'Your roof, your electricity use and your tariff, reviewed by our team.')}
{step('03', 'You get your figures', 'Explained clearly, with no pressure to go ahead.')}
</tr></table></td></tr>

<!-- second CTA -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:34px 40px 10px;">
{button('main_button', 'Get my free estimate &rarr;', GREEN, '#ffffff')}
<p style="margin:12px 0 0;color:{MUTED};font:14px/21px {F};text-align:center;">Free and no obligation. We look at your roof, use and tariff.</p>
</td></tr>

<!-- trust -->
<tr><td bgcolor="#ffffff" class="g" align="center" style="background-color:#ffffff;padding:30px 40px 8px;">
<p style="margin:0 0 16px;color:{MUTED};font:700 12px/16px {F};letter-spacing:1.5px;text-transform:uppercase;text-align:center;">Certified, accredited and independently vetted</p>
<img src="{BADGES}" width="520" alt="TrustMark &middot; RECC &middot; MCS certified &middot; NICEIC &middot; Which? Trusted Trader" style="display:block;width:100%;max-width:520px;height:auto;border:0;margin:0 auto;color:{MUTED};font:13px/19px {F};">
</td></tr>

<!-- signature -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;padding:26px 40px 34px;color:{INK};font:17px/27px {F};">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-top:1px solid {LINE};"><tr><td style="padding-top:22px;">
<p style="margin:0 0 18px;">Best,<br><b>Ben</b><br><span style="color:{MUTED};">Certified Renewables</span></p>
<p style="margin:0;"><b>P.S.</b> Not sure your roof is suitable? We&rsquo;ll tell you honestly before you spend anything. {link('ps', 'Check your roof for free')}.</p>
</td></tr></table></td></tr>

<!-- footer -->
<tr><td class="g" style="padding:24px 40px 30px;color:{MUTED};font:12px/19px {F};text-align:center;">
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
<a href="{{{{email.unsubscribe_link}}}}" style="color:{GREEN};text-decoration:underline;">Unsubscribe from marketing emails</a>
</td></tr>

</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""

if __name__ == "__main__":
    (OUT / "email-c2-premium.html").write_text(HTML)
    print(len(HTML), HTML.count("utm_content"), "links")
