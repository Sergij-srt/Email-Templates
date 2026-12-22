"""AFM Christmas v3: same copy as v2, colours and type taken from the live CSS variables of afmcreatorstudio.com (22 Dec 2026).
--background #010202  --foreground #f9f8f6  --muted-foreground #a1a5a9  --shape-2 #0e1011  --cta/--accent-ice #73d3f1
--cta-foreground #030304  --accent #00b7dd  --accent-blue #339fee  --accent-teal #2bb3b9  --accent-mint #41d2b3  --radius 28px
Type: Inter Tight 700, letter-spacing -0.035em, one light italic word per headline; monospace uppercase labels; pill buttons."""
BG, FG, MUT, CARD = "#010202", "#f9f8f6", "#a1a5a9", "#0e1011"
ICE, INK, CY, BLUE, TEAL, MINT, LINE = "#73d3f1", "#030304", "#00b7dd", "#339fee", "#2bb3b9", "#41d2b3", "#1b1d1f"
F = "'Inter Tight',Inter,Arial,Helvetica,sans-serif"; MONO = "Menlo,Consolas,'Courier New',monospace"

def build(logo, doc, mailto, name):
    A = "info@mail.afmcreatorstudio.com"; U = "utm_source=ghl&amp;utm_medium=email&amp;utm_campaign=2026-12-afm-xmas01-v3"
    t = lambda size, lh, c, w=400, x="": f"font-family:{F};font-size:{size}px;line-height:{lh}px;color:{c};font-weight:{w};mso-line-height-rule:exactly;{x}"
    mono = lambda c: f"font-family:{MONO};font-size:11px;line-height:18px;color:{c};letter-spacing:2px;text-transform:uppercase;"
    p = lambda s: f'<p style="margin:0 0 18px;{t(17, 28, "#d5d5d4")}">{s}</p>'
    light = lambda s: f'<span style="font-weight:300;font-style:italic;">{s}</span>'
    label = lambda s, c=BLUE: f'<p style="margin:0 0 14px;{mono(c)}">&mdash;&mdash;&nbsp; {s}</p>'
    def lights():
        cs = [ICE, BLUE, FG, MINT, CY]
        td = "".join(f'<td align="center"><div style="width:1px;height:{8 + (i % 3) * 7}px;line-height:1px;font-size:1px;background-color:#36383a;margin:0 auto;">&nbsp;</div>'
                     f'<div style="width:10px;height:14px;line-height:14px;font-size:1px;border-radius:6px 6px 8px 8px;background-color:{cs[i % 5]};box-shadow:0 0 14px {cs[i % 5]};margin:0 auto;">&nbsp;</div></td>' for i in range(11))
        return f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" aria-hidden="true" style="border-top:1px solid #36383a;"><tr valign="top">{td}</tr></table>'
    def pill(href, s, solid=True):
        st = f"background-color:{ICE};" if solid else "border:1px solid #4a4c4e;"
        return (f'<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tr><td {"bgcolor=" + chr(34) + ICE + chr(34) if solid else ""} style="{st}border-radius:999px;">'
                f'<a href="{href}" style="display:inline-block;padding:{15 if solid else 11}px {26 if solid else 20}px;{t(13, 18, INK if solid else FG, 600, "letter-spacing:0.6px;text-transform:uppercase;")}text-decoration:none;" class="pill">{s.replace(" ", "&nbsp;") if not solid else s}&nbsp;&nbsp;&rarr;</a></td></tr></table>')
    def shot(n, s):
        return (f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" bgcolor="{CARD}" style="background-color:{CARD};border:1px solid {LINE};border-radius:28px;margin:0 0 14px;"><tr><td style="padding:26px 26px 24px;">'
                f'<p style="margin:0 0 18px;{t(21, 29, FG, 600, "letter-spacing:-0.4px;")}">{s}</p>{pill(mailto(A, f"My pick: opening {n}"), f"Reply with your pick: opening {n}", False)}</td></tr></table>')
    s = lambda pad: f'class="g" style="padding:{pad} 44px;"'
    glow = f"background-color:{BG};background-image:linear-gradient(180deg,rgba(1,2,2,0) 45%,{BG} 100%),linear-gradient(90deg,{BG} 0%,#04202b 38%,#0a3346 58%,#071a2b 78%,{BG} 100%);"
    inner = f"""
<tr><td bgcolor="{BG}" style="{glow}">
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
<tr><td style="padding:0 24px;">{lights()}</td></tr>
<tr><td {s("26px")}><a href="https://afmcreatorstudio.com/?{U}&amp;utm_content=v3-logo" style="text-decoration:none;color:{FG};"><img src="{logo}" width="26" height="26" alt="AFM" style="display:inline-block;vertical-align:middle;border:0;width:26px;height:26px;"><span style="{mono(FG)}vertical-align:middle;">&nbsp;&nbsp;AFM <span style="color:#5a7ea3;">&mdash;&mdash;</span> Creator Studio</span></a></td></tr>
<tr><td {s("18px")}>{label("Three predictions for AI video in 2027 &middot; 1 of 3", ICE)}
<h1 class="h1" style="margin:0 0 20px;{t(46, 48, FG, 700, "letter-spacing:-1.6px;")}">{light("Who")} gift-wraps one muddy trainer?</h1></td></tr></table></td></tr>
<tr><td {s("22px")}>{p(name)}{p("Imagine you&rsquo;re making a Christmas advert for a running brand. Which opening shot would make you stop scrolling?")}
{shot(1, "A runner reaches the top of a hill just as the sun comes up.")}{shot(2, "Or a six-year-old tries to gift-wrap one of her dad&rsquo;s muddy red trainers.")}
<div style="height:12px;line-height:12px;font-size:12px;">&nbsp;</div>{p("On Christmas morning, Dad unwraps his own shoe. Inside, he finds a handwritten note.")}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tr><td align="center" style="padding:8px 0 28px;"><table role="presentation" border="0" cellspacing="0" cellpadding="0" bgcolor="{ICE}" style="background-color:{ICE};border-radius:28px;"><tr>
<td width="44" align="center" style="width:44px;padding-left:12px;"><div aria-hidden="true" style="width:14px;height:14px;line-height:14px;font-size:1px;border-radius:7px;background-color:{BG};">&nbsp;</div></td>
<td style="padding:24px 34px 24px 8px;{t(27, 34, INK, 300, "font-style:italic;letter-spacing:-0.6px;")}">&ldquo;Can I come too?&rdquo;</td></tr></table></td></tr></table>
{p("She&rsquo;s already waiting by the front door in a tiny pair of matching red trainers.")}
<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" aria-hidden="true"><tr><td style="border-top:1px solid {LINE};font-size:1px;">&nbsp;</td><td width="90" align="center" style="{t(17, 22, ICE)}">&#10022;&nbsp;&#10052;&#65038;&nbsp;&#10022;</td><td style="border-top:1px solid {LINE};font-size:1px;">&nbsp;</td></tr></table>
<p style="margin:18px 0 22px;{t(26, 33, FG, 700, "letter-spacing:-0.8px;")}">{light("In 2027,")} we expect more brands to use AI video to test several openings in each market before committing their media budgets.</p>
{p(f'In the <a href="https://www.iab.com/news/business-outcomes-are-just-the-beginning/" style="color:{ICE};">IAB&rsquo;s 2026 survey</a>, 70% of buyers spending at least $50 million a year on advertising already used generative AI to enhance video ads. Across adopters of all sizes, buyers expected to make or edit <a href="https://s3.amazonaws.com/media.mediapost.com/uploads/2026_IAB_Digital_Video_Ad_Spend_and_Strategy_Full_Report.pdf#page=31" style="color:{ICE};">43% of their digital video ads</a> with AI in 2027, up from 33% in 2026.')}
{p("At AFM Creator Studio, our filmmakers work with your marketers to generate both openings and keep the rest of the film identical. We&rsquo;d randomly split the audience in each market and see which version keeps more people watching until Dad reads the note.")}
<div style="height:6px;line-height:6px;font-size:6px;">&nbsp;</div>{pill(f"https://afmcreatorstudio.com/?c=reel&amp;{U}&amp;utm_content=v3-reel#showreel", "Watch AFM showreel")}
<div style="height:30px;line-height:30px;font-size:30px;">&nbsp;</div>{p("Thank you for being part of our year. We wish you a very Merry Christmas and plenty of time with the people who&rsquo;d love to come along.")}
<p style="margin:0 0 18px;{t(17, 28, FG, 600)}">The AFM Creator Studio team<br><a href="https://afmcreatorstudio.com/?{U}&amp;utm_content=v3-site" style="color:{ICE};font-weight:400;">afmcreatorstudio.com</a></p>
{p("P.S. In our next email, you&rsquo;ll find out how far they get.")}</td></tr>
<tr><td {s("22px")}><p style="margin:0;border-top:1px solid {LINE};padding-top:18px;{t(12, 19, MUT)}">AFM Creator Studio, Unit 201, Second Floor, Metroline House, 118-122 College Road, Harrow, Middlesex, HA1 1BQ, United Kingdom. This is an advertisement from AFM Creator Studio. You are receiving it as a business contact of AFM Creator Studio. Reply to this email to opt out, or <a href="{{{{email.unsubscribe_link}}}}" style="color:{FG};">unsubscribe from marketing emails</a>. <a href="https://afmcreatorstudio.com/privacy" style="color:{MUT};">Privacy</a></p></td></tr>"""
    h = doc("Who gift-wraps one muddy trainer?", "How big brands will use AI video to decide where to spend their media budgets.", BG, inner)
    h = h.replace("</style>", "@media (max-width:480px){.pill{font-size:11px!important;padding-left:16px!important;padding-right:16px!important;letter-spacing:0.3px!important}}</style>", 1)
    return h.replace("<style>", '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,400;0,600;0,700;1,300&amp;display=swap" rel="stylesheet">\n<style>', 1).replace("font-size:30px!important;line-height:37px!important", "font-size:38px!important;line-height:41px!important")
