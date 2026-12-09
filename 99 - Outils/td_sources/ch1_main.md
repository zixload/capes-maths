## Partie 2 — Entraînement : fiche Exo7 « Logique, ensembles, raisonnements »

*Énoncés de la fiche officielle [[30 - Cours gratuits/21 - Exo7 - Logique, ensembles, raisonnements (exercices).pdf|21 · Exo7]] (exercices 1 à 8 et 13 à 17 ; les exercices 9 à 12 sur les ensembles sont dans le TD 2). Corrigés rédigés pour toi.*

### Exercice @N ★
*Exo7, fiche « Logique », exercice 1.*

Compléter les pointillés par le connecteur logique qui s'impose : $\Leftrightarrow$, $\Leftarrow$, $\Rightarrow$.
1. $x \in \mathbb{R}$ : $x^2 = 4 \;\ldots\; x = 2$ ;
2. $z \in \mathbb{C}$ : $\bar z = z \;\ldots\; z \in \mathbb{R}$ ⚠️ *(nombres complexes)* ;
3. $x \in \mathbb{R}$ : $x = \pi \;\ldots\; e^{2ix} = 1$ ⚠️ *(nombres complexes)*.

> [!tip]- Indication
> Pour chaque sens, demande-toi : « si la partie gauche est vraie, la droite l'est-elle forcément ? », puis l'inverse. Un seul contre-exemple suffit pour exclure un sens.

> [!success]- Corrigé
> 1. $x^2 = 4 \Leftarrow x = 2$. Si $x = 2$, alors $x^2 = 4$ ; mais $x^2 = 4$ n'implique pas $x = 2$ (contre-exemple $x = -2$).
> 2. $\bar z = z \Leftrightarrow z \in \mathbb{R}$ : si $z = a + ib$, $\bar z = a - ib$, et $\bar z = z \iff b = 0$.
> 3. $x = \pi \Rightarrow e^{2ix} = 1$ : $e^{2i\pi} = 1$. La réciproque est fausse : $x = 0$ donne aussi $e^{0} = 1$.

> [!warning]- À surveiller
> - « $\Rightarrow$ » va de l'hypothèse vers la conclusion : on écrit $x = 2 \Rightarrow x^2 = 4$, donc $x^2 = 4 \Leftarrow x = 2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 2.*

Soient les quatre assertions suivantes :
- (a) $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad x + y > 0$ ;
- (b) $\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad x + y > 0$ ;
- (c) $\forall x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad x + y > 0$ ;
- (d) $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad y^2 > x$.

1. Les assertions (a), (b), (c), (d) sont-elles vraies ou fausses ?
2. Donner leur négation.

> [!tip]- Indication
> La négation d'une inégalité stricte est une inégalité large : $\operatorname{non}(x + y > 0)$ est $x + y \leqslant 0$. Pour (a) et (b), l'ordre des quantificateurs change tout : dans (b), $y$ peut dépendre de $x$ ; dans (a), $x$ doit marcher pour tous les $y$ à la fois.

> [!success]- Corrigé
> - **(a) est fausse.** Sa négation $\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad x + y \leqslant 0$ est vraie : pour $x$ donné, $y = -(x + 1)$ donne $x + y = -1 \leqslant 0$.
> - **(b) est vraie** : pour $x$ donné, $y = -x + 1$ donne $x + y = 1 > 0$. Négation : $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad x + y \leqslant 0$.
> - **(c) est fausse** : $x = -1$, $y = 0$ donne $x + y = -1$. Négation : $\exists x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad x + y \leqslant 0$.
> - **(d) est vraie** : $x = -1$ convient, car $y^2 \geqslant 0 > -1$ pour tout $y$. Négation : $\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad y^2 \leqslant x$.

> [!warning]- À surveiller
> - (a) et (b) ne diffèrent que par l'ordre $\exists\forall$ / $\forall\exists$, et pourtant l'une est fausse et l'autre vraie.
> - Pour montrer un « il existe », il suffit d'exhiber **un** exemple ; pour un « pour tout », il faut un raisonnement avec un $x$ quelconque.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Logique », exercice 3.*

Dans $\mathbb{R}^2$, on définit les ensembles $F_1 = \{(x, y) \in \mathbb{R}^2,\ y \leqslant 0\}$ et $F_2 = \{(x, y) \in \mathbb{R}^2,\ xy \geqslant 1,\ x \geqslant 0\}$. On note $M_1M_2$ la distance usuelle entre deux points $M_1$ et $M_2$ de $\mathbb{R}^2$. Évaluer les propositions suivantes :
1. $\forall \varepsilon \in \,]0, +\infty[\ \ \exists M_1 \in F_1\ \ \exists M_2 \in F_2\quad M_1M_2 < \varepsilon$ ;
2. $\exists M_1 \in F_1\ \ \exists M_2 \in F_2\ \ \forall \varepsilon \in \,]0, +\infty[\quad M_1M_2 < \varepsilon$ ;
3. $\exists \varepsilon \in \,]0, +\infty[\ \ \forall M_1 \in F_1\ \ \forall M_2 \in F_2\quad M_1M_2 < \varepsilon$ ;
4. $\forall M_1 \in F_1\ \ \forall M_2 \in F_2\ \ \exists \varepsilon \in \,]0, +\infty[\quad M_1M_2 < \varepsilon$.

Quand elles sont fausses, donner leur négation.

> [!tip]- Indication
> Fais un dessin : $F_1$ est le demi-plan sous l'axe des abscisses, $F_2$ la région au-dessus de l'hyperbole $y = \frac1x$ pour $x > 0$. Demande-toi si la difficulté vient de $\varepsilon$ « petit » (proche de 0) ou de $\varepsilon$ « grand ».

> [!success]- Corrigé
> 1. **Vraie.** Soit $\varepsilon > 0$. On prend $M_1 = \left(\frac2\varepsilon, 0\right) \in F_1$ et $M_2 = \left(\frac2\varepsilon, \frac\varepsilon2\right) \in F_2$ (car $\frac2\varepsilon \cdot \frac\varepsilon2 = 1$). Alors $M_1M_2 = \frac\varepsilon2 < \varepsilon$. L'hyperbole se rapproche de l'axe des abscisses sans le toucher.
> 2. **Fausse.** Si deux points fixés vérifiaient $M_1M_2 < \varepsilon$ pour tout $\varepsilon > 0$, leur distance serait nulle, donc $M_1 = M_2$ ; or $F_1$ et $F_2$ sont disjoints ($y \leqslant 0$ d'un côté, $y \geqslant \frac1x > 0$ de l'autre). Négation : $\forall M_1 \in F_1\ \forall M_2 \in F_2\ \exists \varepsilon > 0\quad M_1M_2 \geqslant \varepsilon$.
> 3. **Fausse.** Supposons-la vraie avec un certain $\varepsilon$ ; $M_1 = (\varepsilon + 2, 0)$ et $M_2 = (1, 1)$ vérifient $M_1M_2 > \varepsilon + 1 > \varepsilon$ : absurde. Négation : $\forall \varepsilon > 0\ \exists M_1 \in F_1\ \exists M_2 \in F_2\quad M_1M_2 \geqslant \varepsilon$ (on trouve des points aussi éloignés qu'on veut).
> 4. **Vraie** : pour $M_1, M_2$ donnés, $\varepsilon = M_1M_2 + 1$ convient. Elle dit seulement qu'une distance est un nombre fini.

> [!warning]- À surveiller
> - Les quatre propositions ont les mêmes ingrédients ; seul l'ordre des quantificateurs change. C'est tout l'enjeu de l'exercice.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★
*Exo7, fiche « Logique », exercice 4.*

Nier la proposition : « tous les habitants de la rue du Havre qui ont les yeux bleus gagneront au loto et prendront leur retraite avant 50 ans ».

> [!success]- Corrigé
> La phrase a la forme « pour tout habitant $h$ : ($h$ a les yeux bleus) $\Rightarrow$ ($h$ gagne **et** part avant 50 ans) ». Sa négation : « il existe un habitant de la rue du Havre qui a les yeux bleus **et** qui ne gagnera pas au loto **ou** prendra sa retraite à 50 ans ou plus ».

> [!warning]- À surveiller
> - $\operatorname{non}(P \Rightarrow Q) \equiv P \text{ et } \operatorname{non} Q$ : on garde « yeux bleus ».
> - $\operatorname{non}(A \text{ et } B) \equiv \operatorname{non} A \text{ ou } \operatorname{non} B$.
> - Le contraire de « avant 50 ans » est « à 50 ans ou après ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 5.*

Nier les assertions suivantes :
1. tout triangle rectangle possède un angle droit ;
2. dans toutes les écuries, tous les chevaux sont noirs ;
3. pour tout entier $x$, il existe un entier $y$ tel que, pour tout entier $z$, la relation $z < x$ implique la relation $z < x + 1$ ;
4. $\forall \varepsilon > 0\ \exists \alpha > 0\quad \left(|x - 7/5| < \alpha \Rightarrow |5x - 7| < \varepsilon\right)$.

> [!success]- Corrigé
> 1. « Il existe un triangle rectangle qui n'a pas d'angle droit » (phrase fausse, évidemment).
> 2. « Il existe une écurie dans laquelle il y a au moins un cheval qui n'est pas noir ».
> 3. L'assertion s'écrit $\forall x \in \mathbb{Z}\ \exists y \in \mathbb{Z}\ \forall z \in \mathbb{Z}\quad (z < x \Rightarrow z < x + 1)$. Négation : $\exists x \in \mathbb{Z}\ \forall y \in \mathbb{Z}\ \exists z \in \mathbb{Z}\quad (z < x \text{ et } z \geqslant x + 1)$.
> 4. $\exists \varepsilon > 0\ \forall \alpha > 0\quad \left(|x - 7/5| < \alpha \text{ et } |5x - 7| \geqslant \varepsilon\right)$.

> [!warning]- À surveiller
> - On échange **tous** les quantificateurs, dans l'ordre, puis on nie la fin.
> - La négation d'une implication n'est pas une implication : c'est un « et ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 6.*

Soient $f, g$ deux fonctions de $\mathbb{R}$ dans $\mathbb{R}$. Traduire en termes de quantificateurs les expressions suivantes :
1. $f$ est majorée ;
2. $f$ est bornée ;
3. $f$ est paire ;
4. $f$ est impaire ;
5. $f$ ne s'annule jamais ;
6. $f$ est périodique ;
7. $f$ est croissante ;
8. $f$ est strictement décroissante ;
9. $f$ n'est pas la fonction nulle ;
10. $f$ n'a jamais les mêmes valeurs en deux points distincts ;
11. $f$ atteint toutes les valeurs de $\mathbb{N}$ ;
12. $f$ est inférieure à $g$ ;
13. $f$ n'est pas inférieure à $g$.

> [!success]- Corrigé
> 1. $\exists M \in \mathbb{R}\ \forall x \in \mathbb{R}\quad f(x) \leqslant M$ ;
> 2. $\exists m \in \mathbb{R}\ \exists M \in \mathbb{R}\ \forall x \in \mathbb{R}\quad m \leqslant f(x) \leqslant M$ ;
> 3. $\forall x \in \mathbb{R}\quad f(-x) = f(x)$ ;
> 4. $\forall x \in \mathbb{R}\quad f(-x) = -f(x)$ ;
> 5. $\forall x \in \mathbb{R}\quad f(x) \neq 0$ ;
> 6. $\exists a \in \mathbb{R}^*\ \forall x \in \mathbb{R}\quad f(x + a) = f(x)$ ;
> 7. $\forall (x, y) \in \mathbb{R}^2\quad (x \leqslant y \Rightarrow f(x) \leqslant f(y))$ ;
> 8. $\forall (x, y) \in \mathbb{R}^2\quad (x < y \Rightarrow f(x) > f(y))$ ;
> 9. $\exists x \in \mathbb{R}\quad f(x) \neq 0$ ;
> 10. $\forall (x, y) \in \mathbb{R}^2\quad (x \neq y \Rightarrow f(x) \neq f(y))$ (c'est l'injectivité) ;
> 11. $\forall n \in \mathbb{N}\ \exists x \in \mathbb{R}\quad f(x) = n$ ;
> 12. $\forall x \in \mathbb{R}\quad f(x) \leqslant g(x)$ ;
> 13. $\exists x \in \mathbb{R}\quad f(x) > g(x)$.

> [!warning]- À surveiller
> - Majorée : le **même** $M$ pour tous les $x$, donc $\exists M$ **avant** $\forall x$. Avec $\forall x\ \exists M$, la phrase serait toujours vraie ($M = f(x)$).
> - Périodique : la période $a$ doit être non nulle ($a = 0$ marcherait pour toute fonction).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 7.*

Soit $f$ une application de $\mathbb{R}$ dans $\mathbb{R}$. Nier, de la manière la plus précise possible, les énoncés qui suivent :
1. Pour tout $x \in \mathbb{R}$, $f(x) \leqslant 1$.
2. L'application $f$ est croissante.
3. L'application $f$ est croissante et positive.
4. Il existe $x \in \mathbb{R}^+$ tel que $f(x) \leqslant 0$.
5. Il existe $x \in \mathbb{R}$ tel que quel que soit $y \in \mathbb{R}$, si $x < y$ alors $f(x) > f(y)$.

On ne demande pas de démontrer quoi que ce soit, juste d'écrire le contraire d'un énoncé.

> [!success]- Corrigé
> 1. Il existe $x \in \mathbb{R}$ tel que $f(x) > 1$.
> 2. « $f$ croissante » s'écrit $\forall (x_1, x_2) \in \mathbb{R}^2\ (x_1 \leqslant x_2 \Rightarrow f(x_1) \leqslant f(x_2))$. Négation : il existe $x_1, x_2 \in \mathbb{R}$ tels que $x_1 \leqslant x_2$ **et** $f(x_1) > f(x_2)$.
> 3. « $f$ n'est pas croissante **ou** n'est pas positive » : il existe $x_1, x_2 \in \mathbb{R}$ tels que $x_1 \leqslant x_2$ et $f(x_1) > f(x_2)$, **ou** il existe $x \in \mathbb{R}$ tel que $f(x) < 0$.
> 4. Pour tout $x \in \mathbb{R}^+$, $f(x) > 0$.
> 5. Pour tout $x \in \mathbb{R}$, il existe $y \in \mathbb{R}$ tel que $x < y$ et $f(x) \leqslant f(y)$.
>
> *(La correction officielle d'Exo7 écrit au 3 « $x_1 < x_2$ et $f(x_1) \geqslant f(x_2)$ », ce qui est une négation de « strictement croissante » : c'est une coquille.)*

> [!warning]- À surveiller
> - « Non croissante » ne veut **pas** dire « décroissante » : une fonction peut n'être ni l'une ni l'autre (par exemple $x \mapsto x^2$).
> - Le contraire de « positive » ($f \geqslant 0$) est « il existe un point où $f < 0$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Logique », exercice 8.*

Montrer que
$$\forall \varepsilon > 0\quad \exists N \in \mathbb{N} \text{ tel que } \left(n \geqslant N \Rightarrow 2 - \varepsilon < \frac{2n + 1}{n + 2} < 2 + \varepsilon\right).$$

> [!tip]- Indication
> On a toujours $\frac{2n+1}{n+2} \leqslant 2$, donc l'inégalité de droite est gratuite. Pour celle de gauche, cherche une condition sur $n$ (en fonction de $\varepsilon$) qui la rend vraie.

> [!success]- Corrigé
> Soit $\varepsilon > 0$.
> - **Inégalité de droite** : pour tout $n \in \mathbb{N}$, $2n + 1 < 2(n + 2)$, donc $\frac{2n+1}{n+2} < 2 < 2 + \varepsilon$.
> - **Inégalité de gauche** : comme $n + 2 > 0$,
> $$2 - \varepsilon < \frac{2n+1}{n+2} \iff (2 - \varepsilon)(n + 2) < 2n + 1 \iff 3 < \varepsilon(n + 2) \iff n > \frac3\varepsilon - 2.$$
> - On choisit un entier $N > \frac3\varepsilon - 2$. Pour tout $n \geqslant N$, $n > \frac3\varepsilon - 2$, donc les deux inégalités sont vraies.
>
> Conclusion : pour tout $\varepsilon > 0$, on a trouvé un $N$ qui convient. On vient de prouver que $\frac{2n+1}{n+2} \to 2$ (c'est la définition d'une limite).

> [!warning]- À surveiller
> - Structure « $\forall \varepsilon\ \exists N$ » : on commence par « Soit $\varepsilon > 0$ », puis on **construit** $N$ en fonction de $\varepsilon$.
> - Multiplier une inégalité par $n + 2$ demande de savoir que $n + 2 > 0$ : le dire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 13.*

Soit $(f_n)_{n \in \mathbb{N}}$ une suite d'applications de l'ensemble $\mathbb{N}$ dans lui-même. On définit une application $f$ de $\mathbb{N}$ dans $\mathbb{N}$ en posant $f(n) = f_n(n) + 1$. Démontrer qu'il n'existe aucun $p \in \mathbb{N}$ tel que $f = f_p$.

> [!tip]- Indication
> Par l'absurde : suppose qu'un tel $p$ existe, puis évalue $f$ et $f_p$ en une valeur bien choisie.

> [!success]- Corrigé
> Par l'absurde, supposons qu'il existe $p \in \mathbb{N}$ tel que $f = f_p$. Deux applications égales prennent les mêmes valeurs : pour tout $n \in \mathbb{N}$, $f(n) = f_p(n)$. En particulier, pour $n = p$ : $f(p) = f_p(p)$. Mais par définition de $f$, $f(p) = f_p(p) + 1$. On obtient $f_p(p) = f_p(p) + 1$, soit $0 = 1$ : contradiction. Donc pour tout $p \in \mathbb{N}$, $f \neq f_p$.

> [!warning]- À surveiller
> - C'est l'**argument diagonal** de Cantor : $f$ diffère de chaque $f_n$ au moins en $n$.
> - Écrire clairement l'hypothèse absurde, puis la contradiction, puis la conclusion.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 14.*

1. Soient $p_1, p_2, \ldots, p_r$ des nombres premiers. Montrer que l'entier $N = p_1p_2\cdots p_r + 1$ n'est divisible par aucun des entiers $p_i$.
2. Utiliser la question précédente pour montrer par l'absurde qu'il existe une infinité de nombres premiers.

> [!tip]- Indication
> Pour la question 1, raisonne par contraposée ou par l'absurde : si $p_i$ divisait $N$, il diviserait aussi $N - p_1\cdots p_r$. On admet que tout entier $\geqslant 2$ a au moins un diviseur premier (thème Arithmétique).

> [!success]- Corrigé
> 1. Par l'absurde, supposons qu'un $p_i$ divise $N$ : $N = kp_i$ avec $k \in \mathbb{Z}$. Comme $p_i$ divise aussi le produit $p_1\cdots p_r$, il divise la différence $N - p_1\cdots p_r = 1$. Donc $p_i = 1$, ce qui contredit « $p_i$ premier » (un nombre premier est $\geqslant 2$). Donc aucun $p_i$ ne divise $N$.
> 2. Par l'absurde, supposons qu'il n'existe qu'un nombre fini de nombres premiers, $p_1, \ldots, p_r$ (tous). Posons $N = p_1\cdots p_r + 1 \geqslant 3$. $N$ a au moins un diviseur premier $q$, qui doit être l'un des $p_i$ (ce sont tous les premiers). Mais d'après la question 1, aucun $p_i$ ne divise $N$ : contradiction. Il existe donc une infinité de nombres premiers.

> [!warning]- À surveiller
> - On ne dit pas « $N$ est premier » : on dit « $N$ a un diviseur premier qui n'est aucun des $p_i$ ». C'est plus sûr et ça suffit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★
*Exo7, fiche « Logique », exercice 15.*

Montrer :
1. $\displaystyle\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$ pour tout $n \in \mathbb{N}^*$ ;
2. $\displaystyle\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$ pour tout $n \in \mathbb{N}^*$.

> [!success]- Corrigé
> 1. Même preuve que dans la partie 1 (récurrence).
> 2. Notons $\mathcal{P}(n)$ : $\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$.
> - **Initialisation** : $\sum_{k=1}^{1} k^2 = 1$ et $\frac{1 \cdot 2 \cdot 3}{6} = 1$.
> - **Hérédité** : soit $n \in \mathbb{N}^*$ tel que $\mathcal{P}(n)$. Alors
> $$\sum_{k=1}^{n+1} k^2 = \frac{n(n+1)(2n+1)}{6} + (n+1)^2 = \frac{(n+1)\big(n(2n+1) + 6(n+1)\big)}{6},$$
> $$\text{soit} \quad \sum_{k=1}^{n+1} k^2 = \frac{(n+1)(2n^2 + 7n + 6)}{6} = \frac{(n+1)(n+2)(2n+3)}{6},$$
> qui est bien $\frac{(n+1)\big((n+1)+1\big)\big(2(n+1)+1\big)}{6}$ : $\mathcal{P}(n+1)$ est vraie.
> - **Conclusion** : par récurrence, $\mathcal{P}(n)$ est vraie pour tout $n \in \mathbb{N}^*$.

> [!warning]- À surveiller
> - Factoriser par $(n+1)$ **avant** de développer : le calcul est bien plus court.
> - Écrire ce qu'on veut obtenir ($\mathcal{P}(n+1)$) pour savoir où aller.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique », exercice 16.*

Soit $X$ un ensemble. Pour $f \in \mathcal{F}(X, X)$, on définit $f^0 = \mathrm{id}$ et, par récurrence, pour $n \in \mathbb{N}$ : $f^{n+1} = f^n \circ f$.
1. Montrer que pour tout $n \in \mathbb{N}$, $f^{n+1} = f \circ f^n$.
2. Montrer que si $f$ est bijective, alors pour tout $n \in \mathbb{N}$, $(f^{-1})^n = (f^n)^{-1}$.

> [!tip]- Indication
> Deux récurrences. Utilise l'associativité de $\circ$ et, pour la 2, la formule $(g \circ h)^{-1} = h^{-1} \circ g^{-1}$.

> [!success]- Corrigé
> 1. Notons $\mathcal{A}_n$ : $f^{n+1} = f \circ f^n$. Pour $n = 0$ : $f^1 = f^0 \circ f = f$ et $f \circ f^0 = f$. Soit $n$ tel que $\mathcal{A}_n$ : 
> $$f^{n+2} = f^{n+1} \circ f = (f \circ f^n) \circ f = f \circ (f^n \circ f) = f \circ f^{n+1}$$
> (définition, hypothèse de récurrence, associativité, définition). Donc $\mathcal{A}_{n+1}$, et par récurrence $\mathcal{A}_n$ est vraie pour tout $n$.
> 2. Notons $\mathcal{B}_n$ : $(f^{-1})^n = (f^n)^{-1}$. Pour $n = 0$ : $\mathrm{id} = \mathrm{id}^{-1}$. Soit $n$ tel que $\mathcal{B}_n$ :
> $$(f^{-1})^{n+1} = (f^{-1})^n \circ f^{-1} = (f^n)^{-1} \circ f^{-1} = (f \circ f^n)^{-1} = (f^{n+1})^{-1},$$
> en utilisant $(g \circ h)^{-1} = h^{-1} \circ g^{-1}$ puis la question 1. Par récurrence, $\mathcal{B}_n$ est vraie pour tout $n$.

> [!warning]- À surveiller
> - Justifier chaque égalité de la chaîne (définition, hypothèse, associativité…).
> - L'inverse d'une composée **inverse l'ordre**, comme pour les matrices : $(AB)^{-1} = B^{-1}A^{-1}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Logique », exercice 17.*

Soit la suite $(x_n)_{n \in \mathbb{N}}$ définie par $x_0 = 4$ et $x_{n+1} = \dfrac{2x_n^2 - 3}{x_n + 2}$.
1. Montrer que pour tout $n \in \mathbb{N}$, $x_n > 3$.
2. Montrer que pour tout $n \in \mathbb{N}$, $x_{n+1} - 3 > \frac32(x_n - 3)$.
3. Montrer que pour tout $n \in \mathbb{N}$, $x_n \geqslant \left(\frac32\right)^n + 3$.
4. La suite $(x_n)_{n \in \mathbb{N}}$ est-elle convergente ?

> [!tip]- Indication
> 1. Récurrence : calculer $x_{n+1} - 3$ et le factoriser.
> 2. Calculer $x_{n+1} - 3 - \frac32(x_n - 3)$.
> 3. Récurrence, avec la question 2.

> [!success]- Corrigé
> 1. Récurrence. $x_0 = 4 > 3$. Si $x_n > 3$ :
> $$x_{n+1} - 3 = \frac{2x_n^2 - 3 - 3x_n - 6}{x_n + 2} = \frac{2x_n^2 - 3x_n - 9}{x_n + 2} = \frac{(2x_n + 3)(x_n - 3)}{x_n + 2} > 0,$$
> car les trois facteurs sont strictement positifs. Donc $x_{n+1} > 3$, et par récurrence $x_n > 3$ pour tout $n$.
> 2. Avec la factorisation précédente :
> $$x_{n+1} - 3 - \tfrac32(x_n - 3) = (x_n - 3)\left(\frac{2x_n + 3}{x_n + 2} - \frac32\right) = (x_n - 3)\,\frac{x_n}{2(x_n + 2)} > 0$$
> puisque $x_n > 3$.
> 3. Récurrence. $n = 0$ : $x_0 = 4 = \left(\frac32\right)^0 + 3$. Si $x_n - 3 \geqslant \left(\frac32\right)^n$, la question 2 donne $x_{n+1} - 3 > \frac32(x_n - 3) \geqslant \left(\frac32\right)^{n+1}$. D'où le résultat pour tout $n$.
> 4. $\left(\frac32\right)^n \to +\infty$ car $\frac32 > 1$, donc $x_n \to +\infty$ par comparaison : la suite **ne converge pas**.
>
> *(Exo7 écrit « $>$ » à la question 3 dans sa correction, mais c'est faux pour $n = 0$ : il y a égalité. Il faut bien « $\geqslant$ ».)*

> [!warning]- À surveiller
> - Toujours tester l'initialisation : elle peut faire tomber une inégalité stricte.
> - Factoriser $2x^2 - 3x - 9$ : $3$ est racine, donc $(x - 3)(2x + 3)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annale 2014, partie B

*CAPES 2014 (session normale), épreuve 1, problème 1, **partie B : endomorphisme de l'anneau ℝ**. Sujet complet : [[20 - Annales PDF/2014 normale - Épreuve 1.pdf|2014 normale, épreuve 1]], page 1. Uniquement du raisonnement : c'est exactement le niveau d'une question de concours sur ce chapitre.*

Soit $\varphi$ une application de $\mathbb{R}$ dans $\mathbb{R}$ telle que pour tous nombres réels $x$ et $y$ :
$$\varphi(x + y) = \varphi(x) + \varphi(y), \qquad \varphi(xy) = \varphi(x)\varphi(y) \qquad\text{et}\qquad \varphi(1) = 1.$$

### Exercice @N ★★★ (annale)
1. Montrer que $\varphi(0) = 0$ et que pour tous nombres réels $x$ et $y$, $\varphi(x - y) = \varphi(x) - \varphi(y)$.
2. Montrer que pour tout nombre réel $x$ et pour tout nombre réel non nul $y$, $\varphi\!\left(\dfrac{x}{y}\right) = \dfrac{\varphi(x)}{\varphi(y)}$.
3. Montrer que pour tout entier naturel $n$, $\varphi(n) = n$.
4. Montrer que pour tout nombre rationnel $r$, $\varphi(r) = r$.
5. Soient $a$ et $b$ deux nombres réels tels que $a \leqslant b$. Montrer que $\varphi(a) \leqslant \varphi(b)$. On pourra utiliser l'égalité $b - a = \left(\sqrt{b - a}\right)^2$.
6. Soit $x$ un nombre réel et soit $\varepsilon$ un nombre réel strictement positif.
   - (6.1) Montrer l'existence de deux nombres rationnels $x'$ et $x''$ tels que $x - \varepsilon \leqslant x' \leqslant x \leqslant x'' \leqslant x + \varepsilon$. ⚠️ *(densité de $\mathbb{Q}$ : thème 09, tu peux l'admettre)*
   - (6.2) En déduire que $x - \varepsilon \leqslant \varphi(x) \leqslant x + \varepsilon$.
   - (6.3) En déduire que $\varphi = \mathrm{Id}_{\mathbb{R}}$.

> [!tip]- Indications
> 1. Applique la première relation à $x = y = 0$, puis à $(x - y) + y$.
> 2. Commence par montrer que $\varphi(y) \neq 0$ en calculant $\varphi(y)\,\varphi\!\left(\frac1y\right)$.
> 3. Récurrence, en écrivant $n + 1$ comme une somme.
> 4. Traite d'abord les entiers négatifs avec la question 1, puis écris $r = \frac{p}{q}$.
> 5. Calcule $\varphi(b) - \varphi(a)$ et utilise la multiplicativité sur $\sqrt{b-a} \cdot \sqrt{b-a}$.
> 6.2. Applique la question 5 aux encadrements, puis la question 4. — 6.3. Un réel qui est à distance $\leqslant \varepsilon$ de $x$ pour **tout** $\varepsilon > 0$ est égal à $x$ (par l'absurde).

> [!success]- Corrigé
> 1. Avec $x = y = 0$ : $\varphi(0) = \varphi(0 + 0) = 2\varphi(0)$, donc $\varphi(0) = 0$. Pour $x, y$ réels : $\varphi(x) = \varphi\big((x - y) + y\big) = \varphi(x - y) + \varphi(y)$, d'où $\varphi(x - y) = \varphi(x) - \varphi(y)$.
> 2. Soit $y \neq 0$. On a $\varphi(y)\,\varphi\!\left(\frac1y\right) = \varphi\!\left(y \cdot \frac1y\right) = \varphi(1) = 1$, donc $\varphi(y) \neq 0$ (le quotient a un sens) et $\varphi\!\left(\frac1y\right) = \frac{1}{\varphi(y)}$. Alors $\varphi\!\left(\frac xy\right) = \varphi\!\left(x \cdot \frac1y\right) = \varphi(x) \cdot \frac{1}{\varphi(y)} = \frac{\varphi(x)}{\varphi(y)}$.
> 3. Récurrence : $\varphi(0) = 0$ (question 1). Si $\varphi(n) = n$, alors $\varphi(n + 1) = \varphi(n) + \varphi(1) = n + 1$. Donc $\varphi(n) = n$ pour tout $n \in \mathbb{N}$.
> 4. Pour $n \in \mathbb{N}$ : $\varphi(-n) = \varphi(0 - n) = \varphi(0) - \varphi(n) = -n$ (question 1). Donc $\varphi(p) = p$ pour tout $p \in \mathbb{Z}$. Un rationnel s'écrit $r = \frac pq$ avec $p \in \mathbb{Z}$, $q \in \mathbb{N}^*$ ; par la question 2, $\varphi(r) = \frac{\varphi(p)}{\varphi(q)} = \frac pq = r$.
> 5. Soit $a \leqslant b$ et $s = \sqrt{b - a}$ (défini car $b - a \geqslant 0$). Alors
> $$\varphi(b) - \varphi(a) = \varphi(b - a) = \varphi(s \cdot s) = \varphi(s)^2 \geqslant 0,$$
> donc $\varphi(a) \leqslant \varphi(b)$ : $\varphi$ est croissante.
> 6. 
>    1. *(Densité de $\mathbb{Q}$.)* Soit $k \in \mathbb{N}$ tel que $10^{-k} \leqslant \varepsilon$, et $m = \lfloor 10^k x \rfloor$ (partie entière). Alors $x' = \frac{m}{10^k}$ et $x'' = \frac{m+1}{10^k}$ sont rationnels et $x - 10^{-k} < x' \leqslant x < x'' \leqslant x + 10^{-k}$, d'où l'encadrement demandé.
>    2. Par la question 5 (croissance) appliquée à $x' \leqslant x \leqslant x''$ : $\varphi(x') \leqslant \varphi(x) \leqslant \varphi(x'')$, c'est-à-dire, par la question 4, $x' \leqslant \varphi(x) \leqslant x''$. Avec l'encadrement de 6.1 : $x - \varepsilon \leqslant \varphi(x) \leqslant x + \varepsilon$.
>    3. Soit $x \in \mathbb{R}$. D'après 6.2, $|\varphi(x) - x| \leqslant \varepsilon$ pour **tout** $\varepsilon > 0$. Par l'absurde, si $d = |\varphi(x) - x| > 0$, le choix $\varepsilon = \frac d2$ donnerait $d \leqslant \frac d2$, impossible. Donc $\varphi(x) = x$ pour tout réel $x$ : $\varphi = \mathrm{Id}_{\mathbb{R}}$.

> [!warning]- À surveiller (d'après ce que sanctionnent les correcteurs)
> - Question 2 : justifier que $\varphi(y) \neq 0$ **avant** de diviser.
> - Question 4 : ne pas oublier les entiers **négatifs** (la question 3 ne traite que $\mathbb{N}$).
> - Question 6.3 : « inférieur à $\varepsilon$ pour tout $\varepsilon$ » implique « nul » se **démontre** (absurde), ce n'est pas évident.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
