FICHIER = "TD 13 - Déterminants.md"
PRINCIPAL = "ch13_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 13"
---

# TD 13 — Déterminants

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/02 - Matrices et déterminants|Thème 2 — Matrices et déterminants]] · même thème : TD 8, TD 12 · en partie : TD 31.

**Cours** : [[15 - Notes de cours/02 - Matrices et déterminants/04 - Déterminants|Déterminants]] · livre Exo7 Algèbre, chapitre 13.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Petites tailles** : $\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$. En taille 3, **règle de Sarrus** : on ajoute les trois produits « descendants » (parallèles à la diagonale) et on retranche les trois produits « montants ». Elle ne marche **qu'en taille 3**.
> - $|\det(u, v)|$ est l'aire du parallélogramme construit sur $u, v \in \mathbb{R}^2$ ; $|\det(u, v, w)|$ est le volume du parallélépipède construit sur $u, v, w \in \mathbb{R}^3$.
>
> **Définition** : $\det$ est l'unique application de $\mathcal{M}_n(\mathbb{K})$ dans $\mathbb{K}$ linéaire par rapport à chaque colonne, qui change de signe quand on échange deux colonnes, et telle que $\det I_n = 1$.
>
> **Opérations élémentaires** (sur les colonnes, et aussi sur les lignes) :
> - $C_i \leftarrow \lambda C_i$ multiplie le déterminant par $\lambda$ ; donc $\det(\lambda A) = \lambda^n \det A$ ;
> - $C_i \leftarrow C_i + \lambda C_j$ ($j \neq i$) ne le change pas ;
> - $C_i \leftrightarrow C_j$ le change en son opposé.
> - Si les colonnes (ou les lignes) sont liées, en particulier si deux sont égales ou si l'une est nulle, $\det A = 0$.
> - Le déterminant d'une matrice **triangulaire** est le produit des coefficients diagonaux.
>
> **Propriétés** : $\det(AB) = \det A \det B$ ; $\det({}^tA) = \det A$ ; $A$ est inversible $\iff$ $\det A \neq 0$, et alors $\det(A^{-1}) = \frac{1}{\det A}$. Deux matrices semblables ont même déterminant : c'est le **déterminant de l'endomorphisme**.
>
> **Développement** suivant la ligne $i$ : $\det A = \sum_{j=1}^{n} a_{ij}C_{ij}$, où le **cofacteur** $C_{ij} = (-1)^{i+j}\det A_{ij}$ et $A_{ij}$ est la matrice extraite en supprimant la ligne $i$ et la colonne $j$ (signes en damier, $+$ en haut à gauche). De même suivant une colonne. On développe suivant une ligne ou une colonne **riche en zéros**, après en avoir fabriqué par opérations élémentaires.
>
> **Comatrice** : $A \times {}^t\operatorname{Com}(A) = {}^t\operatorname{Com}(A) \times A = (\det A)I_n$, donc $A^{-1} = \frac{1}{\det A}\,{}^t\operatorname{Com}(A)$ si $\det A \neq 0$.
>
> **Applications** :
> - **Cramer** : si $\det A \neq 0$, l'unique solution de $AX = B$ est donnée par $x_j = \frac{\det A_j}{\det A}$, où $A_j$ est $A$ dont la $j$-ième colonne est remplacée par $B$.
> - $n$ vecteurs de $\mathbb{K}^n$ forment une base $\iff$ le déterminant de leurs coordonnées est non nul.
> - Le rang d'une matrice est la taille maximale d'une matrice carrée extraite de déterminant non nul (un **mineur** non nul).
"""

GROUPES = []
