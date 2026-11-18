---
titre: Carrés et produits de deux matrices 3 × 3
chapitre: 8 · Matrices (mini-exercices)
ordre: 4
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 2, n° 2.*

Soient $A = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & 2 \end{pmatrix}$ et $B = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 2 \\ 1 & -1 & 0 \end{pmatrix}$. Calculer $A^2$, $B^2$, $AB$ et $BA$.

## Corrigé
$$A^2 = \begin{pmatrix} 1 & 1 & 2 \\ 0 & 1 & 0 \\ 2 & 3 & 5 \end{pmatrix},\qquad B^2 = \begin{pmatrix} 1 & 0 & 0 \\ 2 & -2 & 0 \\ 1 & 0 & -2 \end{pmatrix},$$
$$AB = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 0 & 2 \\ 3 & -2 & 2 \end{pmatrix},\qquad BA = \begin{pmatrix} 0 & 0 & 1 \\ 2 & 2 & 4 \\ 0 & -1 & 1 \end{pmatrix}.$$

Exemple : coefficient $(3,3)$ de $A^2$ = ligne 3 de $A$ · colonne 3 de $A$ = $1 \times 1 + 1 \times 0 + 2 \times 2 = 5$.

**À retenir** : $AB \neq BA$. Le produit n'est pas commutatif, même pour deux matrices carrées de même taille.

## À surveiller
- $A^2 = A \times A$ (produit matriciel), **pas** la matrice des carrés des coefficients.
- Disposer le calcul (ligne de gauche × colonne du dessus) et écrire les produits avec leurs signes.
