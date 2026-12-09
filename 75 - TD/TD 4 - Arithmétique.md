---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 4"
---

# TD 4 — Arithmétique

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/04 - Arithmétique des entiers|Thème 4 — Arithmétique des entiers]] · même thème : TD 34.

**Cours** : [[15 - Notes de cours/04 - Arithmétique des entiers/01 - Divisibilité, PGCD, PPCM et algorithme d'Euclide|Divisibilité, PGCD, Euclide]] · [[15 - Notes de cours/04 - Arithmétique des entiers/02 - Nombres premiers|Nombres premiers]] · [[15 - Notes de cours/04 - Arithmétique des entiers/04 - Congruences et anneaux Z-nZ|Congruences]] · [[15 - Notes de cours/04 - Arithmétique des entiers/05 - Restes chinois et petit théorème de Fermat|Fermat]] · livre Exo7 Algèbre, chapitre 4.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Division euclidienne** : pour $a \in \mathbb{Z}$, $b \geqslant 1$, il existe un unique couple $(q, r)$ avec $a = bq + r$ et $0 \leqslant r < b$.
>
> **PGCD** : $\operatorname{pgcd}(a, b) = \operatorname{pgcd}(b, r)$ (algorithme d'Euclide : le dernier reste non nul). **Bézout** : il existe $u, v \in \mathbb{Z}$ avec $au + bv = \operatorname{pgcd}(a, b)$, obtenus en « remontant » Euclide. Corollaire : $a$ et $b$ sont premiers entre eux $\iff$ il existe $u, v$ avec $au + bv = 1$.
> - **Gauss** : si $a \mid bc$ et $\operatorname{pgcd}(a, b) = 1$, alors $a \mid c$. **Euclide** : si $p$ premier divise $bc$, il divise $b$ ou $c$.
> - $ax + by = c$ a des solutions entières $\iff \operatorname{pgcd}(a, b) \mid c$ ; si $(x_0, y_0)$ est une solution et $d = \operatorname{pgcd}(a, b)$, les solutions sont $\left(x_0 + k\frac bd,\ y_0 - k\frac ad\right)$, $k \in \mathbb{Z}$.
> - $\operatorname{pgcd}(a, b) \times \operatorname{ppcm}(a, b) = |ab|$.
>
> **Nombres premiers** : décomposition unique $n = p_1^{\alpha_1}\cdots p_r^{\alpha_r}$ ; pgcd = plus petits exposants, ppcm = plus grands ; nombre de diviseurs $(\alpha_1 + 1)\cdots(\alpha_r + 1)$ ; il y en a une infinité.
>
> **Congruences** : $a \equiv b \pmod n \iff n \mid a - b$ ; compatibles avec $+$ et $\times$ (donc avec les puissances), **pas** avec la division. $ax \equiv b \pmod n$ avec $\operatorname{pgcd}(a, n) = 1$ : multiplier par l'inverse de $a$ modulo $n$ (Bézout).
> - **Petit théorème de Fermat** : $p$ premier, $a^p \equiv a \pmod p$ ; si $p \nmid a$, $a^{p-1} \equiv 1 \pmod p$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 4 d'Exo7, avec des corrigés rédigés pour toi (toutes les valeurs ont été vérifiées par calcul).*

**§ 1 — Division euclidienne et pgcd**

### Exercice 1 ★
*Exo7, chapitre 4, mini-exercices du § 1, n° 1.*

Écrire la division euclidienne de $111\,111$ par $2026$.

> [!success]- Corrigé
> $2026 \times 54 = 109\,404$ et $111\,111 - 109\,404 = 1707$, avec $0 \leqslant 1707 < 2026$. Donc $111\,111 = 2026 \times 54 + 1707$ : quotient $54$, reste $1707$.

> [!warning]- À surveiller
> - Toujours vérifier $0 \leqslant r < b$ : c'est ce qui rend la division **unique**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7, chapitre 4, mini-exercices du § 1, n° 2.*

Montrer qu'un diviseur positif de $10\,008$ et de $10\,014$ appartient nécessairement à $\{1, 2, 3, 6\}$.

> [!tip]- Indication
> Un diviseur commun divise aussi la **différence**.

> [!success]- Corrigé
> Soit $d > 0$ divisant $10\,008$ et $10\,014$. Alors $d$ divise $10\,014 - 10\,008 = 6$, donc $d \in \{1, 2, 3, 6\}$. (Réciproquement ces quatre nombres conviennent : $10\,008 = 6 \times 1668$ et $10\,014 = 6 \times 1669$.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exo7, chapitre 4, mini-exercices du § 1, n° 3.*

Calculer $\operatorname{pgcd}(560, 133)$, $\operatorname{pgcd}(12\,121, 789)$, $\operatorname{pgcd}(99\,999, 1110)$.

> [!success]- Corrigé
> Algorithme d'Euclide :
> - $560 = 133 \times 4 + 28$ ; $133 = 28 \times 4 + 21$ ; $28 = 21 \times 1 + 7$ ; $21 = 7 \times 3 + 0$ : $\operatorname{pgcd}(560, 133) = 7$.
> - $12\,121 = 789 \times 15 + 286$ ; $789 = 286 \times 2 + 217$ ; $286 = 217 + 69$ ; $217 = 69 \times 3 + 10$ ; $69 = 10 \times 6 + 9$ ; $10 = 9 + 1$ : $\operatorname{pgcd} = 1$.
> - $99\,999 = 1110 \times 90 + 99$ ; $1110 = 99 \times 11 + 21$ ; $99 = 21 \times 4 + 15$ ; $21 = 15 + 6$ ; $15 = 6 \times 2 + 3$ ; $6 = 3 \times 2$ : $\operatorname{pgcd} = 3$.

> [!warning]- À surveiller
> - Le pgcd est le **dernier reste non nul**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exo7, chapitre 4, mini-exercices du § 1, n° 4.*

Trouver tous les entiers $1 \leqslant a \leqslant 50$ tels que $a$ et $50$ soient premiers entre eux. Même question avec $52$.

> [!success]- Corrigé
> - $50 = 2 \times 5^2$ : $a$ ne doit être divisible ni par $2$ ni par $5$. Ce sont 1, 3, 7, 9, 11, 13, 17, 19, 21, 23, 27, 29, 31, 33, 37, 39, 41, 43, 47, 49 ($20$ entiers).
> - $52 = 2^2 \times 13$ : $a$ ni pair ni multiple de $13$, parmi $1, \ldots, 52$ : les impairs sauf $13$ et $39$, soit 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 41, 43, 45, 47, 49, 51 ($24$ entiers).

> [!warning]- À surveiller
> - Premier avec $n$ $\iff$ ne partager **aucun** facteur premier de $n$ : on décompose $n$ d'abord.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Théorème de Bézout**

### Exercice 5 ★★
*Exo7, chapitre 4, mini-exercices du § 2, n° 1.*

Calculer les coefficients de Bézout correspondant à $\operatorname{pgcd}(560, 133)$ et $\operatorname{pgcd}(12\,121, 789)$.

> [!tip]- Indication
> Reprends l'algorithme d'Euclide de l'exercice 3 et remonte-le, du dernier reste non nul jusqu'à la première ligne.

> [!success]- Corrigé
> - $7 = 28 - 21 = 28 - (133 - 4 \times 28) = 5 \times 28 - 133 = 5(560 - 4 \times 133) - 133 = 5 \times 560 - 21 \times 133$. Vérification : $2800 - 2793 = 7$ ✓.
> - En remontant de même : $1 = -80 \times 12\,121 + 1229 \times 789$. Vérification : $-969\,680 + 969\,681 = 1$ ✓.

> [!warning]- À surveiller
> - Les coefficients ne sont **pas uniques** : $(5 + 19k, -21 - 80k)$ conviennent aussi. On vérifie toujours le résultat.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★
*Exo7, chapitre 4, mini-exercices du § 2, n° 2.*

Montrer à l'aide d'un corollaire du théorème de Bézout que $\operatorname{pgcd}(a, a + 1) = 1$.

> [!success]- Corrigé
> $(a + 1) \times 1 + a \times (-1) = 1$. Il existe donc $u, v$ entiers avec $au + (a + 1)v = 1$ : par le corollaire de Bézout, $a$ et $a + 1$ sont premiers entre eux.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, chapitre 4, mini-exercices du § 2, n° 3.*

Résoudre les équations : $407x + 129y = 1$ ; $720x + 54y = 6$ ; $216x + 92y = 8$.

> [!tip]- Indication
> Calcule d'abord le pgcd : s'il ne divise pas le second membre, il n'y a pas de solution. Sinon, divise tout par le pgcd, trouve une solution particulière (Bézout), puis la solution générale.

> [!success]- Corrigé
> - $\operatorname{pgcd}(407, 129) = 1$ ; Bézout donne $407 \times (-58) + 129 \times 183 = 1$. Solutions : $(x, y) = (-58 + 129k,\ 183 - 407k)$, $k \in \mathbb{Z}$.
> - $\operatorname{pgcd}(720, 54) = 18$ ne divise pas $6$ : **aucune solution** (le membre de gauche est toujours multiple de $18$).
> - $\operatorname{pgcd}(216, 92) = 4$ divise $8$ ; on se ramène à $54x + 23y = 2$. Solution particulière $(6, -14)$ ($324 - 322 = 2$). Solutions : $(x, y) = (6 + 23k,\ -14 - 54k)$, $k \in \mathbb{Z}$.

> [!warning]- À surveiller
> - Pour la solution générale : si $ax + by = c$ et $ax_0 + by_0 = c$, alors $a(x - x_0) = -b(y - y_0)$, puis **Gauss** (après division par le pgcd) donne la forme des solutions. Il faut le rédiger.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, chapitre 4, mini-exercices du § 2, n° 4.*

Trouver les couples $(a, b)$ d'entiers naturels vérifiant $\operatorname{pgcd}(a, b) = 12$ et $\operatorname{ppcm}(a, b) = 360$.

> [!tip]- Indication
> Écris $a = 12a'$, $b = 12b'$ avec $\operatorname{pgcd}(a', b') = 1$, et utilise $\operatorname{pgcd} \times \operatorname{ppcm} = ab$.

> [!success]- Corrigé
> $a = 12a'$, $b = 12b'$ avec $a', b'$ premiers entre eux, et $ab = 12 \times 360$ donne $a'b' = 30 = 2 \times 3 \times 5$. Les décompositions en deux facteurs premiers entre eux sont $(1, 30), (2, 15), (3, 10), (5, 6)$ et leurs symétriques. D'où
> $$(a, b) \in \{(12, 360), (24, 180), (36, 120), (60, 72)\}$$
> et les couples symétriques $(360, 12)$, $(180, 24)$, $(120, 36)$, $(72, 60)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Nombres premiers**

### Exercice 9 ★★
*Exo7, chapitre 4, mini-exercices du § 3, n° 1.*

Montrer que $n! + 1$ n'est divisible par aucun des entiers $2, 3, \ldots, n$. Est-ce toujours un nombre premier ?

> [!success]- Corrigé
> Soit $k \in ⟦2, n⟧$. Alors $k \mid n!$ ; si $k$ divisait $n! + 1$, il diviserait la différence $1$, impossible car $k \geqslant 2$.
> **Non**, ce n'est pas toujours premier : $4! + 1 = 25 = 5^2$ (et $5! + 1 = 121 = 11^2$). Ses facteurs premiers sont seulement tous $> n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★
*Exo7, chapitre 4, mini-exercices du § 3, n° 2.*

Trouver tous les nombres premiers $\leqslant 103$.

> [!tip]- Indication
> Crible d'Ératosthène : il suffit de rayer les multiples de $2, 3, 5, 7$, car $11^2 = 121 > 103$.

> [!success]- Corrigé
> 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103 ($27$ nombres premiers).

> [!warning]- À surveiller
> - Un entier $n$ non premier a un diviseur premier $\leqslant \sqrt n$ : c'est ce qui justifie de s'arrêter à $7$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★
*Exo7, chapitre 4, mini-exercices du § 3, n° 3 et 4.*

1. Décomposer $a = 2340$ et $b = 15\,288$ en facteurs premiers. Calculer leur pgcd et leur ppcm.
2. Décomposer $48\,400$ en produit de facteurs premiers. Combien $48\,400$ admet-il de diviseurs ?

> [!success]- Corrigé
> 1. $2340 = 2^2 \times 3^2 \times 5 \times 13$ et $15\,288 = 2^3 \times 3 \times 7^2 \times 13$. Plus petits exposants : $\operatorname{pgcd} = 2^2 \times 3 \times 13 = 156$. Plus grands : $\operatorname{ppcm} = 2^3 \times 3^2 \times 5 \times 7^2 \times 13 = 229\,320$.
> 2. $48\,400 = 2^4 \times 5^2 \times 11^2$. Un diviseur positif s'écrit $2^i5^j11^k$ avec $0 \leqslant i \leqslant 4$, $0 \leqslant j, k \leqslant 2$ : $5 \times 3 \times 3 = 45$ diviseurs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, chapitre 4, mini-exercices du § 3, n° 5.*

Soient $a, b \geqslant 1$. À l'aide de la décomposition en facteurs premiers, redémontrer la formule $\operatorname{pgcd}(a, b) \times \operatorname{ppcm}(a, b) = a \times b$.

> [!success]- Corrigé
> Écrivons $a = \prod p_i^{\alpha_i}$ et $b = \prod p_i^{\beta_i}$ sur les mêmes nombres premiers (exposants éventuellement nuls). Alors $\operatorname{pgcd}(a, b) = \prod p_i^{\min(\alpha_i, \beta_i)}$ et $\operatorname{ppcm}(a, b) = \prod p_i^{\max(\alpha_i, \beta_i)}$. Comme $\min(\alpha, \beta) + \max(\alpha, \beta) = \alpha + \beta$ :
> $$\operatorname{pgcd} \times \operatorname{ppcm} = \prod p_i^{\alpha_i + \beta_i} = ab.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Congruences**

### Exercice 13 ★★
*Exo7, chapitre 4, mini-exercices du § 4, n° 1.*

Calculer les restes modulo $10$ de $122 + 455$, $122 \times 455$, $122^{455}$. Mêmes calculs modulo $11$, puis modulo $12$.

> [!tip]- Indication
> Réduis d'abord $122$ et $455$ modulo $n$. Pour la puissance, cherche une puissance de la base qui vaut $1$ (ou qui revient périodiquement).

> [!success]- Corrigé
> - **Modulo 10** : $122 \equiv 2$, $455 \equiv 5$ ; somme $\equiv 7$, produit $\equiv 10 \equiv 0$. Les puissances de $2$ modulo $10$ valent $2, 4, 8, 6, 2, \ldots$ (période $4$) ; $455 = 4 \times 113 + 3$, donc $122^{455} \equiv 2^3 = 8$.
> - **Modulo 11** : $122 \equiv 1$, $455 \equiv 4$ ; somme $\equiv 5$, produit $\equiv 4$, puissance $\equiv 1^{455} = 1$.
> - **Modulo 12** : $122 \equiv 2$, $455 \equiv 11$ ; somme $\equiv 13 \equiv 1$, produit $\equiv 22 \equiv 10$. Pour la puissance : $2^2 = 4$, $2^3 = 8$, $2^4 = 16 \equiv 4$ ; à partir de $2^2$, les puissances alternent $4, 8, 4, 8, \ldots$ (exposant pair : $4$, impair : $8$). $455$ est impair, donc $122^{455} \equiv 8$.

> [!warning]- À surveiller
> - On réduit la **base** modulo $n$, jamais l'exposant modulo $n$ (on peut réduire l'exposant modulo la période).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★
*Exo7, chapitre 4, mini-exercices du § 4, n° 2.*

Prouver qu'un entier est divisible par $3$ si et seulement si la somme de ses chiffres est divisible par $3$.

> [!success]- Corrigé
> Soit $n = \sum_{k=0}^{m} c_k10^k$ son écriture décimale. Comme $10 \equiv 1 \pmod 3$, $10^k \equiv 1$ et donc $n \equiv \sum c_k \pmod 3$. Ainsi $3 \mid n \iff 3 \mid \sum c_k$.
> *(Même preuve modulo $9$, puisque $10 \equiv 1 \pmod 9$.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, chapitre 4, mini-exercices du § 4, n° 3 et 4.*

Calculer $3^{10} \pmod{23}$, puis $3^{100} \pmod{23}$.

> [!tip]- Indication
> Calcule les puissances de proche en proche : $3^3 = 27 \equiv 4$. Puis cherche une puissance de $3$ égale à $1$ modulo $23$.

> [!success]- Corrigé
> $3^3 = 27 \equiv 4$, $3^6 \equiv 16$, $3^9 \equiv 64 \equiv 18$, $3^{10} \equiv 54 \equiv 8 \pmod{23}$.
> Puis $3^{11} \equiv 24 \equiv 1 \pmod{23}$. Comme $100 = 11 \times 9 + 1$ : $3^{100} = (3^{11})^9 \times 3 \equiv 3 \pmod{23}$.
> *(Fermat donne seulement $3^{22} \equiv 1$ ; ici on a trouvé mieux, $3^{11} \equiv 1$.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, chapitre 4, mini-exercices du § 4, n° 5.*

Résoudre les équations $3x \equiv 4 \pmod 7$ et $4x \equiv 14 \pmod{30}$.

> [!tip]- Indication
> 1. Trouve l'inverse de $3$ modulo $7$. 2. $4$ n'est pas inversible modulo $30$ : traduis $4x \equiv 14 \pmod{30}$ en une égalité $4x = 14 + 30k$ et simplifie par $2$.

> [!success]- Corrigé
> 1. $3 \times 5 = 15 \equiv 1 \pmod 7$ : l'inverse de $3$ est $5$. En multipliant par $5$ : $x \equiv 20 \equiv 6 \pmod 7$. Solutions : $x = 6 + 7k$, $k \in \mathbb{Z}$.
> 2. $4x \equiv 14 \pmod{30} \iff 4x = 14 + 30k \iff 2x = 7 + 15k \iff 2x \equiv 7 \pmod{15}$. L'inverse de $2$ modulo $15$ est $8$ ($16 \equiv 1$) : $x \equiv 56 \equiv 11 \pmod{15}$. Solutions : $x = 11 + 15k$ (soit $x \equiv 11$ ou $26 \pmod{30}$).

> [!warning]- À surveiller
> - On ne « divise » pas une congruence : $4x \equiv 14 \pmod{30}$ ne donne pas $2x \equiv 7 \pmod{30}$ mais $\pmod{15}$ (on divise **aussi** le module).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiche Exo7 « Arithmétique dans ℤ »

*Énoncés de la fiche officielle Exo7 « Arithmétique dans ℤ » (fic00006, 18 exercices). Corrigés rédigés pour toi. Pour aller plus loin, ton coffre contient aussi les fiches* [[30 - Cours gratuits/02 - Exo7 - Congruences (exercices).pdf|Congruences]] *et* [[30 - Cours gratuits/03 - Exo7 - Lemme chinois (exercices).pdf|Lemme chinois]] *(avec leurs corrections).*

### Exercice 17 ★
*Exo7, fiche « Arithmétique dans ℤ », exercice 1.*

Sachant que l'on a $96\,842 = 256 \times 375 + 842$, déterminer, sans faire la division, le reste de la division du nombre $96\,842$ par chacun des nombres $256$ et $375$.

> [!success]- Corrigé
> L'égalité donnée n'est pas une division euclidienne ($842$ dépasse $256$ et $375$). On réduit $842$ :
> - par $256$ : $842 = 3 \times 256 + 74$, donc $96\,842 = 256 \times 378 + 74$ : reste $74$ ;
> - par $375$ : $842 = 2 \times 375 + 92$, donc $96\,842 = 375 \times 258 + 92$ : reste $92$.

> [!warning]- À surveiller
> - Une écriture $a = bq + r$ n'est **la** division euclidienne que si $0 \leqslant r < b$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 2.*

Montrer que pour tout $n \in \mathbb{N}$ : $n(n + 1)(n + 2)(n + 3)$ est divisible par $24$, et $n(n + 1)(n + 2)(n + 3)(n + 4)$ est divisible par $120$.

> [!tip]- Indication
> Fais le lien avec un coefficient binomial : $\frac{n(n+1)(n+2)(n+3)}{4!}$.

> [!success]- Corrigé
> $\frac{n(n + 1)(n + 2)(n + 3)}{24} = \binom{n + 3}{4}$ est un entier (nombre de parties à $4$ éléments d'un ensemble à $n + 3$ éléments ; pour $n = 0$ il vaut $0$). De même $\frac{n(n + 1)\cdots(n + 4)}{120} = \binom{n + 4}{5} \in \mathbb{N}$.
> *(Autre preuve pour 24 : parmi 4 entiers consécutifs, il y a un multiple de 4, un autre nombre pair, et un multiple de 3 ; $8 \times 3 = 24$ avec $\operatorname{pgcd}(8, 3) = 1$.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★
*Exo7, fiche « Arithmétique dans ℤ », exercice 3.*

Montrer que si $n$ est un entier naturel somme de deux carrés d'entiers, alors le reste de la division euclidienne de $n$ par $4$ n'est jamais égal à $3$.

> [!success]- Corrigé
> Un carré est congru à $0$ ou $1$ modulo $4$ : $(2k)^2 = 4k^2$ et $(2k + 1)^2 = 4(k^2 + k) + 1$. Donc $a^2 + b^2 \equiv 0, 1$ ou $2 \pmod 4$, jamais $3$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★
*Exo7, fiche « Arithmétique dans ℤ », exercice 4.*

Démontrer que le nombre $7^n + 1$ est divisible par $8$ si $n$ est impair ; dans le cas $n$ pair, donner le reste de sa division par $8$.

> [!success]- Corrigé
> $7 \equiv -1 \pmod 8$, donc $7^n + 1 \equiv (-1)^n + 1 \pmod 8$. Si $n$ est impair : $\equiv 0$, divisible par $8$. Si $n$ est pair : $\equiv 2$, reste $2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 5.*

Trouver le reste de la division par $13$ du nombre $100^{1000}$.

> [!tip]- Indication
> Réduis $100$ modulo $13$, puis utilise le petit théorème de Fermat ($13$ est premier).

> [!success]- Corrigé
> $100 = 7 \times 13 + 9$, donc $100 \equiv 9 \pmod{13}$. Fermat : $9^{12} \equiv 1 \pmod{13}$. Or $1000 = 12 \times 83 + 4$, donc $100^{1000} \equiv 9^4 \pmod{13}$. Puis $9^2 = 81 \equiv 3$ et $9^4 \equiv 9$. **Reste $9$.**

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 6.*

1. Montrer que le reste de la division euclidienne par $8$ du carré de tout nombre impair est $1$.
2. Montrer de même que tout nombre pair vérifie $x^2 \equiv 0 \pmod 8$ ou $x^2 \equiv 4 \pmod 8$.
3. Soient $a, b, c$ trois entiers impairs. Déterminer le reste modulo $8$ de $a^2 + b^2 + c^2$ et celui de $2(ab + bc + ca)$.
4. En déduire que ces deux nombres ne sont pas des carrés, puis que $ab + bc + ca$ non plus.

> [!tip]- Indication
> 3. Pour le second, développe $(a + b + c)^2$.

> [!success]- Corrigé
> 1. $(2k + 1)^2 = 4k(k + 1) + 1$ et $k(k + 1)$ est pair : $\equiv 1 \pmod 8$.
> 2. $(2k)^2 = 4k^2$ : si $k$ est pair, $\equiv 0 \pmod 8$ ; si $k$ est impair, $k^2 \equiv 1 \pmod 2$ et $4k^2 \equiv 4 \pmod 8$.
> 3. $a^2 + b^2 + c^2 \equiv 1 + 1 + 1 = 3 \pmod 8$. Et $a + b + c$ est impair, donc $(a + b + c)^2 \equiv 1$ ; or $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$, d'où $2(ab + bc + ca) \equiv 1 - 3 = -2 \equiv 6 \pmod 8$.
> 4. D'après 1 et 2, un carré est congru à $0$, $1$ ou $4$ modulo $8$ : ni $3$ ni $6$ ne conviennent. Enfin $ab + bc + ca$ est impair (somme de trois impairs) ; s'il était un carré, il serait $\equiv 1 \pmod 8$, et alors $2(ab + bc + ca) \equiv 2$, contradiction avec $6$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★
*Exo7, fiche « Arithmétique dans ℤ », exercice 7.*

Calculer le pgcd des nombres suivants : 1. $126, 230$ ; 2. $390, 720, 450$ ; 3. $180, 606, 750$.

> [!success]- Corrigé
> 1. $126 = 2 \times 3^2 \times 7$, $230 = 2 \times 5 \times 23$ : pgcd $2$.
> 2. $390 = 2 \times 3 \times 5 \times 13$, $720 = 2^4 \times 3^2 \times 5$, $450 = 2 \times 3^2 \times 5^2$ : pgcd $2 \times 3 \times 5 = 30$.
> 3. $180 = 2^2 \times 3^2 \times 5$, $606 = 2 \times 3 \times 101$, $750 = 2 \times 3 \times 5^3$ : pgcd $6$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 8.*

Déterminer les couples d'entiers naturels de pgcd $18$ et de somme $360$. De même avec pgcd $18$ et produit $6480$.

> [!success]- Corrigé
> On écrit $a = 18a'$, $b = 18b'$ avec $\operatorname{pgcd}(a', b') = 1$.
> - **Somme 360** : $a' + b' = 20$, avec $a'$ premier avec $20 - a'$, c'est-à-dire avec $20$ : $a'$ vaut 1, 3, 7, 9, 11, 13, 17 ou 19. Couples : $(18, 342)$, $(54, 306)$, $(126, 234)$, $(162, 198)$ et leurs symétriques.
> - **Produit 6480** : $a'b' = \frac{6480}{324} = 20$ avec $a', b'$ premiers entre eux : $(1, 20), (4, 5), (5, 4), (20, 1)$. Couples : $(18, 360)$, $(72, 90)$, $(90, 72)$, $(360, 18)$.

> [!warning]- À surveiller
> - $\operatorname{pgcd}(a', 20 - a') = \operatorname{pgcd}(a', 20)$ : un diviseur commun de $a'$ et $20 - a'$ divise leur somme.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 9.*

Calculer par l'algorithme d'Euclide $\operatorname{pgcd}(18\,480, 9828)$. En déduire une écriture de $84$ comme combinaison linéaire de $18\,480$ et $9828$.

> [!success]- Corrigé
> $18\,480 = 9828 \times 1 + 8652$ ; $9828 = 8652 \times 1 + 1176$ ; $8652 = 1176 \times 7 + 420$ ; $1176 = 420 \times 2 + 336$ ; $420 = 336 + 84$ ; $336 = 84 \times 4$. Donc $\operatorname{pgcd} = 84$.
> En remontant : $84 = 25 \times 18\,480 - 47 \times 9828$. Vérification : $462\,000 - 461\,916 = 84$ ✓.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 10.*

Notons $a = 1\,111\,111\,111$ et $b = 123\,456\,789$.
1. Calculer le quotient et le reste de la division euclidienne de $a$ par $b$.
2. Calculer $p = \operatorname{pgcd}(a, b)$.
3. Déterminer deux entiers relatifs $u$ et $v$ tels que $au + bv = p$.

> [!success]- Corrigé
> 1. $a = 9b + 10$ ($9 \times 123\,456\,789 = 1\,111\,111\,101$).
> 2. $\operatorname{pgcd}(a, b) = \operatorname{pgcd}(b, 10)$ ; $b = 10 \times 12\,345\,678 + 9$, puis $10 = 9 + 1$ : $p = 1$.
> 3. $1 = 10 - 9 = 10 - (b - 12\,345\,678 \times 10) = 12\,345\,679 \times 10 - b = 12\,345\,679(a - 9b) - b$. Donc $u = 12\,345\,679$ et $v = -111\,111\,112$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 11.*

Résoudre dans $\mathbb{Z}$ : $1665x + 1035y = 45$.

> [!tip]- Indication
> $\operatorname{pgcd}(1665, 1035) = 45$ : divise tout par $45$.

> [!success]- Corrigé
> $1665 = 45 \times 37$ et $1035 = 45 \times 23$ : l'équation équivaut à $37x + 23y = 1$. Bézout : $37 \times 5 + 23 \times (-8) = 185 - 184 = 1$. Si $(x, y)$ est solution, $37(x - 5) = -23(y + 8)$ ; $37$ et $23$ étant premiers entre eux, Gauss donne $x - 5 = 23k$, puis $y + 8 = -37k$. Réciproquement ces couples conviennent :
> $$\mathcal{S} = \{(5 + 23k,\ -8 - 37k) \mid k \in \mathbb{Z}\}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 28 ★
*Exo7, fiche « Arithmétique dans ℤ », exercice 12.*

Combien $15!$ admet-il de diviseurs ?

> [!tip]- Indication
> Décompose $15!$ : l'exposant de $p$ est le nombre de fois que $p$ apparaît dans $1, 2, \ldots, 15$ (multiples de $p$, de $p^2$…).

> [!success]- Corrigé
> $15! = 2^{11} \times 3^6 \times 5^3 \times 7^2 \times 11 \times 13$ (pour $2$ : $\lfloor 15/2 \rfloor + \lfloor 15/4 \rfloor + \lfloor 15/8 \rfloor = 7 + 3 + 1 = 11$ ; pour $3$ : $5 + 1 = 6$ ; pour $5$ : $3$ ; pour $7$ : $2$). Nombre de diviseurs : $12 \times 7 \times 4 \times 3 \times 2 \times 2 = 4032$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 29 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 13.*

Démontrer que si $a$ et $b$ sont des entiers premiers entre eux, il en est de même des entiers $a + b$ et $ab$.

> [!tip]- Indication
> Par l'absurde : prends un nombre premier $p$ qui diviserait $ab$ et $a + b$.

> [!success]- Corrigé
> Supposons qu'un nombre premier $p$ divise $ab$ et $a + b$. Par le lemme d'Euclide, $p \mid a$ ou $p \mid b$ ; disons $p \mid a$. Alors $p$ divise $(a + b) - a = b$, donc $p$ divise $a$ et $b$ : contradiction avec $\operatorname{pgcd}(a, b) = 1$. Aucun premier ne divise à la fois $a + b$ et $ab$ : ils sont premiers entre eux.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 30 ★★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 14.*

Soient $a, b$ des entiers supérieurs ou égaux à $1$. Montrer :
1. $(2^a - 1) \mid (2^{ab} - 1)$ ;
2. $2^p - 1$ premier $\Rightarrow$ $p$ premier ;
3. $\operatorname{pgcd}(2^a - 1, 2^b - 1) = 2^{\operatorname{pgcd}(a, b)} - 1$.

> [!tip]- Indication
> 1. $x^b - 1 = (x - 1)(x^{b-1} + \cdots + x + 1)$ avec $x = 2^a$. 2. Contraposée. 3. Si $a = bq + r$, montre que $\operatorname{pgcd}(2^a - 1, 2^b - 1) = \operatorname{pgcd}(2^b - 1, 2^r - 1)$ : c'est l'algorithme d'Euclide sur les exposants.

> [!success]- Corrigé
> 1. Avec $x = 2^a$ : $2^{ab} - 1 = x^b - 1 = (x - 1)(x^{b-1} + \cdots + 1)$, multiple de $x - 1 = 2^a - 1$.
> 2. Contraposée : si $p$ n'est pas premier ($p \geqslant 2$), $p = ab$ avec $1 < a, b < p$. Par 1, $2^a - 1$ divise $2^p - 1$, et $1 < 2^a - 1 < 2^p - 1$ : $2^p - 1$ n'est pas premier. (Pour $p = 1$, $2^1 - 1 = 1$ n'est pas premier.)
> 3. Soit $a = bq + r$ la division euclidienne. Alors $2^a - 1 = 2^r(2^{bq} - 1) + (2^r - 1)$, et $2^b - 1$ divise $2^{bq} - 1$ (question 1). Donc tout diviseur commun de $2^a - 1$ et $2^b - 1$ divise $2^r - 1$, et réciproquement : $\operatorname{pgcd}(2^a - 1, 2^b - 1) = \operatorname{pgcd}(2^b - 1, 2^r - 1)$. On reproduit l'algorithme d'Euclide sur les exposants $(a, b) \to (b, r) \to \cdots$ jusqu'au reste nul : on aboutit à $\operatorname{pgcd}(2^d - 1, 2^0 - 1) = \operatorname{pgcd}(2^d - 1, 0) = 2^d - 1$ avec $d = \operatorname{pgcd}(a, b)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 31 ★★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 15.*

Soit $a \geqslant 2$ un entier tel que $a^n + 1$ soit premier ($n \geqslant 1$). Montrer qu'il existe $k \in \mathbb{N}$ tel que $n = 2^k$. Que penser de la conjecture : « pour tout $n \in \mathbb{N}$, $2^{2^n} + 1$ est premier » ?

> [!tip]- Indication
> Si $n$ a un diviseur impair $m > 1$, écris $n = mk'$ et utilise $x^m + 1 = (x + 1)(x^{m-1} - x^{m-2} + \cdots + 1)$ pour $m$ impair.

> [!success]- Corrigé
> Supposons que $n$ ait un diviseur impair $m \geqslant 3$ : $n = mk'$. Avec $x = a^{k'}$ et $m$ impair, $x + 1$ divise $x^m + 1 = a^n + 1$, et $1 < x + 1 < x^m + 1$ (car $a \geqslant 2$). Donc $a^n + 1$ n'est pas premier : contradiction. Ainsi $n$ n'a aucun diviseur impair autre que $1$ : $n = 2^k$.
> La conjecture (de Fermat) est **fausse** : Euler a montré que $2^{32} + 1 = 4\,294\,967\,297 = 641 \times 6\,700\,417$.
> *(Il faut bien $a \geqslant 2$ : pour $a = 1$, $1^n + 1 = 2$ est premier pour tout $n$. La fiche Exo7 écrit seulement $a \in \mathbb{N}$.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 32 ★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 16.*

Soit $p$ un nombre premier.
1. Montrer que pour tout $i \in \mathbb{N}$ avec $0 < i < p$, $\binom{p}{i}$ est divisible par $p$.
2. Montrer par récurrence que pour tout $a \in \mathbb{N}^*$, $a^p - a$ est divisible par $p$.

> [!tip]- Indication
> 1. $i!(p - i)!\binom pi = p!$, et $p$ ne divise pas $i!(p - i)!$. 2. Développe $(a + 1)^p$ avec le binôme.

> [!success]- Corrigé
> 1. $p \mid p! = i!(p - i)!\binom pi$. Les facteurs de $i!$ et $(p - i)!$ sont tous $< p$, donc premiers avec $p$ : par le lemme d'Euclide (ou Gauss), $p \mid \binom pi$.
> 2. Pour $a = 1$ : $1 - 1 = 0$. Si $p \mid a^p - a$ :
> $$(a + 1)^p - (a + 1) = (a^p - a) + \sum_{i=1}^{p-1}\binom pi a^i,$$
> somme de multiples de $p$. Par récurrence, $p \mid a^p - a$ pour tout $a \geqslant 1$ : c'est le **petit théorème de Fermat**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 33 ★★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 17.*

1. Montrer par récurrence que pour tout $n \in \mathbb{N}$ et tout $k \geqslant 1$ :
$$2^{2^{n+k}} - 1 = \left(2^{2^n} - 1\right) \times \prod_{i=0}^{k-1}\left(2^{2^{n+i}} + 1\right).$$
2. On pose $F_n = 2^{2^n} + 1$. Montrer que pour $m \neq n$, $F_n$ et $F_m$ sont premiers entre eux.
3. En déduire qu'il y a une infinité de nombres premiers.

> [!tip]- Indication
> 1. Récurrence sur $k$, avec $x^2 - 1 = (x - 1)(x + 1)$. 2. Si $m > n$, la question 1 montre que $F_n$ divise $F_m - 2$.

> [!success]- Corrigé
> 1. $k = 1$ : $2^{2^{n+1}} - 1 = \left(2^{2^n}\right)^2 - 1 = (2^{2^n} - 1)(2^{2^n} + 1)$. Si la formule est vraie au rang $k$ : $2^{2^{n+k+1}} - 1 = (2^{2^{n+k}} - 1)(2^{2^{n+k}} + 1)$, et on remplace le premier facteur par la formule au rang $k$ : on obtient le rang $k + 1$.
> 2. Soit $m = n + k$ avec $k \geqslant 1$. Dans la question 1, le facteur $i = 0$ est $F_n$ : donc $F_n$ divise $2^{2^m} - 1 = F_m - 2$. Un diviseur commun $d$ de $F_n$ et $F_m$ divise donc $F_m - (F_m - 2) = 2$ ; comme $F_n$ est impair, $d = 1$.
> 3. Chaque $F_n$ ($\geqslant 3$) a un diviseur premier $p_n$. Les $F_n$ étant deux à deux premiers entre eux, les $p_n$ sont deux à deux distincts : il y a une infinité de nombres premiers.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 34 ★★★
*Exo7, fiche « Arithmétique dans ℤ », exercice 18.*

Soit $X$ l'ensemble des nombres premiers de la forme $4k + 3$ avec $k \in \mathbb{N}$.
1. Montrer que $X$ est non vide.
2. Montrer que le produit de nombres de la forme $4k + 1$ est encore de cette forme.
3. On suppose que $X$ est fini et on l'écrit $X = \{p_1, \ldots, p_n\}$. Soit $a = 4p_1p_2\cdots p_n - 1$. Montrer par l'absurde que $a$ admet un diviseur premier de la forme $4k + 3$.
4. Montrer que ceci est impossible et donc que $X$ est infini.

> [!success]- Corrigé
> 1. $3 = 4 \times 0 + 3$ est premier : $3 \in X$.
> 2. $(4k + 1)(4l + 1) = 4(4kl + k + l) + 1$ ; par récurrence, un produit quelconque de tels nombres est encore de cette forme.
> 3. $a \equiv -1 \equiv 3 \pmod 4$ et $a$ est impair, $a \geqslant 11$. Ses facteurs premiers sont impairs, donc de la forme $4k + 1$ ou $4k + 3$. Si tous étaient de la forme $4k + 1$, leur produit $a$ le serait aussi (question 2), contradiction avec $a \equiv 3 \pmod 4$. Donc $a$ a un diviseur premier $q \equiv 3 \pmod 4$.
> 4. $q \in X$, donc $q = p_i$ pour un certain $i$. Alors $q$ divise $4p_1\cdots p_n$ et $a$, donc leur différence $1$ : impossible. Donc $X$ est infini.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

**CAPES 2013, épreuve 2, problème 2 « Quelques théorèmes d'arithmétique »** — questions A.1, A.2 et partie B sauf B.2. Sujet complet : [[20 - Annales PDF/2013 - Épreuve 2.pdf|2013, épreuve 2]], pages 5-6. La question B.2 (preuve du théorème de Wilson) utilise toute la partie A sur les polynômes : on **admet** ici le théorème de Wilson.

### Exercice 35 ★★★ (annale 2013)
1. *(A.1)* Montrer que pour tout entier $n \geqslant 1$ et tout entier $k \in ⟦1, n⟧$ : $k\binom nk = n\binom{n-1}{k-1}$.
2. *(A.2)* Montrer que pour tout entier premier $p$ et tout entier $k \in ⟦1, p - 1⟧$, $p$ divise $\binom pk$.
3. **Théorème de Wilson** (admis) : si $p$ est premier, alors $(p - 1)! \equiv -1 \pmod p$.
   - (3.1) *(B.1)* Vérifier que la propriété est vraie pour $p = 2$.
   - (3.2) *(B.3)* Montrer que la réciproque du théorème de Wilson est vraie.
4. *(B.4)* On étudie ce que devient le théorème de Wilson pour les entiers non premiers $n > 4$.
   - (4.1) On suppose que $n > 4$ et que la décomposition de $n$ en facteurs premiers comprend au moins deux facteurs premiers distincts. Montrer que $(n - 1)! \equiv 0 \pmod n$.
   - (4.2) On suppose que $n > 4$ et que $n = p^\alpha$, où $p$ est premier et $\alpha$ un entier strictement supérieur à $2$. Montrer que $(n - 1)! \equiv 0 \pmod n$.
   - (4.3) On suppose que $n > 4$ et que $n = p^2$ où $p$ est premier. Montrer que $1 < 2p < n$ et en déduire que $(n - 1)! \equiv 0 \pmod n$.

> [!tip]- Indications
> 2. Utilise la question 1 et le théorème de Gauss. 3.2. Énonce d'abord la réciproque, puis raisonne par l'absurde avec un diviseur $a$ de $n$, $1 < a < n$. 4. Trouve deux entiers **distincts** de $⟦1, n - 1⟧$ dont le produit est un multiple de $n$.

> [!success]- Corrigé
> 1. $k\binom nk = k\frac{n!}{k!(n - k)!} = \frac{n!}{(k - 1)!(n - k)!} = n\frac{(n - 1)!}{(k - 1)!\big((n - 1) - (k - 1)\big)!} = n\binom{n-1}{k-1}$.
> 2. Par 1, $k\binom pk = p\binom{p-1}{k-1}$ : $p$ divise $k\binom pk$. Comme $1 \leqslant k \leqslant p - 1$ et $p$ est premier, $\operatorname{pgcd}(p, k) = 1$. Par Gauss, $p \mid \binom pk$.
> 3. 
>    1. $(2 - 1)! = 1 \equiv -1 \pmod 2$ ✓.
>    2. Réciproque : « si $n \geqslant 2$ et $(n - 1)! \equiv -1 \pmod n$, alors $n$ est premier ». Par l'absurde, si $n$ n'est pas premier, $n = ab$ avec $1 < a < n$. Alors $a \leqslant n - 1$ donc $a \mid (n - 1)!$ ; et $a \mid n \mid (n - 1)! + 1$. Donc $a \mid 1$, absurde.
> 4. 
>    1. Soit $p$ un facteur premier de $n$ et $p^\alpha$ la plus grande puissance de $p$ divisant $n$. On écrit $n = ab$ avec $a = p^\alpha$ et $b = \frac{n}{a}$ : $a, b > 1$ (deux facteurs premiers distincts), premiers entre eux, donc $a \neq b$, et $a, b \leqslant n - 1$. Deux facteurs distincts de $(n - 1)!$ : $ab = n$ divise $(n - 1)!$.
>    2. $p$ et $p^{\alpha - 1}$ sont distincts (car $\alpha - 1 \geqslant 2$), tous deux $< n$ : leur produit $p^\alpha = n$ divise $(n - 1)!$.
>    3. $n = p^2 > 4$ impose $p \geqslant 3$, donc $2p < p \cdot p = n$ (car $2 < p$), et $2p > 1$. Les entiers $p$ et $2p$ sont distincts et dans $⟦1, n - 1⟧$ : $p \times 2p = 2n$ divise $(n - 1)!$, donc $n$ aussi.
>
> **Bilan** : pour $n > 4$, $(n - 1)! \equiv 0 \pmod n$ si $n$ n'est pas premier, $\equiv -1$ si $n$ est premier. ($n = 4$ est l'exception : $3! = 6 \equiv 2 \pmod 4$.)

> [!warning]- À surveiller
> - Dans $(n - 1)! = 1 \times 2 \times \cdots \times (n - 1)$, on ne peut utiliser un même facteur qu'**une fois** : d'où la recherche de deux entiers **distincts**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Questions vrai/faux des sessions 2022 à 2026** (épreuve 1, problème 1 : dire si l'assertion est vraie ou fausse et justifier). Regroupées par thème.

### Exercice 36 ★★ (annales 2022-2026)
*Divisibilité.* Pour chaque assertion, vrai ou faux ? Justifier.
1. *(2022, n° 23)* Si trois nombres entiers relatifs $a, b, c$ sont tels que $a$ et $b$ divisent $c$, alors $ab$ divise $c$.
2. *(2023, n° 20)* Soit $n$ un entier naturel. $n^3 - n$ est pair.
3. *(2024, n° 10)* Si la somme des chiffres en base 10 d'un entier naturel est divisible par $3$, alors cet entier est divisible par $9$.
4. *(2026, n° 14)* Soit $n \in \mathbb{N}^*$. Si $n$ est un nombre premier, alors $n! + 1$ est premier.
5. *(2026, n° 15)* Pour tout $n \in \mathbb{N}$, l'entier $n(n^2 + 5)$ est divisible par $3$.
6. *(2026, n° 16)* Soit $n$ un entier naturel non nul qui vérifie $\binom n2 - \binom n1 = 9$. L'entier $n$ est multiple de $3$.

> [!success]- Corrigé
> 1. **Faux** : $a = b = c = 2$ ; $2 \mid 2$ mais $4 \nmid 2$. (C'est vrai si $a$ et $b$ sont premiers entre eux.)
> 2. **Vrai** : $n^3 - n = (n - 1)n(n + 1)$ contient deux entiers consécutifs, dont un pair.
> 3. **Faux** : $12$ a une somme de chiffres $3$, mais $9 \nmid 12$.
> 4. **Faux** : $n = 5$ est premier et $5! + 1 = 121 = 11^2$.
> 5. **Vrai** : $n(n^2 + 5) = n^3 - n + 6n = (n - 1)n(n + 1) + 6n$, et $(n - 1)n(n + 1)$ (trois entiers consécutifs) est multiple de $3$.
> 6. **Vrai** : $\frac{n(n - 1)}{2} - n = 9 \iff n^2 - 3n - 18 = 0 \iff (n - 6)(n + 3) = 0$, donc $n = 6$, multiple de $3$.

> [!warning]- À surveiller
> - Pour « faux », **un** contre-exemple vérifié ; pour « vrai », une preuve pour **tout** $n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 37 ★★ (annales 2022-2025)
*Congruences.* Pour chaque assertion, vrai ou faux ? Justifier.
1. *(2022, n° 25)* $19x \equiv 3 \pmod{53}$ admet des solutions dans $\mathbb{Z}$.
2. *(2023, n° 21)* Soient un entier relatif $x$ et un entier naturel non nul $n$. Si $x^2 \equiv 9 \pmod n$, alors $x \equiv 3 \pmod n$ ou $x \equiv -3 \pmod n$.
3. *(2024, n° 11)* Soient $a$ et $b$ deux entiers naturels et $n$ un entier naturel non nul. Si $2a \equiv 2b \pmod n$, alors $a \equiv b \pmod n$.
4. *(2025, n° 6)* Pour tout entier naturel $n$, $2^{3n} - 1$ est divisible par $7$.
5. *(2025, n° 7)* Soient $a$, $b$ et $n$ trois entiers naturels, $n$ non nul, tels que $a \equiv b \pmod n$. Pour tout entier $x$, on a $x^a \equiv x^b \pmod n$.

> [!success]- Corrigé
> 1. **Vrai** : $53$ est premier et ne divise pas $19$, donc $19$ est inversible modulo $53$ : $19 \times 14 = 266 = 5 \times 53 + 1$. Solutions : $x \equiv 14 \times 3 = 42 \pmod{53}$ (vérification : $19 \times 42 = 798 = 15 \times 53 + 3$ ✓).
> 2. **Faux** : $n = 8$, $x = 1$ : $1 \equiv 9 \pmod 8$, mais $1 \not\equiv 3$ et $1 \not\equiv -3 \equiv 5 \pmod 8$. (Modulo un nombre non premier, $x^2 - 9 = (x - 3)(x + 3) \equiv 0$ n'implique pas qu'un facteur soit nul.)
> 3. **Faux** : $n = 2$, $a = 0$, $b = 1$ : $0 \equiv 2 \pmod 2$ mais $0 \not\equiv 1 \pmod 2$. (On ne peut simplifier par $2$ que si $2$ est inversible modulo $n$, c'est-à-dire $n$ impair.)
> 4. **Vrai** : $2^{3n} = 8^n$ et $8 \equiv 1 \pmod 7$, donc $8^n - 1 \equiv 0 \pmod 7$.
> 5. **Faux** : $n = 3$, $a = 0$, $b = 3$, $x = 2$ : $2^0 = 1$ et $2^3 = 8 \equiv 2 \pmod 3$. (On peut réduire la **base** modulo $n$, pas l'exposant.)

> [!warning]- À surveiller
> - Les deux réflexes du chapitre : simplifier une congruence demande un **inverse** ; réduire un **exposant** modulo $n$ est interdit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 38 ★★★ (annale 2024)
*Décimaux et carrés.* Pour chaque assertion, vrai ou faux ? Justifier.
1. *(2024, n° 7)* On a $\dfrac{3}{11} = 0{,}272727272727$.
2. *(2024, n° 13)* Soient $a$, $b$ et $c$ trois entiers tels que $a^2 = b^2 + c^2$. L'un au moins des nombres $a$, $b$ et $c$ est multiple de $5$.

> [!tip]- Indication
> 2. Regarde les carrés modulo $5$.

> [!success]- Corrigé
> 1. **Faux** : le nombre écrit est un décimal ($\frac{272\,727\,272\,727}{10^{12}}$), alors que $\frac{3}{11}$ n'en est pas un (son dénominateur irréductible a un facteur premier autre que $2$ et $5$). Concrètement $11 \times 272\,727\,272\,727 = 2\,999\,999\,999\,997 \neq 3 \times 10^{12}$. Le développement de $\frac3{11}$ est **illimité** : $0{,}2727\ldots$
> 2. **Vrai.** Les carrés modulo $5$ valent $0, 1, 4$ ($0^2, 1^2, 2^2 = 4, 3^2 = 9 \equiv 4, 4^2 = 16 \equiv 1$), et $0$ seulement pour un multiple de $5$. Supposons que ni $b$ ni $c$ ne soit multiple de $5$ : $b^2, c^2 \in \{1, 4\}$, donc $b^2 + c^2 \equiv 2, 0$ ou $3$ (selon $1 + 1$, $1 + 4$, $4 + 4$). Comme $a^2 \in \{0, 1, 4\}$, la seule possibilité est $a^2 \equiv 0$, donc $5 \mid a$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
