---
titre: Inverse de la matrice A(θ)
chapitre: 8 · Matrices (mini-exercices)
ordre: 10
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 4, n° 2.*

Soit $A(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$. Calculer $A(\theta)^{-1}$.

## Corrigé
$ad - bc = \cos^2\theta - (-\sin\theta)\sin\theta = \cos^2\theta + \sin^2\theta = 1 \neq 0$, donc $A(\theta)$ est inversible pour tout $\theta$ et
$$A(\theta)^{-1} = \begin{pmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{pmatrix}.$$
Comme $\cos(-\theta) = \cos\theta$ et $\sin(-\theta) = -\sin\theta$, c'est exactement $A(-\theta)$ :
$$A(\theta)^{-1} = A(-\theta).$$

*Pour plus tard* : $A(\theta)$ est la matrice de la **rotation** d'angle $\theta$ dans le plan. Son inverse est la rotation d'angle $-\theta$, et on remarque aussi que $A(\theta)^{-1} = A(\theta)^T$ (matrice orthogonale, thème 07 Produit scalaire et espaces euclidiens).

## À surveiller
- $ad - bc$ : attention au double signe moins, $-(-\sin\theta)(\sin\theta) = +\sin^2\theta$.
- Penser à $\cos^2 + \sin^2 = 1$ pour simplifier.
