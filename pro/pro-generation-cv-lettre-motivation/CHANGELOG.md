# Changelog — pro-generation-cv-lettre-motivation

Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions [SemVer](https://semver.org/lang/fr/).

## [Non publié]

## [0.2.0] — 2026-12-05
### Modifié
- Lecture de la note Contenu restructurée en banque de briques : profils cibles P1 à P6, briques identifiées (NEO, LIN, ECO), réalisations Situation-Action-Résultat, compétences reliées à leurs preuves, lexique d'équivalences, outils, cible de recherche.
- Règles des cases `[à compléter]` (jamais estimées) et `[à valider]` (jamais utilisées telles quelles), certifications non confirmées écrites comme formations.
- Signal quand l'offre tombe dans les postes ou secteurs écartés.
- Livraison : liste des cases de la note qui auraient renforcé la candidature.

## [0.1.0] — 2026-12-05
### Ajouté
- Génération, pour une offre d'emploi, d'un CV de 2 pages et d'une lettre de motivation d'une page au gabarit « New CV » (bandeau bleu, photo ronde, colonne contact / soft skills / niveau), en un seul fichier Illustrator `.ai` par document (l'export PDF se fait dans Illustrator).
- Fichiers `AAAA-MM-JJ CV - <titre de l'offre>.ai` et `AAAA-MM-JJ Lettre de motivation - <titre de l'offre>.ai`, enregistrés dans `MonVault/Emploi/CV/`, à côté de la note Contenu.
- Colonne droite sans auto-évaluation : encadrés Certifications, Expertises (mots-clés de l'offre) et Langues à la place de « Niveau ».
- Suivi des candidatures : une ligne ajoutée à chaque génération dans `MonVault/Emploi/Suivi des candidatures.md`.
- L'offre est fournie par Bruno (texte, lien ou fichier) ; le skill ne cherche pas d'offre lui-même et la demande si elle manque.
- Optimisation ATS et filtres IA : termes exacts de l'offre, acronymes en forme longue, intitulé de l'offre dans le titre, l'accroche et l'objet, dates `MM/AAAA`, rubriques standard, ni bourrage ni texte caché, consignes d'export PDF sans vectorisation.
- `scripts/check_ats.py` : relit les fichiers comme un ATS (pypdf) et contrôle coordonnées, rubriques, ordre de lecture, intitulé, couverture des mots-clés, bourrage.
- Mise en page lisible par les ATS : interlettrage des titres limité, colonne gauche écrite avant la colonne droite, métadonnées (titre, sujet, mots-clés).
- Analyse des mots-clés de l'offre (exigé, souhaité, culture) et table de couverture par le parcours (couvert, partiel, non couvert), qui guide le CV et la lettre.
- Source unique des faits : note Obsidian `MonVault/Emploi/CV/Contenu.md` ; photo dans `MonVault/Emploi/CV/photo.jpg`. Aucune donnée personnelle dans le dépôt.
- `scripts/build_cv.py` (reportlab) : mise en page du gabarit, contrôle des débordements (2 pages pour le CV, 1 pour la lettre, bandeau).
- `references/format-contenu.md` et `references/exemple-contenu.json` (anonymisé).
- Polices Open Sans et Liberation Sans Bold (OFL) dans `assets/fonts/`, icônes de contact dans `assets/img/`.
