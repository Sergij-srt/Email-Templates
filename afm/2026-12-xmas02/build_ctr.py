"""Click-rate versions of AFM email 2 (30 Dec 2026), built from layout A (dark). Text untouched; the only label is the existing "Watch AFM showreel".
  player  a video-player card under the headline (no image)
The "24 videos" card links to the AI series page."""
from pathlib import Path
H = Path(__file__).parent
F = "font-family:'Inter Tight',Inter,Arial,Helvetica,sans-serif;"
U = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-afm-xmas02&amp;utm_content="
src = (H / "afm-xmas02-a.html").read_text()
def reel(v): return f"https://afmcreatorstudio.com/?c=reel&amp;{U}{v}-hero#showreel"
def player(v): return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#0a3346" style="background-color:#0a3346;background-image:linear-gradient(135deg,#0e1011 0%,#0a3346 55%,#339fee 130%);border:1px solid #1f4a5e;border-radius:28px;margin:20px 0 4px;"><tr><td align="center" style="padding:0;"><a href="{reel(v)}" style="display:block;padding:34px 20px 28px;text-decoration:none;color:#f9f8f6;">'
    f'<span style="display:inline-block;width:72px;height:72px;border-radius:36px;background-color:#73d3f1;color:#030304;font-family:\'Segoe UI Symbol\',\'Apple Symbols\',Arial,sans-serif;font-size:26px;line-height:72px;text-align:center;">&#9654;&#65038;</span><br>'
    f'<span style="display:inline-block;padding-top:16px;{F}font-size:18px;line-height:24px;font-weight:600;color:#f9f8f6;">Watch AFM showreel&nbsp;&nbsp;&rarr;</span></a></td></tr></table>')
CARD = "Three episodes across four markets in two formats give your team 24 videos to deliver."
for v, f in (("player", player),):
    k = "a" + v
    h = src.replace("utm_content=a-", f"utm_content={k}-")
    i = h.index("</h1>") + 5
    h = h[:i] + f(k) + h[i:]
    assert h.count(CARD) == 1
    h = h.replace(CARD, f'<a href="https://afmcreatorstudio.com/ai-series-and-films?{U}{k}-card" style="color:#030304;text-decoration:none;">{CARD}&nbsp;&rarr;</a>')
    (H / "ctr" / f"afm-xmas02-{v}.html").write_text(h); print(v, len(h.encode()))
