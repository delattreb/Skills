# Changelog — pro-generation-cv-lettre-motivation

Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions [SemVer](https://semver.org/lang/fr/).

## [Non publié]

## [0.1.0] — 2026-12-05
### Ajouté
- Génération, pour une offre d'emploi, d'un CV de 2 pages et d'une lettre de motivation d'une page au gabarit « New CV » (bandeau bleu, photo ronde, colonne contact / soft skills / niveau), en un seul fichier Illustrator `.ai` par document (l'export PDF se fait dans Illustrator).
- L'offre est fournie par Bruno (texte, lien ou fichier) ; le skill ne cherche pas d'offre lui-même et la demande si elle manque.
- Analyse des mots-clés de l'offre (exigé, souhaité, culture) et table de couverture par le parcours (couvert, partiel, non couvert), qui guide le CV et la lettre.
- Source unique des faits : note Obsidian `MonVault/Emploi/CV/Contenu.md` ; photo dans `MonVault/Emploi/CV/photo.jpg`. Aucune donnée personnelle dans le dépôt.
- `scripts/build_cv.py` (reportlab) : mise en page du gabarit, contrôle des débordements (2 pages pour le CV, 1 pour la lettre, bandeau).
- `references/format-contenu.md` et `references/exemple-contenu.json` (anonymisé).
- Polices Open Sans et Liberation Sans Bold (OFL) dans `assets/fonts/`, icônes de contact dans `assets/img/`.
