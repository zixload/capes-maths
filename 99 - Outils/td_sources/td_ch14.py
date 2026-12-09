FICHIER = "TD 14 - Les nombres réels.md"
PRINCIPAL = "ch14_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 1"
---

# TD 14 — Les nombres réels

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/09 - Nombres réels et suites réelles|Thème 9 — Nombres réels et suites réelles]] · même thème : TD 15, TD 23.

**Cours** : [[15 - Notes de cours/09 - Nombres réels et suites réelles/01 - Construction de N, Z et Q|Construction de N, Z et Q]] · [[15 - Notes de cours/09 - Nombres réels et suites réelles/02 - Axiomatique de R et borne supérieure|Axiomatique de R et borne supérieure]] · livre Exo7 Analyse, chapitre 1.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Rationnels** : $\mathbb{Q} = \big\{\frac{p}{q} \mid p \in \mathbb{Z}, q \in \mathbb{N}^*\big\}$ ; tout rationnel s'écrit sous forme **irréductible** ($p$ et $q$ premiers entre eux). Un réel est rationnel si et seulement si son développement décimal est **périodique** à partir d'un certain rang. $\sqrt2 \notin \mathbb{Q}$.
> - $\mathbb{Q}$ est stable par $+$, $\times$ et inverse (d'un non nul). Si $r \in \mathbb{Q}$ et $x \notin \mathbb{Q}$, alors $r + x \notin \mathbb{Q}$, et $rx \notin \mathbb{Q}$ si $r \neq 0$. En revanche, la somme ou le produit de deux irrationnels peut être rationnel.
>
> **Ordre et valeur absolue** : $\leqslant$ est une relation d'ordre **totale** sur $\mathbb{R}$, compatible avec $+$, et avec $\times$ par un réel positif.
> - $|x| = \max(x, -x)$, $\sqrt{x^2} = |x|$, $|xy| = |x||y|$.
> - **Inégalités triangulaires** : $|x + y| \leqslant |x| + |y|$ et $\big||x| - |y|\big| \leqslant |x - y|$.
> - $|x - a| < r \iff a - r < x < a + r$ : $|x - y|$ est la distance de $x$ à $y$.
>
> **Archimède** : pour tout réel $x$, il existe un entier $n > x$.
> - **Partie entière** : $E(x)$ est l'unique entier tel que $E(x) \leqslant x < E(x) + 1$ ; de façon équivalente, $x - 1 < E(x) \leqslant x$.
>
> **Densité** : un **intervalle** est une partie $I$ de $\mathbb{R}$ telle que $a, b \in I$ et $a \leqslant x \leqslant b$ entraînent $x \in I$. Une partie $A$ est **dense** dans $\mathbb{R}$ si tout intervalle ouvert non vide $]a, b[$ contient un élément de $A$. $\mathbb{Q}$ et $\mathbb{R} \setminus \mathbb{Q}$ sont denses dans $\mathbb{R}$ : pour $q > \frac{1}{b - a}$, le rationnel $\frac{E(aq) + 1}{q}$ est dans $]a, b[$.
>
> **Borne supérieure** : $M$ est un **majorant** de $A$ si $x \leqslant M$ pour tout $x \in A$ ; le **plus grand élément** $\max A$ est un majorant qui appartient à $A$ (il n'existe pas toujours). La **borne supérieure** $\sup A$ est le plus petit des majorants.
> - **Théorème** : toute partie de $\mathbb{R}$ **non vide et majorée** admet une borne supérieure (c'est faux dans $\mathbb{Q}$).
> - **Caractérisation** : $\alpha = \sup A$ si et seulement si (i) $\alpha$ majore $A$ et (ii) pour tout $y < \alpha$, il existe $x \in A$ tel que $x > y$ ; en pratique : pour tout $\varepsilon > 0$, il existe $x \in A$ tel que $x > \alpha - \varepsilon$.
> - Si $A$ a un plus grand élément, alors $\sup A = \max A$. Mêmes définitions pour minorant, $\min A$ et $\inf A$.
"""

GROUPES = []
