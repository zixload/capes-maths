---
titre: Système avec paramètre $t$ (second membre $t^2$, $t$)
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 3
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 1, n° 2.*

Résoudre, suivant la valeur du paramètre $t \in \mathbb{R}$ :
$$\begin{cases} 2x - y = t^2 \\ 4x - 3y = t \end{cases}$$

## Corrigé
Le déterminant du système est
$$\begin{vmatrix} 2 & -1 \\ 4 & -3 \end{vmatrix} = 2 \times (-3) - (-1) \times 4 = -6 + 4 = -2.$$
Il ne dépend pas de $t$ et n'est jamais nul : pour **tout** $t$, le système a une unique solution. Par Cramer :
$$x = \frac{\begin{vmatrix} t^2 & -1 \\ t & -3 \end{vmatrix}}{-2} = \frac{-3t^2 + t}{-2} = \frac{3t^2 - t}{2}, \qquad y = \frac{\begin{vmatrix} 2 & t^2 \\ 4 & t \end{vmatrix}}{-2} = \frac{2t - 4t^2}{-2} = 2t^2 - t.$$

**Vérification** : $2 \cdot \frac{3t^2 - t}{2} - (2t^2 - t) = t^2$ et $4 \cdot \frac{3t^2 - t}{2} - 3(2t^2 - t) = t$.

Pour tout $t \in \mathbb{R}$, l'ensemble des solutions est $\left\{\left(\frac{3t^2 - t}{2},\ 2t^2 - t\right)\right\}$.

## À surveiller
- Le paramètre est dans le **second membre** seulement : le déterminant ne dépend pas de $t$, donc pas de discussion de cas.
- Le déterminant est négatif : attention aux signes en divisant par $-2$.
