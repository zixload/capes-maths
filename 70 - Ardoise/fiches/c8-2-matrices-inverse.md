---
paquet: Matrices (parties 3-5 : inverse)
chapitre: 8 · Matrices
ordre: 2
---
## Quand une matrice est-elle inversible ?
@ § 3.1 · Définition 7 · 2 égalités
$A$ carrée $n \times n$ est inversible s'il existe $B$ carrée $n \times n$ telle que
$$AB = I_n \qquad\text{et}\qquad BA = I_n.$$
$B$ est l'inverse de $A$, notée $A^{-1}$. (On verra qu'une seule des deux égalités suffit.)

## Que désigne $GL_n(\mathbb{K})$ ? Et $A^{-p}$ ?
@ § 3.1 · Définition 7 · 2 notations
- $GL_n(\mathbb{K})$ : l'ensemble des matrices **inversibles** de $M_n(\mathbb{K})$.
- $A^{-p} = (A^{-1})^p$, pour $A$ inversible.

## La matrice nulle $0_n$ est-elle inversible ?
@ § 3.2 · Exemple 13
- [ ] Oui
- [x] Non
Pour toute $B$, $B \cdot 0_n = 0_n \neq I_n$. (En revanche $I_n$ est inversible, d'inverse elle-même.)

## Comment montrer que $\begin{pmatrix} 3 & 0 \\ 5 & 0 \end{pmatrix}$ n'est pas inversible ?
@ § 3.2 · Exemple 12 · 1 argument
Pour toute $B = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $BA = \begin{pmatrix} 3a + 5b & 0 \\ 3c + 5d & 0 \end{pmatrix}$ : la 2e colonne est toujours nulle, donc $BA \neq I$. Idée : une colonne nulle dans $A$ reste nulle dans $BA$.

## Unicité de l'inverse : énoncé et idée de preuve
@ § 3.3 · Proposition 5 · 1 méthode
Si $A$ est inversible, son inverse est **unique**. Preuve : soient $B_1, B_2$ deux inverses ; on calcule $B_2(AB_1)$ de deux façons :
$$B_2(AB_1) = B_2 I = B_2 \quad\text{et}\quad (B_2A)B_1 = I B_1 = B_1.$$
Méthode à retenir : supposer deux objets et montrer qu'ils sont égaux.

## Inverse de l'inverse
@ § 3.3 · Proposition 6 · 1 formule
Si $A$ est inversible, $A^{-1}$ l'est aussi et $(A^{-1})^{-1} = A$.

## Inverse d'un produit
@ § 3.3 · Proposition 7 · 1 formule
Si $A$ et $B$ sont inversibles de même taille, $AB$ l'est et
$$(AB)^{-1} = B^{-1}A^{-1}.$$
**L'ordre s'inverse** (chaussettes puis chaussures : on enlève d'abord les chaussures). Plus généralement $(A_1 \cdots A_m)^{-1} = A_m^{-1} \cdots A_1^{-1}$.

## $A$ et $B$ sont inversibles. Que vaut $(AB)^{-1}$ ?
@ § 3.3 · Proposition 7 · application
- [ ] $A^{-1}B^{-1}$
- [x] $B^{-1}A^{-1}$
- [ ] $\frac{1}{AB}$
Vérification : $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AA^{-1} = I$. Et « $\frac{1}{AB}$ » n'a pas de sens pour des matrices.

## Quand peut-on simplifier $AC = BC$ en $A = B$ ?
@ § 3.3 · Proposition 8 · 1 condition
Quand $C$ est **inversible** : on multiplie à droite par $C^{-1}$, $(AC)C^{-1} = (BC)C^{-1}$, donc $A = B$. Sans cette condition, c'est faux (troisième piège du § 2.3).

## Inverse d'une matrice $2 \times 2$
@ § 4.1 · Proposition 9 · 1 condition + 1 formule
Si $ad - bc \neq 0$ :
$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}.$$
On **échange** les coefficients de la diagonale, on **change le signe** des deux autres, on divise par $ad - bc$.

## Méthode de Gauss pour inverser une matrice
@ § 4.2 · Méthode de Gauss · 3 étapes
1. Écrire le tableau $(A \mid I)$.
2. Faire des opérations élémentaires sur les lignes, **les mêmes des deux côtés**, jusqu'à obtenir $I$ à gauche.
3. Le tableau est alors $(I \mid B)$, et $B = A^{-1}$.

Toujours finir par vérifier $AA^{-1} = I$.

## Comment s'écrit un système linéaire sous forme matricielle ?
@ § 5.1 · Matrices et systèmes · 3 objets
$$AX = B$$
- $A \in M_{n,p}(\mathbb{K})$ : la matrice des coefficients ;
- $X \in M_{p,1}(\mathbb{K})$ : la colonne des inconnues ;
- $B \in M_{n,1}(\mathbb{K})$ : la colonne du second membre.

## Combien de solutions peut avoir un système linéaire ?
@ § 5.1 · Théorème 1 · 3 cas
Soit **aucune**, soit **une seule**, soit **une infinité**. Jamais exactement 2, ou 3…

## Système $AX = B$ avec $A$ carrée inversible
@ § 5.2 · Proposition 10 · 1 formule
La solution est **unique** :
$$X = A^{-1}B.$$
(On multiplie $AX = B$ à **gauche** par $A^{-1}$.) Si $A$ n'est pas inversible : aucune solution ou une infinité.

## Les trois matrices élémentaires
@ § 5.3 · Matrices élémentaires · 3 matrices
On applique l'opération à la matrice identité $I_n$ :
1. $E_{L_i \leftarrow \lambda L_i}$ : $\lambda$ ($\neq 0$) à la place du 1 de la ligne $i$ ;
2. $E_{L_i \leftarrow L_i + \lambda L_j}$ : $I_n$ avec $\lambda$ en position $(i, j)$ ;
3. $E_{L_i \leftrightarrow L_j}$ : $I_n$ avec les lignes $i$ et $j$ échangées.

## Que fait le produit $E \times A$ quand $E$ est une matrice élémentaire ?
@ § 5.3 · Matrices élémentaires · 1 règle
Il effectue sur les **lignes** de $A$ l'opération élémentaire correspondante. Faire une opération sur les lignes = multiplier à **gauche** par une matrice élémentaire. Les matrices élémentaires sont inversibles (opérations réversibles).

## Que veut dire « $A$ et $B$ sont équivalentes par lignes » ?
@ § 5.4 · Définition 8 · 1 définition
On passe de l'une à l'autre par une suite d'opérations élémentaires sur les lignes. On note $A \sim B$.

## Forme échelonnée réduite d'une matrice : existence et unicité
@ § 5.4 · Théorème 2 · 2 points
Toute $A \in M_{n,p}(\mathbb{K})$ est équivalente par lignes à **une unique** matrice échelonnée réduite.
- Existence : algorithme de Gauss (parties A puis B).
- Unicité : admise.

La forme échelonnée (non réduite), elle, n'est pas unique.

## Critère d'inversibilité par la forme échelonnée réduite
@ § 5.5 · Théorème 3 · 1 équivalence
$A \in M_n(\mathbb{K})$ est inversible **si et seulement si** sa forme échelonnée réduite est $I_n$.
Si elle n'est pas $I_n$, sa dernière ligne est nulle, et $A$ n'est pas inversible.

## Pourquoi la méthode $(A \mid I) \to (I \mid B)$ donne-t-elle $A^{-1}$ ?
@ § 5.5 · Remarque · 3 étapes
1. Les opérations faites = multiplier à gauche par $E$, un produit de matrices élémentaires.
2. À gauche on arrive à $I$ : $EA = I$, donc $A^{-1} = E$.
3. À droite on a fait la même chose sur $I$ : $B = EI = E$. Donc $B = A^{-1}$.

## Les trois assertions équivalentes du Corollaire 1
@ § 5.5 · Corollaire 1 · 3 assertions
Pour $A$ carrée, sont équivalentes :
1. $A$ est inversible ;
2. $AX = 0$ a pour **unique** solution $X = 0$ ;
3. pour **tout** second membre $B$, $AX = B$ a une unique solution.

## $A$ est carrée et le système $AX = 0$ a une solution $X \neq 0$. $A$ est-elle inversible ?
@ § 5.5 · Corollaire 1 · application
- [ ] Oui
- [x] Non
Si $A$ était inversible, $AX = 0$ aurait pour unique solution $X = 0$ (assertion 2). C'est la contraposée du Corollaire 1.
