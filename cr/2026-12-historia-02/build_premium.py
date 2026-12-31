"""Certified Renewables - Historia Email 02, premium layout for variants A2 and C2 (B stays plain as the control).

Serhii, 7 Dec 2026: the plain letters are too simple and don't hook anyone. He approved the premium C2 and asked for
a deliverability / rendering check, then to scale it: one of A/B in the premium style, the other kept plain.
Decision: A -> A2 premium (price-cap angle), B stays plain (it had the best click rate in round 1), C -> C2 premium.

Rendering / deliverability rules used here:
  - tables only, inline CSS, longhand font properties (Outlook ignores the `font:` shorthand);
  - VML bulletproof buttons for Outlook desktop, plain <a> blocks everywhere else;
  - headline, CTA and key facts are live text on solid colour, so the email still works with images off;
  - 3 images (logo, hero, badges), all with alt text, hosted on files.leadconnectorhq.com, total about 140 KB;
  - HTML well under Gmail's 102 KB clipping limit; one link domain (certifiedrenewables.com) plus unsubscribe;
  - CAN-SPAM / PECR footer: company, address, unsubscribe.
Images come from certifiedrenewables.com (Gemini mark cropped off) and are stored in GHL media.
"""
from pathlib import Path

OUT = Path(__file__).parent
URL = "https://certifiedrenewables.com/contact-renewable-energy-solutions-uk"
UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_historia_email_02_solar_battery"
LOGO = "https://files.leadconnectorhq.com/file/6b16787a1ce1619c6b2b276f/cr-logo-800.png"
BADGES = "https://files.leadconnectorhq.com/file/6b16787b808efbdca43b1db1/cr-trust-badges.jpg"
HERO_C = "https://files.leadconnectorhq.com/file/6b16787a1ce1619c6b2b271e/cr-hero-solar-home-1200.jpg"
HERO_A = "https://files.leadconnectorhq.com/file/6b167999d8764cb089c8d3b4/cr-hero-solar-roof-a-1200.jpg"

FF = "'Helvetica Neue',Helvetica,Arial,sans-serif"
FOREST, GREEN, LIME = "#0d3b2c", "#1c7a4a", "#a6e22e"
INK, MUTED, CREAM, LINE = "#1f2d27", "#5b6b63", "#f3f6f1", "#e2e9e3"


def fs(size, lh, weight=400, color=None):
    c = f"color:{color};" if color else ""
    return f"{c}font-family:{FF};font-size:{size}px;line-height:{lh}px;font-weight:{weight};mso-line-height-rule:exactly;"


def eyebrow(text, color, extra=""):
    return f'<p style="margin:0 0 14px;{fs(12, 16, 800, color)}letter-spacing:2px;text-transform:uppercase;{extra}">{text}</p>'


class V:
    def __init__(self, key):
        self.key = key

    def href(self, el):
        return f"{URL}?{UTM}&amp;utm_content=path_{self.key}_{el}"

    def link(self, el, text):
        return f'<a href="{self.href(el)}" style="color:{GREEN};font-weight:700;text-decoration:underline;">{text}</a>'

    def button(self, el, text, bg, fg):
        h = self.href(el)
        return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;"><tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:8px;">'
                f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{h}" style="height:56px;v-text-anchor:middle;width:520px;" arcsize="14%" stroke="f" fillcolor="{bg}"><w:anchorlock/><center style="color:{fg};font-family:Arial,sans-serif;font-size:18px;font-weight:bold;">{text}</center></v:roundrect><![endif]-->'
                f'<!--[if !mso]><!--><a href="{h}" style="display:block;padding:17px 24px;{fs(18, 22, 800, fg)}text-decoration:none;letter-spacing:0.2px;">{text}</a><!--<![endif]-->'
                f'</td></tr></table>')


def card(num, title, text):
    return (f'<tr><td style="padding:0 0 12px;">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CREAM}" style="background-color:{CREAM};border-radius:10px;border-left:4px solid {LIME};">'
            f'<tr><td width="58" valign="top" style="width:58px;padding:18px 0 18px 18px;">'
            f'<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr><td align="center" valign="middle" width="38" height="38" bgcolor="{FOREST}" '
            f'style="width:38px;height:38px;border-radius:19px;background-color:{FOREST};{fs(17, 38, 800, LIME)}">{num}</td></tr></table></td>'
            f'<td valign="top" style="padding:18px 18px 18px 6px;">'
            f'<p style="margin:0 0 4px;{fs(17, 23, 800, FOREST)}">{title}</p>'
            f'<p style="margin:0;{fs(15, 22, 400, MUTED)}">{text}</p></td></tr></table></td></tr>')


def step(num, title, text):
    return (f'<td class="stack" width="33%" valign="top" style="width:33%;padding:0 6px;">'
            f'<p style="margin:0 0 8px;{fs(30, 32, 800, LIME)}">{num}</p>'
            f'<p style="margin:0 0 4px;{fs(15, 20, 800, "#ffffff")}">{title}</p>'
            f'<p style="margin:0 0 16px;{fs(14, 20, 400, "#b9cfc3")}">{text}</p></td>')


def stat_box(big, small, text):
    # single column on purpose: no side-by-side cells, so it never forces horizontal scroll (Gmail app without <style>)
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border:2px solid {LINE};border-radius:12px;">'
            f'<tr><td align="center" style="padding:24px 22px 22px;text-align:center;">'
            f'<p style="margin:0;{fs(44, 48, 800, FOREST)}letter-spacing:-1px;">{big}</p>'
            f'<p style="margin:4px 0 12px;{fs(12, 16, 700, MUTED)}letter-spacing:1px;text-transform:uppercase;">{small}</p>'
            f'<p style="margin:0;{fs(15, 22, 400, INK)}">{text}</p></td></tr></table>')


STEPS = (step('01', 'Tell us about your home', 'A few quick details about your property and your bills.')
         + step('02', 'We do the maths', 'Your roof, your electricity use and your tariff, reviewed by our team.')
         + step('03', 'You get your figures', 'Explained clearly, with no pressure to go ahead.'))


def page(v, d):
    pad = "&#847;&zwnj;&nbsp;" * 40
    body_p = "".join(f'<p style="margin:0 0 16px;">{x}</p>' for x in d["body"])
    cards = "".join(card(i + 1, t, x) for i, (t, x) in enumerate(d["cards"]))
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
<title>{d['title']}</title>
<!-- Historia 02 / {v.key.upper()} premium -->
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch><o:AllowPNG/></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style type="text/css">
a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important;}}
u + #body a{{color:inherit;text-decoration:none;}}
@media only screen and (max-width:620px){{
.wrap{{padding:0!important}}
.g{{padding-left:22px!important;padding-right:22px!important}}
.h1{{font-size:30px!important;line-height:36px!important}}
.stack{{display:block!important;width:100%!important;padding:0!important}}
.hide-sm{{display:none!important}}
.logo{{max-width:170px!important}}
}}
</style>
</head>
<body id="body" style="margin:0;padding:0;width:100%;background-color:#e9efea;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#e9efea;">{d['preview']}{pad}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#e9efea" style="background-color:#e9efea;">
<tr><td class="wrap" align="center" style="padding:24px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;border-collapse:collapse;">

<!-- header -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:14px 14px 0 0;padding:20px 32px 18px;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
<td width="55%" valign="middle" style="width:55%;"><a href="{v.href('logo')}" style="text-decoration:none;"><img class="logo" src="{LOGO}" width="200" alt="Certified Renewables" style="display:block;width:100%;max-width:200px;height:auto;border:0;{fs(18, 22, 800, FOREST)}"></a></td>
<td class="hide-sm" align="right" valign="middle" style="{fs(11, 16, 700, MUTED)}letter-spacing:1.2px;text-transform:uppercase;">MCS certified installer<br><span style="color:{GREEN};">Solar &middot; Battery &middot; Heat pumps</span></td>
</tr></table></td></tr>

<!-- hero image -->
<tr><td style="padding:0;font-size:0;line-height:0;" bgcolor="{FOREST}"><a href="{v.href('hero_image')}" style="text-decoration:none;display:block;"><img src="{d['hero']}" width="600" alt="{d['hero_alt']}" style="display:block;width:100%;max-width:600px;height:auto;border:0;background-color:{FOREST};{fs(15, 22, 400, '#ffffff')}"></a></td></tr>

<!-- hero panel -->
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};padding:34px 40px 36px;">
{eyebrow(d['eyebrow'], LIME, 'margin-bottom:12px;')}
<h1 class="h1" style="margin:0 0 14px;{fs(34, 40, 800, '#ffffff')}letter-spacing:-0.5px;">{d['h1']}</h1>
<p style="margin:0 0 26px;{fs(17, 26, 400, '#d3e3d9')}">{d['sub']}</p>
{v.button('hero_button', d['cta1'], LIME, FOREST)}
<p style="margin:14px 0 0;{fs(13, 19, 400, '#9fbcae')}text-align:center;">&#10003; No cost &nbsp;&nbsp; &#10003; No obligation &nbsp;&nbsp; &#10003; Honest advice on whether your roof is suitable</p>
</td></tr>

<!-- body -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:36px 40px 8px;{fs(17, 27, 400, INK)}">
<p style="margin:0 0 16px;">Hi{{{{#if contact.first_name}}}} <span style="text-transform:capitalize;">{{{{contact.first_name}}}}</span>{{{{/if}}}},</p>
{body_p}
<div style="height:12px;line-height:12px;font-size:12px;">&nbsp;</div>
{eyebrow(d['cards_title'], GREEN)}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
{cards}
</table>
</td></tr>

<!-- stat -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:16px 40px 34px;">
{stat_box(*d['stat'])}
</td></tr>

<!-- how it works -->
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};padding:32px 34px 18px;">
{eyebrow('How it works', LIME, 'margin-bottom:20px;padding:0 6px;')}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>
{STEPS}
</tr></table></td></tr>

<!-- second CTA -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:34px 40px 10px;">
{v.button('main_button', d['cta2'], GREEN, '#ffffff')}
<p style="margin:12px 0 0;{fs(14, 21, 400, MUTED)}text-align:center;">No cost and no obligation. We look at your roof, use and tariff.</p>
</td></tr>

<!-- trust -->
<tr><td bgcolor="#ffffff" class="g" align="center" style="background-color:#ffffff;padding:30px 40px 8px;">
{eyebrow('Certified, accredited and independently vetted', MUTED, 'letter-spacing:1.5px;text-align:center;margin-bottom:16px;')}
<img src="{BADGES}" width="520" alt="TrustMark &middot; RECC &middot; MCS certified &middot; NICEIC &middot; Which? Trusted Trader" style="display:block;width:100%;max-width:520px;height:auto;border:0;margin:0 auto;{fs(13, 19, 400, MUTED)}">
</td></tr>

<!-- signature -->
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;padding:26px 40px 34px;{fs(17, 27, 400, INK)}">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-top:1px solid {LINE};"><tr><td style="padding-top:22px;{fs(17, 27, 400, INK)}">
<p style="margin:0 0 18px;">Best,<br><b>Ben</b><br><span style="color:{MUTED};">Certified Renewables</span></p>
<p style="margin:0;"><b>P.S.</b> {d['ps']}</p>
</td></tr></table></td></tr>

<!-- footer -->
<tr><td class="g" style="padding:24px 40px 30px;{fs(12, 19, 400, MUTED)}text-align:center;">
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
<a href="{{{{email.unsubscribe_link}}}}" style="color:{GREEN};text-decoration:underline;">Unsubscribe from marketing emails</a>
</td></tr>

</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


A, C = V("a2"), V("c2")

VARIANTS = {
    "a2": (A, dict(
        title="The January energy price cap is rising",
        preview="Ofgem has confirmed the new cap. See what solar and a battery could change for your home.",
        hero=HERO_A, hero_alt="Black solar panels across the roof of a brick home under a clear blue sky",
        eyebrow="The January 2027 price cap",
        h1="What January&rsquo;s price cap could mean for your home",
        sub="From 1 January, Ofgem&rsquo;s cap for a typical household rises to &pound;2,166 a year. Solar and a battery could help you buy less of it.",
        cta1="See what you could save &rarr;",
        body=["From 1 January 2027, Ofgem&rsquo;s cap for a typical household on a standard variable dual-fuel tariff paying by Direct Debit rises from &pound;1,723 to &pound;2,166 a year. Your actual bill depends on what you use, and fixed-rate deals are unaffected while the deal lasts.",
              "Solar panels can cover some of the electricity you use during the day, and a suitable battery can store spare generation for the evening, so you buy less from the grid. " + A.link("inline", "See what that could look like for your home") + "."],
        cards_title="How solar and a battery help",
        cards=[("Daytime: your roof does the work", "Panels cover some of the electricity you use while the sun is up."),
               ("Evening: the battery takes over", "Spare daytime generation is stored and used when the kettle and lights go on."),
               ("Less bought from the grid", "Every unit you generate and use yourself is a unit you don&rsquo;t buy from your supplier.")],
        stat=("+&pound;443", "a year for a typical home", "Ofgem&rsquo;s cap rises from <b>&pound;1,723</b> to <b>&pound;2,166</b> on 1 January 2027 for a typical household on a standard variable tariff."),
        cta2="Get my free estimate &rarr;",
        ps="Fixed deal ending in the new year? It&rsquo;s worth knowing your numbers before you renew. " + A.link("ps", "Get your free estimate") + ".")),
    "c2": (C, dict(
        title="Would solar and a battery save you money?",
        preview="Get an estimate based on your roof, electricity use and tariff.",
        hero=HERO_C, hero_alt="A brick home with a full roof of black solar panels under a clear blue sky",
        eyebrow="Your free personal solar estimate",
        h1="See what solar could save at your address",
        sub="Based on your roof, your electricity use and your tariff. Real figures for your home, explained in plain English.",
        cta1="Get my free estimate &rarr;",
        body=["How much could solar and a battery save you? It depends on three things: how much your roof can generate, when you use electricity and what you pay for it. " + C.link("inline", "Get the figures for your home") + ".",
              "That&rsquo;s exactly what our estimate works out for you."],
        cards_title="What&rsquo;s in your estimate",
        cards=[("What your roof could generate", "We look at your roof&rsquo;s size, direction and shading to estimate how much electricity your panels could produce."),
               ("How much you&rsquo;d use at home", "We match it to when your household actually uses electricity, with and without a battery to store it for the evening."),
               ("What a suitable system would cost", "Clear figures, explained, so you can compare them with what you pay for electricity today.")],
        stat=("&pound;2,166", "a year from 1 Jan 2027", "Ofgem&rsquo;s price cap for a typical household on a standard variable tariff rises from <b>&pound;1,723</b> to <b>&pound;2,166</b> a year. Every unit your panels generate is one you don&rsquo;t buy."),
        cta2="Get my free estimate &rarr;",
        ps="Not sure your roof is suitable? We&rsquo;ll tell you honestly before you spend anything. " + C.link("ps", "Check your roof for free") + ".")),
}

if __name__ == "__main__":
    for k, (v, d) in VARIANTS.items():
        html = page(v, d)
        (OUT / f"email-{k}-premium.html").write_text(html)
        print(k, len(html.encode()), "bytes,", html.count("utm_content"), "tracked links")
