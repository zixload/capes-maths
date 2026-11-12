---
titre: Discuter suivant $t$ : $tx - y = 1$, $x + (t-2)y = -1$
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 5
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 1, n° 3 (second système).*

Discuter et résoudre suivant la valeur du paramètre $t \in \mathbb{R}$ :
$$\begin{cases} t x - y = 1 \\ x + (t - 2) y = -1 \end{cases}$$

## Corrigé
Le déterminant vaut
$$\begin{vmatrix} t & -1 \\ 1 & t - 2 \end{vmatrix} = t(t - 2) - (-1) \times 1 = t^2 - 2t + 1 = (t - 1)^2.$$

**Premier cas : $t \neq 1$.** Unique solution :
$$x = \frac{\begin{vmatrix} 1 & -1 \\ -1 & t - 2 \end{vmatrix}}{(t-1)^2} = \frac{t - 3}{(t-1)^2}, \qquad y = \frac{\begin{vmatrix} t & 1 \\ 1 & -1 \end{vmatrix}}{(t-1)^2} = \frac{-t - 1}{(t-1)^2}.$$
Vérification de la première équation : $\dfrac{t(t - 3) + (t + 1)}{(t-1)^2} = \dfrac{t^2 - 2t + 1}{(t-1)^2} = 1$.

L'ensemble des solutions est $\left\{\left(\frac{t-3}{(t-1)^2}, -\frac{t+1}{(t-1)^2}\right)\right\}$.

**Second cas : $t = 1$.** Le système devient $x - y = 1$ et $x - y = -1$ : incompatible. L'ensemble des solutions est $\varnothing$.

## À surveiller
- Reconnaître l'identité remarquable $t^2 - 2t + 1 = (t - 1)^2$ : une seule valeur interdite.
- Le signe dans le déterminant : $-(-1) \times 1 = +1$.
