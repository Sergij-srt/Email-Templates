"""Certified Renewables - Email 02 of 06 "Would your freezer stay on in a power cut?" C layout of the series (see ../2026-12-email01).
Body copy is Danilo's document word for word. Words outside it are UI only: hero label, the two option boxes, button, tick row, trust marks."""
import importlib.util
from pathlib import Path
OUT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("e01", OUT.parent / "2026-12-email01" / "build.py")
e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
fs, FOREST, GREEN, LIME, INK, MUTED, CREAM, TEL, PHONE = e.fs, e.FOREST, e.GREEN, e.LIME, e.INK, e.MUTED, e.CREAM, e.TEL, e.PHONE
SUBJECT = "Would your freezer stay on in a power cut?"
e.PREVIEW = "Even a fully charged battery can leave your kitchen without power."
e.UTM = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_email02_backup_power"
CTA = "Request a free backup consultation&nbsp;&rarr;"
p = lambda s: f'<p style="margin:0 0 16px;">{s}</p>\n'

def box(n, title, text):
    return (f'<td class="stack" width="50%" valign="top" style="width:50%;padding:0 6px 12px;"><table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="background-color:#ffffff;border-radius:10px;border-top:4px solid {LIME};">'
            f'<tr><td style="padding:18px 18px 16px;"><p style="margin:0 0 6px;{fs(12, 16, 800, GREEN)}letter-spacing:1.5px;text-transform:uppercase;">Backup option {n}</p>'
            f'<p style="margin:0 0 6px;{fs(19, 24, 800, FOREST)}">{title}</p><p style="margin:0;{fs(14, 20, 400, MUTED)}">{text}</p></td></tr></table></td>')

def build():
    v = e.V("c")
    white = 'bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:%s;"'
    return (e.head(SUBJECT, "C premium light").replace("CRS Email 01 /", "CRS Email 02 /").replace("width:100%!important;padding:0!important}", "width:100%!important;box-sizing:border-box!important;padding:0 0 10px!important}") + e.header(v) + f"""
<tr><td bgcolor="{FOREST}" class="g" style="background-color:{FOREST};border-top:4px solid {LIME};padding:36px 34px 30px;">
<div style="padding:0 6px;">
{e.eyebrow('Your free backup consultation', LIME, 'margin-bottom:12px;')}
<h1 class="h1" style="margin:0 0 14px;{fs(34, 40, 800, '#ffffff')}letter-spacing:-0.5px;">{SUBJECT}</h1>
<p style="margin:0 0 22px;{fs(17, 26, 400, '#d3e3d9')}">{e.PREVIEW}</p>
</div>
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>{box(1, "Selected circuits", "Automatic backup for the lights and sockets you choose.")}{box(2, "The whole house", "Automatic backup for your whole home.")}</tr></table>
<div style="padding:10px 6px 0;">
{v.button('hero_button', CTA, LIME, FOREST)}
<p style="margin:14px 0 0;{fs(13, 19, 400, '#9fbcae')}text-align:center;">&#10003; Free &nbsp;&nbsp; &#10003; No obligation &nbsp;&nbsp; &#10003; No salespeople</p>
</div></td></tr>
<tr><td {white % "36px 40px 8px"}><div style="{fs(17, 27, 400, INK)}">
{p(e.GREETING)}{p("It&rsquo;s 7 pm. Your battery app says 80%. The street lights go out.")}{p("Your freezer could switch off too. Having solar panels and a charged battery doesn&rsquo;t guarantee backup power.")}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CREAM}" style="background-color:{CREAM};border-radius:12px;border-left:4px solid {LIME};margin:0 0 20px;"><tr><td style="padding:20px 22px;{fs(17, 27, 400, INK)}">Check your paperwork for &ldquo;emergency power supply&rdquo; (EPS) or &ldquo;backup gateway&rdquo;. Ask your installer, <b>&ldquo;Which lights and sockets will still work automatically?&rdquo;</b></td></tr></table>
{p("Our electricians can set up automatic backup for selected circuits or the whole house. How long it lasts depends on the charge left, what you switch on and whether your panels keep generating during the cut.")}{p("A Buckinghamshire customer told Which? about the frequent power cuts at home. Ben included a gateway in the design, and our team fitted the panels, battery and gateway in two days.")}{p("Certified Renewables is an authorised installer for Tesla Powerwall, Sigenergy and Fox ESS. We can check whether your system can be upgraded. If your roof isn&rsquo;t suitable for solar, we can fit a backup battery that charges from the grid.")}{p("<b>Tell us the three things you&rsquo;d want to keep running.</b> We&rsquo;ll explain what it would take to power them.")}{p(f'<a href="{TEL}" style="color:{GREEN};font-weight:700;text-decoration:underline;">Call {PHONE}</a> or {v.link("inline", "request a free backup consultation")}.')}</div></td></tr>
<tr><td {white % "8px 40px 10px"}>
{v.button('main_button', CTA, GREEN, '#ffffff')}
</td></tr>
<tr><td align="center" {white % "26px 40px 8px"}>{e.trust_text()}</td></tr>
""" + e.signature() + e.footer(v) + e.TAIL)

if __name__ == "__main__":
    h = build(); (OUT / "email02-c-light.html").write_text(h); print(len(h.encode()), h.count("<img"), h.count("utm_content"))
