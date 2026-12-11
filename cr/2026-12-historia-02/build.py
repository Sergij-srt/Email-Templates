"""Certified Renewables - Historia Email 02 (Solar & Battery), A/B/C, click-rate pass.

Codex wrote the originals (one CTA button after three paragraphs, "Hi,").
This version keeps the facts, design and subjects, and adds what lifts human clicks:
  1. first-name greeting with fallback;
  2. a contextual text link in the first screen;
  3. a low-friction CTA ("See what you could save") instead of "Get a quote";
  4. a P.S. with a second link, matched to each angle.
Ofgem figures in A checked on 3 Dec 2026: cap GBP 1,723 -> 2,166 from 1 Jan 2027 (announced 25 Nov 2026).
"""
from pathlib import Path

OUT = Path(__file__).parent
URL = "https://certifiedrenewables.com/contact-renewable-energy-solutions-uk"
UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_historia_email_02_solar_battery"
F = "Arial,Helvetica,sans-serif"
GREEN, DARK, INK, MUTED = "#17583e", "#123b2b", "#23352d", "#4a6055"


def link(path, el, text):
    return (f'<a href="{URL}?{UTM}&amp;utm_content=path_{path}_{el}" '
            f'style="color:{GREEN};font-weight:700;text-decoration:underline;">{text}</a>')


def p(text, extra=""):
    return f'<p style="margin:0 0 16px;{extra}">{text}</p>'


GREETING = p('Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">{{contact.first_name}}</span>{{/if}},')


def button(path, text):
    return (f'<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;margin:4px 0 0;">'
            f'<tr><td align="center" bgcolor="{GREEN}" style="background-color:{GREEN};border-radius:6px;">'
            f'<a href="{URL}?{UTM}&amp;utm_content=path_{path}_button" style="display:block;padding:14px 22px;color:#ffffff;'
            f'font:700 17px/22px {F};text-decoration:none;">{text}</a></td></tr></table>'
            f'<p style="margin:10px 0 0;color:{MUTED};font:14px/21px {F};">Free and no obligation. We look at your roof, use and tariff.</p>')


def page(title, preview, h1, body, path, cta, ps):
    pad = "&#847;&#8204;&nbsp;" * 30
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>@media only screen and (max-width:480px){{.wrap{{padding:0!important}}.gutter{{padding-left:20px!important;padding-right:20px!important}}.heading{{font-size:25px!important;line-height:31px!important}}}}</style>
</head>
<body style="margin:0;padding:0;background-color:#eef3ef;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none!important;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;">{preview}{pad}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#eef3ef">
<tr><td class="wrap" align="center" style="padding:16px 10px;">
<!--[if mso]><table role="presentation" width="560" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="max-width:560px;text-align:left;">
<tr><td class="gutter" style="border-top:4px solid #176044;padding:20px 26px 12px;color:{GREEN};font:700 14px/20px {F};">Certified Renewables</td></tr>
<tr><td class="gutter" style="padding:3px 26px 22px;color:{INK};font:16px/25px {F};">
<h1 class="heading" style="margin:0 0 16px;color:{DARK};font:700 28px/35px {F};">{h1}</h1>
{GREETING}{body}{button(path, cta)}
<p style="margin:19px 0 0;">Best,<br>Ben<br>Certified Renewables</p>
<p style="margin:18px 0 0;">{ps}</p>
</td></tr>
<tr><td class="gutter" bgcolor="#f4f7f4" style="padding:15px 26px 18px;border-top:1px solid #dce9e0;color:{MUTED};font:13px/20px {F};">
Certified Renewable Solutions Ltd &middot; Company No. 16087435<br>Harrow Business Centre, 429-433 Pinner Road, Harrow, HA1 4HN<br>
<a href="{{{{email.unsubscribe_link}}}}" style="color:{GREEN};text-decoration:underline;">Unsubscribe from marketing emails</a>
</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


EMAILS = {
    "a": dict(
        title="The January energy price cap is rising",
        preview="Ofgem has confirmed the new cap. See what solar and a battery could change for your home.",
        h1="What January’s price cap could mean for your home",
        body=p("From 1 January 2027, Ofgem’s cap for a typical household on a standard variable dual-fuel tariff paying by Direct Debit rises from £1,723 to £2,166 a year. Your actual bill depends on what you use, and fixed-rate deals are unaffected while the deal lasts.")
        + p("Solar panels can cover some of the electricity you use during the day, and a suitable battery can store spare generation for the evening, so you buy less from the grid. " + link("a", "inline", "See what that could look like for your home") + ".")
        + p("We look at your roof, usage and tariff, then show you what a system would cost and how much of your electricity it could realistically cover."),
        cta="See what you could save &rarr;",
        ps="<b>P.S.</b> Fixed deal ending in the new year? It’s worth knowing your numbers before you renew. " + link("a", "ps", "Get your free estimate") + "."),
    "b": dict(
        title="Could solar power more of your evenings?",
        preview="See how solar panels and a battery could reduce the electricity you buy after dark.",
        h1="Use more of your solar power after dark",
        body=p("The kettle goes on, dinner starts and the lights come on. If your household uses most of its electricity in the evening, that’s when you’re buying the most from the grid.")
        + p("Solar panels generate during the day. A suitable battery stores what you don’t use, so it’s there in the evening. " + link("b", "inline", "See how much of your evening use it could cover") + ".")
        + p("One of our engineers looks at when you use electricity and estimates how much of that evening demand a system could cover."),
        cta="See what you could save &rarr;",
        ps="<b>P.S.</b> Already have solar panels but no battery? Adding one is often the quickest win. " + link("b", "ps", "Ask about adding a battery") + "."),
    "c": dict(
        title="Would solar and a battery save you money?",
        preview="Get an estimate based on your roof, electricity use and tariff.",
        h1="See what solar could save at your address",
        body=p("How much could solar and a battery save you? It depends on how much your roof can generate, when you use electricity and what you pay for it. " + link("c", "inline", "Get the figures for your home") + ".")
        + p("We look at your roof, recent electricity use and tariff, then estimate how much your panels could generate, how much you’d use at home and what a suitable system would cost.")
        + p("You get the figures explained, so you can compare them with what you pay for electricity today."),
        cta="Get my free estimate &rarr;",
        ps="<b>P.S.</b> Not sure your roof is suitable? We’ll tell you honestly before you spend anything. " + link("c", "ps", "Check your roof for free") + "."),
}

if __name__ == "__main__":
    for k, e in EMAILS.items():
        html = page(e["title"], e["preview"], e["h1"], e["body"], k, e["cta"], e["ps"])
        (OUT / f"email-{k}.html").write_text(html)
        print(k, len(html), html.count("utm_content"), "links")
