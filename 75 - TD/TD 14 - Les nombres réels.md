---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 1"
---

# TD 14 — Les nombres réels

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/09 - Nombres réels et suites réelles|Thème 9 — Nombres réels et suites réelles]] · même thème : TD 15, TD 23.

**Cours** : [[15 - Notes de cours/09 - Nombres réels et suites réelles/01 - Construction de N, Z et Q|Construction de N, Z et Q]] · [[15 - Notes de cours/09 - Nombres réels et suites réelles/02 - Axiomatique de R et borne supérieure|Axiomatique de R et borne supérieure]] · livre Exo7 Analyse, chapitre 1.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Rationnels** : $\mathbb{Q} = \big\{\frac{p}{q} \mid p \in \mathbb{Z}, q \in \mathbb{N}^*\big\}$ ; tout rationnel s'écrit sous forme **irréductible** ($p$ et $q$ premiers entre eux). Un réel est rationnel si et seulement si son développement décimal est **périodique** à partir d'un certain rang. $\sqrt2 \notin \mathbb{Q}$.
> - $\mathbb{Q}$ est stable par $+$, $\times$ et inverse (d'un non nul). Si $r \in \mathbb{Q}$ et $x \notin \mathbb{Q}$, alors $r + x \notin \mathbb{Q}$, et $rx \notin \mathbb{Q}$ si $r \neq 0$. En revanche, la somme ou le produit de deux irrationnels peut être rationnel.
>
> **Ordre et valeur absolue** : $\leqslant$ est une relation d'ordre **totale** sur $\mathbb{R}$, compatible avec $+$, et avec $\times$ par un réel positif.
> - $|x| = \max(x, -x)$, $\sqrt{x^2} = |x|$, $|xy| = |x||y|$.
> - **Inégalités triangulaires** : $|x + y| \leqslant |x| + |y|$ et $\big||x| - |y|\big| \leqslant |x - y|$.
> - $|x - a| < r \iff a - r < x < a + r$ : $|x - y|$ est la distance de $x$ à $y$.
>
> **Archimède** : pour tout réel $x$, il existe un entier $n > x$.
> - **Partie entière** : $E(x)$ est l'unique entier tel que $E(x) \leqslant x < E(x) + 1$ ; de façon équivalente, $x - 1 < E(x) \leqslant x$.
>
> **Densité** : un **intervalle** est une partie $I$ de $\mathbb{R}$ telle que $a, b \in I$ et $a \leqslant x \leqslant b$ entraînent $x \in I$. Une partie $A$ est **dense** dans $\mathbb{R}$ si tout intervalle ouvert non vide $]a, b[$ contient un élément de $A$. $\mathbb{Q}$ et $\mathbb{R} \setminus \mathbb{Q}$ sont denses dans $\mathbb{R}$ : pour $q > \frac{1}{b - a}$, le rationnel $\frac{E(aq) + 1}{q}$ est dans $]a, b[$.
>
> **Borne supérieure** : $M$ est un **majorant** de $A$ si $x \leqslant M$ pour tout $x \in A$ ; le **plus grand élément** $\max A$ est un majorant qui appartient à $A$ (il n'existe pas toujours). La **borne supérieure** $\sup A$ est le plus petit des majorants.
> - **Théorème** : toute partie de $\mathbb{R}$ **non vide et majorée** admet une borne supérieure (c'est faux dans $\mathbb{Q}$).
> - **Caractérisation** : $\alpha = \sup A$ si et seulement si (i) $\alpha$ majore $A$ et (ii) pour tout $y < \alpha$, il existe $x \in A$ tel que $x > y$ ; en pratique : pour tout $\varepsilon > 0$, il existe $x \in A$ tel que $x > \alpha - \varepsilon$.
> - Si $A$ a un plus grand élément, alors $\sup A = \max A$. Mêmes définitions pour minorant, $\min A$ et $\inf A$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 1 d'Exo7 Analyse, avec des corrigés rédigés pour toi. Deux réflexes du chapitre : pour l'irrationalité, **raisonner par l'absurde** ; pour une borne supérieure, **vérifier les deux points** de la caractérisation.*

**§ 1 — L'ensemble des nombres rationnels**

### Exercice 1 ★
*Exo7 Analyse, chapitre 1, mini-exercices du § 1, n° 1 et 2.*

1. Montrer que la somme de deux rationnels est un rationnel, que le produit de deux rationnels est un rationnel, et que l'inverse d'un rationnel non nul est un rationnel. Qu'en est-il pour les irrationnels ?
2. Écrire les nombres suivants sous forme de fraction : $0{,}1212$ ; $0{,}121212\ldots$ (le bloc $12$ se répète indéfiniment) ; $78{,}33456456456\ldots$ (le bloc $456$ se répète indéfiniment).

> [!tip]- Indication
> 2. Pour $x = 0{,}121212\ldots$, calcule $100x - x$. Pour le dernier, sépare $78{,}33$ et la partie périodique.

> [!success]- Corrigé
> 1. Soient $\frac{p}{q}$ et $\frac{p'}{q'}$ deux rationnels ($p, p' \in \mathbb{Z}$, $q, q' \in \mathbb{N}^*$).
>    - $\frac{p}{q} + \frac{p'}{q'} = \frac{pq' + p'q}{qq'}$ et $\frac{p}{q} \times \frac{p'}{q'} = \frac{pp'}{qq'}$ : numérateur entier, dénominateur entier non nul.
>    - Si $p \neq 0$, $\big(\frac{p}{q}\big)^{-1} = \frac{q}{p}$, qu'on peut écrire avec un dénominateur positif : $\frac{q}{p}$ si $p > 0$, $\frac{-q}{-p}$ si $p < 0$.
>    - Pour les irrationnels, **rien de tel** : $\sqrt2 + (-\sqrt2) = 0$ et $\sqrt2 \times \sqrt2 = 2$ sont rationnels. En revanche l'inverse d'un irrationnel $x$ est irrationnel : si $\frac1x$ était rationnel, $x = \big(\frac1x\big)^{-1}$ le serait.
> 2. $0{,}1212 = \frac{1212}{10000} = \frac{303}{2500}$.
>    - Si $x = 0{,}121212\ldots$, alors $100x = 12{,}121212\ldots$, donc $99x = 12$ et $x = \frac{12}{99} = \frac{4}{33}$.
>    - Si $y = 0{,}00456456\ldots$, alors $1000y = 4{,}56456\ldots = 4{,}56 + y$, donc $999y = \frac{456}{100}$ et $y = \frac{456}{99900}$. Ainsi
>    $$78{,}33456456\ldots = \frac{7833}{100} + \frac{456}{99900} = \frac{7833 \times 999 + 456}{99900} = \frac{7825623}{99900} = \frac{2608541}{33300}.$$

> [!warning]- À surveiller
> - La méthode « multiplier par $10^k$ puis soustraire » ($k$ = longueur de la période) est **la** méthode à connaître : elle montre qu'un développement périodique donne un rationnel.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exo7 Analyse, chapitre 1, mini-exercices du § 1, n° 3, 5 et 6.*

On admet que $\sqrt2 \notin \mathbb{Q}$.
1. Montrer que $2 - 3\sqrt2 \notin \mathbb{Q}$ et que $1 - \frac{1}{\sqrt2} \notin \mathbb{Q}$.
2. Montrer que $\frac{\sqrt2}{\sqrt3} \notin \mathbb{Q}$.
3. Montrer que $\log 2 \notin \mathbb{Q}$, où $\log 2$ est le logarithme décimal de $2$ : c'est le réel tel que $10^{\log 2} = 2$.

> [!tip]- Indication
> 1. Isole $\sqrt2$. 2. Élève au carré une écriture irréductible $\frac{p}{q}$. 3. Si $\log 2 = \frac{p}{q}$, élève $10$ à la puissance $q$.

> [!success]- Corrigé
> 1. Si $r = 2 - 3\sqrt2$ était rationnel, alors $\sqrt2 = \frac{2 - r}{3}$ serait rationnel (stabilité de $\mathbb{Q}$) : absurde. De même, $1 - \frac{1}{\sqrt2} = 1 - \frac{\sqrt2}{2}$ ; s'il valait $r \in \mathbb{Q}$, on aurait $\sqrt2 = 2(1 - r) \in \mathbb{Q}$.
> 2. Par l'absurde, $\frac{\sqrt2}{\sqrt3} = \frac{p}{q}$ avec $p, q \in \mathbb{N}^*$ premiers entre eux. En élevant au carré, $2q^2 = 3p^2$.
>    - $3p^2$ est pair, donc $p$ est pair ($3$ est impair, et si $p$ était impair, $3p^2$ le serait) : $p = 2p'$.
>    - Alors $2q^2 = 12p'^2$, soit $q^2 = 6p'^2$ : $q^2$ est pair, donc $q$ est pair.
>    - $p$ et $q$ sont tous deux pairs : contradiction avec $p \wedge q = 1$.
> 3. $\log 2 > 0$ (car $2 > 1 = 10^0$). Par l'absurde, $\log 2 = \frac{p}{q}$ avec $p, q \in \mathbb{N}^*$. Alors $10^{p/q} = 2$, et en élevant à la puissance $q$ : $10^p = 2^q$, soit $2^p5^p = 2^q$. Comme $p \geqslant 1$, $5$ divise $2^q$, ce qui est impossible ($2^q$ n'a que $2$ comme facteur premier).

> [!warning]- À surveiller
> - Dans le 2, ne pas écrire « $\frac{\sqrt2}{\sqrt3}$ est le quotient de deux irrationnels, donc irrationnel » : c'est faux en général ($\frac{\sqrt2}{\sqrt2} = 1$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7 Analyse, chapitre 1, mini-exercices du § 1, n° 4.*

Notons $D$ l'ensemble des nombres de la forme $\frac{a}{2^n}$ avec $a \in \mathbb{Z}$ et $n \in \mathbb{N}$.
1. Montrer que $\frac13 \notin D$.
2. Trouver $x \in D$ tel que $1234 < x < 1234{,}001$.

> [!success]- Corrigé
> 1. Par l'absurde, $\frac13 = \frac{a}{2^n}$. Alors $2^n = 3a$, donc $3$ divise $2^n$ : impossible, car le seul facteur premier de $2^n$ est $2$.
> 2. On cherche $x = 1234 + \frac{1}{2^n}$ avec $\frac{1}{2^n} < 0{,}001$, c'est-à-dire $2^n > 1000$. Comme $2^{10} = 1024$, le nombre
>    $$x = 1234 + \frac{1}{1024} = \frac{1234 \times 1024 + 1}{1024} = \frac{1263617}{1024}$$
>    convient : $x \in D$ et $1234 < x \approx 1234{,}00098 < 1234{,}001$.

> [!warning]- À surveiller
> - Ces nombres s'appellent les **nombres dyadiques**. On les retrouve dans l'annale 2018 de la partie 3.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Propriétés de ℝ**

### Exercice 4 ★★
*Exo7 Analyse, chapitre 1, exercice 3 du cours et mini-exercices du § 2, n° 1 à 3.*

1. On munit l'ensemble $\mathcal{P}(\mathbb{R})$ des parties de $\mathbb{R}$ de la relation $\mathcal{R}$ définie par $A\,\mathcal{R}\,B$ si $A \subset B$. Montrer qu'il s'agit d'une relation d'ordre. Est-elle totale ?
2. Soient $x, y$ deux réels. Montrer que $|x| \geqslant \big||x + y| - |y|\big|$.
3. Soient $x_1, \ldots, x_n$ des réels. Montrer que $|x_1 + \cdots + x_n| \leqslant |x_1| + \cdots + |x_n|$. Dans quel cas a-t-on égalité ?
4. Soit $a \in \mathbb{R} \setminus \{0\}$ et $x \in \mathbb{R}$ tel que $|x - a| < |a|$. Montrer que $x \neq 0$, puis que $x$ est du même signe que $a$.

> [!tip]- Indication
> 2. Seconde inégalité triangulaire, appliquée à deux réels bien choisis. 3. Récurrence sur $n$. 4. Traduis $|x - a| < |a|$ par un encadrement.

> [!success]- Corrigé
> 1. Réflexivité : $A \subset A$. Antisymétrie : $A \subset B$ et $B \subset A$ donnent $A = B$. Transitivité : $A \subset B$ et $B \subset C$ donnent $A \subset C$. C'est donc une relation d'ordre. Elle **n'est pas totale** : ni $\{0\} \subset \{1\}$, ni $\{1\} \subset \{0\}$.
> 2. La seconde inégalité triangulaire appliquée à $x + y$ et $y$ donne $\big||x + y| - |y|\big| \leqslant |(x + y) - y| = |x|$.
> 3. Récurrence sur $n \geqslant 1$. Pour $n = 1$, il y a égalité. Si l'inégalité est vraie au rang $n$, l'inégalité triangulaire puis l'hypothèse de récurrence donnent
>    $$|x_1 + \cdots + x_n + x_{n+1}| \leqslant |x_1 + \cdots + x_n| + |x_{n+1}| \leqslant |x_1| + \cdots + |x_n| + |x_{n+1}|.$$
>    **Égalité si et seulement si les $x_i$ sont tous de même signe** (tous $\geqslant 0$ ou tous $\leqslant 0$). Si c'est le cas, c'est clair. Sinon, il y a un $x_i > 0$ et un $x_j < 0$. Notons $P > 0$ la somme des $x_k$ positifs et $-N < 0$ celle des $x_k$ négatifs : alors $|x_1 + \cdots + x_n| = |P - N| < P + N = |x_1| + \cdots + |x_n|$.
> 4. Si $x = 0$, alors $|x - a| = |a|$, ce qui contredit $|x - a| < |a|$ : donc $x \neq 0$. L'hypothèse s'écrit $a - |a| < x < a + |a|$.
>    - Si $a > 0$ : $a - |a| = 0$, donc $x > 0$.
>    - Si $a < 0$ : $a + |a| = 0$, donc $x < 0$.

> [!warning]- À surveiller
> - « Relation d'ordre » ne veut pas dire « ordre total » : $\leqslant$ sur $\mathbb{R}$ est total, l'inclusion ne l'est pas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exo7 Analyse, chapitre 1, mini-exercices du § 2, n° 4 et 5.*

On note $E(x)$ la partie entière d'un réel $x$.
1. Soient $x, y > 0$ des réels. Comparer $E(x + y)$ avec $E(x) + E(y)$. Comparer $E(xy)$ et $E(x)E(y)$.
2. Soit $x > 0$ un réel. Encadrer $\frac{E(x)}{x}$. Quelle est la limite de $\frac{E(x)}{x}$ lorsque $x \to +\infty$ ?

> [!tip]- Indication
> Pour montrer qu'un entier $m$ vérifie $m \leqslant E(z)$, il suffit de montrer que $m \leqslant z$ : $E(z)$ est le **plus grand** entier inférieur ou égal à $z$.

> [!success]- Corrigé
> 1. **Somme.** $E(x) + E(y)$ est un entier inférieur ou égal à $x + y$, donc $E(x) + E(y) \leqslant E(x + y)$. De plus $x + y < (E(x) + 1) + (E(y) + 1)$, donc $E(x + y) < E(x) + E(y) + 2$, et comme ce sont des entiers, $E(x + y) \leqslant E(x) + E(y) + 1$. Bilan :
>    $$E(x) + E(y) \leqslant E(x + y) \leqslant E(x) + E(y) + 1,$$
>    et les deux cas se produisent : $E(0{,}5 + 0{,}2) = 0 = E(0{,}5) + E(0{,}2)$, mais $E(0{,}5 + 0{,}5) = 1 = E(0{,}5) + E(0{,}5) + 1$.
>    - **Produit.** Comme $0 \leqslant E(x) \leqslant x$ et $0 \leqslant E(y) \leqslant y$, on a $E(x)E(y) \leqslant xy$ ; c'est un entier, donc $E(x)E(y) \leqslant E(xy)$. L'inégalité peut être stricte : $E(1{,}5)^2 = 1$ et $E(2{,}25) = 2$.
> 2. De $x - 1 < E(x) \leqslant x$ et $x > 0$, on tire $1 - \frac1x < \frac{E(x)}{x} \leqslant 1$. Quand $x \to +\infty$, $1 - \frac1x \to 1$ : par le théorème des gendarmes, $\frac{E(x)}{x} \to 1$.

> [!warning]- À surveiller
> - Au 1, on a besoin de $E(x) \geqslant 0$ et $E(y) \geqslant 0$ pour multiplier les inégalités : c'est là que sert $x, y > 0$. Pour des négatifs, $E(-0{,}5)^2 = 1 > E(0{,}25) = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Densité de $\mathbb{Q}$ dans $\mathbb{R}$**

### Exercice 6 ★★★
*Exo7 Analyse, chapitre 1, mini-exercices du § 3, n° 1.*

Montrer qu'une intersection d'intervalles est un intervalle. Qu'en est-il pour une réunion ? Trouver une condition nécessaire et suffisante pour que la réunion de deux intervalles non vides $I$ et $J$ soit un intervalle.

> [!tip]- Indication
> Utilise la définition : $I$ est un intervalle si $a, b \in I$ et $a \leqslant x \leqslant b$ entraînent $x \in I$. Pour la réunion, commence par montrer que deux intervalles **disjoints** sont « l'un à gauche de l'autre ».

> [!success]- Corrigé
> - **Intersection.** Soit $(I_k)$ une famille d'intervalles et $I = \bigcap_k I_k$. Si $a, b \in I$ et $a \leqslant x \leqslant b$, alors pour chaque $k$, $a, b \in I_k$ donc $x \in I_k$. Ainsi $x \in I$ : $I$ est un intervalle.
> - **Réunion.** C'est faux en général : $[0, 1] \cup [2, 3]$ n'est pas un intervalle ($1$ et $2$ y sont, pas $\frac32$).
> - **Condition.** $I \cup J$ est un intervalle si et seulement si $I \cap J \neq \emptyset$, ou bien, quitte à échanger $I$ et $J$, $\sup I = \inf J$ et ce réel appartient à $I \cup J$. (Ici $\sup I$ ou $\inf J$ peut être infini ; on convient alors que la condition est fausse.)
>   - Si $I \cap J \neq \emptyset$, soit $c \in I \cap J$, et soient $a \leqslant x \leqslant b$ avec $a, b \in I \cup J$. Si $a$ et $b$ sont dans le même intervalle, $x$ aussi. Sinon, disons $a \in I$ et $b \in J$. Si $x \leqslant c$, alors $a \leqslant x \leqslant c$ avec $a, c \in I$, donc $x \in I$. Si $x \geqslant c$, alors $c \leqslant x \leqslant b$ avec $c, b \in J$, donc $x \in J$. Dans tous les cas $x \in I \cup J$.
>   - Si $I \cap J = \emptyset$ : prenons $x_0 \in I$, $y_0 \in J$, disons $x_0 < y_0$. Alors **tout élément de $I$ est strictement inférieur à tout élément de $J$**. Sinon, il existe $x \in I$ et $y \in J$ avec $y < x$ ; si $y > x_0$, alors $y \in [x_0, x] \subset I$, et si $y < x_0$, alors $x_0 \in [y, y_0] \subset J$ : contradiction dans les deux cas. Tout élément de $J$ majore donc $I$, d'où $c = \sup I \leqslant \inf J$.
>   - Si $c < \inf J$, le réel $\frac{c + \inf J}{2}$ est entre un élément de $I$ et un élément de $J$ mais n'est ni dans $I$ (il est $> c$) ni dans $J$ (il est $< \inf J$) : pas d'intervalle.
>   - Si $c = \inf J$ : un réel $z < c$ situé au-dessus d'un élément $x$ de $I$ est dans $I$ (car $z < \sup I$ fournit $x' \in I$ avec $x' > z$, et $z \in [x, x']$) ; de même un réel $z > c$ situé sous un élément de $J$ est dans $J$. Le seul point qui puisse manquer est $c$ lui-même : $I \cup J$ est un intervalle si et seulement si $c \in I \cup J$.
> - Exemples : $[0, 1[ \cup [1, 2] = [0, 2]$ est un intervalle (intervalles disjoints, $1 \in J$), mais $[0, 1[ \cup\, ]1, 2]$ n'en est pas un.

> [!warning]- À surveiller
> - Ne pas confondre « intervalle » et « intervalle ouvert » : ici on travaille avec la définition générale (pas de « trou »).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7 Analyse, chapitre 1, mini-exercices du § 3, n° 2 à 4.*

1. Montrer que l'ensemble des nombres décimaux (c'est-à-dire ceux de la forme $\frac{a}{10^n}$, avec $n \in \mathbb{N}$ et $a \in \mathbb{Z}$) est dense dans $\mathbb{R}$.
2. Construire un rationnel compris strictement entre $123$ et $123{,}001$. Construire ensuite un irrationnel. Sauriez-vous en construire une infinité ? Et entre $\pi$ et $\pi + 0{,}001$ ?
3. Montrer que si $z = e^{i\alpha}$ et $z' = e^{i\beta}$ sont deux nombres complexes de module 1, avec $\alpha < \beta$, il existe un entier $n \in \mathbb{N}^*$ et une racine $n$-ième de l'unité $e^{i\gamma}$ avec $\alpha < \gamma < \beta$.

> [!tip]- Indication
> 1. Reprends la preuve de la densité de $\mathbb{Q}$ dans le cours, avec $10^n$ au lieu de $q$. 3. Les racines $n$-ièmes de l'unité sont les $e^{2ik\pi/n}$ : leurs arguments sont espacés de $\frac{2\pi}{n}$.

> [!success]- Corrigé
> 1. Soient $a < b$. Comme $10^n \geqslant n$ pour tout $n$, Archimède donne un $n$ tel que $10^n > \frac{1}{b - a}$, c'est-à-dire $\frac{1}{10^n} < b - a$. Posons $p = E(10^na) + 1$. Alors $p - 1 \leqslant 10^na < p$, donc
>    $$a < \frac{p}{10^n} \leqslant a + \frac{1}{10^n} < a + (b - a) = b.$$
>    Le décimal $\frac{p}{10^n}$ est dans $]a, b[$.
> 2. Le rationnel $123{,}0005 = \frac{1230005}{10000}$ convient.
>    - Un irrationnel : $123 + \frac{\sqrt2}{10000}$ (somme d'un rationnel et d'un irrationnel), qui vaut environ $123{,}00014$.
>    - Une infinité : pour $k \in \mathbb{N}^*$, les rationnels $123 + \frac{1}{10^4k}$ et les irrationnels $123 + \frac{\sqrt2}{10^4k}$ sont deux à deux distincts et dans l'intervalle.
>    - Entre $\pi \approx 3{,}14159$ et $\pi + 0{,}001 \approx 3{,}14259$ : le rationnel $3{,}1416$, et l'irrationnel $3{,}1416 + \frac{\sqrt2}{10^5} \approx 3{,}141614$ (on n'a pas besoin de savoir que $\pi$ est irrationnel).
> 3. Par Archimède, il existe $n \in \mathbb{N}^*$ tel que $n > \frac{2\pi}{\beta - \alpha}$, soit $\frac{2\pi}{n} < \beta - \alpha$. Posons $k = E\big(\frac{n\alpha}{2\pi}\big) + 1$ et $\gamma = \frac{2k\pi}{n}$. Comme au 1,
>    $$\alpha < \gamma \leqslant \alpha + \frac{2\pi}{n} < \beta,$$
>    et $\big(e^{i\gamma}\big)^n = e^{2ik\pi} = 1$ : $e^{i\gamma}$ est une racine $n$-ième de l'unité.

> [!warning]- À surveiller
> - Le schéma « $p = E(qa) + 1$ » est à savoir refaire : il sert pour $\mathbb{Q}$, les décimaux, les dyadiques, et même les racines de l'unité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Borne supérieure**

### Exercice 8 ★★
*Exo7 Analyse, chapitre 1, mini-exercices du § 4, n° 1 à 3.*

Soit $A$ une partie de $\mathbb{R}$ et $-A = \{-x \mid x \in A\}$.
1. Montrer que $\min A = -\max(-A)$, c'est-à-dire que si l'une des deux quantités a un sens, l'autre aussi, et on a l'égalité.
2. Montrer que $A$ admet un plus petit élément si et seulement si $A$ admet une borne inférieure qui appartient à $A$.
3. Même exercice en remplaçant min par max et inf par sup.

> [!success]- Corrigé
> 1. Supposons que $-A$ ait un plus grand élément $\alpha$. Alors $\alpha \in -A$, donc $-\alpha \in A$ ; et pour tout $x \in A$, $-x \in -A$, donc $-x \leqslant \alpha$, soit $x \geqslant -\alpha$. Ainsi $-\alpha$ est le plus petit élément de $A$ : $\min A = -\alpha = -\max(-A)$. Réciproquement, si $A$ a un plus petit élément $m$, le même raisonnement montre que $-m = \max(-A)$.
> 2. Si $m = \min A$ : $m$ est un minorant de $A$, et tout minorant $m'$ vérifie $m' \leqslant m$ puisque $m \in A$. Donc $m$ est le plus grand des minorants : $m = \inf A$, et $\inf A \in A$. Réciproquement, si $\inf A$ existe et appartient à $A$, c'est un minorant de $A$ qui appartient à $A$ : c'est le plus petit élément.
> 3. Même preuve en échangeant $\leqslant$ et $\geqslant$ : $A$ a un plus grand élément si et seulement si $\sup A$ existe et appartient à $A$, et alors $\max A = \sup A$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★
*Exo7 Analyse, chapitre 1, mini-exercices du § 4, n° 4 et 5.*

Déterminer, s'ils existent, le plus grand élément, le plus petit élément, les majorants, les minorants, la borne supérieure et la borne inférieure des ensembles :
$$A = \Big\{(-1)^n\frac{n}{n + 1} \;\Big|\; n \in \mathbb{N}\Big\}, \qquad B = \Big\{\frac{1}{1 + x} \;\Big|\; x \in [0, +\infty[\Big\}.$$

> [!tip]- Indication
> Calcule les premiers termes de $A$ et sépare $n$ pair et $n$ impair. Pour une borne supérieure non atteinte, utilise la caractérisation avec $\varepsilon$.

> [!success]- Corrigé
> - **Ensemble $A$.** Les premiers éléments sont $0, -\frac12, \frac23, -\frac34, \frac45, \ldots$ Pour $n$ pair, l'élément vaut $\frac{n}{n + 1} = 1 - \frac{1}{n + 1} \in [0, 1[$ ; pour $n$ impair, il vaut $-1 + \frac{1}{n + 1} \in\, ]-1, 0[$. Donc $-1 < x < 1$ pour tout $x \in A$.
>   - $\sup A = 1$ : $1$ majore $A$, et pour $\varepsilon > 0$, un $n$ pair avec $n + 1 > \frac1\varepsilon$ donne $1 - \frac{1}{n + 1} > 1 - \varepsilon$. De même $\inf A = -1$ (avec $n$ impair).
>   - Ni $1$ ni $-1$ n'appartient à $A$ : **pas de plus grand ni de plus petit élément**. Les majorants forment $[1, +\infty[$, les minorants $]-\infty, -1]$.
> - **Ensemble $B$.** Quand $x$ décrit $[0, +\infty[$, $1 + x$ décrit $[1, +\infty[$ et $\frac{1}{1 + x}$ décrit $]0, 1]$ (tout $y \in\, ]0, 1]$ s'obtient avec $x = \frac1y - 1 \geqslant 0$). Donc $B = \,]0, 1]$.
>   - $\max B = \sup B = 1$ ; majorants : $[1, +\infty[$.
>   - $\inf B = 0$, non atteint : pas de plus petit élément ; minorants : $]-\infty, 0]$.

> [!warning]- À surveiller
> - Une borne supérieure **n'appartient pas forcément** à l'ensemble. Quand elle n'y est pas, il faut l'argument « pour tout $\varepsilon > 0$, il existe un élément au-dessus de $\sup - \varepsilon$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Complément du programme 2027 : construction de ℤ**

### Exercice 10 ★★
*Exercice classique : le programme mentionne la construction de $\mathbb{N}$, $\mathbb{Z}$ et $\mathbb{Q}$ ; voici celle de $\mathbb{Z}$ à partir de $\mathbb{N}$.*

Sur $\mathbb{N}^2$, on pose $(a, b) \sim (c, d)$ si $a + d = b + c$. L'idée : le couple $(a, b)$ représente « $a - b$ ».
1. Montrer que $\sim$ est une relation d'équivalence. On note $\mathbb{Z}$ l'ensemble des classes, et $[a, b]$ la classe de $(a, b)$.
2. Montrer que toute classe contient un unique couple de la forme $(n, 0)$ ou $(0, n)$, avec $n \in \mathbb{N}$ (et $(0, 0)$ pour les deux formes à la fois).
3. Montrer que $[a, b] + [c, d] = [a + c, b + d]$ ne dépend pas des couples choisis dans les classes.
4. Montrer que $n \mapsto [n, 0]$ est injective et compatible avec l'addition, et que $[b, a]$ est l'opposé de $[a, b]$.

> [!success]- Corrigé
> 1. Réflexive : $a + b = b + a$. Symétrique : immédiat. Transitive : si $a + d = b + c$ et $c + f = d + e$, en additionnant, $a + d + c + f = b + c + d + e$, puis en simplifiant par $c + d$ (licite dans $\mathbb{N}$) : $a + f = b + e$.
> 2. Si $a \geqslant b$, $(a, b) \sim (a - b, 0)$ ; si $a < b$, $(a, b) \sim (0, b - a)$. Unicité : $(n, 0) \sim (m, 0)$ donne $n = m$, et $(n, 0) \sim (0, m)$ donne $n + m = 0$, soit $n = m = 0$.
> 3. Si $(a, b) \sim (a', b')$ et $(c, d) \sim (c', d')$, alors en additionnant $a + b' = b + a'$ et $c + d' = d + c'$ : $(a + c) + (b' + d') = (b + d) + (a' + c')$, c'est-à-dire $(a + c, b + d) \sim (a' + c', b' + d')$.
> 4. $[n, 0] = [m, 0]$ donne $n = m$ ; $[n, 0] + [m, 0] = [n + m, 0]$. Enfin $[a, b] + [b, a] = [a + b, a + b] = [0, 0]$, le neutre. On identifie $n$ à $[n, 0]$ et on note $-n = [0, n]$ : on retrouve $\mathbb{Z} = \{\dots, -2, -1, 0, 1, 2, \dots\}$.

> [!warning]- À surveiller
> - Le point délicat est toujours le même : une opération sur des classes doit être **bien définie**, c'est-à-dire ne pas dépendre des représentants (question 3).
> - $\mathbb{Q}$ se construit de la même façon sur $\mathbb{Z} \times \mathbb{Z}^*$ avec $(a, b) \sim (c, d)$ si $ad = bc$ : le couple $(a, b)$ représente $\frac ab$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Propriétés de ℝ » (fic00009) en entier, puis un exercice classique sur la partie entière rédigé pour toi.*

**§ A — Les rationnels**

### Exercice 11 ★
*Exo7, fiche « Propriétés de ℝ », exercice 1.*

1. Démontrer que si $r \in \mathbb{Q}$ et $x \notin \mathbb{Q}$, alors $r + x \notin \mathbb{Q}$, et si $r \neq 0$, alors $r \cdot x \notin \mathbb{Q}$.
2. Montrer que $\sqrt2 \notin \mathbb{Q}$.
3. En déduire qu'entre deux nombres rationnels il y a toujours un nombre irrationnel.

> [!tip]- Indication
> 2. Écris $\sqrt2 = \frac{p}{q}$ irréductible et montre que $p$ et $q$ sont pairs. 3. Pour deux rationnels $r < s$, regarde $r + \frac{\sqrt2}{2}(s - r)$ (fais un dessin).

> [!success]- Corrigé
> 1. Par l'absurde, si $r + x = s \in \mathbb{Q}$, alors $x = s - r \in \mathbb{Q}$ : absurde. Si $r \neq 0$ et $rx = s \in \mathbb{Q}$, alors $x = \frac{s}{r} \in \mathbb{Q}$ : absurde.
> 2. Par l'absurde, $\sqrt2 = \frac{p}{q}$ avec $p, q \in \mathbb{N}^*$ premiers entre eux. Alors $p^2 = 2q^2$ est pair, donc $p$ est pair (contraposée : si $p$ est impair, $p^2$ est impair). Écrivons $p = 2p'$ : $4p'^2 = 2q^2$, soit $q^2 = 2p'^2$, donc $q$ est pair aussi. C'est contradictoire avec $p \wedge q = 1$.
> 3. Soient $r < s$ deux rationnels et $x = r + \frac{\sqrt2}{2}(s - r)$. Comme $0 < \frac{\sqrt2}{2} < 1$, on a $r < x < s$. Et $\frac{\sqrt2}{2}(s - r)$ est le produit du rationnel non nul $\frac{s - r}{2}$ par l'irrationnel $\sqrt2$ : il est irrationnel par le 1, puis $x$ aussi (on lui ajoute $r$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★
*Exo7, fiche « Propriétés de ℝ », exercice 2.*

Montrer que $\dfrac{\ln 3}{\ln 2}$ est irrationnel.

> [!success]- Corrigé
> Ce nombre est strictement positif. Par l'absurde, $\frac{\ln 3}{\ln 2} = \frac{p}{q}$ avec $p, q \in \mathbb{N}^*$. Alors $q\ln 3 = p\ln 2$, et en prenant l'exponentielle, $3^q = 2^p$. Or $3^q$ est impair et $2^p$ est pair (car $p \geqslant 1$) : contradiction.

> [!warning]- À surveiller
> - Il faut $p \geqslant 1$ pour que $2^p$ soit pair : d'où l'intérêt de noter d'abord que le nombre est **strictement positif**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★
*Exo7, fiche « Propriétés de ℝ », exercice 3.*

1. Soit $N_n = 0{,}1997\,1997\ldots1997$ ($n$ fois le bloc $1997$). Mettre $N_n$ sous la forme $\frac{p}{q}$ avec $p, q \in \mathbb{N}^*$.
2. Soit $M = 0{,}1997\,1997\,1997\ldots$ (le bloc se répète indéfiniment). Donner le nombre rationnel dont l'écriture décimale est $M$.
3. Même question avec $P = 0{,}11111\ldots + 0{,}22222\ldots + 0{,}33333\ldots + \cdots + 0{,}99999\ldots$

> [!tip]- Indication
> 1. Somme géométrique de raison $10^{-4}$. 2. Calcule $10^4M - M$.

> [!success]- Corrigé
> 1. $N_n = 1997\big(10^{-4} + 10^{-8} + \cdots + 10^{-4n}\big) = 1997 \times 10^{-4} \times \dfrac{1 - 10^{-4n}}{1 - 10^{-4}}$, d'où
>    $$N_n = \frac{1997\,(10^{4n} - 1)}{9999 \times 10^{4n}}.$$
>    Comme $10^{4n} - 1 = (10^4)^n - 1$ est divisible par $10^4 - 1 = 9999$, on peut prendre $p = \frac{1997(10^{4n} - 1)}{9999}$ (un entier) et $q = 10^{4n}$. Contrôle pour $n = 1$ : $\frac{1997}{10^4}$.
> 2. $10^4M = 1997{,}1997\ldots = 1997 + M$, donc $9999M = 1997$ et $M = \frac{1997}{9999}$.
> 3. Par la même méthode, $0{,}kkk\ldots = \frac{k}{9}$ pour un chiffre $k$ (et en particulier $0{,}999\ldots = 1$). Donc
>    $$P = \frac{1 + 2 + \cdots + 9}{9} = \frac{45}{9} = 5.$$

> [!warning]- À surveiller
> - $0{,}999\ldots = 1$ : un réel peut avoir **deux** écritures décimales. Ce n'est pas une approximation.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Propriétés de ℝ », exercice 4.*

Soit $p(x) = \sum_{i=0}^{n} a_ix^i$, où tous les $a_i$ sont des entiers.
1. Montrer que si $p$ a une racine rationnelle $\frac{\alpha}{\beta}$ (avec $\alpha$ et $\beta$ premiers entre eux), alors $\alpha$ divise $a_0$ et $\beta$ divise $a_n$.
2. On considère le nombre $\sqrt2 + \sqrt3$. En calculant son carré, montrer que ce carré est racine d'un polynôme de degré 2. En déduire, à l'aide du résultat précédent, qu'il n'est pas rationnel.

> [!tip]- Indication
> 1. Multiplie $p\big(\frac{\alpha}{\beta}\big) = 0$ par $\beta^n$ et utilise le lemme de Gauss. 2. Le carré vaut $5 + 2\sqrt6$ : isole $\sqrt6$ et élève au carré.

> [!success]- Corrigé
> 1. En multipliant $p\big(\frac{\alpha}{\beta}\big) = 0$ par $\beta^n$ : $\sum_{i=0}^{n} a_i\alpha^i\beta^{n-i} = 0$.
>    - On isole le terme $i = 0$ : $a_0\beta^n = -\alpha\sum_{i=1}^{n} a_i\alpha^{i-1}\beta^{n-i}$, donc $\alpha$ divise $a_0\beta^n$. Comme $\alpha \wedge \beta = 1$, on a $\alpha \wedge \beta^n = 1$, et par le lemme de Gauss, $\alpha$ divise $a_0$.
>    - On isole le terme $i = n$ : $a_n\alpha^n = -\beta\sum_{i=0}^{n-1} a_i\alpha^i\beta^{n-1-i}$, donc $\beta$ divise $a_n\alpha^n$, et de même $\beta$ divise $a_n$.
> 2. $x = (\sqrt2 + \sqrt3)^2 = 5 + 2\sqrt6$. Alors $(x - 5)^2 = 24$, c'est-à-dire $x^2 - 10x + 1 = 0$ : $x$ est racine de $q(X) = X^2 - 10X + 1$.
>    - Si $x = \frac{\alpha}{\beta}$ était rationnel (forme irréductible, $\beta \geqslant 1$), le 1 donnerait $\alpha \mid 1$ et $\beta \mid 1$, donc $x = \pm 1$. Or $q(1) = -8$ et $q(-1) = 12$ : ni $1$ ni $-1$ n'est racine. Donc $x$ est irrationnel.
>    - Si $\sqrt2 + \sqrt3$ était rationnel, son carré $x$ le serait aussi : donc $\sqrt2 + \sqrt3$ est irrationnel.

> [!warning]- À surveiller
> - Le 1 est un outil d'irrationalité très efficace : par exemple, $X^2 - n$ montre que $\sqrt n$ est soit entier, soit irrationnel (annale 2013 de la partie 3).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Maximum, minimum, borne supérieure**

### Exercice 15 ★
*Exo7, fiche « Propriétés de ℝ », exercice 5.*

Le maximum de deux nombres $x, y$ (c'est-à-dire le plus grand des deux) est noté $\max(x, y)$, et le plus petit est noté $\min(x, y)$. Démontrer que
$$\max(x, y) = \frac{x + y + |x - y|}{2} \qquad \text{et} \qquad \min(x, y) = \frac{x + y - |x - y|}{2}.$$
Trouver une formule pour $\max(x, y, z)$.

> [!success]- Corrigé
> - Si $x \geqslant y$ : $|x - y| = x - y$, donc $\frac{x + y + |x - y|}{2} = x = \max(x, y)$ et $\frac{x + y - |x - y|}{2} = y = \min(x, y)$. Si $x < y$, c'est symétrique ($|x - y| = y - x$).
> - $\max(x, y, z) = \max\big(\max(x, y), z\big)$. En appliquant deux fois la formule :
>    $$\max(x, y, z) = \frac{x + y + |x - y| + 2z + \big|x + y + |x - y| - 2z\big|}{4}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★
*Exo7, fiche « Propriétés de ℝ », exercice 6.*

Déterminer la borne supérieure et la borne inférieure (si elles existent) de $A = \{u_n \mid n \in \mathbb{N}\}$, où $u_n = 2^n$ si $n$ est pair et $u_n = 2^{-n}$ sinon.

> [!success]- Corrigé
> - **Pas de borne supérieure** : $A$ n'est pas majoré, car $u_{2k} = 4^k \geqslant k$ pour tout $k$, et un majorant $M$ serait dépassé dès que $k > M$ (Archimède).
> - **$\inf A = 0$** : tous les $u_n$ sont $> 0$, donc $0$ est un minorant. Pour $\varepsilon > 0$, il existe $k$ tel que $2^{2k+1} > \frac1\varepsilon$, et alors $u_{2k+1} = 2^{-(2k+1)} < \varepsilon$ : aucun $\varepsilon > 0$ n'est un minorant. Cette borne n'est pas atteinte ($u_n \neq 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Propriétés de ℝ », exercice 7.*

Déterminer (s'ils existent) les majorants, les minorants, la borne supérieure, la borne inférieure, le plus grand élément et le plus petit élément des ensembles suivants :
$$[0, 1] \cap \mathbb{Q}, \qquad ]0, 1[\, \cap\, \mathbb{Q}, \qquad \mathbb{N}, \qquad \Big\{(-1)^n + \frac{1}{n^2} \;\Big|\; n \in \mathbb{N}^*\Big\}.$$

> [!tip]- Indication
> Pour $]0, 1[\, \cap\, \mathbb{Q}$, utilise la densité de $\mathbb{Q}$. Pour le dernier, calcule les premiers termes et sépare $n$ pair et $n$ impair.

> [!success]- Corrigé
> - **$[0, 1] \cap \mathbb{Q}$** : majorants $[1, +\infty[$, minorants $]-\infty, 0]$ ; $0$ et $1$ sont rationnels et appartiennent à l'ensemble, donc $\max = \sup = 1$ et $\min = \inf = 0$.
> - **$]0, 1[\, \cap\, \mathbb{Q}$** : mêmes majorants et minorants. $\sup = 1$ : pour $\varepsilon \in\, ]0, 1[$, la densité de $\mathbb{Q}$ fournit un rationnel dans $]1 - \varepsilon, 1[$. De même $\inf = 0$. Ni $0$ ni $1$ n'appartient à l'ensemble : pas de max ni de min.
> - **$\mathbb{N}$** : pas de majorant (Archimède), donc pas de sup ni de max ; minorants $]-\infty, 0]$, $\min = \inf = 0$.
> - **Le dernier ensemble $C$.** Les premiers éléments sont $0$ ($n = 1$), $\frac54$ ($n = 2$), $-\frac89$ ($n = 3$), $\frac{17}{16}$ ($n = 4$)…
>   - Pour $n$ pair, $1 + \frac{1}{n^2} \leqslant 1 + \frac14 = \frac54$ ; pour $n$ impair, $-1 + \frac{1}{n^2} \leqslant 0$. Donc $\frac54$ majore $C$ et lui appartient : $\max C = \sup C = \frac54$, majorants $\big[\frac54, +\infty\big[$.
>   - Tous les éléments sont $> -1$, et pour $\varepsilon > 0$, un $n$ impair avec $n^2 > \frac1\varepsilon$ donne $-1 + \frac{1}{n^2} < -1 + \varepsilon$. Donc $\inf C = -1$, non atteint : pas de min ; minorants $]-\infty, -1]$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Propriétés de ℝ », exercice 8.*

Soient $A$ et $B$ deux parties bornées non vides de $\mathbb{R}$. On note $A + B = \{a + b \mid (a, b) \in A \times B\}$.
1. Montrer que $\sup A + \sup B$ est un majorant de $A + B$.
2. Montrer que $\sup(A + B) = \sup A + \sup B$.

> [!tip]- Indication
> 2. Caractérisation avec $\varepsilon$ : approche $\sup A$ et $\sup B$ chacun à $\frac\varepsilon2$ près.

> [!success]- Corrigé
> 1. Pour $a \in A$ et $b \in B$ : $a \leqslant \sup A$ et $b \leqslant \sup B$, donc $a + b \leqslant \sup A + \sup B$.
> 2. $A + B$ est non vide et majoré : il a une borne supérieure, et par le 1, $\sup(A + B) \leqslant \sup A + \sup B$. Pour l'autre point de la caractérisation, soit $\varepsilon > 0$ : il existe $a \in A$ avec $a > \sup A - \frac\varepsilon2$ et $b \in B$ avec $b > \sup B - \frac\varepsilon2$, donc $a + b > \sup A + \sup B - \varepsilon$. Ainsi $\sup A + \sup B$ est le plus petit majorant : $\sup(A + B) = \sup A + \sup B$.

> [!warning]- À surveiller
> - Plan type pour « $\sup X = \alpha$ » : (i) $\alpha$ majore $X$ ; (ii) pour tout $\varepsilon > 0$, un élément de $X$ dépasse $\alpha - \varepsilon$. Les deux points sont **obligatoires**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★
*Exo7, fiche « Propriétés de ℝ », exercice 9.*

Soient $A$ et $B$ deux parties bornées non vides de $\mathbb{R}$. Vrai ou faux ?
1. $A \subset B \Rightarrow \sup A \leqslant \sup B$.
2. $A \subset B \Rightarrow \inf A \leqslant \inf B$.
3. $\sup(A \cup B) = \max(\sup A, \sup B)$.
4. $\sup(A + B) < \sup A + \sup B$.
5. $\sup(-A) = -\inf A$.
6. $\sup A + \inf B \leqslant \sup(A + B)$.

> [!tip]- Indication
> Deux propositions sont fausses.

> [!success]- Corrigé
> 1. **Vrai** : $\sup B$ majore $B$, donc $A$ ; il est donc supérieur ou égal au plus petit majorant de $A$.
> 2. **Faux** : c'est l'inverse, $\inf A \geqslant \inf B$. Contre-exemple : $A = \{1\}$, $B = \{0, 1\}$, $\inf A = 1 > 0 = \inf B$.
> 3. **Vrai** : $M = \max(\sup A, \sup B)$ majore $A$ et $B$, donc $A \cup B$. Un majorant de $A \cup B$ majore $A$ et $B$, donc il est $\geqslant \sup A$ et $\geqslant \sup B$, donc $\geqslant M$.
> 4. **Faux** : il y a égalité (exercice précédent).
> 5. **Vrai** : $M$ majore $-A$ si et seulement si $-M$ minore $A$. Le plus petit majorant de $-A$ est donc l'opposé du plus grand minorant de $A$.
> 6. **Vrai** : $\inf B \leqslant \sup B$ ($B$ non vide), donc $\sup A + \inf B \leqslant \sup A + \sup B = \sup(A + B)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Divers**

### Exercice 20 ★★
*Exo7, fiche « Propriétés de ℝ », exercice 10.*

Soit $x$ un réel.
1. Donner l'encadrement qui définit la partie entière $E(x)$.
2. Soit $(u_n)_{n \in \mathbb{N}^*}$ la suite définie par $u_n = \dfrac{E(x) + E(2x) + \cdots + E(nx)}{n^2}$. Donner un encadrement simple de $n^2u_n$ qui utilise $\sum_{k=1}^{n} k$.
3. En déduire que $(u_n)$ converge et calculer sa limite.
4. En déduire que $\mathbb{Q}$ est dense dans $\mathbb{R}$.

> [!tip]- Indication
> 3. Théorème des gendarmes. 4. Les $u_n$ sont rationnels : choisis bien $x$ pour approcher un réel donné.

> [!success]- Corrigé
> 1. $E(x)$ est l'entier tel que $E(x) \leqslant x < E(x) + 1$, ou encore $x - 1 < E(x) \leqslant x$.
> 2. Pour chaque $k$, $kx - 1 < E(kx) \leqslant kx$. En sommant pour $k = 1, \ldots, n$, avec $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$ :
>    $$\frac{n(n + 1)}{2}x - n < n^2u_n \leqslant \frac{n(n + 1)}{2}x.$$
> 3. En divisant par $n^2$ : $\frac{n + 1}{2n}x - \frac1n < u_n \leqslant \frac{n + 1}{2n}x$. Les deux bornes tendent vers $\frac{x}{2}$ : par le théorème des gendarmes, $u_n \to \frac{x}{2}$.
> 4. Soient $a < b$ et $y = \frac{a + b}{2}$. Avec $x = 2y$, la suite $(u_n)$ tend vers $y$, qui est dans l'intervalle ouvert $]a, b[$ : à partir d'un certain rang, $u_n \in\, ]a, b[$. Or $u_n$ est un quotient d'entiers, donc un rationnel : $]a, b[$ contient un rationnel.

> [!warning]- À surveiller
> - Cet exercice utilise les **limites de suites** (chapitre 2 du livre), avec seulement le théorème des gendarmes vu au lycée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★★
*Exo7, fiche « Propriétés de ℝ », exercice 11.*

Soit $f : \mathbb{R} \to \mathbb{R}$ telle que $f(x + y) = f(x) + f(y)$ pour tous $x, y \in \mathbb{R}$. Montrer que :
1. pour tout $n \in \mathbb{N}$, $f(n) = n \cdot f(1)$ ;
2. pour tout $n \in \mathbb{Z}$, $f(n) = n \cdot f(1)$ ;
3. pour tout $q \in \mathbb{Q}$, $f(q) = q \cdot f(1)$ ;
4. pour tout $x \in \mathbb{R}$, $f(x) = x \cdot f(1)$ si $f$ est croissante.

> [!tip]- Indication
> 2. Calcule $f(0)$, puis $f(-n) + f(n)$. 3. Pour $q = \frac{p}{m}$, calcule $f(q + q + \cdots + q)$ avec $m$ termes. 4. Encadre $x$ entre deux rationnels proches.

> [!success]- Corrigé
> 1. $f(0) = f(0 + 0) = 2f(0)$, donc $f(0) = 0 = 0 \cdot f(1)$. Si $f(n) = nf(1)$, alors $f(n + 1) = f(n) + f(1) = (n + 1)f(1)$ : récurrence.
> 2. Pour $n \in \mathbb{N}$ : $f(n) + f(-n) = f(0) = 0$, donc $f(-n) = -nf(1)$.
> 3. Soit $q = \frac{p}{m}$ avec $p \in \mathbb{Z}$ et $m \in \mathbb{N}^*$. Par récurrence, $f(mq) = mf(q)$ (somme de $m$ termes égaux à $q$). Or $mq = p$, donc $mf(q) = f(p) = pf(1)$, et $f(q) = \frac{p}{m}f(1) = qf(1)$.
> 4. Comme $f$ est croissante, $f(1) \geqslant f(0) = 0$. Soit $x \in \mathbb{R}$ et $n \in \mathbb{N}^*$. Les rationnels $r = \frac{E(nx)}{n}$ et $s = r + \frac1n$ vérifient $r \leqslant x < s$. Par croissance et par le 3 :
>    $$rf(1) = f(r) \leqslant f(x) \leqslant f(s) = sf(1).$$
>    Le réel $xf(1)$ est aussi dans $[rf(1), sf(1)]$, intervalle de longueur $\frac{f(1)}{n}$. Donc $|f(x) - xf(1)| \leqslant \frac{f(1)}{n}$ pour tout $n \geqslant 1$, ce qui force $f(x) = xf(1)$ (sinon, Archimède donnerait un $n > \frac{f(1)}{|f(x) - xf(1)|}$).

> [!warning]- À surveiller
> - Sans hypothèse de croissance (ou de continuité), le 4 est faux en général : il existe des solutions « pathologiques », mais leur construction dépasse le programme.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exercice classique (rédigé pour toi).*

1. Soit $x \in \mathbb{R}$. Montrer que $E(-x) = -E(x)$ si $x \in \mathbb{Z}$ et $E(-x) = -E(x) - 1$ sinon.
2. Montrer que pour tout $x \in \mathbb{R}$, $E(x) + E\big(x + \frac12\big) = E(2x)$.
3. Montrer que pour tout $x \in \mathbb{R}$ et tout $n \in \mathbb{N}^*$, $E\Big(\dfrac{E(nx)}{n}\Big) = E(x)$.

> [!tip]- Indication
> Pose $m = E(x)$ et $t = x - m \in [0, 1[$ (la partie fractionnaire), puis distingue des cas selon $t$.

> [!success]- Corrigé
> 1. Si $x \in \mathbb{Z}$, $-x \in \mathbb{Z}$ et $E(-x) = -x = -E(x)$. Sinon, $m < x < m + 1$ avec $m = E(x)$, donc $-m - 1 < -x < -m$, d'où $E(-x) = -m - 1$.
> 2. Avec $x = m + t$ :
>    - si $0 \leqslant t < \frac12$ : $E\big(x + \frac12\big) = m$ (car $m \leqslant x + \frac12 < m + 1$) et $E(2x) = E(2m + 2t) = 2m$ (car $0 \leqslant 2t < 1$) ; on a bien $m + m = 2m$ ;
>    - si $\frac12 \leqslant t < 1$ : $E\big(x + \frac12\big) = m + 1$ et $E(2x) = 2m + 1$ (car $1 \leqslant 2t < 2$) ; on a bien $m + (m + 1) = 2m + 1$.
> 3. De $m \leqslant x < m + 1$ on tire $nm \leqslant nx < nm + n$. Donc $nm \leqslant E(nx)$ ($nm$ est un entier $\leqslant nx$) et $E(nx) \leqslant nx < nm + n$. En divisant par $n$ : $m \leqslant \frac{E(nx)}{n} < m + 1$, d'où $E\big(\frac{E(nx)}{n}\big) = m$.

> [!warning]- À surveiller
> - $E(-x) \neq -E(x)$ en général : $E(-0{,}5) = -1$ alors que $-E(0{,}5) = 0$. La partie entière arrondit **vers le bas**, pas vers zéro.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Quatre extraits d'annales sur les nombres réels : irrationalité (2013), nombres décimaux (2014), nombres dyadiques (2018) et nombre d'or (2020). Les sujets 2022 à 2026 restent réservés aux examens blancs de février.*

**CAPES 2013, épreuve 1, problème 1, partie A : quelques exemples de nombres irrationnels (questions 1 à 3).** Sujet complet : [[20 - Annales PDF/2013 - Épreuve 1.pdf|2013, épreuve 1]], page 1. La question 4 (irrationalité de $e$) utilise les séries : elle viendra avec le chapitre sur les suites.

### Exercice 23 ★★ (annale 2013, questions A.1 à A.3)
1. Soit $n$ un entier naturel. Démontrer que si $\sqrt n$ n'est pas entier, alors il est irrationnel.
2. En déduire que si $p$ désigne un nombre premier, alors $\sqrt p$ est irrationnel.
3. Démontrer que le nombre $\dfrac{\ln 2}{\ln 3}$ est irrationnel.

> [!tip]- Indication
> 1. Montre la contraposée : si $\sqrt n = \frac{a}{b}$ irréductible, montre que $b = 1$ en considérant un facteur premier de $b$.

> [!success]- Corrigé
> 1. Contraposée : supposons $\sqrt n$ rationnel, $\sqrt n = \frac{a}{b}$ avec $a \in \mathbb{N}$, $b \in \mathbb{N}^*$ premiers entre eux. Alors $a^2 = nb^2$.
>    - Si $b > 1$, soit $\ell$ un facteur premier de $b$. Alors $\ell$ divise $nb^2 = a^2$, donc $\ell$ divise $a$ ($\ell$ est premier). C'est contradictoire avec $a \wedge b = 1$.
>    - Donc $b = 1$ et $\sqrt n = a$ est un entier.
>    - Autre preuve : $\sqrt n$ est racine de $X^2 - n$, et par l'exercice 4 de la partie 2, une racine rationnelle $\frac{a}{b}$ vérifie $b \mid 1$, donc c'est un entier.
> 2. Il suffit de voir que $\sqrt p$ n'est pas entier. Si $\sqrt p = m \in \mathbb{N}$, alors $p = m^2$, donc $m$ divise $p$ et $m \in \{1, p\}$. Si $m = 1$, $p = 1$ ; si $m = p$, $p = p^2$, donc $p = 1$. Dans les deux cas, $p = 1$ n'est pas premier : contradiction. Par le 1, $\sqrt p$ est irrationnel.
> 3. $\frac{\ln 2}{\ln 3}$ est l'inverse de $\frac{\ln 3}{\ln 2}$, irrationnel (exercice 2 de la partie 2), et l'inverse d'un irrationnel est irrationnel. Directement : si $\frac{\ln 2}{\ln 3} = \frac{p}{q}$ avec $p, q \in \mathbb{N}^*$, alors $2^q = 3^p$, pair d'un côté et impair de l'autre.

> [!warning]- À surveiller
> - Au 1, on montre la **contraposée** (« rationnel ⟹ entier »), plus facile à rédiger que l'énoncé direct.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 2, problème 2, partie A : nombres décimaux (questions 1 à 3).** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 2.pdf|2014 exceptionnelle, épreuve 2]], page 3. Un réel $x$ est dit **décimal** s'il existe un entier $n$ tel que $10^nx \in \mathbb{Z}$ ; on note $\mathbb{D}$ l'ensemble des décimaux. La suite du problème (questions 4 et 5, développement décimal illimité) utilise les séries.

### Exercice 24 ★★ (annale 2014 exceptionnelle, épreuve 2, questions A.1 à A.3)
1. Démontrer que $\mathbb{Z} \subset \mathbb{D} \subset \mathbb{Q}$ et que ces inclusions sont strictes.
2. Démontrer que l'ensemble $\mathbb{D}$ est stable pour l'addition et la multiplication.
3. Soit $x$ un nombre rationnel positif. On pose $x = \frac{a}{b}$, avec $a$ et $b$ entiers naturels premiers entre eux et $b \neq 0$.
   - (3.1) On suppose qu'il existe $(\alpha, \beta) \in \mathbb{N}^2$ tel que $b = 2^\alpha \times 5^\beta$. Démontrer que $x$ est décimal.
   - (3.2) On suppose que $x$ est un décimal non entier. Démontrer que si $p$ est un diviseur premier de $b$, alors $p \in \{2, 5\}$.
   - (3.3) Déduire des questions précédentes une condition nécessaire et suffisante sur $b$ pour que le rationnel $x$ soit un nombre décimal.

> [!tip]- Indication
> 3.1. Multiplie le numérateur et le dénominateur pour faire apparaître une puissance de $10$ au dénominateur. 3.2. Écris $10^nx = k \in \mathbb{Z}$, c'est-à-dire $10^na = kb$, et utilise le lemme de Gauss.

> [!success]- Corrigé
> 1. Si $x \in \mathbb{Z}$, alors $10^0x = x \in \mathbb{Z}$ : $x \in \mathbb{D}$. Si $x \in \mathbb{D}$, $10^nx = k \in \mathbb{Z}$ et $x = \frac{k}{10^n} \in \mathbb{Q}$.
>    - $\mathbb{Z} \neq \mathbb{D}$ : $\frac{1}{10} = 0{,}1$ est décimal ($10 \times 0{,}1 = 1$) mais pas entier.
>    - $\mathbb{D} \neq \mathbb{Q}$ : $\frac13$ n'est pas décimal, car $10^n \times \frac13 = k$ donnerait $10^n = 3k$, et $3$ diviserait $10^n = 2^n5^n$.
> 2. Soient $x, y \in \mathbb{D}$, avec $10^nx \in \mathbb{Z}$ et $10^my \in \mathbb{Z}$. Alors $10^{n+m}(x + y) = 10^m(10^nx) + 10^n(10^my) \in \mathbb{Z}$ et $10^{n+m}xy = (10^nx)(10^my) \in \mathbb{Z}$.
> 3. 
>    1. Soit $n = \max(\alpha, \beta)$. Alors $10^n = 2^n5^n = b \times 2^{n-\alpha}5^{n-\beta}$, donc $10^nx = a \times 2^{n-\alpha}5^{n-\beta} \in \mathbb{Z}$ : $x$ est décimal.
>    2. Soit $n$ tel que $10^nx = k \in \mathbb{Z}$ : $10^na = kb$. Soit $p$ un diviseur premier de $b$ (il en existe car $b \geqslant 2$, puisque $x$ n'est pas entier). Alors $p$ divise $10^na$. Comme $a \wedge b = 1$, $p$ ne divise pas $a$ ; donc $p$ divise $10^n = 2^n5^n$ (lemme d'Euclide), d'où $p \in \{2, 5\}$.
>    3. **Le rationnel irréductible $\frac{a}{b}$ est décimal si et seulement si $b$ est de la forme $2^\alpha5^\beta$.** Le 1 donne le sens réciproque. Pour le sens direct : si $x$ est entier, $b = 1 = 2^05^0$ ; sinon, par le 2, les seuls facteurs premiers de $b$ sont $2$ et $5$, donc $b = 2^\alpha5^\beta$ (décomposition en facteurs premiers).

> [!warning]- À surveiller
> - La condition porte sur le dénominateur de la forme **irréductible** : $\frac{3}{6}$ est décimal ($= 0{,}5$) alors que $6 = 2 \times 3$. C'est pour cela que l'énoncé impose $a \wedge b = 1$.
> - Application immédiate : $\frac{7}{40} = \frac{7}{2^3 \times 5}$ est décimal ($0{,}175$), alors que $\frac{1}{12}$ ne l'est pas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2018, épreuve 1, partie C : nombres dyadiques (questions VII à IX), et questions XIII et XIV adaptées.** Sujet complet : [[20 - Annales PDF/2018 - Épreuve 1.pdf|2018, épreuve 1]], pages 3 à 5. L'ensemble $D_2 = \big\{\frac{a}{2^p} \mid a \in \mathbb{Z}, p \in \mathbb{N}\big\}$ est l'ensemble des **nombres dyadiques** ; $D_2^+$ est l'ensemble des dyadiques positifs ou nuls. On admet le résultat de la partie B du sujet : tout entier $N \geqslant 1$ s'écrit de façon unique $N = \sum_{k=0}^{n-1} d_k2^k$ avec $d_k \in \{0, 1\}$ et $d_{n-1} = 1$ (écriture en base deux). Dans le sujet, XIII et XIV s'appuient sur la partie D (séries) ; on en donne ici une version directe.

### Exercice 25 ★★★ (annale 2018, questions VII à IX, XIII et XIV adaptées)
1. *(VII)* Montrer que $\mathbb{Z}$ est strictement inclus dans $D_2$ et que $D_2$ est strictement inclus dans $\mathbb{Q}$.
2. *(VIII)* Soit $x \in D_2^+ \setminus \mathbb{N}$. On veut démontrer qu'il existe un unique entier $n \geqslant 1$ et une unique suite $(a_0, a_1, \ldots, a_n)$, avec $a_0 \in \mathbb{N}$ et $(a_1, \ldots, a_n) \in \{0, 1\}^n$, tels que
   $$x = \sum_{k=0}^{n} a_k2^{-k}, \quad \text{avec } a_n \neq 0.$$
   - (2.1) On suppose qu'une telle suite existe. Montrer que $a_0 = E(x)$, puis que l'entier $n$ et les $a_k$ sont déterminés de manière unique.
   - (2.2) Montrer l'existence d'un entier $a_0$, d'un entier $p \geqslant 1$ et d'entiers $d_0, \ldots, d_{p-1}$ égaux à $0$ ou $1$, non tous nuls, tels que $x = a_0 + \sum_{k=0}^{p-1} d_k2^{k-p}$.
   - (2.3) Conclure.
3. *(IX)* Donner le développement dyadique de $\frac{35}{4}$.
4. *(XIII adaptée)* Pour $x \in \mathbb{R}$ et $n \in \mathbb{N}$, on pose $r_n = \frac{E(2^nx)}{2^n}$. Montrer que $r_n \in D_2$ et que $r_n \leqslant x < r_n + 2^{-n}$. En déduire que $D_2$ est dense dans $\mathbb{R}$.
5. *(XIV)* Démontrer que $\mathbb{R} \setminus D_2$ est dense dans $\mathbb{R}$. *Indication du sujet* : on pourra utiliser la question VII.

> [!tip]- Indication
> 2.1. Encadre $\sum_{k=1}^{n} a_k2^{-k}$ entre $2^{-n}$ et $1 - 2^{-n}$. Pour l'unicité, regarde l'entier $2^n(x - a_0)$ : il est **impair**. 4. Pour $a < b$, prends $\frac{E(2^na) + 1}{2^n}$.

> [!success]- Corrigé
> 1. Un entier $a$ s'écrit $\frac{a}{2^0}$ : $\mathbb{Z} \subset D_2$, et l'inclusion est stricte car $\frac12 \in D_2 \setminus \mathbb{Z}$. Un dyadique est un quotient d'un entier par un entier non nul : $D_2 \subset \mathbb{Q}$. Stricte car $\frac13 \notin D_2$ : sinon $2^p = 3a$, et $3$ diviserait $2^p$.
> 2. 
>    1. Posons $y = \sum_{k=1}^{n} a_k2^{-k} = x - a_0$. D'une part $y \geqslant a_n2^{-n} = 2^{-n} > 0$ ; d'autre part $y \leqslant \sum_{k=1}^{n} 2^{-k} = 1 - 2^{-n} < 1$. Donc $a_0 < x < a_0 + 1$ et $a_0 = E(x)$.
>       - Ensuite $2^ny = \sum_{k=1}^{n} a_k2^{n-k}$ est un entier, **impair** : tous les termes sont pairs sauf le dernier, $a_n = 1$. Cela détermine $n$ : si $m > n$, $2^my = 2^{m-n} \cdot 2^ny$ est pair ; si $m < n$, $2^my = \frac{2^ny}{2^{n-m}}$ n'est pas entier (un impair divisé par une puissance de 2). Donc $n$ est l'unique entier tel que $2^ny$ soit un entier impair.
>       - Enfin, à des zéros de tête près, $2^ny = \sum_{k=1}^{n} a_k2^{n-k}$ est l'écriture en base deux de l'entier $2^ny$ : le chiffre des unités est $a_n$, celui de $2^{n-1}$ est $a_1$. Par unicité de cette écriture (partie B), les $a_k$ sont déterminés.
>    2. Écrivons $x = \frac{a}{2^p}$ avec $a \in \mathbb{N}$ ; comme $x \notin \mathbb{N}$, $p \geqslant 1$. Posons $a_0 = E(x)$ et $b = a - a_02^p = 2^p(x - a_0)$ : c'est un entier, et $0 < b < 2^p$ car $0 < x - a_0 < 1$ ($x$ n'est pas entier). L'écriture de $b$ en base deux a au plus $p$ chiffres, car $b < 2^p$ : $b = \sum_{k=0}^{p-1} d_k2^k$ (on complète par des zéros), avec des $d_k$ non tous nuls car $b \neq 0$. En divisant par $2^p$ : $x = a_0 + \sum_{k=0}^{p-1} d_k2^{k-p}$.
>    3. Avec $j = p - k$, on obtient $x = a_0 + \sum_{j=1}^{p} d_{p-j}2^{-j}$. Soit $n$ le plus grand $j$ tel que $d_{p-j} \neq 0$ (il existe, les $d_k$ ne sont pas tous nuls) ; en posant $a_j = d_{p-j}$ pour $1 \leqslant j \leqslant n$, on a $x = \sum_{j=0}^{n} a_j2^{-j}$ avec $a_n = 1$. C'est l'existence ; l'unicité vient du 1.
> 3. $\frac{35}{4} = 8 + \frac34 = 8 + \frac12 + \frac14$ : $n = 2$, $a_0 = 8$, $a_1 = a_2 = 1$.
> 4. $E(2^nx) \in \mathbb{Z}$, donc $r_n \in D_2$. De $E(2^nx) \leqslant 2^nx < E(2^nx) + 1$, on tire en divisant par $2^n$ : $r_n \leqslant x < r_n + 2^{-n}$.
>    - **Densité.** Soient $a < b$. Comme $2^n \geqslant n$, Archimède donne $n$ avec $2^{-n} < b - a$. Le dyadique $r = r_n(a) + 2^{-n} = \frac{E(2^na) + 1}{2^n}$ vérifie $a < r \leqslant a + 2^{-n} < b$.
> 5. Par VII, $D_2 \subset \mathbb{Q}$, donc $\mathbb{R} \setminus \mathbb{Q} \subset \mathbb{R} \setminus D_2$. Tout intervalle ouvert non vide contient un irrationnel (densité de $\mathbb{R} \setminus \mathbb{Q}$), qui n'est donc pas dyadique : $\mathbb{R} \setminus D_2$ est dense.

> [!warning]- À surveiller
> - La version adaptée du 4 est exactement la preuve du cours pour $\mathbb{Q}$, avec $q = 2^n$ : savoir reconnaître ce schéma fait gagner beaucoup de temps au concours.
> - Au 2.1, l'argument « $2^ny$ est impair » est la clé de l'unicité de $n$ : sans la condition $a_n \neq 0$, on pourrait ajouter des zéros à la fin.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2020, épreuve 2, problème 2, partie A.III : un rapport particulier (questions 2 et 3).** Sujet complet : [[20 - Annales PDF/2020 - Épreuve 2.pdf|2020, épreuve 2]], page 9. Dans un pentagone régulier $ABCDE$, on note $\varphi = \frac{AC}{AB}$ ; la question III.1, de géométrie, établit que $\varphi = 1 + \frac{1}{\varphi}$. On l'admet ici.

### Exercice 26 ★ (annale 2020, épreuve 2, questions A.III.2 et A.III.3)
1. Calculer la valeur de $\varphi$.
2. Démontrer que $\varphi$ est un nombre irrationnel.

> [!success]- Corrigé
> 1. En multipliant $\varphi = 1 + \frac{1}{\varphi}$ par $\varphi \neq 0$ : $\varphi^2 - \varphi - 1 = 0$. Le discriminant vaut $5$, et les racines sont $\frac{1 \pm \sqrt5}{2}$. Comme $\varphi > 0$ (quotient de deux longueurs) et $\frac{1 - \sqrt5}{2} < 0$, on obtient $\varphi = \dfrac{1 + \sqrt5}{2}$.
> 2. Si $\varphi$ était rationnel, $\sqrt5 = 2\varphi - 1$ le serait aussi. Or $\sqrt5$ est irrationnel ($5$ est premier : annale 2013 ci-dessus). Donc $\varphi$ est irrationnel.
>    - Autre preuve, avec l'exercice 4 de la partie 2 : une racine rationnelle $\frac{\alpha}{\beta}$ de $X^2 - X - 1$ vérifierait $\alpha \mid 1$ et $\beta \mid 1$, donc vaudrait $\pm 1$ ; or $1 - 1 - 1 = -1 \neq 0$ et $1 + 1 - 1 = 1 \neq 0$.

> [!warning]- À surveiller
> - Au 1, il faut **justifier** le choix de la racine positive : une équation du second degré donne deux candidats.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
