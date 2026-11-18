---
titre: Forme échelonnée puis échelonnée réduite de trois matrices
chapitre: 8 · Matrices (mini-exercices)
ordre: 16
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 5, n° 3.*

Écrire les matrices suivantes sous forme échelonnée, puis échelonnée réduite :
$$M_1 = \begin{pmatrix} 1 & 2 & 3 \\ 1 & 4 & 0 \\ -2 & -2 & -3 \end{pmatrix},\qquad M_2 = \begin{pmatrix} 1 & 0 & 2 \\ 1 & -1 & 1 \\ 2 & -2 & 3 \end{pmatrix},\qquad M_3 = \begin{pmatrix} 2 & 0 & -2 & 0 \\ 0 & -1 & 1 & 0 \\ 1 & -2 & 1 & 4 \\ -1 & 2 & -1 & -2 \end{pmatrix}.$$

## Corrigé
**$M_1$.** $L_2 \leftarrow L_2 - L_1$ : $(0, 2, -3)$ ; $L_3 \leftarrow L_3 + 2L_1$ : $(0, 2, 3)$ ; $L_3 \leftarrow L_3 - L_2$ : $(0, 0, 6)$.
$$\text{échelonnée : } \begin{pmatrix} 1 & 2 & 3 \\ 0 & 2 & -3 \\ 0 & 0 & 6 \end{pmatrix}, \qquad \text{échelonnée réduite : } I_3.$$
(Trois pivots non nuls → on les ramène à 1 puis on fait des zéros au-dessus : on tombe sur $I_3$, donc $M_1$ est inversible.)

**$M_2$.** $L_2 \leftarrow L_2 - L_1$ : $(0, -1, -1)$ ; $L_3 \leftarrow L_3 - 2L_1$ : $(0, -2, -1)$ ; $L_3 \leftarrow L_3 - 2L_2$ : $(0, 0, 1)$.
$$\text{échelonnée : } \begin{pmatrix} 1 & 0 & 2 \\ 0 & -1 & -1 \\ 0 & 0 & 1 \end{pmatrix}, \qquad \text{échelonnée réduite : } I_3.$$

**$M_3$.** $L_3 \leftarrow L_3 - \frac12 L_1$ : $(0, -2, 2, 4)$ ; $L_4 \leftarrow L_4 + \frac12 L_1$ : $(0, 2, -2, -2)$. Puis $L_3 \leftarrow L_3 - 2L_2$ : $(0, 0, 0, 4)$ ; $L_4 \leftarrow L_4 + 2L_2$ : $(0, 0, 0, -2)$. Puis $L_4 \leftarrow L_4 + \frac12 L_3$ : ligne nulle.
$$\text{échelonnée : } \begin{pmatrix} 2 & 0 & -2 & 0 \\ 0 & -1 & 1 & 0 \\ 0 & 0 & 0 & 4 \\ 0 & 0 & 0 & 0 \end{pmatrix}.$$
Réduction : $L_1 \leftarrow \frac12 L_1$, $L_2 \leftarrow -L_2$, $L_3 \leftarrow \frac14 L_3$ (pivots à 1) ; les colonnes des pivots ont déjà des zéros ailleurs :
$$\text{échelonnée réduite : } \begin{pmatrix} 1 & 0 & -1 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{pmatrix}.$$
La colonne 3 n'a pas de pivot : elle peut garder des coefficients non nuls. $M_3$ n'est pas inversible (ligne nulle).

## À surveiller
- La forme échelonnée n'est pas unique (elle dépend des opérations choisies), la forme échelonnée **réduite** l'est (Théorème 2) : compare-toi sur la réduite.
- Réduite = pivots égaux à 1 **et** seuls non nuls de **leur colonne**. Les colonnes sans pivot ne sont pas concernées.
