---
titre: Règles de calcul sur la somme et le produit par un scalaire
chapitre: 8 · Matrices (mini-exercices)
ordre: 2
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 1, n° 2 et 3.*

Soient $A, B \in M_{n,p}(\mathbb{K})$ et $\alpha, \beta \in \mathbb{K}$.

1. Montrer que si $A + B = A$, alors $B$ est la matrice nulle.
2. Que vaut $0 \cdot A$ ? et $1 \cdot A$ ?
3. Justifier : $\alpha(\beta A) = (\alpha\beta)A$.
4. Justifier : $nA = A + A + \cdots + A$ ($n$ fois $A$), pour $n \in \mathbb{N}^*$.

## Corrigé
On raisonne **coefficient par coefficient** : deux matrices de même taille sont égales quand tous leurs coefficients correspondants sont égaux (Définition 2).

**1.** Soient $i, j$. Le coefficient $(i, j)$ de $A + B$ est $a_{ij} + b_{ij}$. L'égalité $A + B = A$ donne $a_{ij} + b_{ij} = a_{ij}$, donc $b_{ij} = 0$. C'est vrai pour tous $i, j$ : $B = 0$.

*(Autre rédaction : on ajoute $-A$ des deux côtés ; l'associativité et la commutativité donnent $B = 0$.)*

**2.** Coefficient $(i,j)$ de $0 \cdot A$ : $0 \times a_{ij} = 0$, donc $0 \cdot A = 0_{n,p}$. Coefficient de $1 \cdot A$ : $1 \times a_{ij} = a_{ij}$, donc $1 \cdot A = A$.

**3.** Coefficient $(i, j)$ de $\beta A$ : $\beta a_{ij}$ ; celui de $\alpha(\beta A)$ : $\alpha(\beta a_{ij})$. Celui de $(\alpha\beta)A$ : $(\alpha\beta)a_{ij}$. Ils sont égaux par associativité de la multiplication dans $\mathbb{K}$.

**4.** Coefficient $(i, j)$ de $A + \cdots + A$ : $a_{ij} + \cdots + a_{ij}$ ($n$ termes) $= n\,a_{ij}$, qui est le coefficient de $nA$. (Ou par récurrence : $(n+1)A = nA + 1 \cdot A$, point 4 de la Proposition 1.)

## À surveiller
- Toutes ces preuves ont la même structure : « Soient $i, j$. Le coefficient $(i,j)$ de … vaut … » puis « pour tous $i, j$, donc les matrices sont égales ». Ne pas oublier la conclusion.
- On ne « simplifie » pas des matrices comme des nombres sans justification : ici c'est permis parce qu'on se ramène aux coefficients.
