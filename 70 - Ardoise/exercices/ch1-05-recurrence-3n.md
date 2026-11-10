---
titre: Montrer par récurrence que $3^n > n$
chapitre: 1 · Logique et raisonnements
ordre: 5
---
## Énoncé
Montrer par récurrence que pour tout $n \in \mathbb{N}$ : $3^n > n$.

Écrire les trois étapes (initialisation, hérédité, conclusion).

## Corrigé
Pour $n \in \mathbb{N}$, notons $P(n)$ l'assertion « $3^n > n$ ».

**Initialisation.** Pour $n = 0$ : $3^0 = 1 > 0$, donc $P(0)$ est vraie.

**Hérédité.** Soit $n \in \mathbb{N}$. Supposons $P(n)$ vraie, c'est-à-dire $3^n > n$. Montrons $P(n+1)$ : $3^{n+1} > n + 1$.
On écrit $3^{n+1} = 3 \cdot 3^n = 3^n + 2 \cdot 3^n$.
Par hypothèse de récurrence, $3^n > n$. De plus $3^n \geq 1$ (car $n \geq 0$), donc $2 \cdot 3^n \geq 2 > 1$.
En additionnant membre à membre (une inégalité stricte et une large donnent une stricte) : $3^{n+1} = 3^n + 2 \cdot 3^n > n + 1$.
Donc $P(n+1)$ est vraie.

**Conclusion.** $P(0)$ est vraie et, pour tout $n \in \mathbb{N}$, $P(n) \Rightarrow P(n+1)$. Par le principe de récurrence, $3^n > n$ pour tout $n \in \mathbb{N}$.

## À surveiller
- Annoncer en mots ce qu'on veut montrer au rang $n+1$ (pas de ligne « $n + 1 = n + 1$ »).
- Placer « par hypothèse de récurrence » exactement à l'endroit où on l'utilise, pas à côté d'une égalité de calcul.
- Justifier $3^n \geq 1$.
- Revenir à $3^{n+1}$ à la fin de l'hérédité.
- **Ne pas oublier la conclusion de récurrence.**
