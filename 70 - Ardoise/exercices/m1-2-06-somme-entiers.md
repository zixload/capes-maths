---
titre: Montrer par récurrence que $1 + 2 + \dots + n = \frac{n(n+1)}{2}$
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 16
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 2, n° 6 (récurrence).*

Montrer que pour tout $n \geq 1$ : $1 + 2 + \cdots + n = \dfrac{n(n+1)}{2}$.

## Corrigé
Pour $n \geq 1$, notons $P(n)$ l'assertion « $1 + 2 + \cdots + n = \frac{n(n+1)}{2}$ ».

**Initialisation.** Pour $n = 1$ : le membre de gauche vaut $1$ et celui de droite $\frac{1 \times 2}{2} = 1$. Donc $P(1)$ est vraie.

**Hérédité.** Soit $n \geq 1$. Supposons $P(n)$ vraie. Montrons $P(n+1)$ : $1 + \cdots + (n+1) = \frac{(n+1)(n+2)}{2}$.
$$1 + 2 + \cdots + n + (n+1) = \frac{n(n+1)}{2} + (n+1) \quad \text{(par hypothèse de récurrence)}$$
$$= (n+1)\left(\frac{n}{2} + 1\right) = \frac{(n+1)(n+2)}{2}.$$
Donc $P(n+1)$ est vraie.

**Conclusion.** $P(1)$ est vraie et $P(n) \Rightarrow P(n+1)$ pour tout $n \geq 1$ : par récurrence, $P(n)$ est vraie pour tout $n \geq 1$.

## À surveiller
- Annoncer en mots ce qu'on veut montrer au rang $n+1$.
- Écrire « par hypothèse de récurrence » exactement à la ligne où on l'utilise.
- Factoriser par $(n+1)$ plutôt que tout développer.
- **Ne pas oublier la conclusion de récurrence.**
