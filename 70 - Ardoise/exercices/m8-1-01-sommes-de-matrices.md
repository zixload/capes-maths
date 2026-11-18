---
titre: Sommes et combinaisons de matrices
chapitre: 8 · Matrices (mini-exercices)
ordre: 1
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 1, n° 1.*

Soient
$$A = \begin{pmatrix} -7 & 2 \\ 0 & -1 \\ 1 & -4 \end{pmatrix},\quad B = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 3 & 1 \\ 3 & 2 & 1 \end{pmatrix},\quad C = \begin{pmatrix} 21 & -6 \\ 0 & 3 \\ -3 & 12 \end{pmatrix},\quad D = \frac{1}{2}\begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix},\quad E = \begin{pmatrix} 1 & 2 \\ -3 & 0 \\ -8 & 6 \end{pmatrix}.$$

1. Calculer toutes les sommes possibles de deux de ces matrices.
2. Calculer $3A + 2C$ et $5B - 4D$.
3. Trouver $\alpha$ tel que $A - \alpha C$ soit la matrice nulle.

## Corrigé
**1.** Une somme n'existe que pour deux matrices **de même taille**. $A$, $C$, $E$ sont $3 \times 2$ ; $B$, $D$ sont $3 \times 3$. Sommes possibles (la somme est commutative : $C + A = A + C$, etc.) :
$$A + C = \begin{pmatrix} 14 & -4 \\ 0 & 2 \\ -2 & 8 \end{pmatrix},\quad A + E = \begin{pmatrix} -6 & 4 \\ -3 & -1 \\ -7 & 2 \end{pmatrix},\quad C + E = \begin{pmatrix} 22 & -4 \\ -3 & 3 \\ -11 & 18 \end{pmatrix},\quad B + D = \begin{pmatrix} \frac32 & 2 & \frac72 \\ 2 & \frac72 & 1 \\ \frac72 & \frac52 & \frac32 \end{pmatrix}.$$
(Plus les sommes d'une matrice avec elle-même : $A + A = 2A$, etc.) $A + B$, $B + C$… ne sont pas définies.

**2.** $3A + 2C = \begin{pmatrix} -21 + 42 & 6 - 12 \\ 0 + 0 & -3 + 6 \\ 3 - 6 & -12 + 24 \end{pmatrix} = \begin{pmatrix} 21 & -6 \\ 0 & 3 \\ -3 & 12 \end{pmatrix} = C.$

$5B - 4D = 5B - 2\begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix} = \begin{pmatrix} 3 & 10 & 13 \\ 10 & 13 & 5 \\ 13 & 8 & 3 \end{pmatrix}.$

**3.** On remarque que $C = -3A$ (chaque coefficient de $C$ vaut $-3$ fois celui de $A$ : $21 = -3 \times (-7)$, $-6 = -3 \times 2$…). Donc $A - \alpha C = A + 3\alpha A = (1 + 3\alpha)A$, qui est nulle si et seulement si $1 + 3\alpha = 0$ (car $A \neq 0$) :
$$\alpha = -\frac{1}{3}.$$
C'est cohérent avec la question 2 : $3A + 2C = C \iff 3A = -C$.

## À surveiller
- Vérifier les tailles **avant** de calculer : pas de somme entre une $3 \times 2$ et une $3 \times 3$.
- $D$ a un facteur $\frac12$ devant : $4D = 2 \times (\text{la matrice entière})$.
- Signes : $-4D$ se retire coefficient par coefficient.
