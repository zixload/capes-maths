FICHIER = "TD 33 - Groupe symétrique et actions de groupes.md"
PRINCIPAL = "ch33_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Action de groupe (M. Emsalem, P. Dèbes) ; CAPES 2012 et 2017"
---

# TD 33 — Groupe symétrique et actions de groupes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/06 - Groupes|Thème 6 — Groupes]] · même thème : TD 6 · en partie : TD 34.

**Cours** : [[15 - Notes de cours/06 - Groupes/04 - Groupe symétrique|Groupe symétrique]] · [[15 - Notes de cours/06 - Groupes/05 - Actions de groupes et groupes d'isométries|Actions de groupes et groupes d'isométries]] · fiche Exo7 « Action de groupe » (dossier 30 - Cours gratuits, n° 06).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Groupe symétrique** $S_n$ : les bijections de $\{1, \dots, n\}$, de cardinal $n!$.
> - Toute permutation se décompose en produit de **cycles à supports disjoints**, qui commutent ; la décomposition est unique à l'ordre près. L'**ordre** d'une permutation est le PPCM des longueurs de ses cycles.
> - **Conjugaison** : $\tau(a_1\,a_2\,\cdots\,a_r)\tau^{-1} = (\tau(a_1)\,\tau(a_2)\,\cdots\,\tau(a_r))$. Deux permutations sont conjuguées si et seulement si elles ont le même **type** (la liste des longueurs de leurs cycles).
> - Les transpositions engendrent $S_n$ ; on peut se limiter aux $(k\ k{+}1)$, ou à $(1\,2)$ et $(1\,2\,\cdots\,n)$.
>
> **Signature** : l'unique morphisme $\varepsilon : S_n \to \{-1, 1\}$ qui vaut $-1$ sur les transpositions ($n \geqslant 2$).
> - $\varepsilon(\sigma) = (-1)^{I(\sigma)}$, où $I(\sigma)$ est le nombre d'inversions (couples $i < j$ avec $\sigma(i) > \sigma(j)$).
> - Un $r$-cycle a pour signature $(-1)^{r-1}$ ; plus généralement $\varepsilon(\sigma) = (-1)^{n - m}$, où $m$ est le nombre de cycles de $\sigma$, points fixes compris.
> - $A_n = \operatorname{Ker}\varepsilon$ est le **groupe alterné**, de cardinal $\frac{n!}{2}$ pour $n \geqslant 2$.
>
> **Actions de groupes** : une action de $G$ sur $X$ est une application $(g, x) \mapsto g\cdot x$ telle que $e\cdot x = x$ et $g\cdot(h\cdot x) = (gh)\cdot x$. Cela revient à un morphisme $G \to S(X)$.
> - **Orbite** $G\cdot x = \{g\cdot x,\ g \in G\}$ ; les orbites forment une **partition** de $X$. **Stabilisateur** $G_x = \{g \in G,\ g\cdot x = x\}$, sous-groupe de $G$.
> - **Relation orbite-stabilisateur** ($G$ fini) : $\operatorname{card}(G\cdot x) \times \operatorname{card}(G_x) = \operatorname{card}G$. En particulier, le cardinal d'une orbite divise $\operatorname{card}G$.
> - **Formule de Burnside** ($G$ et $X$ finis) : le nombre d'orbites est $\frac{1}{\operatorname{card}G}\sum_{g \in G}\operatorname{card}\operatorname{Fix}(g)$.
>
> **Groupe d'une figure** : pour $F$ une partie du plan ou de l'espace, $G(F) = \{f \in \mathrm{Is},\ f(F) = F\}$ est un sous-groupe des isométries. Celui d'un polygone régulier à $n$ côtés est le **groupe diédral** $D_n$, d'ordre $2n$ : $n$ rotations et $n$ réflexions.
"""

GROUPES = []
