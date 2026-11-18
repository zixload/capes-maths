---
paquet: Matrices (partie 6 : triangulaires, transposée, trace, symétriques)
chapitre: 8 · Matrices
ordre: 3
---
## Matrice triangulaire inférieure, triangulaire supérieure
@ § 6.1 · 2 définitions
Pour $A$ carrée :
- **triangulaire inférieure** : les coefficients **au-dessus** de la diagonale sont nuls, $i < j \Rightarrow a_{ij} = 0$ ;
- **triangulaire supérieure** : les coefficients **en dessous** sont nuls, $i > j \Rightarrow a_{ij} = 0$.

## Matrice diagonale
@ § 6.1 · 1 définition
Triangulaire inférieure **et** supérieure : $i \neq j \Rightarrow a_{ij} = 0$. Seule la diagonale peut être non nulle.

## Puissances d'une matrice diagonale
@ § 6.1 · Exemple 18 · 1 formule
Si $D = \operatorname{diag}(\alpha_1, \ldots, \alpha_n)$, alors
$$D^p = \operatorname{diag}(\alpha_1^p, \ldots, \alpha_n^p).$$
On élève chaque coefficient diagonal à la puissance $p$ (preuve par récurrence). C'est ce qui rendra la diagonalisation utile.

## Quand une matrice triangulaire est-elle inversible ?
@ § 6.1 · Théorème 4 · 1 condition
Si et seulement si **tous ses coefficients diagonaux sont non nuls**.
(Si oui, elle est déjà échelonnée et sa réduite est $I_n$ ; sinon, une colonne n'aura pas de pivot.)

## $A = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 0 & 5 \\ 0 & 0 & 4 \end{pmatrix}$ est-elle inversible ?
@ § 6.1 · Théorème 4 · application
- [ ] Oui
- [x] Non
$A$ est triangulaire supérieure et son coefficient diagonal $a_{22}$ est nul.

## Transposée d'une matrice
@ § 6.2 · Définition 10 · 2 points
Si $A$ est $n \times p$, $A^T$ (ou ${}^tA$) est $p \times n$ et
$$(A^T)_{ij} = a_{ji}.$$
Les **lignes** de $A$ deviennent les **colonnes** de $A^T$.

## Les 5 règles de la transposition
@ § 6.2 · Théorème 5 · 5 règles
1. $(A + B)^T = A^T + B^T$ ;
2. $(\alpha A)^T = \alpha A^T$ ;
3. $(A^T)^T = A$ ;
4. $(AB)^T = B^T A^T$ (**ordre inversé**) ;
5. si $A$ est inversible, $A^T$ aussi et $(A^T)^{-1} = (A^{-1})^T$.

## Que vaut $(AB)^T$ ?
@ § 6.2 · Théorème 5 · règle 4
- [ ] $A^T B^T$
- [x] $B^T A^T$
- [ ] $AB$
L'ordre s'inverse, comme pour $(AB)^{-1} = B^{-1}A^{-1}$. D'ailleurs $A^TB^T$ n'est même pas toujours défini.

## Trace d'une matrice carrée
@ § 6.3 · Définition 11 · 1 formule
La somme des coefficients diagonaux :
$$\operatorname{tr} A = a_{11} + a_{22} + \cdots + a_{nn}.$$
Seulement pour une matrice **carrée**.

## Les 4 propriétés de la trace
@ § 6.3 · Théorème 6 · 4 propriétés
1. $\operatorname{tr}(A + B) = \operatorname{tr} A + \operatorname{tr} B$ ;
2. $\operatorname{tr}(\alpha A) = \alpha \operatorname{tr} A$ ;
3. $\operatorname{tr}(A^T) = \operatorname{tr} A$ ;
4. $\operatorname{tr}(AB) = \operatorname{tr}(BA)$, même si $AB \neq BA$.

## Laquelle de ces égalités est toujours vraie pour $A, B \in M_n(\mathbb{K})$ ?
@ § 6.3 · Théorème 6 · application
- [ ] $\operatorname{tr}(AB) = \operatorname{tr} A \times \operatorname{tr} B$
- [x] $\operatorname{tr}(AB) = \operatorname{tr}(BA)$
- [ ] $AB = BA$
La trace n'est **pas** multiplicative (contre-exemple : $A = B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $\operatorname{tr}(AB) = 2$ mais $\operatorname{tr} A \operatorname{tr} B = 0$).

## Matrice symétrique
@ § 6.4 · Définition 12 · 1 condition
$A$ carrée est symétrique si $A = A^T$, c'est-à-dire $a_{ij} = a_{ji}$ pour tous $i, j$ : les coefficients sont symétriques par rapport à la diagonale.

## Pourquoi $BB^T$ est-elle toujours symétrique ?
@ § 6.4 · Exemple 22 · 1 calcul
$$(BB^T)^T = (B^T)^T B^T = BB^T,$$
avec la règle $(AB)^T = B^TA^T$ et $(B^T)^T = B$. Idem pour $B^TB$. ($B$ n'a même pas besoin d'être carrée.)

## Matrice antisymétrique
@ § 6.5 · Définition 13 · 1 condition + 1 conséquence
$A$ carrée est antisymétrique si $A^T = -A$, c'est-à-dire $a_{ij} = -a_{ji}$.
Conséquence : la diagonale est **nulle** ($a_{ii} = -a_{ii}$ donc $a_{ii} = 0$).

## Décomposition d'une matrice en symétrique + antisymétrique
@ § 6.5 · Exemple 24 · 2 formules
Toute matrice carrée $A$ s'écrit $A = S + T$ avec
$$S = \tfrac12(A + A^T)\ \text{(symétrique)}, \qquad T = \tfrac12(A - A^T)\ \text{(antisymétrique)}.$$
Cette décomposition est unique (une matrice à la fois symétrique et antisymétrique est nulle).
