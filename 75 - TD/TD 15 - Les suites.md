---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 2"
---

# TD 15 — Les suites

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/09 - Nombres réels et suites réelles|Thème 9 — Nombres réels et suites réelles]] · même thème : TD 14, TD 23.

**Cours** : [[15 - Notes de cours/09 - Nombres réels et suites réelles/04 - Suites réelles et limites|Suites réelles et limites]] · [[15 - Notes de cours/09 - Nombres réels et suites réelles/05 - Théorèmes d'existence et suites extraites|Théorèmes d'existence et suites extraites]] · livre Exo7 Analyse, chapitre 2.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Vocabulaire** : $(u_n)$ est **croissante** si $u_{n+1} \geqslant u_n$ pour tout $n$ ; **majorée** s'il existe $M$ avec $u_n \leqslant M$ pour tout $n$ ; **bornée** si elle est majorée et minorée, c'est-à-dire s'il existe $M$ avec $|u_n| \leqslant M$ pour tout $n$.
>
> **Limite** : $u_n \to \ell$ si pour tout $\varepsilon > 0$, il existe $N$ tel que $n \geqslant N \Rightarrow |u_n - \ell| < \varepsilon$. $u_n \to +\infty$ si pour tout $A$, il existe $N$ tel que $n \geqslant N \Rightarrow u_n > A$.
> - La limite est **unique** ; toute suite convergente est **bornée**.
> - Opérations : somme, produit, quotient (limite du dénominateur non nulle) ; formes indéterminées « $\infty - \infty$ », « $0 \times \infty$ », « $\frac{\infty}{\infty}$ », « $\frac00$ ».
> - **Passage à la limite** dans une inégalité large : si $u_n \leqslant v_n$, alors $\lim u_n \leqslant \lim v_n$ (une inégalité stricte devient large).
> - **Gendarmes** : si $v_n \leqslant u_n \leqslant w_n$ et $v_n, w_n \to \ell$, alors $u_n \to \ell$. En particulier, si $|u_n| \leqslant w_n \to 0$, alors $u_n \to 0$.
>
> **Exemples remarquables** : $a^n \to 0$ si $|a| < 1$, $a^n \to +\infty$ si $a > 1$, divergence si $a \leqslant -1$. Pour $a \neq 1$ : $1 + a + \cdots + a^n = \frac{1 - a^{n+1}}{1 - a}$. Si $\big|\frac{u_{n+1}}{u_n}\big| \leqslant \ell < 1$ à partir d'un certain rang, alors $u_n \to 0$.
>
> **Théorèmes d'existence** :
> - Toute suite **croissante et majorée** converge (vers sa borne supérieure) ; croissante non majorée, elle tend vers $+\infty$.
> - **Suites adjacentes** : $(u_n)$ croissante, $(v_n)$ décroissante et $v_n - u_n \to 0$. Elles convergent alors vers une même limite $\ell$, avec $u_n \leqslant \ell \leqslant v_n$ pour tout $n$.
> - **Suites extraites** : si $u_n \to \ell$, toute suite extraite $(u_{\varphi(n)})$ tend vers $\ell$. Deux suites extraites de limites différentes prouvent la divergence. Si $u_{2n} \to \ell$ et $u_{2n+1} \to \ell$, alors $u_n \to \ell$.
> - **Bolzano-Weierstrass** : toute suite bornée admet une suite extraite convergente.
>
> **Suites récurrentes** $u_{n+1} = f(u_n)$ :
> - vérifier que la suite est bien définie (un intervalle $I$ stable : $f(I) \subset I$) ;
> - si $f$ est **croissante** sur $I$, $(u_n)$ est monotone (on compare $u_0$ et $u_1$) ; si $f$ est **décroissante**, $f \circ f$ est croissante et $(u_{2n})$, $(u_{2n+1})$ sont monotones, de sens contraires ;
> - si $u_n \to \ell$ et si $f$ est **continue** en $\ell$, alors $f(\ell) = \ell$ : la limite est un **point fixe**. (La continuité est l'objet du chapitre 3 ; on utilise ici ce résultat pour les fonctions usuelles.)

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 2 d'Exo7 Analyse, avec des corrigés rédigés pour toi. Le paragraphe 5 (suites récurrentes) utilise des études de fonctions de terminale et le résultat « limite = point fixe », comme le livre.*

**§ 1 — Définitions**

### Exercice 1 ★
*Exo7 Analyse, chapitre 2, mini-exercices du § 1, n° 1, 2, 4 et 5.*

1. La suite $\big(\frac{n}{n + 1}\big)_{n \in \mathbb{N}}$ est-elle monotone ? Est-elle bornée ?
2. La suite $\Big(\dfrac{n\sin(n!)}{1 + n^2}\Big)_{n \in \mathbb{N}}$ est-elle bornée ?
3. Est-il vrai qu'une suite croissante est minorée ? Majorée ?
4. Soit $x > 0$ un réel. Montrer que la suite $\big(\frac{x^n}{n!}\big)_{n \in \mathbb{N}}$ est décroissante à partir d'un certain rang.

> [!tip]- Indication
> 4. Les termes sont strictement positifs : compare le quotient $\frac{u_{n+1}}{u_n}$ à $1$.

> [!success]- Corrigé
> 1. $\frac{n}{n + 1} = 1 - \frac{1}{n + 1}$, et $\frac{1}{n + 1}$ décroît strictement : la suite est **strictement croissante**. Elle est bornée : $0 \leqslant \frac{n}{n + 1} < 1$.
> 2. $|\sin(n!)| \leqslant 1$ et $1 + n^2 \geqslant 2n$ (car $(n - 1)^2 \geqslant 0$), donc $\Big|\dfrac{n\sin(n!)}{1 + n^2}\Big| \leqslant \dfrac{n}{1 + n^2} \leqslant \dfrac12$ : la suite est **bornée**.
> 3. Une suite croissante est minorée par son premier terme : $u_n \geqslant u_0$ pour tout $n$. Elle n'est pas forcément majorée : $u_n = n$.
> 4. Avec $u_n = \frac{x^n}{n!} > 0$ : $\frac{u_{n+1}}{u_n} = \frac{x}{n + 1}$, qui est $\leqslant 1$ dès que $n + 1 \geqslant x$. La suite est donc décroissante à partir du rang $N = E(x)$ (pour $n \geqslant E(x)$, on a $n + 1 > x$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7 Analyse, chapitre 2, mini-exercices du § 1, n° 3.*

Réécrire les phrases suivantes en une phrase mathématique, puis écrire la négation mathématique de chacune.
1. La suite $(u_n)_{n \in \mathbb{N}}$ est majorée par $7$.
2. La suite $(u_n)_{n \in \mathbb{N}}$ est constante.
3. La suite $(u_n)_{n \in \mathbb{N}}$ est strictement positive à partir d'un certain rang.
4. $(u_n)_{n \in \mathbb{N}}$ n'est pas strictement croissante.

> [!success]- Corrigé
> 1. $\forall n \in \mathbb{N}, \ u_n \leqslant 7$. Négation : $\exists n \in \mathbb{N}, \ u_n > 7$.
> 2. $\forall n \in \mathbb{N}, \ u_{n+1} = u_n$. Négation : $\exists n \in \mathbb{N}, \ u_{n+1} \neq u_n$.
> 3. $\exists N \in \mathbb{N}, \ \forall n \geqslant N, \ u_n > 0$. Négation : $\forall N \in \mathbb{N}, \ \exists n \geqslant N, \ u_n \leqslant 0$.
> 4. $\exists n \in \mathbb{N}, \ u_{n+1} \leqslant u_n$. Négation : $\forall n \in \mathbb{N}, \ u_{n+1} > u_n$.

> [!warning]- À surveiller
> - La négation de « $u_n > 0$ » est « $u_n \leqslant 0$ », pas « $u_n < 0$ ». Et « à partir d'un certain rang » ($\exists N \, \forall n \geqslant N$) devient « pour une infinité d'indices » ($\forall N \, \exists n \geqslant N$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Limites**

### Exercice 3 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 2, n° 1 et 2.*

1. Soit $u_n = \frac{2n + 1}{n + 2}$. En utilisant la définition de la limite, montrer que $u_n \to 2$. Trouver explicitement un rang à partir duquel $1{,}999 \leqslant u_n \leqslant 2{,}001$.
2. Déterminer la limite $\ell$ de la suite de terme général $u_n = \frac{n + \cos n}{n - \sin n}$ ($n \geqslant 1$), et trouver un entier $N$ tel que, pour $n \geqslant N$, $|u_n - \ell| \leqslant 10^{-2}$.

> [!tip]- Indication
> Calcule $|u_n - \ell|$ et majore-le par une expression simple qui tend vers $0$.

> [!success]- Corrigé
> 1. $u_n - 2 = \frac{2n + 1 - 2(n + 2)}{n + 2} = \frac{-3}{n + 2}$, donc $|u_n - 2| = \frac{3}{n + 2}$. Soit $\varepsilon > 0$ : dès que $n + 2 > \frac3\varepsilon$, on a $|u_n - 2| < \varepsilon$. Il suffit de prendre $N = E\big(\frac3\varepsilon\big)$ : c'est la définition de $u_n \to 2$.
>    - Ici $u_n < 2$, donc $u_n \leqslant 2{,}001$ toujours, et $u_n \geqslant 1{,}999$ équivaut à $\frac{3}{n + 2} \leqslant 10^{-3}$, soit $n \geqslant 2998$.
> 2. On divise par $n$ : $u_n = \dfrac{1 + \frac{\cos n}{n}}{1 - \frac{\sin n}{n}} \to 1$, car $\big|\frac{\cos n}{n}\big| \leqslant \frac1n$ et $\big|\frac{\sin n}{n}\big| \leqslant \frac1n$. Donc $\ell = 1$.
>    - Pour $n \geqslant 2$ : $u_n - 1 = \frac{\cos n + \sin n}{n - \sin n}$, avec $|\cos n + \sin n| \leqslant 2$ et $n - \sin n \geqslant n - 1 > 0$. Donc $|u_n - 1| \leqslant \frac{2}{n - 1}$.
>    - $\frac{2}{n - 1} \leqslant 10^{-2}$ dès que $n \geqslant 201$ : $N = 201$ convient.

> [!warning]- À surveiller
> - On ne demande pas le **meilleur** $N$, seulement **un** $N$ qui marche : majorer grossièrement est permis et conseillé.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 2, n° 3 et 4.*

1. La suite de terme général $u_n = (-1)^ne^n$ admet-elle une limite ? Et la suite de terme général $\frac{1}{u_n}$ ?
2. Déterminer la limite des suites de termes généraux $\sqrt{n + 1} - \sqrt n$, puis $v_n = \frac{\cos n}{\sin n + \ln n}$, puis $w_n = \frac{n!}{n^n}$ ($n \geqslant 1$).

> [!tip]- Indication
> 2. Quantité conjuguée pour la première ; pour $w_n$, écris $\frac{n!}{n^n} = \frac1n \times \frac2n \times \cdots \times \frac nn$.

> [!success]- Corrigé
> 1. $u_{2n} = e^{2n} \to +\infty$ et $u_{2n+1} = -e^{2n+1} \to -\infty$ : la suite n'a **pas de limite** (ni finie ni infinie). En revanche $\big|\frac{1}{u_n}\big| = e^{-n} \to 0$, donc $\frac{1}{u_n} \to 0$.
> 2. $\sqrt{n + 1} - \sqrt n = \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt n} = \frac{1}{\sqrt{n + 1} + \sqrt n} \to 0$.
>    - Pour $n \geqslant 3$, $\ln n > 1$, donc $\sin n + \ln n \geqslant \ln n - 1 > 0$ et $|v_n| \leqslant \frac{1}{\ln n - 1} \to 0$ : $v_n \to 0$.
>    - $w_n = \frac1n \times \frac2n \times \cdots \times \frac nn$ : tous les facteurs sont dans $]0, 1]$, donc $0 < w_n \leqslant \frac1n$, et $w_n \to 0$ par les gendarmes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Exemples remarquables**

### Exercice 5 ★
*Exo7 Analyse, chapitre 2, mini-exercices du § 3, n° 1 à 3.*

1. Déterminer la limite de la suite de terme général $5^n - 4^n$.
2. Soit $v_n = 1 + a + a^2 + \cdots + a^n$. Pour quelle valeur de $a \in \mathbb{R}$ la suite $(v_n)$ a-t-elle pour limite $3$ ?
3. Calculer la limite de $\dfrac{1 + 2 + 2^2 + \cdots + 2^n}{2^n}$.

> [!success]- Corrigé
> 1. Forme « $\infty - \infty$ » : on factorise le terme dominant, $5^n - 4^n = 5^n\big(1 - (\frac45)^n\big)$. Comme $(\frac45)^n \to 0$, la parenthèse tend vers $1$, et $5^n \to +\infty$ : la limite est $+\infty$.
> 2. Si $a = 1$, $v_n = n + 1 \to +\infty$. Sinon $v_n = \frac{1 - a^{n+1}}{1 - a}$ : la suite converge si et seulement si $|a| < 1$, vers $\frac{1}{1 - a}$. Et $\frac{1}{1 - a} = 3 \iff a = \frac23$.
> 3. $1 + 2 + \cdots + 2^n = 2^{n+1} - 1$, donc le quotient vaut $2 - \frac{1}{2^n} \to 2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 3, n° 4 et 5.*

1. Montrer que la somme des racines $n$-ièmes de l'unité est nulle ($n \geqslant 2$).
2. Montrer que si $\sin\frac\theta2 \neq 0$, alors
   $$\frac12 + \cos\theta + \cos(2\theta) + \cdots + \cos(n\theta) = \frac{\sin\big((n + \frac12)\theta\big)}{2\sin\frac\theta2}.$$

> [!tip]- Indication
> 2. Écris $1 + 2\sum_{k=1}^{n}\cos(k\theta) = \sum_{k=-n}^{n} e^{ik\theta}$, somme géométrique de raison $e^{i\theta}$, puis factorise par l'« angle moitié ».

> [!success]- Corrigé
> 1. Avec $\omega = e^{2i\pi/n} \neq 1$ (car $n \geqslant 2$), les racines $n$-ièmes de l'unité sont $1, \omega, \ldots, \omega^{n-1}$, et leur somme vaut $\frac{1 - \omega^n}{1 - \omega} = 0$ puisque $\omega^n = 1$.
> 2. $\sin\frac\theta2 \neq 0$ signifie $e^{i\theta} \neq 1$. La somme géométrique donne
>    $$\sum_{k=-n}^{n} e^{ik\theta} = e^{-in\theta}\,\frac{1 - e^{i(2n+1)\theta}}{1 - e^{i\theta}} = \frac{e^{-in\theta} - e^{i(n+1)\theta}}{1 - e^{i\theta}}.$$
>    On factorise $e^{i\theta/2}$ en haut et en bas : le numérateur vaut $e^{i\theta/2}\big(e^{-i(n+\frac12)\theta} - e^{i(n+\frac12)\theta}\big) = -2i\,e^{i\theta/2}\sin\big((n + \frac12)\theta\big)$, et le dénominateur vaut $-2i\,e^{i\theta/2}\sin\frac\theta2$. Donc
>    $$1 + 2\sum_{k=1}^{n}\cos(k\theta) = \frac{\sin\big((n + \frac12)\theta\big)}{\sin\frac\theta2},$$
>    ce qui donne la formule en divisant par $2$.

> [!warning]- À surveiller
> - La technique de l'**angle moitié** ($1 - e^{i\theta} = -2i\,e^{i\theta/2}\sin\frac\theta2$) est la même qu'au TD 3 sur les complexes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 3, n° 6 à 8.*

1. Soit $u_n = \ln\big(1 + \frac12\big) \times \ln\big(1 + \frac13\big) \times \cdots \times \ln\big(1 + \frac1n\big)$ ($n \geqslant 2$). Déterminer la limite de $\frac{u_{n+1}}{u_n}$. Que peut-on en déduire ?
2. Déterminer la limite de $\dfrac{\pi^n}{1 \times 3 \times 5 \times \cdots \times (2n + 1)}$.
3. Soit $a$ un réel. Montrer que pour tout $\varepsilon > 0$, il existe un couple $(m, n) \in \mathbb{Z} \times \mathbb{N}$ (et même une infinité) tel que $\big|a - \frac{m}{2^n}\big| \leqslant \varepsilon$.

> [!tip]- Indication
> 1 et 2. Théorème du § 3.3 : si $\big|\frac{u_{n+1}}{u_n}\big| \leqslant \ell < 1$ à partir d'un certain rang, alors $u_n \to 0$. 3. Pense à $E(2^na)$.

> [!success]- Corrigé
> 1. $u_n > 0$ et $\frac{u_{n+1}}{u_n} = \ln\big(1 + \frac{1}{n + 1}\big) \to \ln 1 = 0$. Donc à partir d'un certain rang, $\frac{u_{n+1}}{u_n} \leqslant \frac12$, et par le théorème du § 3.3, **$u_n \to 0$**.
> 2. Avec $u_n$ ce quotient : $\frac{u_{n+1}}{u_n} = \frac{\pi}{2n + 3}$, qui est $\leqslant \frac\pi7 < \frac12$ pour $n \geqslant 2$. Donc $u_n \to 0$.
> 3. Soit $m_n = E(2^na)$ : $m_n \leqslant 2^na < m_n + 1$, donc $0 \leqslant a - \frac{m_n}{2^n} < \frac{1}{2^n}$. Comme $\frac{1}{2^n} \to 0$, il existe $N$ tel que $\frac{1}{2^n} \leqslant \varepsilon$ pour $n \geqslant N$. Chaque $n \geqslant N$ fournit un couple $(m_n, n)$ qui convient, et ces couples sont deux à deux distincts (les $n$ diffèrent) : il y en a une infinité.

> [!warning]- À surveiller
> - Le 3 dit que les dyadiques sont denses dans $\mathbb{R}$ (TD 14, annale 2018) : les suites donnent une seconde preuve de la densité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Théorème de convergence**

### Exercice 8 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 4, n° 1 et 2.*

1. Soit $(u_n)$ définie par $u_0 = 1$ et $u_n = \sqrt{2 + u_{n-1}}$ pour $n \geqslant 1$. Montrer que cette suite est croissante et majorée par $2$. Que peut-on en conclure ?
2. Soit $u_n = \dfrac{\ln 4}{\ln 5} \times \dfrac{\ln 6}{\ln 7} \times \cdots \times \dfrac{\ln(2n)}{\ln(2n + 1)}$ ($n \geqslant 2$). Étudier la monotonie de la suite et montrer qu'elle converge.

> [!tip]- Indication
> 1. Récurrence pour $0 \leqslant u_n \leqslant 2$, puis étudie le signe de $\sqrt{2 + u_n} - u_n$.

> [!success]- Corrigé
> 1. Par récurrence, $0 \leqslant u_n \leqslant 2$ : c'est vrai pour $u_0 = 1$, et si $0 \leqslant u_n \leqslant 2$, alors $0 \leqslant u_{n+1} = \sqrt{2 + u_n} \leqslant \sqrt4 = 2$.
>    - Pour $0 \leqslant x \leqslant 2$ : $\sqrt{2 + x} \geqslant x \iff 2 + x \geqslant x^2 \iff (x - 2)(x + 1) \leqslant 0$, ce qui est vrai. Donc $u_{n+1} \geqslant u_n$ : la suite est croissante.
>    - Croissante et majorée, elle converge vers un $\ell \in [1, 2]$. En passant à la limite dans $u_{n+1} = \sqrt{2 + u_n}$ (la racine est continue), $\ell = \sqrt{2 + \ell}$, d'où $\ell^2 - \ell - 2 = 0$ et $\ell = 2$ (l'autre racine, $-1$, est exclue).
> 2. Chaque facteur $\frac{\ln(2k)}{\ln(2k + 1)}$ est dans $]0, 1[$ ($\ln$ est strictement croissante et $2k \geqslant 4 > 1$). Donc $u_n > 0$ et $\frac{u_{n+1}}{u_n} = \frac{\ln(2n + 2)}{\ln(2n + 3)} < 1$ : la suite est **décroissante** et minorée par $0$, donc elle converge.

> [!warning]- À surveiller
> - Le théorème donne l'**existence** de la limite, pas sa valeur. Au 2, on sait seulement que la limite est dans $[0, u_2]$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 4, n° 3 et 6.*

1. Soit $N \geqslant 1$ un entier et $u_n = \cos\big(\frac{n\pi}{N}\big)$. Montrer que la suite $(u_n)$ diverge.
2. Montrer qu'une suite bornée et divergente admet deux suites extraites convergeant vers des valeurs distinctes.

> [!tip]- Indication
> 2. Bolzano-Weierstrass donne une première suite extraite convergente, de limite $\ell$. Comme $(u_n)$ ne tend pas vers $\ell$, il y a une infinité de termes loin de $\ell$ : applique encore Bolzano-Weierstrass à ces termes.

> [!success]- Corrigé
> 1. $u_{2kN} = \cos(2k\pi) = 1$ et $u_{(2k+1)N} = \cos\big((2k + 1)\pi\big) = -1$. Ces deux suites extraites ont des limites différentes : $(u_n)$ diverge.
> 2. Par Bolzano-Weierstrass, une suite extraite $(u_{\varphi(n)})$ converge vers un réel $\ell$. Comme $(u_n)$ ne converge pas vers $\ell$, il existe $\varepsilon > 0$ tel que, pour tout $N$, il existe $n \geqslant N$ avec $|u_n - \ell| \geqslant \varepsilon$ (négation de la définition).
>    - On construit ainsi des indices $\psi(0) < \psi(1) < \cdots$ tels que $|u_{\psi(k)} - \ell| \geqslant \varepsilon$. La suite $(u_{\psi(k)})$ est bornée.
>    - Par Bolzano-Weierstrass, elle admet une suite extraite qui converge vers un $\ell'$, et par passage à la limite, $|\ell' - \ell| \geqslant \varepsilon$. On a trouvé deux suites extraites de $(u_n)$ de limites $\ell \neq \ell'$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 4, n° 4 et 5.*

1. Montrer que les suites de termes généraux $u_n = \sum_{k=1}^{n}\frac{1}{k!}$ et $v_n = u_n + \frac{1}{n \cdot n!}$ ($n \geqslant 1$) sont adjacentes. Que peut-on en déduire ?
2. Soit $u_n = \sum_{k=1}^{n}\frac{(-1)^{k+1}}{k}$ ($n \geqslant 1$). On pose $v_n = u_{2n}$ et $w_n = u_{2n+1}$. Montrer que $(v_n)$ et $(w_n)$ sont adjacentes. En déduire que $(u_n)$ converge.

> [!success]- Corrigé
> 1. $u_{n+1} - u_n = \frac{1}{(n + 1)!} > 0$ : $(u_n)$ croît. Ensuite, en réduisant au dénominateur $n(n + 1)(n + 1)!$ :
>    $$v_{n+1} - v_n = \frac{1}{(n + 1)!} + \frac{1}{(n + 1)(n + 1)!} - \frac{1}{n \cdot n!} = \frac{n(n + 1) + n - (n + 1)^2}{n(n + 1)(n + 1)!},$$
>    soit $v_{n+1} - v_n = \dfrac{-1}{n(n + 1)(n + 1)!} < 0$.
>    Enfin $v_n - u_n = \frac{1}{n \cdot n!} \to 0$. Les suites sont adjacentes : elles **convergent vers une même limite** $\ell$, avec $u_n \leqslant \ell \leqslant v_n$. (On montrera au chapitre 7 que $\ell = e - 1$.)
> 2. $v_{n+1} - v_n = u_{2n+2} - u_{2n} = \frac{1}{2n + 1} - \frac{1}{2n + 2} > 0$ et $w_{n+1} - w_n = -\frac{1}{2n + 2} + \frac{1}{2n + 3} < 0$. Enfin $w_n - v_n = \frac{1}{2n + 1} \to 0$. Elles sont adjacentes, donc ont une même limite $\ell$. Les suites extraites des termes pairs et impairs tendant vers $\ell$, $(u_n)$ converge vers $\ell$ (qui vaut $\ln 2$).

> [!warning]- À surveiller
> - Au 1, l'encadrement $u_n < \ell < v_n$ (strict ici) est la clé de l'irrationalité de $e$ : exercice 10 de la partie 2.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Suites récurrentes**

### Exercice 11 ★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 5, n° 2 et 4.*

1. Soit $f(x) = 1 + \sqrt x$, $u_0 = 2$ et $u_{n+1} = f(u_n)$. Étudier en détail la suite $(u_n)$.
2. Étudier la suite définie par $u_0 = 4$ et $u_{n+1} = \dfrac{4}{u_n + 2}$.

> [!tip]- Indication
> 2. $f(x) = \frac{4}{x + 2}$ est décroissante : étudie $(u_{2n})$ et $(u_{2n+1})$ avec $f \circ f$.

> [!success]- Corrigé
> 1. **Point fixe.** Pour $x \geqslant 0$, $f(x) = x \iff \sqrt x = x - 1$ ; en posant $t = \sqrt x \geqslant 0$ : $t^2 - t - 1 = 0$, donc $t = \frac{1 + \sqrt5}{2}$ et $x = t^2 = t + 1 = \frac{3 + \sqrt5}{2} =: \ell \approx 2{,}618$.
>    - $f$ est croissante sur $[0, +\infty[$. Par récurrence, $2 \leqslant u_n \leqslant \ell$ : si c'est vrai pour $u_n$, alors $f(2) \leqslant u_{n+1} \leqslant f(\ell) = \ell$, avec $f(2) = 1 + \sqrt2 \geqslant 2$.
>    - $u_1 = 1 + \sqrt2 > u_0$, et comme $f$ est croissante, $u_{n+1} \geqslant u_n$ entraîne $u_{n+2} \geqslant u_{n+1}$ : la suite est **croissante**.
>    - Croissante et majorée, elle converge vers un point fixe de $f$ dans $[2, \ell]$ ($f$ est continue) : **$u_n \to \ell = \frac{3 + \sqrt5}{2}$**.
> 2. Par récurrence $u_n > 0$, et $f(x) = \frac{4}{x + 2}$ est **décroissante** sur $]0, +\infty[$.
>    - Points fixes positifs : $x^2 + 2x - 4 = 0$, d'où $\ell = \sqrt5 - 1 \approx 1{,}236$.
>    - $g = f \circ f$ : $g(x) = \frac{4}{\frac{4}{x + 2} + 2} = \frac{2(x + 2)}{x + 4}$, croissante sur $]0, +\infty[$. Ses points fixes positifs : $2(x + 2) = x(x + 4) \iff x^2 + 2x - 4 = 0$, donc c'est encore $\ell$ seul.
>    - Premiers termes : $u_0 = 4$, $u_1 = \frac23$, $u_2 = \frac32$, $u_3 = \frac87$, $u_4 = \frac{14}{11}$. Comme $u_2 \leqslant u_0$ et $g$ croissante, $(u_{2n})$ est décroissante ; comme $u_0 \geqslant \ell$, on a $u_{2n} \geqslant g(\ell) = \ell$. De même $(u_{2n+1})$ est croissante ($u_3 \geqslant u_1$) et majorée par $\ell$ ($u_1 \leqslant \ell$).
>    - Les deux suites convergent vers un point fixe positif de $g$, donc vers $\ell$ : **$u_n \to \sqrt5 - 1$**.

> [!warning]- À surveiller
> - Quand $f$ est décroissante, la suite « tourne » autour de la limite : termes pairs d'un côté, impairs de l'autre. Ne pas chercher à montrer que $(u_n)$ est monotone : elle ne l'est pas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★★
*Exo7 Analyse, chapitre 2, mini-exercices du § 5, n° 1 et 3.*

1. Soit $f(x) = \frac19x^3 + 1$, $u_0 = 0$ et $u_{n+1} = f(u_n)$.
   1. Montrer que $u_n \geqslant 0$ pour tout $n$, et que $(u_n)$ est croissante.
   2. Étudier la fonction $g(x) = f(x) - x$ et montrer que $f$ admet deux points fixes $0 < \ell < \ell'$ sur $\mathbb{R}_+$.
   3. Montrer que $f([0, \ell]) \subset [0, \ell]$, et en déduire que $(u_n)$ converge vers $\ell$.
2. Soit $(u_n)$ définie par $u_0 \in [0, 1]$ et $u_{n+1} = u_n - u_n^2$. Étudier en détail la suite $(u_n)$.

> [!tip]- Indication
> 1.2. $g'(x) = \frac{x^2}{3} - 1$ s'annule en $\sqrt3$ ; calcule $g(0)$, $g(1)$ et $g(\sqrt3)$, puis utilise le théorème des valeurs intermédiaires (terminale).

> [!success]- Corrigé
> 1. 
>    1. $f(x) \geqslant 1 > 0$ pour $x \geqslant 0$, donc par récurrence $u_n \geqslant 0$. $f$ est croissante sur $\mathbb{R}_+$ ($f'(x) = \frac{x^2}{3} \geqslant 0$) et $u_1 = 1 \geqslant u_0$ : la suite est croissante.
>    2. $g(x) = \frac{x^3}{9} - x + 1$ et $g'(x) = \frac{x^2}{3} - 1$ : $g$ décroît strictement sur $[0, \sqrt3]$ et croît strictement sur $[\sqrt3, +\infty[$. Or $g(0) = 1 > 0$, $g(1) = \frac19 > 0$, $g(\sqrt3) = 1 - \frac{2\sqrt3}{3} < 0$ et $g(x) \to +\infty$. Par le théorème des valeurs intermédiaires et la stricte monotonie, $g$ s'annule exactement une fois sur $]1, \sqrt3[$ (en $\ell \approx 1{,}185$) et une fois sur $]\sqrt3, +\infty[$ (en $\ell'$), et nulle part ailleurs sur $\mathbb{R}_+$.
>    3. $f$ est croissante, donc $f([0, \ell]) = [f(0), f(\ell)] = [1, \ell] \subset [0, \ell]$ (car $\ell > 1$). Par récurrence, $u_n \in [0, \ell]$. Croissante et majorée, $(u_n)$ converge vers un point fixe de $f$ dans $[0, \ell]$ : c'est $\ell$.
> 2. $f(x) = x - x^2 = x(1 - x)$ envoie $[0, 1]$ dans $\big[0, \frac14\big] \subset [0, 1]$ : par récurrence, $u_n \in [0, 1]$. Puis $u_{n+1} - u_n = -u_n^2 \leqslant 0$ : la suite est décroissante et minorée par $0$, donc converge vers $\ell$ avec $\ell = \ell - \ell^2$, soit **$\ell = 0$**.

> [!warning]- À surveiller
> - Au 1, la suite **ne peut pas** dépasser $\ell$ (intervalle stable) : c'est pourquoi elle converge vers le **plus petit** point fixe, pas vers $\ell'$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Suites » (fic00010) en entier. Les exercices 6, 7, 12 et 14 utilisent une intégrale, le théorème des valeurs intermédiaires ou la continuité, avec les outils de terminale ; ces notions seront reprises aux chapitres 3 et 6.*

**§ A — Convergence**

### Exercice 13 ★
*Exo7, fiche « Suites », exercices 1 et 2.*

1. Montrer que toute suite convergente est bornée.
2. Montrer qu'une suite d'entiers qui converge est constante à partir d'un certain rang.

> [!tip]- Indication
> 1. Définition de la limite avec $\varepsilon = 1$. 2. Avec $\varepsilon = \frac12$, deux termes de rang assez grand sont à distance $< 1$.

> [!success]- Corrigé
> 1. Soit $u_n \to \ell$. Avec $\varepsilon = 1$, il existe $N$ tel que $|u_n - \ell| < 1$, donc $|u_n| < |\ell| + 1$, pour $n \geqslant N$. Alors $M = \max\big(|u_0|, \ldots, |u_{N-1}|, |\ell| + 1\big)$ vérifie $|u_n| \leqslant M$ pour tout $n$.
> 2. Soit $(u_n)$ une suite d'entiers qui tend vers $\ell$. Avec $\varepsilon = \frac12$, il existe $N$ tel que $|u_n - \ell| < \frac12$ pour $n \geqslant N$. Pour $n \geqslant N$ : $|u_n - u_N| \leqslant |u_n - \ell| + |\ell - u_N| < 1$. Or $u_n - u_N$ est un entier de valeur absolue $< 1$ : il est nul. Donc $u_n = u_N$ pour tout $n \geqslant N$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★
*Exo7, fiche « Suites », exercices 3 et 4.*

1. Montrer que la suite définie par $u_n = (-1)^n + \frac1n$ n'est pas convergente.
2. Soit $(u_n)$ une suite de $\mathbb{R}$. Que pensez-vous des propositions suivantes ?
   1. Si $(u_n)$ converge vers un réel $\ell$, alors $(u_{2n})$ et $(u_{2n+1})$ convergent vers $\ell$.
   2. Si $(u_{2n})$ et $(u_{2n+1})$ sont convergentes, il en est de même de $(u_n)$.
   3. Si $(u_{2n})$ et $(u_{2n+1})$ sont convergentes, de même limite $\ell$, il en est de même de $(u_n)$.

> [!success]- Corrigé
> 1. $u_{2n} = 1 + \frac{1}{2n} \to 1$ et $u_{2n+1} = -1 + \frac{1}{2n + 1} \to -1$ : deux suites extraites de limites différentes, donc $(u_n)$ diverge.
> 2. 
>    1. **Vrai** : ce sont des suites extraites. Si $|u_n - \ell| < \varepsilon$ pour $n \geqslant N$, c'est vrai en particulier pour $2n \geqslant N$ et $2n + 1 \geqslant N$.
>    2. **Faux** : $u_n = (-1)^n$ (termes pairs constants égaux à $1$, impairs à $-1$).
>    3. **Vrai** : soit $\varepsilon > 0$, $N_1$ tel que $|u_{2n} - \ell| < \varepsilon$ pour $n \geqslant N_1$ et $N_2$ tel que $|u_{2n+1} - \ell| < \varepsilon$ pour $n \geqslant N_2$. Pour $m \geqslant \max(2N_1, 2N_2 + 1)$, que $m$ soit pair ou impair, $|u_m - \ell| < \varepsilon$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★
*Exo7, fiche « Suites », exercice 5.*

Soit $q$ un entier au moins égal à $2$. Pour tout $n \in \mathbb{N}$, on pose $u_n = \cos\frac{2n\pi}{q}$.
1. Montrer que $u_{n+q} = u_n$ pour tout $n \in \mathbb{N}$.
2. Calculer $u_{nq}$ et $u_{nq+1}$. En déduire que la suite $(u_n)$ n'a pas de limite.

> [!success]- Corrigé
> 1. $u_{n+q} = \cos\big(\frac{2n\pi}{q} + 2\pi\big) = u_n$.
> 2. $u_{nq} = \cos(2n\pi) = 1$ et $u_{nq+1} = \cos\big(2n\pi + \frac{2\pi}{q}\big) = \cos\frac{2\pi}{q}$. Comme $q \geqslant 2$, $\frac{2\pi}{q} \in\, ]0, \pi]$, donc $\cos\frac{2\pi}{q} < 1$. Les suites extraites $(u_{nq})$ et $(u_{nq+1})$ sont constantes, de valeurs différentes : $(u_n)$ n'a pas de limite.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Suites », exercice 6.*

Soit $H_n = 1 + \frac12 + \cdots + \frac1n$.
1. En utilisant une intégrale, montrer que pour tout $n > 0$ : $\frac{1}{n + 1} \leqslant \ln(n + 1) - \ln(n) \leqslant \frac1n$.
2. En déduire que $\ln(n + 1) \leqslant H_n \leqslant \ln(n) + 1$.
3. Déterminer la limite de $H_n$.
4. Montrer que $u_n = H_n - \ln(n)$ est décroissante et positive.
5. Conclusion ?

> [!tip]- Indication
> 1. $\ln(n + 1) - \ln(n) = \int_n^{n+1}\frac{dt}{t}$ : encadre $\frac1t$ sur $[n, n + 1]$. 2. Somme les inégalités du 1.

> [!success]- Corrigé
> 1. Pour $t \in [n, n + 1]$, $\frac{1}{n + 1} \leqslant \frac1t \leqslant \frac1n$. En intégrant sur cet intervalle de longueur $1$ : $\frac{1}{n + 1} \leqslant \int_n^{n+1}\frac{dt}{t} = \ln(n + 1) - \ln(n) \leqslant \frac1n$.
> 2. En sommant l'inégalité de droite pour $k = 1, \ldots, n$ (somme télescopique) : $\ln(n + 1) - \ln 1 \leqslant \sum_{k=1}^{n}\frac1k = H_n$. En sommant celle de gauche pour $k = 1, \ldots, n - 1$ : $H_n - 1 = \sum_{k=2}^{n}\frac1k \leqslant \ln(n)$.
> 3. $H_n \geqslant \ln(n + 1) \to +\infty$ : $H_n \to +\infty$.
> 4. $u_{n+1} - u_n = \frac{1}{n + 1} - \big(\ln(n + 1) - \ln(n)\big) \leqslant 0$ par le 1. Et $u_n \geqslant \ln(n + 1) - \ln(n) > 0$ par le 2.
> 5. $(u_n)$ est décroissante et minorée par $0$ : elle converge. Sa limite est la **constante d'Euler** $\gamma \approx 0{,}577$. Ainsi $H_n = \ln(n) + \gamma + \varepsilon_n$ avec $\varepsilon_n \to 0$ : la série harmonique diverge « comme $\ln n$ ».

> [!warning]- À surveiller
> - Le 1 se fait aussi sans intégrale, avec l'inégalité $\ln(1 + x) \leqslant x$ (étude de fonction) appliquée à $x = \frac1n$, puis à $x = -\frac{1}{n + 1}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Suites », exercice 7.*

On considère la fonction $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = \frac{x^3}{9} + \frac{2x}{3} + \frac19$, et on définit la suite $(x_n)_{n \geqslant 0}$ par $x_0 = 0$ et $x_{n+1} = f(x_n)$.
1. Montrer que l'équation $x^3 - 3x + 1 = 0$ possède une solution unique $\alpha \in\, ]0, \frac12[$.
2. Montrer que l'équation $f(x) = x$ est équivalente à l'équation $x^3 - 3x + 1 = 0$, et en déduire que $\alpha$ est l'unique solution de l'équation $f(x) = x$ dans l'intervalle $[0, \frac12]$.
3. Montrer que la fonction $f$ est croissante sur $\mathbb{R}^+$ et que $f(\mathbb{R}^+) \subset \mathbb{R}^+$. En déduire que la suite $(x_n)$ est croissante.
4. Montrer que $f\big(\frac12\big) < \frac12$ et en déduire que $0 \leqslant x_n < \frac12$ pour tout $n \geqslant 0$.
5. Montrer que la suite $(x_n)_{n \geqslant 0}$ converge vers $\alpha$.

> [!success]- Corrigé
> 1. Soit $h(x) = x^3 - 3x + 1$ ; $h'(x) = 3(x^2 - 1) < 0$ sur $[0, \frac12]$, donc $h$ y est strictement décroissante. Comme $h(0) = 1 > 0$ et $h\big(\frac12\big) = -\frac38 < 0$, le théorème des valeurs intermédiaires et la stricte monotonie donnent une unique solution $\alpha \in\, ]0, \frac12[$ ($\alpha \approx 0{,}347$).
> 2. $f(x) = x \iff x^3 + 6x + 1 = 9x \iff x^3 - 3x + 1 = 0$ (on a multiplié par $9$). Sur $[0, \frac12]$, la seule solution est donc $\alpha$ ($0$ et $\frac12$ ne sont pas solutions).
> 3. $f'(x) = \frac{x^2}{3} + \frac23 > 0$ : $f$ est croissante. Pour $x \geqslant 0$, $f(x) \geqslant f(0) = \frac19 > 0$. Par récurrence $x_n \geqslant 0$ ; et $x_1 = \frac19 \geqslant x_0$, donc $(x_n)$ est croissante ($f$ croissante).
> 4. $f\big(\frac12\big) = \frac{1}{72} + \frac13 + \frac19 = \frac{33}{72} = \frac{11}{24} < \frac12$. Par récurrence : si $0 \leqslant x_n < \frac12$, alors $0 \leqslant x_{n+1} = f(x_n) < f\big(\frac12\big) < \frac12$ ($f$ strictement croissante).
> 5. Croissante et majorée, la suite converge vers $\ell \in [0, \frac12]$ ; $f$ étant continue, $f(\ell) = \ell$, donc $\ell = \alpha$ par le 2.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Limites**

### Exercice 18 ★
*Exo7, fiche « Suites », exercice 8.*

Posons $u_2 = 1 - \frac{1}{2^2}$ et, pour tout entier $n \geqslant 3$, $u_n = \big(1 - \frac{1}{2^2}\big)\big(1 - \frac{1}{3^2}\big)\cdots\big(1 - \frac{1}{n^2}\big)$. Calculer $u_n$. En déduire que $\lim u_n = \frac12$.

> [!tip]- Indication
> $1 - \frac{1}{k^2} = \frac{k - 1}{k} \times \frac{k + 1}{k}$ : produit télescopique.

> [!success]- Corrigé
> $1 - \frac{1}{k^2} = \frac{(k - 1)(k + 1)}{k^2}$, donc
> $$u_n = \prod_{k=2}^{n}\frac{k - 1}{k} \times \prod_{k=2}^{n}\frac{k + 1}{k} = \frac1n \times \frac{n + 1}{2} = \frac{n + 1}{2n} \longrightarrow \frac12.$$
> Contrôle : pour $n = 2$, la formule donne $\frac34$, qui est bien $1 - \frac14 = u_2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★
*Exo7, fiche « Suites », exercice 9.*

Déterminer les limites des suites ci-dessous ; pour chacune, préciser en quelques mots la méthode employée.
1. $1 \,;\, -\frac12 \,;\, \frac13 \,;\, \ldots \,;\, \frac{(-1)^{n-1}}{n} \,;\, \ldots$
2. $\frac21 \,;\, \frac43 \,;\, \frac65 \,;\, \ldots \,;\, \frac{2n}{2n - 1} \,;\, \ldots$
3. $0{,}23 \,;\, 0{,}233 \,;\, \ldots \,;\, 0{,}233\ldots3 \,;\, \ldots$
4. $\frac{1}{n^2} + \frac{2}{n^2} + \cdots + \frac{n - 1}{n^2}$
5. $\frac{(n + 1)(n + 2)(n + 3)}{n^3}$
6. $\frac{1 + 3 + 5 + \cdots + (2n - 1)}{n + 1} - \frac{2n + 1}{2}$
7. $\frac{n + (-1)^n}{n - (-1)^n}$
8. $\frac{2^{n+1} + 3^{n+1}}{2^n + 3^n}$
9. $\frac12 + \frac14 + \frac18 + \cdots + \frac{1}{2^n}$, puis $\sqrt2 \,;\, \sqrt{2\sqrt2} \,;\, \sqrt{2\sqrt{2\sqrt2}} \,;\, \ldots$
10. $1 - \frac13 + \frac19 - \frac{1}{27} + \cdots + \frac{(-1)^n}{3^n}$
11. $\sqrt{n + 1} - \sqrt n$
12. $\frac{n\sin(n!)}{n^2 + 1}$
13. Démontrer la formule $1 + 2^2 + 3^2 + \cdots + n^2 = \frac16n(n + 1)(2n + 1)$ ; en déduire $\lim \frac{1 + 2^2 + \cdots + n^2}{n^3}$.

> [!success]- Corrigé
> 1. $0$ : valeur absolue $\frac1n \to 0$.
> 2. $1$ : $\frac{2n}{2n - 1} = \frac{1}{1 - \frac{1}{2n}}$.
> 3. $\frac{7}{30}$ : le terme vaut $0{,}2 + 3(10^{-2} + \cdots + 10^{-n})$, somme géométrique qui tend vers $0{,}2 + \frac{3 \times 10^{-2}}{1 - 10^{-1}} = \frac15 + \frac{1}{30}$.
> 4. $\frac12$ : la somme vaut $\frac{(n - 1)n}{2n^2}$.
> 5. $1$ : $\big(1 + \frac1n\big)\big(1 + \frac2n\big)\big(1 + \frac3n\big)$.
> 6. $-\frac32$ : $1 + 3 + \cdots + (2n - 1) = n^2$, et $\frac{n^2}{n + 1} - \frac{2n + 1}{2} = \frac{2n^2 - (2n + 1)(n + 1)}{2(n + 1)} = -\frac{3n + 1}{2n + 2}$.
> 7. $1$ : on divise par $n$ ; $\frac{(-1)^n}{n} \to 0$.
> 8. $3$ : on divise par $3^n$, $\dfrac{2(\frac23)^n + 3}{(\frac23)^n + 1}$, et $(\frac23)^n \to 0$.
> 9. $1$ pour la première (elle vaut $1 - 2^{-n}$). Pour la seconde, le $n$-ième terme est $a_n = 2^{e_n}$ avec $e_1 = \frac12$ et $e_{n+1} = \frac{1 + e_n}{2}$ (car $a_{n+1} = \sqrt{2a_n}$) ; on vérifie $e_n = 1 - 2^{-n}$, d'où $a_n \to 2$.
> 10. $\frac34$ : somme géométrique de raison $-\frac13$, qui vaut $\frac{1 - (-\frac13)^{n+1}}{1 + \frac13}$.
> 11. $0$ : quantité conjuguée (mini-exercice du § 2).
> 12. $0$ : $\big|\frac{n\sin(n!)}{n^2 + 1}\big| \leqslant \frac{n}{n^2} = \frac1n$.
> 13. Récurrence : la formule est vraie pour $n = 1$, et $\frac16n(n + 1)(2n + 1) + (n + 1)^2 = \frac{n + 1}{6}(2n^2 + 7n + 6) = \frac16(n + 1)(n + 2)(2n + 3)$. Donc le quotient vaut $\frac{(n + 1)(2n + 1)}{6n^2} \to \frac13$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★
*Exo7, fiche « Suites », exercice 10.*

On considère les deux suites $u_n = 1 + \frac{1}{2!} + \frac{1}{3!} + \cdots + \frac{1}{n!}$ et $v_n = u_n + \frac{1}{n!}$ ($n \geqslant 1$). Montrer que $(u_n)$ et $(v_n)$ convergent vers une même limite, et que cette limite est un élément de $\mathbb{R} \setminus \mathbb{Q}$.

> [!tip]- Indication
> Montre que les suites sont adjacentes et que $u_n < \ell < v_n$ pour $n \geqslant 2$. Si $\ell = \frac pq$, multiplie cet encadrement (avec $n = q$) par $q!$.

> [!success]- Corrigé
> - $u_{n+1} - u_n = \frac{1}{(n + 1)!} > 0$ et $v_{n+1} - v_n = \frac{2}{(n + 1)!} - \frac{1}{n!} = \frac{1 - n}{(n + 1)!}$, qui est $< 0$ pour $n \geqslant 2$. Enfin $v_n - u_n = \frac{1}{n!} \to 0$. Les suites sont adjacentes (à partir du rang 2) : elles ont une même limite $\ell$, et comme elles sont **strictement** monotones, $u_n < \ell < v_n$ pour $n \geqslant 2$.
> - Par l'absurde, $\ell = \frac pq$ avec $p, q \in \mathbb{N}^*$ ; quitte à écrire $\frac pq = \frac{2p}{2q}$, on peut supposer $q \geqslant 2$. Alors $u_q < \frac pq < u_q + \frac{1}{q!}$, et en multipliant par $q!$ :
>    $$q!\,u_q < (q - 1)!\,p < q!\,u_q + 1.$$
>    Or $q!\,u_q = \sum_{k=1}^{q}\frac{q!}{k!}$ est un entier, et $(q - 1)!\,p$ aussi. Un entier strictement compris entre deux entiers consécutifs : contradiction. Donc $\ell \notin \mathbb{Q}$.

> [!warning]- À surveiller
> - C'est la preuve classique de l'**irrationalité de $e$** ($\ell = e - 1$). Elle tombe régulièrement : annale 2013 (épreuve 1, A.4) et annale 2018 (épreuve 1, A.II), avec $v_n = u_n + \frac{1}{n \cdot n!}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★
*Exo7, fiche « Suites », exercice 11 : méthode de Héron.*

Soit $a > 0$. On définit la suite $(u_n)_{n \geqslant 0}$ par $u_0 > 0$ et $u_{n+1} = \frac12\big(u_n + \frac{a}{u_n}\big)$. On se propose de montrer que $(u_n)$ tend vers $\sqrt a$.
1. Montrer que $u_{n+1}^2 - a = \dfrac{(u_n^2 - a)^2}{4u_n^2}$.
2. Montrer que si $n \geqslant 1$, alors $u_n \geqslant \sqrt a$, puis que la suite $(u_n)_{n \geqslant 1}$ est décroissante.
3. En déduire que la suite $(u_n)$ converge vers $\sqrt a$.
4. En utilisant la relation $u_{n+1}^2 - a = (u_{n+1} - \sqrt a)(u_{n+1} + \sqrt a)$, donner une majoration de $u_{n+1} - \sqrt a$ en fonction de $u_n - \sqrt a$.
5. Si $u_1 - \sqrt a \leqslant k$, montrer que pour $n \geqslant 1$ : $u_n - \sqrt a \leqslant 2\sqrt a\Big(\dfrac{k}{2\sqrt a}\Big)^{2^{n-1}}$.
6. Application : calculer $\sqrt{10}$ avec une précision de 8 chiffres après la virgule, en prenant $u_0 = 3$.

> [!success]- Corrigé
> 1. Par récurrence $u_n > 0$. Puis $u_{n+1}^2 - a = \frac14\big(u_n^2 + 2a + \frac{a^2}{u_n^2}\big) - a = \frac14\big(u_n - \frac{a}{u_n}\big)^2 = \frac{(u_n^2 - a)^2}{4u_n^2}$.
> 2. Par le 1, $u_{n+1}^2 \geqslant a$ pour tout $n \geqslant 0$, donc $u_n \geqslant \sqrt a$ pour $n \geqslant 1$. Alors $u_{n+1} - u_n = \frac{a - u_n^2}{2u_n} \leqslant 0$ : $(u_n)_{n \geqslant 1}$ décroît.
> 3. Décroissante et minorée par $\sqrt a$, elle converge vers $\ell \geqslant \sqrt a > 0$, et en passant à la limite, $\ell = \frac12\big(\ell + \frac a\ell\big)$, soit $\ell^2 = a$ : $\ell = \sqrt a$.
> 4. Pour $n \geqslant 1$ :
>    $$u_{n+1} - \sqrt a = \frac{(u_n - \sqrt a)^2(u_n + \sqrt a)^2}{4u_n^2\,(u_{n+1} + \sqrt a)} \leqslant \frac{(u_n - \sqrt a)^2}{2\sqrt a},$$
>    car $u_n + \sqrt a \leqslant 2u_n$ (puisque $\sqrt a \leqslant u_n$) et $u_{n+1} + \sqrt a \geqslant 2\sqrt a$.
> 5. Récurrence sur $n \geqslant 1$. Pour $n = 1$, le membre de droite vaut $k$. Si c'est vrai au rang $n$, le 4 donne
>    $$u_{n+1} - \sqrt a \leqslant \frac{1}{2\sqrt a} \times 4a\Big(\frac{k}{2\sqrt a}\Big)^{2^n} = 2\sqrt a\Big(\frac{k}{2\sqrt a}\Big)^{2^n}.$$
> 6. $u_1 = \frac12\big(3 + \frac{10}{3}\big) = \frac{19}{6}$. Comme $3{,}16^2 < 10$, on a $u_1 - \sqrt{10} < \frac{19}{6} - 3{,}16 < \frac{1}{100} =: k$. Avec $2\sqrt{10} > 6$, $\frac{k}{2\sqrt{10}} < \frac{1}{600}$, et avec $2\sqrt{10} < 7$ :
>    $$u_3 - \sqrt{10} \leqslant 7 \times \Big(\frac{1}{600}\Big)^4 < 10^{-10}.$$
>    Or $u_2 = \frac{721}{228}$ et $u_3 = \frac{1039681}{328776} \approx 3{,}1622776602$ : donc $\sqrt{10} = 3{,}16227766\ldots$ (8 décimales exactes).

> [!warning]- À surveiller
> - Le 5 traduit une convergence **quadratique** : le nombre de décimales exactes double à peu près à chaque étape. Voir l'annale 2014 de la partie 3.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★★
*Exo7, fiche « Suites », exercice 12.*

Soient $a < b$ deux réels et $f : [a, b] \to [a, b]$ une fonction continue. On considère la suite définie par $u_0 \in [a, b]$ et $u_{n+1} = f(u_n)$.
1. On suppose $f$ croissante. Montrer que $(u_n)$ est monotone et en déduire sa convergence vers une solution de l'équation $f(x) = x$.
2. *Application.* Calculer la limite de la suite définie par $u_0 = 4$ et $u_{n+1} = \dfrac{4u_n + 5}{u_n + 3}$.
3. On suppose maintenant $f$ décroissante. Montrer que les suites $(u_{2n})$ et $(u_{2n+1})$ sont monotones et convergentes.
4. *Application.* Soit $u_0 = \frac12$ et $u_{n+1} = (1 - u_n)^2$. Calculer les limites des suites $(u_{2n})$ et $(u_{2n+1})$.

> [!tip]- Indication
> 2. Trouve un intervalle stable, par exemple $[0, 4]$. 4. Les points fixes de $f \circ f$ dans $[0, 1]$ s'obtiennent en factorisant par $(x - 1)$.

> [!success]- Corrigé
> 1. Si $u_1 \geqslant u_0$, alors par récurrence $u_{n+1} \geqslant u_n$ (appliquer $f$ croissante à $u_n \geqslant u_{n-1}$) : la suite est croissante. Si $u_1 \leqslant u_0$, elle est décroissante. Elle est bornée (à valeurs dans $[a, b]$), donc converge vers $\ell \in [a, b]$, et $f(\ell) = \ell$ par continuité.
> 2. $f(x) = \frac{4x + 5}{x + 3} = 4 - \frac{7}{x + 3}$ est croissante sur $[0, 4]$, et $f([0, 4]) = \big[\frac53, 3\big] \subset [0, 4]$. Comme $u_1 = 3 < u_0$, la suite décroît et converge vers un point fixe dans $[0, 4]$ : $x^2 + 3x = 4x + 5 \iff x^2 - x - 5 = 0$, d'où la limite $\dfrac{1 + \sqrt{21}}{2} \approx 2{,}79$.
> 3. $g = f \circ f$ est croissante et continue de $[a, b]$ dans $[a, b]$, et $u_{2n+2} = g(u_{2n})$, $u_{2n+3} = g(u_{2n+1})$. Par le 1 appliqué à $g$, $(u_{2n})$ et $(u_{2n+1})$ sont monotones et convergent (vers des points fixes de $g$).
> 4. $f(x) = (1 - x)^2$ est décroissante de $[0, 1]$ dans $[0, 1]$, et $g(x) = \big(1 - (1 - x)^2\big)^2 = x^2(2 - x)^2$.
>    - Points fixes de $g$ : $x = 0$, ou $x(2 - x)^2 = 1$, c'est-à-dire $x^3 - 4x^2 + 4x - 1 = (x - 1)(x^2 - 3x + 1) = 0$. Dans $[0, 1]$ : $0$, $\frac{3 - \sqrt5}{2} \approx 0{,}382$ et $1$.
>    - $u_0 = \frac12$, $u_1 = \frac14$, $u_2 = \frac{9}{16}$, $u_3 = \frac{49}{256} \approx 0{,}19$. Comme $u_2 \geqslant u_0$, $(u_{2n})$ croît ; ses termes sont $\geqslant \frac12$, donc sa limite est un point fixe de $g$ dans $[\frac12, 1]$ : **$u_{2n} \to 1$**.
>    - Comme $u_3 \leqslant u_1$, $(u_{2n+1})$ décroît ; ses termes sont $\leqslant \frac14$, donc **$u_{2n+1} \to 0$**. La suite $(u_n)$ diverge.

> [!warning]- À surveiller
> - Au 4, $f$ a un point fixe $\frac{3 - \sqrt5}{2}$ dans $[0, 1]$, et pourtant la suite n'y converge pas : avoir un point fixe ne suffit pas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★
*Exo7, fiche « Suites », exercice 13 : moyenne arithmético-géométrique.*

1. Soient $a, b > 0$. Montrer que $\sqrt{ab} \leqslant \frac{a + b}{2}$.
2. Montrer les inégalités suivantes ($b \geqslant a > 0$) : $a \leqslant \frac{a + b}{2} \leqslant b$ et $a \leqslant \sqrt{ab} \leqslant b$.
3. Soient $u_0$ et $v_0$ des réels strictement positifs avec $u_0 < v_0$. On définit $u_{n+1} = \sqrt{u_nv_n}$ et $v_{n+1} = \frac{u_n + v_n}{2}$.
   1. Montrer que $u_n \leqslant v_n$ quel que soit $n \in \mathbb{N}$.
   2. Montrer que $(v_n)$ est une suite décroissante.
   3. Montrer que $(u_n)$ est croissante. En déduire que les suites $(u_n)$ et $(v_n)$ sont convergentes et qu'elles ont la même limite.

> [!success]- Corrigé
> 1. $\frac{a + b}{2} - \sqrt{ab} = \frac12\big(\sqrt a - \sqrt b\big)^2 \geqslant 0$.
> 2. $a = \frac{a + a}{2} \leqslant \frac{a + b}{2} \leqslant \frac{b + b}{2} = b$ et $a = \sqrt{a \cdot a} \leqslant \sqrt{ab} \leqslant \sqrt{b \cdot b} = b$.
> 3. Par récurrence, $u_n, v_n > 0$.
>    1. $u_0 < v_0$, et pour $n \geqslant 0$, $u_{n+1} = \sqrt{u_nv_n} \leqslant \frac{u_n + v_n}{2} = v_{n+1}$ par le 1.
>    2. $v_{n+1} = \frac{u_n + v_n}{2} \leqslant v_n$ par le 2, puisque $u_n \leqslant v_n$.
>    3. $u_{n+1} = \sqrt{u_nv_n} \geqslant u_n$ par le 2. Donc $(u_n)$ croît et est majorée par $v_0$ ($u_n \leqslant v_n \leqslant v_0$), et $(v_n)$ décroît et est minorée par $u_0$ : elles convergent, vers $\ell$ et $\ell'$. En passant à la limite dans $v_{n+1} = \frac{u_n + v_n}{2}$ : $\ell' = \frac{\ell + \ell'}{2}$, donc $\ell = \ell'$.

> [!warning]- À surveiller
> - On n'a pas montré directement que $v_n - u_n \to 0$ : on l'obtient **après coup**, par la relation de récurrence. C'est la limite commune, appelée moyenne arithmético-géométrique de $u_0$ et $v_0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★
*Exo7, fiche « Suites », exercice 14.*

Soit $n \geqslant 1$.
1. Montrer que l'équation $\sum_{k=1}^{n} x^k = 1$ admet une unique solution, notée $a_n$, dans $[0, 1]$.
2. Montrer que $(a_n)_{n \in \mathbb{N}^*}$ est décroissante minorée par $\frac12$.
3. Montrer que $(a_n)$ converge vers $\frac12$.

> [!tip]- Indication
> 2. Calcule $P_{n+1}(a_n)$, où $P_n(x) = \sum_{k=1}^{n}x^k - 1$. 3. Somme géométrique : $a_n = \frac{1 + a_n^{n+1}}{2}$.

> [!success]- Corrigé
> 1. $P_n(x) = \sum_{k=1}^{n}x^k - 1$ est continue et strictement croissante sur $[0, 1]$, avec $P_n(0) = -1 < 0$ et $P_n(1) = n - 1 \geqslant 0$ : par le théorème des valeurs intermédiaires, une unique racine $a_n \in\, ]0, 1]$ (et $a_1 = 1$).
> 2. $P_{n+1}(a_n) = P_n(a_n) + a_n^{n+1} = a_n^{n+1} > 0 = P_{n+1}(a_{n+1})$ ; comme $P_{n+1}$ est strictement croissante, $a_{n+1} < a_n$. Et $P_n\big(\frac12\big) = \big(1 - \frac{1}{2^n}\big) - 1 < 0$, donc $a_n > \frac12$.
> 3. $(a_n)$ converge (décroissante, minorée). Pour $n \geqslant 2$, $a_n \neq 1$ et la somme géométrique donne $\frac{a_n(1 - a_n^n)}{1 - a_n} = 1$, soit $a_n = \frac{1 + a_n^{n+1}}{2}$. Or $0 < a_n \leqslant a_2 = \frac{\sqrt5 - 1}{2} < 1$, donc $0 < a_n^{n+1} \leqslant a_2^{n+1} \to 0$. Ainsi $a_n \to \frac12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Trois extraits d'annales antérieures à 2022 : le théorème des suites adjacentes (2018), la méthode de Héron vue comme méthode de Newton (2014), et la suite des fractions continues du nombre d'or (2020). L'irrationalité de $e$ (2013, A.4 ; 2018, A.II) est l'exercice 10 de la partie 2.*

**CAPES 2018, épreuve 1, partie A : suites adjacentes (question I).** Sujet complet : [[20 - Annales PDF/2018 - Épreuve 1.pdf|2018, épreuve 1]], page 1. Deux suites réelles $(a_n)$ et $(b_n)$ sont dites **adjacentes** si l'une est croissante, l'autre décroissante, et si $a_n - b_n \to 0$. La suite de la partie A (question II) démontre l'irrationalité de $e$, comme l'exercice 10 de la partie 2 ; ses questions II.2-3 utilisent des intégrales.

### Exercice 25 ★★ (annale 2018, question A.I)
On suppose que $(a_n)$ est croissante, que $(b_n)$ est décroissante et que $a_n - b_n \to 0$.
1. Montrer que la suite $(a_n - b_n)$ est monotone, et en déduire que $a_n \leqslant b_n$ pour tout $n$.
2. Justifier que $(a_n)$ et $(b_n)$ convergent vers une même limite $\ell$ vérifiant $a_n \leqslant \ell \leqslant b_n$ pour tout $n$.
3. On suppose de plus $(a_n)$ et $(b_n)$ strictement monotones. Montrer que $a_n < \ell < b_n$ pour tout $n$.

> [!success]- Corrigé
> 1. $(a_{n+1} - b_{n+1}) - (a_n - b_n) = (a_{n+1} - a_n) + (b_n - b_{n+1}) \geqslant 0$ : la suite $(a_n - b_n)$ est **croissante**. Si l'on avait $a_N - b_N > 0$ pour un $N$, alors $a_n - b_n \geqslant a_N - b_N$ pour $n \geqslant N$, et par passage à la limite $0 \geqslant a_N - b_N > 0$ : absurde. Donc $a_n \leqslant b_n$ pour tout $n$.
> 2. $(a_n)$ est croissante et majorée par $b_0$ (car $a_n \leqslant b_n \leqslant b_0$) : elle converge vers $\ell$. De même $(b_n)$ est décroissante et minorée par $a_0$ : elle converge vers $\ell'$. Et $\ell - \ell' = \lim(a_n - b_n) = 0$. Enfin, $a_n \leqslant a_p$ pour $p \geqslant n$ donne, en faisant tendre $p$ vers $+\infty$, $a_n \leqslant \ell$ ; de même $\ell \leqslant b_n$.
> 3. Par le 2 au rang $n + 1$ : $a_n < a_{n+1} \leqslant \ell \leqslant b_{n+1} < b_n$.

> [!warning]- À surveiller
> - Au 2, « une suite croissante est inférieure à sa limite » se justifie par **passage à la limite** dans $a_n \leqslant a_p$ ($p \to +\infty$), pas par une évidence.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 2, problème 1, partie B : étude d'une suite convergeant vers un point fixe (questions 1 et 2).** Sujet complet : [[20 - Annales PDF/2014 normale - Épreuve 2.pdf|2014 normale, épreuve 2]], pages 1-2. Soit $\alpha > 0$, $f(x) = x^2 - \alpha$ sur $\mathbb{R}$, et $g(t) = \frac12\big(t + \frac\alpha t\big)$ sur $\mathbb{R}_+^*$. Une suite converge **à l'ordre 2** vers $\ell$ s'il existe $k > 0$ tel que $|u_{n+1} - \ell| \leqslant k|u_n - \ell|^2$ pour tout $n$.

### Exercice 26 ★★ (annale 2014, épreuve 2, B.1 et B.2)
1. 
   - (1.1) Soit $x_0 > 0$. Justifier : $x_0$ est un point fixe de $g$ si et seulement si $x_0$ est solution de $f(x) = 0$.
   - (1.2) Soit $t > 0$. Déterminer l'équation de la tangente $T_t$ à la courbe de $f$ au point d'abscisse $t$, et montrer que $g(t)$ est l'abscisse du point d'intersection de $T_t$ avec l'axe des abscisses.
   - (1.3) En vue d'une activité en terminale, interpréter graphiquement ce résultat pour construire une suite convergeant vers la solution positive de $x^2 - \alpha = 0$.
2. On considère la suite définie par $u_0 > 0$ et $u_{n+1} = \frac12\big(u_n + \frac{\alpha}{u_n}\big)$.
   - (2.1) Montrer que si $u_0 = \sqrt\alpha$, la suite est stationnaire, et que si $u_0 \neq \sqrt\alpha$, alors pour tout $n \geqslant 1$, $u_n$ existe et $u_n > \sqrt\alpha$.
   - (2.2) En déduire que pour tout $n$, $u_{n+1}$ est l'abscisse du point d'intersection avec l'axe des abscisses de la tangente à la courbe de $f$ au point $\big(u_n, f(u_n)\big)$.
   - (2.3) Montrer que $(u_n)$ est décroissante à partir du deuxième terme et converge vers $\sqrt\alpha$.
   - (2.4) Dans le cas $\alpha = 2$, démontrer que pour tout $n \geqslant 1$, $\big|u_{n+1} - \sqrt2\big| \leqslant \frac{\sqrt2}{4}\big|u_n - \sqrt2\big|^2$. En déduire la vitesse de convergence.

> [!tip]- Indication
> 2.1. Mets $u_{n+1} - \sqrt\alpha$ au même dénominateur : on trouve un carré.

> [!success]- Corrigé
> 1. 
>    1. $g(x_0) = x_0 \iff x_0 + \frac{\alpha}{x_0} = 2x_0 \iff \frac{\alpha}{x_0} = x_0 \iff x_0^2 - \alpha = 0$.
>    2. $f'(t) = 2t$ : $T_t$ a pour équation $y = (t^2 - \alpha) + 2t(x - t)$. Pour $y = 0$ : $x = t - \frac{t^2 - \alpha}{2t} = \frac{t^2 + \alpha}{2t} = g(t)$.
>    3. On part de $u_0 > 0$ sur l'axe des abscisses, on monte au point $\big(u_0, f(u_0)\big)$ de la parabole, on trace la tangente, et on lit $u_1$ à son intersection avec l'axe ; puis on recommence. Les points obtenus se rapprochent de $\sqrt\alpha$ : c'est la **méthode de Newton** appliquée à $f$.
> 2. 
>    1. Si $u_0 = \sqrt\alpha$, alors $u_1 = \frac12\big(\sqrt\alpha + \sqrt\alpha\big) = \sqrt\alpha$, et la suite est constante. Sinon, tant que $u_n > 0$, $u_{n+1}$ existe, est $> 0$, et
>    $$u_{n+1} - \sqrt\alpha = \frac{u_n^2 - 2\sqrt\alpha\,u_n + \alpha}{2u_n} = \frac{(u_n - \sqrt\alpha)^2}{2u_n}.$$
>    Par récurrence, $u_n > 0$ et $u_n \neq \sqrt\alpha$ pour tout $n$, donc $u_{n+1} - \sqrt\alpha > 0$ : $u_n > \sqrt\alpha$ pour $n \geqslant 1$.
>    2. $u_{n+1} = g(u_n)$ : c'est le 1.2 avec $t = u_n$.
>    3. C'est l'exercice 11 de la partie 2 (questions 2 et 3) : pour $n \geqslant 1$, $u_{n+1} - u_n = \frac{\alpha - u_n^2}{2u_n} < 0$, et la limite $\ell \geqslant \sqrt\alpha$ vérifie $\ell^2 = \alpha$.
>    4. Par la formule du 2.1 avec $\alpha = 2$, et comme $u_n > \sqrt2$ pour $n \geqslant 1$ : $\big|u_{n+1} - \sqrt2\big| = \frac{(u_n - \sqrt2)^2}{2u_n} \leqslant \frac{1}{2\sqrt2}(u_n - \sqrt2)^2 = \frac{\sqrt2}{4}(u_n - \sqrt2)^2$. La convergence est **d'ordre 2** (quadratique).

> [!warning]- À surveiller
> - La formule $u_{n+1} - \sqrt\alpha = \frac{(u_n - \sqrt\alpha)^2}{2u_n}$ est plus directe que la question 1 de l'exercice 11 : elle donne à la fois le signe et la vitesse.
> - En épreuve 2, le 1.3 attend une description **pour des élèves**, avec la figure : la tangente remplace la courbe près du point.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2020, épreuve 2, problème 2, partie B : fractions continues (questions IV à VI).** Sujet complet : [[20 - Annales PDF/2020 - Épreuve 2.pdf|2020, épreuve 2]], pages 9-10. On reprend le nombre d'or $\varphi = \frac{1 + \sqrt5}{2}$ du TD 14, qui vérifie $\varphi = 1 + \frac1\varphi$. Soit $f(x) = 1 + \frac1x$ sur $\mathbb{R}_+^*$ et la suite définie par $u_0 = 1$ et $u_{n+1} = f(u_n)$. On laisse de côté le graphique (IV.4) et l'algorithme en Python (VI.7).

### Exercice 27 ★★★ (annale 2020, épreuve 2, B.IV à B.VI)
1. *(IV)* 
   - (1.1) Démontrer que pour tout $n$, $u_n$ est bien défini et strictement positif.
   - (1.2) Donner, sous forme de fractions, les valeurs de $u_1, u_2, u_3, u_4, u_5$.
   - (1.3) Démontrer que pour tout $n$, $u_n$ est un nombre rationnel.
2. *(V)* 
   - (2.1) Si on suppose que la suite $(u_n)$ converge, quelle est la valeur de sa limite ?
   - (2.2) Démontrer que $(u_{2n})$ est croissante et majorée par $\varphi$, et que $(u_{2n+1})$ est décroissante et minorée par $\varphi$.
   - (2.3) Démontrer que la suite $(u_n)$ converge et préciser sa limite.
3. *(VI)* On définit deux suites $(p_n)$ et $(q_n)$ par $p_0 = q_0 = 1$ et, pour tout $n$, $p_{n+1} = p_n + q_n$ et $q_{n+1} = p_n$.
   - (3.1) Démontrer que pour tout $n$, $p_n$ et $q_n$ sont des entiers strictement positifs.
   - (3.2) Démontrer que pour tout $n$, $p_{n+1}q_n - p_nq_{n+1} = (-1)^n$.
   - (3.3) Démontrer que pour tout $n$, $\frac{p_n}{q_n}$ est la fraction irréductible égale à $u_n$.
   - (3.4) Démontrer que $(p_n)_{n \in \mathbb{N}}$ et $(q_n)_{n \in \mathbb{N}^*}$ sont strictement croissantes.
   - (3.5) Démontrer que pour tout $n \geqslant 2$, $q_{n+1} > 2q_{n-1}$.
   - (3.6) Démontrer que pour tout $n \geqslant 1$, $|u_n - \varphi| < |u_{n+1} - u_n| \leqslant 2^{-n}$.

> [!tip]- Indication
> 2.2. $f$ est décroissante : utilise $g = f \circ f$, avec $g(x) = \frac{2x + 1}{x + 1}$. 3.6. $|u_{n+1} - u_n| = \frac{1}{q_nq_{n+1}}$ par le 3.2, puis minore $q_nq_{n+1}$ par récurrence avec le 3.5.

> [!success]- Corrigé
> 1. 
>    1. Récurrence : $u_0 = 1 > 0$, et si $u_n > 0$, alors $u_{n+1} = 1 + \frac{1}{u_n}$ est défini et $> 1 > 0$.
>    2. $u_1 = 2$, $u_2 = \frac32$, $u_3 = \frac53$, $u_4 = \frac85$, $u_5 = \frac{13}{8}$.
>    3. Récurrence : si $u_n \in \mathbb{Q}$, $u_n > 0$, alors $1 + \frac{1}{u_n} \in \mathbb{Q}$.
> 2. 
>    1. Si $u_n \to \ell$, alors $\ell \geqslant 1$ (car $u_n \geqslant 1$), donc $\ell \neq 0$ et $\frac{1}{u_n} \to \frac1\ell$. En passant à la limite : $\ell = 1 + \frac1\ell$, soit $\ell^2 - \ell - 1 = 0$, d'où $\ell = \varphi$ (seule racine positive).
>    2. $g(x) = f\big(f(x)\big) = 1 + \frac{1}{1 + \frac1x} = 1 + \frac{x}{x + 1} = \frac{2x + 1}{x + 1} = 2 - \frac{1}{x + 1}$ est croissante sur $\mathbb{R}_+^*$, avec $g(\varphi) = \varphi$, et $u_{n+2} = g(u_n)$.
>       - $u_2 = \frac32 \geqslant u_0 = 1$ : par récurrence $u_{2n+2} \geqslant u_{2n}$ ($g$ croissante), donc $(u_{2n})$ croît. Et $u_0 \leqslant \varphi$ donne $u_{2n} \leqslant \varphi$ par récurrence ($g(x) \leqslant g(\varphi) = \varphi$).
>       - De même $u_3 = \frac53 \leqslant u_1 = 2$ et $u_1 \geqslant \varphi$ : $(u_{2n+1})$ décroît et reste $\geqslant \varphi$.
>    3. Les deux suites convergent (monotones et bornées). Leurs limites $\lambda \geqslant 1$ vérifient $\lambda = g(\lambda)$, soit $2\lambda + 1 = \lambda^2 + \lambda$, donc $\lambda^2 - \lambda - 1 = 0$ et $\lambda = \varphi$. Les termes pairs et impairs tendant vers $\varphi$, **$u_n \to \varphi$**.
> 3. 
>    1. Récurrence immédiate : $p_{n+1} = p_n + q_n$ et $q_{n+1} = p_n$ sont des entiers strictement positifs si $p_n$ et $q_n$ le sont.
>    2. Notons $D_n = p_{n+1}q_n - p_nq_{n+1}$. Avec $p_{n+1} = p_n + q_n$ et $q_{n+1} = p_n$ : $D_n = q_n^2 + p_nq_n - p_n^2$. Puis
>       $$D_{n+1} = p_{n+1}q_{n+1} + q_{n+1}^2 - p_{n+1}^2 = (p_n + q_n)p_n + p_n^2 - (p_n + q_n)^2 = p_n^2 - p_nq_n - q_n^2 = -D_n.$$
>       Comme $D_0 = 2 \times 1 - 1 \times 1 = 1$, on obtient $D_n = (-1)^n$.
>    3. Récurrence : $\frac{p_0}{q_0} = 1 = u_0$, et si $\frac{p_n}{q_n} = u_n$, alors $\frac{p_{n+1}}{q_{n+1}} = \frac{p_n + q_n}{p_n} = 1 + \frac{q_n}{p_n} = 1 + \frac{1}{u_n} = u_{n+1}$. Irréductible : par le 2, $p_{n+1}q_n - q_{n+1}p_n = \pm 1$, donc tout diviseur commun à $p_n$ et $q_n$ divise $1$ (relation de Bézout).
>    4. $p_{n+1} - p_n = q_n \geqslant 1$. Pour $n \geqslant 1$ : $q_{n+1} - q_n = p_n - p_{n-1} = q_{n-1} \geqslant 1$.
>    5. $q_{n+1} = p_n = p_{n-1} + q_{n-1} = q_n + q_{n-1}$ (car $p_{n-1} = q_n$). Pour $n \geqslant 2$, $q_n > q_{n-1}$ par le 4 (indices $\geqslant 1$), donc $q_{n+1} > 2q_{n-1}$.
>    6. Par le 2.2, $\varphi$ est entre $u_n$ et $u_{n+1}$ pour tout $n$, et $\varphi \neq u_n$ ($u_n$ est rationnel, $\varphi$ ne l'est pas : TD 14). Donc $|u_n - \varphi| < |u_{n+1} - u_n|$.
>       - Par le 3 puis le 2 : $|u_{n+1} - u_n| = \Big|\dfrac{p_{n+1}q_n - p_nq_{n+1}}{q_nq_{n+1}}\Big| = \dfrac{1}{q_nq_{n+1}}$.
>       - Soit $P_n = q_nq_{n+1}$ ($n \geqslant 1$). $P_1 = 1 \times 2 = 2$, et par le 5, $P_{n+1} = q_{n+1}q_{n+2} > 2q_nq_{n+1} = 2P_n$. Donc $P_n \geqslant 2^n$ et $|u_{n+1} - u_n| \leqslant 2^{-n}$.

> [!warning]- À surveiller
> - Les $p_n$ et $q_n$ sont les **nombres de Fibonacci** ($1, 1, 2, 3, 5, 8, \ldots$) : $u_n = \frac{F_{n+2}}{F_{n+1}}$. La relation du 3.2 est l'identité de Cassini.
> - Au 3.6, l'inégalité stricte vient de l'**irrationalité de $\varphi$** : un bon exemple de lien entre les chapitres.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
