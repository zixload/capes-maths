---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 5"
---

# TD 18 — Dérivée d'une fonction

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 16, TD 17, TD 22.

**Cours** : [[15 - Notes de cours/11 - Fonctions d'une variable réelle/02 - Dérivabilité, Rolle et accroissements finis|Dérivabilité, Rolle et accroissements finis]] · livre Exo7 Analyse, chapitre 5.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Dérivée** : $f$ est dérivable en $x_0$ si le taux d'accroissement $\frac{f(x) - f(x_0)}{x - x_0}$ a une limite finie $f'(x_0)$ quand $x \to x_0$. La tangente en $x_0$ a pour équation $y = f'(x_0)(x - x_0) + f(x_0)$.
> - Dérivable en $x_0$ $\Rightarrow$ continue en $x_0$ ; la réciproque est fausse ($|x|$ en $0$).
> - Dérivées à droite et à gauche : $f$ est dérivable en $x_0$ si et seulement si elles existent et sont égales.
>
> **Calculs** : $(fg)' = f'g + fg'$, $\big(\frac fg\big)' = \frac{f'g - fg'}{g^2}$, $(g \circ f)' = (g' \circ f) \times f'$, $(f^{-1})'(y) = \frac{1}{f'(f^{-1}(y))}$ si $f'(f^{-1}(y)) \neq 0$.
> - **Formule de Leibniz** : $(fg)^{(n)} = \sum_{k=0}^n \binom nk f^{(n-k)}g^{(k)}$.
> - $f$ est de **classe $\mathcal{C}^n$** si elle est $n$ fois dérivable et si $f^{(n)}$ est continue.
>
> **Extremum local** : si $f$ est dérivable en un point $c$ **intérieur** à $I$ où elle a un extremum local, alors $f'(c) = 0$. La réciproque est fausse ($x^3$ en $0$).
>
> **Théorèmes** (pour $f$ continue sur $[a, b]$ et dérivable sur $]a, b[$) :
> - **Rolle** : si $f(a) = f(b)$, il existe $c \in \, ]a, b[$ tel que $f'(c) = 0$.
> - **Accroissements finis** (TAF) : il existe $c \in \, ]a, b[$ tel que $f(b) - f(a) = f'(c)(b - a)$.
> - **Inégalité des accroissements finis** : si $|f'| \leqslant M$ sur $]a, b[$, alors $|f(b) - f(a)| \leqslant M|b - a|$.
> - **Monotonie** : sur un intervalle, $f' \geqslant 0 \iff f$ croissante ; $f' > 0 \Rightarrow f$ strictement croissante ; $f' = 0 \iff f$ constante.
> - **Règle de L'Hospital** : si $f(x_0) = g(x_0) = 0$, $g'$ ne s'annule pas près de $x_0$ (sauf en $x_0$) et $\frac{f'}{g'} \to \ell$ en $x_0$, alors $\frac fg \to \ell$ en $x_0$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 5 d'Exo7 Analyse, avec des corrigés rédigés pour toi.*

**§ 1 — Dérivée**

### Exercice 1 ★
*Exo7 Analyse, chapitre 5, mini-exercices du § 1, n° 1, 2 et 3.*

1. Montrer que la fonction $f(x) = x^3$ est dérivable en tout point $x_0 \in \mathbb{R}$ et que $f'(x_0) = 3x_0^2$.
2. Montrer que la fonction $f(x) = \sqrt x$ est dérivable en tout point $x_0 > 0$ et que $f'(x_0) = \frac{1}{2\sqrt{x_0}}$.
3. Montrer que la fonction $f(x) = \sqrt x$ (qui est continue en $x_0 = 0$) n'est pas dérivable en $x_0 = 0$.

> [!tip]- Indication
> Revenir à la définition : calculer le taux d'accroissement et sa limite. Pour $\sqrt x$, quantité conjuguée.

> [!success]- Corrigé
> 1. $x^3 - x_0^3 = (x - x_0)(x^2 + xx_0 + x_0^2)$, donc $\frac{x^3 - x_0^3}{x - x_0} = x^2 + xx_0 + x_0^2 \to 3x_0^2$.
> 2. $\frac{\sqrt x - \sqrt{x_0}}{x - x_0} = \frac{1}{\sqrt x + \sqrt{x_0}} \to \frac{1}{2\sqrt{x_0}}$, par continuité de $\sqrt{\phantom{x}}$ en $x_0$.
> 3. Pour $x > 0$ : $\frac{\sqrt x - 0}{x - 0} = \frac{1}{\sqrt x} \to +\infty$. La limite n'est pas finie : $\sqrt{\phantom{x}}$ n'est pas dérivable en $0$ (la courbe a une tangente verticale).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7 Analyse, chapitre 5, mini-exercices du § 1, n° 4 et 5.*

1. Calculer l'équation de la tangente $(T_0)$ à la courbe d'équation $y = x^3 - x^2 - x$ au point d'abscisse $x_0 = 2$. Calculer $x_1$ afin que la tangente $(T_1)$ au point d'abscisse $x_1$ soit parallèle à $(T_0)$.
2. Montrer que si une fonction $f$ est paire et dérivable, alors $f'$ est une fonction impaire.

> [!success]- Corrigé
> 1. $f(2) = 8 - 4 - 2 = 2$ et $f'(x) = 3x^2 - 2x - 1$, donc $f'(2) = 7$ : $(T_0) : y = 7(x - 2) + 2 = 7x - 12$. Deux tangentes sont parallèles si elles ont la même pente : $3x_1^2 - 2x_1 - 1 = 7 \iff 3x_1^2 - 2x_1 - 8 = 0 \iff x_1 \in \big\{2, -\frac43\big\}$. Donc $x_1 = -\frac43$.
> 2. On dérive $f(-x) = f(x)$ (composée avec $x \mapsto -x$) : $-f'(-x) = f'(x)$, donc $f'$ est impaire. Par le taux d'accroissement : $\frac{f(-x_0 + h) - f(-x_0)}{h} = \frac{f(x_0 - h) - f(x_0)}{h} = -\frac{f(x_0 - h) - f(x_0)}{-h} \to -f'(x_0)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Calcul des dérivées**

### Exercice 3 ★
*Exo7 Analyse, chapitre 5, mini-exercices du § 2, n° 1 et 2.*

1. Calculer les dérivées des fonctions suivantes :
$$f_1(x) = x\ln x, \quad f_2(x) = \sin\frac1x, \quad f_3(x) = \sqrt{1 + \sqrt{1 + x^2}},$$
$$f_4(x) = \Big(\ln\Big(\frac{1 + x}{1 - x}\Big)\Big)^{\frac13}, \quad f_5(x) = x^x, \quad f_6(x) = \arctan x + \arctan\frac1x.$$
2. On note $\Delta(f) = \frac{f'}{f}$. Calculer $\Delta(f \times g)$.

> [!tip]- Indication
> 1. Pour $f_4$, la racine cubique $u^{1/3}$ est dérivable là où $u \neq 0$, de dérivée $\frac13u^{-2/3}u'$. Pour $f_5$, écris $x^x = e^{x\ln x}$.

> [!success]- Corrigé
> 1. Les six dérivées :
>    - $f_1'(x) = \ln x + 1$ sur $]0, +\infty[$ ;
>    - $f_2'(x) = -\frac{1}{x^2}\cos\frac1x$ sur $\mathbb{R}^*$ ;
>    - $f_3'(x) = \frac{1}{2\sqrt{1 + \sqrt{1 + x^2}}} \cdot \frac{x}{\sqrt{1 + x^2}}$ sur $\mathbb{R}$ ;
>    - $f_4$ est définie sur $]-1, 1[$, et avec $u(x) = \ln\frac{1 + x}{1 - x} = \ln(1 + x) - \ln(1 - x)$, $u'(x) = \frac{1}{1 + x} + \frac{1}{1 - x} = \frac{2}{1 - x^2}$. Pour $x \neq 0$ (là où $u(x) \neq 0$) : $f_4'(x) = \frac{2}{3(1 - x^2)}\,u(x)^{-2/3}$ ;
>    - $f_5'(x) = (\ln x + 1)\,x^x$ sur $]0, +\infty[$ ;
>    - $f_6'(x) = \frac{1}{1 + x^2} - \frac{1}{x^2}\cdot\frac{1}{1 + \frac{1}{x^2}} = 0$ sur $\mathbb{R}^*$ (TD 17 : $f_6$ vaut $\pm\frac\pi2$).
> 2. $\Delta(fg) = \frac{f'g + fg'}{fg} = \frac{f'}{f} + \frac{g'}{g} = \Delta(f) + \Delta(g)$ : c'est la **dérivée logarithmique**, $\Delta(f) = (\ln|f|)'$, qui transforme produits en sommes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7 Analyse, chapitre 5, mini-exercices du § 2, n° 3, 4 et 5.*

1. Soit $f : \, ]1, +\infty[ \, \to \, ]-1, +\infty[$ définie par $f(x) = x\ln(x) - x$. Montrer que $f$ est une bijection. Notons $g = f^{-1}$. Calculer $g(0)$ et $g'(0)$.
2. Calculer les dérivées successives de $f(x) = \ln(1 + x)$.
3. Calculer les dérivées successives de $f(x) = \ln(x) \cdot x^3$.

> [!tip]- Indication
> 3. Formule de Leibniz : les dérivées de $x^3$ sont nulles à partir de la quatrième.

> [!success]- Corrigé
> 1. $f'(x) = \ln x > 0$ sur $]1, +\infty[$ : $f$ est continue et strictement croissante, avec $f(x) \to -1$ en $1^+$ et $f(x) = x(\ln x - 1) \to +\infty$ en $+\infty$. C'est une bijection de $]1, +\infty[$ sur $]-1, +\infty[$. Puis $f(x) = 0 \iff \ln x = 1 \iff x = e$, donc $g(0) = e$, et $g'(0) = \frac{1}{f'(e)} = \frac{1}{\ln e} = 1$.
> 2. $f'(x) = \frac{1}{1 + x}$, $f''(x) = \frac{-1}{(1 + x)^2}$, $f'''(x) = \frac{2}{(1 + x)^3}$, et par récurrence, pour $n \geqslant 1$ : $f^{(n)}(x) = \frac{(-1)^{n-1}(n - 1)!}{(1 + x)^n}$.
> 3. $f'(x) = 3x^2\ln x + x^2$, $f''(x) = 6x\ln x + 5x$, $f'''(x) = 6\ln x + 11$. Pour $n \geqslant 4$, la formule de Leibniz ne garde que les termes $k \leqslant 3$ :
> $$f^{(n)}(x) = \sum_{k=0}^{3} \binom nk (x^3)^{(k)}\ln^{(n-k)}(x).$$
>    On utilise $\ln^{(m)}(x) = (-1)^{m-1}(m - 1)!\,x^{-m}$. Le calcul (on factorise $(-1)^n(n - 4)!\,x^{3-n}$ ; le crochet restant vaut $6$) donne $f^{(n)}(x) = \frac{6(-1)^n(n - 4)!}{x^{n-3}}$. Contrôle pour $n = 4$ : $f^{(4)}(x) = (6\ln x + 11)' = \frac6x$.

> [!warning]- À surveiller
> - Au 3, on peut aussi dériver directement $f'''(x) = 6\ln x + 11$ : $f^{(n)} = 6\ln^{(n-3)}$ pour $n \geqslant 4$. C'est plus rapide que Leibniz, et c'est un bon contrôle.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Extremum local, théorème de Rolle**

### Exercice 5 ★
*Exo7 Analyse, chapitre 5, mini-exercices du § 3, n° 1 et 2.*

1. Donner des fonctions vérifiant : $f_1$ admet deux minimums locaux et un maximum local ; $f_2$ admet un minimum local qui n'est pas global et un maximum local qui est global ; $f_3$ admet une infinité d'extremums locaux ; $f_4$ n'admet aucun extremum local.
2. Calculer en quel point la fonction $f(x) = ax^2 + bx + c$ admet un extremum local.

> [!success]- Corrigé
> 1. Exemples :
>    - $f_1(x) = x^4 - 2x^2$ : minimums en $\pm 1$, maximum en $0$ ($f_1'(x) = 4x(x^2 - 1)$) ;
>    - $f_2(x) = 2x^2 - x^4$ : $f_2'(x) = 4x(1 - x^2)$. Minimum local en $0$ (valeur $0$), qui n'est pas global car $f_2 \to -\infty$ en $\pm\infty$ ; maximum local en $1$ (valeur $1$), qui est global car $1 - f_2(x) = (x^2 - 1)^2 \geqslant 0$ ;
>    - $f_3(x) = \sin x$ ;
>    - $f_4(x) = x$ (ou $x^3$).
> 2. Si $a \neq 0$ : $f'(x) = 2ax + b$ s'annule en changeant de signe en $x = -\frac{b}{2a}$, où $f$ a un extremum (minimum si $a > 0$, maximum si $a < 0$). Si $a = 0$ et $b \neq 0$ : aucun extremum. Si $a = b = 0$ : $f$ est constante, et chaque point est un extremum (non strict).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7 Analyse, chapitre 5, mini-exercices du § 3, n° 3 et 4.*

1. Soit $f : [0, 2] \to \mathbb{R}$ une fonction deux fois dérivable telle que $f(0) = f(1) = f(2) = 0$. Montrer qu'il existe $c_1, c_2$ tels que $f'(c_1) = 0$ et $f'(c_2) = 0$. Montrer qu'il existe $c_3$ tel que $f''(c_3) = 0$.
2. Montrer que chacune des trois hypothèses du théorème de Rolle est nécessaire.

> [!success]- Corrigé
> 1. Rolle sur $[0, 1]$ et sur $[1, 2]$ donne $c_1 \in \, ]0, 1[$ et $c_2 \in \, ]1, 2[$ avec $f'(c_1) = f'(c_2) = 0$ ; ils sont distincts. $f'$ est dérivable, donc continue, sur $[c_1, c_2]$ : Rolle appliqué à $f'$ donne $c_3 \in \, ]c_1, c_2[$ avec $f''(c_3) = 0$.
> 2. Chaque fois, toutes les hypothèses sauf une sont vraies, et la conclusion est fausse :
>    - sans continuité sur $[a, b]$ : $f(x) = x$ sur $[0, 1[$ et $f(1) = 0$ (alors $f(0) = f(1)$, mais $f' = 1$) ;
>    - sans dérivabilité sur $]a, b[$ : $f(x) = |x|$ sur $[-1, 1]$ ($f'$ vaut $\pm 1$, et $f$ n'est pas dérivable en $0$) ;
>    - sans $f(a) = f(b)$ : $f(x) = x$ sur $[0, 1]$.

> [!warning]- À surveiller
> - Au 1, il faut dire que $c_1 \neq c_2$ (ils sont dans des intervalles disjoints) : sinon Rolle sur $[c_1, c_2]$ n'a pas de sens.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Théorème des accroissements finis**

### Exercice 7 ★
*Exo7 Analyse, chapitre 5, mini-exercices du § 4, n° 1, 2 et 3.*

1. Soit $f(x) = \frac{x^3}{3} + \frac{x^2}{2} - 2x + 2$. Étudier la fonction $f$. Tracer son graphe. Montrer que $f$ admet un minimum local et un maximum local.
2. Soit $f(x) = \sqrt x$. Appliquer le théorème des accroissements finis sur l'intervalle $[100, 101]$. En déduire l'encadrement $10 + \frac{1}{22} \leqslant \sqrt{101} \leqslant 10 + \frac{1}{20}$.
3. Appliquer le théorème des accroissements finis pour montrer que $\ln(1 + x) - \ln(x) < \frac1x$ pour tout $x > 0$.

> [!success]- Corrigé
> 1. $f'(x) = x^2 + x - 2 = (x - 1)(x + 2)$ : $f$ croît sur $]-\infty, -2]$, décroît sur $[-2, 1]$, croît sur $[1, +\infty[$, avec $f \to \pm\infty$ en $\pm\infty$. Maximum local $f(-2) = \frac{16}{3}$, minimum local $f(1) = \frac56$ ; ils ne sont pas globaux.
> 2. Il existe $c \in \, ]100, 101[$ tel que $\sqrt{101} - 10 = \frac{1}{2\sqrt c}$. Comme $10 < \sqrt c < \sqrt{101} < 11$ : $\frac{1}{22} < \frac{1}{2\sqrt c} < \frac{1}{20}$.
> 3. Sur $[x, x + 1]$ : $\ln(x + 1) - \ln x = \frac1c$ avec $c \in \, ]x, x + 1[$, donc $\frac1c < \frac1x$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7 Analyse, chapitre 5, mini-exercices du § 4, n° 4 et 5.*

1. Soit $f(x) = e^x$. Que donne l'inégalité des accroissements finis sur $[0, x]$ (pour $x > 0$) ?
2. Appliquer la règle de L'Hospital pour calculer les limites suivantes, quand $x \to 0$ : $\frac{x}{(1 + x)^n - 1}$ ; $\frac{\ln(x + 1)}{\sqrt x}$ ; $\frac{1 - \cos x}{\tan x}$ ; $\frac{x - \sin x}{x^3}$.

> [!success]- Corrigé
> 1. Sur $[0, x]$, $f' = \exp$ vérifie $1 \leqslant f' \leqslant e^x$. L'inégalité des accroissements finis donne $x \leqslant e^x - 1 \leqslant xe^x$.
> 2. Les quatre limites (en vérifiant à chaque fois que numérateur et dénominateur tendent vers $0$) :
>    - $\frac{1}{n(1 + x)^{n-1}} \to \frac1n$, donc $\frac{x}{(1 + x)^n - 1} \to \frac1n$ ;
>    - $\frac{\frac{1}{1 + x}}{\frac{1}{2\sqrt x}} = \frac{2\sqrt x}{1 + x} \to 0$ (limite à droite) ;
>    - $\frac{\sin x}{1 + \tan^2 x} \to 0$ ;
>    - on applique la règle trois fois : $\frac{1 - \cos x}{3x^2}$, puis $\frac{\sin x}{6x}$, puis $\frac{\cos x}{6} \to \frac16$. Donc $\frac{x - \sin x}{x^3} \to \frac16$.

> [!warning]- À surveiller
> - La règle de L'Hospital ne s'applique qu'aux formes « $\frac00$ » (ou « $\frac\infty\infty$ ») : vérifie-le avant chaque application, surtout quand on l'enchaîne.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Complément du programme 2027 : fonctions à valeurs complexes**

### Exercice 9 ★★
*Exercice classique : le programme demande l'extension de la dérivation aux fonctions à valeurs complexes, et ce qui ne s'étend pas.*

Une fonction $f = u + iv : I \to \mathbb{C}$ (avec $u = \operatorname{Re}f$, $v = \operatorname{Im}f$) est dérivable si $u$ et $v$ le sont, et alors $f' = u' + iv'$.
1. Pour $a = \alpha + i\beta \in \mathbb{C}$, montrer que $t \mapsto e^{at} = e^{\alpha t}(\cos\beta t + i\sin\beta t)$ est dérivable de dérivée $t \mapsto ae^{at}$.
2. Soit $f(t) = e^{it}$ sur $[0, 2\pi]$. Vérifier que $f(0) = f(2\pi)$, mais que $f'$ ne s'annule pas. Que dire du théorème de Rolle pour les fonctions à valeurs complexes ?
3. On admet l'inégalité des accroissements finis : si $|f'| \leqslant M$ sur $[a, b]$, alors $|f(b) - f(a)| \leqslant M(b - a)$. La vérifier sur $f(t) = e^{it}$, et en déduire que $|\sin x| \leqslant |x|$ pour tout réel $x$.

> [!success]- Corrigé
> 1. $u(t) = e^{\alpha t}\cos\beta t$ et $v(t) = e^{\alpha t}\sin\beta t$ sont dérivables, avec $u' = e^{\alpha t}(\alpha\cos\beta t - \beta\sin\beta t)$ et $v' = e^{\alpha t}(\alpha\sin\beta t + \beta\cos\beta t)$. On vérifie que $u' + iv' = (\alpha + i\beta)e^{\alpha t}(\cos\beta t + i\sin\beta t) = ae^{at}$.
> 2. $f(0) = 1 = f(2\pi)$, et $f'(t) = ie^{it}$ est de module $1$ : elle ne s'annule jamais. **Le théorème de Rolle est faux** pour les fonctions à valeurs complexes (de même que l'égalité des accroissements finis).
> 3. $|f'(t)| = 1$, donc $|e^{ib} - e^{ia}| \leqslant |b - a|$. Avec $a = -x$ et $b = x$ : $|e^{ix} - e^{-ix}| = 2|\sin x| \leqslant 2|x|$.

> [!warning]- À surveiller
> - Ce qui s'étend aux fonctions à valeurs complexes : les règles de calcul des dérivées et l'**inégalité** des accroissements finis. Ce qui ne s'étend pas : Rolle, l'**égalité** des accroissements finis, et tout ce qui utilise l'ordre (monotonie, signe de $f'$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Fonctions dérivables » (fic00013) en entier.*

**§ A — Calculs**

### Exercice 10 ★
*Exo7, fiche « Fonctions dérivables », exercice 1.*

Déterminer $a, b \in \mathbb{R}$ de manière à ce que la fonction $f$ définie sur $\mathbb{R}_+$ par $f(x) = \sqrt x$ si $0 \leqslant x \leqslant 1$ et $f(x) = ax^2 + bx + 1$ si $x > 1$ soit dérivable sur $\mathbb{R}_+^*$.

> [!tip]- Indication
> Seul le point $1$ pose problème : écris d'abord la continuité, puis l'égalité des dérivées à gauche et à droite.

> [!success]- Corrigé
> $f$ est dérivable sur $]0, 1[$ et sur $]1, +\infty[$. En $1$, la continuité impose $a + b + 1 = f(1) = 1$, soit $b = -a$. Alors, pour $x > 1$, $\frac{f(x) - f(1)}{x - 1} = \frac{ax^2 - ax}{x - 1} = ax \to a$ : la dérivée à droite vaut $a$. La dérivée à gauche est celle de $\sqrt{\phantom{x}}$, soit $\frac12$. Donc $f$ est dérivable sur $\mathbb{R}_+^*$ si et seulement si **$a = \frac12$ et $b = -\frac12$**.

> [!warning]- À surveiller
> - Sans la continuité, le taux d'accroissement à droite tend vers l'infini : il faut toujours l'imposer **avant** de comparer les dérivées.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Fonctions dérivables », exercice 2.*

Soit $f : \mathbb{R}^* \to \mathbb{R}$ définie par $f(x) = x^2\sin\frac1x$. Montrer que $f$ est prolongeable par continuité en $0$ ; on note encore $f$ la fonction prolongée. Montrer que $f$ est dérivable sur $\mathbb{R}$ mais que $f'$ n'est pas continue en $0$.

> [!success]- Corrigé
> $|f(x)| \leqslant x^2 \to 0$ : on prolonge par $f(0) = 0$. En $0$ : $\Big|\frac{f(x) - f(0)}{x}\Big| = \big|x\sin\frac1x\big| \leqslant |x| \to 0$, donc $f'(0) = 0$. Sur $\mathbb{R}^*$ : $f'(x) = 2x\sin\frac1x - \cos\frac1x$. Le premier terme tend vers $0$, mais $\cos\frac1x$ n'a pas de limite en $0$ (prendre $x_n = \frac{1}{2n\pi}$ et $y_n = \frac{1}{(2n + 1)\pi}$). Donc $f'$ n'a pas de limite en $0$ : elle n'est pas continue en $0$.

> [!warning]- À surveiller
> - Une fonction dérivable n'est pas forcément $\mathcal{C}^1$. Pour calculer $f'(0)$, il faut revenir au **taux d'accroissement** : calculer $\lim_0 f'$ ne prouve rien ici.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Fonctions dérivables », exercice 3.*

Étudier la dérivabilité des fonctions suivantes :
1. $f_1(x) = x^2\cos\frac1x$ si $x \neq 0$, $f_1(0) = 0$ ;
2. $f_2(x) = \sin x \cdot \sin\frac1x$ si $x \neq 0$, $f_2(0) = 0$ ;
3. $f_3(x) = \dfrac{|x|\sqrt{x^2 - 2x + 1}}{x - 1}$ si $x \neq 1$, $f_3(1) = 1$.

> [!tip]- Indication
> 3. $\sqrt{x^2 - 2x + 1} = |x - 1|$.

> [!success]- Corrigé
> 1. Comme à l'exercice précédent : $f_1$ est dérivable sur $\mathbb{R}^*$, et $\big|\frac{f_1(x)}{x}\big| \leqslant |x| \to 0$, donc $f_1$ est dérivable sur $\mathbb{R}$, avec $f_1'(0) = 0$.
> 2. $f_2$ est dérivable sur $\mathbb{R}^*$, et continue en $0$ ($|f_2(x)| \leqslant |x|$). Mais $\frac{f_2(x)}{x} = \frac{\sin x}{x}\sin\frac1x$ : le premier facteur tend vers $1$, le second n'a pas de limite, donc le produit non plus. $f_2$ **n'est pas dérivable en $0$**.
> 3. Pour $x \neq 1$, $f_3(x) = \frac{|x|\,|x - 1|}{x - 1}$ vaut $-|x|$ si $x < 1$ et $x$ si $x > 1$.
>    - En $0$ : $f_3(x) = -|x|$ près de $0$, de dérivées à droite $-1$ et à gauche $1$ : **pas dérivable en $0$**.
>    - En $1$ : $f_3(x) \to -1$ à gauche et $\to 1$ à droite : $f_3$ n'est même pas continue en $1$, donc **pas dérivable en $1$**.
>    - Ailleurs, $f_3$ est dérivable.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Fonctions dérivables », exercice 4.*

Soit $n \geqslant 2$ un entier fixé et $f : \mathbb{R}_+ \to \mathbb{R}$ définie par $f(x) = \dfrac{1 + x^n}{(1 + x)^n}$.
1. Questions sur $f'$.
   1. Montrer que $f$ est dérivable sur $\mathbb{R}_+$ et calculer $f'(x)$ pour $x \geqslant 0$.
   2. En étudiant le signe de $f'(x)$ sur $\mathbb{R}_+$, montrer que $f$ atteint un minimum sur $\mathbb{R}_+$, que l'on déterminera.
2. Deux inégalités.
   1. En déduire l'inégalité $(1 + x)^n \leqslant 2^{n-1}(1 + x^n)$ pour tout $x \in \mathbb{R}_+$.
   2. Montrer que si $x, y \in \mathbb{R}_+$, alors $(x + y)^n \leqslant 2^{n-1}(x^n + y^n)$.

> [!success]- Corrigé
> 1. $f$ est un quotient de fonctions dérivables dont le dénominateur ne s'annule pas sur $\mathbb{R}_+$.
>    1. En factorisant $n(1 + x)^{n-1}$ au numérateur :
> $$f'(x) = \frac{nx^{n-1}(1 + x)^n - n(1 + x^n)(1 + x)^{n-1}}{(1 + x)^{2n}} = \frac{n\big(x^{n-1}(1 + x) - 1 - x^n\big)}{(1 + x)^{n+1}},$$
>       c'est-à-dire $f'(x) = \frac{n(x^{n-1} - 1)}{(1 + x)^{n+1}}$.
>    2. $f'(x) < 0$ sur $[0, 1[$ et $f'(x) > 0$ sur $]1, +\infty[$ : $f$ atteint son minimum en $1$, égal à $f(1) = \frac{2}{2^n} = 2^{1-n}$.
> 2. On utilise ce minimum.
>    1. $f(x) \geqslant 2^{1-n}$ s'écrit $(1 + x)^n \leqslant 2^{n-1}(1 + x^n)$.
>    2. Si $y = 0$, c'est $x^n \leqslant 2^{n-1}x^n$, vrai. Si $y > 0$, on applique 2.1 à $\frac xy$ et on multiplie par $y^n$ : $(x + y)^n \leqslant 2^{n-1}(x^n + y^n)$.

> [!warning]- À surveiller
> - Le 2.2 se lit aussi $\big(\frac{x + y}{2}\big)^n \leqslant \frac{x^n + y^n}{2}$ : c'est la **convexité** de $t \mapsto t^n$ sur $\mathbb{R}_+$, qu'on retrouvera plus tard.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Théorème de Rolle et accroissements finis**

### Exercice 14 ★★
*Exo7, fiche « Fonctions dérivables », exercice 5.*

Montrer que le polynôme $X^n + aX + b$ ($a$ et $b$ réels, $n \geqslant 2$) admet au plus trois racines réelles.

> [!tip]- Indication
> Par l'absurde avec quatre racines, et Rolle deux fois.

> [!success]- Corrigé
> Si $n = 2$, un polynôme de degré $2$ a au plus deux racines. Soit $n \geqslant 3$, et supposons que $P = X^n + aX + b$ a au moins quatre racines réelles distinctes $x_1 < x_2 < x_3 < x_4$. Par Rolle sur $[x_1, x_2]$, $[x_2, x_3]$ et $[x_3, x_4]$, $P'$ a trois racines distinctes ; puis, par Rolle entre ces racines, $P''$ en a deux distinctes. Or $P'' = n(n - 1)X^{n-2}$ n'a que $0$ comme racine : contradiction.

> [!warning]- À surveiller
> - Rolle donne des racines **distinctes** de $P'$, car elles sont dans des intervalles ouverts disjoints. C'est ce qui permet d'itérer.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★★
*Exo7, fiche « Fonctions dérivables », exercice 6.*

Montrer que le polynôme $P_n$ défini par $P_n(t) = \Big[\big(1 - t^2\big)^n\Big]^{(n)}$ est un polynôme de degré $n$ dont les racines sont réelles, simples, et appartiennent à $[-1, 1]$.

> [!tip]- Indication
> $Q = (1 - t^2)^n = (1 - t)^n(1 + t)^n$ a $-1$ et $1$ pour racines d'ordre $n$ : ses dérivées $Q^{(k)}$, pour $k < n$, s'annulent encore en $\pm 1$. Montre par récurrence que $Q^{(k)}$ a au moins $k$ racines distinctes dans $]-1, 1[$.

> [!success]- Corrigé
> **Degré.** $Q = (1 - t^2)^n$ est de degré $2n$, de coefficient dominant $(-1)^n$ ; sa dérivée $n$-ième est de degré $n$, de coefficient dominant $(-1)^n\frac{(2n)!}{n!} \neq 0$.
>
> **Racines.** Comme $\pm 1$ sont racines d'ordre $n$ de $Q$, ce sont des racines de $Q^{(k)}$ pour tout $k \leqslant n - 1$. Montrons par récurrence sur $k \in [\![0, n]\!]$ que $Q^{(k)}$ a au moins $k$ racines distinctes dans $]-1, 1[$. C'est vrai pour $k = 0$. Si c'est vrai pour un $k \leqslant n - 1$, alors $Q^{(k)}$ s'annule en $-1$, en ces $k$ points et en $1$, soit $k + 2$ points distincts. Rolle entre deux points consécutifs donne $k + 1$ racines distinctes de $Q^{(k+1)}$ dans $]-1, 1[$.
>
> Pour $k = n$ : $P_n = Q^{(n)}$ a au moins $n$ racines distinctes dans $]-1, 1[$. Comme il est de degré $n$, ce sont toutes ses racines, et elles sont simples.

> [!warning]- À surveiller
> - Les $P_n$ sont, à une constante près, les **polynômes de Legendre**. Ce raisonnement (Rolle itéré sur des racines multiples) revient dans l'annale 2016 de la partie 3.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★
*Exo7, fiche « Fonctions dérivables », exercice 7.*

Dans l'application du théorème des accroissements finis à la fonction $f(x) = \alpha x^2 + \beta x + \gamma$ sur l'intervalle $[a, b]$, préciser le nombre « $c$ » de $]a, b[$. Donner une interprétation géométrique.

> [!success]- Corrigé
> $f(b) - f(a) = \alpha(b^2 - a^2) + \beta(b - a) = (b - a)\big(\alpha(a + b) + \beta\big)$ et $f'(c) = 2\alpha c + \beta$. Si $\alpha \neq 0$, l'égalité $f(b) - f(a) = f'(c)(b - a)$ donne **$c = \frac{a + b}{2}$** (si $\alpha = 0$, tout $c$ convient). Géométriquement : pour une parabole, la tangente au point d'abscisse le **milieu** de $[a, b]$ est parallèle à la corde joignant les points d'abscisses $a$ et $b$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Fonctions dérivables », exercice 8.*

Soient $x$ et $y$ réels avec $0 < x < y$.
1. Montrer que $x < \dfrac{y - x}{\ln y - \ln x} < y$.
2. On considère la fonction $f$ définie sur $[0, 1]$ par $f(\alpha) = \ln\big(\alpha x + (1 - \alpha)y\big) - \alpha\ln x - (1 - \alpha)\ln y$. De l'étude de $f$, déduire que pour tout $\alpha \in \, ]0, 1[$ : $\alpha\ln x + (1 - \alpha)\ln y < \ln\big(\alpha x + (1 - \alpha)y\big)$. Interprétation géométrique ?

> [!tip]- Indication
> 1. Accroissements finis pour $\ln$ sur $[x, y]$. 2. Calcule $f''$ : $f'$ est strictement monotone, et $f(0) = f(1) = 0$.

> [!success]- Corrigé
> 1. Il existe $c \in \, ]x, y[$ tel que $\ln y - \ln x = \frac{y - x}{c}$, donc $\frac{y - x}{\ln y - \ln x} = c \in \, ]x, y[$. (Ce nombre est la **moyenne logarithmique** de $x$ et $y$.)
> 2. On étudie $f$ sur $[0, 1]$.
>    - $f(0) = \ln y - \ln y = 0$ et $f(1) = 0$. Puis $f'(\alpha) = \frac{x - y}{\alpha x + (1 - \alpha)y} - \ln x + \ln y$ et $f''(\alpha) = -\frac{(x - y)^2}{(\alpha x + (1 - \alpha)y)^2} < 0$ : $f'$ est strictement décroissante.
>    - Par Rolle, $f'$ s'annule en un $c \in \, ]0, 1[$ ; donc $f' > 0$ sur $[0, c[$ et $f' < 0$ sur $]c, 1]$. Ainsi $f$ croît strictement de $f(0) = 0$ sur $[0, c]$, puis décroît strictement jusqu'à $f(1) = 0$ : $f > 0$ sur $]0, 1[$, ce qui est l'inégalité voulue.
>    - Interprétation : la corde qui joint les points d'abscisses $x$ et $y$ de la courbe de $\ln$ est **en dessous** de la courbe ; $\ln$ est concave.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Divers**

### Exercice 18 ★
*Exo7, fiche « Fonctions dérivables », exercice 9.*

Déterminer les extremums de $f(x) = x^4 - x^3 + 1$ sur $\mathbb{R}$.

> [!success]- Corrigé
> $f'(x) = 4x^3 - 3x^2 = x^2(4x - 3)$ s'annule en $0$ et en $\frac34$. $f' < 0$ sur $]-\infty, 0[$ et sur $\big]0, \frac34\big[$, et $f' > 0$ sur $\big]\frac34, +\infty\big[$. Donc $f$ décroît sur $\big]-\infty, \frac34\big]$ et croît ensuite : **minimum global en $\frac34$**, égal à $f\big(\frac34\big) = \frac{81}{256} - \frac{27}{64} + 1 = \frac{229}{256}$. En $0$, $f'$ s'annule **sans changer de signe** : ce n'est pas un extremum. Il n'y a pas de maximum ($f \to +\infty$).

> [!warning]- À surveiller
> - $f'(0) = 0$ ne suffit pas : il faut un changement de signe de $f'$. C'est la réciproque fausse du théorème sur les extremums.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★★
*Exo7, fiche « Fonctions dérivables », exercice 10.*

Soient $f, g : [a, b] \to \mathbb{R}$ deux fonctions continues sur $[a, b]$ ($a < b$) et dérivables sur $]a, b[$. On suppose que $g'(x) \neq 0$ pour tout $x \in \, ]a, b[$.
1. Montrer que $g(x) \neq g(a)$ pour tout $x \in \, ]a, b]$.
2. Posons $p = \frac{f(b) - f(a)}{g(b) - g(a)}$ et $h(x) = f(x) - pg(x)$ pour $x \in [a, b]$. Montrer que $h$ vérifie les hypothèses du théorème de Rolle, et en déduire qu'il existe $c \in \, ]a, b[$ tel que $\dfrac{f(a) - f(b)}{g(a) - g(b)} = \dfrac{f'(c)}{g'(c)}$.
3. On suppose que $\lim_{x \to b^-} \frac{f'(x)}{g'(x)} = \ell$, où $\ell$ est un réel. Montrer que $\lim_{x \to b^-} \dfrac{f(x) - f(b)}{g(x) - g(b)} = \ell$.
4. *Application.* Calculer $\lim_{x \to 1^-} \dfrac{\arccos x}{\sqrt{1 - x^2}}$.

> [!tip]- Indication
> 3. Applique la question 2 sur $[x, b]$ : le point $c_x$ obtenu tend vers $b$.

> [!success]- Corrigé
> 1. Si $g(x) = g(a)$ avec $x \in \, ]a, b]$, Rolle sur $[a, x]$ donne un zéro de $g'$ dans $]a, x[$ : contradiction.
> 2. $p$ est bien défini par la question 1 (avec $x = b$). $h$ est continue sur $[a, b]$, dérivable sur $]a, b[$, et $h(b) - h(a) = f(b) - f(a) - p\big(g(b) - g(a)\big) = 0$. Rolle donne $c$ avec $h'(c) = f'(c) - pg'(c) = 0$, d'où $p = \frac{f'(c)}{g'(c)}$ (et $\frac{f(a) - f(b)}{g(a) - g(b)} = p$). C'est le **théorème des accroissements finis généralisé**.
> 3. Pour $x \in \, ]a, b[$, la question 2 appliquée sur $[x, b]$ (où les hypothèses restent vraies) donne $c_x \in \, ]x, b[$ tel que $\frac{f(x) - f(b)}{g(x) - g(b)} = \frac{f'(c_x)}{g'(c_x)}$. Quand $x \to b^-$, on a $c_x \to b^-$ (gendarmes), donc $\frac{f'(c_x)}{g'(c_x)} \to \ell$ par composition des limites.
> 4. Sur $[0, 1]$, $f = \arccos$ et $g(x) = \sqrt{1 - x^2}$ sont continues, dérivables sur $]0, 1[$, avec $g'(x) = \frac{-x}{\sqrt{1 - x^2}} \neq 0$, et $f(1) = g(1) = 0$. Puis $\frac{f'(x)}{g'(x)} = \frac{-1/\sqrt{1 - x^2}}{-x/\sqrt{1 - x^2}} = \frac1x \to 1$. Par la question 3, la limite vaut $1$.

> [!warning]- À surveiller
> - La question 3 **démontre** la règle de L'Hospital (version limite à gauche). Bon candidat d'exercice d'oral.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★★
*Exo7, fiche « Fonctions dérivables », exercice 11.*

On considère $f : \mathbb{R} \to \mathbb{R}$ définie par $f(t) = e^{1/t}$ si $t < 0$ et $f(t) = 0$ si $t \geqslant 0$.
1. Démontrer que $f$ est dérivable sur $\mathbb{R}$, en particulier en $t = 0$.
2. Étudier l'existence de $f''(0)$.
3. On veut montrer que pour $t < 0$, la dérivée $n$-ième de $f$ s'écrit $f^{(n)}(t) = \frac{P_n(t)}{t^{2n}}e^{1/t}$, où $P_n$ est un polynôme.
   1. Trouver $P_1$ et $P_2$.
   2. Trouver une relation de récurrence entre $P_{n+1}$, $P_n$ et $P_n'$ pour $n \in \mathbb{N}^*$.
4. Montrer que $f$ est de classe $\mathcal{C}^\infty$.

> [!tip]- Indication
> Pour les limites en $0^-$, pose $u = \frac1t \to -\infty$ : $|u|^k e^u \to 0$ pour tout $k$ (croissances comparées).

> [!success]- Corrigé
> 1. $f$ est dérivable sur $\mathbb{R}^*$. En $0$ : à droite, le taux vaut $0$ ; à gauche, $\frac{e^{1/t}}{t} = ue^u \to 0$ avec $u = \frac1t \to -\infty$. Donc $f'(0) = 0$.
> 2. Pour $t < 0$, $f'(t) = -\frac{1}{t^2}e^{1/t}$. En $0^-$ : $\frac{f'(t) - 0}{t} = -\frac{e^{1/t}}{t^3} = -u^3e^u \to 0$ ; à droite, le taux est nul. Donc $f''(0)$ existe et vaut $0$.
> 3. On calcule et on dérive.
>    1. $f'(t) = \frac{-1}{t^2}e^{1/t}$ : $P_1 = -1$. Puis $f''(t) = \frac{2}{t^3}e^{1/t} + \frac{1}{t^4}e^{1/t} = \frac{2t + 1}{t^4}e^{1/t}$ : $P_2 = 2t + 1$.
>    2. En dérivant $f^{(n)}(t) = P_n(t)\,t^{-2n}e^{1/t}$ :
> $$f^{(n+1)}(t) = \Big(P_n'(t)t^{-2n} - 2nP_n(t)t^{-2n-1} - P_n(t)t^{-2n-2}\Big)e^{1/t},$$
>       soit $f^{(n+1)}(t) = \frac{t^2P_n'(t) - 2ntP_n(t) - P_n(t)}{t^{2n+2}}e^{1/t}$.
>       Donc $P_{n+1} = t^2P_n' - (2nt + 1)P_n$, ce qui montre aussi, par récurrence, que les $P_n$ sont des polynômes. (Contrôle : $P_2 = 0 - (2t + 1)(-1) = 2t + 1$.)
> 4. Montrons par récurrence que $f$ est $n$ fois dérivable avec $f^{(n)}(0) = 0$. C'est vrai pour $n = 0$. Si c'est vrai au rang $n$ :
>    - à droite de $0$, le taux de $f^{(n)}$ est nul ; à gauche, $\frac{f^{(n)}(t)}{t} = P_n(t)\,t^{-2n-1}e^{1/t}$, et $P_n$ est borné près de $0$ alors que $|u|^{2n+1}e^u \to 0$. Donc $f^{(n+1)}(0) = 0$ ;
>    - de plus $f^{(n+1)}(t) = P_{n+1}(t)\,t^{-2n-2}e^{1/t} \to 0$ en $0^-$, donc $f^{(n+1)}$ est continue en $0$.
>
>    $f$ est donc de classe $\mathcal{C}^\infty$ sur $\mathbb{R}$, avec toutes ses dérivées nulles en $0$.

> [!warning]- À surveiller
> - $f$ n'est pas nulle, mais toutes ses dérivées en $0$ le sont : elle n'est pas égale à sa série de Taylor en $0$. Exemple classique, à retenir pour le chapitre sur les développements limités et les séries entières.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Deux sujets antérieurs à 2022 : le théorème de Darboux sur les dérivées (2011, la question laissée de côté au TD 16), puis l'erreur d'interpolation de Lagrange, obtenue par Rolle itéré, avec son application au sinus (2016).*

**CAPES 2011, épreuve 1, problème 2, partie III : un théorème de Darboux (question III.2).** Sujet complet : [[20 - Annales PDF/2011 - Épreuve 1.pdf|2011, épreuve 1]], page 5. Rappel du TD 16 : une fonction $f$ définie sur un intervalle $I$ possède la **propriété $\mathcal{P}$** si pour tous $a < b$ dans $I$ et tout $\lambda$ compris entre $f(a)$ et $f(b)$, il existe $c \in [a, b]$ tel que $f(c) = \lambda$. Les fonctions continues la possèdent (TVI), mais pas seulement : $\sin\frac1x$ prolongée par $0$ la possède aussi.

### Exercice 21 ★★★ (annale 2011, question III.2)
Soit $f$ une fonction dérivable sur un intervalle $I$ d'intérieur non vide, et $a < b$ dans $I$. On se propose de montrer que **$f'$ vérifie $\mathcal{P}$**. On suppose $f'(a) < f'(b)$, on considère $\lambda \in \, ]f'(a), f'(b)[$ et la fonction $g$ définie sur $I$ par $g(x) = f(x) - \lambda x$.
1. Justifier qu'il existe $c \in [a, b]$ tel que $g(c) = \inf_{x \in [a, b]} g(x)$.
2. Montrer que $c \neq a$ et $c \neq b$.
3. Conclure.
4. En déduire un exemple de fonction définie sur $\mathbb{R}$ qui ne possède pas de primitive sur $\mathbb{R}$.

> [!tip]- Indication
> 2. $g'(a) = f'(a) - \lambda < 0$ : que vaut le signe de $g(x) - g(a)$ pour $x > a$ proche de $a$ ? 4. Une fonction qui prend seulement les valeurs $0$ et $1$.

> [!success]- Corrigé
> 1. $g$ est dérivable, donc continue, sur le segment $[a, b]$ : elle y atteint sa borne inférieure (théorème des bornes, TD 16).
> 2. $\frac{g(x) - g(a)}{x - a} \to g'(a) = f'(a) - \lambda < 0$ quand $x \to a$. Par conservation du signe, pour $x \in \, ]a, b]$ assez proche de $a$, ce quotient est $< 0$, donc $g(x) < g(a)$ : $a$ n'est pas un point où $g$ atteint son minimum sur $[a, b]$. De même, $g'(b) = f'(b) - \lambda > 0$ : pour $x < b$ proche de $b$, $\frac{g(x) - g(b)}{x - b} > 0$ avec $x - b < 0$, donc $g(x) < g(b)$, et $c \neq b$.
> 3. $c$ est intérieur à $[a, b]$ et $g$ y a un minimum, donc $g'(c) = 0$, c'est-à-dire $f'(c) = \lambda$. Si $\lambda = f'(a)$ ou $\lambda = f'(b)$, $c = a$ ou $c = b$ convient ; si $f'(a) > f'(b)$, on applique ce qui précède à $-f$ ; si $f'(a) = f'(b)$, c'est immédiat. Donc $f'$ vérifie $\mathcal{P}$.
> 4. La fonction $H$ égale à $0$ sur $]-\infty, 0[$ et à $1$ sur $[0, +\infty[$ ne vérifie pas $\mathcal{P}$ : entre $H(-1) = 0$ et $H(1) = 1$, elle ne prend pas la valeur $\frac12$. Si elle avait une primitive $F$ sur $\mathbb{R}$, on aurait $F' = H$, et $H$ vérifierait $\mathcal{P}$ par ce qui précède : contradiction. (La partie entière convient aussi.)

> [!warning]- À surveiller
> - Une dérivée n'est pas forcément continue (exercice 2 de la partie 2 : $f'$ n'a pas de limite en $0$), mais elle vérifie toujours la propriété des valeurs intermédiaires : une dérivée ne peut pas « sauter ».
> - La preuve n'utilise pas le TAF : seulement le théorème des bornes et la condition $g'(c) = 0$ en un minimum **intérieur**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2016, épreuve 1, problème 1, partie B : erreur d'interpolation (questions I à III).** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], page 2. Soient $n \geqslant 2$ et $a_1, \ldots, a_n$ des réels deux à deux distincts. La partie A (algèbre linéaire, avec les polynômes de Lagrange) montre que pour toute fonction $f$, il existe un **unique** polynôme $P \in \mathbb{R}_{n-1}[X]$ tel que $P(a_k) = f(a_k)$ pour tout $k$ : c'est le **polynôme d'interpolation** de $f$ aux points $a_1, \ldots, a_n$. On l'admet ici. Soit $[a, b]$ un segment, $f$ de classe $\mathcal{C}^n$ sur $[a, b]$, et $a \leqslant a_1 < \cdots < a_n \leqslant b$.

### Exercice 22 ★★★ (annale 2016, épreuve 1, questions B.I à B.III)
1. (I) Questions sur une fonction $g$ définie sur $[a, b]$.
   - (1.1) Question de cours : énoncer le théorème de Rolle.
   - (1.2) On suppose que $g$ est $n$ fois dérivable sur $[a, b]$ et s'annule en au moins $n + 1$ points distincts de $[a, b]$. Montrer que la dérivée $n$-ième $g^{(n)}$ s'annule en au moins un point de $[a, b]$.
2. (II) On fixe $c \in [a, b]$, distinct de $a_1, \ldots, a_n$, et on définit sur $[a, b]$ la fonction $g_c(x) = f(x) - P(x) - \big(f(c) - P(c)\big)\prod_{k=1}^n \dfrac{x - a_k}{c - a_k}$.
   - (2.1) Montrer que $g_c$ s'annule en au moins $n + 1$ points distincts de $[a, b]$.
   - (2.2) Montrer que $g_c$ est $n$ fois dérivable sur $[a, b]$, puis que $g_c^{(n)}$ s'annule en au moins un point de $[a, b]$.
   - (2.3) Soit $h_c(x) = \prod_{k=1}^n \frac{x - a_k}{c - a_k}$ pour $x \in \mathbb{R}$. En remarquant que $h_c$ est un polynôme de degré $n$, donner une expression de $h_c^{(n)}$, puis de $g_c^{(n)}$.
3. (III) Conclusions.
   - (3.1) Déduire des questions précédentes qu'il existe un réel $\zeta \in [a, b]$ tel que $f(c) - P(c) = \dfrac{f^{(n)}(\zeta)}{n!}\prod_{k=1}^n (c - a_k)$.
   - (3.2) Montrer que ce résultat reste vrai si $c$ est égal à l'un des $a_k$.
   - (3.3) En déduire que :
$$\max_{x \in [a, b]} |f(x) - P(x)| \leqslant \dfrac{1}{n!}\max_{x \in [a, b]}|f^{(n)}(x)| \times \max_{x \in [a, b]}\prod_{k=1}^n |x - a_k|.$$

> [!tip]- Indication
> 1.2. Rolle donne une racine de $g'$ entre deux racines consécutives de $g$ : récurrence sur l'ordre de dérivation. 2.3. Seul le terme de plus haut degré de $h_c$ survit à $n$ dérivations.

> [!success]- Corrigé
> 1. On traite les deux sous-questions.
>    1. Si $g$ est continue sur $[\alpha, \beta]$, dérivable sur $]\alpha, \beta[$ et si $g(\alpha) = g(\beta)$, il existe $\gamma \in \, ]\alpha, \beta[$ tel que $g'(\gamma) = 0$.
>    2. Montrons par récurrence que $g^{(j)}$ s'annule en au moins $n + 1 - j$ points distincts, pour $0 \leqslant j \leqslant n$. Si $g^{(j)}$ ($j < n$) s'annule en $x_0 < \cdots < x_{n-j}$, elle est dérivable (donc continue) sur chaque $[x_i, x_{i+1}]$ : Rolle donne une racine de $g^{(j+1)}$ dans chaque $]x_i, x_{i+1}[$, soit $n - j$ racines distinctes. Pour $j = n$ : au moins une racine.
> 2. On traite les trois sous-questions.
>    1. Pour chaque $k$, le produit contient le facteur $a_k - a_k = 0$, donc $g_c(a_k) = f(a_k) - P(a_k) = 0$. Et $g_c(c) = f(c) - P(c) - \big(f(c) - P(c)\big) \times 1 = 0$. Comme $c$ est distinct des $a_k$, cela fait $n + 1$ zéros distincts.
>    2. $f$ est $\mathcal{C}^n$, et $P$ et $h_c$ sont des polynômes : $g_c$ est $n$ fois dérivable. Par la question 1.2, $g_c^{(n)}$ s'annule en un point $\zeta \in [a, b]$.
>    3. $h_c = \frac{1}{\prod_k (c - a_k)}X^n + (\text{termes de degré} < n)$, donc $h_c^{(n)} = \frac{n!}{\prod_k (c - a_k)}$. Comme $\deg P \leqslant n - 1$, $P^{(n)} = 0$, et $g_c^{(n)}(x) = f^{(n)}(x) - \big(f(c) - P(c)\big)\frac{n!}{\prod_k (c - a_k)}$.
> 3. On traite les trois sous-questions.
>    1. $g_c^{(n)}(\zeta) = 0$ donne $f(c) - P(c) = \frac{f^{(n)}(\zeta)}{n!}\prod_{k=1}^n (c - a_k)$.
>    2. Si $c = a_k$, les deux membres sont nuls ($f(a_k) = P(a_k)$, et le produit contient $c - a_k = 0$) : n'importe quel $\zeta$ convient.
>    3. $|f^{(n)}|$ et $x \mapsto \prod_k |x - a_k|$ sont continues sur le segment $[a, b]$ : leurs maximums existent. Pour tout $c \in [a, b]$ : $|f(c) - P(c)| \leqslant \frac{1}{n!}\max|f^{(n)}| \cdot \prod_k |c - a_k| \leqslant \frac{1}{n!}\max|f^{(n)}| \cdot \max_x \prod_k |x - a_k|$. On passe au maximum en $c$.

> [!warning]- À surveiller
> - La fonction $g_c$ est construite pour avoir **une racine de plus** que $f - P$ : c'est l'astuce, la même que dans la preuve de la formule de Taylor-Lagrange. Le $\zeta$ dépend de $c$.
> - Pour $n = 1$ (un seul point), le résultat est exactement le TAF : $f(c) - f(a_1) = f'(\zeta)(c - a_1)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2016, épreuve 1, problème 1, partie C : un exemple (questions I à III).** Même sujet, pages 2-3. On approche de deux manières la fonction $f : x \mapsto \sin x$ sur $[0, \pi]$, à l'aide de la partie B.

### Exercice 23 ★★ (annale 2016, épreuve 1, questions C.I à C.III)
1. (I, première méthode) Soit $P$ le polynôme d'interpolation de $f$ aux points d'abscisses $0$, $\frac\pi2$, $\pi$.
   - (1.1) Calculer $P$.
   - (1.2) En utilisant les résultats de la partie B, montrer que pour tout $x \in [0, \pi]$, $|f(x) - P(x)| \leqslant \max_{t \in [0, \pi]}\dfrac{\big|t\big(t - \frac\pi2\big)(t - \pi)\big|}{6}$.
   - (1.3) En déduire que pour tout $x \in [0, \pi]$, $|f(x) - P(x)| \leqslant \dfrac{\pi^3\sqrt3}{216}$.
2. (II, seconde méthode) Soit $n \geqslant 1$. Pour $k \in [\![0, n - 1]\!]$, $P_k$ est le polynôme de degré $\leqslant 1$ qui interpole $f$ aux points $\frac{k\pi}{n}$ et $\frac{(k + 1)\pi}{n}$. On note $Q_n$ la fonction affine par morceaux égale à $P_k$ sur $\big[\frac{k\pi}{n}, \frac{(k + 1)\pi}{n}\big[$ pour $k \leqslant n - 2$, et à $P_{n-1}$ sur $\big[\frac{(n - 1)\pi}{n}, \pi\big]$.
   - (2.1) Calculer $Q_1$ et $Q_2$. Tracer la courbe représentative de $Q_2$.
   - (2.2) Justifier que $Q_n$ est continue sur $[0, \pi]$.
   - (2.3) Soit $k \in [\![0, n - 1]\!]$. Montrer que pour tout $x \in \big[\frac{k\pi}{n}, \frac{(k + 1)\pi}{n}\big]$, $\Big|\Big(x - \dfrac{k\pi}{n}\Big)\Big(x - \dfrac{(k + 1)\pi}{n}\Big)\Big| \leqslant \dfrac{\pi^2}{4n^2}$.
   - (2.4) Montrer que pour tout $x \in [0, \pi]$, $|f(x) - Q_n(x)| \leqslant \dfrac{\pi^2}{8n^2}$.
3. (III) Parmi ces deux méthodes d'approximation, quelle est la meilleure ? Justifier la réponse.

> [!tip]- Indication
> 1.3. Pose $t = x - \frac\pi2$ : le produit devient $t\big(t^2 - \frac{\pi^2}{4}\big)$, fonction impaire de $t$ à étudier sur $\big[0, \frac\pi2\big]$. 2.3. Pour $\alpha \leqslant x \leqslant \beta$ : $(x - \alpha)(\beta - x) \leqslant \big(\frac{\beta - \alpha}{2}\big)^2$.

> [!success]- Corrigé
> 1. On traite les trois sous-questions.
>    1. $P$ est de degré $\leqslant 2$ et s'annule en $0$ et $\pi$ : $P = \lambda X(\pi - X)$, et $P\big(\frac\pi2\big) = \lambda\frac{\pi^2}{4} = 1$ donne $P(x) = \frac{4}{\pi^2}x(\pi - x)$.
>    2. Partie B avec $3$ points : $|f'''| = |{-\cos}| \leqslant 1$ et $3! = 6$, d'où l'inégalité.
>    3. Avec $t = x - \frac\pi2 \in \big[-\frac\pi2, \frac\pi2\big]$ : $x\big(x - \frac\pi2\big)(x - \pi) = t\big(t^2 - \frac{\pi^2}{4}\big) = \varphi(t)$, impaire. Sur $\big[0, \frac\pi2\big]$, $|\varphi(t)| = t\big(\frac{\pi^2}{4} - t^2\big)$, de dérivée $\frac{\pi^2}{4} - 3t^2$, maximale en $t = \frac{\pi}{2\sqrt3}$, où elle vaut $\frac{\pi}{2\sqrt3} \cdot \frac{\pi^2}{6} = \frac{\pi^3\sqrt3}{36}$. En divisant par $6$ : $|f(x) - P(x)| \leqslant \frac{\pi^3\sqrt3}{216} \approx 0{,}249$.
> 2. On traite les quatre sous-questions.
>    1. $Q_1 = P_0$ interpole $\sin$ en $0$ et $\pi$, où il vaut $0$ : $Q_1 = 0$. Pour $Q_2$ : $P_0$ joint $(0, 0)$ à $\big(\frac\pi2, 1\big)$ et $P_1$ joint $\big(\frac\pi2, 1\big)$ à $(\pi, 0)$, donc $Q_2(x) = \frac{2x}{\pi}$ sur $\big[0, \frac\pi2\big[$ et $Q_2(x) = \frac{2(\pi - x)}{\pi}$ sur $\big[\frac\pi2, \pi\big]$ : un « toit » de sommet $\big(\frac\pi2, 1\big)$.
>    2. Chaque $P_k$ est continu. Au point de raccord $\frac{k\pi}{n}$ ($1 \leqslant k \leqslant n - 1$), $P_{k-1}$ et $P_k$ valent tous deux $f\big(\frac{k\pi}{n}\big)$ : la limite à gauche égale la valeur. Donc $Q_n$ est continue.
>    3. Avec $\alpha = \frac{k\pi}{n}$, $\beta = \frac{(k + 1)\pi}{n}$ : $|(x - \alpha)(x - \beta)| = (x - \alpha)(\beta - x) \leqslant \big(\frac{(x - \alpha) + (\beta - x)}{2}\big)^2 = \frac{\pi^2}{4n^2}$ (inégalité $uv \leqslant \big(\frac{u + v}{2}\big)^2$).
>    4. Soit $x \in [0, \pi]$, dans un intervalle $\big[\frac{k\pi}{n}, \frac{(k + 1)\pi}{n}\big]$ où $Q_n = P_k$. La partie B avec $2$ points et $|f''| = |{-\sin}| \leqslant 1$ donne $|f(x) - P_k(x)| \leqslant \frac{1}{2!} \cdot \frac{\pi^2}{4n^2} = \frac{\pi^2}{8n^2}$.
> 3. La première majoration est fixe ($\approx 0{,}249$), la seconde tend vers $0$ : elle est meilleure dès que $n \geqslant 3$ ($\frac{\pi^2}{72} \approx 0{,}137$), et on peut rendre l'erreur aussi petite qu'on veut en augmentant $n$. C'est la **seconde méthode** qui est la meilleure. (Les erreurs réelles le confirment : environ $0{,}056$ pour $P$, contre $0{,}134$ pour $Q_3$ et $0{,}049$ pour $Q_5$ ; à nombre égal de points, $P$ est meilleur que $Q_2$, mais il ne s'améliore pas.)

> [!warning]- À surveiller
> - Comparer deux **majorations** ne compare pas les erreurs : la réponse attendue s'appuie sur le fait que la seconde tend vers $0$. Le dire explicitement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
