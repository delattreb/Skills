# Format du fichier contenu.json

`scripts/build_cv.py` lit un JSON à trois clés, `cv`, `lettre` et `ats`. `scripts/check_ats.py` relit le même JSON. Tous les textes sont en texte brut (pas de Markdown, pas de HTML) : le script échappe les caractères spéciaux lui-même.
Exemple complet et anonymisé : `references/exemple-contenu.json`. Les vraies coordonnées et la photo ne sont jamais dans le dépôt (public) : elles viennent de la note Contenu et du dossier `MonVault/Emploi/CV`.

```json
{
  "cv": {
    "nom": "Bruno DELATTRE",
    "titre": "Responsable de pôle SI",
    "photo": "chemin absolu de la photo copiée depuis MonVault/Emploi/CV/photo.jpg",
    "accroche": ["Ligne 1 (titre + ancienneté)", "Ligne 2 (spécialités alignées sur l'annonce)"],
    "recherche": "Recherche : une phrase courte, une seule ligne de préférence.",
    "contact": {
      "adresse": ["ligne 1 (note Contenu)", "ligne 2"],
      "email": "e-mail de la note Contenu",
      "telephone": "téléphone de la note Contenu"
    },
    "soft_skills": ["5 lignes maximum"],
    "encadres": [
      {"titre": "Certifications", "lignes": ["PRINCE2 Fondations (2026)", "ITIL4 Fondations (2025)"]},
      {"titre": "Expertises", "lignes": ["4 à 6 mots-clés exigés et couverts, termes de l'offre"]},
      {"titre": "Langues", "lignes": ["Anglais : technique, lu et écrit"]}
    ],
    "experiences": [
      {
        "poste": "Intitulé (passé en majuscules par le script)",
        "dates": "07/2022 - aujourd'hui",
        "entreprise": "Néoma Business School - Mont-Saint-Aignan",
        "missions": ["4 à 7 puces"],
        "gains": ["2 à 4 puces, résultats chiffrés en premier"]
      }
    ],
    "experiences_precedentes": ["09/2011 - 11/2013 - Chef de projet - Société Wyniwyg"],
    "formations": ["2026 Formation PRINCE2 - Fondations"],
    "diplomes": ["2022 Master 2 Manager en Systèmes d'Information V.A.E CESI Normandie"],
    "competences": [
      {"titre": "Management & Leadership (Expert)", "items": ["..."]}
    ],
    "interets": ["Sport : Course à pied, VTT"]
  },
  "lettre": {
    "destinataire": ["Nom ou service", "Entreprise", "Adresse si connue"],
    "lieu_date": "Commune de l'adresse, le 5 décembre 2026",
    "objet": "Candidature au poste de ...",
    "reference": "Réf. de l'annonce, facultatif",
    "salutation": "Madame, Monsieur,",
    "paragraphes": ["3 ou 4 paragraphes"],
    "formule": "Formule de politesse",
    "signature": "Bruno DELATTRE"
  },
  "ats": {
    "intitule_offre": "Intitulé exact de l'offre",
    "mots_cles": [
      {"terme": "schéma directeur", "priorite": "exigé", "couverture": "couvert", "variantes": ["schémas directeurs"]},
      {"terme": "ISO 27001", "priorite": "exigé", "couverture": "non couvert"}
    ]
  }
}
```

## Gabarit (relevé dans New CV.ai)

- A4. Bandeau bleu #B6D6F0 en haut, photo ronde à gauche, nom 30 pt interlettré, titre 21 pt, accroche et recherche 10,5 pt.
- Page 1 : expériences à gauche (370 pt de large), filet vertical, colonne droite Contact, Soft skills, puis les `encadres` (Certifications, Expertises, Langues). Plus d'encadré « Niveau » : une auto-évaluation (« Expert », « Avancé ») ne pèse rien pour un ATS. Les titres longs sont réduits automatiquement pour tenir dans la colonne ; le script avertit si la colonne déborde.
- Expériences précédentes : une ligne par poste, sous les expériences détaillées.
- Page 2 : Formations, Diplômes, Compétences, Intérêts en pleine largeur.
- Polices : Open Sans (corps et titres de section), Liberation Sans Bold (noms d'entreprise, sous-titres de compétences). Fichiers dans `assets/fonts/`.

## Contraintes de place

- Le CV doit tenir sur 2 pages. Le script le signale sur stderr s'il dépasse.
- Une expérience détaillée qui ne tient pas en bas de page 1 passe entière en page 2, en pleine largeur. Cela décale formations et compétences et peut créer une page 3 : réduire alors le nombre de puces.
- La lettre doit tenir sur 1 page (environ 330 à 380 mots de corps). Le script le signale si elle déborde.

## Bloc `ats`

- `intitule_offre` : intitulé exact du poste dans l'offre. Le contrôle vérifie qu'il est dans le CV et dans la lettre.
- `mots_cles` : un objet par mot-clé de l'offre.
  - `terme` : tel qu'écrit dans l'offre.
  - `priorite` : `exigé`, `souhaité` ou `culture`.
  - `couverture` : `couvert` (preuve directe dans la note), `partiel` (preuve voisine), `non couvert`.
  - `variantes` : autres écritures acceptées (pluriel, forme longue d'un acronyme).
- Le contrôle exige dans le CV chaque mot-clé `exigé` et `couvert`. Les `partiel` sont affichés sans être exigés, puisque le terme exact n'est pas prouvé. Le bloc sert aussi de mots-clés aux métadonnées du fichier.
