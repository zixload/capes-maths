"""Recueil d'entraînement (PDF LaTeX) sur les chapitres déjà faits.

Partie 1 : les exercices d'Ardoise (énoncés, puis corrigés à part).
Partie 2 : les fiches d'exercices Exo7 corrigées (PDF insérés tels quels).
Partie 3 : les pages des problèmes d'annales 2011-2021 accessibles, avec les questions à traiter.

Usage : python -I generer_recueil.py   (compile avec pdflatex, dans un dossier temporaire)
Le PDF est écrit dans « 80 - Sujets d'entraînement/02 - Recueil ch. 1-2-7-8/recueil.pdf ».
Pour ajouter un chapitre : compléter CHAPITRES, FICHES et ANNALES ci-dessous.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

COFFRE = Path(__file__).resolve().parent.parent
EXERCICES = COFFRE / "70 - Ardoise" / "exercices"
SORTIE = COFFRE / "80 - Sujets d'entraînement" / "02 - Recueil ch. 1-2-7-8" / "recueil.pdf"

CHAPITRES = {
    1: "Logique et raisonnements",
    2: "Ensembles et applications",
    7: "Systèmes linéaires",
    8: "Matrices",
}

FICHES = [
    ("21 - Exo7 - Logique, ensembles, raisonnements (exercices).pdf", "Logique, ensembles, raisonnements",
     "Chapitres 1 et 2. Tout est faisable ; n\\textsuperscript{o}\\,14 demande un peu de divisibilité (ça passe)."),
    ("22 - Exo7 - Injection, surjection, bijection (exercices).pdf", "Injection, surjection, bijection",
     "Chapitre 2. À sauter pour l'instant : n\\textsuperscript{os}\\,5 et 6 (exponentielle complexe)."),
    ("23 - Exo7 - Dénombrement (exercices).pdf", "Dénombrement",
     "Chapitre 2, \\S\\,4. Le n\\textsuperscript{o}\\,2 utilise une dérivée (niveau lycée)."),
    ("24 - Exo7 - Relations d'équivalence et d'ordre (exercices).pdf", "Relations d'équivalence et d'ordre",
     "Chapitre 2, \\S\\,5. Le n\\textsuperscript{o}\\,1 utilise le module d'un complexe."),
    ("25 - Exo7 - Systèmes linéaires (exercices).pdf", "Systèmes linéaires",
     "Chapitres 7 et 8. Au n\\textsuperscript{o}\\,1, sauter la méthode de Cramer (déterminants) ; "
     "n\\textsuperscript{o}\\,6 pour plus tard (polynômes, intégrales). Le n\\textsuperscript{o}\\,5 (discussion) est le plus formateur."),
    ("26 - Exo7 - Calculs sur les matrices (exercices).pdf", "Calculs sur les matrices",
     "Chapitre 8. Tout est faisable ; le n\\textsuperscript{o}\\,8 est le plus difficile."),
]

# (fichier, pages, titre, questions à traiter, plus tard)
ANNALES = [
    ("2014 normale - Épreuve 1.pdf", "1-2", "2014 (session normale), épreuve 1 --- Problème 1 : applications du plan affine",
     "\\textbf{Partie B en entier} (une application $\\varphi$ additive et multiplicative est l'identité : récurrence, "
     "rationnels, raisonnements) ; question A.2 ($X \\mapsto AX + B$ bijective).",
     "A.1, C, D (géométrie affine)."),
    ("2013 - Épreuve 2.pdf", "1-2", "2013, épreuve 2 --- Problème 1 : puissances de matrices",
     "\\textbf{Partie A} (suite récurrente écrite $X_{n+1} = AX_n$, vérifier $A = PDP^{-1}$, calculer $A^n$, limites) ; "
     "\\textbf{Partie B} (limites de suites de matrices, coefficient par coefficient).",
     "Parties C, D, E (valeurs propres, polynôme caractéristique)."),
    ("2021 - Épreuve 2.pdf", "1-2", "2021, épreuve 2 --- Problème 1 : suites récurrentes linéaires",
     "\\textbf{Partie C, questions VI.1 à VI.6} ($U_{n+1} = AU_n$, $P$ inversible, $P^{-1}AP$ diagonale, "
     "$A^n = PD^nP^{-1}$) ; question V.2 (nom du raisonnement utilisé).",
     "Parties A, B, D et questions VII à IX (suites, à voir avec l'analyse)."),
    ("2017 - Épreuve 2.pdf", "4-6", "2017, épreuve 2 --- Problème 2 : PageRank",
     "\\textbf{Partie B} (matrices stochastiques : produit, combinaison, limite) ; \\textbf{Partie A} "
     "(matrice de transition, $P(k+1) = P(k)A$, récurrences).",
     "Parties C et D."),
    ("2017 - Épreuve 1.pdf", "1-2", "2017, épreuve 1 --- Problème 1 : le réseau $\\mathbb{Z}^2$",
     "\\textbf{Parties A.I et A.II} ($X = A\\binom{x}{y}$, $AB = I_2$, $\\det A = \\pm 1$, avec $\\det A = ad - bc$ en taille 2).",
     "A.III (PGCD), parties B (applications linéaires, chapitres 9-10), C et D."),
    ("2014 exceptionnelle - Épreuve 2.pdf", "1-2", "2014 (session exceptionnelle), épreuve 2 --- Problème 1 : matrices d'ordre fini",
     "\\textbf{Questions isolées} : A.2.1 ($B^b = I_n$ implique $B$ inversible) ; B.2.3 et B.4.2-4.3 "
     "(puissances $B^k$ par récurrence, en admettant les questions précédentes).",
     "Tout le reste (trigonalisation, diagonalisation, valeurs propres)."),
    ("2016 - Épreuve 1.pdf", "1,4-5", "2016, épreuve 1 --- Problème 1, partie E : recherche de paraboles",
     "\\textbf{Partie E, questions I.1, I.2 et I.3.a} (paraboles passant par trois points : système $3 \\times 3$, "
     "existence et unicité de la solution). La page 1 est jointe pour les notations.",
     "Parties A à D (polynômes, déterminants), I.3.b et la suite."),
    ("2019 - Épreuve 1.pdf", "1-3", "2019, épreuve 1 --- Problème 1, parties C et D : quaternions",
     "\\textbf{Questions IX, X, XI} (produits de matrices $2 \\times 2$ complexes, inverse, commutant) ; XII et XIII.1.",
     "VIII (espaces vectoriels), parties A, B, E, F."),
]

# ---------------------------------------------------------------- Markdown -> LaTeX

UNICODE = r"""
\newunicodechar{✓}{\ensuremath{\checkmark}}
\newunicodechar{·}{\textperiodcentered{}}
\newunicodechar{…}{\ldots{}}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{→}{\ensuremath{\to}}
\newunicodechar{↔}{\ensuremath{\leftrightarrow}}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{≠}{\ensuremath{\neq}}
\newunicodechar{⊂}{\ensuremath{\subset}}
\newunicodechar{²}{\ensuremath{^2}}
\newunicodechar{θ}{\ensuremath{\theta}}
\newunicodechar{ᵀ}{\ensuremath{^{T}}}
\newunicodechar{°}{\textsuperscript{o}}
\newunicodechar{⟹}{\ensuremath{\Longrightarrow}}
\newunicodechar{⟺}{\ensuremath{\Longleftrightarrow}}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{∈}{\ensuremath{\in}}
\newunicodechar{ℝ}{\ensuremath{\mathbb{R}}}
\newunicodechar{ℕ}{\ensuremath{\mathbb{N}}}
\newunicodechar{ℤ}{\ensuremath{\mathbb{Z}}}
\newunicodechar{ⁿ}{\ensuremath{^{n}}}
\newunicodechar{⟦}{\ensuremath{[\![}}
\newunicodechar{⟧}{\ensuremath{]\!]}}
"""


def proteger_maths(texte, maths):
    def remplacer(m):
        maths.append(m.group(0))
        return f"\x00{len(maths) - 1}\x00"
    texte = re.sub(r"\$\$.+?\$\$", remplacer, texte, flags=re.S)
    return re.sub(r"(?<!\\)\$.+?(?<!\\)\$", remplacer, texte, flags=re.S)


def restaurer_maths(texte, maths):
    def remplacer(m):
        f = maths[int(m.group(1))]
        if f.startswith("$$"):
            return "\\[" + f[2:-2] + "\\]"
        return f
    return re.sub(r"\x00(\d+)\x00", remplacer, texte)


def en_ligne(texte):
    """Gras, italique et caractères spéciaux d'une ligne de texte (maths protégées)."""
    maths = []
    t = proteger_maths(texte, maths)
    t = t.replace("\\", "\\textbackslash{}")
    for c in "%&#_":
        t = t.replace(c, "\\" + c)
    t = t.replace("^", "\\^{}").replace("~", "\\~{}")
    t = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\\emph{\1}", t)
    return restaurer_maths(t, maths)


def tableau(lignes):
    def cellules(ligne):
        maths = []
        l = proteger_maths(ligne.strip(), maths)
        cs = [c.strip() for c in l.strip("|").split("|")]
        return [en_ligne(restaurer_maths(c, maths).replace("\\[", "$$").replace("\\]", "$$")) for c in cs]
    lignes = [l for l in lignes if not re.match(r"^\s*\|?\s*:?-{2,}", l)]
    rangs = [cellules(l) for l in lignes]
    n = max(len(r) for r in rangs)
    sortie = ["\\begin{center}", "\\begin{tabular}{|" + "c|" * n + "}", "\\hline"]
    for i, r in enumerate(rangs):
        sortie.append(" & ".join(r + [""] * (n - len(r))) + " \\\\ \\hline" + ("\\hline" if i == 0 else ""))
    sortie += ["\\end{tabular}", "\\end{center}"]
    return "\n".join(sortie)


ITEM = re.compile(r"^(\s*)(\d+\.|[-*])\s+(.*)$")


def retrait(s):
    return len(s.replace("\t", "    "))


def bloc(md):
    """Convertit un morceau de Markdown (une section d'exercice) en LaTeX."""
    lignes = md.strip("\n").split("\n")
    sortie, para = [], []
    pile = []  # (retrait, 'enumerate'|'itemize')
    item_courant = None  # liste des lignes de l'item en cours

    def vider_para():
        if para:
            sortie.append(en_ligne(" ".join(x.strip() for x in para)) + "\n")
            para.clear()

    def vider_item():
        nonlocal item_courant
        if item_courant is not None:
            sortie.append("\\item " + en_ligne(" ".join(x.strip() for x in item_courant)))
            item_courant = None

    def fermer(jusqua=-1):
        vider_item()
        while pile and pile[-1][0] > jusqua:
            sortie.append("\\end{" + pile.pop()[1] + "}")

    i = 0
    while i < len(lignes):
        l = lignes[i]
        if not l.strip():
            vider_para()
            # liste : on la garde ouverte si la suite est un item ou une ligne en retrait
            j = i + 1
            while j < len(lignes) and not lignes[j].strip():
                j += 1
            if pile and not (j < len(lignes) and (ITEM.match(lignes[j]) or retrait(lignes[j]) - len(lignes[j].lstrip()) > 0)):
                fermer()
            i += 1
            continue
        if l.strip().startswith("$$") and not (l.strip().count("$$") >= 2 and not l.strip().endswith("$$")):
            vider_para()
            morceau = [l.strip()]
            while not (morceau[-1].endswith("$$") and (len(morceau) > 1 or len(morceau[0]) > 2)):
                i += 1
                if i >= len(lignes):
                    raise ValueError("Formule $$ non refermée : " + morceau[0][:60])
                morceau.append(lignes[i].strip())
            formule = " ".join(morceau)[2:-2]
            if pile and item_courant is not None:
                item_courant.append("$$" + formule + "$$")
            else:
                fermer()
                sortie.append("\\[" + formule + "\\]")
            i += 1
            continue
        if l.lstrip().startswith("|"):
            vider_para()
            fermer()
            tab = []
            while i < len(lignes) and lignes[i].lstrip().startswith("|"):
                tab.append(lignes[i])
                i += 1
            sortie.append(tableau(tab))
            continue
        m = ITEM.match(l)
        if m:
            vider_para()
            r = retrait(m.group(1))
            genre = "enumerate" if m.group(2)[0].isdigit() else "itemize"
            vider_item()
            while pile and pile[-1][0] > r:
                sortie.append("\\end{" + pile.pop()[1] + "}")
            if pile and pile[-1][0] == r and pile[-1][1] != genre:
                sortie.append("\\end{" + pile.pop()[1] + "}")
            if not pile or pile[-1][0] < r:
                debut = int(m.group(2)[:-1]) if genre == "enumerate" else 1
                option = f"[start={debut}]" if debut != 1 else ""
                sortie.append("\\begin{" + genre + "}" + option)
                pile.append((r, genre))
            item_courant = [m.group(3)]
            i += 1
            continue
        if pile and retrait(l) - len(l.lstrip()) > 0 and item_courant is not None:
            item_courant.append(l)
            i += 1
            continue
        if pile:
            fermer()
        para.append(l)
        i += 1
    vider_para()
    fermer()
    return "\n".join(sortie)


# ---------------------------------------------------------------- Lecture des exercices

def lire_exercice(chemin):
    texte = chemin.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", texte, re.S)
    entete, corps = m.group(1), m.group(2)
    infos = dict(re.findall(r"^(\w+):\s*(.*)$", entete, re.M))
    sections = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", corps, re.S | re.M))
    num = int(re.match(r"\s*(\d+)", infos["chapitre"]).group(1))
    return {
        "id": chemin.stem,
        "titre": infos.get("titre", chemin.stem),
        "chapitre": num,
        "mini": "mini-exercices" in infos["chapitre"],
        "ordre": int(infos.get("ordre", 0)),
        "enonce": sections.get("Énoncé", ""),
        "corrige": sections.get("Corrigé", ""),
        "surveiller": sections.get("À surveiller", ""),
    }


def exercices():
    tous = [lire_exercice(p) for p in sorted(EXERCICES.glob("*.md")) if not p.name.startswith("libre")]
    tous = [e for e in tous if e["chapitre"] in CHAPITRES]
    tous.sort(key=lambda e: (e["chapitre"], not e["mini"], e["ordre"]))
    return tous


# ---------------------------------------------------------------- Document

PREAMBULE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[french]{babel}
\usepackage[a4paper,margin=2.2cm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{enumitem}
\usepackage{newunicodechar}
\usepackage{pdfpages}
\usepackage{fancyhdr}
\usepackage[hidelinks]{hyperref}
\setlist{itemsep=2pt,topsep=3pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\small\thepage}
\newcommand{\exo}[2]{\par\medskip\noindent\textbf{Exercice #1}\hfill{\small\hyperref[c-#2]{corrigé p.\,\pageref*{c-#2}}}\label{e-#2}\par\nopagebreak}
""" + UNICODE


def document():
    exos = exercices()
    out = [PREAMBULE, r"\begin{document}"]
    out.append(r"""\begin{titlepage}\centering
\vspace*{3cm}
{\large\textsc{Capes externe de mathématiques}}\\[10pt]
{\Huge\textbf{Recueil d'entraînement}}\\[14pt]
{\Large """ + ", ".join(f"ch.~{n}" for n in CHAPITRES) + r"""}\\[6pt]
""" + " · ".join(CHAPITRES.values()) + r"""\\[2cm]
\begin{minipage}{0.8\textwidth}
\textbf{Partie 1} --- Les """ + str(len(exos)) + r""" exercices d'Ardoise (mini-exercices du livre Exo7 et exercices complémentaires) : énoncés, puis corrigés détaillés à part.\par\medskip
\textbf{Partie 2} --- Les fiches d'exercices Exo7 corrigées (indications et corrections à la fin de chaque fiche).\par\medskip
\textbf{Partie 3} --- Les problèmes d'annales 2011-2021 dont certaines questions sont faisables maintenant (corrections : rapports du jury, dossier \emph{20 - Annales PDF}).
\end{minipage}
\vfill
{\small Ordre conseillé : partie 1, puis 2, puis 3.}
\end{titlepage}
\tableofcontents
\newpage
""")
    # Partie 1 : énoncés
    out.append(r"\section{Exercices du livre (Ardoise) --- énoncés}")
    numero = {}
    for n, nom in CHAPITRES.items():
        du_chap = [e for e in exos if e["chapitre"] == n]
        if not du_chap:
            continue
        out.append(f"\\subsection{{Chapitre {n} : {nom}}}")
        mini_ouvert = comp_ouvert = False
        for k, e in enumerate(du_chap, 1):
            if not e["mini"] and not comp_ouvert:
                out.append(r"\paragraph{Exercices complémentaires}\mbox{}")
                comp_ouvert = True
            numero[e["id"]] = f"{n}.{k}"
            out.append(f"\\exo{{{n}.{k}}}{{{e['id']}}}")
            out.append(bloc(e["enonce"]))
    # Partie 1 : corrigés
    out.append(r"\newpage\section{Exercices du livre (Ardoise) --- corrigés}")
    for n, nom in CHAPITRES.items():
        du_chap = [e for e in exos if e["chapitre"] == n]
        if not du_chap:
            continue
        out.append(f"\\subsection{{Chapitre {n} : {nom}}}")
        for e in du_chap:
            titre = en_ligne(e["titre"])
            out.append(f"\\par\\medskip\\noindent\\textbf{{Exercice {numero[e['id']]}}} --- {titre}"
                       f"\\hfill{{\\small\\hyperref[e-{e['id']}]{{énoncé p.\\,\\pageref*{{e-{e['id']}}}}}}}"
                       f"\\label{{c-{e['id']}}}\\par\\nopagebreak")
            out.append(bloc(e["corrige"]))
            if e["surveiller"].strip():
                out.append(r"\par\smallskip\noindent\textit{À surveiller :}\par{\small")
                out.append(bloc(e["surveiller"]))
                out.append("}")
    # Partie 2 : fiches Exo7
    out.append(r"\newpage\section{Fiches d'exercices Exo7 corrigées}")
    out.append("Les fiches officielles des chapitres du livre. Chaque fiche se termine par les "
               "\\textbf{indications} puis les \\textbf{corrections}. Pour chacune, ce qui est faisable maintenant :")
    out.append(r"\begin{itemize}")
    for k, (_, titre, note) in enumerate(FICHES, 1):
        out.append(f"\\item \\textbf{{{titre}}} : {note}")
    out.append(r"\end{itemize}")
    for k, (_, titre, _) in enumerate(FICHES, 1):
        out.append(f"\\includepdf[pages=-,pagecommand={{\\thispagestyle{{fancy}}}},"
                   f"addtotoc={{1,subsection,2,{{{titre}}},fiche{k}}}]{{fiche{k}.pdf}}")
    # Partie 3 : annales
    out.append(r"\newpage\section{Annales 2011-2021 : questions faisables maintenant}")
    out.append("Les problèmes d'annales mélangent les chapitres : seules les questions indiquées sont accessibles "
               "avec les chapitres 1, 2, 7 et 8. Les autres peuvent être \\textbf{admises} pour continuer. "
               "Pas de corrigé officiel complet : le \\textbf{rapport du jury} de la même session commente les "
               "questions et les erreurs fréquentes. Les sujets 2022-2026 sont gardés pour les examens blancs.")
    for k, (_, pages, titre, faire, plus_tard) in enumerate(ANNALES, 1):
        out.append(r"\newpage")
        out.append(f"\\subsection{{{titre}}}")
        out.append(f"\\textbf{{À traiter :}} {faire}\\par\\medskip\\textbf{{Pour plus tard :}} {plus_tard}")
        out.append(f"\\par\\medskip\\textit{{Pages du sujet jointes : {pages.replace('-', ' à ').replace(',', ', ')}.}}")
        out.append(f"\\includepdf[pages={{{pages}}},pagecommand={{\\thispagestyle{{fancy}}}}]{{annale{k}.pdf}}")
    out.append(r"\end{document}")
    return "\n\n".join(out)


def main():
    tex = document()
    with tempfile.TemporaryDirectory() as dossier:
        d = Path(dossier)
        for k, (nom, _, _) in enumerate(FICHES, 1):
            shutil.copy(COFFRE / "30 - Cours gratuits" / nom, d / f"fiche{k}.pdf")
        for k, (nom, *_rest) in enumerate(ANNALES, 1):
            shutil.copy(COFFRE / "20 - Annales PDF" / nom, d / f"annale{k}.pdf")
        (d / "recueil.tex").write_text(tex, encoding="utf-8")
        for _ in range(3):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "recueil.tex"],
                               cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode != 0:
                (SORTIE.parent).mkdir(parents=True, exist_ok=True)
                shutil.copy(d / "recueil.tex", SORTIE.with_suffix(".tex"))
                log = (d / "recueil.log").read_text(encoding="utf-8", errors="replace")
                erreurs = [l for l in log.splitlines() if l.startswith("!")]
                idx = log.find("\n!")
                sys.exit("Échec de pdflatex :\n" + "\n".join(erreurs[:5]) + "\n" + log[idx:idx + 1500])
        SORTIE.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(d / "recueil.pdf", SORTIE)
        shutil.copy(d / "recueil.tex", SORTIE.with_suffix(".tex"))
        log = (d / "recueil.log").read_text(encoding="utf-8", errors="replace")
        pages = re.search(r"Output written on recueil\.pdf \((\d+) pages", log)
        print(f"OK : {SORTIE} ({pages.group(1) if pages else '?'} pages), "
              f"{len(re.findall('Overfull', log))} lignes trop larges.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
