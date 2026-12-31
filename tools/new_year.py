"""New Year greeting strip for the live Email 2 templates: python3 tools/new_year.py
HTML text only, no images, no new links. Danilo's copy stays as it is. Safe to run again."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = "<!-- new-year-2027 -->"
SYM = "'Segoe UI Symbol','Apple Symbols','Arial Unicode MS',Arial,sans-serif"
DOTS = [(4, 10), (12, 6), (0, 8), (9, 12), (3, 6), (14, 9), (6, 6), (0, 11), (11, 7), (5, 9), (13, 6), (2, 8), (8, 10)]

def confetti(colours):
    cells = "".join(
        f'<td align="center" valign="top" style="padding:{top}px 0 0;"><div style="width:{w}px;height:{w if i % 3 else 4}px;line-height:{w if i % 3 else 4}px;font-size:1px;'
        f'border-radius:{w if i % 3 else 2}px;background-color:{colours[i % len(colours)]};margin:0 auto;">&nbsp;</div></td>'
        for i, (top, w) in enumerate(DOTS))
    return f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" aria-hidden="true"><tr valign="top">{cells}</tr></table>'

def star(colour, code="10022"):
    return f'<span aria-hidden="true" style="font-family:{SYM};font-size:16px;color:{colour};">&#{code};</span>'

def greeting(font, colour, year, s1, s2, extra=""):
    return (f'<p class="ny" style="margin:10px 0 0;text-align:center;color:{colour};font-family:{font};font-size:26px;line-height:34px;font-weight:700;'
            f'mso-line-height-rule:exactly;{extra}">{star(s1)}&nbsp; Happy New Year <span style="color:{year};">2027</span> &nbsp;{star(s2)}</p>')

def strip(bg, pad, colours, text):
    return f'{MARK}<tr><td bgcolor="{bg}" class="g" style="background-color:{bg};padding:{pad};">{confetti(colours)}{text}</td></tr>\n'

def once(s, old, new, name):
    assert s.count(old) == 1, (name, s.count(old))
    return s.replace(old, new)

def afm(s, name):
    m = re.search(r'<tr><td style="padding:0 24px;"><table[^>]*aria-hidden="true" style="border-top:1px solid #36383a;">.*?</table></td></tr>\n', s, re.S)
    assert m, name
    s = s.replace(m[0], "", 1)
    font = re.search(r'<h1[^>]*font-family:([^;]+);', s)[1]
    row = (f'{MARK}<tr><td class="g" style="padding:2px 44px 14px;">' + confetti(["#73d3f1", "#339fee", "#f9f8f6", "#41d2b3", "#00b7dd"])
           + greeting(font, "#f9f8f6", "#73d3f1", "#73d3f1", "#41d2b3", "letter-spacing:-0.3px;") + "</td></tr>\n")
    i = s.index('<tr><td class="g" style="padding:18px 44px;">')
    return s[:i] + row + s[i:]

def dm(s, name):
    m = re.search(r'<p aria-hidden="true" style="margin:0 0 22px;text-align:center;.*?</p>', s, re.S)
    assert m, name
    s = s.replace(m[0], "", 1)
    old = '<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:16px 40px 8px;">'
    return once(s, old, strip("#330000", "14px 32px 18px", ["#FF3D47", "#ffffff", "#e8a7aa", "#D52B1E"],
                greeting("'FS Albert',Calibri,Helvetica,Arial,sans-serif", "#ffffff", "#ff8a90", "#FF3D47", "#e8a7aa")) + old.replace("padding:16px", "padding:28px"), name)

def cr(s, name):
    old = '<tr><td bgcolor="#0d3b2c" class="g" style="background-color:#0d3b2c;border-top:4px solid #a6e22e;padding:36px 34px 30px;">'
    return once(s, old, strip("#a6e22e", "12px 32px 16px", ["#0d3b2c", "#ffffff", "#1c7a4a"],
                greeting("'Helvetica Neue',Helvetica,Arial,sans-serif", "#0d3b2c", "#0d3b2c", "#0d3b2c", "#0d3b2c", "letter-spacing:-0.3px;"))
                + old.replace("border-top:4px solid #a6e22e;", ""), name)

FILES = {"afm/2026-12-xmas02/ctr/afm-xmas02-player.html": afm, "afm/2026-12-xmas02/ctr/afm-xmas02-control.html": afm,
         "dm/2026-12-xmas02/ctr/dm-xmas02-video.html": dm, "dm/2026-12-xmas02/ctr/dm-xmas02-control.html": dm,
         "cr/2026-12-email02/ctr/email02-c-light-ctr.html": cr}

def words(s):
    s = re.sub(r"(?s)<style.*?</style>|<!--.*?-->|<p class=\"ny\".*?</p>|<p aria-hidden.*?</p>", "", s)
    return re.sub(r"\s|&nbsp;", "", re.sub(r"<[^>]+>", "", s))

for f, fn in FILES.items():
    p = ROOT / f
    s = p.read_text()
    if MARK in s:
        print("already done", f); continue
    n = fn(s, f)
    assert words(n) == words(s), f
    assert re.findall(r'href="([^"]+)"', n) == re.findall(r'href="([^"]+)"', s), f
    p.write_text(n)
    print("ok", f, len(s), "->", len(n))
