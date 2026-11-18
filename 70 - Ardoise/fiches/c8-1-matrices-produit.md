---
paquet: Matrices (parties 1-2 : définitions et produit)
chapitre: 8 · Matrices
ordre: 1
---
## Qu'est-ce qu'une matrice de taille $n \times p$ ?
@ § 1.1 · Définition 1 · 4 points
1. Un tableau rectangulaire d'éléments de $\mathbb{K}$ ;
2. de taille $n \times p$ s'il a $n$ **lignes** et $p$ **colonnes** (lignes d'abord) ;
3. ses nombres sont les **coefficients** ;
4. le coefficient de la ligne $i$, colonne $j$ se note $a_{i,j}$ (ou $a_{ij}$).

## Que désignent $M_{n,p}(\mathbb{K})$ et $M_n(\mathbb{K})$ ?
@ § 1.1 · Définition 2 et § 1.2 · 2 notations
- $M_{n,p}(\mathbb{K})$ : l'**ensemble** des matrices à $n$ lignes et $p$ colonnes à coefficients dans $\mathbb{K}$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$).
- $M_n(\mathbb{K}) = M_{n,n}(\mathbb{K})$ : les matrices **carrées** de taille $n$.

$M$ est un ensemble de matrices, pas une matrice.

## Quand deux matrices sont-elles égales ?
@ § 1.1 · Définition 2 · 2 conditions
1. Elles ont la **même taille** ;
2. leurs coefficients correspondants sont égaux : $a_{ij} = b_{ij}$ pour tous $i, j$.

C'est la base de toutes les preuves « coefficient par coefficient ».

## Qu'est-ce que la diagonale principale d'une matrice carrée ?
@ § 1.2 · Matrices particulières · 1 définition
Les coefficients $a_{1,1}, a_{2,2}, \ldots, a_{n,n}$ (même numéro de ligne et de colonne), du coin en haut à gauche au coin en bas à droite.

## Matrice ligne, matrice colonne, matrice nulle
@ § 1.2 · Matrices particulières · 3 types
- **Ligne** (vecteur ligne) : $n = 1$, une seule ligne $(a_{1,1}\ \cdots\ a_{1,p})$.
- **Colonne** (vecteur colonne) : $p = 1$, une seule colonne.
- **Nulle** $0_{n,p}$ : tous les coefficients valent 0 ; elle joue le rôle de 0.

## Somme de deux matrices
@ § 1.3 · Définition 3 · 1 condition + 1 formule
Seulement si $A$ et $B$ ont la **même taille** $n \times p$. Alors $C = A + B$ est $n \times p$ avec
$$c_{ij} = a_{ij} + b_{ij}.$$
On additionne coefficient par coefficient.

## Produit d'une matrice par un scalaire $\alpha$
@ § 1.3 · Définition 4 · 1 formule
$\alpha A = (\alpha a_{ij})$ : on multiplie **chaque** coefficient par $\alpha$. $(-1)A = -A$ est l'opposée, et $A - B = A + (-B)$.

## Les 5 règles de calcul de la somme et du produit par un scalaire
@ § 1.3 · Proposition 1 · 5 règles
1. $A + B = B + A$ (commutative) ;
2. $A + (B + C) = (A + B) + C$ (associative) ;
3. $A + 0 = A$ (élément neutre) ;
4. $(\alpha + \beta)A = \alpha A + \beta A$ ;
5. $\alpha(A + B) = \alpha A + \alpha B$.

Preuve : coefficient par coefficient, avec les règles de calcul dans $\mathbb{K}$.

## Quand le produit $AB$ est-il défini, et quelle est sa taille ?
@ § 2.1 · Définition 5 · 1 condition
Si et seulement si le **nombre de colonnes de $A$** est égal au **nombre de lignes de $B$**.
$$A : n \times p,\quad B : p \times q \ \Longrightarrow\ AB : n \times q.$$
Les deux $p$ « du milieu » doivent être égaux et disparaissent.

## Formule du coefficient $c_{ij}$ de $AB$
@ § 2.1 · Définition 5 · 1 formule
$$c_{ij} = \sum_{k=1}^{p} a_{ik} b_{kj} = a_{i1}b_{1j} + a_{i2}b_{2j} + \cdots + a_{ip}b_{pj}.$$
**Ligne $i$ de $A$** « fois » **colonne $j$ de $B$** : on multiplie terme à terme et on additionne.

## $A$ est $2 \times 3$ et $B$ est $3 \times 4$. Que peut-on dire ?
@ § 2.1 · Définition 5 · application
- [x] $AB$ existe et est $2 \times 4$
- [ ] $AB$ existe et est $3 \times 3$
- [ ] $BA$ existe et est $3 \times 3$
$AB$ : $(2 \times 3)(3 \times 4)$, les 3 se correspondent, résultat $2 \times 4$. $BA$ : $(3 \times 4)(2 \times 3)$, $4 \neq 2$, pas défini.

## Que donne le produit d'un vecteur ligne $1 \times n$ par un vecteur colonne $n \times 1$ ?
@ § 2.2 · Exemples · 1 résultat
Une matrice $1 \times 1$, c'est-à-dire un nombre : $a_1b_1 + a_2b_2 + \cdots + a_nb_n$, le **produit scalaire** des deux vecteurs. Calculer $c_{ij}$, c'est faire le produit scalaire de la ligne $i$ de $A$ et de la colonne $j$ de $B$.

## Les trois pièges du produit de matrices
@ § 2.3 · Pièges à éviter · 3 pièges
1. **Pas commutatif** : en général $AB \neq BA$ (l'un peut même ne pas exister).
2. $AB = 0$ n'implique **pas** $A = 0$ ou $B = 0$.
3. $AB = AC$ n'implique **pas** $B = C$ (on ne simplifie pas, sauf si $A$ est inversible).

## $A$ et $B$ sont deux matrices non nulles. Le produit $AB$ peut-il être nul ?
@ § 2.3 · Deuxième piège · Exemple 7
- [x] Oui
- [ ] Non
Exemple : $\begin{pmatrix} 0 & -1 \\ 0 & 5 \end{pmatrix}\begin{pmatrix} 2 & -3 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$. Contrairement aux réels, « produit nul » ne veut pas dire « un des facteurs est nul ».

## Les 3 propriétés du produit de matrices
@ § 2.4 · Proposition 2 · 3 propriétés
1. $A(BC) = (AB)C$ : **associativité** ;
2. $A(B + C) = AB + AC$ et $(B + C)A = BA + CA$ : **distributivité** (en gardant l'ordre) ;
3. $A \cdot 0 = 0$ et $0 \cdot A = 0$.

## Qu'est-ce que la matrice identité, et quel est son rôle ?
@ § 2.5 · Proposition 3 · 2 égalités
$I_n$ : carrée, des 1 sur la diagonale, des 0 ailleurs. Elle joue le rôle de 1 (élément neutre du produit) : si $A$ est $n \times p$,
$$I_n A = A \qquad\text{et}\qquad A I_p = A.$$
Attention aux tailles : $I_n$ à gauche, $I_p$ à droite.

## Qu'est-ce que le symbole de Kronecker $\delta_{i,j}$ ?
@ § 2.5 · Preuve de la Proposition 3 · 2 cas
$\delta_{i,j} = 1$ si $i = j$, $0$ si $i \neq j$. C'est le coefficient $(i,j)$ de l'identité : $I_n = (\delta_{i,j})$. Il sert à écrire les preuves avec des $\sum$ (dans $\sum_k a_{ik}\delta_{kj}$, seul le terme $k = j$ reste).

## Comment définit-on les puissances $A^p$ d'une matrice carrée ?
@ § 2.6 · Définition 6 · 2 points
1. $A^0 = I_n$ ;
2. $A^{p+1} = A^p \times A$ pour tout $p \in \mathbb{N}$.

Donc $A^p = A \times \cdots \times A$ ($p$ facteurs). Seulement pour une matrice **carrée**. Méthode : calculer $A^2, A^3$, conjecturer, prouver par récurrence (Exemple 9).

## Que vaut $(A + B)^2$ en général ?
@ § 2.7 · Formule du binôme · 1 formule
$$(A + B)^2 = A^2 + AB + BA + B^2,$$
et **pas** $A^2 + 2AB + B^2$, sauf si $AB = BA$.

## Formule du binôme pour les matrices
@ § 2.7 · Proposition 4 · 1 condition
Si $A$ et $B$ **commutent** ($AB = BA$), alors pour tout $p \geqslant 0$ :
$$(A + B)^p = \sum_{k=0}^{p} \binom{p}{k} A^{p-k} B^k.$$
Sans $AB = BA$, la formule est fausse.

## Méthode pour calculer $A^p$ quand $A = I + N$ avec $N$ nilpotente
@ § 2.7 · Exemple 10 · 3 étapes
1. Écrire $A = I + N$ ; $I$ commute avec tout, donc le binôme s'applique.
2. $N$ **nilpotente** : $N^k = 0$ à partir d'un certain $k$ (calculer $N^2, N^3$…).
3. La somme s'arrête : par exemple si $N^4 = 0$, $A^p = I + pN + \binom{p}{2}N^2 + \binom{p}{3}N^3$.

## Peut-on appliquer la formule du binôme à $(I_n + N)^p$, pour n'importe quelle $N \in M_n(\mathbb{K})$ ?
@ § 2.7 · Proposition 4 · application
- [x] Oui, toujours
- [ ] Seulement si $N$ est nilpotente
- [ ] Non, le produit n'est pas commutatif
$I_n N = N = N I_n$ : l'identité commute avec toutes les matrices. La nilpotence ne sert qu'à **arrêter** la somme.
