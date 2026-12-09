---
tags: [capes, td]
chapitre: "Exo7, fiche Dénombrements (J.-L. Rouget)"
---

# TD 25 — Dénombrement

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/14 - Dénombrement|Thème 14 — Dénombrement]] · en partie : TD 2.

**Cours** : [[15 - Notes de cours/14 - Dénombrement/01 - Cardinaux, listes et combinaisons|Cardinaux, listes et combinaisons]] · [[15 - Notes de cours/14 - Dénombrement/02 - Formule du binôme|Formule du binôme]]. Les premiers exercices de dénombrement (mini-exercices du livre et fiche Exo7 « Dénombrement ») sont au TD 2.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Principes** : si $A$ et $B$ sont finis et disjoints, $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B$ ; $\operatorname{Card}(A \times B) = \operatorname{Card} A \times \operatorname{Card} B$ ; deux ensembles en bijection ont le même cardinal.
> - $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B - \operatorname{Card}(A \cap B)$, et pour trois ensembles on ajoute $\operatorname{Card}(A \cap B \cap C)$ après avoir retranché les trois intersections deux à deux (formule du crible).
> - $\operatorname{Card}(\complement_E A) = \operatorname{Card} E - \operatorname{Card} A$ : compter le contraire est souvent plus simple (« au moins un »).
>
> **Listes et combinaisons** (avec $\operatorname{Card} E = n$) :
> - **$p$-listes** (applications de $[\![1, p]\!]$ dans $E$) : $n^p$ ;
> - **$p$-listes d'éléments distincts** (injections) : $n(n - 1)\cdots(n - p + 1) = \frac{n!}{(n - p)!}$ pour $p \leqslant n$ ; **permutations** de $E$ : $n!$ ;
> - **parties à $p$ éléments** (combinaisons) : $\binom np = \frac{n!}{p!\,(n - p)!}$ ; toutes les parties : $2^n$.
>
> **Coefficients binomiaux** : $\binom np = \binom{n}{n-p}$, **Pascal** $\binom{n}{p-1} + \binom np = \binom{n+1}{p}$, et $p\binom np = n\binom{n-1}{p-1}$.
>
> **Binôme de Newton** (dans un anneau commutatif, ou pour $a$ et $b$ qui commutent) : $(a + b)^n = \sum_{k=0}^n\binom nka^kb^{n-k}$. En particulier $\sum_k\binom nk = 2^n$ et $\sum_k(-1)^k\binom nk = 0$ pour $n \geqslant 1$.
>
> **Méthode** : décrire précisément l'objet compté (ordonné ou non ? répétitions permises ?), puis le construire étape par étape (principe multiplicatif) ou le mettre en bijection avec un ensemble connu.

## Partie 1 — Échauffement : exercices classiques

*Des exercices de base, à savoir faire vite et proprement : chacun illustre une formule des rappels.*

**§ 1 — Principes de base**

### Exercice 1 ★
*Exercice classique : formule du crible.*

Combien d'entiers de $[\![1, 1000]\!]$ sont divisibles par $2$, par $3$ ou par $5$ ?

> [!success]- Corrigé
> Soient $A_2$, $A_3$, $A_5$ les ensembles d'entiers de $[\![1, 1000]\!]$ divisibles par $2$, $3$, $5$. Le nombre de multiples de $d$ dans $[\![1, 1000]\!]$ est $E\big(\frac{1000}{d}\big)$, et $A_2 \cap A_3$ est l'ensemble des multiples de $6$ (car $2$ et $3$ sont premiers entre eux), etc. Par la formule du crible :
> $$\operatorname{Card}(A_2 \cup A_3 \cup A_5) = (500 + 333 + 200) - (166 + 100 + 66) + 33 = 734.$$

> [!warning]- À surveiller
> - $A_2 \cap A_3$ est l'ensemble des multiples de $\operatorname{ppcm}(2, 3) = 6$ : pour des entiers non premiers entre eux (par exemple $4$ et $6$), c'est le ppcm, pas le produit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exercices classiques : listes, listes d'éléments distincts, anagrammes.*

1. Combien y a-t-il de codes à $4$ chiffres (de $0000$ à $9999$) ? Combien ont leurs quatre chiffres distincts ? Combien ont au moins deux chiffres égaux ?
2. Combien le mot ANAGRAMME a-t-il d'anagrammes (mots de $9$ lettres, ayant un sens ou non, formés avec les mêmes lettres) ?
3. Combien l'entier $360$ a-t-il de diviseurs positifs ?

> [!tip]- Indication
> 2. Choisir d'abord les places des trois A, puis celles des deux M, puis placer les quatre lettres restantes.

> [!success]- Corrigé
> 1. Ce sont des $4$-listes de $\{0, \ldots, 9\}$ : $10^4 = 10\,000$ codes. Chiffres distincts : $10 \times 9 \times 8 \times 7 = 5040$. Au moins deux chiffres égaux (le contraire) : $10\,000 - 5040 = 4960$.
> 2. Places des trois A : $\binom93$ ; places des deux M parmi les $6$ restantes : $\binom62$ ; les $4$ lettres N, G, R, E (toutes distinctes) dans les $4$ places restantes : $4!$. Total : $84 \times 15 \times 24 = 30\,240$, ce qui vaut aussi $\frac{9!}{3!\,2!}$.
> 3. $360 = 2^3 \times 3^2 \times 5$. Un diviseur positif s'écrit de manière unique $2^a3^b5^c$ avec $0 \leqslant a \leqslant 3$, $0 \leqslant b \leqslant 2$, $0 \leqslant c \leqslant 1$ : il y en a $4 \times 3 \times 2 = 24$.

> [!warning]- À surveiller
> - Pour les anagrammes, la formule $\frac{9!}{3!\,2!}$ vient de ce que permuter les trois A entre eux (ou les deux M) donne le même mot : $9!$ compte chaque mot $3!\,2!$ fois.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exercice classique : combinaisons.*

Un groupe compte $6$ femmes et $5$ hommes. On veut former un comité de $4$ personnes.
1. Combien y a-t-il de comités possibles ?
2. Combien comptent au moins deux femmes ? Faire le calcul de deux façons.

> [!success]- Corrigé
> 1. Un comité est une partie à $4$ éléments d'un ensemble à $11$ éléments : $\binom{11}{4} = 330$.
> 2. Par cas selon le nombre de femmes (exactement $2$, $3$ ou $4$) :
> $$\binom62\binom52 + \binom63\binom51 + \binom64 = 150 + 100 + 15 = 265.$$
>       Par le contraire (au plus une femme) : $330 - \binom54 - \binom61\binom53 = 330 - 5 - 60 = 265$.

> [!warning]- À surveiller
> - L'erreur classique : « choisir $2$ femmes, puis $2$ personnes quelconques parmi les $9$ restantes », soit $\binom62\binom92 = 540$. Un comité à $3$ femmes est alors compté **trois fois** (selon les deux femmes choisies en premier).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exercice classique : formule du binôme.*

1. Déterminer le coefficient de $x^5$ dans le développement de $(2 - x)^9$.
2. Calculer $\sum_{k=0}^n\binom nk2^k$ et $\sum_{k=0}^n\binom nk(-2)^k3^{n-k}$.
3. Montrer que $\binom{2n}{n}$ est le plus grand des coefficients $\binom{2n}{k}$, $0 \leqslant k \leqslant 2n$, et que $\binom{2n}{n} \geqslant \frac{4^n}{2n + 1}$.

> [!tip]- Indication
> 3. Comparer $\binom{2n}{k+1}$ et $\binom{2n}{k}$ en calculant leur quotient.

> [!success]- Corrigé
> 1. $(2 - x)^9 = \sum_{k=0}^9\binom9k(-x)^k2^{9-k}$ : le coefficient de $x^5$ est $\binom95(-1)^52^4 = -126 \times 16 = -2016$.
> 2. $\sum_k\binom nk2^k1^{n-k} = (2 + 1)^n = 3^n$, et $\sum_k\binom nk(-2)^k3^{n-k} = (-2 + 3)^n = 1$.
> 3. $\frac{\binom{2n}{k+1}}{\binom{2n}{k}} = \frac{2n - k}{k + 1}$, qui est $\geqslant 1$ si et seulement si $k \leqslant n - \frac12$, c'est-à-dire $k \leqslant n - 1$. Les coefficients croissent jusqu'à $k = n$, puis décroissent (par symétrie) : $\binom{2n}{n}$ est le plus grand. Comme la somme des $2n + 1$ coefficients vaut $2^{2n} = 4^n$, le plus grand vaut au moins la moyenne : $\binom{2n}{n} \geqslant \frac{4^n}{2n + 1}$.

> [!warning]- À surveiller
> - Bien repérer qui joue le rôle de $a$ et de $b$, avec leur signe : dans $(2 - x)^9$, c'est $(-x)^k$, et le signe vient de $(-1)^k$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Bijections et récurrences**

### Exercice 5 ★★
*Exercice classique : applications croissantes.*

Soient $p, n \in \mathbb{N}^*$.
1. Combien y a-t-il d'applications **strictement** croissantes de $[\![1, p]\!]$ dans $[\![1, n]\!]$ ?
2. Montrer que $f \mapsto g$, avec $g(i) = f(i) + i - 1$, est une bijection des applications croissantes (au sens large) de $[\![1, p]\!]$ dans $[\![1, n]\!]$ sur les applications strictement croissantes de $[\![1, p]\!]$ dans $[\![1, n + p - 1]\!]$. En déduire leur nombre.

> [!success]- Corrigé
> 1. Une application strictement croissante est déterminée par son image, qui est une partie à $p$ éléments de $[\![1, n]\!]$ ; réciproquement, une telle partie, rangée dans l'ordre croissant, définit une unique application strictement croissante. Il y en a $\binom np$ (et $0$ si $p > n$).
> 2. Si $f$ est croissante, $g(i + 1) - g(i) = f(i + 1) - f(i) + 1 \geqslant 1$ : $g$ est strictement croissante, et $1 \leqslant g(i) \leqslant n + p - 1$. Inversement, si $g$ est strictement croissante à valeurs dans $[\![1, n + p - 1]\!]$, alors $f(i) = g(i) - i + 1$ est croissante (car $g(i + 1) - g(i) \geqslant 1$), avec $f(1) = g(1) \geqslant 1$ et $f(p) = g(p) - p + 1 \leqslant n$. Les deux constructions sont réciproques l'une de l'autre. Par 1, il y a $\binom{n + p - 1}{p}$ applications croissantes.

> [!warning]- À surveiller
> - Pour prouver qu'une application est bijective, exhiber la réciproque **et** vérifier qu'elle arrive dans le bon ensemble (ici les bornes $1$ et $n$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exercice classique : une suite de Fibonacci.*

Pour $n \geqslant 1$, on note $u_n$ le nombre de parties de $[\![1, n]\!]$ ne contenant pas deux entiers consécutifs (la partie vide compte). Calculer $u_1$, $u_2$, montrer que $u_{n+2} = u_{n+1} + u_n$, et en déduire $u_{10}$.

> [!success]- Corrigé
> $u_1 = 2$ ($\varnothing$ et $\{1\}$) et $u_2 = 3$ ($\varnothing$, $\{1\}$, $\{2\}$). Soit $A$ une partie de $[\![1, n + 2]\!]$ sans entiers consécutifs.
> - Si $n + 2 \notin A$, $A$ est une partie de $[\![1, n + 1]\!]$ sans entiers consécutifs : $u_{n+1}$ possibilités.
> - Si $n + 2 \in A$, alors $n + 1 \notin A$, et $A \setminus \{n + 2\}$ est une partie quelconque de $[\![1, n]\!]$ sans entiers consécutifs : $u_n$ possibilités.
>
> Les deux cas sont disjoints, donc $u_{n+2} = u_{n+1} + u_n$. On obtient $2, 3, 5, 8, 13, 21, 34, 55, 89, 144$ : $u_{10} = 144$. Avec la suite de Fibonacci ($F_1 = F_2 = 1$), $u_n = F_{n+2}$.

> [!warning]- À surveiller
> - Dans un raisonnement par cas, vérifier que les cas sont **disjoints** et **couvrent** toutes les situations, et que chaque correspondance est bien une bijection.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Dénombrements » (fic00095, exercices de Jean-Louis Rouget), sans les exercices déjà faits au TD 2.*

**§ A — Compter**

### Exercice 7 ★
*Exo7, fiche « Dénombrements », exercice 4.*

Combien y a-t-il de nombres à $5$ chiffres où $0$ figure une seule fois ?

> [!success]- Corrigé
> Le premier chiffre d'un nombre à $5$ chiffres n'est pas $0$. On choisit la place du $0$ parmi les positions $2$ à $5$ ($4$ choix), puis les $4$ autres chiffres dans $\{1, \ldots, 9\}$ ($9^4$ choix). Total : $4 \times 9^4 = 26\,244$.

> [!warning]- À surveiller
> - « Nombre à $5$ chiffres » : de $10\,000$ à $99\,999$, le premier chiffre est non nul. C'est la contrainte qui fait $4$ places au lieu de $5$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, fiche « Dénombrements », exercice 8.*

De combien de façons peut-on payer $100$ euros avec des pièces de $10$, $20$ et $50$ centimes ?

> [!tip]- Indication
> En unités de $10$ centimes, on cherche le nombre de triplets $(a, b, c) \in \mathbb{N}^3$ tels que $a + 2b + 5c = 1000$. Fixer $c$, puis distinguer $c$ pair et $c$ impair.

> [!success]- Corrigé
> On compte les $(a, b, c) \in \mathbb{N}^3$ avec $a + 2b + 5c = 1000$. Pour $c$ fixé ($0 \leqslant c \leqslant 200$), $a$ est déterminé par $b$, et $b$ décrit $[\![0, E(\frac{1000 - 5c}{2})]\!]$.
> - $c = 2m$, $0 \leqslant m \leqslant 100$ : $b \leqslant 500 - 5m$, soit $501 - 5m$ choix ; total $101 \times 501 - 5 \times 5050 = 25\,351$.
> - $c = 2m + 1$, $0 \leqslant m \leqslant 99$ : $b \leqslant E\big(\frac{995 - 10m}{2}\big) = 497 - 5m$, soit $498 - 5m$ choix ; total $100 \times 498 - 5 \times 4950 = 25\,050$.
>
> Il y a $25\,351 + 25\,050 = 50\,401$ façons.

> [!warning]- À surveiller
> - Bien compter les bornes : $b$ va de $0$ à $N$, ce qui fait $N + 1$ valeurs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, fiche « Dénombrements », exercices 11 et 12.*

1. Soit $(P)$ un polygone convexe à $n$ sommets ($n \geqslant 3$). Combien a-t-il de diagonales ? En combien de points distincts des sommets se coupent-elles au maximum ?
2. On donne $n$ droites du plan, deux à deux non parallèles et trois à trois non concourantes. Déterminer le nombre $P(n)$ de régions délimitées par ces droites.
3. On donne $n$ plans de l'espace, deux à deux non parallèles, trois à trois non concourants en une droite, et quatre à quatre non concourants en un point. Déterminer le nombre $Q(n)$ de régions délimitées par ces plans.

> [!tip]- Indication
> 2. Quand on ajoute la $(n + 1)$-ième droite, elle est coupée en $n + 1$ morceaux par les $n$ autres, et chaque morceau coupe une région en deux.

> [!success]- Corrigé
> 1. Les segments joignant deux sommets sont au nombre de $\binom n2$, dont $n$ côtés : $\binom n2 - n = \frac{n(n - 3)}{2}$ diagonales. Deux diagonales se coupent à l'intérieur si et seulement si leurs quatre extrémités sont distinctes et alternées ; quatre sommets donnés définissent exactement un tel point (l'intersection des diagonales du quadrilatère convexe qu'ils forment). Il y a donc au plus $\binom n4$ points d'intersection, avec égalité si trois diagonales ne sont jamais concourantes.
> 2. $P(0) = 1$. La $(n + 1)$-ième droite coupe les $n$ autres en $n$ points distincts, qui la découpent en $n + 1$ morceaux ; chacun partage une région en deux. Donc $P(n + 1) = P(n) + n + 1$, et
> $$P(n) = 1 + \sum_{k=1}^nk = 1 + n + \binom n2 = \frac{n^2 + n + 2}{2}.$$
> 3. $Q(0) = 1$. Le $(n + 1)$-ième plan est coupé par les $n$ autres selon $n$ droites qui vérifient les hypothèses de la question 2 dans ce plan : il est découpé en $P(n)$ morceaux, chacun partageant une région de l'espace en deux. Donc $Q(n + 1) = Q(n) + P(n)$, et
> $$Q(n) = 1 + \sum_{k=0}^{n-1}P(k) = 1 + n + \binom n2 + \binom n3 = \frac{n^3 + 5n + 6}{6}.$$

> [!warning]- À surveiller
> - En 2 et 3, pour sommer, la formule $\sum_{k=0}^{n-1}\binom k2 = \binom n3$ (Pascal itéré, ou « crosse de hockey ») évite les calculs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, fiche « Dénombrements », exercices 2 et 3.*

1. Combien y a-t-il de partitions d'un ensemble à $pq$ éléments en $p$ classes ayant chacune $q$ éléments ?
2. **Combinaisons avec répétitions.** Soient $n \geqslant 1$ et $k \geqslant 0$. Montrer que le nombre de solutions $(x_1, \ldots, x_n) \in \mathbb{N}^n$ de l'équation $x_1 + \cdots + x_n = k$ est $\binom{n + k - 1}{k}$.

> [!tip]- Indication
> 1. Compter d'abord les suites $(A_1, \ldots, A_p)$ de parties disjointes à $q$ éléments (partitions « ordonnées »).
> 2. Coder une solution par une suite de $k$ étoiles et $n - 1$ barres.

> [!success]- Corrigé
> 1. Partitions ordonnées $(A_1, \ldots, A_p)$ : $\binom{pq}{q}$ choix pour $A_1$, puis $\binom{pq - q}{q}$ pour $A_2$, etc. :
> $$\binom{pq}{q}\binom{pq - q}{q}\cdots\binom qq = \frac{(pq)!}{(q!)^p}.$$
>       Chaque partition (non ordonnée) correspond à $p!$ partitions ordonnées (l'ordre des classes) : il y en a $\frac{(pq)!}{(q!)^p\,p!}$.
> 2. À une solution, on associe le mot formé de $x_1$ étoiles, une barre, $x_2$ étoiles, une barre, …, $x_n$ étoiles : un mot de longueur $n + k - 1$ contenant $k$ étoiles et $n - 1$ barres. C'est une bijection (on retrouve les $x_i$ en comptant les étoiles entre les barres). Un tel mot est déterminé par les places des $k$ étoiles : $\binom{n + k - 1}{k}$.
>
>    (C'est aussi le nombre d'applications croissantes de la Partie 1 : avec $p = k$, compter les valeurs prises.)

> [!warning]- À surveiller
> - En 1, oublier de diviser par $p!$ est l'erreur classique : les classes d'une partition ne sont pas numérotées.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Démonstrations combinatoires**

### Exercice 11 ★★★
*Exo7, fiche « Dénombrements », exercice 1 (questions 2 et 3).*

Trouver une démonstration combinatoire (en comptant de deux façons) des identités :
1. $k\binom nk = n\binom{n-1}{k-1}$, pour $1 \leqslant k \leqslant n$ ;
2. $\binom{2n}{n} = \sum_{k=0}^n\binom nk^2$ (formule de Vandermonde).

> [!tip]- Indication
> 1. Compter les couples $(A, x)$ où $A$ est une partie à $k$ éléments de $[\![1, n]\!]$ et $x \in A$ (un comité et son président).
> 2. Compter les parties à $n$ éléments d'un ensemble formé de $n$ boules blanches et $n$ boules noires, selon le nombre de blanches.

> [!success]- Corrigé
> 1. Soit $\mathcal{C}$ l'ensemble des couples $(A, x)$ avec $A \subset [\![1, n]\!]$, $\operatorname{Card} A = k$ et $x \in A$.
>    - On choisit $A$ ($\binom nk$ façons) puis $x \in A$ ($k$ façons) : $\operatorname{Card}\mathcal{C} = k\binom nk$.
>    - On choisit $x$ ($n$ façons) puis $A \setminus \{x\}$, partie à $k - 1$ éléments de $[\![1, n]\!] \setminus \{x\}$ ($\binom{n-1}{k-1}$ façons) : $\operatorname{Card}\mathcal{C} = n\binom{n-1}{k-1}$.
> 2. Soit $E = B \cup N$ avec $B$, $N$ disjoints de cardinal $n$. Une partie $X$ à $n$ éléments de $E$ contient $k$ éléments de $B$ et $n - k$ de $N$, pour un unique $k \in [\![0, n]\!]$. Pour $k$ fixé, il y a $\binom nk\binom{n}{n-k} = \binom nk^2$ telles parties. En sommant sur $k$ (cas disjoints) : $\binom{2n}{n} = \sum_k\binom nk^2$.

> [!warning]- À surveiller
> - Une démonstration combinatoire doit décrire **un** ensemble précis et le compter de deux manières correctes : chaque manière doit être justifiée (bijection ou principe multiplicatif).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★★
*Exo7, fiche « Dénombrements », exercice 9.*

1. Soit $E$ un ensemble fini et $A_1, \ldots, A_n$ des parties de $E$. Admettre (ou démontrer par récurrence) la **formule du crible** :
$$\operatorname{Card}\Big(\bigcup_{i=1}^nA_i\Big) = \sum_{k=1}^n(-1)^{k-1}\sum_{1 \leqslant i_1 < \cdots < i_k \leqslant n}\operatorname{Card}(A_{i_1} \cap \cdots \cap A_{i_k}).$$
2. Combien y a-t-il de permutations $\sigma$ de $[\![1, n]\!]$ sans point fixe ($\sigma(i) \neq i$ pour tout $i$) ? Ce sont les **dérangements**. On pourra noter $A_i$ l'ensemble des permutations qui fixent $i$.
3. **Problème des chapeaux.** $n$ personnes laissent leur chapeau au vestiaire et en reprennent un au hasard en partant. Montrer que la probabilité qu'aucune ne reprenne le sien tend vers $\frac1e$.

> [!success]- Corrigé
> 1. Par récurrence sur $n$, en appliquant la formule pour deux ensembles à $\big(A_1 \cup \cdots \cup A_n\big) \cup A_{n+1}$, puis l'hypothèse de récurrence aux parties $A_i \cap A_{n+1}$.
> 2. Les permutations ayant au moins un point fixe forment $A_1 \cup \cdots \cup A_n$. Pour $i_1 < \cdots < i_k$, $A_{i_1} \cap \cdots \cap A_{i_k}$ est l'ensemble des permutations fixant $i_1, \ldots, i_k$ : elles permutent librement les $n - k$ autres éléments, il y en a $(n - k)!$. Il y a $\binom nk$ choix de $\{i_1, \ldots, i_k\}$. Donc
> $$\operatorname{Card}\Big(\bigcup A_i\Big) = \sum_{k=1}^n(-1)^{k-1}\binom nk(n - k)! = \sum_{k=1}^n(-1)^{k-1}\frac{n!}{k!},$$
>       et le nombre de dérangements est $D_n = n! - \operatorname{Card}\big(\bigcup A_i\big) = n!\sum_{k=0}^n\frac{(-1)^k}{k!}$. Par exemple $D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$.
> 3. Les $n!$ répartitions des chapeaux sont équiprobables, donc la probabilité cherchée est $\frac{D_n}{n!} = \sum_{k=0}^n\frac{(-1)^k}{k!} \to e^{-1}$ (série exponentielle en $x = -1$). Elle vaut déjà $0{,}3679$ à $10^{-4}$ près dès $n = 7$.

> [!warning]- À surveiller
> - En 2, « au moins un point fixe » est une **union** : c'est elle que le crible calcule, puis on passe au complémentaire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★★
*Exo7, fiche « Dénombrements », exercices 5 et 13.*

1. **Anniversaires.** Quelle est la probabilité $p_n$ que, dans un groupe de $n$ personnes choisies au hasard, deux au moins aient le même anniversaire (année de $365$ jours, dates équiprobables) ? On admet que $p_{23} \approx 0{,}507$ et $p_{22} \approx 0{,}476$ ; justifier que $p_n \geqslant \frac12$ pour tout $n \geqslant 23$.
2. **Partitions en $k$ classes.** Soit $P_n^k$ le nombre de partitions d'un ensemble à $n$ éléments en $k$ classes (non vides). Montrer que $P_n^k = P_{n-1}^{k-1} + kP_{n-1}^k$ pour $2 \leqslant k \leqslant n - 1$, et dresser le tableau des $P_n^k$ pour $1 \leqslant k, n \leqslant 5$. Exprimer le nombre de surjections d'un ensemble à $n$ éléments sur un ensemble à $p$ éléments à l'aide de $P_n^p$.

> [!success]- Corrigé
> 1. L'univers est l'ensemble des $n$-listes de dates : $365^n$ issues équiprobables. Le contraire, « toutes les dates distinctes », compte $365 \times 364 \times \cdots \times (365 - n + 1)$ issues (pour $n \leqslant 365$). Donc
> $$p_n = 1 - \frac{365 \times 364 \times \cdots \times (365 - n + 1)}{365^n} = 1 - \prod_{i=0}^{n-1}\Big(1 - \frac{i}{365}\Big).$$
>       Le produit décroît avec $n$ (chaque facteur est $\leqslant 1$), donc $p_n$ croît : pour $n \geqslant 23$, $p_n \geqslant p_{23} > \frac12$ (et $p_n = 1$ pour $n > 365$).
> 2. Soit $x$ un élément fixé de l'ensemble $E$ à $n$ éléments. Dans une partition de $E$ en $k$ classes :
>    - soit $\{x\}$ est une classe : le reste est une partition de $E \setminus \{x\}$ en $k - 1$ classes, $P_{n-1}^{k-1}$ cas ;
>    - soit $x$ est dans une classe d'au moins deux éléments : en retirant $x$, on obtient une partition de $E \setminus \{x\}$ en $k$ classes, et on retrouve la partition de départ en choisissant la classe de $x$ ($k$ choix) : $kP_{n-1}^k$ cas.
>
>    Tableau (ligne $n$, colonnes $k = 1, \ldots, 5$) : $n = 1$ : $1$ ; $n = 2$ : $1, 1$ ; $n = 3$ : $1, 3, 1$ ; $n = 4$ : $1, 7, 6, 1$ ; $n = 5$ : $1, 15, 25, 10, 1$. Une surjection de $E$ sur $F$ ($\operatorname{Card} F = p$) est déterminée par la partition de $E$ en ses $p$ fibres non vides, puis par une bijection entre ces $p$ classes et $F$ : il y en a $p!\,P_n^p$.

> [!warning]- À surveiller
> - En 1, l'équiprobabilité porte sur les **listes** de dates (les personnes sont distinctes), pas sur les ensembles de dates.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Un sujet antérieur à 2022 : les coefficients binomiaux vus comme des nombres de chemins dans un arbre (2015). La suite de ce problème (loi binomiale, marche aléatoire) est dans le TD de probabilités.*

**CAPES 2015, épreuve 2, problème 2, partie A : coefficients binomiaux et arbres (questions I et II).** Sujet complet : [[20 - Annales PDF/2015 - Épreuve 2.pdf|2015, épreuve 2]], pages 6 et 7. Une urne contient des boules rouges et des boules noires. On effectue $n$ tirages avec remise ($n \in \mathbb{N}^*$) ; on attribue à chaque tirage la valeur $0$ (boule noire, échec) ou $1$ (boule rouge, succès). L'expérience se modélise par un arbre à $2^n$ chemins : ce sont les $n$-uplets à composantes dans $\{0, 1\}$. Par exemple, si $n = 4$, $(0, 0, 1, 0)$ est l'un des $16$ chemins.

### Exercice 14 ★★ (annale 2015, épreuve 2, partie A)
1. On suppose $n = 4$.
   - (1.1) Écrire la liste des $16$ chemins.
   - (1.2) Parmi ces chemins, combien contiennent exactement deux fois l'élément $1$ ?
   - (1.3) Parmi les chemins contenant exactement deux fois l'élément $1$, combien contiennent $1$ à la première place ? à la deuxième ? à la troisième ? à la quatrième ?
2. On revient au cas général et on se donne $k \in [\![0, n]\!]$. Dans les questions 2.1 à 2.3, pour $p \in [\![0, n]\!]$, $\binom np$ est défini comme au lycée : c'est le nombre de chemins de l'arbre à $n$ tirages réalisant exactement $p$ succès. On n'utilise pas l'expression par factorielles.
   - (2.1) Démontrer que $\binom nk = \binom{n}{n-k}$.
   - (2.2) On suppose $k \neq 0$. En exprimant de deux manières le nombre de $(n + 1)$-uplets contenant $k$ fois l'élément $1$, démontrer que $\binom{n}{k-1} + \binom nk = \binom{n+1}{k}$.
   - (2.3) Pour $1 \leqslant k \leqslant n$, on veut démontrer que $k\binom nk = n\binom{n-1}{k-1}$. On considère une matrice $A$ à $n$ colonnes dont chacune des $\binom nk$ lignes est l'un des chemins à $k$ succès et $n - k$ échecs.
      - (a) Calculer la somme des éléments d'une ligne de $A$.
      - (b) Soit $j \in [\![1, n]\!]$. Que représente la somme des éléments de la $j$-ième colonne de $A$ ?
      - (c) Conclure.
   - (2.4) Dans l'enseignement supérieur, $\binom np$ est le nombre de parties à $p$ éléments d'un ensemble à $n$ éléments.
      - (a) Justifier la cohérence de cette définition avec celle du lycée.
      - (b) Démontrer que $\binom nk = \frac{n!}{k!\,(n - k)!}$.
      - (c) Retrouver par le calcul les résultats des questions 2.2 et 2.3.

> [!tip]- Indication
> 2.2. Distinguer selon la dernière composante du $(n + 1)$-uplet.
> 2.4.b. Compter de deux façons les $k$-listes d'éléments distincts de $[\![1, n]\!]$.

> [!success]- Corrigé
> 1. Le cas $n = 4$.
>    - (1.1) $0000$, $0001$, $0010$, $0011$, $0100$, $0101$, $0110$, $0111$, $1000$, $1001$, $1010$, $1011$, $1100$, $1101$, $1110$, $1111$ (on écrit $0010$ pour $(0, 0, 1, 0)$).
>    - (1.2) Six chemins : $0011$, $0101$, $0110$, $1001$, $1010$, $1100$.
>    - (1.3) Trois à chaque place : par exemple, à la première place, $1001$, $1010$, $1100$ (le second $1$ occupe l'une des trois autres places).
> 2. Cas général.
>    - (2.1) Échanger les $0$ et les $1$ est une bijection (involutive) de l'ensemble des chemins à $k$ succès sur celui des chemins à $n - k$ succès.
>    - (2.2) Un $(n + 1)$-uplet à $k$ fois l'élément $1$ se termine soit par $1$ (ses $n$ premières composantes contiennent alors $k - 1$ fois $1$ : $\binom{n}{k-1}$ cas), soit par $0$ (elles contiennent $k$ fois $1$ : $\binom nk$ cas). Ces cas sont disjoints et on compte les $\binom{n+1}{k}$ uplets.
>    - (2.3) (a) Chaque ligne contient $k$ fois $1$ : sa somme vaut $k$. (b) La somme de la colonne $j$ est le nombre de chemins à $k$ succès ayant un $1$ en position $j$ ; en supprimant cette composante, on obtient une bijection avec les chemins de longueur $n - 1$ à $k - 1$ succès : elle vaut $\binom{n-1}{k-1}$. (c) La somme de tous les coefficients de $A$, calculée par lignes puis par colonnes, donne $k\binom nk = n\binom{n-1}{k-1}$.
>    - (2.4) (a) À un chemin, on associe l'ensemble des positions de ses $1$ : c'est une bijection entre les chemins à $p$ succès et les parties à $p$ éléments de $[\![1, n]\!]$. Les deux définitions donnent le même nombre. (b) Il y a $n(n - 1)\cdots(n - k + 1) = \frac{n!}{(n - k)!}$ listes de $k$ éléments distincts ; chaque partie à $k$ éléments donne $k!$ telles listes (ses rangements). Donc $\frac{n!}{(n - k)!} = k!\binom nk$. (c) $\binom{n}{k-1} + \binom nk = \frac{n!}{(k - 1)!\,(n - k)!}\Big(\frac{1}{n - k + 1} + \frac1k\Big) = \frac{n!\,(n + 1)}{k!\,(n + 1 - k)!} = \binom{n+1}{k}$, et $k\binom nk = \frac{n!}{(k - 1)!\,(n - k)!} = n\frac{(n - 1)!}{(k - 1)!\,(n - k)!} = n\binom{n-1}{k-1}$.

> [!warning]- À surveiller
> - En 2.2 et 2.3, l'énoncé interdit les factorielles : la rédaction doit être une **bijection** ou un double comptage, pas un calcul.
> - L'argument de la matrice est un double comptage : on somme les mêmes coefficients dans deux ordres différents.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
