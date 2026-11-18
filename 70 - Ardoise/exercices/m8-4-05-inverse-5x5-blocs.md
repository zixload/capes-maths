---
titre: Inverser une matrice 5 × 5 qui se découpe en deux blocs
chapitre: 8 · Matrices (mini-exercices)
ordre: 13
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 4, n° 3 (dernière matrice).*

Calculer l'inverse de
$$E = \begin{pmatrix} 1 & 1 & 1 & 0 & 0 \\ 0 & 1 & 2 & 0 & 0 \\ -1 & 1 & 2 & 0 & 0 \\ 0 & 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 5 & 3 \end{pmatrix}.$$

## Corrigé
**Observation** : les trois premières lignes n'ont des coefficients que dans les colonnes 1 à 3, les deux dernières que dans les colonnes 4 et 5. Les opérations de Gauss sur les lignes 1-3 ne touchent jamais les lignes 4-5, et inversement : on inverse séparément les deux **blocs**
$$P = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ -1 & 1 & 2 \end{pmatrix} \qquad\text{et}\qquad Q = \begin{pmatrix} 2 & 1 \\ 5 & 3 \end{pmatrix}.$$

- $Q$ : $ad - bc = 6 - 5 = 1$, donc $Q^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}$.
- $P$ : Gauss sur $(P \mid I_3)$ : $L_3 \leftarrow L_3 + L_1$ donne $(0,\ 2,\ 3 \mid 1,\ 0,\ 1)$ ; $L_3 \leftarrow L_3 - 2L_2$ donne $(0,\ 0,\ -1 \mid 1,\ -2,\ 1)$ ; $L_3 \leftarrow -L_3$ : $(0,\ 0,\ 1 \mid -1,\ 2,\ -1)$ ; puis on remonte. On obtient $P^{-1} = \begin{pmatrix} 0 & 1 & -1 \\ 2 & -3 & 2 \\ -1 & 2 & -1 \end{pmatrix}$.

D'où
$$E^{-1} = \begin{pmatrix} 0 & 1 & -1 & 0 & 0 \\ 2 & -3 & 2 & 0 & 0 \\ -1 & 2 & -1 & 0 & 0 \\ 0 & 0 & 0 & 3 & -1 \\ 0 & 0 & 0 & -5 & 2 \end{pmatrix}.$$

**Vérification** : ligne 1 de $P$ · colonne 1 de $P^{-1}$ $= 0 + 2 - 1 = 1$ ✓ ; ligne 3 de $P$ · colonne 3 de $P^{-1}$ $= 1 + 2 - 2 = 1$ ✓.

## À surveiller
- Repérer la structure par blocs **avant** de se lancer : on passe d'un $5 \times 5$ à un $3 \times 3$ et un $2 \times 2$.
- Les zéros hors des blocs restent des zéros dans l'inverse.
