FICHIER = "TD 29 - Suites et séries de fonctions.md"
PRINCIPAL = "ch29_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Suites et séries de fonctions (J.-L. Rouget) ; cours de Chenavier"
---

# TD 29 — Suites et séries de fonctions

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/03 - Suites et séries de fonctions|Thème 3 — Suites et séries de fonctions]] · même thème : TD 30.

**Cours** : [[15 - Notes de cours/03 - Suites et séries de fonctions/01 - Convergence simple et uniforme|Convergence simple et uniforme]] · [[15 - Notes de cours/03 - Suites et séries de fonctions/02 - Théorèmes de régularité|Théorèmes de régularité]] · [[15 - Notes de cours/03 - Suites et séries de fonctions/03 - Séries de fonctions et convergence normale|Séries de fonctions et convergence normale]] · Chenavier (dossier 30 - Cours gratuits, n° 13) · fiche Exo7 « Suites et séries de fonctions » (n° 14).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Suites de fonctions** $f_n : I \to \mathbb{R}$.
> - **Convergence simple** vers $f$ : pour tout $x \in I$, $f_n(x) \to f(x)$.
> - **Convergence uniforme** vers $f$ sur $I$ : $\|f_n - f\|_\infty = \sup_{x \in I}|f_n(x) - f(x)| \to 0$. Elle entraîne la convergence simple.
> - **Méthodes** : pour montrer la convergence uniforme, majorer $|f_n(x) - f(x)| \leqslant \alpha_n$ avec $\alpha_n$ **indépendant de $x$** et $\alpha_n \to 0$, ou calculer le sup (étude de fonction). Pour la nier, trouver des $x_n$ tels que $|f_n(x_n) - f(x_n)|$ ne tende pas vers $0$.
>
> **Théorèmes de régularité** (« sur tout segment » suffit pour la continuité et la dérivation) :
> - **continuité** : une limite uniforme de fonctions continues est continue ;
> - **intégration** : si $f_n \to f$ uniformément sur $[a, b]$, avec les $f_n$ continues, alors $\int_a^bf_n \to \int_a^bf$ ;
> - **dérivation** : si les $f_n$ sont $C^1$, si $(f_n)$ converge simplement vers $f$ et si $(f_n')$ converge uniformément vers $g$, alors $f$ est $C^1$ et $f' = g$ ;
> - **double limite** : si $f_n \to f$ uniformément sur $I$ et si $f_n(x) \to \ell_n$ quand $x \to a$ (borne de $I$, éventuellement infinie), alors $(\ell_n)$ converge et $f(x) \to \lim\ell_n$.
>
> **Séries de fonctions** $\sum f_n$ : on applique ce qui précède à la suite des sommes partielles $S_n = \sum_{k=0}^nf_k$.
> - Convergence uniforme $\iff$ le reste $R_n = \sum_{k > n}f_k$ tend uniformément vers $0$ (après la convergence simple).
> - **Convergence normale** : $\sum\|f_n\|_\infty$ converge. Elle entraîne la convergence uniforme et la convergence absolue en tout point.
> - **Séries alternées** : si, pour chaque $x$, $(|f_n(x)|)$ décroît vers $0$ et les signes alternent, alors $|R_n(x)| \leqslant |f_{n+1}(x)|$ ; majorer ce terme uniformément donne la convergence uniforme.
> - Régularité terme à terme : continuité, intégration sur un segment ($\int\sum = \sum\int$) et dérivation (convergence uniforme de $\sum f_n'$) sous convergence uniforme.
"""

GROUPES = []
