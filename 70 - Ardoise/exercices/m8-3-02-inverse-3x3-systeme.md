---
titre: Inverse d'une matrice 3 × 3 par un système
chapitre: 8 · Matrices (mini-exercices)
ordre: 7
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 3, n° 2.*

Calculer l'inverse de $A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 1 & 0 & 3 \end{pmatrix}$.

## Corrigé
Au § 3, on n'a pas encore la méthode de Gauss sur $(A \mid I)$ : on résout un système. Pour un second membre quelconque $(a, b, c)$, on résout $A\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} a \\ b \\ c \end{pmatrix}$ :
$$\begin{cases} x = a \\ 2y = b \\ x + 3z = c \end{cases} \iff \begin{cases} x = a \\ y = \frac12 b \\ z = \frac13(c - a) = -\frac13 a + \frac13 c \end{cases}$$
Les coefficients de $a, b, c$ donnent les lignes de l'inverse :
$$A^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \frac12 & 0 \\ -\frac13 & 0 & \frac13 \end{pmatrix}.$$

**Vérification** : $AA^{-1}$, ligne 3 · colonne 1 : $1 \times 1 + 0 + 3 \times (-\frac13) = 0$ ✓ ; ligne 3 · colonne 3 : $3 \times \frac13 = 1$ ✓ (les autres coefficients se vérifient de même).

## À surveiller
- Ce n'est pas « l'inverse de chaque coefficient » : le $1$ en bas à gauche donne $-\frac13$, pas $1$.
- Toujours vérifier $AA^{-1} = I$ (au moins sur la ligne qui pose problème).
