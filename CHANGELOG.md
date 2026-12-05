# Changelog

Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions [SemVer](https://semver.org/lang/fr/).
La version du plugin (`.claude-plugin/plugin.json`) sert de version unique de release. Le détail par skill reste dans le `CHANGELOG.md` de chaque skill.

## [4.2.0] — 2026-12-05
### Modifié
- `pro-generation-cv-lettre-motivation` 0.2.0 : lecture de la note Contenu restructurée en banque de briques (profils cibles, briques, réalisations, compétences prouvées, lexique), règles des cases `[à compléter]` et `[à valider]`.

## [4.1.0] — 2026-12-05
### Ajouté
- `pro-generation-cv-lettre-motivation` 0.1.0 : pour une offre fournie par Bruno, CV de 2 pages et lettre de motivation au gabarit « New CV », en fichiers Illustrator `.ai` datés dans `MonVault/Emploi/CV/`. Analyse des mots-clés de l'offre, optimisation pour les ATS et filtres IA, contrôle `scripts/check_ats.py`, faits tirés uniquement de la note Obsidian `MonVault/Emploi/CV/Contenu.md`, suivi des candidatures dans `MonVault/Emploi/Suivi des candidatures.md`. Aucune donnée personnelle dans le dépôt.
### Corrigé
- `pro-recherche-emploi-informatique` 0.5.1 : profil de référence à 30 ans d'expérience (au lieu d'environ 20 ans).

## [4.0.0] — 2026-11-27
### Modifié
- `perso-decision-sortie-astro` 0.4.0 remplace `perso-meteo-astro-hebdo` : verdict pour chaque nuit (indicatif sans horaire), sources météo en cascade, Lune obligatoire (calcul local `scripts/lune.py`), objets calculés (`scripts/objets.py`, catalogue `references/objets.json`), seuil de rafales, seeing et transparence, écriture dans MonVault. Changement incompatible : la commande `/perso-meteo-astro-hebdo` disparaît.
### Supprimé
- `perso-meteo-astro-hebdo` (fiche artifact rouge et noir avec graphisme des phases de Lune).

## [3.2.0] — 2026-11-27
### Ajouté
- `perso-decision-sortie-astro` 0.1.0 : décision de sortie du Celestron C8 sur monture Skysensor 2000 GoTo pour les 7 prochaines nuits à La Rue-Saint-Pierre (76690), verdict oui, peut-être ou non par nuit avec objets classés par heure de passage, en fiche Obsidian hebdomadaire (MonVault, `astronomie/météo/`).

## [3.1.0] — 2026-11-26
### Ajouté
- `pro-sauvegarde-contexte` 0.1.0 : sauvegarde de la conversation en cours en fiche Obsidian (NeomaVault, `Sauvegarde/<Sujet>/AAAA-MM-JJ titre.md`) avec idée générale, résumé, décisions, actions, ressources, tags réutilisés et YAML (type, contexte technique).

## [3.0.0] — 2026-11-24
### Modifié
- Refonte complète de la veille : les skills `pro-veille-informatique` et `perso-information` sont fusionnés en `pro-veille` 1.0.0 (commande `/pro-veille`). Six catégories (politique, économie, IA, informatique, développement, 3D), confirmation par une seule source, collecte par flux RSS (`config/flux.json`) puis recherche web, une note par jour `Veille/AAAA-MM-JJ veille.md`.
### Ajouté
- `scripts/flux.py` : lecteur RSS/Atom avec test d'accessibilité des flux (`--tester --ecrire` désactive les flux inaccessibles). 85 flux testés, 75 actifs.
### Supprimé
- `pro-veille-informatique` et `perso-information` (et la commande `/pro-veille-informatique`, `/perso-information`). Le dossier `Information` du coffre n'est plus alimenté.

## [2.5.0] — 2026-11-24
### Ajouté
- `pro-veille-informatique` 0.7.0 : passe 4 « Lecture renforcée (Apify) » (skill `apify:apify-ultimate-scraper`, Actor `apify/rag-web-browser`) pour lire les articles que la lecture directe n'ouvre pas ; pages publiques seulement, 5 pages au plus par lancement. Le skill invoque aussi `caveman:caveman` pour le style des messages de travail et du bilan.
### Modifié
- `pro-veille-informatique` : format de la note (tableau « Vue d'ensemble », callouts Obsidian selon la pertinence) et tags YAML par catégorie.
- Règle `marketplace.json` : pas de champ `version`, description alignée sur `plugin.json` (`CLAUDE.md`, `RELEASE.md`).

## [2.4.0] — 2026-11-23
### Ajouté
- `perso-information` 0.5.1 : sept médias ajoutés dans `config/sources.json` (BBC News, The Guardian, Le Monde, RFI, Reuters, Associated Press, AFP), à chercher sans `allowed_domains`, pour élargir les sources éligibles à la double confirmation.

## [2.3.0] — 2026-11-23
### Ajouté
- Marketplace Claude Code : `.claude-plugin/marketplace.json` expose le plugin `skills-perso`. Installation par `/plugin marketplace add delattreb/Skills` puis `/plugin install skills-perso@skills-perso` (voir `README.md`).
### Modifié
- Manifeste `plugin.json` : ajout du champ `author`.

## [2.2.0] — 2026-11-23
### Ajouté
- `pro-recherche-emploi-informatique` 0.5.0 : repli sur `curl` quand l'outil de lecture de pages échoue, lecture de `datePosted` et `validThrough` dans les données JSON-LD des offres, page 404 traitée comme offre retirée.

## [2.1.0] — 2026-11-23
### Ajouté
- `pro-recherche-emploi-informatique` 0.4.0 : repérage des messages Gmail qui appellent une réponse ou une demande de contact, section « À traiter dans Gmail », tous les messages passés en revue marqués lus.
### Modifié
- `pro-recherche-emploi-informatique` : profil de référence dans `references/profil.md`, connecteur Indeed, synthèse en tête du rapport.

## [2.0.0] — 2026-11-21
### Modifié
- Renommage (changement incompatible) : le dossier `loisir/` devient `perso/`, et chaque skill `loisir-*` devient `perso-*`. Les commandes slash changent en conséquence (par exemple `/loisir-information` devient `/perso-information`).
- Manifeste `plugin.json` : chemins `./pro/` et `./perso/`, description et version 2.0.0.

## [1.7.0] — 2026-11-21
### Ajouté
- Skill `loisir-information` 0.5.0 : point d'information quotidien en deux volets (international et France), avec faits confirmés par deux médias reconnus, une source officielle ou une dépêche d'agence reprise nommément ; faits à source unique marqués ; rubriques « En cours » et « Agenda officiel ».
- Enregistrement dans Obsidian MonVault, dossier `Information`, un fichier daté par jour.
- Configuration des sources dans `loisir/loisir-information/config/sources.json`.

## [1.6.2] — 2026-11-21
### Modifié
- Règle de release : la version de `.claude-plugin/plugin.json` est mise à jour dans le même commit que le CHANGELOG et vérifiée avant le tag (`CLAUDE.md`, `RELEASE.md`).

## [1.6.1] — 2026-11-21
### Modifié
- `pro-veille-informatique` : tags YAML par catégorie dans la veille et champ `tags` dans le frontmatter du skill ; format de la note fixé (tableau « Vue d'ensemble », callouts colorés).

## [1.6.0] — 2026-11-21
### Modifié
- `pro-veille-informatique` 0.5.0 : dossier Veille, astronomie, Obsidian, YAML, deux requêtes maximum.
- `pro-veille-informatique` 0.6.0 : sources testées avec le moteur de recherche, renvoyant des résultats datés ; domaines ajoutés aux catégories et aux médias reconnus.
