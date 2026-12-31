"""Build the DM BearingPoint follow-up letters (2026-12-09).

R = reply-first: ask one question, answer with 1/2/3.
K = calendar-first: main link books 30 minutes in Danilo's calendar (name and email passed in the URL).
Both: short plain letter, guide link via trigger link (tags clickers).
"""
import html

GUIDE = "{{trigger_link.4wNLS2dI30s0NVDCz6ue}}"
BOOK = ("https://api.leadconnectorhq.com/widget/booking/sS6KVI3cuLkg0yG1Gben"
        "?first_name={{contact.first_name}}&amp;last_name={{contact.last_name}}&amp;email={{contact.email}}"
        "&amp;utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-dm-bearingpoint-fu&amp;utm_content=")
P = 'style="margin:0 0 16px;"'
A = 'style="color:#1a56b8;text-decoration:underline;"'
FOOT = ('<p style="margin:28px 0 0;color:#777777;font-size:12px;line-height:18px;">'
        'Advertisement from Danilo McGarry, sent on behalf of Illimitato Limited. Unit 182, 54 Bloomfield Avenue, '
        'Belfast, Northern Ireland, BT5 5AD, United Kingdom. '
        '<a href="{{email.unsubscribe_link}}" style="color:#777777;text-decoration:underline;">Unsubscribe</a></p>')

def page(title, pre, body):
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title></head>
<body style="margin:0;padding:0;background:#ffffff;">
<div aria-hidden="true" style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#888888;">{html.escape(pre)}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td style="padding:24px 20px;">
<div style="max-width:560px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:25px;color:#222222;">
{body}
{FOOT}
</div></td></tr></table></body></html>
"""

HI = f'<p {P}>Hi{{{{#if contact.first_name}}}} {{{{contact.first_name}}}}{{{{/if}}}},</p>'
INTRO = f'<p {P}>Last week I shared that I have joined BearingPoint as their Global Ambassador. Thank you to everyone who wrote back.</p>'
PRIOS = (f'<p {P}><strong>1</strong> &ndash; Making AI pay: measurable returns, not more pilots<br>'
         '<strong>2</strong> &ndash; Sovereign and trusted AI: control over your data and models<br>'
         '<strong>3</strong> &ndash; Redesigning the operating model: people and AI agents working together</p>')

R_BODY = HI + INTRO + (
    f'<p {P}>One quick question. Which of these matters most to your business in 2027?</p>' + PRIOS +
    f'<p {P}><strong>Just reply with 1, 2 or 3.</strong> I read the replies myself, and I will send you what we are seeing work on that topic.</p>'
    f'<p {P}>Danilo</p>'
    f'<p {P}>P.S. If you would rather talk it through, <a href="{BOOK}r-ps" {A}>pick 30 minutes in my calendar</a> (January is open). '
    f'My free AI guide is <a href="{GUIDE}" {A}>here</a>.</p>')

K_BODY = HI + INTRO + (
    f'<p {P}>If AI is on your agenda for 2027, the quickest way to see whether BearingPoint and I can help is a 30-minute call. '
    'No slides: you tell me where you are, I tell you honestly what we are seeing work.</p>'
    f'<p {P}><a href="{BOOK}k-main" style="color:#1a56b8;font-weight:bold;text-decoration:underline;">Pick a 30-minute slot in my calendar &rarr;</a><br>'
    '<span style="color:#666666;font-size:14px;">Booking takes under a minute. January is open.</span></p>'
    f'<p {P}>Not ready for a call? Reply with one line on your main AI priority for 2027 and I will point you to something useful.</p>'
    f'<p {P}>Danilo</p>'
    f'<p {P}>P.S. My free AI guide is <a href="{GUIDE}" {A}>here</a>.</p>')

PRE_R = "One quick question about your AI priority for 2027. Reply with 1, 2 or 3."
PRE_K = "30 minutes, no slides: where you are with AI and what is working."
open("variant-fu-r-reply.html", "w").write(page("One quick question about AI in 2027", PRE_R, R_BODY))
open("variant-fu-k-calendar.html", "w").write(page("30 minutes on AI in 2027?", PRE_K, K_BODY))
print("ok")
