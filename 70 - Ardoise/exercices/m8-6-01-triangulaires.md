---
titre: Somme, produit et transposée de matrices triangulaires
chapitre: 8 · Matrices (mini-exercices)
ordre: 17
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 6, n° 1 et 2.*

Soient $A, B \in M_n(\mathbb{K})$.

1. Montrer que si $A$ et $B$ sont triangulaires supérieures, alors $A + B$ l'est aussi. Montrer que c'est aussi vrai pour $AB$.
2. Montrer que si $A$ est triangulaire supérieure, alors $A^T$ est triangulaire inférieure. Et si $A$ est diagonale ?

## Corrigé
Rappel : $A$ triangulaire supérieure $\iff$ pour tous $i, j$ : $i > j \Rightarrow a_{ij} = 0$.

**1. Somme.** Soient $i > j$. Alors $a_{ij} = 0$ et $b_{ij} = 0$, donc le coefficient $(i,j)$ de $A + B$ vaut $a_{ij} + b_{ij} = 0$. Donc $A + B$ est triangulaire supérieure.

**Produit.** Soient $i > j$. Le coefficient $(i, j)$ de $AB$ est
$$c_{ij} = \sum_{k=1}^{n} a_{ik} b_{kj}.$$
Pour chaque $k$ : si $k < i$, alors $a_{ik} = 0$ ; si $k \geqslant i$, alors $k \geqslant i > j$, donc $b_{kj} = 0$. Chaque terme $a_{ik}b_{kj}$ est nul (disjonction de cas sur $k$), donc $c_{ij} = 0$ : $AB$ est triangulaire supérieure.

**2.** Le coefficient $(i, j)$ de $A^T$ est $a_{ji}$. Soient $i < j$ : alors $j > i$, donc $a_{ji} = 0$ ($A$ triangulaire supérieure). Ainsi $i < j \Rightarrow (A^T)_{ij} = 0$ : $A^T$ est triangulaire inférieure.

Si $A$ est diagonale, elle est triangulaire supérieure et inférieure, donc $A^T$ aussi : $A^T$ est diagonale, et même $A^T = A$ (les coefficients diagonaux ne bougent pas, les autres sont nuls).

## À surveiller
- Pour le produit, l'argument clé est la **disjonction de cas** sur l'indice $k$ ($k < i$ ou $k \geqslant i$) : c'est elle qu'il faut rédiger.
- Commencer par « Soient $i > j$ » : on ne prouve quelque chose que pour les coefficients sous la diagonale.
