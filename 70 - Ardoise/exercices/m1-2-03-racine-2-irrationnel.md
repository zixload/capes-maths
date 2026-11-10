---
titre: $a + b\sqrt{2}$ n'est pas rationnel
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 13
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 2, n° 3 (contraposée ou absurde).*

Soient $a, b \in \mathbb{Q}$. Montrer que si $b \neq 0$, alors $a + b\sqrt{2} \notin \mathbb{Q}$. (On utilisera que $\sqrt{2} \notin \mathbb{Q}$.)

## Corrigé
Soient $a, b \in \mathbb{Q}$ avec $b \neq 0$. Raisonnons par l'absurde : supposons $a + b\sqrt{2} \in \mathbb{Q}$, et notons $r = a + b\sqrt{2}$.

Comme $b \neq 0$, on peut écrire $\sqrt{2} = \dfrac{r - a}{b}$.

Or $r$, $a$ et $b$ sont rationnels et $b \neq 0$ : la différence et le quotient de rationnels sont rationnels, donc $\dfrac{r - a}{b} \in \mathbb{Q}$, c'est-à-dire $\sqrt{2} \in \mathbb{Q}$.

C'est absurde, car $\sqrt{2} \notin \mathbb{Q}$. Donc $a + b\sqrt{2} \notin \mathbb{Q}$.

## À surveiller
- Annoncer « par l'absurde, supposons… » et dire où est la contradiction.
- Utiliser $b \neq 0$ au moment de diviser : c'est là que l'hypothèse sert.
- Justifier que $\frac{r-a}{b}$ est rationnel (stabilité de $\mathbb{Q}$).
