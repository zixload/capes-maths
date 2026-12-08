---
titre: Autant de parties de cardinal pair que de cardinal impair
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 36
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 4, n° 6.*

Que donne la formule du binôme pour $a = -1$, $b = +1$ ? En déduire que dans un ensemble à $n$ éléments il y a autant de parties de cardinal pair que de cardinal impair.

## Corrigé
Soit $n \geq 1$. La formule du binôme avec $a = -1$ et $b = 1$ donne
$$0 = (-1 + 1)^n = \sum_{k=0}^{n} \binom{n}{k} (-1)^{n-k}.$$
En multipliant par $(-1)^n$ (et comme $(-1)^{n} (-1)^{n-k} = (-1)^{2n-k} = (-1)^k$) :
$$\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0, \quad \text{c'est-à-dire} \quad \binom{n}{0} - \binom{n}{1} + \binom{n}{2} - \binom{n}{3} + \dots = 0.$$
Donc
$$\sum_{k \text{ pair}} \binom{n}{k} = \sum_{k \text{ impair}} \binom{n}{k}.$$

Or $\binom{n}{k}$ est le nombre de parties à $k$ éléments d'un ensemble $E$ à $n$ éléments. Le membre de gauche compte les parties de cardinal pair, celui de droite les parties de cardinal impair : il y en a autant.

*Complément :* les deux sommes ensemble valent $2^n$ (le nombre total de parties), donc chacune vaut $2^{n-1}$.

*Exemple :* $E = \{1, 2, 3\}$ : parties paires $\varnothing$, $\{1,2\}$, $\{1,3\}$, $\{2,3\}$ ; parties impaires $\{1\}$, $\{2\}$, $\{3\}$, $\{1,2,3\}$ : 4 de chaque.

## À surveiller
- L'hypothèse $n \geq 1$ : pour $n = 0$, $(-1+1)^0 = 1$ (et $E = \varnothing$ a une seule partie, de cardinal pair).
- Faire le lien explicite entre $\binom{n}{k}$ et le **nombre de parties** à $k$ éléments : c'est ce qui transforme le calcul en résultat sur les ensembles.
