"""Génère « 60 - Liseuse/CAPES maths 2027.pdf », mis en page pour une Kobo Clara.

Usage :
    python "C:/Users/ingam/Documents/CAPES/99 - Outils/generer_pdf.py"

Pages de 90 × 122 mm (écran de la Clara), formules composées par LaTeX (MiKTeX).
Contenu : mode d'emploi, méthode de travail, puis pour chaque thème le programme
officiel, où lire, et chaque chapitre : tes notes (si remplies), les exercices
(énoncés), puis leurs corrigés sur une nouvelle page. Les chapitres sans énoncés
rédigés affichent la liste des exercices-types et leurs mécanismes.
Relancer après avoir complété tes notes pour mettre le PDF à jour.
"""
import os, re, shutil, subprocess, sys, tempfile

V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T, N = "10 - Thèmes", "15 - Notes de cours"
SORTIE = os.path.join(V, "60 - Liseuse", "CAPES maths 2027.pdf")

# Caractères Unicode des anciennes notes -> LaTeX (les nouvelles notes utilisent $...$)
SYM = {"⟹": r"\Longrightarrow", "⟺": r"\Longleftrightarrow", "⇒": r"\Rightarrow", "⇔": r"\Leftrightarrow",
       "∀": r"\forall", "∃": r"\exists", "∈": r"\in", "∉": r"\notin", "⊂": r"\subset", "∩": r"\cap", "∪": r"\cup",
       "≤": r"\leq", "≥": r"\geq", "≠": r"\neq", "≡": r"\equiv", "≪": r"\ll", "⊕": r"\oplus", "⊥": r"\perp",
       "∧": r"\wedge", "∘": r"\circ", "∫": r"\int", "∞": r"\infty", "→": r"\to", "↦": r"\mapsto",
       "×": r"\times", "·": r"\cdot", "±": r"\pm", "−": "-", "‖": r"\Vert", "⌊": r"\lfloor", "⌋": r"\rfloor",
       "⟨": r"\langle", "⟩": r"\rangle", "ℓ": r"\ell", "′": "'", "″": "''", "Δ": r"\Delta", "Π": r"\Pi",
       "Σ": r"\Sigma", "α": r"\alpha", "δ": r"\delta", "ε": r"\varepsilon", "θ": r"\theta", "λ": r"\lambda",
       "π": r"\pi", "φ": r"\varphi", "ℝ": r"\mathbb{R}", "ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}",
       "ℚ": r"\mathbb{Q}", "ℂ": r"\mathbb{C}", "√": r"\surd"}
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿᵃᵇᵏᵐᵖᵗˣ", "0123456789+-()nabkmptx"))
SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉₊₋ₐₖₙᵢᵣⱼₓ", "0123456789+-aknirjx"))
SPECIAUX = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "{": r"\{",
            "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "$": r"\$"}
inconnus = set()


def texte(s):
    """Texte brut -> LaTeX : échappement + symboles Unicode en mode mathématique."""
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch in SUP or ch in SUB:
            table, signe = (SUP, "^") if ch in SUP else (SUB, "_")
            j = i
            while j < len(s) and s[j] in table:
                j += 1
            out.append(r"\ensuremath{" + signe + "{" + "".join(table[c] for c in s[i:j]) + "}}")
            i = j
            continue
        if ch == "√":
            m = re.match(r"√(\w+|\([^)]*\))", s[i:])
            if m:
                out.append(r"\ensuremath{\sqrt{" + texte(m.group(1).strip("()")) + "}}")
                i += len(m.group(0))
                continue
        if i + 1 < len(s) and s[i + 1] == "\u0304":          # lettre surmontée d'une barre (z̄)
            out.append(r"\ensuremath{\bar{" + ch + "}}")
            i += 2
            continue
        if ch in SYM:
            out.append(r"\ensuremath{" + SYM[ch] + "}")
        elif ch in SPECIAUX:
            out.append(SPECIAUX[ch])
        elif ch == "⚠":
            out.append(r"\textbf{Attention :}")
        elif ch == "\ufe0f":
            pass
        elif ord(ch) > 0x17F and ch not in "«»’‘“”…–—\u00a0\u202f":
            inconnus.add(ch)
            out.append("?")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def enligne(s):
    """Formatage d'une ligne : maths $...$ conservées, gras, italique, code, liens."""
    s = re.sub(r"\[\[[^\]|]+\\?\|([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", lambda m: os.path.basename(m.group(1)).removesuffix(".pdf"), s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("[ ]", "☐").replace("[x]", "☑")
    morceaux = re.split(r"(\$[^$]+\$)", s)
    res = []
    for k, m in enumerate(morceaux):
        if k % 2:
            res.append(m)
            continue
        m = re.sub(r"`([^`]+)`", lambda x: "\x00T" + x.group(1) + "\x00", m)
        m = re.sub(r"\*\*(.+?)\*\*", lambda x: "\x00B" + x.group(1) + "\x00", m)
        m = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", lambda x: "\x00I" + x.group(1) + "\x00", m)
        parts = re.split(r"\x00([TBI])(.*?)\x00", m)
        for j in range(0, len(parts), 3):
            res.append(texte(parts[j]).replace("☐", r"$\square$").replace("☑", r"$\boxtimes$"))
            if j + 2 < len(parts):
                cmd = {"T": r"\texttt", "B": r"\textbf", "I": r"\emph"}[parts[j + 1]]
                res.append(cmd + "{" + texte(parts[j + 2]) + "}")
    return "".join(res)


def blocs(md):
    """Markdown (sous-ensemble utilisé dans le coffre) -> LaTeX."""
    lignes, out, i = md.split("\n"), [], 0
    while i < len(lignes):
        l = lignes[i]
        if not l.strip():
            i += 1
            continue
        if l.strip().startswith("$$"):
            contenu = l.strip()[2:]
            if contenu.endswith("$$") and len(contenu) >= 2:
                out.append(r"\[" + contenu[:-2] + r"\]")
                i += 1
                continue
            corps = [contenu]
            i += 1
            while i < len(lignes) and not lignes[i].strip().endswith("$$"):
                corps.append(lignes[i]); i += 1
            if i < len(lignes):
                corps.append(lignes[i].strip()[:-2]); i += 1
            out.append(r"\[" + "\n".join(corps) + r"\]")
            continue
        m = re.match(r"#{1,6} (.*)", l)
        if m:
            out.append(r"\par\smallskip\noindent\textbf{" + enligne(m.group(1)) + r"}\par")
            i += 1
            continue
        if l.startswith("|"):
            rangs = []
            while i < len(lignes) and lignes[i].startswith("|"):
                if not re.match(r"^\|[-| :]+\|$", lignes[i].strip()):
                    rangs.append([c.strip() for c in re.split(r"(?<!\\)\|", lignes[i].strip().strip("|"))])
                i += 1
            n = max(len(r) for r in rangs)
            col = r">{\centering\arraybackslash}X" if n > 3 else r">{\raggedright\arraybackslash}X"
            lig = [" & ".join((r"\textbf{" + enligne(c) + "}") if k == 0 else enligne(c) for c in r + [""] * (n - len(r))) + r" \\ \hline" for k, r in enumerate(rangs)]
            taille = r"\scriptsize" if n > 4 else r"\footnotesize"
            out.append("{" + taille + r"\setlength{\tabcolsep}{2pt}\noindent\begin{tabularx}{\linewidth}{|" + "|".join([col] * n) + r"|}\hline " + "\n".join(lig) + r"\end{tabularx}}")
            continue
        if l.startswith(">"):
            bloc = []
            while i < len(lignes) and lignes[i].startswith(">"):
                bloc.append(re.sub(r"^> ?", "", lignes[i])); i += 1
            bloc = [b for b in bloc if not re.match(r"\[!\w+\]", b)]
            out.append(r"\begin{quote}\small " + blocs("\n".join(bloc)) + r"\end{quote}")
            continue
        if re.match(r"\s*([-*]|\d+\.) ", l):
            pile = []
            while i < len(lignes) and re.match(r"\s*([-*]|\d+\.) ", lignes[i]):
                prof = len(re.match(r"(\t*)", lignes[i]).group(1))
                env = "enumerate" if re.match(r"\s*\d+\.", lignes[i]) else "itemize"
                while len(pile) < prof + 1:
                    pile.append(env); out.append(r"\begin{" + env + "}")
                while len(pile) > prof + 1:
                    out.append(r"\end{" + pile.pop() + "}")
                out.append(r"\item " + enligne(re.sub(r"^\s*([-*]|\d+\.) ", "", lignes[i])))
                i += 1
            while pile:
                out.append(r"\end{" + pile.pop() + "}")
            continue
        para = []
        while i < len(lignes) and lignes[i].strip() and not re.match(r"(#{1,6} |\||>|\s*([-*]|\d+\.) |\s*\$\$)", lignes[i]):
            para.append(enligne(lignes[i])); i += 1
        out.append(" ".join(para) + r"\par")
    return "\n".join(out)


def lire(rel):
    t = open(os.path.join(V, rel), encoding="utf-8").read()
    t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
    return re.sub(r"^# .*\n", "", t, count=1, flags=re.M)


def sections(md):
    res, cle = {}, None
    for l in md.split("\n"):
        m = re.match(r"## (.*)", l)
        if m:
            cle = m.group(1).strip(); res[cle] = []
        elif cle:
            res[cle].append(l)
    return {k: "\n".join(v).strip() for k, v in res.items()}


def utile(t):
    return bool(re.sub(r"^\*.*\*$", "", t, flags=re.M).strip())


def exercices(banque):
    """Découpe la banque en (titre, énoncé, mécanisme, corrigé)."""
    res = []
    for bloc in re.split(r"^### ", banque, flags=re.M)[1:]:
        titre, _, reste = bloc.partition("\n")
        titre = re.sub(r"^\d+\.\s*", "", titre.strip())
        reste = reste.split("- Exercices de référence")[0]
        enonce = reste.split("\n>")[0] if not reste.lstrip().startswith(">") else ""
        enonce = re.sub(r"^\s*\*\*Énoncé\.\*\*\s*", "", enonce.strip())
        meca, corr, courant = [], [], None
        for l in reste.split("\n"):
            if l.startswith(">"):
                c = re.sub(r"^> ?", "", l)
                if re.match(r"\[!tip\]", c):
                    courant = meca; continue
                if re.match(r"\[!check\]", c):
                    courant = corr; continue
                if courant is not None:
                    courant.append(c)
            else:
                courant = None
        res.append((titre, enonce, "\n".join(meca).strip(), "\n".join(corr).strip()))
    return res


corps = [r"""\begin{center}{\LARGE\bfseries CAPES maths 2027}\\[2mm]{\large Écrit 1 et écrit 2}\\[1mm]Luca Silva\end{center}
\section*{Mode d'emploi}
Tout le programme de l'écrit 1, dans l'ordre de travail, plus le thème 16 pour l'écrit 2.
Pour chaque chapitre : tes notes de cours, puis les \textbf{exercices}. Lis un énoncé, refais-le de tête,
puis vérifie avec les \textbf{corrigés}, placés sur la page suivante.
Les cours en PDF (Exo7, Lesbre, Chenavier) s'ouvrent à part.
\tableofcontents"""]

corps.append(r"\section{Méthode de travail}" + blocs(lire("04 - Méthode de travail.md")))

erreurs = []
for fiche in sorted(os.listdir(os.path.join(V, T))):
    theme = fiche[:-3]
    s = sections(lire(f"{T}/{fiche}"))
    corps.append(r"\section{" + texte(theme) + "}")
    corps.append(r"\subsection*{Programme officiel}" + blocs(s.get("Programme officiel (session 2027)", "")))
    corps.append(r"\subsection*{Où lire}" + blocs(s.get("Où lire", "")))
    dossier = os.path.join(V, N, theme)
    for chap in sorted(os.listdir(dossier)) if os.path.isdir(dossier) else []:
        cs = sections(lire(f"{N}/{theme}/{chap}"))
        corps.append(r"\subsection{" + texte(chap[:-3]) + "}")
        for titre in ["Définitions", "Théorèmes et propriétés", "Méthodes", "Exemples et contre-exemples"]:
            if utile(cs.get(titre, "")):
                corps.append(r"\subsubsection*{" + titre + "}" + blocs(cs[titre]))
        ex = exercices(cs.get("Banque d'exercices-types", ""))
        if any(e[1] for e in ex):
            corps.append(r"\subsubsection*{Exercices}")
            for k, (t, en, me, co) in enumerate(ex, 1):
                corps.append(r"\par\medskip\noindent\textbf{" + f"{k}. " + enligne(t) + r"}\par " + (blocs(en) if en else r"\emph{Énoncé à écrire.}\par"))
            corps.append(r"\clearpage\subsubsection*{Corrigés}")
            for k, (t, en, me, co) in enumerate(ex, 1):
                corps.append(r"\par\medskip\noindent\textbf{" + f"{k}. " + enligne(t) + r"}\par\noindent\emph{Mécanisme.} " + blocs(me) + "\n" + blocs(co))
        elif ex:
            corps.append(r"\subsubsection*{Exercices-types (à refaire de tête)}\begin{enumerate}" + "".join(r"\item " + enligne(t) for t, *_ in ex) + r"\end{enumerate}")
            corps.append(r"\subsubsection*{Mécanismes}\begin{enumerate}" + "".join(r"\item \textbf{" + enligne(t) + "} : " + enligne(me.replace("\n", " ")) for t, _, me, _ in ex) + r"\end{enumerate}")
        if utile(cs.get("Erreurs à ne plus faire", "")):
            erreurs.append(r"\subsection*{" + texte(chap[:-3]) + "}" + blocs(cs["Erreurs à ne plus faire"]))

corps.append(r"\section{Erreurs à ne plus faire}" + ("".join(erreurs) or "Rien pour l'instant : remplis la section « Erreurs à ne plus faire » de tes notes de chapitre, puis relance le script.\\par"))

doc = r"""\documentclass[10pt]{article}
\usepackage[paperwidth=90mm,paperheight=122mm,left=4mm,right=4mm,top=4mm,bottom=7mm,footskip=4mm]{geometry}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}\usepackage{lmodern}
\usepackage[french]{babel}
\usepackage{amsmath,amssymb}
\usepackage{enumitem}\setlist{leftmargin=*,itemsep=1pt,topsep=2pt,parsep=0pt}
\usepackage{tabularx,array}
\usepackage[hidelinks]{hyperref}
\setlength{\parindent}{0pt}\setlength{\parskip}{3pt}
\setcounter{secnumdepth}{0}
\emergencystretch=3em
\makeatletter
\renewcommand\section{\@startsection{section}{1}{\z@}{-2ex plus -1ex}{1ex}{\clearpage\large\bfseries}}
\renewcommand\subsection{\@startsection{subsection}{2}{\z@}{-1.5ex plus -.5ex}{.6ex}{\normalsize\bfseries}}
\renewcommand\subsubsection{\@startsection{subsubsection}{3}{\z@}{-1ex plus -.3ex}{.4ex}{\normalsize\itshape}}
\makeatother
\begin{document}
""" + "\n\n".join(corps) + r"""
\end{document}
"""

if inconnus:
    print("Caractères non convertis :", " ".join(f"U+{ord(c):04X}" for c in sorted(inconnus)))
os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    src = os.path.join(tmp, "capes.tex")
    open(src, "w", encoding="utf-8").write(doc)
    for passe in (1, 2):                                   # deux passes pour la table des matières
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "capes.tex"],
                           cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            shutil.copy(src, os.path.join(os.path.dirname(SORTIE), "_echec.tex"))
            sys.exit("Échec de pdflatex :\n" + r.stdout[-3000:])
    shutil.copy(os.path.join(tmp, "capes.pdf"), SORTIE)
print("PDF écrit :", SORTIE, f"({os.path.getsize(SORTIE) // 1024} Ko)")
