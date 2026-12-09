---
tags: [capes, td]
chapitre: "Exo7, cours Séries numériques"
---

# TD 23 — Séries numériques

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/09 - Nombres réels et suites réelles|Thème 9 — Nombres réels et suites réelles]] · même thème : TD 14, TD 15.

**Cours** : [[15 - Notes de cours/09 - Nombres réels et suites réelles/06 - Séries numériques|Séries numériques]] · cours Exo7 « Séries numériques » (dossier 30 - Cours gratuits, n° 12).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Définitions** : la série $\sum u_k$ **converge** si la suite des sommes partielles $S_n = \sum_{k=0}^n u_k$ a une limite finie $S$ ; on note alors $S = \sum_{k=0}^{+\infty} u_k$, et le **reste** $R_n = S - S_n = \sum_{k=n+1}^{+\infty} u_k$ tend vers $0$.
> - Si $\sum u_k$ converge, alors $u_k \to 0$. Si $u_k \not\to 0$, la série **diverge grossièrement**. La réciproque est fausse : $\sum \frac1k$ diverge.
> - **Série géométrique** : $\sum q^k$ converge si et seulement si $|q| < 1$, et alors $\sum_{k=0}^{+\infty} q^k = \frac{1}{1 - q}$.
> - **Télescopage** : $\sum (a_k - a_{k+1})$ converge si et seulement si $(a_k)$ converge, et $\sum_{k=0}^{+\infty}(a_k - a_{k+1}) = a_0 - \lim a_k$.
> - **Riemann** : $\sum \frac{1}{k^\alpha}$ converge si et seulement si $\alpha > 1$.
>
> **Séries à termes positifs** ($u_k \geqslant 0$) : $\sum u_k$ converge si et seulement si $(S_n)$ est majorée.
> - **Comparaison** : si $0 \leqslant u_k \leqslant v_k$ à partir d'un rang, $\sum v_k$ converge $\Rightarrow$ $\sum u_k$ converge (et $\sum u_k$ diverge $\Rightarrow$ $\sum v_k$ diverge). Même conclusion si $u_k = O(v_k)$ ou $u_k = o(v_k)$, avec $v_k \geqslant 0$.
> - **Équivalents** : si $u_k \sim v_k$ et $v_k \geqslant 0$, les séries sont de même nature.
> - **D'Alembert** : si $u_k > 0$ et $\frac{u_{k+1}}{u_k} \to \ell$ : convergence si $\ell < 1$, divergence grossière si $\ell > 1$, on ne peut rien dire si $\ell = 1$. **Cauchy** : même énoncé avec $\sqrt[k]{u_k} \to \ell$.
> - **Comparaison série-intégrale** : si $f$ est continue, positive et décroissante sur $[1, +\infty[$, alors $f(k + 1) \leqslant \int_k^{k+1} f \leqslant f(k)$, et $\sum f(k)$ converge si et seulement si $\int_1^n f$ a une limite finie.
>
> **Convergence absolue** : si $\sum |u_k|$ converge, alors $\sum u_k$ converge (aussi pour $u_k \in \mathbb{C}$). La réciproque est fausse.
>
> **Critère des séries alternées (Leibniz)** : si $(a_k)$ est **positive, décroissante et de limite nulle**, alors $\sum (-1)^ka_k$ converge, la somme est comprise entre deux sommes partielles consécutives et $|R_n| \leqslant a_{n+1}$.

## Partie 1 — Échauffement : mini-exercices du cours

*Les mini-exercices du cours Exo7 « Séries numériques », regroupés, avec des corrigés rédigés pour toi.*

**§ 1 — Définitions et premiers exemples**

### Exercice 1 ★
*Exo7, cours « Séries numériques », mini-exercices du § 1, n° 1 à 3.*

1. Calculer $\sum_{k=1}^{+\infty} \frac{1}{4^k}$, puis le reste $R_n = \sum_{k=n+1}^{+\infty} \frac{1}{4^k}$.
2. Calculer $\sum_{k=1}^{+\infty} \frac{9}{10^k}$. Que peut-on en déduire sur l'écriture $0{,}999\ldots$ ?
3. Calculer $\sum_{k=2}^{+\infty} e^{-k}$.
4. Les séries $\sum (-1)^k$ et $\sum 3^k$ sont-elles convergentes ?

> [!success]- Corrigé
> 1. Série géométrique de raison $\frac14$, avec $\left|\frac14\right| < 1$ : $\sum_{k=1}^{+\infty} \frac{1}{4^k} = \frac{1/4}{1 - 1/4} = \frac13$. De même, $R_n = \frac{4^{-(n+1)}}{1 - 1/4} = \frac{4^{-n}}{3}$.
> 2. $\sum_{k=1}^{+\infty} \frac{9}{10^k} = 9 \cdot \frac{1/10}{1 - 1/10} = 1$. L'écriture $0{,}999\ldots$ désigne exactement cette somme : $0{,}999\ldots = 1$.
> 3. Raison $e^{-1} \in\, ]0, 1[$ : $\sum_{k=2}^{+\infty} e^{-k} = \frac{e^{-2}}{1 - e^{-1}} = \frac{1}{e(e - 1)}$.
> 4. Non : dans les deux cas, le terme général ne tend pas vers $0$ ($|(-1)^k| = 1$ et $3^k \to +\infty$). Les séries divergent grossièrement. Pour $\sum (-1)^k$, les sommes partielles valent alternativement $1$ et $0$.

> [!warning]- À surveiller
> - « Premier terme sur un moins la raison » : $\sum_{k=p}^{+\infty} q^k = \frac{q^p}{1 - q}$. L'oubli du premier terme est l'erreur classique.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, cours « Séries numériques », mini-exercices du § 1, n° 4 et 5.*

1. Montrer que les séries de termes généraux $\frac{k}{k + 1}$, $e^{1/k}$ et $k\cos k$ divergent.
2. Montrer que $\sum \frac{1}{2k}$ diverge.
3. Calculer $\sum_{k=1}^n \ln\big(1 - \frac{1}{k + 1}\big)$ et en déduire la nature de la série.

> [!tip]- Indication
> 1. Pour $k\cos k$ : si $\cos k \to 0$, que dire de $\cos(2k) = 2\cos^2k - 1$ ?

> [!success]- Corrigé
> 1. Divergence grossière dans les trois cas :
>    - $\frac{k}{k + 1} \to 1$ et $e^{1/k} \to 1$ ;
>    - si $k\cos k \to 0$, alors $\cos k = \frac{k\cos k}{k} \to 0$. La suite $(\cos 2k)$ est extraite de $(\cos k)$, donc tend aussi vers $0$. Mais $\cos 2k = 2\cos^2 k - 1 \to -1$ : contradiction.
> 2. Si $\sum \frac{1}{2k}$ convergeait, $\sum \frac1k = \sum 2 \cdot \frac{1}{2k}$ convergerait aussi. Or la série harmonique diverge.
> 3. $\ln\big(1 - \frac{1}{k + 1}\big) = \ln\frac{k}{k + 1} = \ln k - \ln(k + 1)$ : la somme télescope, $\sum_{k=1}^n \ln\big(1 - \frac{1}{k + 1}\big) = \ln 1 - \ln(n + 1) = -\ln(n + 1) \to -\infty$. La série diverge, alors que son terme général tend vers $0$.

> [!warning]- À surveiller
> - « $u_k \to 0$ » est une condition **nécessaire** de convergence, jamais suffisante : la question 3 et la série harmonique en sont les contre-exemples types.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7, cours « Séries numériques », mini-exercice du § 1, n° 6.*

Soit $q \in\, ]-1, 1[$. On admet que les séries $\sum kq^k$ et $\sum k^2q^k$ convergent (on le justifiera à l'exercice sur la règle de d'Alembert).

1. On note $A = \sum_{k=0}^{+\infty} kq^k$. Calculer $A - qA$ et en déduire $A = \frac{q}{(1 - q)^2}$.
2. On note $B = \sum_{k=0}^{+\infty} k^2q^k$. Calculer de même $B - qB$ et en déduire $B = \frac{q(1 + q)}{(1 - q)^3}$.

> [!success]- Corrigé
> 1. Par décalage d'indice, $qA = \sum_{k=0}^{+\infty} kq^{k+1} = \sum_{k=1}^{+\infty} (k - 1)q^k$. Donc
> $$A - qA = \sum_{k=1}^{+\infty} \big(k - (k - 1)\big)q^k = \sum_{k=1}^{+\infty} q^k = \frac{q}{1 - q},$$
>       et $A = \frac{q}{(1 - q)^2}$.
> 2. De même, $qB = \sum_{k=1}^{+\infty}(k - 1)^2q^k$ et $k^2 - (k - 1)^2 = 2k - 1$, donc
> $$B - qB = \sum_{k=1}^{+\infty}(2k - 1)q^k = 2A - \frac{q}{1 - q} = \frac{2q - q(1 - q)}{(1 - q)^2} = \frac{q(1 + q)}{(1 - q)^2},$$
>       et $B = \frac{q(1 + q)}{(1 - q)^3}$.

> [!warning]- À surveiller
> - On ne manipule $A - qA$ comme une seule série qu'**après** avoir établi la convergence des deux séries : la linéarité de la somme ne vaut que pour des séries convergentes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Séries à termes positifs**

### Exercice 4 ★
*Exo7, cours « Séries numériques », mini-exercices du § 2, n° 1 à 4.*

1. Soit $\alpha \in \mathbb{R}$. Montrer que $\frac{(\ln k)^\alpha}{k^3} = o\big(\frac{1}{k^2}\big)$ et en déduire la nature de $\sum \frac{(\ln k)^\alpha}{k^3}$.
2. Soit $(u_k)$ positive telle que $\sum u_k$ converge. Montrer que $\sum u_k^2$ converge.
3. Donner la nature des séries de termes généraux :
   - (a) $\frac{\ln k}{k}$ ;
   - (b) $\sin\frac{1}{k^2 - 1}$, pour $k \geqslant 2$ ;
   - (c) $\sqrt{1 + \frac{1}{k^2}} - \sqrt{1 - \frac{1}{k^2}}$ ;
   - (d) $\ln\big(1 - k^{-2/3}\big)$, pour $k \geqslant 2$.

> [!success]- Corrigé
> 1. $\frac{(\ln k)^\alpha / k^3}{1/k^2} = \frac{(\ln k)^\alpha}{k} \to 0$ par croissances comparées. Comme $\sum \frac{1}{k^2}$ converge, $\sum \frac{(\ln k)^\alpha}{k^3}$ converge.
> 2. $u_k \to 0$, donc $0 \leqslant u_k \leqslant 1$ à partir d'un rang, et alors $0 \leqslant u_k^2 \leqslant u_k$. On conclut par comparaison.
> 3. Natures :
>    - (a) pour $k \geqslant 3$, $\frac{\ln k}{k} \geqslant \frac1k$ : divergence par comparaison à la série harmonique ;
>    - (b) $\sin\frac{1}{k^2 - 1} \sim \frac{1}{k^2 - 1} \sim \frac{1}{k^2}$, positif : convergence ;
>    - (c) avec $\sqrt{1 + x} = 1 + \frac x2 + o(x)$, le terme vaut $\frac{1}{2k^2} + \frac{1}{2k^2} + o\big(\frac{1}{k^2}\big)$, donc il est équivalent à $\frac{1}{k^2}$ : convergence ;
>    - (d) $\ln\big(1 - k^{-2/3}\big) \sim -\frac{1}{k^{2/3}}$, de signe constant, et $\frac23 \leqslant 1$ : divergence.

> [!warning]- À surveiller
> - Le critère des équivalents exige un **signe constant** (au moins à partir d'un rang). En (d), on l'applique à $-u_k \geqslant 0$.
> - En 2, la réciproque est fausse : $\sum \frac{1}{k^2}$ converge mais $\sum \frac1k$ diverge.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★
*Exo7, cours « Séries numériques », mini-exercices du § 2, n° 5 et 6.*

1. Décomposer $\frac{1}{k^2 - 1}$ en éléments simples et calculer $\sum_{k=2}^{+\infty} \frac{1}{k^2 - 1}$.
2. On admet que $\sum_{k=0}^{+\infty} \frac{1}{k!} = e$. Calculer $\sum_{k=1}^{+\infty} \frac{k}{k!}$, $\sum_{k=2}^{+\infty} \frac{k(k - 1)}{k!}$, puis $\sum_{k=0}^{+\infty} \frac{k^2}{k!}$.

> [!success]- Corrigé
> 1. $\frac{1}{k^2 - 1} = \frac12\big(\frac{1}{k - 1} - \frac{1}{k + 1}\big)$. Les termes se compensent deux crans plus loin :
> $$\sum_{k=2}^n \frac{1}{k^2 - 1} = \frac12\Big(1 + \frac12 - \frac1n - \frac{1}{n + 1}\Big) \longrightarrow \frac34.$$
> 2. Pour $k \geqslant 1$, $\frac{k}{k!} = \frac{1}{(k - 1)!}$, donc $\sum_{k=1}^{+\infty} \frac{k}{k!} = \sum_{j=0}^{+\infty} \frac{1}{j!} = e$. Pour $k \geqslant 2$, $\frac{k(k - 1)}{k!} = \frac{1}{(k - 2)!}$, donc la deuxième somme vaut aussi $e$. Enfin $k^2 = k(k - 1) + k$, et par linéarité (les deux séries convergent) $\sum_{k=0}^{+\infty} \frac{k^2}{k!} = e + e = 2e$.

> [!warning]- À surveiller
> - Le télescopage « à deux crans » laisse **deux** termes au début et **deux** à la fin : écrire la somme partielle jusqu'à $n$ avant de passer à la limite.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7, cours « Séries numériques », mini-exercices du § 2 (règles de d'Alembert et de Cauchy).*

Étudier la nature des séries de termes généraux :
1. $\frac{k^{100}}{k!}$ ;
2. $\frac{k!}{(2k)!}$ ;
3. $\frac{\ln k}{2^k + 1}$ ;
4. $\frac{2^kk!}{k^k}$ ;
5. $\big(\sin\frac1k\big)^k$ ;
6. $\big(\frac{7k - 2}{3k + 1}\big)^k$ ;
7. $\frac{2^k}{e^k - 1}$ ;
8. $k^2q^k$, pour $q \in\, ]-1, 1[$ (on étudie $\sum k^2|q|^k$).

> [!success]- Corrigé
> 1. $\frac{u_{k+1}}{u_k} = \big(1 + \frac1k\big)^{100}\frac{1}{k + 1} \to 0$ : convergence.
> 2. $\frac{u_{k+1}}{u_k} = \frac{k + 1}{(2k + 1)(2k + 2)} \to 0$ : convergence.
> 3. $\frac{u_{k+1}}{u_k} = \frac{\ln(k + 1)}{\ln k} \cdot \frac{2^k + 1}{2^{k+1} + 1} \to \frac12$ : convergence.
> 4. $\frac{u_{k+1}}{u_k} = \frac{2(k + 1)k^k}{(k + 1)^{k+1}} = 2\big(1 + \frac1k\big)^{-k} \to \frac2e < 1$ : convergence.
> 5. $\sqrt[k]{u_k} = \sin\frac1k \to 0$ : convergence.
> 6. $\sqrt[k]{u_k} = \frac{7k - 2}{3k + 1} \to \frac73 > 1$ : divergence (grossière).
> 7. $\frac{u_{k+1}}{u_k} = 2 \cdot \frac{e^k - 1}{e^{k+1} - 1} \to \frac2e < 1$ : convergence.
> 8. Pour $q \neq 0$, $\frac{(k + 1)^2|q|^{k+1}}{k^2|q|^k} \to |q| < 1$ : $\sum k^2q^k$ converge absolument. Même chose pour $\sum kq^k$, ce qui justifie l'exercice précédent sur $A$ et $B$.

> [!warning]- À surveiller
> - Si la limite du rapport vaut $1$, la règle ne dit **rien** : $\sum \frac1k$ et $\sum \frac{1}{k^2}$ donnent toutes deux un rapport qui tend vers $1$.
> - En 4, la limite $\big(1 + \frac1k\big)^k \to e$ est à connaître sans hésiter.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, cours « Séries numériques », mini-exercices du § 2 (comparaison série-intégrale).*

1. Encadrer le reste $R_n = \sum_{k=n+1}^{+\infty} \frac{1}{k^2}$ et montrer que $\frac{1}{n + 1} \leqslant R_n \leqslant \frac1n$.
2. Retrouver par comparaison à une intégrale que $\sum \frac{1}{k^\alpha}$ converge si et seulement si $\alpha > 1$ (pour $\alpha > 0$).
3. Pour quels réels $\alpha$ la série de terme général $\sqrt{k^\alpha + 1} - \sqrt{k^\alpha}$ converge-t-elle ?
4. **Séries de Bertrand.** Soit $\beta > 0$. Montrer que $\sum_{k \geqslant 2} \frac{1}{k(\ln k)^\beta}$ converge si et seulement si $\beta > 1$. En déduire la nature de $\sum \ln\big(1 + \frac{1}{k(\ln k)^\beta}\big)$.

> [!tip]- Indication
> 4. Une primitive de $\frac{1}{t(\ln t)^\beta}$ est $\frac{(\ln t)^{1-\beta}}{1 - \beta}$ si $\beta \neq 1$, et $\ln(\ln t)$ si $\beta = 1$.

> [!success]- Corrigé
> 1. $t \mapsto \frac{1}{t^2}$ est décroissante, donc pour $k \geqslant 1$, $\int_k^{k+1}\frac{dt}{t^2} \leqslant \frac{1}{k^2} \leqslant \int_{k-1}^k \frac{dt}{t^2}$ (la seconde pour $k \geqslant 2$). On somme de $k = n + 1$ à $N$ puis on fait $N \to +\infty$ :
> $$\int_{n+1}^{+\infty}\frac{dt}{t^2} = \frac{1}{n + 1} \leqslant R_n \leqslant \int_n^{+\infty}\frac{dt}{t^2} = \frac1n.$$
>       En particulier $R_n \sim \frac1n$.
> 2. $f(t) = t^{-\alpha}$ est positive et décroissante sur $[1, +\infty[$. Pour $\alpha \neq 1$, $\int_1^n f = \frac{n^{1-\alpha} - 1}{1 - \alpha}$, qui a une limite finie si et seulement si $\alpha > 1$ ; pour $\alpha = 1$, $\int_1^n f = \ln n \to +\infty$. On conclut par le théorème de comparaison série-intégrale.
> 3. Par la quantité conjuguée, le terme vaut $\frac{1}{\sqrt{k^\alpha + 1} + \sqrt{k^\alpha}}$, positif.
>    - Si $\alpha > 0$, il est équivalent à $\frac{1}{2k^{\alpha/2}}$ : convergence si et seulement si $\frac\alpha2 > 1$, c'est-à-dire $\alpha > 2$.
>    - Si $\alpha \leqslant 0$, $k^\alpha \leqslant 1$ et le terme est minoré par $\frac{1}{2\sqrt2}$ : divergence grossière.
>
>    Bilan : convergence si et seulement si $\alpha > 2$.
> 4. $f(t) = \frac{1}{t(\ln t)^\beta}$ est positive et décroissante sur $[2, +\infty[$ (produit de deux fonctions positives croissantes au dénominateur).
>    - Si $\beta > 1$, $\int_2^n f = \frac{(\ln 2)^{1-\beta} - (\ln n)^{1-\beta}}{\beta - 1} \to \frac{(\ln 2)^{1-\beta}}{\beta - 1}$ : convergence.
>    - Si $\beta < 1$, $\int_2^n f = \frac{(\ln n)^{1-\beta} - (\ln 2)^{1-\beta}}{1 - \beta} \to +\infty$ ; si $\beta = 1$, $\int_2^n f = \ln\ln n - \ln\ln 2 \to +\infty$ : divergence.
>    - Enfin $\frac{1}{k(\ln k)^\beta} \to 0$, donc $\ln\big(1 + \frac{1}{k(\ln k)^\beta}\big) \sim \frac{1}{k(\ln k)^\beta}$ : même nature, convergence si et seulement si $\beta > 1$.

> [!warning]- À surveiller
> - Le théorème de comparaison série-intégrale demande une fonction **décroissante** et positive : le vérifier à chaque fois.
> - $\sum \frac{1}{k\ln k}$ diverge alors que $\frac{1}{k\ln k} = o\big(\frac1k\big)$ : être négligeable devant le terme d'une série divergente ne prouve rien.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Séries alternées et convergence absolue**

### Exercice 8 ★★
*Exo7, cours « Séries numériques », mini-exercices du § 3, n° 1 à 3.*

Les séries suivantes sont-elles convergentes ?
1. $\sum_{k \geqslant 1} \frac{(-1)^k}{\sqrt k + \ln k}$ ;
2. $\sum_{k \geqslant 1} \frac{(-1)^{k+1}}{\sqrt k - \ln k}$ ;
3. $\sum_{k \geqslant 1} (-1)^k\ln\big(1 + \frac1k\big)$ ;
4. $\sum_{k \geqslant 1} \frac{(-1)^k}{3k + (-1)^k}$ ;
5. $\sum_{k \geqslant 2} \frac{1}{\sqrt k + (-1)^k\ln k}$.

> [!tip]- Indication
> 2. Étudier les variations de $x \mapsto \sqrt x - \ln x$.

> [!success]- Corrigé
> 1. $a_k = \frac{1}{\sqrt k + \ln k}$ est positive, décroissante (dénominateur croissant) et tend vers $0$ : convergence par le critère des séries alternées.
> 2. $g(x) = \sqrt x - \ln x$ vérifie $g'(x) = \frac{1}{2\sqrt x} - \frac1x = \frac{\sqrt x - 2}{2x}$ : $g$ décroît sur $[1, 4]$ et croît sur $[4, +\infty[$, de minimum $g(4) = 2 - 2\ln 2 > 0$. Donc $a_k = \frac{1}{g(k)}$ est positive, décroissante **à partir de $k = 4$**, et tend vers $0$ (car $g(k) \to +\infty$). Le critère s'applique à partir du rang $4$ : la série converge.
> 3. $a_k = \ln\big(1 + \frac1k\big)$ est positive, décroissante, de limite nulle : convergence.
> 4. $3k + (-1)^k$ prend les valeurs $2, 7, 8, 13, 14, \ldots$ : cette suite est strictement croissante (elle augmente de $5$ ou de $1$). Donc $a_k = \frac{1}{3k + (-1)^k}$ est positive, décroissante, de limite nulle : convergence.
> 5. Ce n'est **pas** une série alternée : le terme est positif, car $\sqrt k > \ln k$. Comme $\ln k \leqslant \sqrt k$, il est minoré par $\frac{1}{2\sqrt k}$, et $\sum \frac{1}{\sqrt k}$ diverge : la série diverge.

> [!warning]- À surveiller
> - Le critère des séries alternées demande **les trois** hypothèses : signe, décroissance, limite nulle. La décroissance « à partir d'un rang » suffit, mais il faut le dire.
> - Un $(-1)^k$ dans la formule ne rend pas la série alternée (question 5).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, cours « Séries numériques », mini-exercice du § 3, n° 4.*

On considère $S = \sum_{k=1}^{+\infty} \frac{(-1)^k}{k^2}$ et $S_n = \sum_{k=1}^{n} \frac{(-1)^k}{k^2}$.

1. Justifier la convergence. À partir de quel $n$ est-on sûr que $|S - S_n| \leqslant 0{,}1$ ? que $|S - S_n| \leqslant 0{,}001$ ?
2. On admet que $\sum_{k=1}^{+\infty} \frac{1}{k^2} = \frac{\pi^2}{6}$. En séparant les indices pairs et impairs, montrer que $S = -\frac{\pi^2}{12}$, et vérifier que $S_3$ est bien à moins de $0{,}1$ de $S$.

> [!success]- Corrigé
> 1. $\frac{1}{k^2}$ est positive, décroissante, de limite nulle : la série converge (d'ailleurs absolument). Le critère donne $|S - S_n| \leqslant \frac{1}{(n + 1)^2}$.
>    - $\frac{1}{(n + 1)^2} \leqslant 0{,}1 \iff (n + 1)^2 \geqslant 10 \iff n + 1 \geqslant 4$ : $n \geqslant 3$ suffit.
>    - $\frac{1}{(n + 1)^2} \leqslant 0{,}001 \iff (n + 1)^2 \geqslant 1000 \iff n + 1 \geqslant 32$ (car $31^2 = 961$ et $32^2 = 1024$) : $n \geqslant 31$ suffit.
> 2. Les termes pairs donnent $\sum_{j \geqslant 1}\frac{1}{(2j)^2} = \frac14 \cdot \frac{\pi^2}{6} = \frac{\pi^2}{24}$, donc les impairs donnent $\frac{\pi^2}{6} - \frac{\pi^2}{24} = \frac{\pi^2}{8}$. Toutes ces séries convergent, donc
> $$S = \frac{\pi^2}{24} - \frac{\pi^2}{8} = -\frac{\pi^2}{12} \approx -0{,}822.$$
>       Et $S_3 = -1 + \frac14 - \frac19 = -\frac{31}{36} \approx -0{,}861$ : l'écart vaut environ $0{,}039 \leqslant 0{,}1$.

> [!warning]- À surveiller
> - Séparer les termes pairs et impairs n'est permis que parce que les deux sous-séries **convergent** (ici absolument). Pour une série seulement semi-convergente, c'est faux en général.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, cours « Séries numériques », mini-exercices du § 3, n° 5 et 6.*

Étudier la convergence et la convergence absolue des séries de termes généraux :
1. $\frac{(-1)^{k^2}e^{ik}}{k^2 + k}$ ;
2. $\frac{(-1)^k}{\sqrt{k(k + 1)}}$ ;
3. $\frac{\sqrt k}{(-1)^k\ln k}$, pour $k \geqslant 2$.

> [!success]- Corrigé
> 1. $\left|\frac{(-1)^{k^2}e^{ik}}{k^2 + k}\right| = \frac{1}{k^2 + k} \leqslant \frac{1}{k^2}$ : convergence absolue, donc convergence.
> 2. $\frac{1}{\sqrt{k(k + 1)}} \sim \frac1k$ : pas de convergence absolue. Mais $\frac{1}{\sqrt{k(k + 1)}}$ est positive, décroissante, de limite nulle : la série converge par le critère des séries alternées. Elle est **semi-convergente**.
> 3. $\left|\frac{\sqrt k}{(-1)^k\ln k}\right| = \frac{\sqrt k}{\ln k} \to +\infty$ : divergence grossière.

> [!warning]- À surveiller
> - Pour un terme complexe, on passe par le module : la convergence absolue est souvent le seul outil disponible.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Séries » (fic00122, exercices de Jean-Louis Rouget), sans les exercices qui sortent du programme.*

**§ A — Natures de séries**

### Exercice 11 ★★
*Exo7, fiche « Séries », exercice 1 (items 1, 3, 4, 6, 7 et 11).*

Nature de la série de terme général :
1. $\ln\frac{n^2 + n + 1}{n^2 + n - 1}$ ;
2. $\big(\frac{n + 3}{2n + 1}\big)^{\ln n}$ ;
3. $\frac{1}{\ln(n)\ln(\operatorname{ch} n)}$, pour $n \geqslant 2$ ;
4. $\frac{n^2}{(n - 1)!}$, pour $n \geqslant 1$ ;
5. $\big(\cos\frac{1}{\sqrt n}\big)^n - e^{-1/2}$ ;
6. $e - \big(1 + \frac1n\big)^n$.

> [!tip]- Indication
> 2, 5, 6. Écrire le terme sous la forme $\exp(\ldots)$ et faire un développement limité de l'exposant.

> [!success]- Corrigé
> 1. Le terme vaut $\ln\big(1 + \frac{2}{n^2 + n - 1}\big) \sim \frac{2}{n^2}$, positif : convergence.
> 2. $\ln\frac{n + 3}{2n + 1} = -\ln 2 + \ln\big(1 + \frac3n\big) - \ln\big(1 + \frac{1}{2n}\big) = -\ln 2 + O\big(\frac1n\big)$. Donc le terme vaut $\exp\big(-\ln 2\ln n + O\big(\frac{\ln n}{n}\big)\big) \sim n^{-\ln 2}$, car $\frac{\ln n}{n} \to 0$. Comme $\ln 2 < 1$, divergence (Riemann).
> 3. $\ln(\operatorname{ch} n) = \ln\frac{e^n(1 + e^{-2n})}{2} = n - \ln 2 + \ln(1 + e^{-2n}) \sim n$. Donc le terme est équivalent à $\frac{1}{n\ln n}$, positif : divergence (Bertrand avec $\beta = 1$).
> 4. $\frac{u_{n+1}}{u_n} = \frac{(n + 1)^2}{n^2} \cdot \frac1n \to 0$ : convergence par d'Alembert.
> 5. Avec $\ln\cos x = -\frac{x^2}{2} - \frac{x^4}{12} + o(x^4)$ :
> $$n\ln\cos\frac{1}{\sqrt n} = -\frac12 - \frac{1}{12n} + o\Big(\frac1n\Big), \quad \text{donc} \quad u_n = e^{-1/2}\big(e^{-\frac{1}{12n} + o(\frac1n)} - 1\big) \sim -\frac{e^{-1/2}}{12n}.$$
>       Le terme est négatif à partir d'un rang et équivalent à un terme de série divergente : divergence.
> 6. $n\ln\big(1 + \frac1n\big) = 1 - \frac{1}{2n} + o\big(\frac1n\big)$, donc $\big(1 + \frac1n\big)^n = e \cdot e^{-\frac{1}{2n} + o(\frac1n)} = e - \frac{e}{2n} + o\big(\frac1n\big)$. Le terme est équivalent à $\frac{e}{2n}$ : divergence.

> [!warning]- À surveiller
> - En 5 et 6, le développement à l'ordre 1 donne $u_n = o(1)$, ce qui ne suffit pas : il faut pousser jusqu'au premier terme non nul.
> - En 2, ne pas confondre $\big(\frac12\big)^{\ln n} = n^{-\ln 2}$ avec $\big(\frac12\big)^n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Séries », exercice 3 (items 1, 2, 3 et 5).*

Nature de la série de terme général :
1. $\sin\frac{\pi n^2}{n + 1}$ ;
2. $\frac{(-1)^n}{n + (-1)^{n-1}}$, pour $n \geqslant 1$ ;
3. $\ln\big(1 + \frac{(-1)^n}{\sqrt n}\big)$, pour $n \geqslant 2$ ;
4. $\frac{(-1)^n\ln n}{n}$, pour $n \geqslant 1$.

> [!tip]- Indication
> 2 et 3. Développement asymptotique : le terme s'écrit « terme alterné + terme de signe constant + reste absolument convergent ».

> [!success]- Corrigé
> 1. $\frac{n^2}{n + 1} = n - 1 + \frac{1}{n + 1}$, donc
> $$\sin\frac{\pi n^2}{n + 1} = \sin\Big((n - 1)\pi + \frac{\pi}{n + 1}\Big) = (-1)^{n-1}\sin\frac{\pi}{n + 1}.$$
>       $\sin\frac{\pi}{n + 1}$ est positive, décroissante (pour $n \geqslant 1$), de limite nulle : convergence par le critère des séries alternées.
> 2. Le dénominateur vaut $2, 1, 4, 3, 6, 5, \ldots$ : la valeur absolue du terme n'est pas décroissante, le critère ne s'applique pas directement. On développe :
> $$\frac{(-1)^n}{n + (-1)^{n-1}} = \frac{(-1)^n}{n} \cdot \frac{1}{1 - \frac{(-1)^n}{n}} = \frac{(-1)^n}{n} + \frac{1}{n^2} + O\Big(\frac{1}{n^3}\Big).$$
>       $\sum \frac{(-1)^n}{n}$ converge (séries alternées), $\sum \frac{1}{n^2}$ et le reste convergent absolument : la série converge.
> 3. $\ln\big(1 + \frac{(-1)^n}{\sqrt n}\big) = \frac{(-1)^n}{\sqrt n} - \frac{1}{2n} + O\big(\frac{1}{n^{3/2}}\big)$. Les séries $\sum \frac{(-1)^n}{\sqrt n}$ et $\sum O\big(n^{-3/2}\big)$ convergent, et $\sum \frac{1}{2n}$ diverge : la série **diverge**.
> 4. $h(x) = \frac{\ln x}{x}$ a pour dérivée $\frac{1 - \ln x}{x^2}$, négative pour $x \geqslant e$. Donc $\frac{\ln n}{n}$ est positive, décroissante à partir de $n = 3$, de limite nulle : convergence.

> [!warning]- À surveiller
> - Le piège de la question 3 : $\frac{(-1)^n}{\sqrt n} \cdot \big(\ldots\big)$ « ressemble » à une série alternée, mais $u_n \sim \frac{(-1)^n}{\sqrt n}$ ne permet **pas** de conclure : le critère des équivalents ne vaut que pour des termes de signe constant.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★★
*Exo7, fiche « Séries », exercice 9.*

Nature de la série de terme général $u_n = \sin\big(\pi(2 + \sqrt3)^n\big)$.

> [!tip]- Indication
> Montrer que $(2 + \sqrt3)^n + (2 - \sqrt3)^n$ est un entier pair.

> [!success]- Corrigé
> Par la formule du binôme, $(2 + \sqrt3)^n + (2 - \sqrt3)^n = \sum_{k=0}^n \binom nk 2^{n-k}\sqrt3^{\,k}\big(1 + (-1)^k\big)$. Les termes d'indice $k$ impair sont nuls, et pour $k = 2j$ pair, $\sqrt3^{\,k} = 3^j$ : la somme vaut $2\sum_j \binom{n}{2j}2^{n-2j}3^j = 2m_n$, avec $m_n \in \mathbb{N}$. Donc
> $$u_n = \sin\big(2m_n\pi - \pi(2 - \sqrt3)^n\big) = -\sin\big(\pi(2 - \sqrt3)^n\big).$$
> Ainsi $|u_n| \leqslant \pi(2 - \sqrt3)^n$, avec $0 < 2 - \sqrt3 < 1$ : la série converge absolument par comparaison à une série géométrique.

> [!warning]- À surveiller
> - $(2 + \sqrt3)^n \to +\infty$ et $\sin$ n'a pas de limite en $+\infty$ : sans l'astuce du conjugué, on ne peut rien dire. C'est le « nombre presque entier » qui fait tout.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Calculs de sommes**

### Exercice 14 ★★
*Exo7, fiche « Séries », exercice 4 (items 1, 2, 4 et 5).*

Calculer les sommes suivantes après avoir vérifié la convergence :
1. $\sum_{n=0}^{+\infty} \frac{n + 1}{3^n}$ ;
2. $\sum_{n=3}^{+\infty} \frac{2n - 1}{n^3 - 4n}$ ;
3. $\sum_{n=2}^{+\infty} \Big(\frac{1}{\sqrt{n - 1}} + \frac{1}{\sqrt{n + 1}} - \frac{2}{\sqrt n}\Big)$ ;
4. $\sum_{n=2}^{+\infty} \ln\Big(1 + \frac{(-1)^n}{n}\Big)$.

> [!success]- Corrigé
> 1. Convergence par d'Alembert (rapport $\to \frac13$). Avec $A = \sum_{n \geqslant 0} nq^n = \frac{q}{(1 - q)^2}$ (Partie 1) et $q = \frac13$ :
> $$\sum_{n=0}^{+\infty}\frac{n + 1}{3^n} = \frac{1/3}{(2/3)^2} + \frac{1}{1 - 1/3} = \frac34 + \frac32 = \frac94.$$
>       (On peut aussi reconnaître $\sum (n + 1)q^n = \frac{1}{(1 - q)^2}$.)
> 2. Le terme est équivalent à $\frac{2}{n^2}$ : convergence. $n^3 - 4n = n(n - 2)(n + 2)$ et
> $$\frac{2n - 1}{n(n - 2)(n + 2)} = \frac{1}{4n} + \frac{3}{8(n - 2)} - \frac{5}{8(n + 2)}.$$
>       Les coefficients ont une somme nulle ($\frac14 + \frac38 - \frac58 = 0$). En sommant de $3$ à $N$ et en écrivant tout avec $H_m = \sum_{k=1}^m \frac1k$ :
> $$S_N = \frac14(H_N - H_2) + \frac38H_{N-2} - \frac58(H_{N+2} - H_4).$$
>       Comme $H_N - H_{N-2} \to 0$ et $H_{N+2} - H_{N-2} \to 0$, il reste à la limite $-\frac14H_2 + \frac58H_4 = -\frac38 + \frac58 \cdot \frac{25}{12} = \frac{89}{96}$.
> 3. Avec $b_n = \frac{1}{\sqrt n}$, le terme vaut $(b_{n-1} - b_n) - (b_n - b_{n+1})$. Donc
> $$\sum_{n=2}^N = (b_1 - b_N) - (b_2 - b_{N+1}) \longrightarrow b_1 - b_2 = 1 - \frac{1}{\sqrt2}.$$
> 4. On groupe $n = 2p$ et $n = 2p + 1$ : $\ln\frac{2p + 1}{2p} + \ln\frac{2p}{2p + 1} = 0$. Donc $S_{2p+1} = 0$ et $S_{2p} = \ln\big(1 + \frac{1}{2p}\big) \to 0$. Les deux suites extraites tendent vers $0$ : la série converge et sa somme vaut $0$.

> [!warning]- À surveiller
> - En 2, on n'écrit **pas** $\sum \frac{1}{4n} + \sum \frac{3}{8(n - 2)} - \ldots$ : ces séries divergent. On travaille sur les sommes partielles finies.
> - En 4, grouper les termes ne prouve la convergence que si l'on contrôle **aussi** les sommes partielles d'indice pair (ici $S_{2p} \to 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★★
*Exo7, fiche « Séries », exercice 4 (items 6 et 7).*

1. Soit $a \in\, ]0, \frac\pi2[$. Montrer que $\prod_{n=0}^N \cos\frac{a}{2^n} = \frac{\sin 2a}{2^{N+1}\sin\frac{a}{2^N}}$, puis calculer $\sum_{n=0}^{+\infty}\ln\cos\frac{a}{2^n}$.
2. Soit $a > 0$. Montrer que $\operatorname{th} x = \frac{2}{\operatorname{th} 2x} - \frac{1}{\operatorname{th} x}$ pour $x \neq 0$, puis calculer $\sum_{n=0}^{+\infty}\frac{1}{2^n}\operatorname{th}\frac{a}{2^n}$.

> [!success]- Corrigé
> 1. Par récurrence sur $N$, avec $\sin 2x = 2\sin x\cos x$ :
>    - pour $N = 0$, $\frac{\sin 2a}{2\sin a} = \cos a$ ;
>    - si la formule est vraie au rang $N$, on multiplie par $\cos\frac{a}{2^{N+1}}$ et on utilise $\sin\frac{a}{2^N} = 2\sin\frac{a}{2^{N+1}}\cos\frac{a}{2^{N+1}}$, ce qui donne le rang $N + 1$.
>
>    Tous les cosinus sont $> 0$ car $\frac{a}{2^n} \in\, ]0, \frac\pi2[$. Comme $2^{N+1}\sin\frac{a}{2^N} \sim 2^{N+1}\frac{a}{2^N} = 2a$, le produit tend vers $\frac{\sin 2a}{2a} > 0$, et par continuité du logarithme
> $$\sum_{n=0}^{+\infty}\ln\cos\frac{a}{2^n} = \ln\frac{\sin 2a}{2a}.$$
> 2. $\operatorname{th} 2x = \frac{2\operatorname{th} x}{1 + \operatorname{th}^2x}$, donc $\frac{2}{\operatorname{th} 2x} = \frac{1 + \operatorname{th}^2x}{\operatorname{th} x} = \frac{1}{\operatorname{th} x} + \operatorname{th} x$. En notant $c(x) = \frac{1}{\operatorname{th} x}$ et en prenant $x = \frac{a}{2^n}$ :
> $$\frac{1}{2^n}\operatorname{th}\frac{a}{2^n} = \frac{1}{2^{n-1}}c\Big(\frac{a}{2^{n-1}}\Big) - \frac{1}{2^n}c\Big(\frac{a}{2^n}\Big).$$
>       La somme télescope : $\sum_{n=0}^N = 2c(2a) - \frac{1}{2^N}c\big(\frac{a}{2^N}\big)$. Or $\operatorname{th} x \sim x$ en $0$, donc $\frac{1}{2^N}c\big(\frac{a}{2^N}\big) \sim \frac{1}{2^N} \cdot \frac{2^N}{a} = \frac1a$. La somme vaut $\frac{2}{\operatorname{th} 2a} - \frac1a$.

> [!warning]- À surveiller
> - Passer du produit à la somme des logarithmes demande des facteurs **strictement positifs** : d'où l'hypothèse $a < \frac\pi2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Questions théoriques**

### Exercice 16 ★★★
*Exo7, fiche « Séries », exercice 5.*

Soit $(u_n)$ une suite **décroissante** de réels strictement positifs telle que $\sum u_n$ converge.

1. Montrer que $u_n = o\big(\frac1n\big)$.
2. Trouver une suite $(u_n)$ de réels strictement positifs telle que $\sum u_n$ converge mais telle que $nu_n$ ne tende pas vers $0$.

> [!tip]- Indication
> 1. Minorer $\sum_{k=p+1}^{2p} u_k$ à l'aide de la décroissance.

> [!success]- Corrigé
> 1. Par décroissance, $\sum_{k=p+1}^{2p} u_k \geqslant pu_{2p}$. Le membre de gauche vaut $R_p - R_{2p}$, qui tend vers $0$ (restes d'une série convergente). Donc $2pu_{2p} \to 0$. Pour les indices impairs, $(2p + 1)u_{2p+1} \leqslant (2p + 1)u_{2p} = \frac{2p + 1}{2p} \cdot 2pu_{2p} \to 0$. Les deux suites extraites tendent vers $0$ : $nu_n \to 0$.
> 2. Sans la décroissance, c'est faux. On pose $u_n = \frac1n$ si $n$ est un carré parfait, et $u_n = \frac{1}{n^2}$ sinon. Les sommes partielles sont majorées par $\sum_{p \geqslant 1}\frac{1}{p^2} + \sum_{n \geqslant 1}\frac{1}{n^2}$ (les carrés $n = p^2$ donnent $\frac{1}{p^2}$), donc $\sum u_n$ converge. Mais $nu_n = 1$ pour tous les carrés : $nu_n \not\to 0$.

> [!warning]- À surveiller
> - La réciproque est fausse aussi : $\frac{1}{n\ln n} = o\big(\frac1n\big)$ et la série diverge. Ce résultat sert à **prouver une divergence** (si $nu_n \not\to 0$ avec $u$ décroissante, la série diverge), pas une convergence.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Séries », exercices 7 et 10.*

Soit $(u_n)$ une suite de réels positifs.

1. On suppose $u_n > 0$. Montrer que les séries de termes généraux $u_n$, $\frac{u_n}{1 + u_n}$, $\ln(1 + u_n)$ et $\int_0^{u_n}\frac{dx}{1 + x^e}$ sont de même nature.
2. On suppose que $\sum u_n$ converge. Étudier la nature de $\sum_{n \geqslant 1}\frac{\sqrt{u_n}}{n}$.

> [!tip]- Indication
> 1. Distinguer le cas $u_n \to 0$ et le cas contraire.
> 2. $ab \leqslant \frac{a^2 + b^2}{2}$.

> [!success]- Corrigé
> 1. Les quatre termes sont positifs.
>    - Si $u_n \to 0$ : $\frac{u_n}{1 + u_n} \sim u_n$, $\ln(1 + u_n) \sim u_n$, et $\int_0^{u_n}\frac{dx}{1 + x^e} \sim u_n$, car l'intégrande est comprise entre $\frac{1}{1 + u_n^e}$ et $1$ sur $[0, u_n]$. Par le critère des équivalents, les quatre séries ont la même nature.
>    - Sinon, il existe $\varepsilon > 0$ et une infinité de $n$ tels que $u_n \geqslant \varepsilon$. Pour ces $n$, les quatre termes sont minorés respectivement par $\varepsilon$, $\frac{\varepsilon}{1 + \varepsilon}$, $\ln(1 + \varepsilon)$ et $\int_0^\varepsilon\frac{dx}{1 + x^e}$, tous strictement positifs (car $t \mapsto \frac{t}{1 + t}$, $\ln(1 + t)$ et l'intégrale sont croissantes en $t$). Aucun des quatre termes ne tend vers $0$ : les quatre séries divergent grossièrement.
> 2. $\frac{\sqrt{u_n}}{n} = \sqrt{u_n} \cdot \frac1n \leqslant \frac12\Big(u_n + \frac{1}{n^2}\Big)$, terme général d'une série convergente : $\sum \frac{\sqrt{u_n}}{n}$ converge.

> [!warning]- À surveiller
> - En 1, l'argument des équivalents suppose $u_n \to 0$ : sans cette séparation des cas, la preuve est incomplète.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★★
*Exo7, fiche « Séries », exercice 11.*

Soit $(u_n)_{n \geqslant 1}$ une suite de réels positifs. Pour $n \geqslant 1$, on pose
$$v_n = \frac{u_n}{(1 + u_1)\cdots(1 + u_n)}.$$
Trouver la nature de $\sum v_n$, puis calculer sa somme, selon la nature de $\sum u_n$.

> [!tip]- Indication
> Avec $P_n = \prod_{k=1}^n(1 + u_k)$ et $P_0 = 1$, calculer $\frac{1}{P_{n-1}} - \frac{1}{P_n}$.

> [!success]- Corrigé
> $P_n - P_{n-1} = P_{n-1}u_n$, donc
> $$v_n = \frac{u_n}{P_n} = \frac{P_n - P_{n-1}}{P_{n-1}P_n} = \frac{1}{P_{n-1}} - \frac{1}{P_n}.$$
> La somme télescope : $\sum_{n=1}^N v_n = 1 - \frac{1}{P_N}$. La suite $(P_N)$ est croissante, minorée par $1$ : elle a une limite $P \in [1, +\infty]$. Donc $\sum v_n$ **converge toujours**, et sa somme vaut $1 - \frac1P$.
> - $\ln P_N = \sum_{k=1}^N\ln(1 + u_k)$. Par l'exercice précédent (s'il y a des $u_k$ nuls, ils ne changent rien), $P$ est fini si et seulement si $\sum u_n$ converge.
> - Si $\sum u_n$ converge : $\sum_{n=1}^{+\infty} v_n = 1 - \frac{1}{\prod_{k=1}^{+\infty}(1 + u_k)}$.
> - Si $\sum u_n$ diverge : $P = +\infty$ et $\sum_{n=1}^{+\infty} v_n = 1$.

> [!warning]- À surveiller
> - Quand on voit un quotient par un produit qui grandit, chercher une différence $\frac{1}{P_{n-1}} - \frac{1}{P_n}$ : c'est le même réflexe que les éléments simples.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Trois sujets antérieurs à 2022 : la série harmonique et une suite liée à la formule de Stirling (2012), le développement d'un réel en série de Engel (2013), les développements dyadiques (2018).*

**CAPES 2012, épreuve 1, problème 2, partie A : quelques résultats d'analyse.** Sujet complet : [[20 - Annales PDF/2012 - Épreuve 1.pdf|2012, épreuve 1]], pages 3 et 4. On pose, pour $n \geqslant 1$,
$$H_n = \sum_{k=1}^n\frac1k, \qquad K_n = \sum_{k=1}^n\frac{1}{k^2}, \qquad a_n = \frac{\sqrt n}{4^n}\binom{2n}{n}.$$
On admet la formule de Stirling : $n! \sim \big(\frac ne\big)^n\sqrt{2\pi n}$.

### Exercice 19 ★★ (annale 2012, épreuve 1, partie A)
1. La série harmonique.
   - (1.1) Montrer que pour tout entier $k \geqslant 1$ : $\frac{1}{k + 1} \leqslant \int_k^{k+1}\frac{dt}{t} \leqslant \frac1k$.
   - (1.2) En déduire que pour tout $n \geqslant 1$, $\ln(n + 1) \leqslant H_n \leqslant 1 + \ln n$, puis que $H_n \sim \ln n$.
2. Montrer, avec des outils de terminale, que la suite $(K_n)$ converge. On ne demande pas sa limite.
3. Montrer que la suite $(a_n)$ converge vers $\frac{1}{\sqrt\pi}$.
4. Montrer que pour tout $n \geqslant 1$ :
$$\frac{a_{n+1}}{a_n} - 1 = \frac{\big(\sqrt{n + 1} - \sqrt n\big)^2}{2\sqrt n\sqrt{n + 1}}.$$
5. En déduire que $(a_n)$ est croissante et que $a_n \leqslant \frac{1}{\sqrt\pi}$ pour tout $n \geqslant 1$.
6. Une majoration.
   - (6.1) Montrer que pour tous réels $a$ et $b$, $(a + b)^2 \geqslant 4ab$.
   - (6.2) En déduire que pour tout $n \geqslant 1$, $\big(\sqrt{n + 1} - \sqrt n\big)^2 \leqslant \frac{1}{4\sqrt{n(n + 1)}}$.
7. Vitesse de convergence.
   - (7.1) Montrer que pour tout $n \geqslant 1$ : $0 \leqslant a_{n+1} - a_n \leqslant \frac{1}{8n(n + 1)\sqrt\pi}$.
   - (7.2) Montrer que pour tous entiers $1 \leqslant k \leqslant p$ : $0 \leqslant a_p - a_k \leqslant \frac{1}{8k\sqrt\pi}$.
   - (7.3) En déduire que pour tout $k \geqslant 1$ : $0 \leqslant \frac{1}{\sqrt\pi} - a_k \leqslant \frac{1}{8k\sqrt\pi}$.

> [!tip]- Indication
> 2. Majorer $\frac{1}{k^2}$ par $\frac{1}{k(k - 1)} = \frac{1}{k - 1} - \frac1k$ pour $k \geqslant 2$.
> 6.2. Écrire $\big(\sqrt{n + 1} - \sqrt n\big)^2 = \frac{1}{(\sqrt{n + 1} + \sqrt n)^2}$.

> [!success]- Corrigé
> 1. La série harmonique.
>    - (1.1) Sur $[k, k + 1]$, $\frac{1}{k + 1} \leqslant \frac1t \leqslant \frac1k$ ; on intègre sur un intervalle de longueur $1$.
>    - (1.2) On somme l'inégalité $\frac{1}{k} \geqslant \int_k^{k+1}\frac{dt}{t}$ pour $k = 1, \ldots, n$ : $H_n \geqslant \int_1^{n+1}\frac{dt}{t} = \ln(n + 1)$. On somme l'inégalité $\frac1k \leqslant \int_{k-1}^k\frac{dt}{t}$ pour $k = 2, \ldots, n$ : $H_n - 1 \leqslant \ln n$. En divisant par $\ln n$ (pour $n \geqslant 2$), $\frac{\ln(n + 1)}{\ln n} \leqslant \frac{H_n}{\ln n} \leqslant \frac{1}{\ln n} + 1$, et les deux bornes tendent vers $1$ (car $\ln(n + 1) = \ln n + \ln(1 + \frac1n)$). Donc $H_n \sim \ln n$.
> 2. $(K_n)$ est croissante. Pour $n \geqslant 2$,
> $$K_n \leqslant 1 + \sum_{k=2}^n\Big(\frac{1}{k - 1} - \frac1k\Big) = 2 - \frac1n < 2.$$
>       Croissante et majorée, elle converge.
> 3. Par Stirling, $(2n)! \sim \big(\frac{2n}{e}\big)^{2n}\sqrt{4\pi n}$ et $(n!)^2 \sim \big(\frac ne\big)^{2n}2\pi n$. Donc
> $$\binom{2n}{n} = \frac{(2n)!}{(n!)^2} \sim \frac{4^n\sqrt{4\pi n}}{2\pi n} = \frac{4^n}{\sqrt{\pi n}}, \qquad a_n \sim \frac{\sqrt n}{4^n} \cdot \frac{4^n}{\sqrt{\pi n}} = \frac{1}{\sqrt\pi}.$$
> 4. $\binom{2n+2}{n+1} = \binom{2n}{n}\frac{(2n + 1)(2n + 2)}{(n + 1)^2} = \binom{2n}{n}\frac{2(2n + 1)}{n + 1}$, donc
> $$\frac{a_{n+1}}{a_n} = \sqrt{\frac{n + 1}{n}} \cdot \frac{2(2n + 1)}{4(n + 1)} = \frac{2n + 1}{2\sqrt n\sqrt{n + 1}}.$$
>       Or $\big(\sqrt{n + 1} - \sqrt n\big)^2 = 2n + 1 - 2\sqrt n\sqrt{n + 1}$, d'où la formule.
> 5. Le membre de droite est $> 0$, donc $a_{n+1} > a_n$ : $(a_n)$ est croissante. Une suite croissante est majorée par sa limite : $a_n \leqslant \frac{1}{\sqrt\pi}$.
> 6. Une majoration.
>    - (6.1) $(a + b)^2 - 4ab = (a - b)^2 \geqslant 0$.
>    - (6.2) Avec $a = \sqrt{n + 1}$ et $b = \sqrt n$ : $\big(\sqrt{n + 1} - \sqrt n\big)^2 = \frac{1}{(\sqrt{n + 1} + \sqrt n)^2} \leqslant \frac{1}{4\sqrt{n + 1}\sqrt n}$.
> 7. Vitesse de convergence.
>    - (7.1) Par 4, 5 et 6.2 : $a_{n+1} - a_n = a_n\frac{(\sqrt{n + 1} - \sqrt n)^2}{2\sqrt{n(n + 1)}} \leqslant \frac{1}{\sqrt\pi} \cdot \frac{1}{4\sqrt{n(n + 1)}} \cdot \frac{1}{2\sqrt{n(n + 1)}} = \frac{1}{8n(n + 1)\sqrt\pi}$, et la minoration par $0$ vient de 5.
>    - (7.2) On somme 7.1 de $n = k$ à $p - 1$ ; la somme télescope car $\frac{1}{n(n + 1)} = \frac1n - \frac{1}{n + 1}$ : $0 \leqslant a_p - a_k \leqslant \frac{1}{8\sqrt\pi}\big(\frac1k - \frac1p\big) \leqslant \frac{1}{8k\sqrt\pi}$.
>    - (7.3) On fait $p \to +\infty$ dans 7.2 (passage à la limite dans des inégalités larges).

> [!warning]- À surveiller
> - En 1.2, les deux sommes partent de rangs différents ($k = 1$ pour la minoration de $H_n$, $k = 2$ pour la majoration) : c'est là que se loge le « $1 +$ ».
> - « Outils de terminale » en 2 : pas de série de Riemann, pas de comparaison série-intégrale. La majoration télescopique est la réponse attendue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2013, épreuve 1, problème 1, partie C : développement en série de Engel et applications.** Sujet complet : [[20 - Annales PDF/2013 - Épreuve 1.pdf|2013, épreuve 1]], pages 2 et 3. Pour une suite croissante d'entiers $(a_n)_{n \in \mathbb{N}}$ avec $a_0 \geqslant 2$, on pose $S_n = \sum_{k=0}^n\frac{1}{a_0\cdots a_k}$.

### Exercice 20 ★★★ (annale 2013, épreuve 1, partie C)
1. Démontrer que $(S_n)$ converge, de limite inférieure ou égale à $\frac{1}{a_0 - 1}$. Si $x$ désigne cette limite, on dit que $x$ admet un **développement en série de Engel**, et on note $x = [a_0, \ldots, a_n, \ldots]$.
2. Soit $x \in\, ]0, 1]$. On définit $x_0 = x$ et, pour tout $n \in \mathbb{N}$, $a_n = 1 + E\big(\frac{1}{x_n}\big)$ et $x_{n+1} = a_nx_n - 1$, où $E$ désigne la partie entière.
   - (2.1) Démontrer que les suites $(x_n)$ et $(a_n)$ sont bien définies.
   - (2.2) Démontrer que $(x_n)$ est décroissante.
   - (2.3) Démontrer que $(a_n)$ est croissante et que $a_0 \geqslant 2$.
   - (2.4) Démontrer que pour tout $n \in \mathbb{N}$, $x = S_n + \frac{x_{n+1}}{a_0\cdots a_n}$. En déduire que $x$ admet un développement en série de Engel.
3. On suppose qu'il existe deux suites distinctes croissantes d'entiers $(a_n)$ et $(b_n)$, avec $a_0, b_0 \geqslant 2$ et $[a_0, \ldots, a_n, \ldots] = [b_0, \ldots, b_n, \ldots]$. On pose $n_0 = \min\{n \in \mathbb{N} \mid a_n \neq b_n\}$.
   - (3.1) Démontrer que $[a_{n_0}, a_{n_0+1}, \ldots] = [b_{n_0}, b_{n_0+1}, \ldots]$.
   - (3.2) Démontrer que si $x = [\alpha_0, \ldots, \alpha_n, \ldots]$, alors $\alpha_0x - 1 \leqslant x$, et en déduire que $\alpha_0 = 1 + E\big(\frac1x\big)$.
   - (3.3) En déduire l'unicité du développement en série de Engel d'un réel donné de $]0, 1]$.
4. Déterminer le réel dont le développement en série de Engel est associé à :
   - (4.1) une suite constante égale à $c$ ($c \geqslant 2$) ;
   - (4.2) la suite définie par $a_n = n + 2$ ;
   - (4.3) la suite définie par $a_n = (2n + 1)(2n + 2)$.
5. Déterminer le développement en série de Engel du nombre $\operatorname{ch}(\sqrt2) - 2$.
6. Démontrer que $x \in\, ]0, 1]$ est rationnel si et seulement si la suite $(a_n)$ de son développement en série de Engel est stationnaire. Pour le sens direct, on pourra commencer par effectuer la division euclidienne du dénominateur de $x$ par son numérateur.

> [!tip]- Indication
> 2.1. Montrer par récurrence que $x_n \in\, ]0, 1]$, en utilisant $E(y) \leqslant y < E(y) + 1$.
> 6. Écrire $x_n = \frac{p_n}{q}$ et montrer que $(p_n)$ est une suite décroissante d'entiers strictement positifs.

> [!success]- Corrigé
> 1. $(S_n)$ est croissante. Comme $(a_n)$ est croissante, $a_0\cdots a_k \geqslant a_0^{k+1}$, donc
> $$S_n \leqslant \sum_{k=0}^n\frac{1}{a_0^{k+1}} \leqslant \frac{1/a_0}{1 - 1/a_0} = \frac{1}{a_0 - 1}.$$
>       Croissante et majorée, $(S_n)$ converge, et sa limite est $\leqslant \frac{1}{a_0 - 1}$.
> 2. Le développement existe.
>    - (2.1) Récurrence : si $x_n \in\, ]0, 1]$, $a_n$ est défini et $a_n - 1 = E\big(\frac{1}{x_n}\big) \leqslant \frac{1}{x_n} < a_n$. Donc $a_nx_n > 1$, soit $x_{n+1} > 0$, et $(a_n - 1)x_n \leqslant 1$, soit $x_{n+1} = a_nx_n - 1 \leqslant x_n \leqslant 1$. Ainsi $x_{n+1} \in\, ]0, 1]$.
>    - (2.2) On vient de voir $x_{n+1} \leqslant x_n$.
>    - (2.3) $\frac{1}{x_n}$ croît, donc $E\big(\frac{1}{x_n}\big)$ et $a_n$ croissent. Et $\frac1x \geqslant 1$ donne $a_0 \geqslant 2$.
>    - (2.4) Récurrence. Pour $n = 0$ : $S_0 + \frac{x_1}{a_0} = \frac{1}{a_0} + \frac{a_0x - 1}{a_0} = x$. Si c'est vrai au rang $n$, on remplace $x_{n+1} = \frac{1 + x_{n+2}}{a_{n+1}}$ : $\frac{x_{n+1}}{a_0\cdots a_n} = \frac{1}{a_0\cdots a_{n+1}} + \frac{x_{n+2}}{a_0\cdots a_{n+1}}$, ce qui donne le rang $n + 1$. Enfin $0 < \frac{x_{n+1}}{a_0\cdots a_n} \leqslant \frac{1}{2^{n+1}} \to 0$, donc $S_n \to x$.
> 3. Unicité.
>    - (3.1) Les termes coïncident jusqu'au rang $n_0 - 1$. Avec $P = a_0\cdots a_{n_0-1} = b_0\cdots b_{n_0-1}$ (et $P = 1$ si $n_0 = 0$), on a $\sum_{k \geqslant n_0}\frac{1}{a_0\cdots a_k} = \frac1P[a_{n_0}, \ldots]$. En retranchant les termes communs puis en multipliant par $P$, on obtient l'égalité.
>    - (3.2) $x = \frac{1}{\alpha_0} + \frac{1}{\alpha_0}[\alpha_1, \alpha_2, \ldots]$ et, par 1, $[\alpha_1, \ldots] \leqslant \frac{1}{\alpha_1 - 1} \leqslant \frac{1}{\alpha_0 - 1}$. Donc $x \leqslant \frac{1}{\alpha_0}\big(1 + \frac{1}{\alpha_0 - 1}\big) = \frac{1}{\alpha_0 - 1}$, soit $\alpha_0x - 1 \leqslant x$, c'est-à-dire $\alpha_0 - 1 \leqslant \frac1x$. Par ailleurs $x > \frac{1}{\alpha_0}$ (les termes sont $> 0$), soit $\frac1x < \alpha_0$. Ainsi $\alpha_0 - 1 \leqslant \frac1x < \alpha_0$ : $\alpha_0 - 1 = E\big(\frac1x\big)$.
>    - (3.3) Soit $y$ la valeur commune de 3.1 ; $y \in\, ]0, 1]$ car $y \leqslant \frac{1}{a_{n_0} - 1} \leqslant 1$. Par 3.2 appliqué aux deux écritures de $y$, $a_{n_0} = 1 + E\big(\frac1y\big) = b_{n_0}$ : contradiction avec la définition de $n_0$. Le développement est unique.
> 4. Exemples.
>    - (4.1) $x = \sum_{k \geqslant 0}\frac{1}{c^{k+1}} = \frac{1}{c - 1}$.
>    - (4.2) $a_0\cdots a_k = 2 \cdot 3\cdots(k + 2) = (k + 2)!$, donc $x = \sum_{k \geqslant 0}\frac{1}{(k + 2)!} = e - 2$.
>    - (4.3) $a_0\cdots a_k = 1 \cdot 2 \cdot 3\cdots(2k + 2) = (2k + 2)!$, donc $x = \sum_{k \geqslant 0}\frac{1}{(2k + 2)!} = \operatorname{ch}(1) - 1$.
> 5. $\operatorname{ch}\sqrt2 = \sum_{k \geqslant 0}\frac{2^k}{(2k)!}$ et les deux premiers termes valent $1$ et $1$, donc $\operatorname{ch}\sqrt2 - 2 = \sum_{j \geqslant 0} t_j$ avec $t_j = \frac{2^{j+2}}{(2j + 4)!}$. On a $t_0 = \frac{4}{24} = \frac16$ et
> $$\frac{t_j}{t_{j+1}} = \frac{(2j + 6)(2j + 5)}{2} = (j + 3)(2j + 5).$$
>       Donc $t_j = \frac{1}{a_0\cdots a_j}$ avec $a_n = (n + 2)(2n + 3)$, suite croissante d'entiers, $a_0 = 6$. Comme $\operatorname{ch}\sqrt2 - 2 \approx 0{,}178 \in\, ]0, 1]$, par unicité : $\operatorname{ch}\sqrt2 - 2 = [6, 15, 28, 45, \ldots]$.
> 6. Sens réciproque : si $a_n = c$ pour $n \geqslant N$, alors $x = S_{N-1} + \frac{1}{a_0\cdots a_{N-1}} \cdot \frac{1}{c - 1}$ est rationnel (avec $S_{-1} = 0$).
>
>    Sens direct : soit $x = \frac pq$ avec $p, q \in \mathbb{N}^*$. Par récurrence, $x_n = \frac{p_n}{q}$ avec $p_n \in \mathbb{N}^*$, car $x_{n+1} = \frac{a_np_n - q}{q}$ et $x_{n+1} > 0$. Division euclidienne : $q = (a_n - 1)p_n + r_n$ avec $0 \leqslant r_n < p_n$, car $a_n - 1 = E\big(\frac{q}{p_n}\big)$. Alors $p_{n+1} = a_np_n - q = p_n - r_n \leqslant p_n$.
>    - $(p_n)$ est une suite décroissante d'entiers $\geqslant 1$ : elle est stationnaire, donc $(x_n)$ aussi.
>    - Si $x_{n+1} = x_n$, alors $a_n = 1 + E\big(\frac{1}{x_n}\big) = 1 + E\big(\frac{1}{x_{n+1}}\big) = a_{n+1}$ : $(a_n)$ est stationnaire.
>
>    Par exemple, $\frac37 = [3, 4, 8, 8, 8, \ldots]$.

> [!warning]- À surveiller
> - En 3.2, l'inégalité stricte $x > \frac{1}{\alpha_0}$ est indispensable pour avoir $\frac1x < \alpha_0$ : sans elle, on n'identifie pas la partie entière.
> - En 5, avant de conclure, vérifier les deux conditions : suite **croissante** d'entiers, et $x \in\, ]0, 1]$, pour pouvoir invoquer l'unicité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2018, épreuve 1, partie D : développement dyadique illimité (question X).** Sujet complet : [[20 - Annales PDF/2018 - Épreuve 1.pdf|2018, épreuve 1]], page 4. On note $\mathbb{D}_2 = \big\{\frac{a}{2^n}, a \in \mathbb{Z}, n \in \mathbb{N}\big\}$ l'ensemble des **nombres dyadiques**. On appelle **suite dyadique** toute suite $(a_k)_{k \in \mathbb{N}^*}$ à valeurs dans $\{0, 1\}$. Elle est dite **impropre** s'il existe $m \in \mathbb{N}^*$ tel que $a_k = 1$ pour tout $k \geqslant m$, et **propre** sinon.

### Exercice 21 ★★ (annale 2018, épreuve 1, question X)
Soit $a = (a_k)_{k \in \mathbb{N}^*}$ une suite dyadique.

1. Démontrer que la série de terme général $a_k2^{-k}$ converge. On note $s(a) = \sum_{k=1}^{+\infty} a_k2^{-k}$.
2. Soit $N \in \mathbb{N}$. Que vaut $\sum_{k=N}^{+\infty} 2^{-k}$ ?
3. Vérifier que $s(a) \in [0, 1]$.
4. Montrer que si $a$ est propre, alors $s(a) \in [0, 1[$.
5. Montrer que si $a$ est impropre, alors $s(a)$ est un nombre dyadique.
6. Soit $a$ la suite définie par $a_k = 0$ si $k$ est impair et $a_k = 1$ si $k$ est pair. Montrer que $s(a) = \frac13$.

> [!success]- Corrigé
> 1. $0 \leqslant a_k2^{-k} \leqslant 2^{-k}$ et la série géométrique $\sum 2^{-k}$ converge : convergence par comparaison.
> 2. $\sum_{k=N}^{+\infty} 2^{-k} = \frac{2^{-N}}{1 - 1/2} = 2^{1-N}$.
> 3. $0 \leqslant s(a) \leqslant \sum_{k=1}^{+\infty} 2^{-k} = 1$ (question 2 avec $N = 1$).
> 4. Si $a$ est propre, il existe au moins un $k_0$ avec $a_{k_0} = 0$ (sinon $a$ serait impropre avec $m = 1$). Alors
> $$s(a) \leqslant \sum_{k \neq k_0}2^{-k} = 1 - 2^{-k_0} < 1.$$
> 5. Si $a_k = 1$ pour $k \geqslant m$ : $s(a) = \sum_{k=1}^{m-1}a_k2^{-k} + \sum_{k=m}^{+\infty}2^{-k} = \sum_{k=1}^{m-1}a_k2^{-k} + 2^{1-m}$. C'est une somme finie de nombres dyadiques ; en réduisant au dénominateur $2^{m-1}$, on obtient un élément de $\mathbb{D}_2$.
> 6. $s(a) = \sum_{j=1}^{+\infty}2^{-2j} = \sum_{j=1}^{+\infty}\frac{1}{4^j} = \frac{1/4}{1 - 1/4} = \frac13$.

> [!warning]- À surveiller
> - En 4, pour une suite propre, il y a même une **infinité** de $k$ avec $a_k = 0$ ; un seul suffit pour l'inégalité stricte.
> - Le cas impropre est l'analogue de $0{,}999\ldots = 1$ en base dix : par exemple $0{,}0111\ldots$ (en base deux) $= \frac12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
