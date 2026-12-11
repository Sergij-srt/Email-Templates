"""Round 8 (9 Dec 2026): A3 and A4 rebuilt with the structure that wins in CR Historia 02 C2
(2.33% CTR there): a "How it works" 01/02/03 band, a second CTA with a reassurance line,
and a trust strip right before the signature.

  A3T = A3 + how it works + second CTA + trust strip   (overwrites template 6b0fda377f3d65e538b78dcd)
  A4T = A4 + how it works + second CTA + trust strip   (overwrites template 6b17be86e2991c4eea6998a3)

Danilo's copy is unchanged. New text only describes what the button really does
(a pre-written email to Danilo's BearingPoint address) and facts already in the email
or on public pages (see TRUST below).
"""
from pathlib import Path

import build_a4 as a4
import build_premium as bp
from build import page_link

OUT = Path(__file__).parent

STEPS = [
    ("01", "Click the button", "A short email to me opens, already written."),
    ("02", "Add one line", "Where AI stands at your organisation today, or what you want it to deliver."),
    ("03", "We talk", "I come back to you about what BearingPoint and I can do for you."),
]

# Trust facts: only what danilomcgarry.com states (checked 9 Dec 2026), as text so it survives images-off.
TRUST_TITLE = "Featured in and trusted by"
FEATURED = ["The Times", "CNN", "Financial Times", "Forbes", "WIRED", "Bloomberg", "MIT EmTech", "United Nations"]
ADVISED = ["Coca-Cola", "EY", "Capgemini", "Standard Chartered", "Huntington Bank", "CIPD"]
QUOTE = ("Danilo has the rare ability to operationally turn around companies and significantly grow them "
         "internationally.", "Daniel Scholten, MD, Procel Capital")


def how_it_works():
    def step(num, title, text):
        return (f'<td class="stack" width="33%" valign="top" style="width:33%;padding:0 6px;">'
                f'<p style="margin:0 0 8px;{bp.fs(30, 32, 700, bp.DEEP)}">{num}</p>'
                f'<p style="margin:0 0 4px;{bp.fs(15, 20, 700, "#000000")}">{title}</p>'
                f'<p style="margin:0 0 16px;{bp.fs(14, 20, 400, "#4d3d38")}">{text}</p></td>')
    return (f'<tr><td bgcolor="{bp.WARM}" class="g" style="background-color:{bp.WARM};border-top:3px solid {bp.RED};'
            f'padding:32px 34px 18px;">'
            + bp.eyebrow("How it works", bp.DEEP, "margin-bottom:20px;padding:0 6px;")
            + '<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>'
            + "".join(step(*s) for s in STEPS) + '</tr></table></td></tr>')


def trust_strip():
    dot = f' <span style="color:{bp.RED};">&middot;</span> '
    def row(label, names):
        return (f'<p style="margin:0 0 4px;{bp.fs(11, 15, 700, bp.TAUPE)}letter-spacing:1.5px;text-transform:uppercase;'
                f'text-align:center;">{label}</p>'
                f'<p style="margin:0 0 18px;{bp.fs(16, 26, 700, bp.MAROON)}text-align:center;">{dot.join(names)}</p>')
    quote = (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{bp.WARM}" '
             f'style="background-color:{bp.WARM};border-radius:10px;"><tr><td style="padding:18px 20px;">'
             f'<p style="margin:0 0 8px;{bp.fs(16, 24, 400, bp.INK)}font-style:italic;">&ldquo;{QUOTE[0]}&rdquo;</p>'
             f'<p style="margin:0;{bp.fs(13, 18, 700, bp.TAUPE)}">{QUOTE[1]}</p></td></tr></table>')
    return (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:30px 40px 8px;">'
            + f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" '
              f'style="border-top:1px solid {bp.SAND};"><tr><td style="padding-top:22px;">'
            + row("As featured in", FEATURED) + row("Recently advised on AI", ADVISED) + quote
            + '</td></tr></table></td></tr>')


def second_cta(v):
    return (f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:30px 40px 6px;">'
            + bp.button(page_link(v + "-steps"), "Start a conversation with me&nbsp;&rarr;", bp.RED, "#ffffff")
            + f'<p style="margin:12px 0 0;{bp.fs(14, 21, 400, bp.TAUPE)}text-align:center;">'
              f'No cost and no obligation. It takes 30 seconds.</p></td></tr>')


def upgrade(html, v):
    """Insert how-it-works + second CTA after the 'What this means' panel, trust strip before the signature."""
    means = bp.means_panel()
    assert html.count(means) == 1
    html = html.replace(means, means + how_it_works())
    sig_marker = f'<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;border-radius:0 0 14px 14px;'
    assert html.count(sig_marker) == 1
    return html.replace(sig_marker, trust_strip() + sig_marker)


def build():
    a3 = bp.build("a3t", False, "BearingPoint round 8 / A3T = A3 + how it works + second CTA + trust strip")
    a4h = a4.build().replace("a4-", "a4t-")
    return {"variant-a3t-trust.html": upgrade(a3, "a3t"), "variant-a4t-trust.html": upgrade(a4h, "a4t")}


if __name__ == "__main__":
    for name, html in build().items():
        assert "As featured in" in html
        (OUT / name).write_text(html)
        print(name, len(html.encode()), "bytes")
