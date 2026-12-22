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

# ------------------------------------------------------------------ AFM
def afm():
    A = "info@mail.afmcreatorstudio.com"; BG, CARD, TXT, MUT = "#0b0f12", "#141b20", "#e9eef0", "#a9b4ba"
    RED, GOLD, CY = "#e0322d", "#f2c14e", "#4cc9e8"
    U = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-afm-xmas01-v2"
    p = lambda t: f'<p style="margin:0 0 18px;{f(17, 28, TXT)}">{t}</p>'
    def shot(n, text, color):
        return (f'<tr><td style="padding:0 0 12px;"><table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CARD}" style="background-color:{CARD};border-radius:10px;border-top:3px solid {color};"><tr><td style="padding:20px 22px;">'
                f'<p style="margin:0 0 14px;{f(20, 28, "#ffffff", 400, SERIF)}">{text}</p>'
                f'<a href="{mailto(A, f"My pick: opening {n}")}" style="{f(15, 20, color, 700)}text-decoration:underline;">Reply with your pick: opening {n} &rarr;</a></td></tr></table></td></tr>')
    s = 'class="g" style="background-color:%s;padding:%s 44px;"'
    inner = f"""
<tr><td bgcolor="{BG}" style="background-color:{BG};padding:0 24px;">{lights([RED, GOLD, "#ffffff", CY], "#33424a")}</td></tr>
<tr><td {s % (BG, "26px")}><a href="https://afmcreatorstudio.com/?{U}&amp;utm_content=v2-logo" style="{f(14, 20, "#ffffff", 700, SANS, "letter-spacing:3px;")}text-decoration:none;">AFM CREATOR STUDIO</a></td></tr>
<tr><td {s % (BG, "0")}>
<p style="margin:0 0 12px;{f(13, 18, GOLD, 700, SANS, "letter-spacing:1px;")}">Three predictions for AI video in 2027 &middot; 1 of 3</p>
<h1 class="h1" style="margin:0 0 26px;{f(38, 46, "#ffffff", 700, SERIF)}">Who gift-wraps one muddy trainer?</h1>
{p(NAME)}{p("Imagine you&rsquo;re making a Christmas advert for a running brand. Which opening shot would make you stop scrolling?")}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">{shot(1, "A runner reaches the top of a hill just as the sun comes up.", GOLD)}{shot(2, "Or a six-year-old tries to gift-wrap one of her dad&rsquo;s muddy red trainers.", "#ff6b5e")}</table>
<div style="height:10px;line-height:10px;font-size:10px;">&nbsp;</div>
{p("On Christmas morning, Dad unwraps his own shoe. Inside, he finds a handwritten note.")}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td align="center" style="padding:4px 0 24px;">
<table role="presentation" border="0" cellspacing="0" cellpadding="0" bgcolor="#fbf6ea" style="background-color:#fbf6ea;border-radius:6px;"><tr>
<td width="16" bgcolor="{RED}" style="width:16px;background-color:{RED};border-radius:6px 0 0 6px;font-size:1px;">&nbsp;</td>
<td style="padding:24px 34px;{f(28, 36, "#2a2118", 400, SERIF, "font-style:italic;")}">&ldquo;Can I come too?&rdquo;</td></tr></table></td></tr></table>
{p("She&rsquo;s already waiting by the front door in a tiny pair of matching red trainers.")}
<p style="margin:8px 0 18px;{f(22, 31, "#ffffff", 400, SERIF)}">In 2027, we expect more brands to use AI video to test several openings in each market before committing their media budgets.</p>
{p('In the <a href="https://www.iab.com/news/business-outcomes-are-just-the-beginning/" style="color:' + CY + ';">IAB&rsquo;s 2026 survey</a>, 70% of buyers spending at least $50 million a year on advertising already used generative AI to enhance video ads. Across adopters of all sizes, buyers expected to make or edit <a href="https://s3.amazonaws.com/media.mediapost.com/uploads/2026_IAB_Digital_Video_Ad_Spend_and_Strategy_Full_Report.pdf#page=31" style="color:' + CY + ';">43% of their digital video ads</a> with AI in 2027, up from 33% in 2026.')}
{p("At AFM Creator Studio, our filmmakers work with your marketers to generate both openings and keep the rest of the film identical. We&rsquo;d randomly split the audience in each market and see which version keeps more people watching until Dad reads the note.")}
{button(f"https://afmcreatorstudio.com/?c=reel&amp;{U}&amp;utm_content=v2-reel#showreel", "&#9654;&nbsp; Watch AFM showreel", RED, "#ffffff")}
<div style="height:26px;line-height:26px;font-size:26px;">&nbsp;</div>
{p("Thank you for being part of our year. We wish you a very Merry Christmas and plenty of time with the people who&rsquo;d love to come along.")}
<p style="margin:0 0 18px;{f(17, 28, TXT)}">The AFM Creator Studio team<br><a href="https://afmcreatorstudio.com/?{U}&amp;utm_content=v2-site" style="color:{CY};">afmcreatorstudio.com</a></p>
{p("P.S. In our next email, you&rsquo;ll find out how far they get.")}</td></tr>
<tr><td {s % (BG, "22px")}><p style="margin:0;border-top:1px solid #2a363d;padding-top:18px;{f(12, 19, MUT)}">AFM Creator Studio, Unit 201, Second Floor, Metroline House, 118-122 College Road, Harrow, Middlesex, HA1 1BQ, United Kingdom. This is an advertisement from AFM Creator Studio. You are receiving it as a business contact of AFM Creator Studio. Reply to this email to opt out, or <a href="{{{{email.unsubscribe_link}}}}" style="color:{TXT};">unsubscribe from marketing emails</a>. <a href="https://afmcreatorstudio.com/privacy" style="color:{MUT};">Privacy</a></p></td></tr>"""
    return doc("Who gift-wraps one muddy trainer?", "How big brands will use AI video to decide where to spend their media budgets.", BG, inner)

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
<p style="margin:0 0 18px;{f(20, 30, MAR, 400, SERIF)}">If I could play my keynote showreel for the little boy I once was, I&rsquo;d have to translate my own speech for him.</p>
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
<p style="margin:26px 0 36px;{f(16, 26, INK)}">Curious what that little boy grew up to do? <a href="https://danilomcgarry.com/speeches?{U}&amp;utm_content=v2-ps" style="color:{RED};font-weight:700;">Watch me speak &rarr;</a></p></td></tr>
<tr><td bgcolor="{GOLD}" style="background-color:{GOLD};height:5px;line-height:5px;font-size:5px;">&nbsp;</td></tr>
<tr><td class="g" style="padding:22px 48px 30px;text-align:center;{f(12, 19, "#d9bfb4")}">Advertisement from Danilo McGarry, sent on behalf of Illimitato Limited. Unit 182, 54 Bloomfield Avenue, Belfast, Northern Ireland, BT5 5AD, United Kingdom. You are receiving this email as a business contact of Danilo McGarry. Reply to this email to opt out, or <a href="{{{{email.unsubscribe_link}}}}" style="color:#ffffff;">unsubscribe</a>.</td></tr>"""
    return doc("I&rsquo;d have to translate my own speech", "The two things I needed most were the very things I grew up without.", BG, inner)

for n, h in (("afm-xmas01-v2", afm()), ("dm-xmas01-v2", dm())):
    (OUT / f"{n}.html").write_text(h); print(n, len(h.encode()))
