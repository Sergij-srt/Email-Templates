"""Round 9 (10 Dec 2026): click-rate push.

Diagnosis: open rate is fine (31-37%) but click-to-open is ~3% against a B2B/consulting
benchmark of ~11%. Every main button asks for a high-commitment action (write an email to
Danilo). Clicks go up when the main click is low-commitment and gives the reader something.

  A6  (A4 slot, template 6b17be86e2991c4eea6998a3): A4T with a value-first CTA.
      The free guide "How to Scale Your AI Program" (danilomcgarry.com/free-guide, via trigger
      link 4wNLS2dI30s0NVDCz6ue -> tag eng:clicked-guide, +3 score) is the main button above the
      fold, repeated in the join block and the P.S. "Talk to me" stays as the second option.
  A3G (A3 slot, template 6b0fda377f3d65e538b78dcd): A3T plus a guide link under the hero button
      and in the P.S.

Guide wording only uses what the guide page states (title, 20 years, over $2B in enterprise value).
"""
from pathlib import Path

import build_a4 as a4
import build_a5 as a5
import build_premium as bp
from build import page_link, press

OUT = Path(__file__).parent
GUIDE = "{{trigger_link.4wNLS2dI30s0NVDCz6ue}}"
GUIDE_NAME = "How to Scale Your AI Program"


def guide_link(label, color, size=16, center=False, extra=""):
    align = "text-align:center;" if center else ""
    return (f'<p style="margin:0;{bp.fs(size, 24, 700, color)}{align}{extra}">'
            f'<a href="{GUIDE}" target="_blank" style="color:{color};text-decoration:underline;">{label}</a></p>')


def hero_panel_a6():
    link = (f'<a href="{press("a6-intro")}" target="_blank" style="color:#ffffff;text-decoration:underline;">'
            f'strategic partnership with BearingPoint</a>')
    card = (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" '
            f'style="margin:0 0 22px;border-left:3px solid {bp.RED};"><tr><td style="padding:2px 0 2px 16px;">'
            + bp.eyebrow("Free guide", bp.PINK, "margin-bottom:6px;")
            + f'<p style="margin:0 0 6px;{bp.fs(22, 28, 700, "#ffffff")}">{GUIDE_NAME}</p>'
            + f'<p style="margin:0;{bp.fs(16, 24, 400, bp.SOFT)}">To mark the partnership, I&rsquo;m sharing the methods '
              f'from 20 years of AI transformation work that created over $2B in enterprise value.</p>'
            + '</td></tr></table>')
    return (f'<tr><td bgcolor="{bp.MAROON}" class="g" style="background-color:{bp.MAROON};padding:32px 40px 28px;">'
            + bp.eyebrow("Partnership announcement", bp.PINK)
            + f'<h1 class="h1" style="margin:0 0 14px;{bp.fs(36, 42, 700, "#ffffff")}letter-spacing:-0.5px;">'
              f'<span style="color:#ffffff;">It&rsquo;s time to make AI pay.</span></h1>'
            + f'<p style="margin:0 0 22px;{bp.fs(18, 27, 400, bp.SOFT)}">Today, I&rsquo;m officially announcing my {link} '
              f'as their Global Ambassador.</p>'
            + card
            + bp.button(GUIDE, "Get the free guide&nbsp;&rarr;", bp.RED, "#ffffff", size=18)
            + f'<p style="margin:12px 0 0;{bp.fs(13, 19, 400, "#c9aaa6")}text-align:center;">Free. No call, no obligation.</p>'
            + f'<p style="margin:16px 0 0;{bp.fs(15, 22, 700, "#ffffff")}text-align:center;">'
              f'<a href="{page_link("a6-early")}" target="_blank" style="color:#ffffff;text-decoration:underline;">'
              f'or talk to me about AI at your organisation&nbsp;&rarr;</a></p>'
            + '</td></tr>')


def build_a6():
    html = a4.build().replace("a4-", "a6-")
    old_hero = a4.hero_panel().replace("a4-", "a6-")
    assert html.count(old_hero) == 1
    html = html.replace(old_hero, hero_panel_a6())
    # join block: the outline button becomes the guide
    old_btn = bp.button(press("a6-button"), "Read the official announcement", "#ffffff", bp.MAROON,
                        border=bp.MAROON, height=52, size=16)
    assert html.count(old_btn) == 1
    html = html.replace(old_btn, bp.button(GUIDE, f"Get the free guide: {GUIDE_NAME}", "#ffffff", bp.MAROON,
                                           border=bp.MAROON, height=52, size=16))
    # P.S.: the guide first, the 1/2/3 reply second
    start = html.index("<strong>P.S.</strong>")
    end = html.index("</p>", start)
    html = (html[:start] + f'<strong>P.S.</strong> <a href="{GUIDE}" target="_blank" style="color:{bp.DEEP};'
            f'text-decoration:underline;font-weight:700;">Get my free guide, {GUIDE_NAME}&nbsp;&rarr;</a> '
            f'Or tell me which of the three priorities matters most to you in 2027: just reply with 1, 2 or 3.'
            + html[end:])
    return a5.upgrade(html, "a6")


def build_a3g():
    html = a5.build()["variant-a3t-trust.html"].replace("a3t-", "a3g-")
    note = 'Opens a short pre-written email to me. 30 seconds.</p>'
    i = html.index(note) + len(note)
    html = (html[:i] + guide_link(f"or get my free guide, {GUIDE_NAME}&nbsp;&rarr;", "#ffffff", 15, True,
                                  "margin-top:14px;") + html[i:])
    old_ps = "Just reply with 1, 2 or 3."
    assert html.count(old_ps) == 1
    html = html.replace(old_ps, old_ps + f' Or <a href="{GUIDE}" target="_blank" style="color:{bp.DEEP};'
                                         f'text-decoration:underline;font-weight:700;">get my free guide, '
                                         f'{GUIDE_NAME}&nbsp;&rarr;</a>')
    return html


if __name__ == "__main__":
    for name, html in {"variant-a6-guide.html": build_a6(), "variant-a3g-guide.html": build_a3g()}.items():
        assert html.count(GUIDE) >= 2 and "a4-" not in html and "a3t-" not in html, name
        (OUT / name).write_text(html)
        print(name, len(html.encode()), "bytes, guide links:", html.count(GUIDE))
