---
titre: $\sqrt{n^2+1}$ n'est pas un entier (absurde)
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 14
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 2, n° 4 (absurde).*

Soit $n \in \mathbb{N}^*$. Montrer que $\sqrt{n^2 + 1}$ n'est pas un entier.

## Corrigé
Soit $n \in \mathbb{N}^*$. Raisonnons par l'absurde : supposons que $p = \sqrt{n^2 + 1}$ soit un entier. Comme une racine carrée est positive, $p \in \mathbb{N}$, et $p^2 = n^2 + 1$.

On a $p^2 = n^2 + 1 > n^2$, et $p, n \geq 0$, donc $p > n$ (la fonction carré est strictement croissante sur $[0, +\infty[$). Comme $p$ et $n$ sont des entiers, $p \geq n + 1$.

Alors $p^2 \geq (n+1)^2 = n^2 + 2n + 1$. Or $n \geq 1$, donc $2n + 1 \geq 3 > 1$, et $p^2 > n^2 + 1$.

C'est absurde puisque $p^2 = n^2 + 1$. Donc $\sqrt{n^2 + 1}$ n'est pas un entier.

## À surveiller
- Passer de $p > n$ à $p \geq n + 1$ : c'est là qu'on utilise que ce sont des **entiers**.
- Utiliser l'hypothèse $n \geq 1$ (pour $n = 0$, $\sqrt{1} = 1$ est un entier !).
- Croissance **stricte** du carré pour garder l'inégalité stricte.
