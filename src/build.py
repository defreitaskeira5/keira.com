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
        "summary": "How do you face the moments social anxiety makes you want to avoid? My bachelor's graduation project, Shark, helps first-year students with social anxiety prepare personal coping cards before stressful moments in class.",
        "discipline": "UX/UI Design, Research, Prototyping",
        "year": "2026",
        "cover": "shark-mock-6",
        "cover_alt": "Shark app open on a phone, resting on rippling deep blue water",
        "featured": True,
    },
    {
        "slug": "troostonline",
        "title": "TroostOnline",
        "summary": "A night sky full of messages for people who are missed. I co-developed Light a Star to help grieving children feel less alone. It's now live on TroostOnline.",
        "discipline": "Concept Development, UX Research",
        "year": 2025,
        "cover": "troost-mockup",
        "cover_alt": "A laptop on a study desk showing the Light a Star screen: a starry sky with a form to write a message to someone you miss",
        "featured": False,
    },
    # Placeholders: replace with real projects (set "placeholder": False and add a case study page)
    {
        "slug": "new_project", "title": "Coming soon", "placeholder": True,
        "summary": "I'm working on a digital solution that helps South Americans move to Spain. Stay tuned!",
        "discipline": "UX/UI Design", "year": None, "cover": None, "cover_alt": "", "featured": False,
    },
]

# ---------------------------------------------------------------- layout
# ---------------------------------------------------------------- window helper
def win(title, body, cls="", body_cls="", tag="section", label=None, foot="", attrs="", close=False, maxi=False):
    """A Y2K desktop window. The filename title bar is decoration; real headings live inside.
    close / maxi turn the close and maximise buttons into working buttons."""
    lab = f' aria-label="{e(label)}"' if label else ""
    i_min = '<svg viewBox="0 0 10 10"><path d="M2 8h6"/></svg>'
    i_max = '<svg viewBox="0 0 10 10"><rect x="2" y="2" width="6" height="6"/></svg>'
    i_x = '<svg viewBox="0 0 10 10"><path d="M2 2l6 6M8 2l-6 6"/></svg>'
    b_min = f'<span aria-hidden="true">{i_min}</span>'
    b_max = (f'<button type="button" class="wc wc-max" aria-pressed="false" aria-label="Maximise {e(title)}">{i_max}</button>'
             if maxi else f'<span aria-hidden="true">{i_max}</span>')
    b_x = (f'<button type="button" class="wc wc-close" aria-label="Close {e(title)}">{i_x}</button>'
           if close else f'<span aria-hidden="true">{i_x}</span>')
    live = close or maxi
    bar_hidden = "" if live else ' aria-hidden="true"'
    t_hidden = ' aria-hidden="true"' if live else ""
    return f"""<{tag} class="win {cls}"{lab}{attrs}>
  <div class="win-bar"{bar_hidden}><span class="win-title"{t_hidden}>{e(title)}</span><span class="win-ctrls">{b_min}{b_max}{b_x}</span></div>
  <div class="win-body {body_cls}">{body}</div>{f'<div class="win-foot">{foot}</div>' if foot else ''}
</{tag}>"""

def desk_icon(target, label, icon):
    """Shown in place of a closed window; clicking it opens the window again."""
    return (f'<button type="button" class="desk-icon desk-icon--{target}" data-opens="{target}" hidden>'
            f'<span class="desk-icon-img" aria-hidden="true">{icon}</span>'
            f'<span class="desk-icon-label">{e(label)}</span><span class="visually-hidden"> (open window)</span></button>')

ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.3V17h16V7.3l-8 5.4-8-5.4zM5.6 7l6.4 4.3L18.4 7H5.6z"/></svg>'
ICON_IN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3V9.5zm6.5 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4V9.5z"/></svg>'
ENVELOPE = '<svg class="envelope" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 12" width="64" height="48" shape-rendering="crispEdges" aria-hidden="true"><path fill="currentColor" d="M1 0h14v1H1zm-1 1h1v10H0zm15 0h1v10h-1zM2 2h1v1H2zm11 0h1v1h-1zM3 3h1v1H3zm9 0h1v1h-1zM4 4h1v1H4zm7 0h1v1h-1zM5 5h1v1H5zm5 0h1v1h-1zM6 6h4v1H6zM1 11h14v1H1zM1 10h1v1H1zm1-1h1v1H2zm1-1h1v1H3zm1-1h1v1H4zM14 10h1v1h-1zm-1-1h1v1h-1zm-1-1h1v1h-1zm-1-1h1v1h-1z"/><path fill="#E10098" d="M5.5 5h2v1h-2zm3 0h2v1h-2zM5.5 6h5v1h-5zm1 1h3v1h-3zm1 1h1v1h-1z"/></svg>'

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
          {link("Say hi", "contact/index.html", "contact")}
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
      <h2>Keep in touch :)</h2>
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
             cls="w-me win--purple", body_cls="win-body--flush", label="About me", close=True, maxi=True, attrs=' data-win="me"',
             foot=f'<a class="btn btn--glass btn--sm btn--caps" href="about/index.html">About me</a>')
    msg = win("new message! (1)", f"""{ENVELOPE}<h2 class="visually-hidden">Contact</h2>
      <p>I'm looking for a UX/UI internship or junior role. Want to write back?</p>
      <a class="btn btn--lime btn--sm btn--caps" href="contact/index.html">Say hi</a>""",
              cls="w-msg", body_cls="win-body--tint", label="New message", close=True, maxi=True, attrs=' data-win="msg"')
    welcome = win("welcome!!!.png", f"""
      <h1 class="type-h1"><span class="visually-hidden">Hi! I'm Keira. I turn questions into designs that are easy to use.</span><span aria-hidden="true"><span class="type-line"><span class="typed" data-text="Hi! I'm Keira">Hi! I'm Keira</span><span class="caret"></span></span><span class="type-rest">I turn questions into designs that are easy to use.</span></span></h1>
      <p class="welcome-sub">UX/UI designer based in Madrid.</p>
      <p><a class="btn btn--lime btn--caps" href="work/index.html">View my work</a></p>
      <div class="statusbar"><span class="sb-cell sb-deco" aria-hidden="true"><svg viewBox="0 0 11 7" shape-rendering="crispEdges"><rect x="0" y="0" width="1" height="1" fill="#12001F"/><rect x="1" y="0" width="1" height="1" fill="#12001F"/><rect x="2" y="0" width="1" height="1" fill="#12001F"/><rect x="3" y="0" width="1" height="1" fill="#12001F"/><rect x="4" y="0" width="1" height="1" fill="#12001F"/><rect x="5" y="0" width="1" height="1" fill="#12001F"/><rect x="6" y="0" width="1" height="1" fill="#12001F"/><rect x="7" y="0" width="1" height="1" fill="#12001F"/><rect x="8" y="0" width="1" height="1" fill="#12001F"/><rect x="9" y="0" width="1" height="1" fill="#12001F"/><rect x="10" y="0" width="1" height="1" fill="#12001F"/><rect x="0" y="1" width="1" height="1" fill="#12001F"/><rect x="1" y="1" width="1" height="1" fill="#12001F"/><rect x="2" y="1" width="1" height="1" fill="#ffffff"/><rect x="3" y="1" width="1" height="1" fill="#ffffff"/><rect x="4" y="1" width="1" height="1" fill="#ffffff"/><rect x="5" y="1" width="1" height="1" fill="#ffffff"/><rect x="6" y="1" width="1" height="1" fill="#ffffff"/><rect x="7" y="1" width="1" height="1" fill="#ffffff"/><rect x="8" y="1" width="1" height="1" fill="#ffffff"/><rect x="9" y="1" width="1" height="1" fill="#12001F"/><rect x="10" y="1" width="1" height="1" fill="#12001F"/><rect x="0" y="2" width="1" height="1" fill="#12001F"/><rect x="1" y="2" width="1" height="1" fill="#ffffff"/><rect x="2" y="2" width="1" height="1" fill="#12001F"/><rect x="3" y="2" width="1" height="1" fill="#ffffff"/><rect x="4" y="2" width="1" height="1" fill="#ffffff"/><rect x="5" y="2" width="1" height="1" fill="#ffffff"/><rect x="6" y="2" width="1" height="1" fill="#ffffff"/><rect x="7" y="2" width="1" height="1" fill="#ffffff"/><rect x="8" y="2" width="1" height="1" fill="#12001F"/><rect x="9" y="2" width="1" height="1" fill="#ffffff"/><rect x="10" y="2" width="1" height="1" fill="#12001F"/><rect x="0" y="3" width="1" height="1" fill="#12001F"/><rect x="1" y="3" width="1" height="1" fill="#ffffff"/><rect x="2" y="3" width="1" height="1" fill="#ffffff"/><rect x="3" y="3" width="1" height="1" fill="#12001F"/><rect x="4" y="3" width="1" height="1" fill="#ffffff"/><rect x="5" y="3" width="1" height="1" fill="#ffffff"/><rect x="6" y="3" width="1" height="1" fill="#ffffff"/><rect x="7" y="3" width="1" height="1" fill="#12001F"/><rect x="8" y="3" width="1" height="1" fill="#ffffff"/><rect x="9" y="3" width="1" height="1" fill="#ffffff"/><rect x="10" y="3" width="1" height="1" fill="#12001F"/><rect x="0" y="4" width="1" height="1" fill="#12001F"/><rect x="1" y="4" width="1" height="1" fill="#ffffff"/><rect x="2" y="4" width="1" height="1" fill="#ffffff"/><rect x="3" y="4" width="1" height="1" fill="#ffffff"/><rect x="4" y="4" width="1" height="1" fill="#12001F"/><rect x="5" y="4" width="1" height="1" fill="#E10098"/><rect x="6" y="4" width="1" height="1" fill="#12001F"/><rect x="7" y="4" width="1" height="1" fill="#ffffff"/><rect x="8" y="4" width="1" height="1" fill="#ffffff"/><rect x="9" y="4" width="1" height="1" fill="#ffffff"/><rect x="10" y="4" width="1" height="1" fill="#12001F"/><rect x="0" y="5" width="1" height="1" fill="#12001F"/><rect x="1" y="5" width="1" height="1" fill="#ffffff"/><rect x="2" y="5" width="1" height="1" fill="#ffffff"/><rect x="3" y="5" width="1" height="1" fill="#ffffff"/><rect x="4" y="5" width="1" height="1" fill="#ffffff"/><rect x="5" y="5" width="1" height="1" fill="#12001F"/><rect x="6" y="5" width="1" height="1" fill="#ffffff"/><rect x="7" y="5" width="1" height="1" fill="#ffffff"/><rect x="8" y="5" width="1" height="1" fill="#ffffff"/><rect x="9" y="5" width="1" height="1" fill="#ffffff"/><rect x="10" y="5" width="1" height="1" fill="#12001F"/><rect x="0" y="6" width="1" height="1" fill="#12001F"/><rect x="1" y="6" width="1" height="1" fill="#12001F"/><rect x="2" y="6" width="1" height="1" fill="#12001F"/><rect x="3" y="6" width="1" height="1" fill="#12001F"/><rect x="4" y="6" width="1" height="1" fill="#12001F"/><rect x="5" y="6" width="1" height="1" fill="#12001F"/><rect x="6" y="6" width="1" height="1" fill="#12001F"/><rect x="7" y="6" width="1" height="1" fill="#12001F"/><rect x="8" y="6" width="1" height="1" fill="#12001F"/><rect x="9" y="6" width="1" height="1" fill="#12001F"/><rect x="10" y="6" width="1" height="1" fill="#12001F"/></svg> 1 new message</span><span class="sb-cell sb-deco" aria-hidden="true"><svg viewBox="0 0 7 6" shape-rendering="crispEdges"><rect x="1" y="0" width="1" height="1" fill="#12001F"/><rect x="2" y="0" width="1" height="1" fill="#12001F"/><rect x="4" y="0" width="1" height="1" fill="#12001F"/><rect x="5" y="0" width="1" height="1" fill="#12001F"/><rect x="0" y="1" width="1" height="1" fill="#12001F"/><rect x="1" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="2" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="3" y="1" width="1" height="1" fill="#12001F"/><rect x="4" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="5" y="1" width="1" height="1" fill="#FF8AD8"/><rect x="6" y="1" width="1" height="1" fill="#12001F"/><rect x="0" y="2" width="1" height="1" fill="#12001F"/><rect x="1" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="2" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="3" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="4" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="5" y="2" width="1" height="1" fill="#FF8AD8"/><rect x="6" y="2" width="1" height="1" fill="#12001F"/><rect x="1" y="3" width="1" height="1" fill="#12001F"/><rect x="2" y="3" width="1" height="1" fill="#FF8AD8"/><rect x="3" y="3" width="1" height="1" fill="#FF8AD8"/><rect x="4" y="3" width="1" height="1" fill="#FF8AD8"/><rect x="5" y="3" width="1" height="1" fill="#12001F"/><rect x="2" y="4" width="1" height="1" fill="#12001F"/><rect x="3" y="4" width="1" height="1" fill="#FF8AD8"/><rect x="4" y="4" width="1" height="1" fill="#12001F"/><rect x="3" y="5" width="1" height="1" fill="#12001F"/></svg> Online</span><span class="sb-cell sb-open"><svg aria-hidden="true" viewBox="0 0 4 4" shape-rendering="crispEdges"><rect x="1" y="0" width="1" height="1" fill="#3d7a00"/><rect x="2" y="0" width="1" height="1" fill="#3d7a00"/><rect x="0" y="1" width="1" height="1" fill="#3d7a00"/><rect x="1" y="1" width="1" height="1" fill="#B8FF2E"/><rect x="2" y="1" width="1" height="1" fill="#B8FF2E"/><rect x="3" y="1" width="1" height="1" fill="#3d7a00"/><rect x="0" y="2" width="1" height="1" fill="#3d7a00"/><rect x="1" y="2" width="1" height="1" fill="#B8FF2E"/><rect x="2" y="2" width="1" height="1" fill="#B8FF2E"/><rect x="3" y="2" width="1" height="1" fill="#3d7a00"/><rect x="1" y="3" width="1" height="1" fill="#3d7a00"/><rect x="2" y="3" width="1" height="1" fill="#3d7a00"/></svg> Open to work</span></div>""",
              cls="w-welcome win--blue", label="Welcome", maxi=True)
    latest = win(f"featured_work/{feat['slug']}.png", f"""<div class="latest">
      <div class="latest-pic">{pic(pf, feat["cover"], feat["cover_alt"])}</div>
      <div>
        <h2>Featured work: {e(feat["title"])}</h2>
        <p>{e(feat["summary"])}</p>
        <a class="btn btn--lime btn--caps" href="work/{feat["slug"]}/index.html">Read the case study<span class="visually-hidden">: {e(feat["title"])}</span></a>
      </div></div>""", cls="reveal", label="Featured work")
    body = f"""{header(pf, "home")}
<main id="main" class="desk">
  <div class="home-grid">{me}{desk_icon("me", "me.png", f'<img src="{pf}assets/img/avatar.jpg" alt="" width="48" height="48">')}{msg}{desk_icon("msg", "new message! (1)", ENVELOPE)}{welcome}</div>
  <div class="home-row">{latest}</div>
</main>
{footer(pf)}"""
    write("index.html", head("Keira de Freitas, UX/UI Designer", "Portfolio of Keira de Freitas, a UX/UI designer based in Madrid.", pf) + body)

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
      <p class="lede">Here's a little peek into how I work. Click a project to open its full case study.</p>
      <ul class="work-grid">{items}</ul>""",
      cls="page-intro win--blue", label="Work", maxi=True)
    body = f"""{header(pf, "work")}
<main id="main" class="desk">
  {intro}
</main>
{footer(pf, "keira's_projects")}"""
    write("work/index.html", head("Work by Keira de Freitas", "Case studies by Keira de Freitas, UX/UI designer in Madrid.", pf) + body)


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
def case_page(p, facts, sections, hero_img, hero_alt, video=None, result=None):
    pf = "../../"
    facts_html = "".join(f"<div><dt>{e(k)}</dt><dd>{v}</dd></div>" for k, v in facts)
    secs = ""
    for i, sec in enumerate(sections, 1):
        title, content = sec[0], sec[1]
        media = f'<div class="sec-media">{sec[2]}</div>' if len(sec) > 2 and sec[2] else ""
        secs += f"""<section class="case-section" aria-labelledby="s{i}">
  <div><span class="num">{i:02d}</span><h2 id="s{i}">{title}</h2></div>
  <div class="prose">{content}</div>{media}
</section>"""
    others = [o for o in PROJECTS if o["slug"] != p["slug"] and not o.get("placeholder")]
    more = "".join(f"<li>{tile(o, pf, heading='h3')}</li>" for o in others)
    intro = win(f"{p['slug']}_case_study.doc", f"""<p><a href="{pf}work/index.html">← All work</a></p>
        <h1>{e(p["title"])}</h1><p class="lede">{e(p["summary"])}</p>{f'<p class="result-line"><strong>{result[0]}:</strong> {result[1]}</p>' if result else ''}""", cls="win--blue", label="Project introduction")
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
    write(f"work/{p['slug']}/index.html", head(f"{p['title']}, a case study by Keira de Freitas", p["summary"], pf) + body)

def gallery(pf, items, minw="150px"):
    figs = "".join(f'<figure>{pic(pf, n, a)}{f"<figcaption>{e(c)}</figcaption>" if c else ""}</figure>' for n, a, c in items)
    return f'<div class="gallery" style="--min:{minw}">{figs}</div>'

def figure(pf, n, alt, cap):
    return f'<figure class="figure" style="margin:1.4em 0">{pic(pf, n, alt)}<figcaption>{e(cap)}</figcaption></figure>'
def build_shark():
    p = PROJECTS[0]; pf = "../../"
    facts = [
        ("My role", "Everything: research, concept, UX/UI, prototyping, testing and branding"),
        ("Type", "Graduation project"),
        ("Year", "2026"),
        ("Focus", e(p["discipline"])),
    ]
    S = []
    S.append(("Minds go blank in class", """
<p><strong>Who:</strong> first-year university students with social anxiety.<br>
<strong>What:</strong> in stressful moments, like speaking up or presenting, their minds go blank and the words don't come.<br>
<strong>Why it matters:</strong> they start avoiding those moments, and every next one feels scarier.</p>
"""))
    S.append(("Six interviews, one pattern", """
<p>I read up on social anxiety, then interviewed first-year students: five one-on-one and a mini focus group of three. When my tutors said my research was too broad, I went back to the interviews to look for patterns. The one that kept coming up was the blank mind.</p>
<p class="quote">“I just didn't have words in my mouth.”</p>
<p>I mapped it through Alicia, a 19-year-old first-year persona, from overthinking before class to replaying everything afterwards.</p>
"""))
    S.append(("Three decisions that shaped Shark", """
<h3>One moment, not all of social anxiety</h3>
<p>My first concept was a digital journal for the first weeks of university, but it tried to solve too many problems at once. I dropped it and focused on the moment a student's mind goes blank, because that's where a product can actually help.</p>
<h3>Confidence, not comfort</h3>
<p>Clinical psychologist Dr Corine Dijk pointed out that something comforting in the moment, like a grounding object, can turn into a safety behaviour that keeps anxiety going. So I designed for building real confidence through small experiments, not just feeling calmer.</p>
<h3>Cards, not a grounding object</h3>
<p>I tested three directions with three students: a booklet of scripts, a grounding object and digital coping cards. The grounding object got the best first reaction, but students said they needed help in the exact moment their mind went blank. So I chose coping cards that are always within reach.</p>
""", gallery(pf, [("shark-wf1-1-screen","First wireframe: home screen with a student's coping cards",""),("shark-wf1-3-screen","First wireframe: check-in step with a prediction",""),("shark-wf1-4-screen","First wireframe: card building with three if-then prompts",""),("shark-wf1-6-screen","First wireframe: reflection comparing prediction and what happened","")], "200px") + '<p class="gal-cap">First wireframes, the version I tested with students</p>'))
    S.append(("What testing showed", """
<p>I used Claude Code to turn my Figma wireframes into a clickable web app, so I could test the flow with students before spending time on visuals. Then I tested it one-on-one with four first-year students at NHL Stenden.</p>
<div class="stat-row"><div class="stat glass"><strong>6/7</strong>average concept appeal</div><div class="stat glass"><strong>5/7</strong>average likelihood of use</div></div>
<p>They liked the prediction and reflection steps most. But three out of four got stuck on the first step, so I added onboarding with an example card and simplified the steps. Some worried they'd forget to open the app, so I added a home-screen widget that keeps the card in sight.</p>
<p>These are concept-test results from a small group, not proof of clinical effect.</p>
""", gallery(pf, [("shark-wf2-9-screen","Second iteration wireframe: onboarding screen with the Shark tagline",""),("shark-wf2-3-screen","Second iteration wireframe: choosing the situation",""),("shark-wf2-5-screen","Second iteration wireframe: three if-then prompts",""),("shark-wf2-6-screen","Second iteration wireframe: reflection comparing prediction and reality","")], "200px") + '<p class="gal-cap">Second iteration, after testing</p>'))
    S.append(("The final design", """
<p>Shark helps students prepare for the moments their anxiety makes them want to avoid. Each card builds on CBT coping cards and adds two ideas from psychology: if-then prompts, so the words are ready when your mind goes blank (Gollwitzer), and a prediction you compare with what really happened, so every moment becomes evidence that you can handle it (Bandura). A home-screen widget keeps the card in sight when it matters.</p>
<p>I named it after “shark mentality”: keep moving, even when it's uncomfortable. Soft teals and mint keep it calm and free of judgement.</p>
""", f'<figure class="figure" style="margin:1.4em 0">{pic(pf, "shark-mock-2", "Several Shark screens laid out on a mint background")}</figure>'
   + gallery(pf, [("shark-final-5","Final reflection screen asking if the prediction came true",""),("shark-final-6","Phone home screen with the Shark coping card widget",""),("shark-mock-7","Shark app screen on a phone over deep water","")], "220px")))
    S.append(("What I learned", """
<p>The biggest lesson was to narrow the problem before jumping to solutions. Going back to my interviews, instead of trying to prove my first idea right, was the turning point. Designing for mental health also taught me that something that feels helpful isn't always good in the long run, and that I need both users and experts to get it right. Next, I'd test Shark in real situations, like practice presentations, to see if students reach for their cards when anxiety peaks.</p>
"""))
    case_page(p, facts, S, "shark-mock-1", "A hand holding a phone showing the Shark app in a dark room",
              video={"file": "shark_movie.mp4", "src": "shark-movie.mp4", "poster": "shark-movie-poster.jpg", "length": "0:56", "label": "Shark app video",
                     "desc": "A 56-second video with music and no narration. It walks through the Shark app: onboarding, picking an upcoming stressful event, writing coping responses, reflecting on the prediction afterwards, the list of saved cards, and pinning a card as a home-screen widget. It ends with the line: An app for social anxiety, by Keira de Freitas."},
              result=("Concept test", "four first-year students rated the idea 6/7 for appeal and 5/7 for how likely they'd use it."))

def build_troost():
    p = PROJECTS[1]; pf = "../../"
    facts = [
        ("My role", "Concept development"),
        ("Type", "Collaborative academic project"),
        ("Year", "2025"),
        ("Focus", e(p["discipline"])),
    ]
    S = []
    S.append(("Two audiences, one sensitive topic", """
<p><strong>Who:</strong> children aged 9 to 13 who have lost someone, and the parents, guardians and teachers who support them.<br>
<strong>What:</strong> TroostOnline, a grief-support platform, needed a website that works for both.<br>
<strong>Why it matters:</strong> children need something approachable and reassuring, adults need information they can trust, and on a topic this sensitive nothing can feel pushy.</p>
<p>I took this on together with a teammate.</p>
"""))
    S.append(("Listening to experts first", """
<p>Because of the sensitive topic and data protection laws, we couldn't involve children directly. So I learned from the people who work with them: I interviewed two childhood trauma experts and ran a co-creation session with a social worker. One thing kept coming back: children need to feel understood, but they shouldn't be pushed to share.</p>
"""))
    S.append(("Two decisions that shaped Light a Star", """
<h3>At their own pace, never pushed</h3>
<p>The experts told me children shouldn't be pushed to share. So instead of asking them how they feel, Light a Star lets them write a message to someone they miss, whenever they're ready, and it becomes a star in the sky.</p>
<h3>Other children's stars, so no one feels alone</h3>
<p>Seeing messages from others could make children feel less alone and give them a reason to come back. So in my concept, children could explore the stars other children had left, and each star got its own coordinates, so it has its own place in the sky.</p>
""", gallery(pf, [("troost-wf-1-screen","Wireframe of the Light a Star homepage with a message form",""),("troost-wf-3-screen","Wireframe showing a posted message and the message form",""),("troost-wf-2-screen","Wireframe of a posted star message",""),("troost-wf-4-screen","Wireframe of the sharing option for a star","")], "380px") + '<p class="gal-cap">Wireframes</p>'))
    S.append(("The design", """
<p>I designed Light a Star as a dark night sky where every message becomes a star, with soft, colourful message bubbles so it feels warm instead of heavy. Around it, the platform gives each need its own place, like short videos from other children (Samen Sterk) and a resource library for parents.</p>
<p>Feedback helped me refine it. People were confused by the plus button on the resource cards, so I changed it, and I tightened the resource pages so the important information stood out. I handed over the structure, the wireframes, the Light a Star design, and colour and typography recommendations.</p>
""", gallery(pf, [("troost-star-1","Light a Star design: a form to write a message to someone you miss, on a starry sky",""),("troost-star-2","Light a Star design: confirmation that your star is lit, with its coordinates",""),("troost-star-3","Light a Star design: messages from other children floating in the sky","")], "300px")))
    S.append(("It went live", """
<p>Light a Star is now live on troostonline.nl as star messages. Children write a message, get their own coordinates, and can find their star again later. Reading other children's stars didn't make it into the live version, so for now each child can only find their own.</p>
""", gallery(pf, [("troost-live-4","The live TroostOnline site: Find your star message, with star tags hanging from a purple sky",""),("troost-live-3","The live TroostOnline site: a popup explaining how star messages work",""),("troost-live-2","The live TroostOnline site: the form to write a star message","")], "300px")
   + '<p class="credit">Live on troostonline.nl. The final visual design of the website was made by another designer, building on my concept and wireframes.</p>'))
    S.append(("What I learned", """
<p>This project taught me to design beyond function. A feature can be simple and still feel uncomfortable or overwhelming, so I had to think about how people feel while they use it. Since we couldn't talk to children themselves, the experts were what kept me from designing on assumptions.</p>
"""))
    case_page(p, facts, S, "troost-mockup", "A laptop on a study desk showing the Light a Star screen: a starry sky with a form to write a message to someone you miss",
              result=("Outcome", "my concept is now live on troostonline.nl, with the final visual design by another designer."))

# ---------------------------------------------------------------- about
CITIES = [  # name, lat, lon, colour, text
    ("Madrid", 40.42, -3.70, "#B8FF2E", "Where I'm currently doing my Master's in Digital UX at UDIT."),
    ("Leeuwarden", 53.20, 5.80, "#ffe066", "Where I studied Communication &amp; Multimedia Design at NHL Stenden."),
    ("Amsterdam", 52.37, 4.90, "#b48cff", "Where I did my visual design internship at KLM."),
    ("Copenhagen", 55.68, 12.57, "#7cf0b0", "Where I did a minor in Digital Product Development."),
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
        <p class="lede">I'm a UX/UI designer from Madrid.</p>
      <p>When I'm not designing, I'm making videos, travelling or singing, so storytelling comes naturally to me. I bring that into my work, and I love presenting ideas and getting people excited about them. After living in Spain, the Netherlands and Denmark, I feel right at home in international teams, and I speak Spanish, English and Dutch.</p>
        <p style="margin-top:1.4rem"><a class="btn btn--lime btn--caps" href="{pf}assets/CV-Keira-de-Freitas.pdf" download>Download my CV <span class="visually-hidden">(PDF)</span></a></p>""",
        cls="win--blue", label="About me")
    where = win("mrs_worldwide.map", f"""<h2>Places that shaped me</h2>
        <div class="places"><div class="globe">{globe_svg()}</div><ul class="place-list">{places}</ul></div>""",
        cls="reveal", label="Places that shaped me")
    exp = win("experience.txt", """<h2>My CV, but cuter</h2>
        <ul class="exp-list">
          <li><h3>Student Assistant, Content Creator at NHL Stenden</h3><p class="exp-date">Dec 2025 – Jul 2026</p><p>I made social media content for students and did presenting and hosting. NHL Stenden's Instagram grew from about 19.7K to 29.9K followers while I was there.</p></li>
          <li><h3>Visual Design Intern at KLM Engineering &amp; Maintenance</h3><p class="exp-date">Feb – Jul 2025</p><p>I designed onboarding communication, campaign materials, newsletters, dashboards and employee resources. It showed me how good design makes information easier to understand and use.</p></li>
          <li><h3>Tools</h3><p>Figma, FigJam, Framer, Adobe Illustrator, Photoshop and InDesign, Miro, Canva, and vibe coding (Claude Code).</p></li>
        </ul>""", cls="reveal", body_cls="win-body--tint", label="Experience")
    body = f"""{header(pf, "about")}
<main id="main" class="desk">
  <div class="about-grid">{portrait}{intro}</div>
  <div class="about-row">{where}{exp}</div>
</main>
{footer(pf, "about_me.txt")}""".replace("</body>", f'<script src="{pf}assets/globe.js" defer></script>\n</body>', 1)
    write("about/index.html", head("About Keira de Freitas", "About Keira de Freitas, UX/UI designer in Madrid.", pf) + body)

# ---------------------------------------------------------------- contact
def build_contact():
    pf = "../"
    w = win("new message! (1)", f"""<div style="text-align:center;max-width:720px;margin:0 auto">{ENVELOPE}
        <h1 style="margin-top:.4em">Let's talk!</h1>
        <p class="lede" style="margin:0 auto 1.6rem">I'm looking for a UX/UI internship or junior role in a team where I can learn, bring ideas and work on products that matter. Got a project, a question about my work or a role in mind? I'd love to hear from you.</p>
        <p style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center"><a class="btn btn--lime btn--caps" href="mailto:{EMAIL}">Send me an email</a><a class="btn btn--glass btn--caps" href="{LINKEDIN}" rel="noopener">LinkedIn</a></p>
        <p class="copy-line">or copy my email: <button type="button" class="copy-mini copy-email" data-email="{EMAIL}" aria-label="Copy my email address, {EMAIL}">{EMAIL} <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></p>
        <p class="copy-status visually-hidden" role="status" aria-live="polite"></p>
      </div>""", body_cls="win-body--tint", label="Contact")
    body = f"""{header(pf, "contact")}
<main id="main" class="desk contact-desk" style="max-width:1000px">{w}</main>
{footer(pf, "new message! (1)")}"""
    write("contact/index.html", head("Contact Keira de Freitas", "Get in touch with Keira de Freitas.", pf) + body)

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
    import sys; sys.path.insert(0, SRC)
    import make_es
    left = make_es.build(ROOT)
    if left: print("Not translated yet:", left)
    print("Built into", ROOT)
