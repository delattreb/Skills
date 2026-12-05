#!/usr/bin/env python3
"""Génère le CV et la lettre de motivation au gabarit « New CV ».

Usage :
    python build_cv.py contenu.json dossier_sortie [--date AAAA-MM-JJ] [--titre "Titre de l'offre"]

Fichiers produits : « AAAA-MM-JJ CV - <titre>.ai » et « AAAA-MM-JJ Lettre de motivation - <titre>.ai ».
Par défaut : date du jour, titre = ats.intitule_offre du JSON.

Le JSON contient deux clés : "cv" et "lettre" (voir references/format-contenu.md).
Les données personnelles (coordonnées, photo) viennent du JSON, jamais du dépôt.
Sortie, pour chaque document : un seul fichier .ai (PDF compatible Illustrator,
texte vectoriel éditable). L'export PDF se fait dans Illustrator.
"""
import argparse
import datetime
import re
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image
from reportlab.lib.colors import Color, HexColor
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ASSETS = Path(__file__).resolve().parent.parent / "assets"
W, H = 595.276, 841.89  # A4 en points, comme le gabarit

# Couleurs relevées dans New CV.ai
BLEU_BANDEAU = HexColor("#B6D6F0")
GRIS_TITRE = HexColor("#4D4D4D")
GRIS_ACCROCHE = HexColor("#5C5C5C")
GRIS_TEXTE = HexColor("#666666")
GRIS_CONTACT = HexColor("#808080")
GRIS_FILET = HexColor("#999999")
NOIR = HexColor("#000000")
TEXTE_FONCE = HexColor("#1D1D1B")

for nom, fichier in [("OS", "OpenSans-Regular.ttf"), ("OSL", "OpenSans-Light.ttf"),
                     ("OSSB", "OpenSans-SemiBold.ttf"), ("LSB", "LiberationSans-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(nom, str(ASSETS / "fonts" / fichier)))


def style(font="OS", size=10, color=GRIS_TEXTE, leading=None, indent=0, align=TA_LEFT, bullet=False):
    return ParagraphStyle(
        "s", fontName=font, fontSize=size, textColor=color, leading=leading or size * 1.25,
        leftIndent=indent + (8 if bullet else 0), firstLineIndent=-8 if bullet else 0, alignment=align)


class Page:
    """Canvas avec un curseur vertical mesuré depuis le haut de la page."""

    def __init__(self, path, titre, auteur, sujet="", mots_cles=()):
        self.c = canvas.Canvas(str(path), pagesize=(W, H))
        # Métadonnées lues par certains ATS
        self.c.setTitle(titre)
        self.c.setAuthor(auteur)
        self.c.setSubject(sujet)
        self.c.setKeywords(", ".join(mots_cles))
        self.c.setCreator("pro-generation-cv-lettre-motivation")
        self.pages = 1
        self.avant_saut = None  # dessin à faire sur la page courante avant de la fermer

    def para(self, texte, st, x, top, largeur):
        p = Paragraph(escape(texte), st)
        _, h = p.wrap(largeur, H)
        p.drawOn(self.c, x, H - top - h)
        return top + h

    def hauteur(self, texte, st, largeur):
        return Paragraph(escape(texte), st).wrap(largeur, H)[1]

    def texte_espace(self, texte, font, size, color, x, baseline_top, espace, centre=None):
        """Texte avec interlettrage (titres de section du gabarit)."""
        c = self.c
        c.saveState()  # l'interlettrage ne doit pas fuir dans le texte suivant
        # Au-delà d'environ 0,13 x la taille, les extracteurs (ATS) lisent « E X P É R I E N C E S ».
        espace = min(espace, size * 0.11)
        largeur = pdfmetrics.stringWidth(texte, font, size) + espace * (len(texte) - 1)
        if centre is not None:
            x = centre - largeur / 2
        t = c.beginText(x, H - baseline_top)
        t.setFont(font, size)
        t.setCharSpace(espace)
        t.setFillColor(color)
        t.textOut(texte)
        c.drawText(t)
        c.restoreState()

    def filet(self, x0, top0, x1, top1, w=0.5):
        self.c.setStrokeColor(GRIS_FILET)
        self.c.setLineWidth(w)
        self.c.line(x0, H - top0, x1, H - top1)

    def image(self, nom, x, top, w, h):
        self.c.drawImage(ImageReader(str(ASSETS / "img" / nom)), x, H - top - h, w, h, mask="auto")

    def nouvelle_page(self):
        if self.avant_saut:
            self.avant_saut()
            self.avant_saut = None
        self.c.showPage()
        self.pages += 1


def photo_ronde(p, chemin_photo, cx, cy_top, r):
    """Portrait recadré en carré sur le haut de l'image (tête et épaules), découpé en cercle."""
    src = Image.open(chemin_photo).convert("RGB")
    w, h = src.size
    cote = min(int(w * 0.6), h)
    gauche = (w - cote) // 2
    carre = src.crop((gauche, 0, gauche + cote, cote))
    c = p.c
    c.saveState()
    chemin = c.beginPath()
    chemin.circle(cx, H - cy_top, r)
    c.clipPath(chemin, stroke=0, fill=0)
    c.drawImage(ImageReader(carre), cx - r, H - cy_top - r, 2 * r, 2 * r)
    c.restoreState()


def bandeau(p, d, hauteur=142):
    c = p.c
    c.setFillColor(BLEU_BANDEAU)
    c.rect(0, H - 10 - hauteur, W, hauteur, stroke=0, fill=1)
    r = min(62, hauteur / 2 - 6)
    if d.get("photo") and Path(d["photo"]).is_file():
        photo_ronde(p, d["photo"], 14 + r, 10 + hauteur / 2, r)
    else:
        print("Pas de photo (champ cv.photo absent ou fichier introuvable) : emplacement laissé vide.",
              file=sys.stderr)
    centre = 155 + (W - 165) / 2
    p.texte_espace(d["nom"], "OS", 30, GRIS_TITRE, 0, 52, 3, centre=centre)
    p.texte_espace(d["titre"], "OS", 21, GRIS_ACCROCHE, 0, 78, 0, centre=centre)


# ---------------------------------------------------------------- CV
def titre_section(p, texte, x, top, centre=None, largeur_max=None):
    taille = 18
    if largeur_max:  # titres longs de la colonne droite : réduire plutôt que déborder
        while taille > 12 and pdfmetrics.stringWidth(texte.upper(), "OSL", taille) * 1.11 > largeur_max:
            taille -= 0.5
    p.texte_espace(texte.upper(), "OSL", taille, GRIS_TITRE, x, top + 15, 3.5, centre=centre)
    return top + 24


def colonne_droite(p, cv):
    x, larg, centre = 416, 165, 490
    top = titre_section(p, "Contact", 0, 166, centre)
    ct = cv["contact"]
    st = style(size=10, color=GRIS_CONTACT, leading=12)
    p.image("icone-adresse.png", x, top + 4, 15, 11)
    for ligne in ct["adresse"]:
        top = p.para(ligne, st, x + 19, top, larg - 19)
    top += 6
    p.image("icone-email.png", x, top, 15, 15)
    top = p.para(ct["email"], st, x + 19, top + 2, larg - 19) + 6
    p.image("icone-tel.png", x + 2, top, 10, 17)
    top = p.para(ct["telephone"], st, x + 19, top + 3, larg - 19) + 18
    # Pas d'auto-évaluation (« Expert », « Avancé ») : elle ne pèse rien pour un ATS.
    # Les encadrés portent des faits et des mots-clés de l'offre (certifications, expertises, langues).
    encadres = [{"titre": "Soft skills", "lignes": cv.get("soft_skills", [])}] + cv.get("encadres", [])
    for enc in encadres:
        if not enc["lignes"]:
            continue
        p.filet(x + 10, top, x + 142, top)
        top = titre_section(p, enc["titre"], 0, top + 14, centre, largeur_max=larg)
        for ligne in enc["lignes"]:
            top = p.para(ligne, style(size=10, color=GRIS_TEXTE, leading=12.5), x - 6, top, larg)
        top += 16
    if top > 818:
        print("ATTENTION : la colonne droite déborde en bas de page 1. Raccourcir les encadrés.", file=sys.stderr)


def construire_cv(cv, chemin, mots_cles=()):
    p = Page(chemin, f"CV {cv['nom']} - {cv['titre']}", cv["nom"], cv["titre"], mots_cles)
    bandeau(p, cv)
    st_acc = style(size=10.5, color=GRIS_ACCROCHE, leading=13.5)
    top = 92
    for ligne in cv.get("accroche", []):
        top = p.para(ligne, st_acc, 161, top, 420)
    if cv.get("recherche"):
        top = p.para(cv["recherche"], st_acc, 161, top + 8, 420)
    if top > 152:
        print("ATTENTION : accroche et recherche débordent du bandeau. Les raccourcir.", file=sys.stderr)

    # Colonne droite dessinée après la colonne gauche : un ATS qui lit le flux dans l'ordre
    # trouve l'en-tête puis les expériences, et les coordonnées ensuite.
    p.avant_saut = lambda: colonne_droite(p, cv)
    p.filet(389, 173, 389, 816)

    # Colonne gauche page 1, pleine largeur ensuite
    etat = {"x": 10, "larg": 370, "bas": 818}

    def place(h, top):
        """Passe en page suivante, pleine largeur, si le bloc ne tient pas."""
        if top + h <= etat["bas"]:
            return top
        p.nouvelle_page()
        etat.update(x=14, larg=560, bas=815)
        return 28

    def bloc(lignes, top):
        """lignes : liste (texte, style). Garde un bloc indivisible."""
        h = sum(p.hauteur(t, s, etat["larg"] - s.leftIndent) for t, s in lignes)
        top = place(h, top)
        for t, s in lignes:
            top = p.para(t, s, etat["x"], top, etat["larg"])
        return top

    st_puce = style(bullet=True)
    st_gain = style(bullet=True, indent=12)
    st_ent = style(font="LSB", size=10, color=NOIR, leading=13)
    st_sous = style(font="LSB", size=10, color=NOIR, leading=13)

    top = titre_section(p, "Expériences", 9, 166)
    for e in cv["experiences"]:
        entete = [(f"{e['poste'].upper()} {e['dates']}", style(size=11, color=NOIR, leading=13.5)),
                  (e["entreprise"], st_ent), ("\u00a0", style(leading=5))]
        missions = [("• " + m, st_puce) for m in e.get("missions", [])]
        top = bloc(entete + missions[:2], top + 6)  # pas d'en-tête orphelin
        top = bloc(missions[2:], top) if missions[2:] else top
        if e.get("gains"):
            top = bloc([("Les gains :", style())] + [("• " + g, st_gain) for g in e["gains"]], top)
        top += 8

    if cv.get("experiences_precedentes"):
        lignes = [("EXPÉRIENCES PRÉCÉDENTES", style(size=11, color=NOIR, leading=13.5)),
                  ("Résumé des postes occupés", st_sous)]
        lignes += [(l, style(leading=12.5)) for l in cv["experiences_precedentes"]]
        top = bloc(lignes[:4], top + 4)  # titre jamais seul ; le reste coule ligne à ligne
        for ligne in lignes[4:]:
            top = bloc([ligne], top)

    # Formations, diplômes, compétences, intérêts : page 2 comme le gabarit
    if p.pages == 1:
        p.nouvelle_page()
        etat.update(x=14, larg=560, bas=815)
        top = 28
    else:
        top += 14

    def section(titre, lignes, top):
        h = 24 + sum(p.hauteur(t, s, etat["larg"]) for t, s in lignes[:3])
        top = place(h, top)
        top = titre_section(p, titre, etat["x"] - 1, top)
        top = bloc(lignes, top + 4)
        return top + 14

    if cv.get("formations"):
        top = section("Formations", [("• " + f, st_puce) for f in cv["formations"]], top)
    if cv.get("diplomes"):
        top = section("Diplômes", [("• " + f, st_puce) for f in cv["diplomes"]], top)
    if cv.get("competences"):
        lignes = []
        for g in cv["competences"]:
            lignes.append((g["titre"], st_sous))
            lignes += [("• " + i, st_puce) for i in g["items"]]
        top = section("Compétences", lignes, top)
    if cv.get("interets"):
        top = section("Intérêts", [(i, style(leading=12)) for i in cv["interets"]], top)

    if p.avant_saut:
        p.avant_saut()
    p.c.save()
    return p.pages


# ---------------------------------------------------------------- Lettre
def construire_lettre(l, cv, chemin):
    p = Page(chemin, f"Lettre de motivation {cv['nom']} - {l['objet']}", cv["nom"], l["objet"])
    bandeau(p, cv, hauteur=100)
    ct = cv["contact"]
    st_ct = style(size=9.5, color=GRIS_ACCROCHE, leading=12)
    centre_x = 155
    top = p.para(" ".join(ct["adresse"]), st_ct, centre_x + 20, 86, W - centre_x - 35)
    p.para(f"{ct['email']}  |  {ct['telephone']}", st_ct, centre_x + 20, top, W - centre_x - 35)

    st = style(size=10.5, color=TEXTE_FONCE, leading=15)
    stj = style(size=10.5, color=TEXTE_FONCE, leading=15, align=TA_JUSTIFY)
    top = 135
    for ligne in l.get("destinataire", []):
        top = p.para(ligne, st, 340, top, 230)
    top = p.para(l["lieu_date"], st, 340, top + 14, 230) + 22
    objet = l["objet"] if l["objet"].lower().startswith("objet") else "Objet : " + l["objet"]
    top = p.para(objet, style(font="LSB", size=10.5, color=NOIR, leading=15), 55, top, 485)
    if l.get("reference"):
        top = p.para("Réf. : " + l["reference"], st, 55, top, 485)
    top = p.para(l.get("salutation", "Madame, Monsieur,"), st, 55, top + 18, 485) + 10
    for para in l["paragraphes"]:
        top = p.para(para, stj, 55, top, 485) + 9
    top = p.para(l["formule"], stj, 55, top + 2, 485)
    top = p.para(l.get("signature", cv["nom"]), style(font="OSSB", size=10.5, color=NOIR), 340, top + 26, 230)
    p.c.save()
    if top > H - 30:
        print(f"ATTENTION : la lettre déborde de la page ({top:.0f} > {H - 30:.0f} pt). Raccourcir le texte.",
              file=sys.stderr)
    return top


def nom_fichier(texte):
    """Lettres, chiffres, espaces et . _ - seulement : un nom sûr pour Drive, Obsidian et Windows."""
    return re.sub(r"\s+", " ", re.sub(r"[^\w .-]", " ", texte)).strip(" .")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("contenu")
    ap.add_argument("sortie")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--titre", default="")
    a = ap.parse_args()
    d = json.loads(Path(a.contenu).read_text(encoding="utf-8"))
    out = Path(a.sortie)
    out.mkdir(parents=True, exist_ok=True)
    titre = nom_fichier(a.titre or d.get("ats", {}).get("intitule_offre") or d["cv"]["titre"])
    base = f"{a.date} {{}} - {titre}.ai"

    cv_ai = out / base.format("CV")
    mots_cles = [m["terme"] for m in d.get("ats", {}).get("mots_cles", [])]
    nb = construire_cv(d["cv"], cv_ai, mots_cles)
    print(f"CV : {nb} page(s) -> {cv_ai}")
    if nb > 2:
        print("ATTENTION : le CV dépasse 2 pages. Couper des missions ou des compétences.", file=sys.stderr)

    if d.get("lettre"):
        lm_ai = out / base.format("Lettre de motivation")
        construire_lettre(d["lettre"], d["cv"], lm_ai)
        print(f"Lettre -> {lm_ai}")


assert nom_fichier("Responsable SI (H/F) : Rouen") == "Responsable SI H F Rouen"

if __name__ == "__main__":
    main()
