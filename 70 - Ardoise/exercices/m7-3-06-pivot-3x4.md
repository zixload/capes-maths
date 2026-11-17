---
titre: Pivot de Gauss sur un système 3 × 4
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 17
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 3, n° 4 (second système).*

Résoudre par la méthode du pivot de Gauss :
$$\begin{cases} 2x_1 + 4x_2 - 6x_3 - 2x_4 = 2 \\ 3x_1 + 6x_2 - 7x_3 + 4x_4 = 2 \\ 5x_1 + 10x_2 - 11x_3 + 6x_4 = 3 \end{cases}$$

## Corrigé
$L_1 \leftarrow \frac{1}{2} L_1$ : $x_1 + 2x_2 - 3x_3 - x_4 = 1$.
- $L_2 \leftarrow L_2 - 3L_1$ : $2x_3 + 7x_4 = -1$.
- $L_3 \leftarrow L_3 - 5L_1$ : $4x_3 + 11x_4 = -2$.

En éliminant $x_1$, le $x_2$ a disparu aussi : **la colonne de $x_2$ n'aura pas de pivot**. Le pivot suivant est $2x_3$ dans $L_2$.
- $L_3 \leftarrow L_3 - 2L_2$ : $-3x_4 = 0$, donc $x_4 = 0$.

On remonte : $2x_3 = -1 - 7x_4 = -1$, donc $x_3 = -\frac{1}{2}$ ; puis $x_1 = 1 - 2x_2 + 3x_3 + x_4 = -\frac{1}{2} - 2x_2$, avec $x_2$ libre.

(Forme réduite : $x_1 + 2x_2 = -\frac{1}{2}$, $x_3 = -\frac{1}{2}$, $x_4 = 0$.)
$$\mathcal{S} = \left\{\left(-\tfrac{1}{2} - 2x_2,\ x_2,\ -\tfrac{1}{2},\ 0\right) \mid x_2 \in \mathbb{R}\right\}.$$

**Vérification** avec $x_2 = 0$, soit $\left(-\frac{1}{2}, 0, -\frac{1}{2}, 0\right)$ : $-1 + 3 = 2$ ✓ ; $-\frac{3}{2} + \frac{7}{2} = 2$ ✓ ; $-\frac{5}{2} + \frac{11}{2} = 3$ ✓.

## À surveiller
- Quand une colonne se vide sous le pivot précédent, on **saute** à la colonne suivante : le pivot n'est pas toujours sur la diagonale. L'inconnue sautée devient libre.
- Ici $x_4 = 0$ n'est pas une variable libre : elle a un pivot (dans $L_3$). Libre = colonne sans pivot.
- $L_3 - 5L_1$ : $-11 - 5 \times (-3) = 4$ et $6 - 5 \times (-1) = 11$. Les signes, encore.
