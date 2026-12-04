"""Transforme un TD du coffre (75 - TD/*.md) en PDF LaTeX de TD papier.

Énoncés d'abord (avec liens vers l'indication et le corrigé), puis les indications, puis les corrigés.
Usage : python -I generer_td_pdf.py "TD 1 - Logique et raisonnements"   (sans argument : tous les TD)
Le PDF est écrit à côté du .md, dans « 75 - TD ».
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generer_recueil import bloc, en_ligne, UNICODE  # noqa: E402

COFFRE = Path(__file__).resolve().parent.parent
DOSSIER_TD = COFFRE / "75 - TD"

PREAMBULE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[french]{babel}
\usepackage[a4paper,margin=2.2cm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{enumitem}
\usepackage{newunicodechar}
\usepackage{fancyhdr}
\usepackage[most]{tcolorbox}
\usepackage[hidelinks]{hyperref}
\setlist{itemsep=2pt,topsep=3pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\small\textsc{@TITRE@}}
\fancyfoot[R]{\small\thepage}
\newtcolorbox{rappels}{breakable,colback=black!3,colframe=black!45,boxrule=0.5pt,arc=2pt,
  title={À savoir par cœur avant de commencer},fonttitle=\bfseries\small,coltitle=black,colbacktitle=black!10}
\newtcolorbox{surveiller}{breakable,colback=orange!4,colframe=orange!60!black,boxrule=0.4pt,arc=2pt,
  left=4pt,right=4pt,top=2pt,bottom=2pt,fontupper=\small}
\newunicodechar{★}{\ensuremath{\star}}
\newunicodechar{⚠}{\textbf{(!)}}
\newunicodechar{️}{}
""" + UNICODE


def sans_liens(texte):
    texte = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", texte)
    return re.sub(r"\[\[([^\]]*?)(?:\.md|\.pdf)?\]\]", lambda m: m.group(1).split("/")[-1], texte)


def lire_td(chemin):
    """Découpe le .md en éléments : ('titre'|'cours'|'rappels'|'partie'|'sous'|'texte'|'exo', contenu)."""
    texte = chemin.read_text(encoding="utf-8")
    texte = re.sub(r"^---\n.*?\n---\n", "", texte, flags=re.S)
    texte = sans_liens(texte)
    lignes = texte.split("\n")
    elements, i = [], 0

    def callout_suivant(j):
        """Lit un callout à partir de la ligne j ; renvoie (genre, contenu, j_suivant)."""
        m = re.match(r"^> \[!(\w+)\][-+]?\s*(.*)$", lignes[j])
        genre, contenu = m.group(1), []
        j += 1
        while j < len(lignes) and lignes[j].startswith(">"):
            contenu.append(re.sub(r"^> ?", "", lignes[j]))
            j += 1
        return genre, "\n".join(contenu), j

    while i < len(lignes):
        l = lignes[i]
        if l.startswith("# "):
            elements.append(("titre", l[2:].strip()))
            i += 1
        elif l.startswith("> [!info]"):
            _, _, i = callout_suivant(i)  # mode d'emploi Obsidian : remplacé par celui du PDF
        elif l.startswith("> [!abstract]"):
            _, contenu, i = callout_suivant(i)
            elements.append(("rappels", contenu))
        elif l.startswith("**Cours**"):
            elements.append(("cours", l))
            i += 1
        elif l.startswith("## Rappels"):
            i += 1
        elif l.startswith("## "):
            elements.append(("partie", l[3:].strip()))
            i += 1
        elif re.match(r"^\*\*.*\*\*\s*$", l):
            elements.append(("sous", l.strip()[2:-2]))
            i += 1
        elif l.startswith("### Exercice"):
            m = re.match(r"^### Exercice (\d+)\s*(.*)$", l)
            exo = {"num": m.group(1), "etoiles": m.group(2).strip(), "enonce": [], "tip": "", "success": "",
                   "warning": ""}
            i += 1
            while i < len(lignes) and not lignes[i].startswith(("### ", "## ")):
                if lignes[i].startswith("> [!"):
                    genre, contenu, i = callout_suivant(i)
                    exo[genre] = contenu
                elif lignes[i].startswith("- [ ] Refait"):
                    i += 1
                    break  # fin de l'exercice : la suite (titre de §, intro d'annale) est hors exercice
                elif lignes[i].startswith("- [ ]"):
                    i += 1
                else:
                    exo["enonce"].append(lignes[i])
                    i += 1
            exo["enonce"] = "\n".join(exo["enonce"]).strip("\n")
            elements.append(("exo", exo))
        else:
            elements.append(("texte", l))
            i += 1
    return elements


def latex(elements):
    titre = next(c for t, c in elements if t == "titre")
    exos = [c for t, c in elements if t == "exo"]
    out = [PREAMBULE.replace("@TITRE@", en_ligne(titre)), r"\begin{document}"]
    out.append(r"\begin{center}{\large\textsc{Capes externe de mathématiques --- travaux dirigés}}\\[6pt]"
               r"{\LARGE\textbf{" + en_ligne(titre) + r"}}\end{center}")
    out.append(
        r"\textbf{Mode d'emploi.} Chaque exercice se fait d'abord seul, sur le cahier. Bloqué depuis plus de "
        r"10 minutes : regarde l'\textbf{indication} (quand il y en a une, lien à droite de l'énoncé). Le "
        r"\textbf{corrigé} seulement une fois ta rédaction finie, puis lis l'encadré \textbf{À surveiller}. "
        r"Coche \og Fait \fg, puis refais l'exercice sans regarder trois jours plus tard. "
        r"Difficulté : $\star$ application directe · $\star\star$ demande une idée · $\star\star\star$ niveau concours.")
    texte_en_attente = []

    def vider_texte():
        if any(x.strip() for x in texte_en_attente):
            out.append(bloc("\n".join(texte_en_attente)))
        texte_en_attente.clear()

    for genre, contenu in elements:
        if genre == "titre":
            continue
        if genre != "texte":
            vider_texte()
        if genre == "cours":
            out.append(en_ligne(contenu))
        elif genre == "rappels":
            out.append(r"\begin{rappels}" + bloc(contenu) + r"\end{rappels}")
        elif genre == "partie":
            out.append(r"\section*{" + en_ligne(contenu) + "}")
        elif genre == "sous":
            out.append(r"\subsection*{" + en_ligne(contenu) + "}")
        elif genre == "texte":
            texte_en_attente.append(contenu)
        elif genre == "exo":
            n = contenu["num"]
            liens = []
            if contenu["tip"].strip():
                liens.append(rf"\hyperref[i-{n}]{{indication p.\,\pageref*{{i-{n}}}}}")
            liens.append(rf"\hyperref[c-{n}]{{corrigé p.\,\pageref*{{c-{n}}}}}")
            out.append(rf"\par\medskip\noindent\textbf{{Exercice {n}}} {en_ligne(contenu['etoiles'])}"
                       rf"\hfill{{\small {' · '.join(liens)}}}\label{{e-{n}}}\par\nopagebreak")
            out.append(bloc(contenu["enonce"]))
            out.append(r"\par{\small$\square$ Fait \qquad $\square$ Refait sans regarder (J+3)}\par")
    vider_texte()
    # Indications
    avec_ind = [e for e in exos if e["tip"].strip()]
    if avec_ind:
        out.append(r"\newpage\section*{Indications}")
        for e in avec_ind:
            n = e["num"]
            out.append(rf"\par\medskip\noindent\textbf{{Exercice {n}}}\hfill{{\small\hyperref[e-{n}]"
                       rf"{{énoncé p.\,\pageref*{{e-{n}}}}}}}\label{{i-{n}}}\par\nopagebreak")
            out.append(bloc(e["tip"]))
    # Corrigés
    out.append(r"\newpage\section*{Corrigés}")
    for e in exos:
        n = e["num"]
        out.append(rf"\par\medskip\noindent\textbf{{Exercice {n}}}\hfill{{\small\hyperref[e-{n}]"
                   rf"{{énoncé p.\,\pageref*{{e-{n}}}}}}}\label{{c-{n}}}\par\nopagebreak")
        out.append(bloc(e["success"]))
        if e["warning"].strip():
            out.append(r"\begin{surveiller}\textbf{À surveiller}\par " + bloc(e["warning"]) + r"\end{surveiller}")
    out.append(r"\end{document}")
    return "\n\n".join(out)


def compiler(md):
    tex = latex(lire_td(md))
    sortie = md.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as dossier:
        d = Path(dossier)
        (d / "td.tex").write_text(tex, encoding="utf-8")
        for _ in range(2):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "td.tex"], cwd=d,
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode != 0:
                shutil.copy(d / "td.tex", sortie.with_suffix(".echec.tex"))
                log = (d / "td.log").read_text(encoding="utf-8", errors="replace")
                idx = log.find("\n!")
                sys.exit(f"Échec de pdflatex pour {md.name} :\n" + log[idx:idx + 1500])
        shutil.copy(d / "td.pdf", sortie)
        log = (d / "td.log").read_text(encoding="utf-8", errors="replace")
        pages = re.search(r"Output written on td\.pdf \((\d+) pages", log)
        print(f"OK : {sortie.name} ({pages.group(1) if pages else '?'} pages, "
              f"{len(re.findall('Overfull', log))} lignes trop larges)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    noms = sys.argv[1:] or [p.stem for p in sorted(DOSSIER_TD.glob("TD *.md"))]
    for nom in noms:
        compiler(DOSSIER_TD / f"{nom}.md")
