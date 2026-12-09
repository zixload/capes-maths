---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 9"
---

# TD 21 — Équations différentielles

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/12 - Calcul intégral et équations différentielles|Thème 12 — Calcul intégral et équations différentielles]] · même thème : TD 19, TD 24.

**Cours** : [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/05 - Équations différentielles linéaires|Équations différentielles linéaires]] · livre Exo7 Analyse, chapitre 9.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Structure** : pour une équation **linéaire** $(E)$, l'ensemble des solutions de l'équation homogène $(E_0)$ est un espace vectoriel, et les solutions de $(E)$ sont $y_0 + y$ avec $y_0$ solution particulière et $y$ solution de $(E_0)$. **Superposition** : si $y_1$ résout $(E)$ avec le second membre $g_1$ et $y_2$ avec $g_2$, alors $y_1 + y_2$ la résout avec $g_1 + g_2$.
>
> **Ordre 1** : $y' = a(x)y + b(x)$, avec $a$ et $b$ continues sur un **intervalle** $I$, et $A$ une primitive de $a$.
> - Solutions homogènes : $y = ke^{A(x)}$, $k \in \mathbb{R}$.
> - **Variation de la constante** : on cherche $y_0 = k(x)e^{A(x)}$ ; il reste $k'(x) = b(x)e^{-A(x)}$.
> - **Problème de Cauchy** : pour $x_0 \in I$ et $y_0 \in \mathbb{R}$, il existe une unique solution avec $y(x_0) = y_0$.
> - Pour $\alpha(x)y' + \beta(x)y = \gamma(x)$, on résout sur chaque intervalle où $\alpha$ ne s'annule pas, puis on étudie le **raccordement** (continuité, dérivabilité) aux points où $\alpha$ s'annule.
>
> **Variables séparées** : $g(y)y' = f(x)$ donne $G(y) = F(x) + c$, où $F$ et $G$ sont des primitives de $f$ et $g$.
>
> **Ordre 2 à coefficients constants** : $ay'' + by' + cy = g(x)$ avec $a \neq 0$. On pose l'**équation caractéristique** $ar^2 + br + c = 0$, de discriminant $\Delta$ :
> - $\Delta > 0$, racines $r_1 \neq r_2$ : $y = \lambda e^{r_1x} + \mu e^{r_2x}$ ;
> - $\Delta = 0$, racine double $r$ : $y = (\lambda x + \mu)e^{rx}$ ;
> - $\Delta < 0$, racines $\alpha \pm i\beta$ : $y = e^{\alpha x}(\lambda\cos\beta x + \mu\sin\beta x)$.
>
> Le problème de Cauchy $y(x_0) = y_0$, $y'(x_0) = y_1$ a une unique solution.
>
> **Second membre** $P(x)e^{mx}$ ($P$ polynôme, $m \in \mathbb{C}$) : on cherche $y_0 = Q(x)e^{mx}$ avec $Q$ polynôme, de degré $\deg P$ si $m$ n'est pas racine, de la forme $xR(x)$ si $m$ est racine simple, $x^2R(x)$ si $m$ est racine double ($\deg R = \deg P$). Pour $P(x)e^{\alpha x}\cos\beta x$ ou $P(x)e^{\alpha x}\sin\beta x$ : partie réelle ou imaginaire de la solution trouvée pour $P(x)e^{(\alpha + i\beta)x}$.
>
> **Variation des constantes** (ordre 2, $y_1, y_2$ base des solutions homogènes) : $y_0 = \lambda(x)y_1 + \mu(x)y_2$ avec $\lambda'y_1 + \mu'y_2 = 0$ et $\lambda'y_1' + \mu'y_2' = \frac{g(x)}{a}$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 9 d'Exo7 Analyse, avec des corrigés rédigés pour toi.*

**§ 1 — Généralités**

### Exercice 1 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 1, n° 1.*

Chercher une solution « simple » de chacune des équations différentielles suivantes :
1. $y' = 2y$
2. $y'' = -y$
3. $y'' + \cos(2x) = 0$
4. $xy'' = y'$

> [!success]- Corrigé
> 1. $y = e^{2x}$ (et plus généralement $ke^{2x}$).
> 2. $y = \sin x$ ou $y = \cos x$.
> 3. Il suffit d'intégrer deux fois $y'' = -\cos(2x)$ : $y = \frac{\cos(2x)}{4}$ convient.
> 4. Les constantes conviennent ($y' = y'' = 0$). Moins trivial : $y = x^2$, car $xy'' = 2x = y'$.

> [!warning]- À surveiller
> - « Une solution simple » ne veut pas dire « la solution » : chaque fois, on peut ajouter des solutions de l'équation homogène. Pour 3, $\frac{\cos(2x)}{4} + \lambda x + \mu$ convient pour tous $\lambda, \mu$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 9, mini-exercices du § 1, n° 2.*

Résoudre les équations différentielles à variables séparées suivantes :
1. $y'y^2 = x$
2. $y' = y\ln x$ sur $]0, +\infty[$
3. $y' = \frac{1}{y^n}$, avec $n \geqslant 1$

> [!tip]- Indication
> Écrire l'équation sous la forme $g(y)y' = f(x)$ et reconnaître à gauche la dérivée de $G(y)$.

> [!success]- Corrigé
> 1. $y'y^2$ est la dérivée de $\frac{y^3}{3}$. Donc $\frac{y^3}{3} = \frac{x^2}{2} + c$, et $y = \sqrt[3]{\frac{3x^2}{2} + C}$ avec $C \in \mathbb{R}$, sur un intervalle où $\frac{3x^2}{2} + C \neq 0$ (la racine cubique n'est pas dérivable en $0$).
> 2. Cette équation est en fait **linéaire** : $y' = a(x)y$ avec $a = \ln$, dont une primitive est $x\ln x - x$. Donc $y = ke^{x\ln x - x} = kx^xe^{-x}$, $k \in \mathbb{R}$.
> 3. Une solution ne s'annule pas, et $y^ny' = 1$ donne $\frac{y^{n+1}}{n+1} = x + c$, soit $y^{n+1} = (n + 1)(x + c)$.
>    - $n$ impair ($n + 1$ pair) : il faut $x > -c$, et $y = \pm\big((n + 1)(x + c)\big)^{\frac{1}{n+1}}$ sur $]-c, +\infty[$.
>    - $n$ pair ($n + 1$ impair) : $y$ est la racine $(n+1)$-ième réelle de $(n + 1)(x + c)$, sur $]-c, +\infty[$ ou sur $]-\infty, -c[$.

> [!warning]- À surveiller
> - Diviser par $y$ ou par $y^n$ suppose que $y$ ne s'annule pas : à justifier ou à traiter à part.
> - Une solution est définie sur un **intervalle** : on précise toujours lequel.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 1, n° 3.*

Soit l'équation $y' = y(1 - y)$. Montrer que si $y$ est une solution non nulle de cette équation, alors $z = 2y$ n'est pas solution. Que peut-on en conclure ?

> [!success]- Corrigé
> $z' = 2y' = 2y(1 - y) = 2y - 2y^2$ et $z(1 - z) = 2y - 4y^2$. Si $z$ était solution, on aurait $2y^2 = 4y^2$, donc $y(x)^2 = 0$ pour tout $x$, et $y = 0$ : exclu. Conclusion : l'ensemble des solutions n'est pas stable par multiplication par un scalaire, donc ce n'est pas un espace vectoriel, et l'équation **n'est pas linéaire** (par exemple, $y = 1$ est solution mais pas $y = 2$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Équations linéaires du premier ordre**

### Exercice 4 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 2, n° 1 et 2.*

1. Résoudre $y' + y\ln 2 = 0$. Trouver la solution vérifiant $y(1) = \frac12$.
2. Résoudre $2y' + 3y = 5$. Trouver la solution vérifiant $y(0) = -\frac13$.

> [!success]- Corrigé
> 1. $y' = -(\ln 2)y$, donc $y = ke^{-x\ln 2} = k2^{-x}$. $y(1) = \frac k2 = \frac12$ donne $k = 1$ : $y = 2^{-x}$.
> 2. Solutions homogènes : $ke^{-\frac32x}$. La constante $\frac53$ est solution particulière. Donc $y = \frac53 + ke^{-\frac32x}$, et $y(0) = \frac53 + k = -\frac13$ donne $k = -2$ : $y = \frac53 - 2e^{-\frac32x}$.

> [!warning]- À surveiller
> - Quand le second membre est constant, une **constante** est la première solution particulière à essayer.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exo7 Analyse, chapitre 9, mini-exercices du § 2, n° 3.*

1. Trouver une solution évidente, puis résoudre $2xy' + y = 1$ sur $]0, +\infty[$ et sur $]-\infty, 0[$. Trouver la solution vérifiant $y(1) = 2$. Quelles sont les solutions définies sur $\mathbb{R}$ ?
2. Même travail avec $xy' - y = x^2$.

> [!tip]- Indication
> Sur $\mathbb{R}$ : résoudre sur chaque demi-droite, puis chercher à quelles conditions les deux morceaux se recollent en une fonction dérivable en $0$.

> [!success]- Corrigé
> 1. $y = 1$ est solution évidente. Sur $]0, +\infty[$, l'équation homogène s'écrit $y' = -\frac{1}{2x}y$, d'où $y = ke^{-\frac12\ln x} = \frac{k}{\sqrt x}$. Sur $]-\infty, 0[$, de même, $y = \frac{k}{\sqrt{-x}}$. Les solutions sont donc $1 + \frac{k}{\sqrt{|x|}}$ sur chaque demi-droite, et $y(1) = 1 + k = 2$ donne $y = 1 + \frac{1}{\sqrt x}$ sur $]0, +\infty[$.
>    Sur $\mathbb{R}$ : une solution vaut $1 + \frac{k_1}{\sqrt x}$ pour $x > 0$ et $1 + \frac{k_2}{\sqrt{-x}}$ pour $x < 0$. Elle doit avoir une limite finie en $0$, donc $k_1 = k_2 = 0$. Seule $y = 1$ est solution sur $\mathbb{R}$, et **aucune** solution sur $\mathbb{R}$ ne vérifie $y(1) = 2$.
> 2. $y = x^2$ est solution évidente ($x \cdot 2x - x^2 = x^2$). L'équation homogène $y' = \frac yx$ a pour solutions $kx$ sur chaque demi-droite. Donc $y = x^2 + kx$, et $y(1) = 1 + k = 2$ donne $y = x^2 + x$.
>    Sur $\mathbb{R}$ : $y = x^2 + k_1x$ pour $x > 0$, $x^2 + k_2x$ pour $x < 0$, et $y(0) = 0$ (l'équation en $x = 0$ donne $-y(0) = 0$). Les dérivées à droite et à gauche en $0$ valent $k_1$ et $k_2$ : $y$ est dérivable en $0$ si et seulement si $k_1 = k_2$. Les solutions sur $\mathbb{R}$ sont les $x^2 + kx$.

> [!warning]- À surveiller
> - Le théorème de Cauchy (une solution unique pour chaque condition initiale) ne s'applique que sur un intervalle où le coefficient de $y'$ **ne s'annule pas**. En $0$, tout peut arriver : aucune solution de la 1 sur $\mathbb{R}$ avec $y(1) = 2$, une infinité de solutions de la 2 avec $y(0) = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 2, n° 4.*

Par la méthode de variation de la constante, trouver une solution particulière, puis toutes les solutions, de :
1. $y' - 2xy = 3xe^{x^2}$
2. $y' + 2y = \sin(3x)e^{-2x}$

> [!success]- Corrigé
> 1. Solutions homogènes : $ke^{x^2}$. Avec $y_0 = k(x)e^{x^2}$, on obtient $k'(x)e^{x^2} = 3xe^{x^2}$, donc $k(x) = \frac32x^2$. Toutes les solutions : $y = \big(\frac32x^2 + C\big)e^{x^2}$, $C \in \mathbb{R}$.
> 2. Solutions homogènes : $ke^{-2x}$. Avec $y_0 = k(x)e^{-2x}$ : $k'(x) = \sin(3x)$, donc $k(x) = -\frac{\cos(3x)}{3}$. Toutes les solutions : $y = \big(C - \frac{\cos(3x)}{3}\big)e^{-2x}$.

> [!warning]- À surveiller
> - En variation de la constante, les termes en $k(x)$ doivent **disparaître** après substitution : s'il en reste, il y a une erreur de calcul.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Équations linéaires du second ordre à coefficients constants**

### Exercice 7 ★★
*Exo7 Analyse, chapitre 9, mini-exercices du § 3, n° 1.*

Soit $\omega > 0$.
1. Résoudre $y'' + \omega^2y = 0$. Trouver la solution vérifiant $y(0) = 1$ et $y'(0) = 1$.
2. Résoudre $y'' + \omega^2y = \sin(\omega x)$.

> [!tip]- Indication
> 2. $i\omega$ est racine **simple** de l'équation caractéristique : chercher une solution particulière de la forme $Axe^{i\omega x}$, ou directement $Ax\cos(\omega x)$.

> [!success]- Corrigé
> 1. $r^2 + \omega^2 = 0$ donne $r = \pm i\omega$, donc $y = \lambda\cos(\omega x) + \mu\sin(\omega x)$. $y(0) = \lambda = 1$ et $y'(0) = \mu\omega = 1$ : $y = \cos(\omega x) + \frac1\omega\sin(\omega x)$.
> 2. Essayons $y_0 = Ax\cos(\omega x)$ : $y_0' = A\cos(\omega x) - A\omega x\sin(\omega x)$ et $y_0'' = -2A\omega\sin(\omega x) - \omega^2y_0$. Donc $y_0'' + \omega^2y_0 = -2A\omega\sin(\omega x)$, et $A = -\frac{1}{2\omega}$. Toutes les solutions :
> $$y = \lambda\cos(\omega x) + \mu\sin(\omega x) - \frac{x\cos(\omega x)}{2\omega}.$$

> [!warning]- À surveiller
> - C'est le phénomène de **résonance** : quand la fréquence du second membre est celle des solutions homogènes, la solution particulière contient un facteur $x$ et n'est plus bornée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 3, n° 2.*

1. Résoudre $y'' + y' - 6y = 0$. Trouver la solution vérifiant $y(-1) = 1$ et $y'(-1) = 0$.
2. Résoudre $y'' + y' - 6y = e^x$.

> [!success]- Corrigé
> 1. $r^2 + r - 6 = (r - 2)(r + 3)$, donc $y = ae^{2x} + be^{-3x}$. Les conditions donnent $ae^{-2} + be^3 = 1$ et $2ae^{-2} - 3be^3 = 0$, d'où $ae^{-2} = \frac35$ et $be^3 = \frac25$ :
> $$y = \frac35e^{2(x+1)} + \frac25e^{-3(x+1)}.$$
> 2. $1$ n'est pas racine : on cherche $y_0 = ce^x$, et $c(1 + 1 - 6) = 1$ donne $c = -\frac14$. Toutes les solutions : $y = ae^{2x} + be^{-3x} - \frac14e^x$.

> [!warning]- À surveiller
> - Avec des conditions en $x_0 \neq 0$, écrire directement $y = \alpha e^{2(x - x_0)} + \beta e^{-3(x - x_0)}$ simplifie le système.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 3, n° 3.*

1. Résoudre $2y'' - 2y' + \frac12y = 0$. Trouver les solutions ayant une limite finie en $+\infty$.
2. Résoudre $2y'' - 2y' + \frac12y = x - 1$.

> [!success]- Corrigé
> 1. $2r^2 - 2r + \frac12 = 2\big(r - \frac12\big)^2$ : racine double $\frac12$, donc $y = (ax + b)e^{x/2}$. Si $(a, b) \neq (0, 0)$, $|y| \to +\infty$ en $+\infty$ (croissances comparées si $a \neq 0$). Seule la solution nulle a une limite finie.
> 2. Le second membre est un polynôme de degré $1$ et $0$ n'est pas racine : on cherche $y_0 = cx + d$. Alors $-2c + \frac12(cx + d) = x - 1$, d'où $c = 2$ et $d = 6$. Toutes les solutions : $y = 2x + 6 + (ax + b)e^{x/2}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Problèmes conduisant à des équations différentielles**

### Exercice 10 ★
*Exo7 Analyse, chapitre 9, mini-exercices du § 4, n° 1 et 3.*

1. Un condensateur de capacité $C$ se décharge dans une résistance $R$. Sa charge $q(t)$ vérifie $q(t) = -RC\,q'(t)$, avec $q(0) = q_0$. Calculer $q(t)$.
2. Une tasse de café à $T_0 = 100\,°\mathrm{C}$ est posée dans une pièce à $T_\infty = 20\,°\mathrm{C}$. D'après la loi de Newton, la vitesse de décroissance de la température est proportionnelle à l'écart $T(t) - T_\infty$. Au bout de $3$ minutes, le café est à $80\,°\mathrm{C}$. Au bout de combien de temps sera-t-il à $65\,°\mathrm{C}$ ?

> [!success]- Corrigé
> 1. $q' = -\frac{1}{RC}q$, donc $q(t) = q_0e^{-t/(RC)}$.
> 2. $T' = -k(T - 20)$ avec $k > 0$, donc $T(t) = 20 + 80e^{-kt}$. $T(3) = 80$ donne $e^{-3k} = \frac34$. On veut $80e^{-kt} = 45$, soit $e^{-kt} = \frac{9}{16} = \big(\frac34\big)^2 = e^{-6k}$ : $t = 6$ minutes.

> [!warning]- À surveiller
> - Inutile de calculer $k = \frac{\ln(4/3)}{3}$ : reconnaître $\frac{9}{16} = \big(\frac34\big)^2$ évite toute valeur approchée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7 Analyse, chapitre 9, mini-exercices du § 4, n° 2.*

Un système masse-ressort avec frottement vérifie $mx'' + fx' + kx = 0$, avec $m > 0$, $k > 0$ et $f \geqslant 0$. Résoudre cette équation selon le niveau de frottement $f$ et décrire l'allure des solutions.

> [!success]- Corrigé
> Équation caractéristique : $mr^2 + fr + k = 0$, de discriminant $\Delta = f^2 - 4mk$.
> - $f = 0$ : $x = A\cos(\omega_0t) + B\sin(\omega_0t)$ avec $\omega_0 = \sqrt{k/m}$ : oscillations sans amortissement.
> - $0 < f < 2\sqrt{mk}$ ($\Delta < 0$, régime **pseudo-périodique**) : $x = e^{-\frac{f}{2m}t}\big(A\cos(\omega t) + B\sin(\omega t)\big)$ avec $\omega = \frac{\sqrt{4mk - f^2}}{2m}$ : oscillations amorties.
> - $f = 2\sqrt{mk}$ ($\Delta = 0$, régime **critique**) : $x = (A + Bt)e^{-\frac{f}{2m}t}$.
> - $f > 2\sqrt{mk}$ ($\Delta > 0$, régime **apériodique**) : $x = Ae^{r_1t} + Be^{r_2t}$ avec $r_1, r_2 < 0$ (leur somme $-\frac fm$ est négative et leur produit $\frac km$ positif).
>
> Dès que $f > 0$, toutes les solutions tendent vers $0$ en $+\infty$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Équations différentielles » (fic00016) en entier.*

**§ A — Second ordre à coefficients constants**

### Exercice 12 ★
*Exo7, fiche « Équations différentielles », exercice 2.*

Résoudre l'équation $y'' - 3y' + 2y = e^x$.

> [!success]- Corrigé
> $r^2 - 3r + 2 = (r - 1)(r - 2)$ : solutions homogènes $c_1e^x + c_2e^{2x}$. $1$ est racine **simple** : on cherche $y_0 = Axe^x$. Avec $y_0' = A(1 + x)e^x$ et $y_0'' = A(2 + x)e^x$ :
> $$y_0'' - 3y_0' + 2y_0 = A(2 + x - 3 - 3x + 2x)e^x = -Ae^x,$$
> donc $A = -1$. Toutes les solutions : $y = (c_1 - x)e^x + c_2e^{2x}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Équations différentielles », exercice 3.*

Résoudre l'équation $y'' - y = -6\cos x + 2x\sin x$.

> [!tip]- Indication
> Superposition : traiter $-6\cos x$ et $2x\sin x$ séparément. Pour le second, $2x\sin x = \operatorname{Im}(2xe^{ix})$.

> [!success]- Corrigé
> Solutions homogènes : $c_1e^x + c_2e^{-x}$. $y = 3\cos x$ vérifie $y'' - y = -6\cos x$. Pour $2x\sin x$ : $i$ n'est pas racine, on cherche $z = (ax + b)e^{ix}$ solution de $z'' - z = 2xe^{ix}$. Avec $P(r) = r^2 - 1$, on a $z'' - z = \big(P(i)(ax + b) + P'(i)a\big)e^{ix} = \big(-2(ax + b) + 2ia\big)e^{ix}$, d'où $a = -1$ et $b = -i$. Donc $z = -(x + i)e^{ix}$, de partie imaginaire $-x\sin x - \cos x$. Au total, $y_0 = 3\cos x - x\sin x - \cos x = 2\cos x - x\sin x$, et
> $$y = c_1e^x + c_2e^{-x} + 2\cos x - x\sin x.$$

> [!warning]- À surveiller
> - Pour un second membre $x\sin x$, une solution réelle doit contenir **à la fois** $\cos x$ et $\sin x$ (ici $(Ax + B)\cos x + (Cx + D)\sin x$) : chercher seulement $(Ax + B)\sin x$ échoue.
> - Vérifie toujours en dérivant : $y_0' = -3\sin x - x\cos x$, $y_0'' = -4\cos x + x\sin x$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Équations différentielles », exercice 4.*

Résoudre l'équation $4y'' + 4y' + 5y = \sin x\,e^{-x/2}$.

> [!success]- Corrigé
> $4r^2 + 4r + 5 = 0$ a pour discriminant $-64 = (8i)^2$ et pour racines $-\frac12 \pm i$. Solutions homogènes : $e^{-x/2}(C_1\cos x + C_2\sin x)$. Le second membre est $\operatorname{Im}\big(e^{(-\frac12 + i)x}\big)$ et $m = -\frac12 + i$ est racine **simple** : on cherche $z = Axe^{mx}$. Avec $P(r) = 4r^2 + 4r + 5$, on a $P(m) = 0$ et $4z'' + 4z' + 5z = P'(m)Ae^{mx}$, où $P'(m) = 8m + 4 = 8i$. Donc $A = \frac{1}{8i} = -\frac i8$, et
> $$\operatorname{Im}\Big(-\frac{ix}{8}e^{-x/2}(\cos x + i\sin x)\Big) = -\frac x8e^{-x/2}\cos x.$$
> Toutes les solutions : $y = e^{-x/2}\big(C_1\cos x + C_2\sin x - \frac x8\cos x\big)$.

> [!warning]- À surveiller
> - Formule utile : pour $z = Q(x)e^{mx}$, $az'' + bz' + cz = \big(P(m)Q + P'(m)Q' + aQ''\big)e^{mx}$ avec $P(r) = ar^2 + br + c$. Si $m$ est racine simple, il reste $P'(m)Q' + aQ''$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Équations différentielles », exercice 5.*

On considère l'équation $(E)$ : $y'' + 2y' + 4y = xe^x$.
1. Résoudre l'équation homogène associée à $(E)$.
2. Trouver une solution particulière de $(E)$, puis donner toutes les solutions.
3. Déterminer l'unique solution $h$ de $(E)$ vérifiant $h(0) = 1$ et $h(1) = 0$.
4. Soit $f : \,]0, +\infty[ \to \mathbb{R}$ deux fois dérivable et vérifiant $t^2f''(t) + 3tf'(t) + 4f(t) = t\ln t$.
   1. On pose $g(x) = f(e^x)$. Vérifier que $g$ est solution de $(E)$.
   2. En déduire une expression de $f$.

> [!success]- Corrigé
> 1. $r^2 + 2r + 4 = 0$ a pour racines $-1 \pm i\sqrt3$ : $y = e^{-x}\big(a\cos(\sqrt3x) + b\sin(\sqrt3x)\big)$.
> 2. $1$ n'est pas racine : on cherche $y_0 = (\alpha x + \beta)e^x$. On trouve $y_0'' + 2y_0' + 4y_0 = (7\alpha x + 4\alpha + 7\beta)e^x$, d'où $\alpha = \frac17$ et $\beta = -\frac{4}{49}$. Toutes les solutions :
> $$y = e^{-x}\big(a\cos(\sqrt3x) + b\sin(\sqrt3x)\big) + \Big(\frac x7 - \frac{4}{49}\Big)e^x.$$
> 3. $h(0) = a - \frac{4}{49} = 1$ donne $a = \frac{53}{49}$. Puis $h(1) = e^{-1}\big(a\cos\sqrt3 + b\sin\sqrt3\big) + \frac{3}{49}e = 0$ donne
> $$b = -\frac{53\cos\sqrt3 + 3e^2}{49\sin\sqrt3}.$$
> 4. Changement de variable $t = e^x$.
>    - (a) $g'(x) = e^xf'(e^x)$ et $g''(x) = e^xf'(e^x) + e^{2x}f''(e^x)$. Donc, avec $t = e^x$ :
> $$g'' + 2g' + 4g = t^2f''(t) + 3tf'(t) + 4f(t) = t\ln t = xe^x.$$
>    - (b) $f(t) = g(\ln t)$ avec $g$ solution de $(E)$ :
> $$f(t) = \frac1t\big(a\cos(\sqrt3\ln t) + b\sin(\sqrt3\ln t)\big) + \frac t7\Big(\ln t - \frac47\Big).$$
>       Réciproquement, ces fonctions conviennent (même calcul lu à l'envers).

> [!warning]- À surveiller
> - La 3 n'est **pas** un problème de Cauchy (conditions en deux points différents) : l'existence et l'unicité viennent ici du calcul, car $\sin\sqrt3 \neq 0$.
> - Le changement $t = e^x$ transforme toute équation d'Euler $t^2f'' + \alpha tf' + \beta f = g(t)$ en équation à coefficients constants.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★
*Exo7, fiche « Équations différentielles », exercice 6.*

On considère l'équation $(E.D.)$ : $y'' - 4y' + 4y = d(x)$.
1. Résoudre l'équation homogène associée.
2. Trouver une solution particulière lorsque $d(x) = e^{-2x}$, puis lorsque $d(x) = e^{2x}$.
3. Donner la forme générale des solutions lorsque $d(x) = \frac{e^{-2x} + e^{2x}}{4}$.

> [!success]- Corrigé
> 1. $r^2 - 4r + 4 = (r - 2)^2$ : $y = (c_1x + c_2)e^{2x}$.
> 2. $-2$ n'est pas racine : $y_1 = ae^{-2x}$ donne $(4 + 8 + 4)a = 1$, soit $y_1 = \frac{1}{16}e^{-2x}$. $2$ est racine **double** : $y_2 = ax^2e^{2x}$, et le calcul donne $2a = 1$, soit $y_2 = \frac12x^2e^{2x}$.
> 3. Par superposition, $y_0 = \frac14(y_1 + y_2)$ :
> $$y = (c_1x + c_2)e^{2x} + \frac{1}{64}e^{-2x} + \frac18x^2e^{2x}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Équations différentielles », exercice 7.*

Résoudre l'équation $y'' + 2y' + y = 2x\cos x\operatorname{ch} x$.

> [!tip]- Indication
> $2x\cos x\operatorname{ch} x = x\cos x\,e^x + x\cos x\,e^{-x}$. Pour le second terme, poser $y = e^{-x}u$.

> [!success]- Corrigé
> Solutions homogènes : $(\lambda x + \mu)e^{-x}$ ($-1$ racine double). On sépare le second membre.
> - $x\cos x\,e^{-x}$ : avec $y = e^{-x}u$, on a $y'' + 2y' + y = e^{-x}u''$. Il suffit que $u'' = x\cos x$, par exemple $u = 2\sin x - x\cos x$. Solution : $(2\sin x - x\cos x)e^{-x}$.
> - $x\cos x\,e^x = \operatorname{Re}\big(xe^{(1+i)x}\big)$ : avec $m = 1 + i$, $P(m) = (m + 1)^2 = 3 + 4i$ et $P'(m) = 4 + 2i$. On cherche $z = (\alpha x + \beta)e^{mx}$ avec $P(m)(\alpha x + \beta) + P'(m)\alpha = x$ :
> $$\alpha = \frac{3 - 4i}{25}, \qquad \beta = -\frac{P'(m)\alpha}{P(m)} = \frac{-4 + 22i}{125}.$$
>   La partie réelle de $z$ vaut $\frac{e^x}{125}\big((15x - 4)\cos x + (20x - 22)\sin x\big)$.
>
> Toutes les solutions :
> $$y = (\lambda x + \mu)e^{-x} + (2\sin x - x\cos x)e^{-x} + \frac{e^x}{125}\big((15x - 4)\cos x + (20x - 22)\sin x\big).$$

> [!warning]- À surveiller
> - Le corrigé de la fiche Exo7 donne une solution particulière **fausse** (en dérivant, on ne retrouve pas le second membre). C'est l'occasion de prendre le réflexe : on vérifie toujours une solution particulière en la réinjectant.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Équations fonctionnelles et changements de variable**

### Exercice 18 ★★★
*Exo7, fiche « Équations différentielles », exercice 8.*

Déterminer les $f \in \mathcal{C}^2(\mathbb{R}, \mathbb{R})$ telles que, pour tout $x \in \mathbb{R}$, $f''(x) + f(-x) = x\cos x$.

> [!tip]- Indication
> Écrire $f = p + i$ avec $p$ paire et $i$ impaire, et écrire l'équation en $x$ et en $-x$.

> [!success]- Corrigé
> Soit $p(x) = \frac{f(x) + f(-x)}{2}$ et $i(x) = \frac{f(x) - f(-x)}{2}$. On a $p''(x) = \frac{f''(x) + f''(-x)}{2}$ et $i''(x) = \frac{f''(x) - f''(-x)}{2}$. L'équation en $x$ et en $-x$ donne $f''(x) + f(-x) = x\cos x$ et $f''(-x) + f(x) = -x\cos x$. Par somme et par différence :
> $$p'' + p = 0, \qquad i'' - i = x\cos x.$$
> - $p = \lambda\cos x + \lambda'\sin x$, et $p$ paire impose $\lambda' = 0$.
> - $i'' - i = 0$ a pour solutions $\alpha\operatorname{ch} x + \beta\operatorname{sh} x$. Solution particulière : en essayant $ax\cos x + d\sin x$, on trouve $i'' - i = -2(a + d)\sin x - 2ax\cos x$, d'où $a = -\frac12$ et $d = \frac12$. $i$ impaire impose $\alpha = 0$.
>
> Réciproquement, si $p$ est paire avec $p'' + p = 0$ et $i$ impaire avec $i'' - i = x\cos x$, alors $f = p + i$ vérifie $f''(x) + f(-x) = p'' + i'' + p - i = x\cos x$. Les solutions sont
> $$f(x) = \lambda\cos x + \mu\operatorname{sh} x + \frac12(\sin x - x\cos x), \qquad \lambda, \mu \in \mathbb{R}.$$

> [!warning]- À surveiller
> - Ce n'est pas une équation différentielle « classique » ($f(-x)$ et non $f(x)$) : la décomposition paire/impaire la ramène à deux équations classiques.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★
*Exo7, fiche « Équations différentielles », exercice 9.*

En posant $t = \arctan x$, résoudre sur $\mathbb{R}$ :
$$y''(x) + \frac{2x}{1 + x^2}y'(x) + \frac{y(x)}{(1 + x^2)^2} = 0.$$

> [!success]- Corrigé
> $\arctan$ est une bijection de classe $\mathcal{C}^\infty$ de $\mathbb{R}$ sur $]-\frac\pi2, \frac\pi2[$, de réciproque $\tan$. On pose $y(x) = z(\arctan x)$, c'est-à-dire $z = y \circ \tan$. Alors $y'(x) = \frac{z'(t)}{1 + x^2}$ et $y''(x) = \frac{z''(t)}{(1 + x^2)^2} - \frac{2xz'(t)}{(1 + x^2)^2}$. En reportant, les termes en $z'$ se compensent :
> $$y'' + \frac{2x}{1 + x^2}y' + \frac{y}{(1 + x^2)^2} = \frac{z''(t) + z(t)}{(1 + x^2)^2}.$$
> Donc $y$ est solution si et seulement si $z'' + z = 0$ sur $]-\frac\pi2, \frac\pi2[$, c'est-à-dire $z = \lambda\cos t + \mu\sin t$. Avec $\cos(\arctan x) = \frac{1}{\sqrt{1 + x^2}}$ et $\sin(\arctan x) = \frac{x}{\sqrt{1 + x^2}}$ :
> $$y = \frac{\lambda + \mu x}{\sqrt{1 + x^2}}, \qquad \lambda, \mu \in \mathbb{R}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★
*Exo7, fiche « Équations différentielles », exercice 10.*

Résoudre, par le changement de fonction $z = \frac yx$, l'équation $x^2y'' - 2xy' + (2 - x^2)y = 0$ sur $]0, +\infty[$ et sur $]-\infty, 0[$.

> [!success]- Corrigé
> Avec $y = xz$ : $y' = z + xz'$ et $y'' = 2z' + xz''$. Alors
> $$x^2y'' - 2xy' + (2 - x^2)y = x^3z'' + 2x^2z' - 2xz - 2x^2z' + 2xz - x^3z = x^3(z'' - z).$$
> Sur chacun des deux intervalles, $y$ est solution si et seulement si $z'' = z$, soit $z = \lambda\operatorname{ch} x + \mu\operatorname{sh} x$, d'où
> $$y = x(\lambda\operatorname{ch} x + \mu\operatorname{sh} x), \qquad \lambda, \mu \in \mathbb{R}.$$

> [!warning]- À surveiller
> - On ne résout pas sur $\mathbb{R}$ directement : le coefficient $x^2$ de $y''$ s'annule en $0$. Ici, on peut vérifier que le raccordement en $0$ impose les mêmes $\lambda$ et $\mu$ des deux côtés, mais il faut le faire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Une équation non linéaire**

### Exercice 21 ★★★
*Exo7, fiche « Équations différentielles », exercice 1.*

On veut résoudre sur $]0, +\infty[$ l'équation $(E)$ : $y'(x) - \frac{y(x)}{x} - y(x)^2 = -9x^2$.
1. Déterminer $a > 0$ tel que $y_0(x) = ax$ soit une solution particulière de $(E)$.
2. Montrer que le changement de fonction inconnue $y(x) = y_0(x) - \frac{1}{z(x)}$ transforme $(E)$ en $(E_1)$ : $z'(x) + \big(6x + \frac1x\big)z(x) = 1$.
3. Résoudre $(E_1)$ sur $]0, +\infty[$.
4. Donner toutes les solutions de $(E)$ définies sur $]0, +\infty[$.

> [!tip]- Indication
> 4. Si $y \neq 3x$ en un point, regarder le plus grand intervalle autour de ce point sur lequel $y - 3x$ ne s'annule pas, et montrer qu'il est égal à $]0, +\infty[$.

> [!success]- Corrigé
> 1. $y_0' - \frac{y_0}{x} - y_0^2 = a - a - a^2x^2 = -a^2x^2$ : il faut $a^2 = 9$, donc $a = 3$.
> 2. Pour $z$ de classe $\mathcal{C}^1$ sans zéro, $y = 3x - \frac1z$ donne $y' = 3 + \frac{z'}{z^2}$ et $y^2 = 9x^2 - \frac{6x}{z} + \frac{1}{z^2}$. Donc $y$ est solution si et seulement si $\frac{z'}{z^2} + \frac{1}{xz} + \frac{6x}{z} - \frac{1}{z^2} = 0$, soit, en multipliant par $z^2$, $z' + \big(6x + \frac1x\big)z = 1$.
> 3. Une primitive de $6x + \frac1x$ est $3x^2 + \ln x$ : solutions homogènes $\frac{C}{x}e^{-3x^2}$. Variation de la constante : $\frac{C'(x)}{x}e^{-3x^2} = 1$, $C'(x) = xe^{3x^2}$, $C(x) = \frac{e^{3x^2}}{6}$. Donc
> $$z(x) = \frac{1 + Ae^{-3x^2}}{6x}, \qquad A \in \mathbb{R}.$$
> 4. Soit $y$ une solution sur $]0, +\infty[$ et $u = 3x - y$, continue. Si $u = 0$ partout, $y = 3x$. Sinon, soit $x_1$ avec $u(x_1) \neq 0$ et $J = \,]\alpha, \beta[$ le plus grand intervalle ouvert contenant $x_1$ sur lequel $u$ ne s'annule pas. Sur $J$, $z = \frac1u$ est $\mathcal{C}^1$ et solution de $(E_1)$, donc $z = \frac{1 + Ae^{-3x^2}}{6x}$. Si $\beta < +\infty$, alors $u(\beta) = 0$, donc $|z| \to +\infty$ en $\beta$, alors que la formule a une limite finie en $\beta$ : contradiction. De même $\alpha = 0$. Donc $u$ ne s'annule pas sur $]0, +\infty[$, et $z$ non plus : $1 + Ae^{-3x^2} \neq 0$ pour tout $x > 0$. Comme $e^{-3x^2}$ prend toutes les valeurs de $]0, 1[$, cela équivaut à $A \geqslant -1$. Les solutions sont
> $$y = 3x \qquad \text{et} \qquad y = 3x - \frac{6x}{1 + Ae^{-3x^2}} \quad (A \geqslant -1).$$
>    Réciproquement, ces fonctions sont définies et $\mathcal{C}^1$ sur $]0, +\infty[$ et sont solutions d'après la 2.

> [!warning]- À surveiller
> - C'est une équation de **Riccati** : connaître une solution particulière permet de la ramener à une équation linéaire.
> - Le changement $y = 3x - \frac1z$ suppose $y \neq 3x$ : la solution $y = 3x$ elle-même est à part, et c'est tout l'objet de la question 4.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Trois sujets antérieurs à 2022 : le modèle logistique d'une population (2014 exceptionnelle), les solutions bornées et les zéros des solutions d'une équation du second ordre (2014 normale), puis la méthode d'Euler appliquée au refroidissement d'un café (2016).*

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 2, partie B : évolution d'une population.** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 1.pdf|2014 exceptionnelle, épreuve 1]], page 5. Le nombre de poissons $N(t)$ ($t$ en années) vérifie : $N$ est solution de $(E)$ : $y' = ry\big(1 - \frac yK\big)$, avec $r > 0$ et $K > 0$ ; $N(0) = N_0$ avec $0 < N_0 < K$ ; $N$ est définie sur un intervalle ouvert $I$ contenant $0$ ; si $g$ est une solution de $(E)$ définie sur un intervalle $J$ contenant $0$ et vérifiant $g(0) = N_0$, alors $J \subset I$.

### Exercice 22 ★★ (annale 2014 exceptionnelle, épreuve 1, partie B)
1. Quel théorème permet de garantir l'existence et l'unicité de la fonction $N$ ?

On admet que $I$ contient $[0, +\infty[$ et que $0 < N(t) < K$ pour tout $t \in I$.

2. Étude qualitative.
   - (2.1) Démontrer que $N$ est strictement croissante sur $I$.
   - (2.2) En déduire que $N$ admet une limite finie $\ell$ en $+\infty$.
   - (2.3) Démontrer que $\ell = K$. On pourra raisonner par l'absurde.
3. Expression de $N$. On pose $g(t) = \frac{1}{N(t)}$ pour $t \in I$.
   - (3.1) Démontrer que $g$ est solution sur $I$ de $(E')$ : $y' = -ry + \frac rK$.
   - (3.2) Résoudre $(E')$, puis déterminer une expression de $N$ sur $I$.
   - (3.3) Retrouver la limite de $N$ en $+\infty$.

> [!tip]- Indication
> 2.3. Si $\ell < K$, minorer $N'(t)$ par une constante strictement positive pour $t \geqslant 0$.

> [!success]- Corrigé
> 1. Le **théorème de Cauchy-Lipschitz** : la fonction $(t, y) \mapsto ry\big(1 - \frac yK\big)$ est de classe $\mathcal{C}^1$, donc le problème $y' = ry\big(1 - \frac yK\big)$, $y(0) = N_0$ a une unique solution maximale. La dernière condition de l'énoncé dit que $N$ est cette solution maximale.
> 2. Étude qualitative.
>    - (2.1) Comme $0 < N(t) < K$, $N'(t) = rN(t)\big(1 - \frac{N(t)}{K}\big) > 0$ : $N$ est strictement croissante.
>    - (2.2) Sur $[0, +\infty[$, $N$ est croissante et majorée par $K$ : elle a une limite finie $\ell$, avec $N_0 \leqslant \ell \leqslant K$.
>    - (2.3) Supposons $\ell < K$. Pour $t \geqslant 0$, $N_0 \leqslant N(t) \leqslant \ell$, donc $N'(t) \geqslant rN_0\big(1 - \frac\ell K\big) = c > 0$. Par l'inégalité des accroissements finis, $N(t) \geqslant N_0 + ct \to +\infty$ : contradiction avec $N \leqslant K$. Donc $\ell = K$.
> 3. Expression de $N$.
>    - (3.1) $N$ ne s'annule pas, donc $g$ est dérivable et
> $$g' = -\frac{N'}{N^2} = -\frac rN\Big(1 - \frac NK\Big) = -rg + \frac rK.$$
>    - (3.2) $(E')$ est linéaire à coefficients constants : $y = \frac1K + Ce^{-rt}$. $g(0) = \frac{1}{N_0}$ donne $C = \frac{1}{N_0} - \frac1K$. Donc, sur $I$,
> $$N(t) = \frac{1}{g(t)} = \frac{K}{1 + \big(\frac{K}{N_0} - 1\big)e^{-rt}}.$$
>    - (3.3) $e^{-rt} \to 0$, donc $N(t) \to K$ : on retrouve $\ell = K$.

> [!warning]- À surveiller
> - $(E)$ n'est **pas** linéaire : pas de « solutions homogènes + solution particulière ». Le changement $g = \frac1N$ la rend linéaire (c'est une équation de Bernoulli).
> - En 2.3, « $N'$ tend vers une limite $> 0$ » ne suffit pas sans argument : c'est la minoration de $N'$ par une constante qui donne la contradiction.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 1, problème 2, partie B : solutions bornées d'une équation différentielle à coefficients constants.** Sujet complet : [[20 - Annales PDF/2014 normale - Épreuve 1.pdf|2014 normale, épreuve 1]], page 4. Soient $b$ un réel et $f$ une fonction continue de $\mathbb{R}$ dans $\mathbb{R}$. On étudie sur $\mathbb{R}$ l'équation $E$ : $y''(t) + by(t) = f(t)$, et on note $E_H$ l'équation homogène associée et $\mathrm{Sol}(E_H)$ l'ensemble de ses solutions.

### Exercice 23 ★★ (annale 2014 normale, épreuve 1, partie B)
1. Étude de l'équation homogène $E_H$ : $y'' + by = 0$.
   - (1.1) Déterminer $\mathrm{Sol}(E_H)$ suivant les valeurs de $b$.
   - (1.2) Déterminer les valeurs de $b$ pour lesquelles toutes les fonctions de $\mathrm{Sol}(E_H)$ sont bornées.
2. On suppose que $b = 1$ et on définit $g$ sur $\mathbb{R}$ par $g(x) = \int_0^x f(t)\sin(x - t)\,dt$. Démontrer que $g$ est une solution particulière de $E$ et en déduire la solution générale de $E$. On pourra transformer l'expression $\sin(x - t)$.

> [!success]- Corrigé
> 1. Équation homogène.
>    - (1.1) L'équation caractéristique est $r^2 + b = 0$. Si $b > 0$, avec $\omega = \sqrt b$ : $y = \lambda\cos(\omega t) + \mu\sin(\omega t)$. Si $b = 0$ : $y = \lambda t + \mu$. Si $b < 0$, avec $\omega = \sqrt{-b}$ : $y = \lambda e^{\omega t} + \mu e^{-\omega t}$.
>    - (1.2) Si $b > 0$, $|y| \leqslant |\lambda| + |\mu|$ : toutes les solutions sont bornées. Si $b = 0$, $y = t$ ne l'est pas ; si $b < 0$, $y = e^{\omega t}$ non plus. Réponse : $b > 0$.
> 2. Avec $\sin(x - t) = \sin x\cos t - \cos x\sin t$, on obtient $g(x) = \sin x\,C(x) - \cos x\,S(x)$, où
> $$C(x) = \int_0^x f(t)\cos t\,dt, \qquad S(x) = \int_0^x f(t)\sin t\,dt.$$
>       Comme $f$ est continue, $C$ et $S$ sont $\mathcal{C}^1$, de dérivées $f\cos$ et $f\sin$. Alors les termes en $f(x)$ se compensent dans $g'$ :
> $$g'(x) = \cos x\,C(x) + \sin x f(x)\cos x + \sin x\,S(x) - \cos x f(x)\sin x = \cos x\,C(x) + \sin x\,S(x).$$
> Puis $g''(x) = -\sin x\,C(x) + \cos x\,S(x) + f(x)(\cos^2 x + \sin^2 x) = -g(x) + f(x)$. Donc $g'' + g = f$, et la solution générale est
> $$y = \lambda\cos x + \mu\sin x + \int_0^x f(t)\sin(x - t)\,dt.$$

> [!warning]- À surveiller
> - On ne dérive pas directement $\int_0^x f(t)\sin(x - t)\,dt$ : $x$ est à la fois dans la borne et dans l'intégrande. Développer $\sin(x - t)$ sépare les deux, et il ne reste que des primitives.
> - Contrôle : pour $f(t) = t^2$, on trouve $g(x) = x^2 - 2 + 2\cos x$, et $g'' + g = x^2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 1, problème 2, partie C : zéros des solutions de $y'' + b(t)y = 0$.** Même sujet, pages 4 et 5. Soit $b$ une fonction continue de $\mathbb{R}$ dans $\mathbb{R}$. On étudie les solutions sur $\mathbb{R}$ de $y''(t) + b(t)y(t) = 0$. On admet le théorème de Cauchy-Lipschitz linéaire : pour tous $t_0, y_0, y_0'$ réels, il existe une unique solution vérifiant $y(t_0) = y_0$ et $y'(t_0) = y_0'$.

### Exercice 24 ★★ (annale 2014 normale, épreuve 1, question C.1)
Soit $y$ une solution non identiquement nulle. On veut démontrer que, pour tout segment $[\alpha, \beta]$, $y$ n'a qu'un nombre fini de zéros dans $[\alpha, \beta]$. On suppose par l'absurde que $y$ en a une infinité dans $[\alpha, \beta]$.
1. Démontrer qu'il existe dans $[\alpha, \beta]$ une suite $(z_n)$ de zéros de $y$ deux à deux distincts convergeant vers un réel $\gamma \in [\alpha, \beta]$.
2. Démontrer que $y(\gamma) = 0$.
3. Démontrer qu'à partir d'un certain rang, $T_n = \frac{y(z_n) - y(\gamma)}{z_n - \gamma}$ est bien défini, et que $y'(\gamma) = 0$.
4. En déduire que $y$ est identiquement nulle, et conclure.
5. En déduire que, pour une solution non identiquement nulle, on peut toujours trouver un intervalle $J$ sur lequel $y$ ne s'annule pas.

> [!success]- Corrigé
> 1. L'ensemble des zéros de $y$ dans $[\alpha, \beta]$ est infini : on peut y choisir une suite de zéros deux à deux distincts. Elle est bornée, donc, par le théorème de **Bolzano-Weierstrass**, elle a une sous-suite convergente, encore notée $(z_n)$, de limite $\gamma$. Comme $[\alpha, \beta]$ est fermé, $\gamma \in [\alpha, \beta]$.
> 2. $y$ est continue : $y(\gamma) = \lim y(z_n) = 0$.
> 3. Les $z_n$ étant deux à deux distincts, au plus un d'entre eux est égal à $\gamma$. À partir d'un certain rang, $z_n \neq \gamma$, et $T_n = \frac{0 - 0}{z_n - \gamma} = 0$. Comme $y$ est dérivable en $\gamma$ et $z_n \to \gamma$ avec $z_n \neq \gamma$, $T_n \to y'(\gamma)$. Donc $y'(\gamma) = 0$.
> 4. $y$ et la fonction nulle sont deux solutions qui vérifient les mêmes conditions $y(\gamma) = 0$, $y'(\gamma) = 0$. Par unicité dans Cauchy-Lipschitz, $y = 0$ : c'est absurde. Donc $y$ n'a qu'un nombre fini de zéros dans tout segment.
> 5. Dans $[0, 1]$, $y$ n'a qu'un nombre fini de zéros : il existe $c \in \,]0, 1[$ avec $y(c) \neq 0$, et par continuité $y$ ne s'annule pas sur un intervalle $J$ contenant $c$.

> [!warning]- À surveiller
> - La 5 découle aussi directement du fait que $y$ n'est pas nulle (un point où $y \neq 0$, puis la continuité). Ce que les questions 1 à 4 apportent vraiment, c'est que les zéros sont **isolés** : entre deux zéros, il y a toujours un « zéro suivant ». C'est ce qui sert dans l'exercice suivant.
> - L'argument clé est : zéro de $y$ **et** de $y'$ au même point implique $y = 0$, par unicité de Cauchy-Lipschitz.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Même problème, partie C, question 2.** On suppose maintenant que $b$ est **strictement négative** sur $\mathbb{R}$. On veut montrer qu'une solution non identiquement nulle ne peut pas avoir plus d'un zéro sur $\mathbb{R}$. On suppose par l'absurde qu'une solution $y$ non identiquement nulle a au moins deux zéros.

### Exercice 25 ★★★ (annale 2014 normale, épreuve 1, question C.2)
1. Un résultat préliminaire. Soient $\alpha < \beta$ et $f$ une fonction convexe, deux fois dérivable sur $[\alpha, \beta]$, non identiquement nulle sur $[\alpha, \beta]$ et telle que $f(\alpha) = f(\beta) = 0$. Démontrer que $f < 0$ sur $]\alpha, \beta[$.
2. Démontrer qu'il existe un intervalle $[\alpha, \beta]$ sur lequel $y$ est soit convexe, soit concave.
3. En déduire une contradiction et conclure.

> [!tip]- Indication
> 2. Prendre pour $\alpha$ et $\beta$ deux zéros **consécutifs** de $y$ (l'exercice précédent garantit qu'il en existe) et regarder le signe de $y'' = -by$ entre les deux.

> [!success]- Corrigé
> 1. Par convexité, pour $x = (1 - \lambda)\alpha + \lambda\beta$ avec $\lambda \in [0, 1]$, $f(x) \leqslant (1 - \lambda)f(\alpha) + \lambda f(\beta) = 0$ : $f \leqslant 0$ sur $[\alpha, \beta]$. Supposons $f(c) = 0$ avec $c \in \,]\alpha, \beta[$. Pour $x \in \,]\alpha, c[$, $c$ est entre $x$ et $\beta$ : $c = (1 - \mu)x + \mu\beta$ avec $\mu \in \,]0, 1[$, et $0 = f(c) \leqslant (1 - \mu)f(x)$, donc $f(x) \geqslant 0$, et $f(x) = 0$. De même sur $]c, \beta[$. Alors $f = 0$ sur $[\alpha, \beta]$ : exclu. Donc $f < 0$ sur $]\alpha, \beta[$.
> 2. Soient $t_1 < t_2$ deux zéros de $y$. D'après l'exercice précédent, $y$ n'a qu'un nombre fini de zéros dans $[t_1, t_2]$. Soit $\alpha = t_1$ et $\beta$ le plus petit zéro de $y$ dans $]t_1, t_2]$. Sur $]\alpha, \beta[$, $y$ ne s'annule pas, donc, par le théorème des valeurs intermédiaires, garde un signe constant. Si $y > 0$ sur $]\alpha, \beta[$, alors $y'' = -by > 0$ sur $]\alpha, \beta[$ et $y'' \geqslant 0$ sur $[\alpha, \beta]$ par continuité : $y$ est convexe sur $[\alpha, \beta]$. Si $y < 0$, de même, $y$ est concave.
> 3. Si $y$ est convexe sur $[\alpha, \beta]$ : $y(\alpha) = y(\beta) = 0$ et $y$ n'est pas nulle sur $[\alpha, \beta]$, donc la 1 donne $y < 0$ sur $]\alpha, \beta[$, alors que $y > 0$ : contradiction. Si $y$ est concave, on applique le même argument à $-y$. Conclusion : une solution non nulle a au plus un zéro.

> [!warning]- À surveiller
> - Contrôle avec $b = -1$ : $\operatorname{sh} t$ a exactement un zéro, $\operatorname{ch} t$ aucun. Avec $b = +1$, au contraire, $\sin t$ en a une infinité : l'hypothèse $b < 0$ est essentielle.
> - Sans la finitude des zéros (exercice précédent), « deux zéros consécutifs » n'aurait pas de sens.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2016, épreuve 2, problème 1 : le café au lait et la méthode d'Euler.** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 2.pdf|2016, épreuve 2]], pages 1 à 3. Problème posé à des élèves de première : Aline et Bertrand commandent chacun un café ($15$ cL, servi à $48\,°\mathrm{C}$) et ajoutent chacun $3$ cL de lait à la température ambiante $T_a = 22\,°\mathrm{C}$. Aline verse le lait tout de suite puis attend $3$ minutes avant de boire. Bertrand attend $3$ minutes puis verse le lait. Qui boit le café le plus chaud ? Mélanger un volume $V_1$ à $T_1$ et un volume $V_2$ à $T_2$ donne la température $\frac{V_1T_1 + V_2T_2}{V_1 + V_2}$. La température d'un liquide vérifie $(\mathcal{E})$ : $T'(t) = -0{,}04\big(T(t) - T_a\big)$, $t$ en minutes. **Méthode d'Euler** pour $T' = F(T)$, $T(0) = \alpha$, sur $[0, a]$ : on subdivise $[0, a]$ en $n$ intervalles de même longueur, $0 = t_0 < \cdots < t_n = a$ ; on pose $y_0 = \alpha$, puis $y_{k+1}$ est l'ordonnée en $t_{k+1}$ de la droite $\mathcal{D}_k$ passant par $(t_k, y_k)$ de coefficient directeur $F(y_k)$, et $y_k$ est la valeur approchée de $T(t_k)$.

### Exercice 26 ★★ (annale 2016, épreuve 2, parties A et B)
On applique la méthode d'Euler à $(\mathcal{E})$ sur $[0, 3]$, et on note $T_n(3) = y_n$.
1. (A.I) Exprimer $t_0, \ldots, t_n$.
2. (A.II) Pour $k \in [\![0, n - 1]\!]$, déterminer une équation de la droite $\mathcal{D}_k$.
3. (A.III) En déduire que $y_{k+1} = \big(1 - \frac{0{,}12}{n}\big)y_k + \frac{2{,}64}{n}$.
4. (A.IV) Un élève calcule au tableur la température du café de Bertrand : la cellule B1 contient $22$ (température ambiante), B2 contient $48$ (température initiale), B3 contient $n = 20$, et la colonne B, à partir de B6, contient $y_0 = 48$, $y_1 = 47{,}844$, $y_2 = 47{,}688936$, etc. Quelle formule a-t-il pu saisir en B7 avant de l'étirer vers le bas ? Comment modifier sa feuille pour le café d'Aline ?
5. (A.V) Écrire un algorithme qui renvoie $y_n$ à partir de $\alpha = T(0)$ et de $n$. L'utiliser avec $n = 20$ pour répondre à la question posée aux élèves.
6. (B.I) Pour $\alpha > 0$, déterminer la solution exacte du problème $y' = -0{,}04(y - 22)$, $y(0) = \alpha$.
7. (B.II) Répondre à la question posée aux élèves, avec les températures des deux cafés au lait à $10^{-2}$ près.

> [!success]- Corrigé
> 1. $t_k = \frac{3k}{n}$ pour $0 \leqslant k \leqslant n$.
> 2. Avec $F(y) = -0{,}04(y - 22)$, $\mathcal{D}_k$ a pour équation $y = y_k - 0{,}04(y_k - 22)(t - t_k)$.
> 3. En $t = t_{k+1}$, avec $t_{k+1} - t_k = \frac3n$ : $y_{k+1} = y_k - \frac{0{,}12}{n}(y_k - 22) = \big(1 - \frac{0{,}12}{n}\big)y_k + \frac{2{,}64}{n}$.
> 4. En B7 : « =B6-0,04*3/B3*(B6-B1) », avec B1 et B3 en références absolues (un dollar devant le numéro de ligne), et B6 en référence relative, pour que l'étirement décale seulement B6. Contrôle : $48 - 0{,}006 \times 26 = 47{,}844$. Pour Aline, on remplace la température initiale par celle du mélange : $\frac{15 \times 48 + 3 \times 22}{18} = \frac{131}{3} \approx 43{,}67$.
> 5. Algorithme : entrées $\alpha$ et $n$ ; $y$ prend la valeur $\alpha$ ; pour $k$ allant de $1$ à $n$, $y$ prend la valeur $\big(1 - \frac{0{,}12}{n}\big)y + \frac{2{,}64}{n}$ ; sortie $y$. Avec $n = 20$ : pour Bertrand, $y_{20} \approx 45{,}05$ avec $\alpha = 48$, puis le mélange donne $\frac{15y_{20} + 66}{18} \approx 41{,}21$ ; pour Aline, $\alpha = \frac{131}{3}$ donne aussi $y_{20} \approx 41{,}21$. Même température.
> 6. Équation linéaire $y' = -0{,}04y + 0{,}88$ : la constante $22$ est solution particulière, d'où $y(t) = 22 + (\alpha - 22)e^{-0{,}04t}$.
> 7. Bertrand : le café est à $22 + 26e^{-0{,}12} \approx 45{,}06$ au bout de $3$ minutes, puis le mélange donne $22 + \frac{15}{18} \times 26e^{-0{,}12} = 22 + \frac{65}{3}e^{-0{,}12}$. Aline : $\alpha - 22 = \frac{131}{3} - 22 = \frac{65}{3}$, et au bout de $3$ minutes, $22 + \frac{65}{3}e^{-0{,}12}$. Les deux boivent leur café au lait à la **même** température, $\approx 41{,}22\,°\mathrm{C}$.

> [!warning]- À surveiller
> - Pourquoi l'égalité ? On mesure l'écart à $22\,°\mathrm{C}$ : le refroidissement le multiplie par $e^{-0{,}12}$ et le mélange par $\frac{15}{18}$. Deux multiplications commutent, donc l'ordre n'a pas d'importance. Le schéma d'Euler a la même structure (multiplication par $\big(1 - \frac{0{,}12}{n}\big)^n$), d'où la même égalité à la question 5.
> - La colonne « Temps » du tableur contient l'indice $k$, pas le temps $t_k$ en minutes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Même problème, partie C : convergence de la méthode d'Euler.** On étudie la suite $\big(T_n(3)\big)_{n \geqslant 1}$ quand $n \to +\infty$, avec $\alpha = 48$.

### Exercice 27 ★★ (annale 2016, épreuve 2, partie C)
1. Dans cette question, $n$ est fixé.
   - (1.1) Donner deux réels $a$ et $b$ tels que $y_{k+1} = ay_k + b$ pour tout $k \in [\![0, n - 1]\!]$.
   - (1.2) Déterminer le réel $\ell$ tel que $\ell = a\ell + b$.
   - (1.3) En considérant la suite $(y_k - \ell)$, exprimer $y_n = T_n(3)$ en fonction de $n$.
2. Calculer $\lim_{n \to +\infty} T_n(3)$ et comparer avec la partie B.
3. Déterminer un équivalent de $|T(3) - T_n(3)|$ quand $n \to +\infty$.

> [!tip]- Indication
> 3. Écrire $\big(1 - \frac{0{,}12}{n}\big)^n = \exp\big(n\ln(1 - \frac{0{,}12}{n})\big)$ et pousser le DL de $\ln(1 + u)$ à l'ordre $2$.

> [!success]- Corrigé
> 1. Calcul de $T_n(3)$ à $n$ fixé.
>    - (1.1) $a = 1 - \frac{0{,}12}{n}$ et $b = \frac{2{,}64}{n}$.
>    - (1.2) $\ell = \frac{b}{1 - a} = \frac{2{,}64}{0{,}12} = 22$.
>    - (1.3) $y_{k+1} - 22 = a(y_k - 22)$ : la suite $(y_k - 22)$ est géométrique, donc $y_n - 22 = a^n(48 - 22)$ et
> $$T_n(3) = 22 + 26\Big(1 - \frac{0{,}12}{n}\Big)^n.$$
> 2. $n\ln\big(1 - \frac{0{,}12}{n}\big) \to -0{,}12$, donc $T_n(3) \to 22 + 26e^{-0{,}12}$, qui est exactement $T(3)$ d'après la partie B : la méthode converge.
> 3. $n\ln\big(1 - \frac{0{,}12}{n}\big) = -0{,}12 - \frac{0{,}0072}{n} + o\big(\frac1n\big)$, donc $\big(1 - \frac{0{,}12}{n}\big)^n = e^{-0{,}12}\big(1 - \frac{0{,}0072}{n} + o\big(\frac1n\big)\big)$. Alors
> $$T(3) - T_n(3) = 26e^{-0{,}12} \cdot \frac{0{,}0072}{n} + o\Big(\frac1n\Big), \qquad |T(3) - T_n(3)| \sim \frac{0{,}1872\,e^{-0{,}12}}{n} \approx \frac{0{,}166}{n}.$$

> [!warning]- À surveiller
> - L'erreur est en $\frac1n$ : la méthode d'Euler est **d'ordre 1**. Diviser le pas par $10$ divise l'erreur par $10$.
> - Contrôle numérique : pour $n = 100$, $n\big(T(3) - T_n(3)\big) \approx 0{,}1662$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
