---
tags: [capes, td]
chapitre: "Exo7, fiches Congruence et Lemme chinois (V. Gritsenko, J.-F. Barraud) ; CAPES 2012 et 2019"
---

# TD 34 — Congruences, ℤ/nℤ, restes chinois et indicatrice d'Euler

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/04 - Arithmétique des entiers|Thème 4 — Arithmétique des entiers]] · même thème : TD 4 · touche aussi : thème 6 (Groupes), thème 10 (Nombres complexes).

**Cours** : [[15 - Notes de cours/04 - Arithmétique des entiers/03 - Sous-groupes de Z|Sous-groupes de ℤ]] · [[15 - Notes de cours/04 - Arithmétique des entiers/04 - Congruences et anneaux Z-nZ|Congruences et anneaux ℤ/nℤ]] · [[15 - Notes de cours/04 - Arithmétique des entiers/05 - Restes chinois et petit théorème de Fermat|Restes chinois et petit théorème de Fermat]] · [[15 - Notes de cours/06 - Groupes/03 - Ordre d'un élément et indicatrice d'Euler|Ordre d'un élément et indicatrice d'Euler]] · [[15 - Notes de cours/10 - Nombres complexes/02 - Racines n-ièmes de l'unité|Racines n-ièmes de l'unité]] · fiches Exo7 « Congruence » et « Lemme chinois » (dossier 30 - Cours gratuits, n° 02 et 03).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Sous-groupes de $\mathbb{Z}$** : ce sont les $n\mathbb{Z}$, $n \in \mathbb{N}$. En particulier $a\mathbb{Z} + b\mathbb{Z} = (a \wedge b)\mathbb{Z}$ (Bézout) et $a\mathbb{Z} \cap b\mathbb{Z} = (a \vee b)\mathbb{Z}$.
>
> **L'anneau $\mathbb{Z}/n\mathbb{Z}$** ($n \geqslant 2$) : les classes $\bar0, \dots, \overline{n - 1}$, avec $\bar a + \bar b = \overline{a + b}$ et $\bar a\,\bar b = \overline{ab}$.
> - $\bar a$ est **inversible** si et seulement si $a \wedge n = 1$ ; un inverse se calcule par l'algorithme d'Euclide étendu ($au + nv = 1$ donne $\bar a^{-1} = \bar u$).
> - $\mathbb{Z}/n\mathbb{Z}$ est un **corps** si et seulement si $n$ est premier.
> - Le groupe des inversibles $(\mathbb{Z}/n\mathbb{Z})^\times$ a pour cardinal l'**indicatrice d'Euler** $\varphi(n) = \operatorname{card}\{k \in [\![1, n]\!],\ k \wedge n = 1\}$.
>
> **Fermat et Euler** :
> - **Petit théorème de Fermat** : si $p$ est premier et $p \nmid a$, alors $a^{p-1} \equiv 1 \pmod p$ ; pour tout $a$, $a^p \equiv a \pmod p$.
> - **Théorème d'Euler** : si $a \wedge n = 1$, alors $a^{\varphi(n)} \equiv 1 \pmod n$ (Lagrange dans $(\mathbb{Z}/n\mathbb{Z})^\times$).
> - $\varphi(p^\alpha) = p^\alpha - p^{\alpha - 1}$ ; $\varphi(mn) = \varphi(m)\varphi(n)$ si $m \wedge n = 1$ ; d'où $\varphi(n) = n\prod_{p \mid n}\left(1 - \frac1p\right)$.
>
> **Théorème des restes chinois** : si $m \wedge n = 1$, l'application $\bar x \mapsto (\dot x, \tilde x)$ est un isomorphisme d'anneaux $\mathbb{Z}/mn\mathbb{Z} \simeq \mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$. Un système $x \equiv a \pmod m$, $x \equiv b \pmod n$ a donc une unique solution modulo $mn$ : avec $mu + nv = 1$, c'est $x = bmu + anv$.
>
> **Groupes cycliques** :
> - $\bar k$ engendre $(\mathbb{Z}/n\mathbb{Z}, +)$ si et seulement si $k \wedge n = 1$ ; plus généralement, l'ordre de $\bar k$ est $\frac{n}{k \wedge n}$.
> - Le groupe $\mathbb{U}_n$ des racines $n$-ièmes de l'unité est cyclique d'ordre $n$, isomorphe à $\mathbb{Z}/n\mathbb{Z}$ par $\bar k \mapsto e^{2ik\pi/n}$. Ses générateurs, les **racines primitives**, sont les $e^{2ik\pi/n}$ avec $k \wedge n = 1$ : il y en a $\varphi(n)$.
> - $\sum_{d \mid n}\varphi(d) = n$.

## Partie 1 — Échauffement : exercices classiques

*Les résultats du cours, démontrés et appliqués : sous-groupes de $\mathbb{Z}$, inversibles modulo $n$, Euler, restes chinois, générateurs.*

**§ 1 — Sous-groupes de ℤ et anneau ℤ/nℤ**

### Exercice 1 ★★
*Exercice classique : les sous-groupes de $\mathbb{Z}$, et Bézout retrouvé.*

1. Soit $H$ un sous-groupe de $(\mathbb{Z}, +)$ non réduit à $\{0\}$. Montrer que $H \cap \mathbb{N}^*$ a un plus petit élément $n$, puis que $H = n\mathbb{Z}$.
2. Soient $a, b \in \mathbb{Z}$ non tous deux nuls. Montrer que $a\mathbb{Z} + b\mathbb{Z} = \{au + bv,\ u, v \in \mathbb{Z}\}$ est un sous-groupe de $\mathbb{Z}$, puis que $a\mathbb{Z} + b\mathbb{Z} = (a \wedge b)\mathbb{Z}$. En déduire le théorème de Bézout.
3. Montrer de même que $a\mathbb{Z} \cap b\mathbb{Z} = (a \vee b)\mathbb{Z}$.

> [!tip]- Indication
> 1. Pour $x \in H$, faire la division euclidienne de $x$ par $n$ : le reste est dans $H$.

> [!success]- Corrigé
> 1. $H$ contient un $x \neq 0$, donc aussi $|x| \in \{x, -x\}$ : $H \cap \mathbb{N}^*$ est une partie non vide de $\mathbb{N}$, elle a un plus petit élément $n$. Comme $H$ est un sous-groupe, $n\mathbb{Z} \subset H$. Pour $x \in H$, écrivons $x = nq + r$ avec $0 \leqslant r < n$ : $r = x - nq \in H$, et par minimalité de $n$, $r = 0$. Donc $H = n\mathbb{Z}$.
> 2. $0 = a\cdot0 + b\cdot0$, et la différence de deux éléments de la forme $au + bv$ est encore de cette forme : c'est un sous-groupe, non nul, donc égal à $d\mathbb{Z}$ avec $d \geqslant 1$. Comme $a, b \in d\mathbb{Z}$, $d$ divise $a$ et $b$. Comme $d \in a\mathbb{Z} + b\mathbb{Z}$, $d = au + bv$, et tout diviseur commun de $a$ et $b$ divise $d$. Donc $d = a \wedge b$, et l'égalité $a \wedge b = au + bv$ est le théorème de Bézout.
> 3. $a\mathbb{Z} \cap b\mathbb{Z}$ est un sous-groupe (intersection), égal à $m\mathbb{Z}$ avec $m \geqslant 0$. Ses éléments sont les multiples communs de $a$ et $b$, et $m$ est le plus petit d'entre eux qui soit positif : $m = a \vee b$ (et $m = 0$ si $a$ ou $b$ est nul).

> [!warning]- À surveiller
> - Cette preuve de Bézout par les sous-groupes est très demandée au CAPES : elle évite tout calcul.
> - Ne pas oublier de justifier que $H \cap \mathbb{N}^*$ est **non vide** (c'est là que sert $H \neq \{0\}$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exercice classique : calculer dans $\mathbb{Z}/12\mathbb{Z}$.*

1. Déterminer les éléments inversibles de $\mathbb{Z}/12\mathbb{Z}$ et leurs inverses, puis les diviseurs de zéro (les $\bar a \neq \bar0$ tels qu'il existe $\bar b \neq \bar0$ avec $\bar a\bar b = \bar0$).
2. Résoudre dans $\mathbb{Z}$ : $7x \equiv 3 \pmod{12}$, puis $4x \equiv 2 \pmod{12}$, puis $4x \equiv 8 \pmod{12}$.
3. Montrer que $\mathbb{Z}/n\mathbb{Z}$ est un corps si et seulement si $n$ est premier.

> [!success]- Corrigé
> 1. Les inversibles sont les $\bar a$ avec $a \wedge 12 = 1$ : $\bar1, \bar5, \bar7, \overline{11}$. Chacun est son propre inverse ($25 = 2 \times 12 + 1$, $49 = 4 \times 12 + 1$, $121 = 10 \times 12 + 1$). Les autres éléments non nuls, $\bar2, \bar3, \bar4, \bar6, \bar8, \bar9, \overline{10}$, sont des diviseurs de zéro : par exemple $\bar2 \cdot \bar6 = \bar0$, $\bar3 \cdot \bar4 = \bar0$.
> 2. Trois équations :
>    - $\bar7$ est inversible d'inverse $\bar7$ : $x \equiv 7 \times 3 = 21 \equiv 9 \pmod{12}$.
>    - $4x - 2 = 12k$ donnerait $2x - 1 = 6k$, impair égal à pair : aucune solution.
>    - $4x \equiv 8 \pmod{12}$ équivaut à $12 \mid 4(x - 2)$, soit $3 \mid x - 2$ : les solutions sont les $x \equiv 2 \pmod 3$, c'est-à-dire $x \equiv 2, 5, 8, 11 \pmod{12}$.
> 3. Si $n = p$ est premier, tout $a$ non multiple de $p$ vérifie $a \wedge p = 1$ : tout élément non nul est inversible. Si $n = ab$ avec $1 < a, b < n$, alors $\bar a\bar b = \bar0$ avec $\bar a, \bar b \neq \bar0$ : $\bar a$ n'est pas inversible (sinon $\bar b = \bar a^{-1}\bar a\bar b = \bar0$).

> [!warning]- À surveiller
> - On ne « divise » par $\bar a$ que si $\bar a$ est **inversible** : $4x \equiv 8$ ne donne pas $x \equiv 2$ modulo $12$.
> - Dans $\mathbb{Z}/n\mathbb{Z}$, tout élément non nul est soit inversible, soit diviseur de zéro.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Fermat, Euler et restes chinois**

### Exercice 3 ★★
*Exercice classique : le théorème d'Euler et les derniers chiffres.*

Soit $n \geqslant 2$ et $a$ premier avec $n$. On note $I_n = (\mathbb{Z}/n\mathbb{Z})^\times$, de cardinal $\varphi(n)$.
1. Montrer que $x \mapsto \bar ax$ est une bijection de $I_n$. En calculant le produit des éléments de $I_n$ de deux façons, en déduire que $a^{\varphi(n)} \equiv 1 \pmod n$. Retrouver le petit théorème de Fermat.
2. Soit $p$ premier et $\alpha \geqslant 1$. Montrer que $\varphi(p^\alpha) = p^\alpha - p^{\alpha - 1}$.
3. Déterminer les deux derniers chiffres de $7^{2027}$ et de $3^{2027}$.

> [!success]- Corrigé
> 1. $\bar a \in I_n$, donc $x \mapsto \bar ax$ envoie $I_n$ dans $I_n$, et elle est injective ($\bar ax = \bar ay$ donne $x = y$ en multipliant par $\bar a^{-1}$) : c'est une bijection de l'ensemble fini $I_n$. Avec $P = \prod_{x \in I_n}x$, on obtient $\prod_{x \in I_n}\bar ax = P$, soit $\bar a^{\varphi(n)}P = P$. Comme $P$ est inversible, $\bar a^{\varphi(n)} = \bar1$. Pour $n = p$ premier, $\varphi(p) = p - 1$ : c'est Fermat.
> 2. Parmi $1, \dots, p^\alpha$, les entiers non premiers avec $p^\alpha$ sont les multiples de $p$, au nombre de $p^{\alpha - 1}$.
> 3. On travaille modulo $100$, avec $\varphi(100) = 100\left(1 - \frac12\right)\left(1 - \frac15\right) = 40$.
>    - $7^2 = 49$ et $7^4 = 2401 \equiv 1$. Comme $2027 = 4 \times 506 + 3$, $7^{2027} \equiv 7^3 = 343 \equiv 43$ : les deux derniers chiffres sont $43$.
>    - $3^5 = 243 \equiv 43$, $3^{10} \equiv 43^2 = 1849 \equiv 49$, $3^{20} \equiv 49^2 \equiv 1$. Comme $2027 = 20 \times 101 + 7$, $3^{2027} \equiv 3^7 = 2187 \equiv 87$ : les deux derniers chiffres sont $87$.

> [!warning]- À surveiller
> - Euler donne un exposant $\varphi(n)$ qui marche toujours, mais l'**ordre** réel peut être plus petit ($4$ pour $7$, $20$ pour $3$ modulo $100$) : chercher une petite puissance égale à $1$ fait gagner du temps.
> - Hypothèse indispensable : $a \wedge n = 1$. Par exemple $2^{40} \not\equiv 1 \pmod{100}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exercice classique : le théorème des restes chinois et la multiplicativité de $\varphi$.*

Soient $m, n \geqslant 2$ premiers entre eux. On considère $f : \mathbb{Z}/mn\mathbb{Z} \to \mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$, qui à la classe de $x$ modulo $mn$ associe le couple (classe de $x$ modulo $m$, classe de $x$ modulo $n$).
1. Montrer que $f$ est bien définie et que c'est un morphisme d'anneaux.
2. Montrer que $f$ est injective, puis bijective.
3. On écrit $mu + nv = 1$. Montrer que la solution du système $x \equiv a \pmod m$, $x \equiv b \pmod n$ est $x \equiv anv + bmu \pmod{mn}$.
4. En déduire que $\varphi(mn) = \varphi(m)\varphi(n)$, puis que $\varphi(N) = N\prod_{p \mid N}\left(1 - \frac1p\right)$ pour tout $N \geqslant 2$. Calculer $\varphi(360)$.

> [!success]- Corrigé
> 1. Si $x \equiv y \pmod{mn}$, alors $x \equiv y$ modulo $m$ et modulo $n$ : $f$ est bien définie. Elle respecte sommes, produits et l'unité, car les opérations se font sur les représentants.
> 2. Si $f(\bar x) = (\dot0, \tilde0)$, alors $m \mid x$ et $n \mid x$, donc $m \vee n = mn$ divise $x$ (car $m \wedge n = 1$) : $\bar x = \bar0$. Morphisme de noyau nul : $f$ est injective. Les deux ensembles ont $mn$ éléments : $f$ est bijective.
> 3. $nv = 1 - mu \equiv 1 \pmod m$ et $nv \equiv 0 \pmod n$ ; de même $mu \equiv 0 \pmod m$ et $mu \equiv 1 \pmod n$. Donc $x = anv + bmu$ vérifie $x \equiv a \pmod m$ et $x \equiv b \pmod n$, et l'unicité modulo $mn$ vient de 2.
> 4. Un isomorphisme d'anneaux envoie les inversibles sur les inversibles, et les inversibles d'un produit sont les couples d'inversibles : $I_{mn} \simeq I_m \times I_n$, d'où $\varphi(mn) = \varphi(m)\varphi(n)$. Avec $N = \prod p_i^{\alpha_i}$ et l'exercice précédent :
> $$\varphi(N) = \prod_i\left(p_i^{\alpha_i} - p_i^{\alpha_i - 1}\right) = N\prod_i\left(1 - \frac{1}{p_i}\right).$$
>    Pour $360 = 2^3 \cdot 3^2 \cdot 5$ : $\varphi(360) = 4 \times 6 \times 4 = 96$.

> [!warning]- À surveiller
> - L'hypothèse $m \wedge n = 1$ sert au point clé « $m \mid x$ et $n \mid x$ entraîne $mn \mid x$ » : sans elle, c'est faux : $4$ et $6$ divisent $12$, mais $4 \times 6 = 24$ ne divise pas $12$.
> - $\varphi$ n'est **pas** multiplicative sans cette hypothèse : $\varphi(4) = 2 \neq \varphi(2)^2 = 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★
*Exercice classique : résoudre des systèmes de congruences.*

1. *(Problème de Sunzi.)* Trouver les entiers $x$ tels que $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$ et $x \equiv 2 \pmod 7$.
2. Résoudre $x \equiv 1 \pmod 4$ et $x \equiv 3 \pmod 6$, puis $x \equiv 1 \pmod 4$ et $x \equiv 2 \pmod 6$.

> [!success]- Corrigé
> 1. Les conditions $x \equiv 2 \pmod 3$ et $x \equiv 2 \pmod 7$ équivalent à $x \equiv 2 \pmod{21}$, soit $x = 2 + 21t$. Puis $2 + 21t \equiv 3 \pmod 5$ donne $t \equiv 1 \pmod 5$ (car $21 \equiv 1$). Donc $x = 23 + 105k$ : les solutions sont les $x \equiv 23 \pmod{105}$.
> 2. Les modules ne sont pas premiers entre eux ($4 \wedge 6 = 2$) : il faut que les deux conditions soient compatibles modulo $2$.
>    - $x \equiv 1 \pmod 4$ et $x \equiv 3 \pmod 6$ : toutes deux imposent $x$ impair, c'est compatible. En testant $x = 1, 5, 9$ : seul $9$ convient, et les solutions sont les $x \equiv 9 \pmod{12}$ ($12 = 4 \vee 6$).
>    - $x \equiv 1 \pmod 4$ impose $x$ impair, $x \equiv 2 \pmod 6$ impose $x$ pair : aucune solution.

> [!warning]- À surveiller
> - Méthode sûre : intégrer les congruences une par une, en écrivant $x = x_0 + Mt$ et en résolvant en $t$.
> - Modules non premiers entre eux : solution unique modulo le **PPCM** quand elle existe, et parfois aucune.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Groupes cycliques et racines de l'unité**

### Exercice 6 ★★
*Exercice classique : générateurs de $\mathbb{Z}/n\mathbb{Z}$ et formule $\sum_{d \mid n}\varphi(d) = n$.*

1. Montrer que l'ordre de $\bar k$ dans $(\mathbb{Z}/n\mathbb{Z}, +)$ est $\frac{n}{k \wedge n}$. En déduire que $\bar k$ engendre $\mathbb{Z}/n\mathbb{Z}$ si et seulement si $k \wedge n = 1$.
2. Donner l'ordre de chaque élément de $\mathbb{Z}/12\mathbb{Z}$.
3. Soit $d$ un diviseur de $n$. Montrer que $\mathbb{Z}/n\mathbb{Z}$ a exactement $\varphi(d)$ éléments d'ordre $d$. En déduire que $\sum_{d \mid n}\varphi(d) = n$, et le vérifier pour $n = 12$.

> [!success]- Corrigé
> 1. Notons $g = k \wedge n$, $k = gk'$ et $n = gn'$ avec $k' \wedge n' = 1$. Alors $j\bar k = \bar0$ si et seulement si $n \mid jk$, soit $n' \mid jk'$, soit $n' \mid j$ (Gauss). L'ordre est donc $n' = \frac ng$. $\bar k$ engendre le groupe si et seulement si son ordre est $n$, c'est-à-dire $g = 1$.
> 2. Ordres :
>    - $12$ pour $\bar1, \bar5, \bar7, \overline{11}$ ;
>    - $6$ pour $\bar2, \overline{10}$ ; $4$ pour $\bar3, \bar9$ ; $3$ pour $\bar4, \bar8$ ;
>    - $2$ pour $\bar6$ ; $1$ pour $\bar0$.
> 3. Par 1, $\bar k$ (avec $0 \leqslant k < n$) est d'ordre $d$ si et seulement si $k \wedge n = \frac nd$, c'est-à-dire $k = \frac nd k'$ avec $0 \leqslant k' < d$ et $k' \wedge d = 1$ : il y en a $\varphi(d)$. En classant les $n$ éléments selon leur ordre (un diviseur de $n$), on obtient $\sum_{d \mid n}\varphi(d) = n$. Pour $n = 12$ :
> $$\varphi(1) + \varphi(2) + \varphi(3) + \varphi(4) + \varphi(6) + \varphi(12) = 1 + 1 + 2 + 2 + 2 + 4 = 12.$$

> [!warning]- À surveiller
> - Le nombre de générateurs d'un groupe cyclique d'ordre $n$ est $\varphi(n)$ : c'est le lien entre arithmétique (thème 4) et groupes (thème 6).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exercice classique : calculs avec les racines $n$-ièmes de l'unité.*

Soit $n \geqslant 2$ et $\omega = e^{2i\pi/n}$, de sorte que $\mathbb{U}_n = \{1, \omega, \dots, \omega^{n-1}\}$.
1. Quelles sont les racines primitives $12$-ièmes de l'unité ?
2. Calculer la somme et le produit des racines $n$-ièmes de l'unité.
3. Montrer que $\prod_{k=1}^{n-1}(1 - \omega^k) = n$.
4. En déduire que $\prod_{k=1}^{n-1}\sin\frac{k\pi}{n} = \frac{n}{2^{n-1}}$.

> [!tip]- Indication
> 3. Factoriser $X^n - 1$, puis diviser par $X - 1$.

> [!success]- Corrigé
> 1. Les $e^{2ik\pi/12}$ avec $k \wedge 12 = 1$, soit $k \in \{1, 5, 7, 11\}$ : $e^{i\pi/6}$, $e^{5i\pi/6}$, $e^{7i\pi/6}$, $e^{11i\pi/6}$. Il y en a $\varphi(12) = 4$.
> 2. $\sum_{k=0}^{n-1}\omega^k = \frac{1 - \omega^n}{1 - \omega} = 0$ car $\omega \neq 1$. Le produit vaut $\omega^{0 + 1 + \cdots + (n-1)} = e^{i\pi(n-1)} = (-1)^{n-1}$.
> 3. $X^n - 1 = \prod_{k=0}^{n-1}(X - \omega^k)$, donc
> $$1 + X + \cdots + X^{n-1} = \frac{X^n - 1}{X - 1} = \prod_{k=1}^{n-1}(X - \omega^k).$$
>    En $X = 1$ : $n = \prod_{k=1}^{n-1}(1 - \omega^k)$.
> 4. $1 - e^{i\theta} = -2i\sin\frac\theta2\,e^{i\theta/2}$, donc $|1 - \omega^k| = 2\sin\frac{k\pi}{n}$ pour $1 \leqslant k \leqslant n - 1$ (sinus positif). En prenant le module dans 3 : $2^{n-1}\prod_{k=1}^{n-1}\sin\frac{k\pi}{n} = n$.

> [!warning]- À surveiller
> - La factorisation de $X^n - 1$ par les racines de l'unité est l'outil de base : coefficients (somme nulle) et évaluation en un point.
> - Contrôle pour $n = 2$ : $\sin\frac\pi2 = 1 = \frac22$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*Les fiches Exo7 « Congruence » et « Lemme chinois » (énoncés de V. Gritsenko, corrections de J.-F. Barraud), numéros 02 et 03 du dossier 30 - Cours gratuits.*

### Exercice 8 ★
*Exo7, fiche « Congruence », exercice 1 [002240] (extraits).*

Calculer $999 \times 1998 \bmod 1999$, puis $1997 \times 1998 \times 1999 \times 2000 \bmod 2001$, puis $10^{1000} \bmod 13$.

> [!success]- Corrigé
> - $1998 \equiv -1 \pmod{1999}$, donc $999 \times 1998 \equiv -999 \equiv 1000$.
> - Modulo $2001$, le produit vaut $(-4)(-3)(-2)(-1) = 24$.
> - $10 \equiv -3 \pmod{13}$ et $(-3)^3 = -27 \equiv -1$, donc $10^6 \equiv 1$. Comme $1000 = 6 \times 166 + 4$, $10^{1000} \equiv (-3)^4 = 81 \equiv 3$.

> [!warning]- À surveiller
> - Réflexe : remplacer chaque nombre par un représentant **petit**, éventuellement négatif.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, fiche « Congruence », exercice 3 [002242].*

En passant modulo un entier bien choisi, montrer que chacune des équations suivantes n'a aucune solution dans $\mathbb{Z}$.
1. $3x^2 + 2 = y^2$.
2. $x^2 + y^2 = 2003$, puis $x^2 + y^2 = 2004$.
3. $x^2 + y^2 + z^2 = 1999$.
4. $x^3 + y^3 + z^3 = 5$.
5. $x_1^4 + x_2^4 + \cdots + x_{15}^4 = 7936$.

> [!tip]- Indication
> Carrés modulo $3$, $4$ et $8$ ; cubes modulo $9$ ; puissances quatrièmes modulo $16$.

> [!success]- Corrigé
> 1. Modulo $3$ : $y^2 \equiv 2$, or les carrés modulo $3$ sont $0$ et $1$.
> 2. Les carrés modulo $4$ sont $0$ et $1$, donc $x^2 + y^2 \in \{0, 1, 2\}$ modulo $4$ ; or $2003 \equiv 3$. Pour $2004 \equiv 0 \pmod 4$ : $x$ et $y$ sont pairs, et $x'^2 + y'^2 = 501$. Comme $3 \mid 501$, modulo $3$ on obtient $x' \equiv y' \equiv 0$, donc $9 \mid 501$, ce qui est faux.
> 3. Les carrés modulo $8$ sont $0$, $1$, $4$ : une somme de trois d'entre eux n'est jamais $\equiv 7$, or $1999 \equiv 7 \pmod 8$.
> 4. Les cubes modulo $9$ sont $0$, $1$, $8$ ; les sommes de trois d'entre eux ne valent jamais $4$ ni $5$ modulo $9$.
> 5. Modulo $16$, une puissance quatrième vaut $0$ (nombre pair) ou $1$ (nombre impair). Comme $7936 = 16 \times 496 \equiv 0$ et qu'il y a au plus $15$ termes impairs, tous les $x_i$ sont pairs : $\sum y_i^4 = 496 = 16 \times 31$. De même, tous les $y_i$ sont pairs : $\sum z_i^4 = 31 \equiv 15 \pmod{16}$, donc les $15$ termes sont impairs. Or $15$ puissances quatrièmes impaires valent au moins $15$, et si l'une n'est pas $1$, au moins $14 + 81 > 31$ : impossible.

> [!warning]- À surveiller
> - Le choix du module : celui où les puissances concernées prennent **peu** de valeurs ($4$ ou $8$ pour les carrés, $9$ pour les cubes, $16$ pour les puissances quatrièmes).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★
*Exo7, fiche « Congruence », exercice 4 [002243].*

1. Trouver tous les éléments inversibles modulo $5$, $6$, $9$ et $11$, avec leurs inverses.
2. Trouver $107 \wedge 281$ et une relation de Bézout, par l'algorithme d'Euclide.
3. Trouver l'inverse de $107$ modulo $281$ et l'inverse de $281$ modulo $107$.

> [!success]- Corrigé
> 1. Les inversibles et leurs inverses :
>    - modulo $5$ : $1 \leftrightarrow 1$, $2 \leftrightarrow 3$, $4 \leftrightarrow 4$ ;
>    - modulo $6$ : $1$ et $5$, chacun son propre inverse ;
>    - modulo $9$ : $1 \leftrightarrow 1$, $2 \leftrightarrow 5$, $4 \leftrightarrow 7$, $8 \leftrightarrow 8$ ;
>    - modulo $11$ : $1 \leftrightarrow 1$, $2 \leftrightarrow 6$, $3 \leftrightarrow 4$, $5 \leftrightarrow 9$, $7 \leftrightarrow 8$, $10 \leftrightarrow 10$.
> 2. $281 = 2 \times 107 + 67$, $107 = 67 + 40$, $67 = 40 + 27$, $40 = 27 + 13$, $27 = 2 \times 13 + 1$ : $107 \wedge 281 = 1$. En remontant les calculs :
> $$1 = 27 - 2 \times 13 = \cdots = 8 \times 281 - 21 \times 107.$$
> 3. Modulo $281$ : $-21 \times 107 \equiv 1$, l'inverse de $107$ est $-21 \equiv 260$. Modulo $107$ : $8 \times 281 \equiv 1$, l'inverse de $281$ est $8$.

> [!warning]- À surveiller
> - Toujours vérifier la relation de Bézout obtenue : $8 \times 281 = 2248$ et $21 \times 107 = 2247$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★
*Exo7, fiche « Congruence », exercice 5 [002244] (extraits).*

Trouver toutes les solutions dans $\mathbb{Z}$ de $2x + 3 \equiv 10 \pmod{13}$, puis de $x^2 + 2x + 14 \equiv 0 \pmod{17}$.

> [!success]- Corrigé
> - $2x \equiv 7 \pmod{13}$, et l'inverse de $2$ est $7$ ($14 \equiv 1$) : $x \equiv 49 \equiv 10 \pmod{13}$.
> - $x^2 + 2x + 14 = (x + 1)^2 + 13$, donc l'équation s'écrit $(x + 1)^2 \equiv -13 \equiv 4 \pmod{17}$. Comme $\mathbb{Z}/17\mathbb{Z}$ est un corps, $(x + 1 - 2)(x + 1 + 2) \equiv 0$ donne $x + 1 \equiv \pm2$ : $x \equiv 1$ ou $x \equiv 14 \pmod{17}$.

> [!warning]- À surveiller
> - « Un produit nul implique un facteur nul » n'est vrai que modulo un **nombre premier** : modulo $8$, $x^2 \equiv 1$ a quatre solutions ($1, 3, 5, 7$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Congruence », exercice 6 [002245] : le petit théorème de Fermat (énoncé corrigé).*

Soit $p$ un nombre premier et $a$ un entier premier avec $p$.
1. Montrer que la suite $a, 2a, 3a, \dots, (p - 1)a$ modulo $p$ est une permutation de $1, 2, \dots, p - 1$ modulo $p$.
2. En déduire que $a^{p-1} \equiv 1 \pmod p$.
3. Montrer que si $m \equiv n \pmod{p - 1}$, alors $a^m \equiv a^n \pmod p$. La réciproque est-elle vraie ?

> [!success]- Corrigé
> 1. Les $ka$, $1 \leqslant k \leqslant p - 1$, sont non divisibles par $p$ (Gauss, ou parce que $p$ est premier). Ils sont deux à deux distincts modulo $p$ : $ka \equiv k'a$ donne $p \mid (k - k')a$, donc $p \mid k - k'$, donc $k = k'$. Ce sont donc $p - 1$ classes distinctes parmi les $p - 1$ classes non nulles.
> 2. En multipliant : $a^{p-1}(p - 1)! \equiv (p - 1)! \pmod p$, et $(p - 1)!$ est premier avec $p$, donc simplifiable.
> 3. Si $m = n + k(p - 1)$ avec $m, n \geqslant 0$, alors $a^m = a^n\left(a^{p-1}\right)^k \equiv a^n$. La réciproque est fausse : $2^3 = 8 \equiv 1 \pmod 7$, donc $2^1 \equiv 2^4 \pmod 7$, alors que $1 \not\equiv 4 \pmod 6$. Le bon énoncé est : $a^m \equiv a^n$ si et seulement si $m \equiv n$ modulo l'**ordre** de $a$.

> [!warning]- À surveiller
> - **Erreur dans la fiche Exo7** : sa question 1 affirme « $a^m \equiv a^n \pmod p$ si et seulement si $m \equiv n \pmod p$ », ce qui est faux (modulo $p$, et même modulo $p - 1$ pour le sens direct). L'énoncé ci-dessus est corrigé.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Congruence », exercice 7 [002246], question 3.*

Montrer que $13$ divise $2^{70} + 3^{70}$, et que $11$ divise $2^{129} + 3^{118}$.

> [!success]- Corrigé
> - Modulo $13$ : $2^{12} \equiv 3^{12} \equiv 1$ (Fermat) et $70 = 5 \times 12 + 10$, donc $2^{70} + 3^{70} \equiv 2^{10} + 3^{10}$. Or $2^{10} = 1024 \equiv 10$ et $3^3 = 27 \equiv 1$, donc $3^{10} \equiv 3$ : la somme vaut $13 \equiv 0$.
> - Modulo $11$ : $2^{10} \equiv 3^{10} \equiv 1$, donc $2^{129} \equiv 2^9$ et $3^{118} \equiv 3^8$. Or $2^5 = 32 \equiv -1$ donne $2^9 = 2^5 \cdot 2^4 \equiv -16 \equiv 6$, et $3^5 = 243 \equiv 1$ donne $3^8 \equiv 3^3 = 27 \equiv 5$ : la somme vaut $11 \equiv 0$.

> [!warning]- À surveiller
> - Réduire l'exposant modulo $p - 1$ (Fermat), puis chercher une petite puissance égale à $\pm1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Congruence », exercice 8 [002247] : le théorème de Wilson.*

Soit $p = 2m + 1$ un nombre premier impair. Montrer que :
1. $(p - 1)! \equiv -1 \pmod p$ ;
2. $(m!)^2 \equiv (-1)^{m+1} \pmod p$.

> [!tip]- Indication
> 1. Regrouper chaque élément de $(\mathbb{Z}/p\mathbb{Z})^*$ avec son inverse. Quels éléments sont leur propre inverse ?

> [!success]- Corrigé
> 1. Dans le corps $\mathbb{Z}/p\mathbb{Z}$, $x^2 = \bar1$ équivaut à $(x - \bar1)(x + \bar1) = \bar0$, soit $x = \pm\bar1$ : seuls $\bar1$ et $-\bar1$ sont leur propre inverse. Les autres éléments non nuls se regroupent par paires $\{x, x^{-1}\}$ de produit $\bar1$. Le produit de tous les éléments non nuls vaut donc $\bar1 \cdot (-\bar1) = -\bar1$.
> 2. $(p - 1)! = \prod_{k=1}^m k \times \prod_{k=1}^m(p - k) \equiv \prod_{k=1}^m k \times \prod_{k=1}^m(-k) = (-1)^m(m!)^2$. Avec 1 : $(m!)^2 \equiv (-1)^m \cdot (-1) = (-1)^{m+1}$.

> [!warning]- À surveiller
> - La réciproque est vraie aussi : si $n \geqslant 2$ vérifie $(n - 1)! \equiv -1 \pmod n$, alors $n$ est premier (un diviseur $d$ de $n$ avec $1 < d < n$ diviserait $(n - 1)!$ et $(n - 1)! + 1$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★★
*Exo7, fiche « Congruence », exercice 9 [002248].*

Soit $p > 2$ un nombre premier.
1. Soit $a$ premier avec $p$. On suppose que $x^2 \equiv a \pmod p$ a une solution. Montrer que $a^{(p-1)/2} \equiv 1 \pmod p$.
2. Montrer que $x^2 \equiv -1 \pmod p$ a une solution si et seulement si $p \equiv 1 \pmod 4$.

> [!success]- Corrigé
> 1. Si $a \equiv x^2$, alors $p \nmid x$ et $a^{(p-1)/2} \equiv x^{p-1} \equiv 1$ par Fermat.
> 2. Si $x^2 \equiv -1$, alors par 1, $(-1)^{(p-1)/2} \equiv 1$. Comme $p > 2$, $-1 \not\equiv 1$, donc $\frac{p-1}{2}$ est pair : $p \equiv 1 \pmod 4$. Réciproquement, si $p = 4k + 1$, avec $m = \frac{p-1}{2} = 2k$, l'exercice précédent donne $(m!)^2 \equiv (-1)^{2k+1} = -1$ : $x = m!$ convient.

> [!warning]- À surveiller
> - Exemple : $p = 13$, $m = 6$, $6! = 720 \equiv 5$ et $5^2 = 25 \equiv -1 \pmod{13}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Lemme chinois », exercices 2 [002301], 4 [002303] (question 2) et 5 [002304].*

1. Résoudre le système $x \equiv 1 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 4 \pmod 7$, $x \equiv 2 \pmod{11}$.
2. Résoudre le système $x \equiv 997 \pmod{2001}$, $x \equiv 998 \pmod{2002}$, $x \equiv 999 \pmod{2003}$.
3. Trouver le reste de la division de $2^{6754}$ par $1155 = 3 \cdot 5 \cdot 7 \cdot 11$.
4. Quels sont les restes de $10^{100}$ modulo $13$, modulo $19$, puis modulo $247 = 13 \cdot 19$ ? En déduire que $10^{99} + 1$ est un multiple de $247$.

> [!success]- Corrigé
> 1. Les deux premières congruences donnent $x \equiv 13 \pmod{15}$. Avec la troisième : $x = 13 + 15t \equiv 4 \pmod 7$ donne $t \equiv 5$, soit $x \equiv 88 \pmod{105}$. Avec la dernière : $88 + 105t \equiv 2 \pmod{11}$, soit $6t \equiv 2$, donc $t \equiv 4$ (l'inverse de $6$ est $2$). Solution : $x \equiv 508 \pmod{1155}$.
> 2. $2001$, $2002$, $2003$ sont deux à deux premiers entre eux (deux consécutifs le sont, et $2001$, $2003$ sont impairs, de différence $2$). Or $997 = 2001 - 1004$, $998 = 2002 - 1004$, $999 = 2003 - 1004$ : $x = -1004$ convient. Les solutions sont les $x \equiv -1004$ modulo $2001 \cdot 2002 \cdot 2003 = 8\,024\,022\,006$.
> 3. Par Fermat, on réduit l'exposant :
>    - modulo $3$ : $2^2 \equiv 1$ et $6754$ est pair, donc $1$ ;
>    - modulo $5$ : $2^4 \equiv 1$, $6754 \equiv 2 \pmod 4$, donc $4$ ;
>    - modulo $7$ : $2^3 \equiv 1$, $6754 \equiv 1 \pmod 3$, donc $2$ ;
>    - modulo $11$ : $2^{10} \equiv 1$, $6754 \equiv 4 \pmod{10}$, donc $16 \equiv 5$.
>
>    Par les restes chinois, l'unique solution modulo $1155$ est $709$ : le reste est $709$.
> 4. Modulo $13$ : $10^{12} \equiv 1$ et $100 = 96 + 4$, donc $10^{100} \equiv 10^4 \equiv 3 \equiv -10$. Modulo $19$ : $10^{18} \equiv 1$ et $100 = 90 + 10$, donc $10^{100} \equiv 10^{10} \equiv 9 \equiv -10$. Par les restes chinois, $10^{100} \equiv -10 \pmod{247}$, de reste $237$. Comme $10$ est premier avec $247$, on simplifie : $10^{99} \equiv -1$, donc $247 \mid 10^{99} + 1$.

> [!warning]- À surveiller
> - Vérifier la solution d'un système en recalculant chaque reste : $709 = 3 \cdot 236 + 1 = 5 \cdot 141 + 4 = 7 \cdot 101 + 2 = 11 \cdot 64 + 5$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Le problème « anneau $\mathbb{Z}/n\mathbb{Z}$ » de 2012, puis l'indicatrice d'Euler dans les suites de Farey (2019).*

**CAPES 2012, épreuve 2, problème 1 : anneau $(\mathbb{Z}/n\mathbb{Z}, +, \times)$ (questions 1 à 4 et 6 à 8 ; la question 5, d'algorithmique, est laissée de côté).** Sujet complet : [[20 - Annales PDF/2012 - Épreuve 2.pdf|2012, épreuve 2]], pages 2 et 3. Pour $n > 1$, on note $I_n$ l'ensemble des éléments inversibles de l'anneau $\mathbb{Z}/n\mathbb{Z}$ et $N_n$ celui des éléments non inversibles. Dans un groupe fini, l'ordre de $a$ est noté $\omega(a)$ ; un groupe $G$ est cyclique si et seulement s'il existe $a \in G$ avec $\omega(a) = \operatorname{card}G$. On dit que $n$ est **primaire** s'il existe $p$ premier et $\alpha \in \mathbb{N}^*$ tels que $n = p^\alpha$.

### Exercice 17 ★★★ (annale 2012, problème 1)
1. (Q1) Soient $a \in \mathbb{Z}$ et $n > 1$. Démontrer que $\bar a$ est inversible dans $\mathbb{Z}/n\mathbb{Z}$ si et seulement si $a \wedge n = 1$.
2. (Q2) Montrer que $(I_n, \times)$ est un groupe commutatif.
3. (Q3–Q4) Sans justification, énumérer dans un tableau les éléments de $I_{10}$ avec leurs ordres. Ce groupe est-il cyclique ? Même question pour $I_{12}$.
4. (Q6) Soit $n > 1$ non primaire.
   - (6.1) Établir qu'il existe $n_1$, $n_2$ tels que $n = n_1n_2$, $1 < n_1 < n$ et $n_1 \wedge n_2 = 1$.
   - (6.2) Montrer que $(n_1 + n_2) \wedge n = 1$.
   - (6.3) Établir que $\bar n_1 \in N_n$ et $\bar n_2 \in N_n$.
5. (Q7) Soit $p$ premier et $\alpha \in \mathbb{N}^*$. Prouver que, pour $k \in \mathbb{Z}$, $\bar k \in N_{p^\alpha}$ si et seulement si $p \mid k$.
6. (Q8) Soit $n > 1$. Démontrer que $N_n$ est un sous-groupe de $(\mathbb{Z}/n\mathbb{Z}, +)$ si et seulement si $n$ est primaire.

> [!success]- Corrigé
> 1. $\bar a$ est inversible si et seulement s'il existe $u$ avec $au \equiv 1 \pmod n$, c'est-à-dire s'il existe $u, v$ avec $au + nv = 1$ : c'est équivalent à $a \wedge n = 1$ par le théorème de Bézout.
> 2. $\bar1 \in I_n$ ; si $\bar a, \bar b \in I_n$, alors $\bar a\bar b$ est inversible d'inverse $\bar b^{-1}\bar a^{-1}$ ; l'inverse de $\bar a$ est inversible. La multiplication est associative et commutative dans l'anneau : $(I_n, \times)$ est un groupe commutatif.
> 3. Les deux tableaux :
>
> | $x \in I_{10}$ | $\bar1$ | $\bar3$ | $\bar7$ | $\bar9$ |
> |---|---|---|---|---|
> | $\omega(x)$ | $1$ | $4$ | $4$ | $2$ |
>
> | $x \in I_{12}$ | $\bar1$ | $\bar5$ | $\bar7$ | $\overline{11}$ |
> |---|---|---|---|---|
> | $\omega(x)$ | $1$ | $2$ | $2$ | $2$ |
>
>    $I_{10}$ est cyclique, engendré par $\bar3$. $I_{12}$ ne l'est pas : aucun élément n'est d'ordre $4$.
> 4. Le cas non primaire.
>    - (6.1) $n$ a au moins deux facteurs premiers : $n = p_1^{\alpha_1}\cdots p_r^{\alpha_r}$ avec $r \geqslant 2$. On prend $n_1 = p_1^{\alpha_1}$ et $n_2 = \frac{n}{n_1}$ : $1 < n_1 < n$ et $n_1 \wedge n_2 = 1$.
>    - (6.2) Soit $p$ premier divisant $n = n_1n_2$ : il divise $n_1$ ou $n_2$, mais pas les deux. S'il divise $n_1$ sans diviser $n_2$, il ne divise pas $n_1 + n_2$ ; de même dans l'autre cas. Donc $n$ et $n_1 + n_2$ n'ont aucun facteur premier commun.
>    - (6.3) $n_1 \wedge n = n_1 \neq 1$ et $n_2 \wedge n = n_2 \neq 1$ : par 1, ils ne sont pas inversibles.
> 5. $k \wedge p^\alpha$ est une puissance de $p$ ; elle vaut $1$ si et seulement si $p \nmid k$. Donc $\bar k \notin I_{p^\alpha}$ si et seulement si $p \mid k$.
> 6. Si $n = p^\alpha$, par 5, $N_n$ est l'ensemble des classes des multiples de $p$, qui contient $\bar0$ et est stable par différence : c'est un sous-groupe. Si $n$ n'est pas primaire, $\bar n_1$ et $\bar n_2$ sont dans $N_n$ (6.3), mais leur somme est inversible (6.2 et 1) : $N_n$ n'est pas stable par addition.

> [!warning]- À surveiller
> - En 5, on lit aussi $\operatorname{card}N_{p^\alpha} = p^{\alpha - 1}$, d'où $\varphi(p^\alpha) = p^\alpha - p^{\alpha - 1}$.
> - Le résultat général (hors programme mais à connaître) : $I_n$ est cyclique si et seulement si $n \in \{2, 4, p^\alpha, 2p^\alpha\}$ avec $p$ premier impair ; on le vérifie ici sur $10 = 2 \cdot 5$ et $12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 2, problème 2, questions VII et XII : suites de Farey et indicatrice d'Euler.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 2.pdf|2019, épreuve 2]], pages 5 et 6. Pour $n \geqslant 1$, la **suite de Farey** $F_n$ est la suite, rangée dans l'ordre croissant, des rationnels de $[0, 1]$ dont la forme irréductible a un dénominateur au plus $n$. Par exemple $F_3 = \left(\frac01, \frac13, \frac12, \frac23, \frac11\right)$. On note $f_n$ le nombre de termes de $F_n$, et $\varphi(n) = \operatorname{card}\{k \in [\![1, n]\!],\ k \wedge n = 1\}$.

### Exercice 18 ★★ (annale 2019, questions VII et XII)
1. (VII) Déterminer $F_4$, $F_5$ et $F_6$.
2. (XII) Montrer que, pour tout $n \geqslant 1$, $f_n = 1 + \sum_{k=1}^n\varphi(k)$. Vérifier sur $n = 4, 5, 6$.

> [!success]- Corrigé
> 1. On ajoute à chaque étape les fractions irréductibles de nouveau dénominateur :
>    - $F_4 = \left(0, \frac14, \frac13, \frac12, \frac23, \frac34, 1\right)$ ;
>    - $F_5 = \left(0, \frac15, \frac14, \frac13, \frac25, \frac12, \frac35, \frac23, \frac34, \frac45, 1\right)$ ;
>    - $F_6$ s'obtient en ajoutant $\frac16$ et $\frac56$ à $F_5$.
> 2. Chaque terme de $F_n$ s'écrit de façon unique $\frac ab$ sous forme irréductible, avec $1 \leqslant b \leqslant n$, $0 \leqslant a \leqslant b$ et $a \wedge b = 1$. Pour $b = 1$ : $a \in \{0, 1\}$, deux termes. Pour $b \geqslant 2$ : $a = 0$ et $a = b$ sont exclus (car $0 \wedge b = b \wedge b = b \neq 1$), il reste les $a \in [\![1, b - 1]\!]$ premiers avec $b$, au nombre de $\varphi(b)$. Donc
> $$f_n = 2 + \sum_{b=2}^n\varphi(b) = 1 + \sum_{b=1}^n\varphi(b),$$
>    car $\varphi(1) = 1$. Vérification : $f_4 = 1 + (1 + 1 + 2 + 2) = 7$, $f_5 = 7 + \varphi(5) = 11$, $f_6 = 11 + \varphi(6) = 13$.

> [!warning]- À surveiller
> - Compter des fractions irréductibles revient toujours à compter des **numérateurs premiers avec le dénominateur** : c'est la définition même de $\varphi$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
