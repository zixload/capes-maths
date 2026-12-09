FICHIER = "TD 9 - L'espace vectoriel Rn.md"
PRINCIPAL = "ch9_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 9"
---

# TD 9 — L'espace vectoriel ℝⁿ

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 10, TD 11, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/02 - Espaces vectoriels et sous-espaces|Espaces vectoriels]] · [[15 - Notes de cours/01 - Algèbre linéaire/05 - Applications linéaires et rang|Applications linéaires]] · livre Exo7 Algèbre, chapitre 9.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Vecteurs de $\mathbb{R}^n$** : $u = (u_1, \ldots, u_n)$, écrit en colonne ; somme et produit par un réel coordonnée par coordonnée ; un vecteur colonne est une matrice $n \times 1$. Produit scalaire $\langle u \mid v\rangle = u_1v_1 + \cdots + u_nv_n = u^Tv$.
>
> **Application linéaire** $f : \mathbb{R}^p \to \mathbb{R}^n$ : il existe une matrice $A \in \mathcal{M}_{n,p}(\mathbb{R})$ telle que $f(X) = AX$ pour tout $X$. Caractérisation (théorème 4) : $f$ est linéaire $\iff$ $f(u + v) = f(u) + f(v)$ et $f(\lambda u) = \lambda f(u)$. En particulier $f(0) = 0$.
> - **Les colonnes de $A$ sont les images des vecteurs de la base canonique** : la $j$-ème colonne est $f(e_j)$.
> - Attention à la taille : $A$ a $n$ lignes (arrivée) et $p$ colonnes (départ).
>
> **Composition** : la matrice de $g \circ f$ est le produit $BA$ (matrice de $g$ fois matrice de $f$, dans cet ordre). **Bijection** : $f : \mathbb{R}^n \to \mathbb{R}^n$ est bijective $\iff$ $A$ est inversible, et la matrice de $f^{-1}$ est $A^{-1}$.
>
> **Matrices de référence** : rotation d'angle $\theta$ du plan $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ ; réflexion d'axe $(Ox)$ $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ ; projection orthogonale sur $(Ox)$ $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ ; homothétie de rapport $k$ : $kI_n$.
"""

GROUPES = []
