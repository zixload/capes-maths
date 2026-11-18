---
titre: Inverse d'une matrice symétrique ou antisymétrique 2 × 2
chapitre: 8 · Matrices (mini-exercices)
ordre: 19
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 6, n° 5.*

Soit $A$ une matrice $2 \times 2$ inversible. Montrer que si $A$ est symétrique, alors $A^{-1}$ aussi. Et si $A$ est antisymétrique ?

## Corrigé
**Symétrique.** $A = \begin{pmatrix} a & b \\ b & d \end{pmatrix}$ avec $ad - b^2 \neq 0$ (inversible). Par la formule du § 4 :
$$A^{-1} = \frac{1}{ad - b^2}\begin{pmatrix} d & -b \\ -b & a \end{pmatrix},$$
qui est symétrique (les deux coefficients hors diagonale sont égaux).

*Preuve valable en toute taille* (Théorème 5, point 5) : $(A^{-1})^T = (A^T)^{-1} = A^{-1}$.

**Antisymétrique.** Les coefficients diagonaux sont nuls : $A = \begin{pmatrix} 0 & b \\ -b & 0 \end{pmatrix}$, avec $ad - bc = 0 - (b)(-b) = b^2 \neq 0$, donc $b \neq 0$. Alors
$$A^{-1} = \frac{1}{b^2}\begin{pmatrix} 0 & -b \\ b & 0 \end{pmatrix} = \begin{pmatrix} 0 & -\frac1b \\ \frac1b & 0 \end{pmatrix},$$
qui est antisymétrique. En toute taille : $(A^{-1})^T = (A^T)^{-1} = (-A)^{-1} = -A^{-1}$.

## À surveiller
- Antisymétrique $\Rightarrow$ diagonale nulle : $a_{ii} = -a_{ii}$ donne $a_{ii} = 0$. C'est ce qui fixe la forme de $A$.
- $(-A)^{-1} = -A^{-1}$ : vérifier par $(-A)(-A^{-1}) = AA^{-1} = I$.
