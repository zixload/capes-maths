## Partie 2 — Entraînement : fiche Exo7 « Systèmes d'équations linéaires »

*Énoncés de la fiche officielle [[30 - Cours gratuits/25 - Exo7 - Systèmes linéaires (exercices).pdf|25 · Exo7]] (exercices 1 à 5 ; le 6 demande les polynômes et les intégrales, pour plus tard). Corrigés rédigés pour toi, vérifiés par calcul exact.*

### Exercice @N ★★
*Exo7, fiche « Systèmes linéaires », exercice 1.*

1. Résoudre de trois manières différentes le système suivant : par substitution, par la méthode du pivot de Gauss, en inversant la matrice des coefficients. *(La fiche demande aussi les formules de Cramer, qui utilisent les déterminants : à garder pour plus tard.)*
$$\begin{cases} 2x + y = 1 \\ 3x + 7y = -2 \end{cases}$$
2. Choisir la méthode qui paraît la plus rapide pour résoudre, selon les valeurs de $a$, les systèmes suivants :
$$\begin{cases} ax + y = 2 \\ (a^2 + 1)x + 2ay = 1 \end{cases} \qquad\qquad \begin{cases} (a + 1)x + (a - 1)y = 1 \\ (a - 1)x + (a + 1)y = 1 \end{cases}$$

> [!tip]- Indication
> Pour le deuxième système de la question 2, additionne puis soustrais les deux équations.

> [!success]- Corrigé
> 1. **Substitution** : $y = 1 - 2x$, puis $3x + 7(1 - 2x) = -2$, soit $-11x = -9$ : $x = \frac{9}{11}$ et $y = 1 - \frac{18}{11} = -\frac{7}{11}$.
> **Pivot** : $L_2 \leftarrow 2L_2 - 3L_1$ donne $11y = -7$, d'où $y = -\frac7{11}$, puis $2x = 1 - y = \frac{18}{11}$.
> **Inverse** : $A = \begin{pmatrix} 2 & 1 \\ 3 & 7 \end{pmatrix}$, $ad - bc = 11$, $A^{-1} = \frac1{11}\begin{pmatrix} 7 & -1 \\ -3 & 2 \end{pmatrix}$, $X = A^{-1}\begin{pmatrix} 1 \\ -2 \end{pmatrix} = \frac1{11}\begin{pmatrix} 9 \\ -7 \end{pmatrix}$.
> $\mathcal{S} = \left\{\left(\frac9{11}, -\frac7{11}\right)\right\}$. Vérification : $\frac{18 - 7}{11} = 1$ ✓ ; $\frac{27 - 49}{11} = -2$ ✓.
> 2. **Premier système.** $ad - bc = 2a^2 - (a^2 + 1) = a^2 - 1$.
>    - Si $a \neq \pm 1$ : solution unique (formule de l'inverse) $x = \frac{4a - 1}{a^2 - 1}$, $y = -\frac{2a^2 - a + 2}{a^2 - 1}$.
>    - Si $a = 1$ : $x + y = 2$ et $2x + 2y = 1$, soit $x + y = \frac12$ : contradiction, $\mathcal{S} = \varnothing$.
>    - Si $a = -1$ : $-x + y = 2$ et $2x - 2y = 1$, soit $-x + y = -\frac12$ : $\mathcal{S} = \varnothing$.
>
>    **Second système.** La somme donne $2a(x + y) = 2$, la différence $2(x - y) = 0$ : le système équivaut à $a(x + y) = 1$ et $x = y$.
>    - Si $a \neq 0$ : $x = y = \frac{1}{2a}$.
>    - Si $a = 0$ : $x + y$ devrait vérifier $0 = 1$ : $\mathcal{S} = \varnothing$.

> [!warning]- À surveiller
> - Vérifier la solution dans **les deux** équations (ton erreur du 13/11 : pas de vérification).
> - Discussion : traiter **à part** les valeurs qui annulent $ad - bc$ ou par lesquelles on divise.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★
*Exo7, fiche « Systèmes linéaires », exercice 2.*

Résoudre les systèmes suivants :
$$\begin{cases} x + y - z = 0 \\ x - y = 0 \\ x + 4y + z = 0 \end{cases} \qquad \begin{cases} x + y + 2z = 5 \\ x - y - z = 1 \\ x + z = 3 \end{cases} \qquad \begin{cases} 3x - y + 2z = a \\ -x + 2y - 3z = b \\ x + 2y + z = c \end{cases}$$

> [!success]- Corrigé
> 1. $L_2$ donne $x = y$ ; $L_1$ donne alors $z = 2x$ ; $L_3$ : $x + 4x + 2x = 7x = 0$. Donc $\mathcal{S} = \{(0, 0, 0)\}$.
> 2. $L_3$ : $x = 3 - z$ ; $L_2$ : $3 - z - y - z = 1$, soit $y = 2 - 2z$ ; $L_1$ : $(3 - z) + (2 - 2z) + 2z = 5$, soit $z = 0$. Donc $\mathcal{S} = \{(3, 2, 0)\}$. Vérification : $3 + 2 + 0 = 5$, $3 - 2 - 0 = 1$, $3 + 0 = 3$ ✓.
> 3. Le pivot (ou l'inverse de la matrice, de « déterminant » $18$) donne, pour tous $a, b, c$, la solution unique
> $$x = \frac{8a + 5b - c}{18}, \qquad y = \frac{-2a + b + 7c}{18}, \qquad z = \frac{-4a - 7b + 5c}{18}.$$
> Vérification sur la première équation : $\frac{3(8a + 5b - c) - (-2a + b + 7c) + 2(-4a - 7b + 5c)}{18} = \frac{18a}{18} = a$ ✓.

> [!warning]- À surveiller
> - Un système homogène (seconds membres nuls) a toujours la solution nulle ; la question est de savoir s'il en a d'autres.
> - Avec un second membre littéral, faire **toutes** les opérations aussi sur $a, b, c$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Systèmes linéaires », exercice 3.*

Trouver les solutions de
$$\begin{cases} 3x + 2z = 0 \\ 3y + z + 3t = 0 \\ x + y + z + t = 0 \\ 2x - y + z - t = 0 \end{cases}$$

> [!success]- Corrigé
> Le pivot de Gauss donne la forme échelonnée réduite
> $$\begin{cases} x + \frac23 z = 0 \\ y + \frac13 z + t = 0 \end{cases}$$
> (les deux dernières équations deviennent $0 = 0$). Il y a deux inconnues libres, $z$ et $t$ :
> $$\mathcal{S} = \left\{\left(-\tfrac23 z,\ -\tfrac13 z - t,\ z,\ t\right) \ \middle|\ z, t \in \mathbb{R}\right\}.$$
> Vérification sur la quatrième équation : $-\frac43 z + \frac13 z + t + z - t = 0$ ✓.

> [!warning]- À surveiller
> - Une infinité de solutions à **deux** paramètres (un plan dans $\mathbb{R}^4$) : bien écrire « $| z, t \in \mathbb{R}$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Systèmes linéaires », exercice 4.*

Étudier l'existence de solutions du système :
$$\begin{cases} ax + by + z = 1 \\ x + aby + z = b \\ x + by + az = 1 \end{cases}$$

> [!tip]- Indication
> Traite d'abord $b = 0$. Si $b \neq 0$, pose $u = by$ : la matrice en $(x, u, z)$ est la même que celle du système $(S_m)$ de ton sujet d'entraînement n° 1. Additionne les trois équations.

> [!success]- Corrigé
> **Cas $b = 0$.** Le système devient $ax + z = 1$, $x + z = 0$, $x + az = 1$ ($y$ n'apparaît plus). Avec $z = -x$ : $(a - 1)x = 1$ et $(1 - a)x = 1$ ; en additionnant, $0 = 2$. **Aucune solution.**
>
> **Cas $b \neq 0$.** On pose $u = by$ : $ax + u + z = 1$, $x + au + z = b$, $x + u + az = 1$. La somme donne $(a + 2)(x + u + z) = 2 + b$.
> - **$a \notin \{1, -2\}$** : solution unique. Avec $s = x + u + z = \frac{2 + b}{a + 2}$, chaque équation s'écrit $(a - 1)x + s = 1$, etc. :
> $$x = z = \frac{a - b}{(a - 1)(a + 2)}, \qquad u = \frac{ab + b - 2}{(a - 1)(a + 2)}, \qquad y = \frac ub.$$
> - **$a = 1$** : les trois équations sont $x + u + z = 1$, $= b$, $= 1$. Solutions si et seulement si $b = 1$ (alors une infinité : le plan $x + y + z = 1$).
> - **$a = -2$** : la somme donne $0 = 2 + b$. Si $b \neq -2$, aucune solution. Si $b = -2$ : on trouve $u = x + 1$ et $z = x$, donc une infinité de solutions $\left(x,\ -\frac{x + 1}{2},\ x\right)$, $x \in \mathbb{R}$.
>
> **Bilan** : il existe des solutions si et seulement si $b \neq 0$ et ($a \notin \{1, -2\}$, ou $a = b = 1$, ou $a = b = -2$).

> [!warning]- À surveiller
> - Organiser la discussion **avant** de calculer : quelles valeurs annulent un coefficient par lequel on divise ?
> - Un changement d'inconnue ($u = by$) n'est légitime que si on peut revenir en arrière : ici il faut $b \neq 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Systèmes linéaires », exercice 5.*

Discuter et résoudre suivant les valeurs des réels $\lambda, a, b, c, d$ le système :
$$(S)\quad \begin{cases} (1 + \lambda)x + y + z + t = a \\ x + (1 + \lambda)y + z + t = b \\ x + y + (1 + \lambda)z + t = c \\ x + y + z + (1 + \lambda)t = d \end{cases}$$

> [!tip]- Indication
> Pose $s = x + y + z + t$ : chaque équation s'écrit $\lambda x + s = a$, etc. Additionne les quatre équations pour trouver $s$.

> [!success]- Corrigé
> Avec $s = x + y + z + t$ et $\sigma = a + b + c + d$, le système s'écrit $\lambda x + s = a$, $\lambda y + s = b$, $\lambda z + s = c$, $\lambda t + s = d$, et la somme donne $(\lambda + 4)s = \sigma$.
> - **$\lambda \notin \{0, -4\}$** : $s = \frac{\sigma}{\lambda + 4}$ et la solution est **unique** : $x = \frac{a - s}{\lambda}$, $y = \frac{b - s}{\lambda}$, $z = \frac{c - s}{\lambda}$, $t = \frac{d - s}{\lambda}$.
> - **$\lambda = 0$** : les quatre équations sont $x + y + z + t = a = b = c = d$. Si $a, b, c, d$ ne sont pas tous égaux, **aucune** solution ; sinon une infinité (trois paramètres) : $\{(x, y, z, a - x - y - z)\}$.
> - **$\lambda = -4$** : la somme donne $0 = \sigma$. Si $\sigma \neq 0$, **aucune** solution. Si $\sigma = 0$ : $x = \frac{s - a}{4}$, …, $t = \frac{s - d}{4}$, et la condition $x + y + z + t = s$ est automatiquement vérifiée ($s - \frac{\sigma}{4} = s$). Infinité de solutions à un paramètre :
> $$\mathcal{S} = \left\{\left(\tfrac{s - a}{4}, \tfrac{s - b}{4}, \tfrac{s - c}{4}, \tfrac{s - d}{4}\right) \ \middle|\ s \in \mathbb{R}\right\}.$$

> [!warning]- À surveiller
> - La matrice est $\lambda I_4 + J$ avec $J$ remplie de $1$ : même astuce que dans ton sujet d'entraînement (partie C). Reconnaître une structure fait gagner beaucoup de temps.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annale 2016, recherche de paraboles

*CAPES 2016, épreuve 1, problème 1, **partie E, questions I.1 à I.3.a**. Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], page 4. La suite de la partie E utilise les déterminants : pour plus tard.*

On fixe trois points distincts $A_1, A_2, A_3$ du plan affine euclidien. On recherche toutes les paraboles de ce plan passant par $A_1$, $A_2$ et $A_3$. On impose en plus aux paraboles recherchées d'avoir un axe parallèle à une droite $D$ donnée. On choisit un repère orthonormé du plan tel que $D$ ait pour équation $x = 0$. Par définition, les paraboles d'axe parallèle à $D$ sont les courbes d'équation $y = \alpha x^2 + \beta x + \gamma$, avec $(\alpha, \beta, \gamma) \in \mathbb{R}^3$, $\alpha \neq 0$. Les coordonnées du point $A_i$ dans ce repère sont notées $(a_i, b_i)$ pour $1 \leqslant i \leqslant 3$.

### Exercice @N ★★★ (annale)
1. Montrer que la recherche des paraboles d'axe parallèle à $D$ et passant par les points $A_1$, $A_2$ et $A_3$ est équivalente à la recherche des solutions $(\gamma, \beta, \alpha)$, avec $\alpha \neq 0$, du système :
$$(S) : \begin{cases} \gamma + a_1\beta + a_1^2\alpha = b_1 \\ \gamma + a_2\beta + a_2^2\alpha = b_2 \\ \gamma + a_3\beta + a_3^2\alpha = b_3 \end{cases}$$
2. Montrer que si deux des points $A_i$ ont la même abscisse, $(S)$ n'a aucune solution.
3. On suppose que les abscisses des points $A_i$ sont deux à deux distinctes. Montrer que le système $(S)$ possède une unique solution $(\gamma, \beta, \alpha)$.

> [!tip]- Indications
> 1. Un point $(a, b)$ est sur la courbe $y = \alpha x^2 + \beta x + \gamma$ si et seulement si ses coordonnées vérifient l'équation.
> 2. Si $a_1 = a_2$, compare les premiers membres de $L_1$ et $L_2$. Deux points distincts de même abscisse ont des ordonnées différentes.
> 3. Pivot : $L_2 - L_1$ et $L_3 - L_1$, puis divise par $a_2 - a_1$ et $a_3 - a_1$ (non nuls). Factorise $a_2^2 - a_1^2$.

> [!success]- Corrigé
> 1. La parabole $\mathcal{P}$ d'équation $y = \alpha x^2 + \beta x + \gamma$ ($\alpha \neq 0$) passe par $A_i$ si et seulement si $b_i = \alpha a_i^2 + \beta a_i + \gamma$. Elle passe par les trois points si et seulement si ces trois égalités sont vraies, c'est-à-dire si $(\gamma, \beta, \alpha)$ est solution de $(S)$. Et réciproquement, toute solution avec $\alpha \neq 0$ définit une telle parabole. D'où l'équivalence.
> 2. Supposons par exemple $a_1 = a_2$ (les autres cas sont identiques). Les points étant distincts, $b_1 \neq b_2$. Mais les premiers membres de $L_1$ et $L_2$ sont égaux : $\gamma + a_1\beta + a_1^2\alpha = \gamma + a_2\beta + a_2^2\alpha$. Une solution donnerait $b_1 = b_2$ : contradiction. $(S)$ n'a aucune solution.
> 3. $L_2 \leftarrow L_2 - L_1$ et $L_3 \leftarrow L_3 - L_1$ donnent
> $$(a_2 - a_1)\beta + (a_2^2 - a_1^2)\alpha = b_2 - b_1, \qquad (a_3 - a_1)\beta + (a_3^2 - a_1^2)\alpha = b_3 - b_1.$$
> Comme $a_2 \neq a_1$ et $a_3 \neq a_1$, on divise, avec $a_k^2 - a_1^2 = (a_k - a_1)(a_k + a_1)$ :
> $$\beta + (a_1 + a_2)\alpha = p_{12}, \qquad \beta + (a_1 + a_3)\alpha = p_{13}, \qquad\text{où } p_{1k} = \frac{b_k - b_1}{a_k - a_1}.$$
> La différence donne $(a_3 - a_2)\alpha = p_{13} - p_{12}$, et $a_3 \neq a_2$, donc $\alpha = \frac{p_{13} - p_{12}}{a_3 - a_2}$ est unique. Puis $\beta = p_{12} - (a_1 + a_2)\alpha$ et $\gamma = b_1 - a_1\beta - a_1^2\alpha$ sont uniques. Le système échelonné a trois pivots non nuls : $(S)$ a une **unique** solution.
> *(Remarque : rien ne garantit $\alpha \neq 0$. C'est l'objet de la question 3.c du sujet : $\alpha = 0$ exactement quand les trois points sont alignés.)*

> [!warning]- À surveiller (d'après les attentes des correcteurs)
> - Question 1 : une **équivalence** se justifie dans les deux sens, et il ne faut pas oublier la condition $\alpha \neq 0$.
> - Question 3 : dire **pourquoi** on a le droit de diviser ($a_i$ deux à deux distincts).

- [ ] Fait
- [ ] Refait sans regarder (J+3)
