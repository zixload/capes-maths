---
titre: Puissances et formule du binôme
chapitre: 8 · Matrices (mini-exercices)
ordre: 5
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 2, n° 3.*

Soient $A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}$ et $B = \begin{pmatrix} 0 & 0 & 0 \\ 2 & 0 & 0 \\ 3 & 1 & 0 \end{pmatrix}$.

1. Calculer $A^p$ et $B^p$ pour tout $p \geqslant 0$.
2. Montrer que $AB = BA$.
3. Calculer $(A + B)^p$.

## Corrigé
**1.** $A = 2I_3$, donc $A^p = 2^p I_3$ (vrai aussi pour $p = 0$ : $A^0 = I_3$).

$B^2 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 2 & 0 & 0 \end{pmatrix}$ et $B^3 = B^2 B = 0$. Bilan : $B^0 = I_3$, $B^1 = B$, $B^2$ ci-dessus, $B^p = 0$ pour tout $p \geqslant 3$ ($B$ est **nilpotente**).

**2.** $AB = (2I_3)B = 2B$ et $BA = B(2I_3) = 2B$, donc $AB = BA$.

**3.** $A$ et $B$ commutent, donc la formule du binôme (Proposition 4) s'applique :
$$(A + B)^p = \sum_{k=0}^{p} \binom{p}{k} A^{p-k} B^k = 2^p I_3 + p\,2^{p-1} B + \frac{p(p-1)}{2}\,2^{p-2} B^2,$$
car $B^k = 0$ dès que $k \geqslant 3$. En lisant les coefficients :
$$(A + B)^p = \begin{pmatrix} 2^p & 0 & 0 \\ p\,2^p & 2^p & 0 \\ p(p+5)\,2^{p-2} & p\,2^{p-1} & 2^p \end{pmatrix}.$$
(Coefficient $(3,1)$ : $3p\,2^{p-1} + p(p-1)\,2^{p-2} = p\,2^{p-2}(6 + p - 1)$.)

**Vérification** pour $p = 1$ : on retrouve $\begin{pmatrix} 2 & 0 & 0 \\ 2 & 2 & 0 \\ 3 & 1 & 2 \end{pmatrix} = A + B$ ✓.

## À surveiller
- La formule du binôme exige $AB = BA$ : toujours le **montrer** avant de l'utiliser.
- En général $(A + B)^2 = A^2 + AB + BA + B^2$, pas $A^2 + 2AB + B^2$.
- Vérifier le résultat sur $p = 1$ ou $p = 2$ : un seul cas suffit à trahir une erreur.
