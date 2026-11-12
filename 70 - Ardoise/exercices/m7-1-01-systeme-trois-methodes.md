---
titre: Un système $2 \times 2$ résolu de trois façons
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 1
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 1, n° 1 (premier système).*

Tracer les droites d'équations $x - 2y = -1$ et $-x + 3y = 3$, puis résoudre le système
$$\begin{cases} x - 2y = -1 \\ -x + 3y = 3 \end{cases}$$
de trois façons différentes : par substitution, par la méthode de Cramer, puis avec l'inverse d'une matrice.

## Corrigé
**Les droites.** $x - 2y = -1$ passe par $(-1, 0)$ et $(1, 1)$ ; $-x + 3y = 3$ passe par $(-3, 0)$ et $(0, 1)$. Leurs pentes ($\tfrac12$ et $\tfrac13$) sont différentes : elles se coupent en un seul point, donc le système a une unique solution.

**Substitution.** La première équation donne $x = 2y - 1$. On remplace dans la seconde : $-(2y - 1) + 3y = 3$, soit $y + 1 = 3$, donc $y = 2$, puis $x = 2 \times 2 - 1 = 3$.

**Cramer.** Le déterminant vaut $\begin{vmatrix} 1 & -2 \\ -1 & 3 \end{vmatrix} = 1 \times 3 - (-2)(-1) = 1 \neq 0$, donc il y a une unique solution :
$$x = \frac{\begin{vmatrix} -1 & -2 \\ 3 & 3 \end{vmatrix}}{1} = -3 + 6 = 3, \qquad y = \frac{\begin{vmatrix} 1 & -1 \\ -1 & 3 \end{vmatrix}}{1} = 3 - 1 = 2.$$

**Inverse de matrice.** $A = \begin{pmatrix} 1 & -2 \\ -1 & 3 \end{pmatrix}$, $\det A = 1$, donc $A^{-1} = \dfrac{1}{1}\begin{pmatrix} 3 & 2 \\ 1 & 1 \end{pmatrix}$ et
$$X = A^{-1} Y = \begin{pmatrix} 3 & 2 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} -1 \\ 3 \end{pmatrix} = \begin{pmatrix} -3 + 6 \\ -1 + 3 \end{pmatrix} = \begin{pmatrix} 3 \\ 2 \end{pmatrix}.$$

**Vérification** : $3 - 4 = -1$ et $-3 + 6 = 3$. L'ensemble des solutions est $\{(3, 2)\}$.

## À surveiller
- Cramer : au numérateur de $x$, on remplace la **première** colonne par le second membre ; pour $y$, la **seconde**. Le dénominateur est toujours le déterminant.
- Inverse d'une matrice $2 \times 2$ : on **échange** $a$ et $d$, on **change le signe** de $b$ et $c$, on divise par $ad - bc$.
- Toujours vérifier la solution dans les deux équations, et conclure par l'ensemble des solutions.
