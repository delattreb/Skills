---
name: "pro-generation-cv-lettre-motivation"
description: "Génère pour une offre d'emploi donnée un CV sur mesure et la lettre de motivation correspondante, optimisés pour passer les logiciels de tri des recruteurs (ATS, filtres IA), au gabarit graphique « New CV » de Bruno Delattre (fichiers Illustrator .ai). Analyse l'offre et ses mots-clés, puis choisit et reformule ses expériences réelles tirées de la note Obsidian MonVault/Emploi/CV/Contenu.md. Bruno fournit lui-même l'offre (texte collé, lien ou fichier). À utiliser dès qu'il en donne une et qu'il est question de postuler, candidater, adapter ou cibler le CV, écrire une lettre de motivation ou préparer une candidature, même sans citer le skill."
---

# Génération du CV et de la lettre de motivation

Pour une offre d'emploi passée en référence, ce skill produit :
1. un CV de 2 pages au gabarit « New CV » ;
2. une lettre de motivation d'une page, au même en-tête ;
   tous deux enregistrés dans `MonVault/Emploi/CV/`, à côté de la note Contenu, nommés avec la date et le titre de l'offre ;
3. chacun en un seul fichier Illustrator `.ai` (texte vectoriel éditable). Pas de PDF : Bruno l'exporte lui-même depuis Illustrator ;
4. dans la réponse, l'analyse des mots-clés de l'offre, leur couverture par le parcours et le résultat du contrôle ATS.

Le CV et la lettre suivent la même logique : analyser l'offre, en tirer les mots-clés, puis choisir dans le parcours de Bruno les expériences qui y répondent et les formuler avec ces mots. Le but est double : passer le tri automatique (ATS, filtre IA), puis convaincre le recruteur qui lit.

## Sources

| Quoi | Où | Comment la lire |
|---|---|---|
| Parcours complet (contenu du CV) | Note Obsidian `MonVault/Emploi/CV/Contenu.md` | Sur le PC : `G:\Mon Drive\ObsidianVault\MonVault\Emploi\CV\Contenu.md` (outils remote-devices, demander le dossier `Emploi` s'il n'est pas connecté). Sinon Google Drive : fichier `Contenu.md` du dossier `MonVault/Emploi/CV`. |
| Photo | `MonVault/Emploi/CV/photo.jpg` | La copier dans le dossier de travail (device_stage_files, ou téléchargement Drive). Si elle manque, le script laisse le rond vide : le signaler à Bruno. |
| Gabarit graphique | `scripts/build_cv.py`, `assets/` | Reproduit `New CV.ai` : ne pas le redessiner. |
| Structure du JSON | `references/format-contenu.md`, `references/exemple-contenu.json` | Lire avant d'écrire le JSON. |
| Règles ATS | Section « Passer les ATS et les filtres IA » ci-dessous | Appliquer au CV et à la lettre. |
| Contrôle ATS | `scripts/check_ats.py` | Relit les fichiers produits comme un ATS. |

La note Contenu est la seule source de faits. Bruno la tient à jour ; la lire en entier à chaque lancement, sans se fier à une version précédente. Si elle est inaccessible, le dire et s'arrêter : sans elle, le skill n'a rien de vrai à écrire.

Le dépôt est public. Coordonnées, photo et contenu du parcours ne s'y écrivent jamais : ils transitent seulement par le dossier de travail.

## Décisions prises avec Bruno

- Contenu : la note `Contenu.md` fusionne l'ancien CV (2025) et le « New CV » (2026). Elle seule fait foi ; Bruno l'enrichit au fil de l'eau.
- Forme : gabarit « New CV » reproduit à l'identique (bandeau bleu, photo ronde, colonne droite), polices Open Sans et Liberation Sans à la place de Segoe UI et Arial Rounded. Détails dans `references/format-contenu.md`.
- Offre : fournie par Bruno à chaque lancement ; le skill ne cherche pas d'offre.
- Sortie : deux fichiers `.ai` datés, dans `MonVault/Emploi/CV/`. Pas de PDF : Bruno l'exporte depuis Illustrator.
- Objectif : passer les ATS et filtres IA, sans jamais inventer.
- Colonne droite : pas d'auto-évaluation (« Expert », « Avancé ») ; Certifications, Expertises, Langues à la place.
- Ancienneté : 30 ans d'expérience. Satisfaction utilisateur : 87 %, niveau atteint (jamais « +87 % »).
- Suivi : une ligne par candidature dans `MonVault/Emploi/Suivi des candidatures.md`.

## La règle qui passe avant tout : ne rien inventer

Un recruteur vérifie en entretien, et un fait inventé peut coûter le poste. Le skill choisit, ordonne et reformule ce qui est dans la note Contenu. Il n'ajoute ni poste, ni chiffre, ni outil, ni certification, ni niveau de langue absent de la note.

Reprendre le vocabulaire de l'offre est le cœur du travail : si l'offre dit « gouvernance du SI » et que la note dit « structuration et pilotage de la roadmap du SI », reprendre « gouvernance » est légitime. Écrire « 15 collaborateurs » quand la note dit 11 ne l'est pas.

Une exigence de l'offre que la note ne couvre pas n'apparaît ni dans le CV ni dans la lettre comme acquise. Elle est signalée dans l'analyse. La lettre peut la traiter honnêtement (compétence voisine réelle, envie d'apprendre) ou ne pas en parler.

Les points listés sous « Points à confirmer » en fin de note restent formulés prudemment tant que Bruno ne les a pas tranchés.

## Passer les ATS et les filtres IA

Un ATS (Taleo, Workday, SmartRecruiters, Teamtailor, Welcome to the Jungle...) extrait le texte du CV, le range en rubriques (identité, expériences, formation, compétences), puis le compare à l'offre : présence des mots-clés, intitulé de poste, années d'expérience, diplômes. Les filtres IA plus récents comparent aussi le sens : l'expérience décrite répond-elle aux missions de l'offre, avec des résultats concrets ? Le CV doit donc être lisible par la machine et parler la langue de l'offre.

**Mots-clés**
- Reprendre les termes exacts de l'offre, avec son orthographe, son singulier ou pluriel, ses acronymes. Si l'offre dit « schéma directeur », ne pas écrire seulement « roadmap ».
- Pour un acronyme, écrire une fois la forme longue et l'acronyme : « plan de continuité d'activité (PCA) ». L'ATS peut chercher l'un ou l'autre.
- Reprendre l'intitulé exact du poste de l'offre dans le titre du CV, dans l'accroche et dans l'objet de la lettre, si le niveau de Bruno correspond.
- Placer chaque mot-clé exigé dans au moins deux zones : l'accroche ou les compétences, et une puce d'expérience qui le prouve. Un mot-clé posé seul dans une liste pèse moins, pour un filtre IA, qu'un mot-clé relié à une réalisation.
- Placer les mots-clés exigés le plus haut possible : accroche, premier poste, premières puces.
- Ne pas bourrer : 2 à 4 occurrences d'un mot-clé suffisent. Au-delà, un ATS récent ou le recruteur le repère.
- Jamais de texte caché (blanc sur blanc, minuscule, hors page). Les ATS récents le détectent et rejettent le CV, et ce serait une tromperie.
- La règle « ne rien inventer » vaut ici aussi : un mot-clé non couvert ne s'écrit pas comme acquis, même pour gagner des points.

**Structure lisible**
- Titres de rubrique standard, gardés par le gabarit : Expériences, Formations, Diplômes, Compétences. Ne pas les renommer en formules originales.
- Dates au format `MM/AAAA - MM/AAAA` ou `MM/AAAA - aujourd'hui`, identique partout. C'est le format que les ATS calculent le mieux (années d'expérience).
- Pour chaque poste : intitulé, dates, puis entreprise et ville sur la ligne suivante, comme le gabarit.
- Coordonnées en texte, jamais seulement en image.
- Pas de tableau, de zone de texte flottante ni de texte vectorisé. Le script écrit du texte réel, interlettrage limité pour que les titres restent des mots, colonne gauche avant la colonne droite dans le fichier.
- Les deux pages restent en texte : pas d'information importante dans la photo ou les icônes.

**Lettre**
Beaucoup d'ATS et de filtres IA lisent aussi la lettre. Elle reprend l'intitulé exact et la référence de l'offre dans l'objet, et les 4 à 6 mots-clés exigés les plus forts, chacun dans une phrase qui le prouve.

**Fichier final**
- Bruno exporte le PDF depuis Illustrator : « Enregistrer sous », format Adobe PDF, sans vectoriser le texte (pas de « Vectoriser », pas de « Créer les contours »). Sinon l'ATS ne lit plus rien.
- Nom du PDF envoyé : sans la date du fichier de travail, par exemple `CV Prénom NOM - Intitulé du poste.pdf`, sans caractère spécial. Le recruteur et l'ATS voient ce nom.
- Vérification simple après export : sélectionner le texte dans un lecteur PDF et le copier dans un éditeur. Ce qui se colle est ce que l'ATS lit.

## Déroulé

### 1. Lire l'offre fournie par Bruno

Bruno passe lui-même l'offre en référence. Le skill ne cherche pas d'offre et ne fouille ni Gmail ni les résultats d'une recherche d'emploi.

- Texte collé : l'utiliser tel quel.
- Lien : le lire avec WebFetch. Si la page est inaccessible (LinkedIn connecté, par exemple), demander le texte.
- Fichier joint (PDF, capture, .docx) : le lire.
- Aucune offre dans la demande : la demander et attendre, sans rien générer.

Relever : intitulé exact, entreprise, lieu, référence, interlocuteur s'il est nommé, rattachement hiérarchique, taille de l'équipe et du périmètre.

Si l'entreprise est peu connue, une ou deux recherches web sur son activité nourrissent la lettre. Ne citer que ce qui est trouvé.

### 2. Analyser les mots-clés

Construire la liste des mots-clés de l'offre, chacun classé :
- **Exigé** : dans le profil requis, les missions principales, ou répété ;
- **Souhaité** : « un plus », « idéalement », missions secondaires ;
- **Culture** : valeurs, ton, environnement (groupe industriel, école, start-up, public).

Prendre les termes de l'offre tels qu'ils sont écrits (« schéma directeur », « PCA/PRA », « ITIL », « appels d'offres »), puisque ce sont ceux que le recruteur et les outils de tri cherchent.

Pour chaque mot-clé, chercher dans la note Contenu la ou les preuves : poste, mission, gain, formation. Noter le résultat : **couvert** (preuve directe), **partiel** (preuve voisine), **non couvert**.

Cette table guide tout le reste. Elle va dans le bloc `ats` du JSON (intitulé exact de l'offre, mots-clés avec priorité, couverture et variantes d'écriture), que le contrôle ATS relit. Les mots-clés exigés et couverts doivent apparaître dans le CV, avec le mot de l'offre, et les plus forts dans la lettre.

Relever aussi les critères de filtre que l'ATS applique souvent avant tout : intitulé du poste, années d'expérience, niveau de diplôme, langue, localisation. Les faire apparaître explicitement quand la note les couvre (« 30 ans d'expérience », « Master 2 (Bac+5) Manager en Systèmes d'Information », « Rouen »).

### 3. Construire le contenu du CV

Remplir le bloc `cv` du JSON :

- **Titre.** L'intitulé du poste visé quand il correspond au niveau réel de Bruno (par exemple « Responsable des Systèmes d'Information »). Sinon, garder « Responsable de pôle SI ».
- **Accroche.** Deux lignes : intitulé visé et ancienneté, puis 3 ou 4 mots-clés exigés et couverts, avec les mots de l'offre. Elle doit rester dans le bandeau bleu.
- **Recherche.** Une phrase courte, sur une ligne, réécrite pour le poste visé.
- **Expériences détaillées.** Les trois postes récents de la note, dans l'ordre chronologique inverse, dates au format `MM/AAAA - MM/AAAA`. Pour chacun, garder les 4 à 7 missions qui portent le plus de mots-clés, les ordonner par pertinence pour l'offre, et les reformuler avec les mots de l'offre. Les gains chiffrés passent en premier.
- **Expériences précédentes.** Une ligne par poste : `MM/AAAA - MM/AAAA - Intitulé - Société`. Une ligne peut s'enrichir d'un détail de la note si l'offre le valorise (par exemple le pilotage de développeurs offshore pour un poste avec prestataires étrangers).
- **Formations et diplômes.** Formations récentes par défaut ; remonter une formation ancienne seulement si un mot-clé la rend utile.
- **Compétences.** 4 groupes au plus, renommés et réordonnés selon les mots-clés, avec les termes exacts de l'offre. C'est la zone où l'ATS cherche en priorité : chaque mot-clé exigé et couvert doit s'y retrouver au moins une fois. Les compétences techniques peuvent former un groupe si le poste est technique.
- **Colonne droite.** Après Contact et Soft skills (ordonnées selon la culture de l'offre), trois encadrés de faits, sans auto-évaluation : les niveaux « Expert » ou « Avancé » de la note ne s'affichent pas, car un ATS n'en tient pas compte et un recruteur les lit comme un avis sur soi.
  - **Certifications** : certifications et diplôme le plus élevé (avec « Bac+5 »), les plus utiles à l'offre en premier.
  - **Expertises** : 4 à 6 mots-clés exigés et couverts, avec les termes exacts de l'offre.
  - **Langues** : tel que dans la note.
- **Intérêts.** Reprendre la note.
- **Contact et photo.** Coordonnées de la note, chemin de la photo copiée.

Le CV tient sur 2 pages : c'est ce que le gabarit prévoit et ce qu'un recruteur lit. Couper ce qui sert peu l'offre plutôt que de tout garder.

### 4. Rédiger la lettre

Même méthode que le CV : la lettre répond aux mots-clés exigés de l'offre, preuves de la note à l'appui.

Une page, environ 300 à 380 mots de corps, en français, vouvoiement.

- Destinataire : la personne nommée dans l'offre si elle l'est, sinon le service recrutement de l'entreprise.
- Lieu et date : commune de l'adresse de la note + date du jour en toutes lettres.
- Objet : intitulé exact de l'offre, et sa référence si elle existe.
- Paragraphe 1 : pourquoi ce poste dans cette entreprise, avec un élément précis tiré de l'offre ou de la recherche sur l'entreprise.
- Paragraphes 2 et 3 : deux ou trois réalisations de la note qui répondent aux mots-clés exigés, avec leurs chiffres réels et les mots de l'offre.
- Paragraphe final : ce que Bruno apporte sur les enjeux de l'offre, disponibilité pour un entretien.
- Formule de politesse classique.

Écrire comme Bruno parlerait à un DSI ou à un DRH : phrases directes, concrètes, sans formules creuses (« passionné depuis toujours », « je me permets de »), sans tiret cadratin. Ne pas recopier le CV : la lettre raconte deux ou trois réalisations, le CV liste.

### 5. Générer les fichiers

Écrire le JSON dans le dossier de travail (jamais dans le dépôt), puis :

```bash
python scripts/build_cv.py contenu.json sortie --titre "Titre de l'offre"
```

Dépendances : `requirements.txt` (reportlab, Pillow, pypdf). Le script nomme les fichiers avec la date du jour et le titre de l'offre (par défaut `ats.intitule_offre`) :
- `AAAA-MM-JJ CV - <titre de l'offre>.ai`
- `AAAA-MM-JJ Lettre de motivation - <titre de l'offre>.ai`

Il retire du titre les caractères qui posent problème dans un nom de fichier (`/`, `:`, apostrophes, parenthèses).

### 6. Vérifier

Convertir les pages en images et les regarder (`pdftoppm -r 60 -png fichier.ai apercu` : le `.ai` est lisible comme un PDF) :
- le CV tient sur 2 pages, la lettre sur 1 (le script l'annonce aussi sur stderr) ;
- aucun texte ne chevauche la colonne droite ou le bandeau ;
- aucun en-tête d'expérience n'est seul en bas de page ;
- pas une ou deux lignes d'expériences précédentes isolées en haut de page 2 : retirer alors une mission peu utile pour l'offre en page 1 et régénérer ;
- accroche et recherche restent dans le bandeau bleu (le script avertit sinon).

Lancer ensuite le contrôle ATS :

```bash
python scripts/check_ats.py contenu.json "sortie/AAAA-MM-JJ CV - <titre>.ai" "sortie/AAAA-MM-JJ Lettre de motivation - <titre>.ai"
```

Il relit les fichiers comme un ATS (extraction de texte) et vérifie coordonnées, titres de rubrique, ordre des sections, intitulé de l'offre, présence de chaque mot-clé couvert dans le CV et la lettre, bourrage. Tant qu'il sort en échec, corriger le JSON et régénérer. Viser 100 % des mots-clés exigés et couverts dans le CV, et la majorité des souhaités.

Relire enfin chaque puce du CV et chaque phrase de la lettre contre la note Contenu : chaque fait doit s'y retrouver. Un score ATS ne justifie jamais un fait inventé.

### 7. Livrer

Écrire les deux fichiers `.ai` dans le même dossier que la note Contenu : `MonVault/Emploi/CV/`.
- Sur le PC : `G:\Mon Drive\ObsidianVault\MonVault\Emploi\CV\` (device_commit_files, dossier `Emploi` connecté).
- Sinon Google Drive : créer les fichiers dans le dossier `MonVault/Emploi/CV` (create_file, `disableConversionToGoogleType`).
- Si un fichier du même nom existe déjà (même offre, même jour), demander avant de l'écraser.

Donner leur emplacement dans la réponse, puis :
- la table des mots-clés exigés et souhaités, avec leur couverture (couvert, partiel, non couvert) et le nombre d'occurrences dans le CV et la lettre (sortie du contrôle ATS) ;
- les exigences non couvertes, que l'ATS pourra pénaliser, et ce que Bruno peut faire (ajouter une preuve réelle à la note, la mentionner en entretien) ;
- le rappel d'exporter le PDF sans vectoriser le texte ;
- les choix faits (titre retenu, missions mises en avant) ;
- les questions à trancher par Bruno, s'il y en a.

Ajouter ensuite une ligne au tableau de `MonVault/Emploi/Suivi des candidatures.md` (même méthode d'écriture que les `.ai`, en modifiant le fichier existant sans réécrire les lignes déjà présentes) :
`| AAAA-MM-JJ | Entreprise | Intitulé de l'offre | Réf. | [lien](URL) | [[nom du CV.ai]] | [[nom de la lettre.ai]] | x/y | À envoyer | |`
La colonne « Exigés couverts » reprend le résultat du contrôle ATS. Si la note n'existe pas, la créer avec l'en-tête du tableau. Bruno met lui-même le statut à jour ensuite (Envoyée, Relancée, Entretien, Refus, Offre, Abandonnée).

Le JSON de travail reste dans le dossier de travail : il ne va ni dans Obsidian ni dans le dépôt.

## Ouvrir et retoucher dans Illustrator

Le `.ai` est un PDF compatible Illustrator : Illustrator et VectorCraft l'ouvrent directement, texte et formes restent modifiables. Pour éditer le texte sans substitution de police, installer sur le poste les polices de `assets/fonts/` (Open Sans Regular, Light, SemiBold, Liberation Sans Bold, licence OFL).

## Mettre à jour le parcours

Quand Bruno donne une nouvelle expérience, formation, certification ou un nouveau chiffre, modifier la note Contenu (section concernée, même format, date `mis_a_jour` du YAML) et le dire. Le connecteur Google Drive ne peut pas modifier cette note : passer par le PC (remote-devices).
