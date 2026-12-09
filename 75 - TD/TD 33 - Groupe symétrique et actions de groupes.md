---
tags: [capes, td]
chapitre: "Exo7, fiche Action de groupe (M. Emsalem, P. Dèbes) ; CAPES 2012 et 2017"
---

# TD 33 — Groupe symétrique et actions de groupes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/06 - Groupes|Thème 6 — Groupes]] · même thème : TD 6.

**Cours** : [[15 - Notes de cours/06 - Groupes/04 - Groupe symétrique|Groupe symétrique]] · [[15 - Notes de cours/06 - Groupes/05 - Actions de groupes et groupes d'isométries|Actions de groupes et groupes d'isométries]] · fiche Exo7 « Action de groupe » (dossier 30 - Cours gratuits, n° 06).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Groupe symétrique** $S_n$ : les bijections de $\{1, \dots, n\}$, de cardinal $n!$.
> - Toute permutation se décompose en produit de **cycles à supports disjoints**, qui commutent ; la décomposition est unique à l'ordre près. L'**ordre** d'une permutation est le PPCM des longueurs de ses cycles.
> - **Conjugaison** : $\tau(a_1\,a_2\,\cdots\,a_r)\tau^{-1} = (\tau(a_1)\,\tau(a_2)\,\cdots\,\tau(a_r))$. Deux permutations sont conjuguées si et seulement si elles ont le même **type** (la liste des longueurs de leurs cycles).
> - Les transpositions engendrent $S_n$ ; on peut se limiter aux $(k\ k{+}1)$, ou à $(1\,2)$ et $(1\,2\,\cdots\,n)$.
>
> **Signature** : l'unique morphisme $\varepsilon : S_n \to \{-1, 1\}$ qui vaut $-1$ sur les transpositions ($n \geqslant 2$).
> - $\varepsilon(\sigma) = (-1)^{I(\sigma)}$, où $I(\sigma)$ est le nombre d'inversions (couples $i < j$ avec $\sigma(i) > \sigma(j)$).
> - Un $r$-cycle a pour signature $(-1)^{r-1}$ ; plus généralement $\varepsilon(\sigma) = (-1)^{n - m}$, où $m$ est le nombre de cycles de $\sigma$, points fixes compris.
> - $A_n = \operatorname{Ker}\varepsilon$ est le **groupe alterné**, de cardinal $\frac{n!}{2}$ pour $n \geqslant 2$.
>
> **Actions de groupes** : une action de $G$ sur $X$ est une application $(g, x) \mapsto g\cdot x$ telle que $e\cdot x = x$ et $g\cdot(h\cdot x) = (gh)\cdot x$. Cela revient à un morphisme $G \to S(X)$.
> - **Orbite** $G\cdot x = \{g\cdot x,\ g \in G\}$ ; les orbites forment une **partition** de $X$. **Stabilisateur** $G_x = \{g \in G,\ g\cdot x = x\}$, sous-groupe de $G$.
> - **Relation orbite-stabilisateur** ($G$ fini) : $\operatorname{card}(G\cdot x) \times \operatorname{card}(G_x) = \operatorname{card}G$. En particulier, le cardinal d'une orbite divise $\operatorname{card}G$.
> - **Formule de Burnside** ($G$ et $X$ finis) : le nombre d'orbites est $\frac{1}{\operatorname{card}G}\sum_{g \in G}\operatorname{card}\operatorname{Fix}(g)$.
>
> **Groupe d'une figure** : pour $F$ une partie du plan ou de l'espace, $G(F) = \{f \in \mathrm{Is},\ f(F) = F\}$ est un sous-groupe des isométries. Celui d'un polygone régulier à $n$ côtés est le **groupe diédral** $D_n$, d'ordre $2n$ : $n$ rotations et $n$ réflexions.

## Partie 1 — Échauffement : exercices classiques

*Calculer dans $S_n$ sans hésiter, puis faire agir un groupe et compter.*

**§ 1 — Calculs dans le groupe symétrique**

### Exercice 1 ★
*Exercice classique : décomposition, ordre, signature.*

Soit $\sigma \in S_9$ définie par
$$\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 \\ 3 & 5 & 7 & 1 & 9 & 2 & 4 & 8 & 6 \end{pmatrix}.$$
1. Décomposer $\sigma$ en produit de cycles à supports disjoints. En déduire son ordre.
2. Calculer la signature de $\sigma$ de deux façons : par les cycles, puis en comptant les inversions.
3. Calculer $\sigma^{-1}$ et $\sigma^{2027}$.

> [!success]- Corrigé
> 1. $1 \mapsto 3 \mapsto 7 \mapsto 4 \mapsto 1$, puis $2 \mapsto 5 \mapsto 9 \mapsto 6 \mapsto 2$, et $8$ est fixe : $\sigma = (1\,3\,7\,4)(2\,5\,9\,6)$. L'ordre est $\operatorname{PPCM}(4, 4) = 4$.
> 2. Deux $4$-cycles : $\varepsilon(\sigma) = (-1)^3(-1)^3 = 1$. Autre écriture : $\sigma$ a $m = 3$ cycles (le point fixe compte), et $(-1)^{9 - 3} = 1$. Par les inversions : pour chaque $i$, on compte les $j > i$ tels que $\sigma(j) < \sigma(i)$ ; la liste $3, 5, 7, 1, 9, 2, 4, 8, 6$ donne $2, 3, 4, 0, 4, 0, 0, 1, 0$, soit $14$ inversions, nombre pair : $\varepsilon(\sigma) = 1$.
> 3. $\sigma^{-1} = (1\,4\,7\,3)(2\,6\,9\,5)$, soit
> $$\sigma^{-1} = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 \\ 4 & 6 & 1 & 7 & 2 & 9 & 3 & 8 & 5 \end{pmatrix}.$$
> Comme $2027 = 4 \times 506 + 3$ et $\sigma^4 = \mathrm{id}$, $\sigma^{2027} = \sigma^3 = \sigma^{-1}$.

> [!warning]- À surveiller
> - Le décompte des inversions est long et source d'erreurs : la méthode par les cycles est plus sûre, et sert de contrôle.
> - Pour inverser un cycle, on le lit à l'envers : $(a_1\,a_2\,\cdots\,a_r)^{-1} = (a_r\,\cdots\,a_2\,a_1)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exercice classique : systèmes de générateurs de $S_n$.*

Soit $n \geqslant 2$.
1. Montrer par récurrence sur $n$ que toute permutation de $S_n$ est un produit de transpositions.
2. Pour $i < j$, vérifier que $(i\ j) = (j{-}1\ j)\cdots(i{+}1\ i{+}2)(i\ i{+}1)(i{+}1\ i{+}2)\cdots(j{-}1\ j)$ et en déduire que les transpositions $(k\ k{+}1)$, $1 \leqslant k \leqslant n - 1$, engendrent $S_n$.
3. Soit $c = (1\,2\,\cdots\,n)$. Calculer $c\,(k\ k{+}1)\,c^{-1}$, et en déduire que $S_n$ est engendré par $(1\,2)$ et $c$.

> [!tip]- Indication
> 1. Si $\sigma(n) \neq n$, composer par la transposition $(n\ \sigma(n))$ pour se ramener à une permutation fixant $n$.

> [!success]- Corrigé
> 1. Pour $n = 2$ : $\mathrm{id} = (1\,2)^2$ et $(1\,2)$. Supposons le résultat vrai dans $S_{n-1}$ et soit $\sigma \in S_n$. Posons $\sigma' = \sigma$ si $\sigma(n) = n$, et $\sigma' = (n\ \sigma(n))\circ\sigma$ sinon. Dans les deux cas $\sigma'(n) = n$, donc $\sigma'$ s'identifie à un élément de $S_{n-1}$, produit de transpositions. Comme une transposition est son propre inverse, $\sigma = (n\ \sigma(n))\circ\sigma'$ en est un aussi.
> 2. Par la formule de conjugaison, $(i{+}1\ i{+}2)\,(i\ i{+}1)\,(i{+}1\ i{+}2) = (i\ i{+}2)$, puis on recommence : conjuguer $(i\ m)$ par $(m\ m{+}1)$ donne $(i\ m{+}1)$. Toute transposition est donc un produit de transpositions $(k\ k{+}1)$, et par 1, toute permutation aussi.
> 3. Par la formule de conjugaison, $c\,(k\ k{+}1)\,c^{-1} = (c(k)\ c(k{+}1)) = (k{+}1\ k{+}2)$ pour $k \leqslant n - 2$. En partant de $(1\,2)$, le sous-groupe engendré par $(1\,2)$ et $c$ contient donc $(2\,3)$, $(3\,4)$, …, $(n{-}1\ n)$ : par 2, c'est $S_n$.

> [!warning]- À surveiller
> - Une transposition n'est pas d'ordre « $2$ en général » : elle est **son propre inverse**, c'est ce qui sert dans la récurrence.
> - La formule $\tau\sigma\tau^{-1}$ (on renomme les éléments du cycle par $\tau$) est l'outil central : la connaître sans hésiter.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exercice classique : compter selon le type.*

1. Combien y a-t-il d'éléments d'ordre $2$ dans $S_4$ ? dans $S_5$ ?
2. Quel est l'ordre maximal d'un élément de $S_5$ ? de $S_7$ ? de $S_8$ ?

> [!success]- Corrigé
> 1. Un élément est d'ordre $2$ si et seulement si c'est un produit de transpositions à supports disjoints (au moins une).
>    - Dans $S_4$ : $\binom42 = 6$ transpositions et $3$ doubles transpositions, soit $9$. Les doubles transpositions sont $(1\,2)(3\,4)$, $(1\,3)(2\,4)$ et $(1\,4)(2\,3)$.
>    - Dans $S_5$ : $\binom52 = 10$ transpositions et $\frac{1}{2}\binom52\binom32 = 15$ doubles transpositions, soit $25$.
> 2. L'ordre est le PPCM des longueurs des cycles, qui forment une partition de $n$.
>    - $S_5$ : les types $5$, $4 + 1$, $3 + 2$ donnent $5$, $4$, $6$ : maximum $6$.
>    - $S_7$ : $3 + 4$ donne $12$, contre $10$ pour $5 + 2$ et $7$ pour $7$ : maximum $12$.
>    - $S_8$ : $3 + 5$ donne $15$, contre $12$ pour $3 + 4 + 1$ : maximum $15$.

> [!warning]- À surveiller
> - On divise par $2$ pour les doubles transpositions : $(1\,2)(3\,4)$ et $(3\,4)(1\,2)$ sont la même permutation.
> - L'ordre maximal n'est pas $n$ : on a intérêt à des longueurs **premières entre elles**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Actions de groupes**

### Exercice 4 ★★
*Exercice classique : la relation orbite-stabilisateur.*

Soit $\mathcal{C}$ un cube de l'espace et $G$ le groupe des rotations de l'espace qui conservent $\mathcal{C}$. On admet que $G$ agit sur l'ensemble des $6$ faces et sur l'ensemble des $8$ sommets de $\mathcal{C}$.
1. Montrer que l'action sur les faces est transitive et déterminer le stabilisateur d'une face. En déduire $\operatorname{card}G$.
2. Retrouver ce résultat avec l'action sur les sommets.

> [!success]- Corrigé
> 1. Les quarts de tour autour des axes passant par les centres de deux faces opposées envoient une face sur n'importe quelle face voisine, et le demi-tour sur la face opposée : l'action est transitive, l'orbite a $6$ éléments. Une rotation qui conserve la face du dessus fixe son centre et celui du cube : c'est une rotation d'axe vertical qui conserve le carré du dessus, donc l'un des $4$ quarts de tour (identité comprise). Par la relation orbite-stabilisateur, $\operatorname{card}G = 6 \times 4 = 24$.
> 2. Les rotations envoient un sommet sur n'importe quel autre (orbite de cardinal $8$). Le stabilisateur d'un sommet $S$ fixe $S$ et le centre, donc la grande diagonale issue de $S$ : il est formé des rotations d'angles $0$, $\frac{2\pi}{3}$, $\frac{4\pi}{3}$ autour de cette diagonale, qui permutent les trois arêtes issues de $S$. D'où $\operatorname{card}G = 8 \times 3 = 24$.

> [!warning]- À surveiller
> - La relation orbite-stabilisateur est **le** moyen de calculer le cardinal d'un groupe de symétries : une orbite facile, un stabilisateur facile.
> - On peut montrer que $G$ est isomorphe à $S_4$, en le faisant agir sur les $4$ grandes diagonales.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exercice classique : le théorème de Cayley.*

Soit $G$ un groupe fini de cardinal $n$.
1. Pour $g \in G$, on note $\lambda_g : x \mapsto gx$. Montrer que $\lambda_g$ est une bijection de $G$, et que $\lambda : g \mapsto \lambda_g$ est un morphisme injectif de $G$ dans le groupe $S(G)$ des bijections de $G$.
2. En déduire que $G$ est isomorphe à un sous-groupe de $S_n$, puis qu'il n'existe, à isomorphisme près, qu'un nombre fini de groupes de cardinal $n$.
3. Expliciter ce plongement pour $G = \mathbb{Z}/3\mathbb{Z}$, en numérotant $\bar0, \bar1, \bar2$ par $1, 2, 3$.

> [!success]- Corrigé
> 1. $\lambda_{g^{-1}}$ est la réciproque de $\lambda_g$. Pour $g, h \in G$, $\lambda_{gh}(x) = ghx = \lambda_g(\lambda_h(x))$ : $\lambda_{gh} = \lambda_g \circ \lambda_h$, c'est un morphisme (autrement dit, $G$ agit sur lui-même par translation à gauche). Si $\lambda_g = \mathrm{id}$, alors $g = \lambda_g(e) = e$ : le noyau est trivial, $\lambda$ est injectif.
> 2. $G$ est isomorphe à $\lambda(G)$, sous-groupe de $S(G)$, et une numérotation des éléments de $G$ donne un isomorphisme $S(G) \simeq S_n$. Un groupe de cardinal $n$ est donc isomorphe à l'un des sous-groupes de $S_n$, qui sont en nombre fini.
> 3. $\lambda_{\bar1}$ envoie $\bar0 \mapsto \bar1 \mapsto \bar2 \mapsto \bar0$, c'est le cycle $(1\,2\,3)$, et $\lambda_{\bar2} = (1\,3\,2)$ : $\mathbb{Z}/3\mathbb{Z} \simeq A_3 = \langle(1\,2\,3)\rangle$.

> [!warning]- À surveiller
> - Une action de $G$ sur $X$ et un morphisme $G \to S(X)$, c'est la même chose : savoir passer de l'un à l'autre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★★
*Exercice classique : la formule de Burnside et un problème de coloriage.*

Soit $G$ un groupe fini agissant sur un ensemble fini $X$. Pour $g \in G$, on note $\operatorname{Fix}(g) = \{x \in X,\ g\cdot x = x\}$.
1. En comptant de deux façons les couples $(g, x)$ tels que $g\cdot x = x$, montrer que le nombre $N$ d'orbites vérifie
$$N = \frac{1}{\operatorname{card}G}\sum_{g \in G}\operatorname{card}\operatorname{Fix}(g).$$
2. On colorie les $4$ sommets d'un carré avec $q$ couleurs. Deux coloriages sont équivalents s'ils se déduisent l'un de l'autre par une rotation du carré (groupe $C_4$ d'ordre $4$), puis, dans un second temps, par une isométrie du carré (groupe $D_4$ d'ordre $8$). Compter les coloriages non équivalents dans les deux cas, puis faire $q = 2$ et $q = 3$.

> [!tip]- Indication
> 2. Un coloriage est fixé par $g$ si et seulement s'il est constant sur chaque cycle de la permutation des sommets induite par $g$ : $\operatorname{card}\operatorname{Fix}(g) = q^{\text{nombre de cycles}}$.

> [!success]- Corrigé
> 1. Notons $A$ l'ensemble de ces couples. En regroupant par $g$ : $\operatorname{card}A = \sum_g\operatorname{card}\operatorname{Fix}(g)$. En regroupant par $x$ : $\operatorname{card}A = \sum_x\operatorname{card}G_x$. Par la relation orbite-stabilisateur, $\operatorname{card}G_x = \frac{\operatorname{card}G}{\operatorname{card}(G\cdot x)}$. Sur une orbite $\Omega$, les $\operatorname{card}\Omega$ termes valent chacun $\frac{\operatorname{card}G}{\operatorname{card}\Omega}$, de somme $\operatorname{card}G$. Donc $\operatorname{card}A = N\operatorname{card}G$.
> 2. Nombres de cycles sur les sommets : identité $4$ ; quarts de tour $1$ ; demi-tour $2$ ; réflexions selon une diagonale $3$ (deux sommets fixes, deux échangés) ; réflexions selon une médiane $2$.
>    - Rotations seules :
> $$N_{C_4} = \frac{q^4 + q^2 + 2q}{4}.$$
>    - Toutes les isométries :
> $$N_{D_4} = \frac{q^4 + 2q^3 + 3q^2 + 2q}{8}.$$
>    - Pour $q = 2$ : $N_{C_4} = N_{D_4} = 6$. Pour $q = 3$ : $N_{C_4} = 24$ et $N_{D_4} = 21$.

> [!warning]- À surveiller
> - Contrôle indispensable : le résultat doit être un **entier**. Pour $q = 2$, on retrouve à la main les $6$ coloriages (selon le nombre de sommets noirs, et pour $2$ noirs, adjacents ou opposés).
> - Avec $3$ couleurs, $C_4$ et $D_4$ ne donnent plus le même nombre : un coloriage $(a, b, a, c)$ avec $b \neq c$, lu dans le sens inverse, est équivalent par réflexion mais pas par rotation.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Groupes d'isométries d'une figure**

### Exercice 7 ★★
*Exercice classique : le rectangle et le carré.*

Soit $ABCD$ un rectangle du plan, de centre $O$, avec $AB = a$ et $BC = b$. On note $F = \{A, B, C, D\}$ et $G(F)$ le groupe des isométries $f$ telles que $f(F) = F$.
1. Montrer que tout $f \in G(F)$ fixe $O$, et que $f$ est déterminée par $f(A)$, $f(B)$ et $f(C)$.
2. On suppose $a \neq b$. Montrer que $\operatorname{card}G(F) \leqslant 4$, puis décrire $G(F)$. Est-il cyclique ?
3. On suppose $a = b$. Montrer que $\operatorname{card}G(F) \leqslant 8$, et décrire $G(F)$.

> [!success]- Corrigé
> 1. $O$ est l'isobarycentre de $F$, et une application affine conserve les barycentres : $f(O)$ est l'isobarycentre de $f(F) = F$, c'est $O$. Une application affine est déterminée par les images de trois points non alignés.
> 2. Les distances entre sommets valent $a$, $b$ ou $\sqrt{a^2 + b^2}$, trois valeurs distinctes. Il y a $4$ choix pour $f(A)$ ; $f(B)$ doit être l'unique sommet à distance $a$ de $f(A)$, et $f(C)$ l'unique sommet à distance $b$ de $f(B)$ autre que $f(A)$. Donc $\operatorname{card}G(F) \leqslant 4$. Or l'identité, la symétrie centrale $s_O$ et les deux réflexions d'axes les médiatrices des côtés conservent $F$ : $G(F)$ est formé de ces quatre éléments. Chacun est d'ordre au plus $2$ : $G(F)$ n'est pas cyclique (c'est le groupe de Klein, isomorphe à $(\mathbb{Z}/2\mathbb{Z})^2$).
> 3. Pour le carré, $f(B)$ est l'un des deux voisins de $f(A)$, puis $f(C)$ est déterminé (le sommet opposé à $f(A)$) : $\operatorname{card}G(F) \leqslant 4 \times 2 = 8$. Les rotations de centre $O$ d'angles $0$, $\frac\pi2$, $\pi$, $\frac{3\pi}{2}$ et les réflexions d'axes les deux médiatrices et les deux diagonales conviennent : $G(F) = D_4$, d'ordre $8$.

> [!warning]- À surveiller
> - Méthode générale : majorer le cardinal en comptant les images possibles d'un repère (les distances conservées limitent les choix), puis exhiber assez d'éléments.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Action de groupe » (énoncés de Michel Emsalem, corrections de Pierre Dèbes), numéro 06 du dossier 30 - Cours gratuits.*

### Exercice 8 ★
*Exo7, fiche « Action de groupe », exercice 1 [002166].*

Soit $\sigma \in S_5$ définie par
$$\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 5 & 4 & 1 & 2 & 3 \end{pmatrix}.$$
1. Écrire la décomposition de $\sigma$ en produit de cycles de supports disjoints. Quelle est la signature de $\sigma$ ?
2. Donner la liste des éléments de $\langle\sigma\rangle$. Déterminer $\langle\sigma\rangle \cap A_5$.

> [!success]- Corrigé
> 1. $\sigma = (1\,5\,3)(2\,4)$, de signature $(+1)(-1) = -1$.
> 2. $\sigma$ est d'ordre $\operatorname{PPCM}(3, 2) = 6$, et $\langle\sigma\rangle = \{\mathrm{id}, \sigma, \sigma^2, \sigma^3, \sigma^4, \sigma^5\}$, avec
> $$\sigma^2 = (1\,3\,5), \quad \sigma^3 = (2\,4), \quad \sigma^4 = (1\,5\,3), \quad \sigma^5 = (1\,3\,5)(2\,4).$$
>    Comme $\varepsilon(\sigma^k) = (-1)^k$, on a $\langle\sigma\rangle \cap A_5 = \{\mathrm{id}, \sigma^2, \sigma^4\} = \{\mathrm{id}, (1\,3\,5), (1\,5\,3)\}$.

> [!warning]- À surveiller
> - $\sigma^k$ se calcule cycle par cycle : la puissance $k$ d'un $3$-cycle et d'une transposition qui commutent.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, fiche « Action de groupe », exercice 2 [002167].*

Soit $n \geqslant 3$.
1. Montrer que le produit de deux transpositions distinctes est un $3$-cycle ou un produit de deux $3$-cycles. En déduire que $A_n$ est engendré par les $3$-cycles.
2. Montrer que $A_n = \langle(1\,2\,3), (1\,2\,4), \dots, (1\,2\,n)\rangle$.

> [!tip]- Indication
> 2. Vérifier les identités $(1\,a\,b) = (1\,2\,b)(1\,2\,a)^2$, $(2\,a\,b) = (1\,2\,b)^2(1\,2\,a)$ et $(a\,b\,c) = (1\,a\,b)(1\,b\,c)$, pour $a, b, c \notin \{1, 2\}$ distincts.

> [!success]- Corrigé
> 1. Si les deux transpositions ont un élément commun : $(a\,b)(a\,c) = (a\,c\,b)$. Sinon :
> $$(a\,b)(c\,d) = \big((a\,b)(b\,c)\big)\big((b\,c)(c\,d)\big) = (a\,b\,c)(b\,c\,d).$$
>    Un élément de $A_n$ est un produit d'un nombre **pair** de transpositions ; en les groupant deux par deux, c'est un produit de $3$-cycles. Réciproquement, un $3$-cycle est pair.
> 2. Notons $H$ le sous-groupe engendré par les $(1\,2\,k)$ ; $H \subset A_n$. Un $3$-cycle est d'une des formes suivantes, avec $a, b, c \notin \{1, 2\}$ :
>    - $(1\,2\,a)$, ou $(1\,a\,2) = (1\,2\,a)^2$ ;
>    - $(1\,a\,b) = (1\,2\,b)(1\,2\,a)^2$, et $(2\,a\,b) = (1\,2\,b)^2(1\,2\,a)$ ;
>    - $(a\,b\,c) = (1\,a\,b)(1\,b\,c)$, produit de deux cycles du cas précédent.
>    - Conclusion : tous les $3$-cycles sont dans $H$, donc $A_n \subset H$ par 1.

> [!warning]- À surveiller
> - Les produits se lisent **de droite à gauche** (composition d'applications) : avec la convention inverse, les identités changent.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, fiche « Action de groupe », exercice 3 [002168], questions (b) à (d).*

1. Décomposer en cycles les permutations suivantes de $\{1, \dots, 7\}$ :
$$\sigma_1 = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 \\ 3 & 6 & 7 & 2 & 1 & 4 & 5 \end{pmatrix}, \qquad \sigma_2 = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 \\ 7 & 4 & 2 & 3 & 5 & 6 & 1 \end{pmatrix},$$
$$\sigma_3 = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 \\ 1 & 3 & 7 & 2 & 4 & 5 & 6 \end{pmatrix}.$$
2. Soit $\sigma = (a, \sigma(a), \dots, \sigma^{r-1}(a))$ un cycle et $\tau \in S_n$. Montrer que
$$\tau\sigma\tau^{-1} = \big(\tau(a), \tau(\sigma(a)), \dots, \tau(\sigma^{r-1}(a))\big).$$
3. Déterminer toutes les classes de conjugaison de $S_5$, avec leurs cardinaux.

> [!success]- Corrigé
> 1. $\sigma_1 = (1\,3\,7\,5)(2\,6\,4)$, $\sigma_2 = (1\,7)(2\,4\,3)$, $\sigma_3 = (2\,3\,7\,6\,5\,4)$. Toutes trois sont impaires, d'ordres respectifs $12$, $6$ et $6$.
> 2. Notons $a_k = \sigma^k(a)$. Pour $x = \tau(a_k)$ : $\tau\sigma\tau^{-1}(x) = \tau(\sigma(a_k)) = \tau(a_{k+1})$, indices modulo $r$. Si $x$ n'est pas l'un des $\tau(a_k)$, alors $\tau^{-1}(x)$ n'est pas dans le support de $\sigma$, donc est fixe, et $\tau\sigma\tau^{-1}(x) = x$.
> 3. Par 2 (appliqué à chaque cycle de la décomposition), deux permutations conjuguées ont le même type. Réciproquement, deux permutations de même type sont conjuguées : on définit $\tau$ en envoyant, cycle par cycle, les éléments de l'une sur ceux de l'autre. Les classes de $S_5$ correspondent donc aux $7$ partitions de $5$ :
>
> | type | $1^5$ | $2\,1^3$ | $3\,1^2$ | $2^2\,1$ | $4\,1$ | $3\,2$ | $5$ |
> |---|---|---|---|---|---|---|---|
> | cardinal | $1$ | $10$ | $20$ | $15$ | $30$ | $20$ | $24$ |
>
> Contrôle : $1 + 10 + 20 + 15 + 30 + 20 + 24 = 120 = 5!$.

> [!warning]- À surveiller
> - Nombre de $r$-cycles dans $S_n$ : $\binom nr(r - 1)!$ (on choisit le support, puis on fixe le premier élément et on ordonne les autres).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Action de groupe », exercices 8 [002173] et 9 [002174].*

1. Montrer que l'ordre d'une permutation impaire est un nombre pair.
2. Montrer que toute permutation d'ordre $10$ dans $S_8$ est impaire.

> [!success]- Corrigé
> 1. Si $\sigma$ a des cycles de longueurs $r_1, \dots, r_m$, alors $\varepsilon(\sigma) = \prod(-1)^{r_i - 1}$. Si $\sigma$ est impaire, l'un des $r_i$ est pair, donc l'ordre $\operatorname{PPCM}(r_1, \dots, r_m)$ est pair.
> 2. Les longueurs des cycles sont au plus $8$ et de PPCM $10$ : il y a un cycle de longueur $5$ et un de longueur $2$ (pas de $10$-cycle dans $S_8$). Il reste $8 - 7 = 1$ point, fixe. Le type est $5 + 2 + 1$, et $\varepsilon(\sigma) = (+1)(-1) = -1$.

> [!warning]- À surveiller
> - La réciproque de 1 est fausse : $(1\,2)(3\,4)$ est d'ordre $2$ et paire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Action de groupe », exercice 17 [002182].*

Soit $G$ un groupe fini agissant sur un ensemble fini $X$.
1. On suppose que toute orbite contient au moins deux éléments, que $\operatorname{card}G = 15$ et que $\operatorname{card}X = 17$. Déterminer le nombre d'orbites et le cardinal de chacune.
2. On suppose que $\operatorname{card}G = 33$ et $\operatorname{card}X = 19$. Montrer qu'il existe au moins une orbite réduite à un élément.

> [!success]- Corrigé
> Les orbites partitionnent $X$, et leurs cardinaux divisent $\operatorname{card}G$.
> 1. Les cardinaux possibles sont $3$, $5$ ou $15$. Une orbite de cardinal $15$ laisserait $2$ éléments, impossible. Il faut donc $3\alpha + 5\beta = 17$ : la seule solution en entiers naturels est $\alpha = 4$, $\beta = 1$. Il y a $5$ orbites : quatre de cardinal $3$ et une de cardinal $5$.
> 2. Les cardinaux possibles sont $1$, $3$, $11$, $33$. Sans orbite de cardinal $1$, on aurait $3\alpha + 11\beta = 19$ avec $\beta \in \{0, 1\}$ : $19$ et $8$ ne sont pas multiples de $3$. Contradiction.

> [!warning]- À surveiller
> - « $\operatorname{card}X$ = somme des cardinaux des orbites, chacun divisant $\operatorname{card}G$ » : c'est l'équation aux classes, sous sa forme la plus simple.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Action de groupe », exercice 22 [002187] : le groupe diédral.*

Décrire le groupe $D_n$ ($n \geqslant 3$) des isométries du plan qui laissent invariant (l'ensemble des sommets d') un polygone régulier à $n$ côtés. Montrer que $D_n$ est engendré par deux éléments $\sigma$ et $\tau$ qui vérifient $\sigma^n = 1$, $\tau^2 = 1$ et $\tau\sigma\tau^{-1} = \sigma^{-1}$. Quel est l'ordre de $D_n$ ? Déterminer le centre de $D_n$. Montrer que $D_3 \simeq S_3$.

> [!tip]- Indication
> Placer les sommets en $A_k = e^{2ik\pi/n}$ ; prendre pour $\sigma$ la rotation $z \mapsto e^{2i\pi/n}z$ et pour $\tau$ la réflexion $z \mapsto \bar z$.

> [!success]- Corrigé
> Tout $f \in D_n$ fixe le centre $O$, isobarycentre des sommets. Il est déterminé par $f(A_0)$ ($n$ choix) et $f(A_1)$, qui doit être l'un des $2$ voisins de $f(A_0)$ : $\operatorname{card}D_n \leqslant 2n$. Les $n$ rotations $\sigma^k$ de centre $O$ et d'angles $\frac{2k\pi}{n}$, et les $n$ réflexions $\sigma^k\tau$ d'axes passant par $O$ et un sommet ou un milieu de côté, conviennent : $D_n = \{\sigma^k, \sigma^k\tau,\ 0 \leqslant k < n\}$ est d'ordre $2n$, engendré par $\sigma$ et $\tau$.
> - **Relations** : avec $\omega = e^{2i\pi/n}$, $\tau\sigma\tau(z) = \overline{\omega\bar z} = \bar\omega z$, donc $\tau\sigma\tau^{-1} = \sigma^{-1}$.
> - **Centre** : $\sigma^k$ commute avec $\tau$ si et seulement si $\sigma^{-k} = \sigma^k$, soit $n \mid 2k$. Une réflexion $\sigma^k\tau$ ne commute pas avec $\sigma$, car $\sigma^k\tau\sigma = \sigma^{k-1}\tau$ et $\sigma^{k-1} \neq \sigma^{k+1}$ pour $n \geqslant 3$. Le centre est $\{\mathrm{id}\}$ si $n$ est impair, et $\{\mathrm{id}, \sigma^{n/2}\} = \{\mathrm{id}, s_O\}$ si $n$ est pair.
> - **$D_3 \simeq S_3$** : l'action sur les $3$ sommets donne un morphisme $D_3 \to S_3$, injectif car une isométrie est déterminée par l'image de trois points non alignés. Les deux groupes ont $6$ éléments : c'est un isomorphisme.

> [!warning]- À surveiller
> - $D_n$ n'est pas commutatif pour $n \geqslant 3$ : la relation $\tau\sigma = \sigma^{-1}\tau$ permet de ramener tout produit à la forme $\sigma^k$ ou $\sigma^k\tau$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★★
*Exo7, fiche « Action de groupe », exercice 23 [002188] : le tétraèdre régulier.*

Montrer que le groupe $G$ des isométries de l'espace qui laissent invariant (l'ensemble des sommets d') un tétraèdre régulier de sommets $a_1, a_2, a_3, a_4$ est isomorphe à $S_4$, et que le sous-groupe $G^+$ des isométries directes de $G$ est isomorphe à $A_4$.

> [!tip]- Indication
> La réflexion par rapport au plan médiateur de $[a_1a_2]$ contient $a_3$ et $a_4$.

> [!success]- Corrigé
> L'action de $G$ sur $\{a_1, a_2, a_3, a_4\}$ donne un morphisme $\Psi : G \to S_4$.
> - **Injectivité** : les quatre sommets ne sont pas coplanaires, et une application affine est déterminée par l'image d'un repère affine. Si $\Psi(f) = \mathrm{id}$, alors $f = \mathrm{id}$.
> - **Surjectivité** : comme $a_3a_1 = a_3a_2$ et $a_4a_1 = a_4a_2$, le plan médiateur de $[a_1a_2]$ contient $a_3$ et $a_4$. La réflexion par rapport à ce plan est dans $G$, et $\Psi$ l'envoie sur la transposition $(1\,2)$. De même pour toute transposition ; comme elles engendrent $S_4$, $\Psi$ est surjectif.
> - **Isométries directes** : $f \mapsto \det\vec f$ et $\varepsilon \circ \Psi$ sont deux morphismes de $G$ dans $\{-1, 1\}$. Ils valent $-1$ sur les réflexions précédentes, qui engendrent $G$ (car leurs images engendrent $S_4$ et $\Psi$ est un isomorphisme). Ils sont donc égaux : $f$ est directe si et seulement si $\Psi(f)$ est paire, et $\Psi$ induit un isomorphisme de $G^+$ sur $A_4$.

> [!warning]- À surveiller
> - Deux morphismes qui coïncident sur une partie génératrice sont égaux : argument court et très utile.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Les généralités du problème « isométries » de 2012 (la partie B est au TD 32), puis le groupe des isométries du réseau $\mathbb{Z}^2$ de 2017 (la question C.I est au TD 6).*

**CAPES 2012, épreuve 2, problème 2, partie A : généralités.** Sujet complet : [[20 - Annales PDF/2012 - Épreuve 2.pdf|2012, épreuve 2]], pages 3 et 4. On considère $E = \mathbb{R}^n$ ($n \in \{2, 3\}$) euclidien. On note $\mathrm{Is}(E)$ le groupe des isométries, $\mathrm{Is}^+(E)$ le sous-groupe des déplacements (isométries $f$ avec $\det\vec f > 0$) et $\mathrm{Is}^-(E) = \mathrm{Is}(E) \setminus \mathrm{Is}^+(E)$. Pour $F$ partie non vide de $E$, $G(F)$ est l'ensemble des isométries $f$ telles que $f(F) = F$, $G^+(F) = G(F) \cap \mathrm{Is}^+(E)$ et $G^-(F) = G(F) \setminus G^+(F)$.

### Exercice 15 ★★ (annale 2012, partie A)
1. (A.1) Soit $f \in \mathrm{Is}(E)$. Établir que $f \in G(F)$ si et seulement si, pour tout $M \in F$, $f(M) \in F$ et $f^{-1}(M) \in F$.
2. (A.2) Montrer que $G(F)$ et $G^+(F)$ sont des sous-groupes de $(\mathrm{Is}(E), \circ)$.
3. (A.3) Soit $s \in \mathrm{Is}(E)$ une symétrie, c'est-à-dire telle que $s \circ s = \mathrm{Id}_E$. Établir que $s \in G(F)$ si et seulement si, pour tout $M \in F$, $s(M) \in F$.
4. (A.4) On suppose qu'il existe $\varphi \in G^-(F)$, et on note $\Phi : G^+(F) \to G^-(F)$, $f \mapsto \varphi \circ f$.
   - (4.1) Justifier que $\Phi$ est bien définie.
   - (4.2) Montrer que $\Phi$ est une bijection.
5. (A.5) Démontrer que si $G(F)$ est fini, alors
$$\operatorname{card}G(F) = \operatorname{card}G^+(F) \quad\text{ou}\quad \operatorname{card}G(F) = 2\operatorname{card}G^+(F).$$

> [!success]- Corrigé
> 1. Si $f(F) = F$, alors $f(F) \subset F$, et $f^{-1}(F) = f^{-1}(f(F)) = F$. Réciproquement, si $f(F) \subset F$ et $f^{-1}(F) \subset F$, alors $F = f(f^{-1}(F)) \subset f(F)$, d'où $f(F) = F$.
> 2. $\mathrm{Id}_E \in G(F)$. Si $f, g \in G(F)$, $(f \circ g)(F) = f(g(F)) = F$, et $f^{-1}(F) = F$ par 1. Donc $G(F)$ est un sous-groupe. $G^+(F)$ est l'intersection des deux sous-groupes $G(F)$ et $\mathrm{Is}^+(E)$.
> 3. $s^{-1} = s$ : la condition de 1 se réduit à « $s(M) \in F$ pour tout $M \in F$ ».
> 4. La bijection $\Phi$.
>    - (4.1) Pour $f \in G^+(F)$, $\varphi \circ f \in G(F)$ (sous-groupe), et $\det(\vec\varphi \circ \vec f) = \det\vec\varphi\det\vec f < 0$ : $\varphi \circ f \in G^-(F)$.
>    - (4.2) Injective : $\varphi \circ f = \varphi \circ g$ donne $f = g$ en composant par $\varphi^{-1}$. Surjective : pour $h \in G^-(F)$, $f = \varphi^{-1} \circ h$ est dans $G(F)$, et $\det\vec f = \frac{\det\vec h}{\det\vec\varphi} > 0$, donc $f \in G^+(F)$ et $\Phi(f) = h$.
> 5. Si $G^-(F) = \emptyset$, $G(F) = G^+(F)$. Sinon, $\operatorname{card}G^-(F) = \operatorname{card}G^+(F)$ par 4, et $G(F)$ est la réunion disjointe de $G^+(F)$ et $G^-(F)$ : $\operatorname{card}G(F) = 2\operatorname{card}G^+(F)$.

> [!warning]- À surveiller
> - En 4.1, ce n'est pas l'un des rappels de l'énoncé tel quel (ils traitent $\mathrm{Is}^+ \circ \mathrm{Is}^-$) : le plus sûr est de passer par le déterminant de la partie linéaire.
> - En termes de groupes : $G^+(F)$ est le noyau du morphisme $f \mapsto \operatorname{signe}(\det\vec f)$, d'indice $1$ ou $2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2017, épreuve 1, problème 1, partie C : isométries du réseau.** Sujet complet : [[20 - Annales PDF/2017 - Épreuve 1.pdf|2017, épreuve 1]], page 3. Le plan $\mathbb{R}^2$ est euclidien, de base canonique $\mathcal{C} = (e_1, e_2)$, et $\mathcal{R} = \mathbb{Z}^2$ est le **réseau**. $G$ est le groupe des isométries affines $f$ telles que $f(\mathcal{R}) = \mathcal{R}$, et $G_0$ le sous-groupe des $f \in G$ telles que $f(O) = O$ (TD 6). On admet le résultat de la partie B : une application linéaire $f$ vérifie $f(\mathcal{R}) = \mathcal{R}$ si et seulement si sa matrice dans $\mathcal{C}$ est à coefficients entiers et de déterminant $\pm1$.

### Exercice 16 ★★★ (annale 2017, questions C.II à C.VII)
1. (C.II) Soit $f \in G_0$, qui est donc linéaire, et $A$ sa matrice dans $\mathcal{C}$.
   - (1) Déterminer tous les points $X$ de $\mathcal{R}$ situés à la distance $1$ de $O$.
   - (2) Montrer que $f(e_1)$ et $f(e_2)$ appartiennent à $\{e_1, -e_1, e_2, -e_2\}$.
   - (3) Montrer que $A$ appartient à l'ensemble $H$ des huit matrices $\begin{pmatrix} \pm1 & 0 \\ 0 & \pm1 \end{pmatrix}$ et $\begin{pmatrix} 0 & \pm1 \\ \pm1 & 0 \end{pmatrix}$ (signes indépendants).
2. (C.III) Soient $s_1$ et $s_2$ les applications linéaires de matrices respectives
$$A_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad A_2 = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}.$$
   - (1) Décrire la nature géométrique de $s_1$ et $s_2$.
   - (2) Décrire la nature géométrique de $s_1 \circ s_2$ et $s_2 \circ s_1$, et donner leurs matrices.
   - (3) Montrer que $s_1, s_2 \in G_0$.
   - (4) En déduire que si la matrice d'une application linéaire $f$ est dans $H$, alors $f \in G_0$.
3. (C.IV) Donner tous les éléments de $G_0$.
4. (C.V–C.VII) Translations.
   - (5) Soit $t$ la translation de vecteur $(x, y)$. Montrer que $t \in G$ si et seulement si $(x, y) \in \mathcal{R}$.
   - (6) Soit $f \in G$ et $t$ la translation de vecteur $-\overrightarrow{Of(O)}$. Montrer que $t \in G$ et que $g = t \circ f \in G_0$.
   - (7) Montrer que tout $f \in G$ s'écrit de façon unique $f = t \circ g$, avec $t$ une translation de vecteur dans $\mathcal{R}$ et $g \in G_0$.

> [!success]- Corrigé
> 1. Le groupe $G_0$ est contenu dans $H$.
>    - (1) $a^2 + b^2 = 1$ avec $a, b \in \mathbb{Z}$ : $X \in \{e_1, -e_1, e_2, -e_2\}$.
>    - (2) $f$ est une isométrie fixant $O$ : $\|f(e_i)\| = \|e_i\| = 1$, et $f(e_i) \in f(\mathcal{R}) = \mathcal{R}$. On conclut par (1).
>    - (3) Les colonnes de $A$ sont $f(e_1)$ et $f(e_2)$, qui sont dans $\{\pm e_1, \pm e_2\}$ et orthogonales ($f$ conserve le produit scalaire, par polarisation). Si $f(e_1) = \pm e_1$, alors $f(e_2) = \pm e_2$ ; si $f(e_1) = \pm e_2$, alors $f(e_2) = \pm e_1$. Donc $A \in H$.
> 2. Le groupe engendré par $s_1$ et $s_2$.
>    - (1) $s_1$ échange $e_1$ et $e_2$ : c'est la réflexion d'axe la droite $y = x$. $s_2$ est la réflexion d'axe $(Oy)$.
>    - (2) Les matrices sont :
> $$A_1A_2 = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad A_2A_1 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.$$
>      $s_1 \circ s_2$ est la rotation de centre $O$ et d'angle $-\frac\pi2$, et $s_2 \circ s_1$ celle d'angle $\frac\pi2$.
>    - (3) $A_1$ et $A_2$ sont à coefficients entiers, de déterminant $-1$ : par la partie B, $s_i(\mathcal{R}) = \mathcal{R}$. Ce sont des isométries linéaires, qui fixent $O$ : $s_i \in G_0$.
>    - (4) $G_0$ est un groupe contenant $s_1$ et $s_2$, donc $\rho = s_2 \circ s_1$ et ses puissances (matrices $I_2$, $A_2A_1$, $-I_2$, $A_1A_2$), ainsi que les $s_2 \circ \rho^k$, de matrices $A_2$, $A_1$, $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ et $\begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$. Ce sont les huit matrices de $H$.
> 3. Par 1 et 2, $G_0$ est formé des huit applications de matrices dans $H$ : les rotations de centre $O$ d'angles $0$, $\frac\pi2$, $\pi$, $\frac{3\pi}{2}$, et les réflexions d'axes $(Ox)$, $(Oy)$ et les droites $y = x$, $y = -x$. C'est le groupe $D_4$ du carré de sommets $(\pm1, \pm1)$.
> 4. Translations et décomposition.
>    - (5) Si $t \in G$, alors $(x, y) = t(O) \in t(\mathcal{R}) = \mathcal{R}$. Réciproquement, si $(x, y) \in \mathbb{Z}^2$, $t(\mathcal{R}) \subset \mathcal{R}$ et $t^{-1}(\mathcal{R}) \subset \mathcal{R}$, donc $t(\mathcal{R}) = \mathcal{R}$.
>    - (6) $f(O) \in f(\mathcal{R}) = \mathcal{R}$, donc $t \in G$ par (5). Puis $g = t \circ f \in G$ (groupe) et $g(O) = f(O) - \overrightarrow{Of(O)} = O$ : $g \in G_0$.
>    - (7) Existence : $f = t^{-1} \circ g$, où $t^{-1}$ est la translation de vecteur $\overrightarrow{Of(O)} \in \mathcal{R}$. Unicité : si $t \circ g = t' \circ g'$, l'évaluation en $O$ donne $t(O) = t'(O)$, donc $t = t'$, puis $g = g'$.

> [!warning]- À surveiller
> - En 2.(4), le mot « en déduire » appelle l'argument de **groupe engendré** : on n'a pas à revérifier chaque matrice une par une.
> - Retenir la structure : $G$ est formé des $t \circ g$, translation du réseau suivie d'une symétrie du carré (c'est le groupe de symétries du quadrillage).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2017, épreuve 1, problème 1, partie E : un sous-groupe.** Sujet complet : [[20 - Annales PDF/2017 - Épreuve 1.pdf|2017, épreuve 1]], page 5. Mêmes notations.

### Exercice 17 ★ (annale 2017, questions E.I et E.II)
1. (E.I) Pour $k \in \mathbb{Z}$, on considère $t_k : (x, y) \mapsto (x + k, y)$ et $s_k : (x, y) \mapsto (-x + k, -y)$.
   - (1) Quelle est la nature géométrique de $t_k$ et $s_k$ ?
   - (2) Soient $k, l \in \mathbb{Z}$. Décrire $t_k \circ s_l$, $s_k \circ t_l$, $s_k \circ s_l$ et $t_k \circ t_l$.
2. (E.II) Soit $H = \{t_k, s_k,\ k \in \mathbb{Z}\}$. Montrer que $H$ est un sous-groupe de $G$.

> [!success]- Corrigé
> 1. Nature et composées.
>    - (1) $t_k$ est la translation de vecteur $ke_1$ ; $s_k$ est la symétrie centrale de centre $\left(\frac k2, 0\right)$.
>    - (2) $t_k \circ s_l = s_{k+l}$, $s_k \circ t_l = s_{k-l}$, $s_k \circ s_l = t_{k-l}$ et $t_k \circ t_l = t_{k+l}$ (calcul direct sur les coordonnées).
> 2. $H \subset G$ : $t_k$ est une translation de vecteur dans $\mathcal{R}$, et $s_k = t_k \circ (-\mathrm{Id})$, avec $-\mathrm{Id} \in G_0$. Puis $\mathrm{Id} = t_0 \in H$ ; $H$ est stable par composition d'après 1.(2) ; et $t_k^{-1} = t_{-k}$, $s_k^{-1} = s_k$. Donc $H$ est un sous-groupe de $G$.

> [!warning]- À surveiller
> - $H$ est le groupe de symétries d'une **frise** : translations horizontales entières et demi-tours de centres sur l'axe, aux points d'abscisse $\frac k2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
