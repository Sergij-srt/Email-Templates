"""Click-rate versions of DM email 2 (30 Dec 2026), built from layout B. Danilo's text is untouched; only links and button labels are added.
  video  YouTube cover and red button under the headline, plus a button in every conversation card"""
from pathlib import Path
H = Path(__file__).parent
F = "font-family:'FS Albert',Calibri,Helvetica,Arial,sans-serif;"
MO = "https://www.youtube.com/watch?v=l1j9KPwZibo"
def pill(u, s, size=15, pad="11px 20px", m="14px 0 0"):
    return (f'<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:{m};"><tr><td bgcolor="#D52B1E" style="background-color:#D52B1E;border-radius:8px;">'
            f'<a href="{u}" target="_blank" style="display:inline-block;padding:{pad};color:#ffffff;{F}font-size:{size}px;line-height:20px;font-weight:700;text-decoration:none;">{s}</a></td></tr></table>')
def hero(img):
    pic = f'<a href="{MO}" target="_blank" style="text-decoration:none;"><img src="https://files.leadconnectorhq.com/file/6b34f04bc2705b5540b71d41/dm-mo-gawdat-cover-1040.jpg" width="520" alt="Danilo McGarry and Mo Gawdat: Happiness and the future of humanity" style="display:block;width:100%;max-width:520px;height:auto;border:0;border-radius:10px 10px 0 0;"></a>' if img else ""
    r = "0 0 10px 10px" if img else "10px"
    return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:0 0 26px;">{"<tr><td>" + pic + "</td></tr>" if img else ""}'
            f'<tr><td align="center" bgcolor="#D52B1E" style="background-color:#D52B1E;border-radius:{r};"><a href="{MO}" target="_blank" style="display:block;padding:17px 14px;color:#ffffff;{F}font-size:17px;line-height:22px;font-weight:700;text-decoration:none;">Watch my conversation with Mo Gawdat&nbsp;&rarr;</a></td></tr></table>')
src = (H / "dm-xmas02-b.html").read_text()
end = src.index("</h1>") + 5
for v in ("video",):
    h = src[:end].replace("margin:0 0 26px", "margin:0 0 20px") + hero(v == "video") + src[end:]
    for u in (MO, "https://www.youtube.com/watch?v=7vBce2wQGAE", "https://www.youtube.com/watch?v=6ssjPUW0ErA"):
        i = h.index('aria-hidden="true" tabindex="-1"', h.index(u, h.index("achieving") - 1500 if u == MO else 0)); j = h.index("</p>", i) + 4
        h = h[:j] + pill(u, "Watch the conversation&nbsp;&rarr;") + h[j:]
    (H / "ctr" / f"dm-xmas02-{v}.html").write_text(h); print(v, len(h.encode()))
