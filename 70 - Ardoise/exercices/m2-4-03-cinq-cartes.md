---
titre: Choisir 5 cartes dans un jeu de 32
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 33
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 4, n° 3.*

Calculer le nombre de façons de choisir 5 cartes dans un jeu de 32 cartes.

## Corrigé
Choisir 5 cartes (sans ordre, sans répétition), c'est choisir une partie à 5 éléments d'un ensemble à 32 éléments. Leur nombre est
$$\binom{32}{5} = \frac{32!}{5!\,27!} = \frac{32 \times 31 \times 30 \times 29 \times 28}{5 \times 4 \times 3 \times 2 \times 1}.$$

Calcul en simplifiant : $\frac{30}{5 \times 3 \times 2} = 1$ et $\frac{32}{4} = 8$, donc
$$\binom{32}{5} = 8 \times 31 \times 29 \times 28 = 201\,376.$$

## À surveiller
- Dire pourquoi c'est un coefficient binomial : une **main** de cartes n'est pas ordonnée.
- Simplifier avant de multiplier plutôt que de calculer $32!$.
