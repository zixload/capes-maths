---
paquet: Systèmes linéaires (partie 3 : pivot de Gauss)
chapitre: 7 · Systèmes linéaires
ordre: 2
---
## Quand un système est-il échelonné ?
@ § 3.1 · Définition 5 : échelonné
Quand le nombre de coefficients nuls **au début** de chaque ligne augmente **strictement** d'une ligne à la suivante. Chaque ligne commence « plus à droite » que celle du dessus.

## Ce système est-il échelonné ? $\begin{cases} 2x_1 + 3x_2 + 2x_3 - x_4 = 5 \\ -2x_3 = 4 \\ x_3 + x_4 = 1 \end{cases}$
@ § 3.1 · Exemple 6
- [ ] Oui
- [x] Non
Les deux dernières lignes commencent toutes les deux par $x_3$ : le nombre de zéros en tête n'augmente pas strictement (2 puis 2).

## Quand un système échelonné est-il réduit ?
@ § 3.1 · Définition 5 : réduit · 2 conditions en plus
Quand en plus :
1. le premier coefficient non nul de chaque ligne (le **pivot**) vaut **1** ;
2. c'est le **seul** coefficient non nul de **sa colonne**.

Les colonnes sans pivot peuvent contenir n'importe quoi.

## Les trois opérations élémentaires sur les lignes
@ § 3.2 · 3 opérations élémentaires
1. $L_i \leftarrow \lambda L_i$ avec $\lambda \neq 0$ ;
2. $L_i \leftarrow L_i + \lambda L_j$ avec $j \neq i$ ;
3. $L_i \leftrightarrow L_j$.

Elles transforment un système en un système **équivalent** (mêmes solutions).

## Pourquoi impose-t-on $\lambda \neq 0$ dans $L_i \leftarrow \lambda L_i$ ?
@ § 3.2 · Opération 1 sur 3
Avec $\lambda = 0$, la ligne devient $0 = 0$ : on perd l'équation et on ne peut plus revenir en arrière. Les solutions pourraient changer (il pourrait y en avoir plus).

## Pourquoi impose-t-on $j \neq i$ dans $L_i \leftarrow L_i + \lambda L_j$ ?
@ § 3.2 · Opération 2 sur 3
Avec $j = i$ et $\lambda = -1$, on ferait $L_i \leftarrow L_i - L_i$ : la ligne devient $0 = 0$ et l'équation est perdue. L'opération n'est réversible que parce que $L_j$, elle, ne change pas.

## Opération inverse de chacune des trois opérations élémentaires
@ § 3 · Mini-exercice 3 · 3 opérations
- $L_i \leftarrow \lambda L_i$ : on revient par $L_i \leftarrow \frac{1}{\lambda} L_i$.
- $L_i \leftarrow L_i + \lambda L_j$ : on revient par $L_i \leftarrow L_i - \lambda L_j$.
- $L_i \leftrightarrow L_j$ : on refait la même.

C'est ce qui prouve que les deux systèmes sont équivalents (double inclusion des ensembles de solutions).

## Peut-on faire $L_1 \leftarrow L_1 - L_2$ et $L_2 \leftarrow L_2 - L_1$ en même temps ?
@ § 3.2 · Exemple 8
- [ ] Oui, ce sont deux opérations élémentaires
- [x] Non, on perd une équation
Les deux nouvelles lignes seraient opposées ($L_2 - L_1 = -(L_1 - L_2)$) : il ne resterait qu'une équation sur deux. On peut faire plusieurs opérations d'un coup seulement si elles utilisent toutes une ligne **qui ne change pas** (le pivot), par exemple $L_2 \leftarrow L_2 - 2L_1$ et $L_3 \leftarrow L_3 + L_1$.

## Méthode du pivot de Gauss, partie A : que fait-on ?
@ § 3.3 · Pivot de Gauss, partie A sur 3
On met le système sous forme **échelonnée**, de **haut en bas** :
1. on place en $L_1$ une ligne dont le premier coefficient est non nul (échange si besoin, idéalement un coefficient 1) ;
2. avec ce pivot, on fait apparaître des **zéros en dessous**, dans sa colonne ;
3. on recommence avec les lignes restantes, une colonne plus à droite.

## Méthode du pivot de Gauss, partie B : que fait-on ?
@ § 3.3 · Pivot de Gauss, partie B sur 3
On passe à la forme **réduite**, de **bas en haut** : on rend chaque pivot égal à 1, puis on fait apparaître des **zéros au-dessus** de chaque pivot, en commençant par le dernier.

## Qu'est-ce qu'une variable libre ?
@ § 3.3 · Pivot de Gauss, partie C sur 3
Une inconnue dont la colonne **n'a pas de pivot** dans la forme échelonnée. On la prend comme paramètre, et on exprime les autres inconnues (celles à pivot) en fonction d'elle.

## Combien de paramètres dans l'ensemble des solutions (système compatible) ?
@ § 3.3 · Partie C
$$\text{nombre d'inconnues} - \text{nombre de pivots}.$$
0 : solution unique ; 1 : une droite de solutions ; 2 : un plan, etc.

## En éliminant $x_1$, la colonne de $x_2$ s'est vidée sous $L_1$. Que faire ?
@ § 3.3 · Partie A
- [ ] Le système n'a pas de solution
- [ ] Il faut recommencer avec un autre pivot
- [x] On passe à la colonne de $x_3$ ; $x_2$ sera libre
Le pivot n'est pas forcément sur la diagonale. Une colonne sans pivot donne une variable libre.

## Pendant le pivot, on obtient la ligne $0 = 5$. Que conclure ?
@ § 2.2 · Théorème 1 (incompatible)
- [ ] On la supprime et on continue
- [x] Le système n'a aucune solution
- [ ] Il y a une infinité de solutions
Une ligne $0 = c$ avec $c \neq 0$ est impossible : le système est **incompatible**, $\mathcal{S} = \emptyset$. C'est la ligne $0 = 0$ qu'on supprime (équation redondante).

## Lire le nombre de solutions sur la forme échelonnée
@ § 2.2 · Théorème 1 · 3 cas
1. Une ligne $0 = c$ avec $c \neq 0$ : **aucune** solution.
2. Sinon, aucune variable libre (un pivot par inconnue) : **une seule** solution.
3. Sinon, au moins une variable libre : une **infinité** de solutions.

## Théorème : système homogène avec plus d'inconnues que d'équations
@ § 3.4 · Théorème 2
Il a une **infinité** de solutions. (Toujours compatible car $(0, \dots, 0)$ est solution ; et il y a au plus autant de pivots que d'équations, donc au moins une variable libre.)

## Un système **non** homogène de 3 équations à 4 inconnues a forcément une infinité de solutions.
@ § 3.4 · Théorème 2
- [ ] Vrai
- [x] Faux
Il peut n'avoir **aucune** solution (une ligne $0 = c$, $c \neq 0$). Le théorème ne vaut que pour les systèmes **homogènes**, qui ont toujours au moins la solution nulle. Ce qui est vrai : il n'a jamais une solution unique.

## Comment écrire l'ensemble des solutions avec une variable libre ?
@ § 3.3 · Partie C
On choisit **un seul** jeu de paramètres, on écrit **toutes** les coordonnées avec eux, et on dit où ils varient :
$$\mathcal{S} = \{(4x_4 - 2,\ 3x_4 + 3,\ -5x_4 + 4,\ x_4) \mid x_4 \in \mathbb{R}\}.$$
Ne jamais exprimer la variable libre en fonction d'une autre inconnue (erreur du 13/11 : $x$ en fonction de $z$ **et** $z$ en fonction de $x$).

## Comment vérifier une solution trouvée par le pivot ?
@ § 3.3 · Vérification
On choisit une valeur simple du paramètre (0 ou 1), et on remplace dans **toutes** les équations du système **de départ**, pas dans les systèmes transformés. Dix secondes, et ça attrape les erreurs de signe.
