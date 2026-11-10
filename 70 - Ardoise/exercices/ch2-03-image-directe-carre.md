---
titre: Images directes par $x \mapsto x^2$
chapitre: 2 · Ensembles et applications
ordre: 3
---
## Énoncé
Soit $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = x^2$.

1. Déterminer $f([1, 3])$.
2. Déterminer $f([-2, 1])$. Attention au piège.

Justifier chaque réponse.

## Corrigé
Rappel : $f(A) = \{f(x) \mid x \in A\}$, l'ensemble des valeurs prises par $f$ quand $x$ parcourt $A$.

1. La fonction carré est croissante sur $[0, +\infty[$, qui contient $[1, 3]$. Pour $x \in [1, 3]$ : $1 \leq x \leq 3$ donne $1 \leq x^2 \leq 9$, donc $f([1, 3]) \subset [1, 9]$. Réciproquement, tout $y \in [1, 9]$ s'écrit $y = (\sqrt{y})^2$ avec $\sqrt{y} \in [1, 3]$, donc $y \in f([1, 3])$.
   Ainsi $f([1, 3]) = [1, 9]$.
2. Ce n'est **pas** $[f(-2), f(1)] = [4, 1]$ ni $[1, 4]$ : $f$ n'est pas monotone sur $[-2, 1]$.
   Pour $x \in [-2, 1]$, on a $|x| \leq 2$ donc $0 \leq x^2 \leq 4$ : $f([-2, 1]) \subset [0, 4]$.
   Réciproquement, soit $y \in [0, 4]$ : $x = -\sqrt{y}$ appartient à $[-2, 0] \subset [-2, 1]$ et $f(x) = y$.
   Ainsi $f([-2, 1]) = [0, 4]$ (la valeur $0$ est atteinte en $x = 0$).

## À surveiller
- Ne pas se contenter des valeurs aux bornes : regarder toutes les valeurs prises sur l'intervalle.
- Pour une égalité d'ensembles, montrer les **deux inclusions** (ou au moins justifier que chaque valeur est atteinte).
- Utiliser la croissance seulement sur un intervalle où elle est vraie.
