"""Click-rate versions of AFM email 2 (30 Dec 2026), built from layout A (dark). Text untouched; the only label is the existing "Watch AFM showreel".
  player  showreel still with a play button under the headline, and one character in three scenes lower down
          (both frames are from the showreel on afmcreatorstudio.com; no third-party brand marks)
The "24 videos" card links to the AI series page."""
from pathlib import Path
H = Path(__file__).parent
F = "font-family:'Inter Tight',Inter,Arial,Helvetica,sans-serif;"
U = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-afm-xmas02&amp;utm_content="
src = (H / "afm-xmas02-a.html").read_text()
def reel(v): return f"https://afmcreatorstudio.com/?c=reel&amp;{U}{v}-hero#showreel"
IMG = "https://files.leadconnectorhq.com/file/"
def player(v): return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:20px 0 4px;"><tr><td style="padding:0;"><a href="{reel(v)}" style="display:block;text-decoration:none;"><img src="{IMG}6b34f13d4ed56b20dc09c55e/afm-showreel-leap-1040.jpg" width="512" height="288" alt="Play the AFM showreel: a man leaps across a sunlit garden" style="display:block;width:100%;max-width:512px;height:auto;border:0;border-radius:20px 20px 0 0;color:#f9f8f6;{F}font-size:15px;line-height:22px;"></a></td></tr>'
    f'<tr><td align="center" bgcolor="#73d3f1" style="background-color:#73d3f1;border-radius:0 0 20px 20px;"><a href="{reel(v)}" style="display:block;padding:17px 20px;text-decoration:none;color:#030304;{F}font-size:17px;line-height:22px;font-weight:600;">Watch AFM showreel&nbsp;&nbsp;&rarr;</a></td></tr></table>')
# the same character in three showreel scenes, right under the sentence about keeping characters consistent
def strip(v): return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:6px 0 24px;"><tr><td style="padding:0;"><a href="https://afmcreatorstudio.com/ai-series-and-films?{U}{v}-series" style="display:block;text-decoration:none;"><img src="{IMG}6b34f13d06c124fb821d20fd/afm-same-character-1024.jpg" width="512" height="210" alt="One AI-made character in three different scenes from the AFM showreel" style="display:block;width:100%;max-width:512px;height:auto;border:0;border-radius:14px;color:#f9f8f6;{F}font-size:15px;line-height:22px;"></a></td></tr></table>')
SHADE = "even that shade of red consistent.</p>"
CARD = "Three episodes across four markets in two formats give your team 24 videos to deliver."
for v, f in (("player", player),):
    k = "a" + v
    h = src.replace("utm_content=a-", f"utm_content={k}-")
    i = h.index("</h1>") + 5
    h = h[:i] + f(k) + h[i:]
    assert h.count(CARD) == 1
    h = h.replace(CARD, f'<a href="https://afmcreatorstudio.com/ai-series-and-films?{U}{k}-card" style="color:#030304;text-decoration:none;">{CARD}&nbsp;&rarr;</a>')
    assert h.count(SHADE) == 1
    h = h.replace(SHADE, SHADE + strip(k))
    (H / "ctr" / f"afm-xmas02-{v}.html").write_text(h); print(v, len(h.encode()))
