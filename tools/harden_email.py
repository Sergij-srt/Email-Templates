"""Technical pass for live email templates: python3 tools/harden_email.py FILE...  Copy and link addresses stay as they are.
- drops the template's own hidden preheader: the GHL workflow step adds one, so mails carried two
- drops external font stylesheets and Outlook <font> wrappers
- gives buttons without a VML version Outlook padding (mso-padding-alt), images a height, tables inline Outlook resets
- adds Outlook DPI settings and colour-scheme meta where missing"""
import re, sys, html
from pathlib import Path

HEIGHTS = {"aimcgarry-logo": 37, "cr-logo-800": 59, "dm-mo-gawdat-cover": 293}
OFFICE = "<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:AllowPNG/><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->"

def visible(s):
    s = re.sub(r'<div aria-hidden="true" style="display:none.*?</div>', "", s, flags=re.S)
    s = re.sub(r"<!--.*?-->|<style.*?</style>", "", s, flags=re.S)
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", s)))

def links(s): return re.findall(r'href="((?!https://fonts)[^"]+)"', s)

def harden(s):
    s = re.sub(r'<div aria-hidden="true" style="display:none.*?</div>\n?', "", s, count=1, flags=re.S)
    s = re.sub(r'<link href="https://fonts\.googleapis[^>]*>\n?', "", s)
    s = re.sub(r'<!--\[if mso\]><font color="[^"]*"><!\[endif\]-->|<!--\[if mso\]></font><!\[endif\]-->', "", s)
    s = re.sub(r";;\s*", ";", s)
    s = s.replace("text-transform:uppercase;margin-bottom:12px;", "text-transform:uppercase;").replace("color:inherit;text-decoration:none;\">Auto", "color:#5b6b63;text-decoration:none;\">Auto")
    if "xmlns:o=" not in s:
        s = s.replace('<html lang="en-GB">', '<html lang="en-GB" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">', 1)
    if "color-scheme" not in s:
        s = s.replace("<title>", '<meta name="color-scheme" content="light dark"><meta name="supported-color-schemes" content="light dark">\n<title>', 1)
    if "OfficeDocumentSettings" not in s:
        s = s.replace("</title>", "</title>\n" + OFFICE, 1)
    s = s.replace('width="600" align="center"><tr><td><![endif]', 'width="600" align="center" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]')
    def button(m):
        return m[0] if "mso-padding-alt" in m[0] else f'{m[1]}mso-padding-alt:{m[4]};{m[2]}{m[3]}{m[4]}'
    s = re.sub(r'(<td[^>]*bgcolor="[^"]+" style=")([^"]*border-radius:[^"]*">)(<a [^>]*style="display:(?:inline-)?block;padding:)([^;]+)', button, s)
    def image(m):
        t = m[0]
        if " height=" not in t:
            for k, v in HEIGHTS.items():
                if k in t: t = re.sub(r'( width="\d+")', rf'\1 height="{v}"', t, count=1)
        return t if "-ms-interpolation-mode" in t else t.replace('style="', 'style="-ms-interpolation-mode:bicubic;', 1)
    s = re.sub(r"<img[^>]+>", image, s)
    return s

if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = Path(f); a = p.read_text(); b = harden(a)
        assert visible(a) == visible(b), f"text changed: {f}"
        assert links(a) == links(b), f"links changed: {f}"
        assert harden(b) == b, f"not stable: {f}"
        p.write_text(b)
        print(f, len(a.encode()), "->", len(b.encode()), "| buttons", b.count("mso-padding-alt"), "| img without height", len([t for t in re.findall(r"<img[^>]+>", b) if " height=" not in t]))
