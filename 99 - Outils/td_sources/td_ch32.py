FICHIER = "TD 32 - Espaces euclidiens et isométries.md"
PRINCIPAL = "ch32_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Espaces euclidiens (J.-L. Rouget) ; CAPES 2012 et 2019"
---

# TD 32 — Espaces euclidiens et isométries

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/07 - Produit scalaire et espaces euclidiens|Thème 7 — Produit scalaire et espaces euclidiens]].

**Cours** : [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/01 - Produit scalaire, norme et orthogonalité|Produit scalaire, norme et orthogonalité]] · [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/02 - Bases orthonormées et projections orthogonales|Bases orthonormées et projections orthogonales]] · [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/04 - Isométries vectorielles en dimension 2 et 3|Isométries vectorielles en dimension 2 et 3]] · [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/05 - Isométries affines et similitudes du plan|Isométries affines et similitudes du plan]] · fiche Exo7 « Espaces euclidiens » (dossier 30 - Cours gratuits, n° 08).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Produit scalaire** : forme bilinéaire, symétrique, définie positive. Norme $\|x\| = \sqrt{\langle x, x\rangle}$.
> - **Cauchy-Schwarz** : $|\langle x, y\rangle| \leqslant \|x\|\|y\|$, avec égalité si et seulement si $x$ et $y$ sont colinéaires.
> - **Pythagore** : si $x \perp y$, $\|x + y\|^2 = \|x\|^2 + \|y\|^2$. **Polarisation** : $\langle x, y\rangle = \frac12\big(\|x + y\|^2 - \|x\|^2 - \|y\|^2\big)$.
>
> **Bases orthonormées et projections** (dimension finie) :
> - dans une base orthonormée $(e_i)$, $x = \sum\langle x, e_i\rangle e_i$ et $\langle x, y\rangle = \sum x_iy_i$ ; le **procédé de Gram-Schmidt** fabrique une base orthonormée à partir de n'importe quelle base ;
> - $E = F \oplus F^\perp$ ; la **projection orthogonale** sur $F$ est $p_F(x) = \sum\langle x, e_i\rangle e_i$ pour $(e_i)$ base orthonormée de $F$ ;
> - $d(x, F) = \|x - p_F(x)\| = \min_{y \in F}\|x - y\|$, et $d(x, F)^2 = \|x\|^2 - \|p_F(x)\|^2$.
>
> **Isométries vectorielles** : $u \in O(E)$ si $\|u(x)\| = \|x\|$ pour tout $x$. Cela équivaut à : $u$ conserve le produit scalaire ; $u$ envoie une base orthonormée sur une base orthonormée ; sa matrice $A$ dans une base orthonormée vérifie ${}^tAA = I_n$. Alors $\det u = \pm1$, et $SO(E)$ (déterminant $1$) est le groupe des rotations.
> - **Dimension 2** : $SO_2$ est formé des $R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ (groupe commutatif), et $O_2^-$ des réflexions $S_\theta = \begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix}$, d'axe la droite d'angle $\frac\theta2$.
> - **Dimension 3** : une rotation $u \neq \mathrm{Id}$ a pour axe $\operatorname{Ker}(u - \mathrm{Id})$, orienté par $a$ ; son angle $\theta$ vérifie $\operatorname{tr}u = 1 + 2\cos\theta$, et $\sin\theta$ a le signe de $\det(a, x, u(x))$ pour $x \perp a$ non nul.
>
> **Isométries affines du plan** : $f(M) = f(O) + \vec f(\overrightarrow{OM})$ avec $\vec f \in O(E)$. Les **déplacements** sont les translations et les rotations ; les **antidéplacements** sont les réflexions et les symétries glissées. En complexes : $z \mapsto az + b$ ou $z \mapsto a\bar z + b$, avec $|a| = 1$.
>
> **Similitudes** : mêmes formes avec $a \neq 0$ quelconque ; elles multiplient les distances par $|a|$. Une similitude directe qui n'est pas une translation a un unique point fixe, son centre, et elle est la composée d'une rotation et d'une homothétie de même centre.
"""

GROUPES = []
