"""Click-rate version of CRS Email 02 (30 Dec 2026). Text untouched: both option boxes and "Tell us the three things" now open the same form. They reuse c_hero_button and c_inline because GHL left links with new utm_content values untracked."""
from pathlib import Path
H = Path(__file__).parent
FORM = "https://certifiedrenewables.com/contact-renewable-energy-solutions-uk?utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=crs_email02_backup_power&amp;utm_content="
h = (H / "email02-c-light.html").read_text()
def link(old, el, style, arrow=""):
    global h
    assert h.count(old) == 1, (old, h.count(old))
    h = h.replace(old, f'<a href="{FORM}{el}" style="{style}">{old}{arrow}</a>')
link("Selected circuits", "c_hero_button", "color:#0d3b2c;text-decoration:none;", '&nbsp;<span style="color:#1c7a4a;">&rarr;</span>')
link("The whole house", "c_hero_button", "color:#0d3b2c;text-decoration:none;", '&nbsp;<span style="color:#1c7a4a;">&rarr;</span>')
link("Automatic backup for the lights and sockets you choose.", "c_hero_button", "color:inherit;text-decoration:none;")
link("Automatic backup for your whole home.", "c_hero_button", "color:inherit;text-decoration:none;")
link("Tell us the three things you&rsquo;d want to keep running.", "c_inline", "color:#1c7a4a;text-decoration:underline;")
(H / "ctr" / "email02-c-light-ctr.html").write_text(h); print(len(h.encode()))
