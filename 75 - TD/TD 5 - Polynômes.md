---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 5"
---

# TD 5 — Polynômes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/05 - Polynômes|Thème 5 — Polynômes]].

**Cours** : [[15 - Notes de cours/05 - Polynômes/01 - Arithmétique des polynômes|Arithmétique des polynômes]] · [[15 - Notes de cours/05 - Polynômes/02 - Racines et multiplicité|Racines et multiplicité]] · [[15 - Notes de cours/05 - Polynômes/03 - Factorisation dans R[X] et C[X]|Factorisation]] · livre Exo7 Algèbre, chapitre 5.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Degré** : $\deg(PQ) = \deg P + \deg Q$ ; $\deg(P + Q) \leqslant \max(\deg P, \deg Q)$, avec égalité si les degrés sont différents.
>
> **Division euclidienne** : pour $B \neq 0$, il existe un unique couple $(Q, R)$ avec $A = BQ + R$ et $\deg R < \deg B$.
> - **pgcd** (unitaire) par l'algorithme d'Euclide ; **Bézout** : $AU + BV = \operatorname{pgcd}(A, B)$ ; Gauss : $A \mid BC$ et $\operatorname{pgcd}(A, B) = 1 \Rightarrow A \mid C$.
>
> **Racines** : $P(\alpha) = 0 \iff (X - \alpha) \mid P$. $\alpha$ est racine de multiplicité $\geqslant k$ $\iff$ $P(\alpha) = P'(\alpha) = \cdots = P^{(k-1)}(\alpha) = 0$. Un polynôme non nul de degré $n$ a **au plus $n$ racines** : un polynôme de degré $\leqslant n$ qui s'annule en $n + 1$ points est nul.
>
> **Factorisation** (d'Alembert-Gauss) : dans $\mathbb{C}[X]$, tout polynôme est produit de facteurs de degré $1$. Dans $\mathbb{R}[X]$, les irréductibles sont les polynômes de degré $1$ et ceux de degré $2$ à discriminant $< 0$ ; on regroupe les racines conjuguées : $(X - \alpha)(X - \bar\alpha) = X^2 - 2\operatorname{Re}(\alpha)X + |\alpha|^2$.
> - Si $P$ est à coefficients réels et $P(\alpha) = 0$, alors $P(\bar\alpha) = 0$.
> - Racines de l'unité : $X^n - 1 = \prod_{k=0}^{n-1}(X - e^{2ik\pi/n})$.
>
> **Relations coefficients-racines** (degré 2) : somme $= -\frac ba$, produit $= \frac ca$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 5 d'Exo7, avec des corrigés rédigés pour toi (divisions, pgcd et coefficients de Bézout vérifiés par calcul exact).*

**§ 1 — Définitions**

### Exercice 1 ★
*Exo7, chapitre 5, mini-exercices du § 1, n° 1.*

Soit $P(X) = 3X^3 - 2$, $Q(X) = X^2 + X - 1$, $R(X) = aX + b$. Calculer $P + Q$, $P \times Q$, $(P + Q) \times R$ et $P \times Q \times R$. Trouver $a$ et $b$ afin que le degré de $P - QR$ soit le plus petit possible.

> [!success]- Corrigé
> - $P + Q = 3X^3 + X^2 + X - 3$.
> - $PQ = 3X^5 + 3X^4 - 3X^3 - 2X^2 - 2X + 2$.
> - $(P + Q)R = 3aX^4 + (a + 3b)X^3 + (a + b)X^2 + (b - 3a)X - 3b$.
> - $PQR = 3aX^6 + 3(a + b)X^5 + 3(b - a)X^4 - (2a + 3b)X^3 - 2(a + b)X^2 + 2(a - b)X + 2b$.
> - $QR = aX^3 + (a + b)X^2 + (b - a)X - b$, donc $P - QR = (3 - a)X^3 - (a + b)X^2 + (a - b)X + (b - 2)$. Pour faire baisser le degré au maximum : $a = 3$ (terme en $X^3$), puis $b = -3$ (terme en $X^2$). On obtient $P - QR = 6X - 5$, de degré $1$ : c'est le reste de la division euclidienne de $P$ par $Q$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, chapitre 5, mini-exercices du § 1, n° 2.*

Calculer $(X + 1)^5 - (X - 1)^5$.

> [!success]- Corrigé
> Par le binôme, les termes de degré pair en $(\pm1)$ s'annulent deux à deux et les autres doublent :
> $$(X + 1)^5 - (X - 1)^5 = 2\left(\binom51X^4 + \binom53X^2 + \binom55\right) = 10X^4 + 20X^2 + 2.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7, chapitre 5, mini-exercices du § 1, n° 3.*

Déterminer le degré de $(X^2 + X + 1)^n - aX^{2n} - bX^{2n-1}$ en fonction de $a, b$ (pour $n \geqslant 1$).

> [!tip]- Indication
> Calcule les trois coefficients de plus haut degré de $(X^2 + X + 1)^n$ : pour obtenir $X^{2n-1}$ ou $X^{2n-2}$, dans combien de facteurs ne prend-on pas $X^2$ ?

> [!success]- Corrigé
> Dans le produit de $n$ facteurs $X^2 + X + 1$ : $X^{2n}$ s'obtient d'une seule façon ; $X^{2n-1}$ en prenant $X$ dans un facteur et $X^2$ ailleurs ($n$ façons) ; $X^{2n-2}$ en prenant $X$ dans deux facteurs ($\binom n2$ façons) ou $1$ dans un facteur ($n$ façons). Donc
> $$(X^2 + X + 1)^n - aX^{2n} - bX^{2n-1} = (1 - a)X^{2n} + (n - b)X^{2n-1} + \tfrac{n(n+1)}{2}X^{2n-2} + \cdots$$
> - si $a \neq 1$ : degré $2n$ ;
> - si $a = 1$ et $b \neq n$ : degré $2n - 1$ ;
> - si $a = 1$ et $b = n$ : degré $2n - 2$ (car $\frac{n(n+1)}{2} \neq 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exo7, chapitre 5, mini-exercices du § 1, n° 4 et 5.*

1. Montrer que si $\deg P \neq \deg Q$, alors $\deg(P + Q) = \max(\deg P, \deg Q)$. Donner un contre-exemple dans le cas où $\deg P = \deg Q$.
2. Montrer que si $P(X) = X^n + a_{n-1}X^{n-1} + \cdots$, alors le coefficient devant $X^{n-1}$ de $P\!\left(X - \frac{a_{n-1}}{n}\right)$ est nul.

> [!success]- Corrigé
> 1. Disons $\deg P > \deg Q$ : le terme dominant de $P$ n'est compensé par aucun terme de $Q$, il reste le terme dominant de $P + Q$. Contre-exemple si les degrés sont égaux : $P = X$, $Q = -X + 1$, $P + Q = 1$ de degré $0 < 1$.
> 2. Avec $c = \frac{a_{n-1}}{n}$ : seuls $(X - c)^n$ et $a_{n-1}(X - c)^{n-1}$ produisent du $X^{n-1}$. Le binôme donne $-ncX^{n-1}$ pour le premier et $a_{n-1}X^{n-1}$ pour le second. Total : $-nc + a_{n-1} = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Arithmétique des polynômes**

### Exercice 5 ★
*Exo7, chapitre 5, mini-exercices du § 2, n° 1 et 2.*

1. Trouver les diviseurs de $X^4 + 2X^2 + 1$ dans $\mathbb{R}[X]$, puis dans $\mathbb{C}[X]$.
2. Montrer que $X - 1 \mid X^n - 1$ (pour $n \geqslant 1$).

> [!success]- Corrigé
> 1. $X^4 + 2X^2 + 1 = (X^2 + 1)^2$, avec $X^2 + 1$ irréductible sur $\mathbb{R}$. Diviseurs dans $\mathbb{R}[X]$ : $\lambda$, $\lambda(X^2 + 1)$, $\lambda(X^2 + 1)^2$ avec $\lambda \in \mathbb{R}^*$. Dans $\mathbb{C}[X]$, $(X^2 + 1)^2 = (X - i)^2(X + i)^2$ : diviseurs $\lambda(X - i)^a(X + i)^b$ avec $a, b \in \{0, 1, 2\}$ et $\lambda \in \mathbb{C}^*$.
> 2. $X^n - 1 = (X - 1)(X^{n-1} + X^{n-2} + \cdots + X + 1)$ (on développe : télescopage). Ou : $1$ est racine de $X^n - 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7, chapitre 5, mini-exercices du § 2, n° 3.*

Calculer les divisions euclidiennes de $A$ par $B$ :
1. $A = X^4 - 1$, $B = X^3 - 1$ ;
2. $A = 4X^3 + 2X^2 - X - 5$, $B = X^2 + X$ ;
3. $A = 2X^4 - 9X^3 + 18X^2 - 21X + 2$, $B = X^2 - 3X + 1$ ;
4. $A = X^5 - 2X^4 + 6X^3$, $B = 2X^3 + 1$.

> [!success]- Corrigé
> 1. $X^4 - 1 = (X^3 - 1)\cdot X + (X - 1)$.
> 2. $4X^3 + 2X^2 - X - 5 = (X^2 + X)(4X - 2) + (X - 5)$.
> 3. $2X^4 - 9X^3 + 18X^2 - 21X + 2 = (X^2 - 3X + 1)(2X^2 - 3X + 7) + (3X - 5)$.
> 4. $X^5 - 2X^4 + 6X^3 = (2X^3 + 1)\left(\frac12X^2 - X + 3\right) + \left(-\frac12X^2 + X - 3\right)$.

> [!warning]- À surveiller
> - On s'arrête quand $\deg R < \deg B$. Vérifier en redéveloppant $BQ + R$ (au moins le terme constant).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★★
*Exo7, chapitre 5, mini-exercices du § 2, n° 4.*

Déterminer le pgcd de $A = X^5 + X^3 + X^2 + 1$ et $B = 2X^3 + 3X^2 + 2X + 3$. Trouver les coefficients de Bézout $U, V$. Mêmes questions avec $A = X^5 - 1$ et $B = X^4 + X + 1$.

> [!tip]- Indication
> Factorise : $A = X^3(X^2 + 1) + (X^2 + 1)$ et $B = X^2(2X + 3) + (2X + 3)$.

> [!success]- Corrigé
> - $A = (X^2 + 1)(X^3 + 1)$ et $B = (X^2 + 1)(2X + 3)$. Comme $X^3 + 1$ et $2X + 3$ sont premiers entre eux ($-\frac32$ n'est pas racine de $X^3 + 1$), $\operatorname{pgcd}(A, B) = X^2 + 1$. L'algorithme d'Euclide remonté donne
> $$A \cdot \left(-\tfrac{8}{19}\right) + B \cdot \tfrac{1}{19}(4X^2 - 6X + 9) = X^2 + 1.$$
> - $\operatorname{pgcd}(X^5 - 1, X^4 + X + 1) = 1$, avec
> $$U = -\tfrac13(2X^3 - X^2 - X + 4), \qquad V = \tfrac13(2X^4 - X^3 - X^2 + 2X - 1)$$
> (on vérifie $AU + BV = 1$ en développant).

> [!warning]- À surveiller
> - Le pgcd est le **dernier reste non nul, rendu unitaire**.
> - Avec des fractions, une erreur se glisse vite : la vérification finale $AU + BV$ est indispensable.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, chapitre 5, mini-exercices du § 2, n° 5.*

Montrer que si $AU + BV = 1$ avec $\deg U < \deg B$ et $\deg V < \deg A$, alors les polynômes $U, V$ sont uniques.

> [!success]- Corrigé
> Supposons $AU + BV = 1 = AU' + BV'$ avec les mêmes conditions de degré. Alors $A(U - U') = B(V' - V)$. La relation $AU + BV = 1$ montre que $A$ et $B$ sont premiers entre eux, donc (Gauss) $A \mid V' - V$. Or $\deg(V' - V) < \deg A$ : la seule possibilité est $V' - V = 0$. Puis $A(U - U') = 0$ avec $A \neq 0$, donc $U = U'$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Racine d'un polynôme, factorisation**

### Exercice 9 ★★
*Exo7, chapitre 5, mini-exercices du § 3, n° 1.*

Trouver un polynôme $P(X) \in \mathbb{Z}[X]$ de degré minimal tel que $\frac12$ soit une racine simple, $\sqrt2$ une racine double et $i$ une racine triple.

> [!tip]- Indication
> Un polynôme à coefficients entiers qui a $\sqrt2$ pour racine double a aussi $-\sqrt2$ pour racine double (pense à $X^2 - 2$) ; et s'il a $i$ pour racine, il a aussi $-i$.

> [!success]- Corrigé
> $P(X) = (2X - 1)(X^2 - 2)^2(X^2 + 1)^3$, de degré $1 + 4 + 6 = 11$. Il est à coefficients entiers et a les racines demandées. Il est de degré minimal : un tel polynôme, à coefficients réels, a aussi $-i$ pour racine triple ; à coefficients rationnels, il a $-\sqrt2$ pour racine double (le conjugué au sens de $\sqrt2 \mapsto -\sqrt2$, admis ici) ; ce qui fait déjà $1 + 2 \times 2 + 2 \times 3 = 11$ racines comptées avec multiplicité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, chapitre 5, mini-exercices du § 3, n° 2 et 3.*

1. Montrer : « $P(\alpha) = 0$ et $P'(\alpha) = 0$ $\Rightarrow$ $\alpha$ est une racine de multiplicité $\geqslant 2$ ».
2. Montrer que pour $P \in \mathbb{C}[X]$ : « $P$ admet une racine de multiplicité $\geqslant 2$ $\iff$ $P$ et $P'$ ne sont pas premiers entre eux ».

> [!success]- Corrigé
> 1. $P(\alpha) = 0$ donne $P = (X - \alpha)Q$. Alors $P' = Q + (X - \alpha)Q'$, donc $P'(\alpha) = Q(\alpha) = 0$ : $(X - \alpha) \mid Q$ et $(X - \alpha)^2 \mid P$.
> 2. ($\Rightarrow$) Si $\alpha$ est racine double, $P = (X - \alpha)^2Q$ et $P' = (X - \alpha)(2Q + (X - \alpha)Q')$ : $X - \alpha$ divise $P$ et $P'$. ($\Leftarrow$) Si $D = \operatorname{pgcd}(P, P')$ n'est pas constant, il a une racine $\alpha \in \mathbb{C}$ (d'Alembert-Gauss) ; alors $P(\alpha) = P'(\alpha) = 0$ et, par 1, $\alpha$ est racine au moins double.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exo7, chapitre 5, mini-exercices du § 3, n° 4.*

Factoriser $P(X) = (2X^2 + X - 2)^2(X^4 - 1)^3$ et $Q(X) = 3(X^2 - 1)^2\left(X^2 - X + \frac14\right)$ dans $\mathbb{C}[X]$. En déduire leur pgcd et leur ppcm. Mêmes questions dans $\mathbb{R}[X]$.

> [!success]- Corrigé
> $2X^2 + X - 2 = 2(X - r_1)(X - r_2)$ avec $r_{1,2} = \frac{-1 \pm \sqrt{17}}{4}$ (réels) ; $X^4 - 1 = (X - 1)(X + 1)(X - i)(X + i)$ ; $X^2 - X + \frac14 = \left(X - \frac12\right)^2$. Donc
> $$P = 4(X - r_1)^2(X - r_2)^2(X - 1)^3(X + 1)^3(X - i)^3(X + i)^3, \qquad Q = 3(X - 1)^2(X + 1)^2\left(X - \tfrac12\right)^2.$$
> - $\operatorname{pgcd}(P, Q) = (X - 1)^2(X + 1)^2$ (plus petits exposants, unitaire).
> - $\operatorname{ppcm}(P, Q) = (X - r_1)^2(X - r_2)^2(X - 1)^3(X + 1)^3(X - i)^3(X + i)^3\left(X - \frac12\right)^2$.
>
> Dans $\mathbb{R}[X]$, on regroupe $(X - i)^3(X + i)^3 = (X^2 + 1)^3$ ; le pgcd et le ppcm sont les mêmes polynômes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, chapitre 5, mini-exercices du § 3, n° 5 et 6.*

1. Si $\operatorname{pgcd}(A, B) = 1$, montrer que $\operatorname{pgcd}(A + B, A \times B) = 1$.
2. Soit $P \in \mathbb{R}[X]$ et $\alpha \in \mathbb{C} \setminus \mathbb{R}$ tel que $P(\alpha) = 0$. Vérifier que $P(\bar\alpha) = 0$. Montrer que $(X - \alpha)(X - \bar\alpha)$ est un polynôme irréductible de $\mathbb{R}[X]$ et qu'il divise $P$ dans $\mathbb{R}[X]$.

> [!success]- Corrigé
> 1. Même preuve que pour les entiers (TD 4) : un polynôme irréductible qui diviserait $AB$ et $A + B$ diviserait $A$ ou $B$, donc l'autre aussi (par différence), contredisant $\operatorname{pgcd}(A, B) = 1$.
> 2. $P(\bar\alpha) = \overline{P(\alpha)} = 0$ car les coefficients sont réels. $(X - \alpha)(X - \bar\alpha) = X^2 - 2\operatorname{Re}(\alpha)X + |\alpha|^2 \in \mathbb{R}[X]$, de discriminant $4\operatorname{Re}(\alpha)^2 - 4|\alpha|^2 = -4\operatorname{Im}(\alpha)^2 < 0$ : irréductible sur $\mathbb{R}$. La division euclidienne dans $\mathbb{R}[X]$ de $P$ par ce polynôme donne un reste réel $R$ de degré $\leqslant 1$ qui s'annule en $\alpha$ et $\bar\alpha$ (deux points distincts) : $R = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Fractions rationnelles** *(elles serviront surtout pour le calcul de primitives, thème Calcul intégral)*

### Exercice 13 ★★
*Exo7, chapitre 5, mini-exercices du § 4, n° 1.*

Soit $Q(X) = (X - 2)^2(X^2 - 1)^3(X^2 + 1)^4$. Pour $P \in \mathbb{R}[X]$, quelle est la forme théorique de la décomposition en éléments simples sur $\mathbb{C}$ de $\frac PQ$ ? Et sur $\mathbb{R}$ ?

> [!success]- Corrigé
> $Q = (X - 2)^2(X - 1)^3(X + 1)^3(X - i)^4(X + i)^4$. Avec $E$ la partie entière (nulle si $\deg P < \deg Q$) :
> - sur $\mathbb{C}$ : $\frac PQ = E + \sum_{k=1}^{2}\frac{a_k}{(X - 2)^k} + \sum_{k=1}^{3}\frac{b_k}{(X - 1)^k} + \sum_{k=1}^{3}\frac{c_k}{(X + 1)^k} + \sum_{k=1}^{4}\frac{d_k}{(X - i)^k} + \sum_{k=1}^{4}\frac{e_k}{(X + i)^k}$ ;
> - sur $\mathbb{R}$ : les mêmes termes pour $X - 2$, $X - 1$, $X + 1$, et à la place des deux dernières sommes $\sum_{k=1}^{4}\frac{\alpha_kX + \beta_k}{(X^2 + 1)^k}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, chapitre 5, mini-exercices du § 4, n° 2.*

Décomposer en éléments simples sur $\mathbb{R}$ et sur $\mathbb{C}$ : $\dfrac{1}{X^2 - 1}$ ; $\dfrac{X^2 + 1}{(X - 1)^2}$ ; $\dfrac{X}{X^3 - 1}$.

> [!tip]- Indication
> Pour un pôle simple $a$ de $\frac PQ$, le coefficient de $\frac{1}{X - a}$ s'obtient en multipliant par $X - a$ puis en évaluant en $a$.

> [!success]- Corrigé
> - $\dfrac{1}{X^2 - 1} = \dfrac{1/2}{X - 1} - \dfrac{1/2}{X + 1}$ (sur $\mathbb{R}$ et sur $\mathbb{C}$).
> - $\dfrac{X^2 + 1}{(X - 1)^2} = 1 + \dfrac{2}{X - 1} + \dfrac{2}{(X - 1)^2}$, car $(X - 1)^2 + 2(X - 1) + 2 = X^2 + 1$.
> - $X^3 - 1 = (X - 1)(X^2 + X + 1)$. Sur $\mathbb{R}$ :
> $$\frac{X}{X^3 - 1} = \frac13\left(\frac{1}{X - 1} - \frac{X - 1}{X^2 + X + 1}\right).$$
> Sur $\mathbb{C}$, avec les pôles $1, j, j^2$ et le coefficient $\frac{\omega}{3\omega^2} = \frac{\omega^2}{3}$ en chaque pôle $\omega$ :
> $$\frac{X}{X^3 - 1} = \frac13\left(\frac{1}{X - 1} + \frac{j^2}{X - j} + \frac{j}{X - j^2}\right).$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, chapitre 5, mini-exercices du § 4, n° 3.*

Décomposer en éléments simples sur $\mathbb{R}$ : $\dfrac{X^2 + X + 1}{(X - 1)(X + 2)^2}$ ; $\dfrac{2X^2 - X}{(X^2 + 2)^2}$ ; $\dfrac{X^6}{(X^2 + 1)^2}$.

> [!success]- Corrigé
> - $\dfrac{X^2 + X + 1}{(X - 1)(X + 2)^2} = \dfrac{1/3}{X - 1} + \dfrac{2/3}{X + 2} - \dfrac{1}{(X + 2)^2}$. (Coefficient de $\frac1{X-1}$ : $\frac{3}{9}$ ; de $\frac{1}{(X+2)^2}$ : $\frac{4 - 2 + 1}{-3} = -1$ ; puis en multipliant par $X$ et en faisant $X \to +\infty$ : $1 = \frac13 + b$. Vérification en $0$ : $-\frac13 + \frac13 - \frac14 = -\frac14$ ✓.)
> - $2X^2 - X = 2(X^2 + 2) - X - 4$, donc $\dfrac{2X^2 - X}{(X^2 + 2)^2} = \dfrac{2}{X^2 + 2} - \dfrac{X + 4}{(X^2 + 2)^2}$.
> - Division : $X^6 = (X^2 + 1)^2(X^2 - 2) + 3X^2 + 2$, et $3X^2 + 2 = 3(X^2 + 1) - 1$. Donc $\dfrac{X^6}{(X^2 + 1)^2} = X^2 - 2 + \dfrac{3}{X^2 + 1} - \dfrac{1}{(X^2 + 1)^2}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★
*Exo7, chapitre 5, mini-exercices du § 4, n° 4.*

Soit $F(X) = \dfrac{2X^2 + 7X - 20}{X + 2}$. Déterminer l'équation de l'asymptote oblique en $\pm\infty$. Étudier la position du graphe de $F$ par rapport à cette droite.

> [!success]- Corrigé
> $2X^2 + 7X - 20 = (X + 2)(2X + 3) - 26$, donc $F(x) = 2x + 3 - \frac{26}{x + 2}$. Asymptote : $y = 2x + 3$. Comme $F(x) - (2x + 3) = -\frac{26}{x + 2}$, le graphe est **au-dessus** de la droite pour $x < -2$ et **en dessous** pour $x > -2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiche Exo7 « Polynômes »

*Énoncés de la fiche officielle Exo7 « Polynômes » (fic00007, 13 exercices). Corrigés rédigés pour toi, divisions et pgcd vérifiés par calcul exact.*

### Exercice 17 ★
*Exo7, fiche « Polynômes », exercice 1.*

Trouver le polynôme $P$ de degré inférieur ou égal à $3$ tel que : $P(0) = 1$, $P(1) = 0$, $P(-1) = -2$ et $P(2) = 4$.

> [!success]- Corrigé
> Avec $P = aX^3 + bX^2 + cX + d$ : $d = 1$, $a + b + c + d = 0$, $-a + b - c + d = -2$, $8a + 4b + 2c + d = 4$. Les deux équations du milieu donnent $b + d = -1$ (somme) donc $b = -2$, et $a + c = 1$ ; la dernière donne $8a + 2c = 11$, d'où $a = \frac32$, $c = -\frac12$.
> $$P = \tfrac32X^3 - 2X^2 - \tfrac12X + 1.$$
> Vérification : $P(2) = 12 - 8 - 1 + 1 = 4$ ✓. (Voir aussi l'exercice sur les polynômes de Lagrange plus loin.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Polynômes », exercice 2.*

1. Effectuer la division euclidienne de $A$ par $B$ :
   - (a) $A = 3X^5 + 4X^2 + 1$, $B = X^2 + 2X + 3$ ;
   - (b) $A = 3X^5 + 2X^4 - X^2 + 1$, $B = X^3 + X + 2$ ;
   - (c) $A = X^4 - X^3 + X - 2$, $B = X^2 - 2X + 4$ ;
   - (d) $A = X^5 - 7X^4 - X^2 - 9X + 9$, $B = X^2 - 5X + 4$.
2. *(Facultatif : hors des programmes de licence usuels.)* Effectuer la division selon les puissances croissantes de $A$ par $B$ à l'ordre $k$ (c'est-à-dire tel que le reste soit divisible par $X^{k+1}$) : (a) $A = 1 - 2X + X^3 + X^4$, $B = 1 + 2X + X^2$, $k = 2$ ; (b) $A = 1 + X^3 - 2X^4 + X^6$, $B = 1 + X^2 + X^3$, $k = 4$.

> [!success]- Corrigé
> 1. (a) $A = B(3X^3 - 6X^2 + 3X + 16) - 41X - 47$ ;
> (b) $A = B(3X^2 + 2X - 3) - 9X^2 - X + 7$ ;
> (c) $A = B(X^2 + X - 2) - 7X + 6$ ;
> (d) $A = B(X^3 - 2X^2 - 14X - 63) - 268X + 261$.
> 2. (a) $1 - 2X + X^3 + X^4 = (1 + 2X + X^2)(1 - 4X + 7X^2) + X^3(-9 - 6X)$ ;
> (b) $1 + X^3 - 2X^4 + X^6 = (1 + X^2 + X^3)(1 - X^2 - X^4) + X^5(1 + 2X + X^2)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★
*Exo7, fiche « Polynômes », exercice 3.*

À quelle condition sur $a, b, c \in \mathbb{R}$ le polynôme $X^4 + aX^2 + bX + c$ est-il divisible par $X^2 + X + 1$ ?

> [!success]- Corrigé
> La division euclidienne donne $X^4 + aX^2 + bX + c = (X^2 + X + 1)(X^2 - X + a) + (b - a + 1)X + (c - a)$. Divisibilité $\iff$ reste nul $\iff$ $b = a - 1$ et $c = a$.
> *(Autre méthode : $X^2 + X + 1$ a pour racines $j$ et $\bar j$ ; il divise $P$ réel si et seulement si $P(j) = 0$.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★★
*Exo7, fiche « Polynômes », exercice 4.*

1. Déterminer les pgcd des polynômes suivants :
   - (a) $X^3 - X^2 - X - 2$ et $X^5 - 2X^4 + X^2 - X - 2$ ;
   - (b) $X^4 + X^3 - 2X + 1$ et $X^3 + X + 1$ ;
   - (c) $X^5 + 3X^4 + X^3 + X^2 + 3X + 1$ et $X^4 + 2X^3 + X + 2$ ;
   - (d) $nX^{n+1} - (n + 1)X^n + 1$ et $X^n - nX + n - 1$ ($n \in \mathbb{N}^*$).
2. Calculer le pgcd $D$ des polynômes $A$ et $B$ ci-dessous. Trouver des polynômes $U$ et $V$ tels que $AU + BV = D$.
   - (a) $A = X^5 + 3X^4 + 2X^3 - X^2 - 3X - 2$ et $B = X^4 + 2X^3 + 2X^2 + 7X + 6$ ;
   - (b) $A = X^6 - 2X^5 + 2X^4 - 3X^3 + 3X^2 - 2X$ et $B = X^4 - 2X^3 + X^2 - X + 1$.

> [!tip]- Indication
> Algorithme d'Euclide, puis remontée. Pour (d), montre que $1$ est racine double des deux polynômes et qu'ils n'ont pas d'autre racine commune.

> [!success]- Corrigé
> 1. (a) $X - 2$ ; (b) $1$ ; (c) $X^3 + 1$ (Euclide : les restes successifs sont $-X^3 - 1$ puis $2X^3 + 2$, multiple du précédent).
> (d) Pour $n \geqslant 2$ : $(X - 1)^2$. Notons $A$ et $B$ les deux polynômes. $A(1) = B(1) = 0$ ; $A' = n(n+1)X^{n-1}(X - 1)$ et $B' = n(X^{n-1} - 1)$ s'annulent en $1$ : $1$ est racine au moins double des deux. Si $z \neq 1$ était racine commune, $B(z) = 0$ donne $z^n = nz - n + 1$, d'où
> $$A(z) = z^n(nz - n - 1) + 1 = \big(n(z - 1) + 1\big)\big(n(z - 1) - 1\big) + 1 = n^2(z - 1)^2 \neq 0,$$
> contradiction. Enfin $A''(1) = n(n + 1) \neq 0$ : $1$ est racine exactement double de $A$. Donc $\operatorname{pgcd} = (X - 1)^2$. (Pour $n = 1$ : $B = X - 1$ et le pgcd est $X - 1$.)
> 2. (a) $D = X^2 + 3X + 2 = (X + 1)(X + 2)$, avec $U = \frac{1}{18}(X - 3)$ et $V = \frac{1}{18}(-X^2 + 2X + 5)$.
> (b) $D = 1$, avec $U = -X^3$ et $V = X^5 + X^3 + X + 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★★
*Exo7, fiche « Polynômes », exercice 5.*

1. Montrer que si $A$ et $B$ sont deux polynômes à coefficients dans $\mathbb{Q}$, alors le quotient et le reste de la division euclidienne de $A$ par $B$, ainsi que $\operatorname{pgcd}(A, B)$, sont aussi à coefficients dans $\mathbb{Q}$.
2. Soit $a, b, c \in \mathbb{C}^*$ distincts, et $0 < p < q < r$ des entiers. Montrer que si $P(X) = (X - a)^p(X - b)^q(X - c)^r$ est à coefficients dans $\mathbb{Q}$, alors $a, b, c \in \mathbb{Q}$.

> [!tip]- Indication
> 2. Calcule $\operatorname{pgcd}(P, P')$ et recommence.

> [!success]- Corrigé
> 1. L'algorithme de division n'utilise que des additions, multiplications et divisions de coefficients de $A$ et $B$ : quotient et reste restent dans $\mathbb{Q}[X]$. L'algorithme d'Euclide n'enchaîne que des divisions : le pgcd (dernier reste non nul, divisé par son coefficient dominant) est dans $\mathbb{Q}[X]$.
> 2. Le pgcd de $P$ et $P'$ est $P_1 = (X - a)^{p-1}(X - b)^{q-1}(X - c)^{r-1}$ (une racine de multiplicité $m$ de $P$ l'est de multiplicité $m - 1$ de $P'$), et $P_1 \in \mathbb{Q}[X]$ par 1. En itérant, $P_k = \operatorname{pgcd}(P_{k-1}, P'_{k-1}) \in \mathbb{Q}[X]$ ; après $r - 1$ étapes il reste $P_{r-1} = X - c$, donc $c \in \mathbb{Q}$. Puis $P_{q-1} = (X - b)(X - c)^{r-q+1} \in \mathbb{Q}[X]$, et le quotient par $(X - c)^{r-q+1} \in \mathbb{Q}[X]$ donne $X - b \in \mathbb{Q}[X]$ : $b \in \mathbb{Q}$. De même avec $P_{p-1}$ : $a \in \mathbb{Q}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Polynômes », exercice 6.*

1. Factoriser dans $\mathbb{R}[X]$ et $\mathbb{C}[X]$ : a) $X^3 - 3$ ; b) $X^{12} - 1$ ; c) $X^6 + 1$ ; d) $X^9 + X^6 + X^3 + 1$.
2. Factoriser : a) $X^2 + (3i - 1)X - 2 - i$ ; b) $X^3 + (4 + i)X^2 + (5 - 2i)X + 2 - 3i$.

> [!tip]- Indication
> 1. Racines $n$-ièmes ; regrouper les racines conjuguées : $(X - e^{i\theta})(X - e^{-i\theta}) = X^2 - 2\cos\theta\,X + 1$. Pour d), factorise par $X^3 + 1$. 2. b) Cherche une racine évidente.

> [!success]- Corrigé
> 1. a) Avec $\alpha = 3^{1/3}$ : $X^3 - 3 = (X - \alpha)(X^2 + \alpha X + \alpha^2)$ sur $\mathbb{R}$, et sur $\mathbb{C}$ : $(X - \alpha)(X - \alpha j)(X - \alpha j^2)$.
> b) Racines $e^{ik\pi/6}$, $k \in ⟦0, 11⟧$. Sur $\mathbb{C}$ : $\prod_{k=0}^{11}(X - e^{ik\pi/6})$. Sur $\mathbb{R}$ :
> $$X^{12} - 1 = (X - 1)(X + 1)(X^2 + 1)(X^2 - X + 1)(X^2 + X + 1)(X^2 - \sqrt3X + 1)(X^2 + \sqrt3X + 1).$$
> c) Racines $e^{i(\pi/6 + k\pi/3)}$ : sur $\mathbb{R}$, $X^6 + 1 = (X^2 + 1)(X^2 - \sqrt3X + 1)(X^2 + \sqrt3X + 1)$.
> d) $X^9 + X^6 + X^3 + 1 = (X^3 + 1)(X^6 + 1)$, d'où sur $\mathbb{R}$ : $(X + 1)(X^2 - X + 1)(X^2 + 1)(X^2 - \sqrt3X + 1)(X^2 + \sqrt3X + 1)$ ; sur $\mathbb{C}$, chaque facteur de degré 2 se scinde avec les racines $e^{\pm i\pi/3}$, $\pm i$, $e^{\pm i\pi/6}$, $e^{\pm 5i\pi/6}$.
> 2. a) $\Delta = (3i - 1)^2 + 4(2 + i) = -2i = (1 - i)^2$ ; racines $1 - 2i$ et $-i$ : $(X - 1 + 2i)(X + i)$.
> b) $-1$ est racine ($-1 + 4 + i - 5 + 2i + 2 - 3i = 0$). Le quotient est $X^2 + (3 + i)X + 2 - 3i$, de discriminant $18i = (3 + 3i)^2$, de racines $i$ et $-3 - 2i$ : $(X + 1)(X - i)(X + 3 + 2i)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★
*Exo7, fiche « Polynômes », exercice 7.*

Pour quelles valeurs de $a$ le polynôme $(X + 1)^7 - X^7 - a$ admet-il une racine multiple réelle ?

> [!success]- Corrigé
> $x$ est racine multiple $\iff$ $P(x) = 0$ et $P'(x) = 0$. Or $P'(x) = 7\big((x + 1)^6 - x^6\big) = 0 \iff (x + 1)^6 = x^6 \iff |x + 1| = |x| \iff x = -\frac12$ (pour $x$ réel). Puis $P\!\left(-\frac12\right) = \left(\frac12\right)^7 + \left(\frac12\right)^7 - a = \frac{1}{64} - a$. Réponse : **$a = \frac{1}{64}$**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★★
*Exo7, fiche « Polynômes », exercice 8.*

Chercher tous les polynômes $P$ tels que $P + 1$ soit divisible par $(X - 1)^4$ et $P - 1$ par $(X + 1)^4$.
*Indications* : commencer par trouver une solution particulière $P_0$, par exemple en considérant le polynôme dérivé $P_0'$ et en cherchant un polynôme de degré minimal. Montrer que $P$ convient si et seulement si $P - P_0$ est divisible par $(X - 1)^4(X + 1)^4$, et en déduire toutes les solutions.

> [!success]- Corrigé
> **Solution particulière.** Si $P$ convient, $1$ est racine d'ordre $\geqslant 4$ de $P + 1$, donc d'ordre $\geqslant 3$ de $P'$ ; de même pour $-1$. On cherche donc $P_0' = \lambda(X - 1)^3(X + 1)^3 = \lambda(X^6 - 3X^4 + 3X^2 - 1)$, soit $P_0 = \lambda\left(\frac{X^7}{7} - \frac{3X^5}{5} + X^3 - X\right) + \mu$. Les conditions $P_0(1) = -1$ et $P_0(-1) = 1$ donnent $-\frac{16}{35}\lambda + \mu = -1$ et $\frac{16}{35}\lambda + \mu = 1$, d'où $\mu = 0$, $\lambda = \frac{35}{16}$ :
> $$P_0 = \tfrac{1}{16}(5X^7 - 21X^5 + 35X^3 - 35X).$$
> Il convient : $P_0 + 1$ s'annule en $1$ ainsi que ses dérivées jusqu'à l'ordre $3$ (car $P_0' = \lambda(X - 1)^3(X + 1)^3$), donc $(X - 1)^4 \mid P_0 + 1$ ; de même en $-1$.
> **Toutes les solutions.** $P$ convient $\iff$ $(X - 1)^4 \mid P - P_0$ et $(X + 1)^4 \mid P - P_0$ (différences de $P + 1$ et $P_0 + 1$, et de $P - 1$ et $P_0 - 1$) $\iff$ $(X - 1)^4(X + 1)^4 \mid P - P_0$ (facteurs premiers entre eux). Donc $P = P_0 + (X^2 - 1)^4R$, $R \in \mathbb{R}[X]$ quelconque.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Polynômes », exercice 9.*

Quels sont les polynômes $P \in \mathbb{C}[X]$ tels que $P'$ divise $P$ ?

> [!tip]- Indication
> Si $P = P'Q$ avec $P \neq 0$, regarde le degré de $Q$, puis les racines.

> [!success]- Corrigé
> Le polynôme nul convient. Sinon $P$ n'est pas constant (une constante non nulle n'est pas divisible par $0$) ; soit $n = \deg P \geqslant 1$ et $P = P'Q$ : $\deg Q = 1$, $Q = a\left(X - z_0\right)$. Si $z \neq z_0$ était racine de $P$ de multiplicité $k \geqslant 1$, la relation $P = a(X - z_0)P'$ montrerait que $z$ est racine de $P'$ avec la même multiplicité $k$, alors qu'elle y est de multiplicité $k - 1$ : impossible. Donc $z_0$ est la seule racine : $P = \lambda(X - z_0)^n$. Réciproquement ces polynômes conviennent ($P = \frac1n(X - z_0)P'$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★★
*Exo7, fiche « Polynômes », exercice 10.*

Trouver tous les polynômes $P$ qui vérifient la relation $P(X^2) = P(X)P(X + 1)$.

> [!tip]- Indication
> Si $P$ n'est pas constant, montre que ses seules racines possibles sont $0$ et $1$ : si $z$ est racine, $z^2$, $z^4$, … aussi, ainsi que $(z - 1)^2$.

> [!success]- Corrigé
> **Constantes** : $c = c^2$, donc $P = 0$ ou $P = 1$.
> **$P$ non constant.** Soit $z$ une racine. Alors $P(z^2) = P(z)P(z + 1) = 0$ : $z^2$ est racine, puis $z^4$, $z^8$, … L'ensemble des racines étant fini, $|z|$ ne peut être ni $> 1$ ni dans $]0, 1[$ (sinon les $|z^{2^k}|$ seraient tous distincts) : $z = 0$ ou $|z| = 1$. De même $P((z - 1)^2) = P(z - 1)P(z) = 0$, donc $(z - 1)^2$ est racine et $z - 1 = 0$ ou $|z - 1| = 1$. Les racines possibles sont donc $0$, $1$ et les $z$ avec $|z| = |z - 1| = 1$, soit $e^{\pm i\pi/3}$. Mais si $e^{i\pi/3}$ était racine, $e^{2i\pi/3}$ le serait aussi, alors que $|e^{2i\pi/3} - 1| = \sqrt3 \neq 1$ et $e^{2i\pi/3} \neq 1$ : impossible (de même pour $e^{-i\pi/3}$).
> Donc $P = \lambda X^a(X - 1)^b$. En reportant : $\lambda X^{2a}(X - 1)^b(X + 1)^b = \lambda^2X^{a+b}(X - 1)^b(X + 1)^a$, d'où $\lambda = 1$ et $a = b$.
> **Solutions** : $P = 0$ et $P = (X^2 - X)^a$, $a \in \mathbb{N}$ (le cas $a = 0$ redonne $P = 1$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★★
*Exo7, fiche « Polynômes », exercice 11.*

Soit $n \in \mathbb{N}$. Montrer qu'il existe un unique $P \in \mathbb{C}[X]$ tel que $P\!\left(z + \frac1z\right) = z^n + \frac{1}{z^n}$ pour tout $z \in \mathbb{C}^*$. Montrer alors que toutes les racines de $P$ sont réelles, simples, et appartiennent à l'intervalle $[-2, 2]$.

> [!tip]- Indication
> Existence par récurrence forte : $z^{n+1} + z^{-(n+1)} = (z + z^{-1})(z^n + z^{-n}) - (z^{n-1} + z^{-(n-1)})$. Pour les racines, prends $z = e^{i\theta}$.

> [!success]- Corrigé
> **Unicité** : si $P$ et $Q$ conviennent, $P - Q$ s'annule en tous les $z + \frac1z$, notamment en tous les $2\cos\theta$ (avec $z = e^{i\theta}$), soit une infinité de points : $P = Q$.
> **Existence** : $P_0 = 2$, $P_1 = X$, et $P_{n+1} = XP_n - P_{n-1}$ convient d'après l'identité de l'indication ; par récurrence, $P_n$ est de degré $n$ (unitaire pour $n \geqslant 1$).
> **Racines** : avec $z = e^{i\theta}$, $P_n(2\cos\theta) = 2\cos(n\theta)$. Pour $\theta_k = \frac{(2k + 1)\pi}{2n}$, $k \in ⟦0, n - 1⟧$, on a $\cos(n\theta_k) = 0$ : les $n$ réels $2\cos\theta_k$, distincts (cosinus strictement décroissant sur $[0, \pi]$) et dans $]-2, 2[$, sont racines de $P_n$, de degré $n$. Ce sont donc toutes ses racines, et elles sont simples.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 28 ★★
*Exo7, fiche « Polynômes », exercice 12.*

1. Soit $P = X^n + a_{n-1}X^{n-1} + \cdots + a_1X + a_0$ un polynôme de degré $n \geqslant 1$ à coefficients dans $\mathbb{Z}$. Démontrer que si $P$ admet une racine dans $\mathbb{Z}$, alors celle-ci divise $a_0$.
2. Les polynômes $X^3 - X^2 - 109X - 11$ et $X^{10} + X^5 + 1$ ont-ils des racines dans $\mathbb{Z}$ ?

> [!success]- Corrigé
> 1. Si $k \in \mathbb{Z}$ est racine : $a_0 = -k(k^{n-1} + a_{n-1}k^{n-2} + \cdots + a_1)$, donc $k \mid a_0$.
> 2. Une racine entière de $X^3 - X^2 - 109X - 11$ divise $11$ : on teste $\pm1, \pm11$, seul $11$ convient ($1331 - 121 - 1199 - 11 = 0$). Pour $X^{10} + X^5 + 1$, une racine entière diviserait $1$ ; or $1$ donne $3$ et $-1$ donne $1$ : pas de racine entière.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 29 ★★
*Exo7, fiche « Polynômes », exercice 13.*

Soient $a_0, \ldots, a_n$ des réels deux à deux distincts. Pour tout $i = 0, \ldots, n$, on pose (**polynômes interpolateurs de Lagrange**)
$$L_i(X) = \prod_{0 \leqslant j \leqslant n,\ j \neq i}\frac{X - a_j}{a_i - a_j}.$$
Calculer $L_i(a_j)$. Soient $b_0, \ldots, b_n$ des réels fixés. Montrer que $P(X) = \sum_{i=0}^{n} b_iL_i(X)$ est l'unique polynôme de degré inférieur ou égal à $n$ qui vérifie $P(a_j) = b_j$ pour tout $j = 0, \ldots, n$.
*Application* : retrouver le polynôme $P$ de degré $\leqslant 3$ tel que $P(0) = 1$, $P(1) = 0$, $P(-1) = -2$ et $P(2) = 4$.

> [!success]- Corrigé
> $L_i(a_i) = 1$ (chaque facteur vaut $1$) et $L_i(a_j) = 0$ pour $j \neq i$ (le facteur $X - a_j$ s'annule). Chaque $L_i$ est de degré $n$, donc $\deg P \leqslant n$, et $P(a_j) = \sum_i b_iL_i(a_j) = b_j$. **Unicité** : si $Q$ convient aussi, $P - Q$ est de degré $\leqslant n$ et s'annule en $n + 1$ points distincts : $P - Q = 0$.
> *Application* ($a = 0, 1, -1, 2$ ; $b = 1, 0, -2, 4$) : $L_0 = \frac12(X^3 - 2X^2 - X + 2)$, $L_2 = -\frac16(X^3 - 3X^2 + 2X)$, $L_3 = \frac16(X^3 - X)$, et $P = L_0 - 2L_2 + 4L_3 = \frac32X^3 - 2X^2 - \frac12X + 1$ : on retrouve l'exercice 1 de la fiche.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

**CAPES 2016, épreuve 1, problème 1, partie A : interpolation de Lagrange** (questions I et III, et question C.I.1). Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], pages 1-2. La question II utilise les applications linéaires (chapitres 9-10) : on la remplace par une preuve directe.

Soit $n \geqslant 2$ et $a_1, \ldots, a_n$ des réels deux à deux distincts. Pour $k \in ⟦1, n⟧$, on pose $L_k(X) = \prod_{1 \leqslant i \leqslant n,\ i \neq k}\dfrac{X - a_i}{a_k - a_i}$. On note $\mathbb{R}_{n-1}[X]$ l'ensemble des polynômes réels de degré $\leqslant n - 1$.

### Exercice 30 ★★★ (annale 2016)
1. *(A.I)* Soit $k \in ⟦1, n⟧$. Montrer que $L_k$ est l'unique polynôme $P$ de $\mathbb{R}_{n-1}[X]$ tel que pour tout $i \in ⟦1, n⟧$, $P(a_i) = 0$ si $i \neq k$ et $P(a_k) = 1$.
2. *(A.III)* Soit $f$ une fonction de $\mathbb{R}$ dans $\mathbb{R}$.
   - (2.1) Montrer qu'il existe un unique polynôme $P \in \mathbb{R}_{n-1}[X]$ tel que pour tout $k \in ⟦1, n⟧$, $P(a_k) = f(a_k)$ (**polynôme d'interpolation** de $f$ aux points $a_1, \ldots, a_n$).
   - (2.2) Exprimer ce polynôme à l'aide des $L_1, \ldots, L_n$ et des valeurs de $f$ en $a_1, \ldots, a_n$.
3. *(C.I.1)* Calculer le polynôme d'interpolation de $f : x \mapsto \sin x$ aux points d'abscisses $0, \frac\pi2, \pi$.

> [!tip]- Indications
> 1. Existence : vérifie directement. Unicité : la différence de deux solutions s'annule en $n$ points. 3. Deux des trois valeurs sont nulles : un seul polynôme $L_k$ intervient.

> [!success]- Corrigé
> 1. $L_k$ est un produit de $n - 1$ facteurs de degré $1$ : $L_k \in \mathbb{R}_{n-1}[X]$. Pour $i \neq k$, le facteur $X - a_i$ s'annule en $a_i$ : $L_k(a_i) = 0$ ; et $L_k(a_k) = \prod_{i \neq k}\frac{a_k - a_i}{a_k - a_i} = 1$. Si $P$ vérifie aussi ces conditions, $P - L_k$ est de degré $\leqslant n - 1$ et s'annule aux $n$ points distincts $a_1, \ldots, a_n$ : il est nul, $P = L_k$.
> 2. Le polynôme $P = \sum_{k=1}^{n} f(a_k)L_k$ est de degré $\leqslant n - 1$ et vérifie $P(a_i) = \sum_k f(a_k)L_k(a_i) = f(a_i)$ (par 1). S'il y en avait deux, leur différence, de degré $\leqslant n - 1$, aurait $n$ racines : elle serait nulle. Donc $P$ existe, est unique, et vaut $\sum_{k=1}^{n} f(a_k)L_k$.
> 3. $f(0) = f(\pi) = 0$ et $f\!\left(\frac\pi2\right) = 1$ : $P = L_2 = \dfrac{(X - 0)(X - \pi)}{\left(\frac\pi2 - 0\right)\left(\frac\pi2 - \pi\right)} = -\dfrac{4}{\pi^2}X(X - \pi) = \dfrac{4}{\pi^2}X(\pi - X)$.

> [!warning]- À surveiller
> - L'argument clé de tout le problème : **un polynôme de degré $\leqslant n - 1$ qui a $n$ racines est nul**. Le citer explicitement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2013, épreuve 2, problème 2, partie A, questions 3.1 à 3.3** (début de la preuve du théorème de Lagrange, utilisé pour le théorème de Wilson du TD 4). Sujet : [[20 - Annales PDF/2013 - Épreuve 2.pdf|2013, épreuve 2]], page 5.

### Exercice 31 ★★ (annale 2013)
Soit $p$ un nombre premier impair et $f(x) = \prod_{k=1}^{p-1}(x + k)$ pour $x$ réel.
1. Montrer que pour tout réel $x$ : $pf(x) = (x + 1)f(x + 1) - xf(x)$.
2. Justifier l'existence d'un $p$-uplet d'entiers $(a_0, a_1, \ldots, a_{p-1})$ tel que pour tout réel $x$ : $f(x) = \sum_{k=0}^{p-1} a_kx^{p-1-k}$.
3. Montrer que $a_0 = 1$ et $a_{p-1} = (p - 1)!$.

> [!success]- Corrigé
> 1. $(x + 1)f(x + 1) = (x + 1)(x + 2)\cdots(x + p)$ et $xf(x) = x(x + 1)\cdots(x + p - 1)$. Leur différence vaut $(x + 1)\cdots(x + p - 1)\big[(x + p) - x\big] = pf(x)$.
> 2. $f$ est un produit de $p - 1$ polynômes unitaires de degré $1$ à coefficients entiers : en développant, c'est un polynôme de degré $p - 1$ à coefficients entiers, d'où l'écriture.
> 3. $a_0$ est le coefficient dominant, produit des coefficients dominants $1$ : $a_0 = 1$. $a_{p-1}$ est le terme constant : $a_{p-1} = f(0) = 1 \times 2 \times \cdots \times (p - 1) = (p - 1)!$.
> *(La suite du sujet, questions 3.4 à 3.6, montre que $p$ divise $a_1, \ldots, a_{p-2}$ ; c'est un bon défi une fois le TD terminé.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 32 ★ (annale 2026)
*CAPES 2026, épreuve 1, problème 1, n° 3.* Vrai ou faux ? Justifier.

On considère le polynôme $P$ donné par $P(X) = 2X^3 + 5X^2 - X - 6$. Le polynôme $P$ peut être factorisé dans $\mathbb{R}[X]$ par $(X - 1)$ et $(X - 2)$.

> [!success]- Corrigé
> **Faux.** $P(1) = 2 + 5 - 1 - 6 = 0$, donc $X - 1$ divise $P$ ; mais $P(2) = 16 + 20 - 2 - 6 = 28 \neq 0$, donc $X - 2$ ne divise pas $P$. (En fait $P = (X - 1)(2X^2 + 7X + 6) = (X - 1)(X + 2)(2X + 3)$.)

> [!warning]- À surveiller
> - $X - a$ divise $P$ $\iff$ $P(a) = 0$ : un simple calcul de valeur suffit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
