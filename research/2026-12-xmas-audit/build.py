"""Christmas v2 DRAFTS after the 22 Dec audit. Not uploaded to GHL.

Body copy is Danilo's, word for word. New words are only the small UI labels listed in README.md (need his OK).
Changes vs the live versions: visible Christmas motif built from live HTML (lights, gift tag, card frame; no extra images),
main action moved up, and the main action is a REPLY, which link scanners cannot fake.
"""
from pathlib import Path
from urllib.parse import quote
OUT = Path(__file__).parent
SANS = "Arial,Helvetica,sans-serif"; SERIF = "Georgia,'Times New Roman',serif"
NAME = 'Hi{{#if contact.first_name}} <span style="text-transform:capitalize;">{{contact.first_name}}</span>{{/if}},'

def f(size, lh, color, weight=400, fam=SANS, extra=""):
    return f"font-family:{fam};font-size:{size}px;line-height:{lh}px;color:{color};font-weight:{weight};mso-line-height-rule:exactly;{extra}"

def lights(colors, wire, n=11):
    cells = "".join(f'<td align="center" style="padding:0 1px;"><div style="width:1px;height:{6 + (i % 2) * 7}px;line-height:1px;font-size:1px;background-color:{wire};margin:0 auto;">&nbsp;</div>'
                    f'<div style="width:12px;height:16px;line-height:16px;font-size:1px;border-radius:7px 7px 9px 9px;background-color:{colors[i % len(colors)]};margin:0 auto;">&nbsp;</div></td>' for i in range(n))
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" aria-hidden="true" style="border-top:2px solid {wire};"><tr>{cells}</tr></table>')

def mailto(addr, subject): return f"mailto:{addr}?subject={quote(subject)}"

def doc(title, preview, bg, inner):
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting"><meta name="format-detection" content="telephone=no,address=no,email=no,date=no,url=no">
<title>{title}</title>
<style>@media only screen and (max-width:620px){{.g{{padding-left:24px!important;padding-right:24px!important}}.w{{padding:0!important}}.h1{{font-size:30px!important;line-height:37px!important}}}}</style></head>
<body style="margin:0;padding:0;background-color:{bg};-webkit-text-size-adjust:100%;">
<div aria-hidden="true" style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{bg};">{preview}{"&#847;&zwnj;&nbsp;" * 20}</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{bg}"><tr><td class="w" align="center" style="padding:20px 10px;">
<!--[if mso]><table role="presentation" width="600" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:600px;">
{inner}
</table><!--[if mso]></td></tr></table><![endif]-->
</td></tr></table></body></html>
"""

def button(href, text, bg, fg):
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:8px;">'
            f'<a href="{href}" style="display:block;padding:16px 18px;{f(17, 22, fg, 700)}text-decoration:none;">{text}</a></td></tr></table>')

# ------------------------------------------------------------------ AFM (brand colours from the site, see afm_brand.py)
import afm_brand, afm_brand_bc
LOGO = "https://assets.cdn.filesafe.space/XUSPyJZ6UXtqvRVTwWbX/media/6a85645d0b1e37f3fec75339.png"

# ------------------------------------------------------------------ DM
def dm():
    A = "danilo@mail.aifirstmaker.com"; BG, INK, MAR, RED, GOLD, CREAM = "#3a0a0c", "#2b2422", "#4a0d10", "#c92a24", "#c79a3b", "#fffdf8"
    U = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-dm-xmas01-v2"
    FACE = "https://files.leadconnectorhq.com/file/6b168799d8764cb089cab8b9/dm-danilo-face-240.jpg"
    p = lambda t: f'<p style="margin:0 0 18px;{f(17, 28, INK)}">{t}</p>'
    s = f'bgcolor="{CREAM}" class="g" style="background-color:{CREAM};padding:%s 48px;"'
    inner = f"""
<tr><td bgcolor="{BG}" style="background-color:{BG};padding:0 24px 18px;">{lights([RED, GOLD, "#ffffff"], "#7a4a3a")}</td></tr>
<tr><td {s % "34px"}>
<p style="margin:0 0 10px;text-align:center;{f(14, 20, GOLD, 700)}">A Christmas thank you</p>
<h1 class="h1" style="margin:0 0 22px;text-align:center;{f(36, 44, MAR, 700, SERIF)}">I&rsquo;d have to translate my own speech</h1>
<table role="presentation" align="center" border="0" cellspacing="0" cellpadding="0"><tr><td width="60" style="border-top:1px solid {GOLD};font-size:1px;">&nbsp;</td><td style="padding:0 10px;{f(20, 20, GOLD)}">&#10022;</td><td width="60" style="border-top:1px solid {GOLD};font-size:1px;">&nbsp;</td></tr></table>
</td></tr>
<tr><td {s % "0"}>
<p style="margin:0 0 18px;{f(20, 30, MAR, 400, SERIF)}">If I could play my <a href="https://www.youtube.com/watch?v=tkoalJly9do" style="color:{RED};text-decoration:underline;">keynote showreel</a> for the little boy I once was, I&rsquo;d have to translate my own speech for him.</p>
{p("I didn&rsquo;t speak a word of English until I was six. I didn&rsquo;t have access to a computer until I was 15.")}
{p("This year I gave 28 talks on AI in more than 15 countries. Over 320,000 people came to listen.")}
{p("I&rsquo;d love to see his face when I told him, &ldquo;We make a living talking about computers. In English.&rdquo;")}
{p("I&rsquo;m living my dream. And there&rsquo;s a good chance you helped me build it without even realising it.")}
{p("Maybe someone asked, &ldquo;Who should we invite to speak?&rdquo; and you said my name. Maybe you sent a friend one of my interviews with a little note saying, &ldquo;I thought of you when I saw this.&rdquo;")}
{p("It might have taken you ten seconds. I&rsquo;ll probably never know you did it. So if I missed the chance to thank you personally, thank you.")}
{button(mailto(A, "Merry Christmas, Danilo"), "Reply to Danilo", RED, "#ffffff")}
<div style="height:28px;line-height:28px;font-size:28px;">&nbsp;</div>
{p("If you&rsquo;ve ever thought, &ldquo;People like me don&rsquo;t get to do things like that,&rdquo; I wish you could sit with the two of us for a minute.")}
{p("The two things I needed most to do what I do today were the very things I started without.")}
{p("This Christmas, I hope you get to hear a story you&rsquo;ve heard a hundred times, told by someone you&rsquo;ll never tire of listening to.")}
<p style="margin:0 0 26px;{f(20, 30, MAR, 400, SERIF)}">From my family to yours, Merry Christmas and a happy, healthy New Year.</p>
<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr><td width="72" valign="middle"><img src="{FACE}" width="60" height="60" alt="Danilo McGarry" style="display:block;width:60px;height:60px;border-radius:30px;border:2px solid {GOLD};"></td>
<td valign="middle" style="{f(17, 24, INK, 700)}">Danilo McGarry<br><span style="{f(14, 20, "#7a6a63")}">Global BearingPoint Ambassador</span></td></tr></table>
<p style="margin:26px 0 36px;{f(16, 26, INK)}">Curious what that little boy grew up to do? <a href="https://www.youtube.com/watch?v=tkoalJly9do" style="color:{RED};font-weight:700;">Watch me speak &rarr;</a></p></td></tr>
<tr><td bgcolor="{GOLD}" style="background-color:{GOLD};height:5px;line-height:5px;font-size:5px;">&nbsp;</td></tr>
<tr><td class="g" style="padding:22px 48px 30px;text-align:center;{f(12, 19, "#d9bfb4")}">Advertisement from Danilo McGarry, sent on behalf of Illimitato Limited. Unit 182, 54 Bloomfield Avenue, Belfast, Northern Ireland, BT5 5AD, United Kingdom. You are receiving this email as a business contact of Danilo McGarry. Reply to this email to opt out, or <a href="{{{{email.unsubscribe_link}}}}" style="color:#ffffff;">unsubscribe</a>.</td></tr>"""
    return doc("I&rsquo;d have to translate my own speech", "The two things I needed most were the very things I grew up without.", BG, inner)

for n, h in (("afm-xmas01-v3", afm_brand.build(LOGO, doc, mailto, NAME)), ("afm-xmas01-v3-b", afm_brand_bc.build_b(LOGO, doc, NAME)), ("afm-xmas01-v3-c", afm_brand_bc.build_c(LOGO, doc, NAME)), ("dm-xmas01-v2", dm())):
    (OUT / f"{n}.html").write_text(h); print(n, len(h.encode()))
