"""Assemble the RWAFEM static pages (brand guidelines v1.0) from shared parts.
Output is plain HTML in ../rwafem-site — no build step needed to host it."""
import pathlib

OUT = pathlib.Path("/home/claude/rwafem-site")
NAV = [("index.html", "Home"), ("about.html", "About"), ("programs.html", "Interventions"), ("resources.html", "Resources"), ("gallery.html", "Gallery")]
EMAIL = "rwandafem@gmail.com"
IG = "https://www.instagram.com/rwandafeminists/"
X = "https://x.com/RwandaFeminist"
ADDRESS = "Hosted by Afro Ark, 7 KG 147 St, Kigali"

def ph(t):
    return t

# Brand element shapes: Origin (rooted), Collective, Voice (vocal), Momentum (in motion)
SYMBOLS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="t-rooted" viewBox="0 0 100 100">
    <rect width="100" height="100" fill="#FFD400"/>
    <path fill="#E88C39" fill-rule="evenodd" d="M32.21,97.27 27.68,97.05 25.90,96.40 24.21,95.24 22.86,93.72 21.83,91.82 20.98,87.50 21.79,80.34 28.57,57.84 29.49,52.27 29.32,47.95 28.41,45.00 26.24,42.05 23.87,40.08 14.98,35.14 12.05,33.12 9.08,30.23 6.69,26.36 5.83,24.09 5.40,22.05 5.05,15.45 5.55,7.27 7.04,0.00 8.87,0.00 7.65,5.23 6.84,10.23 6.53,15.57 6.83,20.68 7.62,23.98 8.59,26.25 10.92,29.65 13.85,32.26 16.78,34.17 23.99,38.09 26.80,40.11 28.82,42.27 30.66,46.02 31.24,50.80 30.56,57.05 28.73,63.98 24.58,76.59 23.67,79.89 22.75,84.77 22.91,89.43 23.81,91.93 25.56,94.07 28.27,95.47 31.76,95.76 34.80,95.22 38.97,93.30 42.00,91.01 45.50,87.33 51.26,79.09 54.33,75.23 57.66,72.57 60.14,71.42 63.40,70.94 67.34,71.70 70.83,73.56 81.64,81.32 86.15,83.65 89.41,84.79 92.57,85.06 95.16,84.69 97.15,83.41 99.32,80.92 99.89,80.59 99.89,83.50 97.07,85.67 95.38,86.50 94.03,86.83 89.75,86.65 86.18,85.57 81.71,83.41 77.65,80.80 70.50,75.45 67.68,73.79 64.41,72.72 61.82,72.78 58.45,74.15 55.67,76.48 53.38,79.14 46.51,88.79 44.08,91.48 41.86,93.41 38.97,95.34 36.82,96.39 34.35,97.08 32.21,97.27Z M39.41,83.65 37.61,83.50 36.10,82.27 35.11,80.34 34.86,76.93 35.12,70.23 38.48,54.09 38.59,48.30 38.37,45.34 36.57,40.68 34.01,36.84 21.68,24.32 19.03,20.88 17.30,17.95 15.52,13.41 14.66,9.32 14.39,5.80 14.47,0.00 16.31,0.00 16.19,5.00 16.52,10.11 17.52,13.98 19.34,18.07 20.95,20.58 23.65,23.98 33.00,33.21 35.97,36.59 38.51,40.68 39.57,43.18 40.48,47.27 40.47,52.16 39.77,55.34 39.53,58.18 38.90,60.11 38.65,62.39 37.95,64.55 37.75,66.70 37.08,68.86 36.36,75.68 36.43,77.50 37.02,80.34 37.84,81.61 38.63,81.99 39.53,81.79 41.10,80.80 42.57,79.32 44.79,76.25 50.34,66.59 53.22,63.52 54.39,62.58 57.77,60.79 61.15,59.91 64.19,59.82 68.24,60.71 72.41,62.66 76.35,65.64 84.57,74.09 86.49,75.49 87.73,75.94 90.20,75.82 92.22,74.66 94.85,72.27 99.20,66.93 99.89,66.50 99.89,69.42 99.21,69.85 95.05,74.56 93.02,76.26 90.99,77.45 89.64,77.87 87.95,77.89 85.92,77.18 83.67,75.64 75.60,67.39 72.52,64.82 70.83,63.81 68.81,62.80 65.54,61.80 60.25,61.86 56.31,63.51 53.27,65.78 50.68,69.21 46.70,76.48 44.73,79.43 41.67,82.58 39.41,83.65Z M91.55,61.93 85.36,61.55 82.21,60.53 79.04,58.86 76.80,57.21 73.95,54.32 68.13,46.93 66.22,45.61 64.64,45.23 63.40,45.22 61.37,45.74 58.00,48.29 53.72,52.27 50.79,54.28 48.09,55.35 47.07,55.26 46.28,54.71 44.98,52.73 44.87,47.73 45.01,45.00 45.71,41.93 45.88,38.52 46.61,35.91 46.73,32.39 47.31,28.30 47.26,25.68 46.51,20.85 44.73,16.82 42.80,13.98 31.44,2.61 29.84,0.80 29.50,0.00 31.75,0.00 32.14,0.80 34.36,3.18 41.89,10.34 45.61,14.88 47.61,18.75 48.60,22.05 48.77,27.27 48.59,34.20 47.87,36.82 47.67,40.45 46.90,43.75 46.75,50.45 46.91,52.50 47.18,53.13 48.82,53.30 50.79,52.25 55.18,48.76 58.67,45.46 61.49,43.70 62.73,43.41 65.77,43.49 68.10,44.66 70.05,46.46 75.52,53.52 77.14,55.24 80.18,57.54 82.27,58.64 84.80,59.59 89.19,60.43 91.44,60.47 95.95,59.48 99.89,57.28 99.89,59.49 95.38,61.52 91.55,61.93Z M91.22,49.34 87.16,48.92 84.46,47.55 81.19,44.90 76.24,39.70 74.10,38.39 71.73,38.24 66.33,39.84 63.40,39.93 60.59,38.91 58.56,36.99 57.54,35.11 56.59,30.57 56.58,24.77 57.10,15.80 56.49,6.82 54.31,0.00 56.18,0.00 57.48,3.64 57.76,5.68 58.42,7.84 58.54,32.05 58.75,33.18 60.02,36.09 61.04,37.10 63.06,37.97 67.00,37.90 72.52,36.43 73.65,36.53 75.68,37.22 78.04,39.09 84.12,45.20 86.70,46.82 89.64,47.88 91.44,47.87 94.48,46.82 99.89,43.50 99.89,45.72 94.37,48.79 91.22,49.34Z M98.54,40.80 96.40,40.72 93.47,39.57 90.97,37.84 85.25,33.07 82.09,31.21 79.17,30.19 76.91,29.86 73.54,28.91 71.51,27.85 70.50,26.93 70.00,25.91 69.87,24.32 70.06,21.36 70.84,18.64 70.74,11.48 68.79,6.82 67.12,4.17 64.48,0.80 64.14,0.00 66.37,0.00 69.80,5.11 71.81,9.20 72.71,12.50 72.86,14.89 72.71,18.07 71.40,24.09 71.50,25.00 72.03,25.91 73.54,27.00 76.07,27.84 81.52,29.09 84.01,30.20 86.94,32.12 92.81,37.05 95.50,38.60 96.73,38.87 99.89,38.82 99.89,40.58 98.54,40.80Z M99.89,35.22 98.38,34.20 95.66,31.02 89.64,21.56 87.61,18.90 81.32,13.07 79.32,10.68 77.24,6.48 76.34,3.30 76.07,0.00 77.66,0.00 78.49,4.55 79.39,7.16 80.92,9.89 83.13,12.39 87.82,16.59 90.09,19.20 96.73,29.52 98.92,32.27 99.89,32.92 99.89,35.22Z M99.89,18.78 99.27,18.30 97.09,14.89 91.33,7.23 89.05,3.30 87.83,0.00 89.73,0.00 90.82,2.84 93.02,6.62 99.21,14.84 99.89,15.35 99.89,18.78Z"/>
  </symbol>
  <symbol id="t-collective" viewBox="0 0 100 100">
    <g fill="#FF2E2E"><circle cx="25" cy="25" r="24.5"/><circle cx="75" cy="25" r="24.5"/><circle cx="25" cy="75" r="24.5"/><circle cx="75" cy="75" r="24.5"/></g>
  </symbol>
  <symbol id="t-vocal" viewBox="0 0 100 100">
    <g fill="#1ED760"><path d="M0 0 A50 50 0 0 1 0 100 Z"/><path d="M50 0 A50 50 0 0 1 50 100 Z"/></g>
  </symbol>
  <symbol id="t-motion" viewBox="0 0 100 100">
    <rect width="100" height="100" fill="#7B3FE4"/>
    <g fill="none" stroke="#1ED760" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">
      <path d="M26 74 L72 28"/><path d="M38 28 H72 V62"/>
    </g>
  </symbol>
</svg>'''

def tile(name, label=None):
    a = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return f'<svg viewBox="0 0 100 100"{a}><use href="#t-{name}"/></svg>'

TILE_ROW = "".join(tile(n) for n in ["rooted", "collective", "vocal", "motion"])

def header(active):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{n}</a></li>' for h, n in NAV)
    items += '<li><a class="lang-switch" href="__LANGSWITCH__" lang="__ALTLANG__" hreflang="__ALTLANG__">__ALTNAME__</a></li>'
    items += f'<li><a class="btn btn--primary" href="join.html"{" aria-current=\"page\"" if active == "join.html" else ""}>Join Rwafem</a></li>'
    return f'''<header class="site-header">
  <nav class="nav container" aria-label="Main">
    <a class="logo" href="index.html" aria-label="Rwafem, Rwanda Feminist Forum, home">
      <span class="tiles" style="--t:24px">{TILE_ROW}</span>
      <span class="logo-text"><strong>Rwafem</strong><span>Rwanda Feminist Forum</span></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links">Menu</button>
    <ul class="nav-links" id="nav-links">{items}</ul>
  </nav>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-logo"><span class="tiles">{TILE_ROW}</span><div class="wordmark">Rwanda Feminist Forum</div></div>
        <p class="footer-tagline">Feminism is a practice.<br>Liberation is collective.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="about.html">About &amp; charter</a></li>
          <li><a href="programs.html">Interventions &amp; campaigns</a></li>
          <li><a href="resources.html">Resources</a></li>
          <li><a href="join.html">Join &amp; contact</a></li>
          <li><a href="images-and-data.html">Images &amp; data</a></li>
        </ul>
      </div>
      <div>
        <h4>Get involved</h4>
        <ul>
          <li><a href="join.html#apply">Become a member</a></li>
          <li><a href="join.html#partner">Partner with us</a></li>
          <li><a href="programs.html#healing">Healing spaces</a></li>
          <li><a href="resources.html">Read our policy papers</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{IG}">Instagram: @rwandafeminists</a></li>
          <li><a href="{X}">X: @RwandaFeminist</a></li>
          <li>{ADDRESS}</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span id="year">2026</span> Rwafem — Rwanda Feminist Forum</span>
      <span>Rooted. Collective. Vocal. In Motion.</span>
    </div>
  </div>
</footer>
<script src="js/main.js"></script>'''

def page(fname, title, desc, body):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' fill='%237B3FE4'/%3E%3Cpath d='M26 74 L72 28 M38 28 H72 V62' fill='none' stroke='%231ED760' stroke-width='11' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/Anton-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
<link rel="alternate" hreflang="en" href="https://rwandafeministforum.org/{fname}">
<link rel="alternate" hreflang="rw" href="https://rwandafeministforum.org/rw/{fname}">
</head>
<body>
{SYMBOLS}
{header(fname)}
<main>
{body}
</main>
{FOOTER}
</body>
</html>
'''
    html = html.replace("__LANGSWITCH__", "rw/" + fname).replace("__ALTLANG__", "rw").replace("__ALTNAME__", "Kinyarwanda")
    (OUT / fname).write_text(html, encoding="utf-8")

def page_hero(eyebrow, title, lead):
    return f'''<section class="page-hero">
  <div class="container page-hero-grid">
    <div><span class="eyebrow">{eyebrow}</span><h1>{title}</h1><p class="lead">{lead}</p></div>
    <span class="tiles">{TILE_ROW}</span>
  </div>
</section>'''

BAND = '<div class="band" aria-hidden="true"><div class="band-track">' + \
       "".join(f"<span>{w}</span>" for w in ["Rooted.", "Collective.", "Vocal.", "In Motion."] * 4) + "</div></div>"

CREDIT = "Photo © Rwafem"
def img(src, alt, caption=None, cls=""):
    text = f"{caption} · {CREDIT}" if caption and caption != CREDIT else CREDIT
    cap = f'<figcaption>{text}</figcaption>'
    return f'<figure class="pic {cls}"><img src="images/{src}" alt="{alt}" loading="lazy">{cap}</figure>'

GBV_ALT = "Staged photograph: a woman with a bandaged head, her mouth covered and her body held by many hands"
GBV_CREDIT = CREDIT

def photo(hint, cls=""):
    return f'<div class="photo {cls}"><span>{ph("Photo: " + hint)}</span></div>'

# ------------------------------------------------------------------ HOME
page("index.html", "Rwafem — Rwanda Feminist Forum",
 "Rwafem is a grassroots feminist collective holding space for rooted, collective and vocal organising toward women's liberation in Rwanda.",
f'''
<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Rwanda Feminist Forum</span>
      <h1>Feminism is a practice. <span class="hl-yellow">Liberation is collective.</span></h1>
      <p class="lead">Rwafem is a grassroots feminist collective holding space for rooted, collective and vocal organising toward women's liberation in Rwanda.</p>
      <div class="btn-row">
        <a class="btn btn--yellow" href="join.html">Join the movement</a>
        <a class="btn btn--ghost" href="about.html">Who we are</a>
      </div>
    </div>
    {img("2-dance.jpg", "Women dancing together with arms raised against the sky", cls="pic--hero")}
  </div>
</section>
{BAND}

<section class="section">
  <div class="container split">
    <div>
      <span class="eyebrow">Who we are</span>
      <h2>A political home, not a project.</h2>
    </div>
    <div>
      <p class="lead" style="max-width:none;color:var(--black)">Rwafem is an informal, diverse and intersectional collective of feminists in Rwanda, working together for equality and justice in all its forms, for all women and girls in all their diversity.</p>
      <p>Since 2020 we have organised as a network of feminists, using human rights-based and gender-transformative approaches. We are not neutral, and we are not here to be decorative.</p>
      <a class="more" href="about.html" style="font-weight:600">Read our story and charter &rarr;</a>
    </div>
  </div>
</section>

<section class="section section--white" style="border-block:2px solid var(--black)">
  <div class="container">
    <span class="eyebrow">How we move</span>
    <h2>Four forces, one movement.</h2>
    <div class="grid grid-4" style="margin-top:2.5rem">
      <article class="card pillar">{tile("rooted")}<h3>Rooted</h3><p>Connected to Rwanda's land, history, memory and local realities. Our politics are decolonial.</p></article>
      <article class="card pillar">{tile("collective")}<h3>Collective</h3><p>Feminism as shared struggle, interdependence and community care. We reject individualism.</p></article>
      <article class="card pillar">{tile("vocal")}<h3>Vocal</h3><p>We speak, name and refuse silence. We hold space for rage, testimony and storytelling.</p></article>
      <article class="card pillar">{tile("motion")}<h3>In Motion</h3><p>Not only a space for conversation, but a space for movement and collective action.</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">What we do</span>
    <h2>Interventions &amp; campaigns</h2>
    <div class="grid grid-3" style="margin-top:2.5rem">
      <article class="card card--purple">
        <span class="tag tag--green">Collective care</span>
        <h3>Quarterly Healing Spaces</h3>
        <p>Trauma-informed spaces where activists rest, reflect and restore together. Care keeps the movement alive.</p>
        <a class="more" href="programs.html#healing">Learn more &rarr;</a>
      </article>
      <article class="card card--yellow">
        <span class="tag">Knowledge</span>
        <h3>Activist Wellbeing Research</h3>
        <p>Member-led research on how responding to gender-based violence affects the wellbeing of feminist activists.</p>
        <a class="more" href="programs.html#research">Learn more &rarr;</a>
      </article>
      <article class="card card--green">
        <span class="tag">Funded by GIZ</span>
        <h3>Turi Kumwe</h3>
        <p>"We are together." Our project with GIZ: the Ntibisanzwe campaign against GBV, policy work on ILO Convention 190 and the GBV law, and healing spaces.</p>
        <a class="more" href="programs.html#turi-kumwe">Learn more &rarr;</a>
      </article>
    </div>
  </div>
</section>

<section class="section section--black">
  <div class="container split" style="align-items:center">
    {img("1-gbv.jpg", GBV_ALT, GBV_CREDIT)}
    <div>
      <span class="eyebrow">Our voice</span>
      <h2>We speak directly and without apology.</h2>
      <p class="lead">We name systems and power. We centre lived experience. We speak as "we" more than "I".</p>
      <p class="lead">Through <strong style="color:var(--offwhite)">Ntibisanzwe</strong>, our campaign against gender-based violence, we refuse to let violence against women be treated as ordinary.</p>
      <div class="btn-row"><a class="btn btn--yellow" href="programs.html#turi-kumwe">About Ntibisanzwe</a></div>
    </div>
  </div>
</section>

<section class="section section--purple">
  <div class="container">
    <span class="eyebrow">Our reach</span>
    <h2 style="max-width:18ch">Feminists organising across Rwanda</h2>
    <div class="stats" style="margin-top:2.5rem">
      <div class="stat"><b>43</b><span>members</span></div>
      <div class="stat"><b>12</b><span>feminist principles</span></div>
      <div class="stat"><b>2020</b><span>organising since</span></div>
      <div class="stat"><b>5</b><span>provinces reached</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div>
      <span class="eyebrow">Latest</span>
      <h2>Knowledge from the movement</h2>
      <a class="btn btn--ghost" href="resources.html" style="margin-top:1rem">All resources</a>
    </div>
    <div>
      <div class="resource" style="grid-template-columns:1fr;border-top:2px solid var(--black)">
        <div><span class="tag tag--purple">Policy</span><h3>Reforming Rwanda's GBV law: our position paper</h3><p>Plus policy briefs on ILO Convention 190 and GBV reintegration guidelines, from the Turi Kumwe project, funded by GIZ.</p></div>
      </div>
      <div class="resource" style="grid-template-columns:1fr">
        <div><span class="tag tag--yellow">Charter</span><h3>The African Feminist Charter</h3><p>In Kinyarwanda, English and French.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="cta-band">
      <div><h2>There is room for you here.</h2><p>Join feminists across Rwanda thinking boldly and acting together.</p></div>
      <a class="btn btn--yellow" href="join.html">Become a member</a>
    </div>
  </div>
</section>
''')

# ------------------------------------------------------------------ ABOUT
page("about.html", "About & Charter — Rwafem",
 "Who Rwafem is, our vision, mission and the feminist principles we stand by.",
f'''
{page_hero("About &amp; charter", "Rooted in Rwanda. Organised together.",
  "Rwafem is an informal, diverse and intersectional collective of feminists in Rwanda, working together for equality and justice in all its forms, for all women and girls in all their diversity.")}

<section class="section">
  <div class="container split" style="align-items:center">
    <div>
      <span class="eyebrow">Who we are</span>
      <h2>A collective, not a project.</h2>
      <p>We use human rights-based and gender-transformative approaches, at every level. Our members are feminists who organise across Rwanda.</p>
      <p>We are hosted by Afro Ark, an NGO that gives us logistical and fiscal sponsorship.</p>
    </div>
    {img("3-sisters.jpg", "Three women with their arms around each other, laughing", "Since 2024, sisterhood is our culture.")}
  </div>
</section>

<section class="section section--black">
  <div class="container">
    <span class="eyebrow">Who we are</span>
    <h2>Clear about what we are, and what we are not.</h2>
    <div class="isnot" style="margin-top:2.5rem">
      <div class="card card--purple"><h4 style="color:var(--yellow)">Rwafem is</h4>
        <ul><li>Political</li><li>Collective</li><li>Intersectional</li><li>Grounded in place</li><li>Movement-oriented</li></ul></div>
      <div class="card card--black not" style="border-color:#333"><h4 style="color:var(--red)">Rwafem is not</h4>
        <ul><li>Corporate</li><li>Neutral</li><li>Sanitised</li><li>Trend-driven</li><li>NGO-branded</li></ul></div>
    </div>
  </div>
</section>





<section class="section section--purple">
  <div class="container grid grid-2">
    <div><span class="eyebrow">Our vision</span><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">A world where girls' and women's rights, gender equity and equality are a living reality for all.</h2></div>
    <div><span class="eyebrow">Our mission</span><p class="lead" style="font-size:1.3rem">To contribute to effective collective feminist organising and voice for gender-transformative action, equality and justice for all girls and women in their diversity in Rwanda.</p></div>
  </div>
</section>

<section class="section" id="charter">
  <div class="container split">
    <div>
      <span class="eyebrow">Our charter</span>
      <h2>12 principles we organise by</h2>
      <p class="lead">Rooted in the Charter of Feminist Principles for African Feminists. Every member signs them.</p>
      <p>Read the full African Feminist Charter:</p>
      <div class="btn-row" style="margin-top:.5rem"><a class="btn btn--primary" href="files/African-Feminist-Charter-Kinyarwanda.pdf">Kinyarwanda</a><a class="btn btn--ghost" href="files/African-Feminist-Charter-English.pdf">English</a><a class="btn btn--ghost" href="files/African-Feminist-Charter-French.pdf">Français</a></div>
      <p style="margin-top:1.5rem;font-weight:600">Listen to the Charter (English):</p>
      <audio class="charter-audio" controls preload="none" src="files/African-Feminist-Charter-Audio-English.mp3">Your browser cannot play this audio. <a href="files/African-Feminist-Charter-Audio-English.mp3">Download the audio</a>.</audio>
      <p style="font-size:.9rem;margin-top:1rem">Also in Portuguese, Arabic, Kiswahili and Wolof from <a href="https://awdf.org/?p=7791" target="_blank" rel="noopener">AWDF</a>.</p>
    </div>
    <ul class="voice">
      <li><b>01</b><span><strong>Women's human rights.</strong> We uphold the universal, indivisible and inalienable human rights of all women and girls.</span></li>
      <li><b>02</b><span><strong>Choice and autonomy.</strong> Every woman and girl decides about her life and body, free from coercion.</span></li>
      <li><b>03</b><span><strong>Learning and growth.</strong> Continuous learning, mentorship and intergenerational feminist leadership.</span></li>
      <li><b>04</b><span><strong>Challenging discriminatory norms.</strong> We question the beliefs and practices that keep women and girls oppressed.</span></li>
      <li><b>05</b><span><strong>Safe spaces and sisterhood.</strong> Spaces where members feel safe, heard, valued and supported.</span></li>
      <li><b>06</b><span><strong>Self-care and collective care.</strong> Care, compassion and wellbeing are feminist practices.</span></li>
      <li><b>07</b><span><strong>Power and privilege.</strong> We use our influence responsibly and amplify marginalised voices.</span></li>
      <li><b>08</b><span><strong>Dismantling patriarchy.</strong> We resist patriarchy, GBV, discrimination and structural inequality.</span></li>
      <li><b>09</b><span><strong>Feminist positionality.</strong> We document, amplify and celebrate feminist voices and histories.</span></li>
      <li><b>10</b><span><strong>Inclusivity and diversity.</strong> Every woman is recognised and included, across intersecting identities.</span></li>
      <li><b>11</b><span><strong>Solidarity and alliance building.</strong> Collective action alongside diverse feminist movements.</span></li>
      <li><b>12</b><span><strong>Openness, transparency and accountability.</strong> Integrity and democratic participation in all we do.</span></li>
    </ul>
  </div>
</section>

<section class="section" id="members">
  <div class="container">
    <span class="eyebrow">Our members</span>
    <h2>The feminists who make Rwafem.</h2>
    <div class="members" id="members-grid"></div>
    <p class="gallery-empty" id="members-empty">Member profiles are coming soon.</p>
    <p style="margin-top:2rem;font-size:.92rem;color:var(--grey)">Every member shown here chose to appear. Members who prefer not to be shown are no less part of Rwafem. To change or remove a profile, write to <a href="mailto:membershiprwafem@gmail.com">membershiprwafem@gmail.com</a>.</p>
  </div>
</section>
<script src="js/members.js"></script>

<section class="section section--black" id="partners">
  <div class="container">
    <span class="eyebrow">Partners</span>
    <h2>We work alongside</h2>
    <div class="logo-grid">
      <div class="logo-tile logo-tile--green"><img src="images/partners/afro-ark.png" alt="Afro Ark" onerror="this.hidden=true;this.nextElementSibling.hidden=false"><span hidden>Afro Ark</span></div>
      <div class="logo-tile logo-tile--yellow"><img src="images/partners/giz.png" alt="GIZ" onerror="this.hidden=true;this.nextElementSibling.hidden=false"><span hidden>GIZ</span></div>
      <div class="logo-tile logo-tile--purple"><img src="images/partners/bold-women-rwanda.png" alt="Bold Women Rwanda" onerror="this.hidden=true;this.nextElementSibling.hidden=false"><span hidden>Bold Women Rwanda</span></div>
      <div class="logo-tile logo-tile--red"><img src="images/partners/kvinna-till-kvinna.png" alt="Kvinna till Kvinna" onerror="this.hidden=true;this.nextElementSibling.hidden=false"><span hidden>Kvinna till Kvinna</span></div>
      <div class="logo-tile logo-tile--yellow"><img src="images/partners/new-times.png" alt="The New Times" onerror="this.hidden=true;this.nextElementSibling.hidden=false"><span hidden>The New Times</span></div>
      <div class="logo-tile logo-tile--green"><img src="images/partners/spectra.png" alt="SPECTRA" onerror="this.hidden=true;this.nextElementSibling.hidden=false"><span hidden>SPECTRA</span></div>
    </div>
  </div>
</section>
''')

# ------------------------------------------------------------------ PROGRAMS
def program(id_, tag, tagcls, cardcls, title, body, points):
    lis = "".join(f"<li>{p}</li>" for p in points)
    return f'''<article class="card {cardcls}" id="{id_}" style="scroll-margin-top:100px">
  <span class="tag {tagcls}">{tag}</span><h3 style="font-size:2rem">{title}</h3><p>{body}</p>
  <ul style="padding-left:1.2rem;margin:0">{lis}</ul>
</article>'''

page("programs.html", "Interventions & Campaigns — Rwafem",
 "Healing spaces, Turi Kumwe, Ntibisanzwe and Rwafem's campaigns for women's liberation in Rwanda.",
f'''
{page_hero("Interventions &amp; campaigns", "Where care, voice and action meet.",
  "What we do is shaped with and by our members, so the movement stays strong, informed and well.")}

<section class="section">
  <div class="container grid grid-2">
    {program("healing", "Collective care", "tag--green", "card--purple", "Quarterly Healing Spaces",
      "Members and the women we organise with gather in structured, trauma-informed spaces built on feminist principles. We rest, reflect and restore together, because burnout is not the price of activism. Run under Turi Kumwe, funded by GIZ.",
      ["Confidential and consent-based", "Referral pathways to further support", "For members and the communities we work with"])}
    {program("research", "Knowledge", "tag--red", "card--yellow", "Activist Wellbeing Research",
      "Through member facilitation groups, we document how responding to gender-based violence affects the mental health and wellbeing of feminist activists, and what support we need.",
      ["Participatory, member-led process", "Findings shape how we care for each other"])}
  </div>
</section>

<section class="section section--black" id="turi-kumwe" style="scroll-margin-top:80px">
  <div class="container split" style="align-items:center">
    {img("1-gbv.jpg", GBV_ALT, GBV_CREDIT)}
    <div>
      <span class="eyebrow">Turi Kumwe · funded by GIZ</span>
      <h2>Turi Kumwe: we are together.</h2>
      <p class="lead">Turi Kumwe is our project with our partner GIZ. Through it, we fight gender-based violence on three fronts.</p>
      <div class="grid" style="margin-top:1.5rem">
        <div class="card card--red"><h3>Ntibisanzwe</h3><p>Our campaign against GBV: violence against women must never be treated as ordinary.</p></div>
        <div class="card card--yellow"><h3>Policy papers</h3><p>We wrote a position paper on reforming Rwanda's GBV law, and policy briefs on ILO Convention 190 and the GBV reintegration guidelines. <a href="resources.html" style="color:var(--black);font-weight:600">Download them in Resources</a>.</p></div>
        <div class="card card--purple"><h3>Healing spaces</h3><p>Collective care for members and the communities we work with. <a href="#healing" style="color:var(--white);font-weight:600">See above</a>.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--black" id="campaigns" style="scroll-margin-top:80px">
  <div class="container split">
    <div>
      <span class="eyebrow">Campaigns</span>
      <h2>We refuse silence.</h2>
      <p class="lead">We mobilise around key moments in the feminist calendar, and we respond when women's rights are under threat.</p>
    </div>
    <div class="timeline">
      <div class="timeline-item"><b class="hl-red">Ntibisanzwe</b><p>Our campaign against gender-based violence, under Turi Kumwe.</p></div>
      <div class="timeline-item"><b class="hl-yellow">8 March</b><p>International Women's Day</p></div>
      <div class="timeline-item"><b class="hl-red">25 Nov – 10 Dec</b><p>16 Days of Activism against gender-based violence</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <div><h2>Build with us.</h2><p>We welcome partners who share our principles and our politics.</p></div>
      <a class="btn btn--yellow" href="join.html#partner">Partner with us</a>
    </div>
  </div>
</section>
''')

# ------------------------------------------------------------------ RESOURCES
def res(type_, tagcls, label, title, desc, link=None, linklabel="Download"):
    label_ = label
    return f'''<div class="resource" data-type="{type_}">
  <div><span class="tag {tagcls}">{label}</span><h3>{title}</h3><p>{desc}</p></div>
  {f'<a class="btn btn--ghost" href="{link}">{linklabel}</a>' if link else '<span class="tag" style="background:#dcdcd3;color:#000">Coming soon</span>'}
</div>'''

page("resources.html", "Resources — Rwafem",
 "Policy papers, the African Feminist Charter and membership forms from Rwafem.",
f'''
{page_hero("Resources", "Knowledge from the movement.",
  "Policy papers and the African Feminist Charter, for feminists in Rwanda. Free to read, share and use.")}

<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Filter resources">
      <button class="filter" data-filter="all" aria-pressed="true">All</button>
      <button class="filter" data-filter="policy" aria-pressed="false">Policy</button>
      <button class="filter" data-filter="charter" aria-pressed="false">Charter</button>
      <button class="filter" data-filter="toolkit" aria-pressed="false">Membership</button>
    </div>
    <div style="border-top:2px solid var(--black)">
    {res("policy", "tag--purple", "Position paper", "Reforming Law N°59/2008 on preventing and punishing gender-based violence",
         "Our position on the proposed draft bill. Turi Kumwe project, with GIZ.", "files/Rwafem-Position-Paper-GBV-Law-Reform.pdf", "Download PDF")}
    {res("policy", "tag--purple", "Policy brief", "Revising the guidelines for community reintegration of GBV victims in Rwanda",
         "Policy brief, 2026. Turi Kumwe project, with GIZ.", "files/Rwafem-Policy-Brief-GBV-Reintegration-Guidelines-2026.pdf", "Download PDF")}
    {res("policy", "tag--purple", "Policy brief", "Implementing ILO Convention 190 on violence and harassment in the world of work",
         "Analysis of Rwanda's compliance and recommendations. Turi Kumwe project, with GIZ.", "files/Rwafem-Policy-Brief-ILO-C190.pdf", "Download PDF")}
    {res("charter", "tag--yellow", "Charter", "Charter of Feminist Principles for African Feminists: Kinyarwanda",
         "Ihuriro Nyafurika: the Charter in Kinyarwanda.", "files/African-Feminist-Charter-Kinyarwanda.pdf", "Download PDF")}
    {res("charter", "tag--yellow", "Charter", "Charter of Feminist Principles for African Feminists: English",
         "The Charter that guides our 12 principles.", "files/African-Feminist-Charter-English.pdf", "Download PDF")}
    {res("charter", "tag--yellow", "Charter", "Charte des principes féministes pour les féministes d'Afrique: French",
         "La Charte en français.", "files/African-Feminist-Charter-French.pdf", "Download PDF")}
    <div class="resource" data-type="charter">
  <div><span class="tag tag--yellow">Charter</span><h3>Charter of Feminist Principles for African Feminists: English audio</h3><p>Listen to the Charter read aloud in English (9 minutes).</p>
  <audio class="charter-audio" controls preload="none" src="files/African-Feminist-Charter-Audio-English.mp3"></audio></div>
  <a class="btn btn--ghost" href="files/African-Feminist-Charter-Audio-English.mp3" download>Download MP3</a>
</div>
    {res("toolkit", "tag--green", "Membership", "Membership application form",
         "Apply to become a member of Rwafem.", "join.html#apply", "Apply")}
    </div>
  </div>
</section>

<section class="section section--purple">
  <div class="container split">
    <div>
      <span class="eyebrow">Newsletter</span>
      <h2>Get new resources first</h2>
      <p class="lead">One email a month: new resources, gatherings and calls to action.</p>
    </div>
    <form class="form" data-form data-success="Thank you! You're on the list." action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
      <div><label for="nl-email">Email address</label><input id="nl-email" name="email" type="email" required placeholder="you@example.com"></div>
      <input type="hidden" name="form" value="newsletter">
      <button class="btn btn--yellow" type="submit">Subscribe</button>
      <div class="form-status" role="status"></div>
    </form>
  </div>
</section>
''')

# ------------------------------------------------------------------ JOIN & CONTACT
page("join.html", "Join & Contact — Rwafem",
 "Become a Rwafem member, partner with us, or get in touch.",
f'''
{page_hero("Join &amp; contact", "Liberation is collective. Come build it with us.",
  "Wherever you organise, Rwafem is your political home.")}

<section class="section" style="padding-bottom:0">
  <div class="container">
    {img("2-dance.jpg", "Women dancing together with arms raised against the sky", cls="pic--wide")}
  </div>
</section>

<section class="section" id="membership">
  <div class="container">
    <span class="eyebrow">Membership</span>
    <h2>Who can join</h2>
    <p class="lead">Every woman who identifies as a feminist and works for equality and justice in Rwanda, in any field.</p>
    <h3 style="margin-top:2rem;font-size:2rem">As a member, you get</h3>
    <ul style="columns:2;column-gap:3rem;padding-left:1.2rem">
      <li>Quarterly healing spaces</li>
      <li>A voice in collective advocacy</li>
      <li>Invitations to our gatherings and campaigns</li>
      <li>Facilitation groups and peer learning</li>
      <li>A say in how the network is led</li>
      <li>Sisterhood: gatherings, home visits and support</li>
    </ul>
  </div>
</section>

<section class="section section--white" style="border-block:2px solid var(--black)" id="apply">
  <div class="container">
    <span class="eyebrow">Apply</span>
    <h2>Membership application</h2>
    <p class="lead">Membership is open to all women who identify as feminists in Rwanda, including the diaspora and non-Rwandans living in or connected to Rwanda. Apply with the form below.</p>
    <p style="margin-top:1.5rem">Questions about membership: <a href="mailto:membershiprwafem@gmail.com">membershiprwafem@gmail.com</a>. Annual membership fees start in 2027 and are paid only after your application is approved.</p>
    <h3 style="margin-top:2.5rem;font-size:2rem">Apply now</h3>
    <div class="gform">
      <iframe src="https://docs.google.com/forms/d/e/1FAIpQLSdOcRUlK8fF8xOzybFfVh9cRLkcHzjSvQpxN7TSMikhOicksg/viewform?embedded=true" title="Rwafem individual membership application form" loading="lazy">Loading the form…</iframe>
    </div>
    <p style="margin-top:1rem;font-size:.92rem">Form not showing? <a class="btn btn--primary" style="margin-left:.5rem" href="https://docs.google.com/forms/d/e/1FAIpQLSdOcRUlK8fF8xOzybFfVh9cRLkcHzjSvQpxN7TSMikhOicksg/viewform" target="_blank" rel="noopener">Open the application form</a></p>
  </div>
</section>

<section class="section" id="partner">
  <div class="container split">
    <div>
      <span class="eyebrow">Partner &amp; support</span>
      <h2>Resource the movement</h2>
      <p>We work with funders, institutions and allies who believe in feminist, movement-led change. Support our healing spaces, research or policy work. To use our photos or work with us, read <a href="images-and-data.html">how we use images and data</a>.</p>
      <div class="btn-row"><a class="btn btn--primary" href="#contact">Talk to us</a></div>
    </div>
    <div id="contact" style="scroll-margin-top:100px">
      <span class="eyebrow">Contact</span>
      <ul class="contact-list">
        <li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><b>Membership</b><a href="mailto:membershiprwafem@gmail.com">membershiprwafem@gmail.com</a></li>
        <li><b>Instagram</b><a href="{IG}">@rwandafeminists</a></li>
        <li><b>X</b><a href="{X}">@RwandaFeminist</a></li>
        <li><b>Address</b>{ADDRESS}</li>
      </ul>
      <form class="form" style="margin-top:2rem" data-form data-success="Thank you! We'll get back to you soon." action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
        <div class="row">
          <div><label for="c-name">Name</label><input id="c-name" name="name" required></div>
          <div><label for="c-email">Email</label><input id="c-email" name="email" type="email" required></div>
        </div>
        <div><label for="c-msg">Message</label><textarea id="c-msg" name="message" required></textarea></div>
        <input type="hidden" name="form" value="contact">
        <button class="btn btn--primary" type="submit">Send message</button>
        <div class="form-status" role="status"></div>
      </form>
    </div>
  </div>
</section>
''')

# ------------------------------------------------------------------ GALLERY
# To add a field photo: put the file in images/gallery/ and add one line to GALLERY,
# e.g. ("gallery/healing-space-2026.jpg", "Members at a healing space", "Healing space, Kigali, 2026").
GALLERY = []

def gallery_items():
    if GALLERY:
        return "".join(img(src, alt, cap) for src, alt, cap in GALLERY)
    return "".join(f'<div class="photo">{ph("Field photo " + str(i))}</div>' for i in range(1, 7))

page("gallery.html", "Gallery — Rwafem",
 "Photos from Rwafem's field work, healing spaces, campaigns and gatherings.",
f'''
{page_hero("Gallery", "From the field.",
  "Our work, our gatherings, our movement: photos from Rwafem's interventions and campaigns across Rwanda.")}

<section class="section">
  <div class="container">
    <div class="gallery" id="gallery" aria-live="polite"></div>
    <p class="gallery-empty" id="gallery-empty">Photos from our field work are coming soon.</p>
    <p style="margin-top:2rem;font-size:.92rem;color:var(--grey)">All photos © Rwafem. Want to use one, or partner with us? Read <a href="images-and-data.html">how we use images and data</a> and email <a href="mailto:rwandafem@gmail.com">rwandafem@gmail.com</a>.</p>
  </div>
</section>
<div class="lightbox" id="lightbox" hidden>
  <button class="lightbox-close" aria-label="Close">&times;</button>
  <img alt="">
  <p class="lightbox-cap"></p>
</div>
<script src="js/gallery.js"></script>
''')


# ------------------------------------------------------------------ IMAGES & DATA
page("images-and-data.html", "Images & Data — Rwafem",
 "How Rwafem takes and uses photos, protects members and rights holders, and handles personal data.",
f'''
{page_hero("Images &amp; data", "Our images and your data, with care.",
  "How we take and use photos, how we protect the people in them, and how we handle the information you share with us.")}

<section class="section">
  <div class="container grid grid-2">
    <article class="card card--purple"><h3>Consent comes first</h3>
      <ul style="padding-left:1.2rem;margin:0">
        <li>We only photograph or film people who agree to it.</li>
        <li>At our gatherings, tell us if you do not want to be photographed. We will respect it.</li>
        <li>You can withdraw your consent at any time, and we will remove the image.</li>
        <li>Members choose whether their name and photo appear on this website.</li>
      </ul></article>
    <article class="card card--yellow"><h3>How we take pictures</h3>
      <ul style="padding-left:1.2rem;margin:0">
        <li>We show women with dignity and power, never as objects of pity.</li>
        <li>Our healing spaces are confidential. We do not photograph them.</li>
        <li>When we tell stories of violence, we use staged images with consenting people, not survivors.</li>
        <li>We do not show children's faces.</li>
      </ul></article>
    <article class="card card--green"><h3>Protecting members and rights holders</h3>
      <ul style="padding-left:1.2rem;margin:0">
        <li>We never publish the names, faces or locations of survivors.</li>
        <li>We blur or crop images when someone could be put at risk.</li>
        <li>Our public images carry the Rwafem logo, so they are harder to misuse.</li>
      </ul></article>
    <article class="card"><h3>Your personal data</h3>
      <ul style="padding-left:1.2rem;margin:0">
        <li>What you share in our forms is used only for membership and to contact you.</li>
        <li>Only the committee responsible can see it. We never sell or share it.</li>
        <li>You can ask to see, correct or delete your data at any time.</li>
        <li>We follow Rwanda's law on the protection of personal data and privacy (Law N°058/2021).</li>
      </ul></article>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="cta-band">
      <div><h2>Want to use our images or work with us?</h2><p>All photos on this website are © Rwafem. To use one, or to partner with us, email us and tell us what you need and where it will appear. Credit it as "Photo: Rwafem".</p></div>
      <a class="btn btn--yellow" href="mailto:{EMAIL}?subject=Image%20use%20or%20partnership">Email us</a>
    </div>
    <p style="margin-top:1.5rem;font-size:.92rem;color:var(--grey)">To remove an image of you, or your data, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>
''')

print("built", sorted(p.name for p in OUT.glob("*.html")))
