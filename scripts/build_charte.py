#!/usr/bin/env python3
"""Génère branding/charte-paname-dev.html (page autonome) à partir de la source .src.html.

Les icônes (assets/img/*) sont intégrées dans le fichier (data URI) pour que la page
s'affiche partout, même ouverte seule, hors du dépôt.

Usage : python3 scripts/build_charte.py
"""
import base64
import datetime
import html as H
import io
import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "branding" / "charte-paname-dev.src.html"
OUT = ROOT / "branding" / "charte-paname-dev.html"


def data_uri(name: str) -> str:
    path = ROOT / "assets" / "img" / name
    if path.suffix == ".svg":
        return "data:image/svg+xml;base64," + base64.b64encode(path.read_bytes()).decode()
    im = Image.open(path).convert("RGBA")
    im.thumbnail((192, 192), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


MONTHS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()


def fr_date(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d}{'er' if d == 1 else ''} {MONTHS[m - 1]} {y}"


def last_change(name):
    """Date (AAAA-MM-JJ) de la dernière modification d'un fichier, d'après git ; sinon aujourd'hui."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", name], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        out = ""
    return out or datetime.date.today().isoformat()


def news(limit=6):
    """Derniers changements : les puces datées « - **Titre (AAAA-MM-JJ)** » du journal de CHARTE.md."""
    items = re.findall(r"^- \*\*(.+?) \((\d{4}-\d{2}-\d{2})\)\*\*", (ROOT / "CHARTE.md").read_text(encoding="utf-8"), re.M)
    items = sorted(set((d, t) for t, d in items), reverse=True)[:limit]
    return "".join(f"<li><b>{fr_date(d)}</b> · {H.escape(t)}</li>" for d, t in items)


def stamp(*names):
    d = max(last_change(n) for n in names)
    return f'<p class="stamp">Dernière modification : <b>{fr_date(d)}</b></p>'


def news_block():
    return f'<div class="news"><b>Derniers changements</b><ul>{news()}</ul><p class="note">Le détail complet est dans le journal de <code>CHARTE.md</code> (section 8).</p></div>'


def inline(t):
    t = H.escape(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<i>\1</i>", t)
    t = re.sub(r"(https?://[^\s<)]+[^\s<).,;:])", r'<a href="\1">\1</a>', t)
    return t


def md_to_html(md):
    """Petit convertisseur Markdown (titres, listes, tableaux, code, citations) : assez pour le guide."""
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + H.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
        elif l.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in lines[i:j] if not re.match(r"^\|[\s:|-]+\|$", r)]
            out.append("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>" +
                       "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</table>")
            i = j
        elif re.match(r"^(#{1,3}) ", l):
            n = len(l.split(" ")[0])
            out.append(f"<h{n}>{inline(l[n + 1:])}</h{n}>")
            i += 1
        elif l.startswith("> "):
            out.append(f'<div class="quote">{inline(l[2:])}</div>')
            i += 1
        elif re.match(r"^(- |\d+\. )", l):
            tag = "ol" if l[0].isdigit() else "ul"
            j = i
            items = []
            while j < len(lines) and re.match(r"^(- |\d+\. )", lines[j]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[j]))
                j += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            i = j
        elif l.strip():
            out.append(f"<p>{inline(l)}</p>")
            i += 1
        else:
            i += 1
    return "\n".join(out)


src = SRC.read_text(encoding="utf-8")
style = re.search(r"<style>.*?</style>", src, re.S).group(0)
EXTRA = """<style>
  .stamp{margin-top:10px;font-size:.92rem;color:var(--muted)}.stamp b{color:var(--text)}
  .news{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 18px;margin-top:18px;max-width:72ch}
  .news ul{margin:8px 0 0;padding-left:18px}.news li{margin:3px 0;font-size:.92rem}
  pre{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;overflow:auto;margin-top:12px;font-size:.82rem;line-height:1.5}
  pre code{background:none;padding:0}
  main ul,main ol{margin:10px 0 0 22px;max-width:72ch}main li{margin:4px 0}
  main p{margin-top:10px}main a{color:var(--accent)}
  .md{overflow-wrap:anywhere}.md table{display:block;overflow-x:auto}
  .hub{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));margin-top:18px}
  .hub a{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;text-decoration:none;color:var(--text)}
  .hub a b{display:block;font-size:1.02rem}.hub a span{display:block;color:var(--muted);font-size:.86rem;margin-top:4px}
  .hub a:hover{border-color:var(--accent)}
</style>"""
HEAD = lambda title: f'<!doctype html>\n<html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light dark"><title>{title}</title>\n{style}\n{EXTRA}</head><body><main class="md">\n'
NAV = '<p class="note"><a href="./">← Ressources pour les apps</a></p>\n'

# 1. la charte (page autonome) : icônes intégrées, date de mise à jour et derniers changements
page = re.sub(r'src="\.\./assets/img/([^"]+)"', lambda m: f'src="{data_uri(m.group(1))}"', src)
page = page.replace("</style>\n</head>", "</style>\n" + EXTRA + "\n</head>", 1)
page = page.replace("<!--STAMP-->", stamp("CHARTE.md", "branding/charte-paname-dev.src.html") + news_block())
OUT.write_text(page, encoding="utf-8")
print(f"{OUT.relative_to(ROOT)} : {OUT.stat().st_size // 1024} Ko")

# 2. le guide des apps (GUIDE-APPS.md -> page lisible)
guide = (ROOT / "GUIDE-APPS.md").read_text(encoding="utf-8")
body = md_to_html(guide)
body = body.replace("</h1>", "</h1>" + stamp("GUIDE-APPS.md") + news_block(), 1)
(ROOT / "branding" / "guide-apps.html").write_text(HEAD("Guide des apps · Paname Dev") + NAV + body + "\n</main></body></html>\n", encoding="utf-8")

# 3. copies Markdown à adresse stable (lisibles tel quel par une conversation de Claude)
for name in ("CHARTE.md", "GUIDE-APPS.md"):
    shutil.copy(ROOT / name, ROOT / "branding" / name)

# 4. la page d'accueil des ressources : https://panamedev.fr/branding/
cards = [
    ("Charte Paname Dev", "charte-paname-dev.html", "Identité, palette, formes, journal des décisions", ("CHARTE.md",)),
    ("Guide des apps", "guide-apps.html", "Régler la page de ton app : fiche, boutons, captures, confidentialité", ("GUIDE-APPS.md",)),
    ("Charte en Markdown", "CHARTE.md", "Le texte complet, à donner tel quel à Claude", ("CHARTE.md",)),
    ("Guide en Markdown", "GUIDE-APPS.md", "Le mode d'emploi, à donner tel quel à Claude", ("GUIDE-APPS.md",)),
]
tiles = "".join(f'<a href="{h}"><b>{t}</b><span>{d}</span><span>Modifié le {fr_date(last_change(f[0]))}</span></a>' for t, h, d, f in cards)
hub = (HEAD("Ressources pour les apps · Paname Dev") + "<h1>Ressources pour les apps</h1>\n"
       '<p class="lead">Tout ce qu\'il faut pour qu\'une app Paname Dev reste dans l\'air de famille et règle sa propre page. Ces pages se mettent à jour toutes seules : la date de chaque document est indiquée.</p>\n'
       + stamp("CHARTE.md", "GUIDE-APPS.md") + news_block() + f'<div class="hub">{tiles}</div>\n'
       '<p class="note" style="margin-top:28px">© 2026 · Codé par Claude, pensé par Paname Dev · contact@panamedev.fr</p>\n</main></body></html>\n')
(ROOT / "branding" / "index.html").write_text(hub, encoding="utf-8")
print("branding/guide-apps.html, branding/index.html, copies .md : ok")
