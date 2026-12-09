---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 7"
---

# TD 20 — Développements limités

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/13 - Analyse asymptotique|Thème 13 — Analyse asymptotique]].

**Cours** : [[15 - Notes de cours/13 - Analyse asymptotique/02 - Développements limités|Développements limités]] · [[15 - Notes de cours/13 - Analyse asymptotique/01 - Relations de comparaison|Relations de comparaison]] · [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/03 - Formule de Taylor avec reste intégral|Formule de Taylor avec reste intégral]] · livre Exo7 Analyse, chapitre 7.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Formules de Taylor** en $a$, à l'ordre $n$ :
> - **reste intégral** ($f$ de classe $\mathcal{C}^{n+1}$) : $f(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x - a)^k + \int_a^x \frac{f^{(n+1)}(t)}{n!}(x - t)^n\,dt$ ;
> - **Taylor-Lagrange** ($f$ $n + 1$ fois dérivable) : le reste s'écrit $\frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$ avec $c$ entre $a$ et $x$ ; d'où l'**inégalité** $|\text{reste}| \leqslant M\frac{|x - a|^{n+1}}{(n+1)!}$ si $|f^{(n+1)}| \leqslant M$ ;
> - **Taylor-Young** ($f$ de classe $\mathcal{C}^n$) : le reste est $o\big((x - a)^n\big)$.
>
> **DL** : $f$ admet un DL à l'ordre $n$ en $a$ s'il existe $c_0, \ldots, c_n$ tels que $f(x) = c_0 + c_1(x - a) + \cdots + c_n(x - a)^n + o\big((x - a)^n\big)$. Il est **unique**. Le DL de $f$ en $a$ est celui de $h \mapsto f(a + h)$ en $0$. Un DL à l'ordre $0$ en $a$ équivaut à une limite en $a$ ; à l'ordre $1$, à la dérivabilité en $a$ (si $f$ est définie en $a$).
>
> **DL usuels en 0** :
> - $e^x = \sum_{k=0}^n \frac{x^k}{k!} + o(x^n)$ ; $\operatorname{ch} x$ et $\operatorname{sh} x$ : termes pairs et impairs de $e^x$ ;
> - $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$, $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots$ ;
> - $(1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2!}x^2 + \cdots + \frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}x^n + o(x^n)$ ;
> - $\frac{1}{1 - x} = 1 + x + \cdots + x^n + o(x^n)$, $\ln(1 + x) = x - \frac{x^2}{2} + \cdots + (-1)^{n-1}\frac{x^n}{n} + o(x^n)$ ;
> - $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots$, $\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^6)$.
>
> **Opérations** : somme et produit (on tronque à l'ordre $n$), composée $g \circ f$ si $f(0) = 0$, quotient en écrivant $\frac{1}{1 + u} = 1 - u + u^2 - \cdots$ avec $u \to 0$, et **intégration** terme à terme. On ne dérive pas un DL en général.
>
> **Équivalents** : $f \sim g$ en $a$ si $f = g(1 + \varepsilon)$ avec $\varepsilon \to 0$ (si $g$ ne s'annule pas près de $a$ : $\frac fg \to 1$). Le premier terme non nul d'un DL donne un équivalent. On peut multiplier et diviser des équivalents, **jamais les additionner**.
>
> **Applications** : limites (formes indéterminées), position par rapport à la tangente (signe du premier terme après le terme de degré 1), asymptotes en $\pm\infty$ (DL de $\frac{f(x)}{x}$ en posant $h = \frac1x$).

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 7 d'Exo7 Analyse, avec des corrigés rédigés pour toi.*

**§ 1 — Formules de Taylor**

### Exercice 1 ★
*Exo7 Analyse, chapitre 7, mini-exercices du § 1, n° 1 et 2.*

1. Écrire les trois formules de Taylor en $0$, à l'ordre $n$, pour $x \mapsto \cos x$, $x \mapsto \exp(-x)$ et $x \mapsto \operatorname{sh} x$.
2. Écrire les formules de Taylor en $0$ à l'ordre $2$ pour $x \mapsto \frac{1}{\sqrt{1 + x}}$ et $x \mapsto \tan x$.

> [!tip]- Indication
> 1. Il suffit de connaître $f^{(k)}(0)$ et $f^{(n+1)}(t)$ : $\cos^{(k)}(t) = \cos\big(t + k\frac\pi2\big)$.

> [!success]- Corrigé
> 1. Pour $f$ de classe $\mathcal{C}^\infty$, les trois formules s'écrivent $f(x) = \sum_{k=0}^n \frac{f^{(k)}(0)}{k!}x^k + R_n(x)$ avec
> $$R_n(x) = \int_0^x \frac{f^{(n+1)}(t)}{n!}(x - t)^n\,dt = \frac{f^{(n+1)}(c)}{(n+1)!}x^{n+1} = o(x^n),$$
> où $c$ est entre $0$ et $x$. Il reste les dérivées :
>    - $\cos$ : $\cos^{(k)}(0) = \cos\frac{k\pi}{2}$, qui vaut $0$ pour $k$ impair et $(-1)^{k/2}$ pour $k$ pair, et $\cos^{(n+1)}(t) = \cos\big(t + (n + 1)\frac\pi2\big)$ ;
>    - $\exp(-x)$ : $f^{(k)}(0) = (-1)^k$ et $f^{(n+1)}(t) = (-1)^{n+1}e^{-t}$ ;
>    - $\operatorname{sh}$ : $\operatorname{sh}^{(k)}(0)$ vaut $0$ pour $k$ pair et $1$ pour $k$ impair, et $\operatorname{sh}^{(n+1)}$ vaut $\operatorname{ch}$ ou $\operatorname{sh}$ selon la parité de $n$.
> 2. $f(x) = (1 + x)^{-1/2}$ : $f(0) = 1$, $f'(0) = -\frac12$, $f''(0) = \frac34$, d'où $\frac{1}{\sqrt{1 + x}} = 1 - \frac x2 + \frac38x^2 + o(x^2)$ (et les deux autres formules avec $f'''(t) = -\frac{15}{8}(1 + t)^{-7/2}$). Pour $\tan$ : $\tan' = 1 + \tan^2$ et $\tan'' = 2\tan(1 + \tan^2)$, donc $\tan 0 = 0$, $\tan'(0) = 1$, $\tan''(0) = 0$, et $\tan x = x + o(x^2)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 7, mini-exercices du § 1, n° 3 et 4.*

1. Écrire les formules de Taylor en $1$ pour $x \mapsto x^3 - 9x^2 + 14x + 3$.
2. Avec une formule de Taylor à l'ordre $2$ de $\sqrt{1 + x}$, trouver une approximation de $\sqrt{1{,}01}$. Idem avec $\ln(0{,}99)$. Majorer l'erreur commise.

> [!tip]- Indication
> 2. Taylor-Lagrange : l'erreur est $\frac{f'''(c)}{3!}x^3$ avec $c$ entre $0$ et $x$.

> [!success]- Corrigé
> 1. $f(1) = 9$, $f'(x) = 3x^2 - 18x + 14$ donne $f'(1) = -1$, $f''(x) = 6x - 18$ donne $f''(1) = -12$, $f''' = 6$ et $f^{(4)} = 0$. Les trois formules à l'ordre $n \geqslant 3$ ont un reste nul :
> $$x^3 - 9x^2 + 14x + 3 = 9 - (x - 1) - 6(x - 1)^2 + (x - 1)^3.$$
> 2. $\sqrt{1 + x} = 1 + \frac x2 - \frac{x^2}{8} + R(x)$ avec $R(x) = \frac{f'''(c)}{6}x^3$ et $f'''(t) = \frac38(1 + t)^{-5/2} \leqslant \frac38$ pour $t \geqslant 0$. Pour $x = 0{,}01$ : $\sqrt{1{,}01} \approx 1 + 0{,}005 - 0{,}0000125 = 1{,}0049875$, à $\frac{3}{8} \cdot \frac{10^{-6}}{6} \approx 6 \cdot 10^{-8}$ près. De même $\ln(1 + x) = x - \frac{x^2}{2} + \frac{2}{6(1 + c)^3}x^3$ ; pour $x = -0{,}01$, $\ln(0{,}99) \approx -0{,}01005$, à $\frac{1}{3 \cdot 0{,}99^3} \cdot 10^{-6} \approx 3{,}5 \cdot 10^{-7}$ près.

> [!warning]- À surveiller
> - Taylor-Young ne donne **aucune** majoration de l'erreur ($o(x^2)$ ne dit rien pour un $x$ précis) : pour un calcul approché, il faut Taylor-Lagrange ou le reste intégral.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Développements limités au voisinage d'un point**

### Exercice 3 ★
*Exo7 Analyse, chapitre 7, mini-exercices du § 2, n° 1 et 2.*

1. Calculer le DL en $0$ de $x \mapsto \operatorname{ch} x$ par la formule de Taylor-Young. Retrouver ce DL en utilisant que $\operatorname{ch} x = \frac{e^x + e^{-x}}{2}$.
2. Écrire le DL en $0$ à l'ordre $3$ de $\sqrt[3]{1 + x}$. Idem avec $\frac{1}{\sqrt{1 + x}}$.

> [!success]- Corrigé
> 1. $\operatorname{ch}^{(k)}(0)$ vaut $1$ pour $k$ pair et $0$ pour $k$ impair, donc $\operatorname{ch} x = 1 + \frac{x^2}{2!} + \frac{x^4}{4!} + \cdots + \frac{x^{2n}}{(2n)!} + o(x^{2n+1})$. Avec $e^{\pm x} = \sum_{k} \frac{(\pm x)^k}{k!} + o(x^{2n+1})$, la demi-somme fait disparaître les termes impairs : même résultat.
> 2. Avec $(1 + x)^\alpha$ :
>    - $\alpha = \frac13$ : $\sqrt[3]{1 + x} = 1 + \frac x3 - \frac{x^2}{9} + \frac{5x^3}{81} + o(x^3)$ (car $\frac{\frac13 \cdot (-\frac23)}{2} = -\frac19$ et $\frac{\frac13 \cdot (-\frac23) \cdot (-\frac53)}{6} = \frac{5}{81}$) ;
>    - $\alpha = -\frac12$ : $\frac{1}{\sqrt{1 + x}} = 1 - \frac x2 + \frac{3x^2}{8} - \frac{5x^3}{16} + o(x^3)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7 Analyse, chapitre 7, mini-exercices du § 2, n° 3 et 4.*

1. Écrire le DL en $2$ à l'ordre $2$ de $\sqrt x$.
2. Justifier l'expression du DL de $\frac{1}{1 - x}$ à l'aide de l'unicité du DL et de la somme d'une suite géométrique.

> [!success]- Corrigé
> 1. Avec $h = x - 2$ : $\sqrt{2 + h} = \sqrt2\sqrt{1 + \frac h2} = \sqrt2\Big(1 + \frac h4 - \frac{h^2}{32}\Big) + o(h^2)$, soit $\sqrt x = \sqrt2 + \frac{\sqrt2}{4}(x - 2) - \frac{\sqrt2}{32}(x - 2)^2 + o\big((x - 2)^2\big)$.
> 2. Pour $x \neq 1$ : $1 + x + \cdots + x^n = \frac{1 - x^{n+1}}{1 - x}$, donc $\frac{1}{1 - x} = 1 + x + \cdots + x^n + x^n\varepsilon(x)$ avec $\varepsilon(x) = \frac{x}{1 - x} \to 0$. C'est un DL à l'ordre $n$, et par unicité c'est **le** DL de $\frac{1}{1 - x}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Opérations sur les développements limités**

### Exercice 5 ★
*Exo7 Analyse, chapitre 7, mini-exercices du § 3, n° 1 et 2.*

1. Calculer le DL en $0$ à l'ordre $3$ de $\exp(x) - \frac{1}{1 + x}$, puis de $x\cos(2x)$ et de $\cos(x) \times \sin(2x)$.
2. Calculer le DL en $0$ à l'ordre $2$ de $\sqrt{1 + 2\cos x}$, puis de $\exp\big(\sqrt{1 + 2\cos x}\big)$.

> [!tip]- Indication
> 2. $1 + 2\cos x = 3 - x^2 + o(x^2)$ : factorise par $3$ pour te ramener à $\sqrt{1 + u}$ avec $u \to 0$.

> [!success]- Corrigé
> 1. Les trois DL :
>    - $\Big(1 + x + \frac{x^2}{2} + \frac{x^3}{6}\Big) - (1 - x + x^2 - x^3) = 2x - \frac{x^2}{2} + \frac{7x^3}{6} + o(x^3)$ ;
>    - $x\cos(2x) = x(1 - 2x^2) + o(x^3) = x - 2x^3 + o(x^3)$ (il suffit du DL de $\cos 2x$ à l'ordre $2$) ;
>    - $\Big(1 - \frac{x^2}{2}\Big)\Big(2x - \frac{4x^3}{3}\Big) = 2x - \frac{7x^3}{3} + o(x^3)$.
> 2. On a
> $$\sqrt{1 + 2\cos x} = \sqrt{3 - x^2 + o(x^2)} = \sqrt3\sqrt{1 - \frac{x^2}{3} + o(x^2)} = \sqrt3 - \frac{\sqrt3}{6}x^2 + o(x^2).$$
>    Puis $\exp\big(\sqrt{1 + 2\cos x}\big) = e^{\sqrt3}\exp\Big(-\frac{\sqrt3}{6}x^2 + o(x^2)\Big) = e^{\sqrt3}\Big(1 - \frac{\sqrt3}{6}x^2\Big) + o(x^2)$.

> [!warning]- À surveiller
> - Pour composer avec $\exp$, $\ln$ ou $\sqrt{1 + u}$, il faut que la quantité intérieure **tende vers $0$** : on sort d'abord la constante ($e^{\sqrt3}$, $\sqrt3$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7 Analyse, chapitre 7, mini-exercices du § 3, n° 3 et 4.*

1. Calculer le DL en $0$ à l'ordre $3$ de $\ln(1 + \sin x)$. Idem à l'ordre $6$ pour $\big(\ln(1 + x^2)\big)^2$.
2. Calculer le DL en $0$ à l'ordre $n$ de $\frac{\ln(1 + x^3)}{x^3}$. Idem à l'ordre $3$ avec $\frac{e^x}{1 + x}$.

> [!success]- Corrigé
> 1. Avec $u = \sin x = x - \frac{x^3}{6} + o(x^3)$ : $u^2 = x^2 + o(x^3)$, $u^3 = x^3 + o(x^3)$, et $\ln(1 + u) = u - \frac{u^2}{2} + \frac{u^3}{3} + o(u^3) = x - \frac{x^2}{2} + \frac{x^3}{6} + o(x^3)$. Ensuite $\ln(1 + x^2) = x^2 - \frac{x^4}{2} + o(x^4)$, donc $\big(\ln(1 + x^2)\big)^2 = x^4\Big(1 - \frac{x^2}{2} + o(x^2)\Big)^2 = x^4 - x^6 + o(x^6)$.
> 2. $\ln(1 + x^3) = \sum_{k=1}^m (-1)^{k-1}\frac{x^{3k}}{k} + o(x^{3m})$ ; on divise par $x^3$ et on prend $m$ tel que $3m - 3 \geqslant n$ :
> $$\frac{\ln(1 + x^3)}{x^3} = \sum_{0 \leqslant j \leqslant n/3}(-1)^j\frac{x^{3j}}{j + 1} + o(x^n) = 1 - \frac{x^3}{2} + \frac{x^6}{3} - \cdots$$
> Enfin $\frac{e^x}{1 + x} = \Big(1 + x + \frac{x^2}{2} + \frac{x^3}{6}\Big)(1 - x + x^2 - x^3) + o(x^3) = 1 + \frac{x^2}{2} - \frac{x^3}{3} + o(x^3)$.

> [!warning]- À surveiller
> - Diviser par $x^3$ fait perdre trois ordres : pour un DL à l'ordre $n$ du quotient, il faut le DL du numérateur à l'ordre $n + 3$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★
*Exo7 Analyse, chapitre 7, mini-exercices du § 3, n° 5.*

Par intégration, retrouver la formule du DL de $\ln(1 + x)$. Idem à l'ordre $3$ pour $\arccos x$.

> [!success]- Corrigé
> $\ln'(1 + x) = \frac{1}{1 + x} = \sum_{k=0}^{n-1}(-1)^kx^k + o(x^{n-1})$ et $\ln 1 = 0$, donc $\ln(1 + x) = \sum_{k=0}^{n-1}(-1)^k\frac{x^{k+1}}{k + 1} + o(x^n)$. De même, $\arccos'(x) = -\frac{1}{\sqrt{1 - x^2}} = -1 - \frac{x^2}{2} + o(x^2)$ et $\arccos 0 = \frac\pi2$, donc $\arccos x = \frac\pi2 - x - \frac{x^3}{6} + o(x^3)$.

> [!warning]- À surveiller
> - En intégrant, on n'oublie pas la **constante** : la valeur de la fonction en $0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Applications des développements limités**

### Exercice 8 ★★
*Exo7 Analyse, chapitre 7, mini-exercices du § 4, n° 1 et 2.*

1. Calculer la limite de $\frac{\sin x - x}{x^3}$ lorsque $x$ tend vers $0$. Idem avec $\frac{\sqrt{1 + x} - \operatorname{sh}\frac x2}{x^k}$ (pour $k = 1, 2, 3, \ldots$).
2. Calculer la limite de $\frac{\sqrt x - 1}{\ln x}$ lorsque $x$ tend vers $1$. Idem pour $\Big(\frac{1 - x}{1 + x}\Big)^{1/x}$, puis $\frac{1}{\tan^2 x} - \frac{1}{x^2}$, lorsque $x$ tend vers $0$.

> [!tip]- Indication
> 2. Pour la puissance, passer à $\exp(\ldots\ln\ldots)$. Pour la dernière, réduire au même dénominateur ou utiliser $\tan x = x + \frac{x^3}{3} + o(x^3)$.

> [!success]- Corrigé
> 1. $\sin x - x = -\frac{x^3}{6} + o(x^3)$ : la limite vaut $-\frac16$. Pour la seconde, le numérateur tend vers $\sqrt1 - \operatorname{sh} 0 = 1$ : il n'y a **pas** de forme indéterminée. Le quotient tend vers $+\infty$ si $k$ est pair ; si $k$ est impair, il tend vers $+\infty$ en $0^+$ et vers $-\infty$ en $0^-$.
> 2. Avec $h = x - 1$ : $\frac{\sqrt{1 + h} - 1}{\ln(1 + h)} = \frac{\frac h2 + o(h)}{h + o(h)} \to \frac12$. Ensuite $\frac1x\ln\frac{1 - x}{1 + x} = \frac{\ln(1 - x) - \ln(1 + x)}{x} = \frac{-2x + o(x)}{x} \to -2$, donc la limite est $e^{-2}$. Enfin $\tan^2 x = x^2\Big(1 + \frac{2x^2}{3} + o(x^2)\Big)$, donc $\frac{1}{\tan^2 x} = \frac{1}{x^2}\Big(1 - \frac{2x^2}{3} + o(x^2)\Big) = \frac{1}{x^2} - \frac23 + o(1)$ : la limite est $-\frac23$.

> [!warning]- À surveiller
> - Toujours regarder si la forme est vraiment indéterminée avant de sortir les DL (le $\sqrt{1 + x} - \operatorname{sh}\frac x2$ est un piège).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7 Analyse, chapitre 7, mini-exercices du § 4, n° 3 et 4.*

1. Soit $f(x) = \exp x + \sin x$. Calculer l'équation de la tangente en $x = 0$ et la position du graphe. Idem avec $g(x) = \operatorname{sh} x$.
2. Calculer le DL en $+\infty$ à l'ordre $5$ de $\frac{x}{x^2 - 1}$. Idem à l'ordre $2$ pour $\big(1 + \frac1x\big)^x$.

> [!tip]- Indication
> 2. Un DL en $+\infty$ est un DL en $0$ en la variable $h = \frac1x$.

> [!success]- Corrigé
> 1. $f(x) = 1 + 2x + \frac{x^2}{2} + o(x^2)$ : tangente $y = 1 + 2x$, et $f(x) - (1 + 2x) \sim \frac{x^2}{2} > 0$ : le graphe est **au-dessus** de la tangente près de $0$. Pour $g$ : $\operatorname{sh} x = x + \frac{x^3}{6} + o(x^3)$, tangente $y = x$, et $\operatorname{sh} x - x \sim \frac{x^3}{6}$ change de signe : en dessous pour $x < 0$, au-dessus pour $x > 0$. C'est un **point d'inflexion**.
> 2. $\frac{x}{x^2 - 1} = \frac1x\cdot\frac{1}{1 - 1/x^2} = \frac1x + \frac{1}{x^3} + \frac{1}{x^5} + o\Big(\frac{1}{x^5}\Big)$. Ensuite $x\ln\big(1 + \frac1x\big) = 1 - \frac{1}{2x} + \frac{1}{3x^2} + o\big(\frac{1}{x^2}\big)$, donc, avec $u = -\frac{1}{2x} + \frac{1}{3x^2}$ :
> $$\Big(1 + \frac1x\Big)^x = e \cdot e^u = e\Big(1 + u + \frac{u^2}{2}\Big) + o\Big(\frac{1}{x^2}\Big) = e - \frac{e}{2x} + \frac{11e}{24x^2} + o\Big(\frac{1}{x^2}\Big).$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7 Analyse, chapitre 7, mini-exercices du § 4, n° 5.*

Soit $f(x) = \sqrt{\frac{x^3 + 1}{x + 1}}$. Déterminer l'asymptote en $+\infty$ et la position du graphe par rapport à cette asymptote.

> [!success]- Corrigé
> Pour $x \neq -1$, $\frac{x^3 + 1}{x + 1} = x^2 - x + 1 > 0$. Pour $x > 0$ :
> $$f(x) = x\sqrt{1 - \frac1x + \frac{1}{x^2}} = x\Big(1 - \frac{1}{2x} + \frac{3}{8x^2} + o\Big(\frac{1}{x^2}\Big)\Big) = x - \frac12 + \frac{3}{8x} + o\Big(\frac1x\Big),$$
> avec $u = -\frac1x + \frac{1}{x^2}$ dans $\sqrt{1 + u} = 1 + \frac u2 - \frac{u^2}{8} + o(u^2)$. L'asymptote est $y = x - \frac12$, et $f(x) - x + \frac12 \sim \frac{3}{8x} > 0$ : le graphe est **au-dessus** de l'asymptote en $+\infty$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Développements limités » (fic00163) en entier.*

**§ A — Calculs**

### Exercice 11 ★★
*Exo7, fiche « Développements limités », exercice 1.*

Donner le développement limité en $0$ des fonctions :
1. $\cos x \cdot \exp x$ à l'ordre $3$
2. $(\ln(1 + x))^2$ à l'ordre $4$
3. $\frac{\operatorname{sh} x - x}{x^3}$ à l'ordre $6$
4. $\exp(\sin x)$ à l'ordre $4$
5. $\sin^6 x$ à l'ordre $9$
6. $\ln(\cos x)$ à l'ordre $6$
7. $\frac{1}{\cos x}$ à l'ordre $4$
8. $\tan x$ à l'ordre $5$ (ou $7$ pour les plus courageux)
9. $(1 + x)^{\frac{1}{1 + x}}$ à l'ordre $3$
10. $\arcsin\big(\ln(1 + x^2)\big)$ à l'ordre $6$

> [!tip]- Indication
> Les résultats, pour te contrôler :
> $$1 + x - \tfrac13x^3, \quad x^2 - x^3 + \tfrac{11}{12}x^4, \quad \tfrac{1}{3!} + \tfrac{x^2}{5!} + \tfrac{x^4}{7!} + \tfrac{x^6}{9!}, \quad 1 + x + \tfrac12x^2 - \tfrac18x^4, \quad x^6 - x^8,$$
> $$-\tfrac12x^2 - \tfrac{1}{12}x^4 - \tfrac{1}{45}x^6, \quad 1 + \tfrac12x^2 + \tfrac{5}{24}x^4, \quad x + \tfrac{x^3}{3} + \tfrac{2x^5}{15} + \tfrac{17x^7}{315}, \quad 1 + x - x^2 + \tfrac{x^3}{2}, \quad x^2 - \tfrac{x^4}{2} + \tfrac{x^6}{2}.$$

> [!success]- Corrigé
> 1. $\Big(1 - \frac{x^2}{2}\Big)\Big(1 + x + \frac{x^2}{2} + \frac{x^3}{6}\Big) = 1 + x - \frac{x^3}{3} + o(x^3)$.
> 2. $\Big(x - \frac{x^2}{2} + \frac{x^3}{3}\Big)^2 = x^2 - x^3 + \Big(\frac14 + \frac23\Big)x^4 + o(x^4) = x^2 - x^3 + \frac{11}{12}x^4 + o(x^4)$.
> 3. $\operatorname{sh} x - x = \frac{x^3}{3!} + \frac{x^5}{5!} + \frac{x^7}{7!} + \frac{x^9}{9!} + o(x^9)$ ; on divise par $x^3$ (il fallait l'ordre $9$ au départ).
> 4. $u = \sin x = x - \frac{x^3}{6} + o(x^4)$, $u^2 = x^2 - \frac{x^4}{3}$, $u^3 = x^3$, $u^4 = x^4$ (à $o(x^4)$ près). Donc $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} = 1 + x + \frac{x^2}{2} - \frac{x^4}{8} + o(x^4)$ (les $x^3$ se compensent).
> 5. $\sin^6 x = x^6\Big(1 - \frac{x^2}{6} + O(x^4)\Big)^6 = x^6(1 - x^2 + O(x^4)) = x^6 - x^8 + o(x^9)$.
> 6. $u = \cos x - 1 = -\frac{x^2}{2} + \frac{x^4}{24} - \frac{x^6}{720}$, $u^2 = \frac{x^4}{4} - \frac{x^6}{24}$, $u^3 = -\frac{x^6}{8}$. Alors $\ln(1 + u) = u - \frac{u^2}{2} + \frac{u^3}{3} = -\frac{x^2}{2} - \frac{x^4}{12} - \frac{x^6}{45} + o(x^6)$.
> 7. Avec $v = \frac{x^2}{2} - \frac{x^4}{24}$ : $\frac{1}{1 - v} = 1 + v + v^2 = 1 + \frac{x^2}{2} + \Big(\frac14 - \frac{1}{24}\Big)x^4 = 1 + \frac{x^2}{2} + \frac{5x^4}{24} + o(x^4)$.
> 8. $\tan$ est impaire : $\tan x = x + ax^3 + bx^5 + cx^7 + o(x^8)$. On identifie dans $\tan' = 1 + \tan^2$ (la dérivée de $\tan$ est $\mathcal{C}^\infty$, donc son DL est celui de Taylor-Young, obtenu en dérivant) : $3a = 1$, $5b = 2a$, $7c = 2b + a^2$, d'où $a = \frac13$, $b = \frac{2}{15}$, $c = \frac{17}{315}$.
> 9. $\frac{\ln(1 + x)}{1 + x} = \Big(x - \frac{x^2}{2} + \frac{x^3}{3}\Big)(1 - x + x^2) = x - \frac32x^2 + \frac{11}{6}x^3 + o(x^3) = w$. Puis $e^w = 1 + w + \frac{w^2}{2} + \frac{w^3}{6}$ avec $w^2 = x^2 - 3x^3$ et $w^3 = x^3$ : $1 + x - x^2 + \frac{x^3}{2} + o(x^3)$.
> 10. $v = \ln(1 + x^2) = x^2 - \frac{x^4}{2} + \frac{x^6}{3} + o(x^6)$ et $\arcsin v = v + \frac{v^3}{6} + o(v^3)$ avec $v^3 = x^6 + o(x^6)$ : $x^2 - \frac{x^4}{2} + \Big(\frac13 + \frac16\Big)x^6 = x^2 - \frac{x^4}{2} + \frac{x^6}{2} + o(x^6)$.

> [!warning]- À surveiller
> - Avant chaque calcul, détermine **à quel ordre** développer chaque morceau : au 5, comme $\sin^6 x$ commence en $x^6$, l'ordre $3$ suffit pour $\frac{\sin x}{x}$ ; au 3, il faut l'ordre $9$ pour $\operatorname{sh} x$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Développements limités », exercice 2.*

1. Développement limité en $1$ à l'ordre $3$ de $f(x) = \sqrt x$.
2. Développement limité en $1$ à l'ordre $3$ de $g(x) = e^{\sqrt x}$.
3. Développement limité à l'ordre $3$ en $\frac\pi3$ de $h(x) = \ln(\sin x)$.

> [!tip]- Indication
> Pose $h = x - 1$ (ou $h = x - \frac\pi3$) et fais un DL en $0$ ; ou bien applique Taylor-Young.

> [!success]- Corrigé
> On note $h = x - 1$, puis $h = x - \frac\pi3$.
> 1. $\sqrt{1 + h} = 1 + \frac h2 - \frac{h^2}{8} + \frac{h^3}{16} + o(h^3)$.
> 2. $e^{\sqrt x} = e \cdot e^v$ avec $v = \frac h2 - \frac{h^2}{8} + \frac{h^3}{16}$, $v^2 = \frac{h^2}{4} - \frac{h^3}{8}$, $v^3 = \frac{h^3}{8}$ : $e\Big(1 + v + \frac{v^2}{2} + \frac{v^3}{6}\Big) = e\Big(1 + \frac h2 + \frac{h^3}{48}\Big) + o(h^3)$ (le terme en $h^2$ est nul).
> 3. Le plus rapide est Taylor-Young : $h' = \cot$, $h'' = -\frac{1}{\sin^2}$, $h''' = \frac{2\cos}{\sin^3}$, qui valent en $\frac\pi3$ : $\frac{1}{\sqrt3}$, $-\frac43$ et $\frac{8}{3\sqrt3}$. Donc
> $$\ln(\sin x) = \ln\frac{\sqrt3}{2} + \frac{h}{\sqrt3} - \frac23h^2 + \frac{4}{9\sqrt3}h^3 + o(h^3).$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★★
*Exo7, fiche « Développements limités », exercice 3.*

Donner un développement limité à l'ordre $2$ de $f(x) = \frac{\sqrt{1 + x^2}}{1 + x + \sqrt{1 + x^2}}$ en $0$. En déduire un développement à l'ordre $2$ en $+\infty$. Calculer un développement à l'ordre $1$ en $-\infty$.

> [!tip]- Indication
> En $\pm\infty$, pose $h = \frac1x$, et attention : $\sqrt{x^2} = |x|$.

> [!success]- Corrigé
> En $0$ : $\sqrt{1 + x^2} = 1 + \frac{x^2}{2} + o(x^2)$, et le dénominateur vaut $2\Big(1 + \frac x2 + \frac{x^2}{4}\Big)$. Avec $v = \frac x2 + \frac{x^2}{4}$, $\frac{1}{1 + v} = 1 - v + v^2 = 1 - \frac x2 + o(x^2)$. Donc $f(x) = \frac12\Big(1 + \frac{x^2}{2}\Big)\Big(1 - \frac x2\Big) = \frac12 - \frac x4 + \frac{x^2}{4} + o(x^2)$.
>
> En $+\infty$ : pour $x > 0$ et $h = \frac1x$, $\sqrt{1 + x^2} = \frac1h\sqrt{1 + h^2}$, et en multipliant haut et bas par $h$ : $f(x) = \frac{\sqrt{1 + h^2}}{h + 1 + \sqrt{1 + h^2}} = f(h)$. Donc $f(x) = \frac12 - \frac{1}{4x} + \frac{1}{4x^2} + o\big(\frac{1}{x^2}\big)$.
>
> En $-\infty$ : pour $x < 0$, $h = \frac1x < 0$ et $\sqrt{1 + x^2} = -\frac1h\sqrt{1 + h^2}$, d'où $f(x) = \frac{-\sqrt{1 + h^2}}{h + 1 - \sqrt{1 + h^2}}$. Le dénominateur vaut $h - \frac{h^2}{2} + o(h^2) = h\big(1 - \frac h2 + o(h)\big)$, donc
> $$f(x) = -\frac1h\Big(1 + \frac{h^2}{2}\Big)\Big(1 + \frac h2 + \frac{h^2}{4}\Big) + o(h) = -\frac1h - \frac12 - \frac34h + o(h) = -x - \frac12 - \frac{3}{4x} + o\Big(\frac1x\Big).$$
> En particulier, la droite $y = -x - \frac12$ est asymptote en $-\infty$.

> [!warning]- À surveiller
> - En $-\infty$, $\sqrt{1 + x^2} = |x|\sqrt{1 + \frac{1}{x^2}} = -x\sqrt{1 + \frac{1}{x^2}}$ : oublier le signe change complètement le résultat.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Applications**

### Exercice 14 ★
*Exo7, fiche « Développements limités », exercice 4.*

Calculer les limites suivantes :
$$\lim_{x \to 0}\frac{e^{x^2} - \cos x}{x^2}, \qquad \lim_{x \to 0}\frac{\ln(1 + x) - \sin x}{x}, \qquad \lim_{x \to 0}\frac{\cos x - \sqrt{1 - x^2}}{x^4}.$$

> [!success]- Corrigé
> - $e^{x^2} - \cos x = (1 + x^2) - \Big(1 - \frac{x^2}{2}\Big) + o(x^2) = \frac32x^2 + o(x^2)$ : la limite vaut $\frac32$.
> - $\ln(1 + x) - \sin x = -\frac{x^2}{2} + o(x^2)$ : la limite vaut $0$.
> - $\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} + o(x^4)$ et $\sqrt{1 - x^2} = 1 - \frac{x^2}{2} - \frac{x^4}{8} + o(x^4)$ : la différence vaut $\frac{x^4}{6} + o(x^4)$, et la limite $\frac16$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★
*Exo7, fiche « Développements limités », exercice 5.*

Étudier la position du graphe de l'application $x \mapsto \ln(1 + x + x^2)$ par rapport à sa tangente en $0$ et en $1$.

> [!success]- Corrigé
> En $0$ : avec $u = x + x^2$, $\ln(1 + u) = u - \frac{u^2}{2} + o(u^2) = x + \frac{x^2}{2} + o(x^2)$. Tangente $y = x$, et le graphe est au-dessus (terme $\frac{x^2}{2} > 0$). En $1$ : avec $h = x - 1$, $1 + x + x^2 = 3 + 3h + h^2$, donc $\ln(1 + x + x^2) = \ln 3 + \ln\Big(1 + h + \frac{h^2}{3}\Big) = \ln 3 + h - \frac{h^2}{6} + o(h^2)$. Tangente $y = \ln 3 + (x - 1)$, et le graphe est en dessous.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Développements limités », exercice 6.*

Déterminer :
1. $\lim_{x \to +\infty}\sqrt{x^2 + 3x + 2} + x$ et $\lim_{x \to -\infty}\sqrt{x^2 + 3x + 2} + x$
2. $\lim_{x \to 0^+}(\arctan x)^{\frac{1}{x^2}}$
3. $\lim_{x \to 0}\frac{(1 + 3x)^{\frac13} - 1 - \sin x}{1 - \cos x}$

> [!success]- Corrigé
> 1. En $+\infty$, c'est une somme de deux termes qui tendent vers $+\infty$ : limite $+\infty$. En $-\infty$ : $\sqrt{x^2 + 3x + 2} = |x|\sqrt{1 + \frac3x + \frac{2}{x^2}} = -x\Big(1 + \frac{3}{2x} + O\big(\frac{1}{x^2}\big)\Big) = -x - \frac32 + O\big(\frac1x\big)$, donc la limite vaut $-\frac32$.
> 2. $(\arctan x)^{1/x^2} = \exp\Big(\frac{\ln(\arctan x)}{x^2}\Big)$. Quand $x \to 0^+$, $\arctan x \to 0^+$, donc $\ln(\arctan x) \to -\infty$ et $\frac{1}{x^2} \to +\infty$ : l'exposant tend vers $-\infty$, et la limite vaut $0$. (Ce n'est pas une forme indéterminée.)
> 3. $(1 + 3x)^{1/3} = 1 + x + \frac{\frac13(-\frac23)}{2}(3x)^2 + o(x^2) = 1 + x - x^2 + o(x^2)$ et $\sin x = x + o(x^2)$ : le numérateur vaut $-x^2 + o(x^2)$, le dénominateur $\frac{x^2}{2} + o(x^2)$. La limite vaut $-2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Formules de Taylor**

### Exercice 17 ★★
*Exo7, fiche « Développements limités », exercice 7.*

Soit $f$ l'application de $\mathbb{R}$ dans $\mathbb{R}$ définie par $f(x) = \frac{x^3}{1 + x^6}$. Calculer $f^{(n)}(0)$ pour tout $n \in \mathbb{N}$.

> [!tip]- Indication
> Calcule le DL de $f$ en $0$ à tout ordre, puis utilise Taylor-Young et l'unicité du DL.

> [!success]- Corrigé
> $f(x) = x^3\sum_{k=0}^{m}(-1)^kx^{6k} + o(x^{6m+3}) = \sum_{k=0}^m(-1)^kx^{6k+3} + o(x^{6m+3})$. Comme $f$ est de classe $\mathcal{C}^\infty$, Taylor-Young donne aussi $f(x) = \sum_{n}\frac{f^{(n)}(0)}{n!}x^n + o(\ldots)$, et par unicité du DL : $f^{(n)}(0) = (-1)^k\,n!$ si $n = 6k + 3$, et $f^{(n)}(0) = 0$ sinon.

> [!warning]- À surveiller
> - Méthode à retenir : calculer directement $f^{(n)}$ serait très pénible, alors que l'unicité du DL donne toutes les dérivées en $0$ d'un coup.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★★
*Exo7, fiche « Développements limités », exercice 8.*

Soit $a \in \mathbb{R}$ et $f : \, ]a, +\infty[ \, \to \mathbb{R}$ de classe $\mathcal{C}^2$. On suppose $f$ et $f''$ bornées ; on pose $M_0 = \sup_{x > a}|f(x)|$ et $M_2 = \sup_{x > a}|f''(x)|$.
1. En appliquant une formule de Taylor reliant $f(x)$ et $f(x + h)$, montrer que pour tout $x > a$ et tout $h > 0$ : $|f'(x)| \leqslant \frac h2M_2 + \frac2hM_0$.
2. En déduire que $f'$ est bornée sur $]a, +\infty[$.
3. Établir le résultat suivant : soit $g : \, ]0, +\infty[ \, \to \mathbb{R}$ de classe $\mathcal{C}^2$ à dérivée seconde bornée et telle que $\lim_{x \to +\infty}g(x) = 0$. Alors $\lim_{x \to +\infty}g'(x) = 0$.

> [!tip]- Indication
> 1. Taylor-Lagrange à l'ordre $2$. 2. Étudie $\varphi(h) = \frac h2M_2 + \frac2hM_0$ et cherche son minimum. 3. Choisis $a$ pour que $|g|$ soit petit sur $]a, +\infty[$, puis applique ce qui précède sur cet intervalle.

> [!success]- Corrigé
> 1. Taylor-Lagrange : $f(x + h) = f(x) + hf'(x) + \frac{h^2}{2}f''(c)$ avec $c \in \, ]x, x + h[$. Donc $hf'(x) = f(x + h) - f(x) - \frac{h^2}{2}f''(c)$, et $h|f'(x)| \leqslant 2M_0 + \frac{h^2}{2}M_2$ ; on divise par $h > 0$.
> 2. Avec $h = 1$ : $|f'(x)| \leqslant \frac{M_2}{2} + 2M_0$ pour tout $x > a$. (Mieux : si $M_2 > 0$, $\varphi$ est minimale en $h = 2\sqrt{M_0/M_2}$, ce qui donne $|f'| \leqslant 2\sqrt{M_0M_2}$.)
> 3. Soit $M_2 = \sup|g''|$ et $\varepsilon > 0$. Il existe $a > 0$ tel que $|g(x)| \leqslant \varepsilon$ pour $x > a$. Sur $]a, +\infty[$, la question 1 donne, pour tout $h > 0$ : $|g'(x)| \leqslant \frac h2M_2 + \frac{2\varepsilon}{h}$. Avec $h = \sqrt\varepsilon$ : $|g'(x)| \leqslant \sqrt\varepsilon\Big(\frac{M_2}{2} + 2\Big)$ pour tout $x > a$. Comme $\varepsilon$ est arbitraire, $g'(x) \to 0$.

> [!warning]- À surveiller
> - Sans l'hypothèse sur $g''$, c'est faux : $g(x) = \frac{\sin(x^2)}{x}$ tend vers $0$, mais $g'(x) = 2\cos(x^2) - \frac{\sin(x^2)}{x^2}$ n'a pas de limite.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ D — DL implicite**

### Exercice 19 ★★★
*Exo7, fiche « Développements limités », exercice 9.*

1. Montrer que l'équation $\tan x = x$ possède une unique solution $x_n$ dans $\big]n\pi - \frac\pi2, n\pi + \frac\pi2\big[$ ($n \in \mathbb{N}$).
2. Quelle relation lie $x_n$ et $\arctan(x_n)$ ?
3. Donner un DL de $x_n$ en fonction de $n$ à l'ordre $0$ pour $n \to \infty$.
4. En reportant dans la relation trouvée en 2, obtenir un DL de $x_n$ à l'ordre $2$.

> [!tip]- Indication
> 2. $x_n - n\pi$ est dans $\big]-\frac\pi2, \frac\pi2\big[$. 4. Pour $y > 0$, $\arctan y = \frac\pi2 - \arctan\frac1y$ (TD 17).

> [!success]- Corrigé
> 1. $\varphi(x) = \tan x - x$ a pour dérivée $\tan^2 x \geqslant 0$, nulle seulement en $n\pi$ : $\varphi$ est strictement croissante sur l'intervalle, continue, de limites $-\infty$ et $+\infty$ aux bornes. Par le TVI et la stricte monotonie, elle s'annule une seule fois.
> 2. $\tan(x_n - n\pi) = \tan x_n = x_n$ et $x_n - n\pi \in \big]-\frac\pi2, \frac\pi2\big[$, donc $x_n - n\pi = \arctan x_n$, soit $x_n = n\pi + \arctan x_n$.
> 3. Pour $n \geqslant 1$, $\varphi(n\pi) = -n\pi < 0$, donc $x_n \in \big]n\pi, n\pi + \frac\pi2\big[$ et $x_n \to +\infty$. Alors $\arctan x_n \to \frac\pi2$ : $x_n = n\pi + \frac\pi2 + o(1)$.
> 4. $\arctan x_n = \frac\pi2 - \arctan\frac{1}{x_n} = \frac\pi2 - \frac{1}{x_n} + O\Big(\frac{1}{n^3}\Big)$. Or, par 3, $\frac{1}{x_n} = \frac{1}{n\pi}\cdot\frac{1}{1 + \frac{1}{2n} + o(\frac1n)} = \frac{1}{n\pi} - \frac{1}{2\pi n^2} + o\Big(\frac{1}{n^2}\Big)$. Donc
> $$x_n = n\pi + \frac\pi2 - \frac{1}{n\pi} + \frac{1}{2\pi n^2} + o\Big(\frac{1}{n^2}\Big).$$

> [!warning]- À surveiller
> - La méthode (réinjecter un développement grossier dans la relation exacte pour l'affiner) s'appelle un **développement asymptotique par itération**. Contrôle numérique : $x_{20} \approx 64{,}38712$, la formule donne $64{,}38713$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ E — Équivalents**

### Exercice 20 ★★★
*Exo7, fiche « Développements limités », exercice 10.*

Donner des équivalents simples pour les fonctions suivantes :
1. $2e^x - \sqrt{1 + 4x} - \sqrt{1 + 6x^2}$, en $0$
2. $(\cos x)^{\sin x} - (\cos x)^{\tan x}$, en $0$
3. $\arctan x + \arctan\frac3x - \frac{2\pi}{3}$, en $\sqrt3$
4. $\sqrt{x^2 + 1} - 2\sqrt[3]{x^3 + x} + \sqrt[4]{x^4 + x^2}$, en $+\infty$
5. $\operatorname{argch}\big(\frac{1}{\cos x}\big)$, en $0$

> [!tip]- Indication
> Faire un DL jusqu'au premier terme non nul. 2. $e^A - e^B = e^B(e^{A - B} - 1)$. 3. Taylor-Young en $\sqrt3$. 5. $\operatorname{argch} y = \ln\big(y + \sqrt{y^2 - 1}\big)$.

> [!success]- Corrigé
> 1. $2e^x = 2 + 2x + x^2 + \frac{x^3}{3}$, $\sqrt{1 + 4x} = 1 + 2x - 2x^2 + 4x^3$ et $\sqrt{1 + 6x^2} = 1 + 3x^2$ (à $o(x^3)$ près) : la somme vaut $-\frac{11}{3}x^3 + o(x^3)$. Équivalent : $-\frac{11}{3}x^3$.
> 2. $\ln\cos x = -\frac{x^2}{2} - \frac{x^4}{12} + o(x^4)$, donc $A = \sin x\ln\cos x = -\frac{x^3}{2} + o(x^5)$ et $B = \tan x\ln\cos x = -\frac{x^3}{2} - \frac{x^5}{4} + o(x^5)$. Alors $e^A - e^B = e^B(e^{A - B} - 1) \sim A - B \sim \frac{x^5}{4}$.
> 3. $f(\sqrt3) = \frac\pi3 + \frac\pi3 - \frac{2\pi}{3} = 0$. $f'(x) = \frac{1}{1 + x^2} - \frac{3}{x^2 + 9}$ s'annule en $\sqrt3$, et $f''(x) = -\frac{2x}{(1 + x^2)^2} + \frac{6x}{(x^2 + 9)^2}$ vaut $-\frac{\sqrt3}{12}$ en $\sqrt3$. Par Taylor-Young : $f(x) \sim -\frac{\sqrt3}{24}(x - \sqrt3)^2$.
> 4. Avec $u = \frac{1}{x^2}$, la quantité vaut $x\Big[(1 + u)^{\frac12} - 2(1 + u)^{\frac13} + (1 + u)^{\frac14}\Big]$. Le terme constant est $1 - 2 + 1 = 0$, le terme en $u$ est $\frac12 - \frac23 + \frac14 = \frac{1}{12}$. Équivalent : $\frac{x}{12x^2} = \frac{1}{12x}$.
> 5. $y = \frac{1}{\cos x}$ donne $y^2 - 1 = \tan^2 x$, donc $\operatorname{argch}\frac{1}{\cos x} = \ln\frac{1 + |\sin x|}{\cos x} = |x| + o(x)$ (DL de $\ln(1 + |\sin x|) = |x| + o(x)$ et $\ln\cos x = o(x)$). Équivalent : $|x|$.

> [!warning]- À surveiller
> - Au 1, sommer des équivalents ($2e^x \sim 2$, etc.) donnerait $0$ : c'est exactement l'erreur à ne pas faire. Il faut un DL.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★
*Exo7, fiche « Développements limités », exercice 11 (approximation de $\cos$).*

Trouver $a, b \in \mathbb{R}$ tels que $\cos x - \frac{1 + ax^2}{1 + bx^2}$ soit un $o(x^n)$ en $0$ avec $n$ maximal.

> [!tip]- Indication
> Identifier les DL de $\cos x$ et de $\frac{1 + ax^2}{1 + bx^2}$ en $0$.

> [!success]- Corrigé
> $\frac{1 + ax^2}{1 + bx^2} = (1 + ax^2)(1 - bx^2 + b^2x^4 - b^3x^6) + o(x^6) = 1 + (a - b)x^2 + b(b - a)x^4 + b^2(a - b)x^6 + o(x^6)$. On identifie avec $\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \frac{x^6}{720}$ : $a - b = -\frac12$ et $\frac b2 = \frac{1}{24}$, d'où $b = \frac{1}{12}$, $a = -\frac{5}{12}$. Le terme en $x^6$ vaut alors $-\frac{1}{288} \neq -\frac{1}{720}$, et $\cos x - \frac{1 + ax^2}{1 + bx^2} \sim \frac{x^6}{480}$. C'est un $o(x^5)$ (fonctions paires) : $n = 5$ est maximal.

> [!warning]- À surveiller
> - C'est une **approximation de Padé** : avec deux paramètres, on « rattrape » le DL jusqu'à l'ordre $5$, mieux que le polynôme $1 - \frac{x^2}{2}$ (ordre $3$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★★
*Exo7, fiche « Développements limités », exercice 12.*

Calculer $\ell = \lim_{x \to +\infty}\Big(\frac{\ln(x + 1)}{\ln x}\Big)^x$. Donner un équivalent de $\Big(\frac{\ln(x + 1)}{\ln x}\Big)^x - \ell$ lorsque $x \to +\infty$.

> [!tip]- Indication
> $\ln(x + 1) = \ln x + \ln\big(1 + \frac1x\big)$. On trouve $\ell = 1$.

> [!success]- Corrigé
> $\frac{\ln(x + 1)}{\ln x} = 1 + \frac{\ln(1 + 1/x)}{\ln x} = 1 + \frac{1}{x\ln x} + O\Big(\frac{1}{x^2\ln x}\Big)$. Donc
> $$x\ln\frac{\ln(x + 1)}{\ln x} = x\Big(\frac{1}{x\ln x} + O\Big(\frac{1}{x^2\ln x}\Big)\Big) = \frac{1}{\ln x} + O\Big(\frac{1}{x\ln x}\Big) \to 0.$$
> Ainsi $\ell = e^0 = 1$, et $\Big(\frac{\ln(x + 1)}{\ln x}\Big)^x - 1 = e^{w} - 1 \sim w \sim \frac{1}{\ln x}$, avec $w$ l'exposant ci-dessus.

> [!warning]- À surveiller
> - La convergence est très lente (en $\frac{1}{\ln x}$) : un calcul numérique avec $x = 10^6$ donne encore environ $1{,}07$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Deux sujets antérieurs à 2022 : la formule de Taylor avec reste intégral et l'inégalité de Taylor-Lagrange, avec leur application à l'approximation d'une dérivée seconde (2016), puis ce que l'unicité du DL permet de démontrer, avec une identité sur les coefficients binomiaux (2011).*

**CAPES 2016, épreuve 1, problème 2, partie B : inégalité de Taylor-Lagrange (questions I et II).** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], pages 6 et 7. Soit $n \geqslant 1$, $I$ un intervalle, $f \in \mathcal{C}^n(I)$, et $a < b$ deux réels de $I$.

### Exercice 23 ★★ (annale 2016, épreuve 1, questions B.I et B.II)
1. (I) Formule de Taylor avec reste intégral.
   - (1.1) Justifier que $f(b) = f(a) + \int_a^b f'(t)\,dt$.
   - (1.2) Montrer que si $n \geqslant 2$, alors $f(b) = f(a) + f'(a)(b - a) + \int_a^b f''(t)(b - t)\,dt$.
   - (1.3) Montrer que $f(b) = \sum_{k=0}^{n-1}\frac{f^{(k)}(a)}{k!}(b - a)^k + \int_a^b \frac{f^{(n)}(t)}{(n - 1)!}(b - t)^{n-1}\,dt$.
2. (II) Inégalité de Taylor-Lagrange.
   - (2.1) Justifier l'existence de $M_n = \max_{x \in [a, b]}|f^{(n)}(x)|$.
   - (2.2) Démontrer que $\Big|f(b) - \sum_{k=0}^{n-1}\frac{f^{(k)}(a)}{k!}(b - a)^k\Big| \leqslant M_n\frac{(b - a)^n}{n!}$.

> [!tip]- Indication
> I.2 et I.3. Intégration par parties en dérivant $f^{(k)}$ et en primitivant $\frac{(b - t)^{k-1}}{(k-1)!}$ en $-\frac{(b - t)^k}{k!}$ ; puis récurrence sur l'ordre.

> [!success]- Corrigé
> 1. Les trois sous-questions :
>    1. $f$ est de classe $\mathcal{C}^1$ ($n \geqslant 1$) : c'est le théorème fondamental de l'analyse (TD 19).
>    2. Par parties avec $u = f'$ et $v(t) = -(b - t)$ (qui sont $\mathcal{C}^1$) : $\int_a^b f'(t)\,dt = \big[-f'(t)(b - t)\big]_a^b + \int_a^b f''(t)(b - t)\,dt = f'(a)(b - a) + \int_a^b f''(t)(b - t)\,dt$.
>    3. Récurrence sur $k \in [\![1, n]\!]$ pour la formule à l'ordre $k$. Le passage de $k$ à $k + 1 \leqslant n$ se fait par parties ($f^{(k)}$ est $\mathcal{C}^1$) :
> $$\int_a^b \frac{f^{(k)}(t)(b - t)^{k-1}}{(k - 1)!}\,dt = \Big[-\frac{f^{(k)}(t)(b - t)^k}{k!}\Big]_a^b + \int_a^b \frac{f^{(k+1)}(t)(b - t)^k}{k!}\,dt,$$
>       et le crochet vaut $\frac{f^{(k)}(a)(b - a)^k}{k!}$ : c'est le nouveau terme de la somme.
> 2. Les deux sous-questions :
>    1. $f^{(n)}$ est continue sur le segment $[a, b]$, donc $|f^{(n)}|$ y atteint son maximum (théorème des bornes, TD 16).
>    2. Par I.3, le membre de gauche vaut $\Big|\int_a^b \frac{f^{(n)}(t)(b - t)^{n-1}}{(n - 1)!}\,dt\Big| \leqslant M_n\int_a^b \frac{(b - t)^{n-1}}{(n - 1)!}\,dt = M_n\frac{(b - a)^n}{n!}$, car $b - t \geqslant 0$ sur $[a, b]$.

> [!warning]- À surveiller
> - Si $b < a$, les mêmes calculs donnent la majoration par $M_n\frac{|b - a|^n}{n!}$ (avec le max sur $[b, a]$) : il faut alors faire attention au sens des bornes dans la majoration de l'intégrale.
> - Cette formule est au programme du lycée en version « $n = 1$ » (inégalité des accroissements finis) : savoir la démontrer en entier est un classique d'oral.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2016, épreuve 1, problème 2, partie C : un problème de condition aux bords (question II).** Même sujet, page 7. Soit $g \in \mathcal{C}^2([0, 1])$ et $M = \max_{[0, 1]}|g''|$. La question I (admise ici) montre qu'il existe une unique $f \in \mathcal{C}^4([0, 1])$ telle que $f'' = g$, $f(0) = a$ et $f(1) = b$.

### Exercice 24 ★★ (annale 2016, épreuve 1, question C.II)
En appliquant l'inégalité de Taylor-Lagrange à la fonction $f$ à un ordre et sur des intervalles bien choisis, montrer que pour tous réels $x$ et $h > 0$ tels que $0 \leqslant x - h \leqslant x + h \leqslant 1$ :
$$\Big|\frac{f(x + h) + f(x - h) - 2f(x)}{h^2} - f''(x)\Big| \leqslant \frac{Mh^2}{12}.$$

> [!tip]- Indication
> Ordre $4$, entre $x$ et $x + h$ puis entre $x$ et $x - h$ : les termes en $h$ et en $h^3$ se compensent quand on additionne. Que vaut $f^{(4)}$ ?

> [!success]- Corrigé
> $f^{(4)} = g''$, donc $|f^{(4)}| \leqslant M$ sur $[0, 1]$. Taylor-Lagrange à l'ordre $4$ entre $x$ et $x + h$, puis entre $x$ et $x - h$ :
> $$\Big|f(x \pm h) - f(x) \mp hf'(x) - \frac{h^2}{2}f''(x) \mp \frac{h^3}{6}f'''(x)\Big| \leqslant M\frac{h^4}{24}.$$
> En additionnant les deux quantités (inégalité triangulaire), les termes en $h$ et en $h^3$ disparaissent : $\big|f(x + h) + f(x - h) - 2f(x) - h^2f''(x)\big| \leqslant \frac{Mh^4}{12}$. On divise par $h^2$.

> [!warning]- À surveiller
> - C'est l'estimation qui justifie la **méthode des différences finies** pour approcher une dérivée seconde (suite du sujet). Pour l'inégalité de Taylor-Lagrange avec $x - h < x$, on utilise la version $|b - a|^n$ (remarque de l'exercice précédent).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2011, épreuve 1, problème 3, partie II, question 2 : DL et dérivation.** Sujet complet : [[20 - Annales PDF/2011 - Épreuve 1.pdf|2011, épreuve 1]], page 6.

### Exercice 25 ★★ (annale 2011, épreuve 1, question II.2)
1. Soit $n \in \mathbb{N}$ et $f$ définie sur $\mathbb{R}$ par $f(0) = 0$ et $f(x) = x^{n+2}\sin\Big(\frac{1}{x^{n+1}}\Big)$ si $x \neq 0$. Démontrer que $f$ admet un DL à l'ordre $n + 1$ en $0$, mais que $f'$ n'admet pas de DL à l'ordre $0$ en $0$.
2. Soient $f$ une fonction admettant un DL à l'ordre $n$ en $0$ et $k$ un entier naturel tel que $k \leqslant n$. Donner une condition suffisante pour que $f^{(n-k)}$ admette un DL à l'ordre $k$ en $0$.

> [!tip]- Indication
> 1. Un DL à l'ordre $0$ en $0$, c'est une limite finie en $0$. 2. Taylor-Young.

> [!success]- Corrigé
> 1. $|f(x)| \leqslant |x|^{n+2}$, donc $f(x) = o(x^{n+1})$ : $f$ admet en $0$ le DL $f(x) = 0 + o(x^{n+1})$. Elle est dérivable en $0$ avec $f'(0) = \lim\frac{f(x)}{x} = 0$, et pour $x \neq 0$ :
> $$f'(x) = (n + 2)x^{n+1}\sin\frac{1}{x^{n+1}} - (n + 1)\cos\frac{1}{x^{n+1}}.$$
> Le premier terme tend vers $0$, mais $\cos\frac{1}{x^{n+1}}$ n'a pas de limite en $0$ (prendre $x$ tel que $\frac{1}{x^{n+1}} = 2p\pi$, puis $(2p + 1)\pi$). Donc $f'$ n'a pas de limite en $0$, c'est-à-dire pas de DL à l'ordre $0$.
> 2. **Il suffit que $f$ soit de classe $\mathcal{C}^n$ au voisinage de $0$.** Alors $f^{(n-k)}$ est de classe $\mathcal{C}^k$, et Taylor-Young lui donne un DL à l'ordre $k$ :
> $$f^{(n-k)}(x) = \sum_{j=0}^k \frac{f^{(n-k+j)}(0)}{j!}x^j + o(x^k).$$
> De plus, par unicité, le DL de $f$ est celui de Taylor-Young : le DL de $f^{(n-k)}$ s'obtient en **dérivant $n - k$ fois** la partie polynomiale du DL de $f$.

> [!warning]- À surveiller
> - Le 1 montre que même si $f$ est dérivable partout et a un DL à un ordre élevé, on ne peut pas dériver ce DL : il faut une hypothèse sur $f'$ elle-même. En revanche, **intégrer** un DL est toujours permis (pour une fonction continue).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2011, épreuve 1, problème 3 : polynômes de Laguerre (questions II.1 et II.3).** Même sujet, pages 5 et 6. Pour $n \in \mathbb{N}$ et $x \in \mathbb{R}$, on pose $h_n(x) = x^ne^{-x}$ et $L_n(x) = \frac{e^x}{n!}h_n^{(n)}(x)$.

### Exercice 26 ★★★ (annale 2011, épreuve 1, questions II.1 et II.3)
1. En utilisant la formule de Leibniz, montrer que $L_n(x) = \sum_{p=0}^n (-1)^p\binom np\frac{x^p}{p!}$ : $L_n$ est un polynôme de degré $n$.
2. On fixe $n \in \mathbb{N}$ et on considère $N \in \mathbb{N}$ tel que $N \geqslant n$.
   - (2.1) Déterminer le DL à l'ordre $n + N$ en $0$ de $h_n$.
   - (2.2) En déduire le DL à l'ordre $N$ en $0$ de $h_n^{(n)}$.
   - (2.3) Montrer que $L_n(x) = \sum_{p=0}^N c_px^p + o(x^N)$, où $c_p = \frac{1}{p!}\sum_{k=0}^p (-1)^k\binom{n + k}{k}\binom pk$ pour tout $p \in [\![0, N]\!]$.
   - (2.4) En déduire que pour tout $p \in \mathbb{N}$ : $\sum_{k=0}^p (-1)^k\binom{n + k}{k}\binom pk$ vaut $(-1)^p\binom np$ si $0 \leqslant p \leqslant n$, et $0$ si $p > n$.

> [!tip]- Indication
> 2.2. $h_n$ est de classe $\mathcal{C}^\infty$ : exercice précédent. 2.3. Multiplie par le DL de $e^x$. 2.4. Unicité du DL.

> [!success]- Corrigé
> 1. Par Leibniz, en mettant $p$ dérivations sur $e^{-x}$ et $n - p$ sur $x^n$ (et comme $\binom{n}{n-p} = \binom np$) : $(x^ne^{-x})^{(n)} = \sum_{p=0}^n\binom np(x^n)^{(n-p)}(e^{-x})^{(p)}$. Or $(x^n)^{(n-p)} = \frac{n!}{p!}x^p$ et $(e^{-x})^{(p)} = (-1)^pe^{-x}$, d'où $h_n^{(n)}(x) = \sum_{p=0}^n\binom np\frac{n!}{p!}(-1)^px^pe^{-x}$. En multipliant par $\frac{e^x}{n!}$, on obtient la formule ; le coefficient de $x^n$ est $\frac{(-1)^n}{n!} \neq 0$.
> 2. Les quatre sous-questions :
>    1. $h_n(x) = x^n\sum_{j=0}^N\frac{(-1)^jx^j}{j!} + o(x^{n+N}) = \sum_{j=0}^N\frac{(-1)^j}{j!}x^{n+j} + o(x^{n+N})$.
>    2. $h_n$ est $\mathcal{C}^\infty$ : par l'exercice précédent, on dérive $n$ fois le DL, avec $(x^{n+j})^{(n)} = \frac{(n + j)!}{j!}x^j$ :
> $$h_n^{(n)}(x) = \sum_{j=0}^N\frac{(-1)^j(n + j)!}{(j!)^2}x^j + o(x^N).$$
>    3. On multiplie par $\frac{e^x}{n!} = \frac{1}{n!}\sum_i\frac{x^i}{i!} + o(x^N)$ et on regroupe les termes en $x^p$ ($j = k$, $i = p - k$) :
> $$c_p = \sum_{k=0}^p\frac{(-1)^k(n + k)!}{n!\,(k!)^2(p - k)!} = \sum_{k=0}^p(-1)^k\binom{n + k}{k}\frac{1}{k!\,(p - k)!} = \frac{1}{p!}\sum_{k=0}^p(-1)^k\binom{n + k}{k}\binom pk.$$
>    4. Par 1, $L_n$ est un polynôme de degré $n$ : son DL à l'ordre $N \geqslant n$ en $0$ est $L_n$ lui-même. Par unicité du DL, $c_p$ est le coefficient de $x^p$ dans $L_n$ : $c_p = \frac{(-1)^p}{p!}\binom np$ si $p \leqslant n$, et $c_p = 0$ si $n < p \leqslant N$. On multiplie par $p!$ ; comme $N \geqslant n$ est arbitraire, cela vaut pour tout $p$.

> [!warning]- À surveiller
> - L'unicité du DL sert ici d'outil de **calcul combinatoire** : deux façons de développer la même fonction donnent une identité entre coefficients. Contrôle : pour $n = 1$, $p = 2$, $1 - 2 \cdot 2 + 3 = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
