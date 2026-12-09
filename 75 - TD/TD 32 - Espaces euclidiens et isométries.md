---
tags: [capes, td]
chapitre: "Exo7, fiche Espaces euclidiens (J.-L. Rouget) ; CAPES 2012 et 2019"
---

# TD 32 — Espaces euclidiens et isométries

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/07 - Produit scalaire et espaces euclidiens|Thème 7 — Produit scalaire et espaces euclidiens]].

**Cours** : [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/01 - Produit scalaire, norme et orthogonalité|Produit scalaire, norme et orthogonalité]] · [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/02 - Bases orthonormées et projections orthogonales|Bases orthonormées et projections orthogonales]] · [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/04 - Isométries vectorielles en dimension 2 et 3|Isométries vectorielles en dimension 2 et 3]] · [[15 - Notes de cours/07 - Produit scalaire et espaces euclidiens/05 - Isométries affines et similitudes du plan|Isométries affines et similitudes du plan]] · fiche Exo7 « Espaces euclidiens » (dossier 30 - Cours gratuits, n° 08).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Produit scalaire** : forme bilinéaire, symétrique, définie positive. Norme $\|x\| = \sqrt{\langle x, x\rangle}$.
> - **Cauchy-Schwarz** : $|\langle x, y\rangle| \leqslant \|x\|\|y\|$, avec égalité si et seulement si $x$ et $y$ sont colinéaires.
> - **Pythagore** : si $x \perp y$, $\|x + y\|^2 = \|x\|^2 + \|y\|^2$. **Polarisation** : $\langle x, y\rangle = \frac12\big(\|x + y\|^2 - \|x\|^2 - \|y\|^2\big)$.
>
> **Bases orthonormées et projections** (dimension finie) :
> - dans une base orthonormée $(e_i)$, $x = \sum\langle x, e_i\rangle e_i$ et $\langle x, y\rangle = \sum x_iy_i$ ; le **procédé de Gram-Schmidt** fabrique une base orthonormée à partir de n'importe quelle base ;
> - $E = F \oplus F^\perp$ ; la **projection orthogonale** sur $F$ est $p_F(x) = \sum\langle x, e_i\rangle e_i$ pour $(e_i)$ base orthonormée de $F$ ;
> - $d(x, F) = \|x - p_F(x)\| = \min_{y \in F}\|x - y\|$, et $d(x, F)^2 = \|x\|^2 - \|p_F(x)\|^2$.
>
> **Isométries vectorielles** : $u \in O(E)$ si $\|u(x)\| = \|x\|$ pour tout $x$. Cela équivaut à : $u$ conserve le produit scalaire ; $u$ envoie une base orthonormée sur une base orthonormée ; sa matrice $A$ dans une base orthonormée vérifie ${}^tAA = I_n$. Alors $\det u = \pm1$, et $SO(E)$ (déterminant $1$) est le groupe des rotations.
> - **Dimension 2** : $SO_2$ est formé des $R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ (groupe commutatif), et $O_2^-$ des réflexions $S_\theta = \begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix}$, d'axe la droite d'angle $\frac\theta2$.
> - **Dimension 3** : une rotation $u \neq \mathrm{Id}$ a pour axe $\operatorname{Ker}(u - \mathrm{Id})$, orienté par $a$ ; son angle $\theta$ vérifie $\operatorname{tr}u = 1 + 2\cos\theta$, et $\sin\theta$ a le signe de $\det(a, x, u(x))$ pour $x \perp a$ non nul.
>
> **Isométries affines du plan** : $f(M) = f(O) + \vec f(\overrightarrow{OM})$ avec $\vec f \in O(E)$. Les **déplacements** sont les translations et les rotations ; les **antidéplacements** sont les réflexions et les symétries glissées. En complexes : $z \mapsto az + b$ ou $z \mapsto a\bar z + b$, avec $|a| = 1$.
>
> **Similitudes** : mêmes formes avec $a \neq 0$ quelconque ; elles multiplient les distances par $|a|$. Une similitude directe qui n'est pas une translation a un unique point fixe, son centre, et elle est la composée d'une rotation et d'une homothétie de même centre.

## Partie 1 — Échauffement : exercices classiques

*Les gestes de base : orthogonaliser, projeter, reconnaître une isométrie et ses éléments caractéristiques.*

**§ 1 — Produit scalaire et projections**

### Exercice 1 ★★
*Exercice classique : polynômes orthogonaux et meilleure approximation.*

Sur $E = \mathbb{R}_3[X]$, on pose $\langle P, Q\rangle = \int_{-1}^1 P(t)Q(t)\,\mathrm{d}t$.
1. Montrer que c'est un produit scalaire.
2. Appliquer le procédé de Gram-Schmidt (sans normaliser) à $(1, X, X^2)$. On notera $(P_0, P_1, P_2)$ la famille orthogonale obtenue.
3. Déterminer la projection orthogonale de $X^3$ sur $F = \mathbb{R}_2[X]$, puis la distance de $X^3$ à $F$.
4. En déduire la valeur de
$$m = \min_{(a, b, c) \in \mathbb{R}^3}\int_{-1}^1\big(t^3 - a - bt - ct^2\big)^2\,\mathrm{d}t.$$

> [!tip]- Indication
> Sur $[-1, 1]$, l'intégrale d'une fonction impaire est nulle : beaucoup de produits scalaires s'annulent sans calcul.

> [!success]- Corrigé
> 1. Bilinéarité et symétrie : immédiates par linéarité de l'intégrale. Positivité : $\langle P, P\rangle = \int_{-1}^1 P^2 \geqslant 0$. Si $\langle P, P\rangle = 0$, la fonction continue et positive $P^2$ est d'intégrale nulle, donc nulle sur $[-1, 1]$ : $P$ a une infinité de racines, $P = 0$.
> 2. $P_0 = 1$. Puis $\langle X, 1\rangle = 0$, donc $P_1 = X$. Enfin $\langle X^2, 1\rangle = \frac23$, $\langle 1, 1\rangle = 2$ et $\langle X^2, X\rangle = 0$, d'où
> $$P_2 = X^2 - \frac{2/3}{2} = X^2 - \frac13.$$
> On trouve $\|P_0\|^2 = 2$, $\|P_1\|^2 = \frac23$, $\|P_2\|^2 = \frac{8}{45}$.
> 3. $(P_0, P_1, P_2)$ est une base orthogonale de $F$, donc
> $$p_F(X^3) = \sum_{k=0}^2\frac{\langle X^3, P_k\rangle}{\|P_k\|^2}P_k.$$
> Par imparité, $\langle X^3, P_0\rangle = \langle X^3, P_2\rangle = 0$, et $\langle X^3, X\rangle = \int_{-1}^1 t^4\,\mathrm{d}t = \frac25$. D'où $p_F(X^3) = \frac{2/5}{2/3}X = \frac35X$. Par Pythagore :
> $$d(X^3, F)^2 = \|X^3\|^2 - \|p_F(X^3)\|^2 = \frac27 - \frac{9}{25}\cdot\frac23 = \frac{8}{175}.$$
> 4. $m = d(X^3, F)^2 = \frac{8}{175}$, atteint pour $(a, b, c) = (0, \frac35, 0)$.

> [!warning]- À surveiller
> - La formule $p_F(x) = \sum\frac{\langle x, e_k\rangle}{\|e_k\|^2}e_k$ exige une base **orthogonale** de $F$ : avec la base $(1, X, X^2)$, elle donne un résultat faux.
> - Un « minimum d'une intégrale de carré » est presque toujours une distance à un sous-espace : c'est l'énoncé déguisé le plus fréquent.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exercice classique : quatre inégalités tirées de Cauchy-Schwarz.*

Démontrer les inégalités suivantes et préciser les cas d'égalité.
1. Pour $x_1, \dots, x_n$ réels : $\left(\sum_{k=1}^n x_k\right)^2 \leqslant n\sum_{k=1}^n x_k^2$.
2. Pour $x_1, \dots, x_n$ réels strictement positifs : $\left(\sum_{k=1}^n x_k\right)\left(\sum_{k=1}^n\frac{1}{x_k}\right) \geqslant n^2$.
3. Pour $f$ continue sur $[0, 1]$ : $\left(\int_0^1 f\right)^2 \leqslant \int_0^1 f^2$.
4. Pour $f$ continue et strictement positive sur $[0, 1]$ : $\left(\int_0^1 f\right)\left(\int_0^1\frac1f\right) \geqslant 1$.

> [!success]- Corrigé
> 1. Cauchy-Schwarz dans $\mathbb{R}^n$ avec $x = (x_k)$ et $u = (1, \dots, 1)$ : $\langle x, u\rangle^2 \leqslant \|x\|^2\|u\|^2 = n\|x\|^2$. Égalité si et seulement si $x$ est colinéaire à $u$ : tous les $x_k$ sont égaux.
> 2. Avec $a = (\sqrt{x_k})$ et $b = (1/\sqrt{x_k})$ : $\langle a, b\rangle = n$, et $n^2 \leqslant \|a\|^2\|b\|^2$, qui est l'inégalité voulue. Égalité si et seulement si $a$ et $b$ sont colinéaires, c'est-à-dire $x_k = \lambda$ pour tout $k$ : tous les $x_k$ sont égaux.
> 3. Cauchy-Schwarz pour $\langle f, g\rangle = \int_0^1 fg$ sur $C([0, 1])$, avec $g = 1$. Égalité si et seulement si $f$ est constante.
> 4. Avec $\sqrt f$ et $1/\sqrt f$ : $1 = \left(\int_0^1\sqrt f\cdot\frac{1}{\sqrt f}\right)^2 \leqslant \int_0^1 f\int_0^1\frac1f$. Égalité si et seulement si $f$ est constante.

> [!warning]- À surveiller
> - Le cas d'égalité de Cauchy-Schwarz est la **colinéarité** : c'est lui qu'on attend dans la rédaction, pas seulement l'inégalité.
> - Pour les intégrales, préciser l'espace ($C([0, 1])$) : sur les fonctions continues par morceaux, $\int_0^1 f^2$ n'est plus défini positif.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exercice classique : projection sur un plan de $\mathbb{R}^3$.*

Dans $\mathbb{R}^3$ euclidien canonique, soit $P$ le plan d'équation $x + y + z = 0$.
1. Donner la matrice, dans la base canonique, de la projection orthogonale $p$ sur $P$, puis celle de la réflexion $s$ par rapport à $P$.
2. Calculer $p(1, 2, 3)$ et la distance de $(1, 2, 3)$ à $P$.

> [!success]- Corrigé
> 1. $P^\perp$ est la droite dirigée par $n = (1, 1, 1)$. Pour tout $x$,
> $$p(x) = x - \frac{\langle x, n\rangle}{\|n\|^2}n.$$
> Matriciellement, avec $J$ la matrice dont tous les coefficients valent $1$ (on a $n\,{}^tn = J$) : $\operatorname{Mat}(p) = I_3 - \frac13J$ et $\operatorname{Mat}(s) = 2\operatorname{Mat}(p) - I_3 = I_3 - \frac23J$.
> 2. $\langle (1, 2, 3), n\rangle = 6$, donc $p(1, 2, 3) = (1, 2, 3) - 2(1, 1, 1) = (-1, 0, 1)$. La distance vaut $\|(2, 2, 2)\| = 2\sqrt3$, ce que confirme la formule $\frac{|x + y + z|}{\sqrt3} = \frac{6}{\sqrt3}$.

> [!warning]- À surveiller
> - Pour un hyperplan, on projette sur la **droite normale** et on retranche : c'est bien plus court que d'orthonormaliser une base de $P$.
> - Vérifications rapides : $\operatorname{Mat}(p)$ est symétrique, de carré elle-même, de trace $2 = \dim P$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Isométries vectorielles**

### Exercice 4 ★★
*Exercice classique : le groupe $O_2(\mathbb{R})$.*

1. Montrer que toute matrice de $O_2(\mathbb{R})$ est de la forme $R_\theta$ ou $S_\theta$ (notations des rappels).
2. Calculer $S_aS_b$, $R_aS_b$ et $S_bR_a$.
3. Montrer que $S_\theta$ est la réflexion d'axe la droite dirigée par $\left(\cos\frac\theta2, \sin\frac\theta2\right)$.
4. En déduire que toute rotation du plan est la composée de deux réflexions, dont l'une peut être choisie arbitrairement, et que $O_2(\mathbb{R})$ n'est pas commutatif.

> [!success]- Corrigé
> 1. La première colonne est unitaire : $(\cos\theta, \sin\theta)$. La seconde est unitaire et orthogonale à la première : $\pm(-\sin\theta, \cos\theta)$. Le signe $+$ donne $R_\theta$ (déterminant $1$), le signe $-$ donne $S_\theta$ (déterminant $-1$).
> 2. Par les formules d'addition :
> $$S_aS_b = R_{a - b}, \qquad R_aS_b = S_{a + b}, \qquad S_bR_a = S_{b - a}.$$
> 3. $S_\theta$ est symétrique et orthogonale, donc $S_\theta^2 = I_2$ : c'est une symétrie orthogonale, distincte de $\pm I_2$. On vérifie que $S_\theta$ fixe $u = \left(\cos\frac\theta2, \sin\frac\theta2\right)$, par les formules de duplication. Comme $\det S_\theta = -1$, c'est la réflexion d'axe $\mathbb{R}u$.
> 4. Pour $b$ quelconque, $R_\theta = S_{\theta + b}S_b$ d'après la question 2. Et $R_aS_b = S_{a + b} \neq S_{b - a} = S_bR_a$ dès que $2a \notin 2\pi\mathbb{Z}$.

> [!warning]- À surveiller
> - L'axe de $S_\theta$ fait l'angle $\frac\theta2$, **pas** $\theta$ : c'est l'erreur classique.
> - $SO_2$ est commutatif, $O_2$ ne l'est pas : une rotation et une réflexion ne commutent que si la rotation est $\pm\mathrm{Id}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exercice classique : axe et angle d'une rotation de l'espace.*

Soit
$$A = \frac13\begin{pmatrix} 2 & -1 & 2 \\ 2 & 2 & -1 \\ -1 & 2 & 2 \end{pmatrix}.$$
Montrer que $A \in SO_3(\mathbb{R})$, puis déterminer l'axe et l'angle de la rotation $u$ qu'elle représente dans la base canonique orientée.

> [!tip]- Indication
> L'axe est le noyau de $A - I_3$. Le cosinus vient de la trace ; le signe du sinus, d'un déterminant.

> [!success]- Corrigé
> Les colonnes sont unitaires ($4 + 4 + 1 = 9$) et deux à deux orthogonales, donc ${}^tAA = I_3$. On calcule $\det A = 1$ : $A \in SO_3(\mathbb{R})$.
> - **Axe** : $A(1, 1, 1) = (1, 1, 1)$, et $A \neq I_3$, donc l'axe est la droite dirigée par $a = (1, 1, 1)$, que l'on oriente par ce vecteur.
> - **Cosinus** : $\operatorname{tr}A = 2 = 1 + 2\cos\theta$, donc $\cos\theta = \frac12$.
> - **Sinus** : $x = (1, -1, 0)$ est orthogonal à $a$, et $Ax = (1, 0, -1)$. Or
> $$\det(a, x, Ax) = \begin{vmatrix} 1 & 1 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{vmatrix} = 3 > 0.$$
> Donc $\sin\theta > 0$ : $u$ est la rotation d'axe dirigé et orienté par $(1, 1, 1)$, d'angle $\frac\pi3$.

> [!warning]- À surveiller
> - L'angle n'a de sens qu'une fois l'axe **orienté** : orienté par $-a$, la même rotation a pour angle $-\frac\pi3$.
> - La trace seule donne $\theta$ au signe près : ne jamais conclure sans le déterminant (ou le produit vectoriel $a \wedge x$ comparé à $u(x)$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Isométries affines et similitudes du plan**

### Exercice 6 ★★
*Exercice classique : reconnaître une transformation du plan complexe.*

Le plan est identifié à $\mathbb{C}$. Déterminer la nature et les éléments caractéristiques des applications suivantes.
1. $f_1(z) = iz + 1$.
2. $f_2(z) = \bar z + i$.
3. $f_3(z) = \bar z + 1$.
4. $f_4(z) = (1 + i)z$.

> [!success]- Corrigé
> 1. $|i| = 1$ et $i \neq 1$ : c'est une rotation d'angle $\arg i = \frac\pi2$. Son centre $\omega$ vérifie $\omega = i\omega + 1$, soit $\omega = \frac{1}{1 - i} = \frac{1 + i}{2}$.
> 2. Antidéplacement. $f_2 \circ f_2(z) = \overline{\bar z + i} + i = z$ : c'est une involution, donc une réflexion. Ses points fixes vérifient $x + iy = x - iy + i$, soit $y = \frac12$ : c'est la réflexion d'axe la droite $y = \frac12$.
> 3. Antidéplacement sans point fixe ($z - \bar z = 1$ impose $2iy = 1$, impossible) : ce n'est pas une réflexion. On a $f_3 = t \circ s$, où $s(z) = \bar z$ est la réflexion d'axe $\mathbb{R}$ et $t$ la translation de vecteur $1$, parallèle à l'axe. C'est la symétrie glissée d'axe $\mathbb{R}$ et de vecteur $1$ ; d'ailleurs $f_3 \circ f_3(z) = z + 2$.
> 4. $1 + i = \sqrt2e^{i\pi/4}$ : c'est la similitude directe de centre $0$, de rapport $\sqrt2$ et d'angle $\frac\pi4$, composée de la rotation et de l'homothétie de centre $0$ correspondantes.

> [!warning]- À surveiller
> - Un antidéplacement est une réflexion **si et seulement si** il a un point fixe ; sinon c'est une symétrie glissée, dont le carré est une translation non triviale.
> - Réflexion d'axe passant par $0$ et dirigé par $e^{i\alpha}$ : $z \mapsto e^{2i\alpha}\bar z$ (encore l'angle double).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Espaces euclidiens » de Jean-Louis Rouget, numéro 08 du dossier 30 - Cours gratuits (les numéros entre crochets sont les identifiants de la base Exo7).*

### Exercice 7 ★★
*Exo7, fiche « Espaces euclidiens », exercice 4 [005789] : inégalité de Hadamard.*

Soit $E$ un espace euclidien de dimension $n \geqslant 1$ et $\mathcal{B}$ une base orthonormée de $E$. Montrer que pour tout $n$-uplet de vecteurs $(x_1, \dots, x_n)$, on a
$$|\det{}_{\mathcal{B}}(x_1, \dots, x_n)| \leqslant \|x_1\|\cdots\|x_n\|.$$
Cas d'égalité ?

> [!tip]- Indication
> Si la famille est libre, l'orthonormaliser par Gram-Schmidt : la matrice de $(x_1, \dots, x_n)$ dans la nouvelle base est triangulaire.

> [!success]- Corrigé
> Si la famille est liée, le déterminant est nul : rien à faire. Sinon, Gram-Schmidt fournit une base orthonormée $\mathcal{B}' = (e_1, \dots, e_n)$ avec $x_j \in \operatorname{Vect}(e_1, \dots, e_j)$ pour tout $j$. La matrice de $(x_j)$ dans $\mathcal{B}'$ est triangulaire supérieure, de diagonale $(\langle x_j, e_j\rangle)$. Comme $\det_{\mathcal{B}}(\mathcal{B}') = \pm1$ (deux bases orthonormées),
> $$|\det{}_{\mathcal{B}}(x_1, \dots, x_n)| = \prod_{j=1}^n|\langle x_j, e_j\rangle| \leqslant \prod_{j=1}^n\|x_j\|,$$
> par Cauchy-Schwarz. **Égalité** : si la famille est libre, il faut $|\langle x_j, e_j\rangle| = \|x_j\|$ pour tout $j$, c'est-à-dire $x_j$ colinéaire à $e_j$ : la famille est **orthogonale**. Si elle est liée, il faut qu'un des $x_j$ soit nul. Conclusion : égalité si et seulement si la famille est orthogonale ou contient le vecteur nul.

> [!warning]- À surveiller
> - Interprétation : le volume d'un parallélépipède est au plus le produit des longueurs de ses arêtes, avec égalité pour un pavé droit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, fiche « Espaces euclidiens », exercice 6 [005791].*

Soit $A \in O_n(\mathbb{R})$. Montrer que la valeur absolue de la somme des coefficients de $A$ est inférieure ou égale à $n$. Cas d'égalité si de plus tous les coefficients de $A$ sont positifs ?

> [!tip]- Indication
> Avec $U = {}^t(1, \dots, 1)$, la somme des coefficients de $A$ vaut ${}^tUAU$.

> [!success]- Corrigé
> $\sum_{i, j}a_{ij} = {}^tUAU = \langle U, AU\rangle$. Par Cauchy-Schwarz, et parce que $A$ conserve la norme :
> $$|\langle U, AU\rangle| \leqslant \|U\|\,\|AU\| = \|U\|^2 = n.$$
> **Égalité avec $a_{ij} \geqslant 0$** : la somme vaut alors $n$, donc $AU$ est colinéaire à $U$ et de même norme, avec $\langle U, AU\rangle > 0$ : $AU = U$. Chaque ligne de $A$ est de somme $1$ ; elle est aussi de norme $1$ (car $A\,{}^tA = I_n$). Pour $0 \leqslant a_{ij} \leqslant 1$, on a $a_{ij}^2 \leqslant a_{ij}$, et
> $$\sum_j a_{ij}^2 = 1 = \sum_j a_{ij}$$
> impose $a_{ij}^2 = a_{ij}$, soit $a_{ij} \in \{0, 1\}$. Chaque ligne contient donc exactement un $1$. Comme $A$ est inversible, deux lignes n'ont pas leur $1$ dans la même colonne : $A$ est une **matrice de permutation**. Réciproquement, ces matrices conviennent.

> [!warning]- À surveiller
> - Réécrire une somme de coefficients comme un produit scalaire avec le vecteur $U$ : c'est l'idée à retenir.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, fiche « Espaces euclidiens », exercice 7 [005792].*

On munit $E = \mathcal{M}_3(\mathbb{R})$ du produit scalaire usuel $\langle A, B\rangle = \operatorname{tr}({}^tAB)$.
1. Déterminer l'orthogonal de $\mathcal{A}_3(\mathbb{R})$, l'espace des matrices antisymétriques.
2. Calculer la distance de la matrice
$$M = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$$
au sous-espace des matrices antisymétriques.

> [!success]- Corrigé
> 1. Pour $S$ symétrique et $A$ antisymétrique : $\langle S, A\rangle = \operatorname{tr}(SA)$, et
> $$\operatorname{tr}(SA) = \operatorname{tr}({}^t(SA)) = \operatorname{tr}({}^tA\,{}^tS) = -\operatorname{tr}(AS) = -\operatorname{tr}(SA).$$
> Donc $\langle S, A\rangle = 0$ : $\mathcal{S}_3 \subset \mathcal{A}_3^\perp$. Comme $\mathcal{M}_3 = \mathcal{S}_3 \oplus \mathcal{A}_3$, les dimensions donnent $\mathcal{A}_3(\mathbb{R})^\perp = \mathcal{S}_3(\mathbb{R})$.
> 2. $M = \frac{M + {}^tM}{2} + \frac{M - {}^tM}{2}$, avec le premier terme dans $\mathcal{S}_3 = \mathcal{A}_3^\perp$ et le second dans $\mathcal{A}_3$. La distance cherchée est donc la norme de la partie symétrique, qui a quatre coefficients égaux à $\frac12$ :
> $$d(M, \mathcal{A}_3) = \left\|\frac{M + {}^tM}{2}\right\| = \sqrt{4\cdot\frac14} = 1.$$

> [!warning]- À surveiller
> - Le produit scalaire $\operatorname{tr}({}^tAB) = \sum_{i, j}a_{ij}b_{ij}$ est le produit scalaire canonique de $\mathbb{R}^{n^2}$ : la norme est la racine de la somme des carrés des coefficients.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, fiche « Espaces euclidiens », exercice 8 [005793].*

Soit $(e_1, e_2, e_3)$ une base orthonormée directe d'un espace euclidien orienté $E$ de dimension $3$. Déterminer la matrice de la rotation d'angle $\frac\pi3$ autour de $e_1 + e_2$.

> [!tip]- Indication
> Avec $u$ unitaire dirigeant l'axe : $r(x) = \cos\theta\,x + (1 - \cos\theta)\langle x, u\rangle u + \sin\theta\,u \wedge x$.

> [!success]- Corrigé
> On prend $u = \frac{1}{\sqrt2}(e_1 + e_2)$ et $\theta = \frac\pi3$, donc $\cos\theta = \frac12$ et $\sin\theta = \frac{\sqrt3}{2}$. En appliquant la formule à $e_1$, $e_2$, $e_3$, avec $u \wedge e_1 = -\frac{1}{\sqrt2}e_3$, $u \wedge e_2 = \frac{1}{\sqrt2}e_3$ et $u \wedge e_3 = \frac{1}{\sqrt2}(e_1 - e_2)$ :
> $$\operatorname{Mat}(r) = \begin{pmatrix} 3/4 & 1/4 & \sqrt6/4 \\ 1/4 & 3/4 & -\sqrt6/4 \\ -\sqrt6/4 & \sqrt6/4 & 1/2 \end{pmatrix}.$$
> Contrôles : la trace vaut $2 = 1 + 2\cos\frac\pi3$, et $e_1 + e_2$ est fixe.

> [!warning]- À surveiller
> - La formule exige $u$ **unitaire** : oublier le $\frac{1}{\sqrt2}$ est l'erreur la plus fréquente.
> - Sans la formule : se placer dans une base orthonormée directe $(u, v, w)$ adaptée, où la matrice est $\begin{pmatrix} 1 & 0 \\ 0 & R_\theta \end{pmatrix}$ par blocs, puis changer de base.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Espaces euclidiens », exercice 10 [005795].*

Déterminer $\operatorname{card}\big(O_n(\mathbb{R}) \cap \mathcal{M}_n(\mathbb{Z})\big)$.

> [!success]- Corrigé
> Chaque colonne est un vecteur à coordonnées entières de norme $1$ : une somme de carrés d'entiers égale à $1$ impose une seule coordonnée non nulle, égale à $\pm1$. Les colonnes étant deux à deux orthogonales, leurs coordonnées non nulles sont sur des lignes distinctes. Les matrices cherchées sont donc les **matrices de permutation signées** : on choisit une permutation $\sigma \in S_n$ (la ligne du coefficient non nul de chaque colonne) et $n$ signes. Réciproquement, ces matrices sont orthogonales. D'où
> $$\operatorname{card}\big(O_n(\mathbb{R}) \cap \mathcal{M}_n(\mathbb{Z})\big) = 2^nn!.$$

> [!warning]- À surveiller
> - Pour $n = 3$ : $48$ matrices, dont $24$ de déterminant $1$, les rotations du cube.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★★
*Exo7, fiche « Espaces euclidiens », exercice 17 [005802].*

Soit $f$ un endomorphisme d'un espace euclidien $E$ de dimension $n$ qui conserve l'orthogonalité : pour tous $x, y$ tels que $\langle x, y\rangle = 0$, on a $\langle f(x), f(y)\rangle = 0$. Montrer qu'il existe un réel positif $k$ tel que, pour tout $x \in E$, $\|f(x)\| = k\|x\|$.

> [!tip]- Indication
> Si $(e_i)$ est orthonormée, $e_i + e_j$ et $e_i - e_j$ sont orthogonaux.

> [!success]- Corrigé
> Si $n = 1$, $f$ est une homothétie $x \mapsto \lambda x$ et $k = |\lambda|$ convient. Supposons $n \geqslant 2$ et prenons une base orthonormée $(e_1, \dots, e_n)$.
> - Pour $i \neq j$, $\langle e_i + e_j, e_i - e_j\rangle = 0$, donc $\langle f(e_i) + f(e_j), f(e_i) - f(e_j)\rangle = 0$, soit $\|f(e_i)\|^2 = \|f(e_j)\|^2$. Notons $k \geqslant 0$ cette norme commune.
> - Les $f(e_i)$ sont deux à deux orthogonaux. Pour $x = \sum x_ie_i$, par Pythagore :
> $$\|f(x)\|^2 = \Big\|\sum x_if(e_i)\Big\|^2 = \sum x_i^2k^2 = k^2\|x\|^2.$$

> [!warning]- À surveiller
> - Si $k > 0$, $\frac1kf$ est une isométrie : $f$ est une **similitude vectorielle**. Si $k = 0$, $f = 0$, qui conserve trivialement l'orthogonalité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Espaces euclidiens », exercice 18 [005803].*

Soit $P$ le plan de $\mathbb{R}^4$ d'équations $x + y + z + t = 0$ et $x + y - 2z - t = 0$ dans une base orthonormée $\mathcal{B}$ de $\mathbb{R}^4$ euclidien canonique.
1. Déterminer les matrices dans $\mathcal{B}$ de la projection orthogonale sur $P$ et de la symétrie orthogonale par rapport à $P$.
2. Calculer la distance d'un vecteur quelconque de $\mathbb{R}^4$ à $P$.

> [!tip]- Indication
> $P^\perp$ est engendré par $n_1 = (1, 1, 1, 1)$ et $n_2 = (1, 1, -2, -1)$, qui ne sont pas orthogonaux : chercher $q(x) = \alpha n_1 + \beta n_2$ avec $x - q(x) \perp n_1, n_2$.

> [!success]- Corrigé
> 1. Soit $x = (x, y, z, t)$, $a = \langle x, n_1\rangle = x + y + z + t$ et $b = \langle x, n_2\rangle = x + y - 2z - t$. La projection $q$ sur $P^\perp$ est $q(x) = \alpha n_1 + \beta n_2$, où, avec $\|n_1\|^2 = 4$, $\langle n_1, n_2\rangle = -1$, $\|n_2\|^2 = 7$ :
> $$4\alpha - \beta = a, \qquad -\alpha + 7\beta = b, \qquad \text{d'où}\quad \alpha = \frac{7a + b}{27},\quad \beta = \frac{a + 4b}{27}.$$
> On en tire la matrice de $q$, puis celle de $p = \mathrm{Id} - q$ :
> $$\operatorname{Mat}(q) = \frac{1}{27}\begin{pmatrix} 13 & 13 & -2 & 3 \\ 13 & 13 & -2 & 3 \\ -2 & -2 & 19 & 12 \\ 3 & 3 & 12 & 9 \end{pmatrix}, \qquad \operatorname{Mat}(p) = \frac{1}{27}\begin{pmatrix} 14 & -13 & 2 & -3 \\ -13 & 14 & 2 & -3 \\ 2 & 2 & 8 & -12 \\ -3 & -3 & -12 & 18 \end{pmatrix}.$$
> La symétrie est $s = 2p - \mathrm{Id}$ :
> $$\operatorname{Mat}(s) = \frac{1}{27}\begin{pmatrix} 1 & -26 & 4 & -6 \\ -26 & 1 & 4 & -6 \\ 4 & 4 & -11 & -24 \\ -6 & -6 & -24 & 9 \end{pmatrix}.$$
> 2. $d(x, P)^2 = \|q(x)\|^2 = \langle q(x), x\rangle = \alpha a + \beta b$, soit
> $$d(x, P) = \sqrt{\frac{7a^2 + 2ab + 4b^2}{27}}, \qquad a = x + y + z + t, \quad b = x + y - 2z - t.$$

> [!warning]- À surveiller
> - Ici $\dim P^\perp = 2 = \dim P$ : on projette sur le plus commode. Projeter sur $P^\perp$ évite de chercher une base de $P$.
> - Contrôles : $\operatorname{tr}\operatorname{Mat}(p) = \frac{54}{27} = 2 = \dim P$, et chaque colonne de $\operatorname{Mat}(p)$ vérifie les deux équations de $P$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Le problème « isométries du plan et de l'espace » de 2012 (la partie A, sur les groupes $G(F)$, est au TD 33), puis la construction géométrique de 2019.*

**CAPES 2012, épreuve 2, problème 2, partie B : exemples dans le plan euclidien.** Sujet complet : [[20 - Annales PDF/2012 - Épreuve 2.pdf|2012, épreuve 2]], page 4. Pour une partie non vide $F$ du plan $\mathcal{P}$, on note $G(F)$ (respectivement $G^+(F)$, $G^-(F)$) l'ensemble des isométries (respectivement des déplacements, des antidéplacements) $f$ telles que $f(F) = F$. On rappelle que $\mathrm{Is}^+(\mathcal{P})$ est formé des rotations et des translations, et que les réflexions sont des antidéplacements.

### Exercice 14 ★★★ (annale 2012, partie B)
1. (B.1–B.2) **Un singleton.** Soit $\Omega \in \mathcal{P}$ et $f \in \mathrm{Is}^-(\mathcal{P})$ telle que $f(\Omega) = \Omega$.
   - (1.1) Justifier qu'il existe $I \in \mathcal{P}$ tel que $f(I) \neq I$. On note $r$ la réflexion d'axe la médiatrice de $[I, f(I)]$.
   - (1.2) Montrer que $r(\Omega) = \Omega$, puis que $r \circ f = \mathrm{Id}_{\mathcal{P}}$.
   - (1.3) En déduire que $f$ est une réflexion.
   - (2) Démontrer que les éléments de $G(\{\Omega\})$ sont les rotations de centre $\Omega$ et les réflexions d'axe passant par $\Omega$.
2. (B.3–B.5) **Une paire.** Soit $U = \{P_1, P_2\}$ avec $P_1 \neq P_2$, et $I$ le milieu de $[P_1, P_2]$.
   - (3) Soit $f \in G(U)$. Montrer que $f(I) = I$.
   - (4) Soit $f \in G^+(U)$ avec $f \neq \mathrm{Id}_{\mathcal{P}}$. Prouver que $f$ est la symétrie centrale de centre $I$.
   - (5) Montrer que $G(U)$ est formé de quatre éléments : $\mathrm{Id}_{\mathcal{P}}$, la symétrie centrale de centre $I$ et deux réflexions.
3. (B.6–B.12) **Une ellipse.** Dans un repère orthonormé direct, soit $\Gamma$ l'ellipse d'équation $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, avec $0 < b < a$, et $A(a, 0)$, $A'(-a, 0)$. On note $s$ la symétrie de centre $O$, $r_1$ et $r_2$ les réflexions d'axes $(Ox)$ et $(Oy)$ ; d'après ce qui précède, $G(\{A, A'\}) = \{\mathrm{Id}, s, r_1, r_2\}$. On note $\Delta$ le disque fermé de centre $O$ et de rayon $a$, et $\Lambda$ le cercle correspondant.
   - (6) Donner les coordonnées de $s(M)$, $r_1(M)$ et $r_2(M)$ pour $M(x, y)$.
   - (7) Montrer que $G(\{A, A'\}) \subset G(\Gamma)$.
   - (8) Pour $a = \sqrt3$ et $b = 1$, représenter sur un même graphique $\Gamma$ et $\Lambda$.
   - (9) Établir que $\Gamma \subset \Delta$.
   - (10) Montrer que $\Gamma \cap \Lambda = \{A, A'\}$.
   - (11) Soient $P, P' \in \Gamma$. Montrer que $PP' \leqslant 2a$, puis que $PP' = 2a$ si et seulement si $\{P, P'\} = \{A, A'\}$.
   - (12) En déduire que $G(\Gamma) = G(\{A, A'\})$.

> [!tip]- Indication
> - (1.2) Un déplacement qui fixe deux points distincts est l'identité.
> - (3) Une application affine conserve les milieux.
> - (11) Inégalité triangulaire en passant par $O$.

> [!success]- Corrigé
> 1. **Singleton.**
>    - (1.1) $f \neq \mathrm{Id}$, car $\mathrm{Id}$ est un déplacement.
>    - (1.2) $\Omega f(I) = f(\Omega)f(I) = \Omega I$ : $\Omega$ est sur la médiatrice de $[I, f(I)]$, donc $r(\Omega) = \Omega$. Puis $r \circ f$ est un déplacement (composée de deux antidéplacements) qui fixe $\Omega$ et $I$ (car $r(f(I)) = I$), deux points distincts puisque $f(\Omega) = \Omega$ et $f(I) \neq I$. Une translation qui a un point fixe est l'identité, et une rotation distincte de l'identité n'a qu'un point fixe : $r \circ f = \mathrm{Id}$.
>    - (1.3) $f = r^{-1} = r$ : c'est une réflexion.
>    - (2) $G(\{\Omega\})$ est l'ensemble des isométries fixant $\Omega$. Ses déplacements sont les rotations de centre $\Omega$ (une translation fixant $\Omega$ est l'identité, rotation d'angle nul). Ses antidéplacements sont des réflexions par (1.3), d'axe passant par $\Omega$ puisqu'elles le fixent. La réciproque est claire.
> 2. **Paire.**
>    - (3) $f$ permute $P_1$ et $P_2$ et conserve les milieux : $f(I)$ est le milieu de $[f(P_1), f(P_2)]$, c'est-à-dire $I$.
>    - (4) $f$ est un déplacement fixant $I$, distinct de l'identité : c'est une rotation de centre $I$. Si $f(P_1) = P_1$, $f$ fixerait deux points et serait l'identité. Donc $f(P_1) = P_2$ : une rotation de centre $I$ qui envoie $P_1$ sur son symétrique par rapport à $I$ a pour angle $\pi$, c'est la symétrie centrale $s_I$.
>    - (5) D'après (4), $G^+(U) = \{\mathrm{Id}, s_I\}$, et $s_I$ convient. Un élément $f$ de $G^-(U)$ fixe $I$ par (3), donc c'est une réflexion d'axe passant par $I$ par (1.3). Soit elle fixe $P_1$ et $P_2$ : son axe est la droite $(P_1P_2)$. Soit elle les échange : son axe est la médiatrice de $[P_1, P_2]$. Ces deux réflexions conviennent : $G(U)$ a bien quatre éléments.
> 3. **Ellipse.**
>    - (6) $s(M) = (-x, -y)$, $r_1(M) = (x, -y)$, $r_2(M) = (-x, y)$.
>    - (7) L'équation de $\Gamma$ ne fait intervenir que $x^2$ et $y^2$ : pour $f \in \{\mathrm{Id}, s, r_1, r_2\}$, $f(\Gamma) \subset \Gamma$. Comme $f \circ f = \mathrm{Id}$, on a aussi $\Gamma = f(f(\Gamma)) \subset f(\Gamma)$ : $f(\Gamma) = \Gamma$.
>    - (8) L'ellipse est inscrite dans le cercle de rayon $\sqrt3$, tangente intérieurement en $A$ et $A'$, et coupe $(Oy)$ en $(0, \pm1)$.
>    - (9) Pour $M(x, y) \in \Gamma$, $|x| \leqslant a$ et $y^2 = b^2\left(1 - \frac{x^2}{a^2}\right) \leqslant a^2\left(1 - \frac{x^2}{a^2}\right) = a^2 - x^2$, donc $OM^2 = x^2 + y^2 \leqslant a^2$.
>    - (10) Il y a égalité dans (9) si et seulement si $(a^2 - b^2)\left(1 - \frac{x^2}{a^2}\right) = 0$, soit $x^2 = a^2$ et $y = 0$ : ce sont $A$ et $A'$, qui sont bien sur $\Gamma \cap \Lambda$.
>    - (11) $PP' \leqslant PO + OP' \leqslant 2a$ par (9). S'il y a égalité, alors $OP = OP' = a$, donc $P, P' \in \{A, A'\}$ par (10), et $P \neq P'$ car $PP' = 2a > 0$ : $\{P, P'\} = \{A, A'\}$. Réciproquement, $AA' = 2a$.
>    - (12) Soit $f \in G(\Gamma)$. Alors $f(A), f(A') \in \Gamma$ et $f(A)f(A') = AA' = 2a$, donc la paire $\{f(A), f(A')\}$ est $\{A, A'\}$ d'après (11), c'est-à-dire $f \in G(\{A, A'\})$. Avec (7), $G(\Gamma) = G(\{A, A'\})$.

> [!warning]- À surveiller
> - Pour montrer $f(F) = F$ avec $f$ involutive, l'inclusion $f(F) \subset F$ suffit : penser à le dire explicitement, le jury l'attend.
> - En (12), l'idée est que les isométries conservent les distances, donc la paire de points de $\Gamma$ **la plus éloignée** : c'est la méthode générale pour trouver le groupe d'une figure.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2012, épreuve 2, problème 2, partie C : étude d'isométries de l'espace.** Sujet complet : [[20 - Annales PDF/2012 - Épreuve 2.pdf|2012, épreuve 2]], pages 4 et 5. On se place dans l'espace $\mathcal{E} = \mathbb{R}^3$ orienté, muni d'un repère orthonormé direct $(O; \vec\imath, \vec\jmath, \vec k)$. Une isométrie $f$ de $\mathcal{E}$ est une application affine qui conserve les distances ; on note $\vec f$ sa partie linéaire. On rappelle que $\mathrm{Is}^+(\mathcal{E})$ est formé des translations, des rotations et des vissages, et que les réflexions sont des antidéplacements.

### Exercice 15 ★★ (annale 2012, partie C)
1. (C.1) Soit $f \in \mathrm{Is}(\mathcal{E})$.
   - (1.1) Montrer que $\vec f \in O(\mathcal{E})$. On note $A$ la matrice de $\vec f$ dans $(\vec\imath, \vec\jmath, \vec k)$, et $X$, $X'$, $B$ les colonnes des coordonnées de $M$, $M'$ et $f(O)$.
   - (1.2) Montrer que $f(M) = M'$ si et seulement si $X' = AX + B$.
   - (1.3) Montrer que $A \in O_3(\mathbb{R})$, puis que $f \in \mathrm{Is}^+(\mathcal{E})$ si et seulement si $A \in SO_3(\mathbb{R})$.
2. (C.2–C.3) Soit $A_0 = I_3$ et
$$A_1 = \begin{pmatrix} -1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{pmatrix}, \quad A_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{pmatrix}.$$
   Justifier que $A_i \in O_3(\mathbb{R})$, et dire pour quels $i$ on a $A_i \in SO_3(\mathbb{R})$.
3. (C.4–C.6) Pour $\lambda \in \mathbb{R}$, soit $B_\lambda = {}^t(0, 0, \lambda)$, et les applications définies par
$$t_\lambda : X' = X + B_\lambda, \qquad v_\lambda : X' = A_1X + B_\lambda, \qquad s : X' = A_2X, \qquad r : X' = A_3X.$$
   On note $v = v_0$.
   - (4) Sans justification, donner la nature et les éléments caractéristiques de $t_\lambda$, $v$, $s$ et $r$.
   - (5) Montrer que $v_\lambda = v \circ t_\lambda = t_\lambda \circ v$, et reconnaître $v_\lambda$.
   - (6) Soient $\gamma, \delta \in \mathbb{R}$. Montrer que $v_\gamma \circ v_\delta = t_{\gamma + \delta}$ et $t_\gamma \circ v_\delta = v_{\gamma + \delta}$.

> [!success]- Corrigé
> 1. Partie linéaire et expression analytique.
>    - (1.1) $\|\vec f(\overrightarrow{AB})\| = f(A)f(B) = AB = \|\overrightarrow{AB}\|$ : $\vec f$ conserve la norme, c'est un automorphisme orthogonal.
>    - (1.2) $f(M) = f(O) + \vec f(\overrightarrow{OM})$, ce qui s'écrit $X' = B + AX$ en coordonnées.
>    - (1.3) La matrice d'un automorphisme orthogonal dans une base orthonormée est orthogonale. Et $\det\vec f = \det A = \pm1$, donc $\det\vec f > 0$ si et seulement si $\det A = 1$.
> 2. Les $A_i$ sont diagonales à coefficients $\pm1$ : ${}^tA_iA_i = A_i^2 = I_3$. Leurs déterminants valent $1$, $1$, $1$, $-1$ : $A_i \in SO_3(\mathbb{R})$ pour $i \in \{0, 1, 2\}$.
> 3. Les quatre transformations, puis les composées.
>    - (4) $t_\lambda$ est la translation de vecteur $\lambda\vec k$ ; $v$ est le demi-tour (rotation d'angle $\pi$) d'axe $(Oz)$ ; $s$ est le demi-tour d'axe $(Ox)$ ; $r$ est la réflexion par rapport au plan $(xOy)$.
>    - (5) Comme $A_1B_\lambda = B_\lambda$, on a $v \circ t_\lambda : X \mapsto A_1(X + B_\lambda) = A_1X + B_\lambda$, et $t_\lambda \circ v : X \mapsto A_1X + B_\lambda$. Pour $\lambda \neq 0$, $v_\lambda$ est le vissage d'axe $(Oz)$, d'angle $\pi$ et de vecteur $\lambda\vec k$ (composée commutative d'une rotation et d'une translation parallèle à son axe).
>    - (6) Avec $A_1^2 = I_3$ et $A_1B_\delta = B_\delta$ :
> $$v_\gamma \circ v_\delta : X \mapsto A_1(A_1X + B_\delta) + B_\gamma = X + B_{\gamma + \delta},$$
>       soit $t_{\gamma + \delta}$ ; et $t_\gamma \circ v_\delta : X \mapsto A_1X + B_\delta + B_\gamma$, soit $v_{\gamma + \delta}$.

> [!warning]- À surveiller
> - Un vissage est la composée **commutative** d'une rotation et d'une translation de vecteur **parallèle à l'axe** : c'est cette commutation que la question 5 fait établir.
> - Reconnaître une isométrie à partir de sa matrice : $A$ donne la nature de la partie linéaire (rotation, réflexion), puis $B$ et les points fixes donnent le reste.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 1, problème 1, partie B : une construction géométrique.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], page 2. Dans le plan euclidien orienté $\mathcal{P}$, la symétrie orthogonale d'axe une droite $D$ est notée $s_D$ ; pour deux vecteurs non nuls $\vec u$, $\vec v$, on note $(\vec u, \vec v)$ leur angle orienté. La partie A a montré que la composée de deux rotations d'angles de somme non nulle (modulo $2\pi$) est une rotation ; on en cherche ici le centre.

### Exercice 16 ★★ (annale 2019, questions VI et VII)
1. (VI) Soient $D_1$ et $D_2$ deux droites sécantes en $\Omega$, de vecteurs directeurs $\vec u_1$ et $\vec u_2$, et $f = s_{D_2} \circ s_{D_1}$.
   - (1) Montrer que $\Omega$ est un point fixe de $f$.
   - (2) Soit $M \neq \Omega$, $M' = s_{D_1}(M)$ et $M'' = s_{D_2}(M')$. Montrer que $(\overrightarrow{\Omega M}, \vec u_1) = (\vec u_1, \overrightarrow{\Omega M'})$ ; de même, $(\overrightarrow{\Omega M'}, \vec u_2) = (\vec u_2, \overrightarrow{\Omega M''})$.
   - (3) Montrer que $(\overrightarrow{\Omega M}, \overrightarrow{\Omega M''}) \equiv 2(\vec u_1, \vec u_2)\ [2\pi]$.
   - (4) Montrer que $\Omega M = \Omega M' = \Omega M''$.
   - (5) Montrer que $f$ est une rotation dont on précisera le centre et l'angle.
2. (VII) Soient $r_1$ et $r_2$ deux rotations de centres $\Omega_1 \neq \Omega_2$ et d'angles $\theta_1$, $\theta_2$.
   - (1) Déterminer deux droites $D_1$ et $D_2$ telles que $r_1 = s_{D_1} \circ s_{(\Omega_1\Omega_2)}$ et $r_2 = s_{(\Omega_1\Omega_2)} \circ s_{D_2}$.
   - (2) Montrer que $r_1 \circ r_2 = s_{D_1} \circ s_{D_2}$.
   - (3) On suppose $D_1$ et $D_2$ sécantes en $\Omega$. Montrer que $r_1 \circ r_2$ est une rotation dont on précisera le centre et l'angle.
   - (4) Donner une construction à la règle et au compas du centre de $r_1 \circ r_2$ lorsque $r_1$ est la rotation de centre d'affixe $i$ et d'angle $\frac\pi2$, et $r_2$ celle de centre $O$ et d'angle $\frac\pi3$.
   - (5) Que se passe-t-il si $D_1$ et $D_2$ sont parallèles ?

> [!success]- Corrigé
> 1. **Composée de deux réflexions.**
>    - (1) $\Omega \in D_1 \cap D_2$ est fixé par les deux réflexions.
>    - (2) La partie linéaire de $s_{D_1}$ est une réflexion vectorielle : elle fixe $\vec u_1$, envoie $\overrightarrow{\Omega M}$ sur $\overrightarrow{\Omega M'}$ (car $\Omega$ est fixe), et change les angles orientés en leurs opposés. Donc $(\vec u_1, \overrightarrow{\Omega M'}) = -(\vec u_1, \overrightarrow{\Omega M}) = (\overrightarrow{\Omega M}, \vec u_1)$.
>    - (3) Par la relation de Chasles et (2) :
> $$(\overrightarrow{\Omega M}, \overrightarrow{\Omega M''}) = 2(\vec u_1, \overrightarrow{\Omega M'}) + 2(\overrightarrow{\Omega M'}, \vec u_2) = 2(\vec u_1, \vec u_2).$$
>    - (4) Les réflexions conservent les distances et fixent $\Omega$.
>    - (5) Par (3) et (4), $f(M)$ est l'image de $M$ par la rotation de centre $\Omega$ et d'angle $2(\vec u_1, \vec u_2)$, pour tout $M \neq \Omega$ ; et $f(\Omega) = \Omega$. Donc $f$ est cette rotation.
> 2. **Composée de deux rotations.** Soit $L = (\Omega_1\Omega_2)$, dirigée par $\vec w$.
>    - (1) D'après VI, il suffit de prendre $D_1$ passant par $\Omega_1$ avec $(\vec w, \vec u_1) = \frac{\theta_1}{2}$, et $D_2$ passant par $\Omega_2$ avec $(\vec u_2, \vec w) = \frac{\theta_2}{2}$.
>    - (2) $r_1 \circ r_2 = s_{D_1} \circ s_L \circ s_L \circ s_{D_2} = s_{D_1} \circ s_{D_2}$, car $s_L \circ s_L = \mathrm{Id}$.
>    - (3) Par VI, c'est la rotation de centre $\Omega$ et d'angle $2(\vec u_2, \vec u_1) = 2(\vec u_2, \vec w) + 2(\vec w, \vec u_1) = \theta_1 + \theta_2$.
>    - (4) $L$ est l'axe $(Oy)$. $D_1$ passe par $i$ et fait l'angle $\frac\pi4$ avec $L$ : c'est la droite $x + y = 1$, obtenue en traçant la bissectrice d'un angle droit en $i$. $D_2$ passe par $O$ et fait l'angle $-\frac\pi6$ avec $L$, donc l'angle $\frac\pi3$ avec $(Ox)$ : on la construit avec un triangle équilatéral de base $[O, 1]$. Le centre est leur intersection,
> $$\Omega = \frac{\sqrt3 - 1}{2} + i\,\frac{3 - \sqrt3}{2},$$
>       et l'angle de $r_1 \circ r_2$ vaut $\frac\pi2 + \frac\pi3 = \frac{5\pi}{6}$.
>    - (5) $D_1 \parallel D_2$ arrive quand $\theta_1 + \theta_2 \equiv 0\ [2\pi]$. Alors $s_{D_1} \circ s_{D_2}$ est la translation de vecteur $2\overrightarrow{H_2H_1}$, où $H_2 \in D_2$ et $H_1 \in D_1$ sont tels que $(H_2H_1)$ est perpendiculaire aux deux droites : c'est l'image de $H_2$.

> [!warning]- À surveiller
> - L'ordre compte : $s_{D_2} \circ s_{D_1}$ a pour angle $2(\vec u_1, \vec u_2)$, de $D_1$ vers $D_2$. Inverser l'ordre change le signe de l'angle.
> - La décomposition en réflexions est la méthode de référence pour composer des rotations à la main, et une construction classique à l'oral.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
