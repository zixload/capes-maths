---
titre: Déduire l'inverse d'une relation 2A − A² = …
chapitre: 8 · Matrices (mini-exercices)
ordre: 8
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 3, n° 3.*

Soit $A = \begin{pmatrix} -1 & -2 & 0 \\ 2 & 3 & 0 \\ 0 & 0 & 1 \end{pmatrix}$. Calculer $2A - A^2$. Sans calculs, en déduire $A^{-1}$.

## Corrigé
$A^2 = \begin{pmatrix} -3 & -4 & 0 \\ 4 & 5 & 0 \\ 0 & 0 & 1 \end{pmatrix}$, donc $2A - A^2 = \begin{pmatrix} -2 + 3 & -4 + 4 & 0 \\ 4 - 4 & 6 - 5 & 0 \\ 0 & 0 & 2 - 1 \end{pmatrix} = I_3.$

On factorise par $A$ (à gauche, puis à droite) :
$$A(2I_3 - A) = 2A - A^2 = I_3 \quad\text{et}\quad (2I_3 - A)A = 2A - A^2 = I_3.$$
Par définition de l'inverse (Définition 7), $A$ est inversible et
$$A^{-1} = 2I_3 - A = \begin{pmatrix} 3 & 2 & 0 \\ -2 & -1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

## À surveiller
- On factorise $2A$ en $A \cdot 2I_3$, **pas** en « $A \cdot 2$ » : $2 - A$ n'a pas de sens, $2I_3 - A$ oui.
- La définition demande $AB = I$ **et** $BA = I$ : ici les deux sont immédiats, mais il faut les écrire.
- Méthode à retenir : une relation polynomiale du type $A^2 + \alpha A + \beta I = 0$ avec $\beta \neq 0$ donne l'inverse sans calcul. C'est un classique des écrits.
