---
titre: Montrer par récurrence que $(1+x)^n \geq 1 + nx$
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 17
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 2, n° 7 (récurrence).*

Fixons un réel $x \geq 0$. Montrer que pour tout entier $n \geq 1$ : $(1 + x)^n \geq 1 + nx$.

## Corrigé
Soit $x \geq 0$ fixé. Pour $n \geq 1$, notons $P(n)$ l'assertion « $(1+x)^n \geq 1 + nx$ ».

**Initialisation.** Pour $n = 1$ : $(1+x)^1 = 1 + x = 1 + 1 \cdot x$, donc $P(1)$ est vraie (avec égalité).

**Hérédité.** Soit $n \geq 1$. Supposons $P(n)$ vraie : $(1+x)^n \geq 1 + nx$. Montrons $(1+x)^{n+1} \geq 1 + (n+1)x$.
Comme $1 + x > 0$, on peut multiplier l'hypothèse de récurrence par $1 + x$ sans changer le sens :
$$(1+x)^{n+1} = (1+x)^n (1+x) \geq (1 + nx)(1 + x) = 1 + (n+1)x + nx^2.$$
Or $nx^2 \geq 0$, donc $1 + (n+1)x + nx^2 \geq 1 + (n+1)x$. Ainsi $(1+x)^{n+1} \geq 1 + (n+1)x$ : $P(n+1)$ est vraie.

**Conclusion.** Par récurrence, pour tout $n \geq 1$, $(1+x)^n \geq 1 + nx$.

## À surveiller
- Justifier le signe de $1 + x$ avant de multiplier l'inégalité.
- Justifier $nx^2 \geq 0$.
- Écrire la conclusion de récurrence.
