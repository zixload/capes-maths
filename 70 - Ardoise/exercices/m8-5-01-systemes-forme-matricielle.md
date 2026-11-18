---
titre: Systèmes sous forme matricielle AX = B
chapitre: 8 · Matrices (mini-exercices)
ordre: 14
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 5, n° 1.*

Écrire les systèmes suivants sous la forme $AX = B$, puis les résoudre en inversant la matrice $A$ **quand c'est possible**. Si ça ne l'est pas, expliquer pourquoi et résoudre autrement.
$$\text{(1)}\ \begin{cases} 2x + 4y = 7 \\ -2x + 3y = -14 \end{cases} \qquad \text{(2)}\ \begin{cases} x + z = 1 \\ -2y + 3z = 1 \\ x + z = 1 \end{cases} \qquad \text{(3)}\ \begin{cases} x + t = \alpha \\ x - 2y = \beta \\ x + y + t = 2 \\ y + t = 4 \end{cases}$$

## Corrigé
**(1)** $A = \begin{pmatrix} 2 & 4 \\ -2 & 3 \end{pmatrix}$, $X = \begin{pmatrix} x \\ y \end{pmatrix}$, $B = \begin{pmatrix} 7 \\ -14 \end{pmatrix}$. $ad - bc = 6 + 8 = 14 \neq 0$, donc
$$A^{-1} = \frac{1}{14}\begin{pmatrix} 3 & -4 \\ 2 & 2 \end{pmatrix}, \qquad X = A^{-1}B = \frac{1}{14}\begin{pmatrix} 21 + 56 \\ 14 - 28 \end{pmatrix} = \begin{pmatrix} \frac{11}{2} \\ -1 \end{pmatrix}.$$
Vérification : $11 - 4 = 7$ ✓ ; $-11 - 3 = -14$ ✓.

**(2)** $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & -2 & 3 \\ 1 & 0 & 1 \end{pmatrix}$, $B = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$. La ligne 3 est égale à la ligne 1 : $L_3 \leftarrow L_3 - L_1$ donne une ligne nulle, la forme échelonnée réduite n'est pas $I_3$, donc **$A$ n'est pas inversible** (Théorème 3). *(Le livre a sans doute une coquille ici.)* On résout par le pivot : il reste $x + z = 1$ et $-2y + 3z = 1$, avec $z$ libre :
$$\mathcal{S} = \left\{ \left(1 - z,\ \tfrac{3z - 1}{2},\ z\right) \ \middle|\ z \in \mathbb{R} \right\}.$$
Une infinité de solutions : cohérent avec « pas inversible → aucune ou une infinité ».

**(3)** L'inconnue $z$ n'apparaît pas : il y a 4 équations et 3 inconnues $x, y, t$. $A = \begin{pmatrix} 1 & 0 & 1 \\ 1 & -2 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ est $4 \times 3$, **pas carrée** : on ne peut pas parler de son inverse. *(Autre coquille probable du livre.)* Par substitution : (1) donne $x = \alpha - t$ ; dans (3), $\alpha - t + y + t = 2$ donc $y = 2 - \alpha$ ; (4) donne $t = 4 - y = 2 + \alpha$ ; donc $x = -2$. Reste (2) : $x - 2y = -2 - 4 + 2\alpha$ doit valoir $\beta$.
- Si $\beta = 2\alpha - 6$ : une seule solution, $(x, y, t) = (-2,\ 2 - \alpha,\ 2 + \alpha)$.
- Sinon : aucune solution.

## À surveiller
- Avant d'écrire $X = A^{-1}B$, vérifier que $A$ est **carrée** et **inversible**.
- Paramètre : écrire $\mathcal{S}$ avec **un seul** paramètre et « $| z \in \mathbb{R}$ » (ton erreur du 13/11 : ensemble circulaire et « $| z \in \mathbb{R}$ » oublié).
- Vérifier la solution dans **toutes** les équations.
