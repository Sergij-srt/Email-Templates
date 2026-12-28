"""DM Xmas/New Year series, email 2 of 3: "A year of saying yes". Variants A/B/C on the live email 1 shells.
Copy is Danilo's PDF (22 Dec 2026), word for word; no words added. Links are the PDF's own annotations."""
import re, sys
from pathlib import Path
HERE = Path(__file__).parent
LIVE = HERE.parents[1] / "research/2026-12-xmas-audit/dm-live"
SUBJECT = "Who would you ask if you knew they’d say yes?"
PRE = "Three conversations I’ll remember from 2026, and one I hope you’ll have in 2027."
OLD_S, OLD_P = "I’d have to translate my own speech", "The two things I needed most were the very things I grew up without."
YT = "https://www.youtube.com/"
L = {"It’s All About AI": YT + "@aimcgarry", "Mo Gawdat": YT + "watch?v=l1j9KPwZibo", "Sir Martin Sorrell": YT + "watch?v=7vBce2wQGAE",
     "Sir Richard Harpin": YT + "watch?v=6ssjPUW0ErA", "LinkedIn": "https://www.linkedin.com/in/danilomcgarry/", "Certified Renewables": "https://certifiedrenewables.com/"}
T = ["Think of one person you’d love to learn from, work with or build something with in 2027.",
     "Did you catch yourself thinking, “They’d never have the time”?",
     "It’s funny how easily we say no on someone else’s behalf.",
     "As a boy, I couldn’t speak English. This year, some of the happiest hours of my working life were spent asking questions in it.",
     "In 2026, It’s All About AI grew from 300,000 to over 700,000 subscribers on YouTube. If you’re thinking about a dream of your own over the holidays, I’d start with one of these conversations.",
     "Mo Gawdat and I talked about why achieving everything you thought you wanted can still leave you searching for happiness.",
     "I asked Sir Martin Sorrell, founder of WPP, about the future of advertising. Imagine what you could try if a campaign that took 200 days could take just 12.",
     "Sir Richard Harpin, founder of HomeServe, explained why you can build an extraordinary business without having an entirely original idea.",
     "You helped me reach over a million impressions a month on LinkedIn, more than 90% from C-level decision-makers. That opened up opportunities to do more work with Salesforce, ServiceNow, Box, Asana and others.",
     "One dream I get to build away from the screen is Certified Renewables, the solar business I co-own. This year we became one of the UK’s fastest-growing solar companies. By my estimate, our installations have helped customers avoid emissions equivalent to around 100 times my own carbon footprint.",
     "Now, who was the person you thought of at the start of this email?",
     "Send them a note. Tell them what you’d love to build and why you thought of them.",
     "Thank you for all the times you said yes to me in 2026. Happy New Year to you and your family.",
     "P.S. I’ll send you my 2027 AI predictions in the first week of January."]
F = "font-family:'FS Albert',Calibri,Helvetica,Arial,sans-serif;"
SYM = "font-family:'Segoe UI Symbol','Apple Symbols','Arial Unicode MS',Arial,sans-serif;"

def link(s, c="#D52B1E", w="font-weight:700;"):
    for k, u in L.items():
        if k in s:
            a = f'<a href="{u}" target="_blank" style="color:{c};{w}text-decoration:underline;; mso-style-textfill-fill-color: {c};"><!--[if mso]><font color="{c}"><![endif]-->{k}<!--[if mso]></font><![endif]--></a>'
            s = s.replace(k, a, 1)
    return s
def p(s, size=17, lh=27, c="#1A1A1A", w=400, m="0 0 18px"):
    return f'<p style="margin:{m};color:{c};{F}font-size:{size}px;line-height:{lh}px;font-weight:{w};mso-line-height-rule:exactly;">{link(s)}</p>'
def table(td, inner, m="4px 0 20px"):
    return f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:{m};"><tr><td {td}>{inner}</td></tr></table>'
def talk(s, dark):
    """A conversation card: round play mark linked to the same video as the name."""
    u = next(u for k, u in L.items() if k in s)
    bg, fg, a = ("#330000", "#ffffff", "#ffb3b7") if dark else ("#FAF8F7", "#1A1A1A", "#D52B1E")
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:0 0 12px;"><tr><td bgcolor="{bg}" style="background-color:{bg};border-radius:10px;padding:18px 18px 18px 16px;">'
            f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td width="58" valign="top" style="width:58px;"><table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr><td width="44" height="44" align="center" valign="middle" bgcolor="#D52B1E" style="width:44px;height:44px;background-color:#D52B1E;border-radius:22px;">'
            f'<a href="{u}" target="_blank" aria-hidden="true" tabindex="-1" style="display:block;color:#ffffff;{SYM}font-size:16px;line-height:44px;text-decoration:none;padding-left:3px;">&#9654;&#65038;</a></td></tr></table></td>'
            f'<td valign="middle"><p style="margin:0;color:{fg};{F}font-size:17px;line-height:26px;mso-line-height-rule:exactly;">{link(s, a)}</p></td></tr></table></td></tr></table>')
def stars(cols, m):
    g = ["&#10022;", "&#10023;"]
    return (f'<p aria-hidden="true" style="margin:{m};text-align:center;{SYM}font-size:12px;line-height:18px;mso-line-height-rule:exactly;">' +
            "&nbsp;&nbsp;&nbsp;".join(f'<span style="color:{cols[i % 3]};">{g[i % 2]}</span>' for i in range(13)) + "</p>")
def label(c, m): return f'<p style="margin:{m};color:{c};{F}font-size:12px;line-height:16px;font-weight:700;mso-line-height-rule:exactly;letter-spacing:2px;text-transform:uppercase;">A year of saying yes</p>'
def h1(c, size, m): return f'<h1 class="h1" style="margin:{m};color:{c};{F}font-size:{size}px;line-height:{size + 6}px;font-weight:700;mso-line-height-rule:exactly;letter-spacing:-0.5px;">{SUBJECT}</h1>'
WHITE = '<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:%s 40px 8px;">%s</td></tr>\n'

def body(v):
    dark = v == "b"
    if v == "a":
        head = (f'<tr><td bgcolor="#330000" class="g" style="background-color:#330000;padding:22px 40px 30px;">{stars(["#ffb3b7", "#7a3338", "#FF3D47"], "0 0 18px")}{label("#ffb3b7", "0 0 14px")}{h1("#ffffff", 32, "0")}</td></tr>\n')
        b = p(T[0], 19, 29, "#000000", 700) + p(T[1])
    else:
        head = ""
        b = stars(["#FF3D47", "#e8a7aa", "#330000"], "0 0 22px") + label("#D52B1E", "0 0 10px") + h1("#000000", 30, "0 0 26px") + p(T[0]) + p(T[1], w=700, c="#000000")
    b += p(T[2]) + p(T[3]) + p(T[4]) + "".join(talk(s, dark) for s in T[5:8]) + '<div style="height:10px;line-height:10px;font-size:10px;">&nbsp;</div>' + p(T[8]) + p(T[9])
    b += table('style="border-top:1px solid #ecdfdb;border-bottom:1px solid #ecdfdb;padding:20px 0;"' if v == "a" else 'bgcolor="#FAF8F7" style="background-color:#FAF8F7;border-radius:10px;border-left:4px solid #FF3D47;padding:18px 20px;"',
               p(T[10], 21 if v == "a" else 19, 30 if v == "a" else 28, "#330000", 700, "0 0 8px") + p(T[11], m="0"))
    b += p(T[12], w=700, c="#000000")
    return head + WHITE % ("32px" if v == "a" else "16px", b)

def shell(v):
    h = (LIVE / "dm-xmas01-a.html").read_text()
    i = h.index('<tr><td bgcolor="#330000" class="g"'); j = h.index('<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px')
    tail = h[j:]
    k = tail.index("</table></td></tr>") + len("</table>")   # P.S. sits after the signature, as in the PDF
    tail = tail[:k] + p(T[13], m="22px 0 0") + tail[k:]
    return h[:i] + body(v) + tail

def plain():
    h = (LIVE / "dm-xmas01-c.html").read_text()
    S = "font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:23px;color:#222222;"
    q = lambda s, m=15: f'<p style="margin:0 0 {m}px;{S}">{link(s, "#0b6e99", "")}</p>\n'
    i = h.index('<p style="margin:0 0 15px'); j = h.index('<p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:11px')
    return h[:i] + "".join(q(s) for s in T[:13]) + q("Danilo McGarry", 28) + q(T[13], 28) + h[j:]

for v, h in (("a", shell("a")), ("b", shell("b")), ("c", plain())):
    h = h.replace(OLD_S, SUBJECT).replace(OLD_P, PRE)
    assert "tkoalJly9do" not in h and "hristmas" not in h
    (HERE / f"dm-xmas02-{v}.html").write_text(h); print(v, len(h.encode()))
