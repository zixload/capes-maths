---
titre: Inverses de deux matrices 2 × 2 et de leurs produits
chapitre: 8 · Matrices (mini-exercices)
ordre: 6
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 3, n° 1.*

Soient $A = \begin{pmatrix} -1 & -2 \\ 3 & 4 \end{pmatrix}$ et $B = \begin{pmatrix} 2 & 1 \\ 5 & 3 \end{pmatrix}$. Calculer $A^{-1}$, $B^{-1}$, $(AB)^{-1}$, $(BA)^{-1}$, $A^{-2}$.

## Corrigé
**$A^{-1}$.** On cherche $X = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ avec $AX = I$, comme dans l'exemple 11 du cours :
$$\begin{cases} -a - 2c = 1 \\ 3a + 4c = 0 \end{cases} \quad\text{et}\quad \begin{cases} -b - 2d = 0 \\ 3b + 4d = 1 \end{cases}$$
d'où $a = 2$, $c = -\frac32$, $b = 1$, $d = -\frac12$ :
$$A^{-1} = \begin{pmatrix} 2 & 1 \\ -\frac32 & -\frac12 \end{pmatrix}.$$
On vérifie aussi $A^{-1}A = I$ ✓. (Avec la formule du § 4 : $\det = (-1)(4) - (-2)(3) = 2$, $A^{-1} = \frac12\begin{pmatrix} 4 & 2 \\ -3 & -1 \end{pmatrix}$.)

**$B^{-1}$.** De même : $B^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}$ (vérification : $BB^{-1} = I$ ✓).

**$(AB)^{-1}$.** Par la Proposition 7, $(AB)^{-1} = B^{-1}A^{-1}$ (**ordre inversé**) :
$$(AB)^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}\begin{pmatrix} 2 & 1 \\ -\frac32 & -\frac12 \end{pmatrix} = \begin{pmatrix} \frac{15}{2} & \frac72 \\ -13 & -6 \end{pmatrix}.$$

**$(BA)^{-1}$** $= A^{-1}B^{-1} = \begin{pmatrix} 1 & 0 \\ -2 & \frac12 \end{pmatrix}.$

**$A^{-2}$** $= (A^{-1})^2 = \begin{pmatrix} \frac52 & \frac32 \\ -\frac94 & -\frac54 \end{pmatrix}.$

## À surveiller
- $(AB)^{-1} = B^{-1}A^{-1}$, pas $A^{-1}B^{-1}$ : pense aux chaussettes et aux chaussures, on enlève d'abord la dernière mise.
- Vérifier chaque inverse par un produit : c'est rapide et ça attrape les erreurs de signe.
