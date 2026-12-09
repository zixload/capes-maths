---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 12"
---

# TD 12 — Matrices et applications linéaires

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/02 - Matrices et déterminants|Thème 2 — Matrices et déterminants]] · même thème : TD 8, TD 13 · en partie : TD 31 · touche aussi : thème 1 (Algèbre linéaire).

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/05 - Applications linéaires et rang|Applications linéaires et rang]] · [[15 - Notes de cours/02 - Matrices et déterminants/02 - Matrices et applications linéaires, changement de base|Matrices et applications linéaires, changement de base]] · livre Exo7 Algèbre, chapitre 12.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Rang d'une famille** : $\operatorname{rg}(v_1, \ldots, v_p) = \dim \operatorname{Vect}(v_1, \ldots, v_p)$. **Rang d'une matrice** : le rang de la famille de ses colonnes. Il ne change pas par opérations élémentaires sur les colonnes (ni sur les lignes), et $\operatorname{rg} A = \operatorname{rg} {}^tA$. On le lit sur une forme échelonnée : c'est le nombre de colonnes non nulles.
>
> **Application linéaire en dimension finie** : $f$ est entièrement déterminée par les images des vecteurs d'une base, et ces images peuvent être choisies librement. Le **rang** de $f$ est $\operatorname{rg} f = \dim \operatorname{Im} f$ ; si $(e_1, \ldots, e_n)$ est une base de $E$, alors $\operatorname{Im} f = \operatorname{Vect}\big(f(e_1), \ldots, f(e_n)\big)$.
> - **Théorème du rang** : $\dim E = \dim \operatorname{Ker} f + \operatorname{rg} f$.
> - Si $\dim E = \dim F$ (en particulier pour un endomorphisme) : **$f$ injective $\iff$ $f$ surjective $\iff$ $f$ bijective**.
>
> **Matrice d'une application linéaire** : $\operatorname{Mat}_{\mathcal{B}, \mathcal{B}'}(f)$ a pour $j$-ième colonne les coordonnées de $f(e_j)$ dans la base d'arrivée $\mathcal{B}'$. Si $X$ et $Y$ sont les colonnes des coordonnées de $x$ et de $f(x)$, alors $Y = AX$.
> - La composée correspond au produit : $\operatorname{Mat}(g \circ f) = \operatorname{Mat}(g) \times \operatorname{Mat}(f)$ (avec des bases compatibles).
> - $f$ est bijective si et seulement si sa matrice (carrée) est inversible, et alors $\operatorname{Mat}(f^{-1}) = \operatorname{Mat}(f)^{-1}$. Le rang de $f$ est le rang de sa matrice.
>
> **Changement de bases** : la **matrice de passage** $P = P_{\mathcal{B}, \mathcal{B}'}$ a pour colonnes les coordonnées des vecteurs de la **nouvelle** base $\mathcal{B}'$ dans l'**ancienne** $\mathcal{B}$. Elle est inversible, $P^{-1} = P_{\mathcal{B}', \mathcal{B}}$.
> - Vecteurs : $X = PX'$ (ancienne colonne $= P \times$ nouvelle colonne), donc $X' = P^{-1}X$.
> - Endomorphismes : si $A = \operatorname{Mat}_{\mathcal{B}}(f)$ et $B = \operatorname{Mat}_{\mathcal{B}'}(f)$, alors **$B = P^{-1}AP$**.
> - $A$ et $B$ sont **semblables** s'il existe $P$ inversible avec $B = P^{-1}AP$ : ce sont les matrices d'un même endomorphisme dans deux bases. Alors $B^n = P^{-1}A^nP$, et $A$, $B$ ont même rang et même **trace** ($\operatorname{tr} A = \sum a_{ii}$, avec $\operatorname{tr}(AB) = \operatorname{tr}(BA)$).

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 12 d'Exo7, avec des corrigés rédigés pour toi. Les rangs se calculent par pivot de Gauss, sur les colonnes ou sur les lignes : les déterminants viendront au chapitre 13.*

**§ 1 — Rang d'une famille de vecteurs**

### Exercice 1 ★
*Exo7, chapitre 12, mini-exercices du § 1, n° 1.*

1. Quel est le rang de la famille $\big((1, 2, 1), (3, 4, 2), (0, -2, -1), (2, 2, 1)\big)$ de $\mathbb{R}^3$ ?
2. Même question pour la famille $\big((1, t, 1), (t, 1, t), (1, 1, t)\big)$, en fonction du paramètre $t \in \mathbb{R}$.

> [!tip]- Indication
> 1. Cherche des relations simples entre les vecteurs : par exemple, compare $v_2 - v_1$ et $v_4$.

> [!success]- Corrigé
> 1. Notons $v_1, \ldots, v_4$ ces vecteurs. On remarque $v_4 = v_2 - v_1$ et $v_3 = v_2 - 3v_1$. Les quatre vecteurs engendrent donc le même espace que $v_1$ et $v_2$, qui ne sont pas colinéaires : **le rang vaut 2**.
> 2. Notons $u, v, w$ ces vecteurs. Une relation $au + bv + cw = 0$ s'écrit
>    $$a + tb + c = 0, \qquad ta + b + c = 0, \qquad a + tb + tc = 0.$$
>    - La première équation moins la troisième donne $(1 - t)c = 0$.
>    - Si $t \neq 1$ : $c = 0$, puis $a + tb = 0$ et $ta + b = 0$, d'où $a = -tb$ et $(1 - t^2)b = 0$. Si de plus $t \neq -1$, alors $b = 0$ puis $a = 0$ : la famille est libre, **rang 3**.
>    - Si $t = -1$ : $v = (-1, 1, -1) = -u$, et $w = (1, 1, -1)$ n'est pas colinéaire à $u$ : **rang 2**.
>    - Si $t = 1$ : les trois vecteurs valent $(1, 1, 1)$ : **rang 1**.

> [!warning]- À surveiller
> - Le rang de $p$ vecteurs de $\mathbb{R}^n$ est au plus $\min(n, p)$ : ici au plus 3 pour quatre vecteurs de $\mathbb{R}^3$.
> - Dans une discussion selon un paramètre, traite à part chaque valeur qui annule un coefficient par lequel tu voudrais diviser.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7, chapitre 12, mini-exercices du § 1, n° 2.*

Mettre sous forme échelonnée par rapport aux colonnes, puis calculer le rang, des matrices
$$A = \begin{pmatrix} 1 & 2 & -4 & -2 & -1 \\ 0 & -2 & 4 & 2 & 0 \\ 1 & 1 & -2 & -1 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 7 & 2 & 5 \\ -2 & 1 & 1 & 5 \\ -1 & 2 & 1 & 4 \\ 1 & 4 & 1 & 2 \end{pmatrix}.$$

> [!tip]- Indication
> On travaille sur les colonnes $C_1, C_2, \ldots$ : les opérations $C_j \leftarrow C_j - \lambda C_1$ annulent la première ligne à partir de la deuxième colonne ; puis on recommence avec la deuxième ligne et les colonnes suivantes.

> [!success]- Corrigé
> - Pour $A$ : $C_2 \leftarrow C_2 - 2C_1$, $C_3 \leftarrow C_3 + 4C_1$, $C_4 \leftarrow C_4 + 2C_1$, $C_5 \leftarrow C_5 + C_1$ donnent les colonnes $(1, 0, 1)$, $(0, -2, -1)$, $(0, 4, 2)$, $(0, 2, 1)$, $(0, 0, 2)$. Puis $C_3 \leftarrow C_3 + 2C_2$ et $C_4 \leftarrow C_4 + C_2$ annulent $C_3$ et $C_4$. On échange enfin $C_3$ et $C_5$ :
>    $$A \sim \begin{pmatrix} 1 & 0 & 0 & 0 & 0 \\ 0 & -2 & 0 & 0 & 0 \\ 1 & -1 & 2 & 0 & 0 \end{pmatrix}, \qquad \operatorname{rg} A = 3.$$
> - Pour $B$ : $C_2 \leftarrow C_2 - 7C_1$, $C_3 \leftarrow C_3 - 2C_1$, $C_4 \leftarrow C_4 - 5C_1$ donnent $(0, 15, 9, -3)$, $(0, 5, 3, -1)$, $(0, 15, 9, -3)$ : la deuxième et la quatrième colonnes valent trois fois la troisième. Après $C_2 \leftarrow C_2 - 3C_3$, $C_4 \leftarrow C_4 - 3C_3$ et l'échange de $C_2$ et $C_3$ :
>    $$B \sim \begin{pmatrix} 1 & 0 & 0 & 0 \\ -2 & 5 & 0 & 0 \\ -1 & 3 & 0 & 0 \\ 1 & -1 & 0 & 0 \end{pmatrix}, \qquad \operatorname{rg} B = 2.$$

> [!warning]- À surveiller
> - Sur les colonnes, une forme échelonnée est un « escalier qui descend » : chaque colonne non nulle commence strictement plus bas que la précédente. Le rang est le nombre de colonnes non nulles.
> - Contrôle pour $B$ : dans la matrice de départ, $C_2 = C_1 + 3C_3$, puisque $(1 + 6, -2 + 3, -1 + 3, 1 + 3) = (7, 1, 2, 4)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7, chapitre 12, mini-exercices du § 1, n° 3 à 5.*

1. Calculer le rang de $\begin{pmatrix} 2 & 4 & -5 & -7 \\ -1 & 3 & 1 & 2 \\ 1 & a & -2 & b \end{pmatrix}$ en fonction de $a, b \in \mathbb{R}$, par opérations sur les colonnes.
2. Retrouver ce résultat en utilisant les vecteurs lignes.
3. Soit $f : E \to F$ une application linéaire et $v_1, \ldots, v_p \in E$. Quelle inégalité relie le rang de la famille $\big(f(v_1), \ldots, f(v_p)\big)$ et celui de la famille $(v_1, \ldots, v_p)$ ? Que se passe-t-il si $f$ est injective ?

> [!success]- Corrigé
> 1. Les opérations $C_2 \leftarrow 2C_2 - 4C_1$, $C_3 \leftarrow 2C_3 + 5C_1$, $C_4 \leftarrow 2C_4 + 7C_1$ (on multiplie par 2 pour éviter les fractions, ce qui ne change pas le rang) donnent les colonnes $(2, -1, 1)$, $(0, 10, 2a - 4)$, $(0, -3, 1)$, $(0, -3, 2b + 7)$. Le rang vaut $1 + r$, où $r$ est le rang des vecteurs $(10, 2a - 4)$, $(-3, 1)$, $(-3, 2b + 7)$ de $\mathbb{R}^2$ (on a retiré la première coordonnée, nulle).
>    - $r \geqslant 1$ car $(-3, 1) \neq 0$, et $r = 1$ si et seulement si les deux autres vecteurs sont colinéaires à $(-3, 1)$.
>    - $(10, 2a - 4)$ est colinéaire à $(-3, 1)$ $\iff$ $10 \times 1 - (2a - 4)(-3) = 0$ $\iff$ $6a - 2 = 0$ $\iff$ $a = \frac13$.
>    - $(-3, 2b + 7)$ est colinéaire à $(-3, 1)$ $\iff$ $2b + 7 = 1$ $\iff$ $b = -3$.
>    - **Rang 2 si $(a, b) = \big(\frac13, -3\big)$, rang 3 sinon.**
> 2. Les lignes $L_1 = (2, 4, -5, -7)$ et $L_2 = (-1, 3, 1, 2)$ ne sont pas colinéaires : le rang vaut 2 ou 3, et il vaut 2 si et seulement si $L_3 \in \operatorname{Vect}(L_1, L_2)$. On cherche $L_3 = \lambda L_1 + \mu L_2$ : les colonnes 1 et 3 donnent $2\lambda - \mu = 1$ et $-5\lambda + \mu = -2$, d'où $\lambda = \frac13$ et $\mu = -\frac13$. Les colonnes 2 et 4 imposent alors $a = \frac43 - 1 = \frac13$ et $b = -\frac73 - \frac23 = -3$. Même conclusion, car $\operatorname{rg} A = \operatorname{rg} {}^tA$.
> 3. On a $\operatorname{Vect}\big(f(v_1), \ldots, f(v_p)\big) = f(G)$ avec $G = \operatorname{Vect}(v_1, \ldots, v_p)$. La restriction $f_{|G} : G \to F$ est linéaire, d'image $f(G)$, et le théorème du rang donne $\dim f(G) = \dim G - \dim \operatorname{Ker} f_{|G} \leqslant \dim G$. Donc
>    $$\operatorname{rg}\big(f(v_1), \ldots, f(v_p)\big) \leqslant \operatorname{rg}(v_1, \ldots, v_p),$$
>    avec **égalité si $f$ est injective** (alors $\operatorname{Ker} f_{|G} = \{0\}$).

> [!warning]- À surveiller
> - Au 1, il faut **deux** conditions pour que le rang tombe à 2 : avec $a = \frac13$ seulement, le rang reste égal à 3.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Applications linéaires en dimension finie**

### Exercice 4 ★
*Exo7, chapitre 12, mini-exercices du § 2, n° 1 à 3.*

1. Soit $(e_1, e_2, e_3)$ la base canonique de $\mathbb{R}^3$. Donner l'expression de $f(x, y, z)$, où $f : \mathbb{R}^3 \to \mathbb{R}^3$ est l'application linéaire qui envoie $e_1$ sur son opposé, $e_2$ sur le vecteur nul et $e_3$ sur $e_1 + e_2 + e_3$.
2. Soit $f : \mathbb{R}^3 \to \mathbb{R}^2$, $f(x, y, z) = (x - 2y - 3z, 2y + 3z)$. Donner une base du noyau, une base de l'image, et vérifier le théorème du rang.
3. Même question avec $f : \mathbb{R}^3 \to \mathbb{R}^3$, $f(x, y, z) = (-y + z, x + z, x + y)$.

> [!success]- Corrigé
> 1. Par linéarité, $f(x, y, z) = xf(e_1) + yf(e_2) + zf(e_3) = -xe_1 + z(e_1 + e_2 + e_3)$, soit $f(x, y, z) = (-x + z, z, z)$.
> 2. $f(x, y, z) = 0$ $\iff$ $2y + 3z = 0$ et $x = 2y + 3z = 0$ : $\operatorname{Ker} f = \operatorname{Vect}\big((0, 3, -2)\big)$, de dimension 1. L'image contient $f(e_1) = (1, 0)$ et $f(e_2) = (-2, 2)$, non colinéaires : $\operatorname{Im} f = \mathbb{R}^2$, de base $\big((1, 0), (0, 1)\big)$. Théorème du rang : $1 + 2 = 3 = \dim \mathbb{R}^3$.
> 3. $f(x, y, z) = 0$ $\iff$ $z = y$, $x = -z$, $x = -y$ : $\operatorname{Ker} f = \operatorname{Vect}\big((-1, 1, 1)\big)$. L'image est engendrée par $f(e_1) = (0, 1, 1)$, $f(e_2) = (-1, 0, 1)$ et $f(e_3) = (1, 1, 0) = f(e_1) - f(e_2)$ : elle a pour base $\big((0, 1, 1), (-1, 0, 1)\big)$, c'est le plan d'équation $X - Y + Z = 0$. Théorème du rang : $1 + 2 = 3$.

> [!warning]- À surveiller
> - Le théorème du rang sert de **vérification**, mais il évite aussi des calculs : sachant $\dim \operatorname{Ker} f = 1$, on sait d'avance que l'image est de dimension 2, et deux vecteurs non colinéaires de l'image suffisent pour en avoir une base.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exo7, chapitre 12, mini-exercices du § 2, n° 4 et 5.*

1. Soit $f : \mathbb{R}_n[X] \to \mathbb{R}_n[X]$ l'application linéaire qui envoie $X^k$ sur $X^{k-1}$ pour $1 \leqslant k \leqslant n$, et $1$ sur $0$. Donner une base du noyau et de l'image, et vérifier le théorème du rang.
2. Lorsque c'est possible, donner la dimension du noyau et le rang, et dire si $f$ peut être injective, surjective, bijective :
   - $f : \mathbb{R}^7 \to \mathbb{R}^4$ linéaire surjective ;
   - $f : \mathbb{R}^5 \to \mathbb{R}^8$ linéaire injective ;
   - $f : \mathbb{R}^4 \to \mathbb{R}^4$ linéaire surjective ;
   - $f : \mathbb{R}^6 \to \mathbb{R}^6$ linéaire injective.

> [!success]- Corrigé
> 1. Pour $P = a_0 + a_1X + \cdots + a_nX^n$, on a $f(P) = a_1 + a_2X + \cdots + a_nX^{n-1}$. Donc $f(P) = 0 \iff a_1 = \cdots = a_n = 0$ : $\operatorname{Ker} f = \operatorname{Vect}(1) = \mathbb{R}_0[X]$. L'image est $\operatorname{Vect}(1, X, \ldots, X^{n-1}) = \mathbb{R}_{n-1}[X]$, de dimension $n$. Théorème du rang : $1 + n = \dim \mathbb{R}_n[X]$.
> 2. Avec $\dim E = \dim \operatorname{Ker} f + \operatorname{rg} f$ :
>    - surjective de $\mathbb{R}^7$ dans $\mathbb{R}^4$ : $\operatorname{rg} f = 4$ et $\dim \operatorname{Ker} f = 3$ ; jamais injective, donc jamais bijective ;
>    - injective de $\mathbb{R}^5$ dans $\mathbb{R}^8$ : $\dim \operatorname{Ker} f = 0$ et $\operatorname{rg} f = 5 < 8$ ; jamais surjective ;
>    - surjective de $\mathbb{R}^4$ dans $\mathbb{R}^4$ : $\operatorname{rg} f = 4$ et $\dim \operatorname{Ker} f = 0$ ; injective, donc **bijective** ;
>    - injective de $\mathbb{R}^6$ dans $\mathbb{R}^6$ : $\operatorname{rg} f = 6$ ; surjective, donc **bijective**.

> [!warning]- À surveiller
> - Ce $f$ ressemble à la dérivation, sans le coefficient $k$ ; la dérivation a le même noyau et la même image.
> - À retenir : de $\mathbb{R}^p$ dans $\mathbb{R}^n$, injective impose $p \leqslant n$, et surjective impose $p \geqslant n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Matrice d'une application linéaire**

### Exercice 6 ★★
*Exo7, chapitre 12, mini-exercices du § 3, n° 1.*

Donner la matrice, dans la base canonique, des applications linéaires suivantes de $\mathbb{R}^2$ dans $\mathbb{R}^2$ : $f_1$, la symétrie par rapport à l'axe $(Oy)$ ; $f_2$, la symétrie par rapport à la droite $y = x$ ; $f_3$, la projection orthogonale sur l'axe $(Oy)$ ; $f_4$, la rotation d'angle $\frac{\pi}{4}$. Calculer quelques matrices de composées $f_i \circ f_j$ et, lorsque c'est possible, les matrices des $f_i^{-1}$.

> [!tip]- Indication
> La première colonne est l'image de $e_1 = (1, 0)$, la deuxième celle de $e_2 = (0, 1)$ : fais un dessin pour chacune.

> [!success]- Corrigé
> - On a $f_1(x, y) = (-x, y)$, $f_2(x, y) = (y, x)$, $f_3(x, y) = (0, y)$, et la rotation d'angle $\theta$ envoie $e_1$ sur $(\cos\theta, \sin\theta)$ et $e_2$ sur $(-\sin\theta, \cos\theta)$ :
>    $$A_1 = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}, \quad A_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad A_3 = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}, \quad A_4 = \frac{\sqrt2}{2}\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}.$$
> - Composées (la matrice de $f_i \circ f_j$ est $A_iA_j$) :
>    - $f_1 \circ f_2$ est la rotation d'angle $\frac{\pi}{2}$, mais $f_2 \circ f_1$ est la rotation d'angle $-\frac{\pi}{2}$. **L'ordre compte** :
>    $$A_1A_2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad A_2A_1 = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}.$$
>    - $A_4^2 = A_1A_2$ : deux rotations d'angle $\frac{\pi}{4}$ font une rotation d'angle $\frac{\pi}{2}$.
>    - $A_3A_1 = A_1A_3 = A_3$ : symétriser par rapport à $(Oy)$ puis projeter sur $(Oy)$ revient à projeter.
> - Inverses : $f_1 \circ f_1 = f_2 \circ f_2 = \mathrm{id}$, donc $A_1^{-1} = A_1$ et $A_2^{-1} = A_2$. $f_3$ n'est pas bijective ($\operatorname{rg} A_3 = 1$) : pas d'inverse. $f_4^{-1}$ est la rotation d'angle $-\frac{\pi}{4}$ :
>    $$A_4^{-1} = \frac{\sqrt2}{2}\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}.$$

> [!warning]- À surveiller
> - Le produit $A_iA_j$ correspond à « d'abord $f_j$, puis $f_i$ » : on lit de droite à gauche, comme dans $f_i \circ f_j$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★
*Exo7, chapitre 12, mini-exercices du § 3, n° 2.*

Même travail pour les applications suivantes de $\mathbb{R}^3$ dans $\mathbb{R}^3$ : $f_1$, l'homothétie de rapport $\lambda$ ; $f_2$, la réflexion (symétrie orthogonale) par rapport au plan $(Oxz)$ ; $f_3$, la rotation d'axe $(Oz)$ et d'angle $-\frac{\pi}{2}$ ; $f_4$, la projection orthogonale sur le plan $(Oyz)$.

> [!success]- Corrigé
> - On a $f_1 = \lambda\,\mathrm{id}$, $f_2(x, y, z) = (x, -y, z)$, $f_3(x, y, z) = (y, -x, z)$ (dans le plan $(Oxy)$, $e_1 \mapsto -e_2$ et $e_2 \mapsto e_1$ ; $e_3$ est fixe) et $f_4(x, y, z) = (0, y, z)$ :
>    $$A_1 = \lambda I_3, \quad A_2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_3 = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad A_4 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
> - Composées : $A_1$ commute avec tout ($A_1A_j = A_jA_1 = \lambda A_j$). En revanche $f_2 \circ f_3$ est la réflexion par rapport au plan $x = y$, alors que $f_3 \circ f_2$ est la réflexion par rapport au plan $x = -y$ :
>    $$A_2A_3 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad A_3A_2 = \begin{pmatrix} 0 & -1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
> - Inverses : $A_1^{-1} = \frac{1}{\lambda}I_3$ si $\lambda \neq 0$ ; $A_2^{-1} = A_2$ ; $f_4$ (et $f_1$ si $\lambda = 0$) n'est pas bijective. $f_3^{-1}$ est la rotation d'axe $(Oz)$ et d'angle $+\frac{\pi}{2}$ :
>    $$A_3^{-1} = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Changement de bases**

### Exercice 8 ★★
*Exo7, chapitre 12, mini-exercices du § 4 (dans $\mathbb{R}^2$).*

Soit $f : \mathbb{R}^2 \to \mathbb{R}^2$ définie par $f(x, y) = (2x + y, 3x - 2y)$, soit $v = (3, -4)$ (coordonnées dans la base canonique $\mathcal{B}_0$), et soit $\mathcal{B}_1 = \big((3, 2), (2, 2)\big)$.
1. Calculer la matrice de $f$ dans la base canonique.
2. Calculer les coordonnées de $f(v)$ dans la base canonique.
3. Calculer la matrice de passage de $\mathcal{B}_0$ à $\mathcal{B}_1$.
4. En déduire les coordonnées de $v$ et de $f(v)$ dans la base $\mathcal{B}_1$.
5. Calculer la matrice de $f$ dans la base $\mathcal{B}_1$.

> [!success]- Corrigé
> 1. Les colonnes sont $f(e_1) = (2, 3)$ et $f(e_2) = (1, -2)$ :
>    $$A = \begin{pmatrix} 2 & 1 \\ 3 & -2 \end{pmatrix}.$$
> 2. $f(v) = \big(2 \times 3 + (-4), 3 \times 3 - 2 \times (-4)\big) = (2, 17)$.
> 3. Les colonnes de $P$ sont les vecteurs de $\mathcal{B}_1$ ; $\det P = 2$ :
>    $$P = \begin{pmatrix} 3 & 2 \\ 2 & 2 \end{pmatrix}, \qquad P^{-1} = \frac12\begin{pmatrix} 2 & -2 \\ -2 & 3 \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ -1 & \frac32 \end{pmatrix}.$$
> 4. $X' = P^{-1}X$ : $v$ a pour coordonnées $(7, -9)$ dans $\mathcal{B}_1$, et $f(v)$ a pour coordonnées $\big(-15, \frac{47}{2}\big)$. Vérification : $7(3, 2) - 9(2, 2) = (3, -4)$ et $-15(3, 2) + \frac{47}{2}(2, 2) = (2, 17)$.
> 5. On calcule $B = P^{-1}AP$ :
>    $$B = \begin{pmatrix} 3 & 4 \\ -\frac12 & -3 \end{pmatrix}.$$
>    Vérification directe : $f(3, 2) = (8, 5) = 3(3, 2) - \frac12(2, 2)$ et $f(2, 2) = (6, 2) = 4(3, 2) - 3(2, 2)$.

> [!warning]- À surveiller
> - Double contrôle : $B$ appliquée aux coordonnées de $v$ dans $\mathcal{B}_1$ redonne celles de $f(v)$, car $3 \times 7 + 4 \times (-9) = -15$ et $-\frac12 \times 7 + (-3) \times (-9) = \frac{47}{2}$.
> - Ne confonds pas $P$ et $P^{-1}$ : les colonnes de $P$ sont les **nouveaux** vecteurs écrits dans l'**ancienne** base.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, chapitre 12, mini-exercices du § 4 (dans $\mathbb{R}^3$).*

Même exercice avec $f : \mathbb{R}^3 \to \mathbb{R}^3$, $f(x, y, z) = (x - 2y, y - 2z, z - 2x)$, $v = (3, -2, 1)$ et $\mathcal{B}_1 = \big((0, 1, 2), (2, 0, 1), (1, 2, 0)\big)$.

> [!tip]- Indication
> Pour inverser $P$, résous $PX' = X$ avec $X = (x, y, z)$ quelconque, par pivot de Gauss.

> [!success]- Corrigé
> 1. Les colonnes sont $f(e_1) = (1, 0, -2)$, $f(e_2) = (-2, 1, 0)$, $f(e_3) = (0, -2, 1)$ :
>    $$A = \begin{pmatrix} 1 & -2 & 0 \\ 0 & 1 & -2 \\ -2 & 0 & 1 \end{pmatrix}.$$
> 2. $f(v) = (3 + 4, -2 - 2, 1 - 6) = (7, -4, -5)$.
> 3. $P$ a pour colonnes les vecteurs de $\mathcal{B}_1$, et on l'inverse par pivot de Gauss (vérifier $PP^{-1} = I_3$) :
>    $$P = \begin{pmatrix} 0 & 2 & 1 \\ 1 & 0 & 2 \\ 2 & 1 & 0 \end{pmatrix}, \qquad P^{-1} = \frac19\begin{pmatrix} -2 & 1 & 4 \\ 4 & -2 & 1 \\ 1 & 4 & -2 \end{pmatrix}.$$
> 4. Avec $X' = P^{-1}X$ : $v$ a pour coordonnées $\frac19(-4, 17, -7)$ dans $\mathcal{B}_1$, et $f(v)$ a pour coordonnées $\frac19(-38, 31, 1)$.
> 5. $B = P^{-1}AP = A$ : surprise, la matrice ne change pas ! Vérification sur le premier vecteur : $f(0, 1, 2) = (-2, -3, 2) = 1 \cdot (0, 1, 2) + 0 \cdot (2, 0, 1) - 2 \cdot (1, 2, 0)$, et $(1, 0, -2)$ est bien la première colonne de $A$.

> [!warning]- À surveiller
> - $B = A$ signifie $P^{-1}AP = A$, c'est-à-dire $AP = PA$ : ici $A$ et $P$ commutent (ce sont deux matrices « circulantes », dont chaque ligne est la précédente décalée d'un cran). C'est particulier à cet exemple : en général, $B \neq A$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Matrice d'une application linéaire » (fic00162) en entier, et les exercices de la fiche « Applications linéaires » (fic00018) gardés depuis le TD 10 parce qu'ils utilisent le théorème du rang. Le corrigé d'Exo7 calcule parfois des rangs avec des déterminants $3 \times 3$ : ici, on passe par le pivot de Gauss (les déterminants sont au chapitre 13).*

**§ A — Rang d'une matrice**

### Exercice 10 ★
*Exo7, fiche « Matrice d'une application linéaire », exercice 7.*

Soit $A = \begin{pmatrix} a & 2 & -1 & b \\ 3 & 0 & 1 & -4 \\ 5 & 4 & -1 & 2 \end{pmatrix}$, avec $a, b \in \mathbb{R}$.
1. Montrer que $\operatorname{rg} A \geqslant 2$.
2. Pour quelles valeurs de $a$ et $b$ a-t-on $\operatorname{rg} A = 2$ ?

> [!success]- Corrigé
> 1. Les lignes $L_2 = (3, 0, 1, -4)$ et $L_3 = (5, 4, -1, 2)$ ne sont pas colinéaires (regarder les deux premières coordonnées), donc le rang des lignes, qui est le rang de $A$, vaut au moins 2. Autre façon : les colonnes $C_2 = (2, 0, 4)$ et $C_3 = (-1, 1, -1)$ ne sont pas colinéaires.
> 2. Comme $\operatorname{rg} A \leqslant 3$ (trois lignes), $\operatorname{rg} A = 2$ si et seulement si $L_1 \in \operatorname{Vect}(L_2, L_3)$, c'est-à-dire s'il existe $\lambda, \mu$ avec $(a, 2, -1, b) = \lambda(3, 0, 1, -4) + \mu(5, 4, -1, 2)$ :
>    - les coordonnées 2 et 3 donnent $4\mu = 2$ et $\lambda - \mu = -1$, soit $\mu = \frac12$ et $\lambda = -\frac12$ ;
>    - les coordonnées 1 et 4 imposent alors $a = 3\lambda + 5\mu = 1$ et $b = -4\lambda + 2\mu = 3$.
>    - **$\operatorname{rg} A = 2$ si et seulement si $(a, b) = (1, 3)$**, et $\operatorname{rg} A = 3$ sinon.

> [!warning]- À surveiller
> - Les lignes et les colonnes engendrent des espaces de **même dimension**, mais ce ne sont pas les mêmes espaces : l'un est dans $\mathbb{R}^4$, l'autre dans $\mathbb{R}^3$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Matrice d'une application linéaire », exercice 8.*

Calculer le rang, puis une base du noyau et une base de l'image de l'application linéaire associée à chacune des matrices
$$A = \begin{pmatrix} 1 & 2 & 1 \\ 3 & 4 & 1 \\ 5 & 6 & 1 \\ 7 & 8 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 2 & 2 & -1 & 7 \\ 4 & 3 & -1 & 11 \\ 0 & -1 & 2 & -4 \\ 3 & 3 & -2 & 11 \end{pmatrix}.$$

> [!tip]- Indication
> Pour $A$, compare $C_1 + C_3$ et $C_2$. Pour $B$, résous $BX = 0$ par pivot de Gauss : les colonnes qui portent les pivots donnent une base de l'image.

> [!success]- Corrigé
> - **Matrice $A$** ($f_A : \mathbb{R}^3 \to \mathbb{R}^4$). On remarque $C_2 = C_1 + C_3$, et $C_1$, $C_3$ ne sont pas colinéaires : $\operatorname{rg} A = 2$ et $\operatorname{Im} f_A = \operatorname{Vect}\big((1, 3, 5, 7), (1, 1, 1, 1)\big)$. Par le théorème du rang, $\dim \operatorname{Ker} f_A = 3 - 2 = 1$ ; la relation $C_1 - C_2 + C_3 = 0$ signifie $f_A(1, -1, 1) = 0$, donc $\operatorname{Ker} f_A = \operatorname{Vect}\big((1, -1, 1)\big)$.
> - **Matrice $B$** ($f_B : \mathbb{R}^4 \to \mathbb{R}^4$). Le pivot de Gauss sur le système $BX = 0$ conduit à la forme réduite
>    $$\begin{pmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 \end{pmatrix},$$
>    soit $x = -t$, $y = -2t$, $z = t$ : $\operatorname{Ker} f_B = \operatorname{Vect}\big((-1, -2, 1, 1)\big)$. Le rang vaut $4 - 1 = 3$, et les trois premières colonnes de $B$ (celles des pivots) forment une base de l'image : $\operatorname{Im} f_B = \operatorname{Vect}\big((2, 4, 0, 3), (2, 3, -1, 3), (-1, -1, 2, -2)\big)$.

> [!warning]- À surveiller
> - Les opérations sur les **lignes** ne changent pas les relations linéaires entre les **colonnes** (elles reviennent à multiplier à gauche par une matrice inversible). C'est pourquoi les colonnes de $B$ qui portent les pivots forment une base de l'image. Il faut prendre les colonnes de $B$, **pas** celles de la forme réduite.
> - La dernière colonne de la forme réduite se lit comme une relation : $C_4 = C_1 + 2C_2 - C_3$ dans $B$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Théorème du rang**

### Exercice 12 ★
*Exo7, fiche « Applications linéaires », exercice 7 (application $f_4$), puis exercice classique.*

1. Soit $f : \mathbb{R}_3[X] \to \mathbb{R}^3$, $f(P) = \big(P(-1), P(0), P(1)\big)$. Déterminer $\operatorname{Ker} f$ et $\operatorname{Im} f$. $f$ est-elle injective ? surjective ?
2. Soient $E$, $F$ deux espaces de même dimension finie $n$ et $f : E \to F$ linéaire. Montrer que $f$ injective $\iff$ $f$ surjective $\iff$ $f$ bijective.
3. Donner un contre-exemple en dimension infinie : un endomorphisme de $\mathbb{R}[X]$ injectif et non surjectif, puis un surjectif et non injectif.

> [!success]- Corrigé
> 1. $f$ est linéaire (chaque évaluation $P \mapsto P(a)$ l'est). $P \in \operatorname{Ker} f$ $\iff$ $-1, 0, 1$ sont racines de $P$ $\iff$ $X(X - 1)(X + 1)$ divise $P$ ; comme $\deg P \leqslant 3$, $P = a(X^3 - X)$. Donc $\operatorname{Ker} f = \operatorname{Vect}(X^3 - X)$ : **pas injective**. Théorème du rang : $\operatorname{rg} f = 4 - 1 = 3 = \dim \mathbb{R}^3$, donc $\operatorname{Im} f = \mathbb{R}^3$ : **surjective**.
> 2. Le théorème du rang donne $n = \dim \operatorname{Ker} f + \operatorname{rg} f$. Donc $f$ injective $\iff$ $\dim \operatorname{Ker} f = 0$ $\iff$ $\operatorname{rg} f = n$ $\iff$ $\operatorname{Im} f = F$ (sous-espace de même dimension que $F$) $\iff$ $f$ surjective. Et bijective signifie injective et surjective.
> 3. $P \mapsto XP$ est injective ($XP = 0 \Rightarrow P = 0$) mais pas surjective (le polynôme $1$ n'est pas atteint). La dérivation $P \mapsto P'$ est surjective (tout polynôme a une primitive polynomiale) mais pas injective ($1' = 0$).

> [!warning]- À surveiller
> - Au 1, le théorème du rang évite de construire des antécédents (on pourrait aussi utiliser les polynômes de Lagrange : voir l'annale 2016 de la partie 3).
> - Le 2 est **l'**outil du chapitre pour les endomorphismes : on prouve seulement l'injectivité (noyau nul), et la surjectivité vient gratuitement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★
*Exo7, fiche « Applications linéaires », exercice 8.*

Soit $E$ un espace vectoriel de dimension 3, $(e_1, e_2, e_3)$ une base de $E$ et $t \in \mathbb{R}$. Démontrer que les conditions $\varphi(e_1) = e_1 + e_2$, $\varphi(e_2) = e_1 - e_2$, $\varphi(e_3) = e_1 + te_3$ définissent une application linéaire $\varphi : E \to E$. Écrire l'image du vecteur $x = \alpha_1e_1 + \alpha_2e_2 + \alpha_3e_3$. Comment choisir $t$ pour que $\varphi$ soit injective ? surjective ?

> [!success]- Corrigé
> - Une application linéaire est définie, de façon unique, par les images (choisies librement) des vecteurs d'une base : $\varphi$ existe et est unique. Par linéarité,
>    $$\varphi(x) = (\alpha_1 + \alpha_2 + \alpha_3)e_1 + (\alpha_1 - \alpha_2)e_2 + t\alpha_3e_3.$$
> - $\varphi(x) = 0$ $\iff$ $\alpha_1 + \alpha_2 + \alpha_3 = 0$, $\alpha_1 = \alpha_2$ et $t\alpha_3 = 0$.
>    - Si $t \neq 0$ : $\alpha_3 = 0$, puis $\alpha_1 = \alpha_2 = 0$. $\operatorname{Ker} \varphi = \{0\}$ : $\varphi$ est injective, donc bijective (endomorphisme en dimension finie).
>    - Si $t = 0$ : $\alpha_1 = \alpha_2 = -\frac{\alpha_3}{2}$, donc $\operatorname{Ker} \varphi = \operatorname{Vect}(e_1 + e_2 - 2e_3)$ : ni injective, ni surjective (rang 2).
> - **$\varphi$ est injective $\iff$ $\varphi$ est surjective $\iff$ $t \neq 0$.**

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Applications linéaires », exercice 12.*

Soit $n \geqslant 1$, $E = \mathbb{R}_n[X]$ et $f : E \to E$ définie par $f(P) = P + (1 - X)P'$. Montrer que $f$ est linéaire, et donner une base de $\operatorname{Ker} f$ et une base de $\operatorname{Im} f$.

> [!tip]- Indication
> Calcule $f(X^k)$. Pour une description plus parlante de l'image, calcule la dérivée de $f(P)$ : que vaut-elle en $1$ ?

> [!success]- Corrigé
> - **Linéarité.** La dérivation est linéaire, la multiplication par $1 - X$ aussi, et $\deg f(P) \leqslant n$ : $f$ est un endomorphisme de $E$.
> - $f(X^k) = X^k + (1 - X)kX^{k-1} = kX^{k-1} + (1 - k)X^k$. En particulier $f(1) = 1$, $f(X) = 1$, et pour $k \geqslant 2$, $f(X^k)$ est de degré exactement $k$.
> - **Image.** $\operatorname{Im} f = \operatorname{Vect}\big(f(1), f(X), \ldots, f(X^n)\big) = \operatorname{Vect}\big(1, f(X^2), \ldots, f(X^n)\big)$, car $f(X) = f(1)$. Ces $n$ polynômes ont des degrés distincts $0, 2, 3, \ldots, n$ : ils sont libres. Donc $\operatorname{rg} f = n$, et $\big(1, 2X - X^2, \ldots, nX^{n-1} + (1 - n)X^n\big)$ est une base de $\operatorname{Im} f$.
> - **Noyau.** Par le théorème du rang, $\dim \operatorname{Ker} f = (n + 1) - n = 1$. Or $f(X - 1) = (X - 1) + (1 - X) = 0$ : $\operatorname{Ker} f = \operatorname{Vect}(X - 1)$.
> - **Image, autrement.** $f(P)' = P' - P' + (1 - X)P'' = (1 - X)P''$, donc $f(P)'(1) = 0$. Ainsi $\operatorname{Im} f \subset H = \{Q \in E \mid Q'(1) = 0\}$. $H$ est le noyau de la forme linéaire non nulle $Q \mapsto Q'(1)$, de rang 1, donc $\dim H = n$ : par égalité des dimensions, $\operatorname{Im} f = H$, de base $\big(1, (X - 1)^2, \ldots, (X - 1)^n\big)$.

> [!warning]- À surveiller
> - Le cas $k = 1$ est spécial : le coefficient $1 - k$ s'annule et $f(X)$ tombe en degré 0. C'est là que se cache le noyau.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Applications linéaires », exercice 3.*

Soit $E$ un espace vectoriel, et $E_1$, $E_2$ deux sous-espaces de dimension finie de $E$. On définit $f : E_1 \times E_2 \to E$ par $f(x_1, x_2) = x_1 + x_2$.
1. Montrer que $f$ est linéaire.
2. Déterminer le noyau et l'image de $f$.
3. Que donne le théorème du rang ?

> [!tip]- Indication
> 3. $\dim(E_1 \times E_2) = \dim E_1 + \dim E_2$ : si $(u_i)$ est une base de $E_1$ et $(w_j)$ une base de $E_2$, les $(u_i, 0)$ et les $(0, w_j)$ forment une base de $E_1 \times E_2$.

> [!success]- Corrigé
> 1. $f\big(\lambda(x_1, x_2) + \mu(y_1, y_2)\big) = (\lambda x_1 + \mu y_1) + (\lambda x_2 + \mu y_2) = \lambda f(x_1, x_2) + \mu f(y_1, y_2)$.
> 2. $\operatorname{Im} f = \{x_1 + x_2 \mid x_1 \in E_1, x_2 \in E_2\} = E_1 + E_2$. Et $(x_1, x_2) \in \operatorname{Ker} f$ $\iff$ $x_2 = -x_1$, ce qui impose $x_1 \in E_1 \cap E_2$ : $\operatorname{Ker} f = \{(x, -x) \mid x \in E_1 \cap E_2\}$. L'application $x \mapsto (x, -x)$ est un isomorphisme de $E_1 \cap E_2$ sur $\operatorname{Ker} f$, donc $\dim \operatorname{Ker} f = \dim(E_1 \cap E_2)$.
> 3. $\dim(E_1 \times E_2) = \dim \operatorname{Ker} f + \operatorname{rg} f$ s'écrit
>    $$\dim E_1 + \dim E_2 = \dim(E_1 \cap E_2) + \dim(E_1 + E_2).$$
>    C'est la **formule de Grassmann** du TD 11, démontrée d'une deuxième façon.

> [!warning]- À surveiller
> - Preuve très appréciée au concours : courte, et elle montre qu'on sait choisir la bonne application linéaire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Applications linéaires », exercice 6.*

Soient $E$, $F$ de dimensions finies et $u, v \in \mathcal{L}(E, F)$.
1. Montrer que $\operatorname{rg}(u + v) \leqslant \operatorname{rg} u + \operatorname{rg} v$.
2. En déduire que $|\operatorname{rg} u - \operatorname{rg} v| \leqslant \operatorname{rg}(u + v)$.

> [!success]- Corrigé
> 1. Pour $x \in E$, $(u + v)(x) = u(x) + v(x) \in \operatorname{Im} u + \operatorname{Im} v$. Donc $\operatorname{Im}(u + v) \subset \operatorname{Im} u + \operatorname{Im} v$ et, par la formule de Grassmann,
>    $$\operatorname{rg}(u + v) \leqslant \dim(\operatorname{Im} u + \operatorname{Im} v) \leqslant \dim \operatorname{Im} u + \dim \operatorname{Im} v = \operatorname{rg} u + \operatorname{rg} v.$$
> 2. On applique le 1 à $u = (u + v) + (-v)$ : $\operatorname{rg} u \leqslant \operatorname{rg}(u + v) + \operatorname{rg} v$, car $\operatorname{Im}(-v) = \operatorname{Im} v$. Donc $\operatorname{rg} u - \operatorname{rg} v \leqslant \operatorname{rg}(u + v)$, et en échangeant $u$ et $v$, $\operatorname{rg} v - \operatorname{rg} u \leqslant \operatorname{rg}(u + v)$.

> [!warning]- À surveiller
> - C'est la même astuce que pour l'inégalité triangulaire renversée $\big||a| - |b|\big| \leqslant |a + b|$ : écrire $a = (a + b) + (-b)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Applications linéaires », exercice 4.*

Soit $E$ de dimension $n$ et $f \in \mathcal{L}(E)$. Montrer que les deux assertions suivantes sont équivalentes : (i) $\operatorname{Ker} f = \operatorname{Im} f$ ; (ii) $f^2 = 0$ et $n = 2\operatorname{rg} f$.

> [!success]- Corrigé
> - (i) $\Rightarrow$ (ii). Pour tout $x$, $f(x) \in \operatorname{Im} f = \operatorname{Ker} f$, donc $f\big(f(x)\big) = 0$ : $f^2 = 0$. Le théorème du rang donne $n = \dim \operatorname{Ker} f + \operatorname{rg} f = 2\operatorname{rg} f$.
> - (ii) $\Rightarrow$ (i). $f^2 = 0$ donne $\operatorname{Im} f \subset \operatorname{Ker} f$. Et $\dim \operatorname{Ker} f = n - \operatorname{rg} f = \operatorname{rg} f = \dim \operatorname{Im} f$ : une inclusion et l'égalité des dimensions donnent $\operatorname{Ker} f = \operatorname{Im} f$.

> [!warning]- À surveiller
> - En particulier, $n$ doit être **pair**. Exemple pour $n = 2$ : $f(x, y) = (y, 0)$, de matrice $E_{12}$ dans la base canonique, vérifie $\operatorname{Ker} f = \operatorname{Im} f = \operatorname{Vect}(e_1)$.
> - Réflexe à avoir : $f \circ g = 0$ $\iff$ $\operatorname{Im} g \subset \operatorname{Ker} f$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★★
*Exo7, fiche « Applications linéaires », exercice 11.*

Soit $E = \mathbb{R}_n[X]$, et $A$, $B$ deux polynômes réels de degré $n + 1$. Pour $P \in E$, on note $f(P)$ le reste de la division euclidienne de $AP$ par $B$.
1. Montrer que $f$ est un endomorphisme de $E$.
2. Montrer que $f$ est bijective si et seulement si $A$ et $B$ sont premiers entre eux.

> [!tip]- Indication
> 1. Pour la linéarité, utilise l'unicité du reste.
> 2. Bijective $\iff$ injective (dimension finie). Pour le sens « non premiers entre eux $\Rightarrow$ non injective », cherche un $P$ non nul de degré $\leqslant n$ tel que $B$ divise $AP$.

> [!success]- Corrigé
> 1. Le reste est de degré $< \deg B = n + 1$, donc $f(P) \in E$. Si $AP_1 = BQ_1 + f(P_1)$ et $AP_2 = BQ_2 + f(P_2)$, alors $A(\lambda P_1 + \mu P_2) = B(\lambda Q_1 + \mu Q_2) + \big(\lambda f(P_1) + \mu f(P_2)\big)$, avec $\deg\big(\lambda f(P_1) + \mu f(P_2)\big) < n + 1$. Par unicité de la division euclidienne, $f(\lambda P_1 + \mu P_2) = \lambda f(P_1) + \mu f(P_2)$.
> 2. $f$ est un endomorphisme en dimension finie : bijective $\iff$ injective $\iff$ (pour $P \in E$, $B \mid AP \Rightarrow P = 0$).
>    - Si $A \wedge B = 1$ et $B \mid AP$ : par le lemme de Gauss, $B \mid P$ ; comme $\deg P \leqslant n < \deg B$, $P = 0$. Donc $f$ est injective, puis bijective.
>    - Si $D = A \wedge B$ n'est pas constant : $A = DA_1$ et $B = DB_1$ avec $\deg B_1 = n + 1 - \deg D \leqslant n$, donc $B_1 \in E$ et $B_1 \neq 0$. Or $AB_1 = DA_1B_1 = A_1B$ est divisible par $B$ : $f(B_1) = 0$, et $f$ n'est pas injective.

> [!warning]- À surveiller
> - La dimension finie est indispensable pour passer d'« injective » à « bijective ». Prouver la surjectivité directement demanderait une relation de Bézout.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Matrices d'applications linéaires et changements de base**

### Exercice 19 ★
*Exo7, fiche « Matrice d'une application linéaire », exercice 1.*

Soit $\mathcal{B} = (\vec\imath, \vec\jmath)$ la base canonique de $\mathbb{R}^2$, et $f$ la projection sur la droite $\mathbb{R}\vec\imath$ parallèlement à la droite $\mathbb{R}(\vec\imath + \vec\jmath)$. On pose $\mathcal{B}' = (\vec\imath - \vec\jmath, -2\vec\imath + 3\vec\jmath)$. Déterminer $\operatorname{Mat}_{\mathcal{B}, \mathcal{B}}(f)$, $\operatorname{Mat}_{\mathcal{B}', \mathcal{B}}(f)$ et $\operatorname{Mat}_{\mathcal{B}', \mathcal{B}'}(f)$ (la première base indiquée est celle de départ, la seconde celle d'arrivée).

> [!tip]- Indication
> Décompose $(x, y) = a\vec\imath + b(\vec\imath + \vec\jmath)$ : la projection garde $a\vec\imath$.

> [!success]- Corrigé
> - $(x, y) = (x - y)\vec\imath + y(\vec\imath + \vec\jmath)$, donc $f(x, y) = (x - y, 0)$, puis $f(\vec\imath) = \vec\imath$ et $f(\vec\jmath) = -\vec\imath$.
> - Avec $u = \vec\imath - \vec\jmath$ et $v = -2\vec\imath + 3\vec\jmath$ : $f(u) = 2\vec\imath$ et $f(v) = -5\vec\imath$, écrits dans $\mathcal{B}$.
> - Il faut ensuite écrire $f(u)$ et $f(v)$ dans $\mathcal{B}'$. En résolvant, $\vec\imath = 3u + v$ (et $\vec\jmath = 2u + v$). Donc $f(u) = 6u + 2v$ et $f(v) = -15u - 5v$.
> - Bilan :
>    $$\operatorname{Mat}_{\mathcal{B}, \mathcal{B}}(f) = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}, \quad \operatorname{Mat}_{\mathcal{B}', \mathcal{B}}(f) = \begin{pmatrix} 2 & -5 \\ 0 & 0 \end{pmatrix}, \quad \operatorname{Mat}_{\mathcal{B}', \mathcal{B}'}(f) = \begin{pmatrix} 6 & -15 \\ 2 & -5 \end{pmatrix}.$$
>    On retrouve la dernière par $P^{-1}AP$, où $P$, de colonnes $(1, -1)$ et $(-2, 3)$, est la matrice de passage de $\mathcal{B}$ à $\mathcal{B}'$.

> [!warning]- À surveiller
> - $\operatorname{Mat}_{\mathcal{B}}(f)$ et $\operatorname{Mat}_{\mathcal{B}'}(f)$ sont semblables : même trace ($1 = 6 - 5$) et même rang ($1$). La matrice « mixte » $\operatorname{Mat}_{\mathcal{B}', \mathcal{B}}(f)$ vaut $AP$ ; elle n'est pas semblable à $A$ en général.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★
*Exo7, fiche « Matrice d'une application linéaire », exercice 2.*

Soit $\mathcal{B} = (e_1, e_2, e_3)$ une base de $\mathbb{R}^3$, et $\varphi$ l'endomorphisme défini par $\varphi(e_1) = e_3$, $\varphi(e_2) = -e_1 + e_2 + e_3$ et $\varphi(e_3) = e_3$.
1. Écrire la matrice $A$ de $\varphi$ dans $\mathcal{B}$. Déterminer le noyau de $\varphi$.
2. On pose $f_1 = e_1 - e_3$, $f_2 = e_1 - e_2$, $f_3 = -e_1 + e_2 + e_3$. Calculer $e_1, e_2, e_3$ en fonction de $f_1, f_2, f_3$. En déduire que $\mathcal{B}' = (f_1, f_2, f_3)$ est une base.
3. Calculer $\varphi(f_1)$, $\varphi(f_2)$, $\varphi(f_3)$, puis la matrice $B$ de $\varphi$ dans $\mathcal{B}'$. Quelle est la nature de $\varphi$ ?
4. On pose $P = \begin{pmatrix} 1 & 1 & -1 \\ 0 & -1 & 1 \\ -1 & 0 & 1 \end{pmatrix}$. Vérifier que $P$ est inversible et calculer $P^{-1}$. Quelle relation lie $A$, $B$, $P$ et $P^{-1}$ ?

> [!success]- Corrigé
> 1. Les colonnes de $A$ sont les coordonnées de $\varphi(e_1)$, $\varphi(e_2)$, $\varphi(e_3)$ :
>    $$A = \begin{pmatrix} 0 & -1 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix}.$$
>    $AX = 0$ $\iff$ $y = 0$ et $x + y + z = 0$ : $\operatorname{Ker} \varphi = \operatorname{Vect}(e_1 - e_3)$.
> 2. On a $f_2 - f_1 = -e_2 + e_3$ et $f_3 + f_1 = e_2$, d'où $e_2 = f_1 + f_3$, puis $e_3 = (f_2 - f_1) + e_2 = f_2 + f_3$ et $e_1 = f_1 + e_3 = f_1 + f_2 + f_3$. Les trois vecteurs de la base $\mathcal{B}$ sont dans $\operatorname{Vect}(f_1, f_2, f_3)$ : la famille est génératrice, avec 3 vecteurs en dimension 3, c'est donc une base.
> 3. $\varphi(f_1) = e_3 - e_3 = 0$, $\varphi(f_2) = e_3 - (-e_1 + e_2 + e_3) = e_1 - e_2 = f_2$, et $\varphi(f_3) = -e_3 + (-e_1 + e_2 + e_3) + e_3 = f_3$. Donc
>    $$B = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix},$$
>    et $\varphi$ est la **projection** sur $\operatorname{Vect}(f_2, f_3)$ parallèlement à $\operatorname{Vect}(f_1)$.
> 4. $P$ est la matrice de passage de $\mathcal{B}$ à $\mathcal{B}'$ (ses colonnes sont $f_1, f_2, f_3$ écrits dans $\mathcal{B}$), donc elle est inversible. $P^{-1}$ a pour colonnes les coordonnées de $e_1, e_2, e_3$ dans $\mathcal{B}'$, lues au 2 :
>    $$P^{-1} = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \end{pmatrix}, \qquad B = P^{-1}AP.$$

> [!warning]- À surveiller
> - Au 4, le 2 a déjà fait le travail : exprimer l'ancienne base dans la nouvelle, c'est exactement calculer $P^{-1}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★
*Exo7, fiche « Matrice d'une application linéaire », exercice 3.*

Soit $f$ l'endomorphisme de $\mathbb{R}^3$ de matrice $A = \begin{pmatrix} 15 & -11 & 5 \\ 20 & -15 & 8 \\ 8 & -7 & 6 \end{pmatrix}$ dans la base canonique. Soient $e'_1 = (2, 3, 1)$, $e'_2 = (3, 4, 1)$ et $e'_3 = (1, 2, 2)$. Montrer que $\mathcal{B}' = (e'_1, e'_2, e'_3)$ est une base de $\mathbb{R}^3$ et déterminer la matrice de $f$ dans $\mathcal{B}'$.

> [!tip]- Indication
> Calcule directement $f(e'_1)$, $f(e'_2)$, $f(e'_3)$ : bonne surprise garantie.

> [!success]- Corrigé
> - $Ae'_1 = (30 - 33 + 5, 40 - 45 + 8, 16 - 21 + 6) = (2, 3, 1) = e'_1$.
> - $Ae'_2 = (45 - 44 + 5, 60 - 60 + 8, 24 - 28 + 6) = (6, 8, 2) = 2e'_2$.
> - $Ae'_3 = (15 - 22 + 10, 20 - 30 + 16, 8 - 14 + 12) = (3, 6, 6) = 3e'_3$.
> - $\mathcal{B}'$ est une base, car la matrice $P$ dont les colonnes sont $e'_1, e'_2, e'_3$ est inversible (vérifier $PP^{-1} = I_3$) :
>    $$P = \begin{pmatrix} 2 & 3 & 1 \\ 3 & 4 & 2 \\ 1 & 1 & 2 \end{pmatrix}, \qquad P^{-1} = \begin{pmatrix} -6 & 5 & -2 \\ 4 & -3 & 1 \\ 1 & -1 & 1 \end{pmatrix}.$$
> - Les colonnes de $\operatorname{Mat}_{\mathcal{B}'}(f)$ sont les coordonnées de $f(e'_1) = e'_1$, $f(e'_2) = 2e'_2$, $f(e'_3) = 3e'_3$ dans $\mathcal{B}'$ :
>    $$\operatorname{Mat}_{\mathcal{B}'}(f) = P^{-1}AP = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}.$$

> [!warning]- À surveiller
> - On vient de **diagonaliser** $A$ : les $e'_i$ sont des vecteurs propres, de valeurs propres 1, 2, 3. C'est l'objet du chapitre sur la réduction.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Matrice d'une application linéaire », exercice 6.*

Soit $f$ l'endomorphisme de $\mathbb{R}^2$ de matrice $A = \begin{pmatrix} 2 & \frac23 \\ -\frac52 & -\frac23 \end{pmatrix}$ dans la base canonique. Soient $e_1 = (-2, 3)$ et $e_2 = (-2, 5)$.
1. Montrer que $\mathcal{B}' = (e_1, e_2)$ est une base de $\mathbb{R}^2$ et déterminer $\operatorname{Mat}_{\mathcal{B}'}(f)$.
2. Calculer $A^n$ pour $n \in \mathbb{N}$.
3. Déterminer les suites $(x_n)$ et $(y_n)$ telles que $x_{n+1} = 2x_n + \frac23y_n$ et $y_{n+1} = -\frac52x_n - \frac23y_n$, en fonction de $x_0$ et $y_0$.

> [!success]- Corrigé
> 1. La matrice $P$ de colonnes $e_1, e_2$ a pour déterminant $-10 + 6 = -4 \neq 0$ : $\mathcal{B}'$ est une base, et
>    $$P = \begin{pmatrix} -2 & -2 \\ 3 & 5 \end{pmatrix}, \qquad P^{-1} = -\frac14\begin{pmatrix} 5 & 2 \\ -3 & -2 \end{pmatrix}.$$
>    Directement : $Ae_1 = (-4 + 2, 5 - 2) = e_1$ et $Ae_2 = \big(-4 + \frac{10}{3}, 5 - \frac{10}{3}\big) = \big(-\frac23, \frac53\big) = \frac13e_2$. Donc $D = \operatorname{Mat}_{\mathcal{B}'}(f) = \operatorname{diag}\big(1, \frac13\big)$.
> 2. $A = PDP^{-1}$, donc $A^n = PD^nP^{-1}$ avec $D^n = \operatorname{diag}(1, 3^{-n})$. Le calcul donne
>    $$A^n = \frac14\begin{pmatrix} 10 - 6 \cdot 3^{-n} & 4 - 4 \cdot 3^{-n} \\ -15 + 15 \cdot 3^{-n} & -6 + 10 \cdot 3^{-n} \end{pmatrix}.$$
>    Contrôle : pour $n = 0$ on retrouve $I_2$, et pour $n = 1$ on retrouve $A$.
> 3. Avec $X_n$ la colonne de coordonnées $x_n$, $y_n$, on a $X_{n+1} = AX_n$, donc $X_n = A^nX_0$ :
>    $$x_n = \frac14\big((10 - 6 \cdot 3^{-n})x_0 + (4 - 4 \cdot 3^{-n})y_0\big),$$
>    $$y_n = \frac14\big((-15 + 15 \cdot 3^{-n})x_0 + (-6 + 10 \cdot 3^{-n})y_0\big).$$
>    En particulier, $x_n \to \frac{5x_0 + 2y_0}{2}$ et $y_n \to -\frac{15x_0 + 6y_0}{4}$.

> [!warning]- À surveiller
> - Méthode à retenir, elle tombe souvent : trouver une base où la matrice est diagonale, puis $A^n = PD^nP^{-1}$. C'est la démarche de l'annale 2021 (partie C) du TD 10.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★
*Exo7, fiche « Matrice d'une application linéaire », exercices 4 et 5.*

1. Soit $A \in \mathcal{M}_n(\mathbb{R})$ la matrice dont les coefficients valent $1$ sur la seconde diagonale ($a_{i, n+1-i} = 1$) et $0$ ailleurs. Calculer $A^p$ pour $p \in \mathbb{Z}$.
2. Soient $A$ et $B = P^{-1}AP$ deux matrices semblables. Montrer que : si $A$ est inversible, $B$ l'est ; si $A^n = I$ pour un $n \geqslant 1$, alors $B^n = I$ ; si $A^n = 0$, alors $B^n = 0$ ; si $A = \lambda I$, alors $B = \lambda I$.

> [!tip]- Indication
> 1. Raisonne sur l'application linéaire $f$ associée : que fait $f$ aux vecteurs $e_i$ de la base canonique ?

> [!success]- Corrigé
> 1. $f(e_i) = e_{n+1-i}$, donc $f \circ f(e_i) = e_{n+1-(n+1-i)} = e_i$ : $f \circ f = \mathrm{id}$, soit $A^2 = I_n$. Donc $A$ est inversible, $A^{-1} = A$, et pour $p \in \mathbb{Z}$ : $A^p = I_n$ si $p$ est pair, $A^p = A$ si $p$ est impair.
> 2. 
>    - $B \times P^{-1}A^{-1}P = P^{-1}AA^{-1}P = I$, et de même dans l'autre sens : $B$ est inversible, $B^{-1} = P^{-1}A^{-1}P$.
>    - $B^n = (P^{-1}AP)(P^{-1}AP)\cdots(P^{-1}AP) = P^{-1}A^nP$, car les $PP^{-1}$ intermédiaires se simplifient. Donc $A^n = I \Rightarrow B^n = P^{-1}P = I$, et $A^n = 0 \Rightarrow B^n = 0$.
>    - $B = P^{-1}(\lambda I)P = \lambda P^{-1}P = \lambda I$.

> [!warning]- À surveiller
> - Le dernier point dit que **$\lambda I$ n'est semblable qu'à elle-même**. Par exemple, $I_2 + E_{12}$ (des $1$ sur la diagonale et en haut à droite, un $0$ en bas à gauche) n'est pas semblable à $I_2$, bien que ces deux matrices aient même trace et même rang.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★★
*Exo7, fiche « Matrice d'une application linéaire », exercices 9 et 10.*

1. Soit $E$ de dimension $n$ et $f \in \mathcal{L}(E)$ tel que $f \circ f = f$.
   1. Montrer que $E = \operatorname{Ker} f \oplus \operatorname{Im} f$.
   2. En déduire une base de $E$ dans laquelle la matrice de $f$ est $\begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$, où $r = \operatorname{rg} f$.
2. Trouver, à similitude près, toutes les matrices $M \in \mathcal{M}_3(\mathbb{R})$ telles que : (a) $M^2 = 0$ ; (b) $M^2 = M$ ; (c) $M^2 = I_3$.

> [!tip]- Indication
> 2. (a) $M^2 = 0$ donne $\operatorname{Im} f \subset \operatorname{Ker} f$ : utilise le théorème du rang pour trouver les valeurs possibles du rang. (c) Pose $N = \frac12(I_3 + M)$ et calcule $N^2$.

> [!success]- Corrigé
> 1. 
>    1. Si $x \in \operatorname{Ker} f \cap \operatorname{Im} f$ : $x = f(y)$ et $0 = f(x) = f\big(f(y)\big) = f(y) = x$. Pour tout $x \in E$, $x = \big(x - f(x)\big) + f(x)$, avec $f\big(x - f(x)\big) = f(x) - f(x) = 0$. Donc $E = \operatorname{Ker} f \oplus \operatorname{Im} f$.
>    2. Si $y = f(z) \in \operatorname{Im} f$, alors $f(y) = f\big(f(z)\big) = f(z) = y$ : $f$ fixe chaque vecteur de son image. On prend une base $(e_1, \ldots, e_r)$ de $\operatorname{Im} f$ et une base $(e_{r+1}, \ldots, e_n)$ de $\operatorname{Ker} f$ : par la somme directe, $(e_1, \ldots, e_n)$ est une base de $E$, avec $f(e_i) = e_i$ pour $i \leqslant r$ et $f(e_i) = 0$ pour $i > r$. D'où la matrice annoncée : $f$ est la projection sur $\operatorname{Im} f$ parallèlement à $\operatorname{Ker} f$.
> 2. Soit $f$ l'endomorphisme de $\mathbb{R}^3$ canoniquement associé à $M$.
>    - (a) Si $M \neq 0$ : $\operatorname{Im} f \subset \operatorname{Ker} f$ donne $\operatorname{rg} f \leqslant \dim \operatorname{Ker} f = 3 - \operatorname{rg} f$, donc $\operatorname{rg} f = 1$ et $\dim \operatorname{Ker} f = 2$. On prend $e_3$ avec $f(e_3) \neq 0$, on pose $e_1 = f(e_3)$, qui est dans $\operatorname{Ker} f$, et on complète en une base $(e_1, e_2)$ de $\operatorname{Ker} f$. Comme $e_3 \notin \operatorname{Ker} f = \operatorname{Vect}(e_1, e_2)$, la famille $(e_1, e_2, e_3)$ est libre, donc une base, et la matrice de $f$ dans cette base est
>    $$E_{13} = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.$$
>    Conclusion : $M = 0$, ou $M$ est semblable à $E_{13}$.
>    - (b) Par le 1, $M$ est semblable à $\operatorname{diag}(0, 0, 0)$, $\operatorname{diag}(1, 0, 0)$, $\operatorname{diag}(1, 1, 0)$ ou $I_3$, selon que le rang vaut 0, 1, 2 ou 3.
>    - (c) $N = \frac12(I_3 + M)$ vérifie $N^2 = \frac14(I_3 + 2M + M^2)$, donc $N^2 = N$ $\iff$ $M^2 = I_3$. Par (b), $N = P^{-1}DP$ avec $D$ l'une des quatre matrices diagonales, et $M = 2N - I_3 = P^{-1}(2D - I_3)P$ : $M$ est semblable à $-I_3$, $\operatorname{diag}(1, -1, -1)$, $\operatorname{diag}(1, 1, -1)$ ou $I_3$.

> [!warning]- À surveiller
> - Géométriquement, (b) donne les projections et (c) les symétries ; projection et symétrie sont liées par $p = \frac12(\mathrm{id} + s)$ (TD 10).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Matrice d'une application linéaire », exercice 11.*

Soit $n \geqslant 2$ et $f : \mathbb{R}_n[X] \to \mathbb{R}[X]$, $f(P) = P(X + 1) + P(X - 1) - 2P(X)$.
1. Montrer que $f$ est linéaire et que son image est incluse dans $\mathbb{R}_n[X]$.
2. Pour $n = 3$, donner la matrice de $f$ dans la base $(1, X, X^2, X^3)$. Décrire ensuite la matrice pour $n$ quelconque.
3. Déterminer le noyau et l'image de $f$, et leurs dimensions.
4. Soit $Q \in \operatorname{Im} f$. Montrer qu'il existe un unique $P \in \mathbb{R}_n[X]$ tel que $f(P) = Q$ et $P(0) = P'(0) = 0$.

> [!tip]- Indication
> 2. Développe $(X + 1)^p + (X - 1)^p$ avec le binôme : les termes $X^k$ avec $p - k$ impair se compensent.

> [!success]- Corrigé
> 1. $P \mapsto P(X + 1)$ et $P \mapsto P(X - 1)$ sont linéaires (on compose $P$ à droite par un polynôme fixé), donc $f$ aussi. Si $\deg P \leqslant n$, chaque terme est de degré $\leqslant n$.
> 2. $f(1) = 0$, $f(X) = 0$, $f(X^2) = 2$ et $f(X^3) = 6X$, d'où pour $n = 3$ la matrice
>    $$\begin{pmatrix} 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 6 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}.$$
>    En général, $f(X^p) = \sum_{k=0}^{p} \binom{p}{k}\big(1 + (-1)^{p-k}\big)X^k - 2X^p$, et le terme $k = p$ se simplifie avec $-2X^p$. Le coefficient en ligne $k$, colonne $p$ (numérotées à partir de 0) vaut donc $2\binom{p}{k}$ si $k < p$ et $p - k$ est pair, et $0$ sinon : la matrice est strictement triangulaire supérieure, avec des zéros une case sur deux.
> 3. Pour $p \geqslant 2$, $f(X^p)$ est de degré exactement $p - 2$ (coefficient dominant $2\binom{p}{p-2} = p(p - 1) \neq 0$). Donc $f(X^2), \ldots, f(X^n)$ sont de degrés $0, 1, \ldots, n - 2$ : c'est une base de $\mathbb{R}_{n-2}[X]$. Comme $f(1) = f(X) = 0$, $\operatorname{Im} f = \mathbb{R}_{n-2}[X]$, de dimension $n - 1$. Par le théorème du rang, $\dim \operatorname{Ker} f = (n + 1) - (n - 1) = 2$, et $1, X \in \operatorname{Ker} f$ : $\operatorname{Ker} f = \operatorname{Vect}(1, X) = \mathbb{R}_1[X]$.
> 4. 
>    - Existence : soit $R$ tel que $f(R) = Q$. On pose $P = R - R(0) - R'(0)X$. Alors $P(0) = 0$, $P'(0) = R'(0) - R'(0) = 0$, et $f(P) = f(R) - R(0)f(1) - R'(0)f(X) = Q$.
>    - Unicité : si $P$ et $\tilde{P}$ conviennent, $f(P - \tilde{P}) = 0$, donc $P - \tilde{P} = aX + b$ ; les conditions en 0 donnent $b = 0$, puis $a = 0$.

> [!warning]- À surveiller
> - $f(P)$ est une « dérivée seconde discrète » : $f(P)(x) = P(x + 1) - 2P(x) + P(x - 1)$. Comme $P \mapsto P''$, elle annule exactement les polynômes de degré $\leqslant 1$ et fait baisser le degré de 2.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★
*Exo7, fiche « Matrice d'une application linéaire », exercice 12.*

La **trace** d'une matrice carrée $A = (a_{ij})$ d'ordre $n$ est $\operatorname{tr} A = \sum_{i=1}^{n} a_{ii}$.
1. Montrer que $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ pour $A, B \in \mathcal{M}_n(\mathbb{K})$.
2. Soit $f$ un endomorphisme d'un espace $E$ de dimension $n$, de matrice $M$ dans une base $e$ et $M'$ dans une base $e'$. Montrer que $\operatorname{tr} M = \operatorname{tr} M'$. On note $\operatorname{tr} f$ cette valeur commune.
3. Montrer que si $g$ est un autre endomorphisme de $E$, alors $\operatorname{tr}(f \circ g - g \circ f) = 0$.

> [!success]- Corrigé
> 1. $(AB)_{ii} = \sum_{k} a_{ik}b_{ki}$, donc $\operatorname{tr}(AB) = \sum_{i}\sum_{k} a_{ik}b_{ki}$. De même, en appelant $k$ l'indice de ligne, $\operatorname{tr}(BA) = \sum_{k}\sum_{i} b_{ki}a_{ik}$ : c'est la même somme double.
> 2. $M' = P^{-1}MP$, donc $\operatorname{tr} M' = \operatorname{tr}\big(P^{-1}(MP)\big) = \operatorname{tr}\big((MP)P^{-1}\big) = \operatorname{tr} M$.
> 3. Soient $A$ et $B$ les matrices de $f$ et $g$ dans une même base. La trace est linéaire, donc $\operatorname{tr}(f \circ g - g \circ f) = \operatorname{tr}(AB) - \operatorname{tr}(BA) = 0$.

> [!warning]- À surveiller
> - Conséquence classique : il n'existe pas de matrices $A$, $B$ telles que $AB - BA = I_n$ (la trace vaudrait $0$ d'un côté et $n$ de l'autre).
> - **Attention** : en général, $\operatorname{tr}(AB) \neq \operatorname{tr} A \times \operatorname{tr} B$, et $\operatorname{tr}(ABC) \neq \operatorname{tr}(BAC)$ : on ne peut permuter que circulairement, $\operatorname{tr}(ABC) = \operatorname{tr}(BCA) = \operatorname{tr}(CAB)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Trois extraits où il faut reconnaître la matrice d'une application linéaire, utiliser le théorème du rang ou des matrices semblables. Les questions de ces problèmes qui utilisent les déterminants ou les valeurs propres sont pour les TD suivants.*

**CAPES 2016, épreuve 1, problème 1 : la question A.II (remplacée au TD 5 par une preuve directe) et la partie D.II.** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], pages 1 et 3. Rappel du TD 5 : pour $a_1, \ldots, a_n$ réels deux à deux distincts ($n \geqslant 2$), les polynômes de Lagrange $L_k = \prod_{i \neq k} \frac{X - a_i}{a_k - a_i}$ sont dans $\mathbb{R}_{n-1}[X]$ et vérifient $L_k(a_i) = 1$ si $i = k$, $L_k(a_i) = 0$ sinon.

### Exercice 27 ★★ (annale 2016, questions A.II et D.II)
1. *(A.II)* Les $a_k$ étant deux à deux distincts, on considère l'application $F$ de $\mathbb{R}_{n-1}[X]$ dans $\mathbb{R}^n$ définie par $F(P) = \big(P(a_1), \ldots, P(a_n)\big)$.
   - (1.1) Montrer que $F$ est une application linéaire.
   - (1.2) Soit $(e_1, \ldots, e_n)$ la base canonique de $\mathbb{R}^n$. Pour $k \in [\![1, n]\!]$, montrer qu'il existe $P \in \mathbb{R}_{n-1}[X]$ tel que $F(P) = e_k$.
   - (1.3) Montrer que $F$ est surjective, puis justifier que $F$ est bijective.
2. *(D.II)* Soient maintenant $a_1, \ldots, a_n$ des réels quelconques (l'application $F$ est définie et linéaire de la même façon), et $A$ la matrice de Vandermonde de coefficients $a_{ij} = a_i^{\,j-1}$ :
   $$A = \begin{pmatrix} 1 & a_1 & a_1^2 & \cdots & a_1^{n-1} \\ 1 & a_2 & a_2^2 & \cdots & a_2^{n-1} \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & a_n & a_n^2 & \cdots & a_n^{n-1} \end{pmatrix}.$$
   - (2.1) Montrer que $A$ est la matrice de l'application linéaire $F$ dans des bases bien choisies.
   - (2.2) En déduire que si les $a_k$ sont deux à deux distincts, $A$ est inversible.
   - (2.3) Qu'en est-il si deux des $a_k$ sont égaux ?
   - (2.4) Conclure.

> [!tip]- Indication
> 2.1. Calcule $F(X^{j-1})$ : c'est un vecteur de $\mathbb{R}^n$, à comparer avec la $j$-ième colonne de $A$.
> 2.3. Regarde deux lignes de $A$.

> [!success]- Corrigé
> 1. 
>    1. Pour $P, Q \in \mathbb{R}_{n-1}[X]$ et $\lambda, \mu$ réels : $(\lambda P + \mu Q)(a_i) = \lambda P(a_i) + \mu Q(a_i)$ pour chaque $i$, donc $F(\lambda P + \mu Q) = \lambda F(P) + \mu F(Q)$.
>    2. $P = L_k$ convient : $F(L_k) = \big(L_k(a_1), \ldots, L_k(a_n)\big) = e_k$.
>    3. $\operatorname{Im} F$ est un sous-espace qui contient $e_1, \ldots, e_n$, donc $\operatorname{Im} F = \mathbb{R}^n$ : $F$ est surjective. Comme $\dim \mathbb{R}_{n-1}[X] = n = \dim \mathbb{R}^n$, $F$ est bijective (surjective entre deux espaces de même dimension finie).
> 2. 
>    1. On prend la base $(1, X, \ldots, X^{n-1})$ de $\mathbb{R}_{n-1}[X]$ au départ et la base canonique de $\mathbb{R}^n$ à l'arrivée. $F(X^{j-1}) = \big(a_1^{\,j-1}, \ldots, a_n^{\,j-1}\big)$ est exactement la $j$-ième colonne de $A$ : $A$ est la matrice de $F$ dans ces bases (avec la convention $a^0 = 1$, même si $a = 0$).
>    2. Si les $a_k$ sont deux à deux distincts, $F$ est bijective (question 1), donc sa matrice $A$ est inversible.
>    3. Si $a_i = a_j$ avec $i \neq j$, les lignes $i$ et $j$ de $A$ sont égales : $\operatorname{rg} A = \operatorname{rg} {}^tA \leqslant n - 1$, et $A$ n'est pas inversible. Autre argument : le polynôme $\prod_{k \neq j}(X - a_k)$, de degré $n - 1$, est non nul et s'annule en tous les $a_k$, donc $F$ n'est pas injective.
>    4. **$A$ est inversible si et seulement si les $a_k$ sont deux à deux distincts.**

> [!warning]- À surveiller
> - Au 1.3, **justifie** l'égalité des dimensions : $\mathbb{R}_{n-1}[X]$ a pour base $(1, X, \ldots, X^{n-1})$, soit $n$ vecteurs.
> - Les questions D.I et D.III du sujet calculent le déterminant de Vandermonde : ce sera pour le TD 13.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2013, épreuve 2, problème 1 « Puissances de matrices » : questions C.2 et D.5.1.** Sujet complet : [[20 - Annales PDF/2013 - Épreuve 2.pdf|2013, épreuve 2]], page 3. Contexte : $A \in \mathcal{M}_p(\mathbb{C})$, et $u$ est l'endomorphisme de $\mathbb{C}^p$ de matrice $A$ dans la base canonique. On admet le résultat de la partie B : si la suite $(A^n)$ converge vers $L$ (coefficient par coefficient), alors $A^nX \to LX$ pour toute colonne $X$.

### Exercice 28 ★★★ (annale 2013, questions C.2 et D.5.1)
1. *(C.2)* On suppose que la suite $(A^n)_{n \in \mathbb{N}}$ converge. Montrer que $\operatorname{Ker}(u - \mathrm{Id}) \cap \operatorname{Im}(u - \mathrm{Id}) = \{0\}$.
2. *(D.5.1)* On suppose seulement que $\operatorname{Ker}(u - \mathrm{Id}) \cap \operatorname{Im}(u - \mathrm{Id}) = \{0\}$ (le sujet fait d'autres hypothèses à cet endroit, mais elles ne servent pas ici). Montrer que $\operatorname{Ker}(u - \mathrm{Id})$ et $\operatorname{Im}(u - \mathrm{Id})$ sont deux sous-espaces supplémentaires dans $\mathbb{C}^p$, stables par $u$.

> [!tip]- Indication
> 1. Prends $x$ dans l'intersection : $u(x) = x$ et $x = u(y) - y$. Calcule $u^n(y)$ en fonction de $y$, $x$ et $n$.

> [!success]- Corrigé
> 1. Soit $x \in \operatorname{Ker}(u - \mathrm{Id}) \cap \operatorname{Im}(u - \mathrm{Id})$ : $u(x) = x$, et il existe $y$ tel que $x = u(y) - y$.
>    - Par récurrence, $u^n(y) = y + nx$ : c'est vrai pour $n = 0$, et si c'est vrai au rang $n$, alors $u^{n+1}(y) = u(y) + nu(x) = (y + x) + nx = y + (n + 1)x$.
>    - Matriciellement, avec $X$ et $Y$ les colonnes de $x$ et $y$ : $A^nY = Y + nX$. Le membre de gauche converge vers $LY$ (partie B), donc $nX = A^nY - Y$ converge.
>    - Chaque coordonnée $nx_i$ converge, ce qui impose $x_i = 0$ (sinon $|nx_i| \to +\infty$). Donc $x = 0$.
> 2. 
>    - **Supplémentaires.** Le théorème du rang appliqué à $u - \mathrm{Id}$ donne $\dim \operatorname{Ker}(u - \mathrm{Id}) + \dim \operatorname{Im}(u - \mathrm{Id}) = p$. Avec une intersection réduite à $\{0\}$, la somme est directe et de dimension $p$ : $\mathbb{C}^p = \operatorname{Ker}(u - \mathrm{Id}) \oplus \operatorname{Im}(u - \mathrm{Id})$.
>    - **Stabilité.** $u$ commute avec $u - \mathrm{Id}$, car $u \circ (u - \mathrm{Id}) = u^2 - u = (u - \mathrm{Id}) \circ u$. Si $(u - \mathrm{Id})(x) = 0$, alors $(u - \mathrm{Id})\big(u(x)\big) = u\big((u - \mathrm{Id})(x)\big) = 0$. Si $x = (u - \mathrm{Id})(y)$, alors $u(x) = (u - \mathrm{Id})\big(u(y)\big) \in \operatorname{Im}(u - \mathrm{Id})$.

> [!warning]- À surveiller
> - Le critère « intersection nulle et somme des dimensions égale à $\dim E$ » (TD 11) est l'outil standard pour montrer $E = \operatorname{Ker} g \oplus \operatorname{Im} g$. Mais $\operatorname{Ker} g \cap \operatorname{Im} g = \{0\}$ n'est **pas** automatique : contre-exemple $g(x, y) = (y, 0)$.
> - La stabilité, c'est l'exercice 5 de la fiche « Applications linéaires » (TD 10) : si $f \circ g = g \circ f$, alors $\operatorname{Ker} f$ et $\operatorname{Im} f$ sont stables par $g$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 2, problème 1 « Matrices d'ordre fini », partie B, questions 2 et 4.** Sujet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 2.pdf|2014 exceptionnelle, épreuve 2]], pages 2-3. Une matrice $A \in \mathcal{M}_n(\mathbb{C})$ est **d'ordre fini** s'il existe $k \in \mathbb{N}^*$ tel que $A^k = I_n$. Ici, $A \in \mathcal{M}_3(\mathbb{R})$ est d'ordre fini. Les questions 2.1 et 4.1 (existence des matrices triangulaires ci-dessous) utilisent la trigonalisation : on les **admet**, ainsi que les hypothèses sur les valeurs propres qui servent à les obtenir.

### Exercice 29 ★★★ (annale 2014, questions B.2.2 à B.2.4 et B.4.2 à B.4.4)
1. On admet qu'il existe $P \in \mathcal{M}_3(\mathbb{R})$ inversible et $a, b, c \in \mathbb{R}$ tels que
   $$P^{-1}AP = B = \begin{pmatrix} 1 & a & b \\ 0 & 1 & c \\ 0 & 0 & 1 \end{pmatrix}.$$
   - (1.1) *(2.2)* Démontrer que $B$ est d'ordre fini.
   - (1.2) *(2.3)* Démontrer par récurrence que, pour tout $k \in \mathbb{N}$,
      $$B^k = \begin{pmatrix} 1 & ka & \frac{k(k-1)}{2}ac + kb \\ 0 & 1 & kc \\ 0 & 0 & 1 \end{pmatrix}.$$
   - (1.3) *(2.4)* En déduire que $A = I_3$.
2. On admet maintenant qu'il existe $Q$ inversible et $a, b, c$ réels tels que
   $$Q^{-1}AQ = C = \begin{pmatrix} -1 & a & b \\ 0 & 1 & c \\ 0 & 0 & 1 \end{pmatrix}.$$
   - (2.1) *(4.2)* Démontrer qu'il existe trois suites réelles $(\alpha_k)$, $(\beta_k)$, $(\gamma_k)$ telles que, pour tout $k \in \mathbb{N}$,
      $$C^k = \begin{pmatrix} (-1)^k & \alpha_k & \beta_k \\ 0 & 1 & \gamma_k \\ 0 & 0 & 1 \end{pmatrix}.$$
      On définira ces suites par des relations de récurrence.
   - (2.2) *(4.3)* Donner une expression de $\gamma_k$ pour tout $k \geqslant 0$.
   - (2.3) *(4.4)* En déduire que $c = 0$.

> [!tip]- Indication
> Partout : des matrices semblables ont des puissances semblables, $B^k = P^{-1}A^kP$.

> [!success]- Corrigé
> - *(2.2)* Soit $m \geqslant 1$ tel que $A^m = I_3$. Alors $B^m = P^{-1}A^mP = P^{-1}P = I_3$ : $B$ est d'ordre fini.
> - *(2.3)* Pour $k = 0$, la formule donne $I_3$. Si elle est vraie au rang $k$, la première ligne de $B^{k+1} = B^kB$ est $\big(1, a + ka, b + kac + \frac{k(k-1)}{2}ac + kb\big)$, et $k + \frac{k(k-1)}{2} = \frac{(k+1)k}{2}$ : c'est bien $\big(1, (k + 1)a, \frac{(k+1)k}{2}ac + (k + 1)b\big)$. La deuxième ligne est $(0, 1, c + kc)$ et la troisième $(0, 0, 1)$.
> - *(2.4)* Avec $B^m = I_3$ et $m \geqslant 1$ : $ma = 0$ et $mc = 0$, donc $a = c = 0$ ; le coefficient en position $(1, 3)$ vaut alors $mb = 0$, donc $b = 0$. Ainsi $B = I_3$, et $A = PBP^{-1} = PP^{-1} = I_3$.
> - *(4.2)* On pose $\alpha_0 = \beta_0 = \gamma_0 = 0$. Si $C^k$ a la forme voulue, on calcule $C^{k+1} = C^kC$ :
>    $$C^{k+1} = \begin{pmatrix} (-1)^{k+1} & (-1)^ka + \alpha_k & (-1)^kb + \alpha_kc + \beta_k \\ 0 & 1 & c + \gamma_k \\ 0 & 0 & 1 \end{pmatrix}.$$
>    Les suites définies par $\alpha_{k+1} = \alpha_k + (-1)^ka$, $\beta_{k+1} = \beta_k + \alpha_kc + (-1)^kb$ et $\gamma_{k+1} = \gamma_k + c$ conviennent donc (récurrence sur $k$).
> - *(4.3)* $(\gamma_k)$ est arithmétique de raison $c$ et de premier terme $\gamma_0 = 0$ : $\gamma_k = kc$.
> - *(4.4)* Avec $C^m = Q^{-1}A^mQ = I_3$ ($m \geqslant 1$) : $\gamma_m = mc = 0$, donc $c = 0$.

> [!warning]- À surveiller
> - L'idée des deux questions : on **transporte** l'hypothèse $A^m = I_3$ sur une matrice triangulaire semblable, où les puissances se calculent facilement.
> - N'oublie pas $m \geqslant 1$ : avec $m = 0$, l'égalité $B^0 = I_3$ ne dit rien.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
