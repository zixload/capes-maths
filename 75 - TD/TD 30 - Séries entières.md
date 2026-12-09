---
tags: [capes, td]
chapitre: "Exo7, fiche Séries entières (J.-L. Rouget) ; CAPES 2018"
---

# TD 30 — Séries entières

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/03 - Suites et séries de fonctions|Thème 3 — Suites et séries de fonctions]] · même thème : TD 29.

**Cours** : [[15 - Notes de cours/03 - Suites et séries de fonctions/04 - Séries entières et rayon de convergence|Séries entières et rayon de convergence]] · [[15 - Notes de cours/03 - Suites et séries de fonctions/05 - Développements en série entière usuels|Développements en série entière usuels]] · fiche Exo7 « Séries entières » (dossier 30 - Cours gratuits, n° 15).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Rayon de convergence** de $\sum a_nz^n$ : $R = \sup\{r \geqslant 0 : (a_nr^n) \text{ est bornée}\} \in [0, +\infty]$ (lemme d'Abel). La série converge absolument pour $|z| < R$ et diverge grossièrement pour $|z| > R$ ; sur le cercle $|z| = R$, tout peut arriver.
> - **D'Alembert** : si $\big|\frac{a_{n+1}}{a_n}\big| \to \ell$, alors $R = \frac1\ell$ (avec $\frac10 = +\infty$). Pour une série lacunaire ($\sum a_nz^{2n}$…), appliquer la règle à la série numérique $\sum|a_nz^{2n}|$, à $z$ fixé.
> - **Comparaison** : si $|a_n| \leqslant |b_n|$, alors $R_a \geqslant R_b$ ; si $a_n \sim b_n$, mêmes rayons. Si $(a_nz_0^n)$ est bornée, $R \geqslant |z_0|$ ; si $\sum a_nz_0^n$ diverge, $R \leqslant |z_0|$.
> - $\sum a_nz^n$, $\sum na_nz^{n-1}$ et $\sum\frac{a_n}{n + 1}z^{n+1}$ ont le même rayon.
>
> **Régularité** (variable réelle, $R > 0$) : la série converge normalement sur tout $[-r, r]$, $r < R$. Sa somme $f$ est continue, et même $C^\infty$, sur $]-R, R[$ ; on la dérive et on l'intègre terme à terme, et $a_n = \frac{f^{(n)}(0)}{n!}$. **Unicité** des coefficients : si deux séries entières ont la même somme près de $0$, elles ont les mêmes coefficients.
>
> **Développements usuels** :
> - $R = +\infty$ : $e^x = \sum\frac{x^n}{n!}$, $\operatorname{ch}x = \sum\frac{x^{2n}}{(2n)!}$, $\operatorname{sh}x = \sum\frac{x^{2n+1}}{(2n+1)!}$, $\cos x = \sum\frac{(-1)^nx^{2n}}{(2n)!}$, $\sin x = \sum\frac{(-1)^nx^{2n+1}}{(2n+1)!}$ ;
> - $R = 1$ : $\frac{1}{1 - x} = \sum x^n$, $\ln(1 + x) = \sum_{n \geqslant 1}\frac{(-1)^{n-1}x^n}{n}$, $\arctan x = \sum\frac{(-1)^nx^{2n+1}}{2n + 1}$ ;
> - $R = 1$ si $\alpha \notin \mathbb{N}$ : $(1 + x)^\alpha = \sum_n\frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}x^n$.
>
> **Méthodes pour développer $f$** : opérations sur les développements connus (somme, produit de Cauchy, décomposition en éléments simples), dérivation ou intégration terme à terme, équation différentielle vérifiée par $f$, ou majoration du reste de Taylor.

## Partie 1 — Échauffement : exercices classiques

*Les trois gestes de base : trouver un rayon, calculer une somme, développer une fonction.*

**§ 1 — Rayon de convergence et sommes**

### Exercice 1 ★
*Exercice classique : rayons de convergence.*

Déterminer le rayon de convergence des séries entières suivantes :
1. $\sum n^2z^n$ ;
2. $\sum\frac{z^n}{n!}$ ;
3. $\sum n!\,z^n$ ;
4. $\sum\frac{n^n}{n!}z^n$ ;
5. $\sum 2^nz^{2n}$ ;
6. $\sum\sin(n)\,z^n$.

> [!tip]- Indication
> 5. Série lacunaire : appliquer la règle de d'Alembert à la série numérique $\sum|2^nz^{2n}|$, à $z \neq 0$ fixé.
> 6. Montrer que $\sin n$ ne tend pas vers $0$, avec $\sin(n + 1) = \sin n\cos 1 + \cos n\sin 1$.

> [!success]- Corrigé
> 1. $\frac{(n + 1)^2}{n^2} \to 1$ : $R = 1$.
> 2. $\frac{n!}{(n + 1)!} \to 0$ : $R = +\infty$.
> 3. $\frac{(n + 1)!}{n!} \to +\infty$ : $R = 0$.
> 4. $\frac{(n + 1)^{n+1}}{(n + 1)!} \times \frac{n!}{n^n} = \big(1 + \frac1n\big)^n \to e$ : $R = \frac1e$.
> 5. Le quotient de deux termes consécutifs vaut $2|z|^2$, qui est $< 1$ si et seulement si $|z| < \frac{1}{\sqrt2}$ : $R = \frac{1}{\sqrt2}$.
> 6. $(\sin n)$ est bornée, donc $R \geqslant 1$. Si $\sin n \to 0$, alors $\cos n\sin 1 = \sin(n + 1) - \sin n\cos 1 \to 0$, donc $\cos n \to 0$, ce qui contredit $\cos^2n + \sin^2n = 1$. Donc $\sum\sin n$ diverge grossièrement et $R \leqslant 1$ : $R = 1$.

> [!warning]- À surveiller
> - En 5, la formule $\frac{a_{n+1}}{a_n}$ n'a pas de sens : un coefficient sur deux est nul. On revient toujours à la série numérique.
> - En 6, la règle de d'Alembert ne s'applique pas ; on encadre $R$ avec « bornée en $z_0$ » et « diverge en $z_0$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exercice classique : sommes par dérivation et intégration.*

Calculer les sommes suivantes, sur l'intervalle indiqué :
1. $\sum_{n \geqslant 0}nx^n$ et $\sum_{n \geqslant 0}n^2x^n$ sur $]-1, 1[$ ;
2. $\sum_{n \geqslant 0}\frac{x^n}{n + 1}$ sur $]-1, 1[$ ;
3. $\sum_{n \geqslant 0}\frac{(n + 1)x^n}{n!}$ sur $\mathbb{R}$.

> [!success]- Corrigé
> 1. En dérivant $\sum x^n = \frac{1}{1 - x}$ terme à terme sur $]-1, 1[$ : $\sum nx^{n-1} = \frac{1}{(1 - x)^2}$, donc $\sum nx^n = \frac{x}{(1 - x)^2}$. En dérivant encore cette égalité, $\sum n^2x^{n-1} = \frac{1 + x}{(1 - x)^3}$, donc $\sum n^2x^n = \frac{x(1 + x)}{(1 - x)^3}$.
> 2. Pour $x \neq 0$, $\sum\frac{x^n}{n + 1} = \frac1x\sum\frac{x^{n+1}}{n + 1} = -\frac{\ln(1 - x)}{x}$, en intégrant $\frac{1}{1 - t}$ de $0$ à $x$. La somme vaut $1$ en $x = 0$.
> 3. $\sum\frac{nx^n}{n!} = x\sum_{n \geqslant 1}\frac{x^{n-1}}{(n - 1)!} = xe^x$, donc la somme vaut $(1 + x)e^x$.

> [!warning]- À surveiller
> - La dérivation et l'intégration terme à terme ne posent aucun problème sur l'intervalle **ouvert** $]-R, R[$ : c'est le grand confort des séries entières.
> - Le cas $x = 0$ se traite à part dès qu'on divise par $x$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Développer une fonction**

### Exercice 3 ★★
*Exercice classique : développements par intégration et éléments simples.*

Développer en série entière les fonctions suivantes, en précisant le rayon :
1. $x \mapsto \ln(1 - x)$ et $x \mapsto \arctan x$ ;
2. $x \mapsto \frac12\ln\frac{1 + x}{1 - x}$ ;
3. $x \mapsto \frac{1}{(1 - x)(2 - x)}$.

> [!success]- Corrigé
> 1. $-\ln(1 - x)$ est la primitive nulle en $0$ de $\frac{1}{1 - x} = \sum x^n$ : $\ln(1 - x) = -\sum_{n \geqslant 1}\frac{x^n}{n}$, $R = 1$. De même, $\arctan' x = \frac{1}{1 + x^2} = \sum(-1)^nx^{2n}$ pour $|x| < 1$, donc $\arctan x = \sum\frac{(-1)^nx^{2n+1}}{2n + 1}$, $R = 1$.
> 2. $\frac12\big(\ln(1 + x) - \ln(1 - x)\big) = \frac12\sum_{n \geqslant 1}\big((-1)^{n-1} + 1\big)\frac{x^n}{n} = \sum_{p \geqslant 0}\frac{x^{2p+1}}{2p + 1}$, $R = 1$. C'est $\operatorname{argth}x$.
> 3. $\frac{1}{(1 - x)(2 - x)} = \frac{1}{1 - x} - \frac{1}{2 - x}$, et $\frac{1}{2 - x} = \frac12 \times \frac{1}{1 - x/2} = \sum\frac{x^n}{2^{n+1}}$ pour $|x| < 2$. Donc
> $$\frac{1}{(1 - x)(2 - x)} = \sum_{n \geqslant 0}\Big(1 - \frac{1}{2^{n+1}}\Big)x^n,$$
>       de rayon $1$ (les coefficients tendent vers $1$).

> [!warning]- À surveiller
> - Le rayon d'une somme est au moins le plus petit des deux rayons, ici $\min(1, 2) = 1$ ; on vérifie qu'il vaut exactement $1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exercice classique : série de Taylor et développement en série entière.*

1. Soit $x \in \mathbb{R}$. Montrer que $\big|e^x - \sum_{k=0}^n\frac{x^k}{k!}\big| \leqslant e^{|x|}\frac{|x|^{n+1}}{(n + 1)!}$, et en déduire que $e^x = \sum_{n=0}^{+\infty}\frac{x^n}{n!}$.
2. Soit $f(x) = e^{-1/x^2}$ pour $x \neq 0$, et $f(0) = 0$. On admet que $f$ est $C^\infty$ sur $\mathbb{R}$ et que $f^{(n)}(0) = 0$ pour tout $n$. La fonction $f$ est-elle développable en série entière au voisinage de $0$ ?

> [!success]- Corrigé
> 1. Par l'inégalité de Taylor-Lagrange entre $0$ et $x$, le reste est majoré par $M\frac{|x|^{n+1}}{(n + 1)!}$, où $M$ est le maximum de $|\exp^{(n+1)}| = \exp$ entre $0$ et $x$, donc $M \leqslant e^{|x|}$. Et $\frac{|x|^{n+1}}{(n + 1)!} \to 0$ (terme général de la série exponentielle) : les sommes partielles tendent vers $e^x$.
> 2. Si $f(x) = \sum a_nx^n$ sur un intervalle $]-r, r[$, alors $a_n = \frac{f^{(n)}(0)}{n!} = 0$, donc $f = 0$ sur $]-r, r[$. Or $f(x) > 0$ pour $x \neq 0$ : $f$ n'est pas développable en série entière. Sa série de Taylor converge partout, mais vers la fonction nulle.

> [!warning]- À surveiller
> - Être $C^\infty$ ne suffit pas pour être développable en série entière : il faut que le reste de Taylor tende vers $0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exercice classique : la série du binôme par une équation différentielle.*

Soit $\alpha \in \mathbb{R} \setminus \mathbb{N}$.
1. Déterminer les séries entières $y = \sum a_nx^n$ solutions de $(1 + x)y' = \alpha y$ avec $y(0) = 1$, et leur rayon.
2. En déduire que pour $x \in ]-1, 1[$, $(1 + x)^\alpha = \sum_{n \geqslant 0}\frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}x^n$.
3. Application : montrer que $\frac{1}{\sqrt{1 - x}} = \sum_{n \geqslant 0}\binom{2n}{n}\frac{x^n}{4^n}$ pour $|x| < 1$.

> [!success]- Corrigé
> 1. Sur l'intervalle de convergence, $(1 + x)y' = \sum\big((n + 1)a_{n+1} + na_n\big)x^n$. Par unicité des coefficients, $(n + 1)a_{n+1} = (\alpha - n)a_n$ et $a_0 = 1$, donc $a_n = \frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}$. Aucun $a_n$ n'est nul ($\alpha \notin \mathbb{N}$) et $\big|\frac{a_{n+1}}{a_n}\big| = \frac{|\alpha - n|}{n + 1} \to 1$ : $R = 1$. Réciproquement, cette série est bien solution sur $]-1, 1[$.
> 2. Soit $S$ cette somme et $g(x) = (1 + x)^\alpha$, solution de la même équation. Alors
> $$\big(S(x)(1 + x)^{-\alpha}\big)' = (1 + x)^{-\alpha-1}\big((1 + x)S'(x) - \alpha S(x)\big) = 0,$$
>       donc $S(x)(1 + x)^{-\alpha}$ est constante, égale à $S(0) = 1$ : $S = g$.
> 3. Avec $\alpha = -\frac12$ et $x$ changé en $-x$, le coefficient de $x^n$ vaut
> $$(-1)^n\frac{(-\frac12)(-\frac32)\cdots(-\frac{2n - 1}{2})}{n!} = \frac{1 \cdot 3 \cdots (2n - 1)}{2^nn!} = \frac{(2n)!}{4^n(n!)^2} = \binom{2n}{n}\frac{1}{4^n}.$$

> [!warning]- À surveiller
> - La méthode de l'équation différentielle a deux temps : trouver la série solution (unicité des coefficients), puis montrer qu'elle coïncide avec la fonction (unicité de la solution du problème de Cauchy, ici par un calcul direct).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exercice classique : solutions développables d'une équation différentielle.*

Déterminer les séries entières $y = \sum a_nx^n$, de rayon $R > 0$, solutions de $xy'' + 2y' + xy = 0$ sur $]-R, R[$. Reconnaître leur somme.

> [!success]- Corrigé
> Sur $]-R, R[$, avec des dérivations terme à terme :
> $$xy'' + 2y' + xy = 2a_1 + \sum_{n \geqslant 2}\big(n(n + 1)a_n + a_{n-2}\big)x^{n-1}.$$
> Par unicité des coefficients, $a_1 = 0$ et $n(n + 1)a_n = -a_{n-2}$ pour $n \geqslant 2$. Donc les coefficients impairs sont nuls et $a_{2p} = \frac{(-1)^pa_0}{(2p + 1)!}$. Le rayon est infini (d'Alembert), et pour $x \neq 0$ :
> $$y(x) = a_0\sum_{p \geqslant 0}\frac{(-1)^px^{2p}}{(2p + 1)!} = a_0\frac{\sin x}{x}.$$

> [!warning]- À surveiller
> - On ne trouve qu'une droite de solutions : sur $]0, +\infty[$, l'autre solution $\frac{\cos x}{x}$ n'est pas bornée en $0$, donc pas développable en série entière.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Séries entières » (exercices de Jean-Louis Rouget).*

**§ A — Rayons et sommes**

### Exercice 7 ★★
*Exo7, fiche « Séries entières », exercice 1 (questions 1, 3, 4, 5 et 7).*

Déterminer le rayon de convergence des séries entières suivantes :
1. $\sum_{n \geqslant 1}(\ln n)^nz^n$ ;
2. $\sum_{n \geqslant 1}\big(\ln(n!)\big)^2z^n$ ;
3. $\sum_{n \geqslant 1}\Big(\frac12\Big(\operatorname{ch}\frac1n + \cos\frac1n\Big)\Big)^{n^4}z^n$ ;
4. $\sum_{n \geqslant 1}\frac{1}{n^n}\binom{2n}{n}z^n$ ;
5. $\sum_{n \geqslant 0}\frac{a^n}{1 + b^n}z^n$, avec $a > 0$ et $b \geqslant 0$.

> [!success]- Corrigé
> 1. Soit $z \neq 0$. Pour $n > e^{1/|z|}$, $|z|\ln n > 1$, donc $|(\ln n)^nz^n| > 1$ : divergence grossière. $R = 0$.
> 2. $\ln(n!) \sim n\ln n$ (Stirling, ou comparaison série-intégrale), donc $\big(\ln(n!)\big)^2 \sim n^2\ln^2n$. Même rayon que $\sum n^2\ln^2(n)\,z^n$, et d'Alembert donne $R = 1$.
> 3. $\frac12(\operatorname{ch}u + \cos u) = \sum_p\frac{u^{4p}}{(4p)!} = 1 + \frac{u^4}{24} + o(u^4)$, donc $n^4\ln\big(\frac12(\operatorname{ch}\frac1n + \cos\frac1n)\big) \to \frac{1}{24}$. Les coefficients tendent vers $e^{1/24} \neq 0$ : $R = 1$.
> 4. $\frac{a_{n+1}}{a_n} = \frac{(2n + 2)(2n + 1)}{(n + 1)^2} \times \frac{1}{n + 1}\Big(\frac{n}{n + 1}\Big)^n \to 4 \times 0 \times \frac1e = 0$ : $R = +\infty$.
> 5. Si $b > 1$, $\frac{a^n}{1 + b^n} \sim \big(\frac ab\big)^n$ et $R = \frac ba$. Si $b = 1$, le coefficient vaut $\frac{a^n}{2}$ et $R = \frac1a$. Si $b < 1$, il est équivalent à $a^n$ et $R = \frac1a$. Dans tous les cas, $R = \frac{\max(1, b)}{a}$.

> [!warning]- À surveiller
> - Remplacer les coefficients par un **équivalent** plus simple ne change pas le rayon : c'est souvent plus rapide que d'Alembert sur l'expression brute.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, fiche « Séries entières », exercice 2 (questions 1, 3 et 5).*

Après avoir déterminé le rayon, calculer sur l'intervalle ouvert de convergence :
1. $\sum_{n \geqslant 2}\frac{x^n}{n(n - 1)}$ ;
2. $\sum_{n \geqslant 0}\frac{x^n}{2n + 1}$ ;
3. $\sum_{n \geqslant 0}\frac{x^{4n}}{(4n)!}$.

> [!success]- Corrigé
> 1. $R = 1$. Avec $\frac{1}{n(n - 1)} = \frac{1}{n - 1} - \frac1n$ :
>    - $\sum_{n \geqslant 2}\frac{x^n}{n - 1} = x\sum_{m \geqslant 1}\frac{x^m}{m} = -x\ln(1 - x)$ ;
>    - $\sum_{n \geqslant 2}\frac{x^n}{n} = -\ln(1 - x) - x$ ;
>    - la somme vaut donc $(1 - x)\ln(1 - x) + x$.
> 2. $R = 1$. La somme vaut $1$ en $0$, et :
>    - pour $x = t^2$, $t \in ]0, 1[$ : $\sum\frac{t^{2n}}{2n + 1} = \frac1t\sum\frac{t^{2n+1}}{2n + 1} = \frac{\operatorname{argth}t}{t}$ ;
>    - pour $x = -s^2$, $s \in ]0, 1[$ : $\sum\frac{(-1)^ns^{2n}}{2n + 1} = \frac{\arctan s}{s}$.
> 3. $R = +\infty$. $\operatorname{ch}x + \cos x = \sum\big(1 + (-1)^n\big)\frac{x^{2n}}{(2n)!}$ ne garde que les $n$ pairs, donc la somme vaut $\frac12(\operatorname{ch}x + \cos x)$.

> [!warning]- À surveiller
> - En 2, une seule série entière, mais deux expressions selon le signe de $x$ : c'est le changement $x = \pm t^2$ qui l'impose.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, fiche « Séries entières », exercice 2 (questions 13 et 14).*

1. Soit $(a_n)$ définie par $a_0 = a_1 = 1$ et $a_{n+2} = a_{n+1} + a_n$. Déterminer le rayon et la somme de $\sum a_nx^n$.
2. Pour $n \in \mathbb{N}$, soit $a_n$ le nombre de couples $(x, y)$ d'entiers naturels tels que $x + 5y = n$. Déterminer le rayon et la somme de $\sum a_nx^n$.

> [!success]- Corrigé
> 1. Par récurrence, $1 \leqslant a_n \leqslant 2^n$, donc $R \geqslant \frac12 > 0$. Sur $]-R, R[$, avec $f$ la somme :
> $$(1 - x - x^2)f(x) = a_0 + (a_1 - a_0)x + \sum_{n \geqslant 2}(a_n - a_{n-1} - a_{n-2})x^n = 1,$$
>       donc $f(x) = \frac{1}{1 - x - x^2}$. Avec $\varphi = \frac{1 + \sqrt5}{2}$, $a_n = \frac{\varphi^{n+1} - (-1/\varphi)^{n+1}}{\sqrt5}$, donc $\frac{a_{n+1}}{a_n} \to \varphi$ et $R = \frac1\varphi = \frac{\sqrt5 - 1}{2}$ : c'est la racine de plus petit module de $1 - x - x^2$.
> 2. $a_n = \lfloor\frac n5\rfloor + 1$, donc $1 \leqslant a_n \leqslant n + 1$ et $R = 1$. Et $a_n = \sum_{k + 5l = n}1$ est le coefficient du produit de Cauchy de $\sum x^k$ et $\sum x^{5l}$ : pour $|x| < 1$, la somme vaut $\frac{1}{(1 - x)(1 - x^5)}$.

> [!warning]- À surveiller
> - Une suite récurrente linéaire a pour série génératrice une fraction rationnelle : c'est le lien entre séries entières et dénombrement (TD 25).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Développements et applications**

### Exercice 10 ★
*Exo7, fiche « Séries entières », exercice 4.*

Pour $x$ réel, on pose $f(x) = \frac{\sin x}{x}$ si $x \neq 0$, et $f(0) = 1$. Montrer que $f$ est de classe $C^\infty$ sur $\mathbb{R}$.

> [!success]- Corrigé
> Pour tout réel $x$, y compris $x = 0$, $f(x) = \sum_{n \geqslant 0}\frac{(-1)^nx^{2n}}{(2n + 1)!}$ : c'est la somme d'une série entière de rayon infini, donc une fonction $C^\infty$ sur $\mathbb{R}$.

> [!warning]- À surveiller
> - Ne pas oublier de vérifier que la formule vaut aussi en $x = 0$ : c'est exactement le rôle de la valeur $f(0) = 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Séries entières », exercice 9.*

Calculer $f(x) = \sum_{n \geqslant 0}\frac{x^n}{4n^2 - 1}$ pour $x \in ]-1, 1[$, et en déduire les sommes $\sum_{n \geqslant 0}\frac{1}{4n^2 - 1}$ et $\sum_{n \geqslant 0}\frac{(-1)^n}{4n^2 - 1}$.

> [!success]- Corrigé
> $R = 1$ et $\frac{1}{4n^2 - 1} = \frac12\big(\frac{1}{2n - 1} - \frac{1}{2n + 1}\big)$.
> - Pour $x = t^2 > 0$ : $\sum\frac{x^n}{2n + 1} = \frac{\operatorname{argth}t}{t}$ et $\sum\frac{x^n}{2n - 1} = -1 + t\operatorname{argth}t$, d'où
> $$f(x) = -\frac12 + \frac{x - 1}{2\sqrt x}\operatorname{argth}\sqrt x.$$
> - Pour $x = -s^2 < 0$, de même avec $\arctan$ :
> $$f(x) = -\frac12 - \frac{1 + s^2}{2s}\arctan s.$$
> - **Aux bornes** : $\big|\frac{x^n}{4n^2 - 1}\big| \leqslant \frac{1}{|4n^2 - 1|}$, sommable, donc la série converge normalement sur $[-1, 1]$ et $f$ y est continue. En $1^-$, $(1 - t^2)\operatorname{argth}t \to 0$, d'où $\sum\frac{1}{4n^2 - 1} = f(1) = -\frac12$. En $-1^+$, $s \to 1$, d'où $\sum\frac{(-1)^n}{4n^2 - 1} = f(-1) = -\frac12 - \frac\pi4$.

> [!warning]- À surveiller
> - Le théorème général ne donne la continuité que sur $]-R, R[$. Aux bornes, il faut un argument de plus : ici la convergence normale sur $[-1, 1]$.
> - Vérification directe : $\sum_{n \geqslant 1}\frac{1}{(2n - 1)(2n + 1)} = \frac12$ par télescopage, et le terme $n = 0$ vaut $-1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★★
*Exo7, fiche « Séries entières », exercice 7.*

Pour $n \in \mathbb{N}$, on pose $W_n = \int_0^{\pi/2}\cos^nt\,dt$. Déterminer le rayon de convergence et la somme de la série entière $\sum W_nx^n$.

> [!tip]- Indication
> Intervertir somme et intégrale, puis poser $u = \tan\frac t2$.

> [!success]- Corrigé
> $0 < W_n \leqslant \frac\pi2$, donc $R \geqslant 1$. Comme $W_n \sim \sqrt{\frac{\pi}{2n}}$ (TD 24), $\sum W_n$ diverge et $R \leqslant 1$ : $R = 1$. Pour $|x| < 1$, $|x\cos t|^n \leqslant |x|^n$ : la série $\sum(x\cos t)^n$ converge normalement sur $[0, \frac\pi2]$, et on peut intégrer terme à terme :
> $$\sum_{n \geqslant 0}W_nx^n = \int_0^{\pi/2}\frac{dt}{1 - x\cos t}.$$
> Avec $u = \tan\frac t2$, $\cos t = \frac{1 - u^2}{1 + u^2}$ et $dt = \frac{2\,du}{1 + u^2}$ :
> $$\int_0^1\frac{2\,du}{(1 - x) + (1 + x)u^2} = \frac{2}{\sqrt{1 - x^2}}\arctan\sqrt{\frac{1 + x}{1 - x}}.$$

> [!warning]- À surveiller
> - L'interversion se justifie par la convergence normale **en $t$**, à $x$ fixé. C'est la même idée que pour les séries de fonctions du TD 29.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annale et problème

*Un sujet antérieur à 2022 (2018), puis un problème classique. Les séries $S_k$ de l'annale 2019 ont été traitées au TD 28.*

**CAPES 2018, épreuve 1, partie A, question III : développement de $\ln(1 + x)$ et calcul de $\ln 2$.** Sujet complet : [[20 - Annales PDF/2018 - Épreuve 1.pdf|2018, épreuve 1]], page 2. La question I du sujet (théorème des suites adjacentes) a été faite au TD 15.

### Exercice 13 ★★ (annale 2018, épreuve 1, question III)
1. Démontrer que la fonction $x \mapsto \frac{1}{1 + x}$ est développable en série entière au voisinage de $0$. Préciser son développement et le rayon de convergence de cette série.
2. Justifier que pour tout $x \in ]-1, 1[$, $\ln(1 + x) = \sum_{k=0}^{+\infty}(-1)^k\frac{x^{k+1}}{k + 1}$. On énoncera avec soin le théorème utilisé.
3. Pour $x \in [0, 1]$ et $n \in \mathbb{N}$, on pose $S_n(x) = \sum_{k=0}^n(-1)^k\frac{x^{k+1}}{k + 1}$. Démontrer que les suites $(S_{2n}(x))_n$ et $(S_{2n+1}(x))_n$ sont adjacentes.
4. En déduire que pour tout $n \in \mathbb{N}$ et tout $x \in [0, 1[$, $S_{2n+1}(x) \leqslant \ln(1 + x) \leqslant S_{2n}(x)$.
5. En déduire que pour tout $n \in \mathbb{N}$, $S_{2n+1}(1) \leqslant \ln 2 \leqslant S_{2n}(1)$.
6. Démontrer que $\ln 2 = \sum_{k=0}^{+\infty}\frac{(-1)^k}{k + 1}$.

> [!success]- Corrigé
> 1. Pour $|x| < 1$, $\frac{1}{1 + x} = \sum_{n \geqslant 0}(-1)^nx^n$ (série géométrique). Pour $|x| \geqslant 1$, le terme général ne tend pas vers $0$ : $R = 1$.
> 2. Théorème : si $\sum a_nx^n$ a pour rayon $R > 0$ et pour somme $f$, alors $\sum\frac{a_n}{n + 1}x^{n+1}$ a le même rayon, et sa somme est la primitive de $f$ sur $]-R, R[$ qui s'annule en $0$. Or $\ln(1 + x)$ est la primitive de $\frac{1}{1 + x}$ nulle en $0$.
> 3. Soit $x \in [0, 1]$.
>    - $S_{2n+2}(x) - S_{2n}(x) = x^{2n+2}\big(\frac{x}{2n + 3} - \frac{1}{2n + 2}\big) \leqslant 0$ car $x \leqslant 1$ : $(S_{2n}(x))$ décroît.
>    - $S_{2n+3}(x) - S_{2n+1}(x) = x^{2n+3}\big(\frac{1}{2n + 3} - \frac{x}{2n + 4}\big) \geqslant 0$ : $(S_{2n+1}(x))$ croît.
>    - $S_{2n+1}(x) - S_{2n}(x) = -\frac{x^{2n+2}}{2n + 2} \to 0$.
> 4. Les deux suites convergent vers une même limite $\ell(x)$, et $S_{2n+1}(x) \leqslant \ell(x) \leqslant S_{2n}(x)$ pour tout $n$ (question I). Pour $x \in [0, 1[$, $S_n(x) \to \ln(1 + x)$ par la question 2, donc $\ell(x) = \ln(1 + x)$.
> 5. À $n$ fixé, on fait tendre $x$ vers $1$ dans l'encadrement : $S_{2n}$, $S_{2n+1}$ (des polynômes) et $\ln(1 + x)$ sont continues en $1$.
> 6. Par la question 3 avec $x = 1$, les suites $(S_{2n}(1))$ et $(S_{2n+1}(1))$ sont adjacentes ; leur limite commune est encadrée comme $\ln 2$, donc elle vaut $\ln 2$. Ainsi $S_n(1) \to \ln 2$.

> [!warning]- À surveiller
> - Le théorème de la question 2 ne vaut que sur l'intervalle **ouvert** $]-1, 1[$ : l'égalité en $x = 1$ demande l'argument des questions 3 à 6.
> - L'encadrement donne la précision : $|S_n(1) - \ln 2| \leqslant \frac{1}{n + 2}$. Il faut environ $1000$ termes pour trois décimales : la série converge très lentement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Problème de type concours : une identité par unicité des coefficients.** Source : fiche Exo7 « Séries entières », exercice 12. Pour $x$ réel, on pose $F(x) = e^{-x^2}\int_0^xe^{t^2}\,dt$.

### Exercice 14 ★★★ (problème : deux développements de $F$)
1. Montrer que $F$ est développable en série entière sur $\mathbb{R}$, sous la forme $F(x) = \sum_{n \geqslant 0}c_nx^{2n+1}$, avec
$$c_n = \sum_{k=0}^n\frac{(-1)^{n-k}}{(2k + 1)\,k!\,(n - k)!}.$$
2. Montrer que $F' + 2xF = 1$. En déduire une relation de récurrence entre $c_n$ et $c_{n-1}$, puis $c_n$ sous forme close.
3. En déduire que pour tout $n \in \mathbb{N}$ :
$$\sum_{k=0}^n\frac{(-1)^{n-k}}{(2k + 1)\,k!\,(n - k)!} = \frac{(-1)^n4^nn!}{(2n + 1)!}.$$
4. Vérifier l'identité pour $n = 1$ et $n = 2$.

> [!success]- Corrigé
> 1. $e^{t^2} = \sum\frac{t^{2k}}{k!}$ pour tout $t$ ; en intégrant terme à terme, $\int_0^xe^{t^2}\,dt = \sum\frac{x^{2k+1}}{(2k + 1)k!}$, de rayon infini. Avec $e^{-x^2} = \sum\frac{(-1)^jx^{2j}}{j!}$, le produit de Cauchy de deux séries de rayon infini est de rayon infini, et le coefficient de $x^{2n+1}$ est $c_n$ ($j = n - k$).
> 2. $F'(x) = -2xF(x) + e^{-x^2}e^{x^2} = 1 - 2xF(x)$. En reportant le développement :
> $$\sum_{n \geqslant 0}(2n + 1)c_nx^{2n} + \sum_{n \geqslant 1}2c_{n-1}x^{2n} = 1.$$
>       Par unicité, $c_0 = 1$ et $(2n + 1)c_n = -2c_{n-1}$. Donc, avec $1 \cdot 3 \cdots (2n + 1) = \frac{(2n + 1)!}{2^nn!}$ :
> $$c_n = \frac{(-2)^n}{3 \cdot 5 \cdots (2n + 1)} = \frac{(-1)^n4^nn!}{(2n + 1)!}.$$
> 3. On égale les deux expressions de $c_n$ (unicité des coefficients).
> 4. Pour $n = 1$ : $-1 + \frac13 = -\frac23$ et $\frac{-4}{6} = -\frac23$. Pour $n = 2$ : $\frac12 - \frac13 + \frac{1}{10} = \frac{4}{15}$ et $\frac{16 \times 2}{120} = \frac{4}{15}$.

> [!warning]- À surveiller
> - En 2, on n'a pas à redémontrer la convergence : le développement existe par 1, et l'équation différentielle ne sert qu'à identifier les coefficients.
> - Ce schéma « deux calculs d'un même coefficient » est une source classique d'identités combinatoires.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
