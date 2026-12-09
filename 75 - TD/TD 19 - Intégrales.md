---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 6"
---

# TD 19 — Intégrales

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/12 - Calcul intégral et équations différentielles|Thème 12 — Calcul intégral et équations différentielles]] · même thème : TD 21, TD 24.

**Cours** : [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/01 - Intégrale sur un segment et sommes de Riemann|Intégrale sur un segment et sommes de Riemann]] · [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/02 - Primitives, intégration par parties et changement de variable|Primitives, intégration par parties et changement de variable]] · livre Exo7 Analyse, chapitre 6.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Intégrale de Riemann** (définition d'Exo7) : pour $f$ bornée sur $[a, b]$, $I^-(f)$ est la borne supérieure des intégrales des fonctions en escalier $\varphi \leqslant f$, et $I^+(f)$ la borne inférieure des intégrales des fonctions en escalier $\psi \geqslant f$. $f$ est **intégrable** si $I^-(f) = I^+(f)$, et cette valeur est $\int_a^b f(x)\,dx$.
> - Les fonctions continues et les fonctions monotones sur $[a, b]$ sont intégrables.
> - Linéarité, relation de Chasles, **croissance** ($f \leqslant g \Rightarrow \int_a^b f \leqslant \int_a^b g$ si $a \leqslant b$), $\big|\int_a^b f\big| \leqslant \int_a^b |f|$, et $m(b - a) \leqslant \int_a^b f \leqslant M(b - a)$ si $m \leqslant f \leqslant M$.
> - Si $f$ est **continue**, **positive** et d'intégrale nulle sur $[a, b]$, alors $f = 0$ sur $[a, b]$.
>
> **Sommes de Riemann** : si $f$ est continue sur $[a, b]$, $\frac{b - a}{n}\sum_{k=0}^{n-1} f\big(a + k\frac{b - a}{n}\big) \to \int_a^b f$ (de même avec $\sum_{k=1}^n$). Cas le plus fréquent : $\frac1n\sum_{k=1}^n f\big(\frac kn\big) \to \int_0^1 f$.
>
> **Primitives** : si $f$ est continue sur un intervalle $I$ et $a \in I$, $F(x) = \int_a^x f(t)\,dt$ est l'unique primitive de $f$ qui s'annule en $a$. Pour toute primitive $G$ de $f$ : $\int_a^b f = G(b) - G(a)$. Deux primitives sur un **intervalle** diffèrent d'une constante.
> - Primitives à connaître : $\frac{x^{\alpha+1}}{\alpha+1}$ ($\alpha \neq -1$), $\ln|x|$, $e^x$, $\pm\cos$, $\pm\sin$, $\arctan x$ pour $\frac{1}{1 + x^2}$, $\arcsin x$ pour $\frac{1}{\sqrt{1 - x^2}}$, $\ln|u|$ pour $\frac{u'}{u}$.
>
> **Intégration par parties** ($u, v$ de classe $\mathcal{C}^1$) : $\int_a^b u v' = \big[uv\big]_a^b - \int_a^b u'v$.
>
> **Changement de variable** ($\varphi$ de classe $\mathcal{C}^1$ sur $[a, b]$, $f$ continue) : $\int_{\varphi(a)}^{\varphi(b)} f(x)\,dx = \int_a^b f\big(\varphi(t)\big)\varphi'(t)\,dt$. En pratique : $x = \varphi(t)$, $dx = \varphi'(t)\,dt$, et on change les bornes.
>
> **Fractions rationnelles** : on décompose en éléments simples, puis $\frac{1}{(x - x_0)^k}$ s'intègre directement, et $\frac{\alpha x + \beta}{ax^2 + bx + c}$ (discriminant $< 0$) se coupe en un terme $\frac{u'}{u}$ et un terme en $\arctan$ après mise sous forme canonique. Pour une fraction en $\cos x$ et $\sin x$ : $t = \tan\frac x2$ donne $\cos x = \frac{1 - t^2}{1 + t^2}$, $\sin x = \frac{2t}{1 + t^2}$, $dx = \frac{2\,dt}{1 + t^2}$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 6 d'Exo7 Analyse, avec des corrigés rédigés pour toi.*

**§ 1 — L'intégrale de Riemann**

### Exercice 1 ★
*Exo7 Analyse, chapitre 6, mini-exercices du § 1, n° 1 et 2.*

1. Soit $f : [1, 4] \to \mathbb{R}$ définie par $f(x) = 1$ si $x \in [1, 2[$, $f(x) = 3$ si $x \in [2, 3[$ et $f(x) = -1$ si $x \in [3, 4]$. Calculer $\int_1^2 f$, $\int_1^3 f$, $\int_1^4 f$, $\int_1^{3/2} f$ et $\int_{3/2}^{7/2} f$.
2. Montrer, avec la définition, que $\int_0^1 x\,dx = \frac12$ (prendre une subdivision régulière et utiliser $\sum_{i=1}^n i = \frac{n(n+1)}{2}$).

> [!tip]- Indication
> 2. Sur $[x_{i-1}, x_i[$ avec $x_i = \frac in$, encadre $x$ par les fonctions en escalier valant $\frac{i-1}{n}$ et $\frac in$.

> [!success]- Corrigé
> 1. L'intégrale d'une fonction en escalier est la somme des aires algébriques des rectangles : $\int_1^2 f = 1$, $\int_1^3 f = 1 + 3 = 4$, $\int_1^4 f = 4 - 1 = 3$, $\int_1^{3/2} f = \frac12$, et $\int_{3/2}^{7/2} f = \frac12 \times 1 + 1 \times 3 + \frac12 \times (-1) = 3$.
> 2. Soit $n \geqslant 1$ et $x_i = \frac in$. On définit $\varphi$ et $\psi$ en escalier, égales à $\frac{i-1}{n}$ et à $\frac in$ sur $[x_{i-1}, x_i[$ (et à $1$ en $1$). Alors $\varphi \leqslant x \leqslant \psi$ sur $[0, 1]$, et
> $$\int_0^1 \varphi = \frac{1}{n^2}\sum_{i=1}^n (i - 1) = \frac{n - 1}{2n}, \qquad \int_0^1 \psi = \frac{1}{n^2}\sum_{i=1}^n i = \frac{n + 1}{2n}.$$
> Donc $\frac{n-1}{2n} \leqslant I^-(f) \leqslant I^+(f) \leqslant \frac{n+1}{2n}$ pour tout $n$ ; en faisant $n \to +\infty$, $I^-(f) = I^+(f) = \frac12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 1, n° 3, 4 et 5.*

1. Montrer que si $f$ est intégrable et **paire** sur $[-a, a]$, alors $\int_{-a}^a f = 2\int_0^a f$.
2. Montrer que si $f$ est intégrable et **impaire** sur $[-a, a]$, alors $\int_{-a}^a f = 0$.
3. Montrer que toute fonction monotone sur $[a, b]$ est intégrable.

> [!tip]- Indication
> 1. et 2. Pour une fonction en escalier $\varphi$ sur $[0, a]$, la fonction $x \mapsto \varphi(-x)$ est en escalier sur $[-a, 0]$, de même intégrale (ses rectangles sont les symétriques de ceux de $\varphi$). 3. Subdivision régulière, et une somme télescopique.

> [!success]- Corrigé
> 1. Montrons $\int_{-a}^0 f = \int_0^a f$, et Chasles conclura. Si $\varphi \leqslant f \leqslant \psi$ sur $[0, a]$ avec $\varphi, \psi$ en escalier, alors pour $x \in [-a, 0]$ : $\varphi(-x) \leqslant f(-x) = f(x) \leqslant \psi(-x)$. Les fonctions $x \mapsto \varphi(-x)$ et $x \mapsto \psi(-x)$ sont en escalier sur $[-a, 0]$, d'intégrales $\int_0^a \varphi$ et $\int_0^a \psi$. Donc $\int_0^a \varphi \leqslant \int_{-a}^0 f \leqslant \int_0^a \psi$. En passant à la borne supérieure sur $\varphi$ et inférieure sur $\psi$ : $\int_0^a f \leqslant \int_{-a}^0 f \leqslant \int_0^a f$.
> 2. Même méthode : pour $x \in [-a, 0]$, $-\psi(-x) \leqslant -f(-x) = f(x) \leqslant -\varphi(-x)$, d'où $-\int_0^a \psi \leqslant \int_{-a}^0 f \leqslant -\int_0^a \varphi$, puis $\int_{-a}^0 f = -\int_0^a f$ et $\int_{-a}^a f = 0$.
> 3. Supposons $f$ croissante (sinon, on prend $-f$). $f$ est bornée par $f(a)$ et $f(b)$. Soit $n \geqslant 1$, $h = \frac{b - a}{n}$ et $x_i = a + ih$. On pose $\varphi = f(x_{i-1})$ et $\psi = f(x_i)$ sur $[x_{i-1}, x_i[$, et $\varphi(b) = \psi(b) = f(b)$. Par croissance, $\varphi \leqslant f \leqslant \psi$, et
> $$0 \leqslant I^+(f) - I^-(f) \leqslant \int_a^b \psi - \int_a^b \varphi = h\sum_{i=1}^n \big(f(x_i) - f(x_{i-1})\big) = \frac{(b - a)\big(f(b) - f(a)\big)}{n}.$$
> Ce majorant tend vers $0$, donc $I^-(f) = I^+(f)$ : $f$ est intégrable.

> [!warning]- À surveiller
> - Au 3, la continuité n'est pas demandée : une fonction monotone peut avoir une infinité de sauts et rester intégrable.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Propriétés de l'intégrale**

### Exercice 3 ★
*Exo7 Analyse, chapitre 6, mini-exercices du § 2, n° 1 et 3.*

1. En admettant que $\int_0^1 x^n\,dx = \frac{1}{n+1}$, calculer $\int_0^1 P(x)\,dx$ où $P(x) = a_nx^n + \cdots + a_1x + a_0$. Trouver un polynôme $P$ non nul de degré $2$ tel que $\int_0^1 P(x)\,dx = 0$.
2. Peut-on trouver $a < b$ tels que $\int_a^b x\,dx = -1$ ? $\int_a^b x\,dx = 0$ ? $\int_a^b x\,dx = +1$ ? Mêmes questions avec $\int_a^b x^2\,dx$.

> [!success]- Corrigé
> 1. Par linéarité, $\int_0^1 P = \sum_{k=0}^n \frac{a_k}{k + 1}$. Pour $P = x^2 + bx + c$, il faut $\frac13 + \frac b2 + c = 0$ : par exemple $P(x) = x^2 - \frac13$, ou $3x^2 - 1$.
> 2. $\int_a^b x\,dx = \frac{b^2 - a^2}{2}$. Les trois valeurs sont atteintes : $(a, b) = (-\sqrt3, 1)$ donne $-1$, $(-1, 1)$ donne $0$, $(0, \sqrt2)$ donne $1$. En revanche, $x^2 \geqslant 0$ et $x^2$ n'est nulle qu'en $0$, donc $\int_a^b x^2\,dx = \frac{b^3 - a^3}{3} > 0$ pour $a < b$ : $-1$ et $0$ sont impossibles, et $(a, b) = (0, \sqrt[3]{3})$ donne $1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 2, n° 2 et 4.*

1. A-t-on $\int_a^b f^2 = \big(\int_a^b f\big)^2$ ? $\int_a^b \sqrt f = \sqrt{\int_a^b f}$ ? $\int_a^b |f| = \big|\int_a^b f\big|$ ? $\int_a^b |f + g| = \big|\int_a^b f\big| + \big|\int_a^b g\big|$ ?
2. Montrer que $0 \leqslant \int_1^2 \sin^2 x\,dx \leqslant 1$ et $\big|\int_a^b \cos^3 x\,dx\big| \leqslant |b - a|$.

> [!success]- Corrigé
> 1. Les quatre égalités sont fausses en général :
>    - $f = 1$ sur $[0, 2]$ : $\int f^2 = 2$ mais $\big(\int f\big)^2 = 4$ ;
>    - $f = 1$ sur $[0, 4]$ : $\int \sqrt f = 4$ mais $\sqrt{\int f} = 2$ ;
>    - $f(x) = x$ sur $[-1, 1]$ : $\int |f| = 1$ mais $\big|\int f\big| = 0$ ;
>    - $f = 1$ et $g = -1$ sur $[0, 1]$ : $\int |f + g| = 0$ mais $\big|\int f\big| + \big|\int g\big| = 2$.
> 2. Sur $[1, 2]$, $0 \leqslant \sin^2 x \leqslant 1$, et l'intervalle est de longueur $1$ : par croissance de l'intégrale, $0 \leqslant \int_1^2 \sin^2 x\,dx \leqslant 1$. Pour $a \leqslant b$ : $\big|\int_a^b \cos^3 x\,dx\big| \leqslant \int_a^b |\cos x|^3\,dx \leqslant \int_a^b 1\,dx = b - a$ ; si $a > b$, on échange les bornes.

> [!warning]- À surveiller
> - Ce qui reste vrai : $\big|\int_a^b f\big| \leqslant \int_a^b |f|$ pour $a \leqslant b$. L'inégalité $\big(\int_a^b f\big)^2 \leqslant (b - a)\int_a^b f^2$ est celle de **Cauchy-Schwarz** (chapitre sur le produit scalaire).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Primitive d'une fonction**

### Exercice 5 ★
*Exo7 Analyse, chapitre 6, mini-exercices du § 3, n° 1 et 2.*

Trouver une primitive de chacune des fonctions suivantes :
$$x^3 - x^7, \quad \cos x + \exp x, \quad \sin(2x), \quad 1 + \sqrt x + x, \quad \frac{1}{\sqrt x}, \quad \sqrt[3]{x}, \quad \frac{1}{x + 1},$$
$$\operatorname{ch}(x) - \operatorname{sh}\Big(\frac x2\Big), \quad \frac{1}{1 + 4x^2}, \quad \frac{1}{\sqrt{1 + x^2}} - \frac{1}{\sqrt{1 - x^2}}.$$

> [!success]- Corrigé
> Dans l'ordre (on peut ajouter une constante sur chaque intervalle) :
> - $\frac{x^4}{4} - \frac{x^8}{8}$ ; $\sin x + e^x$ ; $-\frac12\cos(2x)$ ; $x + \frac23x^{3/2} + \frac{x^2}{2}$ sur $[0, +\infty[$ ;
> - $2\sqrt x$ sur $]0, +\infty[$ ; $\frac34x^{4/3}$ sur $[0, +\infty[$ ; $\ln|x + 1|$ sur $]-\infty, -1[$ et sur $]-1, +\infty[$ ;
> - $\operatorname{sh}(x) - 2\operatorname{ch}\big(\frac x2\big)$ ; $\frac12\arctan(2x)$ (dériver : $\frac12 \cdot \frac{2}{1 + 4x^2}$) ;
> - $\operatorname{argsh} x - \arcsin x = \ln\big(x + \sqrt{x^2 + 1}\big) - \arcsin x$ sur $]-1, 1[$ (TD 17).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 3, n° 3 et 4.*

1. Trouver une primitive de $x^2e^x$ sous la forme $(ax^2 + bx + c)e^x$.
2. Trouver **toutes** les primitives de $x \mapsto \frac{1}{x^2}$ (préciser les intervalles et les constantes).

> [!success]- Corrigé
> 1. $\big((ax^2 + bx + c)e^x\big)' = \big(ax^2 + (2a + b)x + (b + c)\big)e^x$. On identifie avec $x^2e^x$ : $a = 1$, $2a + b = 0$, $b + c = 0$, soit $a = 1$, $b = -2$, $c = 2$. Une primitive est $(x^2 - 2x + 2)e^x$.
> 2. $\frac{1}{x^2}$ est définie sur $\mathbb{R}^*$, qui n'est **pas un intervalle**. Sur chacun des intervalles $]-\infty, 0[$ et $]0, +\infty[$, les primitives sont $-\frac1x + c$. Les primitives sur $\mathbb{R}^*$ sont donc les fonctions $F(x) = -\frac1x + c_1$ pour $x < 0$ et $F(x) = -\frac1x + c_2$ pour $x > 0$, avec deux constantes $c_1, c_2$ **indépendantes**.

> [!warning]- À surveiller
> - « Deux primitives diffèrent d'une constante » n'est vrai que sur un intervalle (la preuve utilise les accroissements finis, TD 18).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 3, n° 5 et 6.*

1. Calculer $\int_0^1 x^n\,dx$, $\int_0^{\pi/4} \frac{dx}{1 + x^2}$, $\int_1^e \frac{1 - x}{x^2}\,dx$ et $\int_0^{1/2} \frac{dx}{x^2 - 1}$.
2. Calculer la limite, quand $n \to +\infty$, de $S_n = \sum_{k=1}^n \frac{e^{k/n}}{n}$. Idem avec $S'_n = \sum_{k=1}^n \frac{n}{(n + k)^2}$.

> [!tip]- Indication
> 1. Pour la dernière, $\frac{1}{x^2 - 1} = \frac12\Big(\frac{1}{x - 1} - \frac{1}{x + 1}\Big)$. 2. Fais apparaître $\frac1n\sum f\big(\frac kn\big)$.

> [!success]- Corrigé
> 1. Les quatre calculs :
>    - $\int_0^1 x^n\,dx = \Big[\frac{x^{n+1}}{n + 1}\Big]_0^1 = \frac{1}{n + 1}$ ;
>    - $\int_0^{\pi/4} \frac{dx}{1 + x^2} = \arctan\frac\pi4$ (et non $1$ : la borne est $\frac\pi4$, pas $\tan\frac\pi4$) ;
>    - $\int_1^e \Big(\frac{1}{x^2} - \frac1x\Big)dx = \Big[-\frac1x - \ln x\Big]_1^e = -\frac1e - 1 + 1 = -\frac1e$ ;
>    - $\int_0^{1/2} \frac{dx}{x^2 - 1} = \frac12\Big[\ln|x - 1| - \ln|x + 1|\Big]_0^{1/2} = \frac12\Big(\ln\frac12 - \ln\frac32\Big) = -\frac{\ln 3}{2}$.
> 2. $S_n = \frac1n\sum_{k=1}^n f\big(\frac kn\big)$ avec $f = \exp$, continue sur $[0, 1]$ : $S_n \to \int_0^1 e^x\,dx = e - 1$. De même, $S'_n = \frac1n\sum_{k=1}^n \frac{1}{(1 + k/n)^2} \to \int_0^1 \frac{dx}{(1 + x)^2} = \Big[-\frac{1}{1 + x}\Big]_0^1 = \frac12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Intégration par parties, changement de variable**

### Exercice 8 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 4, n° 1 et 2.*

1. Calculer $\int_0^{\pi/2} t\sin t\,dt$ et $\int_0^{\pi/2} t^2\sin t\,dt$, puis trouver une relation de récurrence pour $I_n = \int_0^{\pi/2} t^n\sin t\,dt$.
2. Déterminer les primitives $\int t\operatorname{sh} t\,dt$ et $\int t^2\operatorname{sh} t\,dt$, puis une relation de récurrence pour les primitives de $t^n\operatorname{sh} t$.

> [!tip]- Indication
> On dérive toujours la puissance de $t$ ; deux intégrations par parties font revenir un $\sin$ (ou un $\operatorname{sh}$).

> [!success]- Corrigé
> 1. $\int_0^{\pi/2} t\sin t\,dt = \big[-t\cos t\big]_0^{\pi/2} + \int_0^{\pi/2}\cos t\,dt = 0 + 1 = 1$. Puis, en intégrant deux fois par parties :
> $$\int_0^{\pi/2} t^2\sin t\,dt = \big[-t^2\cos t\big]_0^{\pi/2} + 2\int_0^{\pi/2} t\cos t\,dt = 2\Big(\big[t\sin t\big]_0^{\pi/2} - \int_0^{\pi/2}\sin t\,dt\Big) = \pi - 2.$$
> Pour $n \geqslant 2$, le même calcul donne $I_n = n\big(\frac\pi2\big)^{n-1} - n(n - 1)I_{n-2}$, avec $I_0 = I_1 = 1$. (Contrôle : $I_2 = \pi - 2$.)
> 2. $\int t\operatorname{sh} t\,dt = t\operatorname{ch} t - \int \operatorname{ch} t\,dt = t\operatorname{ch} t - \operatorname{sh} t$, puis $\int t^2\operatorname{sh} t\,dt = t^2\operatorname{ch} t - 2\int t\operatorname{ch} t\,dt = t^2\operatorname{ch} t - 2t\operatorname{sh} t + 2\operatorname{ch} t$. En notant $J_n$ une primitive de $t^n\operatorname{sh} t$, deux intégrations par parties donnent, pour $n \geqslant 2$ : $J_n = t^n\operatorname{ch} t - nt^{n-1}\operatorname{sh} t + n(n - 1)J_{n-2}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 4, n° 3 et 4.*

1. Calculer à l'aide de changements de variable $\int_0^a \sqrt{a^2 - t^2}\,dt$ (avec $a > 0$) et $\int_{-\pi}^{\pi} \sqrt{1 + \cos t}\,dt$.
2. Déterminer à l'aide de changements de variable les primitives $\int \operatorname{th} t\,dt$ et $\int e^{\sqrt t}\,dt$.

> [!tip]- Indication
> 1. $t = a\sin u$ ; pour la seconde, $1 + \cos t = 2\cos^2\frac t2$ (le livre propose $u = \cos t$ puis $v = 1 - u$, plus long). 2. $u = \operatorname{ch} t$, puis $u = \sqrt t$.

> [!success]- Corrigé
> 1. Avec $t = a\sin u$, $u \in \big[0, \frac\pi2\big]$, $dt = a\cos u\,du$ et $\sqrt{a^2 - t^2} = a\cos u$ (car $\cos u \geqslant 0$) :
> $$\int_0^a \sqrt{a^2 - t^2}\,dt = a^2\int_0^{\pi/2}\cos^2 u\,du = a^2\int_0^{\pi/2}\frac{1 + \cos 2u}{2}\,du = \frac{\pi a^2}{4},$$
> l'aire d'un quart de disque. Ensuite, $\sqrt{1 + \cos t} = \sqrt2\,\big|\cos\frac t2\big| = \sqrt2\cos\frac t2$ sur $[-\pi, \pi]$, donc
> $$\int_{-\pi}^\pi \sqrt{1 + \cos t}\,dt = \sqrt2\Big[2\sin\frac t2\Big]_{-\pi}^{\pi} = 4\sqrt2.$$
> 2. $\operatorname{th} t = \frac{\operatorname{sh} t}{\operatorname{ch} t} = \frac{u'}{u}$ avec $u = \operatorname{ch} t > 0$ : $\int \operatorname{th} t\,dt = \ln(\operatorname{ch} t)$. Pour $t > 0$, on pose $u = \sqrt t$, $t = u^2$, $dt = 2u\,du$ : $\int e^{\sqrt t}\,dt = \int 2ue^u\,du = 2(u - 1)e^u = 2(\sqrt t - 1)e^{\sqrt t}$.

> [!warning]- À surveiller
> - $\sqrt{\cos^2} = |\cos|$ : vérifie le signe sur l'intervalle **avant** d'enlever la valeur absolue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Intégration des fractions rationnelles**

### Exercice 10 ★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 5, n° 1 et 2.*

1. Calculer les primitives $\int \frac{4x + 5}{x^2 + x - 2}\,dx$, $\int \frac{6 - x}{x^2 - 4x + 4}\,dx$, $\int \frac{2x - 4}{(x - 2)^2 + 1}\,dx$ et $\int \frac{dx}{(x - 2)^2 + 1}$.
2. Calculer les primitives $I_k = \int \frac{dx}{(x - 1)^k}$ pour tout $k \geqslant 1$. Idem avec $J_k = \int \frac{x\,dx}{(x^2 + 1)^k}$.

> [!success]- Corrigé
> 1. Les quatre primitives :
>    - $x^2 + x - 2 = (x - 1)(x + 2)$ et $\frac{4x + 5}{(x - 1)(x + 2)} = \frac{3}{x - 1} + \frac{1}{x + 2}$ (multiplier par $x - 1$ puis faire $x = 1$, etc.) : $3\ln|x - 1| + \ln|x + 2|$ ;
>    - $\frac{6 - x}{(x - 2)^2} = \frac{-(x - 2) + 4}{(x - 2)^2} = -\frac{1}{x - 2} + \frac{4}{(x - 2)^2}$ : $-\ln|x - 2| - \frac{4}{x - 2}$ ;
>    - c'est $\frac{u'}{u}$ avec $u = (x - 2)^2 + 1 > 0$ : $\ln\big((x - 2)^2 + 1\big)$ ;
>    - $\arctan(x - 2)$.
> 2. $I_1 = \ln|x - 1|$ et, pour $k \geqslant 2$, $I_k = -\frac{1}{(k - 1)(x - 1)^{k-1}}$. Avec $u = x^2 + 1$, $u' = 2x$ : $J_1 = \frac12\ln(x^2 + 1)$ et, pour $k \geqslant 2$, $J_k = -\frac{1}{2(k - 1)(x^2 + 1)^{k-1}}$. (Les primitives de $\frac{1}{x - 1}$ et $\frac{1}{(x-1)^k}$ valent sur chacun des intervalles $]-\infty, 1[$ et $]1, +\infty[$.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★★
*Exo7 Analyse, chapitre 6, mini-exercices du § 5, n° 3 et 4.*

1. Calculer $\int_0^1 \frac{dx}{x^2 + x + 1}$, $\int_0^1 \frac{x\,dx}{x^2 + x + 1}$, $\int_0^1 \frac{x\,dx}{(x^2 + x + 1)^2}$ et $\int_0^1 \frac{dx}{(x^2 + x + 1)^2}$.
2. Calculer $\int_{-\pi/2}^{\pi/2} \sin^2 x\cos^3 x\,dx$, $\int_0^{\pi/2} \cos^4 x\,dx$ et $\int_0^{2\pi} \frac{dx}{2 + \sin x}$.

> [!tip]- Indication
> 1. $x^2 + x + 1 = \big(x + \frac12\big)^2 + \frac34$. Pour la dernière, pose $x + \frac12 = \frac{\sqrt3}{2}\tan\theta$. 2. $u = \sin x$ ; linéariser $\cos^4$ ; pour la dernière, $t = \tan\frac x2$, mais seulement sur un intervalle où c'est une bijection.

> [!success]- Corrigé
> 1. Avec $u = x + \frac12$ :
>    - $\int_0^1 \frac{dx}{x^2 + x + 1} = \frac{2}{\sqrt3}\Big[\arctan\frac{2x + 1}{\sqrt3}\Big]_0^1 = \frac{2}{\sqrt3}\Big(\frac\pi3 - \frac\pi6\Big) = \frac{\pi}{3\sqrt3}$ ;
>    - $\frac{x}{x^2 + x + 1} = \frac12\cdot\frac{2x + 1}{x^2 + x + 1} - \frac12\cdot\frac{1}{x^2 + x + 1}$, donc la deuxième vaut $\frac12\ln 3 - \frac{\pi}{6\sqrt3}$ ;
>    - pour la quatrième, $L = \int_0^1 \frac{dx}{(x^2 + x + 1)^2}$, on pose $x + \frac12 = \frac{\sqrt3}{2}\tan\theta$, $\theta$ de $\frac\pi6$ à $\frac\pi3$ : $dx = \frac{\sqrt3}{2}(1 + \tan^2\theta)\,d\theta$ et $x^2 + x + 1 = \frac34(1 + \tan^2\theta)$, d'où
> $$L = \frac{\sqrt3}{2}\cdot\frac{16}{9}\int_{\pi/6}^{\pi/3}\cos^2\theta\,d\theta = \frac{8}{3\sqrt3}\Big[\frac\theta2 + \frac{\sin 2\theta}{4}\Big]_{\pi/6}^{\pi/3} = \frac{8}{3\sqrt3}\cdot\frac{\pi}{12} = \frac{2\pi}{9\sqrt3}\ ;$$
>    - enfin $\int_0^1 \frac{x\,dx}{(x^2 + x + 1)^2} = \frac12\Big[-\frac{1}{x^2 + x + 1}\Big]_0^1 - \frac12L = \frac13 - \frac{\pi}{9\sqrt3}$.
> 2. Les trois intégrales :
>    - $\sin^2 x\cos^3 x = \sin^2 x(1 - \sin^2 x)\cos x$ ; avec $u = \sin x$ : $\int_{-1}^1 (u^2 - u^4)\,du = 2\Big(\frac13 - \frac15\Big) = \frac{4}{15}$ ;
>    - $\cos^4 x = \Big(\frac{1 + \cos 2x}{2}\Big)^2 = \frac38 + \frac12\cos 2x + \frac18\cos 4x$, donc $\int_0^{\pi/2}\cos^4 x\,dx = \frac{3\pi}{16}$ ;
>    - par $2\pi$-périodicité, $\int_0^{2\pi} = \int_{-\pi/2}^{3\pi/2}$. Sur $\big[-\frac\pi2, \frac\pi2\big]$, $t = \tan\frac x2$ va de $-1$ à $1$ et $\frac{dx}{2 + \sin x} = \frac{dt}{t^2 + t + 1}$, d'où $\frac{2}{\sqrt3}\Big[\arctan\frac{2t + 1}{\sqrt3}\Big]_{-1}^{1} = \frac{2}{\sqrt3}\cdot\frac\pi2 = \frac{\pi}{\sqrt3}$. Sur $\big[\frac\pi2, \frac{3\pi}{2}\big]$, le changement $y = \pi - x$ ramène à la même intégrale (car $\sin(\pi - y) = \sin y$). Total : $\frac{2\pi}{\sqrt3}$.

> [!warning]- À surveiller
> - $t = \tan\frac x2$ n'est pas défini en $x = \pi$ : on ne peut pas l'appliquer directement sur $[0, 2\pi]$. Découpe l'intervalle d'abord.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Calculs d'intégrales » (fic00015) en entier.*

**§ A — Utilisation de la définition**

### Exercice 12 ★
*Exo7, fiche « Calculs d'intégrales », exercice 1.*

Soit $f$ la fonction définie sur $[0, 4]$ par $f(0) = -1$, $f(x) = 1$ si $0 < x < 1$, $f(1) = 3$, $f(x) = -2$ si $1 < x \leqslant 2$ et $f(x) = 4$ si $2 < x \leqslant 4$.
1. Calculer $\int_0^4 f(t)\,dt$.
2. Soit $x \in [0, 4]$ ; calculer $F(x) = \int_0^x f(t)\,dt$.
3. Montrer que $F$ est continue sur $[0, 4]$. $F$ est-elle dérivable sur $[0, 4]$ ?

> [!success]- Corrigé
> 1. Les valeurs en un nombre fini de points ne changent pas l'intégrale : $\int_0^4 f = 1 \times 1 + 1 \times (-2) + 2 \times 4 = 7$.
> 2. $F(x) = x$ sur $[0, 1]$ ; $F(x) = 1 - 2(x - 1) = 3 - 2x$ sur $[1, 2]$ ; $F(x) = -1 + 4(x - 2) = 4x - 9$ sur $[2, 4]$.
> 3. $F$ est affine par morceaux et les formules se raccordent ($F(1) = 1$, $F(2) = -1$) : $F$ est continue. Elle est dérivable sauf en $1$ (dérivées $1$ à gauche, $-2$ à droite) et en $2$ ($-2$ à gauche, $4$ à droite).

> [!warning]- À surveiller
> - En général, si $|f| \leqslant M$, alors $|F(x) - F(y)| \leqslant M|x - y|$ : $F$ est toujours continue. Mais elle n'est dérivable de dérivée $f$ qu'aux points où $f$ est continue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 2.*

Soient $f(x) = x$, $g(x) = x^2$ et $h(x) = e^x$ sur $\mathbb{R}$. Justifier qu'elles sont intégrables sur tout segment de $\mathbb{R}$. En utilisant les sommes de Riemann, calculer $\int_0^1 f$, $\int_1^2 g$ et $\int_0^x h(t)\,dt$.

> [!tip]- Indication
> $\sum_{k=0}^{n-1} k = \frac{n(n-1)}{2}$, $\sum_{k=0}^{n-1} k^2 = \frac{(n-1)n(2n-1)}{6}$, et la somme d'une suite géométrique.

> [!success]- Corrigé
> Elles sont continues, donc intégrables sur tout segment, et leurs sommes de Riemann convergent vers l'intégrale.
> - $\frac1n\sum_{k=0}^{n-1}\frac kn = \frac{n - 1}{2n} \to \frac12 = \int_0^1 x\,dx$.
> - $\frac1n\sum_{k=0}^{n-1}\Big(1 + \frac kn\Big)^2 = 1 + \frac{n - 1}{n} + \frac{(n - 1)(2n - 1)}{6n^2} \to 1 + 1 + \frac13 = \frac73 = \int_1^2 x^2\,dx$.
> - Pour $x \neq 0$ : $\frac xn\sum_{k=0}^{n-1} e^{kx/n} = \frac xn\cdot\frac{e^x - 1}{e^{x/n} - 1} = (e^x - 1)\cdot\frac{x/n}{e^{x/n} - 1} \to e^x - 1$, car $\frac{e^u - 1}{u} \to 1$ quand $u \to 0$ (dérivée de $\exp$ en $0$). Pour $x = 0$, l'intégrale est nulle, et la formule $e^x - 1$ reste vraie.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 3.*

Soit $f : [a, b] \to \mathbb{R}$ continue ($a < b$).
1. On suppose $f \geqslant 0$ sur $[a, b]$ et $f(x_0) > 0$ en un point $x_0 \in [a, b]$. Montrer que $\int_a^b f > 0$. En déduire : « si $f$ est continue, positive sur $[a, b]$ et $\int_a^b f = 0$, alors $f$ est identiquement nulle ».
2. On suppose $\int_a^b f = 0$. Montrer qu'il existe $c \in [a, b]$ tel que $f(c) = 0$.
3. Application : on suppose $f$ continue sur $[0, 1]$ avec $\int_0^1 f = \frac12$. Montrer qu'il existe $d \in [0, 1]$ tel que $f(d) = d$.

> [!tip]- Indication
> 1. Continuité en $x_0$ avec $\varepsilon = \frac{f(x_0)}{2}$. 2. Soit $f$ garde un signe constant, soit le TVI s'applique. 3. $\int_0^1 \big(f(x) - x\big)\,dx$.

> [!success]- Corrigé
> 1. Par continuité en $x_0$ avec $\varepsilon = \frac{f(x_0)}{2}$, il existe un segment $J \subset [a, b]$ de longueur $\ell > 0$ contenant $x_0$ sur lequel $f \geqslant \frac{f(x_0)}{2}$. Comme $f \geqslant 0$ ailleurs, $\int_a^b f \geqslant \int_J f \geqslant \ell\,\frac{f(x_0)}{2} > 0$. La seconde affirmation est la contraposée.
> 2. Si $f$ ne s'annule pas, elle garde un signe constant par le TVI (TD 16), disons $f > 0$. Alors $\int_a^b f > 0$ par 1 : contradiction.
> 3. $g(x) = f(x) - x$ est continue et $\int_0^1 g = \frac12 - \frac12 = 0$ : par 2, $g$ s'annule en un point $d$, et $f(d) = d$.

> [!warning]- À surveiller
> - Au 1, la continuité est indispensable : la fonction nulle sauf en un point où elle vaut $1$ est positive, non nulle, d'intégrale nulle.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 4.*

Soit $f : \mathbb{R} \to \mathbb{R}$ continue et $F(x) = \int_0^x f(t)\,dt$. Répondre par vrai ou faux, en justifiant :
1. $F$ est continue sur $\mathbb{R}$.
2. $F$ est dérivable sur $\mathbb{R}$, de dérivée $f$.
3. Si $f$ est croissante sur $\mathbb{R}$, alors $F$ est croissante sur $\mathbb{R}$.
4. Si $f$ est positive sur $\mathbb{R}$, alors $F$ est positive sur $\mathbb{R}$.
5. Si $f$ est positive sur $\mathbb{R}$, alors $F$ est croissante sur $\mathbb{R}$.
6. Si $f$ est $T$-périodique sur $\mathbb{R}$, alors $F$ est $T$-périodique sur $\mathbb{R}$.
7. Si $f$ est paire, alors $F$ est impaire.

> [!success]- Corrigé
> 1. **Vrai** : elle est même dérivable (2).
> 2. **Vrai** : c'est le théorème fondamental, car $f$ est continue.
> 3. **Faux** : $f(x) = x$ est croissante, mais $F(x) = \frac{x^2}{2}$ ne l'est pas.
> 4. **Faux** : $f = 1$ donne $F(x) = x$, négative pour $x < 0$ (pour $x < 0$, $F(x) = -\int_x^0 f \leqslant 0$).
> 5. **Vrai** : $F' = f \geqslant 0$.
> 6. **Faux** : $f = 1$ est périodique, mais $F(x) = x$ ne l'est pas. (On a $F(x + T) - F(x) = \int_0^T f$ : $F$ est $T$-périodique si et seulement si $\int_0^T f = 0$.)
> 7. **Vrai** : avec $t = -u$, $F(-x) = \int_0^{-x} f(t)\,dt = -\int_0^x f(-u)\,du = -\int_0^x f(u)\,du = -F(x)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Calculs de primitives**

### Exercice 16 ★
*Exo7, fiche « Calculs d'intégrales », exercice 5.*

Calculer les primitives suivantes par intégration par parties :
1. $\int x^2\ln x\,dx$
2. $\int x\arctan x\,dx$
3. $\int \ln x\,dx$, puis $\int (\ln x)^2\,dx$
4. $\int \cos x\,e^x\,dx$

> [!tip]- Indication
> 1. $v' = x^2$, $u = \ln x$. 2. $v' = x$, $u = \arctan x$. 3. $v' = 1$. 4. Deux intégrations par parties, puis on résout une équation.

> [!success]- Corrigé
> 1. $\int x^2\ln x\,dx = \frac{x^3}{3}\ln x - \int \frac{x^3}{3}\cdot\frac1x\,dx = \frac{x^3}{3}\ln x - \frac{x^3}{9}$ sur $]0, +\infty[$.
> 2. $\int x\arctan x\,dx = \frac{x^2}{2}\arctan x - \frac12\int\frac{x^2}{1 + x^2}\,dx = \frac{x^2}{2}\arctan x - \frac12(x - \arctan x) = \frac{x^2 + 1}{2}\arctan x - \frac x2$.
> 3. $\int \ln x\,dx = x\ln x - \int 1\,dx = x\ln x - x$, puis $\int(\ln x)^2\,dx = x(\ln x)^2 - 2\int\ln x\,dx = x(\ln x)^2 - 2x\ln x + 2x$.
> 4. Soit $A = \int e^x\cos x\,dx$. Deux intégrations par parties (en dérivant $\cos$ puis $\sin$) donnent $A = e^x\cos x + e^x\sin x - A$, d'où $A = \frac{e^x(\cos x + \sin x)}{2}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★
*Exo7, fiche « Calculs d'intégrales », exercice 6.*

Calculer les primitives suivantes par changement de variable :
1. $\int (\cos x)^{1234}\sin x\,dx$
2. $\int \frac{dx}{x\ln x}$
3. $\int \frac{dx}{3 + \exp(-x)}$
4. $\int \frac{dx}{\sqrt{4x - x^2}}$

> [!tip]- Indication
> 1. $u = \cos x$. 2. $u = \ln x$. 3. Multiplier haut et bas par $e^x$, puis $u = e^x$. 4. Forme canonique de $4x - x^2$.

> [!success]- Corrigé
> 1. $-\frac{(\cos x)^{1235}}{1235}$.
> 2. $\ln|\ln x|$, sur $]0, 1[$ et sur $]1, +\infty[$.
> 3. $\frac{1}{3 + e^{-x}} = \frac{e^x}{3e^x + 1}$, de la forme $\frac13\cdot\frac{u'}{u}$ : $\frac13\ln(3e^x + 1)$.
> 4. $4x - x^2 = 4 - (x - 2)^2 = 4\big(1 - u^2\big)$ avec $u = \frac x2 - 1$, $dx = 2\,du$ : $\int\frac{2\,du}{2\sqrt{1 - u^2}} = \arcsin u$, soit $\arcsin\big(\frac x2 - 1\big)$ sur $]0, 4[$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 7.*

Calculer les primitives suivantes, en précisant si nécessaire les intervalles de validité :
1. $\int \frac{x + 2}{x^2 - 3x - 4}\,dx$
2. $\int \frac{x - 1}{x^2 + x + 1}\,dx$
3. $\int \sin^8 x\cos^3 x\,dx$
4. $\int \frac{dx}{\sin x}$
5. $\int \frac{3 - \sin x}{2\cos x + 3\tan x}\,dx$

> [!tip]- Indication
> 1. Éléments simples. 3. $\cos^3 x = (1 - \sin^2 x)\cos x$. 4. $u = \cos x$ (ou $u = \tan\frac x2$). 5. Multiplier haut et bas par $\cos x$, puis $u = \sin x$.

> [!success]- Corrigé
> 1. $x^2 - 3x - 4 = (x + 1)(x - 4)$ et $\frac{x + 2}{(x + 1)(x - 4)} = \frac{-1/5}{x + 1} + \frac{6/5}{x - 4}$ : $-\frac15\ln|x + 1| + \frac65\ln|x - 4|$ sur chacun des intervalles $]-\infty, -1[$, $]-1, 4[$, $]4, +\infty[$.
> 2. $\frac{x - 1}{x^2 + x + 1} = \frac12\cdot\frac{2x + 1}{x^2 + x + 1} - \frac32\cdot\frac{1}{(x + \frac12)^2 + \frac34}$ : $\frac12\ln(x^2 + x + 1) - \sqrt3\arctan\frac{2x + 1}{\sqrt3}$ sur $\mathbb{R}$.
> 3. $\sin^8 x\cos^3 x = (\sin^8 x - \sin^{10} x)\cos x$ : $\frac{\sin^9 x}{9} - \frac{\sin^{11} x}{11}$.
> 4. $\frac{1}{\sin x} = \frac{\sin x}{1 - \cos^2 x}$ ; avec $u = \cos x$, $\int\frac{-du}{1 - u^2} = -\frac12\ln\Big|\frac{1 + u}{1 - u}\Big|$. Résultat : $\frac12\ln\frac{1 - \cos x}{1 + \cos x} = \ln\big|\tan\frac x2\big|$, sur chaque intervalle $]k\pi, (k + 1)\pi[$.
> 5. En multipliant par $\cos x$ : $\frac{(3 - \sin x)\cos x}{2\cos^2 x + 3\sin x} = \frac{(3 - \sin x)\cos x}{2 + 3\sin x - 2\sin^2 x}$. Avec $u = \sin x$ :
> $$\frac{3 - u}{(1 + 2u)(2 - u)} = \frac{7/5}{1 + 2u} + \frac{1/5}{2 - u}, \quad \text{d'où} \quad \frac{7}{10}\ln|1 + 2\sin x| - \frac15\ln|2 - \sin x|,$$
> sur chaque intervalle où $\cos x \neq 0$ et $\sin x \neq -\frac12$.

> [!warning]- À surveiller
> - Au 5, la fiche Exo7 indique $\frac75\ln|1 + 2\sin x|$ : c'est une coquille, car $\int\frac{du}{1 + 2u} = \frac12\ln|1 + 2u|$. Dérive toujours ton résultat pour le vérifier.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Calculs d'intégrales**

### Exercice 19 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 8.*

Calculer les intégrales suivantes :
1. $\int_0^{\pi/2} x\sin x\,dx$ (intégration par parties)
2. $\int_0^1 \frac{e^x}{\sqrt{e^x + 1}}\,dx$ (changement de variable simple)
3. $\int_0^1 \frac{dx}{(1 + x^2)^2}$ (changement de variable $x = \tan t$)
4. $\int_0^1 \frac{3x + 1}{(x + 1)^2}\,dx$ (décomposition en éléments simples)
5. $\int_{1/2}^2 \Big(1 + \frac{1}{x^2}\Big)\arctan x\,dx$ (changement de variable $u = \frac1x$)

> [!tip]- Indication
> 5. Pour $u > 0$, $\arctan\frac1u = \frac\pi2 - \arctan u$ (TD 17) : l'intégrale cherchée réapparaît.

> [!success]- Corrigé
> 1. $\big[-x\cos x\big]_0^{\pi/2} + \int_0^{\pi/2}\cos x\,dx = 1$.
> 2. Avec $u = e^x + 1$ : $\big[2\sqrt{e^x + 1}\big]_0^1 = 2\sqrt{e + 1} - 2\sqrt2$.
> 3. $x = \tan t$, $t \in \big[0, \frac\pi4\big]$, $dx = (1 + \tan^2 t)\,dt$ et $\frac{1}{(1 + \tan^2 t)^2} = \cos^4 t$ : $\int_0^{\pi/4}\cos^2 t\,dt = \Big[\frac t2 + \frac{\sin 2t}{4}\Big]_0^{\pi/4} = \frac\pi8 + \frac14$.
> 4. $\frac{3x + 1}{(x + 1)^2} = \frac{3}{x + 1} - \frac{2}{(x + 1)^2}$ : $\Big[3\ln(x + 1) + \frac{2}{x + 1}\Big]_0^1 = 3\ln 2 - 1$.
> 5. Soit $I$ l'intégrale. Avec $x = \frac1u$, $dx = -\frac{du}{u^2}$, et les bornes s'échangent :
> $$I = \int_{1/2}^2 (1 + u^2)\Big(\frac\pi2 - \arctan u\Big)\frac{du}{u^2} = \frac\pi2\int_{1/2}^2\Big(1 + \frac{1}{u^2}\Big)du - I = \frac\pi2\cdot 3 - I,$$
> car $\big[u - \frac1u\big]_{1/2}^2 = 3$. Donc $I = \frac{3\pi}{4}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★
*Exo7, fiche « Calculs d'intégrales », exercice 9.*

Calculer $\int_0^{\pi/2}\frac{dx}{1 + \sin x}$ et $\int_0^{\pi/2}\frac{\sin x}{1 + \sin x}\,dx$.

> [!tip]- Indication
> $t = \tan\frac x2$ pour la première ; pour la seconde, $\frac{\sin x}{1 + \sin x} = 1 - \frac{1}{1 + \sin x}$.

> [!success]- Corrigé
> Avec $t = \tan\frac x2 \in [0, 1]$ : $\int_0^1 \frac{2\,dt}{1 + t^2 + 2t} = \int_0^1\frac{2\,dt}{(1 + t)^2} = \Big[-\frac{2}{1 + t}\Big]_0^1 = 1$. Puis $\int_0^{\pi/2}\frac{\sin x}{1 + \sin x}\,dx = \frac\pi2 - 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★★
*Exo7, fiche « Calculs d'intégrales », exercice 10 (intégrales de Wallis).*

Soit $I_n = \int_0^{\pi/2}(\sin x)^n\,dx$ pour $n \in \mathbb{N}$.
1. Montrer que $I_{n+2} = \frac{n + 1}{n + 2}I_n$. Expliciter $I_n$. En déduire $\int_{-1}^1 (1 - x^2)^n\,dx$.
2. Montrer que $(I_n)$ est positive décroissante. Montrer que $I_n \sim I_{n+1}$.
3. Simplifier $I_n \cdot I_{n+1}$. Montrer que $I_n \sim \sqrt{\frac{\pi}{2n}}$. En déduire $\frac{1 \cdot 3 \cdots (2n + 1)}{2 \cdot 4 \cdots (2n)} \sim 2\sqrt{\frac n\pi}$.

> [!tip]- Indication
> $u_n \sim v_n$ signifie $\frac{u_n}{v_n} \to 1$. 1. Écris $\sin^{n+2} = \sin^{n+1} \times \sin$ et intègre par parties. 2. Encadre $\frac{I_{n+1}}{I_n}$ grâce à la décroissance. 3. Montre que $(n + 1)I_nI_{n+1}$ est constante.

> [!success]- Corrigé
> 1. Par parties, avec $u = \sin^{n+1} x$ et $v' = \sin x$ :
> $$I_{n+2} = \big[-\cos x\sin^{n+1} x\big]_0^{\pi/2} + (n + 1)\int_0^{\pi/2}\sin^n x\cos^2 x\,dx = (n + 1)(I_n - I_{n+2}),$$
> d'où $I_{n+2} = \frac{n + 1}{n + 2}I_n$. Avec $I_0 = \frac\pi2$ et $I_1 = 1$ :
> $$I_{2p} = \frac{(2p)!}{2^{2p}(p!)^2}\cdot\frac\pi2, \qquad I_{2p+1} = \frac{2^{2p}(p!)^2}{(2p + 1)!}.$$
> Avec $x = \sin t$, $t \in \big[-\frac\pi2, \frac\pi2\big]$ : $\int_{-1}^1(1 - x^2)^n\,dx = \int_{-\pi/2}^{\pi/2}\cos^{2n+1}t\,dt = 2I_{2n+1} = \frac{2^{2n+1}(n!)^2}{(2n + 1)!}$ (parité, puis $t \mapsto \frac\pi2 - t$ échange $\cos$ et $\sin$).
> 2. $\sin^n$ est continue, positive, non nulle sur $\big[0, \frac\pi2\big]$, donc $I_n > 0$. Comme $0 \leqslant \sin x \leqslant 1$, $\sin^{n+1} x \leqslant \sin^n x$, donc $I_{n+1} \leqslant I_n$. Alors $I_{n+2} \leqslant I_{n+1} \leqslant I_n$ donne $\frac{n + 1}{n + 2} \leqslant \frac{I_{n+1}}{I_n} \leqslant 1$, et $\frac{I_{n+1}}{I_n} \to 1$.
> 3. Par 1, $(n + 2)I_{n+2}I_{n+1} = (n + 1)I_{n+1}I_n$ : la suite $(n + 1)I_nI_{n+1}$ est constante, égale à $I_0I_1 = \frac\pi2$. Donc $I_nI_{n+1} = \frac{\pi}{2(n + 1)}$. Comme $I_{n+1} \sim I_n$, $I_n^2 \sim I_nI_{n+1} = \frac{\pi}{2(n + 1)} \sim \frac{\pi}{2n}$, et $I_n \sim \sqrt{\frac{\pi}{2n}}$ (racine d'un quotient qui tend vers $1$). Enfin, $I_{2n+1} = \frac{2 \cdot 4 \cdots (2n)}{3 \cdot 5 \cdots (2n + 1)}$, donc
> $$\frac{1 \cdot 3 \cdots (2n + 1)}{2 \cdot 4 \cdots (2n)} = \frac{1}{I_{2n+1}} \sim \sqrt{\frac{2(2n + 1)}{\pi}} \sim 2\sqrt{\frac n\pi}.$$

> [!warning]- À surveiller
> - Wallis revient très souvent au concours (par exemple pour l'intégrale de Gauss ou la formule de Stirling). La relation de récurrence et la constance de $(n + 1)I_nI_{n+1}$ sont à savoir refaire sans aide.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 11.*

Soit $I_n = \int_0^1\frac{x^n}{1 + x}\,dx$.
1. En majorant la fonction intégrée, montrer que $\lim_{n \to +\infty} I_n = 0$.
2. Calculer $I_n + I_{n+1}$.
3. Déterminer $\lim_{n \to +\infty}\sum_{k=1}^n\frac{(-1)^{k+1}}{k}$.

> [!tip]- Indication
> 3. Écris $\frac1k = I_{k-1} + I_k$ et fais apparaître une somme télescopique.

> [!success]- Corrigé
> 1. $0 \leqslant \frac{x^n}{1 + x} \leqslant x^n$ sur $[0, 1]$, donc $0 \leqslant I_n \leqslant \frac{1}{n + 1} \to 0$.
> 2. $I_n + I_{n+1} = \int_0^1\frac{x^n(1 + x)}{1 + x}\,dx = \frac{1}{n + 1}$.
> 3. Avec $b_k = (-1)^kI_k$, on a $\frac{(-1)^{k+1}}{k} = (-1)^{k+1}(I_{k-1} + I_k) = b_{k-1} - b_k$. Donc $\sum_{k=1}^n\frac{(-1)^{k+1}}{k} = b_0 - b_n = I_0 - (-1)^nI_n \to I_0 = \int_0^1\frac{dx}{1 + x} = \ln 2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ D — Applications : aires et limites**

### Exercice 23 ★
*Exo7, fiche « Calculs d'intégrales », exercice 12.*

Calculer l'aire de la région délimitée par les courbes d'équations $y = \frac{x^2}{2}$ et $y = \frac{1}{1 + x^2}$.

> [!success]- Corrigé
> Intersections : $\frac{x^2}{2} = \frac{1}{1 + x^2} \iff x^4 + x^2 - 2 = 0 \iff x^2 = 1$, soit $x = \pm1$. Entre $-1$ et $1$, la seconde courbe est au-dessus (en $0$ : $1 > 0$). L'aire vaut $\int_{-1}^1\Big(\frac{1}{1 + x^2} - \frac{x^2}{2}\Big)dx = \Big[\arctan x - \frac{x^3}{6}\Big]_{-1}^1 = \frac\pi2 - \frac13$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★
*Exo7, fiche « Calculs d'intégrales », exercice 13.*

Calculer l'aire intérieure de l'ellipse d'équation $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ ($a, b > 0$). On pourra calculer seulement la partie correspondant à $x \geqslant 0$, $y \geqslant 0$, puis exprimer $y$ en fonction de $x$.

> [!success]- Corrigé
> Pour $x \in [0, a]$ et $y \geqslant 0$ : $y = b\sqrt{1 - \frac{x^2}{a^2}} = \frac ba\sqrt{a^2 - x^2}$. Par symétrie, l'aire vaut $4\cdot\frac ba\int_0^a\sqrt{a^2 - x^2}\,dx = 4\cdot\frac ba\cdot\frac{\pi a^2}{4} = \pi ab$ (le quart de disque a été calculé dans la partie 1, § 4).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Calculs d'intégrales », exercice 14.*

Calculer la limite des suites suivantes :
1. $u_n = n\sum_{k=0}^{n-1}\frac{1}{k^2 + n^2}$
2. $v_n = \prod_{k=1}^n\Big(1 + \frac{k^2}{n^2}\Big)^{1/n}$

> [!tip]- Indication
> Sommes de Riemann ; pour le produit, passer au logarithme.

> [!success]- Corrigé
> 1. $u_n = \frac1n\sum_{k=0}^{n-1}\frac{1}{1 + (k/n)^2} \to \int_0^1\frac{dx}{1 + x^2} = \frac\pi4$.
> 2. $\ln v_n = \frac1n\sum_{k=1}^n\ln\big(1 + (k/n)^2\big) \to \int_0^1\ln(1 + x^2)\,dx$. Par parties :
> $$\int_0^1\ln(1 + x^2)\,dx = \big[x\ln(1 + x^2)\big]_0^1 - \int_0^1\frac{2x^2}{1 + x^2}\,dx = \ln 2 - 2\Big(1 - \frac\pi4\Big).$$
> Par continuité de $\exp$ : $v_n \to 2e^{\frac\pi2 - 2}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Deux sujets antérieurs à 2022 : un problème entier sur les sommes de Riemann (2014, session exceptionnelle), puis la preuve classique de l'irrationalité de $\pi$ par des intégrations par parties (2013).*

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 1, partie A : convergence des sommes de Riemann (questions 1 à 4).** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 1.pdf|2014 exceptionnelle, épreuve 1]], page 1. Soient $a < b$ et $f$ continue sur $[a, b]$. Pour $n \in \mathbb{N}^*$ et $k \in [\![0, n]\!]$, on pose $x_k = a + k\frac{b - a}{n}$, et
$$S_n(f) = \frac1n\sum_{k=0}^{n-1}f(x_k), \qquad R_n(f) = \frac1n\sum_{k=1}^n f(x_k).$$
On se propose de démontrer, avec la seule définition de l'intégrale, que ces deux suites convergent vers $\frac{1}{b - a}\int_a^b f(t)\,dt$.

### Exercice 26 ★★ (annale 2014 exceptionnelle, questions A.1 à A.4)
1. Démontrer que : $\forall \varepsilon > 0$, $\exists \eta > 0$, $\forall (x, y) \in [a, b]^2$, $|x - y| \leqslant \eta \Rightarrow |f(x) - f(y)| \leqslant \frac{\varepsilon}{b - a}$.
2. Soit $\varepsilon > 0$.
   - (2.1) Démontrer qu'il existe $N \in \mathbb{N}$ tel que : $\forall n \geqslant N$, $\forall k \in [\![0, n - 1]\!]$, $\forall t \in [x_k, x_{k+1}]$, $|f(t) - f(x_k)| \leqslant \frac{\varepsilon}{b - a}$.
   - (2.2) En déduire que pour $n \geqslant N$ et $k \in [\![0, n - 1]\!]$, $\Big|\int_{x_k}^{x_{k+1}}\big(f(t) - f(x_k)\big)\,dt\Big| \leqslant \frac\varepsilon n$, puis que $\Big|\int_a^b f(t)\,dt - (b - a)S_n(f)\Big| \leqslant \varepsilon$.
3. En déduire que $(S_n(f))$, puis $(R_n(f))$, convergent vers $\frac{1}{b - a}\int_a^b f(t)\,dt$.
4. Application : soit $u_n = \sum_{j=n+1}^{2n}\frac1j$. Démontrer que $(u_n)$ converge vers $\ln 2$.

> [!tip]- Indication
> 1. C'est le théorème de Heine (TD 16, annale 2012). 2.2. $(b - a)S_n(f) = \sum_k (x_{k+1} - x_k)f(x_k) = \sum_k\int_{x_k}^{x_{k+1}} f(x_k)\,dt$. 4. Change d'indice : $j = n + k$.

> [!success]- Corrigé
> 1. $f$ est continue sur le segment $[a, b]$, donc **uniformément continue** (théorème de Heine), ce qu'on applique avec $\frac{\varepsilon}{b - a} > 0$.
> 2. Les deux sous-questions :
>    1. Soit $\eta$ donné par 1 et $N \geqslant 1$ tel que $\frac{b - a}{N} \leqslant \eta$. Pour $n \geqslant N$ et $t \in [x_k, x_{k+1}]$ : $|t - x_k| \leqslant \frac{b - a}{n} \leqslant \eta$, donc $|f(t) - f(x_k)| \leqslant \frac{\varepsilon}{b - a}$.
>    2. Par l'inégalité de la moyenne, $\Big|\int_{x_k}^{x_{k+1}}\big(f(t) - f(x_k)\big)\,dt\Big| \leqslant (x_{k+1} - x_k)\frac{\varepsilon}{b - a} = \frac\varepsilon n$. Par Chasles et l'indication, $\int_a^b f - (b - a)S_n(f) = \sum_{k=0}^{n-1}\int_{x_k}^{x_{k+1}}\big(f(t) - f(x_k)\big)\,dt$, de valeur absolue au plus $n \cdot \frac\varepsilon n = \varepsilon$.
> 3. On vient de montrer que $(b - a)S_n(f) \to \int_a^b f$. Ensuite $R_n(f) - S_n(f) = \frac{f(b) - f(a)}{n} \to 0$, donc $R_n(f)$ a la même limite.
> 4. $u_n = \sum_{k=1}^n\frac{1}{n + k} = \frac1n\sum_{k=1}^n\frac{1}{1 + k/n} = R_n(f)$ avec $f(x) = \frac{1}{1 + x}$ sur $[0, 1]$. Donc $u_n \to \int_0^1\frac{dx}{1 + x} = \ln 2$.

> [!warning]- À surveiller
> - Au 2.1, $N$ dépend de $\varepsilon$ mais **pas de $k$** ni de $t$ : c'est exactement ce que donne la continuité uniforme, et ce que la simple continuité ne donnerait pas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 1, partie A (suite) : vitesse de convergence et méthode des rectangles (questions 5 et 6).** Même sujet, pages 1 et 2. Notations de l'exercice précédent.

### Exercice 27 ★★ (annale 2014 exceptionnelle, questions A.5 et A.6)
1. (5) On suppose $f$ de classe $\mathcal{C}^1$ sur $[a, b]$.
   - (1.1) Démontrer qu'il existe un réel $M$ tel que $|f'(t)| \leqslant M$ pour tout $t \in [a, b]$.
   - (1.2) En déduire que pour tout $n \in \mathbb{N}^*$, $k \in [\![0, n - 1]\!]$ et $t \in [x_k, x_{k+1}]$ : $|f(t) - f(x_k)| \leqslant M(t - x_k)$.
   - (1.3) Démontrer que $\Big|\int_{x_k}^{x_{k+1}}\big(f(t) - f(x_k)\big)\,dt\Big| \leqslant \frac{M(b - a)^2}{2n^2}$, puis que $\Big|\int_a^b f(t)\,dt - (b - a)S_n(f)\Big| \leqslant \frac{M(b - a)^2}{2n}$.
2. (6) Application : valeur approchée de $\int_0^1 e^{-x^2}\,dx$ par la méthode des rectangles. Soit $f(x) = e^{-x^2}$.
   - (2.1) Déterminer un réel $M$ tel que $|f'(x)| \leqslant M$ pour tout $x \in [0, 1]$.
   - (2.2) Soit $\varepsilon > 0$. Écrire un algorithme qui calcule une valeur approchée à $\varepsilon$ près de $\int_0^1 e^{-x^2}\,dx$. Donner une valeur approchée à $10^{-3}$ près de cette intégrale.

> [!tip]- Indication
> 1.2. Inégalité des accroissements finis (TD 18). 2.2. Choisis $n$ pour que le majorant de 1.3 soit $\leqslant \varepsilon$.

> [!success]- Corrigé
> 1. Les trois sous-questions :
>    1. $f'$ est continue sur le segment $[a, b]$, donc bornée (théorème des bornes, TD 16).
>    2. Inégalité des accroissements finis sur $[x_k, t]$ : $|f(t) - f(x_k)| \leqslant M|t - x_k| = M(t - x_k)$.
>    3. Avec $h = \frac{b - a}{n}$ : $\Big|\int_{x_k}^{x_{k+1}}\big(f(t) - f(x_k)\big)\,dt\Big| \leqslant \int_{x_k}^{x_{k+1}}M(t - x_k)\,dt = \frac{Mh^2}{2} = \frac{M(b - a)^2}{2n^2}$. On somme les $n$ termes, comme à l'exercice précédent : $\Big|\int_a^b f - (b - a)S_n(f)\Big| \leqslant \frac{M(b - a)^2}{2n}$.
> 2. Les deux sous-questions :
>    1. $f'(x) = -2xe^{-x^2}$, et $|f'(x)| \leqslant 2$ sur $[0, 1]$ : $M = 2$ convient. (Plus finement, $g(x) = 2xe^{-x^2}$ a pour dérivée $2(1 - 2x^2)e^{-x^2}$ et atteint son maximum en $\frac{1}{\sqrt2}$, où elle vaut $\sqrt{2/e} \approx 0{,}86$ : $M = 1$ convient aussi.)
>    2. Ici $b - a = 1$. Avec $M = 1$, l'erreur est au plus $\frac{1}{2n}$, donc on prend $n \geqslant \frac{1}{2\varepsilon}$. Algorithme : lire $\varepsilon$ ; $n \leftarrow \big\lceil\frac{1}{2\varepsilon}\big\rceil$ ; $S \leftarrow 0$ ; pour $k$ de $0$ à $n - 1$, $S \leftarrow S + e^{-(k/n)^2}$ ; renvoyer $\frac Sn$. Pour $\varepsilon = 10^{-3}$, $n = 500$ et $S_{500} \approx 0{,}7475$. Donc $\int_0^1 e^{-x^2}\,dx \approx 0{,}747$ à $10^{-3}$ près (la vraie valeur est $0{,}74682\ldots$).

> [!warning]- À surveiller
> - $f$ est décroissante sur $[0, 1]$ : les rectangles « à gauche » sont au-dessus de la courbe, donc $S_n(f) \geqslant \int_0^1 f$. On a donc en fait $\int_0^1 f \in [S_n - \varepsilon, S_n]$.
> - Le jury attend un algorithme qui **s'arrête** et justifie le choix de $n$ : la majoration de 1.3 est là pour ça.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 1, partie B : application à l'étude de suites (questions 1 à 4).** Même sujet, page 2. Soit $f$ continue et décroissante sur $]0, 1]$. On pose, pour $n \in \mathbb{N}^*$ et $x \in \, ]0, 1]$ :
$$r_n = \frac1n\sum_{k=1}^n f\Big(\frac kn\Big), \qquad I(x) = \int_x^1 f(t)\,dt.$$

### Exercice 28 ★★★ (annale 2014 exceptionnelle, questions B.1 à B.4)
1. Démontrer que pour tout $n \geqslant 2$ et tout $k \in [\![1, n - 1]\!]$ : $\frac1nf\big(\frac{k+1}{n}\big) \leqslant \int_{k/n}^{(k+1)/n}f(t)\,dt \leqslant \frac1nf\big(\frac kn\big)$.
2. En additionnant ces inégalités, démontrer que pour tout $n \geqslant 2$ :
$$I\Big(\frac1n\Big) + \frac1nf(1) \leqslant r_n \leqslant I\Big(\frac1n\Big) + \frac1nf\Big(\frac1n\Big).$$
3. On suppose de plus que $\lim_{x \to 0}I(x) = \ell \in \mathbb{R}$ et $\lim_{x \to 0}xf(x) = 0$. Démontrer que $(r_n)$ converge et préciser sa limite.
4. On pose $f(x) = \frac{x^2 - 1}{4} - \frac12\ln x$ pour $x \in \, ]0, 1]$.
   - (4.1) Démontrer que pour tout $n \in \mathbb{N}^*$, $r_n = \frac{(n + 1)(2n + 1)}{24n^2} - \frac14 - \frac{1}{2n}\ln\Big(\frac{n!}{n^n}\Big)$.
   - (4.2) En déduire que la suite $\Big(\frac{(n!)^{1/n}}{n}\Big)$ converge, et déterminer sa limite. On rappelle que $x \mapsto x\ln x - x$ est une primitive de $\ln$ sur $\mathbb{R}_+^*$.

> [!tip]- Indication
> 2. Le terme $k = n$ manque dans la somme de gauche, le terme $k = 1$ dans celle de droite. 4.2. Vérifie d'abord que $f$ est bien décroissante, puis calcule $\lim_0 I$.

> [!success]- Corrigé
> 1. Pour $t \in \big[\frac kn, \frac{k+1}{n}\big]$, la décroissance donne $f\big(\frac{k+1}{n}\big) \leqslant f(t) \leqslant f\big(\frac kn\big)$ ; on intègre sur un intervalle de longueur $\frac1n$.
> 2. On somme pour $k$ de $1$ à $n - 1$. Par Chasles, le milieu vaut $\int_{1/n}^1 f = I\big(\frac1n\big)$. À gauche, $\frac1n\sum_{k=2}^n f\big(\frac kn\big) = r_n - \frac1nf\big(\frac1n\big)$, d'où $r_n \leqslant I\big(\frac1n\big) + \frac1nf\big(\frac1n\big)$. À droite, $\frac1n\sum_{k=1}^{n-1}f\big(\frac kn\big) = r_n - \frac1nf(1)$, d'où $r_n \geqslant I\big(\frac1n\big) + \frac1nf(1)$.
> 3. Quand $n \to +\infty$ : $I\big(\frac1n\big) \to \ell$, $\frac1nf(1) \to 0$, et $\frac1nf\big(\frac1n\big) = xf(x)$ avec $x = \frac1n \to 0$, qui tend vers $0$. Par encadrement, $r_n \to \ell$.
> 4. Les deux sous-questions :
>    1. $r_n = \frac{1}{4n^3}\sum_{k=1}^n k^2 - \frac14 - \frac{1}{2n}\sum_{k=1}^n\ln\frac kn$. Or $\sum k^2 = \frac{n(n+1)(2n+1)}{6}$ et $\sum_{k=1}^n\ln\frac kn = \ln\frac{n!}{n^n}$ : on trouve la formule annoncée.
>    2. $f$ est continue sur $]0, 1]$ et $f'(x) = \frac x2 - \frac{1}{2x} = \frac{x^2 - 1}{2x} \leqslant 0$ : elle est décroissante. Ensuite
> $$I(x) = \Big[\frac{t^3}{12} - \frac t4 - \frac{t\ln t - t}{2}\Big]_x^1 = \frac13 - \frac{x^3}{12} + \frac x4 + \frac{x\ln x - x}{2} \xrightarrow[x \to 0]{} \frac13,$$
>       car $x\ln x \to 0$. De même, $xf(x) = \frac{x(x^2 - 1)}{4} - \frac12x\ln x \to 0$. Par 3, $r_n \to \frac13$. Comme $\frac{(n+1)(2n+1)}{24n^2} \to \frac{1}{12}$, on obtient $-\frac{1}{2n}\ln\frac{n!}{n^n} \to \frac13 - \frac{1}{12} + \frac14 = \frac12$. Donc $\ln\frac{(n!)^{1/n}}{n} = \frac1n\ln\frac{n!}{n^n} \to -1$, et par continuité de $\exp$ : $\frac{(n!)^{1/n}}{n} \to \frac1e$.

> [!warning]- À surveiller
> - Ici $f$ n'est pas définie en $0$ (elle tend vers $+\infty$) : le théorème de l'exercice précédent ne s'applique pas directement. Toute la partie sert à contourner ce problème.
> - Le résultat $\sqrt[n]{n!} \sim \frac ne$ est une version faible de la formule de Stirling.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 1, partie C : une suite d'intégrales (questions 1 et 2).** Même sujet, page 3.

### Exercice 29 ★★ (annale 2014 exceptionnelle, questions C.1 et C.2)
1. Démontrer que pour tout $n \in \mathbb{N}^*$ et tout $k \in [\![0, n - 1]\!]$ : $\int_{k\pi/n}^{(k+1)\pi/n}|\sin(nx)|\,dx = \frac2n$.
2. Soit $f$ continue et croissante sur $[0, \pi]$.
   - (2.1) Démontrer que pour tout $n \in \mathbb{N}^*$ et tout $k \in [\![0, n - 1]\!]$ :
$$\frac2nf\Big(\frac{k\pi}{n}\Big) \leqslant \int_{k\pi/n}^{(k+1)\pi/n}f(x)|\sin(nx)|\,dx \leqslant \frac2nf\Big(\frac{(k + 1)\pi}{n}\Big).$$
   - (2.2) En déduire un encadrement de $\int_0^\pi f(x)|\sin(nx)|\,dx$.
   - (2.3) Déterminer $\lim_{n \to +\infty}\int_0^\pi f(x)|\sin(nx)|\,dx$.
   - (2.4) Obtiendrait-on le même résultat pour une fonction $f$ continue et décroissante sur $[0, \pi]$ ?

> [!tip]- Indication
> 1. $u = nx - k\pi$. 2.3. Reconnais des sommes de Riemann sur $[0, \pi]$.

> [!success]- Corrigé
> 1. Avec $u = nx - k\pi$, $dx = \frac{du}{n}$ : l'intégrale vaut $\frac1n\int_0^\pi|\sin(u + k\pi)|\,du = \frac1n\int_0^\pi\sin u\,du = \frac2n$.
> 2. Les quatre sous-questions :
>    1. Sur $\big[\frac{k\pi}{n}, \frac{(k+1)\pi}{n}\big]$, $f\big(\frac{k\pi}{n}\big) \leqslant f(x) \leqslant f\big(\frac{(k+1)\pi}{n}\big)$ ; on multiplie par $|\sin(nx)| \geqslant 0$, on intègre, et on utilise 1.
>    2. On somme sur $k$ (Chasles) : $\frac2n\sum_{k=0}^{n-1}f\big(\frac{k\pi}{n}\big) \leqslant \int_0^\pi f(x)|\sin(nx)|\,dx \leqslant \frac2n\sum_{k=1}^n f\big(\frac{k\pi}{n}\big)$.
>    3. Avec les notations de la partie A sur $[0, \pi]$, les deux bornes sont $2S_n(f)$ et $2R_n(f)$, qui tendent toutes deux vers $\frac2\pi\int_0^\pi f$. Par encadrement, la limite est $\frac2\pi\int_0^\pi f(x)\,dx$.
>    4. Oui : on applique ce qui précède à $-f$, qui est croissante, ou on inverse les inégalités.

> [!warning]- À surveiller
> - Interprétation : $|\sin(nx)|$ oscille de plus en plus vite, et à la limite elle se comporte comme sa **valeur moyenne** $\frac2\pi$. Le résultat reste vrai pour toute $f$ continue (c'est un cas du lemme de Riemann-Lebesgue).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2013, épreuve 1, problème 1, partie B : une preuve de l'irrationalité de $\pi$.** Sujet complet : [[20 - Annales PDF/2013 - Épreuve 1.pdf|2013, épreuve 1]], pages 1 et 2. On suppose qu'il existe $a, b \in \mathbb{N}^*$ tels que $\pi = \frac ab$, et on va aboutir à une contradiction. Pour $n \in \mathbb{N}^*$ et $x \in \mathbb{R}$, on pose
$$P_n(x) = \frac{x^n(a - bx)^n}{n!}, \quad P_0(x) = 1, \qquad I_n = \int_0^\pi P_n(x)\sin x\,dx.$$

### Exercice 30 ★★★ (annale 2013, épreuve 1, partie B)
1. Premières propriétés.
   - (1.1) Pour $n \in \mathbb{N}^*$, exprimer $P_n'$ en fonction de $P_{n-1}$.
   - (1.2) Calculer $\sup_{x \in [0, \pi]}|P_n(x)|$ en fonction de $a$, $b$ et $n$.
   - (1.3) Démontrer que pour tout $n \in \mathbb{N}$ et tout $x \in \mathbb{R}$, $P_n\big(\frac ab - x\big) = P_n(x)$.
   - (1.4) Démontrer que $I_n > 0$ pour tout $n \in \mathbb{N}$.
   - (1.5) Après avoir justifié que $\frac{\pi}{n!}\Big(\frac{a^2}{4b}\Big)^n \to 0$, démontrer que $(I_n)$ converge et déterminer sa limite.
2. Pour $k \in \mathbb{N}$, on note $P_n^{(k)}$ la dérivée $k$-ième de $P_n$. En distinguant les trois cas $0 \leqslant k \leqslant n - 1$, $n \leqslant k \leqslant 2n$ et $k \geqslant 2n + 1$, démontrer que $P_n^{(k)}(0)$ et $P_n^{(k)}\big(\frac ab\big)$ sont des entiers relatifs. (Pour le deuxième cas, on pourra utiliser la relation entre $P_n^{(k)}(0)$ et le coefficient de $x^k$ dans $P_n(x)$.)
3. Conclusion.
   - (3.1) Démontrer que $I_n$ est un entier relatif pour tout $n \in \mathbb{N}$ (intégrations par parties successives).
   - (3.2) Conclure quant à l'hypothèse $\pi = \frac ab$.

> [!tip]- Indication
> 1.2. Étudie $x \mapsto x(a - bx)$ sur $\big[0, \frac ab\big]$. 1.4. Exercice 3 de la partie 2. 2. Dérive $k$ fois la relation de 1.3. 3.1. Deux intégrations par parties donnent $\int_0^\pi P\sin = P(0) + P(\pi) - \int_0^\pi P''\sin$.

> [!success]- Corrigé
> 1. Les cinq sous-questions :
>    1. $P_n'(x) = \frac{nx^{n-1}(a - bx)^n - nbx^n(a - bx)^{n-1}}{n!} = \frac{x^{n-1}(a - bx)^{n-1}}{(n - 1)!}(a - 2bx)$, soit $P_n' = (a - 2bx)P_{n-1}$.
>    2. Sur $[0, \pi] = \big[0, \frac ab\big]$, $x(a - bx) \geqslant 0$ ; ce trinôme est maximal en $\frac{a}{2b}$, où il vaut $\frac{a^2}{4b}$. Donc $\sup_{[0, \pi]}|P_n| = \frac{1}{n!}\Big(\frac{a^2}{4b}\Big)^n$.
>    3. $P_n\big(\frac ab - x\big) = \frac{1}{n!}\Big(\frac{a - bx}{b}\Big)^n(bx)^n = \frac{(a - bx)^nx^n}{n!} = P_n(x)$ (et c'est évident pour $n = 0$).
>    4. Sur $]0, \pi[$, $x > 0$, $a - bx > 0$ et $\sin x > 0$ : $P_n\sin$ est continue, positive et non nulle sur $[0, \pi]$, donc $I_n > 0$ (exercice 3 de la partie 2).
>    5. Pour $c > 0$, $u_n = \frac{c^n}{n!}$ vérifie $\frac{u_{n+1}}{u_n} = \frac{c}{n + 1} \leqslant \frac12$ dès que $n + 1 \geqslant 2c$, donc $u_n \to 0$ (majoration par une suite géométrique). Comme $0 < I_n \leqslant \pi\sup_{[0, \pi]}|P_n|$, on a $I_n \to 0$ par encadrement.
> 2. Par le binôme, $P_n(x) = \frac{1}{n!}\sum_{j=0}^n\binom nj a^{n-j}(-b)^jx^{n+j}$.
>    - Si $k \leqslant n - 1$ : $0$ est racine d'ordre $n$ de $P_n$, donc $P_n^{(k)}(0) = 0$.
>    - Si $n \leqslant k \leqslant 2n$ : $P_n^{(k)}(0) = k! \times (\text{coefficient de } x^k) = \frac{k!}{n!}\binom{n}{k - n}a^{2n-k}(-b)^{k-n}$, entier car $\frac{k!}{n!}$ l'est ($k \geqslant n$).
>    - Si $k \geqslant 2n + 1$ : $P_n^{(k)} = 0$ car $\deg P_n = 2n$.
>
> En dérivant $k$ fois la relation de 1.3 : $(-1)^kP_n^{(k)}\big(\frac ab - x\big) = P_n^{(k)}(x)$. En $x = 0$ : $P_n^{(k)}\big(\frac ab\big) = (-1)^kP_n^{(k)}(0) \in \mathbb{Z}$.
> 3. Les deux sous-questions :
>    1. Pour un polynôme $P$, deux intégrations par parties donnent $\int_0^\pi P(x)\sin x\,dx = \big[-P\cos\big]_0^\pi + \big[P'\sin\big]_0^\pi - \int_0^\pi P''\sin = P(0) + P(\pi) - \int_0^\pi P''(x)\sin x\,dx$. En itérant, et comme $P_n^{(2n+2)} = 0$ :
> $$I_n = \sum_{j=0}^n(-1)^j\Big(P_n^{(2j)}(0) + P_n^{(2j)}(\pi)\Big),$$
>       qui est un entier relatif par 2, puisque $\pi = \frac ab$.
>    2. $(I_n)$ est une suite d'entiers strictement positifs, donc $I_n \geqslant 1$ pour tout $n$. Mais $I_n \to 0$ : contradiction. Donc $\pi$ est irrationnel.

> [!warning]- À surveiller
> - Le schéma « une quantité entière, strictement positive et qui tend vers $0$ » est la trame de toutes les preuves d'irrationalité de ce type (celle de $e$ dans la partie A du même sujet est plus simple). Retiens-la pour l'oral.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
