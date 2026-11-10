---
titre: $n(n+1)$ est divisible par 2 (cas par cas)
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 12
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 2, n° 2 (cas par cas).*

Montrer que pour tout $n \in \mathbb{N}$, $n(n+1)$ est divisible par $2$ (distinguer les $n$ pairs des $n$ impairs).

## Corrigé
Soit $n \in \mathbb{N}$. Tout entier est pair ou impair ; on traite les deux cas.

- **$n$ pair** : il existe $k \in \mathbb{N}$ tel que $n = 2k$. Alors $n(n+1) = 2\,k(2k+1)$, avec $k(2k+1) \in \mathbb{N}$ : c'est un multiple de $2$.
- **$n$ impair** : il existe $k \in \mathbb{N}$ tel que $n = 2k + 1$. Alors $n + 1 = 2k + 2 = 2(k+1)$ et $n(n+1) = 2\,(2k+1)(k+1)$ : c'est un multiple de $2$.

Dans tous les cas, $n(n+1)$ est divisible par $2$, et ce pour tout $n \in \mathbb{N}$.

## À surveiller
- Annoncer le découpage (« tout entier est pair ou impair ») : les cas doivent couvrir toutes les possibilités.
- Quantifier $k$ (« il existe $k \in \mathbb{N}$ »).
- Conclure pour tous les cas.
