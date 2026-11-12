---
titre: Un second système $2 \times 2$, trois méthodes
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 2
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 1, n° 1 (second système).*

Tracer les droites d'équations $2x - y = 4$ et $3x + 3y = -5$, puis résoudre le système
$$\begin{cases} 2x - y = 4 \\ 3x + 3y = -5 \end{cases}$$
par substitution, par la méthode de Cramer, puis avec l'inverse d'une matrice.

## Corrigé
**Les droites.** $2x - y = 4$ (pente $2$) passe par $(2, 0)$ et $(0, -4)$ ; $3x + 3y = -5$ (pente $-1$) passe par $(0, -\tfrac53)$ et $(-\tfrac53, 0)$. Pentes différentes : un seul point d'intersection.

**Substitution.** La première équation donne $y = 2x - 4$. Dans la seconde : $3x + 3(2x - 4) = -5$, soit $9x = 7$, donc $x = \dfrac79$, puis $y = \dfrac{14}{9} - 4 = -\dfrac{22}{9}$.

**Cramer.** $\begin{vmatrix} 2 & -1 \\ 3 & 3 \end{vmatrix} = 6 + 3 = 9 \neq 0$, et
$$x = \frac{\begin{vmatrix} 4 & -1 \\ -5 & 3 \end{vmatrix}}{9} = \frac{12 - 5}{9} = \frac79, \qquad y = \frac{\begin{vmatrix} 2 & 4 \\ 3 & -5 \end{vmatrix}}{9} = \frac{-10 - 12}{9} = -\frac{22}{9}.$$

**Inverse de matrice.** $A^{-1} = \dfrac19\begin{pmatrix} 3 & 1 \\ -3 & 2 \end{pmatrix}$, donc
$$X = A^{-1}\begin{pmatrix} 4 \\ -5 \end{pmatrix} = \frac19\begin{pmatrix} 12 - 5 \\ -12 - 10 \end{pmatrix} = \begin{pmatrix} 7/9 \\ -22/9 \end{pmatrix}.$$

**Vérification** : $\tfrac{14}{9} + \tfrac{22}{9} = 4$ et $\tfrac{21}{9} - \tfrac{66}{9} = -5$. L'ensemble des solutions est $\left\{\left(\tfrac79, -\tfrac{22}{9}\right)\right\}$.

## À surveiller
- Les signes dans les déterminants : $\begin{vmatrix} 2 & -1 \\ 3 & 3 \end{vmatrix} = 2 \times 3 - (-1) \times 3 = 9$, pas $3$.
- Garder les fractions exactes, ne pas passer aux décimaux.
