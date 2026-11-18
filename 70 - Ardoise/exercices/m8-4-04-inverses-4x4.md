---
titre: Inverser deux matrices 4 × 4
chapitre: 8 · Matrices (mini-exercices)
ordre: 12
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 4, n° 3 (troisième et quatrième matrices).*

Calculer l'inverse des matrices
$$C = \begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 2 & -2 & 0 \\ -1 & 2 & 0 & 1 \\ 0 & 2 & 1 & 3 \end{pmatrix} \qquad\text{et}\qquad D = \begin{pmatrix} 2 & 1 & 1 & 1 \\ 1 & 0 & 0 & 1 \\ 0 & 1 & -1 & 2 \\ 0 & 1 & 1 & 0 \end{pmatrix}.$$

## Corrigé
Même méthode : $(C \mid I_4) \to (I_4 \mid C^{-1})$.

**Matrice $C$.** Début : $L_3 \leftarrow L_3 + L_1$ (seul zéro à créer en colonne 1), puis $L_2 \leftarrow \frac12 L_2$, puis $L_3 \leftarrow L_3 - 2L_2$ et $L_4 \leftarrow L_4 - 2L_2$, etc.
$$C^{-1} = \begin{pmatrix} \frac12 & \frac13 & -\frac12 & \frac16 \\ \frac12 & \frac16 & \frac12 & -\frac16 \\ \frac12 & -\frac13 & \frac12 & -\frac16 \\ -\frac12 & 0 & -\frac12 & \frac12 \end{pmatrix} = \frac16\begin{pmatrix} 3 & 2 & -3 & 1 \\ 3 & 1 & 3 & -1 \\ 3 & -2 & 3 & -1 \\ -3 & 0 & -3 & 3 \end{pmatrix}.$$

**Matrice $D$.** Début conseillé : $L_1 \leftrightarrow L_2$ pour avoir le pivot 1, puis $L_2 \leftarrow L_2 - 2L_1$.
$$D^{-1} = \begin{pmatrix} 1 & -1 & 0 & -1 \\ 1 & -2 & \frac12 & -\frac12 \\ -1 & 2 & -\frac12 & \frac32 \\ -1 & 2 & 0 & 1 \end{pmatrix}.$$

**Vérification** : ligne 1 de $D$ · colonne 1 de $D^{-1}$ $= 2 + 1 - 1 - 1 = 1$ ✓ ; ligne 1 de $D$ · colonne 2 $= -2 - 2 + 2 + 2 = 0$ ✓.

## À surveiller
- En $4 \times 4$, les erreurs viennent de la longueur, pas de la difficulté : écrire les 8 colonnes à chaque étape, numéroter les opérations.
- Les fractions arrivent vite : choisir un pivot égal à 1 quand c'est possible (échange de lignes).
- Vérifier au moins une ligne complète de $DD^{-1}$.
