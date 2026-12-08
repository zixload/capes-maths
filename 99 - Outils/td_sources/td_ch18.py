FICHIER = "TD 18 - Dérivée d'une fonction.md"
PRINCIPAL = "ch18_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 5"
---

# TD 18 — Dérivée d'une fonction

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 16, TD 17, TD 22.

**Cours** : [[15 - Notes de cours/11 - Fonctions d'une variable réelle/02 - Dérivabilité, Rolle et accroissements finis|Dérivabilité, Rolle et accroissements finis]] · livre Exo7 Analyse, chapitre 5.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Dérivée** : $f$ est dérivable en $x_0$ si le taux d'accroissement $\frac{f(x) - f(x_0)}{x - x_0}$ a une limite finie $f'(x_0)$ quand $x \to x_0$. La tangente en $x_0$ a pour équation $y = f'(x_0)(x - x_0) + f(x_0)$.
> - Dérivable en $x_0$ $\Rightarrow$ continue en $x_0$ ; la réciproque est fausse ($|x|$ en $0$).
> - Dérivées à droite et à gauche : $f$ est dérivable en $x_0$ si et seulement si elles existent et sont égales.
>
> **Calculs** : $(fg)' = f'g + fg'$, $\big(\frac fg\big)' = \frac{f'g - fg'}{g^2}$, $(g \circ f)' = (g' \circ f) \times f'$, $(f^{-1})'(y) = \frac{1}{f'(f^{-1}(y))}$ si $f'(f^{-1}(y)) \neq 0$.
> - **Formule de Leibniz** : $(fg)^{(n)} = \sum_{k=0}^n \binom nk f^{(n-k)}g^{(k)}$.
> - $f$ est de **classe $\mathcal{C}^n$** si elle est $n$ fois dérivable et si $f^{(n)}$ est continue.
>
> **Extremum local** : si $f$ est dérivable en un point $c$ **intérieur** à $I$ où elle a un extremum local, alors $f'(c) = 0$. La réciproque est fausse ($x^3$ en $0$).
>
> **Théorèmes** (pour $f$ continue sur $[a, b]$ et dérivable sur $]a, b[$) :
> - **Rolle** : si $f(a) = f(b)$, il existe $c \in \, ]a, b[$ tel que $f'(c) = 0$.
> - **Accroissements finis** (TAF) : il existe $c \in \, ]a, b[$ tel que $f(b) - f(a) = f'(c)(b - a)$.
> - **Inégalité des accroissements finis** : si $|f'| \leqslant M$ sur $]a, b[$, alors $|f(b) - f(a)| \leqslant M|b - a|$.
> - **Monotonie** : sur un intervalle, $f' \geqslant 0 \iff f$ croissante ; $f' > 0 \Rightarrow f$ strictement croissante ; $f' = 0 \iff f$ constante.
> - **Règle de L'Hospital** : si $f(x_0) = g(x_0) = 0$, $g'$ ne s'annule pas près de $x_0$ (sauf en $x_0$) et $\frac{f'}{g'} \to \ell$ en $x_0$, alors $\frac fg \to \ell$ en $x_0$.
"""

GROUPES = []
