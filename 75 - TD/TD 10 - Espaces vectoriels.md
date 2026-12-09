---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 10"
---

# TD 10 — Espaces vectoriels

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 9, TD 11, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/02 - Espaces vectoriels et sous-espaces|Espaces vectoriels et sous-espaces]] · [[15 - Notes de cours/01 - Algèbre linéaire/05 - Applications linéaires et rang|Applications linéaires]] · [[15 - Notes de cours/01 - Algèbre linéaire/06 - Homothéties, projections et symétries|Projections et symétries]] · livre Exo7 Algèbre, chapitre 10.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Espace vectoriel** sur $\mathbb{K}$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$) : un ensemble $E$ muni d'une addition et d'une multiplication par les scalaires vérifiant les **8 axiomes** (commutativité, associativité, neutre $0_E$, opposé ; $1 \cdot u = u$, $\lambda(\mu u) = (\lambda\mu)u$, $\lambda(u + v) = \lambda u + \lambda v$, $(\lambda + \mu)u = \lambda u + \mu u$). Exemples de référence : $\mathbb{R}^n$, $\mathcal{F}(I, \mathbb{R})$, $\mathbb{R}^{\mathbb{N}}$ (suites), $\mathbb{R}[X]$, $\mathbb{R}_n[X]$, $\mathcal{M}_{n,p}(\mathbb{R})$. Règles de calcul : $\lambda u = 0_E \iff (\lambda = 0$ ou $u = 0_E)$ ; $(-1)u = -u$.
>
> **Sous-espace vectoriel** : $F \subset E$ est un sous-espace vectoriel si et seulement si $0_E \in F$ et $\lambda u + \mu v \in F$ pour tous $u, v \in F$ et $\lambda, \mu \in \mathbb{K}$ (théorème 3). C'est alors lui-même un espace vectoriel : **c'est la méthode standard pour prouver qu'un ensemble est un espace vectoriel** (le voir dans un espace connu).
> - Pour prouver que $F$ **n'est pas** un sous-espace : $0_E \notin F$, ou un contre-exemple numérique à la stabilité.
> - L'intersection de deux sous-espaces est un sous-espace ; la réunion, en général, **non**.
>
> **Sous-espace engendré** : $\operatorname{Vect}(v_1, \ldots, v_n) = \{\lambda_1v_1 + \cdots + \lambda_nv_n \mid \lambda_i \in \mathbb{K}\}$, le plus petit sous-espace contenant les $v_i$. Pour montrer $\operatorname{Vect}(v_1, \ldots, v_n) \subset F$ ($F$ sous-espace), il suffit que chaque $v_i \in F$.
>
> **Somme** : $F + G = \{u + v \mid u \in F, v \in G\}$, le plus petit sous-espace contenant $F$ et $G$. **Somme directe** $E = F \oplus G$ (supplémentaires) $\iff$ $F \cap G = \{0_E\}$ **et** $F + G = E$ $\iff$ tout $u \in E$ s'écrit **de façon unique** $u = v + w$ avec $v \in F$, $w \in G$.
>
> **Application linéaire** $f : E \to F$ : $f(\lambda u + \mu v) = \lambda f(u) + \mu f(v)$. Alors $f(0_E) = 0_F$. $\mathcal{L}(E, F)$ est un espace vectoriel ; la composée de deux applications linéaires est linéaire ; la réciproque d'une application linéaire bijective (**isomorphisme**) est linéaire. Un **endomorphisme** est une application linéaire de $E$ dans $E$.
> - **Noyau** $\operatorname{Ker} f = \{u \in E \mid f(u) = 0_F\}$ : sous-espace de $E$. **Image** $\operatorname{Im} f = f(E)$ : sous-espace de $F$.
> - $f$ est **injective** $\iff$ $\operatorname{Ker} f = \{0_E\}$ (théorème 5). $f$ est **surjective** $\iff$ $\operatorname{Im} f = F$.
>
> **Projection et symétrie** (pour $E = F \oplus G$, $u = v + w$) : la projection sur $F$ parallèlement à $G$ est $p(u) = v$ ; la symétrie par rapport à $F$ parallèlement à $G$ est $s(u) = v - w$. On a $p \circ p = p$ et $s \circ s = \mathrm{id}_E$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 10 d'Exo7, avec des corrigés rédigés pour toi.*

**§ 1-2 — Espaces vectoriels**

### Exercice 1 ★
*Exo7, chapitre 10, mini-exercices du § 1.*

1. Vérifier les 8 axiomes qui font de $\mathbb{R}^3$ un $\mathbb{R}$-espace vectoriel. Même chose pour une droite $D$ de $\mathbb{R}^3$ passant par l'origine, définie par $\begin{cases} ax + by + cz = 0 \\ a'x + b'y + c'z = 0 \end{cases}$.
2. Justifier que les ensembles suivants ne sont pas des espaces vectoriels : $\{(x, y) \in \mathbb{R}^2 \mid xy = 0\}$ ; $\{(x, y) \in \mathbb{R}^2 \mid x = 1\}$ ; $\{(x, y) \in \mathbb{R}^2 \mid x \geqslant 0 \text{ et } y \geqslant 0\}$ ; $\{(x, y) \in \mathbb{R}^2 \mid -1 \leqslant x \leqslant 1 \text{ et } -1 \leqslant y \leqslant 1\}$.
3. Montrer par récurrence que si $v_1, \ldots, v_n$ sont des éléments d'un $\mathbb{K}$-espace vectoriel $E$, alors pour tous $\lambda_1, \ldots, \lambda_n \in \mathbb{K}$ : $\lambda_1v_1 + \cdots + \lambda_nv_n \in E$.

> [!tip]- Indication
> 2. Pour chaque ensemble, un seul contre-exemple numérique suffit : un vecteur nul absent, une somme qui sort, ou un multiple qui sort.

> [!success]- Corrigé
> 1. Les lois de $\mathbb{R}^3$ se font coordonnée par coordonnée, donc chaque axiome se ramène à la même propriété dans $\mathbb{R}$ : par exemple $\lambda(u + v) = (\lambda(u_1 + v_1), \ldots) = (\lambda u_1 + \lambda v_1, \ldots) = \lambda u + \lambda v$ ; le neutre est $(0, 0, 0)$ et l'opposé de $(x, y, z)$ est $(-x, -y, -z)$. Pour la droite $D$ : si $u, v \in D$ et $\lambda \in \mathbb{R}$, alors $u + v$ et $\lambda u$ vérifient encore les deux équations (elles sont **sans second membre**), et $(0, 0, 0) \in D$. Les lois restent donc à l'intérieur de $D$, et les 8 axiomes, vrais dans $\mathbb{R}^3$, restent vrais dans $D$.
> 2. 
>    - $xy = 0$ : $(1, 0)$ et $(0, 1)$ y sont, mais pas leur somme $(1, 1)$.
>    - $x = 1$ : le vecteur nul $(0, 0)$ n'y est pas.
>    - Quart de plan : $(1, 0)$ y est, mais pas $(-1) \cdot (1, 0) = (-1, 0)$ (pas d'opposé).
>    - Carré : $(1, 0)$ y est, mais pas $2 \cdot (1, 0) = (2, 0)$.
> 3. Pour $n = 1$, $\lambda_1v_1 \in E$ (loi externe). Si la propriété est vraie au rang $n$, alors $\lambda_1v_1 + \cdots + \lambda_{n+1}v_{n+1} = (\lambda_1v_1 + \cdots + \lambda_nv_n) + \lambda_{n+1}v_{n+1}$ est la somme de deux éléments de $E$, donc est dans $E$ (loi interne).

> [!warning]- À surveiller
> - Le réflexe numéro un : **le vecteur nul est-il dedans ?** Si non, c'est fini.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7, chapitre 10, mini-exercices du § 2.*

1. Justifier si les objets suivants sont des espaces vectoriels.
   1. L'ensemble des fonctions réelles sur $[0, 1]$, continues, positives ou nulles, pour l'addition et le produit par un réel.
   2. L'ensemble des fonctions réelles sur $\mathbb{R}$ vérifiant $\lim_{x \to +\infty} f(x) = 0$, pour les mêmes opérations.
   3. L'ensemble des fonctions sur $\mathbb{R}$ telles que $f(3) = 7$.
   4. L'ensemble $\mathbb{R}_+^*$ pour les opérations $x \oplus y = xy$ et $\lambda \cdot x = x^\lambda$ ($\lambda \in \mathbb{R}$).
   5. L'ensemble des points $(x, y)$ de $\mathbb{R}^2$ vérifiant $\sin(x + y) = 0$.
   6. L'ensemble des vecteurs $(x, y, z)$ de $\mathbb{R}^3$ orthogonaux au vecteur $(-1, 3, -2)$.
   7. L'ensemble des fonctions de classe $\mathcal{C}^2$ vérifiant $f'' + f = 0$.
   8. L'ensemble des fonctions continues sur $[0, 1]$ vérifiant $\int_0^1 f(x)\sin x \,\mathrm{d}x = 0$.
   9. L'ensemble des matrices $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathcal{M}_2(\mathbb{R})$ vérifiant $a + d = 0$.
2. Prouver les propriétés de la soustraction : $\lambda \cdot (u - v) = \lambda \cdot u - \lambda \cdot v$ et $(\lambda - \mu) \cdot u = \lambda \cdot u - \mu \cdot u$.

> [!tip]- Indication
> 1. Pour les « oui », ne vérifie pas les 8 axiomes : montre que c'est un sous-espace d'un espace connu (théorème 3). Le 4 est l'exception : ce n'est une partie d'aucun espace connu avec ces lois-là, il faut revenir aux axiomes.

> [!success]- Corrigé
> 1. 
>    1. **Non** : $f = 1$ est dedans, mais pas $(-1) \cdot f = -1$.
>    2. **Oui** : sous-espace de $\mathcal{F}(\mathbb{R}, \mathbb{R})$. La fonction nulle tend vers $0$, et si $f, g \to 0$ alors $\lambda f + \mu g \to \lambda \cdot 0 + \mu \cdot 0 = 0$.
>    3. **Non** : la fonction nulle n'y est pas ($0 \neq 7$).
>    4. **Oui**. Les lois sont internes ($xy > 0$ et $x^\lambda > 0$). Le neutre est $1$ ($x \oplus 1 = x$), l'« opposé » de $x$ est $\frac1x$ ; $1 \cdot x = x^1 = x$ ; $\lambda \cdot (\mu \cdot x) = (x^\mu)^\lambda = x^{\lambda\mu}$ ; $\lambda \cdot (x \oplus y) = (xy)^\lambda = x^\lambda y^\lambda = (\lambda \cdot x) \oplus (\lambda \cdot y)$ ; $(\lambda + \mu) \cdot x = x^{\lambda + \mu} = x^\lambda x^\mu$ ; commutativité et associativité viennent de celles du produit. *(En fait $\ln$ transporte cette structure sur celle de $\mathbb{R}$ : $\ln(x \oplus y) = \ln x + \ln y$ et $\ln(\lambda \cdot x) = \lambda\ln x$.)*
>    5. **Non** : $(\pi, 0)$ est dedans, mais pas $\frac12 \cdot (\pi, 0) = \left(\frac\pi2, 0\right)$, car $\sin\frac\pi2 = 1$.
>    6. **Oui** : c'est le plan $-x + 3y - 2z = 0$, équation sans second membre, donc un sous-espace de $\mathbb{R}^3$.
>    7. **Oui** : sous-espace de $\mathcal{C}^2(\mathbb{R}, \mathbb{R})$ ; la fonction nulle convient et $(\lambda f + \mu g)'' + (\lambda f + \mu g) = \lambda(f'' + f) + \mu(g'' + g) = 0$.
>    8. **Oui** : sous-espace de $\mathcal{C}([0, 1], \mathbb{R})$, par linéarité de l'intégrale.
>    9. **Oui** : la condition $a + d = 0$ est une équation linéaire sans second membre en les coefficients ; sous-espace de $\mathcal{M}_2(\mathbb{R})$.
> 2. $\lambda \cdot (u - v) = \lambda \cdot (u + (-1) \cdot v) = \lambda \cdot u + (-\lambda) \cdot v = \lambda \cdot u - \lambda \cdot v$, en utilisant $(-1) \cdot v = -v$ (proposition 2) et $\lambda \cdot ((-1) \cdot v) = (-\lambda) \cdot v = (-1) \cdot (\lambda \cdot v)$. De même $(\lambda - \mu) \cdot u = \lambda \cdot u + (-\mu) \cdot u = \lambda \cdot u - \mu \cdot u$.

> [!warning]- À surveiller
> - Au 1.4, le « vecteur nul » est $1$, pas $0$ (qui n'est même pas dans $\mathbb{R}_+^*$). Toujours repartir des lois **données**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3-4 — Sous-espaces, combinaisons linéaires**

### Exercice 3 ★
*Exo7, chapitre 10, mini-exercices du § 3.*

Parmi les ensembles suivants, reconnaître ceux qui sont des sous-espaces vectoriels :
1. $\{(x, y, z) \in \mathbb{R}^3 \mid x + y = 0\}$ ;
2. $\{(x, y, z, t) \in \mathbb{R}^4 \mid x = t \text{ et } y = z\}$ ;
3. $\{(x, y, z) \in \mathbb{R}^3 \mid z = 1\}$ ;
4. $\{(x, y) \in \mathbb{R}^2 \mid x^2 + xy \geqslant 0\}$ ;
5. $\{(x, y) \in \mathbb{R}^2 \mid x^2 + y^2 \geqslant 1\}$ ;
6. $\{f \in \mathcal{F}(\mathbb{R}, \mathbb{R}) \mid f(0) = 1\}$ ;
7. $\{f \in \mathcal{F}(\mathbb{R}, \mathbb{R}) \mid f(1) = 0\}$ ;
8. $\{f \in \mathcal{F}(\mathbb{R}, \mathbb{R}) \mid f \text{ est croissante}\}$ ;
9. $\{(u_n)_{n \in \mathbb{N}} \mid (u_n) \text{ tend vers } 0\}$.

> [!tip]- Indication
> Pour le 4, écris $x^2 + xy = x(x + y)$ et cherche deux vecteurs de l'ensemble dont la somme n'y est pas.

> [!success]- Corrigé
> - **Sous-espaces** : 1, 2 (équations linéaires sans second membre), 7 (si $f(1) = g(1) = 0$ alors $(\lambda f + \mu g)(1) = 0$), 9 (une combinaison linéaire de suites tendant vers $0$ tend vers $0$).
> - **Pas des sous-espaces** :
>   - 3, 5, 6 : le vecteur nul n'y est pas.
>   - 4 : $(2, -1)$ et $(-1, -1)$ y sont ($2 \times 1 = 2 \geqslant 0$ et $(-1) \times (-2) = 2 \geqslant 0$), mais pas leur somme $(1, -2)$, car $1 \times (-1) = -1 < 0$.
>   - 8 : $x \mapsto x$ est croissante, mais pas $(-1) \cdot (x \mapsto x)$.

> [!warning]- À surveiller
> - Au 4, l'ensemble est stable par multiplication par un réel ($x^2 + xy$ est multiplié par $\lambda^2 \geqslant 0$) : c'est la **somme** qui casse. Il faut parfois chercher un peu le contre-exemple.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exo7, chapitre 10, mini-exercices du § 4.*

1. Peut-on trouver $t \in \mathbb{R}$ tel que les vecteurs $(-2, \sqrt2, t)$ et $(-4\sqrt2, 4t, 2\sqrt2)$ soient colinéaires ?
2. Peut-on trouver $t \in \mathbb{R}$ tel que le vecteur $(1, 3t, t)$ soit une combinaison linéaire de $(1, 3, 2)$ et $(-1, 1, -1)$ ?

> [!success]- Corrigé
> 1. Le premier vecteur est non nul ; ils sont colinéaires si et seulement s'il existe $k$ tel que $(-4\sqrt2, 4t, 2\sqrt2) = k(-2, \sqrt2, t)$. La première coordonnée impose $k = 2\sqrt2$, puis $4t = 2\sqrt2 \times \sqrt2 = 4$ et $2\sqrt2 = 2\sqrt2\,t$ : les deux donnent $t = 1$. **Oui, pour $t = 1$ seulement.**
> 2. On cherche $a, b$ avec $a - b = 1$, $3a + b = 3t$, $2a - b = t$. La première et la troisième donnent $a = t - 1$ et $b = t - 2$ ; la deuxième devient $3(t - 1) + (t - 2) = 3t$, soit $t = 5$. **Oui, pour $t = 5$** : $(1, 15, 5) = 4(1, 3, 2) + 3(-1, 1, -1)$.

> [!warning]- À surveiller
> - Vérifie toujours la combinaison trouvée en refaisant le calcul : c'est 10 secondes et ça évite une erreur de signe.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Somme, somme directe**

### Exercice 5 ★★
*Exo7, chapitre 10, mini-exercices du § 5, n° 1.*

Trouver des sous-espaces vectoriels distincts $F$ et $G$ de $\mathbb{R}^3$ tels que :
1. $F + G = \mathbb{R}^3$ et $F \cap G \neq \{0\}$ ;
2. $F + G \neq \mathbb{R}^3$ et $F \cap G = \{0\}$ ;
3. $F + G = \mathbb{R}^3$ et $F \cap G = \{0\}$ ;
4. $F + G \neq \mathbb{R}^3$ et $F \cap G \neq \{0\}$.

> [!tip]- Indication
> Pense en droites et plans passant par l'origine, et fais un dessin.

> [!success]- Corrigé
> 1. Deux plans distincts : $F = \{z = 0\}$ et $G = \{x = 0\}$. Tout $(x, y, z) = (x, y, 0) + (0, 0, z)$ est dans $F + G$, et $F \cap G = \{(0, y, 0)\}$ est la droite $(Oy)$.
> 2. Deux droites distinctes : $F = \operatorname{Vect}(e_1)$, $G = \operatorname{Vect}(e_2)$. $F \cap G = \{0\}$, mais $F + G$ est le plan $z = 0$ ($e_3 \notin F + G$).
> 3. Un plan et une droite non contenue dedans : $F = \{z = 0\}$ et $G = \operatorname{Vect}(e_3)$. Alors $(x, y, z) = (x, y, 0) + (0, 0, z)$ et $F \cap G = \{0\}$ : $\mathbb{R}^3 = F \oplus G$.
> 4. Une droite contenue dans un plan : $F = \operatorname{Vect}(e_1)$ et $G = \{z = 0\}$. $F + G = G \neq \mathbb{R}^3$ et $F \cap G = F \neq \{0\}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7, chapitre 10, mini-exercices du § 5, n° 2 et 3.*

1. Soient $F = \{(x, y, z) \in \mathbb{R}^3 \mid x + y + z = 0\}$ et $G = \operatorname{Vect}\big((1, 1, 1)\big)$.
   1. Montrer que $F$ est un espace vectoriel. Trouver deux vecteurs $u, v$ tels que $F = \operatorname{Vect}(u, v)$.
   2. Calculer $F \cap G$ et montrer que $F + G = \mathbb{R}^3$. Que conclure ?
2. Soient $A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$, $C = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $D = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$.
   1. Quel est l'espace vectoriel $F$ engendré par $A$ et $B$ ? Même question pour $G$ engendré par $C$ et $D$.
   2. Calculer $F \cap G$. Montrer que $F + G = \mathcal{M}_2(\mathbb{R})$. Conclure.

> [!tip]- Indication
> 1.2. Pour écrire $(x, y, z) = s(1, 1, 1) + w$ avec $w \in F$, trouve le $s$ qui convient en imposant que $w$ vérifie l'équation de $F$.

> [!success]- Corrigé
> 1. 
>    1. $F$ est un sous-espace de $\mathbb{R}^3$ (équation sans second membre). $(x, y, z) \in F \iff x = -y - z \iff (x, y, z) = y(-1, 1, 0) + z(-1, 0, 1)$ : $F = \operatorname{Vect}(u, v)$ avec $u = (-1, 1, 0)$, $v = (-1, 0, 1)$.
>    2. $s(1, 1, 1) \in F \iff 3s = 0 \iff s = 0$ : $F \cap G = \{0\}$. Pour $(x, y, z) \in \mathbb{R}^3$, on pose $s = \frac{x + y + z}{3}$ ; alors $w = (x - s, y - s, z - s)$ vérifie $(x + y + z) - 3s = 0$, donc $w \in F$, et $(x, y, z) = s(1, 1, 1) + w$. Conclusion : $\mathbb{R}^3 = F \oplus G$.
> 2. 
>    1. $F = \{aA + bB\} = \left\{\begin{pmatrix} a & 0 \\ 0 & b \end{pmatrix}\right\}$ : les **matrices diagonales**. $G = \left\{\begin{pmatrix} 0 & c \\ d & 0 \end{pmatrix}\right\}$ : les matrices à **diagonale nulle**.
>    2. Une matrice à la fois diagonale et à diagonale nulle est nulle : $F \cap G = \{0\}$. Et $\begin{pmatrix} a & c \\ d & b \end{pmatrix} = (aA + bB) + (cC + dD)$ : $F + G = \mathcal{M}_2(\mathbb{R})$. Donc $\mathcal{M}_2(\mathbb{R}) = F \oplus G$.

> [!warning]- À surveiller
> - Pour une somme directe, **deux** choses à prouver : l'intersection nulle **et** la somme égale à tout l'espace. L'une sans l'autre ne suffit pas (voir l'exercice précédent).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 6-7 — Applications linéaires**

### Exercice 7 ★★
*Exo7, chapitre 10, mini-exercices des § 6 et 7, n° 1.*

1. Montrer que les applications suivantes $f_i : \mathbb{R}^2 \to \mathbb{R}^2$ sont linéaires, et les caractériser géométriquement (faire un dessin) : $f_1(x, y) = (-x, -y)$ ; $f_2(x, y) = (3x, 3y)$ ; $f_3(x, y) = (x, -y)$ ; $f_4(x, y) = (-x, y)$ ; $f_5(x, y) = \left(\frac{\sqrt3}{2}x - \frac12y,\ \frac12x + \frac{\sqrt3}{2}y\right)$.
2. Les applications suivantes sont-elles linéaires ?
   1. $\mathbb{R} \to \mathbb{R}$, $x \mapsto 3x - 2$.
   2. $\mathbb{R}^4 \to \mathbb{R}$, $(x, y, x', y') \mapsto x \cdot x' + y \cdot y'$.
   3. $\mathcal{C}^0(\mathbb{R}, \mathbb{R}) \to \mathbb{R}$, $f \mapsto f(1)$.
   4. $\mathcal{C}^1(\mathbb{R}, \mathbb{R}) \to \mathcal{C}^0(\mathbb{R}, \mathbb{R})$, $f \mapsto f' + f$.
   5. $\mathcal{C}^0([0, 1], \mathbb{R}) \to \mathbb{R}$, $f \mapsto \int_0^1 |f(t)| \,\mathrm{d}t$.
   6. $\mathcal{C}^0([0, 1], \mathbb{R}) \to \mathbb{R}$, $f \mapsto \max_{x \in [0, 1]} f(x)$.
   7. $\mathbb{R}_3[X] \to \mathbb{R}_3[X]$, $P(X) \mapsto P(X + 1) - P(0)$.

> [!success]- Corrigé
> 1. Chaque coordonnée de l'image est une combinaison linéaire de $x$ et $y$ : ce sont des applications $X \mapsto AX$ (chapitre 9), donc linéaires.
>    - $f_1$ : symétrie centrale de centre $O$ (rotation d'angle $\pi$).
>    - $f_2$ : homothétie de rapport $3$.
>    - $f_3$ : réflexion d'axe $(Ox)$ ; $f_4$ : réflexion d'axe $(Oy)$.
>    - $f_5$ : rotation d'angle $\frac\pi6$ ($\cos\frac\pi6 = \frac{\sqrt3}{2}$, $\sin\frac\pi6 = \frac12$).
> 2. 
>    1. **Non** : l'image de $0$ est $-2 \neq 0$.
>    2. **Non** : pour $u = (1, 0, 1, 0)$, l'image de $u$ est $1$, et celle de $2u$ est $4 \neq 2$.
>    3. **Oui** : $(\lambda f + \mu g)(1) = \lambda f(1) + \mu g(1)$.
>    4. **Oui** : $(\lambda f + \mu g)' + (\lambda f + \mu g) = \lambda(f' + f) + \mu(g' + g)$, par linéarité de la dérivation.
>    5. **Non** : pour $f = 1$, l'image de $f$ est $1$, et celle de $-f$ est aussi $1 \neq -1$.
>    6. **Non** : pour $f : x \mapsto x$, l'image de $f$ est $1$, et celle de $-f$ est $\max(-x) = 0 \neq -1$.
>    7. **Oui** : $(\lambda P + \mu Q)(X + 1) - (\lambda P + \mu Q)(0) = \lambda\big(P(X + 1) - P(0)\big) + \mu\big(Q(X + 1) - Q(0)\big)$, et le résultat est bien de degré $\leqslant 3$.

> [!warning]- À surveiller
> - Au 2.7, il faut aussi vérifier que l'application arrive bien dans l'espace annoncé ($\mathbb{R}_3[X]$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, chapitre 10, mini-exercices du § 7, n° 2.*

Soient $f, g : \mathcal{M}_n(\mathbb{R}) \to \mathcal{M}_n(\mathbb{R})$ définies par $f(A) = \frac{A + A^T}{2}$ et $g(A) = \frac{A - A^T}{2}$.
1. Montrer que $f$ et $g$ sont linéaires.
2. Montrer que $f(A)$ est symétrique, que $g(A)$ est antisymétrique, et que $A = f(A) + g(A)$.
3. En déduire que les matrices symétriques et les matrices antisymétriques sont en somme directe dans $\mathcal{M}_n(\mathbb{R})$. Caractériser géométriquement $f$ et $g$.

> [!success]- Corrigé
> 1. La transposition est linéaire : $(\lambda A + \mu B)^T = \lambda A^T + \mu B^T$. Donc $f(\lambda A + \mu B) = \lambda f(A) + \mu f(B)$, et de même pour $g$.
> 2. $f(A)^T = \frac{A^T + A}{2} = f(A)$ et $g(A)^T = \frac{A^T - A}{2} = -g(A)$. Et $f(A) + g(A) = \frac{2A}{2} = A$.
> 3. On note $\mathcal{S}_n$ et $\mathcal{A}_n$ ces deux ensembles (des sous-espaces de $\mathcal{M}_n(\mathbb{R})$). Le 2 donne $\mathcal{S}_n + \mathcal{A}_n = \mathcal{M}_n(\mathbb{R})$. Si $A \in \mathcal{S}_n \cap \mathcal{A}_n$, alors $A = A^T = -A$, donc $A = 0$. Ainsi $\mathcal{M}_n(\mathbb{R}) = \mathcal{S}_n \oplus \mathcal{A}_n$. $f$ est la **projection sur $\mathcal{S}_n$ parallèlement à $\mathcal{A}_n$**, et $g$ la projection sur $\mathcal{A}_n$ parallèlement à $\mathcal{S}_n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 8 — Noyau, image**

### Exercice 9 ★★
*Exo7, chapitre 10, mini-exercices du § 8, n° 1 et 3.*

1. Soit $f : \mathbb{R}^3 \to \mathbb{R}^3$ définie par $f(x, y, z) = (-x, y + z, 2z)$. Montrer que $f$ est linéaire. Calculer $\operatorname{Ker} f$ et $\operatorname{Im} f$. $f$ admet-elle un inverse ? Même question avec $f(x, y, z) = (x - y, x + y, y)$.
2. Soit $n \geqslant 2$ et $f : \mathbb{R}_n[X] \to \mathbb{R}_n[X]$ définie par $f(P) = P''$. Montrer que $f$ est linéaire. Calculer $\operatorname{Ker} f$ et $\operatorname{Im} f$. $f$ admet-elle un inverse ?

> [!tip]- Indication
> Pour l'image : $(X, Y, Z) \in \operatorname{Im} f$ si et seulement si le système $f(x, y, z) = (X, Y, Z)$ a une solution. Résous-le avec $X, Y, Z$ en paramètres.

> [!success]- Corrigé
> 1. 
>    - **Première application** : elle est linéaire (ses coordonnées sont des combinaisons linéaires de $x, y, z$). L'équation $f(x, y, z) = 0$ donne $z = 0$, puis $y = 0$ et $x = 0$ : $\operatorname{Ker} f = \{0\}$. Pour tout $(X, Y, Z)$, le système $-x = X$, $y + z = Y$, $2z = Z$ a la solution $(-X, Y - \frac Z2, \frac Z2)$ : $\operatorname{Im} f = \mathbb{R}^3$. Donc $f$ est bijective, et
>      $$f^{-1}(X, Y, Z) = \left(-X,\ Y - \frac Z2,\ \frac Z2\right).$$
>    - **Deuxième application** : $x - y = 0$, $x + y = 0$, $y = 0$ donne $x = y = 0$, $z$ quelconque : $\operatorname{Ker} f = \operatorname{Vect}(e_3) \neq \{0\}$, **pas injective**. Le système $x - y = X$, $x + y = Y$, $y = Z$ donne $y = Z$, $x = X + Z$, et il reste la condition $Y = X + 2Z$ : $\operatorname{Im} f$ est le plan d'équation $Y - X - 2Z = 0$, **pas surjective**. Pas d'inverse.
> 2. $(\lambda P + \mu Q)'' = \lambda P'' + \mu Q''$ : linéaire. $P'' = 0 \iff P = aX + b$ : $\operatorname{Ker} f = \mathbb{R}_1[X]$. Tout $Q \in \mathbb{R}_{n-2}[X]$ est la dérivée seconde d'une « double primitive » polynomiale, de degré $\leqslant n$ ; et inversement $\deg P'' \leqslant n - 2$ : $\operatorname{Im} f = \mathbb{R}_{n-2}[X]$. Pas d'inverse (ni injective, ni surjective).

> [!warning]- À surveiller
> - Le noyau se trouve en résolvant un système **sans** second membre ; l'image, en cherchant les seconds membres pour lesquels le système **a une solution** (conditions de compatibilité).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, chapitre 10, mini-exercices du § 8, n° 2.*

Soient $E$ un espace vectoriel et $F, G$ deux sous-espaces tels que $E = F \oplus G$. Chaque $u \in E$ se décompose de façon unique $u = v + w$ avec $v \in F$, $w \in G$. La **symétrie par rapport à $F$ parallèlement à $G$** est l'application $s : E \to E$ définie par $s(u) = v - w$.
1. Faire un dessin (dans $\mathbb{R}^2$, avec deux droites).
2. Montrer que $s$ est linéaire et que $s \circ s = \mathrm{id}_E$.
3. Calculer $\operatorname{Ker} s$ et $\operatorname{Im} s$. $s$ admet-elle un inverse ?

> [!tip]- Indication
> 2. Écris $u = v + w$ et $u' = v' + w'$, puis décompose $\lambda u + \mu u'$ : **l'unicité** de la décomposition fait tout le travail.

> [!success]- Corrigé
> 1. Dessin : deux droites $F$ et $G$ sécantes en $O$ ; on décompose $u$ le long de $F$ et de $G$ (parallélogramme), on garde la composante $v$ sur $F$ et on retourne la composante $w$ sur $G$.
> 2. Avec $u = v + w$ et $u' = v' + w'$ : $\lambda u + \mu u' = (\lambda v + \mu v') + (\lambda w + \mu w')$, avec $\lambda v + \mu v' \in F$ et $\lambda w + \mu w' \in G$. Par unicité, c'est **la** décomposition de $\lambda u + \mu u'$, donc $s(\lambda u + \mu u') = (\lambda v + \mu v') - (\lambda w + \mu w') = \lambda s(u) + \mu s(u')$. Ensuite $s(u) = v + (-w)$ avec $v \in F$ et $-w \in G$, donc $s(s(u)) = v - (-w) = u$.
> 3. Comme $s \circ s = \mathrm{id}_E$, $s$ est bijective et $s^{-1} = s$. Donc $\operatorname{Ker} s = \{0\}$ et $\operatorname{Im} s = E$. *(Directement : $s(u) = 0 \Rightarrow v = w \in F \cap G = \{0\} \Rightarrow u = 0$.)*

> [!warning]- À surveiller
> - $F$ est l'ensemble des vecteurs fixes ($s(u) = u \iff w = 0$) et $G$ celui des vecteurs changés en leur opposé. À retenir pour l'exercice sur les projecteurs (partie 2).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*Les exercices de la fiche Exo7 « Espaces vectoriels » (fic00017) et la suite de la fiche « Applications linéaires » (fic00018), puis deux exercices classiques rédigés pour toi. Les exercices de ces fiches qui utilisent les familles libres, les bases ou la dimension sont gardés pour le TD 11.*

### Exercice 11 ★
*Exo7, fiche « Espaces vectoriels », exercices 2 et 4.*

1. Déterminer lesquels des ensembles suivants sont des sous-espaces vectoriels de $\mathbb{R}^3$ :
   - $E_1 = \{(x, y, z) \in \mathbb{R}^3 \mid 3x - 7y = z\}$ ;
   - $E_2 = \{(x, y, z) \in \mathbb{R}^3 \mid x^2 - z^2 = 0\}$ ;
   - $E_3 = \{(x, y, z) \in \mathbb{R}^3 \mid x + y - z = x + y + z = 0\}$ ;
   - $E_4 = \{(x, y, z) \in \mathbb{R}^3 \mid z(x^2 + y^2) = 0\}$.
2. Même question pour les ensembles suivants ($a$ et $\alpha$ sont des réels fixés) :
   - $F_1 = \{(x, y, z) \in \mathbb{R}^3 \mid x + y + a = 0 \text{ et } x + 3az = 0\}$ ;
   - $F_2 = \{f \in \mathcal{F}(\mathbb{R}, \mathbb{R}) \mid f(1) = 0\}$ ;
   - $F_3 = \{f \in \mathcal{F}(\mathbb{R}, \mathbb{R}) \mid f(0) = 1\}$ ;
   - $F_4 = \{(x, y) \in \mathbb{R}^2 \mid x + \alpha y + 1 \geqslant 0\}$.

> [!tip]- Indication
> Deux sont des sous-espaces dans la question 1 ; pour $F_1$, la réponse dépend de $a$.

> [!success]- Corrigé
> 1. 
>    - $E_1$ : **oui**. $(0, 0, 0) \in E_1$ ; si $3x - 7y = z$ et $3x' - 7y' = z'$, alors $3(\lambda x + \mu x') - 7(\lambda y + \mu y') = \lambda z + \mu z'$.
>    - $E_2$ : **non**. $x^2 = z^2 \iff x = \pm z$ ; $(1, 0, 1)$ et $(1, 0, -1)$ sont dans $E_2$, mais pas leur somme $(2, 0, 0)$.
>    - $E_3$ : **oui**, même vérification avec deux équations sans second membre (c'est l'intersection de deux plans).
>    - $E_4$ : **non**. $(1, 0, 0)$ et $(0, 0, 1)$ sont dans $E_4$, mais pas leur somme $(1, 0, 1)$ ($1 \times 1 \neq 0$).
> 2. 
>    - $F_1$ : si $a \neq 0$, $(0, 0, 0) \notin F_1$ (car $0 + 0 + a \neq 0$) : **non**. Si $a = 0$, $F_1 = \{x + y = 0\} \cap \{x = 0\}$ est une intersection de sous-espaces : **oui**.
>    - $F_2$ : **oui** (déjà vu dans la partie 1).
>    - $F_3$ : **non**, la fonction nulle n'y est pas.
>    - $F_4$ : **non**. $(2, 0) \in F_4$ ($2 + 1 \geqslant 0$) mais $-(2, 0) = (-2, 0) \notin F_4$ ($-2 + 1 < 0$), quel que soit $\alpha$.

> [!warning]- À surveiller
> - Un ensemble défini par des équations linéaires **sans second membre** est toujours un sous-espace. Un second membre non nul, un carré, un produit ou une inégalité : méfiance, cherche un contre-exemple.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Espaces vectoriels », exercices 6 et 7.*

1. Soient $v_1 = (2, 1, 4)$, $v_2 = (1, -1, 2)$ et $v_3 = (3, 3, 6)$. Trouver trois réels non tous nuls $\alpha, \beta, \gamma$ tels que $\alpha v_1 + \beta v_2 + \gamma v_3 = 0$.
2. On considère les plans $P_1 = \{(x, y, z) \in \mathbb{R}^3 \mid x - y + z = 0\}$ et $P_2 = \{(x, y, z) \in \mathbb{R}^3 \mid x - y = 0\}$. Trouver un vecteur directeur de la droite $D = P_1 \cap P_2$, ainsi qu'une équation paramétrée.
3. Soient dans $\mathbb{R}^4$ les vecteurs $v_1 = (1, 2, 3, 4)$ et $v_2 = (1, -2, 3, -4)$. Peut-on déterminer $x$ et $y$ pour que $(x, 1, y, 1) \in \operatorname{Vect}(v_1, v_2)$ ? Et pour que $(x, 1, 1, y) \in \operatorname{Vect}(v_1, v_2)$ ?

> [!tip]- Indication
> 3. Écris $(x, 1, y, 1) = \lambda v_1 + \mu v_2$ coordonnée par coordonnée : les deuxième et quatrième coordonnées ne font intervenir que $\lambda - \mu$.

> [!success]- Corrigé
> 1. Le système $2\alpha + \beta + 3\gamma = 0$, $\alpha - \beta + 3\gamma = 0$, $4\alpha + 2\beta + 6\gamma = 0$ (la troisième équation est le double de la première) a pour solutions $(\alpha, \beta, \gamma) = (-2t, t, t)$, $t \in \mathbb{R}$. Pour $t = 1$ : $-2v_1 + v_2 + v_3 = 0$. Vérification : $(-4 + 1 + 3, -2 - 1 + 3, -8 + 2 + 6) = (0, 0, 0)$.
> 2. $(x, y, z) \in D \iff x - y + z = 0$ et $x - y = 0 \iff z = 0$ et $x = y$. Donc $D = \{(t, t, 0) \mid t \in \mathbb{R}\} = \operatorname{Vect}\big((1, 1, 0)\big)$, de vecteur directeur $(1, 1, 0)$.
> 3. $\lambda v_1 + \mu v_2 = (\lambda + \mu, 2(\lambda - \mu), 3(\lambda + \mu), 4(\lambda - \mu))$.
>    - Pour $(x, 1, y, 1)$ : il faudrait $2(\lambda - \mu) = 1$ et $4(\lambda - \mu) = 1$, soit $\lambda - \mu = \frac12$ et $\lambda - \mu = \frac14$ : **impossible**, quels que soient $x$ et $y$.
>    - Pour $(x, 1, 1, y)$ : $2(\lambda - \mu) = 1$ et $3(\lambda + \mu) = 1$ donnent $\lambda = \frac{5}{12}$, $\mu = -\frac{1}{12}$, puis $x = \lambda + \mu = \frac13$ et $y = 4(\lambda - \mu) = 2$. **Une seule possibilité** : $\left(\frac13, 1, 1, 2\right)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Espaces vectoriels », exercice 8.*

Soit $E$ le sous-espace vectoriel de $\mathbb{R}^3$ engendré par $v_1 = (2, 3, -1)$ et $v_2 = (1, -1, -2)$, et $F$ celui engendré par $w_1 = (3, 7, 0)$ et $w_2 = (5, 0, -7)$. Montrer que $E = F$.

> [!tip]- Indication
> Double inclusion. Pour $E \subset F$, il suffit que $v_1 \in F$ et $v_2 \in F$ (rappel sur $\operatorname{Vect}$).

> [!success]- Corrigé
> - **$E \subset F$** : on cherche $v_1 = \lambda w_1 + \mu w_2$ ; la troisième coordonnée donne $-7\mu = -1$, soit $\mu = \frac17$, puis la deuxième $7\lambda = 3$, soit $\lambda = \frac37$, et la première se vérifie : $\frac{9}{7} + \frac{5}{7} = 2$. Donc $7v_1 = 3w_1 + w_2$. De même $7v_2 = -w_1 + 2w_2$. Ainsi $v_1, v_2 \in F$, et comme $F$ est un sous-espace, $E = \operatorname{Vect}(v_1, v_2) \subset F$.
> - **$F \subset E$** : $w_1 = 2v_1 - v_2$ et $w_2 = v_1 + 3v_2$ (vérifier !), donc $w_1, w_2 \in E$ et $F \subset E$.
>
> Conclusion : $E = F$.

> [!warning]- À surveiller
> - Ne pas oublier la **deuxième** inclusion : $E \subset F$ seule ne prouve pas l'égalité (sans argument de dimension, vu au TD 11).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★★
*Exo7, fiche « Espaces vectoriels », exercice 5.*

Soit $E$ un espace vectoriel.
1. Soient $F$ et $G$ deux sous-espaces de $E$. Montrer que $F \cup G$ est un sous-espace vectoriel de $E$ si et seulement si $F \subset G$ ou $G \subset F$.
2. Soit $H$ un troisième sous-espace de $E$. Prouver que $G \subset F \Longrightarrow F \cap (G + H) = G + (F \cap H)$.

> [!tip]- Indication
> 1. Pour le sens $\Rightarrow$ : par l'absurde, prends $x \in F \setminus G$ et $y \in G \setminus F$, et regarde $x + y$.
> 2. Double inclusion, en revenant aux vecteurs : $x = a + b$ avec $a \in G$, $b \in H$.

> [!success]- Corrigé
> 1. ($\Leftarrow$) Si $F \subset G$, $F \cup G = G$ est un sous-espace ; de même si $G \subset F$.
>    ($\Rightarrow$) Supposons $F \cup G$ sous-espace, et par l'absurde $F \not\subset G$ et $G \not\subset F$ : il existe $x \in F \setminus G$ et $y \in G \setminus F$. Alors $x + y \in F \cup G$. Si $x + y \in F$, alors $y = (x + y) - x \in F$ : absurde. Si $x + y \in G$, alors $x = (x + y) - y \in G$ : absurde. Donc $F \subset G$ ou $G \subset F$.
> 2. Supposons $G \subset F$.
>    - ($\supset$) Soit $x = a + b$ avec $a \in G$, $b \in F \cap H$. Comme $a \in G \subset F$ et $b \in F$, $x \in F$ ; comme $a \in G$ et $b \in H$, $x \in G + H$. Donc $x \in F \cap (G + H)$.
>    - ($\subset$) Soit $x \in F \cap (G + H)$ : $x = a + b$ avec $a \in G$, $b \in H$. Alors $b = x - a$ avec $x \in F$ et $a \in G \subset F$, donc $b \in F$, et $b \in F \cap H$. Ainsi $x = a + b \in G + (F \cap H)$.

> [!warning]- À surveiller
> - Le 1 est un grand classique de l'oral : « la réunion de deux sous-espaces n'est un sous-espace que si l'un contient l'autre ». C'est pour cela qu'on introduit $F + G$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Espaces vectoriels », exercices 10 et 11.*

1. *(Par des considérations géométriques.)* Deux droites vectorielles de $\mathbb{R}^3$ sont-elles supplémentaires ? Deux plans vectoriels de $\mathbb{R}^3$ ? À quelle condition un plan vectoriel $P$ et une droite vectorielle $D = \operatorname{Vect}(u)$ de $\mathbb{R}^3$ sont-ils supplémentaires ?
2. On considère dans $\mathbb{R}^4$ les vecteurs $v_1 = (1, 0, 0, 1)$, $v_2 = (0, 0, 1, 0)$, $v_3 = (0, 1, 0, 0)$, $v_4 = (0, 0, 0, 1)$, $v_5 = (0, 1, 0, 1)$. Les sous-espaces suivants sont-ils supplémentaires dans $\mathbb{R}^4$ ?
   1. $\operatorname{Vect}(v_1, v_2)$ et $\operatorname{Vect}(v_3)$.
   2. $\operatorname{Vect}(v_1, v_2)$ et $\operatorname{Vect}(v_4, v_5)$.
   3. $\operatorname{Vect}(v_1, v_3, v_4)$ et $\operatorname{Vect}(v_2, v_5)$.
   4. $\operatorname{Vect}(v_1, v_4)$ et $\operatorname{Vect}(v_3, v_5)$.

> [!tip]- Indication
> 1. Pour le plan et la droite : il faut et il suffit que $u \notin P$. Écris $P$ sous la forme $ax + by + cz = 0$.
> 2. Réponses : non, oui, non, non. Pour les « non », trouve un vecteur non nul dans l'intersection, ou un vecteur hors de la somme.

> [!success]- Corrigé
> 1. 
>    - **Deux droites : jamais.** Leur somme $\operatorname{Vect}(u, v)$ est au mieux un plan, pas tout $\mathbb{R}^3$.
>    - **Deux plans : jamais.** Leur intersection est l'ensemble des solutions d'un système de 2 équations homogènes à 3 inconnues, qui a toujours une solution non nulle (au moins une inconnue libre) : $P \cap P' \neq \{0\}$.
>    - **Un plan et une droite : si et seulement si $u \notin P$.** Si $u \in P$, alors $D \subset P$ et $D + P = P \neq \mathbb{R}^3$. Si $u \notin P$ : d'abord $\lambda u \in P$ avec $\lambda \neq 0$ donnerait $u \in P$, donc $D \cap P = \{0\}$. Ensuite, avec $P : \varphi(X) = ax + by + cz = 0$ et $\varphi(u) \neq 0$, tout $X$ s'écrit $X = \frac{\varphi(X)}{\varphi(u)}u + \left(X - \frac{\varphi(X)}{\varphi(u)}u\right)$, et le second vecteur est dans $P$ ($\varphi$ est linéaire, et son image est $\varphi(X) - \varphi(X) = 0$). Donc $\mathbb{R}^3 = D \oplus P$.
> 2. 
>    1. **Non** : $\operatorname{Vect}(v_1, v_2) + \operatorname{Vect}(v_3) = \operatorname{Vect}(v_1, v_2, v_3)$, et $e_4 = (0, 0, 0, 1)$ n'y est pas : $\alpha v_1 + \beta v_2 + \gamma v_3 = (\alpha, \gamma, \beta, \alpha) = (0, 0, 0, 1)$ impose $\alpha = 0$ et $\alpha = 1$.
>    2. **Oui**. Intersection : $\alpha v_1 + \beta v_2 = \gamma v_4 + \delta v_5$ s'écrit $(\alpha, 0, \beta, \alpha) = (0, \delta, 0, \gamma + \delta)$, d'où $\alpha = \beta = \delta = 0$ puis $\gamma = 0$. Somme : $(x, y, z, t) = xv_1 + zv_2 + (t - x - y)v_4 + yv_5$.
>    3. **Non** : $v_5 = v_3 + v_4$ est un vecteur non nul des deux sous-espaces.
>    4. **Non** : $v_4 = v_5 - v_3$ est un vecteur non nul des deux sous-espaces.

> [!warning]- À surveiller
> - Ici « droite » et « plan » sont **vectoriels** : ils passent tous par l'origine. Deux plans vectoriels ne sont donc jamais « parallèles disjoints ».
> - Le « au mieux un plan » du 1 deviendra une preuve complète avec la dimension (TD 11).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*D'après Exo7, fiche « Espaces vectoriels », exercice 12 (questions 1, 2 et 5 ; les autres utilisent la dimension).*

Soient $v_1 = (0, 1, -2, 1)$, $v_2 = (1, 0, 2, -1)$, $v_3 = (3, 2, 2, -1)$, $v_4 = (0, 0, 1, 0)$ et $v_5 = (0, 0, 0, 1)$ des vecteurs de $\mathbb{R}^4$. Les propositions suivantes sont-elles vraies ou fausses ? Justifier.
1. $\operatorname{Vect}(v_1, v_2, v_3) = \operatorname{Vect}\big((1, 1, 0, 0), (-1, 1, -4, 2)\big)$.
2. $(1, 1, 0, 0) \in \operatorname{Vect}(v_1, v_2) \cap \operatorname{Vect}(v_2, v_3, v_4)$.
3. $\operatorname{Vect}(v_4, v_5)$ est un supplémentaire de $\operatorname{Vect}(v_1, v_2, v_3)$ dans $\mathbb{R}^4$.

> [!tip]- Indication
> Commence par trouver une relation entre $v_1$, $v_2$ et $v_3$ : elle simplifie tout.

> [!success]- Corrigé
> On remarque que $v_3 = 2v_1 + 3v_2$. Donc $\operatorname{Vect}(v_1, v_2, v_3) = \operatorname{Vect}(v_1, v_2)$, et aussi $v_1 = \frac12(v_3 - 3v_2)$, donc $\operatorname{Vect}(v_1, v_2) = \operatorname{Vect}(v_2, v_3)$.
> 1. **Vrai**. $(1, 1, 0, 0) = v_1 + v_2$ et $(-1, 1, -4, 2) = v_1 - v_2$ sont dans $\operatorname{Vect}(v_1, v_2)$ ; inversement $v_1 = \frac12\big((1, 1, 0, 0) + (-1, 1, -4, 2)\big)$ et $v_2 = \frac12\big((1, 1, 0, 0) - (-1, 1, -4, 2)\big)$. Double inclusion.
> 2. **Vrai**. $(1, 1, 0, 0) = v_1 + v_2 \in \operatorname{Vect}(v_1, v_2) = \operatorname{Vect}(v_2, v_3) \subset \operatorname{Vect}(v_2, v_3, v_4)$.
> 3. **Vrai**. Intersection : $av_1 + bv_2 = cv_4 + dv_5$ s'écrit $(b, a, -2a + 2b, a - b) = (0, 0, c, d)$, d'où $a = b = 0$ puis $c = d = 0$. Somme : $(x, y, z, t) = yv_1 + xv_2 + (z + 2y - 2x)v_4 + (t - y + x)v_5$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Espaces vectoriels », exercices 13 et 14.*

1. Soit $E = \mathcal{D}(\mathbb{R}, \mathbb{R})$ l'espace des fonctions dérivables et $F = \{f \in E \mid f(0) = f'(0) = 0\}$. Montrer que $F$ est un sous-espace vectoriel de $E$ et déterminer un supplémentaire de $F$ dans $E$.
2. Soit $E$ l'espace des suites réelles convergentes. Montrer que l'ensemble des suites constantes et l'ensemble des suites convergeant vers $0$ sont des sous-espaces supplémentaires dans $E$.

> [!tip]- Indication
> 1. Essaie $G = \{x \mapsto ax + b \mid (a, b) \in \mathbb{R}^2\}$, et pour $h \in E$ regarde $h(x) - h(0) - h'(0)x$.
> 2. Pour une suite $(u_n)$ de limite $\ell$, regarde $(u_n - \ell)$.

> [!success]- Corrigé
> 1. $F$ contient la fonction nulle, et si $f, g \in F$ alors $(\lambda f + \mu g)(0) = 0$ et $(\lambda f + \mu g)'(0) = \lambda f'(0) + \mu g'(0) = 0$ : sous-espace. Soit $G = \{x \mapsto ax + b\}$, un sous-espace de $E$ ($= \operatorname{Vect}(x \mapsto x, x \mapsto 1)$).
>    - $F \cap G = \{0\}$ : si $f(x) = ax + b$ est dans $F$, alors $f(0) = b = 0$ et $f'(0) = a = 0$.
>    - $F + G = E$ : pour $h \in E$, on pose $g(x) = h(0) + h'(0)x \in G$ et $f = h - g$. Alors $f(0) = h(0) - h(0) = 0$ et $f'(0) = h'(0) - h'(0) = 0$, donc $f \in F$, et $h = f + g$.
>
>    Donc $E = F \oplus G$.
> 2. Soient $C$ l'ensemble des suites constantes et $Z$ celui des suites de limite $0$ (deux sous-espaces de $E$). Une suite constante qui tend vers $0$ est nulle : $C \cap Z = \{0\}$. Pour $(u_n) \in E$ de limite $\ell$ : $u_n = \ell + (u_n - \ell)$, où $(\ell)$ est constante et $(u_n - \ell)$ tend vers $0$. Donc $E = C \oplus Z$.

> [!warning]- À surveiller
> - La méthode pour trouver la décomposition : **analyse** (si $h = f + g$, que valent forcément $g$ et $f$ ?) puis **synthèse** (on vérifie que ces candidats conviennent). L'analyse donne aussi l'unicité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Applications linéaires », exercice 10.*

Soit $E$ l'espace vectoriel des fonctions de $\mathbb{R}$ dans $\mathbb{R}$, $P$ le sous-espace des fonctions paires et $I$ le sous-espace des fonctions impaires.
1. Montrer que $E = P \oplus I$.
2. Donner l'expression du projecteur $\pi$ sur $P$ parallèlement à $I$. Vérifier que $\pi \circ \pi = \pi$ et que $\operatorname{Ker} \pi = I$.

> [!tip]- Indication
> Pour une fonction $f$, on peut écrire $f(x) = \frac{f(x) + f(-x)}{2} + \frac{f(x) - f(-x)}{2}$.

> [!success]- Corrigé
> 1. Si $f$ est paire et impaire, $f(x) = f(-x) = -f(x)$, donc $f(x) = 0$ pour tout $x$ : $P \cap I = \{0\}$. Pour $f \in E$, la fonction $g : x \mapsto \frac{f(x) + f(-x)}{2}$ est paire ($g(-x) = g(x)$), la fonction $h : x \mapsto \frac{f(x) - f(-x)}{2}$ est impaire, et $f = g + h$. Donc $E = P \oplus I$.
> 2. $\pi(f)$ est la composante paire de $f$ : $\pi(f) : x \mapsto \frac{f(x) + f(-x)}{2}$.
>    - Si $g$ est paire, $\pi(g) = g$ ; or $\pi(f)$ est paire, donc $\pi(\pi(f)) = \pi(f)$.
>    - $\pi(f) = 0 \iff f(x) + f(-x) = 0$ pour tout $x$ $\iff f$ est impaire : $\operatorname{Ker} \pi = I$.

> [!warning]- À surveiller
> - C'est l'exemple 19 du livre (à relire) : $\operatorname{ch}$ et $\operatorname{sh}$ sont les parties paire et impaire de $\exp$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★★
*Exo7, fiche « Applications linéaires », exercice 5, puis exercice classique (rédigé pour toi).*

Soient $E$ un espace vectoriel et $f, g$ deux endomorphismes de $E$.
1. On suppose $f \circ g = g \circ f$. Montrer que $\operatorname{Ker} f$ et $\operatorname{Im} f$ sont stables par $g$, c'est-à-dire $g(\operatorname{Ker} f) \subset \operatorname{Ker} f$ et $g(\operatorname{Im} f) \subset \operatorname{Im} f$.
2. Montrer que $\operatorname{Ker} f \subset \operatorname{Ker}(f \circ f)$ et $\operatorname{Im}(f \circ f) \subset \operatorname{Im} f$.
3. Montrer que $f \circ f = 0 \iff \operatorname{Im} f \subset \operatorname{Ker} f$.
4. Montrer que $\operatorname{Ker} f = \operatorname{Ker}(f \circ f) \iff \operatorname{Ker} f \cap \operatorname{Im} f = \{0\}$.

> [!tip]- Indication
> 4. ($\Rightarrow$) Si $x = f(y)$ et $f(x) = 0$, que dire de $y$ ? ($\Leftarrow$) Si $f(f(x)) = 0$, où se trouve $f(x)$ ?

> [!success]- Corrigé
> 1. Soit $x \in \operatorname{Ker} f$ : $f(g(x)) = g(f(x)) = g(0) = 0$, donc $g(x) \in \operatorname{Ker} f$. Soit $y = f(x) \in \operatorname{Im} f$ : $g(y) = g(f(x)) = f(g(x)) \in \operatorname{Im} f$.
> 2. Si $f(x) = 0$, alors $f(f(x)) = f(0) = 0$. Si $y = f(f(x))$, alors $y = f(z)$ avec $z = f(x)$.
> 3. ($\Rightarrow$) Si $y = f(x)$, $f(y) = f(f(x)) = 0$. ($\Leftarrow$) Pour tout $x$, $f(x) \in \operatorname{Im} f \subset \operatorname{Ker} f$, donc $f(f(x)) = 0$.
> 4. ($\Rightarrow$) Soit $x \in \operatorname{Ker} f \cap \operatorname{Im} f$ : $x = f(y)$ et $f(x) = 0$, donc $f(f(y)) = 0$, $y \in \operatorname{Ker}(f \circ f) = \operatorname{Ker} f$, et $x = f(y) = 0$. ($\Leftarrow$) L'inclusion $\subset$ est le 2. Soit $x \in \operatorname{Ker}(f \circ f)$ : $f(x) \in \operatorname{Im} f$ et $f(f(x)) = 0$, donc $f(x) \in \operatorname{Ker} f \cap \operatorname{Im} f = \{0\}$, et $x \in \operatorname{Ker} f$.

> [!warning]- À surveiller
> - Pour montrer qu'un vecteur est dans une image, il faut **exhiber un antécédent** ; pour un noyau, **calculer son image**. Écris toujours « soit $y \in \operatorname{Im} f$, il existe $x$ tel que $y = f(x)$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★★
*Exercice classique (rédigé pour toi) : les projecteurs.*

Soit $E$ un espace vectoriel. Un **projecteur** est un endomorphisme $p$ de $E$ tel que $p \circ p = p$.
1. Soit $p$ un projecteur. Montrer que $\operatorname{Im} p = \{x \in E \mid p(x) = x\}$.
2. En déduire que $E = \operatorname{Ker} p \oplus \operatorname{Im} p$, et que $p$ est la projection sur $\operatorname{Im} p$ parallèlement à $\operatorname{Ker} p$.
3. Montrer que $q = \mathrm{id}_E - p$ est aussi un projecteur, et que $\operatorname{Im} q = \operatorname{Ker} p$ et $\operatorname{Ker} q = \operatorname{Im} p$.
4. Exemple : soit $p : \mathbb{R}^2 \to \mathbb{R}^2$, $p(x, y) = (x - y, 0)$. Vérifier que $p$ est un projecteur, déterminer $\operatorname{Ker} p$ et $\operatorname{Im} p$, et décrire $p$ géométriquement.

> [!tip]- Indication
> 2. Écris $x = (x - p(x)) + p(x)$.

> [!success]- Corrigé
> 1. Si $p(x) = x$, alors $x \in \operatorname{Im} p$. Inversement, si $y = p(x)$, alors $p(y) = p(p(x)) = p(x) = y$.
> 2. **Intersection** : si $x \in \operatorname{Ker} p \cap \operatorname{Im} p$, alors $x = p(x) = 0$ (par le 1). **Somme** : $x = (x - p(x)) + p(x)$, avec $p(x) \in \operatorname{Im} p$ et $p(x - p(x)) = p(x) - p(p(x)) = 0$, donc $x - p(x) \in \operatorname{Ker} p$. Ainsi $E = \operatorname{Ker} p \oplus \operatorname{Im} p$, et dans cette décomposition $x = w + v$ (avec $w \in \operatorname{Ker} p$ et $v = p(x) \in \operatorname{Im} p$), on a bien $p(x) = v$ : c'est la projection sur $\operatorname{Im} p$ parallèlement à $\operatorname{Ker} p$.
> 3. $q \circ q = \mathrm{id} - 2p + p \circ p = \mathrm{id} - p = q$. $q(x) = 0 \iff p(x) = x \iff x \in \operatorname{Im} p$ : $\operatorname{Ker} q = \operatorname{Im} p$. Par le 1 appliqué à $q$ : $\operatorname{Im} q = \{x \mid q(x) = x\} = \{x \mid p(x) = 0\} = \operatorname{Ker} p$.
> 4. $p(p(x, y)) = p(x - y, 0) = (x - y, 0) = p(x, y)$ : projecteur. $\operatorname{Ker} p = \{x = y\} = \operatorname{Vect}\big((1, 1)\big)$ et $\operatorname{Im} p = \operatorname{Vect}\big((1, 0)\big)$ (l'axe $(Ox)$). $p$ est la projection sur l'axe $(Ox)$ **parallèlement à la droite $y = x$** : on fait glisser le point le long de la direction $(1, 1)$ jusqu'à l'axe. Ce n'est pas une projection orthogonale.

> [!warning]- À surveiller
> - Résultat à connaître pour le concours : **$p \circ p = p$ caractérise les projections**, et de même $s \circ s = \mathrm{id}$ caractérise les symétries (avec $E = \operatorname{Ker}(s - \mathrm{id}) \oplus \operatorname{Ker}(s + \mathrm{id})$, en écrivant $x = \frac{x + s(x)}{2} + \frac{x - s(x)}{2}$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

**CAPES 2021, épreuve 2, problème 1 : suites récurrentes d'ordre 3.** Sujet complet : [[20 - Annales PDF/2021 - Épreuve 2.pdf|2021, épreuve 2]], pages 1-3. Tout le problème tient avec ce chapitre et celui des matrices, sauf la question XIV.3 (dimension, gardée pour le TD 11) et les questions I, XI et XII (tableur, algorithme), laissées de côté.

Soit $a$ un nombre réel. On étudie les suites réelles $u = (u_n)_{n \in \mathbb{N}}$ vérifiant la relation
$$\forall n \in \mathbb{N}, \quad u_{n+3} = (a + 3)u_{n+2} - (3a + 2)u_{n+1} + 2au_n. \qquad (1)$$
On note $E_a$ l'ensemble des suites vérifiant (1). Pour $u \in E_a$ et $n \in \mathbb{N}$, on note $U_n = \begin{pmatrix} u_{n+2} \\ u_{n+1} \\ u_n \end{pmatrix}$.

### Exercice 21 ★★ (annale 2021, parties A et B)
1. *(II)* Démontrer que, pour tout réel $a$, les suites constantes appartiennent à $E_a$.
2. *(Partie B : $a = 0$.)* On cherche l'ensemble $E_0$ des suites vérifiant $u_{n+3} = 3u_{n+2} - 2u_{n+1}$ pour tout $n \in \mathbb{N}$. *(III)* Soit $u \in E_0$, et soit $e$ la suite définie par $e_0 = 1$ et $e_n = 0$ pour $n \geqslant 1$.
   - (2.1) Vérifier que $e \in E_0$.
   - (2.2) Soit $\lambda \in \mathbb{R}$ ; on pose $v_n = u_n - \lambda e_n$. Démontrer qu'il existe un réel $\lambda$ tel que $v_2 = 3v_1 - 2v_0$, et que pour cette valeur de $\lambda$ on a $v_{n+2} = 3v_{n+1} - 2v_n$ pour tout $n \in \mathbb{N}$.
   - (2.3) Démontrer qu'il existe deux réels $\alpha$ et $\beta$ tels que $v_0 = \alpha + \beta$ et $v_1 = \alpha + 2\beta$.
   - (2.4) Démontrer que pour tout $n \in \mathbb{N}$, $v_n = \alpha + \beta 2^n$.
   - (2.5) Démontrer que la suite $u$ est combinaison linéaire des suites $(e_n)$, $(2^n)$ et $(1)$ (la suite constante égale à $1$).
3. *(IV)* Réciproquement, démontrer que toute suite de cette forme appartient à $E_0$.
4. *(V)* Déterminer l'ensemble $E_0$. Comment s'appelle le raisonnement mobilisé dans les questions III et IV ?

> [!tip]- Indication
> 2.2. Pour $n \geqslant 1$, $v_n = u_n$ : la relation de $E_0$ écrite au rang $n - 1$ donne (3) pour $n \geqslant 1$. Le choix de $\lambda$ sert seulement au rang $n = 0$.
> 2.4. Récurrence **double** : on suppose la formule vraie aux rangs $n$ et $n + 1$.

> [!success]- Corrigé
> 1. Pour $u_n = c$ : $(a + 3)c - (3a + 2)c + 2ac = (a + 3 - 3a - 2 + 2a)c = c$.
> 2. 
>    1. Pour tout $n \in \mathbb{N}$, $n + 1 \geqslant 1$, donc $e_{n+3} = 0$ et $3e_{n+2} - 2e_{n+1} = 0$.
>    2. $v_0 = u_0 - \lambda$, $v_1 = u_1$, $v_2 = u_2$. La condition $u_2 = 3u_1 - 2(u_0 - \lambda)$ donne $\lambda = \frac{u_2 - 3u_1 + 2u_0}{2}$. Pour ce $\lambda$, la relation est vraie au rang $0$. Pour $n \geqslant 1$ : $v_{n+2} = u_{n+2}$, $v_{n+1} = u_{n+1}$, $v_n = u_n$, et la relation (2) au rang $n - 1$ donne $u_{n+2} = 3u_{n+1} - 2u_n$.
>    3. Le système $\alpha + \beta = v_0$, $\alpha + 2\beta = v_1$ a pour solution $\beta = v_1 - v_0$, $\alpha = 2v_0 - v_1$.
>    4. Vrai aux rangs $0$ et $1$. Si c'est vrai aux rangs $n$ et $n + 1$ : $v_{n+2} = 3(\alpha + 2^{n+1}\beta) - 2(\alpha + 2^n\beta) = \alpha + (6 - 2)2^n\beta = \alpha + 2^{n+2}\beta$.
>    5. $u_n = v_n + \lambda e_n = \alpha \cdot 1 + \beta 2^n + \lambda e_n$ pour tout $n$ : $u = \alpha(1) + \beta(2^n) + \lambda(e_n)$.
> 3. $(1) \in E_0$ (question 1), $e \in E_0$ (question 2.1), et $(2^n) \in E_0$ car $2^{n+3} = 8 \cdot 2^n = 3 \cdot 4 \cdot 2^n - 2 \cdot 2 \cdot 2^n$. Or $E_0$ est un sous-espace vectoriel de $\mathbb{R}^{\mathbb{N}}$ (la relation est linéaire, voir la partie D) : il contient donc toutes les combinaisons linéaires de ces trois suites.
> 4. $E_0 = \operatorname{Vect}\big((e_n), (2^n), (1)\big)$. Raisonnement par **analyse-synthèse** : III (analyse) montre que toute solution est de cette forme, IV (synthèse) que ces suites sont bien solutions.

> [!warning]- À surveiller
> - La suite $e$ est « bizarre » (elle ne vaut $1$ qu'au rang $0$) mais elle est bien solution : la relation (1) ne contraint jamais $u_0$ seul.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★★ (annale 2021, partie C)
On étudie le cas $a = 3$ : $E_3$ est l'ensemble des suites vérifiant $u_{n+3} = 6u_{n+2} - 11u_{n+1} + 6u_n$. On pose $A = \begin{pmatrix} 6 & -11 & 6 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$.
1. *(VI)* Soit $u \in E_3$.
   - (1.1) Pour tout $n \in \mathbb{N}$, trouver une relation entre $U_{n+1}$, $A$ et $U_n$. En déduire que $U_n = A^nU_0$.
   - (1.2) On considère $P = \begin{pmatrix} 1 & 4 & 9 \\ 1 & 2 & 3 \\ 1 & 1 & 1 \end{pmatrix}$. Démontrer que $P$ est inversible, puis que $P^{-1}AP$ est une matrice diagonale $D$, que l'on déterminera.
   - (1.3) Démontrer que $A^n = PD^nP^{-1}$ pour tout $n \in \mathbb{N}$.
   - (1.4) En déduire qu'il existe trois réels $x, y, z$ tels que $u_n = x + y \times 2^n + z \times 3^n$ pour tout $n$, et que $x, y, z$ s'expriment chacun linéairement en fonction de $u_0, u_1, u_2$.
2. *(VII-VIII)* Démontrer que toute combinaison linéaire des suites $(1)$, $(2^n)$, $(3^n)$ appartient à $E_3$. Déterminer $E_3$.
3. *(IX-X)* Soit $u$ la suite de $E_3$ telle que $U_0 = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}$. Déterminer $u_n$ pour tout $n$, puis la limite de $(u_n)$.

> [!tip]- Indication
> 1.2. Plutôt que de calculer $P^{-1}AP$ directement, calcule $AP$ colonne par colonne : la colonne $\begin{pmatrix} \lambda^2 \\ \lambda \\ 1 \end{pmatrix}$ a pour image $\begin{pmatrix} 6\lambda^2 - 11\lambda + 6 \\ \lambda^2 \\ \lambda \end{pmatrix}$, et $1, 2, 3$ sont racines de $\lambda^3 - 6\lambda^2 + 11\lambda - 6$.
> 1.4. La dernière ligne de $P$ est $(1\ 1\ 1)$.

> [!success]- Corrigé
> 1. 
>    1. $AU_n = \begin{pmatrix} 6u_{n+2} - 11u_{n+1} + 6u_n \\ u_{n+2} \\ u_{n+1} \end{pmatrix} = \begin{pmatrix} u_{n+3} \\ u_{n+2} \\ u_{n+1} \end{pmatrix} = U_{n+1}$. Par récurrence immédiate, $U_n = A^nU_0$.
>    2. $\det P = -2 \neq 0$ (par exemple en développant), donc $P$ est inversible, et le pivot de Gauss donne
>    $$P^{-1} = \begin{pmatrix} \frac12 & -\frac52 & 3 \\ -1 & 4 & -3 \\ \frac12 & -\frac32 & 1 \end{pmatrix}.$$
>    Avec l'indication, pour $\lambda \in \{1, 2, 3\}$ : $\lambda^3 = 6\lambda^2 - 11\lambda + 6$, donc $A\begin{pmatrix} \lambda^2 \\ \lambda \\ 1 \end{pmatrix} = \lambda\begin{pmatrix} \lambda^2 \\ \lambda \\ 1 \end{pmatrix}$. Les colonnes de $P$ correspondent à $\lambda = 1, 2, 3$, donc $AP = PD$ avec $D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}$, et $P^{-1}AP = D$.
>    3. $A = PDP^{-1}$, et par récurrence $A^{n+1} = PD^nP^{-1} \cdot PDP^{-1} = PD^{n+1}P^{-1}$ (les $P^{-1}P$ du milieu se simplifient).
>    4. Posons $\begin{pmatrix} x \\ y \\ z \end{pmatrix} = P^{-1}U_0$. Alors $U_n = PD^n\begin{pmatrix} x \\ y \\ z \end{pmatrix}$, et $u_n$ est la dernière coordonnée : $u_n = (1\ 1\ 1)\begin{pmatrix} x \\ 2^ny \\ 3^nz \end{pmatrix} = x + 2^ny + 3^nz$. Avec $U_0 = \begin{pmatrix} u_2 \\ u_1 \\ u_0 \end{pmatrix}$ : $x = \frac12u_2 - \frac52u_1 + 3u_0$, $y = -u_2 + 4u_1 - 3u_0$, $z = \frac12u_2 - \frac32u_1 + u_0$.
> 2. $(1) \in E_3$ (partie A), $(2^n)$ et $(3^n)$ aussi ($8 = 6 \times 4 - 11 \times 2 + 6$ et $27 = 6 \times 9 - 11 \times 3 + 6$), et $E_3$ est un sous-espace vectoriel. Avec la question 1 : $E_3 = \operatorname{Vect}\big((1), (2^n), (3^n)\big)$.
> 3. Ici $u_2 = 1$, $u_1 = 0$, $u_0 = 1$ : $x = \frac72$, $y = -4$, $z = \frac32$, donc $u_n = \frac72 - 4 \times 2^n + \frac32 \times 3^n$. Vérification : $u_0 = \frac72 - 4 + \frac32 = 1$ et $u_1 = \frac72 - 8 + \frac92 = 0$. Enfin $u_n = 3^n\left(\frac32 - 4\left(\frac23\right)^n + \frac72 \cdot 3^{-n}\right)$ : la parenthèse tend vers $\frac32 > 0$, donc $u_n \to +\infty$.

> [!warning]- À surveiller
> - Toujours vérifier une matrice inverse en calculant $PP^{-1}$ (au moins une ligne ou deux).
> - Le passage $A^n = PD^nP^{-1}$ est **la** technique de calcul des puissances d'une matrice ; la méthode générale (diagonalisation) viendra en réduction.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★ (annale 2021, partie D)
On revient au cas d'un réel $a$ quelconque, et on considère l'application $\theta : E_a \to \mathbb{R}^3$, $u \mapsto U_0 = \begin{pmatrix} u_2 \\ u_1 \\ u_0 \end{pmatrix}$.
1. *(XIII)* Rappeler sans démonstration quelle est la structure algébrique de l'ensemble des suites réelles. Démontrer que $E_a$ est un sous-espace vectoriel de l'ensemble des suites réelles.
2. *(XIV.1-2)* Démontrer que $\theta$ est une application linéaire, puis qu'elle est bijective.

> [!tip]- Indication
> 2. Injectivité : calcule $\operatorname{Ker}\theta$, avec une récurrence (forte) sur $n$. Surjectivité : une suite de $E_a$ est entièrement déterminée par ses trois premiers termes, que l'on peut choisir librement.

> [!success]- Corrigé
> 1. $\mathbb{R}^{\mathbb{N}}$ est un **$\mathbb{R}$-espace vectoriel** (pour l'addition terme à terme et la multiplication par un réel). La suite nulle vérifie (1). Si $u, v \in E_a$ et $\lambda, \mu \in \mathbb{R}$, alors pour tout $n$ :
>    $$\lambda u_{n+3} + \mu v_{n+3} = (a + 3)(\lambda u_{n+2} + \mu v_{n+2}) - (3a + 2)(\lambda u_{n+1} + \mu v_{n+1}) + 2a(\lambda u_n + \mu v_n),$$
>    en multipliant la relation de $u$ par $\lambda$, celle de $v$ par $\mu$, et en ajoutant. Donc $\lambda u + \mu v \in E_a$ : sous-espace vectoriel.
> 2. $\theta(\lambda u + \mu v) = \begin{pmatrix} \lambda u_2 + \mu v_2 \\ \lambda u_1 + \mu v_1 \\ \lambda u_0 + \mu v_0 \end{pmatrix} = \lambda\theta(u) + \mu\theta(v)$ : linéaire.
>    - **Injective** : si $\theta(u) = 0$, alors $u_0 = u_1 = u_2 = 0$, et si $u_n = u_{n+1} = u_{n+2} = 0$, la relation (1) donne $u_{n+3} = 0$. Par récurrence, $u = 0$ : $\operatorname{Ker}\theta = \{0\}$.
>    - **Surjective** : pour $(x, y, z) \in \mathbb{R}^3$, on définit $u$ par $u_0 = z$, $u_1 = y$, $u_2 = x$ et, pour tout $n$, $u_{n+3}$ par la relation (1). Alors $u \in E_a$ et $\theta(u) = (x, y, z)$.

> [!warning]- À surveiller
> - $\theta$ est un **isomorphisme** entre $E_a$ et $\mathbb{R}^3$ : au TD 11, on en déduira $\dim E_a = 3$ (question XIV.3), ce qui explique pourquoi on a trouvé trois suites « de base » en parties B et C.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 1, problème 2, partie A : équations différentielles linéaires d'ordre 2.** Sujet : [[20 - Annales PDF/2014 normale - Épreuve 1.pdf|2014 normale, épreuve 1]], page 3. La question A.3 (dimension) est gardée pour le TD 11, et la question A.4 est adaptée en conséquence.

### Exercice 24 ★★★ (annale 2014, partie A)
Soient $I$ un intervalle de $\mathbb{R}$, et $a, b, c$ des fonctions continues de $I$ dans $\mathbb{R}$. On considère l'équation $(E) : y'' + a(t)y' + b(t)y = c(t)$, d'inconnue $y \in \mathcal{C}^2(I, \mathbb{R})$, et l'équation homogène associée $(E_H) : y'' + a(t)y' + b(t)y = 0$. On note $\mathrm{Sol}(E)$ et $\mathrm{Sol}(E_H)$ leurs ensembles de solutions.

On admet le **théorème de Cauchy-Lipschitz linéaire** : pour tout $(t_0, y_0, y'_0) \in I \times \mathbb{R}^2$, il existe une unique fonction $y \in \mathcal{C}^2(I, \mathbb{R})$ solution de $(E)$ telle que $y(t_0) = y_0$ et $y'(t_0) = y'_0$.
1. *(A.1)* Démontrer que $\mathrm{Sol}(E_H)$ est un sous-espace vectoriel de $\mathcal{C}^2(I, \mathbb{R})$.
2. *(A.2)* Soit $t_0 \in I$. On considère l'application $\varphi_{t_0} : \mathrm{Sol}(E_H) \to \mathbb{R}^2$, $y \mapsto (y(t_0), y'(t_0))$. Démontrer que $\varphi_{t_0}$ est un isomorphisme d'espaces vectoriels.
3. *(A.4, adaptée)* Soit $p$ une solution particulière de $(E)$. Démontrer que $y \in \mathrm{Sol}(E)$ si et seulement si $y - p \in \mathrm{Sol}(E_H)$. Autrement dit : $\mathrm{Sol}(E) = \{p + h \mid h \in \mathrm{Sol}(E_H)\}$.

> [!tip]- Indication
> 2. Le théorème admis s'applique aussi à $(E_H)$ (cas $c = 0$). L'**existence** donne la surjectivité, l'**unicité** donne l'injectivité.

> [!success]- Corrigé
> 1. La fonction nulle est solution de $(E_H)$. Si $y, z \in \mathrm{Sol}(E_H)$ et $\lambda, \mu \in \mathbb{R}$, alors $\lambda y + \mu z \in \mathcal{C}^2(I, \mathbb{R})$ et
>    $$(\lambda y + \mu z)'' + a(\lambda y + \mu z)' + b(\lambda y + \mu z) = \lambda(y'' + ay' + by) + \mu(z'' + az' + bz) = 0.$$
> 2. **Linéarité** : $\varphi_{t_0}(\lambda y + \mu z) = (\lambda y(t_0) + \mu z(t_0), \lambda y'(t_0) + \mu z'(t_0)) = \lambda\varphi_{t_0}(y) + \mu\varphi_{t_0}(z)$.
>    - **Injectivité** : si $\varphi_{t_0}(y) = (0, 0)$, alors $y$ et la fonction nulle sont deux solutions de $(E_H)$ avec les mêmes conditions en $t_0$ ; par unicité, $y = 0$. Donc $\operatorname{Ker}\varphi_{t_0} = \{0\}$.
>    - **Surjectivité** : pour $(y_0, y'_0) \in \mathbb{R}^2$, l'existence fournit $y \in \mathrm{Sol}(E_H)$ avec $\varphi_{t_0}(y) = (y_0, y'_0)$.
>    - **Conclusion** : $\varphi_{t_0}$ est linéaire et bijective, c'est un isomorphisme.
> 3. Par linéarité de la dérivation : $(y - p)'' + a(y - p)' + b(y - p) = (y'' + ay' + by) - (p'' + ap' + bp) = (y'' + ay' + by) - c$. Ce vecteur est nul si et seulement si $y'' + ay' + by = c$, c'est-à-dire $y \in \mathrm{Sol}(E)$.

> [!warning]- À surveiller
> - $\mathrm{Sol}(E)$ n'est **pas** un sous-espace vectoriel si $c \neq 0$ (la fonction nulle n'est pas solution) : c'est un sous-espace « translaté » (un sous-espace affine).
> - Même structure que pour les systèmes linéaires du chapitre 1 : solution générale = solution particulière + solution de l'équation homogène.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2020, épreuve 1, problème 2, question VII : polynômes de Bernstein.** Sujet : [[20 - Annales PDF/2020 - Épreuve 1.pdf|2020, épreuve 1]], pages 3-5. Les questions VII.3 et la moitié de VII.4 (base, diagonalisation, bijectivité de $\Psi_n$) sont gardées pour le TD 11.

### Exercice 25 ★★★ (annale 2020, question VII)
Pour tout entier naturel $n$ et tout $k \in [\![0, n]\!]$, le $k$-ième polynôme de Bernstein de degré $n$ est $B_{n,k}(X) = \binom nk X^k(1 - X)^{n-k}$. Soit $n \geqslant 2$. Pour $P \in \mathbb{R}[X]$, on définit
$$\Phi_n(P)(X) = nXP(X) + X(1 - X)P'(X), \qquad \Psi_n(P)(X) = \sum_{k=0}^n P\left(\frac kn\right)B_{n,k}(X).$$
1. *(VII.1)* Démontrer que $\Phi_n$ et $\Psi_n$ sont des endomorphismes de $\mathbb{R}_n[X]$.
2. *(VII.2)* Démontrer que $\Phi_n(B_{n,k}) = kB_{n,k}$ pour tout $k \in [\![0, n]\!]$.
3. *(VII.4, première moitié)* Démontrer que $\Phi_n$ n'est pas bijectif.

> [!tip]- Indication
> 1. Pour $\Phi_n$, calcule $\Phi_n(X^j)$ pour $0 \leqslant j \leqslant n$ : le terme en $X^{n+1}$ disparaît.
> 2. Écris $X(1 - X)P'$ pour $P = X^k(1 - X)^{n-k}$ et factorise par $P$.

> [!success]- Corrigé
> 1. **Linéarité** : $\Phi_n(\lambda P + \mu Q) = nX(\lambda P + \mu Q) + X(1 - X)(\lambda P' + \mu Q') = \lambda\Phi_n(P) + \mu\Phi_n(Q)$. Pour $\Psi_n$, chaque $P \mapsto P\left(\frac kn\right)$ est linéaire, donc $\Psi_n$ aussi.
>    **Stabilité de $\mathbb{R}_n[X]$** : $\Phi_n(X^j) = nX^{j+1} + X(1 - X)jX^{j-1} = jX^j + (n - j)X^{j+1}$, de degré $\leqslant n$ pour $j \leqslant n$ (pour $j = n$, le coefficient $n - j$ s'annule). Tout $P \in \mathbb{R}_n[X]$ est combinaison linéaire des $X^j$, $j \leqslant n$, donc $\Phi_n(P) \in \mathbb{R}_n[X]$. Pour $\Psi_n$ : chaque $B_{n,k}$ est de degré $n$, donc $\Psi_n(P) \in \mathbb{R}_n[X]$.
> 2. Pour $P = X^k(1 - X)^{n-k}$ : $P' = kX^{k-1}(1 - X)^{n-k} - (n - k)X^k(1 - X)^{n-k-1}$ (avec la convention que le terme correspondant disparaît si $k = 0$ ou $k = n$), donc
>    $$X(1 - X)P' = X^k(1 - X)^{n-k}\big(k(1 - X) - (n - k)X\big) = (k - nX)P.$$
>    D'où $\Phi_n(P) = nXP + (k - nX)P = kP$, et par linéarité $\Phi_n(B_{n,k}) = kB_{n,k}$.
> 3. Par le 2, $\Phi_n(B_{n,0}) = 0$ avec $B_{n,0} = (1 - X)^n \neq 0$ : $\operatorname{Ker}\Phi_n \neq \{0\}$, donc $\Phi_n$ n'est pas injectif, donc pas bijectif. *(Autre argument : $\Phi_n(P)(0) = 0$ pour tout $P$, donc le polynôme constant $1$ n'a pas d'antécédent : $\Phi_n$ n'est pas surjectif non plus.)*

> [!warning]- À surveiller
> - Pour prouver qu'une application linéaire arrive dans $\mathbb{R}_n[X]$, le plus rapide est souvent de la calculer sur les $X^j$.
> - $\Phi_n(B_{n,k}) = kB_{n,k}$ dit que $B_{n,k}$ est un **vecteur propre** de $\Phi_n$ pour la valeur propre $k$ : on y reviendra en réduction.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
