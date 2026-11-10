---
titre: Nombre d'injections d'un ensemble à $n$ éléments dans un ensemble à $n+1$ éléments
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 31
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 4, n° 1.*

Combien y a-t-il d'applications injectives d'un ensemble à $n$ éléments dans un ensemble à $n + 1$ éléments ?

## Corrigé
Notons $E = \{x_1, \dots, x_n\}$ le départ et $F$ l'arrivée, avec $\operatorname{Card} F = n + 1$. Construire une injection $f : E \to F$, c'est choisir les images une par une, **toutes différentes** :

- $f(x_1)$ : $n + 1$ choix ;
- $f(x_2)$ : $n$ choix (tout sauf $f(x_1)$) ;
- …
- $f(x_n)$ : $n + 1 - (n - 1) = 2$ choix.

Il y a donc
$$(n+1) \times n \times \dots \times 2 = (n+1)!$$
applications injectives.

C'est la formule du cours : le nombre d'injections d'un ensemble à $p$ éléments dans un ensemble à $q$ éléments ($p \leq q$) est $\dfrac{q!}{(q-p)!}$, ici $\dfrac{(n+1)!}{1!} = (n+1)!$.

## À surveiller
- Bien dire **pourquoi** le nombre de choix diminue de 1 à chaque étape : les images doivent être distinctes (injectivité).
- Ne pas confondre avec le nombre total d'applications, $(n+1)^n$, où les images peuvent se répéter.
