---
titre: Produits avec la transposée et trace de A·Aᵀ
chapitre: 8 · Matrices (mini-exercices)
ordre: 18
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 6, n° 3 et 4.*

1. Soit $A = \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix}$. Calculer $A^T A$, puis $A A^T$.
2. Soit $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Calculer $\operatorname{tr}(A A^T)$.

## Corrigé
**1.** $A$ est $n \times 1$, $A^T = (x_1\ x_2\ \cdots\ x_n)$ est $1 \times n$.
- $A^T A$ est $1 \times 1$ : $A^T A = \left(x_1^2 + x_2^2 + \cdots + x_n^2\right)$. C'est le produit scalaire de $A$ avec lui-même (carré de la longueur du vecteur).
- $A A^T$ est $n \times n$, de coefficient $(i, j)$ égal à $x_i x_j$ :
$$A A^T = \begin{pmatrix} x_1^2 & x_1x_2 & \cdots & x_1x_n \\ x_2x_1 & x_2^2 & \cdots & x_2x_n \\ \vdots & & \ddots & \vdots \\ x_nx_1 & x_nx_2 & \cdots & x_n^2 \end{pmatrix}.$$
Elle est symétrique, comme le dit l'exemple 22 du cours.

**2.** $A^T = \begin{pmatrix} a & c \\ b & d \end{pmatrix}$ et $A A^T = \begin{pmatrix} a^2 + b^2 & ac + bd \\ ca + db & c^2 + d^2 \end{pmatrix}$, donc
$$\operatorname{tr}(A A^T) = a^2 + b^2 + c^2 + d^2,$$
la somme des carrés de tous les coefficients. En particulier $\operatorname{tr}(AA^T) = 0 \iff A = 0$ (sur $\mathbb{R}$).

## À surveiller
- Regarder les tailles d'abord : $A^TA$ et $AA^T$ n'ont pas du tout la même taille.
- La trace ne demande que les coefficients **diagonaux** : inutile de calculer le reste pour la question 2.
