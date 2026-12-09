---
tags: [capes, td]
chapitre: "Exo7, fiche Suites et séries de fonctions (J.-L. Rouget) ; cours de Chenavier"
---

# TD 29 — Suites et séries de fonctions

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/03 - Suites et séries de fonctions|Thème 3 — Suites et séries de fonctions]] · même thème : TD 30.

**Cours** : [[15 - Notes de cours/03 - Suites et séries de fonctions/01 - Convergence simple et uniforme|Convergence simple et uniforme]] · [[15 - Notes de cours/03 - Suites et séries de fonctions/02 - Théorèmes de régularité|Théorèmes de régularité]] · [[15 - Notes de cours/03 - Suites et séries de fonctions/03 - Séries de fonctions et convergence normale|Séries de fonctions et convergence normale]] · Chenavier (dossier 30 - Cours gratuits, n° 13) · fiche Exo7 « Suites et séries de fonctions » (n° 14).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Suites de fonctions** $f_n : I \to \mathbb{R}$.
> - **Convergence simple** vers $f$ : pour tout $x \in I$, $f_n(x) \to f(x)$.
> - **Convergence uniforme** vers $f$ sur $I$ : $\|f_n - f\|_\infty = \sup_{x \in I}|f_n(x) - f(x)| \to 0$. Elle entraîne la convergence simple.
> - **Méthodes** : pour montrer la convergence uniforme, majorer $|f_n(x) - f(x)| \leqslant \alpha_n$ avec $\alpha_n$ **indépendant de $x$** et $\alpha_n \to 0$, ou calculer le sup (étude de fonction). Pour la nier, trouver des $x_n$ tels que $|f_n(x_n) - f(x_n)|$ ne tende pas vers $0$.
>
> **Théorèmes de régularité** (« sur tout segment » suffit pour la continuité et la dérivation) :
> - **continuité** : une limite uniforme de fonctions continues est continue ;
> - **intégration** : si $f_n \to f$ uniformément sur $[a, b]$, avec les $f_n$ continues, alors $\int_a^bf_n \to \int_a^bf$ ;
> - **dérivation** : si les $f_n$ sont $C^1$, si $(f_n)$ converge simplement vers $f$ et si $(f_n')$ converge uniformément vers $g$, alors $f$ est $C^1$ et $f' = g$ ;
> - **double limite** : si $f_n \to f$ uniformément sur $I$ et si $f_n(x) \to \ell_n$ quand $x \to a$ (borne de $I$, éventuellement infinie), alors $(\ell_n)$ converge et $f(x) \to \lim\ell_n$.
>
> **Séries de fonctions** $\sum f_n$ : on applique ce qui précède à la suite des sommes partielles $S_n = \sum_{k=0}^nf_k$.
> - Convergence uniforme $\iff$ le reste $R_n = \sum_{k > n}f_k$ tend uniformément vers $0$ (après la convergence simple).
> - **Convergence normale** : $\sum\|f_n\|_\infty$ converge. Elle entraîne la convergence uniforme et la convergence absolue en tout point.
> - **Séries alternées** : si, pour chaque $x$, $(|f_n(x)|)$ décroît vers $0$ et les signes alternent, alors $|R_n(x)| \leqslant |f_{n+1}(x)|$ ; majorer ce terme uniformément donne la convergence uniforme.
> - Régularité terme à terme : continuité, intégration sur un segment ($\int\sum = \sum\int$) et dérivation (convergence uniforme de $\sum f_n'$) sous convergence uniforme.

## Partie 1 — Échauffement : exercices classiques

*Les exemples de référence du cours : chacun montre ce que la convergence uniforme garantit, et ce qu'elle ne garantit pas.*

**§ 1 — Convergence simple, convergence uniforme**

### Exercice 1 ★
*Exercice classique : la suite $x^n$.*

Soit $f_n(x) = x^n$ sur $[0, 1]$.
1. Déterminer la limite simple $f$ de $(f_n)$.
2. La convergence est-elle uniforme sur $[0, 1]$ ? Sur $[0, a]$, avec $0 < a < 1$ ?
3. Comparer $\int_0^1f_n$ et $\int_0^1f$. Qu'en conclure ?

> [!success]- Corrigé
> 1. $f(x) = 0$ si $0 \leqslant x < 1$, et $f(1) = 1$.
> 2. Les $f_n$ sont continues et $f$ ne l'est pas en $1$ : la convergence n'est **pas** uniforme sur $[0, 1]$ (sinon $f$ serait continue). Directement : $\sup_{[0, 1[}|x^n - 0| = 1$. Sur $[0, a]$ : $\sup|f_n - f| = a^n \to 0$, la convergence est uniforme.
> 3. $\int_0^1f_n = \frac{1}{n + 1} \to 0 = \int_0^1f$ : les intégrales convergent **sans** convergence uniforme. Le théorème d'intégration donne une condition suffisante, pas nécessaire.

> [!warning]- À surveiller
> - L'argument « la limite n'est pas continue » est le plus rapide pour nier la convergence uniforme, mais il ne sert que si la limite est discontinue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exercice classique : une bosse qui glisse.*

Pour $x \geqslant 0$, on pose $f_n(x) = nxe^{-nx}$ et $g_n(x) = n^2xe^{-nx}$.
1. Montrer que $(f_n)$ et $(g_n)$ convergent simplement vers $0$ sur $\mathbb{R}_+$.
2. Calculer $\|f_n\|_\infty$ sur $\mathbb{R}_+$. La convergence de $(f_n)$ est-elle uniforme sur $\mathbb{R}_+$ ? Sur $[a, +\infty[$, avec $a > 0$ ?
3. Calculer $\int_0^1f_n$ et $\int_0^1g_n$, puis leurs limites. Que peut-on dire de la convergence de $(g_n)$ sur $[0, 1]$ ?

> [!success]- Corrigé
> 1. En $0$, tout est nul. Pour $x > 0$, $n^2xe^{-nx} \to 0$ par croissances comparées, donc aussi $nxe^{-nx}$.
> 2. $f_n'(x) = ne^{-nx}(1 - nx)$ : $f_n$ croît sur $\big[0, \frac1n\big]$, décroît ensuite, et $\|f_n\|_\infty = f_n\big(\frac1n\big) = \frac1e$. Ce sup ne tend pas vers $0$ : pas de convergence uniforme sur $\mathbb{R}_+$. Sur $[a, +\infty[$, dès que $\frac1n \leqslant a$, $f_n$ y est décroissante, donc $\sup_{[a, +\infty[}f_n = nae^{-na} \to 0$ : convergence uniforme.
> 3. Avec $u = nx$ et $\int_0^nue^{-u}\,du = 1 - (n + 1)e^{-n}$ (intégration par parties) :
>    - $\int_0^1f_n = \frac{1 - (n + 1)e^{-n}}{n} \to 0$ ;
>    - $\int_0^1g_n = 1 - (n + 1)e^{-n} \to 1$ ;
>    - or la limite simple de $(g_n)$ est nulle, d'intégrale $0 \neq 1$ : la convergence de $(g_n)$ n'est pas uniforme sur $[0, 1]$, sinon les intégrales tendraient vers $0$.

> [!warning]- À surveiller
> - La bosse de hauteur constante se déplace vers $0$ : la convergence est uniforme loin de $0$ (« sur tout $[a, +\infty[$ »), pas sur $\mathbb{R}_+$. C'est la situation la plus fréquente.
> - Pour les $g_n$, la bosse a une hauteur $\frac ne$ qui explose et une aire qui tend vers $1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exercice classique : la convergence uniforme ne conserve pas la dérivabilité.*

Pour $x \in \mathbb{R}$, on pose $f_n(x) = \sqrt{x^2 + \frac{1}{n^2}}$.
1. Montrer que $(f_n)$ converge uniformément sur $\mathbb{R}$ vers $x \mapsto |x|$.
2. Les $f_n$ sont-elles dérivables ? Et la limite ? Pourquoi le théorème de dérivation ne s'applique-t-il pas ?

> [!success]- Corrigé
> 1. Par la quantité conjuguée :
> $$0 \leqslant f_n(x) - |x| = \frac{1/n^2}{f_n(x) + |x|} \leqslant \frac{1/n^2}{1/n} = \frac1n,$$
>       car $f_n(x) \geqslant \frac1n$. Le majorant ne dépend pas de $x$ : $\|f_n - |\cdot|\|_\infty \leqslant \frac1n \to 0$.
> 2. Les $f_n$ sont de classe $C^\infty$ (la racine porte sur une quantité $> 0$), la limite n'est pas dérivable en $0$. Le théorème exige la convergence uniforme des **dérivées** : ici $f_n'(x) = \frac{x}{f_n(x)}$ converge simplement vers $-1$, $0$ ou $1$ selon le signe de $x$, limite discontinue, donc pas uniformément.

> [!warning]- À surveiller
> - Une limite uniforme de fonctions dérivables peut n'être dérivable nulle part (fonction de Weierstrass) : pour dériver, on contrôle toujours les dérivées.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Séries de fonctions**

### Exercice 4 ★★
*Exercice classique : convergence uniforme sans convergence normale.*

Pour $x \geqslant 0$, on pose $S(x) = \sum_{n=1}^{+\infty}\frac{(-1)^n}{n + x}$.
1. Montrer que la série converge simplement sur $\mathbb{R}_+$.
2. Montrer qu'elle converge uniformément sur $\mathbb{R}_+$ et en déduire que $S$ est continue.
3. La convergence est-elle normale ? Absolue ?
4. Déterminer la limite de $S$ en $+\infty$.

> [!success]- Corrigé
> 1. Pour $x \geqslant 0$ fixé, $\frac{1}{n + x}$ décroît vers $0$ : la série converge par le critère des séries alternées.
> 2. Ce critère donne aussi $|R_n(x)| \leqslant \frac{1}{n + 1 + x} \leqslant \frac{1}{n + 1}$, majorant indépendant de $x$ : $\sup_{\mathbb{R}_+}|R_n| \to 0$, la convergence est uniforme. Les termes sont continus, donc $S$ est continue sur $\mathbb{R}_+$.
> 3. $\big\|\frac{(-1)^n}{n + x}\big\|_\infty = \frac1n$ (atteint en $x = 0$), et $\sum\frac1n$ diverge : pas de convergence normale. Pas de convergence absolue non plus : $\frac{1}{n + x} \sim \frac1n$.
> 4. $|S(x)| \leqslant |f_1(x)| = \frac{1}{1 + x} \to 0$.

> [!warning]- À surveiller
> - Convergence normale $\Rightarrow$ convergence uniforme, mais pas l'inverse. Quand la série est alternée, le critère des séries alternées est l'outil pour la convergence uniforme.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exercice classique : la fonction zêta de Riemann.*

Pour $x$ réel, on pose $\zeta(x) = \sum_{n=1}^{+\infty}\frac{1}{n^x}$.
1. Déterminer l'ensemble de définition de $\zeta$.
2. Montrer que $\zeta$ est continue sur $]1, +\infty[$.
3. Montrer que $\zeta$ est de classe $C^1$ sur $]1, +\infty[$, et donner son sens de variation.
4. Montrer que $\frac{1}{x - 1} \leqslant \zeta(x) \leqslant 1 + \frac{1}{x - 1}$ pour $x > 1$. En déduire les limites de $\zeta$ en $1$ et en $+\infty$, et un équivalent en $1$.

> [!success]- Corrigé
> 1. Série de Riemann : elle converge si et seulement si $x > 1$.
> 2. Soit $a > 1$. Pour $x \geqslant a$, $0 < \frac{1}{n^x} \leqslant \frac{1}{n^a}$, terme général d'une série convergente : convergence normale sur $[a, +\infty[$. Donc $\zeta$ est continue sur tout $[a, +\infty[$, donc sur $]1, +\infty[$.
> 3. Les termes $x \mapsto e^{-x\ln n}$ sont $C^1$, de dérivées $-\frac{\ln n}{n^x}$. Sur $[a, +\infty[$, $\big|\frac{\ln n}{n^x}\big| \leqslant \frac{\ln n}{n^a}$, sommable (c'est $o\big(\frac{1}{n^b}\big)$ pour $1 < b < a$) : la série des dérivées converge normalement. Donc $\zeta$ est $C^1$ et $\zeta'(x) = -\sum_{n \geqslant 2}\frac{\ln n}{n^x} < 0$ : $\zeta$ est strictement décroissante.
> 4. $t \mapsto t^{-x}$ décroît, donc $\int_n^{n+1}t^{-x}\,dt \leqslant n^{-x} \leqslant \int_{n-1}^nt^{-x}\,dt$ pour $n \geqslant 2$. En sommant, avec $\int_1^{+\infty}t^{-x}\,dt = \frac{1}{x - 1}$ :
>    - la première inégalité, pour $n \geqslant 1$, donne $\frac{1}{x - 1} \leqslant \zeta(x)$ ;
>    - la seconde, pour $n \geqslant 2$, donne $\zeta(x) - 1 \leqslant \frac{1}{x - 1}$ ;
>    - donc $\zeta(x) \to +\infty$ en $1^+$, avec $\zeta(x) \sim \frac{1}{x - 1}$, et $\zeta(x) \to 1$ en $+\infty$.

> [!warning]- À surveiller
> - Il n'y a pas convergence normale sur $]1, +\infty[$ tout entier ($\sup\frac{1}{n^x} = \frac1n$) : on travaille sur $[a, +\infty[$, puis on conclut car la continuité et la dérivabilité sont des propriétés **locales**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Suites et séries de fonctions » (exercices de Jean-Louis Rouget), dans l'ordre des notions.*

**§ A — Suites de fonctions**

### Exercice 6 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 1.*

Étudier la convergence simple et la convergence uniforme (sur l'ensemble indiqué, puis sur des parties bien choisies) des suites de fonctions suivantes :
1. $f_n(x) = \frac{nx}{1 + n^2x^2}$ sur $\mathbb{R}$ ;
2. $f_n(x) = e^{-x}\sum_{k=0}^n\frac{x^k}{k!}$ sur $\mathbb{R}_+$ ;
3. $f_n(x) = n(1 - x)^n\sin\big(\frac{\pi x}{2}\big)$ sur $[0, 1]$.

> [!success]- Corrigé
> 1. $f_n(0) = 0$ et, pour $x \neq 0$, $f_n(x) \sim \frac{1}{nx} \to 0$ : limite simple nulle. Mais $f_n\big(\frac1n\big) = \frac12$ : pas de convergence uniforme sur $\mathbb{R}$. Pour $|x| \geqslant a > 0$, $|f_n(x)| \leqslant \frac{1}{n|x|} \leqslant \frac{1}{na}$ : convergence uniforme sur $]-\infty, -a] \cup [a, +\infty[$.
> 2. La somme tend vers $e^x$ : $f_n \to 1$ simplement. Pour $n$ fixé, $f_n(x) \to 0$ quand $x \to +\infty$ (polynôme fois $e^{-x}$), donc $\sup_{\mathbb{R}_+}|1 - f_n| \geqslant 1$ : pas de convergence uniforme sur $\mathbb{R}_+$. Sur $[0, a]$ :
> $$0 \leqslant 1 - f_n(x) = e^{-x}\sum_{k > n}\frac{x^k}{k!} \leqslant \sum_{k > n}\frac{a^k}{k!},$$
>       reste d'une série convergente, indépendant de $x$ : convergence uniforme sur tout $[0, a]$.
> 3. $f_n(0) = f_n(1) = 0$ et, pour $0 < x < 1$, $n(1 - x)^n \to 0$ : limite simple nulle. Mais
> $$f_n\Big(\frac1n\Big) = \Big(1 - \frac1n\Big)^n \times n\sin\frac{\pi}{2n} \to \frac1e \times \frac\pi2 \neq 0,$$
>       donc pas de convergence uniforme sur $[0, 1]$. Sur $[a, 1]$ : $|f_n(x)| \leqslant n(1 - a)^n \to 0$, convergence uniforme.

> [!warning]- À surveiller
> - Pour nier la convergence uniforme, chercher le point « où ça se passe » : souvent $x_n = \frac1n$, là où la bosse se trouve.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 2, question 1.*

Pour $n \in \mathbb{N}^*$, on pose $f_n(x) = \big(1 - \frac xn\big)^n$ si $0 \leqslant x \leqslant n$, et $f_n(x) = 0$ si $x > n$. Montrer que $(f_n)$ converge uniformément sur $\mathbb{R}_+$ vers $x \mapsto e^{-x}$.

> [!tip]- Indication
> Montrer que $0 \leqslant e^{-x} - f_n(x) \leqslant \frac{x^2e^{-x}}{n}$ pour $0 \leqslant x \leqslant n$, en utilisant $\ln(1 + u) \leqslant u$ et l'inégalité de Bernoulli $(1 - v)^n \geqslant 1 - nv$ pour $v \in [0, 1]$.

> [!success]- Corrigé
> Soit $0 \leqslant x < n$ (le cas $x = n$ est immédiat).
> - $n\ln\big(1 - \frac xn\big) \leqslant -x$, donc $f_n(x) \leqslant e^{-x}$.
> - De même $\big(1 + \frac xn\big)^n \leqslant e^x$, donc $e^xf_n(x) \geqslant \big(1 - \frac{x^2}{n^2}\big)^n \geqslant 1 - \frac{x^2}{n}$ (Bernoulli), puis $e^{-x} - f_n(x) \leqslant \frac{x^2e^{-x}}{n}$.
>
> Comme $x^2e^{-x}$ est maximal en $x = 2$, $\sup_{[0, n]}|e^{-x} - f_n(x)| \leqslant \frac{4}{e^2n}$. Sur $[n, +\infty[$, $|e^{-x} - 0| \leqslant e^{-n}$. Donc $\|e^{-x} - f_n\|_\infty \leqslant \max\big(\frac{4}{e^2n}, e^{-n}\big) \to 0$.

> [!warning]- À surveiller
> - La question 2 de la fiche en déduit l'intégrale de Gauss ; elle demande de contrôler une intégrale sur un intervalle **infini**, où la convergence uniforme ne suffit pas. Le TD 24 fait ce calcul par les intégrales de Wallis.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 4.*

Soit $(P_n)$ une suite de polynômes qui converge uniformément sur $\mathbb{R}$ vers une fonction $f$. Montrer que $f$ est un polynôme.

> [!tip]- Indication
> Un polynôme borné sur $\mathbb{R}$ est constant.

> [!success]- Corrigé
> Il existe $N$ tel que $\|P_n - f\|_\infty \leqslant \frac12$ pour $n \geqslant N$, donc $\|P_n - P_N\|_\infty \leqslant 1$. Le polynôme $P_n - P_N$ est borné sur $\mathbb{R}$, donc constant : $P_n = P_N + c_n$. Puis $c_n = P_n(0) - P_N(0) \to f(0) - P_N(0) = c$, et pour tout $x$, $f(x) = \lim P_n(x) = P_N(x) + c$ : $f$ est un polynôme.

> [!warning]- À surveiller
> - Contraste avec le théorème de Weierstrass (partie 3) : sur un **segment**, toute fonction continue est limite uniforme de polynômes ; sur $\mathbb{R}$, seuls les polynômes le sont.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Séries de fonctions**

### Exercice 9 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 7.*

Étudier la convergence simple, absolue, uniforme et normale des séries de fonctions de termes généraux :
1. $f_n(x) = nx^2e^{-x\sqrt n}$ sur $\mathbb{R}_+$ ;
2. $f_n(x) = \frac{1}{n + n^3x^2}$ sur $\mathbb{R}_+^*$ ;
3. $f_n(x) = (-1)^n\frac{x}{(1 + x^2)^n}$ sur $\mathbb{R}$, pour $n \geqslant 1$.

> [!success]- Corrigé
> 1. Pour $x > 0$, $n^2f_n(x) \to 0$, donc la série converge (absolument : termes positifs) ; en $0$ tout est nul. L'étude de $x \mapsto x^2e^{-x\sqrt n}$ donne un maximum en $x = \frac{2}{\sqrt n}$, d'où $\|f_n\|_\infty = \frac{4}{e^2}$ : ni convergence normale, ni uniforme sur $\mathbb{R}_+$, car $\sup R_n \geqslant \sup f_{n+1} = \frac{4}{e^2}$. Sur $[a, +\infty[$, dès que $\frac{2}{\sqrt n} \leqslant a$, $\sup f_n = na^2e^{-a\sqrt n}$, terme général sommable : convergence normale.
> 2. Pour $x > 0$, $0 < f_n(x) \leqslant \frac{1}{n^3x^2}$ : convergence simple et absolue. $\sup_{\mathbb{R}_+^*}f_n = \frac1n$ (quand $x \to 0$) : pas de convergence normale. Pas de convergence uniforme non plus : $R_n(x) \geqslant \sum_{k=n+1}^{2n}\frac{1}{k + k^3x^2} \to \sum_{k=n+1}^{2n}\frac1k \geqslant \frac12$ quand $x \to 0$. Sur $[a, +\infty[$, $f_n \leqslant \frac{1}{a^2n^3}$ : convergence normale.
> 3. Pour $x \neq 0$, c'est une série géométrique de raison $\frac{-1}{1 + x^2}$, de module $< 1$ : convergence absolue, et $\sum_{n \geqslant 1}|f_n(x)| = \frac{1}{|x|}$ ; en $0$, tout est nul. Cette somme est discontinue en $0$ : pas de convergence normale sur $\mathbb{R}$ (elle rendrait $\sum|f_n|$ continue). Mais la série est alternée, $(|f_n(x)|)$ décroît vers $0$, et
> $$|R_n(x)| \leqslant \frac{|x|}{(1 + x^2)^{n+1}} \leqslant \frac{1}{\sqrt{2n + 1}},$$
>       le maximum étant atteint en $x = \frac{1}{\sqrt{2n + 1}}$ : **convergence uniforme** sur $\mathbb{R}$.

> [!warning]- À surveiller
> - En 2, montrer la non-convergence uniforme par un « paquet » de termes (ici de $n + 1$ à $2n$) est une technique classique.
> - En 3, la convergence est uniforme mais ni normale ni « absolument uniforme » : les quatre modes de convergence sont bien distincts.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 8.*

Montrer que pour tout réel $a > 0$ :
$$\int_0^1\frac{dx}{1 + x^a} = \sum_{n=0}^{+\infty}\frac{(-1)^n}{1 + na}.$$
Que donnent les cas $a = 1$ et $a = 2$ ?

> [!tip]- Indication
> La série $\sum(-x^a)^n$ ne converge pas uniformément sur $[0, 1]$ : écrire une somme géométrique **finie** avec son reste exact.

> [!success]- Corrigé
> Pour $x \in [0, 1]$ :
> $$\frac{1}{1 + x^a} = \sum_{k=0}^n(-1)^kx^{ka} + \frac{(-1)^{n+1}x^{(n+1)a}}{1 + x^a}.$$
> En intégrant sur $[0, 1]$ :
> $$\int_0^1\frac{dx}{1 + x^a} = \sum_{k=0}^n\frac{(-1)^k}{1 + ka} + (-1)^{n+1}\int_0^1\frac{x^{(n+1)a}}{1 + x^a}\,dx,$$
> et la dernière intégrale est comprise entre $0$ et $\int_0^1x^{(n+1)a}\,dx = \frac{1}{(n + 1)a + 1} \to 0$. Cas particuliers :
> - $a = 1$ : $\ln 2 = 1 - \frac12 + \frac13 - \cdots$ ;
> - $a = 2$ : $\frac\pi4 = 1 - \frac13 + \frac15 - \cdots$ (formule de Leibniz).

> [!warning]- À surveiller
> - Ne pas invoquer l'intégration terme à terme : la convergence n'est pas uniforme près de $x = 1$. Le reste explicite règle le problème.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 5.*

Pour $x \in ]-1, 1[$, on pose $f(x) = \sum_{n=1}^{+\infty}\frac{x^n\sin(nx)}{n}$.
1. Montrer que $f$ est de classe $C^1$ sur $]-1, 1[$.
2. Calculer $f'(x)$ et en déduire que $f(x) = \arctan\Big(\frac{x\sin x}{1 - x\cos x}\Big)$.

> [!tip]- Indication
> 2. Écrire la dérivée du terme général comme la partie imaginaire de $(1 + ix)e^{ix}z^{n-1}$, avec $z = xe^{ix}$.

> [!success]- Corrigé
> 1. Soit $0 < a < 1$. Sur $[-a, a]$, $|f_n(x)| \leqslant \frac{a^n}{n}$ et
> $$f_n'(x) = x^{n-1}\sin(nx) + x^n\cos(nx), \qquad |f_n'(x)| \leqslant a^{n-1} + a^n.$$
>       Les séries $\sum f_n$ et $\sum f_n'$ convergent normalement sur $[-a, a]$ : $f$ est $C^1$ sur tout $[-a, a]$, donc sur $]-1, 1[$, et $f' = \sum f_n'$.
> 2. $f_n'(x) = \operatorname{Im}\big((1 + ix)e^{ix}z^{n-1}\big)$ avec $z = xe^{ix}$, $|z| < 1$. En sommant la série géométrique, puis en multipliant par le conjugué $1 - xe^{-ix}$ :
> $$f'(x) = \operatorname{Im}\frac{(1 + ix)e^{ix}}{1 - xe^{ix}} = \frac{\operatorname{Im}\big((1 + ix)(e^{ix} - x)\big)}{1 - 2x\cos x + x^2} = \frac{\sin x + x\cos x - x^2}{1 - 2x\cos x + x^2}.$$
>       Soit $g(x) = \arctan u(x)$ avec $u(x) = \frac{x\sin x}{1 - x\cos x}$, bien définie car $1 - x\cos x > 0$. Le calcul donne :
>    - $u'(x) = \frac{\sin x + x\cos x - x^2}{(1 - x\cos x)^2}$ ;
>    - $1 + u(x)^2 = \frac{1 - 2x\cos x + x^2}{(1 - x\cos x)^2}$ ;
>    - donc $g' = \frac{u'}{1 + u^2} = f'$ sur l'intervalle $]-1, 1[$, et $f(0) = g(0) = 0$ : $f = g$.

> [!warning]- À surveiller
> - On établit la convergence normale sur les segments $[-a, a]$, pas sur $]-1, 1[$ : $\sup_{]-1, 1[}|f_n'|$ ne tend pas vers $0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Suites et séries de fonctions », exercice 11.*

Pour $x > 0$, on pose $f(x) = \sum_{n=0}^{+\infty}e^{-x\sqrt n}$. Justifier que $f$ est bien définie, puis trouver un équivalent simple de $f$ en $0$ à droite.

> [!success]- Corrigé
> Pour $x > 0$, $n^2e^{-x\sqrt n} \to 0$ : la série converge. La fonction $\varphi : t \mapsto e^{-x\sqrt t}$ décroît sur $\mathbb{R}_+$, donc pour $n \geqslant 1$, $\int_n^{n+1}\varphi \leqslant \varphi(n) \leqslant \int_{n-1}^n\varphi$. Avec $u = x\sqrt t$ :
> $$\int_0^{+\infty}e^{-x\sqrt t}\,dt = \frac{2}{x^2}\int_0^{+\infty}ue^{-u}\,du = \frac{2}{x^2}.$$
> En sommant, et avec $\int_0^1\varphi \leqslant 1$ :
> $$\frac{2}{x^2} - 1 \leqslant \int_1^{+\infty}\varphi \leqslant f(x) - 1 \leqslant \int_0^{+\infty}\varphi = \frac{2}{x^2}.$$
> Donc $\frac{2}{x^2} \leqslant f(x) \leqslant 1 + \frac{2}{x^2}$, et $f(x) \sim \frac{2}{x^2}$ en $0^+$.

> [!warning]- À surveiller
> - Comparaison série-intégrale : encadrer **chaque terme** par deux intégrales (fonction monotone), puis sommer. Même méthode qu'à l'exercice sur $\zeta$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★★
*Exo7, fiche « Suites et séries de fonctions », exercice 10.*

Pour $t \in \mathbb{R}$, on pose $f(t) = \sum_{n=1}^{+\infty}\frac{\arctan(nt)}{n^2}$. Faire l'étude complète de $f$ : ensemble de définition, parité, continuité, limites en $\pm\infty$, dérivabilité sur $\mathbb{R}^*$, sens de variation. Vérifier que $f$ n'est pas dérivable en $0$, et tracer l'allure du graphe.

> [!tip]- Indication
> En $0$ : pour $u \in [0, 1]$, $\arctan u \geqslant \frac\pi4u$ (concavité), et on ne garde que les $n \leqslant \frac1t$.

> [!success]- Corrigé
> - **Définition, continuité** : $\big|\frac{\arctan(nt)}{n^2}\big| \leqslant \frac{\pi}{2n^2}$, convergence normale sur $\mathbb{R}$ : $f$ est définie et continue sur $\mathbb{R}$, et impaire.
> - **Limite** : chaque terme tend vers $\frac{\pi}{2n^2}$ en $+\infty$ ; par le théorème de la double limite (convergence uniforme), $f(t) \to \frac\pi2 \cdot \frac{\pi^2}{6} = \frac{\pi^3}{12}$, et $-\frac{\pi^3}{12}$ en $-\infty$.
> - **Dérivabilité sur $\mathbb{R}^*$** : la dérivée du terme général est $\frac{1}{n(1 + n^2t^2)}$. Sur $[a, +\infty[$, $a > 0$, elle est majorée par $\frac{1}{a^2n^3}$ : convergence normale. Donc $f$ est $C^1$ sur $]0, +\infty[$, et sur $\mathbb{R}^*$ par imparité, avec $f' > 0$ : $f$ est strictement croissante.
> - **En $0$** : pour $0 < t \leqslant 1$ et $N = \lfloor\frac1t\rfloor$, les termes étant positifs,
> $$\frac{f(t) - f(0)}{t} \geqslant \sum_{n=1}^N\frac{\arctan(nt)}{n^2t} \geqslant \frac\pi4\sum_{n=1}^N\frac1n \xrightarrow[t \to 0^+]{} +\infty.$$
>       $f$ n'est pas dérivable en $0$ : tangente verticale.
> - **Allure** : courbe impaire, croissante, de $-\frac{\pi^3}{12}$ à $\frac{\pi^3}{12}$, avec une tangente verticale à l'origine.

> [!warning]- À surveiller
> - La convergence normale de $\sum f_n'$ n'a lieu que loin de $0$ : en $0$, les dérivées valent $\frac1n$, série divergente. C'est le signe que la dérivabilité peut tomber en $0$, et il faut alors une minoration.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : problème

*Aucun sujet de 2011 à 2021 ne porte sur la convergence uniforme. Voici donc un problème classique de niveau concours, le théorème de Weierstrass. Il prolonge l'annale 2020 sur les polynômes de Bernstein (TD 10 et 11) et utilise le théorème de Heine (TD 16).*

**Problème de type concours : polynômes de Bernstein et théorème de Weierstrass.** Source : fiche Exo7 « Suites et séries de fonctions », exercice 3. Soit $f : [0, 1] \to \mathbb{R}$ continue. Pour $n \in \mathbb{N}^*$, le $n$-ième polynôme de Bernstein associé à $f$ est
$$B_n(f) = \sum_{k=0}^n\binom nkf\Big(\frac kn\Big)X^k(1 - X)^{n-k}.$$
On note $b_k(x) = \binom nkx^k(1 - x)^{n-k}$ et $M = \|f\|_\infty$.

### Exercice 14 ★★★ (problème : théorème de Weierstrass)
1. Premiers calculs.
   - (1.1) Calculer $B_n(f)$ quand $f$ est la fonction $x \mapsto 1$, puis $x \mapsto x$, puis $x \mapsto x(x - 1)$.
   - (1.2) En déduire que $\sum_{k=0}^n\binom nk(k - nX)^2X^k(1 - X)^{n-k} = nX(1 - X)$.
2. Convergence uniforme. Soit $\varepsilon > 0$.
   - (2.1) Justifier l'existence de $\alpha > 0$ tel que $|x - y| \leqslant \alpha \Rightarrow |f(x) - f(y)| \leqslant \varepsilon$ pour tous $x$, $y \in [0, 1]$.
   - (2.2) Soit $x \in [0, 1]$. En séparant les entiers $k$ tels que $\big|x - \frac kn\big| \leqslant \alpha$ et les autres, montrer que $|B_n(f)(x) - f(x)| \leqslant \varepsilon + \frac{M}{2n\alpha^2}$.
   - (2.3) En déduire que $(B_n(f))$ converge uniformément vers $f$ sur $[0, 1]$.
3. Théorème de Weierstrass : montrer que toute fonction continue sur un segment $[a, b]$ est limite uniforme sur $[a, b]$ d'une suite de polynômes.
4. Interprétation probabiliste. Soit $x \in [0, 1]$ et $S_n$ de loi $\mathcal{B}(n, x)$. Montrer que $B_n(f)(x) = E\big(f(\frac{S_n}{n})\big)$, et relire les questions 1.2 et 2.2 en termes de variance et d'inégalité de Bienaymé-Tchebychev.

> [!tip]- Indication
> 1.1. Pour $x \mapsto x^2$, écrire $k^2 = k(k - 1) + k$ et utiliser $k(k - 1)\binom nk = n(n - 1)\binom{n-2}{k-2}$.
> 2.2. Comme $\sum_kb_k(x) = 1$, $B_n(f)(x) - f(x) = \sum_k\big(f(\frac kn) - f(x)\big)b_k(x)$. Pour les $k$ « loin » de $nx$, $1 < \frac{(k - nx)^2}{n^2\alpha^2}$.

> [!success]- Corrigé
> 1. Premiers calculs.
>    - (1.1) $B_n(1) = (X + 1 - X)^n = 1$. Avec $\frac kn\binom nk = \binom{n-1}{k-1}$, $B_n(x) = X\big(X + (1 - X)\big)^{n-1} = X$. De même, $\sum_kk(k - 1)b_k = n(n - 1)X^2$, donc $B_n(x^2) = X^2 + \frac{X(1 - X)}{n}$, et
> $$B_n\big(x(x - 1)\big) = B_n(x^2) - B_n(x) = \Big(1 - \frac1n\Big)X(X - 1).$$
>    - (1.2) En développant, $\sum_k(k - nX)^2b_k = \sum_kk^2b_k - 2nX\sum_kkb_k + n^2X^2\sum_kb_k$, soit
> $$n(n - 1)X^2 + nX - 2n^2X^2 + n^2X^2 = nX(1 - X).$$
> 2. Convergence uniforme.
>    - (2.1) $f$ est continue sur le segment $[0, 1]$, donc uniformément continue (théorème de Heine).
>    - (2.2) Sur les $k$ « proches » ($|x - \frac kn| \leqslant \alpha$), $|f(\frac kn) - f(x)| \leqslant \varepsilon$, et leur contribution est au plus $\varepsilon\sum_kb_k(x) = \varepsilon$. Sur les autres, $|f(\frac kn) - f(x)| \leqslant 2M$ et $1 < \frac{(k - nx)^2}{n^2\alpha^2}$, d'où, par 1.2, une contribution au plus
> $$\frac{2M}{n^2\alpha^2}\sum_k(k - nx)^2b_k(x) = \frac{2Mx(1 - x)}{n\alpha^2} \leqslant \frac{M}{2n\alpha^2},$$
>       car $x(1 - x) \leqslant \frac14$.
>    - (2.3) Le majorant ne dépend pas de $x$. Pour $n \geqslant N$, avec $\frac{M}{2N\alpha^2} \leqslant \varepsilon$, on a $\|B_n(f) - f\|_\infty \leqslant 2\varepsilon$.
> 3. Soit $g$ continue sur $[a, b]$ et $f(t) = g\big(a + t(b - a)\big)$, continue sur $[0, 1]$. Les polynômes $Q_n(x) = B_n(f)\big(\frac{x - a}{b - a}\big)$ vérifient $\sup_{[a, b]}|Q_n - g| = \sup_{[0, 1]}|B_n(f) - f| \to 0$.
> 4. $P(S_n = k) = b_k(x)$, donc par le théorème de transfert, $E\big(f(\frac{S_n}{n})\big) = \sum_kf(\frac kn)b_k(x) = B_n(f)(x)$. Dans ce langage :
>    - 1.1 dit que $E(S_n) = nx$, et 1.2 que $V(S_n) = nx(1 - x)$ ;
>    - en 2.2, la contribution des $k$ « loin » est au plus $2MP\big(|\frac{S_n}{n} - x| > \alpha\big)$, que Bienaymé-Tchebychev majore par $\frac{2Mx(1 - x)}{n\alpha^2}$ (TD 27).

> [!warning]- À surveiller
> - Le théorème de Heine est indispensable : on a besoin d'un $\alpha$ valable pour **tous** les $x$ à la fois, pour obtenir une majoration uniforme.
> - La convergence est lente : pour $f(x) = |x - \frac12|$, l'écart maximal vaut environ $0{,}12$, $0{,}040$ et $0{,}013$ pour $n = 10$, $100$ et $1000$, soit de l'ordre de $\frac{0{,}4}{\sqrt n}$.
> - Le théorème est faux sur $\mathbb{R}$ tout entier : voir l'exercice sur les limites uniformes de polynômes (partie 2).

- [ ] Fait
- [ ] Refait sans regarder (J+3)
