---
paquet: Systèmes linéaires (parties 1-2)
chapitre: 7 · Systèmes linéaires
ordre: 1
---
## Qu'est-ce qu'une équation linéaire en $x_1, \dots, x_p$ ?
@ § 2.1 · Définition 1 : équation linéaire
Une relation de la forme
$$a_1 x_1 + \dots + a_p x_p = b,$$
où $a_1, \dots, a_p$ et $b$ sont des réels donnés. Les inconnues apparaissent seulement multipliées par des constantes et additionnées.

## Laquelle de ces équations est linéaire (en $x$ et $y$) ?
@ § 2.1 · Définition 1
- [ ] $2x + y^2 = 1$
- [ ] $y = \sin(x)$
- [ ] $xy = 3$
- [x] $2x + 3y = 6$
Pas de carré, pas de fonction appliquée aux inconnues, pas de produit d'inconnues entre elles.

## Deux droites du plan : les trois cas possibles pour le système de leurs équations
@ § 1.1 · Deux droites dans le plan · 3 cas
1. Elles se **coupent** en un point : **une seule** solution.
2. Elles sont **parallèles** (distinctes) : **aucune** solution.
3. Elles sont **confondues** : une **infinité** de solutions.

## Que sont les solutions du système formé par les équations de deux droites ?
@ § 1.1 · Deux droites dans le plan
Les points $(x, y)$ qui sont **sur les deux droites à la fois** : l'ensemble des solutions est l'intersection $D_1 \cap D_2$.

## Deux plans de l'espace : combien de solutions peut avoir le système ?
@ § 1.3 · Deux plans dans l'espace · 3 cas
**Aucune** (plans parallèles distincts) ou une **infinité** (plans confondus, ou qui se coupent selon une droite). Jamais une seule : il faut au moins trois plans pour se couper en un seul point.

## Le déterminant $\begin{vmatrix} a & b \\ c & d \end{vmatrix}$
@ § 1.4 · Méthode de Cramer : déterminant
$$\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc.$$

## Méthode de Cramer pour $ax + by = e$, $cx + dy = f$ : quand s'applique-t-elle, et que donne-t-elle ?
@ § 1.4 · Méthode de Cramer (Exemple 2)
Quand $ad - bc \neq 0$ ; il y a alors une unique solution
$$x = \frac{\begin{vmatrix} e & b \\ f & d \end{vmatrix}}{\begin{vmatrix} a & b \\ c & d \end{vmatrix}}, \qquad y = \frac{\begin{vmatrix} a & e \\ c & f \end{vmatrix}}{\begin{vmatrix} a & b \\ c & d \end{vmatrix}}.$$
Pour $x$, on remplace la **première** colonne par le second membre ; pour $y$, la **seconde**.

## Inverse de $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ quand $ad - bc \neq 0$
@ § 1.5 · Inversion de matrice (Exemple 3)
$$A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}.$$
On échange $a$ et $d$, on change le signe de $b$ et $c$. La solution de $AX = Y$ est alors $X = A^{-1} Y$.

## Système avec paramètre : que faire quand le déterminant s'annule pour certaines valeurs ?
@ § 1.4 · Exemple 2 (paramètre)
On **factorise** le déterminant pour trouver ces valeurs, puis on fait des cas. Si le déterminant est non nul, Cramer donne l'unique solution. Pour chaque valeur qui l'annule, on remplace le paramètre dans le système et on conclut à la main : aucune solution ou une infinité.

## Qu'est-ce qu'une solution d'un système de $n$ équations à $p$ inconnues ?
@ § 2.1 · Définition 3 : solution
Un **$p$-uplet** $(s_1, \dots, s_p)$ qui, substitué à $(x_1, \dots, x_p)$, vérifie **toutes** les équations. Résoudre le système, c'est trouver l'**ensemble** de toutes ses solutions.

## Dans la notation $a_{ij}$ des coefficients d'un système, que désignent $i$ et $j$ ?
@ § 2.1 · Définition 2 : notation aᵢⱼ
$i$ est le numéro de la **ligne** (de l'équation), $j$ celui de la **colonne** (de l'inconnue $x_j$).

## Quand deux systèmes linéaires sont-ils équivalents ?
@ § 2.1 · Définition 4 : systèmes équivalents
Quand ils ont **le même ensemble de solutions**. Résoudre un système, c'est le transformer en un système équivalent plus simple.

## Théorème : combien de solutions un système linéaire peut-il avoir ?
@ § 2.2 · Théorème 1 · 3 cas
**Aucune**, **une seule**, ou **une infinité**. Jamais exactement 2, 3…

## Vrai ou faux : un système linéaire peut avoir exactement deux solutions.
@ § 2.2 · Théorème 1
- [ ] Vrai
- [x] Faux
D'après le théorème, s'il a deux solutions différentes, il en a une infinité.

## Qu'appelle-t-on un système incompatible ?
@ § 2.2 · Théorème 1 (incompatible)
Un système qui n'a **aucune** solution.

## Système homogène : définition et solution évidente
@ § 2.3 · Systèmes homogènes
Un système dont le second membre est nul ($b_1 = \dots = b_n = 0$). Il a toujours la **solution triviale** $(0, \dots, 0)$, donc il n'est jamais incompatible.

## Un système homogène a une solution non nulle : que peut-on en déduire ?
@ § 2 · Mini-exercice 4
- [ ] Il a exactement deux solutions
- [ ] Il est incompatible
- [x] Il a une infinité de solutions
Avec la solution nulle, cela fait deux solutions distinctes, donc une infinité. Plus directement, tous les multiples $\lambda s$ d'une solution sont encore solutions.
