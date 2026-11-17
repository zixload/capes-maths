---
titre: Système homogène avec une solution non nulle
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 11
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 2, n° 4.*

Montrer que si un système linéaire homogène a une solution $(x_1, \dots, x_p) \neq (0, \dots, 0)$, alors il admet une infinité de solutions.

## Corrigé
Notons le système homogène $a_{i1} x_1 + \dots + a_{ip} x_p = 0$ pour $i = 1, \dots, n$, et soit $(s_1, \dots, s_p) \neq (0, \dots, 0)$ une solution.

**Tous les multiples sont solutions.** Soit $\lambda \in \mathbb{R}$. Pour tout $i$,
$$a_{i1}(\lambda s_1) + \dots + a_{ip}(\lambda s_p) = \lambda\,(a_{i1} s_1 + \dots + a_{ip} s_p) = \lambda \times 0 = 0,$$
donc $(\lambda s_1, \dots, \lambda s_p)$ est solution.

**Ils sont deux à deux distincts.** Comme la solution n'est pas nulle, il existe $k$ tel que $s_k \neq 0$. Si $\lambda \neq \mu$, alors $\lambda s_k \neq \mu s_k$ (car $(\lambda - \mu) s_k \neq 0$), donc $(\lambda s_1, \dots, \lambda s_p) \neq (\mu s_1, \dots, \mu s_p)$.

On obtient ainsi une solution différente pour chaque réel $\lambda$ : il y en a une infinité.

(Variante : $(0, \dots, 0)$ et $(s_1, \dots, s_p)$ sont deux solutions distinctes, donc par le théorème 1 il y en a une infinité. La preuve directe ci-dessus est plus instructive.)

## À surveiller
- Le cœur de la preuve est la mise en facteur $\lambda(a_{i1} s_1 + \dots) = \lambda \times 0$ : l'écrire pour une équation $i$ quelconque, pas sur un exemple.
- Ne pas oublier de montrer que les solutions obtenues sont **différentes** : c'est là que sert l'hypothèse « non nulle ». C'est l'injectivité de $\lambda \mapsto \lambda s$, vue au chapitre 2.
