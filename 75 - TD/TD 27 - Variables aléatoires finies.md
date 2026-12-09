---
tags: [capes, td]
chapitre: "Exo7, fiche Variables aléatoires discrètes (M. Quinio)"
---

# TD 27 — Variables aléatoires finies

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/15 - Probabilités|Thème 15 — Probabilités]] · même thème : TD 26, TD 28.

**Cours** : [[15 - Notes de cours/15 - Probabilités/03 - Variables aléatoires finies et lois usuelles|Variables aléatoires finies et lois usuelles]] · [[15 - Notes de cours/15 - Probabilités/04 - Espérance, variance et écart-type|Espérance, variance et écart-type]] · fiche Exo7 « Variables aléatoires discrètes » (dossier 30 - Cours gratuits, n° 20).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Variable aléatoire** sur $(\Omega, P)$ fini : une application $X : \Omega \to \mathbb{R}$. Sa **loi** est la donnée des $P(X = x)$ pour $x \in X(\Omega)$ (positifs, de somme $1$).
>
> **Espérance** : $E(X) = \sum_{x \in X(\Omega)}xP(X = x)$.
> - **Linéarité** : $E(aX + bY + c) = aE(X) + bE(Y) + c$, même si $X$ et $Y$ ne sont pas indépendantes ; **positivité** : $X \geqslant 0 \Rightarrow E(X) \geqslant 0$.
> - **Théorème de transfert** : $E\big(g(X)\big) = \sum_xg(x)P(X = x)$.
> - **Indicatrice** : $E(\mathbf{1}_A) = P(A)$. Écrire une variable de comptage comme une somme d'indicatrices est la méthode la plus efficace.
>
> **Variance** : $V(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$ (Koenig-Huygens), $V(aX + b) = a^2V(X)$, écart-type $\sigma(X) = \sqrt{V(X)}$. Si $X$ et $Y$ sont **indépendantes**, $E(XY) = E(X)E(Y)$ et $V(X + Y) = V(X) + V(Y)$.
>
> **Indépendance** : $X$ et $Y$ sont indépendantes si $P(X = x, Y = y) = P(X = x)P(Y = y)$ pour tous $x$, $y$.
>
> **Lois usuelles** :
> - **uniforme** sur $[\![1, n]\!]$ : $P(X = k) = \frac1n$, $E(X) = \frac{n + 1}{2}$, $V(X) = \frac{n^2 - 1}{12}$ ;
> - **Bernoulli** $\mathcal{B}(p)$ : $P(X = 1) = p$, $P(X = 0) = 1 - p$, $E(X) = p$, $V(X) = p(1 - p)$ ;
> - **binomiale** $\mathcal{B}(n, p)$ : nombre de succès dans $n$ épreuves de Bernoulli indépendantes de paramètre $p$ ; $P(X = k) = \binom nkp^k(1 - p)^{n-k}$, $E(X) = np$, $V(X) = np(1 - p)$.
>
> **Inégalités** : **Markov** $P(Y \geqslant a) \leqslant \frac{E(Y)}{a}$ pour $Y \geqslant 0$ et $a > 0$ ; **Bienaymé-Tchebychev** $P\big(|X - E(X)| \geqslant a\big) \leqslant \frac{V(X)}{a^2}$.

## Partie 1 — Échauffement : exercices classiques

*Des exercices de base sur les lois, l'espérance et la variance : chacun illustre une formule des rappels.*

**§ 1 — Lois, espérance, variance**

### Exercice 1 ★
*Exercice classique : déterminer une loi.*

Une variable aléatoire $X$ prend les valeurs $-1$, $0$ et $2$, avec $P(X = 0) = 2P(X = -1)$ et $P(X = 2) = 3P(X = -1)$. Déterminer la loi de $X$, puis $E(X)$, $E(X^2)$ et $V(X)$.

> [!success]- Corrigé
> Avec $a = P(X = -1)$ : $a + 2a + 3a = 1$, donc $a = \frac16$, $P(X = 0) = \frac13$, $P(X = 2) = \frac12$. Puis
> $$E(X) = -\frac16 + 0 + 1 = \frac56, \qquad E(X^2) = \frac16 + 0 + 2 = \frac{13}{6}, \qquad V(X) = \frac{13}{6} - \frac{25}{36} = \frac{53}{36}.$$

> [!warning]- À surveiller
> - $E(X^2)$ se calcule par le théorème de transfert, $\sum x^2P(X = x)$ : on ne remplace pas par $E(X)^2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exercice classique : dés et loi uniforme.*

1. Soit $X$ uniforme sur $[\![1, n]\!]$. Montrer que $E(X) = \frac{n + 1}{2}$ et $V(X) = \frac{n^2 - 1}{12}$. Application au résultat d'un dé équilibré.
2. On lance deux dés équilibrés indépendants ; $S$ est la somme et $M$ le maximum des deux résultats. Calculer $E(S)$ et $V(S)$ sans déterminer la loi de $S$. Déterminer la loi de $M$ en calculant d'abord $P(M \leqslant k)$, puis $E(M)$.

> [!success]- Corrigé
> 1. $E(X) = \frac1n\sum_{k=1}^nk = \frac{n + 1}{2}$ et $E(X^2) = \frac1n\sum_{k=1}^nk^2 = \frac{(n + 1)(2n + 1)}{6}$, donc
> $$V(X) = \frac{(n + 1)(2n + 1)}{6} - \frac{(n + 1)^2}{4} = \frac{(n + 1)(4n + 2 - 3n - 3)}{12} = \frac{n^2 - 1}{12}.$$
>       Pour un dé ($n = 6$) : $E = \frac72$ et $V = \frac{35}{12}$.
> 2. $S = X_1 + X_2$ : par linéarité $E(S) = 7$, et par indépendance $V(S) = 2 \times \frac{35}{12} = \frac{35}{6}$. Pour $M$ : $(M \leqslant k) = (X_1 \leqslant k) \cap (X_2 \leqslant k)$, donc par indépendance $P(M \leqslant k) = \big(\frac k6\big)^2$, et
> $$P(M = k) = P(M \leqslant k) - P(M \leqslant k - 1) = \frac{k^2 - (k - 1)^2}{36} = \frac{2k - 1}{36}.$$
>       Puis $E(M) = \sum_{k=1}^6k\frac{2k - 1}{36} = \frac{2 \times 91 - 21}{36} = \frac{161}{36} \approx 4{,}47$.

> [!warning]- À surveiller
> - Pour un maximum (ou un minimum), passer par la fonction de répartition $P(M \leqslant k)$ : l'événement devient une **intersection**, que l'indépendance factorise.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exercice classique : la loi binomiale.*

Soit $X$ de loi $\mathcal{B}(n, p)$, avec $0 < p < 1$.
1. Calculer $E(X)$ de deux façons : à partir de la loi (avec $k\binom nk = n\binom{n-1}{k-1}$), puis en écrivant $X$ comme une somme de variables de Bernoulli.
2. En déduire $V(X)$, en admettant l'indépendance des variables de Bernoulli.
3. Calculer $E\big(\frac{1}{X + 1}\big)$.

> [!tip]- Indication
> 3. $\frac{1}{k + 1}\binom nk = \frac{1}{n + 1}\binom{n+1}{k+1}$.

> [!success]- Corrigé
> 1. Par la loi :
> $$E(X) = \sum_{k=1}^nk\binom nkp^k(1 - p)^{n-k} = np\sum_{k=1}^n\binom{n-1}{k-1}p^{k-1}(1 - p)^{n-k} = np\big(p + (1 - p)\big)^{n-1} = np.$$
>       Par les indicatrices : $X = X_1 + \cdots + X_n$, où $X_i$ vaut $1$ si la $i$-ième épreuve est un succès. $E(X_i) = p$, donc $E(X) = np$ par linéarité.
> 2. Les $X_i$ sont indépendantes, de variance $p - p^2$ (car $X_i^2 = X_i$) : $V(X) = np(1 - p)$.
> 3. Par transfert, avec l'indication puis $j = k + 1$ :
> $$E\Big(\frac{1}{X + 1}\Big) = \frac{1}{n + 1}\sum_{k=0}^n\binom{n+1}{k+1}p^k(1 - p)^{n-k} = \frac{1}{(n + 1)p}\sum_{j=1}^{n+1}\binom{n+1}{j}p^j(1 - p)^{n+1-j}.$$
>       Par le binôme, la dernière somme vaut $\big(p + (1 - p)\big)^{n+1} - (1 - p)^{n+1}$ (il manque le terme $j = 0$), d'où $E\big(\frac{1}{X + 1}\big) = \frac{1 - (1 - p)^{n+1}}{(n + 1)p}$.

> [!warning]- À surveiller
> - $E\big(\frac{1}{X + 1}\big) \neq \frac{1}{E(X) + 1}$ : l'espérance ne commute qu'avec les fonctions affines.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — La méthode des indicatrices**

### Exercice 4 ★★
*Exercice classique : points fixes d'une permutation.*

Soit $n \geqslant 2$. On choisit une permutation $\sigma$ de $[\![1, n]\!]$ au hasard (équiprobabilité), et on note $N$ son nombre de points fixes. Calculer $E(N)$ et $V(N)$.

> [!tip]- Indication
> $N = \sum_{i=1}^n\mathbf{1}_{A_i}$, où $A_i$ = « $\sigma(i) = i$ ». Pour la variance, développer $N^2$.

> [!success]- Corrigé
> $P(A_i) = \frac{(n - 1)!}{n!} = \frac1n$, donc $E(N) = n \times \frac1n = 1$. Ensuite $N^2 = \sum_i\mathbf{1}_{A_i} + \sum_{i \neq j}\mathbf{1}_{A_i \cap A_j}$, avec $P(A_i \cap A_j) = \frac{(n - 2)!}{n!} = \frac{1}{n(n - 1)}$ pour $i \neq j$. Il y a $n(n - 1)$ couples $(i, j)$ avec $i \neq j$, donc
> $$E(N^2) = 1 + n(n - 1) \cdot \frac{1}{n(n - 1)} = 2, \qquad V(N) = 2 - 1^2 = 1.$$

> [!warning]- À surveiller
> - Les $A_i$ ne sont **pas** indépendants : on ne peut pas additionner les variances. La linéarité de l'espérance, elle, ne demande rien.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Variables aléatoires discrètes » (fic00152, exercices de Martine Quinio) : les exercices sur un univers fini. Les exercices sur la loi de Poisson sont au TD 28.*

**§ A — Loi binomiale**

### Exercice 5 ★
*Exo7, fiche « Variables aléatoires discrètes », exercice 1.*

Une entreprise affranchit au hasard, au tarif urgent, une proportion de $3$ lettres sur $5$, les autres au tarif normal.
1. Quatre lettres sont envoyées à quatre médecins (une chacun). Quelle est la probabilité que : $A$ : « au moins l'un d'entre eux reçoit une lettre au tarif urgent » ; $B$ : « exactement deux médecins sur les quatre reçoivent une lettre au tarif urgent » ?
2. Soit $X$ le nombre de lettres affranchies au tarif urgent parmi $10$ lettres. Quelle est la loi de $X$, son espérance, sa variance ?

> [!success]- Corrigé
> On modélise chaque lettre par une épreuve de Bernoulli de paramètre $\frac35$, les lettres étant indépendantes.
> 1. $P(A) = 1 - \big(\frac25\big)^4 = \frac{609}{625}$ et $P(B) = \binom42\big(\frac35\big)^2\big(\frac25\big)^2 = \frac{216}{625}$.
> 2. $X \sim \mathcal{B}\big(10, \frac35\big)$ : $E(X) = 6$ et $V(X) = 10 \times \frac35 \times \frac25 = \frac{12}{5}$.

> [!warning]- À surveiller
> - Pour invoquer la loi binomiale, citer les trois ingrédients : épreuves de Bernoulli, **même** paramètre, **indépendantes**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★
*Exo7, fiche « Variables aléatoires discrètes », exercices 3 et 5.*

1. Un avion a $20$ places ; $25\,\%$ des clients ayant réservé ne viennent pas. Soit $X$ le nombre de clients qui viennent, parmi $20$ réservations. Quelle est la loi de $X$, son espérance, son écart-type ? Quelle est la probabilité que $X$ soit égal à $15$ ?
2. Un QCM comporte $20$ questions à $4$ réponses, dont une seule exacte. Un candidat répond au hasard à chaque question. Définir une variable aléatoire associée et donner sa loi et son espérance.

> [!success]- Corrigé
> 1. Les clients se décident indépendamment, donc $X$ suit la loi binomiale de paramètres $20$ et $0{,}75$ :
>    - $E(X) = 20 \times 0{,}75 = 15$ et $\sigma(X) = \sqrt{20 \times 0{,}75 \times 0{,}25} \approx 1{,}94$ ;
>    - $P(X = 15) = \binom{20}{15}0{,}75^{15}0{,}25^5 \approx 0{,}202$.
> 2. Le nombre $N$ de bonnes réponses suit $\mathcal{B}\big(20, \frac14\big)$ : $E(N) = 5$.

> [!warning]- À surveiller
> - La valeur la plus probable (ici $15$) n'a qu'une probabilité d'environ $20\,\%$ : « l'espérance » n'est pas « ce qui arrive ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, fiche « Variables aléatoires discrètes », exercice 8.*

D'après des statistiques, une machine tombe en panne dans les $5$ ans avec la probabilité $30\,\%$. Après une panne, elle devient hors d'usage (suite à une panne plus grave) avec la probabilité $75\,\%$ ; sans panne, elle devient hors d'usage avec la probabilité $40\,\%$.
1. Quelle est la probabilité qu'une machine de plus de cinq ans soit hors d'usage ?
2. Quelle est la probabilité qu'une machine hors d'usage n'ait jamais eu de panne ?
3. Soit $X$ le nombre de machines qui tombent en panne au bout de $5$ ans, parmi $10$ machines choisies au hasard. Loi, espérance, variance et écart-type de $X$ ?
4. Calculer $P(X = 5)$.

> [!success]- Corrigé
> 1. Avec $P$ (panne) et $H$ (hors d'usage) : $P(H) = 0{,}3 \times 0{,}75 + 0{,}7 \times 0{,}4 = 0{,}225 + 0{,}28 = 0{,}505$.
> 2. $P_H(\bar P) = \frac{0{,}28}{0{,}505} \approx 0{,}554$.
> 3. $X \sim \mathcal{B}(10; 0{,}3)$ : $E(X) = 3$, $V(X) = 2{,}1$, $\sigma(X) \approx 1{,}45$.
> 4. $P(X = 5) = \binom{10}{5}0{,}3^50{,}7^5 \approx 0{,}103$.

> [!warning]- À surveiller
> - Les machines sont « choisies au hasard » dans une grande population : on assimile les tirages à des tirages indépendants (sinon, ce serait une loi hypergéométrique).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Tirages sans remise**

### Exercice 8 ★★
*Exo7, fiche « Variables aléatoires discrètes », exercices 2 et 4.*

1. On prend au hasard, en même temps, trois ampoules dans un lot de $15$ dont $5$ sont défectueuses. Calculer la probabilité des événements : $A$ : « au moins une ampoule est défectueuse » ; $B$ : « les trois ampoules sont défectueuses » ; $C$ : « exactement une ampoule est défectueuse ».
2. Un oral comporte $100$ sujets ; le candidat en tire trois au sort et choisit celui qu'il traite. Il a révisé $60$ sujets. Quelle est la probabilité qu'il ait révisé les trois sujets tirés ? exactement deux ? aucun ? Définir une variable aléatoire associée, donner sa loi et son espérance.

> [!success]- Corrigé
> 1. Univers : les $\binom{15}{3} = 455$ parties à $3$ éléments, équiprobables. $P(A) = 1 - \frac{\binom{10}{3}}{455} = 1 - \frac{120}{455} = \frac{67}{91}$, $P(B) = \frac{\binom53}{455} = \frac{2}{91}$, $P(C) = \frac{5\binom{10}{2}}{455} = \frac{225}{455} = \frac{45}{91}$.
> 2. Univers : $\binom{100}{3} = 161\,700$ tirages. Trois sujets révisés : $\frac{\binom{60}{3}}{\binom{100}{3}} \approx 0{,}212$ ; exactement deux : $\frac{\binom{60}{2} \times 40}{\binom{100}{3}} \approx 0{,}438$ ; aucun : $\frac{\binom{40}{3}}{\binom{100}{3}} \approx 0{,}061$. Le nombre $R$ de sujets révisés parmi les trois vérifie $P(R = k) = \frac{\binom{60}{k}\binom{40}{3-k}}{\binom{100}{3}}$ pour $k \in [\![0, 3]\!]$ (loi hypergéométrique). Avec des indicatrices (le $i$-ième sujet tiré est révisé avec la probabilité $\frac{60}{100}$) : $E(R) = 3 \times 0{,}6 = 1{,}8$.

> [!warning]- À surveiller
> - Sans remise, les tirages ne sont **pas** indépendants, mais la linéarité de l'espérance s'applique quand même : c'est ce qui donne $E(R)$ sans calcul.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Deux sujets antérieurs à 2022 : loi binomiale et marche aléatoire sur un axe (2015, suite du problème commencé au TD 25), puis les inégalités de Markov et de Bienaymé-Tchebychev (2021).*

**CAPES 2015, épreuve 2, problème 2 : question A.III et partie B (questions I, II et IV).** Sujet complet : [[20 - Annales PDF/2015 - Épreuve 2.pdf|2015, épreuve 2]], pages 7 et 8. Une urne contient une proportion $\theta$ de boules rouges ; on effectue $n$ tirages avec remise et $X$ est le nombre de boules rouges obtenues. Dans la partie B, un point part de l'origine d'un axe gradué ; à chaque étape, on lance une pièce équilibrée : pile, son abscisse augmente de $1$ ; face, elle diminue de $1$. On note $D_n$ le nombre de piles au cours des $n$ premiers lancers et $X_n$ l'abscisse du point après le $n$-ième lancer.

### Exercice 9 ★★ (annale 2015, épreuve 2, A.III et partie B)
1. (A.III) Identifier la loi de $X$ et, en utilisant $k\binom nk = n\binom{n-1}{k-1}$ et la formule du binôme, calculer son espérance.
2. (B.I) Lois.
   - (2.1) Donner la loi de $X_4$.
   - (2.2) Reconnaître la loi de $D_n$.
   - (2.3) Exprimer $X_n$ à l'aide de $D_n$.
   - (2.4) Calculer l'espérance de $X_n$. Interpréter.
3. (B.II) Retours à l'origine.
   - (3.1) Que vaut $P(X_n = 0)$ lorsque $n$ est impair ?
   - (3.2) Calculer $P(X_{2n} = 0)$.
4. (B.IV) Soit $n \in \mathbb{N}^*$ ; on regarde les $2n$ premiers lancers.
   - (4.1) Expliquer pourquoi, après $2n$ lancers, l'abscisse du point est un entier pair compris entre $-2n$ et $2n$.
   - (4.2) Soit $k \in [\![0, n]\!]$. Calculer la probabilité qu'après $2n$ lancers l'abscisse soit égale à $2k$.
   - (4.3) On note $C_n$ le nombre de passages à l'origine entre le premier et le $2n$-ième lancer. Calculer $E(C_n)$ et montrer par récurrence que pour tout $n \geqslant 1$, $E(C_n) = \frac{2n + 1}{4^n}\binom{2n}{n} - 1$. On pourra utiliser la variable $\Omega_k$ égale à $1$ si l'abscisse est nulle après le $k$-ième lancer, et à $0$ sinon.

> [!tip]- Indication
> 4.3. $C_n = \sum_{k=1}^{2n}\Omega_k$, et seuls les $k$ pairs comptent. Pour la récurrence, exprimer $\binom{2n}{n}$ à l'aide de $\binom{2n-2}{n-1}$.

> [!success]- Corrigé
> 1. Les tirages sont indépendants, chacun donne une boule rouge avec la probabilité $\theta$ : $X \sim \mathcal{B}(n, \theta)$. Puis $E(X) = \sum_kk\binom nk\theta^k(1 - \theta)^{n-k} = n\theta\sum_k\binom{n-1}{k-1}\theta^{k-1}(1 - \theta)^{n-k} = n\theta$.
> 2. Lois.
>    - (2.1) Les $16$ suites de $4$ lancers sont équiprobables et $X_4 = (\text{piles}) - (\text{faces})$ : $P(X_4 = -4) = P(X_4 = 4) = \frac{1}{16}$, $P(X_4 = -2) = P(X_4 = 2) = \frac{4}{16}$, $P(X_4 = 0) = \frac{6}{16}$.
>    - (2.2) $D_n \sim \mathcal{B}\big(n, \frac12\big)$.
>    - (2.3) $X_n = D_n - (n - D_n) = 2D_n - n$.
>    - (2.4) $E(X_n) = 2 \cdot \frac n2 - n = 0$ : en moyenne, le point reste à l'origine (la marche est symétrique).
> 3. Retours à l'origine.
>    - (3.1) $X_n = 2D_n - n$ a la parité de $n$ : si $n$ est impair, $X_n \neq 0$ et $P(X_n = 0) = 0$.
>    - (3.2) $P(X_{2n} = 0) = P(D_{2n} = n) = \binom{2n}{n}\frac{1}{4^n}$.
> 4. Les $2n$ premiers lancers.
>    - (4.1) $X_{2n} = 2D_{2n} - 2n$ est pair, et $0 \leqslant D_{2n} \leqslant 2n$ donne $-2n \leqslant X_{2n} \leqslant 2n$.
>    - (4.2) $X_{2n} = 2k \iff D_{2n} = n + k$ : la probabilité vaut $\binom{2n}{n+k}\frac{1}{4^n}$.
>    - (4.3) $C_n = \sum_{k=1}^{2n}\Omega_k$ et $E(\Omega_k) = P(X_k = 0)$, nul pour $k$ impair. Par linéarité, $E(C_n) = \sum_{j=1}^n\binom{2j}{j}\frac{1}{4^j}$. Notons $u_n = \frac{2n + 1}{4^n}\binom{2n}{n} - 1$. Pour $n = 1$ : $u_1 = \frac{3 \times 2}{4} - 1 = \frac12 = E(C_1)$. Comme $\binom{2n}{n} = \frac{2(2n - 1)}{n}\binom{2n-2}{n-1}$, avec $c = \binom{2n-2}{n-1}\frac{1}{4^{n-1}}$ :
> $$u_n - u_{n-1} = c\Big(\frac{(2n + 1)(2n - 1)}{2n} - (2n - 1)\Big) = c\,\frac{2n - 1}{2n} = \binom{2n}{n}\frac{1}{4^n}.$$
>       Donc $u_n$ et $E(C_n)$ ont la même valeur initiale et les mêmes accroissements : $E(C_n) = u_n$ pour tout $n \geqslant 1$.

> [!warning]- À surveiller
> - En 4.3, les $\Omega_k$ ne sont pas indépendantes, mais seule la linéarité de l'espérance sert.
> - Avec la formule de Stirling, $E(C_n) \sim 2\sqrt{\frac n\pi}$ : le nombre moyen de retours à l'origine tend vers l'infini, mais lentement (voir aussi l'annale 2012 du TD 23).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2021, épreuve 1, partie D : inégalités de Markov et de Bienaymé-Tchebychev.** Sujet complet : [[20 - Annales PDF/2021 - Épreuve 1.pdf|2021, épreuve 1]], page 4. On l'énonce ici pour des variables aléatoires sur un univers fini.

### Exercice 10 ★★ (annale 2021, épreuve 1, partie D)
1. **Inégalité de Markov.** Soit $Y$ une variable aléatoire positive. Démontrer que pour tout réel $a > 0$, $P(Y \geqslant a) \leqslant \frac{E(Y)}{a}$. On pourra décomposer $Y(\Omega) = Y_1 \cup Y_2$ avec $Y_1 = \{y \in Y(\Omega),\ y \geqslant a\}$ et $Y_2 = \{y \in Y(\Omega),\ y < a\}$.
2. **Inégalité de Bienaymé-Tchebychev.** Soit $X$ une variable aléatoire. Démontrer que pour tout réel $a > 0$, $P\big(|X - E(X)| \geqslant a\big) \leqslant \frac{V(X)}{a^2}$.
3. *(Application, ajoutée.)* On lance $n$ fois une pièce équilibrée et on note $F_n = \frac{D_n}{n}$ la fréquence de piles. Montrer que $P\big(|F_n - \frac12| \geqslant 0{,}1\big) \leqslant \frac{25}{n}$. À partir de quel $n$ cette borne garantit-elle une probabilité au plus $0{,}05$ ?

> [!success]- Corrigé
> 1. Comme $Y \geqslant 0$, tous les termes de l'espérance sont positifs :
> $$E(Y) = \sum_{y \in Y_1}yP(Y = y) + \sum_{y \in Y_2}yP(Y = y) \geqslant \sum_{y \in Y_1}yP(Y = y) \geqslant a\sum_{y \in Y_1}P(Y = y) = aP(Y \geqslant a).$$
> 2. On applique Markov à $Y = \big(X - E(X)\big)^2 \geqslant 0$ et à $a^2 > 0$ : $(|X - E(X)| \geqslant a) = (Y \geqslant a^2)$, et $E(Y) = V(X)$.
> 3. $D_n \sim \mathcal{B}\big(n, \frac12\big)$, donc $E(F_n) = \frac12$ et $V(F_n) = \frac{1}{n^2} \cdot \frac n4 = \frac{1}{4n}$. Par Bienaymé-Tchebychev, $P\big(|F_n - \frac12| \geqslant 0{,}1\big) \leqslant \frac{1}{4n \times 0{,}01} = \frac{25}{n}$. On a $\frac{25}{n} \leqslant 0{,}05$ dès que $n \geqslant 500$.

> [!warning]- À surveiller
> - Markov exige $Y \geqslant 0$ : c'est ce qui permet de jeter la somme sur $Y_2$.
> - La borne de Bienaymé-Tchebychev est souvent très grossière, mais elle est universelle : c'est l'outil de la loi faible des grands nombres.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
