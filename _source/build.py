"""Assemble the RWAFEM static pages (brand guidelines v1.0) from shared parts.
Output is plain HTML in ../rwafem-site — no build step needed to host it."""
import pathlib

OUT = pathlib.Path("/home/claude/rwafem-site")
NAV = [("index.html", "Home"), ("about.html", "About"), ("programs.html", "Programs"), ("resources.html", "Resources"), ("gallery.html", "Gallery")]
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
    <g fill="none" stroke="#FF2E2E" stroke-width="2.4" stroke-linecap="round">
      <path d="M8 0 C18 14 2 26 12 40 S30 62 18 78 S22 94 30 100"/>
      <path d="M24 0 C34 12 20 28 30 40 S48 58 38 74 S44 92 50 100"/>
      <path d="M42 0 C50 10 40 24 50 36 S70 50 60 66 S66 88 72 100"/>
      <path d="M62 0 C70 12 60 22 70 32 S92 44 84 60 S88 84 94 100"/>
      <path d="M100 18 C88 22 84 12 76 6"/>
      <path d="M100 74 C92 70 96 84 88 88 S80 96 84 100"/>
    </g>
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
          <li><a href="programs.html">Programs &amp; campaigns</a></li>
          <li><a href="resources.html">Resources</a></li>
          <li><a href="join.html">Join &amp; contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Get involved</h4>
        <ul>
          <li><a href="join.html#apply">Become a member</a></li>
          <li><a href="join.html#partner">Partner with us</a></li>
          <li><a href="programs.html#healing">Healing spaces</a></li>
          <li><a href="resources.html">Read our research</a></li>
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

def img(src, alt, caption=None, cls=""):
    cap = f'<figcaption>{caption}</figcaption>' if caption else ""
    return f'<figure class="pic {cls}"><img src="images/{src}" alt="{alt}" loading="lazy">{cap}</figure>'

GBV_ALT = "Staged photograph: a woman with a bandaged head, her mouth covered and her body held by many hands"
GBV_CREDIT = "In frame: Joew Bbosa · Photo: Endless Visuals UG · SFX: DK Face Beat"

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
      <p>Since 2020 we have organised as a network of individual feminists and organisations, using human rights-based and gender-transformative approaches. We are not neutral, and we are not here to be decorative.</p>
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
    <h2>Programs &amp; campaigns</h2>
    <div class="grid grid-3" style="margin-top:2.5rem">
      <article class="card card--purple">
        <span class="tag tag--green">Collective care</span>
        <h3>Quarterly Healing Spaces</h3>
        <p>Trauma-informed spaces where activists rest, reflect and restore together. Care keeps the movement alive.</p>
        <a class="more" href="programs.html#healing">Learn more &rarr;</a>
      </article>
      <article class="card card--yellow">
        <span class="tag">Advocacy</span>
        <h3>Feminist Policy Talks 2026</h3>
        <p>Public dialogues that put feminist analysis at the centre of Rwanda's policy debates.</p>
        <a class="more" href="programs.html#policy-talks">Learn more &rarr;</a>
      </article>
      <article class="card card--green">
        <span class="tag">Funded by GIZ</span>
        <h3>Turi Kumwe</h3>
        <p>"We are together." Our project with GIZ: the Ntibisanzwe campaign against GBV, a policy review on the ILO and GBV law, and healing spaces.</p>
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
      <div class="stat"><b>16</b><span>member organisations</span></div>
      <div class="stat"><b>5</b><span>working groups</span></div>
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
        <div><span class="tag tag--purple">Policy</span><h3>Policy review and draft: the ILO and Rwanda's GBV law</h3><p>Our review and proposals from the Turi Kumwe project, funded by GIZ.</p></div>
      </div>
      <div class="resource" style="grid-template-columns:1fr">
        <div><span class="tag tag--red">Research</span><h3>GBV response and the wellbeing of feminist activists</h3><p>Findings from Rwafem facilitation groups on the mental health cost of this work.</p></div>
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
 "Who Rwafem is, our herstory, how we organise and the feminist principles we stand by.",
f'''
{page_hero("About &amp; charter", "Rooted in Rwanda. Organised together.",
  "Rwafem is an informal, diverse and intersectional collective of feminists in Rwanda, working together for equality and justice in all its forms, for all women and girls in all their diversity.")}

<section class="section">
  <div class="container split" style="align-items:center">
    <div>
      <span class="eyebrow">Who we are</span>
      <h2>A collective, not a project.</h2>
      <p>We use human rights-based and gender-transformative approaches, at every level. Our members are individual feminists and organisations and enterprises.</p>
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

<section class="section" id="herstory">
  <div class="container split">
    <div>
      <span class="eyebrow">Our herstory</span>
      <h2>The journey so far</h2>
      <p>We build on work that feminist organisations, groups and individuals in Rwanda have done since 2015. Organised mobilisation began in 2020, with support from SPECTRA.</p>
    </div>
    <div class="timeline">
      <div class="timeline-item"><b>July 2020</b><p>First meeting: 13 feminists at The Space map the key issues for feminist action in Rwanda. Our X account goes live.</p></div>
      <div class="timeline-item"><b>Sept 2020</b><p>Second meeting at the FADA office: members' mental health and wellbeing becomes a priority.</p></div>
      <div class="timeline-item"><b>Dec 2020</b><p>Third meeting, online during COVID-19. We map feminists in Rwanda and build a database.</p></div>
      <div class="timeline-item"><b>2021</b><p>First annual forum, a healing retreat. We adopt our values, principles, structure and membership guidelines, and support an LBTQIA+ and gender non-conforming healing space.</p></div>
      <div class="timeline-item"><b>2020–2022</b><p>Attacks on feminists and burnout after COVID-19 test the network.</p></div>
      <div class="timeline-item"><b>2023</b><p>With The New Times, members publish 24 written and video impact stories. A leadership group forms to reactivate the network.</p></div>
      <div class="timeline-item"><b>2024</b><p>Our year of sisterhood: gatherings, home visits and support. With Bold Women Rwanda, the network revives.</p></div>
      <div class="timeline-item"><b>Today</b><p>43 members, including 16 organisations, led by a core team and 5 working groups.</p></div>
    </div>
  </div>
</section>

<section class="section section--white" style="border-block:2px solid var(--black)" id="structure">
  <div class="container">
    <span class="eyebrow">How we organise</span>
    <h2>Led by members, in 5 working groups.</h2>
    <p class="lead">A core team of our host organisation and 10 individual feminists coordinates the network. Each working group has its own terms of reference and work plan.</p>
    <div class="grid grid-3" style="margin-top:2rem">
      <div class="card card--purple"><h3>Policy Analysis, Research and Learning</h3></div>
      <div class="card card--yellow"><h3>Communication and Advocacy</h3></div>
      <div class="card card--red"><h3>Risk Management and Conflict Resolution</h3></div>
      <div class="card card--green"><h3>Resource Mobilisation</h3></div>
      <div class="card card--black"><h3>Membership and Wellness</h3></div>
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

page("programs.html", "Programs & Campaigns — Rwafem",
 "Healing spaces, Feminist Policy Talks, Turi Kumwe and Rwafem's campaigns for women's liberation in Rwanda.",
f'''
{page_hero("Programs &amp; campaigns", "Where care, voice and action meet.",
  "Our programs are built with and for members, so the movement stays strong, informed and well.")}

<section class="section">
  <div class="container grid grid-2">
    {program("healing", "Collective care", "tag--green", "card--purple", "Quarterly Healing Spaces",
      "Members and beneficiaries gather in structured, trauma-informed spaces built on feminist principles. We rest, reflect and restore together, because burnout is not the price of activism. Run under Turi Kumwe, funded by GIZ.",
      ["Confidential and consent-based", "Referral pathways to further support", "For members and beneficiaries"])}
    {program("policy-talks", "Advocacy", "", "card--yellow", "Feminist Policy Talks 2026",
      "Public dialogues that bring feminist analysis to Rwanda's policy agenda, connecting activists, policymakers, researchers and young people.",
      ["Dates announced on our socials", "Summaries shared in Resources", "Open to members and allies"])}
    {program("research", "Knowledge", "tag--red", "", "Activist Wellbeing Research",
      "Through member facilitation groups, we document how responding to gender-based violence affects the mental health and wellbeing of feminist activists, and what support we need.",
      ["Participatory, member-led process", "Findings shape our care programs", "Read the paper in Resources"])}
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
        <div class="card card--yellow"><h3>Policy review and draft</h3><p>We reviewed International Labour Organization (ILO) standards and Rwanda's GBV law, and drafted proposals. <a href="resources.html" style="color:var(--black);font-weight:600">Download it in Resources</a>.</p></div>
        <div class="card card--purple"><h3>Healing spaces</h3><p>Collective care for members and beneficiaries. <a href="#healing" style="color:var(--white);font-weight:600">See above</a>.</p></div>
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
 "Research, explainers, policy summaries and toolkits from Rwafem.",
f'''
{page_hero("Resources", "Knowledge from the movement.",
  "Research, explainers and toolkits made by and for feminists in Rwanda. Free to read, share and use.")}

<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Filter resources">
      <button class="filter" data-filter="all" aria-pressed="true">All</button>
      <button class="filter" data-filter="research" aria-pressed="false">Research</button>
      <button class="filter" data-filter="policy" aria-pressed="false">Policy</button>
      <button class="filter" data-filter="toolkit" aria-pressed="false">Toolkits</button>
    </div>
    <div style="border-top:2px solid var(--black)">
    {res("research", "tag--red", "Research", "GBV response and the wellbeing of feminist activists",
         "Member-led research on the mental health impact of GBV work and the support activists need.")}
    {res("policy", "tag--purple", "Policy", "Policy review and draft: the ILO and Rwanda's GBV law",
         "Our review and proposals from the Turi Kumwe project, funded by GIZ.")}
    {res("policy", "tag--purple", "Policy", "Feminist Policy Talks 2026: key takeaways",
         "Summary of discussions and recommendations from this year's talks.")}
    {res("toolkit", "tag--green", "Toolkit", "Healing spaces framework",
         "How we design trauma-informed, feminist collective care sessions.")}
    {res("policy", "tag--purple", "Charter", "Rwafem Charter of Feminist Principles",
         "Our 12 principles, rooted in the Charter of Feminist Principles for African Feminists.", "about.html#charter", "Read")}
    {res("toolkit", "tag--green", "Membership", "Membership application forms",
         "Form 1 for individuals and Form 2 for organisations.", "join.html#apply", "Apply")}
    </div>
  </div>
</section>

<section class="section section--purple">
  <div class="container split">
    <div>
      <span class="eyebrow">Newsletter</span>
      <h2>Get new resources first</h2>
      <p class="lead">One email a month: new research, upcoming talks and calls to action.</p>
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
  "Whether you organise with a collective, an organisation or on your own, Rwafem is your political home.")}

<section class="section" style="padding-bottom:0">
  <div class="container">
    {img("2-dance.jpg", "Women dancing together with arms raised against the sky", cls="pic--wide")}
  </div>
</section>

<section class="section" id="membership">
  <div class="container">
    <span class="eyebrow">Membership</span>
    <h2>Who can join</h2>
    <div class="grid grid-3" style="margin-top:2rem">
      <article class="card card--yellow"><h3>Individual feminists</h3><p>Feminists in Rwanda working for equality and justice, in any field.</p></article>
      <article class="card card--green"><h3>Organisations and enterprises</h3><p>Organisations and enterprises that share our values and principles.</p></article>
      <article class="card card--purple"><h3>Working groups</h3><p>Members can join one of our 5 working groups and help lead the network.</p></article>
    </div>
    <h3 style="margin-top:3rem;font-size:2rem">As a member, you get</h3>
    <ul style="columns:2;column-gap:3rem;padding-left:1.2rem">
      <li>Quarterly healing spaces</li>
      <li>A voice in collective advocacy</li>
      <li>Invitations to Feminist Policy Talks</li>
      <li>Facilitation groups and peer learning</li>
      <li>A place in a working group</li>
      <li>Sisterhood: gatherings, home visits and support</li>
    </ul>
  </div>
</section>

<section class="section section--white" style="border-block:2px solid var(--black)" id="apply">
  <div class="container">
    <span class="eyebrow">Apply</span>
    <h2>Membership application</h2>
    <p class="lead">Membership is open to all women who identify as feminists in Rwanda, including the diaspora and non-Rwandans living in or connected to Rwanda. We have two forms.</p>
    <div class="grid grid-2" style="margin-top:2rem">
      <div class="card card--yellow"><span class="tag">Form 1</span><h3>Individual membership</h3><p>For a woman who identifies as a feminist and works on, or cares about, the issues of women and girls in all their diversity. Fill in the online form below.</p><a class="btn btn--ghost" href="files/Rwafem-membership-form-individual.pdf" style="align-self:flex-start;margin-top:auto">Read the form (PDF)</a></div>
      <div class="card card--purple"><span class="tag tag--yellow">Form 2</span><h3>Organisation membership</h3><p>For feminist organisations working with women and girls in Rwanda. The head of the organisation must first be an approved individual member.</p><a class="btn btn--yellow" href="files/Rwafem-membership-form-organisation.pdf" style="align-self:flex-start;margin-top:auto">Download the form (PDF)</a></div>
    </div>
    <p style="margin-top:1.5rem">Questions about membership: <a href="mailto:membershiprwafem@gmail.com">membershiprwafem@gmail.com</a>. Annual membership fees start in 2027 and are paid only after your application is approved.</p>
    <h3 style="margin-top:2.5rem;font-size:2rem">Form 1: apply as an individual</h3>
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
      <p>We work with funders, institutions and allies who believe in feminist, movement-led change. Support our healing spaces, research or policy work.</p>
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
  "Our work, our gatherings, our movement: photos from Rwafem's programs and campaigns across Rwanda.")}

<section class="section">
  <div class="container">
    <div class="gallery" id="gallery" aria-live="polite"></div>
    <p class="gallery-empty" id="gallery-empty">Photos from our field work and programs are coming soon.</p>
  </div>
</section>
<div class="lightbox" id="lightbox" hidden>
  <button class="lightbox-close" aria-label="Close">&times;</button>
  <img alt="">
  <p class="lightbox-cap"></p>
</div>
<script src="js/gallery.js"></script>
''')

print("built", sorted(p.name for p in OUT.glob("*.html")))
