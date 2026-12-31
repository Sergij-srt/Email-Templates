"""Round 4 (8 Dec 2026): A4 = A3 premium, tuned for click-through.

Round 3 result (7 Dec, delivered since 11:00 UTC): A3 2.08% CTR vs D 1.06%, B2 1.36%, C3 1.14%.
A3 wins, the in-email picker (C3) does not help. A4 keeps A3's design and Danilo's copy
verbatim and only changes where and how often the reader can click:

  1. CTA above the fold on mobile: the maroon panel (headline + button) comes first and the
     1200px hero image moves below it (in A3 the image pushed the button off the first screen).
  2. A low-commitment second option right under the main button:
     "or read the official announcement" (press release, no email to write).
  3. A mid-email text link after the "15,000+ / 70+" stat band, where interest peaks.
  4. A clickable P.S. (the most-read line after the headline): reply with 1/2/3 OR one click.
  5. Main buttons are personalised when a first name exists: "{Name}, let's talk ...".
"""
from pathlib import Path

import build_premium as bp
from build import P_CLOSE, P_OPEN, P_WHY, page_link, press

OUT = Path(__file__).parent
V = "a4"


def text_link(href, label, color=bp.DEEP, center=False, extra=""):
    align = "text-align:center;" if center else ""
    return (f'<p style="margin:0 0 18px;{bp.fs(16, 24, 700, color)}{align}{extra}">'
            f'<a href="{href}" target="_blank" style="color:{color};text-decoration:underline;">{label}</a></p>')


def hero_panel():
    link = (f'<a href="{press(V + "-intro")}" target="_blank" style="color:#ffffff;text-decoration:underline;">'
            f'strategic partnership with BearingPoint</a>')
    label = ('{{#if contact.first_name}}<span style="text-transform:capitalize;">{{contact.first_name}}</span>, '
             'let&rsquo;s talk about AI at your organisation{{else}}Talk to me about AI at your organisation{{/if}}&nbsp;&rarr;')
    return (f'<tr><td bgcolor="{bp.MAROON}" class="g" style="background-color:{bp.MAROON};padding:32px 40px 28px;">'
            + bp.eyebrow("Partnership announcement", bp.PINK)
            + f'<h1 class="h1" style="margin:0 0 14px;{bp.fs(36, 42, 700, "#ffffff")}letter-spacing:-0.5px;">'
              f'<span style="color:#ffffff;">It&rsquo;s time to make AI pay.</span></h1>'
            + f'<p style="margin:0 0 24px;{bp.fs(18, 27, 400, bp.SOFT)}">Today, I&rsquo;m officially announcing my {link} '
              f'as their Global Ambassador.</p>'
            + bp.button(page_link(V + "-early"), label, bp.RED, "#ffffff", size=17)
            + f'<p style="margin:12px 0 0;{bp.fs(13, 19, 400, "#c9aaa6")}text-align:center;">'
              f'Opens a short pre-written email to me. 30 seconds.</p>'
            + f'<p style="margin:14px 0 0;{bp.fs(15, 22, 700, "#ffffff")}text-align:center;">'
              f'<a href="{press(V + "-read-hero")}" target="_blank" style="color:#ffffff;text-decoration:underline;">'
              f'or read the official announcement&nbsp;&rarr;</a></p>'
            + '</td></tr>')


def hero_image():
    return (f'<tr><td style="padding:0;font-size:0;line-height:0;" bgcolor="{bp.WARM}">'
            f'<a href="{press(V + "-image")}" target="_blank" style="text-decoration:none;display:block;">'
            f'<img src="{bp.IMG}" width="600" alt="BearingPoint partners with global AI and transformation leader Danilo McGarry. '
            f'Together, we help organizations close the gap between AI investment and business value." '
            f'style="display:block;width:100%;max-width:600px;height:auto;border:0;background-color:{bp.SAND};{bp.fs(15, 22)}"></a></td></tr>')


def join_block():
    label = ('{{#if contact.first_name}}<span style="text-transform:capitalize;">{{contact.first_name}}</span>, '
             'start a conversation with me{{else}}Start a conversation with me{{/if}}&nbsp;&rarr;')
    html = bp.join_block(V)
    return html.replace("Start a conversation with me&nbsp;&rarr;", label, 2)


def signature_block():
    close = "".join(bp.para(x) for x in P_CLOSE)
    ps = bp.para('<strong>P.S.</strong> Which of the three priorities matters most to your business in 2027? '
                 'Just reply with 1, 2 or 3, or '
                 f'<a href="{page_link(V + "-ps")}" target="_blank" style="color:{bp.DEEP};text-decoration:underline;'
                 f'font-weight:700;">tell me in one click&nbsp;&rarr;</a>', "margin:22px 0 0;")
    html = bp.signature_block()
    start = html.rindex('<p ', 0, html.index('<strong>P.S.</strong>'))
    end = html.index('</p>', start) + 4
    return html[:start] + ps + html[end:]


def build():
    base = bp.build(V, False, "BearingPoint round 4 / A4 = A3 + CTA above the fold, soft second CTA, "
                              "mid-email link, clickable P.S., personalised buttons")
    # 1. panel first, image second
    base = base.replace(bp.hero(V), hero_panel() + hero_image())
    # 3. mid-email text link straight after the stat band
    mid = (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:14px 40px 0;">'
           + text_link(press(V + "-read-mid"), "Read the official BearingPoint announcement&nbsp;&rarr;", center=True,
                       extra="margin:0;")
           + '</td></tr>')
    base = base.replace(bp.stat_band(), bp.stat_band() + mid)
    # 5. personalised buttons, 4. clickable P.S.
    base = base.replace(bp.join_block(V), join_block())
    base = base.replace(bp.signature_block(), signature_block())
    return base


if __name__ == "__main__":
    html = build()
    assert "a4-read-hero" in html and "a4-read-mid" in html and "a4-ps" in html and "{{else}}" in html
    (OUT / "variant-a4-click.html").write_text(html)
    print("variant-a4-click.html", len(html.encode()), "bytes")
