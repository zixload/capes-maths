---
titre: Inverser deux matrices 3 × 3 par la méthode de Gauss
chapitre: 8 · Matrices (mini-exercices)
ordre: 11
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 4, n° 3 (deux premières matrices).*

Calculer l'inverse des matrices
$$A = \begin{pmatrix} 1 & 3 & 0 \\ 2 & 1 & -1 \\ -2 & 1 & 1 \end{pmatrix} \qquad\text{et}\qquad B = \begin{pmatrix} 2 & -2 & 1 \\ 3 & 0 & 5 \\ 1 & 1 & 2 \end{pmatrix}.$$

## Corrigé
On part de $(A \mid I)$ et on fait les mêmes opérations des deux côtés jusqu'à $(I \mid A^{-1})$.

**Matrice $A$.**
- $L_2 \leftarrow L_2 - 2L_1$ : $(0,\ -5,\ -1 \mid -2,\ 1,\ 0)$ ; $L_3 \leftarrow L_3 + 2L_1$ : $(0,\ 7,\ 1 \mid 2,\ 0,\ 1)$.
- $L_2 \leftarrow -\frac15 L_2$ : $(0,\ 1,\ \frac15 \mid \frac25,\ -\frac15,\ 0)$.
- $L_3 \leftarrow L_3 - 7L_2$ : $(0,\ 0,\ -\frac25 \mid -\frac45,\ \frac75,\ 1)$, puis $L_3 \leftarrow -\frac52 L_3$ : $(0,\ 0,\ 1 \mid 2,\ -\frac72,\ -\frac52)$.
- On remonte : $L_2 \leftarrow L_2 - \frac15 L_3$ : $(0,\ 1,\ 0 \mid 0,\ \frac12,\ \frac12)$ ; $L_1 \leftarrow L_1 - 3L_2$ : $(1,\ 0,\ 0 \mid 1,\ -\frac32,\ -\frac32)$.
$$A^{-1} = \begin{pmatrix} 1 & -\frac32 & -\frac32 \\ 0 & \frac12 & \frac12 \\ 2 & -\frac72 & -\frac52 \end{pmatrix} = \frac12\begin{pmatrix} 2 & -3 & -3 \\ 0 & 1 & 1 \\ 4 & -7 & -5 \end{pmatrix}.$$

**Matrice $B$.** On commence par $L_1 \leftrightarrow L_3$ pour avoir un pivot égal à 1.
- $(1,\ 1,\ 2 \mid 0,\ 0,\ 1)$ ; $L_2 \leftarrow L_2 - 3L_1$ : $(0,\ -3,\ -1 \mid 0,\ 1,\ -3)$ ; $L_3 \leftarrow L_3 - 2L_1$ : $(0,\ -4,\ -3 \mid 1,\ 0,\ -2)$.
- $L_2 \leftarrow -\frac13 L_2$ : $(0,\ 1,\ \frac13 \mid 0,\ -\frac13,\ 1)$.
- $L_3 \leftarrow L_3 + 4L_2$ : $(0,\ 0,\ -\frac53 \mid 1,\ -\frac43,\ 2)$, puis $L_3 \leftarrow -\frac35 L_3$ : $(0,\ 0,\ 1 \mid -\frac35,\ \frac45,\ -\frac65)$.
- $L_2 \leftarrow L_2 - \frac13 L_3$ : $(0,\ 1,\ 0 \mid \frac15,\ -\frac35,\ \frac75)$ ; $L_1 \leftarrow L_1 - L_2 - 2L_3$ : $(1,\ 0,\ 0 \mid 1,\ -1,\ 2)$.
$$B^{-1} = \begin{pmatrix} 1 & -1 & 2 \\ \frac15 & -\frac35 & \frac75 \\ -\frac35 & \frac45 & -\frac65 \end{pmatrix} = \frac15\begin{pmatrix} 5 & -5 & 10 \\ 1 & -3 & 7 \\ -3 & 4 & -6 \end{pmatrix}.$$

**Vérification** (une ligne suffit à attraper beaucoup d'erreurs) : ligne 1 de $B$ · colonne 1 de $B^{-1}$ $= 2 \times 1 + (-2) \times \frac15 + 1 \times (-\frac35) = 2 - \frac25 - \frac35 = 1$ ✓.

## À surveiller
- **Tout** ce qu'on fait à gauche, on le fait à droite, y compris les échanges de lignes.
- Signes en remplaçant (ton erreur du 13/11) : écrire chaque produit, par ex. $1 - 7 \times \frac15 = -\frac25$.
- Finir par une vérification $AA^{-1} = I$, au moins sur une ligne.
