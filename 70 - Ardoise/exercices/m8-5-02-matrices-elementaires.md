---
titre: Écrire des matrices élémentaires 4 × 4 et leurs inverses
chapitre: 8 · Matrices (mini-exercices)
ordre: 15
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 5, n° 2.*

1. Écrire les matrices $4 \times 4$ correspondant aux opérations élémentaires $L_2 \leftarrow \frac13 L_2$, $L_3 \leftarrow L_3 - \frac14 L_2$, $L_1 \leftrightarrow L_4$.
2. Sans calculs, écrire leurs inverses.
3. Écrire la matrice $4 \times 4$ de l'opération $L_1 \leftarrow L_1 - 2L_3 + 3L_4$.

## Corrigé
Règle : la matrice d'une opération = **l'opération appliquée à $I_4$**.

**1.**
$$E_{L_2 \leftarrow \frac13 L_2} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & \frac13 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix},\quad E_{L_3 \leftarrow L_3 - \frac14 L_2} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & -\frac14 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix},\quad E_{L_1 \leftrightarrow L_4} = \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix}.$$
Le $-\frac14$ est en position $(3, 2)$ : ligne modifiée 3, ligne utilisée 2.

**2.** L'inverse d'une matrice élémentaire est la matrice de l'**opération inverse** :
- $L_2 \leftarrow 3L_2$ : même matrice avec $3$ à la place de $\frac13$ ;
- $L_3 \leftarrow L_3 + \frac14 L_2$ : même matrice avec $+\frac14$ en $(3,2)$ ;
- $L_1 \leftrightarrow L_4$ : elle-même ($E^2 = I_4$).

**3.** On ajoute à la ligne 1 de $I_4$ : $-2$ fois la ligne 3 et $3$ fois la ligne 4 :
$$\begin{pmatrix} 1 & 0 & -2 & 3 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}.$$
(C'est le produit $E_{L_1 \leftarrow L_1 - 2L_3}\,E_{L_1 \leftarrow L_1 + 3L_4}$ : deux opérations élémentaires à la suite.)

## À surveiller
- Position du coefficient pour $L_i \leftarrow L_i + \lambda L_j$ : **ligne $i$, colonne $j$**. Ne pas inverser.
- Multiplier à **gauche** par $E$ agit sur les **lignes** de $A$.
