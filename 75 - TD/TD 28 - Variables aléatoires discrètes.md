---
tags: [capes, td]
chapitre: "Exo7, fiche Variables aléatoires discrètes (M. Quinio) ; CAPES 2019 et 2021"
---

# TD 28 — Variables aléatoires discrètes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/15 - Probabilités|Thème 15 — Probabilités]] · même thème : TD 26, TD 27.

**Cours** : [[15 - Notes de cours/15 - Probabilités/05 - Variables discrètes, lois de Poisson et géométrique|Variables discrètes, lois de Poisson et géométrique]] · TD 23 (séries numériques) pour les outils sur les séries · fiche Exo7 « Variables aléatoires discrètes » (dossier 30 - Cours gratuits, n° 20).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Espace probabilisé** $(\Omega, \mathcal{A}, P)$ : $P(\Omega) = 1$ et $P$ est **$\sigma$-additive**, $P\big(\bigcup_nA_n\big) = \sum_nP(A_n)$ pour des $A_n$ deux à deux incompatibles. Conséquences : continuité croissante et décroissante, probabilités totales avec un système complet **dénombrable**.
>
> **Variable discrète** : $X(\Omega) = \{x_n\}$ est fini ou dénombrable ; sa loi est la donnée des $P(X = x_n)$, positifs et de somme $1$ (une série).
> - **Espérance** : $X$ admet une espérance si la série $\sum x_nP(X = x_n)$ **converge absolument**, et $E(X)$ est sa somme. Linéarité, positivité et transfert restent vrais : $E\big(g(X)\big) = \sum g(x_n)P(X = x_n)$ sous réserve de convergence absolue.
> - Si $X^2$ admet une espérance, $X$ aussi, et $V(X) = E(X^2) - E(X)^2$. On calcule souvent $E\big(X(X - 1)\big)$, puis $E(X^2) = E\big(X(X - 1)\big) + E(X)$.
> - Pour $X$ à valeurs dans $\mathbb{N}$ : $E(X) = \sum_{k \geqslant 0}P(X > k)$ (dans $[0, +\infty]$).
>
> **Outils sur les séries** : pour $|x| < 1$, $\sum_{k \geqslant 0}x^k = \frac{1}{1 - x}$, $\sum_{k \geqslant 1}kx^{k-1} = \frac{1}{(1 - x)^2}$, $\sum_{k \geqslant 2}k(k - 1)x^{k-2} = \frac{2}{(1 - x)^3}$, et $\sum_{k \geqslant 0}\frac{\lambda^k}{k!} = e^\lambda$ pour tout réel $\lambda$.
>
> **Loi géométrique** $\mathcal{G}(p)$, $0 < p < 1$, $q = 1 - p$ : rang du premier succès dans une suite d'épreuves de Bernoulli indépendantes de paramètre $p$.
> - $P(X = k) = pq^{k-1}$ pour $k \in \mathbb{N}^*$, $P(X > k) = q^k$.
> - $E(X) = \frac1p$, $V(X) = \frac{q}{p^2}$.
> - **Sans mémoire** : $P_{(X > m)}(X > m + n) = P(X > n)$. C'est la seule loi à valeurs dans $\mathbb{N}^*$ qui ait cette propriété.
>
> **Loi de Poisson** $\mathcal{P}(\lambda)$, $\lambda > 0$ : $P(X = k) = e^{-\lambda}\frac{\lambda^k}{k!}$ pour $k \in \mathbb{N}$, $E(X) = V(X) = \lambda$.
> - Si $X \sim \mathcal{P}(\lambda)$ et $Y \sim \mathcal{P}(\mu)$ sont indépendantes, $X + Y \sim \mathcal{P}(\lambda + \mu)$.
> - **Approximation** : si $X_n \sim \mathcal{B}(n, p_n)$ avec $np_n \to \lambda$, alors $P(X_n = k) \to e^{-\lambda}\frac{\lambda^k}{k!}$. En pratique, $\mathcal{B}(n, p) \approx \mathcal{P}(np)$ quand $n$ est grand et $p$ petit.

## Partie 1 — Échauffement : exercices classiques

*Des exercices de base sur les variables à valeurs dans $\mathbb{N}$ : chaque calcul d'espérance est une somme de série, dont il faut d'abord justifier la convergence.*

**§ 1 — Lois et espérances par les séries**

### Exercice 1 ★★
*Exercice classique : déterminer une loi, existence de l'espérance.*

1. Déterminer le réel $c$ tel que $P(X = k) = \frac{c}{k(k + 1)}$, pour $k \in \mathbb{N}^*$, définisse une loi de probabilité. La variable $X$ admet-elle une espérance ?
2. Déterminer le réel $c$ tel que $P(Y = k) = c\,\frac{k + 1}{2^k}$, pour $k \in \mathbb{N}$, définisse une loi de probabilité. Montrer que $Y$ admet une espérance et une variance, et les calculer.

> [!tip]- Indication
> 2. Dériver une, deux puis trois fois $\sum_{k \geqslant 0}x^k = \frac{1}{1 - x}$ sur $]-1, 1[$, puis prendre $x = \frac12$.

> [!success]- Corrigé
> 1. $\frac{1}{k(k + 1)} = \frac1k - \frac{1}{k + 1}$, donc $\sum_{k=1}^N\frac{1}{k(k + 1)} = 1 - \frac{1}{N + 1} \to 1$ : il faut $c = 1$. Mais $kP(X = k) = \frac{1}{k + 1}$ est le terme général d'une série divergente : $X$ **n'admet pas d'espérance**.
> 2. Pour $|x| < 1$, en dérivant terme à terme :
> $$\sum_{k \geqslant 0}(k + 1)x^k = \frac{1}{(1 - x)^2}, \qquad \sum_{k \geqslant 1}(k + 1)kx^{k-1} = \frac{2}{(1 - x)^3},$$
>       et
> $$\sum_{k \geqslant 2}(k + 1)k(k - 1)x^{k-2} = \frac{6}{(1 - x)^4}.$$
>       En $x = \frac12$, la première somme vaut $4$ : $c = \frac14$. Toutes ces séries sont à termes positifs et convergent, donc $Y$ et $Y(Y - 1)$ admettent une espérance :
>    - $E(Y) = \frac14\sum_kk(k + 1)\frac{1}{2^k} = \frac14 \times \frac12 \times 16 = 2$ ;
>    - $E\big(Y(Y - 1)\big) = \frac14\sum_k(k + 1)k(k - 1)\frac{1}{2^k} = \frac14 \times \frac14 \times 96 = 6$ ;
>    - $E(Y^2) = 6 + 2 = 8$ et $V(Y) = 8 - 4 = 4$.

> [!warning]- À surveiller
> - Une variable discrète **n'a pas toujours** d'espérance : il faut la convergence (absolue) de la série. Pour une variable positive, il suffit que la série converge.
> - Pour $E(X^2)$, passer par $E\big(X(X - 1)\big)$ : c'est la dérivée seconde qui apparaît naturellement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exercice classique : l'espérance comme somme des queues.*

Soit $X$ une variable aléatoire à valeurs dans $\mathbb{N}$.
1. Montrer que pour tout $n \in \mathbb{N}^*$ :
$$\sum_{k=0}^{n-1}P(X > k) = \sum_{j=1}^njP(X = j) + nP(X > n).$$
2. En déduire que $X$ admet une espérance si et seulement si la série $\sum P(X > k)$ converge, et qu'alors $E(X) = \sum_{k=0}^{+\infty}P(X > k)$.
3. Application : retrouver l'espérance de la loi géométrique $\mathcal{G}(p)$, sachant que $P(X > k) = (1 - p)^k$.

> [!success]- Corrigé
> 1. Pour $0 \leqslant k \leqslant n - 1$, $P(X > k) = \sum_{j=k+1}^nP(X = j) + P(X > n)$. En sommant sur $k$, chaque $P(X = j)$, $1 \leqslant j \leqslant n$, apparaît pour $k = 0, \ldots, j - 1$, donc $j$ fois, et $P(X > n)$ apparaît $n$ fois.
> 2. Si $X$ admet une espérance : $nP(X > n) = \sum_{j > n}nP(X = j) \leqslant \sum_{j > n}jP(X = j)$, reste d'une série convergente, donc $nP(X > n) \to 0$, et le membre de gauche tend vers $E(X)$. Réciproquement, si $\sum P(X > k)$ converge, de somme $S$, l'égalité donne $\sum_{j=1}^njP(X = j) \leqslant S$ : les sommes partielles de cette série à termes positifs sont majorées, elle converge. On revient alors au premier cas.
> 3. $E(X) = \sum_{k \geqslant 0}(1 - p)^k = \frac{1}{1 - (1 - p)} = \frac1p$.

> [!warning]- À surveiller
> - La réciproque utilise le critère des séries à termes **positifs** : sommes partielles majorées $\Rightarrow$ convergence.
> - La formule est souvent la façon la plus rapide de calculer une espérance quand $P(X > k)$ est simple (minimum, temps d'attente).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — La loi géométrique**

### Exercice 3 ★★
*Exercice classique : propriétés de la loi géométrique.*

Soit $X$ de loi $\mathcal{G}(p)$, $0 < p < 1$, et $q = 1 - p$.
1. Calculer $P(X > k)$ pour $k \in \mathbb{N}$, et en déduire que $P_{(X > m)}(X > m + n) = P(X > n)$ pour tous $m$, $n$.
2. Calculer la probabilité que $X$ soit pair. Comparer à $\frac12$.
3. Soient $X_1 \sim \mathcal{G}(p_1)$ et $X_2 \sim \mathcal{G}(p_2)$ indépendantes, et $M = \min(X_1, X_2)$. Calculer $P(M > k)$ et reconnaître la loi de $M$.

> [!success]- Corrigé
> 1. $(X > k)$ : les $k$ premières épreuves sont des échecs, donc $P(X > k) = q^k$ (ou $\sum_{j > k}pq^{j-1} = q^k$). Comme $(X > m + n) \subset (X > m)$, $P_{(X > m)}(X > m + n) = \frac{q^{m+n}}{q^m} = q^n$.
> 2. $P(X \text{ pair}) = \sum_{j \geqslant 1}pq^{2j-1} = \frac{pq}{1 - q^2} = \frac{q}{1 + q}$, car $1 - q^2 = p(1 + q)$. C'est strictement inférieur à $\frac12$ puisque $q < 1$ : la valeur $1$, impaire, est la plus probable.
> 3. $(M > k) = (X_1 > k) \cap (X_2 > k)$, donc par indépendance $P(M > k) = (q_1q_2)^k$. Puis $P(M = k) = P(M > k - 1) - P(M > k) = (1 - q_1q_2)(q_1q_2)^{k-1}$ : $M$ suit la loi géométrique de paramètre $1 - q_1q_2$.

> [!warning]- À surveiller
> - Interprétation de 3 : on mène les deux suites d'épreuves en parallèle ; un « succès » à l'étape $k$, c'est un succès dans l'une au moins, de probabilité $1 - q_1q_2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — La loi de Poisson**

### Exercice 4 ★
*Exercice classique : calculs avec la loi de Poisson.*

Soit $X$ de loi $\mathcal{P}(\lambda)$, $\lambda > 0$.
1. Vérifier que l'on a bien une loi de probabilité, puis calculer $E(X)$, $E\big(X(X - 1)\big)$ et $V(X)$.
2. Calculer la probabilité que $X$ soit pair.
3. Calculer $E\big(\frac{1}{X + 1}\big)$.

> [!success]- Corrigé
> 1. $\sum_ke^{-\lambda}\frac{\lambda^k}{k!} = e^{-\lambda}e^\lambda = 1$. Les séries suivantes sont à termes positifs et convergent :
> $$E(X) = e^{-\lambda}\sum_{k \geqslant 1}\frac{\lambda^k}{(k - 1)!} = \lambda, \qquad E\big(X(X - 1)\big) = e^{-\lambda}\sum_{k \geqslant 2}\frac{\lambda^k}{(k - 2)!} = \lambda^2.$$
>       Donc $E(X^2) = \lambda^2 + \lambda$ et $V(X) = \lambda$.
> 2. $P(X \text{ pair}) = e^{-\lambda}\sum_j\frac{\lambda^{2j}}{(2j)!} = e^{-\lambda}\operatorname{ch}\lambda = \frac{1 + e^{-2\lambda}}{2}$.
> 3. Par transfert : $E\big(\frac{1}{X + 1}\big) = \frac{e^{-\lambda}}{\lambda}\sum_{k \geqslant 0}\frac{\lambda^{k+1}}{(k + 1)!} = \frac{e^{-\lambda}}{\lambda}(e^\lambda - 1) = \frac{1 - e^{-\lambda}}{\lambda}$.

> [!warning]- À surveiller
> - Le décalage d'indice ($k \to k - 1$, $k \to k - 2$) est le geste central : on simplifie $\frac{k}{k!} = \frac{1}{(k - 1)!}$ **après** avoir retiré le terme $k = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exercice classique : somme de deux variables de Poisson indépendantes.*

Soient $X \sim \mathcal{P}(\lambda)$ et $Y \sim \mathcal{P}(\mu)$ indépendantes.
1. Montrer que $X + Y \sim \mathcal{P}(\lambda + \mu)$.
2. Soit $n \in \mathbb{N}$. Déterminer la loi de $X$ sachant $(X + Y = n)$.

> [!success]- Corrigé
> 1. $(X + Y = n) = \bigcup_{k=0}^n(X = k) \cap (Y = n - k)$, union disjointe. Par indépendance :
> $$P(X + Y = n) = \sum_{k=0}^ne^{-\lambda}\frac{\lambda^k}{k!}e^{-\mu}\frac{\mu^{n-k}}{(n - k)!} = \frac{e^{-(\lambda + \mu)}}{n!}\sum_{k=0}^n\binom nk\lambda^k\mu^{n-k} = e^{-(\lambda + \mu)}\frac{(\lambda + \mu)^n}{n!}.$$
> 2. Pour $0 \leqslant k \leqslant n$, avec $t = \frac{\lambda}{\lambda + \mu}$ :
> $$P_{(X + Y = n)}(X = k) = \frac{P(X = k)P(Y = n - k)}{P(X + Y = n)} = \binom nkt^k(1 - t)^{n-k}.$$
>       Sachant $(X + Y = n)$, $X$ suit la loi binomiale $\mathcal{B}(n, t)$.

> [!warning]- À surveiller
> - Sans l'indépendance, on ne peut rien dire de la loi de $X + Y$ ; avec elle, on a toujours la formule de convolution $P(X + Y = n) = \sum_kP(X = k)P(Y = n - k)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exercice classique : la poule et ses œufs.*

Une poule pond un nombre aléatoire $N$ d'œufs, de loi $\mathcal{P}(\lambda)$. Chaque œuf éclot avec la probabilité $p \in ]0, 1[$, indépendamment des autres. Soit $K$ le nombre de poussins.
1. Pour $n \in \mathbb{N}$, déterminer la loi de $K$ sachant $(N = n)$.
2. En déduire la loi de $K$, puis $E(K)$.

> [!success]- Corrigé
> 1. Sachant $(N = n)$, $K$ compte les succès dans $n$ épreuves indépendantes : $K \sim \mathcal{B}(n, p)$, soit $P_{(N = n)}(K = k) = \binom nkp^k(1 - p)^{n-k}$ pour $k \leqslant n$, et $0$ pour $k > n$.
> 2. Les $(N = n)_{n \in \mathbb{N}}$ forment un système complet dénombrable. Par la formule des probabilités totales, avec $q = 1 - p$ :
> $$P(K = k) = \sum_{n \geqslant k}e^{-\lambda}\frac{\lambda^n}{n!}\binom nkp^kq^{n-k} = e^{-\lambda}\frac{(\lambda p)^k}{k!}\sum_{n \geqslant k}\frac{(\lambda q)^{n-k}}{(n - k)!} = e^{-\lambda p}\frac{(\lambda p)^k}{k!}.$$
>       Donc $K \sim \mathcal{P}(\lambda p)$ et $E(K) = \lambda p$.

> [!warning]- À surveiller
> - La formule des probabilités totales avec un système complet **infini** repose sur la $\sigma$-additivité : c'est le principal changement par rapport au TD 27.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exercice classique : approximation de la loi binomiale par la loi de Poisson.*

Soit $\lambda > 0$ et, pour tout $n$, $X_n \sim \mathcal{B}(n, p_n)$ avec $np_n \to \lambda$. Montrer que pour tout $k \in \mathbb{N}$ fixé, $P(X_n = k) \to e^{-\lambda}\frac{\lambda^k}{k!}$.

> [!success]- Corrigé
> Pour $n \geqslant k$ :
> $$P(X_n = k) = \frac{n(n - 1)\cdots(n - k + 1)}{n^k} \times \frac{(np_n)^k}{k!} \times (1 - p_n)^{n-k}.$$
> - Le premier facteur est un produit de $k$ termes (nombre fixé) qui tendent vers $1$ ; le deuxième tend vers $\frac{\lambda^k}{k!}$.
> - $p_n \to 0$, donc $\ln(1 - p_n) \sim -p_n$ et $(n - k)\ln(1 - p_n) \sim -np_n \to -\lambda$ : le troisième facteur tend vers $e^{-\lambda}$.

> [!warning]- À surveiller
> - $k$ est **fixé** : c'est ce qui permet de passer à la limite dans le produit de $k$ facteurs.
> - Ne pas écrire $(1 - p_n)^n \to e^{-\lambda}$ « par la limite usuelle » sans passer par le logarithme et l'équivalent.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Variables aléatoires discrètes » (fic00152, exercices de Martine Quinio) : les exercices qui utilisent la loi de Poisson. Les autres exercices de la fiche sont au TD 27.*

### Exercice 8 ★
*Exo7, fiche « Variables aléatoires discrètes », exercices 7 et 9.*

1. Dans une population, une personne sur cent est centenaire. Quelle est la probabilité de trouver au moins un centenaire parmi $100$ personnes choisies au hasard ? Parmi $200$ personnes ? Faire le calcul exact (loi binomiale) puis avec l'approximation de Poisson.
2. Une population comporte en moyenne une personne mesurant plus de $1{,}90$ m sur $80$. À l'aide d'une loi de Poisson, calculer la probabilité qu'il y ait au moins une personne mesurant plus de $1{,}90$ m parmi $100$ personnes, puis parmi $300$ personnes.
3. Soit $X \sim \mathcal{P}(\lambda)$. Calculer $\frac{P(X = k + 1)}{P(X = k)}$ et en déduire la valeur de $k$ la plus probable. Que se passe-t-il quand $\lambda$ est entier ?

> [!success]- Corrigé
> 1. Le nombre $X$ de centenaires parmi $100$ suit la loi $\mathcal{B}(100\,;\, 0{,}01)$, qu'on approche par $\mathcal{P}(1)$ :
>    - $P(X \geqslant 1) = 1 - 0{,}99^{100} \approx 0{,}634$, et $1 - e^{-1} \approx 0{,}632$ ;
>    - parmi $200$ : $1 - 0{,}99^{200} \approx 0{,}866$, et avec $\mathcal{P}(2)$ : $1 - e^{-2} \approx 0{,}865$.
> 2. Parmi $100$ personnes, $\lambda = \frac{100}{80} = 1{,}25$ : $1 - e^{-1{,}25} \approx 0{,}713$. Parmi $300$, $\lambda = 3{,}75$ : $1 - e^{-3{,}75} \approx 0{,}976$. Les valeurs binomiales exactes sont $0{,}716$ et $0{,}977$.
> 3. $\frac{P(X = k + 1)}{P(X = k)} = \frac{\lambda}{k + 1}$, qui est $> 1$ tant que $k + 1 < \lambda$. Les probabilités croissent jusqu'à $k = \lfloor\lambda\rfloor$, puis décroissent : le mode est $\lfloor\lambda\rfloor$. Si $\lambda$ est entier, $P(X = \lambda - 1) = P(X = \lambda)$ : deux modes. Pour $\mathcal{P}(2)$, $P(X = 1) = P(X = 2) = 2e^{-2} \approx 0{,}271$.

> [!warning]- À surveiller
> - Le corrigé Exo7 annonce $0{,}14$ pour $P(X' = 1) = P(X' = 2)$ : c'est faux, la valeur est $2e^{-2} \approx 0{,}27$.
> - L'approximation est justifiée par $n$ grand et $p$ petit, avec $np$ modéré ; on garde le même paramètre $\lambda = np$ (même espérance).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, fiche « Variables aléatoires discrètes », exercice 6.*

Dans la poste d'un petit village, entre 10 h et 11 h, on admet que deux personnes n'entrent jamais durant la même minute, et que les arrivées sont indépendantes d'une minute à l'autre. La probabilité qu'une personne se présente entre la minute $n$ et la minute $n + 1$ est $p = 0{,}1$.
1. Définir une variable aléatoire adaptée et calculer la probabilité que $3$, $4$, $5$, $6$, $7$, $8$ personnes se présentent au guichet entre 10 h et 11 h.
2. Quelle est la probabilité qu'au moins $10$ personnes se présentent entre 10 h et 11 h ?

> [!success]- Corrigé
> 1. Le nombre $X$ de personnes arrivées compte les succès dans $60$ épreuves de Bernoulli indépendantes : $X \sim \mathcal{B}(60\,;\, 0{,}1)$, qu'on approche par $\mathcal{P}(6)$, de même espérance $6$. Avec $P(X = k) \approx e^{-6}\frac{6^k}{k!}$ :
>    - $k = 3, 4, 5, 6, 7, 8$ : environ $0{,}089$ ; $0{,}134$ ; $0{,}161$ ; $0{,}161$ ; $0{,}138$ ; $0{,}103$ ;
>    - valeurs binomiales exactes : $0{,}084$ ; $0{,}134$ ; $0{,}166$ ; $0{,}169$ ; $0{,}145$ ; $0{,}107$.
> 2. $P(X \geqslant 10) = 1 - \sum_{k=0}^9P(X = k) \approx 0{,}084$ avec la loi de Poisson ($0{,}073$ avec la loi binomiale exacte).

> [!warning]- À surveiller
> - Le corrigé Exo7 écrit $P(X = 3) \simeq 0{,}9\,\%$ : c'est une coquille pour $8{,}9\,\%$.
> - Avec $p = 0{,}1$, l'approximation est grossière (erreur de l'ordre de $0{,}01$) ; on la justifie en découpant l'heure en intervalles de plus en plus petits : à la limite, la loi de Poisson est exacte.
> - Comme $\lambda = 6$ est entier, $P(X = 5) = P(X = 6)$ (exercice précédent).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Deux sujets antérieurs à 2022 : le problème 2 de 2019 (séries, loi géométrique, tir à l'arc, absence de mémoire, taux de panne), puis le problème du collectionneur (2021).*

**CAPES 2019, épreuve 1, problème 2, partie A : quelques études de séries.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], pages 6 et 7. La partie A prépare les calculs d'espérance de toute la suite du problème.

### Exercice 10 ★★ (annale 2019, épreuve 1, problème 2, partie A)
1. (I) Séries géométriques.
   - (1.1) Montrer que pour tout $n \in \mathbb{N}$ et tout réel $x \neq 1$, $\sum_{k=0}^nx^k = \frac{1 - x^{n+1}}{1 - x}$.
   - (1.2) En déduire, pour $n \in \mathbb{N}^*$ et $x \neq 1$, une expression de $\sum_{k=1}^nkx^{k-1}$.
   - (1.3) Soit $x \in ]-1, 1[$. En déduire la convergence de la série $\sum_{n \geqslant 1}nx^{n-1}$ et la valeur de sa somme.
2. (II) Soit $k \in \mathbb{N}$ et la série entière $S_k(x) = \sum_{n=k}^{+\infty}\binom nkx^{n-k}$.
   - (2.1) Calculer le rayon de convergence de $S_k$.
   - (2.2) Montrer que $S_k$ est dérivable sur $]-1, 1[$ et que $S_k' = (k + 1)S_{k+1}$.
   - (2.3) Montrer par récurrence que pour tout $k \in \mathbb{N}$ et tout $x \in ]-1, 1[$, $S_k(x) = \frac{1}{(1 - x)^{k+1}}$.
   - (2.4) Soit $x \in ]-1, 1[$. Justifier la convergence de $\sum_{n \geqslant 1}n^2x^{n-1}$ et montrer que sa somme vaut $\frac{x + 1}{(1 - x)^3}$. On pourra écrire $n^2$ en fonction de $\binom n1$ et $\binom n2$.
3. (III) Soit $p \in ]0, 1[$ et $X$ de loi géométrique de paramètre $p$. Montrer que $X$ et $X^2$ admettent une espérance et les calculer, puis calculer $V(X)$.

> [!success]- Corrigé
> 1. Séries géométriques.
>    - (1.1) $(1 - x)\sum_{k=0}^nx^k = \sum_{k=0}^nx^k - \sum_{k=1}^{n+1}x^k = 1 - x^{n+1}$ (somme télescopique).
>    - (1.2) En dérivant les deux membres, fonctions rationnelles de $x$ :
> $$\sum_{k=1}^nkx^{k-1} = \frac{1 - (n + 1)x^n + nx^{n+1}}{(1 - x)^2}.$$
>    - (1.3) Pour $|x| < 1$, $nx^n \to 0$ et $x^n \to 0$ (croissances comparées), donc les sommes partielles tendent vers $\frac{1}{(1 - x)^2}$.
> 2. La série $S_k$.
>    - (2.1) Le coefficient de $x^m$ est $a_m = \binom{m+k}{k}$, et $\frac{a_{m+1}}{a_m} = \frac{m + k + 1}{m + 1} \to 1$ : par la règle de d'Alembert, $R = 1$.
>    - (2.2) Une série entière est dérivable terme à terme sur son intervalle ouvert de convergence. On obtient $S_k'(x) = \sum_{n \geqslant k+1}(n - k)\binom nkx^{n-k-1}$, et $(n - k)\binom nk = (k + 1)\binom{n}{k+1}$, donc $S_k' = (k + 1)S_{k+1}$.
>    - (2.3) $S_0(x) = \sum_nx^n = \frac{1}{1 - x}$. Si $S_k(x) = (1 - x)^{-(k+1)}$, alors $S_{k+1} = \frac{S_k'}{k + 1} = (1 - x)^{-(k+2)}$.
>    - (2.4) $n^2 = 2\binom n2 + \binom n1$. La série converge absolument ($R = 1$) et
> $$\sum_{n \geqslant 1}n^2x^{n-1} = S_1(x) + 2xS_2(x) = \frac{1}{(1 - x)^2} + \frac{2x}{(1 - x)^3} = \frac{1 + x}{(1 - x)^3}.$$
> 3. Avec $q = 1 - p \in ]0, 1[$, les séries sont à termes positifs et convergent :
>    - $E(X) = p\sum_kkq^{k-1} = \frac{p}{(1 - q)^2} = \frac1p$ ;
>    - $E(X^2) = p\sum_kk^2q^{k-1} = \frac{p(1 + q)}{p^3} = \frac{2 - p}{p^2}$ ;
>    - $V(X) = \frac{2 - p}{p^2} - \frac{1}{p^2} = \frac{1 - p}{p^2}$.

> [!warning]- À surveiller
> - En 2.2, citer le théorème : dérivation terme à terme d'une série entière sur $]-R, R[$ (TD de séries entières). En 1.3, on peut s'en passer grâce à la formule exacte de 1.2.
> - Pour une variable positive, la convergence de la série suffit à l'existence de l'espérance.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 1, problème 2, partie B : une séance de tir à l'arc.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], pages 7 et 8. Deux archers $A_1$ et $A_2$ tirent chacun sur une cible, indépendamment. $A_1$ (resp. $A_2$) touche avec la probabilité $p_1$ (resp. $p_2$), strictement comprise entre $0$ et $1$, et tous les tirs sont indépendants. $X_1$ (resp. $X_2$) est le nombre de tirs nécessaires à $A_1$ (resp. $A_2$) pour toucher sa cible pour la première fois. On note $q_1 = 1 - p_1$ et $q_2 = 1 - p_2$.

### Exercice 11 ★★ (annale 2019, épreuve 1, problème 2, questions IV à X)
1. (IV) Déterminer les valeurs possibles de $X_1$.
2. (V) Pour $i \in \mathbb{N}^*$, $E_i$ est l'événement « $A_1$ touche la cible à son $i$-ième tir ». Exprimer, pour tout $k \in \mathbb{N}^*$, l'événement $(X_1 = k)$ à l'aide des $E_i$.
3. (VI) En déduire la loi de $X_1$.
4. (VII) Absence de mémoire.
   - (4.1) Pour $k \in \mathbb{N}^*$, calculer $P(X_1 > k)$.
   - (4.2) Montrer que pour tous $m$, $n \in \mathbb{N}^*$, $P_{(X_1 > m)}(X_1 > n + m) = P(X_1 > n)$.
5. (VIII) Calculer $P(X_1 = X_2)$.
6. (IX) Calculer $P(X_1 > X_2)$.
7. (X) Que vaut $P(X_2 > X_1)$ ?

> [!success]- Corrigé
> 1. $X_1(\Omega) = \mathbb{N}^*$. L'événement « $A_1$ ne touche jamais » est l'intersection décroissante des $\bar E_1 \cap \cdots \cap \bar E_n$, de probabilités $q_1^n \to 0$ : par continuité décroissante, il est de probabilité nulle.
> 2. $(X_1 = k) = \bar E_1 \cap \cdots \cap \bar E_{k-1} \cap E_k$.
> 3. Par indépendance des tirs, $P(X_1 = k) = q_1^{k-1}p_1$ : $X_1 \sim \mathcal{G}(p_1)$.
> 4. Absence de mémoire.
>    - (4.1) $(X_1 > k) = \bar E_1 \cap \cdots \cap \bar E_k$, donc $P(X_1 > k) = q_1^k$.
>    - (4.2) $(X_1 > n + m) \subset (X_1 > m)$, donc la probabilité conditionnelle vaut $\frac{q_1^{n+m}}{q_1^m} = q_1^n = P(X_1 > n)$.
> 5. $(X_1 = X_2) = \bigcup_k(X_1 = k) \cap (X_2 = k)$, union disjointe dénombrable. Par $\sigma$-additivité et indépendance :
> $$P(X_1 = X_2) = \sum_{k \geqslant 1}p_1p_2(q_1q_2)^{k-1} = \frac{p_1p_2}{1 - q_1q_2}.$$
> 6. De même, en conditionnant par la valeur de $X_2$ :
> $$P(X_1 > X_2) = \sum_{k \geqslant 1}P(X_2 = k)P(X_1 > k) = \sum_{k \geqslant 1}p_2q_2^{k-1}q_1^k = \frac{p_2q_1}{1 - q_1q_2}.$$
> 7. Par symétrie des rôles, $P(X_2 > X_1) = \frac{p_1q_2}{1 - q_1q_2}$. Vérification : $p_1p_2 + p_2q_1 + p_1q_2 = p_2 + p_1q_2 = 1 - q_1q_2$, la somme des trois probabilités vaut bien $1$.

> [!warning]- À surveiller
> - En 5 et 6, l'union est **infinie** : on invoque la $\sigma$-additivité, pas l'additivité finie.
> - La vérification de la question 7 est un réflexe à avoir : les trois événements forment un système complet.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 1, problème 2, question XI : une deuxième expérience.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], pages 7 et 8. L'archer $A_1$ tire jusqu'à ce qu'il touche sa cible, et $X_1$ est le nombre de tirs effectués. Si $X_1$ prend la valeur $n$, l'archer $A_2$ effectue ensuite $n$ tirs dans les mêmes conditions. $G$ est le nombre de fois où $A_2$ touche sa cible. On suppose $p_1 = p_2 = p$, et $q = 1 - p$.

### Exercice 12 ★★★ (annale 2019, épreuve 1, problème 2, question XI)
1. Soient $n \in \mathbb{N}^*$ et $k \in \mathbb{N}$. Déterminer $P_{(X_1 = n)}(G = k)$, en distinguant les cas $k > n$ et $k \leqslant n$.
2. Montrer que pour tout $k \in \mathbb{N}^*$ :
$$P(G = k) = q^{k-1}p^{k+1}\sum_{n=k}^{+\infty}\binom nkq^{2n-2k}.$$
3. En utilisant la partie A, montrer que pour tout $k \in \mathbb{N}^*$, $P(G = k) = \Big(\frac{q}{1 + q}\Big)^{k-1}\frac{1}{(1 + q)^2}$.
4. Montrer que $G$ admet une espérance et que celle-ci vaut $1$. Interpréter ce résultat.

> [!success]- Corrigé
> 1. Sachant $(X_1 = n)$, $G$ compte les succès de $n$ tirs indépendants de probabilité $p$ : $P_{(X_1 = n)}(G = k) = \binom nkp^kq^{n-k}$ si $k \leqslant n$, et $0$ si $k > n$.
> 2. Formule des probabilités totales avec le système complet $(X_1 = n)_{n \geqslant 1}$ ; seuls les $n \geqslant k$ comptent :
> $$P(G = k) = \sum_{n \geqslant k}pq^{n-1}\binom nkp^kq^{n-k} = p^{k+1}\sum_{n \geqslant k}\binom nkq^{2n-k-1},$$
>       et $2n - k - 1 = (k - 1) + (2n - 2k)$.
> 3. La somme vaut $S_k(q^2) = \frac{1}{(1 - q^2)^{k+1}}$ (partie A, avec $0 < q^2 < 1$). Comme $1 - q^2 = p(1 + q)$ :
> $$P(G = k) = \frac{q^{k-1}p^{k+1}}{p^{k+1}(1 + q)^{k+1}} = \Big(\frac{q}{1 + q}\Big)^{k-1}\frac{1}{(1 + q)^2}.$$
> 4. Avec $x = \frac{q}{1 + q} \in \big]0, \frac12\big[$, la série $\sum k\,x^{k-1}$ converge (partie A), et ses termes sont positifs :
> $$E(G) = \frac{1}{(1 + q)^2}\sum_{k \geqslant 1}kx^{k-1} = \frac{1}{(1 + q)^2} \times \frac{1}{(1 - x)^2} = \frac{(1 + q)^2}{(1 + q)^2} = 1.$$
>       Interprétation : $A_2$ tire en moyenne $E(X_1) = \frac1p$ fois et touche à chaque tir avec la probabilité $p$, donc touche en moyenne $p \times \frac1p = 1$ fois.

> [!warning]- À surveiller
> - $P(G = 0)$ n'est pas donné par la formule de la question 3 : elle vaut $\sum_npq^{n-1}q^n = \frac{q}{1 + q}$, et on vérifie que le total fait $1$.
> - L'interprétation « $\frac1p$ tirs, $p$ succès par tir » est intuitive ; la justifier en toute rigueur demande une espérance conditionnelle (formule de Wald), hors programme.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 1, problème 2, partie C : une variable discrète sans mémoire.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], page 8. Soit $Y$ une variable aléatoire à valeurs dans $\mathbb{N}$ telle que $P(Y \geqslant n) > 0$ pour tout $n \in \mathbb{N}$. On suppose $Y$ **sans mémoire** : pour tous $m$, $n \in \mathbb{N}$, $P_{(Y \geqslant m)}(Y \geqslant n + m) = P(Y \geqslant n)$. On pose $p = P(Y = 0)$ et $q = 1 - p$.

### Exercice 13 ★★ (annale 2019, épreuve 1, problème 2, partie C)
1. (XII) Montrer que $P(Y \geqslant 1) = q$. En déduire que $0 < q \leqslant 1$.
2. (XIII) Montrer que pour tous $m$, $n \in \mathbb{N}$, $P(Y \geqslant n + m) = P(Y \geqslant m)P(Y \geqslant n)$.
3. (XIV) Pour $n \in \mathbb{N}$, on pose $u_n = P(Y \geqslant n)$.
   - (3.1) Montrer que la suite $(u_n)$ est géométrique et préciser sa raison.
   - (3.2) Exprimer $P(Y \geqslant n)$ en fonction de $n$ et de $q$.
   - (3.3) Montrer que $P(Y = n) = P(Y \geqslant n) - P(Y \geqslant n + 1)$.
   - (3.4) En déduire que $P(Y = n) = q^np$ pour tout $n \in \mathbb{N}$.
   - (3.5) En déduire que $q \neq 1$.
4. (XV) Reconnaître la loi de $Y + 1$.
5. (XVI) Conclure : $Y$ est sans mémoire si et seulement si $Y + 1$ suit une loi géométrique de paramètre $p \in ]0, 1[$.

> [!success]- Corrigé
> 1. $P(Y \geqslant 1) = 1 - P(Y = 0) = q$, et $q > 0$ par hypothèse ($n = 1$) ; $q \leqslant 1$ car c'est une probabilité.
> 2. $(Y \geqslant n + m) \subset (Y \geqslant m)$, donc $P(Y \geqslant n + m) = P(Y \geqslant m)P_{(Y \geqslant m)}(Y \geqslant n + m) = P(Y \geqslant m)P(Y \geqslant n)$.
> 3. La suite $(u_n)$.
>    - (3.1) Avec $m = 1$ : $u_{n+1} = u_1u_n = qu_n$. La suite est géométrique de raison $q$.
>    - (3.2) $u_0 = P(Y \geqslant 0) = 1$, donc $P(Y \geqslant n) = q^n$.
>    - (3.3) $(Y \geqslant n)$ est la réunion disjointe de $(Y = n)$ et de $(Y \geqslant n + 1)$.
>    - (3.4) $P(Y = n) = q^n - q^{n+1} = q^n(1 - q) = q^np$.
>    - (3.5) Si $q = 1$, alors $p = 0$ et $P(Y = n) = 0$ pour tout $n$. Or $\sum_nP(Y = n) = 1$ ($\sigma$-additivité) : contradiction.
> 4. $P(Y + 1 = k) = P(Y = k - 1) = pq^{k-1}$ pour $k \in \mathbb{N}^*$, avec $p \in ]0, 1[$ ($p > 0$ car $q \neq 1$, $p < 1$ car $q > 0$) : $Y + 1 \sim \mathcal{G}(p)$.
> 5. Le sens direct vient d'être établi. Réciproquement, si $Y + 1 \sim \mathcal{G}(p)$, alors $P(Y \geqslant n) = P(Y + 1 > n) = q^n > 0$, et
> $$P_{(Y \geqslant m)}(Y \geqslant n + m) = \frac{q^{n+m}}{q^m} = q^n = P(Y \geqslant n).$$

> [!warning]- À surveiller
> - Attention au décalage : ici $Y$ est à valeurs dans $\mathbb{N}$ et la condition porte sur $Y \geqslant n$ ; dans la partie B, $X_1$ est à valeurs dans $\mathbb{N}^*$ et la condition porte sur $X_1 > n$. Les deux énoncés se correspondent par $X_1 = Y + 1$.
> - C'est l'analogue discret de la caractérisation des lois exponentielles parmi les lois continues.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 1, problème 2, partie D : taux de panne d'une variable discrète.** Sujet complet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], pages 8 et 9. Soit $Z$ une variable aléatoire à valeurs dans $\mathbb{N}$ telle que $P(Z \geqslant n) > 0$ pour tout $n \in \mathbb{N}$. Le **taux de panne** de $Z$ à l'instant $n$ est $\lambda_n = P_{(Z \geqslant n)}(Z = n)$.

### Exercice 14 ★★★ (annale 2019, épreuve 1, problème 2, partie D)
1. (XVII) Premières propriétés.
   - (1.1) Montrer que pour tout $n \in \mathbb{N}$, $1 - \lambda_n = \frac{P(Z \geqslant n + 1)}{P(Z \geqslant n)}$.
   - (1.2) Vérifier que $0 \leqslant \lambda_n < 1$ pour tout $n$.
   - (1.3) Montrer que pour tout $n \in \mathbb{N}^*$, $P(Z \geqslant n) = \prod_{k=0}^{n-1}(1 - \lambda_k)$.
2. (XVIII) Les séries des taux de panne.
   - (2.1) Montrer que pour tout $n \in \mathbb{N}^*$, $\sum_{k=0}^{n-1}P(Z = k) = 1 - P(Z \geqslant n)$.
   - (2.2) En déduire que $P(Z \geqslant n)$ tend vers $0$ quand $n \to +\infty$.
   - (2.3) Quelle est la nature de la série $\sum_{n \geqslant 0}\ln(1 - \lambda_n)$ ?
   - (2.4) Que dire alors de la nature de la série $\sum_{n \geqslant 0}\lambda_n$ ?
3. (XIX) On suppose qu'il existe un réel $c$ tel que $\lambda_n = c$ pour tout $n \in \mathbb{N}$.
   - (3.1) Montrer que $0 \leqslant c < 1$.
   - (3.2) Exprimer $P(Z \geqslant n)$ en fonction de $c$ et de $n$.
   - (3.3) Montrer que $c$ est non nul.
   - (3.4) En déduire une caractérisation des variables aléatoires ayant un taux de panne constant.

> [!success]- Corrigé
> 1. Premières propriétés.
>    - (1.1) $(Z \geqslant n)$ est la réunion disjointe de $(Z = n)$ et de $(Z \geqslant n + 1)$, donc $1 - \lambda_n = P_{(Z \geqslant n)}(Z \geqslant n + 1)$. Comme $(Z \geqslant n + 1) \subset (Z \geqslant n)$, cela vaut $\frac{P(Z \geqslant n + 1)}{P(Z \geqslant n)}$.
>    - (1.2) $\lambda_n \geqslant 0$ est une probabilité, et $1 - \lambda_n > 0$ car $P(Z \geqslant n + 1) > 0$.
>    - (1.3) Produit télescopique : $\prod_{k=0}^{n-1}\frac{P(Z \geqslant k + 1)}{P(Z \geqslant k)} = \frac{P(Z \geqslant n)}{P(Z \geqslant 0)} = P(Z \geqslant n)$.
> 2. Les séries des taux de panne.
>    - (2.1) $(Z < n)$ est la réunion disjointe des $(Z = k)$, $0 \leqslant k \leqslant n - 1$, et c'est le contraire de $(Z \geqslant n)$.
>    - (2.2) La série $\sum P(Z = k)$ converge vers $1$ ($\sigma$-additivité, $Z$ à valeurs dans $\mathbb{N}$), donc $P(Z \geqslant n) \to 0$.
>    - (2.3) $\sum_{k=0}^{n-1}\ln(1 - \lambda_k) = \ln P(Z \geqslant n) \to -\infty$ : la série diverge.
>    - (2.4) Si $(\lambda_n)$ ne tend pas vers $0$, la série $\sum\lambda_n$ diverge grossièrement. Si $\lambda_n \to 0$, alors $-\ln(1 - \lambda_n) \sim \lambda_n$, et ces séries à termes positifs ont même nature : $\sum\lambda_n$ diverge. Dans tous les cas, $\sum\lambda_n$ **diverge**.
> 3. Taux de panne constant.
>    - (3.1) C'est 1.2.
>    - (3.2) Par 1.3, $P(Z \geqslant n) = (1 - c)^n$, aussi pour $n = 0$.
>    - (3.3) Si $c = 0$, $P(Z \geqslant n) = 1$ pour tout $n$, ce qui contredit 2.2.
>    - (3.4) $P(Z = n) = (1 - c)^n - (1 - c)^{n+1} = c(1 - c)^n$ : $Z + 1 \sim \mathcal{G}(c)$. Réciproquement, si $Z + 1 \sim \mathcal{G}(c)$, alors $\lambda_n = \frac{c(1 - c)^n}{(1 - c)^n} = c$. Les variables à taux de panne constant sont donc celles pour lesquelles $Z + 1$ suit une loi géométrique, c'est-à-dire, par la partie C, les variables sans mémoire.

> [!warning]- À surveiller
> - En 2.4, l'équivalent ne s'applique que si $\lambda_n \to 0$ : il faut traiter l'autre cas à part.
> - La règle « des séries à termes positifs équivalentes ont même nature » demande des termes de **signe constant** : ici $-\ln(1 - \lambda_n) \geqslant 0$ et $\lambda_n \geqslant 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2021, épreuve 1, partie E : le problème du collectionneur.** Sujet complet : [[20 - Annales PDF/2021 - Épreuve 1.pdf|2021, épreuve 1]], pages 5 et 6. Soit $n \geqslant 3$. Chaque tablette de chocolat contient une vignette représentant l'un de $n$ animaux, et chaque animal a la même probabilité d'apparaître, indépendamment d'une tablette à l'autre. Un collectionneur achète des tablettes jusqu'à posséder les $n$ animaux. Pour $k \in [\![1, n]\!]$, $T_k$ est le nombre d'achats effectués au moment où la collection comporte pour la première fois $k$ animaux différents. $Z_k$ est le nombre d'achats effectués entre le moment où la collection comporte pour la première fois $k - 1$ animaux différents et celui où elle en comporte $k$.

On admet les résultats des parties précédentes du sujet :
- $H_n = \sum_{k=1}^n\frac1k \sim \ln n$ ;
- la suite $B_n = \sum_{k=1}^n\frac{1}{k^2}$ croît vers $\frac{\pi^2}{6}$ ;
- l'espérance et la variance de la loi géométrique, et l'inégalité de Bienaymé-Tchebychev (TD 27).

### Exercice 15 ★★★ (annale 2021, épreuve 1, partie E)
1. (XXI) Quelle variable aléatoire modélise le nombre d'achats nécessaires pour obtenir toute la collection ?
2. (XXII) Déterminer la loi de $T_1$.
3. (XXIII) Les temps d'attente.
   - (3.1) Soit $q \geqslant 2$ un entier. Calculer la probabilité que le collectionneur obtienne toujours le même animal au cours de ses $q$ premiers achats.
   - (3.2) En déduire que pour tout $q \geqslant 1$, $P(T_2 > q) = \frac{1}{n^{q-1}}$.
   - (3.3) En déduire la loi de $T_2$.
   - (3.4) On suppose que la collection contient $100$ animaux. Calculer le nombre minimal d'achats pour que la probabilité d'obtenir deux animaux différents soit supérieure ou égale à $0{,}99$.
   - (3.5) Justifier que $Z_1 = T_1$ et que $Z_k = T_k - T_{k-1}$ pour $k \geqslant 2$.
   - (3.6) En déduire, pour $k \geqslant 2$, une expression de $T_k$ en fonction des $Z_i$.
   - (3.7) Montrer que $Z_k$ suit une loi géométrique dont on précisera le paramètre. En déduire l'espérance et la variance de $Z_k$.
   - (3.8) En déduire que $E(T_n) = \sum_{k=1}^n\frac nk = nH_n$.
   - (3.9) Donner un équivalent de $E(T_n)$ quand $n \to +\infty$.
4. (XXIV) On admet que les variables $Z_1, \ldots, Z_n$ sont mutuellement indépendantes.
   - (4.1) Exprimer $V(T_n)$ en fonction de $n$, $B_n$ et $H_n$.
   - (4.2) En déduire que $V(T_n) \leqslant \frac{n^2\pi^2}{6}$.
5. (XXV) Montrer que pour tout réel $\lambda > 0$ :
$$P\big(|T_n - E(T_n)| \geqslant \lambda n\ln n\big) \leqslant \frac{\pi^2}{6\lambda^2(\ln n)^2}.$$
6. (XXVI) Déterminer un entier $n_0$ tel que pour tout $n \geqslant n_0$, $P(T_n \geqslant nH_n + n\ln n) \leqslant 0{,}01$.

> [!tip]- Indication
> 3.7. Une fois $k - 1$ animaux obtenus, chaque achat apporte un animal nouveau avec la probabilité $\frac{n - k + 1}{n}$.
> 4.1. Pour $X \sim \mathcal{G}(p)$, écrire $V(X) = \frac{1 - p}{p^2} = \frac{1}{p^2} - \frac1p$.

> [!success]- Corrigé
> 1. C'est $T_n$.
> 2. Le premier achat donne toujours un animal : $T_1 = 1$, $P(T_1 = 1) = 1$.
> 3. Les temps d'attente.
>    - (3.1) Le premier achat est quelconque ; chacun des $q - 1$ suivants redonne le même animal avec la probabilité $\frac1n$, indépendamment : la probabilité vaut $\frac{1}{n^{q-1}}$.
>    - (3.2) Pour $q \geqslant 2$, $(T_2 > q)$ est exactement l'événement de 3.1. Pour $q = 1$, $P(T_2 > 1) = 1 = \frac{1}{n^0}$, car $T_2 \geqslant 2$.
>    - (3.3) $T_2(\Omega) = \{2, 3, \ldots\}$ et pour $q \geqslant 2$ :
> $$P(T_2 = q) = P(T_2 > q - 1) - P(T_2 > q) = \Big(\frac1n\Big)^{q-2}\Big(1 - \frac1n\Big).$$
>       Autrement dit, $T_2 - 1 \sim \mathcal{G}\big(1 - \frac1n\big)$.
>    - (3.4) $P(T_2 \leqslant q) = 1 - \frac{1}{100^{q-1}} \geqslant 0{,}99 \iff 100^{q-1} \geqslant 100 \iff q \geqslant 2$. Deux achats suffisent : la probabilité vaut alors exactement $0{,}99$.
>    - (3.5) Au départ, la collection est vide : $Z_1$ compte les achats jusqu'au premier animal, c'est $T_1$. Pour $k \geqslant 2$, $Z_k$ est la durée entre les instants $T_{k-1}$ et $T_k$.
>    - (3.6) Par télescopage, $T_k = Z_1 + Z_2 + \cdots + Z_k$.
>    - (3.7) Une fois $k - 1$ animaux obtenus, les achats sont indépendants et chacun apporte un animal nouveau avec la probabilité $p_k = \frac{n - k + 1}{n}$. $Z_k$ est le rang du premier succès : $Z_k \sim \mathcal{G}(p_k)$. Donc $E(Z_k) = \frac{n}{n - k + 1}$ et $V(Z_k) = \frac{1 - p_k}{p_k^2} = \frac{n(k - 1)}{(n - k + 1)^2}$.
>    - (3.8) Par linéarité, avec $j = n - k + 1$ : $E(T_n) = \sum_{k=1}^n\frac{n}{n - k + 1} = \sum_{j=1}^n\frac nj = nH_n$.
>    - (3.9) $E(T_n) = nH_n \sim n\ln n$.
> 4. La variance.
>    - (4.1) Par indépendance, $V(T_n) = \sum_kV(Z_k) = \sum_k\Big(\frac{1}{p_k^2} - \frac{1}{p_k}\Big)$. Avec $j = n - k + 1$ :
> $$V(T_n) = \sum_{j=1}^n\Big(\frac{n^2}{j^2} - \frac nj\Big) = n^2B_n - nH_n.$$
>    - (4.2) $B_n \leqslant \frac{\pi^2}{6}$ (suite croissante de limite $\frac{\pi^2}{6}$) et $nH_n \geqslant 0$.
> 5. Comme $n \geqslant 3$, $\ln n > 0$. Bienaymé-Tchebychev avec $a = \lambda n\ln n$, puis 4.2 :
> $$P\big(|T_n - E(T_n)| \geqslant \lambda n\ln n\big) \leqslant \frac{V(T_n)}{\lambda^2n^2(\ln n)^2} \leqslant \frac{\pi^2}{6\lambda^2(\ln n)^2}.$$
> 6. Comme $E(T_n) = nH_n$, l'événement $(T_n \geqslant nH_n + n\ln n)$ est inclus dans $\big(|T_n - E(T_n)| \geqslant n\ln n\big)$. Avec $\lambda = 1$, sa probabilité est au plus $\frac{\pi^2}{6(\ln n)^2}$.
>       Cette borne est $\leqslant 0{,}01$ dès que $\ln n \geqslant \frac{10\pi}{\sqrt6} \approx 12{,}83$, soit $n \geqslant 371\,573$ : $n_0 = 371\,573$ convient.

> [!warning]- À surveiller
> - En 3.7, le paramètre dépend de $k$ : $p_1 = 1$ (loi certaine) et $p_n = \frac1n$, d'où des attentes de plus en plus longues pour les derniers animaux.
> - Bienaymé-Tchebychev donne un $n_0$ très grand : l'inégalité est grossière, mais la question demande seulement **un** entier qui convienne.
> - Ce qu'il faut retenir : $T_n$ est concentré autour de $n\ln n$ (pour $n = 100$, environ $519$ achats en moyenne).

- [ ] Fait
- [ ] Refait sans regarder (J+3)
