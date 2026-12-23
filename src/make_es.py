"""Builds the Spanish pages in /es/ from the finished English pages, using the ES dictionary in es.py.
Also turns the EN | ES switch into real links on both versions."""
import os, re
from bs4 import BeautifulSoup, Comment
from es import ES

PAGES = ["index.html", "work/index.html", "work/shark/index.html", "work/troostonline/index.html",
         "about/index.html", "contact/index.html"]
ATTRS = ["alt", "aria-label", "title", "content", "data-text"]
URL_ATTRS = ["href", "src", "srcset", "data-real", "poster"]

def _switch(soup, current, other_href, other_lang):
    box = soup.find(class_="lang")
    if not box: return
    on, off = ("EN", "ES") if current == "en" else ("ES", "EN")
    label = "Versión en español" if other_lang == "es" else "English version"
    box.clear()
    box.append(BeautifulSoup(
        f'<span class="lang-on" aria-current="true">{on}</span><span class="lang-sep" aria-hidden="true">|</span>'
        f'<a class="lang-link" href="{other_href}" hreflang="{other_lang}" lang="{other_lang}" aria-label="{label}">{off}</a>', "html.parser"))

def _alternates(soup, en_href, es_href):
    head = soup.find("head")
    if not head: return
    for l in head.find_all("link", rel="alternate"): l.decompose()
    head.append(BeautifulSoup(f'<link rel="alternate" hreflang="en" href="{en_href}"><link rel="alternate" hreflang="es" href="{es_href}">', "html.parser"))

def _tr(s):
    core = s.strip()
    if core in ES:
        lead = s[:len(s) - len(s.lstrip())]; trail = s[len(s.rstrip()):]
        return lead + ES[core] + trail
    return None

def build(root):
    missing = set()
    for p in PAGES:
        depth = p.count("/")
        src = os.path.join(root, p)
        html = open(src, encoding="utf-8").read()
        # English page: real link to Spanish
        en = BeautifulSoup(html, "html.parser")
        _switch(en, "en", "../" * depth + "es/" + p, "es")
        _alternates(en, "../" * depth + p.replace("index.html", ""), "../" * depth + "es/" + p.replace("index.html", ""))
        open(src, "w", encoding="utf-8").write(str(en))
        # Spanish page
        es = BeautifulSoup(html, "html.parser")
        es.html["lang"] = "es"
        for t in es.find_all(string=True):
            if isinstance(t, Comment) or t.parent.name in ("script", "style"): continue
            new = _tr(str(t))
            if new is not None: t.replace_with(new)
            elif t.strip() and any(c.isalpha() for c in t) and t.strip() not in ("EN", "ES"): missing.add(t.strip())
        for el in es.find_all(True):
            for a in ATTRS:
                if el.has_attr(a):
                    new = _tr(el[a])
                    if new is not None: el[a] = new
            if el.name == "a" and el.get("href", "").startswith("https://www.linkedin.com/in/keiradefreitas"):
                el["href"] = "https://www.linkedin.com/in/keiradefreitas/?locale=es-ES"
            if el.name == "a" and el.get("href", "").endswith("CV-Keira-de-Freitas.pdf"):
                el["href"] = el["href"].replace("CV-Keira-de-Freitas.pdf", "CV-Keira-de-Freitas-ES.pdf")
            for a in URL_ATTRS:
                if el.has_attr(a):
                    v = el[a]
                    if a == "srcset":
                        el[a] = ", ".join(("../" + x.strip()) if "assets/" in x and not x.strip().startswith(("http", "/")) else x.strip() for x in v.split(","))
                    elif "assets/" in v and not v.startswith(("http", "/", "mailto:", "#")):
                        el[a] = "../" + v
        _switch(es, "es", "../" * (depth + 1) + p, "en")
        _alternates(es, "../" * (depth + 1) + p.replace("index.html", ""), "../" * (depth + 1) + "es/" + p.replace("index.html", ""))
        out = os.path.join(root, "es", p)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(str(es))
    return sorted(missing)
