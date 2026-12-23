# Charte Paname Dev

Charte commune à toutes les apps de Paname Dev. Elle est **légère** : un socle partagé, et chaque app garde son âme.

> **Pour Claude** : si ce fichier t'est donné, applique-le à l'app sur laquelle tu travailles. Il fait foi sur l'identité (nom, contact, copyright, mention « Claude ») et sert de référence sur le graphisme. En cas d'écart entre cette charte et le code d'une app, **ne change rien en silence** : signale l'écart à l'utilisateur et propose la correction. Si tu fais un choix de design nouveau, ajoute-le ici (section 8).

Dépôt de référence : `MaxPyroli/showroom` (le site vitrine contient la mise en œuvre visuelle : `style.css`).

## 1. Identité (valeurs à utiliser partout, à l'identique)

| Sujet | Valeur |
|---|---|
| Marque / éditeur | **Paname Dev** |
| Domaine | `panamedev.fr` : **le site est en ligne** (hébergement OVH, voir section 11) |
| Adresse de chaque app | **Toute app web migre vers son sous-domaine de `panamedev.fr`**, qui porte le nom de l'app : `toolproj.panamedev.fr`, `urbasim.panamedev.fr`, etc. (enregistrement DNS créé chez OVH, domaine personnalisé réglé chez l'hébergeur de l'app). L'ancienne adresse (`github.io`, `grandpaname.fun`…) redirige vers la nouvelle. **À migrer** : liens dans l'app, README, pages légales, fiche du store, site vitrine ; attention, les clés d'accès (passkeys) sont liées au domaine et sont à recréer |
| Contact | **`contact@panamedev.fr`** : adresse unique, partout. **La boîte existe déjà chez OVH : rien à créer.** Il suffit de l'écrire dans l'app, ses pages et ses fiches |
| Copyright | **`© 2026 Paname Dev`** : l'année de première publication, puis `© 2026–<année en cours>` ; jamais l'année seule en dur sans raison |
| Mention de conception | **Une seule formule : `Codé par Claude, pensé par Paname Dev`** (Claude, par Anthropic). **Avec modération** : à quelques endroits « signature » seulement, une fois par endroit : écran « À propos » / Paramètres, pied de page (site, page de confidentialité), bas du README, description du store. Jamais dans l'interface courante ni à chaque écran |
| Promesse | **Pas de slogan répété.** Aucune de nos apps n'a de pub ni de pistage, mais on ne le martèle pas : on le dit **à un seul endroit**, la page de confidentialité (et la déclaration « Sécurité des données » du store), là où c'est un fait précis et vérifiable. Pas dans l'interface, les pieds de page, les fiches du site, les badges ni les README. « Données chez toi », « hors-ligne », « zéro serveur » : seulement app par app, quand c'est exact |
| Langue | Français, tutoiement, ton simple et direct |

Ancien contact à **remplacer partout** : `contact@grandpaname.fun`. Grand Paname quitte son ancien domaine ; le nom de l'app, lui, ne change pas.

### La ligne type

- Pied de page / README / « À propos » : `© 2026 · Codé par Claude, pensé par Paname Dev · contact@panamedev.fr` (la formule nomme déjà l'éditeur). Dans la **page de confidentialité**, la rubrique « Éditeur » garde `Paname Dev` en toutes lettres.

## 2. Où ça doit apparaître (liste de contrôle par app)

À cocher pour chaque app, et à garder cohérent à chaque modification.

- [ ] **Adresse** : l'app web est servie sur son sous-domaine `<nom>.panamedev.fr` (l'ancienne adresse redirige) et tous les liens (README, store, pages légales, site vitrine) pointent vers la nouvelle.
- [ ] **Icône** à jour (idées de la section 3 bis, librement).
- [ ] **Écran « À propos » / Paramètres** de l'app : version, ligne de crédit (section 1), lien confidentialité, contact.
- [ ] **Page de confidentialité** : rubrique « Contact » = `contact@panamedev.fr`, pied de page = ligne de crédit, date de mise à jour.
- [ ] **README du dépôt** : en bas, la ligne de crédit.
- [ ] **Fiche du store** (Play Store, etc.) : e-mail de contact du développeur, mention « Codé par Claude, pensé par Paname Dev » dans la description longue (une seule fois), lien de confidentialité.
- [ ] **Site / PWA** (si applicable) : pied de page, `<meta name="author">`, manifeste.
- [ ] **Licence** : si une licence existe, le titulaire est `Paname Dev`.
- [ ] **Fichier de consignes Claude du dépôt** (`CLAUDE.md` ou `AGENTS.md`) : contient le bloc de la section 12.

## 3. Socle graphique (ce qui se partage)

| Sujet | Règle |
|---|---|
| Icône d'app | Quelques idées communes et une palette, à reprendre librement : section 3 bis |
| Coins | Cartes 14–22 px ; boutons et puces en pilule (999 px) |
| Accent | **Une seule couleur d'accent par app**, pour les actions et l'état actif. Le rouge est réservé aux problèmes |
| Thèmes | Toute nouvelle couleur vérifiée en clair et en sombre (Grand Paname ajoute un sombre OLED) |
| Mouvement | Courbe `cubic-bezier(.2,.8,.2,1)`, 250–400 ms, apparition douce vers le haut ; respecter `prefers-reduced-motion` |
| Vie privée | **Aucune pub, aucun pistage** : vrai pour toutes les apps, mais dit seulement dans la page de confidentialité (pas de slogan dans l'interface, le site ou les fiches). **Ne pas écrire « données chez toi » pour toutes** : faux pour Tool Proj (Supabase), Score Board en ligne (Firebase), Grand Paname (API d'Île-de-France Mobilités) ; à réserver aux apps où c'est exact (Desk Mail, Near Pass) |
| Services tiers | **Aucune requête vers un tiers pour afficher l'app** : polices, bibliothèques et scripts sont **hébergés avec l'app** (pas de Google Fonts, jsDelivr, unpkg, cdnjs…), car ces services voient l'adresse IP de l'utilisateur. Les services **nécessaires** (tuiles de carte, API de données, base de données, connexion) sont autorisés mais **nommés dans la page de confidentialité** de l'app |
| Pages légales obligatoires | **Toute app a une page de confidentialité**, même courte : éditeur (Paname Dev), contact, ce qui est stocké et où, services tiers utilisés (nommés), date de mise à jour (à changer à chaque modification) |
| Nom | **Un seul nom partout** : sous l'icône du téléphone, fiche de store, README, interface, thème et dépôt. Exemple à corriger : « PanaGames » → « Score Board » |
| Identifiant technique | Pour une app **pas encore publiée**, un identifiant de la forme `fr.panamedev.<app>` (**adopté**, 2026-10-28) ; il ne peut plus changer après la première publication. Les apps déjà publiées gardent le leur (ex. Grand Paname : `fun.grandpaname.app`) |
| Mention de conception | **Exacte** : « Codé par Claude, pensé par Paname Dev » (formule unique, avec modération) ; si un autre outil a réellement contribué, on le dit (Grand Paname n'a plus de trace de Gemini : il n'affichera que Claude) |
| Pages légales | Gabarit sobre : fond neutre, carte « En résumé » avec filet d'accent à gauche, accent de l'app |
| Ombres | Trois niveaux (grande, moyenne, petite) définis **par thème** : profondes en sombre, douces et teintées bleu nuit en clair. Elles ne doivent jamais être coupées par un conteneur |
| Boutons | Pilule ; au survol : léger soulèvement et reflet qui glisse ; le bouton plein prend le dégradé du titre. Écrire le survol avec `translate`/`scale` (pas `transform`, que les animations d'apparition écrasent) |
| Séparation des apps (site) | Filet teinté de l'accent de l'app + grand logo de l'app à côté de l'en-tête (ordinateur ; a remplacé le numéro décoratif le 2026-12-22) ; en-tête dans l'ordre titre, description, étiquettes, boutons |
| Textes | Phrases courtes, vocabulaire simple, pas de jargon ; mêmes mots pour les mêmes états (en cours, terminé, en direct, hors ligne) |

## 3 bis. Icônes : quelques idées communes, à reprendre librement

Inspirées de Tool Proj et Desk Mail (leur charte d'icônes complète est gardée comme référence dans `branding/charte-icones-paname.html`). Ce ne sont **pas des règles** : chaque app garde son âme, et on reprend une idée seulement quand elle sert l'app.

- **Une palette douce partagée** pour les objets de l'icône (des pastels, jamais criards). Jaune et rose sont ceux de Tool Proj et Desk Mail ; les autres sont des **propositions** dans la même douceur, à valider à l'œil sur une vraie icône :

| Pastel | Valeur | Statut |
|---|---|---|
| Jaune | `#ffe66d` | en usage |
| Rose | `#ff9ec3` | en usage |
| Ciel | `#8fd3ff` | proposition |
| Pêche | `#ffb27a` | proposition |
| Menthe | `#a8e6a1` | proposition |
| Lavande | `#cdbcff` | proposition |
| Crème | `#fff4d6` | proposition |
- **Une couleur par app**, avec une version plus foncée pour les détails et le trait (l'« encre »).
- **Des formes plates et arrondies**, sur un fond uni en carré arrondi.
- **Des objets qui se chevauchent**, un peu inclinés, pour donner de la vie.
- **Rester lisible en tout petit** (32 px).

**Mesures de référence** (pour une icône de 512 px ; tout se règle en pourcentage de la taille, donc ça se transpose à toute taille) :

| Quoi | Repère |
|---|---|
| Coins du carré de fond | **22 %** du côté (≈ 113 px) |
| Marge intérieure | **12 %** de chaque côté (≈ 62 px) : le dessin reste dans le carré intérieur |
| Épaisseur du trait (symbole) | **≈ 4,5 %** de l'icône (≈ 23 à 30 px), bouts et angles arrondis |
| Coins des objets | **≈ 14 %** de la hauteur de l'objet (≈ 20 à 30 px) |
| Inclinaison des objets | **+12°** (derrière) et **−6°** (devant) chez Desk Mail ; ≈ 6° et −4° chez Tool Proj |
| Tailles de test | 96, 48 et 32 px |

Ce sont des **repères pour garder l'air de famille**, pas des obligations : s'écarter un peu est normal quand l'icône l'exige.

| Couleur · app (teinte) | Fond | Encre |
|---|---|---|
| Corail · Desk Mail (31°) | `#e8604c` | `#a63a2b` |
| Ocre · Score Board (108°) | `#878300` | `#5f5c02` |
| Vert canard · Tool Proj (185°) | `#0d7c72` | `#0d5c55` |
| Bleu · UrbaSim (253°) | `#3f80ca` | `#285a93` |
| Magenta · Near Pass (322°) | `#a261ac` | `#75427c` |

**Palette calculée** (`python3 scripts/palette.py`) : elle part de **Tool Proj et Desk Mail, qui ne bougent pas**. Les autres couleurs sont placées sur la roue (OKLCH) pour que **l'écart entre deux voisines soit le même (70 à 77°)** : aucune app n'est proche d'une autre. Elles prennent la luminosité et l'intensité **moyennes** de Tool Proj et Desk Mail (L 0,59, C 0,13). L'encre est la même teinte, plus sombre (L −0,13). Attribution **validée** (2026-10-28) : Ocre pour Score Board, Bleu pour UrbaSim, Magenta pour Near Pass. Ces couleurs sont calculées, pas encore testées sur une vraie icône. Le Ocre sort un peu olive : à cette luminosité, le jaune ne peut pas être autre chose. **Grand Paname est hors palette** (couleurs de son logo, exception acceptée).

**Réserve** : le milieu exact entre deux couleurs voisines, même luminosité et même intensité, pour de futures apps, **en plus** des couleurs principales (voir la règle d'éloignement ci-dessous). 

| Couleur (teinte) | Fond | Encre |
|---|---|---|
| Orange brûlé (69°) | `#ae6e05` | `#7d4d00` |
| Vert (146°) | `#44924e` | `#2b6833` |
| Cyan · Open Page (219°) | `#0a8ca9` | `#046378` |
| Violet (288°) | `#7b70c5` | `#574e90` |
| Rose (356°) | `#b85b80` | `#853d5a` |

**Règle d'éloignement** (la luminosité ne compte pas : deux couleurs de même teinte se confondent, claires ou foncées) : **60° de teinte minimum** entre deux couleurs principales, et entre deux couleurs de réserve ; **30° minimum** entre une principale et une réserve (les réserves sont à 35° de leurs voisines : elles passent). On peut donc utiliser les réserves en plus des principales, mais **jamais deux réserves proches** (elles sont à 69° ou plus l'une de l'autre, donc toutes compatibles entre elles). La roue tient ainsi jusqu'à **10 apps**. `python3 scripts/palette.py` vérifie la liste des apps et signale les paires trop proches. **Exception acceptée : Grand Paname** garde le bleu de son logo (228°), proche de Tool Proj et d'UrbaSim ; ce n'est pas un conflit.


**Palette propre de Grand Paname : les couleurs de son logo** (mesurées sur `assets/img/grandpaname.png`) : un fond bleu nuit et les couleurs des lignes du réseau.

| Rôle | Couleur | Valeur |
|---|---|---|
| Fond du logo | bleu nuit | `#041b3b` |
| Ligne | rouge | `#e23f3a` |
| Ligne | jaune | `#f8c607` |
| Ligne | vert | `#33b368` |
| Ligne | bleu | `#0ca8d8` |

Les couleurs des lignes de métro, RER et tram dans l'app viennent des données officielles du réseau, jamais du thème. L'interface de l'app a en plus ses trois thèmes (clair, sombre, OLED), décrits dans son propre guide graphique (`docs/guide-graphique.md`, dépôt `grand-paname-app`) ; police GrandParis. Sur le site vitrine, l'accent de Grand Paname est le bleu de son logo, `#0ca8d8` (texte bleu nuit `#041b3b` sur les boutons pleins, pour la lisibilité).

## 4. L'âme de chaque app (reste libre)

| App | Accent | Matière / ambiance | Police | Plateforme |
|---|---|---|---|---|
| Grand Paname | Couleurs du logo : fond `#041b3b`, lignes rouge `#e23f3a`, jaune `#f8c607`, vert `#33b368`, bleu `#0ca8d8` (accent du site : le bleu du logo `#0ca8d8`) | Carte plein écran, barre de recherche et navigation flottantes, verre dépoli, trois thèmes (clair, sombre, OLED) | GrandParis | Android (Expo) |
| Tool Proj | `#0d7c72` (vert, encre `#0d5c55`) | Papier : post-it colorés légèrement penchés | Système | Web / PWA, bureau + mobile |
| Desk Mail | `#e8604c` (corail, encre `#a63a2b`, icône : deux enveloppes rose et jaune) | Sobre et dense, logiciel de bureau ; accents corail | Segoe UI | Windows |
| Near Pass | Magenta `#a261ac` (encre `#75427c`), couleur de la palette ; l'icône radar violette actuelle reste provisoire | Radar, halos, lumière | Système | Android |
| Score Board (écrit « Score Board » dans l'app) | Ocre `#878300` (encre `#5f5c02`), couleur de la palette, appliquée à l'icône (pion rose et dé bleu ciel) ; thème de l'app `#1f6f5c` + jaune | Papier crème, contour épais sombre, ombre pleine ; chaque jeu a sa carte en dégradé (Tarot violet, Skyjo bleu, Aventuriers du Rail rouge, Sushi Go Party corail, 6 qui prend orange) | Système, titres gras | Android + Web / PWA |
| Open Page | Cyan `#0a8ca9` (encre `#046378`), couleur de réserve de la palette ; icône : deux feuilles (PDF et HTML) et un surligneur sur fond cyan | Sobre, outil de bureau : lecteur et éditeur de PDF, lecteur de pages HTML locales | Système (à confirmer) | Windows, hors ligne |
| UrbaSim (jeu, bêta) | Bleu `#3f80ca` (encre `#285a93`), couleur de la palette, utilisée comme **accent** (boutons, site vitrine) ; **icône : skyline colorée sur le fond de Grand Paname `#041b3b`** (dessin réduit à 90 %, recentré ; exception à la palette, choix de l'auteur) ; ancien bouton `#2a6ff0` | Ciel en dégradé, immeubles colorés (rose, jaune, bleu, vert), ton ludique | Système | Web, version bureau (mobile non optimisé) |

Sur le site : une app = une variable `--a`.

## 5. Ton éditorial

- On parle à l'utilisateur (« tu »), on va droit au but, on dit ce que l'app fait avant comment.
- Une promesse n'est affichée que si elle est vraie dans le code (ex. « aucun serveur » seulement pour une app sans serveur).
- **L'histoire de la marque** : des apps que l'auteur a toujours voulu avoir et qui n'existaient pas, donc il les a créées. « Par un utilisateur, pour les utilisateurs. » On ne dit jamais « fait à la main » (les apps sont codées avec Claude) ni « fait en France » sans preuve.
- Pas de superlatifs creux. Des faits : « hors-ligne », « 6 jeux », « code à 4 caractères ».

## 6. Recette pour une nouvelle app

1. Choisir un accent (contraste ≥ 4,5:1 pour le texte sur le bouton plein ; sinon texte sombre).
2. Dessiner l'icône (idées de la section 3 bis, librement) et la déposer dans `assets/img/` (carrée, PNG ou SVG).
3. Ajouter une entrée dans `data/apps.json` : `slug`, `name`, `icon`, `accent`, `glow`, `format` (`phone`, `window` ou `duo`), `tag`, `tagline`, `pitch`, `chips`, `links`, `legal`, `hero_hint` et `features` (une par diapo : titre, texte, `hint` de la capture à fournir) ; optionnels : `tile` (couleur de la tuile du logo et de l'animation, par défaut l'accent) et `title_font` (police du titre).
4. Lancer `python3 scripts/build_site.py` : la barre de navigation, l'icône de l'accueil et la section avec son carrousel se génèrent seules, avec l'accent de l'app (aucun CSS à écrire).
5. Déposer les captures dans `assets/shots/<slug>/` (section 9). Le déploiement sur OVH est automatique à chaque modification (section 11).
6. Appliquer la liste de contrôle de la section 2 et ajouter l'app au tableau de la section 4 et de la section 7.

**Le logo du site est fixe** : six tuiles en cercle (`LOGO_TILES` dans `scripts/build_site.py`), qui ne change pas quand on ajoute une app ; `assets/img/favicon.svg` en est tiré. Les icônes de la page d'accueil, elles, viennent de `data/apps.json` (champ `tile` = couleur de la tuile de l'animation) et **défilent en continu**, quel que soit leur nombre. Reste manuel : si besoin, un décor dessiné (`data/mockups/<slug>.html`) avant les vraies captures.

## 7. État de l'harmonisation (à tenir à jour)

Légende : ✅ fait · 🟡 partiel · ⬜ à faire · ❌ manque important · ❓ non vérifiable. Audit des dépôts du 2026-10-28 : rapport détaillé dans `branding/audit-depots-2026-10-28.md`. **Les lignes autres que Tool Proj et le site datent de l'audit** (mises à jour partielles depuis, d'après les derniers commits) : à revérifier dépôt par dépôt avant de s'y fier. Depuis le 2026-12-07, **plus aucune app ne répète le slogan « sans pub, sans pistage »** : celles qui l'ont encore dans l'interface, leurs fiches ou leurs consignes doivent l'enlever.

| App | Contact `@panamedev.fr` | Copyright | Mention Claude | Nom | Bloc charte (consignes) | Page de confidentialité | Requêtes tiers inutiles |
|---|---|---|---|---|---|---|---|
| Grand Paname | ⬜ ancien `grandpaname.fun` (app + page) | ⬜ | 🟡 « Gemini et Claude » → à passer en « Claude » seul | ✅ | ⬜ | ⬜ contact, ©, date | ⬜ Leaflet via unpkg (tuiles CARTO : service nécessaire, à nommer) |
| Tool Proj | ✅ (v0.20.2) | ✅ | ✅ | ✅ | ✅ | ✅ `confidentialite.html` | ✅ polices et supabase-js hébergés |
| Desk Mail | ⬜ ancien (page) | ⬜ | ❓ | ✅ | ❓ | 🟡 éditeur ✅, encore bleue | ✅ (page) / ❓ (app) |
| Near Pass | ⬜ ancien (page) | ⬜ | ❓ | ✅ | ❓ | ⬜ | ✅ (page) / ❓ (app) |
| Score Board | 🟡 identité reprise dans la version web 0.016 (28/10), à revérifier | 🟡 idem | 🟡 idem | ❌ « PanaGames » sous l'icône Android (à revérifier) | 🟡 bloc posé, **à mettre à jour** (plus de slogan) | 🟡 refaite le 28/10, à revérifier | ✅ (aucune trouvée) |
| UrbaSim (jeu) | ⬜ à revérifier | ⬜ | ⬜ | ✅ | ⬜ | 🟡 page créée le 28/10 (identifiant `fr.panamedev.urbasim`), à revérifier | ✅ (tuiles OSM : à nommer) |
| NASFlix Player | **Rouge `#ff2d3d`** : **écart assumé à la charte** (le rouge y est réservé aux problèmes ; ici c'est l'identité de l'app, voulue par l'auteur), donc hors palette §3 bis | à préciser par l'app | à préciser | Windows |
| Open Page | ⬜ à poser | ⬜ | ⬜ | ✅ | ⬜ | ⬜ à créer | ❓ à vérifier (app) |
| Site Showroom | ✅ | ✅ | ✅ | ✅ | — | — | ✅ polices hébergées, **aucune requête tierce** |

## 8. Journal des décisions de design

Du plus ancien au plus récent.

**2026-10-27**
- Création de la charte : socle léger, une couleur d'accent par app, tutoiement. Domaine `panamedev.fr`, contact unique `contact@panamedev.fr`, copyright et mention de conception à poser partout.
- Slogan du site remplacé par l'histoire réelle : « Des apps faites pour l'utilisateur, par un utilisateur. » (le paragraphe d'intro raconte : des apps que l'auteur voulait, qui n'existaient pas, donc il les a créées). « Fait à la main » retiré (faux, les apps sont codées avec Claude). « Hors-ligne » ne se dit que page par page ; « sans pub, sans pistage » est vrai pour toutes les apps et se dit partout.
- UrbaSim est désormais le **jeu** « Le Monopoly de l'immobilier réel » (bêta) ; l'outil de pré-faisabilité d'origine reste en ligne mais n'est plus la vitrine. Son accent passe de l'orange au bleu du jeu.
- Le site devient une page unique avec un carrousel par app (capture + texte qui changent), à la place de sous-pages. Thèmes clair et sombre ; chaque capture existe en version claire et sombre. Vraies captures dans des cadres de téléphone (plus de maquettes dessinées pour Grand Paname, Score Board, UrbaSim).
- Mise en page en alternance : une app sur deux en miroir (capture à gauche, texte à droite) pour éviter la répétition.
- Tool Proj montré en version bureau **et** mobile (format `duo`) ; UrbaSim en version bureau uniquement (le mobile n'est pas optimisé).
- Charte d'icônes de Desk Mail intégrée **en version très légère** (section 3 bis) : une palette et des idées à reprendre librement, aucune règle ni interdit. Tool Proj prend son vert d'icône `#0d7c72` comme accent. Near Pass garde son icône radar provisoire.
- Icône réelle de Desk Mail (corail, deux enveloppes) : l'accent passe du bleu au corail.
- Décisions : on garde toute la palette élargie ; la palette de Grand Paname est une catégorie à part ; l'app s'écrit « Score Board » ; « sans pub, sans pistage » est vrai pour toutes les apps ; l'icône du site garde les six icônes, disposées **en cercle** (jamais l'icône d'une app seule).
- Animation d'accueil : le logo (tuiles des apps en cercle sur fond sombre) apparaît, tourne, puis son fond s'agrandit jusqu'à devenir le fond de la page pendant que les tuiles se transforment en icônes et se posent sur la rangée de l'accueil. Rien ne l'interrompt (le défilement est bloqué pendant les 3,8 s pour que le cercle reste aligné) ; elle est désactivée si l'utilisateur a demandé moins d'animations.

**2026-10-28**
- Ombres : trois niveaux définis par thème (voir section 3) ; le carrousel ne les rogne plus. Zone de survol du carrousel invisible aux clics (elle recouvrait les boutons de l'en-tête : correctif).
- En-tête de chaque app : titre puis description, dans la colonne du texte ; filet teinté entre les apps et grand logo de l'app à côté de l'en-tête (sur ordinateur ; sur téléphone, la petite icône près du type suffit).
- Boutons : soulèvement, reflet qui glisse, dégradé du titre sur le bouton plein (avec `translate`/`scale`).
- Maquette Tool Proj interactive : on coche le rond d'un post-it pour le barrer, et inversement ; tableau à plat (l'inclinaison 3D décalait les clics).
- Indicateur de défilement de l'accueil : un simple chevron animé, discret, sans pastille ; plus bas.
- Mise en ligne sur OVH (SFTP, déploiement automatique), fichiers CSS et JS versionnés dans leur adresse pour éviter les anciens fichiers en cache (section 11).
- Palette de Grand Paname corrigée : ce sont les **couleurs de son logo** (fond bleu nuit et quatre couleurs de lignes), pas les couleurs de l'interface de l'app.
- Accent de Grand Paname sur le site : le bleu du logo `#0ca8d8` (à la place de `#3aa0ff`), avec un texte bleu nuit `#041b3b` sur les boutons pleins car le blanc y serait peu lisible.
- Liens d'ancre du site (menu, logo, flèche, « Découvrir ») : le défilement se fait sans laisser `#…` dans l'adresse, pour que l'animation d'accueil se rejoue au rechargement. Un lien partagé vers une section (`/#desk-mail`) arrive directement sur la section, sans animation.
- Audit des dépôts d'apps (lecture seule) : rapport dans `branding/audit-depots-2026-10-28.md`. Constats : aucun outil de pub ni de mesure d'audience dans le code, mais « données chez l'utilisateur » n'est pas vrai pour toutes les apps (Tool Proj : Supabase ; Score Board web : Firebase) : à dire seulement « sans pub, sans pistage ». Liens du site corrigés vers `toolproj.panamedev.fr` et `urbasim.panamedev.fr` (bouton « Jouer »).
- **Promesse corrigée** : seule « **sans pub, sans pistage** » est vraie pour toutes les apps ; « données chez l'utilisateur » est retiré (voir section 3). Nouvelles règles d'harmonisation : aucune requête tierce inutile (polices et bibliothèques hébergées avec l'app), page de confidentialité obligatoire, nom unique partout, mention de conception exacte, identifiant `fr.panamedev.<app>` pour les apps non publiées.
- Site vitrine : polices Inter et Bricolage Grotesque hébergées (`assets/fonts/`), plus aucune requête vers Google : vérifié, un seul domaine contacté.
- **Tool Proj 0.20.2 (2026-10-28)** : harmonisé. Polices (Bricolage Grotesque, Figtree, Kalam) et supabase-js hébergés avec l'app (zéro requête tierce mesurée), page `confidentialite.html`, liens + « © 2026 Paname Dev » sur l'écran de connexion et Mon compte, bloc de la charte dans `CLAUDE.md`. Non fait : l'audit mobile complet (`test/mobile-audit.cjs`, demande Supabase local).
- **Palette d'apps (2026-10-28)** : palette calculée à partir de Tool Proj (185°) et Desk Mail (31°), points fixes, avec les autres teintes à écart égal sur la roue (OKLCH). Attribution validée : Ocre → Score Board, Bleu → UrbaSim, Magenta → Near Pass ; Grand Paname hors palette (couleurs de son logo, exception acceptée). 5 couleurs de réserve utilisables en plus. Règle d'éloignement : 60° mini entre deux couleurs du même groupe, 30° entre principale et réserve. `scripts/palette.py` vérifie. Les apps concernées doivent adapter leur icône (Score Board : ocre ; UrbaSim : bleu ; Near Pass : magenta) ; le site vitrine garde les anciennes couleurs tant que les icônes n'ont pas changé.
- **Décisions du 2026-10-28** : copyright **© 2026 Paname Dev** confirmé (pseudo de développeur) ; la mention devient « Pensé par Paname Dev et codé par Claude » (longue) et « Codé par Claude » (courte), pour toutes les apps, parce que l'idée et la conception sont de Paname Dev (Grand Paname : plus aucune trace de Gemini) ; identifiant `fr.panamedev.<app>` adopté pour toute nouvelle app ; sous-domaine = nom de l'app ; icône de Grand Paname inchangée, icônes de Score Board et d'UrbaSim refaites aux couleurs de la palette et intégrées au site vitrine ; la charte en HTML est en ligne sur `https://panamedev.fr/branding/charte-paname-dev.html`.
- **Icônes de Score Board (ocre) et d'UrbaSim (bleu) intégrées (2026-10-28)** : le site vitrine reprend leurs nouvelles icônes et couleurs ; Score Board a maintenant un bouton « Ouvrir l'app » vers `scoreboard.panamedev.fr`. Animation d'accueil : le logo attend 0,8 s avant de tourner.
- **UrbaSim, icône (2026-11-02)** : retour à l'ancienne icône (fond sombre, skyline colorée) ; la version à fond bleu de la palette est abandonnée. Le Bleu `#3f80ca` reste la couleur d'accent de l'app (site, boutons). Exception assumée à la règle « fond d'icône = couleur de la palette ».
- **UrbaSim, icône finale (2026-11-02)** : skyline colorée sur le bleu nuit de Grand Paname `#041b3b`, dessin à 90 % recentré (marge de 12 % respectée). Remplace la version à fond noir.
- **Nouvelle app : Open Page (2026-11-09)** : lecteur et éditeur de PDF + lecteur de pages HTML locales, bureau Windows, hors ligne. Couleur d'accent : **Cyan de la réserve `#0a8ca9`** (encre `#046378`, 219°) ; conforme à la règle d'éloignement (34° de Tool Proj et d'UrbaSim, en groupe mixte ; Grand Paname est en exception). Identifiant `fr.panamedev.openpage`. Icône fournie par l'auteur (2026-11-09) : deux feuilles (PDF crème et HTML lavande) et un surligneur jaune sur fond cyan, intégrée au site vitrine (`assets/img/openpage.png`). Ajoutée au site vitrine (7ᵉ app) ; textes à valider, pas encore de captures ni de page de confidentialité.
- **Logo fixe et icônes qui défilent (2026-11-11)** : le logo du site ne dépend plus du nombre d'apps (six tuiles en cercle, couleurs fixes ; `LOGO_TILES` dans `scripts/build_site.py`). Animation d'accueil **inchangée** : le logo attend 0,8 s, tourne, et ses six tuiles deviennent les six premières icônes, qui se mettent en ligne. Une fois en ligne, la rangée **défile vers la gauche en boucle** (≈ 45 px/s, sans jamais s'arrêter), ce qui fait passer toutes les icônes. Écart fixe entre deux icônes (1,6 × leur largeur, jamais de chevauchement), une sur deux en haut et une sur deux en bas **sans exception, y compris à la jonction de la boucle**. La rangée **traverse toute la largeur de l'écran** (elle s'efface seulement en touchant les bords) et se répète pour que l'écran soit toujours plein ; les icônes au-delà de la sixième, ou ajoutées côté gauche, apparaissent **en fondu** au lieu de surgir d'un coup. Mouvement réduit : pas de défilement, toutes les icônes restent affichées en ligne.
- **Passage clair ↔ sombre : lever du soleil / de la lune (2026-11-12)** : au clic sur le bouton de thème, **seul l'astre du thème qu'on va avoir est montré** (le soleil pour le clair, la lune pour le sombre). Il va **toujours de gauche à droite** : il **arrive d'en bas à gauche, monte en arc au-dessus de l'écran, et sort à droite, au milieu de la hauteur, déjà hors de l'écran** (même sur téléphone, où il est plus petit). Une lueur orangée puis bleu nuit l'accompagne, et les couleurs de la page se fondent (≈ 2 s). Le thème change au milieu du trajet ; tout est calé sur l'animation elle-même, donc un téléphone lent la joue jusqu'au bout. Mouvement réduit : bascule instantanée. Cliquer plusieurs fois de suite suit bien le dernier clic. Attention : les classes de l'animation (`sky-sun`, `sky-moon`) ne doivent jamais reprendre `.sun` / `.moon`, noms des petites icônes du bouton.
- **Survol des icônes d'accueil (2026-11-12)** : l'ancien effet qui suivait la souris (parallaxe) est supprimé (il ne touchait que les icônes affichées au départ). À la place, **l'icône pointée grossit (×1,32) et les autres s'écartent un peu** (les voisines de 26 px, les plus lointaines à peine), pour toutes les icônes, y compris celles qui défilent. Uniquement avec une souris ; rien sur écran tactile.
- **Identité visuelle du compte développeur (2026-11-24)** : logo 512 × 512 et bannière 4096 × 2304 pour la Play Console, en 4 moments de la journée (aube, jour, coucher, nuit) : les toits de Paris au crépuscule, une lucarne allumée par app (voir la section 13). Remplace une première piste jugée trop proche de Grand Paname.
- **Fin du slogan « sans pub, sans pistage » partout (2026-12-07)** : l'utilisateur trouvait qu'il se répétait dans toutes les apps. Il n'est plus un slogan : l'absence de pub et de pistage reste vraie et se dit **uniquement dans la page de confidentialité** (et la déclaration « Sécurité des données » du store). Retiré du site (badge « Aucun pistage » de Desk Mail et d'Open Page) et du bloc à copier dans les consignes des apps ; les apps qui ont déjà l'ancien bloc doivent le mettre à jour et retirer la phrase de leur interface et de leurs fiches.
- **Actualisation de la charte (2026-12-08)** : numéros de section décoratifs sans limite (plus « 01 à 06 »), état d'harmonisation signalé comme daté, section 9 complétée avec les animations actuelles du site, section 11 avec le repli de déploiement, nouvelle section 13 (identité visuelle du compte développeur). Pas encore refait (commits perdus lors d'un changement de session) : le dépôt des fiches par chaque app (`showroom/` dans le dépôt de l'app) et les liens de boutique et de téléchargement.
- **Une seule mention, avec modération (2026-12-08)** : la formule devient **« Codé par Claude, pensé par Paname Dev »**, à la place des deux versions (longue et courte). Elle remplace aussi, comme « chose à mettre partout », le slogan retiré le 2026-12-07 : mais **à quelques endroits seulement** (à propos, pied de page, README, description du store), jamais à chaque écran. Appliquée au site vitrine et à Tool Proj ; les autres apps doivent la reprendre.
- **NASFlix Player (2026-12-22)** : app branchée sur sa fiche `showroom/` (`MaxPyroli/nasflix-player`, branche `main`). Elle **garde un accent rouge `#ff2d3d`** : écart assumé à la charte (le rouge y est normalement réservé aux problèmes), décidé par l'auteur ; le vérificateur de palette ne le compte pas. Les autres règles de la charte s'appliquent.
- **Tout est sauvegardé sur GitHub (2026-12-23)** : chaque app a son dépôt avec tout le code et tout ce qui sert à Claude, poussé à la fin de chaque tâche (section 16).
- **Priorité au store (2026-12-23)** : quand une app a un lien Google Play ou Microsoft Store, ce bouton est le principal ; les autres sont plus petits, en dessous (section 14).
- **Bouton Microsoft Store (2026-12-22)** : type `msstore` (« Microsoft Store · Windows ») ; tout lien vers `apps.microsoft.com` prend automatiquement ce bouton (section 14).
- **Logo à la place du numéro (2026-12-22)** : sur le site, le grand numéro (01, 02…) à côté de chaque app est remplacé par son logo, avec une ombre à sa couleur.
- **Guide des apps et page des ressources (2026-12-22)** : `GUIDE-APPS.md` (mode d'emploi pas à pas pour régler la page d'une app) et une page d'accueil `https://panamedev.fr/branding/` qui liste la charte et le guide avec leur **date de dernière modification** et les **derniers changements** (lus dans ce journal : toute puce `- **Titre (AAAA-MM-JJ)**` apparaît). Adresses stables, y compris en Markdown brut pour les conversations de Claude (`/branding/CHARTE.md`, `/branding/GUIDE-APPS.md`). Le bloc de la section 12 pointe désormais sur ces adresses.
- **Fiches déposées par chaque app (2026-12-16)** : chaque conversation d'app règle sa page (type, nom, captures, boutons, confidentialité) dans le dossier `showroom/` de son dépôt ; le site la relit à chaque mise en ligne et chaque nuit (section 15). `fetch_apps.py`, `data/sources.json`.
- **Boutons d'accès standard (2026-12-11)** : trois types de bouton identiques pour toutes les apps (web, Google Play, téléchargement Windows) + « Bientôt » ; voir section 14. Ajoutés le même jour : téléchargement direct depuis les releases GitHub (version et taille automatiques) et bouton « Rejoindre la bêta ».
- **Open Page (2026-12-14)** : boutons de téléchargement direct depuis les releases du dépôt `MaxPyroli/open-page` (**x64** en principal, **ARM64** en secondaire, fichiers `OpenPage-Setup-x64.exe` / `-arm64.exe`) ; page de confidentialité hébergée sur le site (`legal/open-page.html`, copie de `public/confidentialite.html` du dépôt de l'app, à recopier quand elle change). **Habillage de l'installeur** : bandeau en cyan foncé `#046378` portant l'icône de l'app.
- *(à compléter à chaque décision, avec la date et l'app concernée)*

## 9. Site vitrine : page unique, carrousels et captures d'écran

Le site est **une seule page** (`index.html`). Chaque app y a une section avec un **carrousel** : flèches, points et balayage tactile ; à chaque diapositive, la capture d'écran change et le texte à côté aussi. Le contenu vient de `data/apps.json`, et les sections se génèrent avec `python3 scripts/build_site.py` (le workflow GitHub Pages le fait aussi à chaque déploiement).

- **Thèmes** : le site suit le thème de l'utilisateur (clair ou sombre), avec un bouton pour changer. Les captures suivent aussi.
- **Animations de l'accueil** (état au 2026-12-08) :
  - **Introduction** : le logo (six tuiles en cercle, fixe) attend 0,8 s, tourne, puis ses tuiles deviennent les six premières icônes et se mettent en ligne ; le fond du logo grandit jusqu'à devenir le fond de la page. Rien ne l'interrompt ; elle ne se joue pas si l'adresse porte une ancre (`#…`) ni en mouvement réduit.
  - **Rangée d'icônes** : écart fixe (1,6 × la largeur d'une icône, jamais de chevauchement), une sur deux en haut et en bas **sans exception, même à la jonction de la boucle** ; elle traverse **toute la largeur de l'écran** et défile vers la gauche en boucle (≈ 45 px/s) **sans jamais s'arrêter** ; les icônes s'effacent aux bords, et celles qui arrivent côté gauche ou après la sixième apparaissent en fondu. Mouvement réduit : rangée fixe, toutes les icônes affichées.
  - **Survol** (souris seulement) : l'icône pointée grossit (×1,32) et les autres s'écartent un peu, y compris celles qui défilent.
  - **Changement de thème** : lever du soleil ou de la lune (voir le journal du 2026-11-12) ; seul l'astre du thème qu'on va avoir est montré, de gauche à droite, pendant que les couleurs se fondent (≈ 2 s). Les classes de l'animation (`sky-sun`, `sky-moon`) ne doivent jamais reprendre `.sun` / `.moon`, noms des icônes du bouton.
- **Captures** : à déposer dans `assets/shots/<slug>/`, **en deux versions** : `NN-light.jpg` (thème clair) et `NN-dark.jpg` (thème sombre). `.png` et `.webp` sont acceptés. Si une seule version existe, elle sert pour les deux thèmes ; `NN.jpg` sans suffixe sert aussi pour les deux.
- **Numérotation** : `01` = vue d'ensemble, puis `02`, `03`… une par fonctionnalité, dans l'ordre de `features` dans `data/apps.json`.
- **Formats** (champ `format` de chaque app dans `data/apps.json`) :
  - `phone` : capture brute du téléphone (portrait) : Grand Paname, Near Pass, Score Board.
  - `window` : capture de la version bureau (16:10) : Desk Mail, UrbaSim (la version mobile d'UrbaSim n'est pas à l'ordre du jour et n'est pas optimisée : ne pas la montrer).
  - `duo` : bureau **et** mobile dans le même cadre (fenêtre + téléphone qui la chevauche) : Tool Proj, qui existe dans les deux versions. Fichiers `NN-desktop-light.jpg`, `NN-desktop-dark.jpg`, `NN-mobile-light.jpg`, `NN-mobile-dark.jpg`.
  - Largeur 1000 à 1300 px, JPEG qualité ≈ 85.
- **Emplacement vide** : un cadre pointillé indique le fichier attendu et l'écran à montrer. Les maquettes dessinées (`data/mockups/<slug>.html`) servent de vue d'ensemble pour Tool Proj, Desk Mail et Near Pass tant que `01-…` n'existe pas.
- **Contenu des captures** : pas de données personnelles (vrais noms, e-mails, positions). Mettre des données de démonstration.
- **Nouvelle fonctionnalité d'une app** : ajouter une entrée dans `features` de `data/apps.json`, puis déposer la capture suivante.
- **Faits** : ne décrire que ce que l'app fait vraiment ; en cas de doute, demander à l'utilisateur.

## 10. Page visuelle de la charte

La page d'accueil des ressources est **https://panamedev.fr/branding/** (charte, guide des apps, versions Markdown, dates de mise à jour, derniers changements). Elle est reconstruite à chaque mise en ligne par `scripts/build_charte.py`.

`branding/charte-paname-dev.html` : une page autonome (icônes intégrées) qui résume cette charte avec les palettes et les mesures, pour en discuter. Elle est générée depuis `branding/charte-paname-dev.src.html` par `python3 scripts/build_charte.py`. **En cas d'écart, `CHARTE.md` fait foi** ; mettre la page à jour quand la charte change.

## 11. Hébergement et déploiement

- **En ligne** : `https://panamedev.fr` (hébergement OVH, Apache). `https://maxpyroli.github.io/showroom/` reste un secours.
- **Déploiement automatique** : à chaque modification poussée sur la branche, le workflow GitHub `.github/workflows/deploy-ovh.yml` assemble le site (`python3 scripts/package.py`) et l'envoie en **SFTP** dans `www/`. Les identifiants sont des *secrets* du dépôt (`SFTP_HOST`, `SFTP_USER`, `SFTP_PASSWORD`…), jamais dans un fichier ni dans une conversation. Détails : `hosting/LISEZMOI.md`.
- **Aucune requête tierce** : les polices (Inter, Bricolage Grotesque, GrandParis) sont dans `assets/fonts/` (licences OFL jointes) ; ne jamais remettre de lien vers Google Fonts ou un CDN.
- **Si l'outil d'envoi ne s'installe pas** (miroirs Ubuntu de GitHub injoignables, déjà vu le 2026-11-11), le workflow envoie les fichiers avec `curl` (SFTP) au lieu de `lftp` ; en cas d'échec du déploiement, relancer le workflow depuis GitHub (« Run workflow »).
- **Rien n'est supprimé** sur le serveur : un fichier retiré du site reste en ligne tant qu'on ne l'enlève pas à la main.
- **Cache** : les fichiers `style.css` et `main.js` sont versionnés dans leur adresse (`?v=…`, calculé par `scripts/build_site.py`), donc une mise à jour est prise en compte tout de suite. Ne jamais publier de CSS ou de JS sans passer par le script.
- **HTTPS forcé** (2026-10-28) : redirection active dans `hosting/.htaccess`. L'adresse `contact@panamedev.fr` existe chez OVH. Les sous-domaines suivent le nom de chaque app.
- **Paquet manuel** : `python3 scripts/package.py` produit `dist/panamedev-site.zip` (à envoyer à la main si besoin).

## 12. Bloc à copier dans le `CLAUDE.md` / `AGENTS.md` de chaque app

```md
## Charte Paname Dev
- La charte commune est publiée à une adresse stable, toujours à jour : **https://panamedev.fr/branding/CHARTE.md** (page d'accueil des ressources, avec la date de dernière modification et les derniers changements : https://panamedev.fr/branding/). Le mode d'emploi pour régler la page de l'app est **https://panamedev.fr/branding/GUIDE-APPS.md**. La lire au début d'une tâche qui touche à l'interface, aux textes, aux pages légales, au README ou au store.
- Identité à utiliser telle quelle : éditeur « Paname Dev », contact `contact@panamedev.fr`, copyright `© 2026 Paname Dev`, mention « Codé par Claude, pensé par Paname Dev » (formule unique, à quelques endroits « signature » seulement : à propos, pied de page, README, description du store). **Pas de slogan « sans pub, sans pistage »** dans l'interface, les pieds de page, les fiches, les badges ni les README : l'absence de pub et de pistage se dit **seulement dans la page de confidentialité** (et la déclaration « Sécurité des données » du store). Ne pas écrire « données chez toi » ni « hors-ligne » sauf si c'est exact pour l'app. Aucune requête vers un tiers pour afficher l'app : polices, bibliothèques et scripts hébergés avec l'app ; les services nécessaires (cartes, API, base de données) sont nommés dans la page de confidentialité. Toute app a une page de confidentialité, un seul nom partout et une mention de conception exacte.
- **Vitrine** : le dossier `showroom/` du dépôt de l'app (`app.json`, `icon.png`, `shots/`, `privacy_page`) règle la page de l'app sur https://panamedev.fr : le site le relit à chaque mise en ligne et chaque nuit. Le tenir à jour quand le nom, le type, la couleur, les fonctionnalités, les liens (site, Google Play, bêta, téléchargement), l'icône, les captures ou la page de confidentialité changent. Mode d'emploi : `showroom/LISEZMOI.md` et section 15 de la charte (`MaxPyroli/showroom`). Fiche invalide = le site garde la version précédente.
- **Sauvegarde** : tout le code et tout ce qui sert à Claude (`CLAUDE.md`, `.claude/`, décisions, docs, visuels) vit dans le dépôt GitHub de l'app ; *commit* et *push* à la fin de chaque tâche ; jamais de secrets ni de clés de signature dans le dépôt (section 16).
- Si l'app s'écarte de la charte, le signaler à l'utilisateur au lieu de corriger en silence ; si une décision de design est prise dans l'app, la rappeler à l'utilisateur à la fin pour qu'il la fasse noter dans la charte (section 8) depuis la conversation du showroom : une conversation d'app ne modifie pas ce dépôt.
```

## 13. Identité visuelle du compte développeur (Play Store)

Pour la fiche développeur de la Play Console : un **logo 512 × 512** (PNG) et une **bannière 4096 × 2304** (PNG, 16:9). Direction choisie le 2026-11-24 : **les toits de Paname**, volontairement différents de l'icône de Grand Paname.

- **Concept** : des toits parisiens en zinc, avec leurs cheminées et leurs lucarnes, sous un ciel qui change selon l'heure. **Une fenêtre allumée = une app** : les lucarnes prennent les couleurs des apps (corail, ocre doré, turquoise, bleu, magenta, cyan, rose), éclaircies pour briller. C'est l'histoire de la marque : un développeur, des apps faites une par une.
- **Quatre moments**, interchangeables (on choisit le logo et la bannière du même moment) :

| Moment | Ciel (haut → horizon) | Astre | Tour Eiffel |
|---|---|---|---|
| Aube | `#3b4a8c` → `#7a6fb0` → `#e39aa6` → `#ffbf8a` → `#ffe6a8` | soleil qui se lève derrière les toits | silhouette `#8a6ca4` |
| Jour | `#4a9be8` → `#8cc8f8` → `#cfe9ff` → `#eaf6ff` | soleil, nuages blancs | silhouette `#7a90b6` |
| Coucher | `#2b3475` → `#6a4a98` → `#d65f82` → `#ff8d5c` → `#ffd27a` | gros soleil qui descend | silhouette `#5b3e86` |
| Nuit | `#0b1033` → `#272367` → `#6c3f86` → `#d9667a` → `#f6b27a` | croissant de lune, étoiles | ambre `#d9aa62` (éclairée) |

- **Le logo** : un grand toit mansardé au premier plan avec **trois lucarnes allumées** (corail, cyan, ocre), deux cheminées, l'astre du moment, des toits lointains derrière. Pleine page, sans coins arrondis (Play l'affiche en **rond** : tout le dessin reste dans le cercle central). Lisible jusqu'à 32 px grâce aux trois fenêtres colorées.
- **La bannière** : trois couches de toits (lointains clairs et brumeux, puis plus foncés), des lucarnes allumées aux couleurs des apps, la tour Eiffel à droite (profil exact : piliers évasés, trois plateformes, aiguille et lanterne), **« Paname Dev »** (Bricolage Grotesque 800) et la phrase « Des apps faites pour l'utilisateur, par un utilisateur. » (Inter 500) **au centre**, dans la zone que Play recadre peu. Texte blanc sur les ciels sombres, bleu marine `#10234f` le jour.
- **Poids** : logo ≈ 60 à 75 Ko, bannière ≈ 0,9 à 1,3 Mo.
- **Où sont les fichiers** : remis à l'auteur (archive `paname-dev-play-store.zip`) ; le script de génération n'est pas dans le dépôt. Si ces fichiers doivent y être gardés, les déposer dans `branding/play-store/`.

## 14. Boutons d'accès standard (fiche de chaque app)

Chaque app a **un bouton d'accès du même type que sa plateforme**, toujours le même dessin (deux lignes : action en gras, détail en dessous, icône à gauche). Ils se déclarent dans `links` de `data/apps.json` (ou de la fiche `app.json` de l'app) :

| `kind` | Pour | Texte par défaut | Icône |
|---|---|---|---|
| `web` | web-app : lien direct | **Ouvrir l'app** · Dans ton navigateur | globe |
| `play` | app mobile : fiche Google Play | **Google Play** · Android | triangle Play |
| `windows` | app PC : téléchargement direct du `.exe` / `.msi` | **Télécharger** · Windows · v1.4.0 · 38 Mo | flèche de téléchargement |
| `msstore` | app PC publiée sur le Microsoft Store : `url` de la fiche (`https://apps.microsoft.com/detail/…`) | **Microsoft Store** · Windows | quatre carrés |
| `beta` | app Android en test : rejoindre la bêta (lien d'inscription au test Google Play) | **Rejoindre la bêta** · Android · accès anticipé | fiole |
| `project` | lien secondaire (dépôt, outil d'origine) | libellé libre ↗ | (bouton discret) |

- **Priorité au store** : dès qu'une app a un lien de boutique (`play` ou `msstore`), ce bouton est **le principal** (seul sur la première ligne, plein, à la couleur de l'app) ; **tous les autres** (téléchargement direct, web, code source, confidentialité) passent **en dessous, plus petits**. Rien à déclarer : le site le fait tout seul.
- Champs : `kind`, `url` ; facultatifs `label`, `sub`, `version`, `size`, `soon`. Sans `url` ou avec `"soon": true`, le bouton est grisé et affiche **« Bientôt »**.
- Une app peut cumuler plusieurs boutons (ex. web + Google Play).
- **Téléchargement direct** : lien vers le fichier lui-même, pas vers une page. Convention conseillée : GitHub Releases, `https://github.com/<compte>/<dépôt>/releases/latest/download/<fichier>` (le nom du fichier reste identique d'une version à l'autre).
- **Téléchargement direct depuis GitHub** (app PC) : au lieu d'une `url`, donner `"github":"compte/dépôt"` et `"file":"NomDuFichier.exe"`. Le bouton pointe vers `…/releases/latest/download/<fichier>` (toujours la dernière version, le fichier part tout de suite, sans ouvrir de page) ; la **version et la taille sont lues sur la release** à chaque construction du site. Sans `file`, le premier `.exe`/`.msi` de la release est pris. Si GitHub est injoignable au moment de la construction, le lien de repli (`file` exact) est gardé. Le dépôt doit être public (ou la release publiée sur un dépôt public).
- **Bêta** : `{"kind":"beta","url":"<lien d'inscription au test fermé Google Play>"}` ; sans lien, rien n'est affiché tant que le test n'est pas ouvert.
- Ne jamais inventer un lien : tant qu'il n'est pas confirmé, ne rien mettre (ou `soon`).
- Exemple : `{"kind":"windows","url":"https://github.com/…/releases/latest/download/DeskMail-Setup.exe","version":"1.4.0","size":"38 Mo"}`.


## 15. Fiche de l'app déposée par l'app elle-même (dossier `showroom/`)

Chaque conversation d'app peut régler **sa propre page** du site (nom, type, couleurs, textes, captures, boutons, confidentialité) **sans toucher à ce dépôt** : elle tient à jour un dossier `showroom/` dans le dépôt de son app. Le site le relit à **chaque mise en ligne et chaque nuit** (≈ 3 h). Rien à publier à la main.

**Branchement (ici, une fois par app)** : une ligne dans `data/sources.json` : `"slug": {"repo": "compte/dépôt", "branch": "…"}` (branche facultative = branche par défaut). Branchées aujourd'hui : `tool-proj`, `open-page`, `grand-paname`, `scoreboard`, `urbasim`, `nasflix-player` (branche `main`). Score Board (`Score-Board`) et UrbaSim (`UrbasimGame`) sont branchées aussi. Desk Mail et Near Pass n'ont pas de dépôt d'app : leurs dépôts `panamail-pages` et `nearpass-site` ne servent que de pages de confidentialité (liens dans `data/apps.json`), leur fiche reste celle de `data/apps.json`. Tant qu'une app n'a pas de dossier `showroom/`, sa fiche reste celle de `data/apps.json`.

**Contenu du dossier `showroom/` dans le dépôt de l'app**

| Fichier | Rôle |
|---|---|
| `app.json` | La fiche (champs ci-dessous) |
| `icon.png` | Icône 512 × 512, PNG, moins de 1 Mo |
| `shots/` | Captures d'écran, citées dans `shots` |
| `LISEZMOI.md` | Mode d'emploi (facultatif) |

**Champs de `app.json`** (tous obligatoires sauf mention) : `slug` (ne change jamais), `name`, `tag` (le type : « Productivité », « Windows »…), `tagline` (120 car.), `pitch` (300), `accent` (`#rrggbb`, **la couleur de la palette §3 bis**), `glow`, `tile`, `btn_text` (facultatifs), `format` (`phone` | `window` | `duo`), `chips` (4 textes courts au plus), `hero_hint`, `features` (1 à 8 : `title`, `text`, `hint`), `links` (boutons d'accès, voir §14 : `kind` = `web`, `play`, `beta`, `windows`, `msstore`, `project`), `legal` (liens externes), `shots` (noms de fichiers), `privacy_page` (facultatif : chemin d'un `.html` **depuis la racine du dépôt**, ex. `public/confidentialite.html` ; le site le republie sur `panamedev.fr/legal/<slug>.html` et le bouton « Politique de confidentialité » pointe dessus, donc **plus de copie à tenir à la main**).

**Captures** (`shots/`) : **il y a un emplacement de plus que de fonctionnalités** (le n° 01 est la vue d'ensemble) ; un emplacement sans capture affiche « Capture à ajouter » sur le site, donc **fournir 1 + N captures** pour N fonctionnalités (le journal de l'action GitHub signale les emplacements manquants). Une capture claire et une sombre sont préférables ; une seule (`NN.png`) sert aux deux thèmes. `01-light.jpg` / `01-dark.jpg` = vue d'ensemble, `02-…` = 2ᵉ fonctionnalité, etc. Format `duo` : `01-desktop-light.jpg`, `01-desktop-dark.jpg`, `01-mobile-light.jpg`, `01-mobile-dark.jpg`. JPG, PNG ou WebP, 2,5 Mo au plus chacune.

**Sécurité et garde-fous** : le site ne lit que `showroom/` (et la page de confidentialité citée), jamais de code. Fiche **invalide** (champ manquant, couleur mal écrite, lien non https, fichier trop gros) = **on garde la version précédente** et le site ne casse pas ; l'erreur est lisible dans le journal de l'action GitHub. Les textes sont échappés, les liens doivent être en `https://`. Dépôt d'app **privé** : le site ne peut le lire qu'avec un secret GitHub `SHOWROOM_TOKEN` (jeton en lecture seule, à créer par l'utilisateur, jamais dans une conversation) ; sinon la fiche locale est gardée.

**Ce que l'app ne règle pas** : l'ordre des apps sur le site, les décors dessinés du site, la charte elle-même (ce dépôt). Une décision de design prise dans l'app se rappelle à l'utilisateur pour qu'il la fasse noter ici.

## 16. Sauvegarde sur GitHub (obligatoire pour chaque app)

**Rien ne doit exister seulement dans une conversation ou sur un PC.** Chaque app a **son dépôt GitHub** (privé si on veut), et il contient tout ce qu'il faut pour la reprendre de zéro, avec une autre conversation de Claude ou sur une autre machine.

**Dans le dépôt**
- Tout le **code**, les scripts de construction et les fichiers de configuration (sans les secrets).
- Tout ce qui sert à **Claude** : `CLAUDE.md` / `AGENTS.md`, le dossier `.claude/` (skills, réglages partagés ; jamais `settings.local.json`).
- Les **décisions** prises en conversation : une conversation se perd, ce qui compte s'écrit dans `CLAUDE.md` (ou `docs/`).
- La **documentation** (README, notes, guides), les **maquettes et prototypes** gardés de côté.
- Les **sources des visuels** (icône, captures, fichiers du store) et le dossier `showroom/`.
- La page de confidentialité.

**Jamais dans le dépôt** : mots de passe, clés et jetons, fichiers `.env`, clés de signature (`*.jks`, `*.keystore`, `*.pfx`), données des utilisateurs. Les lister dans `.gitignore`, et **garder les clés de signature en lieu sûr ailleurs** (les perdre peut empêcher de mettre à jour l'app sur un store).

**Quand** : *commit* **et** *push* à la fin de chaque tâche, sans attendre la fin de la journée. Une session cloud est effacée après un moment d'inactivité : un travail non poussé est perdu. Si le push échoue (droits GitHub), le dire tout de suite et remettre à l'auteur une sauvegarde (patch), puis pousser dès que possible.

**App sans dépôt** (au 2026-12-23 : Desk Mail et Near Pass, seulement une page de confidentialité en ligne) : créer le dépôt et y déposer le code dès que possible.
