---
titre: Développer $(a-b)^4$ et $(a+b)^5$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 35
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 4, n° 5.*

Développer $(a - b)^4$ et $(a + b)^5$.

## Corrigé
On utilise la formule du binôme $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$ et le triangle de Pascal :

| $n$ | coefficients |
|---|---|
| 4 | 1 4 6 4 1 |
| 5 | 1 5 10 10 5 1 |

**$(a - b)^4$** : on applique la formule à $a$ et $-b$ ; $(-b)^k$ vaut $b^k$ si $k$ est pair et $-b^k$ si $k$ est impair, donc les signes alternent :
$$(a - b)^4 = a^4 - 4a^3 b + 6a^2 b^2 - 4a b^3 + b^4.$$

**$(a + b)^5$** :
$$(a + b)^5 = a^5 + 5a^4 b + 10a^3 b^2 + 10a^2 b^3 + 5a b^4 + b^5.$$

*Vérification :* avec $a = b = 1$, $(1+1)^5 = 32$ et $1 + 5 + 10 + 10 + 5 + 1 = 32$.

## À surveiller
- Pour $(a - b)^n$ : écrire $a + (-b)$ et justifier l'alternance des signes.
- Les exposants : celui de $a$ descend de $n$ à $0$ pendant que celui de $b$ monte de $0$ à $n$ (leur somme vaut toujours $n$).
