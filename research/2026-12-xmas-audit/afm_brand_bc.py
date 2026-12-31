"""AFM Christmas v3, variants B and C (23 Dec 2026). Same copy as A (`afm_brand.py`), same site palette, different layouts:
  B  light editorial: dark hero with the lights, then an off-white page, the two shots side by side, black pill button. Headline = Danilo's subject B.
  C  plain letter: white page, small logo, no headline or cards, text link to the showreel."""
from afm_brand import BG, FG, ICE, INK, CY, BLUE, MINT, F, MONO
PAPER, BODY, SOFT, HAIR = "#f9f8f6", "#26292b", "#55595d", "#dcdbd8"
A1 = "https://www.iab.com/news/business-outcomes-are-just-the-beginning/"
A2 = "https://s3.amazonaws.com/media.mediapost.com/uploads/2026_IAB_Digital_Video_Ad_Spend_and_Strategy_Full_Report.pdf#page=31"
PRE = "How big brands will use AI video to decide where to spend their media budgets."
HEAD = "Which Christmas ad would you keep watching?"

def t(size, lh, c, w=400, x=""):
    return f"font-family:{F};font-size:{size}px;line-height:{lh}px;color:{c};font-weight:{w};mso-line-height-rule:exactly;{x}"
def url(v, el, path="", frag=""):
    return f"https://afmcreatorstudio.com/{path}{'&amp;' if path else '?'}utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-afm-xmas01-v3&amp;utm_content=v3{v}-{el}{frag}"
def link(href, s): return f'<a href="{href}" style="color:{INK};text-decoration:underline;text-decoration-color:{BLUE};">{s}</a>'
def p(s, x=""): return f'<p style="margin:0 0 18px;{t(17, 28, BODY, 400, x)}">{s}</p>'
IAB = (f'In the {link(A1, "IAB&rsquo;s 2026 survey")}, 70% of buyers spending at least $50 million a year on advertising already used generative AI to enhance video ads. '
       f'Across adopters of all sizes, buyers expected to make or edit {link(A2, "43% of their digital video ads")} with AI in 2027, up from 33% in 2026.')
AFM = "At AFM Creator Studio, our filmmakers work with your marketers to generate both openings and keep the rest of the film identical. We&rsquo;d randomly split the audience in each market and see which version keeps more people watching until Dad reads the note."
EXPECT = "we expect more brands to use AI video to test several openings in each market before committing their media budgets."
Q = "Imagine you&rsquo;re making a Christmas advert for a running brand. Which opening shot would make you stop scrolling?"
S1 = "A runner reaches the top of a hill just as the sun comes up."
S2 = "Or a six-year-old tries to gift-wrap one of her dad&rsquo;s muddy red trainers."
DAD = "On Christmas morning, Dad unwraps his own shoe. Inside, he finds a handwritten note."
NOTE = "&ldquo;Can I come too?&rdquo;"
SHE = "She&rsquo;s already waiting by the front door in a tiny pair of matching red trainers."
THANKS = "Thank you for being part of our year. We wish you a very Merry Christmas and plenty of time with the people who&rsquo;d love to come along."
PS = "P.S. In our next email, you&rsquo;ll find out how far they get."
def footer(c, l):
    return (f'<p style="margin:0;{t(12, 19, c)}">AFM Creator Studio, Unit 201, Second Floor, Metroline House, 118-122 College Road, Harrow, Middlesex, HA1 1BQ, United Kingdom. '
            f'This is an advertisement from AFM Creator Studio. You are receiving it as a business contact of AFM Creator Studio. Reply to this email to opt out, or '
            f'<a href="{{{{email.unsubscribe_link}}}}" style="color:{l};">unsubscribe from marketing emails</a>. <a href="https://afmcreatorstudio.com/privacy" style="color:{c};">Privacy</a></p>')
def sign(v): return f'<p style="margin:0 0 18px;{t(17, 28, INK, 600)}">The AFM Creator Studio team<br><a href="{url(v, "site")}" style="color:{INK};font-weight:400;">afmcreatorstudio.com</a></p>'
def fonts(h, stack=True):
    h = h.replace("<style>", '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,400;0,600;0,700;1,300&amp;display=swap" rel="stylesheet">\n<style>', 1)
    h = h.replace("font-size:30px!important;line-height:37px!important", "font-size:36px!important;line-height:40px!important")
    if not stack: return h.replace(".h1{font-size:36px!important;line-height:40px!important}", "", 1)
    return h.replace("</style>", "@media (max-width:480px){.half{display:block!important;width:100%!important;box-sizing:border-box!important}.gap{display:none!important}.two{margin-top:12px!important}}</style>", 1)

def lights():
    cs = [ICE, BLUE, FG, MINT, CY]
    td = "".join(f'<td align="center"><div style="width:1px;height:{8 + (i % 3) * 7}px;line-height:1px;font-size:1px;background-color:#36383a;margin:0 auto;">&nbsp;</div>'
                 f'<div style="width:10px;height:14px;line-height:14px;font-size:1px;border-radius:6px 6px 8px 8px;background-color:{cs[i % 5]};margin:0 auto;">&nbsp;</div></td>' for i in range(11))
    return f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" aria-hidden="true" style="border-top:1px solid #36383a;"><tr valign="top">{td}</tr></table>'

def build_b(logo, doc, name):
    mono = lambda c: f"font-family:{MONO};font-size:11px;line-height:18px;color:{c};letter-spacing:2px;text-transform:uppercase;"
    w = f'bgcolor="{PAPER}" class="g" style="background-color:{PAPER};padding:%s 44px;"'
    def shot(s, cls=""):
        return (f'<td class="half" width="49%" valign="top" style="width:49%;"><table{cls} role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="#ffffff" style="background-color:#ffffff;border:1px solid {HAIR};border-top:4px solid {ICE};border-radius:0 0 20px 20px;">'
                f'<tr><td style="padding:20px 20px 22px;{t(19, 27, INK, 600, "letter-spacing:-0.3px;")}">{s}</td></tr></table></td>')
    inner = f"""
<tr><td bgcolor="{BG}" style="background-color:{BG};background-image:linear-gradient(120deg,{BG} 0%,#04202b 55%,#0a3346 100%);border-radius:28px 28px 0 0;">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
<tr><td style="padding:0 34px;">{lights()}</td></tr>
<tr><td class="g" style="padding:24px 44px 0;"><a href="{url('b', 'logo')}" style="text-decoration:none;color:{FG};"><img src="{logo}" width="26" height="26" alt="AFM" style="display:inline-block;vertical-align:middle;border:0;width:26px;height:26px;"><span style="{mono(FG)}vertical-align:middle;">&nbsp;&nbsp;AFM <span style="color:#5a7ea3;">&mdash;&mdash;</span> Creator Studio</span></a></td></tr>
<tr><td class="g" style="padding:34px 44px 38px;"><p style="margin:0 0 14px;{mono(ICE)}">Three predictions for AI video in 2027 &middot; 1 of 3</p>
<h1 class="h1" style="margin:0;{t(42, 46, FG, 700, "letter-spacing:-1.4px;")}">{HEAD.replace("Which", '<span style="font-weight:300;font-style:italic;">Which</span>', 1)}</h1></td></tr></table></td></tr>
<tr><td {w % "34px"}>{p(name)}{p(Q)}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr>{shot(S1)}<td class="gap" width="2%" style="width:2%;font-size:1px;">&nbsp;</td>{shot(S2, ' class="two"')}</tr></table>
<div style="height:26px;line-height:26px;font-size:26px;">&nbsp;</div>{p(DAD)}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td align="center" style="padding:6px 0 26px;{t(32, 40, INK, 300, "font-style:italic;letter-spacing:-0.8px;")}"><span style="{t(16, 22, BLUE)}" aria-hidden="true">&#10052;&#65038;</span><br>{NOTE}</td></tr></table>
{p(SHE)}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td style="border-left:4px solid {ICE};padding:2px 0 2px 20px;{t(23, 31, INK, 700, "letter-spacing:-0.5px;")}">In 2027, {EXPECT}</td></tr></table>
<div style="height:22px;line-height:22px;font-size:22px;">&nbsp;</div>{p(IAB)}{p(AFM)}
<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:6px 0 30px;"><tr><td bgcolor="{INK}" style="background-color:{INK};border-radius:999px;"><a href="{url('b', 'reel', '?c=reel', '#showreel')}" style="display:inline-block;padding:16px 28px;{t(15, 20, FG, 600)}text-decoration:none;">Watch AFM showreel&nbsp;&nbsp;<span style="color:{ICE};">&rarr;</span></a></td></tr></table>
{p(THANKS)}{sign('b')}{p(PS).replace("margin:0 0 18px", "margin:0", 1)}</td></tr>
<tr><td bgcolor="{BG}" class="g" style="background-color:{BG};border-radius:0 0 28px 28px;padding:24px 44px 28px;">{footer("#a1a5a9", FG)}</td></tr>"""
    return fonts(doc(HEAD, PRE, "#e9e8e5", inner))

def build_c(logo, doc, name):
    w = 'bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:%s 44px;"'
    inner = f"""
<tr><td bgcolor="{ICE}" style="background-color:{ICE};height:5px;line-height:5px;font-size:5px;">&nbsp;</td></tr>
<tr><td {w % "28px"}>
<table role="presentation" border="0" cellspacing="0" cellpadding="0" style="margin:0 0 28px;"><tr><td width="40" height="40" align="center" valign="middle" bgcolor="{BG}" style="background-color:{BG};border-radius:12px;width:40px;height:40px;"><a href="{url('c', 'logo')}" style="text-decoration:none;color:{FG};"><img src="{logo}" width="22" height="22" alt="AFM" style="display:block;margin:0 auto;border:0;width:22px;height:22px;"></a></td>
<td valign="middle" style="padding-left:12px;{t(15, 20, INK, 600)}">AFM Creator Studio</td></tr></table>
{p(name)}{p(Q)}{p(S1)}{p(S2)}{p(DAD)}{p(NOTE, "font-style:italic;")}{p(SHE)}{p(f"<b>In 2027, {EXPECT}</b>")}{p(IAB)}{p(AFM)}
{p(f'<a href="{url("c", "reel", "?c=reel", "#showreel")}" style="color:{INK};font-weight:600;text-decoration:underline;text-decoration-color:{BLUE};">Watch AFM showreel &rarr;</a>')}
{p(THANKS)}{sign('c')}{p(PS)}<p aria-hidden="true" style="margin:0;{t(16, 22, BLUE)}">&#10022;&nbsp;&#10052;&#65038;&nbsp;&#10022;</p></td></tr>
<tr><td bgcolor="#ffffff" class="g" style="background-color:#ffffff;padding:0 44px 32px;"><div style="border-top:1px solid {HAIR};height:18px;line-height:18px;font-size:1px;">&nbsp;</div>{footer(SOFT, INK)}</td></tr>"""
    return fonts(doc("Who gift-wraps one muddy trainer?", PRE, PAPER, inner), stack=False)
