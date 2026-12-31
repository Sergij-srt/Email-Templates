"""DM Christmas/New Year series, email 3 of 3: "A dream for 2027". Copy is Danilo's PDF, word for word.
Built on the lighter DM layout (no large cover image): in email 2 it registered 13.7% opens against 11.4% for the one with a cover.
Added words: two button labels only. One template for all three subjects, so the subject test is clean."""
import re
from pathlib import Path
H = Path(__file__).parent
SRC = (H.parent / "2026-12-xmas02/ctr/dm-xmas02-control.html").read_text()
H1 = "What would you love to show me next Christmas?"
F = "font-family:'FS Albert',Calibri,Helvetica,Arial,sans-serif;"
BP = "https://www.bearingpoint.com/en/about-us/news-and-media/press-releases/bearingpoint-partners-with-danilo-mcgarry/"
CN = "https://www.youtube.com/playlist?list=PLe9FR2buoEnM"
RE = "mailto:danilo@mail.aifirstmaker.com?subject=What%20I%E2%80%99d%20love%20to%20show%20you%20next%20Christmas"
T = ["Happy New Year.",
 "Picture yourself at Christmas dinner in December 2027. Someone leans over and asks, “Did you ever get round to that idea you told me about in January?”",
 "You smile and say, “I did. Look.”",
 "What would you love to show them?",
 "Give yourself an hour this week to make the first version. Write a page of the book. Record five minutes of the podcast. Sketch the product and show it to someone who might buy it.",
 "My dream for 2027 is to swap places with someone who sat in the audience at one of my 28 talks last year.",
 "I’d love to sit in the front row while they show us what they built, who it helped and how the rest of us could do it too.",
 "That’s why my partnership with BearingPoint, announced in December, means so much to me. When I walk off stage, I hope someone’s thinking, “We could do that.” Together, we can help more companies give that person the support to build it, test it with customers and show others what worked.",
 "I was 15 before I got my hands on a computer, so I care deeply about who gets access to technology. My tour of AI companies in China brought that home to me. I’m now helping several leading companies work out how to make AI affordable for everyone on their teams while keeping control of their data. That’s what AI sovereignty and tokenomics mean in practice.",
 "I’ll send you my 2027 AI predictions later this week to help you decide where to spend your time, what to prepare for and what can wait.",
 "Whatever we earn or own, I’d measure our influence by how many people got further because we helped them.",
 "By next Christmas, I hope you get to say, “I did. Look.” And I hope someone gets to tell you, “You’re the reason I tried.”"]
LINKS = {"partnership with BearingPoint": BP, "tour of AI companies in China": CN}
def rich(s):
    for k, u in LINKS.items():
        s = s.replace(k, f'<a href="{u}" target="_blank" style="color:#D52B1E;font-weight:700;text-decoration:underline;">{k}</a>', 1)
    return s
def p(s, c="#1A1A1A", w=400, size=17, lh=27, m="0 0 18px"):
    return f'<p style="margin:{m};color:{c};{F}font-size:{size}px;line-height:{lh}px;font-weight:{w};mso-line-height-rule:exactly;">{rich(s)}</p>'
def button(u, s, bg, fg, m):
    return (f'<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:{m};"><tr><td bgcolor="{bg}" style="mso-padding-alt:14px 24px;background-color:{bg};border-radius:8px;">'
            f'<a href="{u}" target="_blank" style="display:inline-block;padding:14px 24px;color:{fg};{F}font-size:16px;line-height:22px;font-weight:700;text-decoration:none;">{s}</a></td></tr></table>')
card = ('<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:4px 0 24px;"><tr><td bgcolor="#330000" style="background-color:#330000;border-radius:10px;padding:22px 22px 24px;">'
        + p(T[3], "#ffffff", 700, 22, 30, "0 0 16px") + button(RE, "Reply and tell me&nbsp;&rarr;", "#D52B1E", "#ffffff", "0") + "</td></tr></table>")
body = (p(T[0], "#000000", 700) + p(T[1]) + p(T[2]) + card + "".join(p(s) for s in T[4:9])
        + button(CN, "Watch my AI tour of China&nbsp;&rarr;", "#FAF8F7", "#D52B1E", "0 0 24px") + p(T[9]) + p(T[10], "#000000", 700) + p(T[11]))
label = f'<p style="margin:0 0 10px;color:#D52B1E;{F}font-size:12px;line-height:16px;font-weight:700;mso-line-height-rule:exactly;letter-spacing:2px;text-transform:uppercase;">A dream for 2027</p>'
h1 = re.search(r'<h1.*?</h1>', SRC, re.S)[0].replace("Who would you ask if you knew they’d say yes?", H1)
i = SRC.index("<!-- new-year-2027 -->"); j = SRC.index('<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px')
tail = re.sub(r'<p style="margin:22px 0 0;[^>]*>P\.S\..*?</p>', "", SRC[j:], count=1)
h = SRC[:i] + '<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:28px 40px 8px;">' + label + h1 + body + "</td></tr>\n" + tail
h = h.replace("<title>Who would you ask if you knew they’d say yes?</title>", f"<title>{H1}</title>")
assert "P.S." not in h and "yes?" not in h
(H / "dm-xmas03.html").write_text(h); print("dm", len(h.encode()))
