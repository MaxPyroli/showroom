# Guide : régler la page de ton app sur panamedev.fr

> **Pour Claude** : ce guide explique comment la conversation d'une app règle **sa propre page** du site vitrine https://panamedev.fr, sans toucher au dépôt `showroom`. La référence complète est `CHARTE.md` (sections 14 et 15) ; ce guide est le mode d'emploi pas à pas. **Relis-le au début de toute tâche qui change le nom, le type, la couleur, les fonctionnalités, les liens, l'icône, les captures ou la confidentialité de l'app.**

Ces deux documents sont toujours à jour à cette adresse (la date de dernière modification est en haut de la page) :

- Page d'accueil des ressources : https://panamedev.fr/branding/
- Charte : https://panamedev.fr/branding/CHARTE.md (version lisible : https://panamedev.fr/branding/charte-paname-dev.html)
- Ce guide : https://panamedev.fr/branding/GUIDE-APPS.md (version lisible : https://panamedev.fr/branding/guide-apps.html)

## En 5 minutes

1. Dans le dépôt de l'app, crée un dossier **`showroom/`** avec trois choses : `app.json` (la fiche), `icon.png` (l'icône 512 × 512) et `shots/` (les captures).
2. Remplis `app.json` avec l'exemple ci-dessous.
3. Si l'app a une page de confidentialité, indique son chemin dans `privacy_page`.
4. Pousse. Le site relit la fiche **à chaque mise en ligne et chaque nuit** (vers 3 h) : tu n'as rien d'autre à faire.
5. Demande à Max de brancher l'app dans `data/sources.json` du dépôt `showroom` si ce n'est pas déjà fait (une ligne : le dépôt et la branche).

Une fiche **invalide** n'abîme rien : le site garde la version précédente, et l'erreur se lit dans le journal de l'action GitHub « Déploiement OVH » du dépôt `showroom`.

## Ce que tu règles (et ce que tu ne règles pas)

| Tu règles | Champ |
|---|---|
| Le **nom** | `name` (40 caractères) |
| Le **type** (l'étiquette à côté de l'icône) | `tag` (40) : « Productivité », « Windows », « Jeu »… |
| L'accroche et le texte de présentation | `tagline` (120), `pitch` (300) |
| Les **couleurs** | `accent` (obligatoire, `#rrggbb`), `glow`, `tile`, `btn_text` |
| Le **format** des captures | `format` : `phone`, `window` ou `duo` |
| Les **tags** (pastilles) | `chips` : 4 au plus, 30 caractères |
| Les **fonctionnalités** | `features` : de 1 à 8, avec `title` (60), `text` (300), `hint` (160) |
| Les **boutons** | `links` : 4 au plus (voir plus bas) |
| Les liens légaux externes | `legal` : 3 au plus |
| La page de confidentialité | `privacy_page` |
| L'icône et les captures | `icon.png`, `shots/` |

Tu ne règles **pas** : l'ordre des apps sur le site, les décors dessinés des maquettes, la charte elle-même. Ces points se demandent à Max, qui les change dans le dépôt `showroom`.

## Exemple complet de `showroom/app.json`

```json
{
  "slug": "mon-app",
  "name": "Mon App",
  "tag": "Productivité",
  "tagline": "Une phrase qui dit ce que fait l'app.",
  "pitch": "Deux phrases au plus : pour qui, et ce que ça change.",
  "accent": "#0d7c72",
  "glow": "#0fb5a6",
  "format": "phone",
  "chips": ["Android", "Gratuit"],
  "hero_hint": "L'écran d'accueil de l'app",
  "icon": "icon.png",
  "links": [
    { "kind": "web", "url": "https://mon-app.panamedev.fr/" },
    { "kind": "play", "url": "https://play.google.com/store/apps/details?id=fr.panamedev.monapp" }
  ],
  "legal": [],
  "privacy_page": "public/confidentialite.html",
  "features": [
    { "title": "Première fonction", "text": "Ce qu'elle fait, en une ou deux phrases.", "hint": "L'écran qui la montre" },
    { "title": "Deuxième fonction", "text": "Ce qu'elle fait.", "hint": "L'écran qui la montre" }
  ],
  "shots": ["01-light.jpg", "01-dark.jpg", "02-light.jpg", "02-dark.jpg", "03-light.jpg", "03-dark.jpg"]
}
```

Règles : `slug` ne change **jamais** ; les couleurs s'écrivent `#rrggbb` ; `accent` est la couleur de l'app **dans la palette de la charte** (section 3 bis) ; `hint` décrit la capture attendue (il s'affiche tant qu'elle manque).

## Les boutons d'accès (`links`)

Un bouton par façon d'obtenir l'app, toujours le même dessin. Ne mets **que** ce qui est vrai et confirmé.

| Pour | À écrire |
|---|---|
| Une **web-app** (lien direct) | `{ "kind": "web", "url": "https://…" }` |
| Une **app Android** (fiche Google Play) | `{ "kind": "play", "url": "https://play.google.com/store/apps/details?id=…" }` |
| Une app Windows sur le **Microsoft Store** | `{ "kind": "msstore", "url": "https://apps.microsoft.com/detail/…" }` |
| Une **bêta Android** (test fermé) | `{ "kind": "beta", "url": "<lien d'inscription au test>" }` |
| Une **app Windows** (téléchargement direct) | `{ "kind": "windows", "github": "MaxPyroli/ton-depot", "file": "App-Setup.exe" }` |
| Une 2ᵉ version Windows (ARM64…) | idem, avec `"secondary": true`, `"arch": "ARM64"`, `"label": "Version ARM64"` |
| Un lien discret (code source, outil d'origine) | `{ "kind": "project", "label": "Code source", "url": "https://…" }` |

- **Téléchargement Windows** : le bouton pointe vers la **dernière release** GitHub et le fichier part tout de suite, sans ouvrir de page. La version et la taille sont lues sur la release. Donne `file` = le nom **exact** du fichier de la release, identique d'une version à l'autre (ex. `OpenPage-Setup-x64.exe`). Le dépôt doit être public.
- **Le store passe en premier** : avec un lien `play` ou `msstore`, ce bouton est le seul en grand ; les autres (téléchargement, code source, confidentialité) s'affichent plus petits en dessous, automatiquement.
- Un bouton **sans lien** ou avec `"soon": true` s'affiche grisé « Bientôt » : à n'utiliser que si Max le demande.
- Les `url` commencent toujours par `https://`.

## Les captures (`shots/`)

- **Un emplacement de plus que de fonctionnalités** : le n° **01** est la vue d'ensemble, puis le n° 02 pour la 1ʳᵉ fonctionnalité, etc. Pour *N* fonctionnalités, il faut **1 + N** captures. Un emplacement sans capture affiche « Capture à ajouter » sur le site public.
- Noms : `01-light.jpg` et `01-dark.jpg` (clair et sombre), `02-light.jpg`… Une seule image `01.jpg` sert aux deux thèmes. JPG, PNG ou WebP, **2,5 Mo au plus** chacune.
- Format `duo` (bureau + mobile) : `01-desktop-light.jpg`, `01-desktop-dark.jpg`, `01-mobile-light.jpg`, `01-mobile-dark.jpg`.
- Chaque nom de fichier doit aussi figurer dans la liste `shots` de `app.json`.
- Formats d'image : `phone` = portrait ; `window` = fenêtre de bureau en 16:10 environ ; `duo` = les deux.
- Pas de données personnelles, de vrais noms ni de clés dans les captures.

## La confidentialité

Toute app a une page de confidentialité. Deux façons de la relier :

- **Recommandé** : `"privacy_page": "public/confidentialite.html"` (chemin d'un `.html` **depuis la racine du dépôt**, 100 Ko au plus). Le site la republie tout seul sur `https://panamedev.fr/legal/<slug>.html` et le bouton « Politique de confidentialité » pointe dessus. Plus aucune copie à tenir à jour.
- Ou un lien externe dans `legal` : `{ "label": "Politique de confidentialité", "url": "https://…" }`.

L'absence de publicité et de pistage se dit **uniquement** dans cette page (jamais comme slogan ailleurs).

## L'icône

`showroom/icon.png` : PNG, 512 × 512, coins arrondis transparents, moins de 1 Mo.

## Les erreurs fréquentes

- `slug` modifié → la fiche est refusée.
- Couleur écrite autrement que `#rrggbb` → refusée.
- `url` en `http://` ou sans protocole → refusée.
- Une capture listée dans `shots` mais absente du dossier → signalée dans le journal, l'emplacement reste vide.
- Moins de captures que de fonctionnalités + 1 → un emplacement vide « Capture à ajouter ».
- Un texte trop long (voir les limites plus haut) → fiche refusée.
- Un dépôt **privé** n'est lu que si Max a ajouté le jeton `SHOWROOM_TOKEN` ; sinon la fiche du site reste l'ancienne.

## Écarts à la charte

Si l'app s'écarte de la charte (une couleur d'accent hors palette, par exemple), c'est possible **si c'est voulu** : dis-le à Max, qui le fait noter dans la charte (section 7). Ne corrige jamais en silence, et ne cache jamais un écart.

## Comment savoir si la charte ou ce guide ont changé ?

La page https://panamedev.fr/branding/ affiche la **date de dernière modification** de chaque document et la liste des **derniers changements**. Relis la charte au début de chaque tâche qui touche à l'interface, aux textes, aux pages légales, au README ou au store.
