---
titre: Résoudre trois systèmes déjà échelonnés
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 14
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 3, n° 2.*

Résoudre les systèmes échelonnés suivants :
$$\text{(a)}\ \begin{cases} 2x_1 - x_2 + x_4 = 1 \\ x_2 + x_3 - 2x_4 = 3 \\ 2x_3 + x_4 = 4 \\ x_4 = -2 \end{cases} \qquad \text{(b)}\ \begin{cases} x_1 + x_2 + x_4 = 0 \\ x_2 + x_3 = 0 \\ 2x_3 + x_4 = 0 \end{cases} \qquad \text{(c)}\ \begin{cases} x_1 + 2x_2 + x_4 = 0 \\ 2x_3 - 3x_4 = 0 \end{cases}$$

## Corrigé
**(a)** 4 pivots pour 4 inconnues : solution unique. On remonte :
$x_4 = -2$ ; $2x_3 = 4 - x_4 = 6$ donc $x_3 = 3$ ; $x_2 = 3 - x_3 + 2x_4 = 3 - 3 - 4 = -4$ ; $2x_1 = 1 + x_2 - x_4 = 1 - 4 + 2 = -1$ donc $x_1 = -\frac{1}{2}$.
$$\mathcal{S} = \left\{\left(-\tfrac{1}{2},\ -4,\ 3,\ -2\right)\right\}.$$
Vérification de $L_1$ : $-1 + 4 - 2 = 1$ ✓.

**(b)** Homogène, 3 équations pour 4 inconnues : une infinité de solutions (théorème 2). Pivots $x_1, x_2, x_3$ ; variable libre $x_4$.
$x_3 = -\frac{x_4}{2}$ ; $x_2 = -x_3 = \frac{x_4}{2}$ ; $x_1 = -x_2 - x_4 = -\frac{3x_4}{2}$.
$$\mathcal{S} = \left\{\left(-\tfrac{3}{2}x_4,\ \tfrac{1}{2}x_4,\ -\tfrac{1}{2}x_4,\ x_4\right) \mid x_4 \in \mathbb{R}\right\}.$$
En posant $x_4 = 2t$, on peut écrire plus joliment $\mathcal{S} = \{(-3t,\ t,\ -t,\ 2t) \mid t \in \mathbb{R}\}$. Vérification avec $t = 1$ : $-3 + 1 + 2 = 0$ ✓, $1 - 1 = 0$ ✓, $-2 + 2 = 0$ ✓.

**(c)** Pivots $x_1$ (colonne 1) et $x_3$ (colonne 3) ; variables libres $x_2$ et $x_4$.
$x_3 = \frac{3}{2}x_4$ ; $x_1 = -2x_2 - x_4$.
$$\mathcal{S} = \left\{\left(-2x_2 - x_4,\ x_2,\ \tfrac{3}{2}x_4,\ x_4\right) \mid x_2, x_4 \in \mathbb{R}\right\}.$$
**Deux** paramètres. Vérification avec $x_2 = 0$, $x_4 = 2$ : $(-2, 0, 3, 2)$ donne $-2 + 2 = 0$ ✓ et $6 - 6 = 0$ ✓.

## À surveiller
- Les variables libres sont celles dont la colonne **n'a pas de pivot**, pas forcément « les dernières ». En (c), c'est $x_2$ et $x_4$.
- Nombre de paramètres = nombre d'inconnues − nombre de pivots : 0 en (a), 1 en (b), 2 en (c).
- Avec deux paramètres, écrire « $\mid x_2, x_4 \in \mathbb{R}$ ».
