"""AFM Christmas/New Year series, email 3 of 3: "Your next video brief is in the comments". Copy is the PDF, word for word.
Built on the live dark layout of email 2, without images. The button text is the PDF's own link text. One template for all three subjects."""
import re
from pathlib import Path
H = Path(__file__).parent
SRC = (H.parent / "2026-12-xmas02/ctr/afm-xmas02-control.html").read_text().replace("2026-12-afm-xmas02", "2027-01-afm-xmas03")
F = "font-family:'Inter Tight',Inter,Arial,Helvetica,sans-serif;"
S = "Your next video brief is in the comments"
WFA = "https://wfanet.org/knowledge/item/2026/09/30/96-of-major-brands-now-use-ai-in-marketing-wfa-research-finds"
Q = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2027-01-afm-xmas03&amp;utm_content="
CAL = f"https://calendar.afmcreatorstudio.com/?{Q}a-book"
T = ['Happy New Year, {{default contact.first_name "there"}}.',
 "Imagine a parent leaves this comment under our running advert.",
 "“How do you get a six-year-old to go for a second run?”",
 "We’d answer with a 15-second film.",
 "Dad laces up his red trainers. His daughter unfolds a map she’s drawn in crayon.",
 "“We go past the bakery twice,” he says.",
 "“We go in twice,” she replies.",
 "Three emails about a pair of trainers we made up. You can probably picture them.",
 "Could your team get that film approved while people are still talking about it?",
 "The World Federation of Advertisers surveyed 46 major brand owners with $93 billion in combined ad spend. Of those brands, 80% used AI to create content, 57% required formal review and approval of AI output, and 69% rated their AI literacy as moderate.",
 "In 2027, we expect global brands to give local teams more freedom to make AI video replies in-house. Agree in advance what needs a fresh review. The route and the bakery can vary by market. The product design and approved claims stay fixed.",
 "Our team’s experience spans campaigns for Adobe and Mercedes-Benz, trailers for The Diary of a CEO and AI programmes at Citi and UnitedHealth Group.",
 "We make the first films with your marketers. They keep the approved visuals, prompts and our 15-point quality checklist so they can produce the next one themselves.",
 "Bring one campaign brief. Let’s explore how it could become three short films."]
L = {"World Federation of Advertisers": WFA, "Our team’s experience": f"https://afmcreatorstudio.com/?{Q}a-team#team"}
def t(size, lh, c, w=400, x=""): return f"{F}font-size:{size}px;line-height:{lh}px;color:{c};font-weight:{w};mso-line-height-rule:exactly;{x}"
def rich(s):
    for k, u in L.items(): s = s.replace(k, f'<a href="{u}" style="color:#73d3f1;text-decoration:underline;">{k}</a>', 1)
    return s
def p(s, c="#d5d5d4", w=400): return f'<p style="margin:0 0 18px;{t(17, 28, c, w)}">{rich(s)}</p>'
def box(bg, inner, x=""): return f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{bg}" style="background-color:{bg};{x}border-radius:28px;margin:8px 0 26px;"><tr><td style="padding:26px;">{inner}</td></tr></table>'
quote = box("#73d3f1", f'<p style="margin:0;{t(22, 30, "#030304", 700, "letter-spacing:-0.4px;")}">{T[2]}</p>')
film = box("#0e1011", f'<p style="margin:0 0 10px;{t(19, 28, "#f9f8f6", 600)}">{T[4]}</p><p style="margin:0 0 6px;{t(19, 28, "#f9f8f6", 300, "font-style:italic;")}">{T[5]}</p><p style="margin:0;{t(19, 28, "#73d3f1", 300, "font-style:italic;")}">{T[6]}</p>', "border:1px solid #1b1d1f;")
big = f'<p style="margin:0 0 24px;{t(25, 32, "#f9f8f6", 700, "letter-spacing:-0.6px;")}">{T[8]}</p>'
btn = ('<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:4px 0 28px;"><tr><td align="center" bgcolor="#73d3f1" style="mso-padding-alt:18px 20px;background-color:#73d3f1;border-radius:28px;">'
       f'<a href="{CAL}" style="display:block;padding:18px 20px;{t(16, 22, "#030304", 700)}text-decoration:none;">Book a 30-minute call with AFM Creator Studio</a></td></tr></table>')
body = p(T[0]) + p(T[1]) + quote + p(T[3]) + film + p(T[7]) + big + "".join(p(s) for s in T[9:13]) + p(T[13], "#f9f8f6", 700) + btn
h = SRC
h = re.sub(r'<!-- new-year-2027 -->.*?</p></td></tr>\n', "", h, count=1, flags=re.S)
h = h.replace("2 of 3", "3 of 3").replace("<title>300 metres in 42 minutes. A personal best.</title>", f"<title>{S}</title>\n<!-- outlook-fixes-applied -->")
h = re.sub(r'(<h1[^>]*>).*?</h1>', rf'\1{S.replace("is in the comments", "")}<span style="font-weight:300;font-style:italic;">is in the comments</span></h1>', h, count=1, flags=re.S)
i = h.index('<p style="margin:0 0 18px;', h.index("</h1>")); j = h.rindex('<p style="margin:0 0 18px;', 0, h.index("The AFM Creator Studio team"))
h = h[:i] + body + h[j:]
assert "metres" not in h and "showreel" not in h
(H / "afm-xmas03.html").write_text(h); print("afm", len(h.encode()))
