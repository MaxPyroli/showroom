#!/usr/bin/env python3
"""Lit la fiche « showroom/ » de chaque app (dans le dépôt de l'app) et la fusionne dans le site.

Pour chaque app listée dans data/sources.json :
  <dépôt>/showroom/app.json   la fiche (validée ; si elle est invalide, on garde la version précédente)
  <dépôt>/showroom/icon.png   l'icône
  <dépôt>/showroom/shots/*    les captures citées dans « shots »
  fiche « privacy_page »      chemin (depuis la racine du dépôt) de la page de confidentialité à publier

Résultat (jamais committé : dossiers ignorés par git, reconstruit à chaque mise en ligne) :
  data/remote/<slug>.json, assets/img/remote-<slug>.png, assets/shots-remote/<slug>/, assets/remote/<slug>/confidentialite.html
build_site.py fusionne ensuite data/remote/<slug>.json par-dessus l'entrée de data/apps.json.

Dépôt privé : variable d'environnement SHOWROOM_TOKEN (jeton en lecture seule) ; sans elle, seuls les dépôts publics se lisent.
"""
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))["apps"]
OUT = ROOT / "data" / "remote"
TOKEN = os.environ.get("SHOWROOM_TOKEN") or ""

HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
KINDS = {"web", "play", "beta", "windows", "msstore", "project"}
FORMATS = {"phone", "window", "duo"}
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp"}
MAX_ICON, MAX_SHOT, MAX_PAGE = 1_000_000, 2_500_000, 100_000


def get(repo, branch, path, limit):
    """Télécharge un fichier brut ; None s'il n'existe pas ; ValueError s'il est trop gros."""
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/{path}"
    req = urllib.request.Request(url, headers={"User-Agent": "paname-dev-showroom"})
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    try:
        data = urllib.request.urlopen(req, timeout=20).read(limit + 1)
    except urllib.error.HTTPError as ex:
        if ex.code == 404:
            return None
        raise
    if len(data) > limit:
        raise ValueError(f"{path} dépasse {limit // 1000} Ko")
    return data


def https(u):
    return isinstance(u, str) and (u.startswith("https://") or u.startswith("mailto:"))


def text(d, key, maxlen, required=True):
    v = d.get(key)
    if v is None and not required:
        return None
    if not isinstance(v, str) or not v.strip() or len(v) > maxlen:
        raise ValueError(f"« {key} » : texte de 1 à {maxlen} caractères attendu")
    return v.strip()


def validate(slug, d):
    """Renvoie la fiche nettoyée (seuls les champs connus passent) ou lève ValueError."""
    if not isinstance(d, dict):
        raise ValueError("la fiche doit être un objet JSON")
    if d.get("slug") != slug:
        raise ValueError(f"« slug » doit rester « {slug} »")
    out = {"slug": slug,
           "name": text(d, "name", 40), "tag": text(d, "tag", 40),
           "tagline": text(d, "tagline", 120), "pitch": text(d, "pitch", 300),
           "hero_hint": text(d, "hero_hint", 160)}
    for k in ("accent", "glow", "tile", "btn_text"):
        if d.get(k) is not None:
            if not HEX.match(str(d[k])):
                raise ValueError(f"« {k} » : couleur #rrggbb attendue")
            out[k] = d[k]
    if "accent" not in out:
        raise ValueError("« accent » est obligatoire")
    out.setdefault("glow", out["accent"])
    if d.get("format") not in FORMATS:
        raise ValueError("« format » : phone, window ou duo")
    out["format"] = d["format"]
    chips = d.get("chips", [])
    if not isinstance(chips, list) or len(chips) > 4 or any(not isinstance(c, str) or len(c) > 30 for c in chips):
        raise ValueError("« chips » : 4 textes courts au plus")
    out["chips"] = chips
    feats = d.get("features")
    if not isinstance(feats, list) or not 1 <= len(feats) <= 8:
        raise ValueError("« features » : de 1 à 8 fonctionnalités")
    out["features"] = [{"title": text(f, "title", 60), "text": text(f, "text", 300), "hint": text(f, "hint", 160)} for f in feats]
    links = d.get("links", [])
    if not isinstance(links, list) or len(links) > 4:
        raise ValueError("« links » : 4 boutons au plus")
    out["links"] = []
    for l in links:
        if l.get("kind") not in KINDS:
            raise ValueError(f"lien : « kind » parmi {sorted(KINDS)}")
        clean = {"kind": l["kind"]}
        if l.get("url") is not None and not https(l["url"]):
            raise ValueError("lien : « url » en https:// attendue")
        for k in ("url", "label", "sub", "version", "size", "arch"):
            if l.get(k) is not None:
                clean[k] = str(l[k])[:200]
        for k in ("soon", "secondary"):
            if l.get(k):
                clean[k] = True
        if l.get("github"):
            if not re.match(r"^[\w.-]+/[\w.-]+$", str(l["github"])):
                raise ValueError("lien : « github » = compte/dépôt")
            clean["github"] = l["github"]
            if l.get("file"):
                clean["file"] = str(l["file"])[:120]
        out["links"].append(clean)
    legal = d.get("legal", [])
    if not isinstance(legal, list) or len(legal) > 3:
        raise ValueError("« legal » : 3 liens au plus")
    out["legal"] = []
    for l in legal:
        if not https(l.get("url")):
            raise ValueError("légal : « url » en https:// attendue")
        out["legal"].append({"label": text(l, "label", 60), "url": l["url"]})
    shots = d.get("shots", [])
    if not isinstance(shots, list) or len(shots) > 40:
        raise ValueError("« shots » : 40 fichiers au plus")
    for s in shots:
        if not re.match(r"^[\w.-]+$", str(s)) or Path(s).suffix.lower() not in IMG_EXT:
            raise ValueError(f"capture « {s} » : nom simple en .jpg/.png/.webp")
    out["shots"] = shots
    pp = d.get("privacy_page")
    if pp is not None:
        if not isinstance(pp, str) or pp.startswith("/") or ".." in pp.split("/") or not pp.endswith(".html"):
            raise ValueError("« privacy_page » : chemin d'un .html depuis la racine du dépôt")
        out["privacy_page"] = pp
    return out


def fetch(slug, src):
    repo, branch = src["repo"], src.get("branch", "HEAD")
    raw = get(repo, branch, "showroom/app.json", 300_000)
    if raw is None:
        print(f"  {slug}: pas de dossier showroom/ dans {repo} (fiche du site gardée)")
        return
    card = validate(slug, json.loads(raw))
    icon = get(repo, branch, "showroom/" + (d_icon(raw) or "icon.png"), MAX_ICON)
    if icon is not None:
        if not icon.startswith(b"\x89PNG"):
            raise ValueError("l'icône doit être un PNG")
        (ROOT / "assets" / "img" / f"remote-{slug}.png").write_bytes(icon)
        card["icon"] = f"remote-{slug}.png"
    shots_dir = ROOT / "assets" / "shots-remote" / slug
    shutil.rmtree(shots_dir, ignore_errors=True)
    n = 0
    for s in card["shots"]:
        data = get(repo, branch, f"showroom/shots/{s}", MAX_SHOT)
        if data is None:
            print(f"  ! {slug}: capture « {s} » introuvable")
            continue
        shots_dir.mkdir(parents=True, exist_ok=True)
        (shots_dir / s).write_bytes(data)
        n += 1
    page_dir = ROOT / "assets" / "remote" / slug
    shutil.rmtree(page_dir, ignore_errors=True)
    if card.get("privacy_page"):
        page = get(repo, branch, card["privacy_page"], MAX_PAGE)
        if page is None:
            print(f"  ! {slug}: page de confidentialité « {card['privacy_page']} » introuvable")
        else:
            page_dir.mkdir(parents=True)
            (page_dir / "confidentialite.html").write_bytes(page)
    # emplacements de capture : 1 (vue d'ensemble) + 1 par fonctionnalité ; ceux sans capture affichent « Capture à ajouter »
    have = {Path(x).stem for x in card["shots"]}
    stems = (lambda n: [f"{n:02d}-{v}" for v in ("desktop", "mobile")]) if card["format"] == "duo" else (lambda n: [f"{n:02d}"])
    missing = [f"{n:02d}" for n in range(1, len(card["features"]) + 2)
               if not all(any(st == x or st.startswith(x + "-") for st in have) for x in stems(n))]
    if missing:
        print(f"  ! {slug}: emplacements sans capture : {', '.join(missing)} (1 = vue d'ensemble, puis 1 par fonctionnalité)")
    card.pop("shots", None)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{slug}.json").write_text(json.dumps(card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"  {slug}: fiche lue ({len(card['features'])} fonctionnalités, {n} captures)")


def d_icon(raw):
    try:
        v = json.loads(raw).get("icon")
        return v if isinstance(v, str) and re.match(r"^[\w.-]+\.png$", v) else None
    except Exception:
        return None


def main():
    bad = 0
    for slug, src in SOURCES.items():
        try:
            fetch(slug, src)
        except Exception as ex:          # fiche invalide ou réseau : on garde la version précédente
            bad += 1
            print(f"  ! {slug}: {ex} — version précédente gardée")
    print(f"fiches : {len(SOURCES) - bad}/{len(SOURCES)} lues")


if __name__ == "__main__":
    main()
