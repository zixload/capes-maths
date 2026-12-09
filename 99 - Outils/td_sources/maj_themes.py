"""Indique le thème du programme de chaque TD et regroupe les TD par thème.

Usage : python maj_themes.py
- réécrit la ligne « **Thème** : … » dans l'ENTETE de chaque td_chN.py ;
- réécrit la liste des TD de la note 07, regroupée par thème.
Ensuite : python faire_td.py chN, puis generer_td_pdf.py, pour chaque TD concerné.
Quand on crée un TD, on l'ajoute dans TD_THEME et on relance ce script.
"""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
CAPES = ICI.parent.parent

THEMES = {
    1: "Algèbre linéaire",
    2: "Matrices et déterminants",
    3: "Suites et séries de fonctions",
    4: "Arithmétique des entiers",
    5: "Polynômes",
    6: "Groupes",
    7: "Produit scalaire et espaces euclidiens",
    8: "Raisonnement et vocabulaire ensembliste",
    9: "Nombres réels et suites réelles",
    10: "Nombres complexes",
    11: "Fonctions d'une variable réelle",
    12: "Calcul intégral et équations différentielles",
    13: "Analyse asymptotique",
    14: "Dénombrement",
    15: "Probabilités",
    16: "Programmes collège et lycée",
}

# numéro du TD -> (thème principal, thèmes secondaires)
TD_THEME = {
    1: (8, []), 2: (8, [14]), 3: (10, []), 4: (4, []), 5: (5, []), 6: (6, []),
    7: (1, []), 8: (2, []), 9: (1, []), 10: (1, []), 11: (1, []), 12: (2, [1]), 13: (2, []),
    14: (9, []), 15: (9, []), 16: (11, []), 17: (11, []), 18: (11, []),
    19: (12, []), 20: (13, []), 21: (12, []), 22: (11, []), 23: (9, []), 24: (12, []), 25: (14, []), 26: (15, []), 27: (15, []), 28: (15, []), 29: (3, []), 30: (3, []), 31: (1, [2]), 32: (7, []), 33: (6, []), 34: (4, [6, 10]),
}


def lien_theme(t):
    return f"[[10 - Thèmes/{t:02d} - {THEMES[t]}|Thème {t} — {THEMES[t]}]]"


def tds_du_theme(t):
    """TD dont t est le thème principal, puis ceux où il est secondaire."""
    princ = [n for n, (p, _) in sorted(TD_THEME.items()) if p == t]
    sec = [n for n, (p, s) in sorted(TD_THEME.items()) if t in s]
    return princ, sec


def ligne_theme(n):
    p, secs = TD_THEME[n]
    princ, sec = tds_du_theme(p)
    autres = [m for m in princ if m != n]
    txt = "**Thème** : " + lien_theme(p)
    if autres:
        txt += " · même thème : " + ", ".join(f"TD {m}" for m in autres)
    if sec:
        txt += " · en partie : " + ", ".join(f"TD {m}" for m in sec)
    if secs:
        txt += " · touche aussi : " + ", ".join(f"thème {s} ({THEMES[s]})" for s in secs)
    return txt + "."


def fichier_td(n):
    src = (ICI / f"td_ch{n}.py").read_text(encoding="utf-8")
    return re.search(r'^FICHIER = "(.*)"', src, re.M).group(1)


def maj_sources():
    for n in TD_THEME:
        p = ICI / f"td_ch{n}.py"
        src = p.read_text(encoding="utf-8")
        src = re.sub(r"^\*\*Thème\*\* : .*\n\n", "", src, flags=re.M)
        assert src.count("\n**Cours**") == 1, p
        src = src.replace("\n**Cours**", "\n" + ligne_theme(n) + "\n\n**Cours**")
        p.write_text(src, encoding="utf-8")


def maj_note07():
    p = CAPES / "07 - Entraînement sur les chapitres faits.md"
    t = p.read_text(encoding="utf-8")
    lignes = ["**TD par thème du programme (PDF, le format préféré)** :", ""]
    for th in THEMES:
        princ, sec = tds_du_theme(th)
        if not princ and not sec:
            continue
        liens = [f"[[75 - TD/{fichier_td(m)[:-3]}.pdf|TD {m}]]" for m in princ]
        ligne = f"- {lien_theme(th)} : " + (" · ".join(liens) if liens else "")
        if sec:
            ligne += (" · " if liens else "") + "aussi " + ", ".join(f"TD {m} (en partie)" for m in sec)
        lignes.append(ligne)
    bloc = "\n".join(lignes) + "\n"
    debut = re.search(r"^\*\*TD par (chapitre|thème)[^\n]*\n(?:\n?- [^\n]*\n)*", t, re.M)
    assert debut, "liste des TD introuvable dans la note 07"
    t = t[:debut.start()] + bloc + t[debut.end():]
    p.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    maj_sources()
    maj_note07()
    for n in TD_THEME:
        print(ascii(ligne_theme(n)))
