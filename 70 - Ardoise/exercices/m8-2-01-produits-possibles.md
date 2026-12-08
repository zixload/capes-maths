---
titre: Quels produits sont possibles ?
chapitre: 8 · Matrices (mini-exercices)
ordre: 3
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 2, n° 1.*

Soient
$$A = \begin{pmatrix} 0 & 2 & -2 \\ 6 & -4 & 0 \end{pmatrix},\quad B = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 1 & 0 \\ 2 & -2 & -3 \end{pmatrix},\quad C = \begin{pmatrix} 8 & 2 \\ -3 & 2 \\ -5 & 5 \end{pmatrix},\quad D = \begin{pmatrix} 5 \\ 2 \\ -1 \end{pmatrix},\quad E = \begin{pmatrix} x & y & z \end{pmatrix}.$$
Quels produits de deux de ces matrices sont possibles ? Les calculer.

## Corrigé
Tailles : $A$ : $2 \times 3$ ; $B$ : $3 \times 3$ ; $C$ : $3 \times 2$ ; $D$ : $3 \times 1$ ; $E$ : $1 \times 3$.
$MN$ existe si et seulement si **nombre de colonnes de $M$ = nombre de lignes de $N$** ; $MN$ a alors les lignes de $M$ et les colonnes de $N$.

Les matrices à 3 colonnes ($A$, $B$, $E$) multiplient celles à 3 lignes ($B$, $C$, $D$) ; celle à 2 colonnes ($C$) multiplie celle à 2 lignes ($A$) ; celle à 1 colonne ($D$) multiplie celle à 1 ligne ($E$). Soit **10 produits** :

- $AB = \begin{pmatrix} -4 & 6 & 6 \\ 12 & 2 & 0 \end{pmatrix}$ ; $AC = \begin{pmatrix} 4 & -6 \\ 60 & 4 \end{pmatrix}$ ; $AD = \begin{pmatrix} 6 \\ 22 \end{pmatrix}$.
- $B^2 = \begin{pmatrix} 4 & 3 & 0 \\ 0 & 1 & 0 \\ -2 & 6 & 9 \end{pmatrix}$ ; $BC = \begin{pmatrix} 13 & 6 \\ -3 & 2 \\ 37 & -15 \end{pmatrix}$ ; $BD = \begin{pmatrix} 12 \\ 2 \\ 9 \end{pmatrix}$.
- $CA = \begin{pmatrix} 12 & 8 & -16 \\ 12 & -14 & 6 \\ 30 & -30 & 10 \end{pmatrix}$.
- $EB = \begin{pmatrix} 2x + 2z & x + y - 2z & -3z \end{pmatrix}$.
- $EC = \begin{pmatrix} 8x - 3y - 5z & 2x + 2y + 5z \end{pmatrix}$ ; $ED = \begin{pmatrix} 5x + 2y - z \end{pmatrix}$.
- $DE = \begin{pmatrix} 5x & 5y & 5z \\ 2x & 2y & 2z \\ -x & -y & -z \end{pmatrix}$.

Exemple : coefficient $(1,1)$ de $AB$ = ligne 1 de $A$ · colonne 1 de $B$ = $0 \times 2 + 2 \times 0 + (-2) \times 2 = -4$.

## À surveiller
- $AC$ est $2 \times 2$ mais $CA$ est $3 \times 3$ : le produit n'est pas commutatif, les tailles peuvent même différer.
- $ED$ est un nombre (matrice $1 \times 1$), $DE$ une matrice $3 \times 3$ : ne pas les confondre.
- Écrire chaque produit de coefficients avec ses signes avant d'additionner.
