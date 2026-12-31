"""AFM Christmas/New Year series, email 2 of 3. Variants A (dark), B (light editorial, subject B), C (plain letter) in the site palette.
Copy is the PDF (22 Dec 2026), word for word; the only added label is the "Watch AFM showreel" button already used in email 1."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "research/2026-12-xmas-audit")); sys.dont_write_bytecode = True
from afm_brand import BG, FG, MUT, CARD, ICE, INK, CY, BLUE, MINT, LINE, F, MONO
from afm_brand_bc import PAPER, BODY, SOFT, HAIR, t, footer, fonts, lights
LOGO = "https://assets.cdn.filesafe.space/XUSPyJZ6UXtqvRVTwWbX/media/6a85645d0b1e37f3fec75339.png"
# GHL ignores {{#if}} here and leaves "Hi ,"; {{default ...}} is the supported fallback (checked 28 Dec 2026)
NAME = 'Hi {{default contact.first_name "there"}},'
SA, SB = "300 metres in 42 minutes. A personal best.", "What if your Christmas ad had a second episode?"
PRE = "Where global brands plan to spend in 2027 and why the sequel matters."
def url(v, el, path="", frag=""): return f"https://afmcreatorstudio.com/{path}{'&amp;' if '?' in path else '?'}utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-afm-xmas02&amp;utm_content={v}-{el}{frag}"
T = ["It’s New Year’s Day in our imaginary running advert. Dad has a 5K route planned. His new running partner is six.",
     "They lace up their matching red trainers. She introduces herself to seven dogs, jumps in every puddle and spends ten minutes helping a snail cross the pavement.",
     "Dad checks his watch. 300 metres in 42 minutes.",
     "He saves the run as “Personal best”.",
     "A media budget can buy a second impression. A good story can make someone want one.",
     "In a survey by the World Federation of Advertisers and Ebiquity, only 37% of global marketers expected bigger media budgets in 2027. Yet 88% planned to spend more on creators and influencers.",
     "We think more brands will use AI video to turn their best adverts into short series. YouTube recorded over 6.5 billion views of short, serialised dramas in the first half of 2026. Watch time grew by over 50% year on year.",
     "Three episodes across four markets in two formats give your team 24 videos to deliver.",
     "At AFM Creator Studio, our writers, filmmakers and AI specialists help your team make each episode. We use approved images to generate local scenes while keeping the characters, the shoes and even that shade of red consistent.",
     "Try giving the sequel and a repeat of the original equal budgets. Which earns more shares per 1,000 views?",
     "Happy New Year. We hope 2027 brings you a few unexpected personal bests."]
def rich(v, s, c):
    L = {"World Federation of Advertisers and Ebiquity": "https://wfanet.org/knowledge/item/2026/12/03/signs-of-slowing-investment-in-media-for-2027",
         "YouTube": "https://blog.youtube/culture-and-trends/the-evolution-of-web-series-on-youtube-microdramas/",
         "make each episode": url(v, "series", "ai-series-and-films")}
    for k, u in L.items():
        s = s.replace(k, f'<a href="{u}" style="color:{c};text-decoration:underline;{"" if v == "a" else "text-decoration-color:" + BLUE + ";"}">{k}</a>', 1)
    return s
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
mono = lambda c: f"font-family:{MONO};font-size:11px;line-height:18px;color:{c};letter-spacing:2px;text-transform:uppercase;"
light = lambda s: f'<span style="font-weight:300;font-style:italic;">{s}</span>'
gap = lambda n: f'<div style="height:{n}px;line-height:{n}px;font-size:{n}px;">&nbsp;</div>'
def brandbar(v): return f'<a href="{url(v, "logo")}" style="text-decoration:none;color:{FG};"><img src="{LOGO}" width="26" height="26" alt="AFM" style="display:inline-block;vertical-align:middle;border:0;width:26px;height:26px;"><span style="{mono(FG)}vertical-align:middle;">&nbsp;&nbsp;AFM <span style="color:#5a7ea3;">&mdash;&mdash;</span> Creator Studio</span></a>'
def button(v, bg, fg): return (f'<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr><td bgcolor="{bg}" style="background-color:{bg};border-radius:999px;"><a href="{url(v, "reel", "?c=reel", "#showreel")}" style="display:inline-block;padding:16px 28px;{t(15, 20, fg, 600)}text-decoration:none;">Watch AFM showreel&nbsp;&nbsp;&rarr;</a></td></tr></table>')
SERIES = "Three predictions for AI video in 2027 &middot; 2 of 3"

def a():
    p = lambda s: f'<p style="margin:0 0 18px;{t(17, 28, "#d5d5d4")}">{rich("a", s, ICE)}</p>'
    s = lambda pad: f'class="g" style="padding:{pad} 44px;"'
    glow = f"background-color:{BG};background-image:linear-gradient(180deg,rgba(1,2,2,0) 45%,{BG} 100%),linear-gradient(90deg,{BG} 0%,#04202b 38%,#0a3346 58%,#071a2b 78%,{BG} 100%);"
    inner = f"""
<tr><td bgcolor="{BG}" style="{glow}"><table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
<tr><td style="padding:0 24px;">{lights()}</td></tr>
<tr><td {s("26px")}>{brandbar("a")}</td></tr>
<tr><td {s("18px")}><p style="margin:0 0 14px;{mono(ICE)}">&mdash;&mdash;&nbsp; {SERIES}</p>
<h1 class="h1" style="margin:0 0 12px;{t(46, 48, FG, 700, "letter-spacing:-1.6px;")}">300 metres in 42 minutes. {light("A personal best.")}</h1></td></tr></table></td></tr>
<tr><td {s("22px")}>{p(NAME)}{p(T[0])}{p(T[1])}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CARD}" style="background-color:{CARD};border:1px solid {LINE};border-radius:28px;margin:8px 0 26px;"><tr><td style="padding:26px;"><p style="margin:0 0 10px;{t(21, 29, FG, 600, "letter-spacing:-0.4px;")}">{T[2]}</p><p style="margin:0;{t(21, 29, ICE, 300, "font-style:italic;letter-spacing:-0.4px;")}">{T[3]}</p></td></tr></table>
<p style="margin:0 0 24px;{t(26, 33, FG, 700, "letter-spacing:-0.8px;")}">{T[4].split(". ")[0]}. {light(T[4].split(". ")[1])}</p>
{p(T[5])}{p(T[6])}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{ICE}" style="background-color:{ICE};border-radius:28px;margin:8px 0 26px;"><tr><td style="padding:24px 26px;{t(21, 29, INK, 600, "letter-spacing:-0.4px;")}">{T[7]}</td></tr></table>
{p(T[8])}{gap(4)}{button("a", ICE, INK)}{gap(28)}{p(T[9])}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" aria-hidden="true" style="margin:8px 0 18px;"><tr><td style="border-top:1px solid {LINE};font-size:1px;">&nbsp;</td><td width="90" align="center" style="{t(17, 22, ICE)}">&#10022;&nbsp;&#10023;&nbsp;&#10022;</td><td style="border-top:1px solid {LINE};font-size:1px;">&nbsp;</td></tr></table>
{p(T[10])}<p style="margin:0 0 18px;{t(17, 28, FG, 600)}">The AFM Creator Studio team<br><a href="{url("a", "site")}" style="color:{ICE};font-weight:400;">afmcreatorstudio.com</a></p></td></tr>
<tr><td {s("22px")}><div style="border-top:1px solid {LINE};height:18px;line-height:18px;font-size:1px;">&nbsp;</div>{footer(MUT, FG)}</td></tr>"""
    return fonts(doc(SA, PRE, BG, inner)).replace("font-size:36px!important;line-height:40px!important", "font-size:38px!important;line-height:41px!important")

def b():
    p = lambda s, x="": f'<p style="margin:0 0 18px;{t(17, 28, BODY, 400, x)}">{rich("b", s, INK)}</p>'
    w = f'bgcolor="{PAPER}" class="g" style="background-color:{PAPER};padding:%s 44px;"'
    inner = f"""
<tr><td bgcolor="{BG}" style="background-color:{BG};background-image:linear-gradient(120deg,{BG} 0%,#04202b 55%,#0a3346 100%);border-radius:28px 28px 0 0;"><table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
<tr><td style="padding:0 34px;">{lights()}</td></tr>
<tr><td class="g" style="padding:24px 44px 0;">{brandbar("b")}</td></tr>
<tr><td class="g" style="padding:34px 44px 38px;"><p style="margin:0 0 14px;{mono(ICE)}">{SERIES}</p>
<h1 class="h1" style="margin:0;{t(42, 46, FG, 700, "letter-spacing:-1.4px;")}">{light("What if")} your Christmas ad had a second episode?</h1></td></tr></table></td></tr>
<tr><td {w % "34px"}>{p(NAME)}{p(T[0])}{p(T[1])}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="background-color:#ffffff;border:1px solid {HAIR};border-top:4px solid {ICE};border-radius:0 0 20px 20px;margin:6px 0 26px;"><tr><td style="padding:22px 24px;"><p style="margin:0 0 8px;{t(20, 28, INK, 600, "letter-spacing:-0.3px;")}">{T[2]}</p><p style="margin:0;{t(20, 28, INK, 300, "font-style:italic;letter-spacing:-0.3px;")}">{T[3]}</p></td></tr></table>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td style="border-left:4px solid {ICE};padding:2px 0 2px 20px;{t(23, 31, INK, 700, "letter-spacing:-0.5px;")}">{T[4]}</td></tr></table>{gap(22)}
{p(T[5])}{p(T[6])}<p style="margin:0 0 18px;{t(17, 28, INK, 700)}">{T[7]}</p>{p(T[8])}{gap(4)}{button("b", INK, FG)}{gap(28)}{p(T[9])}{p(T[10])}
<p style="margin:0;{t(17, 28, INK, 600)}">The AFM Creator Studio team<br><a href="{url("b", "site")}" style="color:{INK};font-weight:400;">afmcreatorstudio.com</a></p></td></tr>
<tr><td bgcolor="{BG}" class="g" style="background-color:{BG};border-radius:0 0 28px 28px;padding:24px 44px 28px;">{footer(MUT, FG)}</td></tr>"""
    return fonts(doc(SB, PRE, "#e9e8e5", inner))

def c():
    p = lambda s, x="": f'<p style="margin:0 0 18px;{t(17, 28, BODY, 400, x)}">{rich("c", s, INK)}</p>'
    w = 'bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:%s 44px;"'
    inner = f"""
<tr><td bgcolor="{ICE}" style="background-color:{ICE};height:5px;line-height:5px;font-size:5px;">&nbsp;</td></tr>
<tr><td {w % "28px"}><table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:0 0 28px;"><tr><td width="40" height="40" align="center" valign="middle" bgcolor="{BG}" style="background-color:{BG};border-radius:12px;width:40px;height:40px;"><a href="{url("c", "logo")}" style="text-decoration:none;color:{FG};"><img src="{LOGO}" width="22" height="22" alt="AFM" style="display:block;margin:0 auto;border:0;width:22px;height:22px;"></a></td>
<td valign="middle" style="padding-left:12px;{t(15, 20, INK, 600)}">AFM Creator Studio</td></tr></table>
{p(NAME)}{"".join(p(x) for x in T[:4])}{p(T[4], "font-weight:700;")}{"".join(p(x) for x in T[5:9])}
<p style="margin:0 0 18px;{t(17, 28, INK)}"><a href="{url("c", "reel", "?c=reel", "#showreel")}" style="color:{INK};font-weight:600;text-decoration:underline;text-decoration-color:{BLUE};">Watch AFM showreel &rarr;</a></p>
{p(T[9])}{p(T[10])}<p style="margin:0 0 18px;{t(17, 28, INK, 600)}">The AFM Creator Studio team<br><a href="{url("c", "site")}" style="color:{INK};font-weight:400;">afmcreatorstudio.com</a></p></td></tr>
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:0 44px 32px;"><div style="border-top:1px solid {HAIR};height:18px;line-height:18px;font-size:1px;">&nbsp;</div>{footer(SOFT, INK)}</td></tr>"""
    return fonts(doc(SA, PRE, PAPER, inner), stack=False)

for v, h in (("a", a()), ("b", b()), ("c", c())):
    (HERE / f"afm-xmas02-{v}.html").write_text(h); print(v, len(h.encode()))
