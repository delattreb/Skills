#!/usr/bin/env python3
"""Contrôle ATS : relit le CV et la lettre comme le ferait un logiciel de tri.

Usage :
    python check_ats.py contenu.json cv.ai [lettre.ai]

Extrait le texte des fichiers (pypdf, comme beaucoup d'ATS), puis vérifie :
- texte extractible, coordonnées présentes, titres de section lisibles et dans l'ordre ;
- intitulé exact de l'offre présent ;
- chaque mot-clé « couvert » de contenu.json["ats"]["mots_cles"] présent dans le CV ;
  les « partiel » sont indiqués sans être exigés (le terme exact n'est pas prouvé) ;
- pas de bourrage (plus de 8 occurrences d'un même mot-clé : avertissement).
Code de sortie 1 si un contrôle bloquant échoue.
"""
import json
import re
import sys
import unicodedata

from pypdf import PdfReader

SECTIONS = ["experiences", "formations", "diplomes", "competences"]
BOURRAGE = 8  # au-delà, un ATS ou un relecteur peut y voir du bourrage


def norm(t):
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch)).lower()
    t = t.replace("’", "'")
    t = re.sub(r"-\s*\n\s*", "-", t)  # mot coupé en fin de ligne
    return re.sub(r"\s+", " ", t)


def texte(chemin):
    return "\n".join(page.extract_text() or "" for page in PdfReader(chemin).pages)


def compte(terme, t):
    return len(re.findall(r"(?<![a-z0-9])" + re.escape(norm(terme)) + r"(?![a-z0-9])", t))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    cv_brut = texte(sys.argv[2])
    cv = norm(cv_brut)
    lettre = norm(texte(sys.argv[3])) if len(sys.argv) > 3 else ""
    ats = d.get("ats", {})
    bloquant, avertissements = [], []
    ok = lambda b, msg: print(("OK      " if b else "ÉCHEC   ") + msg) or (None if b else bloquant.append(msg))

    print("== Structure du CV ==")
    ok(len(cv) > 800, f"texte extractible ({len(cv)} caractères)")
    ct = d["cv"]["contact"]
    for nom, v in [("nom", d["cv"]["nom"]), ("e-mail", ct["email"]), ("téléphone", ct["telephone"])]:
        ok(norm(v) in cv, f"{nom} lisible : {v}")
    pos = [cv.find(s) for s in SECTIONS]
    for s, i in zip(SECTIONS, pos):
        ok(i >= 0, f"titre de section lisible : {s}")
    ok(all(i >= 0 for i in pos) and pos == sorted(pos), "sections dans l'ordre expériences, formations, diplômes, compétences")
    ok(not re.search(r"\b(?:[A-ZÉÈÀ] ){4,}[A-ZÉÈÀ]\b", cv_brut), "aucun titre lu lettre par lettre")

    if ats.get("intitule_offre"):
        print("\n== Intitulé de l'offre ==")
        ok(compte(ats["intitule_offre"], cv) > 0, f"dans le CV : {ats['intitule_offre']}")
        if lettre:
            ok(compte(ats["intitule_offre"], lettre) > 0, f"dans la lettre : {ats['intitule_offre']}")

    mots = ats.get("mots_cles", [])
    if mots:
        print("\n== Mots-clés ==")
        print(f"{'priorité':9} {'couverture':12} {'CV':>3} {'LM':>3}  terme")
        attendus = {"exigé": [0, 0], "souhaité": [0, 0]}
        for m in mots:
            formes = [m["terme"]] + m.get("variantes", [])
            n_cv = sum(compte(f, cv) for f in formes)
            n_lm = sum(compte(f, lettre) for f in formes) if lettre else 0
            prio, couv = m.get("priorite", "souhaité"), m.get("couverture", "couvert")
            print(f"{prio:9} {couv:12} {n_cv:>3} {n_lm:>3}  {m['terme']}")
            if couv == "couvert" and prio in attendus:
                attendus[prio][1] += 1
                attendus[prio][0] += n_cv > 0
                if prio == "exigé" and n_cv == 0:
                    bloquant.append(f"mot-clé exigé couvert absent du CV : {m['terme']}")
            if n_cv > BOURRAGE:
                avertissements.append(f"bourrage possible ({n_cv} fois) : {m['terme']}")
        print()
        for prio, (pres, tot) in attendus.items():
            if tot:
                print(f"Couverture {prio}s : {pres}/{tot} ({100 * pres // tot} %)")

    if avertissements:
        print("\nAvertissements :\n- " + "\n- ".join(avertissements))
    if bloquant:
        print("\nÀ corriger :\n- " + "\n- ".join(bloquant))
        sys.exit(1)
    print("\nContrôle ATS réussi.")


if __name__ == "__main__":
    main()
