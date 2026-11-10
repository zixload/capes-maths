---
titre: Nombre de surjections d'un ensemble à $n+1$ éléments sur un ensemble à $n$ éléments
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 32
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 4, n° 2.*

Combien y a-t-il d'applications surjectives d'un ensemble à $n + 1$ éléments dans un ensemble à $n$ éléments ?

## Corrigé
Soit $f : E \to F$ surjective, avec $\operatorname{Card} E = n + 1$ et $\operatorname{Card} F = n$.

**Forme d'une telle surjection.** Chacun des $n$ éléments de $F$ a au moins un antécédent, et il y a $n + 1$ éléments au départ. Donc exactement un élément de $F$ a **deux** antécédents, et tous les autres en ont exactement un.

**Comptage.** Une telle surjection est déterminée par :
1. le choix des deux éléments de $E$ qui ont la même image : $\dbinom{n+1}{2} = \dfrac{(n+1)n}{2}$ choix ;
2. ensuite, en regroupant ces deux éléments, il reste $n$ « paquets » au départ ($n - 1$ éléments seuls et la paire) à envoyer de façon bijective sur les $n$ éléments de $F$ : $n!$ choix.

Il y a donc
$$\binom{n+1}{2} \times n! = \frac{n(n+1)}{2}\, n! = \frac{n \,(n+1)!}{2}$$
applications surjectives.

*Vérification :* pour $n = 2$, les surjections d'un ensemble à 3 éléments sur $\{a, b\}$ sont les $2^3 = 8$ applications sauf les 2 constantes, soit $6$ ; et la formule donne $\frac{2 \times 3!}{2} = 6$.

## À surveiller
- Justifier la forme (« exactement un élément a deux antécédents ») avant de compter.
- Vérifier une formule de dénombrement sur un petit cas ($n = 1$ ou $n = 2$).
