---
titre: Discuter suivant $t$ : $(t-1)x + y = 1$, $2x + ty = -1$
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 4
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 1, n° 3 (premier système).*

Discuter et résoudre suivant la valeur du paramètre $t \in \mathbb{R}$ :
$$\begin{cases} (t - 1)x + y = 1 \\ 2x + t y = -1 \end{cases}$$

## Corrigé
Le déterminant vaut
$$\begin{vmatrix} t - 1 & 1 \\ 2 & t \end{vmatrix} = t(t - 1) - 2 = t^2 - t - 2 = (t - 2)(t + 1).$$

**Premier cas : $t \neq 2$ et $t \neq -1$.** Le déterminant est non nul, il y a une unique solution :
$$x = \frac{\begin{vmatrix} 1 & 1 \\ -1 & t \end{vmatrix}}{(t-2)(t+1)} = \frac{t + 1}{(t-2)(t+1)} = \frac{1}{t - 2}, \qquad y = \frac{\begin{vmatrix} t - 1 & 1 \\ 2 & -1 \end{vmatrix}}{(t-2)(t+1)} = \frac{-t - 1}{(t-2)(t+1)} = -\frac{1}{t - 2}.$$
L'ensemble des solutions est $\left\{\left(\frac{1}{t-2}, -\frac{1}{t-2}\right)\right\}$.

**Deuxième cas : $t = 2$.** Le système devient $x + y = 1$ et $2x + 2y = -1$, c'est-à-dire $x + y = -\tfrac12$ : les deux équations sont incompatibles. L'ensemble des solutions est $\varnothing$.

**Troisième cas : $t = -1$.** Le système devient $-2x + y = 1$ et $2x - y = -1$ : la seconde équation est la première multipliée par $-1$. Il reste une seule équation, $y = 1 + 2x$, et une infinité de solutions : $\{(x, 1 + 2x) \mid x \in \mathbb{R}\}$.

## À surveiller
- Factoriser le déterminant pour trouver les valeurs **interdites** ($t = 2$ et $t = -1$), puis traiter chacune à part : en ces valeurs, Cramer ne s'applique plus.
- On ne simplifie par $t + 1$ que parce qu'on est dans le cas $t \neq -1$.
- Dans les cas particuliers, remplacer $t$ par sa valeur dans le système de départ et conclure : aucune solution ou une infinité (avec l'ensemble écrit).
