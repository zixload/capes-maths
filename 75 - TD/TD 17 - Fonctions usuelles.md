---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 4"
---

# TD 17 — Fonctions usuelles

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 16, TD 18, TD 22.

**Cours** : livre Exo7 Analyse, chapitre 4 (le coffre n'a pas encore de note de cours sur ce chapitre). Comme le livre, ce TD utilise les dérivées de terminale et la formule de la dérivée d'une réciproque, démontrée au chapitre 5.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Logarithme et exponentielle** : $\ln$ est l'unique fonction dérivable sur $]0, +\infty[$ telle que $\ln'(x) = \frac1x$ et $\ln 1 = 0$.
> - $\ln(xy) = \ln x + \ln y$, et $\ln$ est une bijection strictement croissante de $]0, +\infty[$ sur $\mathbb{R}$ ; sa réciproque est $\exp$, avec $\exp(x + y) = \exp x \exp y$ et $\exp' = \exp$.
> - Pour $a > 0$ : $a^x = e^{x\ln a}$, et $\log_a x = \frac{\ln x}{\ln a}$ ($a \neq 1$) ; $\log_{10}$ est le logarithme décimal.
> - Croissances comparées : $\frac{e^x}{x^n} \to +\infty$ et $\frac{\ln x}{x} \to 0$ en $+\infty$, $x\ln x \to 0$ en $0^+$.
>
> **Fonctions circulaires réciproques** :
> - $\arccos : [-1, 1] \to [0, \pi]$, $\arcsin : [-1, 1] \to \big[-\frac\pi2, \frac\pi2\big]$, $\arctan : \mathbb{R} \to \big]-\frac\pi2, \frac\pi2\big[$.
> - $\cos(\arccos x) = x$ pour tout $x \in [-1, 1]$, mais $\arccos(\cos x) = x$ **seulement** pour $x \in [0, \pi]$ (de même avec $\big[-\frac\pi2, \frac\pi2\big]$ pour $\arcsin$ et $\arctan$).
> - Dérivées : $\arccos'(x) = \frac{-1}{\sqrt{1 - x^2}}$ et $\arcsin'(x) = \frac{1}{\sqrt{1 - x^2}}$ sur $]-1, 1[$ ; $\arctan'(x) = \frac{1}{1 + x^2}$ sur $\mathbb{R}$.
>
> **Fonctions hyperboliques** : $\operatorname{ch} x = \frac{e^x + e^{-x}}{2}$ (paire), $\operatorname{sh} x = \frac{e^x - e^{-x}}{2}$ (impaire), $\operatorname{th} x = \frac{\operatorname{sh} x}{\operatorname{ch} x}$.
> - $\operatorname{ch} x + \operatorname{sh} x = e^x$, $\operatorname{ch}^2 x - \operatorname{sh}^2 x = 1$, $\operatorname{ch}(a + b) = \operatorname{ch} a \operatorname{ch} b + \operatorname{sh} a \operatorname{sh} b$, $\operatorname{sh}(a + b) = \operatorname{sh} a \operatorname{ch} b + \operatorname{ch} a \operatorname{sh} b$.
> - Dérivées : $\operatorname{ch}' = \operatorname{sh}$, $\operatorname{sh}' = \operatorname{ch}$, $\operatorname{th}' = 1 - \operatorname{th}^2 = \frac{1}{\operatorname{ch}^2}$.
> - Réciproques : $\operatorname{argsh} : \mathbb{R} \to \mathbb{R}$, $\operatorname{argch} : [1, +\infty[ \, \to [0, +\infty[$, $\operatorname{argth} : \, ]-1, 1[ \, \to \mathbb{R}$, avec $\operatorname{argsh} x = \ln\big(x + \sqrt{x^2 + 1}\big)$, $\operatorname{argch} x = \ln\big(x + \sqrt{x^2 - 1}\big)$ et $\operatorname{argth} x = \frac12\ln\frac{1 + x}{1 - x}$.
>
> **Dérivée d'une réciproque** : si $f$ est une bijection dérivable de $I$ sur $J$ et si $f'$ ne s'annule pas, $(f^{-1})'(y) = \frac{1}{f'\big(f^{-1}(y)\big)}$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 4 d'Exo7 Analyse, avec des corrigés rédigés pour toi.*

**§ 1 — Logarithme et exponentielle**

### Exercice 1 ★
*Exo7 Analyse, chapitre 4, mini-exercices du § 1, n° 1, 3 et 5.*

1. Montrer que $\ln(1 + e^x) = x + \ln(1 + e^{-x})$ pour tout $x \in \mathbb{R}$.
2. Expliquer comment $\log_{10}$ permet de calculer le nombre de chiffres d'un entier $n \geqslant 1$.
3. Calculer la limite de la suite définie par $u_n = \big(1 + \frac1n\big)^n$ lorsque $n \to +\infty$. Idem avec $v_n = \big(\frac1n\big)^n$ et $w_n = n^{\frac1n}$.

> [!tip]- Indication
> 3. Écris $u_n = e^{n\ln(1 + \frac1n)}$ et $w_n = e^{\frac{\ln n}{n}}$, puis utilise les limites usuelles.

> [!success]- Corrigé
> 1. $1 + e^x = e^x(e^{-x} + 1)$, donc $\ln(1 + e^x) = \ln(e^x) + \ln(1 + e^{-x}) = x + \ln(1 + e^{-x})$.
> 2. $n$ a $k$ chiffres si et seulement si $10^{k-1} \leqslant n < 10^k$, soit $k - 1 \leqslant \log_{10} n < k$ ($\log_{10}$ est strictement croissante et $\log_{10}(10^j) = j$). Donc $n$ a $E(\log_{10} n) + 1$ chiffres.
> 3. On traite les trois suites.
>    - $u_n = e^{n\ln(1 + \frac1n)}$ et $n\ln\big(1 + \frac1n\big) = \frac{\ln(1 + h)}{h} \to 1$, avec $h = \frac1n \to 0$. Par continuité de $\exp$, $u_n \to e$.
>    - $0 < v_n \leqslant \frac1n$ pour $n \geqslant 1$, donc $v_n \to 0$.
>    - $w_n = e^{\frac{\ln n}{n}}$ et $\frac{\ln n}{n} \to 0$ (croissances comparées), donc $w_n \to e^0 = 1$.

> [!warning]- À surveiller
> - $u_n$ est une forme indéterminée « $1^\infty$ » : la limite n'est pas $1$. Le passage par $e^{n\ln(\cdots)}$ est le réflexe.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 4, mini-exercices du § 1, n° 2 et 4.*

1. Étudier la fonction $f(x) = \ln(x^2 + 1) - \ln(x) - 1$ et tracer son graphe. Résoudre l'équation $f(x) = 0$. Idem avec $g(x) = \frac{1 + \ln x}{x}$, puis avec $h(x) = x^x$.
2. Montrer que $\ln(1 + x) \geqslant x - \frac{x^2}{2}$ pour $x \geqslant 0$ (faire une étude de fonction). Idem avec $e^x \geqslant 1 + x + \frac{x^2}{2}$ pour tout $x \geqslant 0$.

> [!tip]- Indication
> 1. Pour $f$, écris $f(x) = \ln\big(x + \frac1x\big) - 1$. Pour $h$, écris $x^x = e^{x\ln x}$. 2. Étudie la différence des deux membres ; pour la seconde, il faut dériver deux fois.

> [!success]- Corrigé
> 1. On étudie les trois fonctions sur $]0, +\infty[$.
>    - $f(x) = \ln\big(x + \frac1x\big) - 1$ et $f'(x) = \frac{2x}{x^2 + 1} - \frac1x = \frac{x^2 - 1}{x(x^2 + 1)}$ : $f$ décroît sur $]0, 1]$, croît sur $[1, +\infty[$, avec $f(1) = \ln 2 - 1 < 0$ et $f \to +\infty$ en $0^+$ et en $+\infty$. Puis $f(x) = 0 \iff x + \frac1x = e \iff x^2 - ex + 1 = 0$ : deux solutions, $x = \frac{e \pm \sqrt{e^2 - 4}}{2}$ (inverses l'une de l'autre).
>    - $g'(x) = \frac{\frac1x \cdot x - (1 + \ln x)}{x^2} = \frac{-\ln x}{x^2}$ : $g$ croît sur $]0, 1]$, décroît sur $[1, +\infty[$, maximum $g(1) = 1$ ; $g \to -\infty$ en $0^+$ et $g \to 0$ en $+\infty$. $g(x) = 0 \iff \ln x = -1 \iff x = \frac1e$.
>    - $h(x) = e^{x\ln x}$ et $h'(x) = (\ln x + 1)x^x$ : $h$ décroît sur $\big]0, \frac1e\big]$, croît ensuite, minimum $h\big(\frac1e\big) = e^{-1/e}$ ; $h \to 1$ en $0^+$ (car $x\ln x \to 0$) et $h \to +\infty$ en $+\infty$. $h(x) = 0$ n'a pas de solution ($h > 0$).
> 2. Soit $\varphi(x) = \ln(1 + x) - x + \frac{x^2}{2}$ : $\varphi'(x) = \frac{1}{1 + x} - 1 + x = \frac{x^2}{1 + x} \geqslant 0$ et $\varphi(0) = 0$, donc $\varphi \geqslant 0$ sur $\mathbb{R}_+$. Soit $\psi(x) = e^x - 1 - x - \frac{x^2}{2}$ : $\psi'(x) = e^x - 1 - x$ et $\psi''(x) = e^x - 1 \geqslant 0$ sur $\mathbb{R}_+$. Donc $\psi'$ croît, $\psi' \geqslant \psi'(0) = 0$, puis $\psi$ croît et $\psi \geqslant \psi(0) = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Fonctions circulaires réciproques**

### Exercice 3 ★
*Exo7 Analyse, chapitre 4, mini-exercices du § 2, n° 1, 2 et 3.*

1. Calculer les valeurs de $\arccos$ et $\arcsin$ en $0$, $1$, $\frac12$, $\frac{\sqrt2}{2}$, $\frac{\sqrt3}{2}$. Idem pour $\arctan$ en $0$, $1$, $\sqrt3$ et $\frac{1}{\sqrt3}$.
2. Calculer $\arccos\big(\cos\frac{7\pi}{3}\big)$. Idem avec $\arcsin\big(\sin\frac{7\pi}{3}\big)$ et $\arctan\big(\tan\frac{7\pi}{3}\big)$ (attention aux intervalles !).
3. Calculer $\cos(\arctan x)$, $\cos(\arcsin x)$ et $\tan(\arcsin x)$.

> [!tip]- Indication
> 3. Pose $\theta = \arctan x$ : alors $\tan\theta = x$ et $\cos\theta > 0$. Utilise $1 + \tan^2\theta = \frac{1}{\cos^2\theta}$, ou $\cos^2 + \sin^2 = 1$ pour $\arcsin$.

> [!success]- Corrigé
> 1. Valeurs :
>    - $\arccos$ : $0 \mapsto \frac\pi2$, $1 \mapsto 0$, $\frac12 \mapsto \frac\pi3$, $\frac{\sqrt2}{2} \mapsto \frac\pi4$, $\frac{\sqrt3}{2} \mapsto \frac\pi6$ ;
>    - $\arcsin$ : $0 \mapsto 0$, $1 \mapsto \frac\pi2$, $\frac12 \mapsto \frac\pi6$, $\frac{\sqrt2}{2} \mapsto \frac\pi4$, $\frac{\sqrt3}{2} \mapsto \frac\pi3$ ;
>    - $\arctan$ : $0 \mapsto 0$, $1 \mapsto \frac\pi4$, $\sqrt3 \mapsto \frac\pi3$, $\frac{1}{\sqrt3} \mapsto \frac\pi6$.
> 2. $\frac{7\pi}{3} = \frac\pi3 + 2\pi$, donc $\cos\frac{7\pi}{3} = \cos\frac\pi3$, $\sin\frac{7\pi}{3} = \sin\frac\pi3$ et $\tan\frac{7\pi}{3} = \tan\frac\pi3$. Comme $\frac\pi3$ est à la fois dans $[0, \pi]$ et dans $\big]-\frac\pi2, \frac\pi2\big[$, les trois valeurs valent $\frac\pi3$ (et non $\frac{7\pi}{3}$).
> 3. Avec $\theta = \arctan x \in \big]-\frac\pi2, \frac\pi2\big[$ : $\cos\theta > 0$ et $\frac{1}{\cos^2\theta} = 1 + x^2$, donc $\cos(\arctan x) = \frac{1}{\sqrt{1 + x^2}}$. Avec $\theta = \arcsin x \in \big[-\frac\pi2, \frac\pi2\big]$ : $\cos\theta \geqslant 0$, donc $\cos(\arcsin x) = \sqrt{1 - x^2}$, et pour $|x| < 1$, $\tan(\arcsin x) = \frac{x}{\sqrt{1 - x^2}}$.

> [!warning]- À surveiller
> - Au 3, le **signe** du cosinus vient de l'intervalle d'arrivée de la réciproque : c'est lui qui permet de choisir la racine positive.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7 Analyse, chapitre 4, mini-exercices du § 2, n° 4 et 5.*

1. Calculer la dérivée de $f(x) = \arctan\Big(\frac{x}{\sqrt{1 - x^2}}\Big)$. En déduire que $f(x) = \arcsin x$ pour tout $x \in \, ]-1, 1[$.
2. Montrer que $\arccos x + \arcsin x = \frac\pi2$ pour tout $x \in [-1, 1]$.

> [!success]- Corrigé
> 1. La dérivée de $u(x) = \frac{x}{\sqrt{1 - x^2}}$ est $\frac{\sqrt{1 - x^2} + \frac{x^2}{\sqrt{1 - x^2}}}{1 - x^2} = \frac{1}{(1 - x^2)^{3/2}}$, et $1 + u^2 = \frac{1}{1 - x^2}$. Donc
> $$f'(x) = \frac{u'(x)}{1 + u(x)^2} = \frac{1 - x^2}{(1 - x^2)^{3/2}} = \frac{1}{\sqrt{1 - x^2}} = \arcsin'(x).$$
>    Sur l'intervalle $]-1, 1[$, $f - \arcsin$ a une dérivée nulle : elle est constante, égale à sa valeur en $0$, soit $0$. Donc $f = \arcsin$.
> 2. $\varphi(x) = \arccos x + \arcsin x$ est continue sur $[-1, 1]$ et de dérivée $\frac{-1}{\sqrt{1 - x^2}} + \frac{1}{\sqrt{1 - x^2}} = 0$ sur $]-1, 1[$ : elle est constante, égale à $\varphi(0) = \frac\pi2 + 0$. Sans dérivée : si $\theta = \arcsin x \in \big[-\frac\pi2, \frac\pi2\big]$, alors $\frac\pi2 - \theta \in [0, \pi]$ et $\cos\big(\frac\pi2 - \theta\big) = \sin\theta = x$, donc $\arccos x = \frac\pi2 - \theta$.

> [!warning]- À surveiller
> - « Dérivée nulle donc constante » n'est vrai que sur un **intervalle**. Au 2, la continuité en $\pm 1$ permet d'étendre l'égalité aux bornes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Fonctions hyperboliques et hyperboliques réciproques**

### Exercice 5 ★
*Exo7 Analyse, chapitre 4, mini-exercices du § 3, n° 1 et 2.*

1. Dessiner les courbes paramétrées $t \mapsto (\cos t, \sin t)$ et $t \mapsto (\operatorname{ch} t, \operatorname{sh} t)$. Pourquoi $\cos$ et $\sin$ s'appellent-elles des fonctions trigonométriques *circulaires*, alors que $\operatorname{ch}$ et $\operatorname{sh}$ sont des fonctions trigonométriques *hyperboliques* ?
2. Prouver par le calcul la formule $\operatorname{ch}(a + b) = \operatorname{ch} a \operatorname{ch} b + \operatorname{sh} a \operatorname{sh} b$. En utilisant $\cos x = \frac{e^{ix} + e^{-ix}}{2}$, retrouver la formule pour $\cos(a + b)$.

> [!success]- Corrigé
> 1. Le point $(\cos t, \sin t)$ vérifie $x^2 + y^2 = 1$ : il décrit le **cercle** unité. Le point $(\operatorname{ch} t, \operatorname{sh} t)$ vérifie $x^2 - y^2 = 1$ avec $x \geqslant 1$ : il décrit la branche droite de l'**hyperbole** $x^2 - y^2 = 1$ (tout entière, car $\operatorname{sh}$ est une bijection de $\mathbb{R}$ sur $\mathbb{R}$ et $x = \sqrt{1 + y^2}$).
> 2. En développant :
> $$\operatorname{ch} a \operatorname{ch} b + \operatorname{sh} a \operatorname{sh} b = \frac{(e^a + e^{-a})(e^b + e^{-b}) + (e^a - e^{-a})(e^b - e^{-b})}{4},$$
>    et en développant, les termes en $e^{a-b}$ et $e^{b-a}$ s'éliminent : il reste $\frac{2e^{a+b} + 2e^{-a-b}}{4} = \operatorname{ch}(a + b)$.
>    Avec $\cos x = \frac{e^{ix} + e^{-ix}}{2}$ et $\sin x = \frac{e^{ix} - e^{-ix}}{2i}$ : $-\sin a \sin b = \frac{(e^{ia} - e^{-ia})(e^{ib} - e^{-ib})}{4}$, car $-\frac{1}{(2i)^2} = \frac14$. Le même calcul donne $\cos a \cos b - \sin a \sin b = \frac{2e^{i(a+b)} + 2e^{-i(a+b)}}{4} = \cos(a + b)$.

> [!warning]- À surveiller
> - Les formules hyperboliques se déduisent des formules circulaires en changeant le **signe** devant chaque produit de deux $\sin$ : $\cos(a + b) = \cos a\cos b - \sin a \sin b$ devient $\operatorname{ch}(a + b) = \operatorname{ch} a \operatorname{ch} b + \operatorname{sh} a \operatorname{sh} b$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7 Analyse, chapitre 4, mini-exercices du § 3, n° 3, 4 et 5.*

1. Résoudre l'équation $\operatorname{sh} x = 3$.
2. Montrer que $\frac{\operatorname{sh}(2x)}{1 + \operatorname{ch}(2x)} = \operatorname{th} x$.
3. Calculer les dérivées des fonctions définies par $\operatorname{th}(1 + x^2)$, $\ln(\operatorname{ch} x)$, $\operatorname{argch}(\exp x)$ et $\operatorname{argth}(\cos x)$, en précisant où elles sont dérivables.

> [!tip]- Indication
> 1. Pose $X = e^x$ : on obtient une équation du second degré. 2. $\operatorname{sh}(2x) = 2\operatorname{sh} x \operatorname{ch} x$ et $\operatorname{ch}(2x) = 2\operatorname{ch}^2 x - 1$.

> [!success]- Corrigé
> 1. $\operatorname{sh} x = 3 \iff e^x - e^{-x} = 6 \iff X^2 - 6X - 1 = 0$ avec $X = e^x > 0$. La seule racine positive est $X = 3 + \sqrt{10}$, donc $x = \ln\big(3 + \sqrt{10}\big)$ : c'est bien $\operatorname{argsh} 3$.
> 2. $\frac{\operatorname{sh}(2x)}{1 + \operatorname{ch}(2x)} = \frac{2\operatorname{sh} x \operatorname{ch} x}{2\operatorname{ch}^2 x} = \frac{\operatorname{sh} x}{\operatorname{ch} x} = \operatorname{th} x$.
> 3. Les quatre dérivées :
>    - $\big(\operatorname{th}(1 + x^2)\big)' = \frac{2x}{\operatorname{ch}^2(1 + x^2)}$ sur $\mathbb{R}$ ;
>    - $\big(\ln(\operatorname{ch} x)\big)' = \frac{\operatorname{sh} x}{\operatorname{ch} x} = \operatorname{th} x$ sur $\mathbb{R}$ ;
>    - $\operatorname{argch}(e^x)$ est définie pour $e^x \geqslant 1$, soit $x \geqslant 0$, et dérivable pour $x > 0$ (où $e^x > 1$) : sa dérivée est $\frac{e^x}{\sqrt{e^{2x} - 1}}$ ;
>    - $\operatorname{argth}(\cos x)$ est définie et dérivable là où $|\cos x| < 1$, soit $x \notin \pi\mathbb{Z}$ : sa dérivée est $\frac{-\sin x}{1 - \cos^2 x} = -\frac{1}{\sin x}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Fonctions circulaires et hyperboliques inverses » (fic00014) en entier, sauf la première formule de l'exercice 1, faite en partie 1. L'exercice 6 utilise la forme exponentielle des nombres complexes.*

**§ A — Fonctions circulaires réciproques**

### Exercice 7 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 1 (seconde formule).*

Vérifier que pour tout $x \neq 0$, $\arctan x + \arctan\frac1x = \operatorname{sgn}(x)\frac\pi2$, où $\operatorname{sgn}(x)$ vaut $1$ si $x > 0$ et $-1$ si $x < 0$.

> [!tip]- Indication
> Dérive le membre de gauche, puis attention : $\mathbb{R}^*$ n'est pas un intervalle.

> [!success]- Corrigé
> $\varphi(x) = \arctan x + \arctan\frac1x$ est dérivable sur $\mathbb{R}^*$, et
> $$\varphi'(x) = \frac{1}{1 + x^2} + \frac{-\frac{1}{x^2}}{1 + \frac{1}{x^2}} = \frac{1}{1 + x^2} - \frac{1}{x^2 + 1} = 0.$$
> $\varphi$ est donc constante sur **chacun** des intervalles $]0, +\infty[$ et $]-\infty, 0[$. Sur le premier, elle vaut $\varphi(1) = \frac\pi4 + \frac\pi4 = \frac\pi2$ ; sur le second, $\varphi(-1) = -\frac\pi2$ (ou : $\varphi$ est impaire).

> [!warning]- À surveiller
> - Une fonction de dérivée nulle sur $\mathbb{R}^*$ n'est pas forcément constante : elle l'est sur chaque intervalle. C'est exactement ce que montre cet exemple.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 2.*

Une statue de hauteur $s$ est placée sur un piédestal de hauteur $p$.
1. À quelle distance $x_0$ doit se placer un observateur (dont la taille est supposée négligeable) pour voir la statue sous un angle maximal $\alpha_0$ ?
2. Vérifier que $\alpha_0 = \arctan\dfrac{s}{2\sqrt{p(p + s)}}$.
3. Application à la statue de la Liberté : haute de $46$ mètres, avec un piédestal de $47$ mètres.

> [!tip]- Indication
> 1. À la distance $x$, le haut de la statue est vu sous l'angle $\arctan\frac{p + s}{x}$ au-dessus de l'horizontale, et son pied sous l'angle $\arctan\frac px$. 2. $\tan(a - b) = \frac{\tan a - \tan b}{1 + \tan a\tan b}$.

> [!success]- Corrigé
> 1. L'angle de vue vaut $\alpha(x) = \arctan\frac{p + s}{x} - \arctan\frac px$ pour $x > 0$. On dérive :
> $$\alpha'(x) = \frac{-(p + s)}{x^2 + (p + s)^2} + \frac{p}{x^2 + p^2} = \frac{s\big(p(p + s) - x^2\big)}{\big(x^2 + (p + s)^2\big)(x^2 + p^2)}.$$
>    $\alpha$ croît sur $\big]0, \sqrt{p(p + s)}\big]$ et décroît ensuite : l'angle est maximal pour $x_0 = \sqrt{p(p + s)}$.
> 2. Avec $A = \frac{p + s}{x_0}$ et $B = \frac{p}{x_0}$ : $AB = \frac{p(p + s)}{x_0^2} = 1$, donc
> $$\tan\alpha_0 = \frac{A - B}{1 + AB} = \frac{s / x_0}{2} = \frac{s}{2\sqrt{p(p + s)}}.$$
>    Or $\alpha_0 \in \big]0, \frac\pi2\big[$ : c'est une différence positive de deux angles de $\big]0, \frac\pi2\big[$. On a donc bien $\alpha_0 = \arctan\frac{s}{2\sqrt{p(p + s)}}$.
> 3. $x_0 = \sqrt{47 \times 93} = \sqrt{4371} \approx 66{,}1$ m, et $\alpha_0 = \arctan\frac{46}{2\sqrt{4371}} \approx 0{,}335$ rad, soit environ $19{,}2°$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 3.*

Écrire sous forme d'expression algébrique :
1. $\sin(\arccos x)$, $\cos(\arcsin x)$, $\cos(2\arcsin x)$ ;
2. $\sin(\arctan x)$, $\cos(\arctan x)$, $\sin(3\arctan x)$.

> [!tip]- Indication
> 2. Pour le dernier, $\sin 3t = 3\sin t - 4\sin^3 t$.

> [!success]- Corrigé
> 1. Pour $x \in [-1, 1]$ : $\theta = \arccos x \in [0, \pi]$ a un sinus positif, donc $\sin(\arccos x) = \sqrt{1 - x^2}$. De même $\cos(\arcsin x) = \sqrt{1 - x^2}$ (partie 1). Enfin $\cos(2\arcsin x) = 1 - 2\sin^2(\arcsin x) = 1 - 2x^2$.
> 2. Avec $t = \arctan x$ : $\cos t = \frac{1}{\sqrt{1 + x^2}}$ (partie 1) et $\sin t = \tan t\cos t = \frac{x}{\sqrt{1 + x^2}}$. Puis
> $$\sin(3\arctan x) = 3\sin t - 4\sin^3 t = \frac{3x(1 + x^2) - 4x^3}{(1 + x^2)^{3/2}} = \frac{3x - x^3}{(1 + x^2)^{3/2}}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 4.*

Résoudre les équations suivantes :
1. $\arccos x = 2\arccos\frac34$ ;
2. $\arcsin x = \arcsin\frac25 + \arcsin\frac35$ ;
3. $\arctan 2x + \arctan x = \frac\pi4$.

> [!tip]- Indication
> Applique $\cos$, $\sin$ ou $\tan$ aux deux membres, mais vérifie ensuite que le membre de droite est bien dans l'intervalle d'arrivée de la réciproque : sinon, il n'y a pas d'équivalence.

> [!success]- Corrigé
> 1. $\theta = \arccos\frac34 \in \big[0, \frac\pi2\big]$ (car $\frac34 > 0$), donc $2\theta \in [0, \pi]$ : l'équation équivaut à $x = \cos 2\theta = 2 \cdot \frac{9}{16} - 1 = \frac18$.
> 2. $a = \arcsin\frac25$ et $b = \arcsin\frac35$ sont dans $\big[0, \frac\pi4\big[$, car $\frac25$ et $\frac35$ sont $< \frac{\sqrt2}{2} \approx 0{,}707$. Donc $a + b \in \big[0, \frac\pi2\big]$, et l'équation équivaut à $x = \sin(a + b) = \frac25 \cdot \frac45 + \frac{\sqrt{21}}{5} \cdot \frac35 = \frac{8 + 3\sqrt{21}}{25}$, avec $\cos a = \frac{\sqrt{21}}{5}$ et $\cos b = \frac45$.
> 3. $\varphi(x) = \arctan 2x + \arctan x$ est continue, strictement croissante, de limites $\mp\pi$ en $\mp\infty$ : il y a une unique solution, et elle est $> 0$ car $\varphi(0) = 0 < \frac\pi4$. Pour cette solution, $\tan\varphi(x) = 1$, soit $\frac{3x}{1 - 2x^2} = 1$, ou $2x^2 + 3x - 1 = 0$. Les racines sont $\frac{-3 \pm \sqrt{17}}{4}$ ; seule $x = \frac{-3 + \sqrt{17}}{4} \approx 0{,}28$ est positive : c'est la solution. (L'autre racine vérifie $\varphi(x) = -\frac{3\pi}{4}$.)

> [!warning]- À surveiller
> - Au 3, appliquer $\tan$ fait apparaître une **solution parasite** : la racine négative vérifie $\tan\varphi = 1$ mais pas $\varphi = \frac\pi4$. Vérifier les candidats est obligatoire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 5.*

Montrer que pour tout $x > 0$ : $\arctan\dfrac{1}{2x^2} = \arctan\dfrac{x}{x + 1} - \arctan\dfrac{x - 1}{x}$. En déduire une expression de $S_n = \sum_{k=1}^n \arctan\dfrac{1}{2k^2}$, et calculer $\lim_{n \to +\infty} S_n$.

> [!tip]- Indication
> Calcule la tangente du membre de droite, puis vérifie qu'il est dans $\big]-\frac\pi2, \frac\pi2\big[$. Pour $S_n$ : télescopage.

> [!success]- Corrigé
> Soient $a = \arctan A$ et $b = \arctan B$, avec $A = \frac{x}{x + 1}$ et $B = \frac{x - 1}{x}$. On calcule $A - B = \frac{x^2 - (x^2 - 1)}{x(x + 1)} = \frac{1}{x(x + 1)}$ et $1 + AB = 1 + \frac{x - 1}{x + 1} = \frac{2x}{x + 1}$.
> - $\cos(a - b) = \cos a\cos b\,(1 + \tan a\tan b) = \cos a\cos b\,(1 + AB) > 0$, et $a - b \in \, ]-\pi, \pi[$ : donc $a - b \in \big]-\frac\pi2, \frac\pi2\big[$.
> - $\tan(a - b) = \frac{A - B}{1 + AB} = \frac{1}{x(x + 1)} \cdot \frac{x + 1}{2x} = \frac{1}{2x^2}$, donc $a - b = \arctan\frac{1}{2x^2}$.
>
> Pour $x = k$, la somme télescope : $S_n = \sum_{k=1}^n \Big(\arctan\frac{k}{k + 1} - \arctan\frac{k - 1}{k}\Big) = \arctan\frac{n}{n + 1} - \arctan 0 = \arctan\frac{n}{n + 1}$. Par continuité de $\arctan$ en $1$, $S_n \to \arctan 1 = \frac\pi4$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 6.*

Soit $z = x + iy$ un nombre complexe non nul, écrit de façon unique sous la forme $z = re^{i\theta}$, avec $\theta \in \, ]-\pi, \pi]$ et $r = \sqrt{x^2 + y^2}$.
1. Montrer que si $x > 0$, alors $\theta = \arctan\frac yx$.
2. Montrer que si $\theta \in \, ]-\pi, \pi[$, alors $\theta = 2\arctan\Big(\dfrac{\sin\theta}{1 + \cos\theta}\Big)$.
3. En déduire que si $z$ n'est pas un réel négatif ou nul, on a $\theta = 2\arctan\Big(\dfrac{y}{x + \sqrt{x^2 + y^2}}\Big)$.

> [!tip]- Indication
> 2. Écris $\sin\theta$ et $1 + \cos\theta$ à l'aide de l'angle moitié $\frac\theta2$.

> [!success]- Corrigé
> 1. $\cos\theta = \frac xr > 0$ et $\theta \in \, ]-\pi, \pi]$, donc $\theta \in \big]-\frac\pi2, \frac\pi2\big[$. Comme $\tan\theta = \frac{\sin\theta}{\cos\theta} = \frac yx$, on a $\theta = \arctan\frac yx$.
> 2. $\sin\theta = 2\sin\frac\theta2\cos\frac\theta2$ et $1 + \cos\theta = 2\cos^2\frac\theta2$, non nul car $\frac\theta2 \in \big]-\frac\pi2, \frac\pi2\big[$. Donc $\frac{\sin\theta}{1 + \cos\theta} = \tan\frac\theta2$, et $\frac\theta2 \in \big]-\frac\pi2, \frac\pi2\big[$ donne $\frac\theta2 = \arctan\frac{\sin\theta}{1 + \cos\theta}$.
> 3. $z$ n'est pas un réel négatif ou nul si et seulement si $\theta \neq \pi$. Avec $\sin\theta = \frac yr$ et $\cos\theta = \frac xr$ : $\frac{\sin\theta}{1 + \cos\theta} = \frac{y}{r + x}$, et la question 2 conclut.

> [!warning]- À surveiller
> - La formule du 1 ne vaut que pour $x > 0$ : pour $z = -1 + i$, $\arctan\frac yx = -\frac\pi4$, alors que $\theta = \frac{3\pi}{4}$. La formule du 3 marche partout sauf sur la demi-droite des réels négatifs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Fonctions hyperboliques**

### Exercice 13 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 7.*

Simplifier l'expression $\dfrac{2\operatorname{ch}^2(x) - \operatorname{sh}(2x)}{x - \ln(\operatorname{ch} x) - \ln 2}$ et donner ses limites en $-\infty$ et $+\infty$.

> [!tip]- Indication
> Factorise le numérateur par $2\operatorname{ch} x$ et utilise $\operatorname{ch} x - \operatorname{sh} x = e^{-x}$. Au dénominateur, écris $\operatorname{ch} x = \frac{e^x}{2}(1 + e^{-2x})$.

> [!success]- Corrigé
> Numérateur : $2\operatorname{ch}^2 x - 2\operatorname{sh} x\operatorname{ch} x = 2\operatorname{ch} x\,(\operatorname{ch} x - \operatorname{sh} x) = (e^x + e^{-x})e^{-x} = 1 + e^{-2x}$. Dénominateur : $\ln(\operatorname{ch} x) = x + \ln(1 + e^{-2x}) - \ln 2$, donc $x - \ln(\operatorname{ch} x) - \ln 2 = -\ln(1 + e^{-2x})$, qui ne s'annule jamais. Avec $u = e^{-2x} > 0$, l'expression vaut
> $$-\frac{1 + u}{\ln(1 + u)}.$$
> - En $+\infty$ : $u \to 0^+$, $\ln(1 + u) \to 0^+$ et $1 + u \to 1$ : la limite vaut $-\infty$.
> - En $-\infty$ : $u \to +\infty$ et $\frac{1 + u}{\ln(1 + u)} \to +\infty$ (croissances comparées) : la limite vaut aussi $-\infty$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 8.*

Soit $x \in \mathbb{R}$. On pose $t = \arctan(\operatorname{sh} x)$.
1. Établir les relations $\tan t = \operatorname{sh} x$, $\dfrac{1}{\cos t} = \operatorname{ch} x$ et $\sin t = \operatorname{th} x$.
2. Montrer que $x = \ln\Big(\tan\Big(\dfrac t2 + \dfrac\pi4\Big)\Big)$.

> [!tip]- Indication
> 2. Montre que $\tan\big(\frac t2 + \frac\pi4\big) = \frac{1 + \sin t}{\cos t}$, par exemple avec la formule de l'angle moitié $\tan u = \frac{\sin 2u}{1 + \cos 2u}$, vue dans l'exercice sur l'argument d'un nombre complexe.

> [!success]- Corrigé
> 1. $\tan t = \operatorname{sh} x$ par définition de $\arctan$. Comme $t \in \big]-\frac\pi2, \frac\pi2\big[$, $\cos t > 0$, et $\frac{1}{\cos^2 t} = 1 + \tan^2 t = 1 + \operatorname{sh}^2 x = \operatorname{ch}^2 x$ : puisque $\operatorname{ch} x > 0$, $\frac{1}{\cos t} = \operatorname{ch} x$. Enfin $\sin t = \tan t\cos t = \frac{\operatorname{sh} x}{\operatorname{ch} x} = \operatorname{th} x$.
> 2. Avec $u = \frac t2 + \frac\pi4 \in \big]0, \frac\pi2\big[$ : $\tan u = \frac{\sin 2u}{1 + \cos 2u} = \frac{\sin(t + \frac\pi2)}{1 + \cos(t + \frac\pi2)} = \frac{\cos t}{1 - \sin t} = \frac{1 + \sin t}{\cos t}$, la dernière égalité venant de $(1 - \sin t)(1 + \sin t) = \cos^2 t$. Donc $\tan u = (1 + \operatorname{th} x)\operatorname{ch} x = \operatorname{ch} x + \operatorname{sh} x = e^x > 0$, et $\ln(\tan u) = x$.

> [!warning]- À surveiller
> - La fonction $x \mapsto \arctan(\operatorname{sh} x)$ s'appelle la **fonction de Gudermann** : elle relie trigonométrie circulaire et hyperbolique sans passer par les complexes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 9.*

Soit $x$ un réel fixé. Pour $n \in \mathbb{N}^*$, calculer $C_n = \sum_{k=1}^n \operatorname{ch}(kx)$ et $S_n = \sum_{k=1}^n \operatorname{sh}(kx)$.

> [!tip]- Indication
> Calcule $C_n + S_n$ et $C_n - S_n$ : ce sont des sommes géométriques.

> [!success]- Corrigé
> Si $x = 0$ : $C_n = n$ et $S_n = 0$. Sinon, $C_n + S_n = \sum_{k=1}^n e^{kx}$. En factorisant par les « demi-angles » :
> $$\sum_{k=1}^n e^{kx} = e^x\frac{e^{nx} - 1}{e^x - 1} = e^x\frac{e^{nx/2}(e^{nx/2} - e^{-nx/2})}{e^{x/2}(e^{x/2} - e^{-x/2})} = e^{\frac{(n+1)x}{2}}\,\frac{\operatorname{sh}\frac{nx}{2}}{\operatorname{sh}\frac x2}.$$
> En changeant $x$ en $-x$ : $C_n - S_n = e^{-\frac{(n+1)x}{2}}\,\frac{\operatorname{sh}\frac{nx}{2}}{\operatorname{sh}\frac x2}$ (le quotient de deux $\operatorname{sh}$ est pair). En faisant la demi-somme et la demi-différence :
> $$C_n = \operatorname{ch}\Big(\frac{(n + 1)x}{2}\Big)\frac{\operatorname{sh}\frac{nx}{2}}{\operatorname{sh}\frac x2}, \qquad S_n = \operatorname{sh}\Big(\frac{(n + 1)x}{2}\Big)\frac{\operatorname{sh}\frac{nx}{2}}{\operatorname{sh}\frac x2}.$$

> [!warning]- À surveiller
> - C'est le même calcul que pour $\sum \cos(kx)$ et $\sum \sin(kx)$ avec $e^{ikx}$ : la factorisation par l'angle moitié est la technique à retenir.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 10.*

Soient $a$ et $b$ deux réels positifs tels que $a^2 - b^2 = 1$. Résoudre le système $\operatorname{ch} x + \operatorname{ch} y = 2a$, $\operatorname{sh} x + \operatorname{sh} y = 2b$.

> [!tip]- Indication
> Additionne et soustrais les deux équations, puis pose $X = e^x$ et $Y = e^y$ : on connaît $X + Y$ et $XY$.

> [!success]- Corrigé
> Comme $a, b \geqslant 0$ et $(a - b)(a + b) = 1$, on a $a + b > 0$ et $a - b = \frac{1}{a + b} > 0$. Le système équivaut à $e^x + e^y = 2(a + b)$ et $e^{-x} + e^{-y} = 2(a - b)$. Avec $X = e^x$, $Y = e^y$ : $X + Y = 2(a + b)$ et $\frac1X + \frac1Y = \frac{X + Y}{XY} = 2(a - b)$, donc
> $$XY = \frac{a + b}{a - b} = (a + b)^2.$$
> $X$ et $Y$ sont les racines de $T^2 - 2(a + b)T + (a + b)^2 = \big(T - (a + b)\big)^2$ : $X = Y = a + b$. L'unique solution est $x = y = \ln(a + b)$. (Comme $b = \sqrt{a^2 - 1}$, c'est $\operatorname{argch} a$.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Fonctions hyperboliques réciproques**

### Exercice 17 ★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 11.*

Simplifier les expressions suivantes :
1. $\operatorname{ch}(\operatorname{argsh} x)$, $\operatorname{th}(\operatorname{argsh} x)$, $\operatorname{sh}(2\operatorname{argsh} x)$ ;
2. $\operatorname{sh}(\operatorname{argch} x)$, $\operatorname{th}(\operatorname{argch} x)$, $\operatorname{ch}(3\operatorname{argch} x)$.

> [!success]- Corrigé
> 1. Avec $t = \operatorname{argsh} x$ : $\operatorname{sh} t = x$ et $\operatorname{ch} t = \sqrt{1 + x^2}$ (car $\operatorname{ch} t > 0$). Donc $\operatorname{ch}(\operatorname{argsh} x) = \sqrt{1 + x^2}$, $\operatorname{th}(\operatorname{argsh} x) = \frac{x}{\sqrt{1 + x^2}}$ et $\operatorname{sh}(2\operatorname{argsh} x) = 2\operatorname{sh} t\operatorname{ch} t = 2x\sqrt{1 + x^2}$.
> 2. Pour $x \geqslant 1$, avec $t = \operatorname{argch} x \geqslant 0$ : $\operatorname{sh} t \geqslant 0$, donc $\operatorname{sh}(\operatorname{argch} x) = \sqrt{x^2 - 1}$ et $\operatorname{th}(\operatorname{argch} x) = \frac{\sqrt{x^2 - 1}}{x}$. Enfin $\operatorname{ch}(3t) = 4\operatorname{ch}^3 t - 3\operatorname{ch} t$ (développer $\operatorname{ch}(2t + t)$), donc $\operatorname{ch}(3\operatorname{argch} x) = 4x^3 - 3x$.

> [!warning]- À surveiller
> - Le signe de $\operatorname{sh}(\operatorname{argch} x)$ vient de l'intervalle d'arrivée $[0, +\infty[$ de $\operatorname{argch}$, exactement comme pour $\sin(\arccos x)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 12.*

Étudier le domaine de définition de la fonction $f$ définie par $f(x) = \operatorname{argch}\Big[\dfrac12\Big(x + \dfrac1x\Big)\Big]$, et simplifier son expression lorsqu'elle a un sens.

> [!tip]- Indication
> Pour $x > 0$, $\frac12\big(x + \frac1x\big) = \operatorname{ch}(\ln x)$.

> [!success]- Corrigé
> $\operatorname{argch}$ est définie sur $[1, +\infty[$. Pour $x < 0$, $\frac12\big(x + \frac1x\big) < 0$ ; pour $x > 0$, $x + \frac1x - 2 = \frac{(x - 1)^2}{x} \geqslant 0$. Le domaine est donc $]0, +\infty[$. Pour $x > 0$ : $\frac12\big(x + \frac1x\big) = \frac{e^{\ln x} + e^{-\ln x}}{2} = \operatorname{ch}(\ln x)$, et $\operatorname{argch}(\operatorname{ch} u) = |u|$ (car $\operatorname{ch} u = \operatorname{ch}|u|$ et $|u| \in [0, +\infty[$). Donc **$f(x) = |\ln x|$**.

> [!warning]- À surveiller
> - $\operatorname{argch}(\operatorname{ch} u) = u$ seulement pour $u \geqslant 0$ : c'est la même situation que $\arccos(\cos x) = x$ seulement sur $[0, \pi]$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★★
*Exo7, fiche « Fonctions circulaires et hyperboliques inverses », exercice 13.*

Montrer que l'équation $\operatorname{argsh} x + \operatorname{argch} x = 1$ admet une unique solution, puis la déterminer.

> [!tip]- Indication
> Pose $a = \operatorname{argsh} x$ : alors $\operatorname{argch} x = 1 - a$, donc $\operatorname{sh} a = \operatorname{ch}(1 - a)$. Écris cette égalité avec des exponentielles.

> [!success]- Corrigé
> **Unicité.** $\varphi(x) = \operatorname{argsh} x + \operatorname{argch} x$ est définie, continue et strictement croissante sur $[1, +\infty[$, avec $\varphi(1) = \operatorname{argsh} 1 = \ln\big(1 + \sqrt2\big) \approx 0{,}88 < 1$ et $\varphi(x) \to +\infty$. Par le théorème de la bijection, l'équation $\varphi(x) = 1$ a une unique solution.
>
> **Calcul.** Soit $x$ la solution, $a = \operatorname{argsh} x$ et $b = \operatorname{argch} x = 1 - a$. Alors $\operatorname{sh} a = x = \operatorname{ch}(1 - a)$, c'est-à-dire $e^a - e^{-a} = e^{1-a} + e^{a-1}$, ou $e^a(1 - e^{-1}) = e^{-a}(1 + e)$. Donc
> $$e^{2a} = \frac{e(e + 1)}{e - 1} = K, \qquad x = \operatorname{sh} a = \frac{K - 1}{2\sqrt K} = \frac{e^2 + 1}{2\sqrt{e(e^2 - 1)}} \approx 1{,}0065,$$
> en utilisant $K - 1 = \frac{e^2 + 1}{e - 1}$. Réciproquement, ce raisonnement donne une condition nécessaire, et l'existence est acquise : c'est donc bien la solution (on peut vérifier que $b = 1 - a \geqslant 0$, car $K \approx 5{,}88 < e^2$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Deux sujets antérieurs à 2022 qui construisent les fonctions de ce chapitre : le logarithme à partir de sa dérivée (2019), puis l'exponentielle comme limite de $\big(1 + \frac xn\big)^n$ (2014). La partie C du sujet 2019 utilise des intégrales et des séries : elle viendra plus tard.*

**CAPES 2019, épreuve 2, problème 1, partie A : logarithme de base $a$ (questions I à IX).** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 2.pdf|2019, épreuve 2]], page 1. On appelle **logarithme** toute fonction $f$ définie et dérivable sur $]0, +\infty[$, telle qu'il existe un réel $a \neq 0$ vérifiant $f'(x) = \frac ax$ pour tout $x > 0$, et telle que $f(1) = 0$. On admet que toute fonction continue sur un intervalle y a des primitives (chapitre 6) et qu'une fonction de dérivée nulle sur un intervalle y est constante (chapitre 5).

### Exercice 20 ★★ (annale 2019, questions A.I à A.IX)
1. (I) Soit $a$ un réel non nul. Justifier qu'il existe un unique logarithme, noté $f_a$, tel que $f_a'(x) = \frac ax$ pour tout $x > 0$. Pour $a = 1$, on le note $\ln$.
2. (II) Pour tout réel $a$ non nul, exprimer $f_a$ à l'aide de $\ln$.
3. (III) Montrer que $f_a(xy) = f_a(x) + f_a(y)$ pour tous $x, y > 0$. On pourra étudier la fonction $x \mapsto f_a(xy)$.
4. (IV) Montrer que $f_a\big(\frac1x\big) = -f_a(x)$ pour tout $x > 0$.
5. (V) Soient $x > 0$ et $r$ un rationnel. Montrer que $f_a(x^r) = rf_a(x)$. On pourra traiter d'abord le cas où $r$ est un entier naturel, puis un entier relatif.
6. (VI) Montrer que la fonction $\ln$ est strictement croissante.
7. (VII) Déterminer les limites de $\ln$ en $+\infty$ et en $0$.
8. (VIII) Montrer que $\ln$ est une bijection de $]0, +\infty[$ sur $\mathbb{R}$.
9. (IX) Comment généraliser les résultats des questions VI et VIII aux logarithmes $f_a$ ?

> [!tip]- Indication
> 3. La fonction $x \mapsto f_a(xy) - f_a(x)$ a une dérivée nulle. 7. Calcule $\ln(2^n)$ et utilise la monotonie.

> [!success]- Corrigé
> 1. **Existence** : $x \mapsto \frac ax$ est continue sur $]0, +\infty[$, donc a une primitive $F$ ; $f = F - F(1)$ convient. **Unicité** : si $f$ et $g$ conviennent, $(f - g)' = 0$ sur l'intervalle $]0, +\infty[$, donc $f - g$ est constante, égale à $f(1) - g(1) = 0$.
> 2. $a\ln$ est dérivable, de dérivée $\frac ax$, et $a\ln 1 = 0$ : par unicité, $f_a = a\ln$.
> 3. Fixons $y > 0$ et posons $\varphi(x) = f_a(xy) - f_a(x)$. Alors $\varphi'(x) = y \cdot \frac{a}{xy} - \frac ax = 0$, donc $\varphi$ est constante, égale à $\varphi(1) = f_a(y) - 0$. D'où $f_a(xy) = f_a(x) + f_a(y)$.
> 4. Avec $y = \frac1x$ : $f_a(x) + f_a\big(\frac1x\big) = f_a(1) = 0$.
> 5. On procède en trois temps.
>    - Pour $n \in \mathbb{N}$, par récurrence avec la question 3 : $f_a(x^n) = nf_a(x)$ ($f_a(x^0) = f_a(1) = 0$, puis $f_a(x^{n+1}) = f_a(x^n) + f_a(x)$).
>    - Pour $n \in \mathbb{N}$, avec la question 4 : $f_a(x^{-n}) = -f_a(x^n) = -nf_a(x)$.
>    - Pour $r = \frac pq$ ($p \in \mathbb{Z}$, $q \in \mathbb{N}^*$) : $(x^r)^q = x^p$, donc $qf_a(x^r) = f_a(x^p) = pf_a(x)$, et $f_a(x^r) = \frac pq f_a(x)$.
> 6. $\ln'(x) = \frac1x > 0$ sur l'intervalle $]0, +\infty[$ : $\ln$ est strictement croissante.
> 7. $\ln 2 > \ln 1 = 0$, donc $\ln(2^n) = n\ln 2 \to +\infty$ : $\ln$ n'est pas majorée. Croissante et non majorée, elle tend vers $+\infty$ en $+\infty$. En $0$ : $\ln x = -\ln\frac1x$ et $\frac1x \to +\infty$, donc $\ln x \to -\infty$.
> 8. $\ln$ est continue (car dérivable) et strictement croissante sur l'intervalle $]0, +\infty[$, de limites $-\infty$ et $+\infty$ : par le théorème de la bijection (TD 16), c'est une bijection de $]0, +\infty[$ sur $\mathbb{R}$.
> 9. $f_a = a\ln$ : si $a > 0$, $f_a$ est strictement croissante ; si $a < 0$, strictement décroissante. Dans les deux cas, c'est une bijection de $]0, +\infty[$ sur $\mathbb{R}$.

> [!warning]- À surveiller
> - Au 1, l'unicité repose sur le fait que $]0, +\infty[$ est un **intervalle**. Sur $\mathbb{R}^*$, la fonction $x \mapsto \ln|x|$ et celle qui vaut $\ln|x|$ pour $x > 0$ et $\ln|x| + 1$ pour $x < 0$ ont la même dérivée $\frac1x$ et valent $0$ en $1$.
> - Cette construction du logarithme comme primitive est celle du programme de terminale : c'est un bon sujet de leçon.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 2, problème 1, partie B : logarithme décimal (questions X à XII).** Même sujet, pages 1-2. Les notations sont celles de l'exercice précédent.

### Exercice 21 ★★ (annale 2019, questions B.X à B.XII)
1. (X) Montrer qu'il existe un unique logarithme $f_a$ tel que $f_a(10) = 1$. Ce logarithme est noté $\operatorname{Log}$ et appelé logarithme décimal.
2. (XI) Soit $N$ un entier naturel dont l'écriture en base dix possède $n$ chiffres. Déterminer la partie entière de $\operatorname{Log}(N)$.
3. (XII) Les exercices suivants sont proposés à une classe de terminale. Pour chacun, présenter une rédaction de la solution telle que vous l'exposeriez à la classe.
   - (3.1) Combien le nombre $4^{2019}$ possède-t-il de chiffres ?
   - (3.2) Le niveau sonore $L$ (en dB) s'exprime en fonction de l'intensité $I$ (en $\mathrm{W \cdot m^{-2}}$) par $L = 10\operatorname{Log}\big(\frac{I}{I_0}\big)$, où $I_0 = 10^{-12}\ \mathrm{W \cdot m^{-2}}$ est l'intensité minimale perçue par l'oreille à $1000$ Hz. Calculer le niveau sonore pour une intensité de $10^{-5}\ \mathrm{W \cdot m^{-2}}$. Quel est l'effet sur l'intensité d'une augmentation du niveau sonore de $10$ dB ?
   - (3.3) Une balle lâchée d'une hauteur de $2$ m remonte après chaque rebond à $70\,\%$ de sa hauteur précédente, et cesse de rebondir quand sa hauteur n'excède pas $1$ mm. Au bout de combien de rebonds cela se produira-t-il ?

> [!tip]- Indication
> 2. Encadre $N$ entre deux puissances de $10$. 3.3. Après $n$ rebonds, la hauteur vaut $2 \times 0{,}7^n$ mètres ; attention au signe de $\ln 0{,}7$.

> [!success]- Corrigé
> 1. $f_a(10) = a\ln 10 = 1 \iff a = \frac{1}{\ln 10}$ (et $\ln 10 > 0$) : il y a un unique tel logarithme, $\operatorname{Log} = \frac{\ln}{\ln 10}$.
> 2. $N$ a $n$ chiffres, donc $10^{n-1} \leqslant N < 10^n$. $\operatorname{Log}$ est strictement croissante et $\operatorname{Log}(10^k) = k$, donc $n - 1 \leqslant \operatorname{Log} N < n$ : $E\big(\operatorname{Log} N\big) = n - 1$.
> 3. Rédactions pour la classe :
>    1. $\operatorname{Log}\big(4^{2019}\big) = 2019\operatorname{Log} 4 \approx 2019 \times 0{,}60206 \approx 1215{,}56$. Sa partie entière vaut $1215$, donc $4^{2019}$ a $1216$ chiffres. (La partie décimale $0{,}56$ est loin d'un entier : l'arrondi de $\operatorname{Log} 4$ ne change pas la conclusion.)
>    2. $L = 10\operatorname{Log}\frac{10^{-5}}{10^{-12}} = 10\operatorname{Log}(10^7) = 70$ dB. Si $L' = L + 10$, alors $10\operatorname{Log}\frac{I'}{I_0} = 10\operatorname{Log}\frac{I}{I_0} + 10$, soit $\operatorname{Log}\frac{I'}{I} = 1$ : $I' = 10I$. **L'intensité est multipliée par $10$.**
>    3. Après $n$ rebonds, la hauteur vaut $h_n = 2 \times 0{,}7^n$ (en m). On cherche le plus petit $n$ tel que $h_n \leqslant 0{,}001$, soit $0{,}7^n \leqslant 0{,}0005$. En appliquant $\ln$ (croissante) : $n\ln 0{,}7 \leqslant \ln 0{,}0005$, puis, en divisant par $\ln 0{,}7 < 0$ (**le sens change**) : $n \geqslant \frac{\ln 0{,}0005}{\ln 0{,}7} \approx 21{,}3$. Il faut donc $22$ rebonds. Contrôle : $h_{21} \approx 1{,}12$ mm et $h_{22} \approx 0{,}78$ mm.

> [!warning]- À surveiller
> - « Rédiger pour une classe » : on attend les étapes explicites (modélisation, propriété du logarithme utilisée, changement de sens de l'inégalité, contrôle du résultat), pas seulement la réponse.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 2, partie A : la fonction exponentielle (question 1).** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 1.pdf|2014 exceptionnelle, épreuve 1]], pages 4-5. On s'intéresse à l'équation différentielle $(E) : y' = y$ avec la condition $y(0) = 1$. **Dans cette partie, les fonctions exponentielles et logarithmes sont supposées inconnues.** La question 1 établit l'unicité et les propriétés d'une solution ; la question 2 (exercice suivant) son existence.

### Exercice 22 ★★ (annale 2014 exceptionnelle, épreuve 1, question A.1)
On suppose qu'il existe une fonction $f$ dérivable, solution de $(E)$ sur $\mathbb{R}$, telle que $f(0) = 1$.
1. Démontrer que $f(x)f(-x) = 1$ pour tout $x \in \mathbb{R}$.
2. En déduire que $f$ ne s'annule pas sur $\mathbb{R}$.
3. Démontrer que si $g$ est une fonction dérivable solution de $(E)$ sur $\mathbb{R}$ telle que $g(0) = 1$, alors $g = f$. On pourra considérer $\varphi = \frac gf$.
4. Démontrer que $f(a + b) = f(a)f(b)$ pour tous réels $a, b$. On pourra fixer $a$ et considérer $\psi(x) = \frac{f(a + x)}{f(a)}$.
5. Déduire des résultats précédents que $f$ est strictement positive sur $\mathbb{R}$.

> [!tip]- Indication
> Dans chaque cas, dérive la fonction proposée : on trouve $0$ (questions 1 et 3), ou une nouvelle solution de $(E)$ qui vaut $1$ en $0$ (question 4). 5. Écris $f(x) = f\big(\frac x2\big)^2$.

> [!success]- Corrigé
> 1. $h(x) = f(x)f(-x)$ a pour dérivée $f'(x)f(-x) - f(x)f'(-x) = f(x)f(-x) - f(x)f(-x) = 0$. Sur l'intervalle $\mathbb{R}$, $h$ est constante, égale à $h(0) = 1$.
> 2. Si $f(x_0) = 0$, alors $f(x_0)f(-x_0) = 0 \neq 1$ : impossible.
> 3. $\varphi = \frac gf$ est bien définie (question 2) et $\varphi' = \frac{g'f - gf'}{f^2} = \frac{gf - gf}{f^2} = 0$. Donc $\varphi$ est constante, égale à $\varphi(0) = 1$ : $g = f$.
> 4. $\psi(x) = \frac{f(a + x)}{f(a)}$ est dérivable, $\psi'(x) = \frac{f'(a + x)}{f(a)} = \psi(x)$ et $\psi(0) = 1$. Par la question 3, $\psi = f$ : $f(a + x) = f(a)f(x)$ pour tout $x$.
> 5. $f(x) = f\big(\frac x2 + \frac x2\big) = f\big(\frac x2\big)^2 \geqslant 0$, et $f(x) \neq 0$ : donc $f(x) > 0$.

> [!warning]- À surveiller
> - Toutes ces preuves ont le même moule : **une fonction de dérivée nulle sur un intervalle est constante, et on la calcule en $0$**. C'est l'outil central de tout le chapitre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 1, problème 2, partie A (suite) : existence de l'exponentielle (question 2).** Même sujet, pages 5-6. Soit $x \in \mathbb{R}$. Pour tout entier $n > |x|$, on pose $u_n(x) = \big(1 + \frac xn\big)^n$ et $v_n(x) = \frac{1}{u_n(-x)}$.

### Exercice 23 ★★★ (annale 2014 exceptionnelle, épreuve 1, question A.2)
1. Justifier que les suites $(u_n(x))$ et $(v_n(x))$ sont bien définies pour $n > |x|$.
2. Établir par récurrence l'**inégalité de Bernoulli** : pour tout $a \in \, ]-1, +\infty[$ et tout $n \in \mathbb{N}^*$, $(1 + a)^n \geqslant 1 + na$.
3. Soit $n > |x|$.
   - (3.1) Démontrer que $u_{n+1}(x) = u_n(x) \times \big(1 + \frac xn\big) \times \Big(\dfrac{1 + \frac{x}{n+1}}{1 + \frac xn}\Big)^{n+1}$.
   - (3.2) En utilisant l'inégalité de Bernoulli, démontrer que $\Big(\dfrac{1 + \frac{x}{n+1}}{1 + \frac xn}\Big)^{n+1} \geqslant \dfrac{1}{1 + \frac xn}$.
   - (3.3) En déduire que la suite $(u_n(x))_{n > |x|}$ est croissante.
4. Démontrer que la suite $(v_n(x))_{n > |x|}$ est décroissante.
5. Soit $n > |x|$.
   - (5.1) Démontrer que $v_n(x) - u_n(x) = v_n(x)\Big(1 - \big(1 - \frac{x^2}{n^2}\big)^n\Big)$.
   - (5.2) En déduire que $v_n(x) - u_n(x) \geqslant 0$.
   - (5.3) En utilisant l'inégalité de Bernoulli, démontrer que $v_n(x) - u_n(x) \leqslant v_n(x) \times \frac{x^2}{n}$.
6. Déterminer la limite de $\big(v_n(x) - u_n(x)\big)$. Conclure.
7. On note $f(x)$ la limite commune des suites $(u_n(x))$ et $(v_n(x))$. On va démontrer que $f$ est solution de $(E)$ et vérifie $f(0) = 1$.
   - (7.1) Démontrer que $f(0) = 1$.
   - (7.2) On admet que $f(a + k) - f(a) \geqslant kf(a)$ pour tous réels $a, k$. Soit $x_0 \in \mathbb{R}$. Établir que pour tout $h \in \, ]-1, 1[$ : $hf(x_0) \leqslant f(x_0 + h) - f(x_0) \leqslant \dfrac{h}{1 - h}f(x_0)$.
   - (7.3) En déduire que $f$ est dérivable en $x_0$, de dérivée $f(x_0)$. Conclure.

> [!tip]- Indication
> 3.2. Le quotient vaut $1 - \frac{x}{(n + 1)(n + x)}$ : applique Bernoulli avec l'exposant $n + 1$. 7.2. Applique l'inégalité admise deux fois : avec $(a, k) = (x_0, h)$, puis avec $(a, k) = (x_0 + h, -h)$.

> [!success]- Corrigé
> 1. Si $n > |x|$, alors $1 + \frac xn > 0$ et $1 - \frac xn > 0$ : $u_n(x) > 0$ et $u_n(-x) > 0$, donc $v_n(x)$ est défini.
> 2. Pour $n = 1$, c'est une égalité. Si $(1 + a)^n \geqslant 1 + na$, on multiplie par $1 + a > 0$ : $(1 + a)^{n+1} \geqslant (1 + na)(1 + a) = 1 + (n + 1)a + na^2 \geqslant 1 + (n + 1)a$.
> 3. On traite les trois sous-questions.
>    1. $u_n(x)\big(1 + \frac xn\big) = \big(1 + \frac xn\big)^{n+1}$, et le multiplier par le quotient puissance $n + 1$ donne $\big(1 + \frac{x}{n+1}\big)^{n+1} = u_{n+1}(x)$.
>    2. Le quotient vaut $\frac{(n + 1 + x)n}{(n + 1)(n + x)} = 1 + a$ avec $a = \frac{-x}{(n + 1)(n + x)}$ ; il est $> 0$, donc $a > -1$. Bernoulli donne $(1 + a)^{n+1} \geqslant 1 - \frac{x}{n + x} = \frac{n}{n + x} = \frac{1}{1 + \frac xn}$.
>    3. Par 3.1 et 3.2 : $u_{n+1}(x) \geqslant u_n(x)\big(1 + \frac xn\big)\frac{1}{1 + \frac xn} = u_n(x)$.
> 4. Par la question 3 appliquée à $-x$, $(u_n(-x))$ est croissante et strictement positive, donc $v_n(x) = \frac{1}{u_n(-x)}$ est décroissante.
> 5. On traite les trois sous-questions.
>    1. $\frac{u_n(x)}{v_n(x)} = u_n(x)u_n(-x) = \big(1 - \frac{x^2}{n^2}\big)^n$, d'où $v_n - u_n = v_n\Big(1 - \big(1 - \frac{x^2}{n^2}\big)^n\Big)$.
>    2. $0 < 1 - \frac{x^2}{n^2} \leqslant 1$, donc $\big(1 - \frac{x^2}{n^2}\big)^n \leqslant 1$ et $v_n - u_n \geqslant 0$.
>    3. Bernoulli avec $a = -\frac{x^2}{n^2} > -1$ : $\big(1 - \frac{x^2}{n^2}\big)^n \geqslant 1 - \frac{x^2}{n}$, donc $1 - \big(1 - \frac{x^2}{n^2}\big)^n \leqslant \frac{x^2}{n}$.
> 6. Soit $N$ le plus petit entier $> |x|$. Pour $n \geqslant N$ : $0 \leqslant v_n - u_n \leqslant v_N(x)\frac{x^2}{n} \to 0$ (car $v_n \leqslant v_N$). Les suites $(u_n(x))$ et $(v_n(x))$ sont **adjacentes** : elles convergent vers une même limite, notée $f(x)$.
> 7. On traite les trois sous-questions.
>    1. $u_n(0) = 1$ pour tout $n$, donc $f(0) = 1$.
>    2. Avec $(a, k) = (x_0, h)$ : $f(x_0 + h) - f(x_0) \geqslant hf(x_0)$. Avec $(a, k) = (x_0 + h, -h)$ : $f(x_0) - f(x_0 + h) \geqslant -hf(x_0 + h)$. En notant $D = f(x_0 + h) - f(x_0)$, la seconde s'écrit $D \leqslant h\big(f(x_0) + D\big)$, soit $D(1 - h) \leqslant hf(x_0)$, et $1 - h > 0$ donne $D \leqslant \frac{h}{1 - h}f(x_0)$.
>    3. Pour $0 < h < 1$ : $f(x_0) \leqslant \frac Dh \leqslant \frac{f(x_0)}{1 - h}$ ; pour $-1 < h < 0$, la division par $h$ renverse : $\frac{f(x_0)}{1 - h} \leqslant \frac Dh \leqslant f(x_0)$. Par les gendarmes, $\frac{f(x_0 + h) - f(x_0)}{h} \to f(x_0)$ quand $h \to 0$ : $f$ est dérivable en $x_0$ et $f'(x_0) = f(x_0)$. Donc $f$ est solution de $(E)$ avec $f(0) = 1$, et c'est la seule (exercice précédent) : c'est la fonction **exponentielle**.

> [!warning]- À surveiller
> - On retrouve les suites adjacentes du TD 15 et l'inégalité de Bernoulli, très utile à l'oral. La limite $\big(1 + \frac xn\big)^n \to e^x$ est la même que celle du mini-exercice de la partie 1, vue cette fois dans l'autre sens.
> - L'inégalité admise au 7.2 vient de $f(a + k) = f(a)f(k)$ et de $f(k) \geqslant 1 + k$ (Bernoulli) ; le sujet l'admet car la propriété $f(a + k) = f(a)f(k)$ n'est pas encore établie pour cette $f$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
