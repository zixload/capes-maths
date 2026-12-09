FICHIER = "TD 26 - Probabilités sur un univers fini.md"
PRINCIPAL = "ch26_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiches de probabilités (M. Quinio)"
---

# TD 26 — Probabilités sur un univers fini

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/15 - Probabilités|Thème 15 — Probabilités]] · même thème : TD 27, TD 28.

**Cours** : [[15 - Notes de cours/15 - Probabilités/01 - Espaces probabilisés finis|Espaces probabilisés finis]] · [[15 - Notes de cours/15 - Probabilités/02 - Conditionnement et indépendance|Conditionnement et indépendance]] · fiches Exo7 « Probabilité et dénombrement ; indépendance » et « Probabilité conditionnelle » (dossier 30 - Cours gratuits, n° 18 et 19).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Espace probabilisé fini** $(\Omega, P)$ : $P$ est définie sur les parties de $\Omega$, à valeurs dans $[0, 1]$, avec $P(\Omega) = 1$ et $P(A \cup B) = P(A) + P(B)$ si $A \cap B = \varnothing$. Elle est déterminée par les $P(\{\omega\})$, positifs et de somme $1$.
> - $P(\bar A) = 1 - P(A)$, $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, et $A \subset B \Rightarrow P(A) \leqslant P(B)$.
> - **Équiprobabilité** : $P(A) = \frac{\operatorname{Card} A}{\operatorname{Card}\Omega}$. Bien préciser l'univers choisi (listes ou parties, ordonné ou non).
>
> **Probabilité conditionnelle** : si $P(B) > 0$, $P_B(A) = P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, et $P_B$ est une probabilité.
> - **Formule des probabilités composées** : $P(A_1 \cap \cdots \cap A_n) = P(A_1)P_{A_1}(A_2)\cdots P_{A_1 \cap \cdots \cap A_{n-1}}(A_n)$.
> - **Formule des probabilités totales** : si $(B_1, \ldots, B_n)$ est un système complet d'événements (partition de $\Omega$) de probabilités non nulles, $P(A) = \sum_{i=1}^nP(B_i)P_{B_i}(A)$.
> - **Formule de Bayes** : $P_A(B_j) = \frac{P(B_j)P_{B_j}(A)}{\sum_iP(B_i)P_{B_i}(A)}$.
>
> **Indépendance** : $A$ et $B$ sont indépendants si $P(A \cap B) = P(A)P(B)$. Des événements $A_1, \ldots, A_n$ sont **mutuellement** indépendants si $P\big(\bigcap_{i \in I}A_i\big) = \prod_{i \in I}P(A_i)$ pour toute partie $I$ ; c'est plus fort que l'indépendance deux à deux. Si $A$ et $B$ sont indépendants, $\bar A$ et $B$ le sont aussi.
>
> **Méthode** : nommer les événements, traduire l'énoncé en probabilités (souvent conditionnelles), faire un arbre, puis appliquer probabilités totales ou Bayes.
"""

GROUPES = []
