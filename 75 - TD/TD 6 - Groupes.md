---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 6"
---

# TD 6 — Groupes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/06 - Groupes|Thème 6 — Groupes]] · même thème : TD 33 · en partie : TD 34.

**Cours** : [[15 - Notes de cours/06 - Groupes/01 - Groupes, sous-groupes et morphismes|Groupes, sous-groupes, morphismes]] · [[15 - Notes de cours/06 - Groupes/02 - Groupes monogènes et cycliques|Groupes cycliques]] · [[15 - Notes de cours/06 - Groupes/03 - Ordre d'un élément et indicatrice d'Euler|Ordre d'un élément]] · [[15 - Notes de cours/06 - Groupes/04 - Groupe symétrique|Groupe symétrique]] · livre Exo7 Algèbre, chapitre 6.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Groupe** $(G, \star)$ : loi interne, associative, élément neutre $e$, tout élément a un inverse. Commutatif (abélien) si $x \star y = y \star x$. Règles : $(x \star y)^{-1} = y^{-1} \star x^{-1}$ ; on peut simplifier : $x \star y = x \star z \Rightarrow y = z$.
>
> **Sous-groupe** : $H \subset G$ est un sous-groupe $\iff$ $e \in H$ et pour tous $x, y \in H$, $x \star y^{-1} \in H$. Les sous-groupes de $(\mathbb{Z}, +)$ sont les $n\mathbb{Z}$.
>
> **Morphisme** $f : G \to G'$ : $f(x \star y) = f(x) \diamond f(y)$ ; alors $f(e) = e'$, $f(x^{-1}) = f(x)^{-1}$. $\operatorname{Ker} f = f^{-1}(\{e'\})$ et $\operatorname{Im} f$ sont des sous-groupes ; **$f$ injectif $\iff \operatorname{Ker} f = \{e\}$**. Isomorphisme = morphisme bijectif.
>
> **$\mathbb{Z}/n\mathbb{Z}$** : classes modulo $n$, $\bar p + \bar q = \overline{p + q}$ ; tout groupe cyclique d'ordre $n$ (engendré par un $a$ avec $a^n = e$) est isomorphe à $\mathbb{Z}/n\mathbb{Z}$ par $\bar k \mapsto a^k$.
>
> **Compléments du programme** (pas dans le chapitre 6 du livre, mais dans ton coffre) :
> - **Ordre** d'un élément $x$ : le plus petit $k \geqslant 1$ tel que $x^k = e$ ; et $x^m = e \iff$ l'ordre divise $m$.
> - **Théorème de Lagrange** : dans un groupe fini, l'ordre d'un sous-groupe divise l'ordre du groupe ; donc l'ordre de tout élément divise $|G|$, et $x^{|G|} = e$.
> - **Permutations** : décomposition unique en cycles à supports disjoints (qui commutent) ; l'ordre est le ppcm des longueurs des cycles ; un $k$-cycle a pour **signature** $(-1)^{k-1}$, et la signature $\varepsilon : S_n \to \{-1, 1\}$ est un morphisme.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 6 d'Exo7 (regroupés), avec des corrigés rédigés pour toi.*

**§ 1 — Groupe**

### Exercice 1 ★
*Exo7, chapitre 6, mini-exercices du § 1, n° 1 et 2.*

1. Montrer que $(\mathbb{R}_+^*, \times)$ est un groupe commutatif.
2. Soit $f_{a,b} : \mathbb{R} \to \mathbb{R}$ la fonction définie par $x \mapsto ax + b$. Montrer que l'ensemble $\mathcal{F} = \{f_{a,b} \mid a \in \mathbb{R}^*, b \in \mathbb{R}\}$ muni de la composition « $\circ$ » est un groupe non commutatif.

> [!success]- Corrigé
> 1. Le produit de deux réels strictement positifs est strictement positif (loi interne), le produit est associatif et commutatif, $1 \in \mathbb{R}_+^*$ est neutre, et l'inverse de $x > 0$ est $\frac1x > 0$.
> 2. $f_{a,b} \circ f_{c,d}(x) = a(cx + d) + b = acx + (ad + b)$, donc $f_{a,b} \circ f_{c,d} = f_{ac,\,ad + b} \in \mathcal{F}$ (car $ac \neq 0$). La composition est associative ; $f_{1,0} = \mathrm{id}$ est neutre ; l'inverse de $f_{a,b}$ est $f_{1/a,\,-b/a}$ (on vérifie $f_{a,b} \circ f_{1/a, -b/a} = f_{1, 0}$ et dans l'autre sens). **Non commutatif** : $f_{2,0} \circ f_{1,1} = f_{2,2}$ mais $f_{1,1} \circ f_{2,0} = f_{2,1}$.

> [!warning]- À surveiller
> - Vérifier les **quatre** axiomes, en commençant par « la loi est interne » (ici : $ac \neq 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★★
*Exo7, chapitre 6, mini-exercices du § 1, n° 3.*

Soit $G = \,]-1, 1[$. Pour $x, y \in G$ on définit $x \star y = \dfrac{x + y}{1 + xy}$. Montrer que $(G, \star)$ forme un groupe en (a) montrant que $\star$ est une loi de composition interne : $x \star y \in G$ ; (b) montrant que la loi est associative ; (c) montrant que $0$ est élément neutre ; (d) trouvant l'inverse de $x$.

> [!tip]- Indication
> (a) $1 + xy > 0$, puis $|x + y| < 1 + xy \iff (1 - x)(1 - y) > 0$ et $(1 + x)(1 + y) > 0$. (b) Calcule $(x \star y) \star z$ et observe qu'il est symétrique en $x, y, z$.

> [!success]- Corrigé
> (a) $|xy| < 1$ donc $1 + xy > 0$. Et $x \star y < 1 \iff x + y < 1 + xy \iff (1 - x)(1 - y) > 0$, vrai ; $x \star y > -1 \iff x + y > -1 - xy \iff (1 + x)(1 + y) > 0$, vrai. Donc $x \star y \in G$.
> (b) Calcul : $(x \star y) \star z = \dfrac{x + y + z + xyz}{1 + xy + yz + zx}$, expression symétrique en $x, y, z$ ; $x \star (y \star z)$ donne la même. Associative.
> (c) $x \star 0 = \frac{x}{1} = x = 0 \star x$.
> (d) $x \star (-x) = 0$ : l'inverse de $x$ est $-x \in G$.
> *(Pour le plaisir : c'est l'addition des vitesses en relativité, et $\tanh(a + b) = \frac{\tanh a + \tanh b}{1 + \tanh a\tanh b}$.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exo7, chapitre 6, mini-exercices du § 1, n° 4 à 6.* Soit $(G, \star)$ un groupe et $x, y, z \in G$.

1. Montrer que si $x \star y = x \star z$, alors $y = z$.
2. Que vaut $(x^{-1})^{-1}$ ?
3. Si $x^n = e$ ($n \geqslant 1$), quel est l'inverse de $x$ ?

> [!success]- Corrigé
> 1. On compose à gauche par $x^{-1}$ : $x^{-1} \star (x \star y) = (x^{-1} \star x) \star y = y$ (associativité), et de même à droite de l'égalité on trouve $z$. Donc $y = z$.
> 2. $x \star x^{-1} = x^{-1} \star x = e$ dit exactement que $x$ est l'inverse de $x^{-1}$ : $(x^{-1})^{-1} = x$ (par unicité de l'inverse).
> 3. $x \star x^{n-1} = x^{n-1} \star x = x^n = e$, donc $x^{-1} = x^{n-1}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exo7, chapitre 6, mini-exercices du § 1, n° 7 à 10.* Soient $M_1 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $M_2 = \begin{pmatrix} 1 & 2 \\ 1 & 0 \end{pmatrix}$, $M_3 = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$.

1. Vérifier que $M_1 \times (M_2 \times M_3) = (M_1 \times M_2) \times M_3$.
2. Calculer $(M_1 \times M_2)^2$ et $M_1^2 \times M_2^2$.
3. Calculer le déterminant des $M_i$ ainsi que leur inverse.
4. Montrer que l'ensemble des matrices $2 \times 2$ muni de l'addition forme un groupe commutatif.

> [!success]- Corrigé
> 1. $M_1M_2 = \begin{pmatrix} -1 & 0 \\ 1 & 2 \end{pmatrix}$ et $M_2M_3 = \begin{pmatrix} 7 & 10 \\ 1 & 2 \end{pmatrix}$ ; les deux produits valent $\begin{pmatrix} -1 & -2 \\ 7 & 10 \end{pmatrix}$.
> 2. $(M_1M_2)^2 = \begin{pmatrix} 1 & 0 \\ 1 & 4 \end{pmatrix}$, alors que $M_1^2 = -I_2$, $M_2^2 = \begin{pmatrix} 3 & 2 \\ 1 & 2 \end{pmatrix}$ et $M_1^2M_2^2 = \begin{pmatrix} -3 & -2 \\ -1 & -2 \end{pmatrix}$. Différents : le groupe $\mathcal{GL}_2$ n'est pas commutatif ($(xy)^2 = x^2y^2 \iff xy = yx$).
> 3. $\det M_1 = 1$, $M_1^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ ; $\det M_2 = -2$, $M_2^{-1} = \begin{pmatrix} 0 & 1 \\ \frac12 & -\frac12 \end{pmatrix}$ ; $\det M_3 = -2$, $M_3^{-1} = \begin{pmatrix} -2 & 1 \\ \frac32 & -\frac12 \end{pmatrix}$.
> 4. L'addition coefficient par coefficient est interne, associative et commutative (celle des réels) ; la matrice nulle est neutre ; l'opposée de $M$ est $-M$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Sous-groupes**

### Exercice 5 ★
*Exo7, chapitre 6, mini-exercices du § 2, n° 1 à 3.*

1. Montrer que $\{2^n \mid n \in \mathbb{Z}\}$ est un sous-groupe de $(\mathbb{R}^*, \times)$.
2. Montrer que si $H$ et $H'$ sont deux sous-groupes de $(G, \star)$, alors $H \cap H'$ est aussi un sous-groupe.
3. Montrer que $5\mathbb{Z} \cup 8\mathbb{Z}$ n'est *pas* un sous-groupe de $(\mathbb{Z}, +)$.

> [!success]- Corrigé
> 1. $1 = 2^0$ appartient à l'ensemble, et $2^n \times (2^m)^{-1} = 2^{n - m}$ aussi : critère du sous-groupe.
> 2. $e \in H \cap H'$ ; si $x, y \in H \cap H'$, alors $x \star y^{-1}$ est dans $H$ et dans $H'$, donc dans $H \cap H'$.
> 3. $5$ et $8$ sont dans $5\mathbb{Z} \cup 8\mathbb{Z}$, mais $5 + 8 = 13$ n'est multiple ni de $5$ ni de $8$ : pas stable par addition.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7, chapitre 6, mini-exercices du § 2, n° 4 et 5.*

1. Montrer que l'ensemble des matrices $2 \times 2$ de déterminant $1$ à coefficients dans $\mathbb{Z}$ est un sous-groupe de $(\mathcal{GL}_2, \times)$.
2. Trouver le sous-groupe de $(\mathbb{Z}, +)$ engendré par $\{-12, 8, 20\}$.

> [!success]- Corrigé
> 1. $I_2$ en fait partie. Si $M, N$ en font partie, $MN$ est à coefficients entiers et $\det(MN) = 1$. Et $M^{-1} = \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ (car $ad - bc = 1$) est à coefficients entiers, de déterminant $1$.
> 2. C'est $n\mathbb{Z}$ avec $n = \operatorname{pgcd}(12, 8, 20) = 4$ : le sous-groupe engendré est $4\mathbb{Z}$ (Bézout : $4$ s'écrit comme combinaison entière de $-12, 8, 20$, par exemple $4 = 20 - 2 \times 8$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Morphismes de groupes**

### Exercice 7 ★★
*Exo7, chapitre 6, mini-exercices du § 3, n° 1 et 2.*

1. Soit $f : (\mathbb{Z}, +) \to (\mathbb{Q}^*, \times)$ défini par $f(n) = 2^n$. Montrer que $f$ est un morphisme de groupes. Déterminer le noyau de $f$. $f$ est-elle injective ? surjective ?
2. Mêmes questions pour $f : (\mathbb{R}, +) \to (\mathcal{R}, \circ)$, qui à un réel $\theta$ associe la rotation d'angle $\theta$ de centre l'origine.

> [!success]- Corrigé
> 1. $f(n + m) = 2^{n+m} = 2^n \times 2^m$. $\operatorname{Ker} f = \{n \mid 2^n = 1\} = \{0\}$ : **injective**. **Pas surjective** : $3$ n'est pas une puissance de $2$.
> 2. La composée des rotations d'angles $\theta$ et $\theta'$ est la rotation d'angle $\theta + \theta'$ : morphisme. $\operatorname{Ker} f = 2\pi\mathbb{Z}$ (rotations égales à l'identité) : **pas injective**. **Surjective** : toute rotation de centre $O$ a un angle.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, chapitre 6, mini-exercices du § 3, n° 3.*

Soit $(G, \star)$ un groupe et $f : G \to G$ définie par $f(x) = x^2$. Montrer que si $(G, \star)$ est commutatif, alors $f$ est un morphisme. Montrer ensuite la réciproque.

> [!success]- Corrigé
> $f$ morphisme $\iff$ pour tous $x, y$ : $(x \star y)^2 = x^2 \star y^2$, soit $x \star y \star x \star y = x \star x \star y \star y$. En simplifiant à gauche par $x$ et à droite par $y$ : $\iff y \star x = x \star y$. Donc $f$ est un morphisme si et seulement si $G$ est commutatif.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, chapitre 6, mini-exercices du § 3, n° 4 et 5.*

1. Montrer qu'il n'existe pas de morphisme $f : (\mathbb{Z}, +) \to (\mathbb{Z}, +)$ tel que $f(2) = 3$.
2. Montrer que $f, g : (\mathbb{R}^*, \times) \to (\mathbb{R}^*, \times)$ définis par $f(x) = x^2$, $g(x) = x^3$ sont des morphismes de groupes. Calculer leurs images et leurs noyaux respectifs.

> [!success]- Corrigé
> 1. $f(2) = f(1 + 1) = 2f(1)$ est pair, donc ne vaut pas $3$.
> 2. $(xy)^2 = x^2y^2$ et $(xy)^3 = x^3y^3$ ($\mathbb{R}^*$ commutatif). $\operatorname{Im} f = \mathbb{R}_+^*$, $\operatorname{Ker} f = \{-1, 1\}$ ; $\operatorname{Im} g = \mathbb{R}^*$, $\operatorname{Ker} g = \{1\}$ ($g$ est un isomorphisme).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Le groupe ℤ/nℤ**

### Exercice 10 ★★
*Exo7, chapitre 6, mini-exercices du § 4, n° 1 à 3.*

1. Trouver tous les sous-groupes de $(\mathbb{Z}/12\mathbb{Z}, +)$.
2. Montrer que le produit défini par $\bar p \times \bar q = \overline{p \times q}$ est bien défini sur l'ensemble $\mathbb{Z}/n\mathbb{Z}$.
3. Soit $G$ un groupe cyclique d'ordre $n$ engendré par $a$, et $f : \mathbb{Z}/n\mathbb{Z} \to G$, $\bar k \mapsto a^k$. Montrer directement que $f$ est injective.

> [!tip]- Indication
> 1. Un sous-groupe $H$ de $\mathbb{Z}/12\mathbb{Z}$ correspond au sous-groupe $\{k \in \mathbb{Z} \mid \bar k \in H\}$ de $\mathbb{Z}$, qui contient $12\mathbb{Z}$.

> [!success]- Corrigé
> 1. Si $H$ est un sous-groupe, $\{k \mid \bar k \in H\}$ est un sous-groupe $d\mathbb{Z}$ de $\mathbb{Z}$ contenant $12$, donc $d \mid 12$. Il y a **six** sous-groupes, un par diviseur : $\{\bar0\}$, $\{\bar0, \bar6\}$, $\{\bar0, \bar4, \bar8\}$, $\{\bar0, \bar3, \bar6, \bar9\}$, $\{\bar0, \bar2, \bar4, \bar6, \bar8, \bar{10}\}$ et $\mathbb{Z}/12\mathbb{Z}$.
> 2. Si $\bar p = \bar{p'}$ et $\bar q = \bar{q'}$, alors $p \equiv p'$ et $q \equiv q' \pmod n$, donc $pq \equiv p'q' \pmod n$ : le résultat ne dépend pas des représentants choisis.
> 3. Si $a^k = a^{k'}$, alors $a^{k - k'} = e$ ; comme $a$ est d'ordre $n$, $n \mid k - k'$, donc $\bar k = \bar{k'}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, chapitre 6, mini-exercices du § 4, n° 4 et 5.*

1. Montrer que l'ensemble $\mathbb{U}_n = \{z \in \mathbb{C} \mid z^n = 1\}$ est un sous-groupe de $(\mathbb{C}^*, \times)$. Montrer que $\mathbb{U}_n$ est isomorphe à $\mathbb{Z}/n\mathbb{Z}$. Expliciter l'isomorphisme.
2. Montrer que l'ensemble $H = \left\{\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}, \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}, \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}\right\}$ est un sous-groupe de $(\mathcal{GL}_2, \times)$ ayant $4$ éléments. Montrer que $H$ *n'est pas* isomorphe à $\mathbb{Z}/4\mathbb{Z}$.

> [!success]- Corrigé
> 1. $1 \in \mathbb{U}_n$ ; si $z^n = w^n = 1$, alors $(zw^{-1})^n = 1$. L'application $\bar k \mapsto e^{2ik\pi/n}$ est bien définie (si $k \equiv k'$, $e^{2ik\pi/n} = e^{2ik'\pi/n}$), est un morphisme ($e^{2i(k+k')\pi/n}$ est le produit), surjective sur les $n$ racines, donc bijective (même cardinal $n$).
> 2. $H$ est formé des matrices diagonales à coefficients $\pm1$ : le produit de deux d'entre elles en est une, chacune est son propre inverse, $I_2 \in H$. Chaque élément de $H$ vérifie $M^2 = I_2$. Or dans $\mathbb{Z}/4\mathbb{Z}$, $\bar1 + \bar1 = \bar2 \neq \bar0$ : un isomorphisme $\varphi$ enverrait $M = \varphi^{-1}(\bar1)$ sur un élément d'ordre $4$, mais $\varphi(M^2) = \bar2 \neq \bar0 = \varphi(I_2)$, contradiction.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Le groupe des permutations $S_n$**

### Exercice 12 ★★
*Exo7, chapitre 6, mini-exercices du § 5, n° 1.*

Soient $f$ définie par $f(1) = 2$, $f(2) = 3$, $f(3) = 4$, $f(4) = 5$, $f(5) = 1$ et $g$ définie par $g(1) = 2$, $g(2) = 1$, $g(3) = 4$, $g(4) = 3$, $g(5) = 5$. Écrire les permutations $f$, $g$, $f^{-1}$, $g^{-1}$, $g \circ f$, $f \circ g$, $f^2$, $g^2$, $(g \circ f)^2$.

> [!success]- Corrigé
> $f = (1\ 2\ 3\ 4\ 5)$ ; $g = (1\ 2)(3\ 4)$ ; $f^{-1} = (1\ 5\ 4\ 3\ 2)$ ; $g^{-1} = g$ ; $g \circ f = (2\ 4\ 5)$ (car $1 \mapsto 2 \mapsto 1$, $2 \mapsto 3 \mapsto 4$, $4 \mapsto 5 \mapsto 5$, $5 \mapsto 1 \mapsto 2$, $3 \mapsto 4 \mapsto 3$) ; $f \circ g = (1\ 3\ 5)$ ; $f^2 = (1\ 3\ 5\ 2\ 4)$ ; $g^2 = \mathrm{id}$ ; $(g \circ f)^2 = (2\ 5\ 4)$.

> [!warning]- À surveiller
> - $g \circ f$ : on applique **d'abord $f$**, puis $g$. Et $g \circ f \neq f \circ g$ ici.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, chapitre 6, mini-exercices du § 5, n° 2.*

Énumérer toutes les permutations de $S_4$ qui n'ont pas d'éléments fixes. Les écrire ensuite sous forme de compositions de cycles à supports disjoints.

> [!success]- Corrigé
> Une permutation de $\{1, 2, 3, 4\}$ sans point fixe a des cycles de longueur $\geqslant 2$ couvrant les 4 éléments : soit deux transpositions disjointes, soit un 4-cycle.
> - $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$ ;
> - $(1\ 2\ 3\ 4)$, $(1\ 2\ 4\ 3)$, $(1\ 3\ 2\ 4)$, $(1\ 3\ 4\ 2)$, $(1\ 4\ 2\ 3)$, $(1\ 4\ 3\ 2)$.
>
> Il y en a $9$ (on les appelle des *dérangements*).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, chapitre 6, mini-exercices du § 5, n° 3 et 4.*

1. Trouver les isométries directes préservant un carré. Dresser la table des compositions et montrer qu'elles forment un groupe. Montrer que ce groupe est isomorphe à $\mathbb{Z}/4\mathbb{Z}$.
2. Montrer qu'il existe un sous-groupe de $S_3$ isomorphe à $\mathbb{Z}/2\mathbb{Z}$. Même question avec $\mathbb{Z}/3\mathbb{Z}$. Est-ce que $S_3$ et $\mathbb{Z}/6\mathbb{Z}$ sont isomorphes ?

> [!success]- Corrigé
> 1. Les isométries directes (rotations) qui préservent un carré de centre $O$ sont les rotations de centre $O$ d'angles $0, \frac\pi2, \pi, \frac{3\pi}{2}$ : $r^0, r, r^2, r^3$ avec $r$ la rotation d'angle $\frac\pi2$. Table : $r^i \circ r^j = r^{i+j \bmod 4}$. C'est un groupe cyclique d'ordre $4$ engendré par $r$, isomorphe à $\mathbb{Z}/4\mathbb{Z}$ par $\bar k \mapsto r^k$.
> 2. $\{\mathrm{id}, (1\ 2)\} \simeq \mathbb{Z}/2\mathbb{Z}$ et $\{\mathrm{id}, (1\ 2\ 3), (1\ 3\ 2)\} \simeq \mathbb{Z}/3\mathbb{Z}$. **Non** : $\mathbb{Z}/6\mathbb{Z}$ est commutatif, $S_3$ ne l'est pas ($(1\ 2) \circ (2\ 3) = (1\ 2\ 3)$ mais $(2\ 3) \circ (1\ 2) = (1\ 3\ 2)$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiches Exo7

*Énoncés de deux fiches de ton coffre :* [[30 - Cours gratuits/05 - Exo7 - Groupes et permutations (exercices).pdf|Groupes et permutations]] *(en entier) et* [[30 - Cours gratuits/04 - Exo7 - Groupes et ordre (exercices).pdf|Groupes et ordre]] *(sélection de 13 exercices sur 35, ceux qui suivent le chapitre). Corrigés rédigés pour toi ; permutations vérifiées par calcul. La fiche* Actions de groupe *viendra avec le thème 06, partie 5.*

**Fiche « Groupes et permutations »**

### Exercice 15 ★★
*Exo7, fiche « Groupes et permutations », exercice 1.*

On munit l'ensemble $G = \{a, b, c, d\}$ d'une loi de composition interne dont la table est (la ligne $x$, colonne $y$ donne $x \star y$) :

| $\star$ | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| $a$ | $c$ | $a$ | $c$ | $a$ |
| $b$ | $a$ | $d$ | $c$ | $b$ |
| $c$ | $c$ | $c$ | $c$ | $c$ |
| $d$ | $a$ | $b$ | $c$ | $d$ |

1. Cette loi possède-t-elle un élément neutre ? 2. Est-elle commutative ? 3. Est-elle associative ? 4. Est-ce une loi de groupe ?

> [!success]- Corrigé
> 1. **$d$ est neutre** : sa ligne et sa colonne reproduisent $a, b, c, d$.
> 2. **Oui** : la table est symétrique par rapport à sa diagonale.
> 3. **Oui** : on vérifie les $64$ égalités $(x \star y) \star z = x \star (y \star z)$ (fait par ordinateur ; à la main, on peut s'aider de la commutativité et du fait que $c$ est « absorbant »).
> 4. **Non** : $c$ n'a pas d'inverse, puisque $c \star x = c \neq d$ pour tout $x$ ($a$ n'en a pas non plus : sa ligne ne contient pas $d$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★★
*Exo7, fiche « Groupes et permutations », exercice 2.*

On note une permutation $\sigma$ de $\{1, \ldots, 15\}$ par la suite $\sigma(1), \ldots, \sigma(15)$. Soient
- $\sigma_1 = (2, 7, 1, 14, 3, 12, 8, 9, 6, 15, 13, 4, 10, 5, 11)$ ;
- $\sigma_2 = (7, 6, 5, 8, 9, 3, 2, 15, 4, 11, 13, 10, 12, 14, 1)$ ;
- $\sigma_3 = (1, 15, 2, 14, 3, 13, 4, 12, 5, 11, 6, 10, 7, 9, 8)$ ;
- $\sigma_4 = (2, 4, 6, 8, 10, 12, 14, 15, 13, 11, 9, 7, 5, 3, 1)$.

1. Pour $i = 1, \ldots, 4$, décomposer $\sigma_i$ en cycles à supports disjoints, déterminer l'ordre de $\sigma_i$ et sa signature.
2. Calculer les puissances successives du cycle $\sigma = (10\ 15\ 11\ 13)$. Quel est l'inverse de $\sigma_1$ ?
3. Calculer $\sigma_2^{2008}$.
4. Déterminer, sans fatigue excessive, la signature de $\sigma_3 \circ \sigma_4 \circ \sigma_3^{-4} \circ \sigma_4^3 \circ \sigma_3 \circ \sigma_4 \circ \sigma_3 \circ \sigma_4 \circ \sigma_3^{-1} \circ \sigma_4^{-6}$.
5. Combien y a-t-il de permutations $g$ de $\{1, \ldots, 15\}$ telles que $\sigma_1 \circ g = g \circ \sigma_1$ ?

> [!tip]- Indication
> 1. Suis les images : $1 \mapsto 2 \mapsto 7 \mapsto \cdots$ jusqu'au retour. Ordre = ppcm des longueurs ; signature = $(-1)^{\sum(\text{longueur} - 1)}$. 3. Réduis $2008$ modulo l'ordre. 4. La signature est un morphisme : seule compte la somme des exposants de chaque $\sigma_i$.

> [!success]- Corrigé
> 1. 
>    - $\sigma_1 = (1\ 2\ 7\ 8\ 9\ 6\ 12\ 4\ 14\ 5\ 3)(10\ 15\ 11\ 13)$ : ordre $\operatorname{ppcm}(11, 4) = 44$, signature $(-1)^{10 + 3} = -1$.
>    - $\sigma_2 = (1\ 7\ 2\ 6\ 3\ 5\ 9\ 4\ 8\ 15)(10\ 11\ 13\ 12)$ ($14$ fixe) : ordre $20$, signature $(-1)^{9 + 3} = 1$.
>    - $\sigma_3 = (2\ 15\ 8\ 12\ 10\ 11\ 6\ 13\ 7\ 4\ 14\ 9\ 5\ 3)$ ($1$ fixe) : ordre $14$, signature $(-1)^{13} = -1$.
>    - $\sigma_4 = (1\ 2\ 4\ 8\ 15)(3\ 6\ 12\ 7\ 14)(5\ 10\ 11\ 9\ 13)$ : ordre $5$, signature $1$.
> 2. $\sigma^2 = (10\ 11)(13\ 15)$, $\sigma^3 = (10\ 13\ 11\ 15) = \sigma^{-1}$, $\sigma^4 = \mathrm{id}$. L'inverse de $\sigma_1$ s'obtient en renversant chaque cycle : $\sigma_1^{-1} = (1\ 3\ 5\ 14\ 4\ 12\ 6\ 9\ 8\ 7\ 2)(10\ 13\ 11\ 15)$.
> 3. $\sigma_2$ est d'ordre $20$ et $2008 = 20 \times 100 + 8$, donc $\sigma_2^{2008} = \sigma_2^8$. Le 4-cycle disparaît ($4 \mid 8$) et la puissance $8$ du 10-cycle se scinde en deux 5-cycles : $\sigma_2^{2008} = (1\ 8\ 9\ 3\ 2)(4\ 5\ 6\ 7\ 15)$.
> 4. La signature est un morphisme vers $\{-1, 1\}$ (commutatif) : la somme des exposants de $\sigma_3$ est $1 - 4 + 1 + 1 - 1 = -2$ et celle de $\sigma_4$ est $3 + 1 + 1 + 1 - 6 = 0$. Signature : $\varepsilon(\sigma_3)^{-2}\varepsilon(\sigma_4)^0 = 1$.
> 5. $g$ commute avec $\sigma_1$ si et seulement si $g\sigma_1g^{-1} = \sigma_1$, ce qui force $g$ à envoyer chaque cycle de $\sigma_1$ sur un cycle de même longueur en respectant l'ordre cyclique. Les deux cycles ont des longueurs différentes ($11$ et $4$) : $g$ agit sur chacun comme une puissance de ce cycle. Il y a $11 \times 4 = 44$ telles permutations (les $c_1^ac_2^b$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★
*Exo7, fiche « Groupes et permutations », exercices 3 et 4.*

1. Montrer que les ensembles suivants, munis des lois données, sont des groupes (préciser le neutre et l'inverse d'un élément $x$) : $(\mathbb{Z}, +)$, $(\mathbb{Q}^*, \times)$, $(\mathbb{Q}_+^*, \times)$, $(\mathbb{R}, +)$, $(\mathbb{R}_+^*, \times)$, $(\mathbb{C}, +)$, $(\mathbb{C}^*, \times)$, $(\{z \in \mathbb{C} : |z| = 1\}, \times)$, $(\{e^{2ik\pi/n}, k = 0, \ldots, n - 1\}, \times)$, les bijections d'un ensemble $E$ pour la composition.
2. Donner un morphisme de groupes de $(\mathbb{R}, +)$ dans $(\mathbb{R}_+^*, \cdot)$ ; de $(\mathbb{R}_+^*, \cdot)$ dans $(\mathbb{R}, +)$ ; un morphisme surjectif de $(\mathbb{C}, +)$ dans $(\mathbb{C}^*, \cdot)$.
3. Pour quelles raisons les lois suivantes ne munissent-elles pas $G$ d'une structure de groupe : $(\mathbb{N}, +)$ ; $(\mathbb{N}^*, \times)$ ; $(\mathbb{R}, \times)$ ?

> [!success]- Corrigé
> 1. Dans chaque cas, la loi est interne et associative. Neutres : $0$ pour les additions, $1$ pour les multiplications, $\mathrm{id}_E$ pour la composition. Inverses : $-x$ ; $\frac1x$ (qui reste rationnel, positif, de module $1$, ou racine $n$-ième de l'unité : $\left(e^{2ik\pi/n}\right)^{-1} = e^{2i(n-k)\pi/n}$) ; pour une bijection, sa réciproque.
> 2. $\exp : (\mathbb{R}, +) \to (\mathbb{R}_+^*, \cdot)$ ; $\ln : (\mathbb{R}_+^*, \cdot) \to (\mathbb{R}, +)$ ; $\exp : (\mathbb{C}, +) \to (\mathbb{C}^*, \cdot)$, $z \mapsto e^z$, surjectif (tout $w = re^{i\theta}$ s'écrit $e^{\ln r + i\theta}$).
> 3. $(\mathbb{N}, +)$ : $1$ n'a pas d'opposé dans $\mathbb{N}$. $(\mathbb{N}^*, \times)$ : $2$ n'a pas d'inverse dans $\mathbb{N}^*$. $(\mathbb{R}, \times)$ : $0$ n'a pas d'inverse.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Fiche « Groupes et ordre » (sélection)**

### Exercice 18 ★★
*Exo7, fiche « Groupes et ordre », exercice 7.*

On considère sur $\mathbb{R}$ la loi de composition définie par $x \star y = x + y - xy$. Cette loi est-elle associative, commutative ? Admet-elle un élément neutre ? Un réel $x$ admet-il un inverse pour cette loi ? Donner une formule pour la puissance $n$-ième d'un élément $x$ pour cette loi.

> [!tip]- Indication
> Calcule $1 - x \star y$ et factorise.

> [!success]- Corrigé
> Clé : $1 - x \star y = 1 - x - y + xy = (1 - x)(1 - y)$.
> - **Commutative** (évident) et **associative** : $1 - (x \star y) \star z = (1 - x)(1 - y)(1 - z) = 1 - x \star (y \star z)$.
> - **Neutre** : $0$ ($x \star 0 = x$).
> - **Inverse** : $x \star y = 0 \iff (1 - x)(1 - y) = 1$ ; possible si et seulement si $x \neq 1$, avec $y = \frac{-x}{1 - x} = \frac{x}{x - 1}$. Le réel $1$ n'a pas d'inverse ($1 \star y = 1$) : $(\mathbb{R}, \star)$ n'est pas un groupe, mais $(\mathbb{R} \setminus \{1\}, \star)$ en est un.
> - **Puissances** : $1 - x^{\star n} = (1 - x)^n$, donc $x^{\star n} = 1 - (1 - x)^n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★
*Exo7, fiche « Groupes et ordre », exercices 10, 11 et 12.*

1. Les rationnels non nuls forment-ils un sous-groupe multiplicatif de $\mathbb{R}^*$ ?
2. Montrer que l'ensemble $\{2^n \mid n \in \mathbb{Z}\}$ est un sous-groupe multiplicatif de $\mathbb{Q}^*$, ainsi que l'ensemble $\left\{\frac{1 + 2m}{1 + 2n} \mid n, m \in \mathbb{Z}\right\}$.
3. Montrer que l'ensemble des matrices carrées à $n$ lignes et $n$ colonnes de déterminant non nul est un groupe pour la multiplication.

> [!success]- Corrigé
> 1. **Oui** : $1 \in \mathbb{Q}^*$, et si $p, q \in \mathbb{Q}^*$, $pq^{-1} \in \mathbb{Q}^*$.
> 2. $\{2^n\}$ : voir le § 2 de la partie 1. Le second ensemble est celui des quotients de deux entiers **impairs** : il contient $1 = \frac11$, et si $x = \frac{a}{b}$, $y = \frac{c}{d}$ avec $a, b, c, d$ impairs, $xy^{-1} = \frac{ad}{bc}$ est encore un quotient d'impairs.
> 3. On admet $\det(AB) = \det A\det B$ (chapitre 13). Le produit de deux matrices de déterminant non nul est de déterminant non nul (loi interne), il est associatif, $I_n$ est neutre, et une matrice de déterminant non nul est inversible, d'inverse de déterminant $\frac{1}{\det A} \neq 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★★
*Exo7, fiche « Groupes et ordre », exercice 13.*

On considère l'ensemble $E$ des matrices $\begin{pmatrix} a & 0 \\ b & 0 \end{pmatrix}$, $a \in \mathbb{R}^*$, $b \in \mathbb{R}$, muni du produit des matrices.
(a) Montrer que $E$ est ainsi muni d'une loi de composition interne associative.
(b) Déterminer tous les éléments neutres à droite de $E$.
(c) Montrer que $E$ n'admet pas d'élément neutre à gauche.
(d) Soit $e$ un élément neutre à droite. Montrer que tout élément de $E$ possède un inverse à gauche pour cet élément neutre, c'est-à-dire : pour tout $g \in E$, il existe $h \in E$ tel que $hg = e$.

> [!success]- Corrigé
> Clé : $\begin{pmatrix} a & 0 \\ b & 0 \end{pmatrix}\begin{pmatrix} a' & 0 \\ b' & 0 \end{pmatrix} = \begin{pmatrix} aa' & 0 \\ ba' & 0 \end{pmatrix}$ : le produit ne dépend pas de $b'$.
> (a) $aa' \neq 0$ : loi interne ; associative comme tout produit matriciel.
> (b) $M\begin{pmatrix} a' & 0 \\ b' & 0 \end{pmatrix} = M$ pour tout $M$ $\iff a' = 1$ : les neutres à droite sont **tous** les $\begin{pmatrix} 1 & 0 \\ \beta & 0 \end{pmatrix}$, $\beta \in \mathbb{R}$.
> (c) Si $\begin{pmatrix} a' & 0 \\ b' & 0 \end{pmatrix}M = M$ pour tout $M = \begin{pmatrix} a & 0 \\ b & 0 \end{pmatrix}$, alors $b'a = b$ pour tous $a, b$ : impossible (prendre $a = 1$ et deux valeurs de $b$).
> (d) Avec $e = \begin{pmatrix} 1 & 0 \\ \beta & 0 \end{pmatrix}$ et $g = \begin{pmatrix} a & 0 \\ b & 0 \end{pmatrix}$ : $h = \begin{pmatrix} \frac1a & 0 \\ \frac\beta a & 0 \end{pmatrix}$ convient, car $hg = \begin{pmatrix} 1 & 0 \\ \beta & 0 \end{pmatrix}$.
> *(Morale : neutre à droite et inverse à gauche ne suffisent pas à faire un groupe ; il faut des conditions du **même côté**.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★★
*Exo7, fiche « Groupes et ordre », exercice 14.*

Soit $G$ un groupe vérifiant $x^2 = e$ pour tout $x \in G$. Montrer que $G$ est commutatif. Déduire que si $G$ est fini, alors l'ordre de $G$ est une puissance de $2$.

> [!tip]- Indication
> $x^2 = e$ signifie $x = x^{-1}$. Pour la seconde partie : si $H$ est un sous-groupe de $G$ et $a \notin H$, montre que $H \cup aH$ est un sous-groupe deux fois plus gros.

> [!success]- Corrigé
> **Commutativité** : chaque élément est son propre inverse, donc $xy = (xy)^{-1} = y^{-1}x^{-1} = yx$.
> **Ordre** : partons de $H_0 = \{e\}$, de cardinal $2^0$. Si $H$ est un sous-groupe de cardinal $2^k$ différent de $G$, prenons $a \in G \setminus H$ et $H' = H \cup aH$ (avec $aH = \{ah \mid h \in H\}$). Les ensembles $H$ et $aH$ sont disjoints (si $ah = h'$, alors $a = h'h^{-1} \in H$) et $aH$ a $2^k$ éléments, donc $|H'| = 2^{k+1}$. $H'$ est un sous-groupe : produits $(ah)(ah') = a^2hh' = hh' \in H$ (commutativité et $a^2 = e$), $h(ah') = a(hh') \in aH$, et chaque élément est son propre inverse. $G$ étant fini, ce procédé s'arrête sur $G$ : $|G|$ est une puissance de $2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Groupes et ordre », exercices 15 et 16.*

1. Soit $G$ un groupe d'ordre pair. Montrer qu'il existe un élément $x \in G$, $x \neq e$, tel que $x^2 = e$.
2. ⚠️ *(théorème de Lagrange)* Soit $G$ un groupe d'ordre impair. Montrer que l'application $f$ de $G$ dans lui-même donnée par $f(x) = x^2$ est une bijection. En déduire que l'équation $x^2 = e$ a une unique solution, $x = e$.

> [!tip]- Indication
> 1. Regroupe chaque élément avec son inverse. 2. Avec $|G| = 2m + 1$, Lagrange donne $x^{2m+1} = e$ ; écris $x = (x^{m+1})^2$.

> [!success]- Corrigé
> 1. Les éléments vérifiant $x \neq x^{-1}$ se regroupent par paires $\{x, x^{-1}\}$ : ils sont en nombre pair. Donc l'ensemble $\{x \mid x = x^{-1}\} = \{x \mid x^2 = e\}$ a un cardinal pair (différence de deux nombres pairs) ; il contient $e$, donc au moins un autre élément.
> 2. Soit $|G| = 2m + 1$. Par Lagrange, $x^{2m+1} = e$, donc $x = x^{2m+2} = (x^{m+1})^2 = f(x^{m+1})$ : $f$ est surjective, donc bijective ($G$ est fini). Enfin $x^2 = e = e^2$ donne $x = e$ par injectivité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★
*Exo7, fiche « Groupes et ordre », exercice 19.*

Soit $H$ une partie non vide d'un groupe $G$. On pose $H^{-1} = \{x^{-1} \mid x \in H\}$ et $HH^{-1} = \{xy^{-1} \mid x, y \in H\}$. Montrer les équivalences suivantes : (a) $H$ est un sous-groupe $\iff HH^{-1} \subset H$ ; (b) $H$ est un sous-groupe $\iff$ pour tout $a \in H$, $Ha = H$.

> [!success]- Corrigé
> (a) ($\Rightarrow$) Un sous-groupe est stable par produit et inverse. ($\Leftarrow$) Soit $a \in H$ : $e = aa^{-1} \in H$ ; puis pour $y \in H$, $y^{-1} = ey^{-1} \in H$ ; et pour $x, y \in H$, $xy = x(y^{-1})^{-1} \in H$.
> (b) ($\Rightarrow$) Si $a \in H$, $Ha \subset H$ par stabilité, et tout $h \in H$ s'écrit $h = (ha^{-1})a \in Ha$. ($\Leftarrow$) Soit $a \in H$ : $a \in H = Ha$, donc $a = ha$ pour un $h \in H$, d'où $h = e \in H$. Puis $e \in H = Ha$ : $e = h'a$ avec $h' \in H$, donc $a^{-1} = h' \in H$. Enfin pour $a, b \in H$, $ab \in Hb = H$. $H$ est un sous-groupe.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★
*Exo7, fiche « Groupes et ordre », exercices 20 et 21.*

1. Soit $G$ un groupe et $H, K$ deux sous-groupes de $G$. (a) Montrer que $H \cup K$ est un sous-groupe de $G$ si et seulement si $H \subset K$ ou $K \subset H$. (b) Montrer qu'un groupe ne peut être la réunion de deux sous-groupes propres (différents de $G$).
2. Montrer que dans un groupe $G$, toute partie non vide finie stable par la loi de composition est un sous-groupe. Donner un contre-exemple dans le cas d'une partie infinie.

> [!success]- Corrigé
> 1. (a) ($\Leftarrow$) $H \cup K$ vaut alors $K$ ou $H$. ($\Rightarrow$) Par l'absurde, prenons $h \in H \setminus K$ et $k \in K \setminus H$. Alors $hk \in H \cup K$. Si $hk \in H$, $k = h^{-1}(hk) \in H$ : contradiction. Si $hk \in K$, $h = (hk)k^{-1} \in K$ : contradiction.
> (b) Si $G = H \cup K$, alors $H \cup K$ est un sous-groupe, donc par (a) $H \subset K$ (et $G = K$) ou $K \subset H$ (et $G = H$) : l'un des deux n'est pas propre.
> 2. Soit $A$ finie, non vide, stable, et $a \in A$. Les puissances $a, a^2, a^3, \ldots$ sont dans $A$, fini : il existe $i < j$ avec $a^i = a^j$, donc $a^{j-i} = e \in A$. Si $j - i = 1$, $a = e = a^{-1}$ ; sinon $a^{-1} = a^{j-i-1} \in A$. $A$ est stable et contient les inverses : sous-groupe. Contre-exemple infini : $\mathbb{N}$ dans $(\mathbb{Z}, +)$, stable mais sans opposés.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Groupes et ordre », exercice 22.*

(a) Montrer que les seuls sous-groupes de $\mathbb{Z}$ sont de la forme $n\mathbb{Z}$ où $n$ est un entier.
(b) Un élément $x$ d'un groupe est dit d'ordre fini s'il existe un entier $k \geqslant 1$ tel que $x^k = e$. Montrer que $\{k \in \mathbb{Z} \mid x^k = e\}$ est alors un sous-groupe non nul de $\mathbb{Z}$. On appelle **ordre** de $x$ le générateur positif de ce sous-groupe.
(c) Soit $x$ un élément d'un groupe $G$. Montrer que $x$ est d'ordre $d$ si et seulement si le sous-groupe $\langle x \rangle$ engendré par $x$ est d'ordre $d$.

> [!success]- Corrigé
> (a) Si $H \neq \{0\}$, soit $n$ le plus petit élément $> 0$ de $H$ ; alors $n\mathbb{Z} \subset H$, et pour $h \in H$, la division $h = nq + r$ ($0 \leqslant r < n$) donne $r = h - nq \in H$, donc $r = 0$ par minimalité : $H = n\mathbb{Z}$.
> (b) $0$ en fait partie ; si $x^k = x^l = e$, alors $x^{k - l} = e$. C'est un sous-groupe de $\mathbb{Z}$, non nul car il contient un $k \geqslant 1$ ; par (a), il vaut $d\mathbb{Z}$ avec $d$ le plus petit $k \geqslant 1$ tel que $x^k = e$.
> (c) Si $x$ est d'ordre $d$, $\langle x \rangle = \{x^k \mid k \in \mathbb{Z}\} = \{e, x, \ldots, x^{d-1}\}$ (division de $k$ par $d$), et ces $d$ éléments sont distincts (si $x^i = x^j$ avec $0 \leqslant i < j < d$, alors $x^{j-i} = e$ avec $0 < j - i < d$ : contradiction). Réciproquement, si $\langle x \rangle$ est fini d'ordre $d$, $x$ est d'ordre fini (deux puissances coïncident) et, par ce qui précède, son ordre vaut $|\langle x \rangle| = d$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★
*Exo7, fiche « Groupes et ordre », exercice 23.*

On pose $SL_2(\mathbb{Z}) = \left\{\begin{pmatrix} a & b \\ c & d \end{pmatrix} \mid a, b, c, d \in \mathbb{Z},\ ad - bc = 1\right\}$.
(a) Montrer que $SL_2(\mathbb{Z})$ est un sous-groupe du groupe des matrices inversibles.
(b) On considère $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ et $B = \begin{pmatrix} 0 & 1 \\ -1 & -1 \end{pmatrix}$. Démontrer que $A$ et $B$ sont d'ordre fini mais que $AB$ est d'ordre infini.

> [!success]- Corrigé
> (a) Voir le § 2 de la partie 1 (même preuve).
> (b) $A^2 = -I_2$ donc $A^4 = I_2$ : $A$ est d'ordre $4$. $B^2 = \begin{pmatrix} -1 & -1 \\ 1 & 0 \end{pmatrix}$ et $B^3 = I_2$ : $B$ est d'ordre $3$. Mais $AB = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ et, par récurrence, $(AB)^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix} \neq I_2$ pour $n \geqslant 1$ : $AB$ est d'ordre infini.
> *(Dans un groupe non commutatif, le produit de deux éléments d'ordre fini peut être d'ordre infini.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★
*Exo7, fiche « Groupes et ordre », exercice 31.*

Déterminer tous les sous-groupes du groupe symétrique $S_3$.

> [!tip]- Indication
> Avec Lagrange, les ordres possibles sont $1, 2, 3, 6$. Sans Lagrange : regarde ce qu'engendrent deux transpositions, ou une transposition et un 3-cycle.

> [!success]- Corrigé
> $S_3 = \{\mathrm{id}, (1\ 2), (1\ 3), (2\ 3), (1\ 2\ 3), (1\ 3\ 2)\}$. Ses sous-groupes sont : $\{\mathrm{id}\}$ ; $\{\mathrm{id}, (1\ 2)\}$, $\{\mathrm{id}, (1\ 3)\}$, $\{\mathrm{id}, (2\ 3)\}$ ; $A_3 = \{\mathrm{id}, (1\ 2\ 3), (1\ 3\ 2)\}$ ; $S_3$. Ce sont bien des sous-groupes, et il n'y en a pas d'autre : un sous-groupe qui contient deux transpositions distinctes contient leur produit, un 3-cycle, donc le carré de celui-ci, et il a au moins $5$ éléments ; un sous-groupe contenant un 3-cycle et une transposition contient de même au moins $4$ éléments. Par Lagrange (ordre divisant $6$), c'est alors $S_3$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

**Groupes de transformations : CAPES 2019 (épreuve 1, problème 1, question A.V) et CAPES 2017 (épreuve 1, problème 1, question C.I).** Sujets : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]] page 1 et [[20 - Annales PDF/2017 - Épreuve 1.pdf|2017, épreuve 1]] page 3.

### Exercice 28 ★★★ (annales 2019 et 2017)
1. *(2019, A.V)* Dans le plan identifié à $\mathbb{C}$, on a montré (TD 3) que les rotations et les translations sont exactement les applications $z \mapsto az + b$ avec $|a| = 1$, et que la composée de deux d'entre elles est encore une rotation ou une translation. On considère l'ensemble $G$ formé des rotations et des translations du plan. Montrer que $G$ est un groupe pour une loi que l'on précisera.
2. *(2017, C.I)* Soit $\mathcal{R} = \mathbb{Z}^2$ le réseau du plan, $G$ l'ensemble des isométries affines $f$ du plan telles que $f(\mathcal{R}) = \mathcal{R}$, et $G_0$ l'ensemble des éléments $f$ de $G$ tels que $f(O) = O$. Montrer que $G$, muni de la composition des applications, est un groupe et que $G_0$ est un sous-groupe de $G$. (On admet qu'une isométrie est bijective et que sa réciproque est une isométrie.)

> [!tip]- Indications
> Dans les deux cas, montre que c'est un **sous-groupe** du groupe des bijections du plan (pour la composition) : identité, stabilité par composition, stabilité par réciproque.

> [!success]- Corrigé
> 1. La loi est la **composition**. Les bijections du plan forment un groupe pour $\circ$ ; montrons que $G$ en est un sous-groupe. $\mathrm{id} : z \mapsto 1 \cdot z + 0$ est dans $G$. Si $f, g \in G$, $f \circ g \in G$ (question A.III, ou : $a_1(a_2z + b_2) + b_1$ avec $|a_1a_2| = 1$). Enfin la réciproque de $f : z \mapsto az + b$ est $z \mapsto a^{-1}z - a^{-1}b$, avec $|a^{-1}| = 1$ : elle est dans $G$. $G$ est un groupe (non commutatif : voir l'exercice des rotations $r_1, r_2$ du TD 3).
> 2. $\mathrm{id} \in G$. Si $f, g \in G$, $f \circ g$ est une isométrie et $(f \circ g)(\mathcal{R}) = f(g(\mathcal{R})) = f(\mathcal{R}) = \mathcal{R}$. Si $f \in G$, $f^{-1}$ est une isométrie et, $f$ étant bijective avec $f(\mathcal{R}) = \mathcal{R}$, on a $f^{-1}(\mathcal{R}) = \mathcal{R}$. Donc $G$ est un sous-groupe du groupe des bijections du plan. Pour $G_0$ : $\mathrm{id}(O) = O$ ; si $f(O) = g(O) = O$, alors $(f \circ g)(O) = O$ et $f^{-1}(O) = O$ : sous-groupe.

> [!warning]- À surveiller
> - Montrer qu'un ensemble de bijections est un groupe : on le voit comme **sous-groupe** du groupe des bijections, ce qui dispense de vérifier l'associativité.
> - $f(\mathcal{R}) = \mathcal{R}$ (égalité) et non seulement $f(\mathcal{R}) \subset \mathcal{R}$ : c'est ce qui donne $f^{-1}(\mathcal{R}) = \mathcal{R}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 2, problème 1, questions A.2.1 et A.2.2.** Sujet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 2.pdf|2014 exceptionnelle, épreuve 2]], page 1.

Une matrice $B \in \mathcal{M}_n(\mathbb{C})$ est dite **d'ordre fini** s'il existe un entier $k \geqslant 1$ tel que $B^k = I_n$ ; le plus petit de ces entiers est noté $o(B)$.

### Exercice 29 ★★ (annale 2014)
Soit $B \in \mathcal{M}_n(\mathbb{C})$ d'ordre fini, et $b = o(B)$.
1. Démontrer que $B$ est inversible.
2. Soit $k \in \mathbb{Z}$. Démontrer que $B^k = I_n$ si et seulement si $b$ divise $k$.

> [!tip]- Indications
> 1. Trouve explicitement un inverse. 2. Division euclidienne de $k$ par $b$.

> [!success]- Corrigé
> 1. $B \cdot B^{b-1} = B^{b-1} \cdot B = B^b = I_n$ : $B$ est inversible, d'inverse $B^{b-1}$ (avec $B^0 = I_n$ si $b = 1$). Les puissances $B^k$ ont donc un sens pour $k \in \mathbb{Z}$.
> 2. ($\Leftarrow$) Si $k = bq$, $B^k = (B^b)^q = I_n$. ($\Rightarrow$) Écrivons $k = bq + r$ avec $0 \leqslant r < b$. Alors $I_n = B^k = (B^b)^qB^r = B^r$. Si $r \geqslant 1$, cela contredit la minimalité de $b$ ; donc $r = 0$ et $b \mid k$.

> [!warning]- À surveiller
> - C'est exactement la propriété « $x^m = e \iff \operatorname{ordre}(x) \mid m$ » des rappels : la preuve passe toujours par la **division euclidienne** et la **minimalité** de l'ordre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
