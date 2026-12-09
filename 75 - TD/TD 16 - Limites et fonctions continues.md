---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 3"
---

# TD 16 — Limites et fonctions continues

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 17, TD 18, TD 22.

**Cours** : [[15 - Notes de cours/11 - Fonctions d'une variable réelle/01 - Continuité et théorème des valeurs intermédiaires|Continuité et théorème des valeurs intermédiaires]] · livre Exo7 Analyse, chapitre 3.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Limite en un point** : soit $f$ définie sur un intervalle $I$ et $x_0$ un point de $I$ ou une extrémité de $I$. On a $\lim_{x_0} f = \ell$ si pour tout $\varepsilon > 0$, il existe $\delta > 0$ tel que pour tout $x \in I$, $|x - x_0| < \delta \Rightarrow |f(x) - \ell| < \varepsilon$. En $+\infty$ : pour tout $\varepsilon > 0$, il existe $A$ tel que $x > A \Rightarrow |f(x) - \ell| < \varepsilon$.
> - La limite est **unique** ; une fonction qui a une limite finie en $x_0$ est **bornée au voisinage** de $x_0$.
> - Opérations, passage à la limite dans les inégalités larges et **gendarmes**, comme pour les suites ; **composition** : si $f \to \ell$ en $x_0$ et $g \to m$ en $\ell$, alors $g \circ f \to m$ en $x_0$.
> - **Caractérisation séquentielle** : $\lim_{x_0} f = \ell$ si et seulement si, pour toute suite $(u_n)$ de $I$ qui tend vers $x_0$, $f(u_n) \to \ell$. Deux suites $u_n, v_n \to x_0$ avec $\lim f(u_n) \neq \lim f(v_n)$ prouvent que $f$ n'a pas de limite en $x_0$.
>
> **Continuité** : $f$ est continue en $x_0 \in I$ si $\lim_{x_0} f = f(x_0)$ ; continue sur $I$ si elle l'est en tout point de $I$. Les sommes, produits, quotients (dénominateur non nul) et composées de fonctions continues sont continues. Si $f$ est définie sur $I \setminus \{x_0\}$ et a une limite finie $\ell$ en $x_0$, on la **prolonge par continuité** en posant $f(x_0) = \ell$.
>
> **Théorèmes sur un intervalle** (pour $f$ continue) :
> - **Valeurs intermédiaires** : si $a < b$ sont dans $I$, $f$ prend toute valeur comprise entre $f(a)$ et $f(b)$. Forme équivalente : **l'image d'un intervalle est un intervalle**.
> - **Bornes** : une fonction continue sur un **segment** $[a, b]$ est bornée et atteint ses bornes ; $f([a, b])$ est un segment $[m, M]$.
> - **Bijection** : si $f$ est continue et **strictement monotone** sur $I$, elle réalise une bijection de $I$ sur l'intervalle $J = f(I)$, et $f^{-1}$ est continue et strictement monotone sur $J$, de même sens que $f$.
>
> **Limites usuelles de terminale** (admises : $\ln$ et $\exp$ sont au chapitre 4 du livre, la dérivée au chapitre 5) : $\frac{\sin x}{x} \to 1$, $\frac{e^x - 1}{x} \to 1$ et $\frac{\ln(1 + x)}{x} \to 1$ en $0$ ; croissances comparées $\frac{e^x}{x^n} \to +\infty$ et $\frac{\ln x}{x} \to 0$ en $+\infty$, $x\ln x \to 0$ en $0^+$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 3 d'Exo7 Analyse, avec des corrigés rédigés pour toi. Quelques-uns utilisent $\ln$, $\exp$ ou $\sin$ avec leurs propriétés de terminale.*

**§ 1 — Notions de fonction**

### Exercice 1 ★
*Exo7 Analyse, chapitre 3, mini-exercices du § 1, n° 1, 2 et 3.*

1. Soit $f(x) = \frac1x$. La fonction $f$ est-elle monotone sur $]-\infty, 0[$ ? Sur $]0, +\infty[$ ? Sur la réunion des deux ?
2. Que peut-on dire de la parité de la somme, du produit et de la composée de deux fonctions paires ? De deux fonctions impaires ? D'une fonction paire et d'une fonction impaire ?
3. On note $\{x\} = x - E(x)$ la partie fractionnaire de $x$. Tracer le graphe de $x \mapsto \{x\}$ et montrer que cette fonction est périodique.

> [!success]- Corrigé
> 1. Pour $0 < x < y$ : $\frac1x - \frac1y = \frac{y - x}{xy} > 0$, donc $f$ est strictement décroissante sur $]0, +\infty[$ ; même calcul sur $]-\infty, 0[$ (où $xy > 0$ aussi). Sur la réunion, $f$ n'est **pas monotone** : $-1 < 1$ et $f(-1) = -1 < f(1) = 1$, donc $f$ n'est pas décroissante ; $1 < 2$ et $f(1) > f(2)$, donc elle n'est pas croissante.
> 2. Pour $f, g$ définies sur $\mathbb{R}$ :
>    - $f, g$ paires : $f + g$ et $fg$ sont paires, et $g \circ f$ aussi ($g(f(-x)) = g(f(x))$).
>    - $f, g$ impaires : $f + g$ est impaire, $fg$ est **paire** ($f(-x)g(-x) = (-f(x))(-g(x))$), et $g \circ f$ est impaire ($g(f(-x)) = g(-f(x)) = -g(f(x))$).
>    - $f$ paire, $g$ impaire : $fg$ est impaire ; $g \circ f$ et $f \circ g$ sont paires ($f(g(-x)) = f(-g(x)) = f(g(x))$). La somme n'a en général pas de parité : $x^2 + x$ n'est ni paire ni impaire.
> 3. Sur $[n, n + 1[$ ($n \in \mathbb{Z}$), $E(x) = n$ et $\{x\} = x - n$ : le graphe est une suite de segments de pente $1$, allant de $(n, 0)$ (inclus) à $(n + 1, 1)$ (exclu). Comme $E(x + 1) = E(x) + 1$, on a $\{x + 1\} = \{x\}$ : la fonction est **$1$-périodique**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 3, mini-exercices du § 1, n° 4 et 5.*

1. Soit $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = \frac{x}{1 + x^2}$. Montrer que $|f|$ est majorée par $\frac12$, étudier les variations de $f$ **sans utiliser de dérivée** et tracer son graphe.
2. Soit $g(x) = \sin\big(\pi f(x)\big)$. Déduire de l'étude de $f$ les variations et la parité de $g$. Est-elle périodique ?

> [!tip]- Indication
> 1. Factorise $f(x) - f(y)$ : le signe de $1 - xy$ apparaît.

> [!success]- Corrigé
> 1. $1 + x^2 - 2|x| = (1 - |x|)^2 \geqslant 0$, donc $|f(x)| = \frac{|x|}{1 + x^2} \leqslant \frac12$, avec égalité en $x = \pm 1$. Pour les variations, on calcule :
> $$f(x) - f(y) = \frac{x(1 + y^2) - y(1 + x^2)}{(1 + x^2)(1 + y^2)} = \frac{(x - y)(1 - xy)}{(1 + x^2)(1 + y^2)}.$$
>    - Si $-1 \leqslant x < y \leqslant 1$, alors $xy < 1$ et $f(x) < f(y)$ : $f$ est strictement croissante sur $[-1, 1]$.
>    - Si $1 \leqslant x < y$, alors $xy > 1$ et $f(x) > f(y)$ : $f$ est strictement décroissante sur $[1, +\infty[$, et de même sur $]-\infty, -1]$.
>    - $f$ est impaire, $f(\pm 1) = \pm\frac12$, et $f(x) \to 0$ en $\pm\infty$. Le graphe descend de $0$ (en $-\infty$) à $-\frac12$ sur $]-\infty, -1]$, monte de $-\frac12$ à $\frac12$ sur $[-1, 1]$, puis redescend vers $0$.
> 2. $\pi f(x) \in \big[-\frac\pi2, \frac\pi2\big]$, intervalle sur lequel $\sin$ est strictement croissante : **$g$ a les mêmes variations que $f$**, avec $g(\pm 1) = \pm 1$. $g$ est impaire (composée de $f$ impaire et de $\sin$ impaire). Elle n'est **pas périodique** : si $g$ était $T$-périodique ($T > 0$), on aurait $g(1 + nT) = g(1) = 1$ pour tout $n$, alors que $g(x) \to \sin 0 = 0$ en $+\infty$.

> [!warning]- À surveiller
> - « Sans dérivée » : on compare $f(x)$ et $f(y)$ directement. C'est la définition même de la monotonie, et la factorisation par $x - y$ est le réflexe à avoir.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Limites**

### Exercice 3 ★
*Exo7 Analyse, chapitre 3, mini-exercices du § 2, n° 1, 2 et 5.*

1. Déterminer, si elle existe, la limite de $\frac{2x^2 - x - 2}{3x^2 + 2x + 2}$ en $0$. Et en $+\infty$ ?
2. Déterminer, si elle existe, la limite de $\sin\big(\frac1x\big)$ en $+\infty$. Et celle de $\frac{\cos x}{\sqrt x}$ ?
3. Déterminer, si elles existent, $\lim_{x \to 0} \frac{\sqrt{1 + x} - \sqrt{1 + x^2}}{x}$ et $\lim_{x \to 2} \frac{x^2 - 4}{x^2 - 3x + 2}$.

> [!tip]- Indication
> 3. Pour la première, multiplie par la quantité conjuguée ; pour la seconde, factorise par $x - 2$.

> [!success]- Corrigé
> 1. En $0$, le dénominateur tend vers $2 \neq 0$ : la limite vaut $\frac{-2}{2} = -1$. En $+\infty$, on factorise par $x^2$ : $\frac{2 - \frac1x - \frac2{x^2}}{3 + \frac2x + \frac2{x^2}} \to \frac23$.
> 2. $\frac1x \to 0$ en $+\infty$ et $\sin$ est continue en $0$, donc $\sin\big(\frac1x\big) \to \sin 0 = 0$ (composition). Pour l'autre : $\Big|\frac{\cos x}{\sqrt x}\Big| \leqslant \frac1{\sqrt x} \to 0$, donc $\frac{\cos x}{\sqrt x} \to 0$ (gendarmes).
> 3. Avec la quantité conjuguée :
> $$\frac{\sqrt{1 + x} - \sqrt{1 + x^2}}{x} = \frac{(1 + x) - (1 + x^2)}{x\big(\sqrt{1 + x} + \sqrt{1 + x^2}\big)} = \frac{1 - x}{\sqrt{1 + x} + \sqrt{1 + x^2}} \xrightarrow[x \to 0]{} \frac12.$$
>    Ensuite $x^2 - 4 = (x - 2)(x + 2)$ et $x^2 - 3x + 2 = (x - 2)(x - 1)$, donc pour $x \neq 2$, le quotient vaut $\frac{x + 2}{x - 1} \to 4$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7 Analyse, chapitre 3, mini-exercices du § 2, n° 3 et 4.*

1. En utilisant la définition de la limite (avec des $\varepsilon$), montrer que $\lim_{x \to 2} (3x + 1) = 7$.
2. Montrer que si $f$ admet une limite finie en $x_0$, alors il existe $\delta > 0$ tel que $f$ soit bornée sur $]x_0 - \delta, x_0 + \delta[$.

> [!success]- Corrigé
> 1. $|(3x + 1) - 7| = 3|x - 2|$. Soit $\varepsilon > 0$ et $\delta = \frac\varepsilon3$ : si $|x - 2| < \delta$, alors $|(3x + 1) - 7| < 3\delta = \varepsilon$.
> 2. Soit $\ell$ la limite. Avec $\varepsilon = 1$, il existe $\delta > 0$ tel que pour $x$ dans le domaine de $f$, $|x - x_0| < \delta \Rightarrow |f(x) - \ell| < 1$. Alors sur $]x_0 - \delta, x_0 + \delta[$ : $|f(x)| \leqslant |f(x) - \ell| + |\ell| < 1 + |\ell|$.

> [!warning]- À surveiller
> - Au 1, le $\delta$ dépend de $\varepsilon$ : on écrit d'abord « soit $\varepsilon > 0$ », puis on **choisit** $\delta$. C'est l'ordre des quantificateurs.
> - Le 2 est l'analogue de « toute suite convergente est bornée » (TD 15), mais seulement **près de** $x_0$ : $\frac1x$ a une limite en $1$ et n'est pas bornée sur $]0, 2[$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Continuité en un point**

### Exercice 5 ★
*Exo7 Analyse, chapitre 3, mini-exercices du § 3, n° 1, 2 et 5.*

1. Déterminer le domaine de définition et de continuité de $f(x) = \frac1{\sin x}$, $g(x) = \frac1{\sqrt{x + \frac12}}$ et $h(x) = \ln(x^2 + x - 1)$.
2. Trouver les couples $(a, b) \in \mathbb{R}^2$ tels que la fonction $f$ définie par $f(x) = ax + b$ si $x < 0$ et $f(x) = e^x$ si $x \geqslant 0$ soit continue sur $\mathbb{R}$. Et si on avait $f(x) = \frac{a}{x - 1} + b$ pour $x < 0$ ?
3. La fonction définie par $f(x) = \frac{x^3 + 8}{|x + 2|}$ admet-elle un prolongement par continuité en $-2$ ?

> [!success]- Corrigé
> 1. $f$ est définie et continue sur $\mathbb{R} \setminus \pi\mathbb{Z}$ (là où $\sin x \neq 0$). $g$ est définie et continue sur $\big]-\frac12, +\infty\big[$. Pour $h$ : $x^2 + x - 1 > 0$ hors de l'intervalle des racines $\frac{-1 \pm \sqrt5}{2}$, donc $h$ est définie et continue sur $\Big]-\infty, \frac{-1 - \sqrt5}{2}\Big[ \, \cup \, \Big]\frac{-1 + \sqrt5}{2}, +\infty\Big[$. Dans les trois cas, c'est une composée de fonctions continues.
> 2. Sur $]-\infty, 0[$ et sur $]0, +\infty[$, $f$ est continue. En $0$ : $f(0) = 1$, $\lim_{0^+} f = 1$ et $\lim_{0^-} f = b$. Donc $f$ est continue sur $\mathbb{R}$ si et seulement si **$b = 1$**, $a$ quelconque. Dans le second cas, $\lim_{0^-} f = -a + b$ : il faut **$b = a + 1$**.
> 3. $x^3 + 8 = (x + 2)(x^2 - 2x + 4)$. Pour $x > -2$, $f(x) = x^2 - 2x + 4 \to 12$ ; pour $x < -2$, $f(x) = -(x^2 - 2x + 4) \to -12$. Les limites à droite et à gauche diffèrent : **pas de prolongement par continuité**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7 Analyse, chapitre 3, mini-exercices du § 3, n° 3, 4 et 6.*

1. Soit $f$ une fonction continue telle que $f(x_0) = 1$. Montrer qu'il existe $\delta > 0$ tel que pour tout $x \in \, ]x_0 - \delta, x_0 + \delta[$, $f(x) > \frac12$.
2. Étudier la continuité de $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = \sin(x)\cos\big(\frac1x\big)$ si $x \neq 0$ et $f(0) = 0$. Et celle de $g(x) = xE(x)$ ?
3. Soit la suite définie par $u_0 > 0$ et $u_{n+1} = \sqrt{u_n}$. Montrer que $(u_n)$ admet une limite $\ell \in \mathbb{R}$, puis calculer $\ell$ à l'aide de la fonction $x \mapsto \sqrt x$.

> [!tip]- Indication
> 2. Pour $g$, calcule les limites à gauche et à droite en un entier $n$.

> [!success]- Corrigé
> 1. Définition de la continuité en $x_0$ avec $\varepsilon = \frac12$ : il existe $\delta > 0$ tel que $|x - x_0| < \delta \Rightarrow |f(x) - 1| < \frac12$, donc $f(x) > 1 - \frac12 = \frac12$.
> 2. $f$ est continue sur $\mathbb{R}^*$ (produit et composée). En $0$ : $|f(x)| \leqslant |\sin x| \leqslant |x|$, donc $f(x) \to 0 = f(0)$ : **$f$ est continue sur $\mathbb{R}$**.
>    - $g$ est continue sur chaque $]n, n + 1[$, où elle vaut $nx$. En $n \in \mathbb{Z}$ : $g(n) = n^2$, $\lim_{n^+} g = n \cdot n = n^2$ et $\lim_{n^-} g = n(n - 1)$. Elles sont égales si et seulement si $n = 0$.
>    - Conclusion : $g$ est continue sur $(\mathbb{R} \setminus \mathbb{Z}) \cup \{0\}$.
> 3. Une récurrence montre que $u_n > 0$. Si $u_0 \geqslant 1$ : $u_n \geqslant 1$ pour tout $n$, et $u_{n+1} = \sqrt{u_n} \leqslant u_n$, donc $(u_n)$ décroît et est minorée par $1$. Si $u_0 \leqslant 1$ : $u_n \leqslant 1$, et $(u_n)$ croît, majorée par $1$. Dans les deux cas, elle converge vers un $\ell \geqslant \min(u_0, 1) > 0$. Comme $\sqrt{\phantom{x}}$ est continue en $\ell$, on passe à la limite dans $u_{n+1} = \sqrt{u_n}$ : $\ell = \sqrt\ell$, donc $\ell \in \{0, 1\}$, et $\ell > 0$ donne **$\ell = 1$**.

> [!warning]- À surveiller
> - Au 1, c'est la **conservation du signe** : une fonction continue non nulle en $x_0$ garde le signe de $f(x_0)$ près de $x_0$. On s'en sert sans arrêt.
> - Au 3, l'équation $\ell = \sqrt\ell$ laisse deux candidats : c'est la minoration $\ell \geqslant \min(u_0, 1) > 0$ qui élimine $0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Continuité sur un intervalle**

### Exercice 7 ★
*Exo7 Analyse, chapitre 3, mini-exercices du § 4, n° 1 et 2.*

1. Soient $P(x) = x^5 - 3x - 2$ et $f(x) = x2^x - 1$, définies sur $\mathbb{R}$. Montrer que l'équation $P(x) = 0$ a au moins une racine dans $[1, 2]$, que l'équation $f(x) = 0$ a au moins une racine dans $[0, 1]$, et que l'équation $P(x) = f(x)$ a au moins une racine dans $]0, 2[$.
2. Montrer qu'il existe $x > 0$ tel que $2^x + 3^x = 7^x$.

> [!tip]- Indication
> 2. Divise par $7^x$ pour faire apparaître une fonction simple.

> [!success]- Corrigé
> 1. $P$ est continue, $P(1) = -4 < 0$ et $P(2) = 24 > 0$ : par le théorème des valeurs intermédiaires (TVI), $P$ s'annule sur $[1, 2]$. $f$ est continue, $f(0) = -1 < 0$ et $f(1) = 1 > 0$ : $f$ s'annule sur $[0, 1]$. Enfin, $P - f$ est continue, $(P - f)(0) = -2 + 1 = -1 < 0$ et $(P - f)(2) = 24 - 7 = 17 > 0$ : elle s'annule en un point de $]0, 2[$ (pas en $0$ ni en $2$, où elle ne vaut pas $0$).
> 2. L'équation équivaut à $h(x) = 0$, avec $h(x) = \big(\frac27\big)^x + \big(\frac37\big)^x - 1$, continue. $h(0) = 1 > 0$ et $h(1) = \frac57 - 1 = -\frac27 < 0$ : le TVI donne $x \in \, ]0, 1[$ tel que $h(x) = 0$. (Il est même unique : $h$ est strictement décroissante, comme somme de deux fonctions $x \mapsto a^x$ avec $0 < a < 1$.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7 Analyse, chapitre 3, mini-exercices du § 4, n° 3, 4 et 5.*

1. Donner une fonction continue $f : \mathbb{R} \to \mathbb{R}$ telle que $f(\mathbb{R}) = [0, 1]$. Puis $f(\mathbb{R}) = \, ]0, 1[$ ; $f(\mathbb{R}) = [0, 1[$ ; $f(\mathbb{R}) = \, ]-\infty, 1]$ ; $f(\mathbb{R}) = \, ]-\infty, 1[$.
2. Soient $f, g : [0, 1] \to \mathbb{R}$ deux fonctions continues. Parmi $f + g$, $f \times g$ et $f / g$, lesquelles sont à coup sûr bornées ?
3. Soient $f$ et $g$ deux fonctions continues sur $[0, 1]$ telles que $f(x) < g(x)$ pour tout $x \in [0, 1]$. Montrer qu'il existe $m > 0$ tel que $f(x) + m < g(x)$ pour tout $x \in [0, 1]$. Ce résultat est-il vrai si on remplace $[0, 1]$ par $\mathbb{R}$ ?

> [!tip]- Indication
> 3. Applique le théorème des bornes à $g - f$.

> [!success]- Corrigé
> 1. Exemples (tous continus) :
>    - $[0, 1]$ : $\sin^2 x$ ;
>    - $]0, 1[$ : $\frac12\Big(1 + \frac{x}{1 + |x|}\Big)$, car $x \mapsto \frac{x}{1 + |x|}$ est une bijection strictement croissante de $\mathbb{R}$ sur $]-1, 1[$ ;
>    - $[0, 1[$ : $\frac{x^2}{1 + x^2}$ ;
>    - $]-\infty, 1]$ : $1 - x^2$ ;
>    - $]-\infty, 1[$ : $1 - e^x$.
> 2. $f + g$ et $fg$ sont continues sur le segment $[0, 1]$, donc **bornées**. $f / g$ n'est même pas définie si $g$ s'annule ; si $g$ ne s'annule pas, elle est continue sur $[0, 1]$, donc bornée. (Sur $]0, 1]$, $\frac1x$ n'est pas bornée : le segment est essentiel.)
> 3. $h = g - f$ est continue et strictement positive sur $[0, 1]$. Elle atteint son minimum en un point $x_1$ : $h \geqslant h(x_1) > 0$. Avec $m = \frac{h(x_1)}{2}$ : $g(x) - f(x) \geqslant 2m > m$. Sur $\mathbb{R}$, c'est **faux** : $f = 0$ et $g(x) = \frac1{1 + x^2}$ vérifient $f < g$, mais $g(x) - f(x) \to 0$, donc aucun $m > 0$ ne convient.

> [!warning]- À surveiller
> - Au 3, c'est le fait que le minimum soit **atteint** qui donne $\min h > 0$. Un infimum de valeurs strictement positives peut valoir $0$ : c'est exactement ce qui se passe sur $\mathbb{R}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Fonctions monotones et bijections**

### Exercice 9 ★★
*Exo7 Analyse, chapitre 3, mini-exercices du § 5, n° 1, 2, 3 et 5.*

1. Montrer que chacune des hypothèses « continue » et « strictement monotone » est nécessaire dans l'énoncé du théorème de la bijection.
2. Soit $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = x^3 + x$. Montrer que $f$ est bijective ; tracer le graphe de $f$ et de $f^{-1}$.
3. Soit $n \geqslant 1$. Montrer que $f(x) = 1 + x + x^2 + \cdots + x^n$ définit une bijection de l'intervalle $[0, 1]$ vers un intervalle à préciser.
4. Pour $y \in \mathbb{R}$, on considère l'équation $x + e^x = y$. Montrer qu'elle a une unique solution $x$. Comment varie $y$ en fonction de $x$ ? Comment varie $x$ en fonction de $y$ ?

> [!success]- Corrigé
> 1. Sans continuité : $f$ définie sur $[0, 2]$ par $f(x) = x$ sur $[0, 1[$ et $f(x) = x + 1$ sur $[1, 2]$ est strictement croissante, mais $f([0, 2]) = [0, 1[ \, \cup \, [2, 3]$ n'est pas un intervalle. Sans stricte monotonie : $x \mapsto x^2$ est continue sur $[-1, 1]$ mais pas injective ($f(-1) = f(1)$).
> 2. $f$ est continue et strictement croissante (somme de deux fonctions strictement croissantes), avec $f(x) \to \pm\infty$ en $\pm\infty$. Par le théorème de la bijection, $f$ est une bijection de $\mathbb{R}$ sur $f(\mathbb{R}) = \mathbb{R}$. Le graphe de $f^{-1}$ est le symétrique de celui de $f$ par rapport à la droite $y = x$.
> 3. Chaque $x \mapsto x^k$ est strictement croissante sur $[0, 1]$ ($k \geqslant 1$), donc $f$ aussi ; elle est continue. C'est une bijection de $[0, 1]$ sur $[f(0), f(1)] = [1, n + 1]$.
> 4. $\varphi(x) = x + e^x$ est continue et strictement croissante, avec $\varphi(x) \to -\infty$ en $-\infty$ et $\to +\infty$ en $+\infty$ : c'est une bijection de $\mathbb{R}$ sur $\mathbb{R}$, donc l'équation $\varphi(x) = y$ a une unique solution $x = \varphi^{-1}(y)$. $y = \varphi(x)$ est une fonction croissante de $x$, et $x = \varphi^{-1}(y)$ est une fonction croissante (et continue) de $y$ : $\varphi^{-1}$ a le même sens de variation que $\varphi$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7 Analyse, chapitre 3, mini-exercices du § 5, n° 4.*

1. Existe-t-il une fonction continue $f : [0, 1[ \, \to \, ]0, 1[$ qui soit bijective ?
2. Une fonction continue $f : [0, 1[ \, \to \, ]0, 1[$ qui soit injective ?
3. Une fonction continue $f : \, ]0, 1[ \, \to [0, 1]$ qui soit surjective ?

> [!tip]- Indication
> 1. Une fonction continue et injective sur un intervalle est strictement monotone (lemme du § 5 du livre). Que devient le point $0$ ?

> [!success]- Corrigé
> 1. **Non.** Une telle $f$ serait continue et injective, donc strictement monotone, disons croissante. Alors $f(0) \leqslant f(x)$ pour tout $x$ : $f(0)$ serait le minimum de $f([0, 1[) = \, ]0, 1[$, qui n'en a pas. Même raisonnement si $f$ est décroissante, avec le maximum.
> 2. **Oui** : $f(x) = \frac{x + 1}{2}$ est continue, injective, et $f([0, 1[) = \big[\frac12, 1\big[ \subset \, ]0, 1[$.
> 3. **Oui** : $f(x) = \sin^2(2\pi x)$. Elle est continue, à valeurs dans $[0, 1]$, avec $f\big(\frac12\big) = 0$ et $f\big(\frac14\big) = 1$ ; par le TVI, elle prend toutes les valeurs de $[0, 1]$.

> [!warning]- À surveiller
> - Le 3 montre que l'image d'un intervalle **ouvert** par une fonction continue peut être un segment : seul le théorème « segment $\to$ segment » est vrai, pas « ouvert $\to$ ouvert ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*Les fiches Exo7 « Limites de fonctions » (fic00011) et « Fonctions continues » (fic00012). Sont laissés de côté : les limites 3 c) et 3 e) de fic00011, déjà faites en partie 1 ; la dernière limite de son exercice 4, qui demande une étude fine selon $\alpha$ ; douze des vingt limites de son exercice 7, du même type que les huit retenues ; l'exercice 8 de fic00012 (domaines de définition), du type de la partie 1. Les limites usuelles des rappels sont admises.*

**§ A — Limites**

### Exercice 11 ★★
*Exo7, fiche « Limites de fonctions », exercice 1.*

1. Montrer que toute fonction périodique et non constante n'admet pas de limite en $+\infty$.
2. Montrer que toute fonction croissante et majorée admet une limite finie en $+\infty$.

> [!tip]- Indication
> 1. Caractérisation séquentielle : deux suites qui tendent vers $+\infty$ et sur lesquelles $f$ est constante. 2. Le candidat est $\sup f$, comme pour les suites croissantes majorées.

> [!success]- Corrigé
> 1. Soit $f$ $T$-périodique ($T > 0$) et non constante : il existe $a, b$ avec $f(a) \neq f(b)$. Les suites $u_n = a + nT$ et $v_n = b + nT$ tendent vers $+\infty$, et $f(u_n) = f(a)$, $f(v_n) = f(b)$ pour tout $n$. Si $f$ avait une limite $\ell$ (finie ou non) en $+\infty$, on aurait $f(a) = \ell = f(b)$ par caractérisation séquentielle : contradiction.
> 2. Soit $f$ croissante et majorée sur un intervalle $[c, +\infty[$. L'ensemble de ses valeurs est non vide et majoré : il a une borne supérieure $\ell$. Soit $\varepsilon > 0$. Comme $\ell - \varepsilon$ ne majore pas $f$, il existe $A$ avec $f(A) > \ell - \varepsilon$. Pour $x \geqslant A$ : $\ell - \varepsilon < f(A) \leqslant f(x) \leqslant \ell$, donc $|f(x) - \ell| < \varepsilon$. Ainsi $f(x) \to \ell$ en $+\infty$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Limites de fonctions », exercice 2.*

1. Démontrer que $\lim_{x \to 0} \frac{\sqrt{1 + x} - \sqrt{1 - x}}{x} = 1$.
2. Soient $m, n$ des entiers strictement positifs. Étudier $\lim_{x \to 0} \frac{\sqrt{1 + x^m} - \sqrt{1 - x^m}}{x^n}$.
3. Démontrer que $\lim_{x \to 0} \frac1x\big(\sqrt{1 + x + x^2} - 1\big) = \frac12$.

> [!tip]- Indication
> Quantité conjuguée dans les trois cas.

> [!success]- Corrigé
> 1. $\frac{\sqrt{1 + x} - \sqrt{1 - x}}{x} = \frac{(1 + x) - (1 - x)}{x\big(\sqrt{1 + x} + \sqrt{1 - x}\big)} = \frac{2}{\sqrt{1 + x} + \sqrt{1 - x}} \to \frac22 = 1$.
> 2. De même : 
> $$\frac{\sqrt{1 + x^m} - \sqrt{1 - x^m}}{x^n} = x^{m - n} \cdot \frac{2}{\sqrt{1 + x^m} + \sqrt{1 - x^m}},$$
>    et le second facteur tend vers $1$. Donc :
>    - si $m > n$, la limite vaut $0$ ; si $m = n$, elle vaut $1$ ;
>    - si $m < n$ et $n - m$ est pair, $x^{m - n} = \frac1{x^{n - m}} \to +\infty$ ;
>    - si $m < n$ et $n - m$ est impair, la limite vaut $+\infty$ à droite et $-\infty$ à gauche : pas de limite en $0$.
> 3. $\frac{\sqrt{1 + x + x^2} - 1}{x} = \frac{x + x^2}{x\big(\sqrt{1 + x + x^2} + 1\big)} = \frac{1 + x}{\sqrt{1 + x + x^2} + 1} \to \frac12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★
*Exo7, fiche « Limites de fonctions », exercice 3 (sauf c et e).*

Calculer, lorsqu'elles existent, les limites suivantes.

a) $\lim_{x \to 0} \frac{x^2 + 2|x|}{x}$ ; b) $\lim_{x \to -\infty} \frac{x^2 + 2|x|}{x}$ ; d) $\lim_{x \to \pi} \frac{\sin^2 x}{1 + \cos x}$ ;

f) $\lim_{x \to +\infty} \big(\sqrt{x + 5} - \sqrt{x - 3}\big)$ ; g) $\lim_{x \to 0} \frac{\sqrt[3]{1 + x^2} - 1}{x^2}$ ; h) $\lim_{x \to 1} \frac{x - 1}{x^n - 1}$ ($n \geqslant 1$).

> [!tip]- Indication
>
> g) Pose $a = \sqrt[3]{1 + x^2}$ et factorise $a^3 - 1$. h) Factorise $x^n - 1$ par $x - 1$.

> [!success]- Corrigé
> a) Pour $x > 0$, le quotient vaut $x + 2 \to 2$ ; pour $x < 0$, il vaut $x - 2 \to -2$. Limites à droite et à gauche différentes : **pas de limite** en $0$.
>
> b) Pour $x < 0$, le quotient vaut $x - 2 \to -\infty$.
>
> d) $\sin^2 x = 1 - \cos^2 x = (1 - \cos x)(1 + \cos x)$, donc pour $x$ proche de $\pi$ ($x \neq \pi$), le quotient vaut $1 - \cos x \to 2$.
>
> f) Quantité conjuguée : $\sqrt{x + 5} - \sqrt{x - 3} = \frac{8}{\sqrt{x + 5} + \sqrt{x - 3}} \to 0$.
>
> g) Avec $a = \sqrt[3]{1 + x^2}$ : $x^2 = a^3 - 1 = (a - 1)(a^2 + a + 1)$, donc le quotient vaut $\frac{1}{a^2 + a + 1}$. Comme $a \to 1$, la limite vaut $\frac13$.
>
> h) $x^n - 1 = (x - 1)(1 + x + \cdots + x^{n-1})$, donc le quotient vaut $\frac{1}{1 + x + \cdots + x^{n-1}} \to \frac1n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Limites de fonctions », exercice 4 (sauf la dernière limite).*

Calculer, lorsqu'elles existent, les limites suivantes ($n \geqslant 1$ est un entier).
1. $\lim_{x \to \alpha} \frac{x^{n+1} - \alpha^{n+1}}{x^n - \alpha^n}$ ($\alpha \in \mathbb{R}$) ;
2. $\lim_{x \to 0} \frac{\tan x - \sin x}{\sin x(\cos 2x - \cos x)}$ ;
3. $\lim_{x \to +\infty} \sqrt{x + \sqrt{x + \sqrt x}} - \sqrt x$ ;
4. $\lim_{x \to \alpha^+} \frac{\sqrt x - \sqrt\alpha - \sqrt{x - \alpha}}{\sqrt{x^2 - \alpha^2}}$ ($\alpha > 0$) ;
5. $\lim_{x \to 0} xE\big(\frac1x\big)$ ;
6. $\lim_{x \to 2} \frac{e^x - e^2}{x^2 + x - 6}$.

> [!tip]- Indication
> 2. Écris $\cos 2x = 2\cos^2 x - 1$ et factorise $\cos 2x - \cos x$ par $\cos x - 1$. 4. Sépare la fraction en deux. 5. Encadre $E\big(\frac1x\big)$, en faisant attention au signe de $x$.

> [!success]- Corrigé
> 1. Pour $\alpha \neq 0$ : $x^k - \alpha^k = (x - \alpha)(x^{k-1} + x^{k-2}\alpha + \cdots + \alpha^{k-1})$, et la parenthèse tend vers $k\alpha^{k-1}$. La limite vaut $\frac{(n + 1)\alpha^n}{n\alpha^{n-1}} = \frac{(n + 1)\alpha}{n}$. Pour $\alpha = 0$, le quotient vaut $x \to 0$ : la formule reste vraie.
> 2. $\tan x - \sin x = \frac{\sin x(1 - \cos x)}{\cos x}$ et $\cos 2x - \cos x = 2\cos^2 x - \cos x - 1 = (\cos x - 1)(2\cos x + 1)$. Pour $x$ proche de $0$, $x \neq 0$ :
> $$\frac{\tan x - \sin x}{\sin x(\cos 2x - \cos x)} = \frac{1 - \cos x}{\cos x \, (\cos x - 1)(2\cos x + 1)} = \frac{-1}{\cos x \, (2\cos x + 1)} \to -\frac13.$$
> 3. Quantité conjuguée, puis division par $\sqrt x$ :
> $$\sqrt{x + \sqrt{x + \sqrt x}} - \sqrt x = \frac{\sqrt{x + \sqrt x}}{\sqrt{x + \sqrt{x + \sqrt x}} + \sqrt x} = \frac{\sqrt{1 + \frac{1}{\sqrt x}}}{\sqrt{1 + \frac{\sqrt{x + \sqrt x}}{x}} + 1}.$$
>    Comme $\frac{\sqrt{x + \sqrt x}}{x} = \sqrt{\frac1x + \frac{1}{x\sqrt x}} \to 0$, la limite vaut $\frac12$.
> 4. Le quotient vaut $\frac{\sqrt x - \sqrt\alpha}{\sqrt{x^2 - \alpha^2}} - \frac{1}{\sqrt{x + \alpha}}$. Le second terme tend vers $\frac{1}{\sqrt{2\alpha}}$. Le premier vaut
> $$\frac{x - \alpha}{(\sqrt x + \sqrt\alpha)\sqrt{x - \alpha}\sqrt{x + \alpha}} = \frac{\sqrt{x - \alpha}}{(\sqrt x + \sqrt\alpha)\sqrt{x + \alpha}} \to 0.$$
>    La limite vaut $-\frac{1}{\sqrt{2\alpha}}$.
> 5. $\frac1x - 1 < E\big(\frac1x\big) \leqslant \frac1x$. Pour $x > 0$ : $1 - x < xE\big(\frac1x\big) \leqslant 1$. Pour $x < 0$, l'encadrement se retourne : $1 \leqslant xE\big(\frac1x\big) < 1 - x$. Par les gendarmes, la limite vaut $1$.
> 6. $x^2 + x - 6 = (x - 2)(x + 3)$ et $e^x - e^2 = e^2(e^{x-2} - 1)$, donc le quotient vaut $\frac{e^2}{x + 3} \cdot \frac{e^{x-2} - 1}{x - 2} \to \frac{e^2}{5}$, avec $\frac{e^h - 1}{h} \to 1$ quand $h = x - 2 \to 0$.

> [!warning]- À surveiller
> - Au 5, multiplier une inégalité par $x < 0$ en **change le sens**. Oublier ce cas, c'est ne traiter que la limite à droite.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Limites de fonctions », exercice 5.*

Calculer $\lim_{x \to 0} \frac{x}{2 + \sin\frac1x}$, $\lim_{x \to +\infty} \big(\ln(1 + e^{-x})\big)^{\frac1x}$ et $\lim_{x \to 0^+} x^{\frac{1}{\ln(e^x - 1)}}$.

> [!tip]- Indication
> Pour les deux dernières, passe à l'écriture $a^b = e^{b\ln a}$ et isole les quotients $\frac{\ln(1 + u)}{u}$ et $\frac{e^x - 1}{x}$, qui tendent vers $1$.

> [!success]- Corrigé
> 1. $2 + \sin\frac1x \geqslant 1$, donc $\Big|\frac{x}{2 + \sin\frac1x}\Big| \leqslant |x| \to 0$ : la limite vaut $0$.
> 2. Posons $u = e^{-x} \to 0$ et $\varphi(u) = \frac{\ln(1 + u)}{u} \to 1$. Alors $\ln(1 + e^{-x}) = e^{-x}\varphi(e^{-x})$, et
> $$\frac1x\ln\big(\ln(1 + e^{-x})\big) = \frac{-x + \ln\varphi(e^{-x})}{x} = -1 + \frac{\ln\varphi(e^{-x})}{x} \to -1.$$
>    La limite vaut $e^{-1}$.
> 3. Posons $\psi(x) = \frac{e^x - 1}{x} \to 1$. Alors $\ln(e^x - 1) = \ln x + \ln\psi(x)$, et l'exposant de $e$ dans $x^{\frac{1}{\ln(e^x - 1)}}$ vaut
> $$\frac{\ln x}{\ln x + \ln\psi(x)} = \frac{1}{1 + \frac{\ln\psi(x)}{\ln x}} \to 1,$$
>    car $\ln\psi(x) \to 0$ et $\ln x \to -\infty$. La limite vaut $e$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★★
*Exo7, fiche « Limites de fonctions », exercice 6.*

Soient $a, b > 0$. Trouver $\lim_{x \to 0^+} \Big(\frac{a^x + b^x}{2}\Big)^{\frac1x}$.

> [!tip]- Indication
> Écris $\frac{a^x + b^x}{2} = 1 + u(x)$ et étudie $\frac{u(x)}{x}$ avec $\frac{a^x - 1}{x} = \frac{e^{x\ln a} - 1}{x}$.

> [!success]- Corrigé
> Posons $u(x) = \frac{a^x + b^x}{2} - 1 = \frac12\big((a^x - 1) + (b^x - 1)\big)$. Comme $\frac{a^x - 1}{x} = \ln a \cdot \frac{e^{x\ln a} - 1}{x\ln a} \to \ln a$ (si $a \neq 1$ ; si $a = 1$, le quotient est nul), on obtient
> $$\frac{u(x)}{x} \to \frac{\ln a + \ln b}{2} = \ln\sqrt{ab}, \qquad u(x) \to 0.$$
> Avec $\varphi(u) = \frac{\ln(1 + u)}{u}$ prolongée par $\varphi(0) = 1$ (continue en $0$) : $\frac1x\ln\big(1 + u(x)\big) = \varphi\big(u(x)\big)\frac{u(x)}{x} \to \ln\sqrt{ab}$. La limite vaut $\sqrt{ab}$ : la **moyenne géométrique** de $a$ et $b$.

> [!warning]- À surveiller
> - La forme est indéterminée du type « $1^\infty$ » : la réponse n'est ni $1$ ni $+\infty$. Le réflexe est toujours $e^{\frac1x\ln(\cdots)}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Limites de fonctions », exercice 7, limites 1, 2, 3, 6, 9, 11, 14 et 19.*

Déterminer les limites suivantes, en justifiant les calculs.
1. $\lim_{x \to 0^+} \frac{x + 2}{x^2\ln x}$ ;
2. $\lim_{x \to 0^+} 2x\ln\big(x + \sqrt x\big)$ ;
3. $\lim_{x \to +\infty} \frac{x^3 - 2x^2 + 3}{x\ln x}$ ;
4. $\lim_{x \to 0^+} \frac{x^x - 1}{\ln(x + 1)}$ ;
5. $\lim_{x \to 2^+} (x - 2)^2\ln(x^3 - 8)$ ;
6. $\lim_{x \to +\infty} \big(x\ln x - x\ln(x + 2)\big)$ ;
7. $\lim_{x \to +\infty} \Big(\frac{x + 1}{x - 3}\Big)^x$ ;
8. $\lim_{x \to +\infty} \frac{(x + 1)^x}{x^{x+1}}$.

> [!tip]- Indication
> Factorise le terme dominant, puis utilise les croissances comparées ou les limites usuelles. Les puissances $a^b$ s'écrivent $e^{b\ln a}$.

> [!success]- Corrigé
> 1. $x^2\ln x \to 0$ en restant $< 0$ (pour $0 < x < 1$), et $x + 2 \to 2$ : la limite vaut $-\infty$.
> 2. $\ln(x + \sqrt x) = \ln\big(\sqrt x(\sqrt x + 1)\big) = \frac12\ln x + \ln(1 + \sqrt x)$, donc l'expression vaut $x\ln x + 2x\ln(1 + \sqrt x) \to 0 + 0 = 0$.
> 3. L'expression vaut $\frac{x}{\ln x}\Big(1 - \frac2x + \frac3{x^3}\Big)$, et $\frac{x}{\ln x} \to +\infty$ : la limite vaut $+\infty$.
> 4. $x^x - 1 = e^{x\ln x} - 1$ avec $v = x\ln x \to 0$. On écrit
> $$\frac{x^x - 1}{\ln(x + 1)} = \frac{e^{v} - 1}{v} \cdot \frac{x}{\ln(1 + x)} \cdot \ln x,$$
>    où les deux premiers facteurs tendent vers $1$ (si $v \neq 0$, c'est-à-dire $x \neq 1$). La limite vaut $-\infty$.
> 5. $x^3 - 8 = (x - 2)(x^2 + 2x + 4)$, donc l'expression vaut $(x - 2)^2\ln(x - 2) + (x - 2)^2\ln(x^2 + 2x + 4)$. Avec $h = x - 2 \to 0^+$ : $h^2\ln h = h \cdot h\ln h \to 0$, et le second terme tend vers $0 \times \ln 12 = 0$. La limite vaut $0$.
> 6. $x\ln x - x\ln(x + 2) = -x\ln\big(1 + \frac2x\big) = -2 \cdot \frac{\ln(1 + u)}{u}$ avec $u = \frac2x \to 0$ : la limite vaut $-2$.
> 7. $x\ln\frac{x + 1}{x - 3} = x\ln\Big(1 + \frac{4}{x - 3}\Big) = \frac{\ln(1 + u)}{u} \cdot \frac{4x}{x - 3}$ avec $u = \frac{4}{x - 3} \to 0$ : cela tend vers $4$. La limite vaut $e^4$.
> 8. $\frac{(x + 1)^x}{x^{x+1}} = \frac1x\Big(1 + \frac1x\Big)^x$, et $x\ln\big(1 + \frac1x\big) \to 1$ (même méthode), donc $\big(1 + \frac1x\big)^x \to e$. La limite vaut $0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Continuité**

### Exercice 18 ★
*Exo7, fiche « Fonctions continues », exercice 1.*

Soit $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = x$ si $x < 1$, $f(x) = x^2$ si $1 \leqslant x \leqslant 4$, et $f(x) = 8\sqrt x$ si $x > 4$.
1. Tracer le graphe de $f$.
2. $f$ est-elle continue ?
3. Donner la formule définissant $f^{-1}$.

> [!tip]- Indication
> 3. Distingue trois intervalles pour $y$.

> [!success]- Corrigé
> 1. Le graphe suit la droite $y = x$ jusqu'à $x = 1$, puis la parabole $y = x^2$ de $(1, 1)$ à $(4, 16)$, puis la courbe $y = 8\sqrt x$.
> 2. $f$ est continue sur $]-\infty, 1[$, $]1, 4[$ et $]4, +\infty[$. En $1$ : $\lim_{1^-} f = 1 = f(1)$ et $\lim_{1^+} f = 1$. En $4$ : $f(4) = 16$ et $\lim_{4^+} f = 8 \times 2 = 16$. Donc **$f$ est continue sur $\mathbb{R}$**.
> 3. $f$ est strictement croissante sur chaque morceau, donc sur $\mathbb{R}$, et continue, avec $f(x) \to \pm\infty$ en $\pm\infty$ : c'est une bijection de $\mathbb{R}$ sur $\mathbb{R}$. Les images des trois morceaux sont $]-\infty, 1[$, $[1, 16]$ et $]16, +\infty[$. Donc $f^{-1}(y) = y$ si $y < 1$, $f^{-1}(y) = \sqrt y$ si $1 \leqslant y \leqslant 16$, et $f^{-1}(y) = \frac{y^2}{64}$ si $y > 16$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★
*Exo7, fiche « Fonctions continues », exercice 2.*

Soit $f : \mathbb{R} \setminus \big\{\frac13\big\} \to \mathbb{R}$ définie par $f(x) = \frac{2x + 3}{3x - 1}$. Pour tout $\varepsilon > 0$, déterminer $\delta > 0$ tel que $\big(x \neq \frac13$ et $|x| \leqslant \delta\big) \Rightarrow |f(x) + 3| \leqslant \varepsilon$. Que peut-on en conclure ?

> [!tip]- Indication
> Le $\varepsilon$ est donné : n'y touche pas. C'est à toi de trouver le $\delta$, en commençant par éloigner $x$ de $\frac13$.

> [!success]- Corrigé
> $f(x) + 3 = \frac{2x + 3 + 9x - 3}{3x - 1} = \frac{11x}{3x - 1}$. Si $|x| \leqslant \frac16$, alors $3x - 1 \leqslant -\frac12$, donc $|3x - 1| \geqslant \frac12$ et $|f(x) + 3| \leqslant 22|x|$. Soit $\varepsilon > 0$ et $\delta = \min\big(\frac16, \frac{\varepsilon}{22}\big)$ : si $|x| \leqslant \delta$, alors $|f(x) + 3| \leqslant 22\delta \leqslant \varepsilon$. Comme $f(0) = -3$, on a montré avec la définition que **$f$ est continue en $0$**.

> [!warning]- À surveiller
> - La première contrainte $\delta \leqslant \frac16$ sert à **minorer le dénominateur** : sans elle, $x$ pourrait s'approcher de $\frac13$, où $f$ explose. C'est la méthode générale pour un quotient.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★
*Exo7, fiche « Fonctions continues », exercice 3.*

Les fonctions suivantes sont-elles prolongeables par continuité sur $\mathbb{R}$ ?

a) $f(x) = \sin x \cdot \sin\frac1x$ ; b) $g(x) = \frac1x\ln\frac{e^x + e^{-x}}{2}$ ; c) $h(x) = \frac{1}{1 - x} - \frac{2}{1 - x^2}$.

> [!tip]- Indication
>
> b) Écris $\frac{e^x + e^{-x}}{2} - 1$ comme un carré. c) Réduis au même dénominateur.

> [!success]- Corrigé
> a) $|f(x)| \leqslant |\sin x| \leqslant |x| \to 0$ : on prolonge par **$f(0) = 0$**.
>
> b) $\frac{e^x + e^{-x}}{2} = 1 + u(x)$ avec $u(x) = \frac{(e^{x/2} - e^{-x/2})^2}{2} \to 0$. De plus,
> $$\frac{u(x)}{x} = \frac{e^{x/2} - e^{-x/2}}{x} \cdot \frac{e^{x/2} - e^{-x/2}}{2} \to 1 \times 0 = 0,$$
>    car $\frac{e^{x/2} - e^{-x/2}}{x} = e^{-x/2}\,\frac{e^x - 1}{x} \to 1$. Alors $g(x) = \frac{\ln(1 + u)}{u} \cdot \frac{u(x)}{x} \to 0$ (si $u \neq 0$, c'est-à-dire $x \neq 0$) : on prolonge par **$g(0) = 0$**.
>
> c) $h$ est définie sur $\mathbb{R} \setminus \{-1, 1\}$, et $h(x) = \frac{(1 + x) - 2}{1 - x^2} = \frac{-(1 - x)}{(1 - x)(1 + x)} = -\frac{1}{1 + x}$. En $1$, $h(x) \to -\frac12$ : prolongeable. En $-1$, $|h(x)| \to +\infty$ : **pas prolongeable** sur $\mathbb{R}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★
*Exo7, fiche « Fonctions continues », exercice 4.*

Soit $I$ un intervalle ouvert de $\mathbb{R}$, $f$ et $g$ deux fonctions définies sur $I$.
1. Soit $a \in I$. Donner une raison pour laquelle $\Big(\lim_{x \to a} f(x) = f(a)\Big) \Rightarrow \Big(\lim_{x \to a} |f(x)| = |f(a)|\Big)$.
2. On suppose que $f$ et $g$ sont continues sur $I$. En utilisant l'implication ci-dessus, la relation $\sup(f, g) = \frac12\big(f + g + |f - g|\big)$ et les propriétés des fonctions continues, montrer que $\sup(f, g)$ est continue sur $I$.

> [!success]- Corrigé
> 1. L'inégalité triangulaire renversée donne $\big||f(x)| - |f(a)|\big| \leqslant |f(x) - f(a)| \to 0$.
> 2. Vérifions la relation : si $f(x) \geqslant g(x)$, $\frac12\big(f + g + (f - g)\big)(x) = f(x)$ ; sinon, on trouve $g(x)$. Ensuite, $f - g$ est continue, donc $|f - g|$ aussi (question 1), et $\frac12\big(f + g + |f - g|\big)$ est continue comme somme de fonctions continues.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Fonctions continues », exercice 5.*

Soit $I$ un intervalle de $\mathbb{R}$ et $f : I \to \mathbb{R}$ continue, telle que $f(x)^2 = 1$ pour tout $x \in I$. Montrer que $f = 1$ ou $f = -1$.

> [!tip]- Indication
> Ce n'est pas parce que $f(x)$ vaut $1$ ou $-1$ en chaque point que $f$ est constante. Raisonne par l'absurde avec le TVI.

> [!success]- Corrigé
> Pour tout $x$, $f(x) \in \{-1, 1\}$. Supposons qu'il existe $a, b \in I$ avec $f(a) = 1$ et $f(b) = -1$. Comme $I$ est un intervalle et $f$ est continue, le TVI donne $c$ entre $a$ et $b$ (donc dans $I$) avec $f(c) = 0$. Mais alors $f(c)^2 = 0 \neq 1$ : contradiction. Donc $f$ est constante égale à $1$, ou constante égale à $-1$.

> [!warning]- À surveiller
> - L'hypothèse « $I$ est un intervalle » est indispensable : sur $[0, 1] \cup [2, 3]$, la fonction égale à $1$ sur $[0, 1]$ et à $-1$ sur $[2, 3]$ est continue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★
*Exo7, fiche « Fonctions continues », exercice 6.*

Soit $f : [a, b] \to \mathbb{R}$ une fonction continue telle que $f(a) = f(b)$. Montrer que la fonction $g(t) = f\big(t + \frac{b - a}{2}\big) - f(t)$ s'annule en au moins un point de $\big[a, \frac{a + b}{2}\big]$.

*Application* : une personne parcourt $4$ km en $1$ heure. Montrer qu'il existe un intervalle de $30$ minutes pendant lequel elle parcourt exactement $2$ km.

> [!tip]- Indication
> Calcule $g(a) + g\big(\frac{a + b}{2}\big)$.

> [!success]- Corrigé
> $g$ est continue sur $\big[a, \frac{a + b}{2}\big]$, et avec $m = \frac{a + b}{2}$ : $g(a) + g(m) = \big(f(m) - f(a)\big) + \big(f(b) - f(m)\big) = f(b) - f(a) = 0$. Donc $g(a)$ et $g(m)$ sont de signes opposés (ou nuls), et le TVI donne $c \in [a, m]$ avec $g(c) = 0$.
>
> **Application.** Soit $d(t)$ la distance parcourue (en km) à l'instant $t \in [0, 60]$ (en minutes), supposée continue, avec $d(0) = 0$ et $d(60) = 4$. Posons $f(t) = d(t) - \frac{t}{15}$ : $f(0) = 0 = f(60)$. Il existe $c \in [0, 30]$ avec $f(c + 30) = f(c)$, c'est-à-dire $d(c + 30) - d(c) = \frac{30}{15} = 2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★
*Exo7, fiche « Fonctions continues », exercice 7.*

Soit $f : \mathbb{R}_+ \to \mathbb{R}$ continue admettant une limite finie en $+\infty$. Montrer que $f$ est bornée. Atteint-elle ses bornes ?

> [!tip]- Indication
> Deux temps : la définition de la limite avec $\varepsilon = 1$ donne une borne sur $[A, +\infty[$ ; puis le théorème des bornes sur $[0, A]$.

> [!success]- Corrigé
> Soit $\ell$ la limite. Avec $\varepsilon = 1$, il existe $A \geqslant 0$ tel que $|f(x)| \leqslant |\ell| + 1$ pour $x \geqslant A$. Sur le segment $[0, A]$, $f$ est continue donc bornée : $|f| \leqslant M$. Alors $|f(x)| \leqslant \max(M, |\ell| + 1)$ pour tout $x \geqslant 0$.
>
> Les bornes ne sont **pas forcément atteintes** : $f(x) = \frac{x}{1 + x}$ est continue sur $\mathbb{R}_+$ et tend vers $1$ ; on a $\sup f = 1$, mais $f(x) < 1$ pour tout $x$. (Ici la borne inférieure $0 = f(0)$ est atteinte.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Fonctions continues », exercice 9.*

Soit $f : \mathbb{R} \to \mathbb{R}$ continue en $0$ telle que $f(x) = f(2x)$ pour tout $x \in \mathbb{R}$. Montrer que $f$ est constante.

> [!tip]- Indication
> Pour $x$ fixé, étudie la suite $\Big(f\big(\frac{x}{2^n}\big)\Big)_n$.

> [!success]- Corrigé
> Soit $x \in \mathbb{R}$. En appliquant la relation à $\frac{x}{2^{k+1}}$ : $f\big(\frac{x}{2^{k+1}}\big) = f\big(\frac{x}{2^k}\big)$. Par récurrence, $f\big(\frac{x}{2^n}\big) = f(x)$ pour tout $n$. Or $\frac{x}{2^n} \to 0$ et $f$ est continue en $0$, donc $f\big(\frac{x}{2^n}\big) \to f(0)$ (caractérisation séquentielle). Une suite constante égale à $f(x)$ tend vers $f(0)$ : $f(x) = f(0)$.

> [!warning]- À surveiller
> - On n'utilise la continuité **qu'en $0$** : c'est tout ce que l'énoncé donne, et cela suffit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★★
*Exo7, fiche « Fonctions continues », exercice 10.*

Soit $f : [0, 1] \to [0, 1]$ **croissante** (pas forcément continue). Montrer qu'elle a un point fixe, c'est-à-dire un $c \in [0, 1]$ tel que $f(c) = c$.

> [!tip]- Indication
> Étudie $E = \big\{x \in [0, 1] \mid \forall t \in [0, x], \ f(t) > t\big\}$. Si $f(0) \neq 0$, montre que $c = \sup E$ vérifie $f(c) \geqslant c$, puis $f(c) \leqslant c$.

> [!success]- Corrigé
> Si $f(0) = 0$, c'est fini. Sinon $f(0) > 0$, donc $0 \in E$ : $E$ est non vide et majoré par $1$. Soit $c = \sup E \in [0, 1]$.
> - **Pour tout $t < c$, $f(t) > t$** : il existe $x \in E$ avec $t < x \leqslant c$ (caractérisation de la borne supérieure), et $t \in [0, x]$.
> - **$f(c) \geqslant c$** : si $c = 0$, c'est clair. Sinon, pour $0 \leqslant t < c$, $f(c) \geqslant f(t) > t$ ; en faisant tendre $t$ vers $c$, on obtient $f(c) \geqslant c$.
> - **$f(c) \leqslant c$** : supposons $f(c) > c$, et prenons $x \in \, ]c, f(c)[$ (cet intervalle est dans $[0, 1]$, car $f(c) \leqslant 1$). Pour $t \in [c, x]$ : $f(t) \geqslant f(c) > x \geqslant t$ ; pour $t < c$, $f(t) > t$ par le premier point. Donc $x \in E$, avec $x > c = \sup E$ : contradiction.
>
> Finalement, $f(c) = c$.

> [!warning]- À surveiller
> - Pour une fonction **continue** $f : [0, 1] \to [0, 1]$, le TVI appliqué à $f(x) - x$ suffit (annale 2011 de la partie 3). Ici, sans continuité, c'est la **borne supérieure** qui remplace le TVI : c'est d'ailleurs ainsi qu'on démontre le TVI lui-même.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★★
*Exo7, fiche « Fonctions continues », exercice 11.*

Résoudre l'équation $x^y = y^x$, où $x$ et $y$ sont des entiers strictement positifs.

> [!tip]- Indication
> Montre que l'équation équivaut à $\frac{\ln x}{x} = \frac{\ln y}{y}$, puis étudie la fonction $x \mapsto \frac{\ln x}{x}$ (étude de terminale, avec la dérivée).

> [!success]- Corrigé
> En prenant le logarithme (tout est strictement positif), $x^y = y^x \iff y\ln x = x\ln y \iff \varphi(x) = \varphi(y)$, avec $\varphi(t) = \frac{\ln t}{t}$. Les couples $(x, x)$ sont solutions ; cherchons les solutions avec $x < y$.
> - $\varphi'(t) = \frac{1 - \ln t}{t^2}$ : $\varphi$ est strictement croissante sur $]0, e]$ et strictement décroissante sur $[e, +\infty[$. Par injectivité sur chacun de ces intervalles, $\varphi(x) = \varphi(y)$ avec $x < y$ impose $x < e < y$, donc $x \in \{1, 2\}$.
> - $x = 1$ : $\varphi(1) = 0$, et $\varphi(y) > 0$ pour $y > 1$ : pas de solution.
> - $x = 2$ : $\varphi(4) = \frac{\ln 4}{4} = \frac{\ln 2}{2} = \varphi(2)$, et $4$ est la seule solution $y > e$ (injectivité sur $[e, +\infty[$).
>
> Les solutions sont les couples $(x, x)$, $(2, 4)$ et $(4, 2)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Trois sujets antérieurs à 2022 : un problème entier sur le théorème des valeurs intermédiaires (2011), la continuité uniforme et le théorème de Heine (2012), et l'existence de points fixes (2014, partie A ; la partie B est au TD 15).*

**CAPES 2011, épreuve 1, problème 2 : autour du théorème des valeurs intermédiaires (questions I.3 et II.1).** Sujet complet : [[20 - Annales PDF/2011 - Épreuve 1.pdf|2011, épreuve 1]], pages 2-5. Soit $f$ définie sur un intervalle $I$ d'intérieur non vide. On dit que $f$ possède la **propriété $\mathcal{P}$** (des valeurs intermédiaires) si pour tous $a < b$ dans $I$ et tout réel $\lambda$ compris entre $f(a)$ et $f(b)$, il existe $c \in [a, b]$ tel que $f(c) = \lambda$. Le sujet demande de démontrer ce qui suit sans le considérer comme connu. Les questions I.1-2 (suites adjacentes) sont faites au TD 15.

### Exercice 28 ★★ (annale 2011, questions I.3 et II.1)
1. (I.3) Soit $X$ une partie non vide de $\mathbb{R}$, $(u_n)$ une suite d'éléments de $X$ qui converge vers $\ell \in X$, et $f$ définie sur $X$, continue en $\ell$. Montrer que $\big(f(u_n)\big)$ converge vers $f(\ell)$.
2. (II.1) On veut démontrer que **si $f$ est continue sur $I$, elle possède la propriété $\mathcal{P}$**. Soient $a < b$ dans $I$. Le cas $f(a) = f(b)$ étant immédiat, on suppose (quitte à remplacer $f$ par $-f$) que $f(a) < f(b)$. Soit $\lambda \in [f(a), f(b)]$. On pose $a_0 = a$, $b_0 = b$ et, pour tout $n$ : si $f\big(\frac{a_n + b_n}{2}\big) < \lambda$, alors $a_{n+1} = \frac{a_n + b_n}{2}$ et $b_{n+1} = b_n$ ; sinon, $a_{n+1} = a_n$ et $b_{n+1} = \frac{a_n + b_n}{2}$.
   - (2.1) Justifier que $a_n \in [a, b]$ et $b_n \in [a, b]$ pour tout $n$.
   - (2.2) Montrer que $b_{n+1} - a_{n+1} = \frac{b_n - a_n}{2}$ pour tout $n$.
   - (2.3) Montrer que les suites $(a_n)$ et $(b_n)$ sont adjacentes.
   - (2.4) Conclure.

> [!tip]- Indication
> 2.1. Montre par récurrence la propriété plus forte $a \leqslant a_n \leqslant b_n \leqslant b$. 2.4. Montre aussi par récurrence que $f(a_n) \leqslant \lambda \leqslant f(b_n)$, puis passe à la limite avec la question 1.

> [!success]- Corrigé
> 1. Soit $\varepsilon > 0$. Par continuité en $\ell$, il existe $\delta > 0$ tel que pour $x \in X$, $|x - \ell| < \delta \Rightarrow |f(x) - f(\ell)| < \varepsilon$. Pour ce $\delta$, il existe $N$ tel que $|u_n - \ell| < \delta$ pour $n \geqslant N$. Alors $|f(u_n) - f(\ell)| < \varepsilon$ pour $n \geqslant N$.
> 2. On démontre et on utilise les propriétés suivantes.
>    1. Par récurrence, $a \leqslant a_n \leqslant b_n \leqslant b$ : c'est vrai pour $n = 0$, et si c'est vrai au rang $n$, le milieu $m_n = \frac{a_n + b_n}{2}$ vérifie $a_n \leqslant m_n \leqslant b_n$, donc les deux cas donnent $a \leqslant a_{n+1} \leqslant b_{n+1} \leqslant b$.
>    2. Dans le premier cas, $b_{n+1} - a_{n+1} = b_n - m_n = \frac{b_n - a_n}{2}$ ; dans le second, $m_n - a_n = \frac{b_n - a_n}{2}$.
>    3. $a_{n+1} \in \{a_n, m_n\}$ et $m_n \geqslant a_n$ : $(a_n)$ est croissante. De même, $(b_n)$ est décroissante. Enfin $b_n - a_n = \frac{b - a}{2^n} \to 0$ : les suites sont adjacentes.
>    4. Elles convergent vers une même limite $c$, et $c \in [a, b]$ par passage à la limite dans $a \leqslant a_n \leqslant b$. Par récurrence, $f(a_n) \leqslant \lambda \leqslant f(b_n)$ : c'est vrai au rang $0$, et la règle de construction le conserve (dans le premier cas, $f(a_{n+1}) = f(m_n) < \lambda$ ; dans le second, $f(b_{n+1}) = f(m_n) \geqslant \lambda$). Comme $f$ est continue en $c \in I$, la question 1 donne $f(a_n) \to f(c)$ et $f(b_n) \to f(c)$, d'où $f(c) \leqslant \lambda \leqslant f(c)$ : $f(c) = \lambda$.

> [!warning]- À surveiller
> - C'est la **dichotomie** : elle donne à la fois une preuve du TVI et un algorithme d'approximation (après $n$ étapes, $c$ est connu à $\frac{b - a}{2^n}$ près). Un grand classique de l'oral et des programmes de lycée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2011, épreuve 1, problème 2 (suite) : deux applications (questions II.2 et II.4).** Même sujet, page 4. On peut maintenant utiliser le TVI. La question II.3 (formule de la moyenne) utilise des intégrales : elle sera faite au chapitre 6.

### Exercice 29 ★★★ (annale 2011, questions II.2 et II.4)
1. (II.2, un théorème du point fixe) Soient $a < b$ et $f$ une fonction continue sur $[a, b]$ à valeurs dans $[a, b]$. Montrer qu'il existe $c \in [a, b]$ tel que $f(c) = c$.
2. (II.4) Soit $f$ une fonction continue sur $[0, 1]$ telle que $f(0) = f(1)$.
   - (2.1) Montrer que pour tout entier $n \geqslant 1$, il existe $c_n \in \big[0, 1 - \frac1n\big]$ tel que $f(c_n) = f\big(c_n + \frac1n\big)$. On pourra considérer $f_n(x) = f\big(x + \frac1n\big) - f(x)$ sur $\big[0, 1 - \frac1n\big]$ et écrire $f(1) - f(0)$ en fonction de $f_n$.
   - (2.2) Montrer que si l'on remplace $\frac1n$ par un réel $\alpha \in \, ]0, 1[$ tel que $\frac1\alpha \notin \mathbb{N}$, le résultat n'est plus vrai. On pourra considérer la fonction définie sur $[0, 1]$ par
   $$f(x) = \cos\Big(\frac{2\pi x}{\alpha}\Big) - x\Big[\cos\Big(\frac{2\pi}{\alpha}\Big) - 1\Big].$$

> [!tip]- Indication
> 1. Applique le TVI à $g(x) = f(x) - x$. 2.1. $f(1) - f(0) = \sum_{k=0}^{n-1} f_n\big(\frac kn\big)$ : une somme nulle de réels a deux termes de signes opposés (ou un terme nul). 2.2. Calcule $f(x + \alpha) - f(x)$.

> [!success]- Corrigé
> 1. $g(x) = f(x) - x$ est continue, $g(a) = f(a) - a \geqslant 0$ et $g(b) = f(b) - b \leqslant 0$, car $f(a), f(b) \in [a, b]$. Le TVI donne $c \in [a, b]$ avec $g(c) = 0$.
> 2. On traite les deux sous-questions.
>    1. Pour $n = 1$, $c_1 = 0$ convient. Pour $n \geqslant 2$, $f_n$ est continue sur $\big[0, 1 - \frac1n\big]$ et, par télescopage :
> $$\sum_{k=0}^{n-1} f_n\Big(\frac kn\Big) = \sum_{k=0}^{n-1} \Big[f\Big(\frac{k + 1}{n}\Big) - f\Big(\frac kn\Big)\Big] = f(1) - f(0) = 0.$$
>       Si l'un des $f_n\big(\frac kn\big)$ est nul, c'est fini. Sinon, une somme nulle de réels non nuls contient un terme $> 0$ et un terme $< 0$, en deux points $\frac kn$ et $\frac{k'}{n}$ de $\big[0, 1 - \frac1n\big]$. Le TVI appliqué à $f_n$ entre ces deux points donne $c_n$ avec $f_n(c_n) = 0$.
>    2. $f$ est continue, $f(0) = 1$ et $f(1) = \cos\frac{2\pi}{\alpha} - \cos\frac{2\pi}{\alpha} + 1 = 1$. Pour $x \in [0, 1 - \alpha]$, comme $\cos$ est $2\pi$-périodique :
> $$f(x + \alpha) - f(x) = \cos\Big(\frac{2\pi x}{\alpha} + 2\pi\Big) - \cos\Big(\frac{2\pi x}{\alpha}\Big) - \alpha\Big[\cos\frac{2\pi}{\alpha} - 1\Big] = \alpha\Big(1 - \cos\frac{2\pi}{\alpha}\Big).$$
>       Or $\cos\frac{2\pi}{\alpha} = 1$ si et seulement si $\frac1\alpha \in \mathbb{Z}$, ce qui est exclu ($\frac1\alpha > 1$ n'est pas entier). Donc $f(x + \alpha) - f(x) > 0$ pour tout $x$ : aucun $c$ ne vérifie $f(c) = f(c + \alpha)$.

> [!warning]- À surveiller
> - Le 2 généralise l'exercice des « $2$ km en $30$ minutes » de la partie 2 : avec $f(0) = f(1)$, on trouve toujours une corde horizontale de longueur $\frac1n$, mais **jamais** de longueur $\alpha$ si $\frac1\alpha$ n'est pas entier (théorème des cordes universelles de Lévy).
> - Au 2.2, pour $\alpha = 0{,}4$, le calcul donne $f(x + 0{,}4) - f(x) = 0{,}8$ : on peut le vérifier à la calculatrice.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2011, épreuve 1, problème 2 (fin) : réciproque du théorème des valeurs intermédiaires (questions III.1 et III.3).** Même sujet, pages 4-5. La question III.2 (théorème de Darboux sur les dérivées) utilise la dérivabilité : elle sera faite au chapitre 5. On dit qu'une partie $A \subset I$ est **fermée dans $I$** si toute suite d'éléments de $A$ qui converge vers une limite $\ell \in I$ a sa limite dans $A$ ($\ell \in A$).

### Exercice 30 ★★★ (annale 2011, questions III.1 et III.3)
1. (III.1) On considère $f$ définie sur $\mathbb{R}$ par $f(0) = 0$ et $f(x) = \sin\frac1x$ si $x \neq 0$. Montrer que $f$ vérifie la propriété $\mathcal{P}$ mais n'est pas continue en $0$.
2. (III.3) Soit $f$ définie sur un intervalle $I$ d'intérieur non vide, telle que $f$ vérifie $\mathcal{P}$ et que, pour tout $x \in I$, l'ensemble $f^{-1}\big(\{f(x)\}\big)$ soit fermé dans $I$. Montrer que $f$ est continue sur $I$.

> [!tip]- Indication
> 1. Si $0 \in [a, b]$, l'un des intervalles $[a, 0[$ ou $]0, b]$ est non vide, et $\sin\frac1x$ y prend toutes les valeurs de $[-1, 1]$. 2. Par l'absurde : une suite $x_n \to x_0$ avec $f(x_n) \geqslant f(x_0) + \varepsilon$, puis $\mathcal{P}$ entre $x_0$ et $x_n$ avec $\lambda = f(x_0) + \varepsilon$.

> [!success]- Corrigé
> 1. **Non continue en $0$** : $x_n = \frac{1}{\frac\pi2 + 2n\pi} \to 0$ et $f(x_n) = 1 \not\to 0 = f(0)$.
>    - **Propriété $\mathcal{P}$** : soient $a < b$ et $\lambda$ entre $f(a)$ et $f(b)$ ; on a $\lambda \in [-1, 1]$. Si $0 \notin [a, b]$, $f$ est continue sur $[a, b]$ et le TVI conclut.
>    - Si $0 \in [a, b]$, supposons par exemple $b > 0$ (sinon $a < 0$, et c'est symétrique). Pour un entier $k \geqslant 1$ tel que $2k\pi \geqslant \frac1b$, l'intervalle $\big[\frac{1}{2k\pi + 2\pi}, \frac{1}{2k\pi}\big]$ est inclus dans $]0, b]$. Quand $x$ le parcourt, $\frac1x$ parcourt $[2k\pi, 2k\pi + 2\pi]$, et $\sin\frac1x$ prend toutes les valeurs de $[-1, 1]$, en particulier $\lambda$.
> 2. Supposons $f$ non continue en un point $x_0 \in I$ : il existe $\varepsilon > 0$ et, pour tout $n \geqslant 1$, un $x_n \in I$ avec $|x_n - x_0| < \frac1n$ et $|f(x_n) - f(x_0)| \geqslant \varepsilon$. L'une des deux inégalités $f(x_n) \geqslant f(x_0) + \varepsilon$ ou $f(x_n) \leqslant f(x_0) - \varepsilon$ a lieu pour une infinité de $n$ ; quitte à remplacer $f$ par $-f$ (qui vérifie les mêmes hypothèses) et à extraire, on suppose $f(x_n) \geqslant f(x_0) + \varepsilon$ pour tout $n$.
>    - Soit $\lambda = f(x_0) + \varepsilon$, compris entre $f(x_0)$ et $f(x_n)$ (avec $x_n \neq x_0$). La propriété $\mathcal{P}$, sur le segment d'extrémités $x_0$ et $x_n$, donne $c_n$ entre $x_0$ et $x_n$ tel que $f(c_n) = \lambda$. Alors $|c_n - x_0| \leqslant |x_n - x_0| < \frac1n$, donc $c_n \to x_0$.
>    - Tous les $c_n$ sont dans $A = f^{-1}\big(\{\lambda\}\big) = f^{-1}\big(\{f(c_1)\}\big)$, fermé dans $I$ par hypothèse, et leur limite $x_0$ est dans $I$. Donc $x_0 \in A$ : $f(x_0) = \lambda = f(x_0) + \varepsilon$, contradiction.

> [!warning]- À surveiller
> - Le 1 montre que $\mathcal{P}$ **n'entraîne pas** la continuité : la réciproque du TVI est fausse. Le 2 dit ce qu'il faut ajouter.
> - Au 2, il faut prendre $\lambda$ **indépendant de $n$** : c'est pour cela qu'on se ramène à un seul sens d'inégalité avant de choisir $\lambda$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2012, épreuve 1, problème 1 : continuité uniforme (questions 1 à 5 et 7).** Sujet complet : [[20 - Annales PDF/2012 - Épreuve 1.pdf|2012, épreuve 1]], pages 2-3. Soit $f$ définie sur un intervalle $I$ d'intérieur non vide. On dit que $f$ est **uniformément continue** sur $I$ si :
$$\forall \varepsilon > 0, \ \exists \eta > 0, \ \forall (x, y) \in I^2, \ \big(|x - y| \leqslant \eta \Rightarrow |f(x) - f(y)| \leqslant \varepsilon\big).$$
$f$ est **lipschitzienne de rapport $k > 0$** si $|f(x) - f(y)| \leqslant k|x - y|$ pour tous $x, y \in I$.

### Exercice 31 ★★ (annale 2012, questions 1 à 5 et 7)
1. Écrire avec des quantificateurs la proposition « $f$ n'est pas uniformément continue sur $I$ ».
2. Montrer que toute fonction lipschitzienne sur $I$ est uniformément continue sur $I$.
3. Questions sur $f(x) = \frac{1}{1 + |x|}$.
   - (3.1) Montrer que pour tous réels $x$ et $y$, $\big||y| - |x|\big| \leqslant |y - x|$.
   - (3.2) Montrer que la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = \frac{1}{1 + |x|}$ est uniformément continue sur $\mathbb{R}$.
4. Questions sur $g(x) = \sqrt x$.
   - (4.1) Montrer que pour tous réels positifs $x$ et $y$, $\sqrt{x + y} \leqslant \sqrt x + \sqrt y$ et $\big|\sqrt x - \sqrt y\big| \leqslant \sqrt{|x - y|}$.
   - (4.2) Montrer que $g : x \mapsto \sqrt x$ est uniformément continue sur $\mathbb{R}_+$.
   - (4.3) Montrer que $g$ n'est pas lipschitzienne sur $\mathbb{R}_+$.
5. Questions sur $h(x) = x^2$.
   - (5.1) En considérant les suites définies par $x_n = \sqrt{n + 1}$ et $y_n = \sqrt n$, montrer que $h : x \mapsto x^2$ n'est pas uniformément continue sur $\mathbb{R}$.
   - (5.2) La fonction $h$ est-elle lipschitzienne sur $\mathbb{R}$ ?
6. (Question 7 du sujet.) Deux exemples à trancher.
   - (6.1) Les fonctions polynômes de degré supérieur ou égal à $2$ sont-elles uniformément continues sur $\mathbb{R}$ ?
   - (6.2) La fonction exponentielle est-elle uniformément continue sur $\mathbb{R}$ ?

> [!tip]- Indication
> 4.1. Élève au carré pour la première ; pour la seconde, applique la première à $x - y$ et $y$ (si $x \geqslant y$). 6.1. Pour $\eta > 0$ fixé, $P(x + \eta) - P(x)$ est un polynôme en $x$ de degré $\geqslant 1$.

> [!success]- Corrigé
> 1. $\exists \varepsilon > 0, \ \forall \eta > 0, \ \exists (x, y) \in I^2, \ |x - y| \leqslant \eta$ et $|f(x) - f(y)| > \varepsilon$.
> 2. Soit $\varepsilon > 0$ et $\eta = \frac\varepsilon k$ : si $|x - y| \leqslant \eta$, alors $|f(x) - f(y)| \leqslant k\eta = \varepsilon$. Le même $\eta$ convient pour tous les $x, y$.
> 3. On traite les deux sous-questions.
>    1. $|x| = |(x - y) + y| \leqslant |x - y| + |y|$, donc $|x| - |y| \leqslant |x - y|$ ; en échangeant les rôles, $|y| - |x| \leqslant |x - y|$.
>    2. $f(x) - f(y) = \frac{|y| - |x|}{(1 + |x|)(1 + |y|)}$, et le dénominateur est $\geqslant 1$. Donc $|f(x) - f(y)| \leqslant \big||y| - |x|\big| \leqslant |x - y|$ : $f$ est $1$-lipschitzienne, donc uniformément continue (question 2).
> 4. On traite les trois sous-questions.
>    1. $(\sqrt x + \sqrt y)^2 = x + y + 2\sqrt{xy} \geqslant x + y$, et la racine carrée est croissante. Pour la seconde, supposons $x \geqslant y$ : $\sqrt x = \sqrt{(x - y) + y} \leqslant \sqrt{x - y} + \sqrt y$, d'où $0 \leqslant \sqrt x - \sqrt y \leqslant \sqrt{x - y}$.
>    2. Soit $\varepsilon > 0$ et $\eta = \varepsilon^2$ : si $|x - y| \leqslant \eta$, alors $|\sqrt x - \sqrt y| \leqslant \sqrt{|x - y|} \leqslant \varepsilon$.
>    3. Si $|\sqrt x - \sqrt y| \leqslant k|x - y|$ pour tous $x, y \geqslant 0$, alors avec $y = 0$ et $x > 0$ : $\sqrt x \leqslant kx$, soit $\frac{1}{\sqrt x} \leqslant k$. C'est faux pour $x < \frac{1}{k^2}$.
> 5. On traite les deux sous-questions.
>    1. $x_n - y_n = \sqrt{n + 1} - \sqrt n = \frac{1}{\sqrt{n + 1} + \sqrt n} \to 0$, alors que $h(x_n) - h(y_n) = 1$. Avec $\varepsilon = \frac12$ : pour tout $\eta > 0$, il existe $n$ tel que $|x_n - y_n| \leqslant \eta$, et $|h(x_n) - h(y_n)| = 1 > \frac12$. C'est la négation de la question 1.
>    2. Non : si elle l'était, elle serait uniformément continue (question 2).
> 6. On traite les deux sous-questions.
>    1. **Non.** Soit $P$ de degré $d \geqslant 2$, de coefficient dominant $a_d \neq 0$. Pour $\eta > 0$, $P(x + \eta) - P(x)$ est un polynôme en $x$ de degré $d - 1 \geqslant 1$ (son coefficient de $x^{d-1}$ vaut $d\,a_d\,\eta \neq 0$) : il n'est pas borné, donc il existe $x$ avec $|P(x + \eta) - P(x)| > 1$. Avec $\varepsilon = 1$, aucun $\eta$ ne convient.
>    2. **Non** : pour tout $\eta > 0$, $e^{x + \eta} - e^x = e^x(e^\eta - 1) \to +\infty$ quand $x \to +\infty$, donc dépasse $1$.

> [!warning]- À surveiller
> - La différence avec la continuité est la **place du $\forall x$** : pour la continuité en tout point, $\eta$ peut dépendre de $\varepsilon$ **et de $x$** ; pour la continuité uniforme, un même $\eta$ doit convenir pour tous les $x$.
> - $\sqrt{\phantom{x}}$ est uniformément continue sans être lipschitzienne : la réciproque de la question 2 est fausse.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2012, épreuve 1, problème 1 (suite) : croissance au plus affine et théorème de Heine (questions 6, 8 et 9).** Même sujet, pages 2-3. Les définitions sont celles de l'exercice précédent.

### Exercice 32 ★★★ (annale 2012, questions 6, 8 et 9)
1. (Question 6) Soit $F$ une application uniformément continue de $\mathbb{R}_+$ dans $\mathbb{R}$. On veut montrer qu'il existe deux réels $a$ et $b$ tels que $F(x) \leqslant ax + b$ pour tout $x \in \mathbb{R}_+$.
   - (1.1) Justifier l'existence d'un réel $\eta_1 > 0$ tel que pour tous $x, y \geqslant 0$, $|x - y| \leqslant \eta_1 \Rightarrow |F(x) - F(y)| \leqslant 1$.
   - (1.2) Soit $x_0 \geqslant 0$, et $n_0$ le plus petit entier $n \geqslant 1$ tel que $\frac{x_0}{n} \leqslant \eta_1$. Justifier l'existence de $n_0$ et montrer que $n_0 \leqslant \frac{x_0}{\eta_1} + 1$.
   - (1.3) Montrer que $|F(x_0) - F(0)| \leqslant \sum_{k=0}^{n_0 - 1} \Big|F\Big(\frac{(k + 1)x_0}{n_0}\Big) - F\Big(\frac{kx_0}{n_0}\Big)\Big|$.
   - (1.4) Conclure.
2. (Question 8, **théorème de Heine**) Soit $G$ continue sur un segment $I = [a, b]$ ($a < b$). On veut montrer que $G$ est uniformément continue sur $I$ ; on suppose par l'absurde que ce n'est pas le cas.
   - (2.1) Justifier qu'il existe $\varepsilon > 0$ et deux suites $(x_n)_{n \geqslant 1}$ et $(y_n)_{n \geqslant 1}$ d'éléments de $I$ telles que pour tout $n \geqslant 1$ : $|x_n - y_n| \leqslant \frac1n$ et $|G(x_n) - G(y_n)| > \varepsilon$.
   - (2.2) Justifier qu'il existe deux suites extraites $(x_{\sigma(n)})$ et $(y_{\sigma(n)})$ convergentes telles que pour tout $n \geqslant 1$ : $|x_{\sigma(n)} - y_{\sigma(n)}| \leqslant \frac1n$ et $|G(x_{\sigma(n)}) - G(y_{\sigma(n)})| > \varepsilon$.
   - (2.3) Montrer que $\lim x_{\sigma(n)} = \lim y_{\sigma(n)}$.
   - (2.4) Conclure.
3. (Question 9) Soit $J$ un intervalle d'intérieur non vide. Si $G$ est uniformément continue sur tout segment $[a, b]$ inclus dans $J$, est-elle nécessairement uniformément continue sur $J$ ?

> [!tip]- Indication
> 1.3. Télescopage et inégalité triangulaire. 2.2. Bolzano-Weierstrass (TD 15), deux fois : d'abord pour $(x_n)$, puis pour la suite $(y_n)$ prise aux mêmes indices. N'oublie pas que $\sigma(n) \geqslant n$.

> [!success]- Corrigé
> 1. On traite les quatre sous-questions.
>    1. C'est la définition de la continuité uniforme avec $\varepsilon = 1$.
>    2. L'ensemble des entiers $n \geqslant 1$ tels que $n \geqslant \frac{x_0}{\eta_1}$ est non vide (le réel $\frac{x_0}{\eta_1}$ est majoré par un entier : $\mathbb{R}$ est archimédien), donc il a un plus petit élément $n_0$. Si $n_0 = 1$ : $n_0 \leqslant \frac{x_0}{\eta_1} + 1$. Si $n_0 \geqslant 2$ : $n_0 - 1$ ne convient pas, donc $n_0 - 1 < \frac{x_0}{\eta_1}$.
>    3. $F(x_0) - F(0) = \sum_{k=0}^{n_0 - 1} \Big[F\Big(\frac{(k + 1)x_0}{n_0}\Big) - F\Big(\frac{kx_0}{n_0}\Big)\Big]$ (somme télescopique), puis on applique l'inégalité triangulaire.
>    4. Deux points consécutifs $\frac{kx_0}{n_0}$ et $\frac{(k + 1)x_0}{n_0}$ sont à distance $\frac{x_0}{n_0} \leqslant \eta_1$ : chaque terme de la somme est $\leqslant 1$. Donc $F(x_0) \leqslant F(0) + n_0 \leqslant \frac{1}{\eta_1}x_0 + F(0) + 1$. Ceci pour tout $x_0 \geqslant 0$ : $a = \frac{1}{\eta_1}$ et $b = F(0) + 1$ conviennent.
> 2. On traite les quatre sous-questions.
>    1. C'est la négation de la continuité uniforme (question 1 de l'exercice précédent), appliquée avec $\eta = \frac1n$ pour chaque $n \geqslant 1$.
>    2. $(x_n)$ est bornée (dans $[a, b]$) : par Bolzano-Weierstrass, elle a une suite extraite convergente $(x_{\varphi(n)})$. La suite $(y_{\varphi(n)})$ est bornée : elle a une suite extraite convergente $(y_{\varphi(\psi(n))})$. Avec $\sigma = \varphi \circ \psi$, $(x_{\sigma(n)})$ converge encore (suite extraite d'une suite convergente) et $(y_{\sigma(n)})$ converge. Enfin $|x_{\sigma(n)} - y_{\sigma(n)}| \leqslant \frac{1}{\sigma(n)} \leqslant \frac1n$, car $\sigma(n) \geqslant n$, et l'autre inégalité est vraie pour tout indice.
>    3. $|x_{\sigma(n)} - y_{\sigma(n)}| \leqslant \frac1n \to 0$, donc les deux limites sont égales ; notons-la $\ell$. Par passage à la limite dans $a \leqslant x_{\sigma(n)} \leqslant b$, on a $\ell \in [a, b]$.
>    4. $G$ est continue en $\ell \in I$ : $G(x_{\sigma(n)}) - G(y_{\sigma(n)}) \to G(\ell) - G(\ell) = 0$. Par passage à la limite, $|G(x_{\sigma(n)}) - G(y_{\sigma(n)})| > \varepsilon$ donne $0 \geqslant \varepsilon$ : contradiction.
> 3. **Non** : $h(x) = x^2$ est continue, donc uniformément continue sur tout segment (Heine), mais elle ne l'est pas sur $\mathbb{R}$ (question 5 de l'exercice précédent).

> [!warning]- À surveiller
> - Au 2.4, l'inégalité stricte $> \varepsilon$ devient **large** à la limite : on obtient $0 \geqslant \varepsilon$, ce qui suffit pour la contradiction.
> - Le segment sert deux fois dans Heine : pour **borner** les suites (Bolzano-Weierstrass) et pour que la limite $\ell$ reste **dans** $I$, là où $G$ est continue. Sur $]0, 1]$, $x \mapsto \frac1x$ est continue mais pas uniformément continue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 2, problème 1, partie A : existence et unicité de points fixes (questions 1 à 3).** Sujet complet : [[20 - Annales PDF/2014 normale - Épreuve 2.pdf|2014 normale, épreuve 2]], page 1. Soit $f$ définie sur un intervalle $I$. Un réel $x \in I$ est un **point fixe** de $f$ si $f(x) = x$. Le sujet suppose connu le TVI et autorise, pour montrer qu'une hypothèse n'est pas nécessaire ou pas suffisante, un contre-exemple graphique. La partie B (méthode de Héron) est au TD 15.

### Exercice 33 ★★ (annale 2014, épreuve 2, questions A.1 à A.3)
1. Soient $a < b$ et $f$ une fonction à valeurs réelles définie sur $[a, b]$.
   - (1.1) La continuité de $f$ est-elle une condition nécessaire à l'existence d'un point fixe ?
   - (1.2) La continuité de $f$ est-elle une condition suffisante à l'existence d'un point fixe ?
2. On considère la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = e^{-x}$. Démontrer que $f$ admet un unique point fixe sur $[0, 1]$. On pourra étudier la fonction auxiliaire $g(x) = f(x) - x$.
3. Soient $a < b$ et $f$ une fonction définie et continue sur $[a, b]$ telle que $f([a, b]) = [a, b]$.
   - (3.1) Démontrer que $f$ possède un point fixe sur $[a, b]$.
   - (3.2) On suppose de plus que $f$ est strictement décroissante sur $[a, b]$. Cette hypothèse supplémentaire est-elle suffisante pour assurer l'unicité du point fixe ?
   - (3.3) On suppose maintenant que $f$ est strictement croissante sur $[a, b]$. Cette hypothèse supplémentaire est-elle suffisante pour assurer l'unicité du point fixe ?

> [!success]- Corrigé
> 1. On traite les deux sous-questions.
>    1. **Non** : sur $[0, 1]$, la fonction égale à $0$ en $0$ et à $1$ ailleurs n'est pas continue, et $0$ est un point fixe.
>    2. **Non** : $f(x) = x + 1$ est continue sur $[0, 1]$ et n'a aucun point fixe. (Il faut en plus que $f$ envoie $[a, b]$ dans $[a, b]$ : question 3.)
> 2. $g(x) = e^{-x} - x$ est continue et strictement décroissante sur $[0, 1]$ (somme de deux fonctions strictement décroissantes). $g(0) = 1 > 0$ et $g(1) = \frac1e - 1 < 0$. Par le théorème de la bijection, $g$ s'annule **une seule fois** sur $[0, 1]$ : $f$ a un unique point fixe.
> 3. On traite les trois sous-questions.
>    1. $g(x) = f(x) - x$ est continue. Comme $f(a), f(b) \in [a, b]$ : $g(a) \geqslant 0$ et $g(b) \leqslant 0$. Le TVI donne un zéro de $g$, c'est-à-dire un point fixe de $f$. (Seule l'inclusion $f([a, b]) \subset [a, b]$ sert : c'est la question II.2 de l'annale 2011.)
>    2. **Oui** : si $f$ est strictement décroissante, $g = f - \mathrm{id}$ est strictement décroissante, donc injective, et s'annule au plus une fois.
>    3. **Non** : $f(x) = x$ sur $[a, b]$, ou $f(x) = x^2$ sur $[0, 1]$ (qui vérifie $f([0, 1]) = [0, 1]$ et a deux points fixes, $0$ et $1$).

> [!warning]- À surveiller
> - Ce genre de question « condition nécessaire / suffisante » attend un **contre-exemple précis** pour chaque « non ». Un dessin est accepté ici, mais une formule simple est toujours plus sûre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
