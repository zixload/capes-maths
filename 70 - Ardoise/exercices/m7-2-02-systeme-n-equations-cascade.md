---
titre: Système à $n$ équations $x_i - x_{i+1} = 1$, $x_n = 1$
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 7
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 2, n° 2.*

Soit $n \geqslant 2$. Résoudre le système à $n$ équations et $n$ inconnues $x_1, \dots, x_n$ dont les équations sont
$$(L_i) : x_i - x_{i+1} = 1 \quad \text{pour } i = 1, \dots, n - 1, \qquad\text{et}\qquad (L_n) : x_n = 1.$$

## Corrigé
On remonte depuis la dernière équation. $(L_n)$ donne $x_n = 1$. Puis $(L_{n-1})$ donne $x_{n-1} = x_n + 1 = 2$, $(L_{n-2})$ donne $x_{n-2} = 3$, etc. On conjecture
$$x_i = n - i + 1 \quad \text{pour tout } i \in \{1, \dots, n\}.$$

**Les valeurs sont forcées** (récurrence descendante). Pour $i = n$ : $x_n = 1 = n - n + 1$. Si $x_{i+1} = n - i$ pour un certain $i \leqslant n - 1$, alors $(L_i)$ donne $x_i = x_{i+1} + 1 = n - i + 1$. Donc toute solution vérifie $x_i = n - i + 1$ pour tout $i$.

**Réciproquement, c'est bien une solution** : $x_n = 1$, et pour $i \leqslant n - 1$, $x_i - x_{i+1} = (n - i + 1) - (n - i) = 1$.

Le système a une unique solution : $(x_1, \dots, x_n) = (n, n - 1, \dots, 2, 1)$.

## À surveiller
- Calculer quelques valeurs pour deviner la formule est une bonne idée, mais il faut ensuite la **justifier** (récurrence, ici descendante).
- Penser à la réciproque : vérifier que le $n$-uplet trouvé satisfait **toutes** les équations.
