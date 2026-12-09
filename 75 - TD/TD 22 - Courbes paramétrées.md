---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 8"
---

# TD 22 — Courbes paramétrées

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 16, TD 17, TD 18.

**Cours** : [[15 - Notes de cours/11 - Fonctions d'une variable réelle/04 - Courbes paramétrées|Courbes paramétrées]] · [[15 - Notes de cours/11 - Fonctions d'une variable réelle/03 - Fonctions à valeurs complexes et dans R²|Fonctions à valeurs complexes et dans R²]] · livre Exo7 Analyse, chapitre 8.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Courbe paramétrée** : $t \mapsto M(t) = \big(x(t), y(t)\big)$, définie sur une partie $D$ de $\mathbb{R}$. Les points multiples sont les $M(t) = M(u)$ avec $t \neq u$.
>
> **Réduction du domaine d'étude** :
> - si $x$ et $y$ sont $T$-périodiques, on étudie sur un intervalle de longueur $T$ ;
> - $M(-t) = (x, -y)$ : symétrie d'axe $(Ox)$ ; $M(-t) = (-x, y)$ : axe $(Oy)$ ; $M(-t) = (-x, -y)$ : centre $O$ ; $M(-t) = (y, x)$ : droite $y = x$ ;
> - on compose ces symétries quand plusieurs relations sont vraies (par exemple avec $t \mapsto \pi - t$ ou $t \mapsto \pi + t$).
>
> **Tangente** : si $M'(t_0) = \big(x'(t_0), y'(t_0)\big) \neq \vec 0$ (point **régulier**), la tangente en $M(t_0)$ est dirigée par $M'(t_0)$. En un point **singulier** ($M'(t_0) = \vec 0$) : soit $p$ le plus petit entier tel que $M^{(p)}(t_0) \neq \vec 0$, et $q > p$ le plus petit tel que $M^{(q)}(t_0)$ ne soit pas colinéaire à $M^{(p)}(t_0)$. La tangente est dirigée par $M^{(p)}(t_0)$, et :
> - $p$ impair, $q$ pair : point d'allure ordinaire ; $p$ impair, $q$ impair : point d'inflexion ;
> - $p$ pair, $q$ impair : rebroussement de première espèce ; $p$ pair, $q$ pair : rebroussement de seconde espèce.
>
> En pratique, on écrit $M(t_0 + h) = M(t_0) + h^p\vec u + h^q\vec v + o(h^q)$ avec des DL.
>
> **Branches infinies** (quand $t \to t_0$, avec $t_0$ fini ou infini) :
> - $x \to \pm\infty$ et $y \to b$ : asymptote horizontale $y = b$ ; $x \to a$ et $y \to \pm\infty$ : asymptote verticale $x = a$ ;
> - $x, y \to \pm\infty$ : on étudie $\frac yx$. Si $\frac yx \to a$ et $y - ax \to b$, la droite $y = ax + b$ est asymptote, et le signe de $y - (ax + b)$ donne la position. Si $\frac yx \to 0$ ou $\pm\infty$, ou si $y - ax \to \pm\infty$, c'est une branche parabolique.
>
> **Plan d'étude** : domaine, réduction, variations de $x$ et de $y$ dans un même tableau, points singuliers, branches infinies, points multiples, tracé.
>
> **Coordonnées polaires** : $M(\theta) = r(\theta)\vec u_\theta$ avec $\vec u_\theta = (\cos\theta, \sin\theta)$ et $\vec v_\theta = (-\sin\theta, \cos\theta)$. Alors $M'(\theta) = r'(\theta)\vec u_\theta + r(\theta)\vec v_\theta$. Si $r(\theta_0) = 0$, la tangente à l'origine est la droite d'angle polaire $\theta_0$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 8 d'Exo7 Analyse, avec des corrigés rédigés pour toi.*

**§ 1 — Notions de base**

### Exercice 1 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 1, n° 2.*

Pour la courbe de Lissajous définie par $x(t) = \sin(2t)$ et $y(t) = \sin(3t)$, réduire au maximum l'intervalle d'étude, et montrer que la courbe est symétrique par rapport à l'axe $(Ox)$. Exprimer cette symétrie en fonction de $s_O$ (symétrie de centre $O$) et de $s_{(Oy)}$.

> [!tip]- Indication
> Comparer $M(t)$ à $M(-t)$, à $M(\pi - t)$ et à $M(\pi + t)$.

> [!success]- Corrigé
> $x$ et $y$ sont $2\pi$-périodiques : on étudie d'abord sur $[-\pi, \pi]$.
> - $M(-t) = \big(-x(t), -y(t)\big)$ : symétrie $s_O$. On se ramène à $[0, \pi]$.
> - $x(\pi - t) = \sin(2\pi - 2t) = -x(t)$ et $y(\pi - t) = \sin(3\pi - 3t) = \sin(3t) = y(t)$ : symétrie $s_{(Oy)}$. On se ramène à $\big[0, \frac\pi2\big]$.
>
> On trace l'arc pour $t \in \big[0, \frac\pi2\big]$, on le complète par $s_{(Oy)}$, puis par $s_O$. Enfin $M(\pi + t) = \big(x(t), -y(t)\big)$ : la courbe est symétrique par rapport à $(Ox)$. Comme $\pi + t = \pi - (-t)$, cette symétrie est la composée des deux autres : $s_{(Ox)} = s_{(Oy)} \circ s_O$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 1, n° 3.*

Trouver les symétries et les points multiples de la courbe définie par $x(t) = \frac{1 - t^2}{1 + t^2}$ et $y(t) = t\frac{1 - t^2}{1 + t^2}$.

> [!success]- Corrigé
> $M(-t) = \big(x(t), -y(t)\big)$ : la courbe est symétrique par rapport à $(Ox)$, et on peut l'étudier sur $[0, +\infty[$.
>
> Points multiples : si $M(t) = M(u)$ avec $t \neq u$, l'égalité des abscisses donne $t^2 = u^2$ (car $x \mapsto \frac{1 - x}{1 + x}$ est injective sur $[0, +\infty[$), donc $u = -t$ avec $t \neq 0$. Alors $y(t) = y(-t) = -y(t)$, donc $y(t) = 0$, soit $t(1 - t^2) = 0$, et $t = \pm 1$. Le seul point multiple est $M(1) = M(-1) = O$, point double.

> [!warning]- À surveiller
> - Dans $M(t) = M(u)$, on peut toujours mettre $(t - u)$ en facteur, puis le simplifier puisque $t \neq u$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 1, n° 4 et 5.*

1. Trouver un intervalle d'étude pour l'astroïde définie par $x(t) = \cos^3t$, $y(t) = \sin^3t$.
2. Trouver un intervalle d'étude pour la cycloïde définie par $x(t) = r(t - \sin t)$, $y(t) = r(1 - \cos t)$ avec $r > 0$. Montrer que la cycloïde n'a pas de point multiple.

> [!success]- Corrigé
> 1. Période $2\pi$. $M(-t) = (x, -y)$ : symétrie d'axe $(Ox)$. $M(\pi - t) = (-x, y)$ : axe $(Oy)$. $M\big(\frac\pi2 - t\big) = (y, x)$ : droite $y = x$. On étudie sur $\big[0, \frac\pi4\big]$, puis on applique successivement les symétries d'axes $y = x$, $(Oy)$ et $(Ox)$.
> 2. $M(t + 2\pi) = M(t) + (2\pi r, 0)$ : on étudie sur une période, puis on translate. $M(-t) = (-x, y)$ : symétrie d'axe $(Oy)$. On étudie donc sur $[0, \pi]$.
>
> Si $M(t) = M(u)$, alors $t - \sin t = u - \sin u$. Or $\varphi(t) = t - \sin t$ a pour dérivée $1 - \cos t \geqslant 0$, qui ne s'annule qu'en des points isolés : $\varphi$ est strictement croissante, donc injective, et $t = u$. Pas de point multiple.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Tangente à une courbe paramétrée**

### Exercice 4 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 2, n° 1.*

Soit la courbe définie par $x(t) = t^5 - 4t^3$, $y(t) = t^2$. Calculer le vecteur dérivé en chaque point. Déterminer le point singulier. Calculer une équation de la tangente au point $(3, 1)$, puis les équations des deux tangentes au point $(0, 4)$.

> [!success]- Corrigé
> $M'(t) = (5t^4 - 12t^2, 2t)$. Il s'annule seulement en $t = 0$ : le point singulier est $M(0) = O$.
>
> $(3, 1)$ : $y = 1$ donne $t = \pm 1$, et $x(-1) = -1 + 4 = 3$, donc $t = -1$. $M'(-1) = (-7, -2)$, et la tangente a pour équation $y - 1 = \frac27(x - 3)$.
>
> $(0, 4)$ : $y = 4$ donne $t = \pm 2$, et $x(2) = x(-2) = 0$. C'est un point double. $M'(2) = (32, 4)$ et $M'(-2) = (32, -4)$ : les deux tangentes sont $y = 4 + \frac x8$ et $y = 4 - \frac x8$.

> [!warning]- À surveiller
> - Un point du plan peut correspondre à plusieurs valeurs de $t$ : on cherche **toutes** les valeurs du paramètre avant de parler de « la » tangente.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★
*Exo7 Analyse, chapitre 8, mini-exercices du § 2, n° 2 à 4.*

1. Soit $f$ une fonction dérivable de $D \subset \mathbb{R}$ dans $\mathbb{R}^2$. Calculer la dérivée de $t \mapsto \|f(t)\|^2$.
2. Calculer le vecteur dérivé de l'astroïde $x(t) = \cos^3t$, $y(t) = \sin^3t$. Quels sont les points singuliers ? Donner une expression simple de la pente de la tangente en un point régulier.
3. Calculer le vecteur dérivé de la cycloïde $x(t) = r(t - \sin t)$, $y(t) = r(1 - \cos t)$.

> [!success]- Corrigé
> 1. $\|f\|^2 = x^2 + y^2$ a pour dérivée $2xx' + 2yy' = 2\langle f \mid f' \rangle$.
> 2. $M'(t) = (-3\cos^2t\sin t, 3\sin^2t\cos t) = 3\sin t\cos t\,(-\cos t, \sin t)$. Il s'annule si et seulement si $\sin t\cos t = 0$, soit $t \in \frac\pi2\mathbb{Z}$ : les points singuliers sont $(\pm 1, 0)$ et $(0, \pm 1)$. Ailleurs, la tangente est dirigée par $(-\cos t, \sin t)$, de pente $-\tan t$.
> 3. $M'(t) = r(1 - \cos t, \sin t)$, nul si et seulement si $t \in 2\pi\mathbb{Z}$.

> [!warning]- À surveiller
> - Pour la 1, si $\|f\|$ est constante, on obtient $f \perp f'$ : la tangente au cercle est orthogonale au rayon.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Points singuliers et branches infinies**

### Exercice 6 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 3, n° 1.*

Déterminer la tangente et le type du point singulier à l'origine dans chacun des cas suivants :
1. $(t^5, t^3 + t^4)$
2. $(t^2 - t^3, t^2 + t^3)$
3. $(t^2 + t^3, t^4)$
4. $(t^3, t^6 + t^7)$

> [!tip]- Indication
> Écrire $M(t) = t^p\vec u + t^q\vec v + \cdots$ en regroupant les termes par puissance de $t$.

> [!success]- Corrigé
> 1. $M(t) = t^3(0, 1) + t^4(0, 1) + t^5(1, 0)$ : $p = 3$ et $q = 5$ ($t^4(0, 1)$ est colinéaire à $(0, 1)$). Tangente $(Oy)$, point d'**inflexion**.
> 2. $M(t) = t^2(1, 1) + t^3(-1, 1)$ : $p = 2$, $q = 3$. Tangente $y = x$, **rebroussement de première espèce**.
> 3. $M(t) = t^2(1, 0) + t^3(1, 0) + t^4(0, 1)$ : $p = 2$, $q = 4$. Tangente $(Ox)$, **rebroussement de seconde espèce**.
> 4. $M(t) = t^3(1, 0) + t^6(0, 1) + t^7(0, 1)$ : $p = 3$, $q = 6$. Tangente $(Ox)$, point d'**allure ordinaire**.

> [!warning]- À surveiller
> - $q$ est le premier exposant dont le vecteur n'est **pas colinéaire** au premier : dans le 1, le terme en $t^4$ ne compte pas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 3, n° 2 et 3.*

1. Trouver les branches infinies de la courbe définie par $x(t) = 1 - \frac{1}{1 + t^2}$, $y(t) = t$. Déterminer l'asymptote et la position de la courbe par rapport à elle.
2. Mêmes questions pour la courbe définie par $x(t) = \frac1t + \frac{1}{t - 1}$, $y(t) = \frac{1}{t - 1}$.

> [!success]- Corrigé
> 1. Seule branche infinie : $t \to \pm\infty$, avec $x \to 1$ et $y \to \pm\infty$. Asymptote verticale $x = 1$. Comme $x(t) - 1 = -\frac{1}{1 + t^2} < 0$, la courbe est à gauche de l'asymptote.
> 2. Domaine : $t \neq 0, 1$. Quand $t \to \pm\infty$, $M(t) \to O$ : pas de branche infinie.
>    - $t \to 0$ : $x \to \pm\infty$ et $y \to -1$, asymptote horizontale $y = -1$. On a $y + 1 = \frac{t}{t - 1}$ : pour $t \to 0^+$, $x \to +\infty$ et la courbe est en dessous ; pour $t \to 0^-$, $x \to -\infty$ et elle est au-dessus.
>    - $t \to 1$ : $x$ et $y$ sont infinis, $\frac yx \to 1$ et $y - x = -\frac1t \to -1$, asymptote $y = x - 1$. On a $y - (x - 1) = \frac{t - 1}{t}$ : pour $t \to 1^+$, $y \to +\infty$ et la courbe est au-dessus ; pour $t \to 1^-$, $y \to -\infty$ et elle est en dessous.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 3, n° 4 et 5.*

1. Déterminer le type des points singuliers de l'astroïde $x(t) = \cos^3t$, $y(t) = \sin^3t$. Pourquoi l'astroïde n'a-t-elle pas de branche infinie ?
2. Déterminer le type des points singuliers de la cycloïde $x(t) = r(t - \sin t)$, $y(t) = r(1 - \cos t)$. Pourquoi la cycloïde n'a-t-elle pas d'asymptote ?

> [!success]- Corrigé
> 1. En $t = 0$ : $\cos^3t = 1 - \frac32t^2 + o(t^3)$ et $\sin^3t = t^3 + o(t^3)$, donc $M(t) = M(0) + t^2\big(-\frac32, 0\big) + t^3(0, 1) + o(t^3)$. Ainsi $p = 2$, $q = 3$ : **rebroussement de première espèce**, tangente $(Ox)$. Par les symétries, les quatre points singuliers sont de ce type. Pas de branche infinie : $x$ et $y$ sont bornées (par $1$).
> 2. En $t = 0$ : $r(t - \sin t) = \frac r6t^3 + o(t^3)$ et $r(1 - \cos t) = \frac r2t^2 + o(t^3)$, donc $M(t) = t^2\big(0, \frac r2\big) + t^3\big(\frac r6, 0\big) + o(t^3)$ : **rebroussement de première espèce**, tangente verticale. De même en tout $2k\pi$ (translation). Pas d'asymptote : quand $t \to \pm\infty$, $x \to \pm\infty$, mais $y$ oscille entre $0$ et $2r$ sans limite, et $\frac yx \to 0$. Une asymptote serait horizontale, ce qui exigerait que $y$ ait une limite.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Plan d'étude d'une courbe paramétrée**

### Exercice 9 ★★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 4, n° 1.*

Faire une étude complète de la courbe définie par $x(t) = \tan\big(\frac t3\big)$, $y(t) = \sin t$, et décrire son tracé.

> [!tip]- Indication
> La courbe est $6\pi$-périodique. Comparer $M(-t)$ et $M(3\pi - t)$ à $M(t)$ : on peut se limiter à $\big[0, \frac{3\pi}{2}\big[$.

> [!success]- Corrigé
> **Domaine** : $\frac t3 \neq \frac\pi2 + k\pi$, soit $t \neq \frac{3\pi}{2} + 3k\pi$. $x$ est $3\pi$-périodique et $y$ est $2\pi$-périodique : la courbe est $6\pi$-périodique.
>
> **Réduction** : $M(-t) = (-x, -y)$, symétrie de centre $O$. $x(3\pi - t) = \tan\big(\pi - \frac t3\big) = -x(t)$ et $y(3\pi - t) = y(t)$ : symétrie d'axe $(Oy)$. On étudie sur $\big[0, \frac{3\pi}{2}\big[$, puis on complète par $s_{(Oy)}$ (ce qui donne $\big]\frac{3\pi}{2}, 3\pi\big]$) et par $s_O$ (ce qui donne $[-3\pi, 0]$) : une période entière.
>
> **Variations** sur $\big[0, \frac{3\pi}{2}\big[$ : $x'(t) = \frac13\big(1 + \tan^2\frac t3\big) > 0$, donc $x$ croît de $0$ à $+\infty$ ; $y' = \cos t$, donc $y$ croît de $0$ à $1$ sur $\big[0, \frac\pi2\big]$, puis décroît de $1$ à $-1$. Aucun point singulier.
>
> **Points remarquables** :
> - $t = 0$ : $O$, avec une tangente de pente $\frac{y'(0)}{x'(0)} = 3$ ;
> - $t = \frac\pi2$ : $\big(\frac{1}{\sqrt3}, 1\big)$, avec une tangente horizontale ;
> - $t = \pi$ : $(\sqrt3, 0)$, avec une tangente de pente $\frac{-1}{4/3} = -\frac34$.
>
> **Branche infinie** : quand $t \to \frac{3\pi}{2}^-$, $x \to +\infty$ et $y \to -1$ : asymptote horizontale $y = -1$, et la courbe est au-dessus car $y + 1 = 1 + \sin t \geqslant 0$.
>
> **Tracé** : de $O$, la courbe monte jusqu'à $\big(\frac{1}{\sqrt3}, 1\big)$, redescend en coupant $(Ox)$ en $(\sqrt3, 0)$, puis s'approche de l'asymptote $y = -1$ par au-dessus quand $x \to +\infty$. On complète par les symétries d'axe $(Oy)$ et de centre $O$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Courbes en polaires**

### Exercice 10 ★
*Exo7 Analyse, chapitre 8, mini-exercices du § 5, n° 2 et 3, et du § 6, n° 2.*

1. Montrer que la courbe polaire $r = \frac{1}{\cos\theta + 2\sin\theta}$ est une droite, que l'on déterminera. Même question avec $r = \frac{1}{\cos(\theta - \frac\pi4)}$.
2. Montrer que la courbe polaire $r = \cos\theta$ est un cercle, que l'on déterminera.
3. Soit la courbe polaire $r = \cos\theta + \sin\theta$. Montrer qu'on peut se limiter à $\big[-\frac\pi4, \frac\pi4\big]$ comme domaine d'étude. Reconnaître la courbe.

> [!success]- Corrigé
> 1. Avec $x = r\cos\theta$ et $y = r\sin\theta$ : $r\cos\theta + 2r\sin\theta = 1$ donne la droite $x + 2y = 1$. De même, $r\cos\big(\theta - \frac\pi4\big) = \frac{x + y}{\sqrt2} = 1$ donne la droite $x + y = \sqrt2$.
> 2. $r^2 = r\cos\theta$ donne $x^2 + y^2 = x$ : cercle de centre $\big(\frac12, 0\big)$ et de rayon $\frac12$. Réciproquement, tout point de ce cercle s'obtient ($O$ pour $\theta = \frac\pi2$).
> 3. $r(\theta + \pi) = -r(\theta)$, donc $M(\theta + \pi) = -r(\theta)\vec u_{\theta + \pi} = r(\theta)\vec u_\theta = M(\theta)$ : un intervalle de longueur $\pi$ suffit, par exemple $\big[-\frac\pi4, \frac{3\pi}{4}\big]$. De plus $r\big(\frac\pi2 - \theta\big) = r(\theta)$ : $M\big(\frac\pi2 - \theta\big)$ est le symétrique de $M(\theta)$ par rapport à la droite $y = x$. On étudie sur $\big[-\frac\pi4, \frac\pi4\big]$, puis on complète par cette symétrie. La courbe est le cercle $x^2 + y^2 = x + y$, de centre $\big(\frac12, \frac12\big)$ et de rayon $\frac{1}{\sqrt2}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7 Analyse, chapitre 8, mini-exercices du § 5, n° 1, et du § 6, n° 1.*

1. Si la fonction $\theta \mapsto r(\theta)$ est $\pi$-périodique, comment limiter l'étude à un intervalle de longueur $\pi$ ? Et si de plus $r$ est impaire ?
2. Soit la courbe polaire $r = \cos^2\theta$. Quand la tangente en $M(\theta)$ est-elle perpendiculaire à $\vec u_\theta$ ? Quelle est la tangente à l'origine ? En quels points la tangente est-elle horizontale ?

> [!success]- Corrigé
> 1. $M(\theta + \pi) = r(\theta)\vec u_{\theta + \pi} = -M(\theta)$ : on étudie sur un intervalle de longueur $\pi$, puis on complète par la symétrie de centre $O$. Si de plus $r$ est impaire, $M(-\theta) = -r(\theta)\vec u_{-\theta} = r(\theta)(-\cos\theta, \sin\theta)$ est le symétrique de $M(\theta)$ par rapport à $(Oy)$ : on étudie sur $\big[0, \frac\pi2\big]$, puis on applique $s_{(Oy)}$ et enfin $s_O$.
> 2. $M'(\theta) = r'\vec u_\theta + r\vec v_\theta$ avec $r' = -\sin(2\theta)$. La tangente est perpendiculaire à $\vec u_\theta$ si et seulement si $r' = 0$ et $r \neq 0$, soit $\theta \in \pi\mathbb{Z}$ : aux points $(1, 0)$ et $(-1, 0)$ (pour $\theta = \pi$, $M = 1 \cdot \vec u_\pi$). La courbe passe par $O$ quand $\cos\theta = 0$, soit $\theta = \frac\pi2 + k\pi$ : la tangente à l'origine est $(Oy)$. Enfin $y = \cos^2\theta\sin\theta$, et
> $$\frac{dy}{d\theta} = \cos\theta\,(\cos^2\theta - 2\sin^2\theta).$$
>       En dehors de $O$, $y' = 0$ équivaut à $\tan^2\theta = \frac12$, soit $\cos^2\theta = \frac23$. Les tangentes horizontales sont aux quatre points $\big(\pm\frac23\sqrt{\frac23}, \pm\frac{2}{3\sqrt3}\big)$ (on vérifie que $x' \neq 0$ en ces points).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Courbes paramétrées » (fic00112), exercices choisis : les grands classiques, l'étude locale et les équations cartésiennes. Les exercices de pur tracé (n° 2 en entier, n° 5) et les problèmes de trajectoires (n° 3, n° 7) sont laissés de côté.*

**§ A — Quelques grands classiques**

### Exercice 12 ★★
*Exo7, fiche « Courbes paramétrées », exercice 1, question 1.*

Soit $a > 0$ et l'astroïde $x = a\cos^3t$, $y = a\sin^3t$.
1. Étudier et construire la courbe.
2. Pour $t \in \big]0, \frac\pi2\big[$, on note $A(t)$ et $B(t)$ les points d'intersection de la tangente en $M(t)$ avec $(Ox)$ et $(Oy)$. Calculer la longueur $A(t)B(t)$.

> [!success]- Corrigé
> 1. Comme pour $a = 1$ : on étudie sur $\big[0, \frac\pi4\big]$, où $x$ décroît de $a$ à $\frac{a}{2\sqrt2}$ et $y$ croît de $0$ à $\frac{a}{2\sqrt2}$. Points de rebroussement de première espèce en $(\pm a, 0)$ et $(0, \pm a)$, tangents aux axes. La courbe est une étoile à quatre branches, inscrite dans le carré $[-a, a]^2$.
> 2. La tangente en $M(t)$ est dirigée par $(-\cos t, \sin t)$. Elle a pour équation $x\sin t + y\cos t = a\sin t\cos t$, car $M(t)$ la vérifie :
> $$a\cos^3t\sin t + a\sin^3t\cos t = a\sin t\cos t\,(\cos^2t + \sin^2t) = a\sin t\cos t.$$
>       Avec $y = 0$, on obtient $A(t) = (a\cos t, 0)$ ; avec $x = 0$, $B(t) = (0, a\sin t)$. Donc $A(t)B(t) = \sqrt{a^2\cos^2t + a^2\sin^2t} = a$ : la longueur est **constante**.

> [!warning]- À surveiller
> - Pour écrire une tangente dirigée par $(\alpha, \beta)$ au point $(x_0, y_0)$, on écrit $\beta(x - x_0) - \alpha(y - y_0) = 0$. Simplifier le vecteur directeur avant (ici, diviser par $3a\sin t\cos t$) allège tout.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Courbes paramétrées », exercice 1, question 2.*

1. Un cercle $(C)$ de rayon $R > 0$ roule sans glisser sur l'axe $(Ox)$, au-dessus de lui. On note $I$ son point de contact avec $(Ox)$, $\Omega$ son centre, et $M$ un point fixé du cercle, qui est en $O$ au départ. On pose $t = (\overrightarrow{\Omega M}, \overrightarrow{\Omega I})$. Déterminer une paramétrisation de la courbe décrite par $M$.
2. Étudier et construire l'arc $x = R(t - \sin t)$, $y = R(1 - \cos t)$.

> [!success]- Corrigé
> 1. Rouler sans glisser signifie que la longueur $OI$ est égale à la longueur de l'arc $IM$, soit $Rt$. Donc $I = (Rt, 0)$ et $\Omega = (Rt, R)$. Le vecteur $\overrightarrow{\Omega M}$ fait l'angle $-t$ avec $\overrightarrow{\Omega I} = (0, -R)$, d'où $\overrightarrow{\Omega M} = (-R\sin t, -R\cos t)$ et
> $$M(t) = \big(R(t - \sin t), R(1 - \cos t)\big).$$
> 2. On étudie sur $[0, \pi]$, puis on applique la symétrie d'axe $(Oy)$ et les translations de vecteur $(2\pi R, 0)$. Sur $[0, \pi]$, $x' = R(1 - \cos t) \geqslant 0$ et $y' = R\sin t \geqslant 0$ : $x$ croît de $0$ à $\pi R$ et $y$ de $0$ à $2R$. En $t = \pi$, la tangente est horizontale (point le plus haut, $(\pi R, 2R)$). La pente vaut $\frac{\sin t}{1 - \cos t} = \frac{\cos(t/2)}{\sin(t/2)}$, qui tend vers $+\infty$ en $0^+$ : en $t = 0$, rebroussement de première espèce à tangente verticale. La courbe est une suite d'arches de hauteur $2R$ et de largeur $2\pi R$, posées sur $(Ox)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★★
*Exo7, fiche « Courbes paramétrées », exercice 1, question 4, et exercice 6, question 3.*

On considère la lemniscate de Bernoulli $x(t) = \frac{t}{1 + t^4}$, $y(t) = \frac{t^3}{1 + t^4}$, $t \in \mathbb{R}$.
1. Comparer $M(-t)$ et $M\big(\frac1t\big)$ à $M(t)$, et en déduire un intervalle d'étude.
2. Étudier les variations sur cet intervalle et construire la courbe.
3. Montrer que le support de la courbe est l'ensemble des points vérifiant $(x^2 + y^2)^2 = xy$.

> [!success]- Corrigé
> 1. $M(-t) = -M(t)$ : symétrie de centre $O$. Pour $t \neq 0$, $x\big(\frac1t\big) = \frac{1/t}{1 + 1/t^4} = \frac{t^3}{t^4 + 1} = y(t)$ et de même $y\big(\frac1t\big) = x(t)$ : symétrie d'axe $y = x$, qui échange $]0, 1]$ et $[1, +\infty[$. On étudie sur $[0, 1]$.
> 2. $x'(t) = \frac{1 - 3t^4}{(1 + t^4)^2}$ et $y'(t) = \frac{t^2(3 - t^4)}{(1 + t^4)^2}$. Sur $[0, 1]$, $y' \geqslant 0$, et $x' > 0$ avant $t_0 = 3^{-1/4}$, $x' < 0$ après. Points remarquables :
>    - $t = 0$ : $O$, point régulier ($x'(0) = 1$), avec une tangente horizontale ;
>    - $t = t_0$ : tangente verticale, à l'abscisse maximale $x = \frac34\,3^{-1/4}$ ;
>    - $t = 1$ : $\big(\frac12, \frac12\big)$, avec $M'(1) = \big(-\frac12, \frac12\big)$, donc une tangente perpendiculaire à la droite $y = x$.
>    - tracé : quand $t \to +\infty$, $M(t) \to O$. Par les deux symétries, on obtient une boucle dans le premier quadrant, symétrique par rapport à $y = x$, et son image par $s_O$ dans le troisième quadrant : un « huit » couché le long de la droite $y = x$.
> 3. $x^2 + y^2 = \frac{t^2(1 + t^4)}{(1 + t^4)^2} = \frac{t^2}{1 + t^4}$, donc $(x^2 + y^2)^2 = \frac{t^4}{(1 + t^4)^2} = xy$ : le support est inclus dans la courbe d'équation $(x^2 + y^2)^2 = xy$. Réciproquement, soit $(x, y) \neq O$ avec $(x^2 + y^2)^2 = xy$. Alors $xy > 0$. On pose $t = \operatorname{sgn}(x)\sqrt{y/x}$, de sorte que $t^2 = \frac yx$ et $y = t^2x$. L'équation devient $x^4(1 + t^4)^2 = t^2x^2$, d'où $|x|(1 + t^4) = |t|$. Comme $x$ et $t$ ont le même signe, $x = \frac{t}{1 + t^4}$, puis $y = \frac{t^3}{1 + t^4}$. Enfin $O = M(0)$.

> [!warning]- À surveiller
> - Une égalité vérifiée par $x(t)$ et $y(t)$ donne seulement une **inclusion** du support dans la courbe cartésienne. L'égalité des deux ensembles demande la réciproque.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Étude locale et branches infinies**

### Exercice 15 ★★
*Exo7, fiche « Courbes paramétrées », exercice 2, question 7.*

Soit la courbe $x = \frac{t^3}{1 + 3t}$, $y = \frac{3t^2}{1 + 3t}$.
1. Étudier le point singulier.
2. Étudier les branches infinies.
3. Dresser le tableau de variations de $x$ et de $y$.

> [!success]- Corrigé
> Pour $t \neq -\frac13$ : $x'(t) = \frac{3t^2(1 + 2t)}{(1 + 3t)^2}$ et $y'(t) = \frac{3t(2 + 3t)}{(1 + 3t)^2}$.
> 1. $M'(t) = \vec 0$ seulement pour $t = 0$, au point $O$. Près de $0$, $x = t^3 + o(t^3)$ et $y = 3t^2 - 9t^3 + o(t^3)$, donc $M(t) = t^2(0, 3) + t^3(1, -9) + o(t^3)$ : $p = 2$, $q = 3$, rebroussement de première espèce, tangente $(Oy)$.
> 2. Branches infinies :
>    - $t \to -\frac13$ : $x$ et $y$ sont infinis, $\frac yx = \frac3t \to -9$ et $y + 9x = \frac{3t^2(1 + 3t)}{1 + 3t} = 3t^2 \to \frac13$. Asymptote $y = -9x + \frac13$. Comme $y - (-9x + \frac13) = 3t^2 - \frac13$, la courbe est en dessous de l'asymptote pour $t$ proche de $-\frac13$ avec $|t| < \frac13$, et au-dessus de l'autre côté.
>    - $t \to \pm\infty$ : $x \sim \frac{t^2}{3} \to +\infty$ et $y \sim t \to \pm\infty$, avec $\frac yx \to 0$ : branche parabolique de direction $(Ox)$.
> 3. Signes : $x'$ a le signe de $1 + 2t$ (et s'annule en $0$), $y'$ celui de $t(2 + 3t)$. Valeurs remarquables :
>    - $t = -\frac23$ : $y' = 0$, tangente horizontale en $\big(\frac{8}{27}, -\frac43\big)$ ;
>    - $t = -\frac12$ : $x' = 0$, tangente verticale en $\big(\frac14, -\frac32\big)$ ;
>    - sur $]-\infty, -\frac23]$, $x$ décroît et $y$ croît ; sur $[-\frac23, -\frac12]$, $x$ et $y$ décroissent ; sur $[-\frac12, -\frac13[$, $x$ croît et $y$ décroît ;
>    - sur $]-\frac13, 0]$, $x$ croît de $-\infty$ à $0$ et $y$ décroît de $+\infty$ à $0$ ; sur $[0, +\infty[$, $x$ et $y$ croissent.

> [!warning]- À surveiller
> - Pour une asymptote oblique, on calcule $y - ax$ **sous forme simplifiée** : ici, la factorisation par $1 + 3t$ évite tout DL.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★★
*Exo7, fiche « Courbes paramétrées », exercice 2, question 8.*

Soit la courbe $x = t^2 + t^3$, $y = t^2 + t^3 - 2t^4 - 2t^5$.
1. Montrer que $y = x(1 - 2t^2)$.
2. Montrer que $O$ est le seul point multiple de la courbe, et préciser les valeurs de $t$ correspondantes.
3. Étudier la courbe au voisinage de $O$ pour chacune de ces valeurs.

> [!success]- Corrigé
> 1. $t^4 + t^5 = t^2(t^2 + t^3) = t^2x$, donc $y = x - 2t^2x = x(1 - 2t^2)$.
> 2. $x = t^2(1 + t)$ s'annule pour $t = 0$ et $t = -1$, et alors $y = 0$ : $M(0) = M(-1) = O$. Si $M(t) = M(u)$ avec $t \neq u$ et $x(t) \neq 0$, alors $1 - 2t^2 = 1 - 2u^2$, donc $u = -t$, puis $t^2(1 + t) = t^2(1 - t)$ donne $t = 0$ : contradiction. $O$ est le seul point multiple (point double).
> 3. Au voisinage de $O$ :
>    - $t = 0$ : $M(t) = t^2(1, 1) + t^3(1, 1) + t^4(0, -2) + o(t^4)$. Donc $p = 2$, $q = 4$ : rebroussement de **seconde espèce**, tangente $y = x$.
>    - $t = -1$ : $x'(-1) = -2 + 3 = 1$ et $y'(-1) = -2 + 3 + 8 - 10 = -1$ : point régulier, tangente $y = -x$.
>    - les deux branches passent donc par $O$ avec des tangentes perpendiculaires.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★★
*Exo7, fiche « Courbes paramétrées », exercice 4.*

Trouver les droites à la fois tangentes et normales à l'arc $x = 3t^2$, $y = 4t^3$.

> [!tip]- Indication
> Chercher $t$ et $s$ tels que la tangente en $M(t)$ passe par $M(s)$ et soit orthogonale à la tangente en $M(s)$.

> [!success]- Corrigé
> $M'(t) = (6t, 12t^2) = 6t(1, 2t)$ : pour $t \neq 0$, la tangente en $M(t)$ est dirigée par $(1, 2t)$ ($O$ est un point singulier, où la tangente est $(Ox)$ ; elle n'est normale nulle part car $(Ox)$ ne recoupe pas l'arc). La tangente en $M(t)$ est normale en $M(s)$ ($s \neq t$, $s \neq 0$) si et seulement si :
> - $(1, 2t) \perp (1, 2s)$, soit $1 + 4ts = 0$ ;
> - $M(s)$ est sur la tangente en $M(t)$ : $2t(3s^2 - 3t^2) - (4s^3 - 4t^3) = 0$. En factorisant par $s - t \neq 0$ : $6t(s + t) - 4(s^2 + st + t^2) = 0$, soit $t^2 + ts - 2s^2 = 0$, c'est-à-dire $(t - s)(t + 2s) = 0$, donc $t = -2s$.
>
> Avec $s = -\frac t2$, la première condition donne $1 - 2t^2 = 0$, soit $t = \pm\frac{1}{\sqrt2}$. Pour $t = \frac{1}{\sqrt2}$, $M(t) = \big(\frac32, \sqrt2\big)$ et la droite a pour pente $2t = \sqrt2$. Les deux droites cherchées sont
> $$y = \sqrt2\Big(x - \frac12\Big) \qquad \text{et} \qquad y = -\sqrt2\Big(x - \frac12\Big).$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Équations cartésiennes**

### Exercice 18 ★
*Exo7, fiche « Courbes paramétrées », exercice 6, questions 1 et 2.*

Trouver une équation cartésienne du support des arcs suivants :
1. $x = t^2$, $y = -t^2$
2. $x = t^2$, $y = t^3$

> [!success]- Corrigé
> 1. $y = -x$ avec $x = t^2 \geqslant 0$ : le support est la **demi-droite** $\{(x, -x) \mid x \geqslant 0\}$, et non la droite entière.
> 2. $y^2 = t^6 = x^3$. Réciproquement, si $y^2 = x^3$, alors $x \geqslant 0$ ; on pose $t = \frac yx$ si $x \neq 0$ (alors $t^2 = \frac{y^2}{x^2} = x$ et $t^3 = tx = y$), et $t = 0$ pour $O$. Le support est la courbe $y^2 = x^3$ (parabole semi-cubique).

> [!warning]- À surveiller
> - Éliminer $t$ donne une équation, mais le support peut n'être qu'une **partie** de la courbe obtenue (ici, une demi-droite) : il faut toujours étudier la réciproque.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Un sujet antérieur à 2022 : les courbes de Bézier (2020), qui servent à tracer les polices de caractères et les carrosseries. Les polynômes de Bernstein de la partie B de ce sujet ont déjà été travaillés dans un TD précédent.*

**CAPES 2020, épreuve 1, problème 2, partie C : courbes de Bézier (questions VIII à X).** Sujet complet : [[20 - Annales PDF/2020 - Épreuve 1.pdf|2020, épreuve 1]], pages 5 et 6. Pour $n \in \mathbb{N}$ et $k \in [\![0, n]\!]$, le polynôme de Bernstein est $B_{n,k}(X) = \binom nkX^k(1 - X)^{n-k}$. On admet les résultats de la partie B : $B_{n,k}(t) \geqslant 0$ sur $[0, 1]$, $\sum_{k=0}^n B_{n,k}(t) = 1$, $B_{n,k}(1 - t) = B_{n,n-k}(t)$, et $B_{n,k}$ atteint son maximum sur $[0, 1]$ en $\frac kn$. Soit $n \geqslant 1$ et $P_0, \ldots, P_n$ des points du plan $\mathcal{P}$. L'ensemble des points $M(t) = \operatorname{bar}\big((P_0, B_{n,0}(t)), \ldots, (P_n, B_{n,n}(t))\big)$, pour $t \in [0, 1]$, est la **courbe de Bézier** $\Gamma\big((P_0, \ldots, P_n)\big)$ de points de contrôle $P_0, \ldots, P_n$.

### Exercice 19 ★★ (annale 2020, épreuve 1, questions VIII à X)
1. (VIII)
   - (1.1) Montrer que, pour $t \in [0, 1]$, $M(t)$ est bien défini.
   - (1.2) Montrer que $\overrightarrow{OM(t)} = \sum_{k=0}^n B_{n,k}(t)\overrightarrow{OP_k}$.
   - (1.3) Démontrer que $P_0$ et $P_n$ appartiennent à la courbe.
2. (IX) Soit $\Gamma'$ la courbe de Bézier de points de contrôle $(P_n, P_{n-1}, \ldots, P_0)$, de point courant $N(t)$.
   - (2.1) Montrer que $M(t) = N(1 - t)$ pour tout $t \in [0, 1]$.
   - (2.2) Que peut-on en déduire pour $\Gamma$ et $\Gamma'$ ?
3. (X) Montrer que la courbe de Bézier de points de contrôle $(P_0, P_1)$ est le segment $[P_0, P_1]$.

> [!success]- Corrigé
> 1. (VIII.1) La somme des coefficients vaut $\sum_k B_{n,k}(t) = \big(t + (1 - t)\big)^n = 1 \neq 0$ : le barycentre existe.
>
>    (VIII.2) Par définition du barycentre, $\overrightarrow{OM(t)} = \frac{1}{\sum_k B_{n,k}(t)}\sum_k B_{n,k}(t)\overrightarrow{OP_k}$, et le dénominateur vaut $1$.
>
>    (VIII.3) $B_{n,0}(0) = 1$ et $B_{n,k}(0) = 0$ pour $k \geqslant 1$, donc $M(0) = P_0$. De même $M(1) = P_n$.
> 2. (IX.1) $N(1 - t) = \operatorname{bar}\big((P_{n-j}, B_{n,j}(1 - t))\big)_j = \operatorname{bar}\big((P_{n-j}, B_{n,n-j}(t))\big)_j$. En posant $k = n - j$, on obtient $\operatorname{bar}\big((P_k, B_{n,k}(t))\big)_k = M(t)$.
>
>    (IX.2) $t \mapsto 1 - t$ est une bijection de $[0, 1]$ : $\Gamma = \Gamma'$, parcourue en sens inverse.
> 3. (X) $B_{1,0}(t) = 1 - t$ et $B_{1,1}(t) = t$, donc $\overrightarrow{OM(t)} = (1 - t)\overrightarrow{OP_0} + t\overrightarrow{OP_1}$ : quand $t$ décrit $[0, 1]$, $M(t)$ décrit le segment $[P_0, P_1]$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Même problème, partie C (questions XI à XIII).** Même sujet, page 6.

### Exercice 20 ★★★ (annale 2020, épreuve 1, questions XI à XIII)
1. (XI) On suppose $P_0 \neq P_1$ et $P_{n-1} \neq P_n$. Montrer que $n\overrightarrow{P_0P_1}$ est un vecteur tangent en $P_0$ à $\Gamma\big((P_0, \ldots, P_n)\big)$, et préciser un vecteur tangent en $P_n$.
2. (XII) Soit $g$ une application affine du plan. Montrer que l'image par $g$ de la courbe $\Gamma$ est une courbe de Bézier, dont on précisera les points de contrôle.
3. (XIII) Soit $i_0 \in [\![0, n]\!]$ et $\vec u$ un vecteur. On note $P'_{i_0}$ l'image de $P_{i_0}$ par la translation de vecteur $\vec u$, et $N(t)$ le point courant de la courbe de Bézier où $P_{i_0}$ est remplacé par $P'_{i_0}$, les autres points étant inchangés. Montrer que $\overrightarrow{M(t)N(t)}$ est colinéaire à $\vec u$ et que
$$\max_{t \in [0, 1]}\big\|\overrightarrow{M(t)N(t)}\big\| = \binom{n}{i_0}\frac{i_0^{i_0}(n - i_0)^{n - i_0}}{n^n}\|\vec u\|.$$

> [!tip]- Indication
> 1. Dériver $\overrightarrow{OM(t)} = \sum_k B_{n,k}(t)\overrightarrow{OP_k}$ et calculer $B_{n,k}'(0)$ : seuls $k = 0$ et $k = 1$ contribuent.

> [!success]- Corrigé
> 1. (XI) $\overrightarrow{OM}'(t) = \sum_k B'_{n,k}(t)\overrightarrow{OP_k}$, avec
> $$B'_{n,k}(t) = \binom nk\big(kt^{k-1}(1 - t)^{n-k} - (n - k)t^k(1 - t)^{n-k-1}\big).$$
>       En $t = 0$ : $B'_{n,0}(0) = -n$, $B'_{n,1}(0) = n$, et $B'_{n,k}(0) = 0$ pour $k \geqslant 2$. Donc $M'(0) = n\big(\overrightarrow{OP_1} - \overrightarrow{OP_0}\big) = n\overrightarrow{P_0P_1} \neq \vec 0$ : c'est un vecteur tangent en $P_0$. Par la question IX (parcours inverse), $n\overrightarrow{P_{n-1}P_n}$ est tangent en $P_n$.
> 2. (XII) Une application affine conserve les barycentres : $g\big(\operatorname{bar}((P_k, \lambda_k))\big) = \operatorname{bar}\big((g(P_k), \lambda_k)\big)$. Donc $g(M(t))$ est le point courant de $\Gamma\big((g(P_0), \ldots, g(P_n))\big)$, et $g(\Gamma) = \Gamma\big((g(P_0), \ldots, g(P_n))\big)$.
> 3. (XIII) Seul le terme d'indice $i_0$ change :
> $$\overrightarrow{M(t)N(t)} = \overrightarrow{ON(t)} - \overrightarrow{OM(t)} = B_{n,i_0}(t)\big(\overrightarrow{OP'_{i_0}} - \overrightarrow{OP_{i_0}}\big) = B_{n,i_0}(t)\,\vec u.$$
>       C'est colinéaire à $\vec u$, et $\|\overrightarrow{M(t)N(t)}\| = B_{n,i_0}(t)\|\vec u\|$ car $B_{n,i_0} \geqslant 0$. Le maximum de $B_{n,i_0}$ est atteint en $\frac{i_0}{n}$ et vaut
> $$\binom{n}{i_0}\Big(\frac{i_0}{n}\Big)^{i_0}\Big(\frac{n - i_0}{n}\Big)^{n - i_0} = \binom{n}{i_0}\frac{i_0^{i_0}(n - i_0)^{n - i_0}}{n^n}.$$

> [!warning]- À surveiller
> - XII est la propriété qui rend les courbes de Bézier si utiles en dessin : pour déplacer ou déformer une courbe, il suffit de transformer ses points de contrôle.
> - En XIII, pour $i_0 = 0$ ou $n$, on utilise la convention $0^0 = 1$ : le maximum vaut $\|\vec u\|$, atteint à l'extrémité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Même problème, partie D : algorithme de Casteljau.** Même sujet, pages 6 et 7. Pour des points $A$, $B$ et $\lambda \in [0, 1]$, $\operatorname{bar}\big((A, 1 - \lambda), (B, \lambda)\big)$ est le point de $[A, B]$ tel que $\overrightarrow{AM} = \lambda\overrightarrow{AB}$.

### Exercice 21 ★★ (annale 2020, épreuve 1, questions XIV à XVI)
1. (XIV) Soit $P_0, P_1, P_2$ trois points et $M(t)$ le point courant de $\Gamma\big((P_0, P_1, P_2)\big)$.
   - (1.1) Expliciter $B_{2,0}(t)$, $B_{2,1}(t)$ et $B_{2,2}(t)$.
   - (1.2) On pose $M_{k,0}(t) = P_k$ pour $k \in \{0, 1, 2\}$, $M_{0,1}(t) = \operatorname{bar}\big((M_{0,0}, 1 - t), (M_{1,0}, t)\big)$, $M_{1,1}(t) = \operatorname{bar}\big((M_{1,0}, 1 - t), (M_{2,0}, t)\big)$ et $M_{0,2}(t) = \operatorname{bar}\big((M_{0,1}, 1 - t), (M_{1,1}, t)\big)$. Montrer que $M(t) = M_{0,2}(t)$.
2. (XV) Pour $n \geqslant 1$ et $t \in [0, 1]$, on pose $M_{k,0}(t) = P_k$, puis $M_{k,l+1}(t) = \operatorname{bar}\big((M_{k,l}(t), 1 - t), (M_{k+1,l}(t), t)\big)$.
   - (2.1) Montrer que $M_{k,l}(t) = \operatorname{bar}\big((P_k, B_{l,0}(t)), (P_{k+1}, B_{l,1}(t)), \ldots, (P_{k+l}, B_{l,l}(t))\big)$.
   - (2.2) Expliquer comment ces points permettent de construire le point $M(t)$ de la courbe $\Gamma$.
3. (XVI) Avec $P_0(0; 0)$, $P_1(1; 1)$, $P_2(2; 1)$ et $P_3(2; 0)$, construire par l'algorithme de Casteljau le point $M\big(\frac12\big)$ de $\Gamma\big((P_0, P_1, P_2, P_3)\big)$.

> [!tip]- Indication
> 2.1. Récurrence sur $l$, avec la relation de Pascal $B_{l+1,j}(t) = (1 - t)B_{l,j}(t) + tB_{l,j-1}(t)$ (partie B).

> [!success]- Corrigé
> 1. (XIV.1) $B_{2,0}(t) = (1 - t)^2$, $B_{2,1}(t) = 2t(1 - t)$, $B_{2,2}(t) = t^2$.
>
>    (XIV.2) En vecteurs depuis $O$ : $M_{0,1} = (1 - t)P_0 + tP_1$, $M_{1,1} = (1 - t)P_1 + tP_2$, puis
> $$M_{0,2} = (1 - t)M_{0,1} + tM_{1,1} = (1 - t)^2P_0 + 2t(1 - t)P_1 + t^2P_2 = M(t).$$
>       On utilise l'**associativité du barycentre** (remplacer des points par leur barycentre affecté de la somme de leurs coefficients) et la question VIII.2.
> 2. (XV.1) Pour $l = 0$, c'est la définition ($B_{0,0} = 1$). Si c'est vrai au rang $l$ pour tout $k$, alors
> $$M_{k,l+1} = (1 - t)\sum_{j=0}^l B_{l,j}P_{k+j} + t\sum_{j=0}^l B_{l,j}P_{k+1+j} = \sum_{j=0}^{l+1}\big((1 - t)B_{l,j} + tB_{l,j-1}\big)P_{k+j},$$
>       avec $B_{l,-1} = B_{l,l+1} = 0$. Par la relation de Pascal, le coefficient vaut $B_{l+1,j}(t)$.
>
>    (XV.2) Pour $k = 0$ et $l = n$ : $M_{0,n}(t) = M(t)$. On construit donc $M(t)$ en partageant chaque segment $[P_k, P_{k+1}]$ dans le rapport $t$, puis on recommence sur les $n$ points obtenus, et ainsi de suite jusqu'à n'avoir plus qu'un point. Ce ne sont que des constructions de points sur des segments.
> 3. (XVI) Pour $t = \frac12$, on prend des milieux : $M_{0,1} = \big(\frac12, \frac12\big)$, $M_{1,1} = \big(\frac32, 1\big)$, $M_{2,1} = \big(2, \frac12\big)$, puis $M_{0,2} = \big(1, \frac34\big)$, $M_{1,2} = \big(\frac74, \frac34\big)$, et enfin $M\big(\frac12\big) = M_{0,3} = \big(\frac{11}{8}, \frac34\big)$. Contrôle : $\frac18(P_0 + 3P_1 + 3P_2 + P_3) = \big(\frac{11}{8}, \frac68\big)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Même problème, partie E, question XVIII.3 : une courbe de Bézier dont les points de contrôle sont les sommets d'un carré.** Même sujet, pages 8 et 9. On prend $A = (-1; -1)$, $B = (1; -1)$, $C = (1; 1)$, $D = (-1; 1)$, et $\Gamma_1 = \Gamma\big((A, B, D, C)\big)$, de point courant $M(t) = \operatorname{bar}\big((A, B_{3,0}(t)), (B, B_{3,1}(t)), (D, B_{3,2}(t)), (C, B_{3,3}(t))\big)$.

### Exercice 22 ★★ (annale 2020, épreuve 1, question XVIII.3)
1. Montrer que $\Gamma_1$ et $\Gamma\big((C, D, B, A)\big)$ sont égales. En déduire que $\Gamma_1$ est symétrique par rapport au point $O$.
2. Montrer que les coordonnées de $M(t)$ sont $x(t) = 8t^3 - 12t^2 + 6t - 1$ et $y(t) = -4t^3 + 6t^2 - 1$.
3. Tracer la courbe paramétrée $\Gamma_1$.

> [!success]- Corrigé
> 1. $(C, D, B, A)$ est la liste $(A, B, D, C)$ parcourue à l'envers : par la question IX, les deux courbes sont égales. La symétrie $s_O$ est affine et échange $A$ et $C$, $B$ et $D$ : par XII, $s_O(\Gamma_1) = \Gamma\big((C, D, B, A)\big) = \Gamma_1$.
> 2. $\overrightarrow{OM(t)} = (1 - t)^3\overrightarrow{OA} + 3t(1 - t)^2\overrightarrow{OB} + 3t^2(1 - t)\overrightarrow{OD} + t^3\overrightarrow{OC}$. Pour l'abscisse :
> $$x = -(1 - t)^3 + 3t(1 - t)^2 - 3t^2(1 - t) + t^3 = (2t - 1)^3 = 8t^3 - 12t^2 + 6t - 1.$$
>       Pour l'ordonnée, $y = -(1 - t)^3 - 3t(1 - t)^2 + 3t^2(1 - t) + t^3$, et le développement donne $-4t^3 + 6t^2 - 1$.
> 3. $x'(t) = 6(2t - 1)^2 \geqslant 0$ et $y'(t) = 12t(1 - t) \geqslant 0$ sur $[0, 1]$ : $x$ et $y$ croissent, de $A(-1, -1)$ à $C(1, 1)$.
>    - En $t = 0$ et $t = 1$ : $M' = (6, 0)$, tangentes horizontales, dirigées par $3\overrightarrow{AB}$ et $3\overrightarrow{DC}$ comme le prévoit XI.
>    - En $t = \frac12$ : $M = O$ et $M' = (0, 3)$, tangente verticale. C'est un point d'inflexion, par la symétrie de centre $O$.
>    - en posant $u = 2t - 1 = x^{1/3}$, on trouve l'équation cartésienne $y = \frac{3x^{1/3} - x}{2}$ : la courbe ressemble à un « S » allongé de $A$ à $C$, à tangente verticale en $O$.

> [!warning]- À surveiller
> - Reconnaître $(2t - 1)^3$ dans $x(t)$ simplifie toute l'étude : chercher une identité remarquable avant de dériver.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
