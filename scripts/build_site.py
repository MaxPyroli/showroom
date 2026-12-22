#!/usr/bin/env python3
"""Génère les sections « apps » de index.html à partir de data/apps.json.

Usage : python3 scripts/build_site.py

Le script remplace tout ce qui se trouve entre les marqueurs
<!-- APPS:START ... --> et <!-- APPS:END --> dans index.html.
Captures : assets/shots/<slug>/NN-light.jpg et NN-dark.jpg (ou .png / .webp ; NN.jpg seul = identique
en clair et sombre). 01 = vue d'ensemble, 02… = une capture par fonctionnalité, dans l'ordre.
Le script détecte les fichiers présents : le relancer après avoir ajouté des images (le workflow
GitHub Pages le fait à chaque déploiement).
"""
import html
import hashlib
import json
import math
import os
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPS = json.loads((ROOT / "data" / "apps.json").read_text(encoding="utf-8"))["apps"]


def merge_remote(apps):
    """Fiches déposées par les apps (data/remote/<slug>.json, voir fetch_apps.py) : elles remplacent les champs de l'entrée locale."""
    remote = ROOT / "data" / "remote"
    known = {a["slug"] for a in apps}
    for f in sorted(remote.glob("*.json")) if remote.is_dir() else []:
        card = json.loads(f.read_text(encoding="utf-8"))
        card.pop("privacy_page", None)
        slug = card["slug"]
        page = ROOT / "assets" / "remote" / slug / "confidentialite.html"
        if page.exists():                         # page de confidentialité déposée : elle devient le lien légal
            card["legal"] = [{"label": "Politique de confidentialité", "url": f"legal/{slug}.html"}]
        if slug in known:
            next(a for a in apps if a["slug"] == slug).update(card)
        else:
            card.setdefault("legal", [])
            apps.append(card)
        print(f"  fiche de l'app « {slug} » prise dans son dépôt")


merge_remote(APPS)
e = html.escape


# Boutons d'accès standard (un par type) : site web, Google Play, téléchargement pour Windows.
# Dans `links` d'une app : { "kind": "web" | "play" | "windows" | "project", "url": "https://…" } ;
# facultatifs : label (remplace le titre), sub (remplace le sous-titre), version, size (« 24 Mo »), soon (true = « Bientôt », sans lien).
_I = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
GET_KINDS = {
    "web": ("Ouvrir l'app", "Dans ton navigateur", f'<svg {_I}><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>'),
    "play": ("Google Play", "Android", f'<svg {_I}><path d="M6 3.5v17l14-8.5z" fill="currentColor" stroke-width="1.5"/></svg>'),
    "msstore": ("Microsoft Store", "Windows", f'<svg {_I}><path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z" fill="currentColor" stroke="none"/></svg>'),
    "beta": ("Rejoindre la bêta", "Android · accès anticipé", f'<svg {_I}><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/></svg>'),
    "windows": ("Télécharger", "Windows", f'<svg {_I}><path d="M12 3v12m0 0l-4.5-4.5M12 15l4.5-4.5M4 20h16"/></svg>'),
}


def latest_release(repo):
    """Dernière release GitHub publique : (version, [(nom, url, octets)]) ou None si injoignable."""
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/releases/latest",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "paname-dev-showroom"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    try:
        d = json.load(urllib.request.urlopen(req, timeout=15))
    except Exception as ex:
        print(f"  ! release de {repo} illisible ({ex.__class__.__name__}) : lien de repli utilisé")
        return None
    return d.get("tag_name", "").lstrip("v"), [(a["name"], a["browser_download_url"], a["size"]) for a in d.get("assets", [])]


def resolve_github(l):
    """Téléchargement direct depuis GitHub : {"kind":"windows","github":"compte/dépôt","file":"App-Setup.exe"}.
    Le lien « releases/latest/download/<fichier> » pointe toujours vers la dernière version ;
    la version et la taille sont lues sur la release au moment de la construction du site."""
    l = dict(l)
    repo = l.get("github")
    if not repo:
        return l
    rel = latest_release(repo)
    asset = None
    if rel:
        pat = re.compile(l.get("file") or r"\.(exe|msi)$", re.I)
        asset = next(((n, u, z) for n, u, z in rel[1] if pat.search(n)), None)
    if asset:
        l.setdefault("version", rel[0])
        l.setdefault("size", f"{round(asset[2] / 1048576)} Mo")
        l["url"] = f"https://github.com/{repo}/releases/latest/download/{asset[0]}"
    elif l.get("file") and not re.search(r"[\\*+?^$()|\[\]]", l["file"]):
        l["url"] = f"https://github.com/{repo}/releases/latest/download/{l['file']}"
    l["direct"] = bool(l.get("url"))
    return l


def get_button(l):
    """Un lien d'accès : bouton standard à deux lignes (titre + sous-titre) selon son type ; « project » reste un bouton discret."""
    kind = l.get("kind")
    if "apps.microsoft.com/" in (l.get("url") or ""):      # un lien vers la boutique Microsoft prend toujours le bouton dédié
        l = {**l, "kind": "msstore", "label": None}
        kind = "msstore"
    if kind not in GET_KINDS:        # ancien format (label seul) ou bouton discret
        label = l.get("label") or "Ouvrir ↗"
        cls = "ghost" if l.get("ghost") or l.get("secondary") or kind == "project" else "app-btn"
        label = label if label.rstrip().endswith("↗") else label + " ↗"
        return f'<a class="btn {cls}" href="{e(l["url"])}" target="_blank" rel="noopener">{e(label)}</a>'
    l = resolve_github(l)
    title, sub, icon = GET_KINDS[kind]
    title = l.get("label") or title
    if l.get("sub"):
        sub = l["sub"]
    elif kind == "windows":
        sub = " · ".join(["Windows"] + ([l["arch"]] if l.get("arch") else []) + ([f"v{l['version']}"] if l.get("version") else []) + ([l["size"]] if l.get("size") else []))
    body = f'{icon}<span><b>{e(title)}</b><small>{e(sub)}</small></span>'
    if l.get("soon") or not l.get("url"):
        return f'<span class="btn get get-{kind} soon" aria-disabled="true">{icon}<span><b>Bientôt</b><small>{e(sub)}</small></span></span>'
    if l.get("direct") or kind == "windows":     # téléchargement direct : pas de nouvel onglet
        return f'<a class="btn get get-{kind} {"alt" if l.get("secondary") else "app-btn"}" href="{e(l["url"])}" download rel="noopener">{body}</a>'
    return f'<a class="btn get get-{kind} {"alt" if l.get("secondary") else "app-btn"}" href="{e(l["url"])}" target="_blank" rel="noopener">{body}</a>'


def is_store(l):
    """Un lien de boutique utilisable (Google Play, Microsoft Store) : il passe avant tous les autres."""
    url = l.get("url") or ""
    return bool(url) and not l.get("soon") and (l.get("kind") in ("play", "msstore") or "apps.microsoft.com/" in url)


def access_links(app):
    """Les boutons d'une app. S'il y a un lien de boutique, il est seul sur la première ligne ;
    tous les autres (y compris les liens légaux) passent en dessous, plus petits."""
    stores = [l for l in app["links"] if is_store(l)]
    others = [l for l in app["links"] if not is_store(l)]
    if stores:
        others = [{**l, "secondary": True} for l in others]
    legal = "".join(f'<a class="btn ghost" href="{e(l["url"])}" target="_blank" rel="noopener">{e(l["label"])} ↗</a>' for l in app["legal"])
    rest = "".join(get_button(l) for l in others) + legal
    if not stores:
        return rest
    main = "".join(get_button({**l, "secondary": False}) for l in stores)
    return main + (f'<div class="links-more">{rest}</div>' if rest else "")


EXTS = ("jpg", "jpeg", "png", "webp")


def find(app, stem, theme):
    """assets/shots/<slug>/<stem>-<theme>.<ext> ou <stem>.<ext>, s'il existe."""
    for name in (f"{stem}-{theme}", stem):
        for base in ("shots-remote", "shots"):        # les captures déposées par l'app passent d'abord
            for ext in EXTS:
                if (ROOT / "assets" / base / app["slug"] / f"{name}.{ext}").exists():
                    return f"assets/{base}/{app['slug']}/{name}.{ext}"
    return None


def part(app, stem, kind, hint, alt):
    """Un cadre (téléphone ou fenêtre) avec la capture claire/sombre si elle existe."""
    light, dark = find(app, stem, "light"), find(app, stem, "dark")
    src_light, src_dark = light or dark, dark or light
    bar = '<div class="wbar"><i></i><i></i><i></i></div>' if kind == "window" else ""
    if src_light:
        body = (f'<picture><source media="(prefers-color-scheme: light)" srcset="{src_light}">'
                f'<img src="{src_dark}" alt="{e(alt)}" data-light="{src_light}" data-dark="{src_dark}" loading="lazy"></picture>')
        has = " has"
    else:
        base = f"assets/shots/{app['slug']}/{stem}"
        body = (f'<div class="ph"><b>{stem.split("-")[0]}</b><span>Capture à ajouter</span><small>{e(hint)}</small>'
                f'<code>{base}-light.jpg</code><code>{base}-dark.jpg</code></div>')
        has = ""
    return f'<div class="part {kind}{has}"><div class="frame">{bar}{body}</div></div>'


def slot(app, n, hint, alt):
    num = f"{n:02d}"
    fmt = app["format"]
    if fmt == "duo":
        inner = (part(app, f"{num}-desktop", "window", hint, alt + " (bureau)")
                 + part(app, f"{num}-mobile", "phone", hint, alt + " (mobile)"))
    else:
        inner = part(app, num, fmt, hint, alt)
    return f'<figure class="slot {fmt}">{inner}</figure>'


def section(app, index):
    slug = app["slug"]
    mock_file = ROOT / "data" / "mockups" / f"{slug}.html"
    mock = mock_file.read_text(encoding="utf-8").strip() if mock_file.exists() else ""
    items = [{"title": "Vue d'ensemble", "text": app["pitch"], "hint": app["hero_hint"]}] + app["features"]
    total = len(items)
    slides, dots = [], []
    for k, f in enumerate(items, start=1):
        show_mock = mock and k == 1
        area = ("stage withmock" if show_mock else "")
        inner = (mock + "\n          " if show_mock else "") + slot(app, k, f["hint"], f"{app['name']} : {f['title']}")
        slides.append(f'''<article class="slide" aria-label="{k} sur {total}">
        <div class="stxt"><span class="num">{k:02d} / {total:02d}</span><h3>{e(f['title'])}</h3><p>{e(f['text'])}</p></div>
        <div class="shotarea {area}">
          {inner}
        </div>
      </article>''')
        dots.append(f'<button class="dot" type="button" aria-label="Aller à : {e(f["title"])}"></button>')
    links = access_links(app)
    chips = "".join(f"<span>{e(c)}</span>" for c in app["chips"])
    btn_ink = f";--btn-ink:{app['btn_text']}" if app.get("btn_text") else ""
    title_style = f' style="font-family:\'{app["title_font"]}\',var(--display);font-weight:700;letter-spacing:0;font-size:clamp(2.1rem,4.4vw,3.6rem)"' if app.get("title_font") else ""
    return f'''<section class="app {slug}{' flip' if index % 2 else ''}" id="{slug}" data-glow="{app['glow']}" style="--a:{app['accent']}{btn_ink}">
  <div class="wrap">
    <header class="ahead">
      <div class="aleft">
        <div class="tag reveal"><img src="assets/img/{app['icon']}" alt="" class="mini"> {e(app['tag'])}</div>
        <h2 class="reveal d1"{title_style}>{e(app['name'])}</h2>
      </div>
      <div class="aright">
        <p class="pitch reveal d2"><em>{e(app['tagline'])}</em> {e(app['pitch'])}</p>
        <div class="chips reveal d3">{chips}</div>
        <div class="links reveal d3">{links}</div>
      </div>
      <img class="alogo reveal d2" src="assets/img/{app['icon']}" alt="" loading="lazy">
    </header>
    <div class="car reveal d2" data-car tabindex="0" role="region" aria-roledescription="carrousel" aria-label="Fonctionnalités de {e(app['name'])}">
      <div class="track">
      {''.join(slides)}
      </div>
      <div class="ctrl">
        <button class="arrow prev" type="button" aria-label="Précédent">←</button>
        <button class="arrow next" type="button" aria-label="Suivant">→</button>
        <div class="dots">{''.join(dots)}</div>
      </div>
    </div>
  </div>
</section>'''


def orbit(i, n, app):
    left = 2 + i * (84 / max(n - 1, 1))
    top = 6 if i % 2 == 0 else 50
    delay = -((i * 1.3) % 5)
    return (f'<a href="#{app["slug"]}" class="ico" '
            f'data-tile="{app.get("tile", app["accent"])}" '
            f'style="left:{left:.1f}%;top:{top}%;animation-delay:{delay:.1f}s"><img src="assets/img/{app["icon"]}" alt=""></a>')


# Le logo du site est FIXE : il ne change pas quand on ajoute une app (six tuiles en cercle).
LOGO_TILES = ["#0ca8d8", "#0d7c72", "#e8604c", "#a261ac", "#878300", "#3f80ca"]


def favicon():
    """Icône du site : le logo fixe (six tuiles en cercle), le même quel que soit le nombre d'apps."""
    n, r, size = len(LOGO_TILES), 142, 112
    rects = ""
    for i, color in enumerate(LOGO_TILES):
        ang = math.radians(-90 + i * 360 / n)
        x, y = 256 + r * math.cos(ang) - size / 2, 256 + r * math.sin(ang) - size / 2
        rects += f'<rect x="{x:.0f}" y="{y:.0f}" width="{size}" height="{size}" rx="{size * 32 / 112:.0f}" fill="{color}"/>'
    (ROOT / "assets" / "img" / "favicon.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="113" fill="#0b0d14"/>{rects}</svg>\n',
        encoding="utf-8")


def fill(src, name, content):
    pat = re.compile(rf"(<!-- {name}:START[^>]*-->\n).*?(\s*<!-- {name}:END -->)", re.S)
    assert pat.search(src), f"marqueurs {name} introuvables dans index.html"
    return pat.sub(lambda m: m.group(1) + content + m.group(2), src)


favicon()
index = ROOT / "index.html"
src = index.read_text(encoding="utf-8")
src = fill(src, "NAV", "\n".join(f'    <a href="#{a["slug"]}">{e(a["name"])}</a>' for a in APPS))
src = fill(src, "ORBIT", "\n".join("    " + orbit(i, len(APPS), a) for i, a in enumerate(APPS)))
new = "\n\n".join(section(a, i) for i, a in enumerate(APPS))
pattern = re.compile(r"(<!-- APPS:START[^>]*-->\n).*?(<!-- APPS:END -->)", re.S)
assert pattern.search(src), "marqueurs APPS:START / APPS:END introuvables dans index.html"
def version(name):
    return hashlib.md5((ROOT / name).read_bytes()).hexdigest()[:8]


src = pattern.sub(lambda m: m.group(1) + new + "\n\n" + m.group(2), src)
# adresse versionnée : une mise à jour du CSS ou du JS est prise en compte tout de suite
src = re.sub(r'href="style\.css(\?v=\w+)?"', lambda m: f'href="style.css?v={version("style.css")}"', src)
src = re.sub(r'src="main\.js(\?v=\w+)?"', lambda m: f'src="main.js?v={version("main.js")}"', src)
# idem pour les images (icônes, captures) : le navigateur les garde 1 mois, donc le nom change quand le fichier change
def _img(m):
    f = ROOT / m.group(1)
    return f"{m.group(1)}?v={version(m.group(1))}" if f.is_file() else m.group(0)
src = re.sub(r"(assets/(?:img|shots|shots-remote)/[^\"'\s)?]+\.(?:png|jpe?g|webp|svg))(?:\?v=\w+)?", _img, src)
index.write_text(src, encoding="utf-8")
print(f"index.html : {len(APPS)} apps, {sum(len(a['features']) + 1 for a in APPS)} diapositives")
