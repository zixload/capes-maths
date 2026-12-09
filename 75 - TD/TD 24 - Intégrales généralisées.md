---
tags: [capes, td]
chapitre: "Exo7, cours Intégrales impropres"
---

# TD 24 — Intégrales généralisées

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/12 - Calcul intégral et équations différentielles|Thème 12 — Calcul intégral et équations différentielles]] · même thème : TD 19, TD 21.

**Cours** : [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/04 - Intégrales généralisées|Intégrales généralisées]] · cours Exo7 « Intégrales impropres » (dossier 30 - Cours gratuits, n° 17).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Définition** : si $f$ est continue sur $[a, b[$ (avec $b$ réel ou $+\infty$), l'intégrale $\int_a^b f$ **converge** si $x \mapsto \int_a^x f$ a une limite finie quand $x \to b^-$. Même chose en une borne gauche. Avec deux points incertains, on coupe en un point $c$ et les **deux** morceaux doivent converger.
> - Si $f$ se prolonge par continuité en $b$ (réel), l'intégrale converge : ce n'est pas un vrai point incertain.
> - Linéarité, relation de Chasles et positivité restent vraies pour des intégrales convergentes.
>
> **Références** :
> - **Riemann** : $\int_1^{+\infty}\frac{dt}{t^\alpha}$ converge si et seulement si $\alpha > 1$ ; $\int_0^1\frac{dt}{t^\alpha}$ converge si et seulement si $\alpha < 1$ ;
> - $\int_0^{+\infty}e^{-\lambda t}\,dt = \frac1\lambda$ pour $\lambda > 0$ ; $\int_0^1\ln t\,dt = -1$ ;
> - **Bertrand** : $\int_2^{+\infty}\frac{dt}{t(\ln t)^\beta}$ converge si et seulement si $\beta > 1$.
>
> **Fonctions positives** (au voisinage du point incertain) :
> - **comparaison** : si $0 \leqslant f \leqslant g$, $\int g$ converge $\Rightarrow$ $\int f$ converge ; même chose si $f = O(g)$ ou $f = o(g)$, avec $g \geqslant 0$ ;
> - **équivalents** : si $f \sim g$ et $g$ de signe constant, les intégrales sont de même nature.
>
> **Convergence absolue** : si $\int|f|$ converge, alors $\int f$ converge. La réciproque est fausse : $\int_1^{+\infty}\frac{\sin t}{t}\,dt$ converge sans converger absolument.
>
> **Calcul** : intégration par parties et changement de variable se font **sur un segment** $[a, x]$, puis on passe à la limite. Un changement de variable $\varphi$ de classe $\mathcal{C}^1$ et strictement monotone transforme une intégrale convergente en une intégrale convergente (et réciproquement).

## Partie 1 — Échauffement : mini-exercices du cours

*Les mini-exercices du cours Exo7 « Intégrales impropres », regroupés, avec des corrigés rédigés pour toi.*

**§ 1 — Définition et premiers calculs**

### Exercice 1 ★
*Exo7, cours « Intégrales impropres », mini-exercices du § 1, n° 1 et 2.*

Pour chaque intégrale, déterminer le ou les points incertains, dire si l'intégrale converge et, si oui, calculer sa valeur.
1. $\int_0^1\frac{dt}{\sqrt{1 - t}}$, $\int_0^{+\infty}\cos t\,dt$, $\int_0^1\frac{dt}{1 - t}$, $\int_{-\infty}^{\ln 2}e^t\,dt$.
2. $\int_{-\infty}^{+\infty}\frac{dt}{1 + t^2}$, $\int_{-\infty}^1\frac{dt}{(t - 1)^2}$, $\int_{-\infty}^{+\infty}e^{-|t|}\,dt$, $\int_0^{+\infty}\frac{dt}{t}$.

> [!success]- Corrigé
> 1. Un point incertain par intégrale :
>    - en $1$ : $\int_0^x\frac{dt}{\sqrt{1 - t}} = 2 - 2\sqrt{1 - x} \to 2$ quand $x \to 1^-$ : converge et vaut $2$ ;
>    - en $+\infty$ : $\int_0^x\cos t\,dt = \sin x$ n'a pas de limite : diverge ;
>    - en $1$ : $\int_0^x\frac{dt}{1 - t} = -\ln(1 - x) \to +\infty$ : diverge ;
>    - en $-\infty$ : $\int_x^{\ln 2}e^t\,dt = 2 - e^x \to 2$ : converge et vaut $2$.
> 2. Deux points incertains par intégrale : on coupe, et chaque morceau doit converger.
>    - $\int_0^x\frac{dt}{1 + t^2} = \arctan x \to \frac\pi2$, et de même en $-\infty$ : converge et vaut $\pi$ ;
>    - en $-\infty$, le morceau converge, mais en $1$, $\int_0^x\frac{dt}{(t - 1)^2} = \frac{1}{1 - x} - 1 \to +\infty$ : diverge ;
>    - par parité, $2\int_0^{+\infty}e^{-t}\,dt = 2$ : converge et vaut $2$ ;
>    - $\int_1^{+\infty}\frac{dt}{t}$ diverge (et $\int_0^1\frac{dt}t$ aussi) : diverge.

> [!warning]- À surveiller
> - Avec deux points incertains, on n'écrit **jamais** $\lim_{x \to +\infty}\int_{-x}^x$ : avec cette définition, $\int t\,dt$ « vaudrait » $0$. On coupe en un point, et les deux limites doivent exister séparément.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Fonctions positives**

### Exercice 2 ★
*Exo7, cours « Intégrales impropres », mini-exercices du § 2, n° 1, 2 et 5.*

1. Étudier la convergence de $\int_1^{+\infty}\frac1t\sin\frac1t\,dt$, $\int_{2/\pi}^{+\infty}\ln\big(\cos\frac1t\big)\,dt$, $\int_{-\infty}^{+\infty}te^{-|t|}\,dt$ et $\int_{-\infty}^{\ln 2}\frac{e^{-t}}{t^2 + 1}\,dt$.
2. Montrer que $\int_1^{+\infty}(\ln t)^\alpha e^{-t}\,dt$ converge, quel que soit le réel $\alpha$.
3. Soit $f : [a, +\infty[ \to \mathbb{R}$ continue et positive telle que $\int_a^{+\infty}f = 0$. Montrer que $f$ est nulle.

> [!success]- Corrigé
> 1. Natures :
>    - $\frac1t\sin\frac1t \sim \frac{1}{t^2}$ en $+\infty$, positif : converge ;
>    - pour $t > \frac2\pi$, $\frac1t \in\, ]0, \frac\pi2[$, donc $\cos\frac1t > 0$ et l'intégrande est continu. En $+\infty$, $\ln\big(\cos\frac1t\big) = \ln\big(1 - \frac{1}{2t^2} + o(\frac{1}{t^2})\big) \sim -\frac{1}{2t^2}$, de signe constant : converge ;
>    - $t^2 \cdot |t|e^{-|t|} \to 0$ en $\pm\infty$, donc $|t|e^{-|t|} = o\big(\frac{1}{t^2}\big)$ : convergence absolue. L'intégrande est impair : l'intégrale vaut $0$ ;
>    - en $-\infty$, $\frac{e^{-t}}{t^2 + 1} \to +\infty$ : l'intégrande ne tend même pas vers $0$, et il est minoré par $1$ pour $t$ assez négatif. Diverge.
> 2. $t^2(\ln t)^\alpha e^{-t} \to 0$ par croissances comparées, donc l'intégrande positif est un $o\big(\frac{1}{t^2}\big)$ : converge.
> 3. $F(x) = \int_a^x f$ est croissante (car $f \geqslant 0$), avec $F(a) = 0$ et $\lim_{+\infty}F = 0$ : elle est donc nulle sur $[a, +\infty[$. Ainsi $f = F' = 0$.

> [!warning]- À surveiller
> - Pour une intégrale sur $[a, +\infty[$, « $f$ tend vers $0$ » n'est **pas** une condition nécessaire en général, mais si $f$ tend vers une limite non nulle (ou vers l'infini), l'intégrale diverge.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7, cours « Intégrales impropres », mini-exercices du § 2, n° 3 et 4.*

1. Étudier, selon le paramètre $\alpha > 0$, la convergence de :
   - (a) $\int_1^{+\infty}\Big(1 - \sqrt{1 + \frac{1}{t^\alpha}}\Big)\,dt$ ;
   - (b) $\int_{1/\pi}^{+\infty}\Big(\frac{1}{t^\alpha} - \sin\frac{1}{t^\alpha}\Big)\,dt$ ;
   - (c) $\int_{-\infty}^{\pi}\alpha^t\,dt$.
2. **Bertrand généralisée.** Discuter selon $\alpha > 0$ et $\beta \in \mathbb{R}$ la nature de $\int_2^{+\infty}\frac{dt}{t^\alpha(\ln t)^\beta}$.

> [!tip]- Indication
> 2. Si $\alpha > 1$, comparer à $\frac{1}{t^\gamma}$ avec $1 < \gamma < \alpha$. Si $\alpha < 1$, comparer à $\frac1t$.

> [!success]- Corrigé
> 1. Natures :
>    - (a) $1 - \sqrt{1 + \frac{1}{t^\alpha}} \sim -\frac{1}{2t^\alpha}$, de signe constant : converge si et seulement si $\alpha > 1$ ;
>    - (b) $x - \sin x \sim \frac{x^3}{6}$ en $0$ et $x - \sin x \geqslant 0$ pour $x \geqslant 0$ : l'intégrande est positif et équivalent à $\frac{1}{6t^{3\alpha}}$. Converge si et seulement si $3\alpha > 1$, soit $\alpha > \frac13$ ;
>    - (c) $\alpha^t = e^{t\ln\alpha}$. Si $\alpha > 1$, $\int_x^\pi\alpha^t\,dt = \frac{\alpha^\pi - \alpha^x}{\ln\alpha} \to \frac{\alpha^\pi}{\ln\alpha}$ quand $x \to -\infty$ : converge. Si $\alpha \leqslant 1$, $\alpha^t \geqslant 1$ pour $t \leqslant 0$ : diverge.
> 2. Trois cas :
>    - $\alpha > 1$ : soit $\gamma = \frac{1 + \alpha}{2} \in\, ]1, \alpha[$. Alors $t^\gamma \cdot \frac{1}{t^\alpha(\ln t)^\beta} = \frac{1}{t^{\alpha - \gamma}(\ln t)^\beta} \to 0$, donc l'intégrande est un $o\big(\frac{1}{t^\gamma}\big)$ : converge ;
>    - $\alpha < 1$ : $t \cdot \frac{1}{t^\alpha(\ln t)^\beta} = \frac{t^{1-\alpha}}{(\ln t)^\beta} \to +\infty$, donc l'intégrande est $\geqslant \frac1t$ à partir d'un rang : diverge ;
>    - $\alpha = 1$ : c'est l'intégrale de Bertrand, qui converge si et seulement si $\beta > 1$ (primitive $\frac{(\ln t)^{1-\beta}}{1 - \beta}$, ou $\ln\ln t$ si $\beta = 1$).

> [!warning]- À surveiller
> - Le logarithme ne compte que dans le cas limite $\alpha = 1$ : dès que $\alpha \neq 1$, la puissance de $t$ décide seule.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Fonctions de signe quelconque**

### Exercice 4 ★★
*Exo7, cours « Intégrales impropres », mini-exercices du § 3, n° 1 et 2.*

1. Soient $f : [a, +\infty[ \to \mathbb{R}$ continue, avec $a > 0$, et $\alpha > \frac12$ tel que $t^\alpha f(t) \to 0$ quand $t \to +\infty$. Montrer que $\int_a^{+\infty}\frac{f(t)}{t^\alpha}\,dt$ converge absolument. En déduire que, si $P$ est un polynôme, $\int_0^{+\infty}P(t)e^{-t}\,dt$ converge.
2. Soit $\alpha > 0$. Par une intégration par parties, montrer que $\int_1^{+\infty}\frac{e^{it}}{t^\alpha}\,dt$ converge. Est-elle toujours absolument convergente ?

> [!success]- Corrigé
> 1. À partir d'un certain $t_0$, $|t^\alpha f(t)| \leqslant 1$, donc $\left|\frac{f(t)}{t^\alpha}\right| = \frac{|t^\alpha f(t)|}{t^{2\alpha}} \leqslant \frac{1}{t^{2\alpha}}$, avec $2\alpha > 1$ : convergence absolue. Pour $P(t)e^{-t}$, on prend $\alpha = 1$ et $f(t) = tP(t)e^{-t}$ : $tf(t) = t^2P(t)e^{-t} \to 0$. Donc $\int_1^{+\infty}P(t)e^{-t}\,dt$ converge, et sur $[0, 1]$ il n'y a pas de point incertain.
> 2. Sur $[1, x]$ :
> $$\int_1^x\frac{e^{it}}{t^\alpha}\,dt = \Big[\frac{e^{it}}{it^\alpha}\Big]_1^x + \frac\alpha i\int_1^x\frac{e^{it}}{t^{\alpha+1}}\,dt.$$
>       Le crochet tend vers $ie^{i}$ (car $\left|\frac{e^{ix}}{x^\alpha}\right| = \frac{1}{x^\alpha} \to 0$), et $\int_1^{+\infty}\frac{e^{it}}{t^{\alpha+1}}\,dt$ converge absolument puisque $\alpha + 1 > 1$. Donc l'intégrale converge pour tout $\alpha > 0$. Elle converge absolument si et seulement si $\int_1^{+\infty}\frac{dt}{t^\alpha}$ converge, c'est-à-dire si $\alpha > 1$.

> [!warning]- À surveiller
> - L'intégration par parties se fait sur le segment $[1, x]$, puis on passe à la limite : on ne l'écrit pas directement avec des bornes infinies avant d'avoir vérifié que tout converge.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★★
*Exo7, cours « Intégrales impropres », mini-exercice du § 3, n° 3, et fiche « Intégration », exercice 3, n° 1.*

1. Montrer que $\int_0^{+\infty}\frac{\sin t}{t}\,dt$ converge.
2. Montrer que pour tout $n \in \mathbb{N}^*$, $\int_{n\pi}^{(n+1)\pi}\frac{|\sin t|}{t}\,dt \geqslant \frac{2}{(n + 1)\pi}$. En déduire que l'intégrale n'est pas absolument convergente.

> [!tip]- Indication
> 1. En $0$, il n'y a pas de problème. Sur $[1, x]$, intégrer par parties en dérivant $\frac1t$ et en primitivant $\sin t$ en $1 - \cos t$ ou en $-\cos t$.

> [!success]- Corrigé
> 1. $\frac{\sin t}{t} \to 1$ en $0$ : l'intégrande se prolonge par continuité, il ne reste que $+\infty$. Sur $[1, x]$ :
> $$\int_1^x\frac{\sin t}{t}\,dt = \Big[-\frac{\cos t}{t}\Big]_1^x - \int_1^x\frac{\cos t}{t^2}\,dt.$$
>       Le crochet tend vers $\cos 1$, et $\left|\frac{\cos t}{t^2}\right| \leqslant \frac{1}{t^2}$ : la dernière intégrale converge absolument. Donc $\int_0^{+\infty}\frac{\sin t}{t}\,dt$ converge.
> 2. Sur $[n\pi, (n + 1)\pi]$, $\frac1t \geqslant \frac{1}{(n + 1)\pi}$, et $\int_{n\pi}^{(n+1)\pi}|\sin t|\,dt = 2$. D'où la minoration. En sommant de $n = 1$ à $N - 1$ :
> $$\int_\pi^{N\pi}\frac{|\sin t|}{t}\,dt \geqslant \frac2\pi\sum_{n=1}^{N-1}\frac{1}{n + 1} \longrightarrow +\infty,$$
>       car la série harmonique diverge. L'intégrale ne converge pas absolument : elle est **semi-convergente**.

> [!warning]- À surveiller
> - On ne peut pas comparer $\frac{\sin t}{t}$ à $\frac1t$ pour conclure : les théorèmes de comparaison ne valent que pour des fonctions **positives**.
> - On admet que l'intégrale vaut $\frac\pi2$ (intégrale de Dirichlet), mais le calcul n'est pas au programme.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Intervalle borné**

### Exercice 6 ★★
*Exo7, cours « Intégrales impropres », mini-exercices du § 4, n° 1 et 2.*

1. Étudier la convergence de $\int_0^1\frac{dt}{1 - t}$, $\int_0^1\frac{dt}{\sqrt{1 - t}}$, $\int_0^1\ln\frac1t\,dt$ et $\int_0^1t\sin\frac1t\,dt$.
2. Pour quels réels $\beta$ l'intégrale $\int_0^1\frac{dt}{t(-\ln t)^\beta}$ converge-t-elle ?

> [!tip]- Indication
> 2. Il y a **deux** points incertains. Le changement de variable $u = -\ln t$ ramène à une intégrale de Riemann.

> [!success]- Corrigé
> 1. Natures :
>    - $\int_0^1\frac{dt}{1 - t}$ diverge et $\int_0^1\frac{dt}{\sqrt{1 - t}}$ converge (Riemann en $1$, avec les exposants $1$ et $\frac12$) ;
>    - $\int_x^1\ln\frac1t\,dt = \big[t - t\ln t\big]_x^1 = 1 - x + x\ln x \to 1$ : converge et vaut $1$ ;
>    - $\left|t\sin\frac1t\right| \leqslant t$ : l'intégrande est borné et tend vers $0$ en $0$. Il se prolonge par continuité : ce n'est pas un vrai point incertain, l'intégrale converge.
> 2. Le changement de variable $u = -\ln t$ (strictement décroissant, de classe $\mathcal{C}^1$ sur $]0, 1[$), avec $du = -\frac{dt}{t}$, donne $\int_0^1\frac{dt}{t(-\ln t)^\beta} = \int_0^{+\infty}\frac{du}{u^\beta}$, les deux intégrales étant de même nature. Or $\int_0^1\frac{du}{u^\beta}$ converge si et seulement si $\beta < 1$, et $\int_1^{+\infty}\frac{du}{u^\beta}$ si et seulement si $\beta > 1$. L'intégrale **diverge pour tout** $\beta$.

> [!warning]- À surveiller
> - En 2, ne pas oublier le point incertain $t = 1$, où $-\ln t \to 0$ : c'est lui qui bloque quand $\beta > 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Intégration par parties, changement de variable**

### Exercice 7 ★
*Exo7, cours « Intégrales impropres », mini-exercice du § 5, n° 1.*

Soit $I_n = \int_0^{+\infty}t^ne^{-t}\,dt$ pour $n \in \mathbb{N}$. Justifier la convergence, calculer $I_0$, trouver une relation entre $I_{n+1}$ et $I_n$, et en déduire que $I_n = n!$.

> [!success]- Corrigé
> $t^2 \cdot t^ne^{-t} \to 0$, donc $t^ne^{-t} = o\big(\frac{1}{t^2}\big)$ : l'intégrale converge. $I_0 = \lim_{x \to +\infty}(1 - e^{-x}) = 1$. Sur $[0, x]$, en dérivant $t^{n+1}$ et en primitivant $e^{-t}$ :
> $$\int_0^xt^{n+1}e^{-t}\,dt = \big[-t^{n+1}e^{-t}\big]_0^x + (n + 1)\int_0^xt^ne^{-t}\,dt.$$
> Le crochet vaut $-x^{n+1}e^{-x} \to 0$, donc $I_{n+1} = (n + 1)I_n$. Par récurrence, $I_n = n!\,I_0 = n!$.

> [!warning]- À surveiller
> - C'est la fonction Gamma d'Euler : $\Gamma(n + 1) = n!$. Le résultat sert en probabilités (lois exponentielles).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, cours « Intégrales impropres », mini-exercices du § 5, n° 2 et 3.*

1. Par intégration par parties, montrer que $\int_0^1\frac{\ln t}{(1 + t)^2}\,dt$ converge et vaut $-\ln 2$.
2. Soit $I = \int_0^{+\infty}\ln\big(1 + \frac{1}{t^2}\big)\,dt$. Identifier les points incertains, puis, en intégrant par parties avec $1 \cdot \ln\big(1 + \frac{1}{t^2}\big)$, montrer que $I$ converge et que $I = \pi$.

> [!tip]- Indication
> 1. Prendre comme primitive de $\frac{1}{(1 + t)^2}$ celle qui s'annule en $0$ : $1 - \frac{1}{1 + t} = \frac{t}{1 + t}$.

> [!success]- Corrigé
> 1. Le seul point incertain est $0$. Sur $[x, 1]$ :
> $$\int_x^1\frac{\ln t}{(1 + t)^2}\,dt = \Big[\frac{t\ln t}{1 + t}\Big]_x^1 - \int_x^1\frac{dt}{1 + t} = -\frac{x\ln x}{1 + x} - \ln 2 + \ln(1 + x).$$
>       Quand $x \to 0$, $x\ln x \to 0$ : l'intégrale converge et vaut $-\ln 2$.
> 2. Points incertains : $0$ (l'intégrande tend vers $+\infty$) et $+\infty$. Sur $[x, y]$, avec $\frac{d}{dt}\ln\big(1 + \frac{1}{t^2}\big) = \frac{-2/t^3}{1 + 1/t^2} = \frac{-2}{t(t^2 + 1)}$ :
> $$\int_x^y\ln\Big(1 + \frac{1}{t^2}\Big)\,dt = \Big[t\ln\Big(1 + \frac{1}{t^2}\Big)\Big]_x^y + \int_x^y\frac{2\,dt}{1 + t^2}.$$
>       En $+\infty$, $y\ln\big(1 + \frac{1}{y^2}\big) \sim \frac1y \to 0$. En $0$, $x\ln\big(1 + \frac{1}{x^2}\big) = x\ln(1 + x^2) - 2x\ln x \to 0$. Enfin $\int_0^{+\infty}\frac{2\,dt}{1 + t^2} = \pi$. Donc $I$ converge et $I = \pi$.

> [!warning]- À surveiller
> - Le choix de la primitive change le crochet : en 1, avec $-\frac{1}{1 + t}$, on obtiendrait deux termes divergents qui se compensent. Choisir la primitive qui rend le crochet convergent.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, cours « Intégrales impropres », mini-exercices du § 5, n° 4 et 5.*

1. Soit $\beta \in \mathbb{R}$ et $I = \int_0^1(-\ln t)^\beta\,dt$. Identifier les points incertains. À l'aide du changement de variable $t = \frac1u$, montrer que l'intégrale converge si et seulement si $\beta > -1$.
2. Soit $I = \int_0^{+\infty}\frac{dt}{t^2 + \sqrt t}$. Identifier les points incertains. À l'aide du changement de variable $t = u^2$, montrer que $I$ converge et que $I = \frac{4\sqrt3\,\pi}{9}$, en admettant que $\int_0^{+\infty}\frac{du}{u^3 + 1} = \frac{2\pi}{3\sqrt3}$ (calculé en Partie 2).

> [!success]- Corrigé
> 1. Points incertains : $0$ (si $\beta > 0$, $(-\ln t)^\beta \to +\infty$) et $1$ (si $\beta < 0$, car $-\ln t \to 0$). Le changement $t = \frac1u$ (de classe $\mathcal{C}^1$, strictement décroissant), avec $dt = -\frac{du}{u^2}$, donne $I = \int_1^{+\infty}\frac{(\ln u)^\beta}{u^2}\,du$, de même nature.
>    - En $+\infty$ : $u^{3/2} \cdot \frac{(\ln u)^\beta}{u^2} \to 0$, donc convergence pour tout $\beta$.
>    - En $1$ : $\ln u \sim u - 1$, donc l'intégrande est équivalent à $(u - 1)^\beta$, qui est intégrable en $1$ si et seulement si $\beta > -1$.
>
>    L'intégrale converge si et seulement si $\beta > -1$ (elle vaut alors $\Gamma(\beta + 1)$).
> 2. Points incertains : $0$, où $\frac{1}{t^2 + \sqrt t} \sim \frac{1}{\sqrt t}$ (converge), et $+\infty$, où l'intégrande est équivalent à $\frac{1}{t^2}$ (converge). Avec $t = u^2$, $dt = 2u\,du$ :
> $$I = \int_0^{+\infty}\frac{2u\,du}{u^4 + u} = 2\int_0^{+\infty}\frac{du}{u^3 + 1} = \frac{4\pi}{3\sqrt3} = \frac{4\sqrt3\,\pi}{9}.$$

> [!warning]- À surveiller
> - Le cours Exo7 affirme que l'intégrale de la question 1 converge « quel que soit $\beta$ » : c'est faux pour $\beta \leqslant -1$, à cause du point incertain $t = 1$. Toujours lister **tous** les points incertains.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Intégration » (fic00123, exercices de Jean-Louis Rouget), sans ce qui demande les séries de fonctions.*

**§ A — Existence**

### Exercice 10 ★★
*Exo7, fiche « Intégration », exercice 1 (items 1, 3, 5, 8, 10, 11 et 12).*

Étudier l'existence des intégrales suivantes :
1. $\int_0^{+\infty}\big(x + 2 - \sqrt{x^2 + 4x + 1}\big)\,dx$ ;
2. $\int_0^{+\infty}\frac{\ln x}{x + e^x}\,dx$ ;
3. $\int_1^{+\infty}e^{-\sqrt{x^2 - x}}\,dx$ ;
4. $\int_0^{+\infty}\frac{\ln x}{x^2 - 1}\,dx$ ;
5. $\int_{-1}^1\frac{dx}{(1 + x^2)\sqrt{1 - x^2}}$ ;
6. $\int_0^1\frac{dx}{\sqrt[3]{x^2 - x^3}}$ ;
7. $\int_0^1\frac{dx}{\arccos(1 - x)}$.

> [!success]- Corrigé
> 1. En $+\infty$ : $\sqrt{x^2 + 4x + 1} = (x + 2)\sqrt{1 - \frac{3}{(x + 2)^2}} = x + 2 - \frac{3}{2(x + 2)} + O\big(\frac{1}{x^3}\big)$. L'intégrande est positif (car $x^2 + 4x + 1 < (x + 2)^2$) et équivalent à $\frac{3}{2x}$ : **diverge**.
> 2. En $0$ : $\frac{\ln x}{x + e^x} \sim \ln x$, et $\int_0^1\ln x\,dx$ converge ; l'intégrande est de signe constant près de $0$ : converge. En $+\infty$ : $0 \leqslant \frac{\ln x}{x + e^x} \leqslant \ln x\,e^{-x} = o\big(\frac{1}{x^2}\big)$ : converge. L'intégrale **converge**.
> 3. $\sqrt{x^2 - x} = x\sqrt{1 - \frac1x} = x - \frac12 + o(1)$, donc l'intégrande est équivalent à $e^{1/2}e^{-x}$ : **converge**. (En $x = 1$ l'intégrande vaut $1$ : pas de problème.)
> 4. En $1$ : $\frac{\ln x}{x^2 - 1} = \frac{\ln x}{x - 1} \cdot \frac{1}{x + 1} \to \frac12$ : prolongeable, faux point incertain. En $0$ : équivalent à $-\ln x$, positif, intégrable. En $+\infty$ : $\frac{\ln x}{x^2 - 1} = o\big(\frac{1}{x^{3/2}}\big)$. L'intégrale **converge** (elle vaut $\frac{\pi^2}{4}$).
> 5. En $1$ : $\sqrt{1 - x^2} = \sqrt{1 - x}\sqrt{1 + x}$, donc l'intégrande est équivalent à $\frac{1}{2\sqrt2\sqrt{1 - x}}$ : converge. Même chose en $-1$ par parité. L'intégrale **converge** (elle vaut $\frac{\pi}{\sqrt2}$).
> 6. L'intégrande vaut $x^{-2/3}(1 - x)^{-1/3}$ : équivalent à $x^{-2/3}$ en $0$ et à $(1 - x)^{-1/3}$ en $1$, exposants $< 1$ : **converge**.
> 7. En $0$ : $\cos u = 1 - x$ avec $u = \arccos(1 - x) \to 0$, et $1 - \cos u \sim \frac{u^2}{2}$, donc $x \sim \frac{u^2}{2}$, soit $\arccos(1 - x) \sim \sqrt{2x}$. L'intégrande est équivalent à $\frac{1}{\sqrt{2x}}$ : **converge**.

> [!warning]- À surveiller
> - Toujours commencer par la liste des points incertains, y compris ceux qui n'en sont pas (4 en $x = 1$), et traiter chaque borne séparément.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Intégration », exercices 1 (item 6) et 2 (items 2 et 3).*

1. Étudier selon $a \in \mathbb{R}$ l'existence de $\int_0^{\pi/2}(\tan x)^a\,dx$.
2. Pour quels réels $a$ et $b$ l'intégrale $\int_1^{+\infty}\Big(\big(1 + \frac1x\big)^{1 + \frac1x} - a - \frac bx\Big)\,dx$ converge-t-elle ?
3. Montrer que $\int_0^{+\infty}x^{-\ln x}\,dx$ converge et, en admettant que $\int_{-\infty}^{+\infty}e^{-u^2}\,du = \sqrt\pi$ (Partie 3), calculer sa valeur.

> [!tip]- Indication
> 2. Développer $(1 + u)\ln(1 + u)$ à l'ordre $2$ en $u = \frac1x$.
> 3. $x^{-\ln x} = e^{-(\ln x)^2}$ ; poser $x = e^u$.

> [!success]- Corrigé
> 1. En $0$ : $(\tan x)^a \sim x^a$, intégrable si et seulement si $a > -1$. En $\frac\pi2$ : $\tan x = \frac{1}{\tan(\frac\pi2 - x)} \sim \frac{1}{\frac\pi2 - x}$, donc $(\tan x)^a \sim \big(\frac\pi2 - x\big)^{-a}$, intégrable si et seulement si $a < 1$. Convergence si et seulement si $-1 < a < 1$.
> 2. Avec $u = \frac1x$ : $(1 + u)\ln(1 + u) = (1 + u)\big(u - \frac{u^2}{2} + O(u^3)\big) = u + \frac{u^2}{2} + O(u^3)$, donc
> $$\Big(1 + \frac1x\Big)^{1 + \frac1x} = e^{u + \frac{u^2}{2} + O(u^3)} = 1 + u + u^2 + O(u^3).$$
>       L'intégrande vaut $(1 - a) + \frac{1 - b}{x} + \frac{1}{x^2} + O\big(\frac{1}{x^3}\big)$.
>    - Si $a \neq 1$, il tend vers $1 - a \neq 0$ : diverge.
>    - Si $a = 1$ et $b \neq 1$, il est équivalent à $\frac{1 - b}{x}$, de signe constant : diverge.
>    - Si $a = b = 1$, il est équivalent à $\frac{1}{x^2}$ : converge.
>
>    Convergence si et seulement si $a = b = 1$.
> 3. $x^{-\ln x} = e^{-(\ln x)^2}$ tend vers $0$ en $0$ : pas de problème en $0$. En $+\infty$, $x^2e^{-(\ln x)^2} = e^{2\ln x - (\ln x)^2} \to 0$ : converge. Avec $x = e^u$ ($dx = e^u\,du$), puis $-u^2 + u = -\big(u - \frac12\big)^2 + \frac14$ :
> $$\int_0^{+\infty}x^{-\ln x}\,dx = \int_{-\infty}^{+\infty}e^{-u^2 + u}\,du = e^{1/4}\int_{-\infty}^{+\infty}e^{-(u - \frac12)^2}\,du = e^{1/4}\sqrt\pi.$$

> [!warning]- À surveiller
> - En 2, une intégrale sur $[1, +\infty[$ dont l'intégrande tend vers une limite **non nulle** diverge : c'est le premier test, avant tout développement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Intégration », exercice 3 (item 5) et exercice 8 (items 1 et 2).*

1. Montrer que $\int_0^{+\infty}\cos(e^x)\,dx$ converge.
2. Montrer que $e^{x^2}\int_x^{+\infty}e^{-t^2}\,dt \sim \frac{1}{2x}$ quand $x \to +\infty$.
3. Montrer que $\int_a^{+\infty}\frac{\cos x}{x}\,dx \sim -\ln a$ quand $a \to 0^+$.

> [!tip]- Indication
> 2. Intégrer par parties en écrivant $e^{-t^2} = \frac{1}{2t} \cdot 2te^{-t^2}$.
> 3. Écrire $\cos x = (\cos x - 1) + 1$ sur $[a, 1]$.

> [!success]- Corrigé
> 1. Le changement $u = e^x$ ($\mathcal{C}^1$, strictement croissant de $[0, +\infty[$ sur $[1, +\infty[$), avec $dx = \frac{du}{u}$, donne $\int_1^{+\infty}\frac{\cos u}{u}\,du$, de même nature. Elle converge par la même intégration par parties que pour $\frac{\sin t}{t}$ : $\int_1^X\frac{\cos u}{u}\,du = \big[\frac{\sin u}{u}\big]_1^X + \int_1^X\frac{\sin u}{u^2}\,du$, et la dernière intégrale converge absolument.
> 2. Pour $x > 0$, en intégrant par parties sur $[x, X]$ puis en faisant $X \to +\infty$ :
> $$\int_x^{+\infty}e^{-t^2}\,dt = \frac{e^{-x^2}}{2x} - \int_x^{+\infty}\frac{e^{-t^2}}{2t^2}\,dt.$$
>       Or $0 \leqslant \int_x^{+\infty}\frac{e^{-t^2}}{2t^2}\,dt \leqslant \frac{1}{2x^2}\int_x^{+\infty}e^{-t^2}\,dt$. En notant $R(x) = \int_x^{+\infty}e^{-t^2}\,dt$, on obtient $R(x)\big(1 + O(\frac{1}{x^2})\big) = \frac{e^{-x^2}}{2x}$, donc $R(x) \sim \frac{e^{-x^2}}{2x}$, ce qui est le résultat.
> 3. L'intégrale converge en $+\infty$ (question 1). Pour $0 < a < 1$ :
> $$\int_a^{+\infty}\frac{\cos x}{x}\,dx = \int_a^1\frac{\cos x - 1}{x}\,dx - \ln a + \int_1^{+\infty}\frac{\cos x}{x}\,dx.$$
>       $\frac{\cos x - 1}{x} \to 0$ en $0$, donc la première intégrale a une limite finie quand $a \to 0$. Les deux intégrales sont donc bornées, et $-\ln a \to +\infty$ : l'ensemble est équivalent à $-\ln a$.

> [!warning]- À surveiller
> - En 1, l'intégrande $\cos(e^x)$ ne tend **pas** vers $0$ et pourtant l'intégrale converge : contrairement aux séries, il n'y a pas de « divergence grossière » pour les intégrales.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Calculs**

### Exercice 13 ★★
*Exo7, fiche « Intégration », exercice 4 (items 1, 6 et 9).*

1. Soit $I_n = \int_0^{+\infty}\frac{dx}{(x^2 + 1)^n}$, $n \geqslant 1$. Justifier l'existence, trouver une relation entre $I_{n+1}$ et $I_n$, et en déduire $I_n$.
2. Calculer $\int_0^{+\infty}\frac{dx}{(e^x + 1)(e^{-x} + 1)}$.
3. Calculer $\int_0^{+\infty}\frac{x\arctan x}{(1 + x^2)^2}\,dx$.

> [!success]- Corrigé
> 1. L'intégrande est équivalent à $\frac{1}{x^{2n}}$ en $+\infty$, avec $2n \geqslant 2$ : converge. En intégrant par parties sur $[0, X]$ (dériver $\frac{1}{(x^2 + 1)^n}$, primitiver $1$ en $x$), puis $X \to +\infty$ :
> $$I_n = \Big[\frac{x}{(x^2 + 1)^n}\Big]_0^{+\infty} + 2n\int_0^{+\infty}\frac{x^2}{(x^2 + 1)^{n+1}}\,dx = 2n(I_n - I_{n+1}),$$
>       en écrivant $x^2 = (x^2 + 1) - 1$. Donc $I_{n+1} = \frac{2n - 1}{2n}I_n$, avec $I_1 = \frac\pi2$. Par récurrence,
> $$I_n = \frac\pi2 \cdot \frac{1 \cdot 3\cdots(2n - 3)}{2 \cdot 4\cdots(2n - 2)} = \frac{\pi\,(2n - 2)!}{2^{2n-1}\big((n - 1)!\big)^2}.$$
> 2. $(e^x + 1)(e^{-x} + 1) = 2 + e^x + e^{-x} = e^{-x}(e^x + 1)^2$, donc l'intégrande vaut $\frac{e^x}{(e^x + 1)^2}$, de primitive $-\frac{1}{e^x + 1}$. L'intégrale vaut $0 - \big(-\frac12\big) = \frac12$.
> 3. L'intégrande est $O\big(\frac{1}{x^3}\big)$ : converge. On intègre par parties : $\arctan$ dérivée en $\frac{1}{1 + x^2}$, et $\frac{x}{(1 + x^2)^2}$ primitivée en $-\frac{1}{2(1 + x^2)}$ :
> $$\int_0^{+\infty}\frac{x\arctan x}{(1 + x^2)^2}\,dx = \Big[-\frac{\arctan x}{2(1 + x^2)}\Big]_0^{+\infty} + \frac12\int_0^{+\infty}\frac{dx}{(1 + x^2)^2} = 0 + \frac12I_2 = \frac\pi8.$$

> [!warning]- À surveiller
> - Une IPP sur une intégrale généralisée : vérifier que le crochet a une limite finie **avant** d'écrire l'égalité, sinon on fabrique des « $\infty - \infty$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★★
*Exo7, fiche « Intégration », exercice 4 (items 3, 11 et 12).*

1. Calculer $I = \int_0^{+\infty}\frac{dx}{x^3 + 1}$, en remarquant que le changement de variable $x = \frac1u$ donne $I = \int_0^{+\infty}\frac{u\,du}{u^3 + 1}$.
2. Calculer $\int_0^{\pi/2}\sqrt{\tan x}\,dx$.
3. **Intégrale de Frullani.** Pour $0 < a < b$, calculer $\int_0^{+\infty}\frac{e^{-at} - e^{-bt}}{t}\,dt$.

> [!tip]- Indication
> 2. Poser $u = \sqrt{\tan x}$, puis utiliser l'astuce de la question 1 et le changement $v = u - \frac1u$.
> 3. Sur $[\varepsilon, X]$, couper en deux intégrales et poser $u = at$ dans l'une, $u = bt$ dans l'autre.

> [!success]- Corrigé
> 1. Convergence : l'intégrande est équivalent à $\frac{1}{x^3}$ en $+\infty$. Avec $x = \frac1u$, $dx = -\frac{du}{u^2}$ et $\frac{1}{x^3 + 1} = \frac{u^3}{1 + u^3}$, d'où $I = \int_0^{+\infty}\frac{u\,du}{u^3 + 1}$. En ajoutant, puis avec $u^3 + 1 = (u + 1)(u^2 - u + 1)$ :
> $$2I = \int_0^{+\infty}\frac{du}{u^2 - u + 1} = \Big[\frac{2}{\sqrt3}\arctan\frac{2u - 1}{\sqrt3}\Big]_0^{+\infty} = \frac{2}{\sqrt3}\Big(\frac\pi2 + \frac\pi6\Big) = \frac{4\pi}{3\sqrt3}.$$
>       Donc $I = \frac{2\pi}{3\sqrt3}$.
> 2. En $\frac\pi2$, $\sqrt{\tan x} \sim \big(\frac\pi2 - x\big)^{-1/2}$ : converge. Avec $u = \sqrt{\tan x}$, soit $x = \arctan u^2$ et $dx = \frac{2u\,du}{1 + u^4}$, l'intégrale vaut $K = \int_0^{+\infty}\frac{2u^2\,du}{1 + u^4}$. Le changement $u \mapsto \frac1u$ donne aussi $K = \int_0^{+\infty}\frac{2\,du}{1 + u^4}$. En faisant la demi-somme, puis en divisant par $u^2$ :
> $$K = \int_0^{+\infty}\frac{1 + u^2}{1 + u^4}\,du = \int_0^{+\infty}\frac{1 + \frac{1}{u^2}}{\big(u - \frac1u\big)^2 + 2}\,du.$$
>       Avec $v = u - \frac1u$, strictement croissant de $]0, +\infty[$ sur $\mathbb{R}$ : $K = \int_{-\infty}^{+\infty}\frac{dv}{v^2 + 2} = \frac{\pi}{\sqrt2}$.
> 3. Près de $0$, l'intégrande tend vers $b - a$ ; en $+\infty$, il est $O(e^{-at})$ : converge. Sur $[\varepsilon, X]$ :
> $$\int_\varepsilon^X\frac{e^{-at} - e^{-bt}}{t}\,dt = \int_{a\varepsilon}^{aX}\frac{e^{-u}}{u}\,du - \int_{b\varepsilon}^{bX}\frac{e^{-u}}{u}\,du = \int_{a\varepsilon}^{b\varepsilon}\frac{e^{-u}}{u}\,du - \int_{aX}^{bX}\frac{e^{-u}}{u}\,du.$$
>       Sur $[a\varepsilon, b\varepsilon]$, $e^{-b\varepsilon} \leqslant e^{-u} \leqslant 1$, donc la première intégrale est comprise entre $e^{-b\varepsilon}\ln\frac ba$ et $\ln\frac ba$ : elle tend vers $\ln\frac ba$. La seconde est comprise entre $0$ et $e^{-aX}\ln\frac ba \to 0$. L'intégrale vaut $\ln\frac ba$.

> [!warning]- À surveiller
> - En 3, on ne sépare **pas** $\int_0^{+\infty}\frac{e^{-at}}{t}$ et $\int_0^{+\infty}\frac{e^{-bt}}{t}$ : chacune diverge en $0$. On travaille sur $[\varepsilon, X]$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★★
*Exo7, fiche « Intégration », exercices 5 (question 1) et 7.*

1. Soit $I = \int_0^{\pi/2}\ln(\sin x)\,dx$ et $J = \int_0^{\pi/2}\ln(\cos x)\,dx$. Montrer que ces intégrales convergent, que $I = J$, puis calculer $I + J$ et en déduire $I$.
2. Calculer $\int_0^1\frac{t - 1}{\ln t}\,dt$, en écrivant pour $0 < x < 1$ : $\int_0^x\frac{t - 1}{\ln t}\,dt = \int_0^x\frac{t}{\ln t}\,dt - \int_0^x\frac{dt}{\ln t}$.

> [!tip]- Indication
> 2. Dans $\int_0^x\frac{t}{\ln t}\,dt$, poser $s = t^2$. Puis encadrer $\int_{x^2}^x\frac{ds}{\ln s} = \int_{x^2}^xs \cdot \frac{ds}{s\ln s}$, avec $s \in [x^2, x]$.

> [!success]- Corrigé
> 1. En $0$, $\ln\sin x \sim \ln x$, de signe constant, et $\int_0^1\ln x\,dx$ converge : $I$ converge. Le changement $x \mapsto \frac\pi2 - x$ échange $I$ et $J$, donc $J$ converge et $I = J$. Puis, avec $\sin x\cos x = \frac{\sin 2x}{2}$ :
> $$I + J = \int_0^{\pi/2}\ln\frac{\sin 2x}{2}\,dx = -\frac\pi2\ln 2 + \int_0^{\pi/2}\ln(\sin 2x)\,dx.$$
>       Avec $u = 2x$, $\int_0^{\pi/2}\ln(\sin 2x)\,dx = \frac12\int_0^\pi\ln(\sin u)\,du = \frac12 \cdot 2I = I$, par symétrie de $\sin$ autour de $\frac\pi2$. Donc $2I = -\frac\pi2\ln 2 + I$, et $I = -\frac\pi2\ln 2$.
> 2. L'intégrande tend vers $0$ en $0$ et vers $1$ en $1$ : il se prolonge par continuité, l'intégrale converge. Les deux intégrales de l'énoncé convergent en $0$ (intégrandes de limite nulle). Avec $s = t^2$, $t\,dt = \frac{ds}{2}$ et $\ln t = \frac{\ln s}{2}$ :
> $$\int_0^x\frac{t\,dt}{\ln t} = \int_0^{x^2}\frac{ds}{\ln s}, \quad \text{donc} \quad \int_0^x\frac{t - 1}{\ln t}\,dt = -\int_{x^2}^x\frac{ds}{\ln s}.$$
>       Sur $[x^2, x]$, $\frac{1}{s\ln s} < 0$ et $x^2 \leqslant s \leqslant x$, donc $\int_{x^2}^x\frac{ds}{\ln s} = \int_{x^2}^xs \cdot \frac{ds}{s\ln s}$ est compris entre $x\,L$ et $x^2L$, où
> $$L = \int_{x^2}^x\frac{ds}{s\ln s} = \big[\ln|\ln s|\big]_{x^2}^x = \ln|\ln x| - \ln|2\ln x| = -\ln 2.$$
>       Quand $x \to 1^-$, les deux bornes tendent vers $-\ln 2$ : $\int_0^1\frac{t - 1}{\ln t}\,dt = \ln 2$.

> [!warning]- À surveiller
> - En 2, on ne peut pas écrire $\int_0^1\frac{t}{\ln t} - \int_0^1\frac{1}{\ln t}$ : chacune diverge en $1$ (équivalent $\frac{1}{t - 1}$). D'où le passage par $x < 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Un sujet antérieur à 2022 : les intégrales de Wallis, puis le calcul de l'intégrale de Gauss (2014, session normale).*

**CAPES 2014 (session normale), épreuve 2, problème 2, partie A : intégrales de Wallis.** Sujet complet : [[20 - Annales PDF/2014 normale - Épreuve 2.pdf|2014 normale, épreuve 2]], page 3. Pour tout $n \in \mathbb{N}$, on pose $W_n = \int_0^{\pi/2}\sin^n(t)\,dt$.

### Exercice 16 ★★ (annale 2014 normale, épreuve 2, partie A)
1. Montrer que la suite $(W_n)$ est décroissante et strictement positive.
2. Montrer que pour tout $n \in \mathbb{N}$, $(n + 2)W_{n+2} = (n + 1)W_n$.
3. En déduire que pour tout $n \in \mathbb{N}$, $1 \leqslant \frac{W_n}{W_{n+1}} \leqslant \frac{n + 2}{n + 1}$.
4. Montrer que la suite $\big(\frac{W_n}{W_{n+1}}\big)$ converge et déterminer sa limite.
5. On pose $u_n = (n + 1)W_{n+1}W_n$. Montrer que $(u_n)$ est constante et déterminer $u_n$.
6. En déduire $\lim_{n \to +\infty}nW_n^2$, puis $\lim_{n \to +\infty}\sqrt n\,W_n$.

> [!success]- Corrigé
> 1. Sur $[0, \frac\pi2]$, $0 \leqslant \sin t \leqslant 1$, donc $\sin^{n+1}t \leqslant \sin^nt$, et en intégrant $W_{n+1} \leqslant W_n$. $\sin^n$ est continue, positive, et non identiquement nulle (elle vaut $1$ en $\frac\pi2$) : $W_n > 0$.
> 2. On écrit $\sin^{n+2} = \sin^{n+1} \cdot \sin$ et on intègre par parties (dériver $\sin^{n+1}$, primitiver $\sin$ en $-\cos$) :
> $$W_{n+2} = \big[-\cos t\sin^{n+1}t\big]_0^{\pi/2} + (n + 1)\int_0^{\pi/2}\cos^2t\,\sin^nt\,dt = (n + 1)(W_n - W_{n+2}),$$
>       avec $\cos^2 = 1 - \sin^2$. D'où $(n + 2)W_{n+2} = (n + 1)W_n$.
> 3. Par décroissance, $W_{n+2} \leqslant W_{n+1} \leqslant W_n$. En divisant par $W_{n+1} > 0$ : $\frac{W_n}{W_{n+1}} \geqslant 1$, et $\frac{W_n}{W_{n+1}} \leqslant \frac{W_n}{W_{n+2}} = \frac{n + 2}{n + 1}$.
> 4. Par encadrement, $\frac{W_n}{W_{n+1}} \to 1$.
> 5. $u_{n+1} = (n + 2)W_{n+2}W_{n+1} = (n + 1)W_nW_{n+1} = u_n$. Donc $u_n = u_0 = W_1W_0 = 1 \cdot \frac\pi2 = \frac\pi2$.
> 6. $nW_n^2 = \frac{n}{n + 1} \cdot u_n \cdot \frac{W_n}{W_{n+1}} \to 1 \cdot \frac\pi2 \cdot 1 = \frac\pi2$. Comme $W_n > 0$, $\sqrt n\,W_n \to \sqrt{\frac\pi2}$.

> [!warning]- À surveiller
> - Le résultat s'écrit aussi $W_n \sim \sqrt{\frac{\pi}{2n}}$ : c'est cet équivalent qui sert dans la partie B.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 2, problème 2, partie B : calcul de l'intégrale de Gauss.** Même sujet, pages 3 et 4. Les notations sont celles de l'exercice précédent.

### Exercice 17 ★★★ (annale 2014 normale, épreuve 2, partie B)
1. Démontrer que pour tout $x \in\, ]-1, +\infty[$, $\ln(x + 1) \leqslant x$.
2. En déduire que pour tout $n \in \mathbb{N}^*$ et tout $t \in [0, \sqrt n]$ :
$$\Big(1 - \frac{t^2}{n}\Big)^n \leqslant e^{-t^2} \leqslant \Big(1 + \frac{t^2}{n}\Big)^{-n}.$$
3. Montrer que pour tout $n \in \mathbb{N}^*$, $\int_0^{\sqrt n}\big(1 - \frac{t^2}{n}\big)^n\,dt = \sqrt n\int_0^{\pi/2}\sin^{2n+1}(u)\,du$. On pourra poser $t = \sqrt n\cos u$.
4. Montrer que pour tout $n \in \mathbb{N}^*$, $\int_0^{\sqrt n}\big(1 + \frac{t^2}{n}\big)^{-n}\,dt = \sqrt n\int_{\pi/4}^{\pi/2}\sin^{2n-2}(u)\,du$. On pourra poser $t = \sqrt n\cot u$.
5. En déduire que pour tout $n \in \mathbb{N}^*$, $\sqrt n\,W_{2n+1} \leqslant \int_0^{\sqrt n}e^{-t^2}\,dt \leqslant \sqrt n\,W_{2n-2}$.
6. Démontrer la convergence de l'intégrale de Gauss $I = \int_0^{+\infty}e^{-t^2}\,dt$ et déterminer sa valeur.

> [!tip]- Indication
> 6. Pour la convergence, comparer $e^{-t^2}$ et $e^{-t}$ sur $[1, +\infty[$. Pour la valeur, utiliser $\sqrt n\,W_n \to \sqrt{\frac\pi2}$ le long des suites $2n + 1$ et $2n - 2$.

> [!success]- Corrigé
> 1. $g(x) = x - \ln(1 + x)$ a pour dérivée $\frac{x}{1 + x}$ : $g$ décroît sur $]-1, 0]$ et croît sur $[0, +\infty[$, de minimum $g(0) = 0$. (Ou : $\ln$ est concave, sous sa tangente en $1$.)
> 2. Pour $0 \leqslant t < \sqrt n$, on applique 1 avec $x = -\frac{t^2}{n} \in\, ]-1, 0]$ : $n\ln\big(1 - \frac{t^2}{n}\big) \leqslant -t^2$, puis on compose par $\exp$, croissante. Pour $t = \sqrt n$, l'inégalité de gauche s'écrit $0 \leqslant e^{-n}$. Avec $x = \frac{t^2}{n}$ : $n\ln\big(1 + \frac{t^2}{n}\big) \leqslant t^2$, donc $\big(1 + \frac{t^2}{n}\big)^n \leqslant e^{t^2}$, et on passe à l'inverse.
> 3. $t = \sqrt n\cos u$, avec $u$ de $\frac\pi2$ à $0$ et $dt = -\sqrt n\sin u\,du$. Comme $1 - \cos^2u = \sin^2u$ :
> $$\int_0^{\sqrt n}\Big(1 - \frac{t^2}{n}\Big)^ndt = \int_{\pi/2}^0\sin^{2n}u\,(-\sqrt n\sin u)\,du = \sqrt n\int_0^{\pi/2}\sin^{2n+1}u\,du.$$
> 4. $t = \sqrt n\cot u$, avec $u$ de $\frac\pi2$ (pour $t = 0$) à $\frac\pi4$ (pour $t = \sqrt n$), et $dt = -\frac{\sqrt n}{\sin^2u}\,du$. Comme $1 + \cot^2u = \frac{1}{\sin^2u}$, on a $\big(1 + \frac{t^2}{n}\big)^{-n} = \sin^{2n}u$, d'où
> $$\int_0^{\sqrt n}\Big(1 + \frac{t^2}{n}\Big)^{-n}dt = \int_{\pi/2}^{\pi/4}\sin^{2n}u \cdot \Big(-\frac{\sqrt n}{\sin^2u}\Big)\,du = \sqrt n\int_{\pi/4}^{\pi/2}\sin^{2n-2}u\,du.$$
> 5. On intègre l'encadrement de 2 sur $[0, \sqrt n]$, on utilise 3 et 4, et $\int_{\pi/4}^{\pi/2}\sin^{2n-2} \leqslant \int_0^{\pi/2}\sin^{2n-2} = W_{2n-2}$ (intégrande positif).
> 6. **Convergence** : $F(x) = \int_0^xe^{-t^2}\,dt$ est croissante, et pour $t \geqslant 1$, $t^2 \geqslant t$ donc $e^{-t^2} \leqslant e^{-t}$. Ainsi $F(x) \leqslant 1 + \int_1^xe^{-t}\,dt \leqslant 1 + e^{-1}$ : $F$ est croissante et majorée, elle a une limite finie $I$.
>
>    **Valeur** : par la partie A, $\sqrt m\,W_m \to \sqrt{\frac\pi2}$. Donc
> $$\sqrt n\,W_{2n+1} = \sqrt{\frac{n}{2n + 1}} \cdot \sqrt{2n + 1}\,W_{2n+1} \longrightarrow \frac{1}{\sqrt2}\sqrt{\frac\pi2} = \frac{\sqrt\pi}{2},$$
>       et de même $\sqrt n\,W_{2n-2} = \sqrt{\frac{n}{2n - 2}} \cdot \sqrt{2n - 2}\,W_{2n-2} \to \frac{\sqrt\pi}{2}$ (pour $n \geqslant 2$). Par encadrement, $F(\sqrt n) \to \frac{\sqrt\pi}{2}$. Comme $F$ a une limite $I$ en $+\infty$, c'est celle de la suite extraite : $I = \frac{\sqrt\pi}{2}$.

> [!warning]- À surveiller
> - En 6, l'encadrement ne donne que la limite de $F(\sqrt n)$ (une **suite**). Il faut avoir montré d'abord que $F$ a une limite en $+\infty$ pour conclure que $I = \frac{\sqrt\pi}{2}$.
> - Par parité : $\int_{-\infty}^{+\infty}e^{-t^2}\,dt = \sqrt\pi$, et $\int_{-\infty}^{+\infty}e^{-x^2/2}\,dx = \sqrt{2\pi}$ (changement $x = \sqrt2\,t$), qui est la constante de la loi normale.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
