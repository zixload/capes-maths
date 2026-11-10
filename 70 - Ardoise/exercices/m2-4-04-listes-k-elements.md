---
titre: Nombre de listes à $k$ éléments dans un ensemble à $n$ éléments
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 34
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 4, n° 4.*

Calculer le nombre de listes à $k$ éléments dans un ensemble à $n$ éléments (les listes sont ordonnées : par exemple $(1, 2, 3) \neq (1, 3, 2)$).

## Corrigé
Une liste $(a_1, a_2, \dots, a_k)$ d'éléments de $E$ correspond à l'application $\{1, \dots, k\} \to E$, $i \mapsto a_i$.

**Listes d'éléments distincts** (c'est le sens habituel, et celui du cours) : elles correspondent aux applications **injectives** de $\{1, \dots, k\}$ dans $E$. On choisit $a_1$ ($n$ choix), puis $a_2 \neq a_1$ ($n - 1$ choix), …, puis $a_k$ ($n - k + 1$ choix). Pour $k \leq n$, il y en a
$$n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!},$$
et aucune si $k > n$.

**Si les répétitions sont permises** (par exemple $(1, 1, 2)$) : ce sont toutes les applications de $\{1, \dots, k\}$ dans $E$, soit $n^k$ listes.

*Exemple :* pour $n = 3$ et $k = 2$ : $3 \times 2 = 6$ listes sans répétition, $3^2 = 9$ avec.

## À surveiller
- Préciser le sens choisi (avec ou sans répétition) avant de compter.
- Comparer avec les parties à $k$ éléments : $\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$, car une partie correspond à $k!$ listes (les $k!$ ordres possibles).
