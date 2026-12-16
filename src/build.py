#!/usr/bin/env python3
"""
Builds the static site into the folder above /src.
Edit PROJECTS / copy below, then run:  python3 src/build.py
Plain HTML output, works on GitHub Pages with no framework.
"""
import math, os, html, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")

EMAIL = "keira@defreitas.es"
LINKEDIN = "https://www.linkedin.com/in/keiradefreitas"
FOOTER_PHRASE = "Made with care (and a lot of bubbles) in Madrid."  # placeholder: your call

def e(s): return html.escape(s, quote=True)

def pic(prefix, name, alt, cls="", loading="lazy", sizes="100vw", style=""):
    """<picture> with webp + jpg fallback. name has no extension."""
    st = f' style="{style}"' if style else ""
    return (f'<picture><source srcset="{prefix}assets/img/{name}.webp" type="image/webp">'
            f'<img src="{prefix}assets/img/{name}.jpg" alt="{e(alt)}" loading="{loading}" decoding="async" class="{cls}"{st}></picture>')

# ---------------------------------------------------------------- projects
# Order here = order on the Work page. "featured" picks the Home feature.
PROJECTS = [
    {
        "slug": "shark",
        "title": "Shark",
        "summary": "A tool that helps first-year students with social anxiety prepare personal coping cards before stressful moments in class.",
        "discipline": "UX/UI Design, Research, Prototyping",
        "year": "2026",
        "cover": "shark-mock-6",
        "cover_alt": "Shark app open on a phone, resting on rippling deep blue water",
        "featured": True,
    },
    {
        "slug": "troostonline",
        "title": "TroostOnline",
        "summary": "Light a Star: a gentle way for grieving children to leave a message for someone they miss. A collaborative concept for a grief-support platform.",
        "discipline": "Concept Development, UX Research",
        "year": 2025,
        "cover": "troost-mockup",
        "cover_alt": "A laptop on a study desk showing the Light a Star screen: a starry sky with a form to write a message to someone you miss",
        "featured": False,
    },
    # Placeholders: replace with real projects (set "placeholder": False and add a case study page)
    {
        "slug": "project-3", "title": "Project 3", "placeholder": True,
        "summary": "Coming soon. A one-sentence description of the project goes here.",
        "discipline": "Discipline, Discipline", "year": None, "cover": None, "cover_alt": "", "featured": False,
    },
    {
        "slug": "project-4", "title": "Project 4", "placeholder": True,
        "summary": "Coming soon. A one-sentence description of the project goes here.",
        "discipline": "Discipline, Discipline", "year": None, "cover": None, "cover_alt": "", "featured": False,
    },
]

# ---------------------------------------------------------------- layout
# ---------------------------------------------------------------- window helper
def win(title, body, cls="", body_cls="", tag="section", label=None, foot="", attrs=""):
    """A Y2K desktop window. The filename title bar is decoration; real headings live inside."""
    lab = f' aria-label="{e(label)}"' if label else ""
    return f"""<{tag} class="win {cls}"{lab}{attrs}>
  <div class="win-bar" aria-hidden="true"><span class="win-title">{e(title)}</span><span class="win-ctrls"><span><svg viewBox="0 0 10 10"><path d="M2 8h6"/></svg></span><span><svg viewBox="0 0 10 10"><rect x="2" y="2" width="6" height="6"/></svg></span><span><svg viewBox="0 0 10 10"><path d="M2 2l6 6M8 2l-6 6"/></svg></span></span></div>
  <div class="win-body {body_cls}">{body}</div>{f'<div class="win-foot">{foot}</div>' if foot else ''}
</{tag}>"""

ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.3V17h16V7.3l-8 5.4-8-5.4zM5.6 7l6.4 4.3L18.4 7H5.6z"/></svg>'
ICON_IN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3V9.5zm6.5 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4V9.5z"/></svg>'
ENVELOPE = '<svg class="envelope" viewBox="0 0 64 48" aria-hidden="true"><rect x="2" y="4" width="60" height="40" rx="6" fill="#fff" stroke="#12001F" stroke-width="2"/><path d="M4 8l28 20L60 8" fill="none" stroke="#12001F" stroke-width="2"/><path d="M32 22c-3-4-9-2-8 2 1 3 8 7 8 7s7-4 8-7c1-4-5-6-8-2z" fill="#E10098"/></svg>'

def head(title, desc, prefix):
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Personal UX portfolio website of Keira de Freitas styled like a Y2K computer desktop. Magenta glossy windows with title bars, lime buttons and bold Archivo Black headlines hold her introduction, avatar, contact message and case studies. Visitors click between Work, About, Contact and project pages. Similar to a retro Windows XP desktop.">
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#E10098">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/style.css">
<script>document.documentElement.classList.remove('no-js')</script>
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""

def header(prefix, current):
    def link(label, href, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<li><a class="btn btn--pink" href="{prefix}{href}"{cur}>{label}</a></li>'
    return f"""<header class="site-header">
 <div class="hwin">
  <div class="header-inner">
    <a class="brand" href="{prefix}index.html"><img src="{prefix}assets/img/logo.svg" alt="Keira.com, home" width="460" height="56"></a>
    <nav class="nav" aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-panel"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>Menu</span></button>
      <div class="nav-scrim" aria-hidden="true"></div>
      <div class="nav-panel" id="nav-panel">
        <div class="win-bar nav-bar" aria-hidden="true"><span class="win-title">menu.exe</span></div>
        <ul class="nav-links">
          {link("Work", "work/index.html", "work")}
          {link("About me", "about/index.html", "about")}
          {link("Contact", "contact/index.html", "contact")}
        </ul>
        <div class="lang" role="group" aria-label="Language"><span class="lang-on" aria-current="true">EN</span><span class="lang-sep" aria-hidden="true">|</span><span class="lang-off" aria-disabled="true" title="Spanish version coming soon">ES</span></div>
        <button class="motion-toggle motion-toggle--inline" type="button" aria-pressed="false"><span class="dot" aria-hidden="true"></span><span class="label">Animations on</span></button>
      </div>
    </nav>
  </div>
 </div>
</header>
"""

def footer(prefix, tab="welcome!!!.png"):
    return f"""<footer class="site-footer">
  <div class="footer-inner">
    <div>
      <p class="footer-brand"><img src="{prefix}assets/img/logo.svg" alt="Keira.com" width="360" height="44" loading="lazy"></p>
      <p class="footer-small">© 2026 Keira de Freitas.<br>All rights reserved.</p>
      <p class="footer-small" style="margin-top:.8rem"><button class="motion-link" type="button" aria-pressed="false"><span class="label">Turn animations off</span></button></p>
    </div>
    <div class="footer-talk">
      <h2>Let's Talk!</h2>
      <ul class="footer-links">
        <li><a href="mailto:{EMAIL}"><span class="ico">{ICON_MAIL}</span>{EMAIL}</a></li>
        <li><a href="{LINKEDIN}" rel="noopener"><span class="ico">{ICON_IN}</span>LinkedIn</a></li>
      </ul>
    </div>
  </div>
  <div class="taskbar" aria-hidden="true"><span class="start"><i></i>start</span><span class="tab">{e(tab)}</span></div>
</footer>
<button class="motion-toggle" type="button" aria-pressed="false"><span class="dot" aria-hidden="true"></span><span class="label">Animations on</span></button>
<script src="{prefix}assets/site.js" defer></script>
</body>
</html>
"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def meta_line(p):
    return p["discipline"] + (f", {p['year']}" if p["year"] else "")

# ---------------------------------------------------------------- home
def build_home():
    pf = ""
    feat = next(p for p in PROJECTS if p["featured"])
    me = win("me.png", pic(pf, "avatar", "Illustrated avatar of Keira with long curly hair on a purple background", loading="eager"),
             cls="w-me win--purple", body_cls="win-body--flush", label="About me",
             foot=f'<a class="btn btn--glass btn--sm btn--caps" href="about/index.html">About me</a>')
    msg = win("new message! (1)", f"""{ENVELOPE}<h2 class="visually-hidden">Contact</h2>
      <p>Whether it's about a project, a question about my work or a role, let's talk!</p>
      <a class="btn btn--lime btn--sm btn--caps" href="contact/index.html">Contact</a>""",
              cls="w-msg", body_cls="win-body--tint", label="New message")
    welcome = win("welcome!!!.png", f"""
      <h1 class="type-h1"><span class="visually-hidden">Hi! I'm Keira. A hands-on UX designer who loves the research as much as the visuals.</span><span aria-hidden="true"><span class="type-line"><span class="typed" data-text="Hi! I'm Keira">Hi! I'm Keira</span><span class="caret"></span></span><span class="type-rest">A hands‑on UX designer who loves the research as much as the visuals</span></span></h1>
      <p class="welcome-sub">Based in Madrid, currently doing my Master's in UX at UDIT.</p>
      <p><a class="btn btn--lime btn--caps" href="work/index.html">View my work</a></p>
      <div class="statusbar"><span class="sb-cell sb-deco" aria-hidden="true"><svg viewBox="0 0 11 7" shape-rendering="crispEdges"><rect x="0" y="0" width="1" height="1" fill="#12001F"/><rect x="1" y="0" width="1" height="1" fill="#12001F"/><rect x="2" y="0" width="1" height="1" fill="#12001F"/><rect x="3" y="0" width="1" height="1" fill="#12001F"/><rect x="4" y="0" width="1" height="1" fill="#12001F"/><rect x="5" y="0" width="1" height="1" fill="#12001F"/><rect x="6" y="0" width="1" height="1" fill="#12001F"/><rect x="7" y="0" width="1" height="1" fill="#12001F"/><rect x="8" y="0" width="1" height="1" fill="#12001F"/><rect x="9" y="0" width="1" height="1" fill="#12001F"/><rect x="10" y="0" width="1" height="1" fill="#12001F"/><rect x="0" y="1" width="1" height="1" fill="#12001F"/><rect x="1" y="1" width="1" height="1" fill="#12001F"/><rect x="2" y="1" width="1" height="1" fill="#ffffff"/><rect x="3" y="1" width="1" height="1" fill="#ffffff"/><rect x="4" y="1" width="1" height="1" fill="#ffffff"/><rect x="5" y="1" width="1" height="1" fill="#ffffff"/><rect x="6" y="1" width="1" height="1" fill="#ffffff"/><rect x="7" y="1" width="1" height="1" fill="#ffffff"/><rect x="8" y="1" width="1" height="1" fill="#ffffff"/><rect x="9" y="1" width="1" height="1" fill="#12001F"/><rect x="10" y="1" width="1" height="1" fill="#12001F"/><rect x="0" y="2" width="1" height="1" fill="#12001F"/><rect x="1" y="2" width="1" height="1" fill="#ffffff"/><rect x="2" y="2" width="1" height="1" fill="#12001F"/><rect x="3" y="2" width="1" height="1" fill="#ffffff"/><rect x="4" y="2" width="1" height="1" fill="#ffffff"/><rect x="5" y="2" width="1" height="1" fill="#ffffff"/><rect x="6" y="2" width="1" height="1" fill="#ffffff"/><rect x="7" y="2" width="1" height="1" fill="#ffffff"/><rect x="8" y="2" width="1" height="1" fill="#12001F"/><rect x="9" y="2" width="1" height="1" fill="#ffffff"/><rect x="10" y="2" width="1" height="1" fill="#12001F"/><rect x="0" y="3" width="1" height="1" fill="#12001F"/><rect x="1" y="3" width="1" height="1" fill="#ffffff"/><rect x="2" y="3" width="1" height="1" fill="#ffffff"/><rect x="3" y="3" width="1" height="1" fill="#12001F"/><rect x="4" y="3" width="1" height="1" fill="#ffffff"/><rect x="5" y="3" width="1" height="1" fill="#ffffff"/><rect x="6" y="3" width="1" height="1" fill="#ffffff"/><rect x="7" y="3" width="1" height="1" fill="#12001F"/><rect x="8" y="3" width="1" height="1" fill="#ffffff"/><rect x="9" y="3" width="1" height="1" fill="#ffffff"/><rect x="10" y="3" width="1" height="1" fill="#12001F"/><rect x="0" y="4" width="1" height="1" fill="#12001F"/><rect x="1" y="4" width="1" height="1" fill="#ffffff"/><rect x="2" y="4" width="1" height="1" fill="#ffffff"/><rect x="3" y="4" width="1" height="1" fill="#ffffff"/><rect x="4" y="4" width="1" height="1" fill="#12001F"/><rect x="5" y="4" width="1" height="1" fill="#E10098"/><rect x="6" y="4" width="1" height="1" fill="#12001F"/><rect x="7" y="4" width="1" height="1" fill="#ffffff"/><rect x="8" y="4" width="1" height="1" fill="#ffffff"/><rect x="9" y="4" width="1" height="1" fill="#ffffff"/><rect x="10" y="4" width="1" height="1" fill="#12001F"/><rect x="0" y="5" width="1" height="1" fill="#12001F"/><rect x="1" y="5" width="1" height="1" fill="#ffffff"/><rect x="2" y="5" width="1" height="1" fill="#ffffff"/><rect x="3" y="5" width="1" height="1" fill="#ffffff"/><rect x="4" y="5" width="1" height="1" fill="#ffffff"/><rect x="5" y="5" width="1" height="1" fill="#12001F"/><rect x="6" y="5" width="1" height="1" fill="#ffffff"/><rect x="7" y="5" width="1" height="1" fill="#ffffff"/><rect x="8" y="5" width="1" height="1" fill="#ffffff"/><rect x="9" y="5" width="1" height="1" fill="#ffffff"/><rect x="10" y="5" width="1" height="1" fill="#12001F"/><rect x="0" y="6" width="1" height="1" fill="#12001F"/><rect x="1" y="6" width="1" height="1" fill="#12001F"/><rect x="2" y="6" width="1" height="1" fill="#12001F"/><rect x="3" y="6" width="1" height="1" fill="#12001F"/><rect x="4" y="6" width="1" height="1" fill="#12001F"/><rect x="5" y="6" width="1" height="1" fill="#12001F"/><rect x="6" y="6" width="1" height="1" fill="#12001F"/><rect x="7" y="6" width="1" height="1" fill="#12001F"/><rect x="8" y="6" width="1" height="1" fill="#12001F"/><rect x="9" y="6" width="1" height="1" fill="#12001F"/><rect x="10" y="6" width="1" height="1" fill="#12001F"/></svg> 1 new message</span><span class="sb-cell sb-deco" aria-hidden="true"><svg viewBox="0 0 7 6" shape-rendering="crispEdges"><rect x="1" y="0" width="1" height="1" fill="#12001F"/><rect x="2" y="0" width="1" height="1" fill="#12001F"/><rect x="4" y="0" width="1" height="1" fill="#12001F"/><rect x="5" y="0" width="1" height="1" fill="#12001F"/><rect x="0" y="1" width="1" height="1" fill="#12001F"/><rect x="1" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="2" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="3" y="1" width="1" height="1" fill="#12001F"/><rect x="4" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="5" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="6" y="1" width="1" height="1" fill="#12001F"/><rect x="0" y="2" width="1" height="1" fill="#12001F"/><rect x="1" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="2" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="3" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="4" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="5" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="6" y="2" width="1" height="1" fill="#12001F"/><rect x="1" y="3" width="1" height="1" fill="#12001F"/><rect x="2" y="3" width="1" height="1" fill="#FF8AD8"/><rect x="3" y="3" width="1" height="1" fill="#FF8AD8"/><rect x="4" y="3" width="1" height="1" fill="#FF8AD8"/><rect x="5" y="3" width="1" height="1" fill="#12001F"/><rect x="2" y="4" width="1" height="1" fill="#12001F"/><rect x="3" y="4" width="1" height="1" fill="#FF8AD8"/><rect x="4" y="4" width="1" height="1" fill="#12001F"/><rect x="3" y="5" width="1" height="1" fill="#12001F"/></svg> Online</span><span class="sb-cell sb-open"><svg aria-hidden="true" viewBox="0 0 4 4" shape-rendering="crispEdges"><rect x="1" y="0" width="1" height="1" fill="#3d7a00"/><rect x="2" y="0" width="1" height="1" fill="#3d7a00"/><rect x="0" y="1" width="1" height="1" fill="#3d7a00"/><rect x="1" y="1" width="1" height="1" fill="#B8FF2E"/><rect x="2" y="1" width="1" height="1" fill="#B8FF2E"/><rect x="3" y="1" width="1" height="1" fill="#3d7a00"/><rect x="0" y="2" width="1" height="1" fill="#3d7a00"/><rect x="1" y="2" width="1" height="1" fill="#B8FF2E"/><rect x="2" y="2" width="1" height="1" fill="#B8FF2E"/><rect x="3" y="2" width="1" height="1" fill="#3d7a00"/><rect x="1" y="3" width="1" height="1" fill="#3d7a00"/><rect x="2" y="3" width="1" height="1" fill="#3d7a00"/></svg> Open to work</span></div>""",
              cls="w-welcome win--blue", label="Welcome")
    latest = win(f"latest_work/{feat['slug']}.png", f"""<div class="latest">
      <div>{pic(pf, feat["cover"], feat["cover_alt"])}</div>
      <div>
        <h2>Latest work: {e(feat["title"])}</h2>
        <p class="meta-line meta-sub">UX/UI Design, Research, Prototyping</p>
        <p>{e(feat["summary"])} My individual graduation project, from first interviews to a tested interactive prototype.</p>
        <a class="btn btn--lime btn--caps" href="work/{feat["slug"]}/index.html">Read the case study<span class="visually-hidden">: {e(feat["title"])}</span></a>
      </div></div>""", cls="reveal", label="Latest work")
    body = f"""{header(pf, "home")}
<main id="main" class="desk">
  <div class="home-grid">{me}{msg}{welcome}</div>
  <div class="home-row">{latest}</div>
</main>
{footer(pf)}"""
    write("index.html", head("Keira de Freitas · UX/UI Designer", "Portfolio of Keira de Freitas, a UX/UI designer based in Madrid.", pf) + body)

# ---------------------------------------------------------------- work
def tile(p, pf, heading="h2", ar="4/3"):
    if p.get("placeholder"):
        inner = f"""<div class="ph-img" style="--ar:{ar}" aria-hidden="true"><span>{e(p['slug'])}.png</span><span class="ph-soon">coming soon</span></div>
  <div class="tile-caption">
    <{heading}>{e(p["title"])}</{heading}>
    <p class="tile-meta visually-hidden">{e(p["discipline"])}</p>
    <p>{e(p["summary"])}</p>
  </div>"""
        return win(f"{p['slug']}.png", inner, cls="reveal is-placeholder", tag="article")
    href = f"{pf}work/{p['slug']}/index.html"
    inner = f"""<a class="tile-link" href="{href}" tabindex="-1" aria-hidden="true" style="--ar:{ar}">
    {pic(pf, p["cover"], p["cover_alt"])}
    <span class="tile-overlay"><span>{e(p["discipline"])}</span>{f'<span>{p["year"]}</span>' if p["year"] else ''}</span>
  </a>
  <div class="tile-caption">
    <{heading}><a href="{href}">{e(p["title"])}</a></{heading}>
    <p class="tile-meta visually-hidden">{e(meta_line(p))}</p>
    <p>{e(p["summary"])}</p>
    <a class="xp-open" href="{href}"><svg viewBox="0 0 8 8" shape-rendering="crispEdges" aria-hidden="true"><rect x="0" y="1" width="3" height="1" fill="#A0006C"/><rect x="0" y="2" width="8" height="5" fill="#E10098"/><rect x="1" y="3" width="6" height="1" fill="#FF8AD8"/></svg>Open {p['slug']}.png<span class="visually-hidden"> ({e(p["title"])} case study)</span></a>
  </div>"""
    cls = "reveal fit-contain" if p.get("fit") == "contain" else "reveal"
    return win(f"{p['slug']}.png", inner, cls=cls, tag="article")

def build_work():
    pf = "../"
    ars = ["4/3", "4/3"]
    items = "".join(f"<li>{tile(p, pf, ar=ars[i % 2])}</li>" for i, p in enumerate(PROJECTS))
    intro = win("keira's_projects", f"""<h1>Things I've made</h1>
      <p class="lede">A small, honest selection. Each one shows how I think through a problem, who I worked with, and what I learned along the way.</p>
      <ul class="work-grid">{items}</ul>""",
      cls="page-intro win--blue", label="Work")
    body = f"""{header(pf, "work")}
<main id="main" class="desk">
  {intro}
</main>
{footer(pf, "keira's_projects")}"""
    write("work/index.html", head("Work · Keira de Freitas", "Case studies by Keira de Freitas.", pf) + body)


ICON_PLAY = '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>'
ICON_VOL = '<svg class="i-vol" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><svg class="i-mute" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 9l6 6M22 9l-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_FULL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="square"/></svg>'

def player(pf, v):
    """Video with a pink media-player bar. Without JS the browser's own controls show."""
    return f"""<div class="wmp" data-player>
  <video class="wmp-video" controls preload="metadata" playsinline poster="{pf}assets/video/{v['poster']}" aria-describedby="vid-desc" width="1280" height="810">
    <source src="{pf}assets/video/{v['src']}" type="video/mp4">
  </video>
  <p id="vid-desc" class="visually-hidden">{e(v['desc'])}</p>
  <div class="wmp-bar" hidden>
    <button type="button" class="wmp-btn wmp-play" aria-label="Play video">{ICON_PLAY}</button>
    <div class="wmp-screen">
      <div class="wmp-info" aria-hidden="true"><span class="wmp-now">Now playing: {e(v['file'])}</span><span class="wmp-time">0:00 / {v['length']}</span></div>
      <input class="wmp-seek" type="range" min="0" max="100" step="0.1" value="0" aria-label="Video position">
    </div>
    <button type="button" class="wmp-btn wmp-small wmp-mute" aria-label="Mute">{ICON_VOL}</button>
    <button type="button" class="wmp-btn wmp-small wmp-full" aria-label="Full screen">{ICON_FULL}</button>
  </div>
</div>"""

# ---------------------------------------------------------------- case studies
def case_page(p, facts, sections, hero_img, hero_alt, video=None):
    pf = "../../"
    facts_html = "".join(f"<div><dt>{e(k)}</dt><dd>{v}</dd></div>" for k, v in facts)
    secs = ""
    for i, (title, content) in enumerate(sections, 1):
        secs += f"""<section class="case-section" aria-labelledby="s{i}">
  <div><span class="num">{i:02d}</span><h2 id="s{i}">{title}</h2></div>
  <div class="prose">{content}</div>
</section>"""
    others = [o for o in PROJECTS if o["slug"] != p["slug"] and not o.get("placeholder")]
    more = "".join(f"<li>{tile(o, pf, heading='h3')}</li>" for o in others)
    intro = win(f"{p['slug']}_case_study.doc", f"""<p><a href="{pf}work/index.html">← All work</a></p>
        <h1>{e(p["title"])}</h1><p class="lede">{e(p["summary"])}</p>""", cls="win--blue", label="Project introduction")
    facts_w = win("info.txt", f"<dl>{facts_html}</dl>", cls="facts", body_cls="win-body--tint", label="Project facts")
    if video:
        hero = win(video["file"], player(pf, video), cls="case-hero win--purple", body_cls="win-body--flush", tag="div", label=video["label"])
    else:
        hero = win(f"{hero_img}.png", pic(pf, hero_img, hero_alt, loading="eager"), cls="case-hero win--purple", body_cls="win-body--flush", tag="div")
    doc = win(f"{p['slug']}_story.txt", secs, cls="case-doc", tag="div")
    body = f"""{header(pf, "work")}
<main id="main" class="desk">
  <div class="case-head">{intro}{facts_w}</div>
  <div style="margin-top:16px">{hero}</div>
  <div style="margin-top:16px">{doc}</div>
  <section aria-labelledby="more-title" style="margin-top:clamp(40px,6vw,72px)">
    <h2 id="more-title">More work</h2>
    <ul class="work-grid">{more}</ul>
  </section>
</main>
{footer(pf, p['slug'] + '_case_study.doc')}"""
    write(f"work/{p['slug']}/index.html", head(f"{p['title']} · Keira de Freitas", p["summary"], pf) + body)

def gallery(pf, items, minw="150px"):
    figs = "".join(f'<figure>{pic(pf, n, a)}{f"<figcaption>{e(c)}</figcaption>" if c else ""}</figure>' for n, a, c in items)
    return f'<div class="gallery" style="--min:{minw}">{figs}</div>'

def figure(pf, n, alt, cap):
    return f'<figure class="figure" style="margin:1.4em 0">{pic(pf, n, alt)}<figcaption>{e(cap)}</figcaption></figure>'
def build_shark():
    p = PROJECTS[0]; pf = "../../"
    facts = [
        ("My role", "Everything, end to end: research, concept, UX/UI, prototyping, testing, branding"),
        ("Type", "Individual graduation project, NHL Stenden"),
        ("Year", "2026"),
        ("Focus", e(p["discipline"])),
    ]
    S = []
    S.append(("The challenge", """
<p>Starting university means meeting new people, speaking up in class, working in groups and presenting. For students with social anxiety, these moments can be really hard.</p>
<p>The problem turned out to be more specific than “feeling nervous”. Anxiety can cause cognitive overload: your mind goes blank, words don't come out, and it gets hard to think clearly. That pushes people towards avoidance, which makes the next situation even scarier.</p>
<div class="callout glass"><p><strong>Starting question:</strong> How might I help first-year university students manage social anxiety during academic social situations?</p></div>
"""))
    S.append(("Research", f"""
<p>I started with desk research into social anxiety and how it affects participation, including Clark and Wells' cognitive model, CBT, coping cards (Beck), implementation intentions (Gollwitzer), self-efficacy (Bandura) and Fogg's behaviour model.</p>
<p>Then I ran six semi-structured interviews with first-year students from different programmes: five one-on-one and one mini focus group with three people.</p>
<p>At my midterm, my tutors told me the research was too broad. Instead of starting over, I went back to the interviews and looked for patterns. Three came up again and again:</p>
<ul>
<li><strong>Fear of being judged:</strong> not being liked, disappointing people, looking incompetent.</li>
<li><strong>Cognitive overload:</strong> the most consistent one. Minds going blank in the moment.</li>
<li><strong>Avoidance:</strong> skipping questions in class or not contacting the university, even when it mattered.</li>
</ul>
<p class="quote">“I just didn't have words in my mouth.”</p>
<p>That blank-mind moment became the thing worth designing for, because it pointed at a specific moment where a product could actually help.</p>
"""))
    S.append(("Defining the problem", """
<p>I mapped the experience of Alicia, a 19-year-old first-year persona, across four phases: the build-up and overthinking, the panic right before speaking, dissociation and overload during the interaction, and rumination and avoidance afterwards.</p>
<div class="callout glass"><p>First-year students with social anxiety can experience cognitive overload during academic social situations, causing their minds to go blank. This makes participation difficult and reinforces avoidance.</p></div>
<p>Talking to Dr Corine Dijk changed my direction. Something that feels comforting in the short term, like a grounding object, can become a safety behaviour that keeps anxiety going. So instead of only making people feel comfortable, I wanted to help them build real confidence through small behavioural experiments.</p>
"""))
    S.append(("Exploring ideas", f"""
<p>My first concept was a digital journal for the study start weeks. Feedback showed I was trying to solve too many problems at once, so I narrowed down and explored three new directions: a physical booklet of scripts, a digital tool with personal coping cards, and a grounding object.</p>
<p>I tested these with three students. The grounding object got the strongest first reaction because it takes almost no effort, but they also said they needed help when their mind actually went blank: a low-key cheat sheet. That pushed me towards digital coping cards that are easy to reach.</p>
{gallery(pf, [("shark-wf1-1","Early wireframe of the Shark home screen with cards","First iteration"),("shark-wf1-3","Early wireframe of the card building step",""),("shark-wf1-4","Early wireframe showing three coping prompts",""),("shark-wf1-6","Early wireframe of the reflection step","")])}
"""))
    S.append(("Designing Shark", f"""
<p>I named it Shark after “shark mentality”: keep moving, even when it's uncomfortable. The six-word story became my guide for every decision: <em>Keep moving forward, even in deep water.</em></p>
<h3>Three steps</h3>
<ul>
<li><strong>Create a card:</strong> pick the situation type, name it, set a time.</li>
<li><strong>Check in:</strong> write down what you expect and rate how anxious you feel. This is the prediction part of a behavioural experiment.</li>
<li><strong>Make the coping card:</strong> fill in three if-then prompts, like “If my mind goes blank, I will say…”, with suggested answers for when words are hard to find.</li>
</ul>
<p>After the event, you come back and reflect on what actually happened compared with what you predicted. That's how you collect evidence against the anxious thoughts.</p>
{gallery(pf, [("shark-wf2-9","Onboarding screen wireframe with the Shark tagline","Second iteration: onboarding"),("shark-wf2-3","Step one wireframe: choosing the situation",""),("shark-wf2-5","Step three wireframe: three if-then prompts",""),("shark-wf2-6","Reflection wireframe comparing prediction and reality","")])}
"""))
    S.append(("Testing &amp; iterating", f"""
<p>I sketched low-fidelity screens in Figma and used Claude Code to turn them into a clickable web app, so I could test the idea before spending time on visuals. I tested it individually with four first-year students at NHL Stenden.</p>
<div class="stat-row"><div class="stat glass"><strong>6/7</strong>average concept appeal</div><div class="stat glass"><strong>5/7</strong>average likelihood of use</div></div>
<p>Students got the concept and liked the prediction and reflection steps most. But three out of four were confused by the first step (what am I naming?), the suggestions needed clearer cues, and some worried they'd forget to open the app when it mattered.</p>
<p>So for iteration two I added onboarding with an example card, simplified steps, used the COM-B model to think about capability, opportunity and motivation, and added a <strong>home-screen widget</strong> so the card lives where people already are. Dr Dijk reviewed it again and pointed out that the reflection should explicitly compare the prediction with what happened, so I made that comparison clearer.</p>
<p>These are concept-test results with a small group, not proof of clinical effect.</p>
"""))
    S.append(("Visual identity", f"""
<p>I wanted Shark to feel like a quiet, non-judgmental space. The palette mixes Dusk Teal, Soft Bondi and Sea Glass Mint, with Warm Clay for the more personal, emotional moments. I also designed the logo, typography and components.</p>
{figure(pf, "shark-mock-2", "Several Shark screens laid out on a mint background", "High-fidelity screens")}
{gallery(pf, [("shark-final-5","Final reflection screen asking if the prediction came true",""),("shark-final-6","Phone home screen with the Shark coping card widget","The home-screen widget"),("shark-mock-7","Shark onboarding screen on a phone over deep water","")], "200px")}
"""))
    S.append(("Outcome &amp; what I learned", """
<p>The result is a high-fidelity product concept with interactive prototypes: brand identity, the three-step card flow, if-then prompts, a pre-event check-in, post-event reflection, the widget concept, HTML prototypes and a Figma prototype. It's a tested prototype, not a launched app.</p>
<p>The biggest lesson: narrow the problem before jumping to solutions. Going back to my interviews and looking for patterns, instead of trying to prove my first idea right, was the turning point.</p>
<p>I also learned how much responsibility comes with designing for mental health. Something that feels helpful isn't always good long term, and working with experts challenged my assumptions in the best way.</p>
<p>Next, I'd test Shark in realistic situations like simulated presentations, with more students, to see if people actually reach for their cards when anxiety peaks.</p>
"""))
    case_page(p, facts, S, "shark-mock-1", "A hand holding a phone showing the Shark app in a dark room",
              video={"file": "shark_movie.mp4", "src": "shark-movie.mp4", "poster": "shark-movie-poster.jpg", "length": "0:56", "label": "Shark app video",
                     "desc": "A 56-second video with music and no narration. It walks through the Shark app: onboarding, picking an upcoming stressful event, writing coping responses, reflecting on the prediction afterwards, the list of saved cards, and pinning a card as a home-screen widget. It ends with the line: An app for social anxiety, by Keira de Freitas."})

def build_troost():
    p = PROJECTS[1]; pf = "../../"
    facts = [
        ("My role", "Concept development"),
        ("Type", "Collaborative academic project"),
        ("Year", "2025"),
        ("Focus", e(p["discipline"])),
    ]
    S = []
    S.append(("The context", """
<p>TroostOnline is a digital grief-support platform for children aged 9 to 13 who have experienced loss, and for the adults who support them: parents, guardians and teachers. The TroostOnline team asked for help with their existing website, and I worked on it together with a teammate.</p>
<p>The challenge was designing for two very different audiences. Children needed something approachable and reassuring. Adults needed information that felt trustworthy and practical. And because the topic is so sensitive, everything had to feel supportive without being intrusive.</p>
"""))
    S.append(("Research", """
<p>I interviewed two childhood trauma experts, ran a co-creation session with a social worker, and held a testing session to see how children might interact with the features.</p>
<ul>
<li><strong>Emotional safety and autonomy:</strong> children shouldn't be pushed to share. They need to engage at their own pace.</li>
<li><strong>Empathy plus clarity:</strong> kids need to feel understood, but also need clear, direct guidance.</li>
<li><strong>Indirect expression helps:</strong> in the co-creation session, children could project feelings onto a plush toy. That inspired a mascot for emotional check-ins.</li>
<li><strong>You're not alone:</strong> seeing other people's messages could be comforting, and meaningful enough to come back to.</li>
<li><strong>Adults need practical resources</strong> to feel confident supporting a child.</li>
</ul>
"""))
    S.append(("Light a Star", f"""
<p>Children can light a star by writing a message to someone they miss, and explore stars left by other children. It creates a shared space for remembrance and a quiet sense that you're not alone. I also explored using coordinates so every star has its own place in the sky, which makes it feel more personal.</p>
{gallery(pf, [("troost-wf-1","Wireframe of the Light a Star homepage with a message form","Wireframe: homepage"),("troost-wf-3","Wireframe showing a posted message and the message form","Wireframe: lighting a star"),("troost-wf-2","Wireframe of a posted star message","Wireframe: star posted"),("troost-wf-4","Wireframe of the sharing option for a star","Wireframe: sharing a star")], "240px")}
<h3>The design</h3>
<p>From the wireframes I designed the feature itself: a dark night sky where each message becomes a star, with soft colourful message bubbles so it feels warm instead of heavy.</p>
{gallery(pf, [("troost-star-1","Light a Star design: a form to write a message to someone you miss, on a starry sky","Writing a message"),("troost-star-2","Light a Star design: confirmation that your star is lit, with its coordinates","Your star is lit"),("troost-star-3","Light a Star design: messages from other children floating in the sky","Reading other stars")], "220px")}
<p>The wider platform was organised so different emotional needs had their own place: a feelings check-in with a mascot on the homepage, Light a Star, short relatable video snippets from other children (Samen Sterk), and a resource library for parents.</p>
"""))
    S.append(("Testing &amp; handoff", """
<p>Feedback helped refine interactions: resource cards were changed because the original plus button confused people, and resource pages were tightened so important information stood out.</p>
<p>I handed over the initial structure, wireframes, the Light a Star design and colour and typography recommendations. The platform is meant to support children, not replace professional help.</p>
"""))
    S.append(("It went live", f"""
<p>Light a Star is now live on troostonline.nl as star messages: children write a message, get their own coordinates, and can find their star again later.</p>
{gallery(pf, [("troost-live-4","The live TroostOnline site: Find your star message, with star tags hanging from a purple sky","Find your star message"),("troost-live-3","The live TroostOnline site: a popup explaining how star messages work","How it works"),("troost-live-2","The live TroostOnline site: the form to write a star message","Writing a star message")], "280px")}
<p class="credit">Live on troostonline.nl. The final visual design of the website was made by another designer, building on my concept and wireframes.</p>
"""))
    S.append(("What I learned", """
<p>This project taught me to design beyond function. A feature can be technically simple and still feel uncomfortable or overwhelming, so I had to think about how people feel while using it.</p>
<p>Talking to experts helped me avoid designing from assumptions. Looking back, I'd involve children more directly throughout the process and do more usability testing with both audiences.</p>
<p>Good UX isn't only about completing tasks. It's about making people feel safe, understood and supported.</p>
"""))
    case_page(p, facts, S, "troost-mockup", "A laptop on a study desk showing the Light a Star screen: a starry sky with a form to write a message to someone you miss")

# ---------------------------------------------------------------- about
CITIES = [  # name, lat, lon, colour, text
    ("Madrid", 40.42, -3.70, "#B8FF2E", "Where I'm from, and home again. I'm doing my Master's in UX at UDIT here."),
    ("Leeuwarden", 53.20, 5.80, "#ffe066", "Where I studied Communication &amp; Multimedia Design at NHL Stenden."),
    ("Amsterdam", 52.37, 4.90, "#b48cff", "Where I did my internship."),
    ("Copenhagen", 55.68, 12.57, "#7cf0b0", "Where I spent my exchange semester."),
]

def globe_svg():
    # orthographic projection centred on western Europe, zoomed in
    lat0, lon0, R, cx, cy = math.radians(48), math.radians(4), 520, 160, 160
    def proj(lat, lon):
        la, lo = math.radians(lat), math.radians(lon)
        x = R * math.cos(la) * math.sin(lo - lon0)
        y = R * (math.cos(lat0) * math.sin(la) - math.sin(lat0) * math.cos(la) * math.cos(lo - lon0))
        return cx + x, cy - y
    lines = []
    for lat in range(30, 71, 5):
        pts = [proj(lat, lon) for lon in range(-30, 41, 2)]
        lines.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts))
    for lon in range(-30, 41, 5):
        pts = [proj(lat, lon) for lat in range(28, 72, 2)]
        lines.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts))
    pins = ""
    nudge = {"Amsterdam": (-6, 6), "Leeuwarden": (6, -6)}  # they're close; keep both visible
    for name, la, lo, col, _ in CITIES:
        x, y = proj(la, lo); dx, dy = nudge.get(name, (0, 0))
        pins += f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="8" fill="{col}" stroke="#fff" stroke-width="3"/>'
    return (f'<svg viewBox="0 0 320 320" role="img" aria-label="A glossy globe with pins on Madrid, Leeuwarden, Amsterdam and Copenhagen">'
            f'<path d="{" ".join(lines)}" fill="none" stroke="#ffffff" stroke-opacity=".35" stroke-width="1"/>{pins}</svg>')

# ---------------------------------------------------------------- about
def build_about():
    pf = "../"
    places = "".join(f'<li><span class="pin" style="background:{c}" aria-hidden="true"></span><span><strong>{n}</strong><span class="t">{t}</span></span></li>' for n, _, _, c, t in CITIES)
    flip = (f'<button type="button" class="flip" data-real="{pf}assets/img/about-real.jpg" aria-pressed="false" '
            f'aria-label="Doll version of Keira. Press to see the real photo">'
            f'<img class="flip-base" src="{pf}assets/img/avatar.jpg" alt="" width="770" height="800">'
            f'<canvas class="flip-cv" aria-hidden="true"></canvas>'
            f'</button>')
    portrait = win("keira_doll.png", flip, cls="portrait win--purple is-doll", body_cls="win-body--flush", tag="div")
    intro = win("about_me.txt", f"""        <h1>Hi! I'm Keira</h1>
        <p class="lede">I'm an emerging UX/UI designer from Madrid. I care about how a product works <em>and</em> how it feels to use it.</p>
        <p>I studied Communication &amp; Multimedia Design at NHL Stenden in the Netherlands, and I'm now doing the Master's in User Experience for the Design of Digital Products and Services at UDIT. Living between Spain, the Netherlands and Denmark made me adaptable and curious about different ways of thinking. I speak Spanish, English and Dutch.</p>
        <p>I'm at the start of my UX career, so you won't find a huge pile of projects here. What you will find is how I think: how I listen to people, narrow a problem down, and turn it into something useful.</p>
        <p style="margin-top:1.4rem"><a class="btn btn--lime btn--caps" href="{pf}assets/CV-Keira-de-Freitas.pdf" download>Download my CV <span class="visually-hidden">(PDF)</span></a></p>""",
        cls="win--blue", label="About me")
    where = win("mrs_worldwide.map", f"""<h2>Places that shaped me</h2>
        <div class="places"><div class="globe">{globe_svg()}</div><ul class="place-list">{places}</ul></div>""",
        cls="reveal", label="Places that shaped me")
    exp = win("experience.txt", """<h2>My CV, but cuter</h2>
        <ul class="exp-list">
          <li><h3>Student Assistant, Communication &amp; Marketing at NHL Stenden</h3><p class="exp-date">Dec 2025 – Jul 2026</p><p>Social media and content for students, plus presenting and hosting. Instagram grew from about 19.7K to 29.9K followers during my time there.</p></li>
          <li><h3>Visual Design Intern at KLM Engineering &amp; Maintenance</h3><p class="exp-date">Feb – Jul 2025</p><p>Onboarding communication, campaign materials, newsletters, dashboards and employee resources. It showed me how design makes information more accessible.</p></li>
          <li><h3>Tools</h3><p>Figma, FigJam, Framer, Adobe Illustrator, Photoshop and InDesign, Miro, Canva, and vibe coding (Claude Code).</p></li>
        </ul>""", cls="reveal", body_cls="win-body--tint", label="Experience")
    body = f"""{header(pf, "about")}
<main id="main" class="desk">
  <div class="about-grid">{portrait}{intro}</div>
  <div class="about-row">{where}{exp}</div>
</main>
{footer(pf, "about_me.txt")}""".replace("</body>", f'<script src="{pf}assets/globe.js" defer></script>\n</body>', 1)
    write("about/index.html", head("About · Keira de Freitas", "About Keira de Freitas, UX/UI designer in Madrid.", pf) + body)

# ---------------------------------------------------------------- contact
def build_contact():
    pf = "../"
    w = win("new message! (1)", f"""<div style="text-align:center;max-width:720px;margin:0 auto">{ENVELOPE}
        <h1 style="margin-top:.4em">Let's talk!</h1>
        <p class="lede" style="margin:0 auto 1.6rem">I'm looking to grow as a Junior UX/UI Designer in a team where I can learn, contribute ideas and work on meaningful products. Whether it's about a project, a question about my work or a role, I'd love to hear from you.</p>
        <p style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center"><a class="btn btn--lime btn--caps" href="mailto:{EMAIL}">Send me an email</a><a class="btn btn--glass btn--caps" href="{LINKEDIN}" rel="noopener">LinkedIn</a></p>
        <p class="copy-line">or copy my email: <button type="button" class="copy-mini copy-email" data-email="{EMAIL}" aria-label="Copy my email address, {EMAIL}">{EMAIL} <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></p>
        <p class="copy-status visually-hidden" role="status" aria-live="polite"></p>
      </div>""", body_cls="win-body--tint", label="Contact")
    body = f"""{header(pf, "contact")}
<main id="main" class="desk contact-desk" style="max-width:1000px">{w}</main>
{footer(pf, "new message! (1)")}"""
    write("contact/index.html", head("Contact · Keira de Freitas", "Get in touch with Keira de Freitas.", pf) + body)

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ec4db6"/><stop offset="1" stop-color="#A0006C"/></linearGradient></defs><rect x="4" y="4" width="56" height="56" rx="14" fill="url(#g)" stroke="#fff" stroke-width="3"/><ellipse cx="32" cy="17" rx="22" ry="10" fill="#fff" opacity=".5"/><text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="34" fill="#fff">K</text></svg>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(SRC, "style.css"), os.path.join(ROOT, "assets/style.css"))
    shutil.copy(os.path.join(SRC, "site.js"), os.path.join(ROOT, "assets/site.js"))
    for c in ("cursor-arrow.svg", "cursor-hand.svg", "sparkles.svg", "globe.js"):
        shutil.copy(os.path.join(SRC, c), os.path.join(ROOT, "assets", c))
    shutil.copy(os.path.join(SRC, "favicon.svg"), os.path.join(ROOT, "assets/favicon.svg"))
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    build_home(); build_work(); build_shark(); build_troost(); build_about(); build_contact()
    print("Built into", ROOT)
