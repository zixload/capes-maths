---
titre: Inverses de matrices 2 × 2, dont une avec paramètre
chapitre: 8 · Matrices (mini-exercices)
ordre: 9
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 4, n° 1.*

Si possible, calculer l'inverse des matrices :
$$\begin{pmatrix} 3 & 1 \\ 7 & 2 \end{pmatrix},\qquad \begin{pmatrix} 2 & -3 \\ -5 & 4 \end{pmatrix},\qquad \begin{pmatrix} 0 & 2 \\ 3 & 0 \end{pmatrix},\qquad \begin{pmatrix} \alpha + 1 & 1 \\ 2 & \alpha \end{pmatrix}.$$

## Corrigé
Formule (Proposition 9) : si $ad - bc \neq 0$, $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ (on échange la diagonale, on change le signe de l'autre).

- $ad - bc = 6 - 7 = -1$ : $\begin{pmatrix} 3 & 1 \\ 7 & 2 \end{pmatrix}^{-1} = -\begin{pmatrix} 2 & -1 \\ -7 & 3 \end{pmatrix} = \begin{pmatrix} -2 & 1 \\ 7 & -3 \end{pmatrix}$.
- $ad - bc = 8 - 15 = -7$ : $\begin{pmatrix} 2 & -3 \\ -5 & 4 \end{pmatrix}^{-1} = -\frac17\begin{pmatrix} 4 & 3 \\ 5 & 2 \end{pmatrix} = \begin{pmatrix} -\frac47 & -\frac37 \\ -\frac57 & -\frac27 \end{pmatrix}$.
- $ad - bc = 0 - 6 = -6$ : $\begin{pmatrix} 0 & 2 \\ 3 & 0 \end{pmatrix}^{-1} = -\frac16\begin{pmatrix} 0 & -2 \\ -3 & 0 \end{pmatrix} = \begin{pmatrix} 0 & \frac13 \\ \frac12 & 0 \end{pmatrix}$.
- $ad - bc = (\alpha + 1)\alpha - 2 = \alpha^2 + \alpha - 2 = (\alpha - 1)(\alpha + 2)$.
  - Si $\alpha \neq 1$ et $\alpha \neq -2$ : inversible et $\begin{pmatrix} \alpha + 1 & 1 \\ 2 & \alpha \end{pmatrix}^{-1} = \dfrac{1}{(\alpha - 1)(\alpha + 2)}\begin{pmatrix} \alpha & -1 \\ -2 & \alpha + 1 \end{pmatrix}$.
  - Si $\alpha = 1$ ou $\alpha = -2$ : la formule ne s'applique pas. Pour $\alpha = 1$, la matrice $\begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}$ a deux lignes égales : son échelonnée réduite a une ligne nulle, donc elle n'est pas inversible (Théorème 3). Idem pour $\alpha = -2$ : $\begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}$, $L_2 = -2L_1$.

## À surveiller
- La Proposition 9 dit « si $ad - bc \neq 0$ alors inversible ». Pour conclure « non inversible » quand $ad - bc = 0$, il faut un argument (lignes proportionnelles → ligne nulle → Théorème 3).
- Discussion sur un paramètre : factoriser $ad - bc$ et traiter **à part** les valeurs qui l'annulent.
- Signes : $-\frac17 \times (-3)$… écrire chaque coefficient.
