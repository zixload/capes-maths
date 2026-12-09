---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 8"
---

# TD 8 — Matrices

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/02 - Matrices et déterminants|Thème 2 — Matrices et déterminants]] · même thème : TD 12, TD 13 · en partie : TD 31.

**Cours** : [[15 - Notes de cours/02 - Matrices et déterminants/01 - Calcul matriciel et matrices inversibles|Calcul matriciel et matrices inversibles]] · livre Exo7 Algèbre, chapitre 8.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> - **Produit** : $AB$ existe si (colonnes de $A$) = (lignes de $B$) ; $(n \times p)(p \times q) = n \times q$ ; $c_{ij} = \sum_k a_{ik}b_{kj}$ (ligne $i$ de $A$ par colonne $j$ de $B$).
> - **Pièges** : $AB \neq BA$ en général ; $AB = 0 \not\Rightarrow A = 0$ ou $B = 0$ ; $AB = AC \not\Rightarrow B = C$ (sauf si $A$ est inversible).
> - **Binôme** : $(A + B)^n = \sum_k \binom nk A^{n-k}B^k$ **seulement si** $AB = BA$.
> - **Inverse** : $AB = BA = I_n$ ; $(AB)^{-1} = B^{-1}A^{-1}$ ; en taille 2, si $ad - bc \neq 0$, $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$.
> - **Méthode de Gauss** : $(A \mid I) \to (I \mid A^{-1})$, mêmes opérations des deux côtés. $A$ inversible $\iff$ sa forme échelonnée réduite est $I_n$ $\iff$ ($AX = 0 \Rightarrow X = 0$).
> - Une relation $A^2 + \alpha A + \beta I = 0$ avec $\beta \neq 0$ donne l'inverse sans calcul.
> - **Transposée** : $(AB)^T = B^TA^T$. **Trace** : $\operatorname{tr}(AB) = \operatorname{tr}(BA)$. Triangulaire inversible $\iff$ diagonale sans zéro.

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 8 d'Exo7 (les mêmes que dans Ardoise, avec leurs corrigés).*

**§ 1 — Définitions, somme**

### Exercice 1 ★

*Exo7, chapitre 8, mini-exercices du § 1, n° 1.*

Soient
$$A = \begin{pmatrix} -7 & 2 \\ 0 & -1 \\ 1 & -4 \end{pmatrix},\quad B = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 3 & 1 \\ 3 & 2 & 1 \end{pmatrix},\quad C = \begin{pmatrix} 21 & -6 \\ 0 & 3 \\ -3 & 12 \end{pmatrix},\quad D = \frac{1}{2}\begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix},\quad E = \begin{pmatrix} 1 & 2 \\ -3 & 0 \\ -8 & 6 \end{pmatrix}.$$

1. Calculer toutes les sommes possibles de deux de ces matrices.
2. Calculer $3A + 2C$ et $5B - 4D$.
3. Trouver $\alpha$ tel que $A - \alpha C$ soit la matrice nulle.

> [!success]- Corrigé
> **1.** Une somme n'existe que pour deux matrices **de même taille**. $A$, $C$, $E$ sont $3 \times 2$ ; $B$, $D$ sont $3 \times 3$. Sommes possibles (la somme est commutative : $C + A = A + C$, etc.) :
> $$A + C = \begin{pmatrix} 14 & -4 \\ 0 & 2 \\ -2 & 8 \end{pmatrix},\quad A + E = \begin{pmatrix} -6 & 4 \\ -3 & -1 \\ -7 & 2 \end{pmatrix},\quad C + E = \begin{pmatrix} 22 & -4 \\ -3 & 3 \\ -11 & 18 \end{pmatrix},\quad B + D = \begin{pmatrix} \frac32 & 2 & \frac72 \\ 2 & \frac72 & 1 \\ \frac72 & \frac52 & \frac32 \end{pmatrix}.$$
> (Plus les sommes d'une matrice avec elle-même : $A + A = 2A$, etc.) $A + B$, $B + C$… ne sont pas définies.
>
> **2.** $3A + 2C = \begin{pmatrix} -21 + 42 & 6 - 12 \\ 0 + 0 & -3 + 6 \\ 3 - 6 & -12 + 24 \end{pmatrix} = \begin{pmatrix} 21 & -6 \\ 0 & 3 \\ -3 & 12 \end{pmatrix} = C.$
>
> $5B - 4D = 5B - 2\begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix} = \begin{pmatrix} 3 & 10 & 13 \\ 10 & 13 & 5 \\ 13 & 8 & 3 \end{pmatrix}.$
>
> **3.** On remarque que $C = -3A$ (chaque coefficient de $C$ vaut $-3$ fois celui de $A$ : $21 = -3 \times (-7)$, $-6 = -3 \times 2$…). Donc $A - \alpha C = A + 3\alpha A = (1 + 3\alpha)A$, qui est nulle si et seulement si $1 + 3\alpha = 0$ (car $A \neq 0$) :
> $$\alpha = -\frac{1}{3}.$$
> C'est cohérent avec la question 2 : $3A + 2C = C \iff 3A = -C$.

> [!warning]- À surveiller
> - Vérifier les tailles **avant** de calculer : pas de somme entre une $3 \times 2$ et une $3 \times 3$.
> - $D$ a un facteur $\frac12$ devant : $4D = 2 \times (\text{la matrice entière})$.
> - Signes : $-4D$ se retire coefficient par coefficient.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★

*Exo7, chapitre 8, mini-exercices du § 1, n° 2 et 3.*

Soient $A, B \in M_{n,p}(\mathbb{K})$ et $\alpha, \beta \in \mathbb{K}$.

1. Montrer que si $A + B = A$, alors $B$ est la matrice nulle.
2. Que vaut $0 \cdot A$ ? et $1 \cdot A$ ?
3. Justifier : $\alpha(\beta A) = (\alpha\beta)A$.
4. Justifier : $nA = A + A + \cdots + A$ ($n$ fois $A$), pour $n \in \mathbb{N}^*$.

> [!success]- Corrigé
> On raisonne **coefficient par coefficient** : deux matrices de même taille sont égales quand tous leurs coefficients correspondants sont égaux (Définition 2).
>
> **1.** Soient $i, j$. Le coefficient $(i, j)$ de $A + B$ est $a_{ij} + b_{ij}$. L'égalité $A + B = A$ donne $a_{ij} + b_{ij} = a_{ij}$, donc $b_{ij} = 0$. C'est vrai pour tous $i, j$ : $B = 0$.
>
> *(Autre rédaction : on ajoute $-A$ des deux côtés ; l'associativité et la commutativité donnent $B = 0$.)*
>
> **2.** Coefficient $(i,j)$ de $0 \cdot A$ : $0 \times a_{ij} = 0$, donc $0 \cdot A = 0_{n,p}$. Coefficient de $1 \cdot A$ : $1 \times a_{ij} = a_{ij}$, donc $1 \cdot A = A$.
>
> **3.** Coefficient $(i, j)$ de $\beta A$ : $\beta a_{ij}$ ; celui de $\alpha(\beta A)$ : $\alpha(\beta a_{ij})$. Celui de $(\alpha\beta)A$ : $(\alpha\beta)a_{ij}$. Ils sont égaux par associativité de la multiplication dans $\mathbb{K}$.
>
> **4.** Coefficient $(i, j)$ de $A + \cdots + A$ : $a_{ij} + \cdots + a_{ij}$ ($n$ termes) $= n\,a_{ij}$, qui est le coefficient de $nA$. (Ou par récurrence : $(n+1)A = nA + 1 \cdot A$, point 4 de la Proposition 1.)

> [!warning]- À surveiller
> - Toutes ces preuves ont la même structure : « Soient $i, j$. Le coefficient $(i,j)$ de … vaut … » puis « pour tous $i, j$, donc les matrices sont égales ». Ne pas oublier la conclusion.
> - On ne « simplifie » pas des matrices comme des nombres sans justification : ici c'est permis parce qu'on se ramène aux coefficients.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Produit, puissances, binôme**

### Exercice 3 ★

*Exo7, chapitre 8, mini-exercices du § 2, n° 1.*

Soient
$$A = \begin{pmatrix} 0 & 2 & -2 \\ 6 & -4 & 0 \end{pmatrix},\quad B = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 1 & 0 \\ 2 & -2 & -3 \end{pmatrix},\quad C = \begin{pmatrix} 8 & 2 \\ -3 & 2 \\ -5 & 5 \end{pmatrix},\quad D = \begin{pmatrix} 5 \\ 2 \\ -1 \end{pmatrix},\quad E = \begin{pmatrix} x & y & z \end{pmatrix}.$$
Quels produits de deux de ces matrices sont possibles ? Les calculer.

> [!success]- Corrigé
> Tailles : $A$ : $2 \times 3$ ; $B$ : $3 \times 3$ ; $C$ : $3 \times 2$ ; $D$ : $3 \times 1$ ; $E$ : $1 \times 3$.
> $MN$ existe si et seulement si **nombre de colonnes de $M$ = nombre de lignes de $N$** ; $MN$ a alors les lignes de $M$ et les colonnes de $N$.
>
> Les matrices à 3 colonnes ($A$, $B$, $E$) multiplient celles à 3 lignes ($B$, $C$, $D$) ; celle à 2 colonnes ($C$) multiplie celle à 2 lignes ($A$) ; celle à 1 colonne ($D$) multiplie celle à 1 ligne ($E$). Soit **10 produits** :
>
> - $AB = \begin{pmatrix} -4 & 6 & 6 \\ 12 & 2 & 0 \end{pmatrix}$ ; $AC = \begin{pmatrix} 4 & -6 \\ 60 & 4 \end{pmatrix}$ ; $AD = \begin{pmatrix} 6 \\ 22 \end{pmatrix}$.
> - $B^2 = \begin{pmatrix} 4 & 3 & 0 \\ 0 & 1 & 0 \\ -2 & 6 & 9 \end{pmatrix}$ ; $BC = \begin{pmatrix} 13 & 6 \\ -3 & 2 \\ 37 & -15 \end{pmatrix}$ ; $BD = \begin{pmatrix} 12 \\ 2 \\ 9 \end{pmatrix}$.
> - $CA = \begin{pmatrix} 12 & 8 & -16 \\ 12 & -14 & 6 \\ 30 & -30 & 10 \end{pmatrix}$.
> - $EB = \begin{pmatrix} 2x + 2z & x + y - 2z & -3z \end{pmatrix}$.
> - $EC = \begin{pmatrix} 8x - 3y - 5z & 2x + 2y + 5z \end{pmatrix}$ ; $ED = \begin{pmatrix} 5x + 2y - z \end{pmatrix}$.
> - $DE = \begin{pmatrix} 5x & 5y & 5z \\ 2x & 2y & 2z \\ -x & -y & -z \end{pmatrix}$.
>
> Exemple : coefficient $(1,1)$ de $AB$ = ligne 1 de $A$ · colonne 1 de $B$ = $0 \times 2 + 2 \times 0 + (-2) \times 2 = -4$.

> [!warning]- À surveiller
> - $AC$ est $2 \times 2$ mais $CA$ est $3 \times 3$ : le produit n'est pas commutatif, les tailles peuvent même différer.
> - $ED$ est un nombre (matrice $1 \times 1$), $DE$ une matrice $3 \times 3$ : ne pas les confondre.
> - Écrire chaque produit de coefficients avec ses signes avant d'additionner.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★

*Exo7, chapitre 8, mini-exercices du § 2, n° 2.*

Soient $A = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & 2 \end{pmatrix}$ et $B = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 2 \\ 1 & -1 & 0 \end{pmatrix}$. Calculer $A^2$, $B^2$, $AB$ et $BA$.

> [!success]- Corrigé
> $$A^2 = \begin{pmatrix} 1 & 1 & 2 \\ 0 & 1 & 0 \\ 2 & 3 & 5 \end{pmatrix},\qquad B^2 = \begin{pmatrix} 1 & 0 & 0 \\ 2 & -2 & 0 \\ 1 & 0 & -2 \end{pmatrix},$$
> $$AB = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 0 & 2 \\ 3 & -2 & 2 \end{pmatrix},\qquad BA = \begin{pmatrix} 0 & 0 & 1 \\ 2 & 2 & 4 \\ 0 & -1 & 1 \end{pmatrix}.$$
>
> Exemple : coefficient $(3,3)$ de $A^2$ = ligne 3 de $A$ · colonne 3 de $A$ = $1 \times 1 + 1 \times 0 + 2 \times 2 = 5$.
>
> **À retenir** : $AB \neq BA$. Le produit n'est pas commutatif, même pour deux matrices carrées de même taille.

> [!warning]- À surveiller
> - $A^2 = A \times A$ (produit matriciel), **pas** la matrice des carrés des coefficients.
> - Disposer le calcul (ligne de gauche × colonne du dessus) et écrire les produits avec leurs signes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★

*Exo7, chapitre 8, mini-exercices du § 2, n° 3.*

Soient $A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix}$ et $B = \begin{pmatrix} 0 & 0 & 0 \\ 2 & 0 & 0 \\ 3 & 1 & 0 \end{pmatrix}$.

1. Calculer $A^p$ et $B^p$ pour tout $p \geqslant 0$.
2. Montrer que $AB = BA$.
3. Calculer $(A + B)^p$.

> [!success]- Corrigé
> **1.** $A = 2I_3$, donc $A^p = 2^p I_3$ (vrai aussi pour $p = 0$ : $A^0 = I_3$).
>
> $B^2 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 2 & 0 & 0 \end{pmatrix}$ et $B^3 = B^2 B = 0$. Bilan : $B^0 = I_3$, $B^1 = B$, $B^2$ ci-dessus, $B^p = 0$ pour tout $p \geqslant 3$ ($B$ est **nilpotente**).
>
> **2.** $AB = (2I_3)B = 2B$ et $BA = B(2I_3) = 2B$, donc $AB = BA$.
>
> **3.** $A$ et $B$ commutent, donc la formule du binôme (Proposition 4) s'applique :
> $$(A + B)^p = \sum_{k=0}^{p} \binom{p}{k} A^{p-k} B^k = 2^p I_3 + p\,2^{p-1} B + \frac{p(p-1)}{2}\,2^{p-2} B^2,$$
> car $B^k = 0$ dès que $k \geqslant 3$. En lisant les coefficients :
> $$(A + B)^p = \begin{pmatrix} 2^p & 0 & 0 \\ p\,2^p & 2^p & 0 \\ p(p+5)\,2^{p-2} & p\,2^{p-1} & 2^p \end{pmatrix}.$$
> (Coefficient $(3,1)$ : $3p\,2^{p-1} + p(p-1)\,2^{p-2} = p\,2^{p-2}(6 + p - 1)$.)
>
> **Vérification** pour $p = 1$ : on retrouve $\begin{pmatrix} 2 & 0 & 0 \\ 2 & 2 & 0 \\ 3 & 1 & 2 \end{pmatrix} = A + B$ ✓.

> [!warning]- À surveiller
> - La formule du binôme exige $AB = BA$ : toujours le **montrer** avant de l'utiliser.
> - En général $(A + B)^2 = A^2 + AB + BA + B^2$, pas $A^2 + 2AB + B^2$.
> - Vérifier le résultat sur $p = 1$ ou $p = 2$ : un seul cas suffit à trahir une erreur.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Inverse : définition**

### Exercice 6 ★

*Exo7, chapitre 8, mini-exercices du § 3, n° 1.*

Soient $A = \begin{pmatrix} -1 & -2 \\ 3 & 4 \end{pmatrix}$ et $B = \begin{pmatrix} 2 & 1 \\ 5 & 3 \end{pmatrix}$. Calculer $A^{-1}$, $B^{-1}$, $(AB)^{-1}$, $(BA)^{-1}$, $A^{-2}$.

> [!success]- Corrigé
> **$A^{-1}$.** On cherche $X = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ avec $AX = I$, comme dans l'exemple 11 du cours :
> $$\begin{cases} -a - 2c = 1 \\ 3a + 4c = 0 \end{cases} \quad\text{et}\quad \begin{cases} -b - 2d = 0 \\ 3b + 4d = 1 \end{cases}$$
> d'où $a = 2$, $c = -\frac32$, $b = 1$, $d = -\frac12$ :
> $$A^{-1} = \begin{pmatrix} 2 & 1 \\ -\frac32 & -\frac12 \end{pmatrix}.$$
> On vérifie aussi $A^{-1}A = I$ ✓. (Avec la formule du § 4 : $\det = (-1)(4) - (-2)(3) = 2$, $A^{-1} = \frac12\begin{pmatrix} 4 & 2 \\ -3 & -1 \end{pmatrix}$.)
>
> **$B^{-1}$.** De même : $B^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}$ (vérification : $BB^{-1} = I$ ✓).
>
> **$(AB)^{-1}$.** Par la Proposition 7, $(AB)^{-1} = B^{-1}A^{-1}$ (**ordre inversé**) :
> $$(AB)^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}\begin{pmatrix} 2 & 1 \\ -\frac32 & -\frac12 \end{pmatrix} = \begin{pmatrix} \frac{15}{2} & \frac72 \\ -13 & -6 \end{pmatrix}.$$
>
> **$(BA)^{-1}$** $= A^{-1}B^{-1} = \begin{pmatrix} 1 & 0 \\ -2 & \frac12 \end{pmatrix}.$
>
> **$A^{-2}$** $= (A^{-1})^2 = \begin{pmatrix} \frac52 & \frac32 \\ -\frac94 & -\frac54 \end{pmatrix}.$

> [!warning]- À surveiller
> - $(AB)^{-1} = B^{-1}A^{-1}$, pas $A^{-1}B^{-1}$ : pense aux chaussettes et aux chaussures, on enlève d'abord la dernière mise.
> - Vérifier chaque inverse par un produit : c'est rapide et ça attrape les erreurs de signe.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★

*Exo7, chapitre 8, mini-exercices du § 3, n° 2.*

Calculer l'inverse de $A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 1 & 0 & 3 \end{pmatrix}$.

> [!success]- Corrigé
> Au § 3, on n'a pas encore la méthode de Gauss sur $(A \mid I)$ : on résout un système. Pour un second membre quelconque $(a, b, c)$, on résout $A\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} a \\ b \\ c \end{pmatrix}$ :
> $$\begin{cases} x = a \\ 2y = b \\ x + 3z = c \end{cases} \iff \begin{cases} x = a \\ y = \frac12 b \\ z = \frac13(c - a) = -\frac13 a + \frac13 c \end{cases}$$
> Les coefficients de $a, b, c$ donnent les lignes de l'inverse :
> $$A^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \frac12 & 0 \\ -\frac13 & 0 & \frac13 \end{pmatrix}.$$
>
> **Vérification** : $AA^{-1}$, ligne 3 · colonne 1 : $1 \times 1 + 0 + 3 \times (-\frac13) = 0$ ✓ ; ligne 3 · colonne 3 : $3 \times \frac13 = 1$ ✓ (les autres coefficients se vérifient de même).

> [!warning]- À surveiller
> - Ce n'est pas « l'inverse de chaque coefficient » : le $1$ en bas à gauche donne $-\frac13$, pas $1$.
> - Toujours vérifier $AA^{-1} = I$ (au moins sur la ligne qui pose problème).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★

*Exo7, chapitre 8, mini-exercices du § 3, n° 3.*

Soit $A = \begin{pmatrix} -1 & -2 & 0 \\ 2 & 3 & 0 \\ 0 & 0 & 1 \end{pmatrix}$. Calculer $2A - A^2$. Sans calculs, en déduire $A^{-1}$.

> [!success]- Corrigé
> $A^2 = \begin{pmatrix} -3 & -4 & 0 \\ 4 & 5 & 0 \\ 0 & 0 & 1 \end{pmatrix}$, donc $2A - A^2 = \begin{pmatrix} -2 + 3 & -4 + 4 & 0 \\ 4 - 4 & 6 - 5 & 0 \\ 0 & 0 & 2 - 1 \end{pmatrix} = I_3.$
>
> On factorise par $A$ (à gauche, puis à droite) :
> $$A(2I_3 - A) = 2A - A^2 = I_3 \quad\text{et}\quad (2I_3 - A)A = 2A - A^2 = I_3.$$
> Par définition de l'inverse (Définition 7), $A$ est inversible et
> $$A^{-1} = 2I_3 - A = \begin{pmatrix} 3 & 2 & 0 \\ -2 & -1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

> [!warning]- À surveiller
> - On factorise $2A$ en $A \cdot 2I_3$, **pas** en « $A \cdot 2$ » : $2 - A$ n'a pas de sens, $2I_3 - A$ oui.
> - La définition demande $AB = I$ **et** $BA = I$ : ici les deux sont immédiats, mais il faut les écrire.
> - Méthode à retenir : une relation polynomiale du type $A^2 + \alpha A + \beta I = 0$ avec $\beta \neq 0$ donne l'inverse sans calcul. C'est un classique des écrits.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Inverse : calcul**

### Exercice 9 ★★

*Exo7, chapitre 8, mini-exercices du § 4, n° 1.*

Si possible, calculer l'inverse des matrices :
$$\begin{pmatrix} 3 & 1 \\ 7 & 2 \end{pmatrix},\qquad \begin{pmatrix} 2 & -3 \\ -5 & 4 \end{pmatrix},\qquad \begin{pmatrix} 0 & 2 \\ 3 & 0 \end{pmatrix},\qquad \begin{pmatrix} \alpha + 1 & 1 \\ 2 & \alpha \end{pmatrix}.$$

> [!success]- Corrigé
> Formule (Proposition 9) : si $ad - bc \neq 0$, $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ (on échange la diagonale, on change le signe de l'autre).
>
> - $ad - bc = 6 - 7 = -1$ : $\begin{pmatrix} 3 & 1 \\ 7 & 2 \end{pmatrix}^{-1} = -\begin{pmatrix} 2 & -1 \\ -7 & 3 \end{pmatrix} = \begin{pmatrix} -2 & 1 \\ 7 & -3 \end{pmatrix}$.
> - $ad - bc = 8 - 15 = -7$ : $\begin{pmatrix} 2 & -3 \\ -5 & 4 \end{pmatrix}^{-1} = -\frac17\begin{pmatrix} 4 & 3 \\ 5 & 2 \end{pmatrix} = \begin{pmatrix} -\frac47 & -\frac37 \\ -\frac57 & -\frac27 \end{pmatrix}$.
> - $ad - bc = 0 - 6 = -6$ : $\begin{pmatrix} 0 & 2 \\ 3 & 0 \end{pmatrix}^{-1} = -\frac16\begin{pmatrix} 0 & -2 \\ -3 & 0 \end{pmatrix} = \begin{pmatrix} 0 & \frac13 \\ \frac12 & 0 \end{pmatrix}$.
> - $ad - bc = (\alpha + 1)\alpha - 2 = \alpha^2 + \alpha - 2 = (\alpha - 1)(\alpha + 2)$.
>   - Si $\alpha \neq 1$ et $\alpha \neq -2$ : inversible et $\begin{pmatrix} \alpha + 1 & 1 \\ 2 & \alpha \end{pmatrix}^{-1} = \dfrac{1}{(\alpha - 1)(\alpha + 2)}\begin{pmatrix} \alpha & -1 \\ -2 & \alpha + 1 \end{pmatrix}$.
>   - Si $\alpha = 1$ ou $\alpha = -2$ : la formule ne s'applique pas. Pour $\alpha = 1$, la matrice $\begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}$ a deux lignes égales : son échelonnée réduite a une ligne nulle, donc elle n'est pas inversible (Théorème 3). Idem pour $\alpha = -2$ : $\begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}$, $L_2 = -2L_1$.

> [!warning]- À surveiller
> - La Proposition 9 dit « si $ad - bc \neq 0$ alors inversible ». Pour conclure « non inversible » quand $ad - bc = 0$, il faut un argument (lignes proportionnelles → ligne nulle → Théorème 3).
> - Discussion sur un paramètre : factoriser $ad - bc$ et traiter **à part** les valeurs qui l'annulent.
> - Signes : $-\frac17 \times (-3)$… écrire chaque coefficient.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★

*Exo7, chapitre 8, mini-exercices du § 4, n° 2.*

Soit $A(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$. Calculer $A(\theta)^{-1}$.

> [!success]- Corrigé
> $ad - bc = \cos^2\theta - (-\sin\theta)\sin\theta = \cos^2\theta + \sin^2\theta = 1 \neq 0$, donc $A(\theta)$ est inversible pour tout $\theta$ et
> $$A(\theta)^{-1} = \begin{pmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{pmatrix}.$$
> Comme $\cos(-\theta) = \cos\theta$ et $\sin(-\theta) = -\sin\theta$, c'est exactement $A(-\theta)$ :
> $$A(\theta)^{-1} = A(-\theta).$$
>
> *Pour plus tard* : $A(\theta)$ est la matrice de la **rotation** d'angle $\theta$ dans le plan. Son inverse est la rotation d'angle $-\theta$, et on remarque aussi que $A(\theta)^{-1} = A(\theta)^T$ (matrice orthogonale, thème 07 Produit scalaire et espaces euclidiens).

> [!warning]- À surveiller
> - $ad - bc$ : attention au double signe moins, $-(-\sin\theta)(\sin\theta) = +\sin^2\theta$.
> - Penser à $\cos^2 + \sin^2 = 1$ pour simplifier.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★

*Exo7, chapitre 8, mini-exercices du § 4, n° 3 (deux premières matrices).*

Calculer l'inverse des matrices
$$A = \begin{pmatrix} 1 & 3 & 0 \\ 2 & 1 & -1 \\ -2 & 1 & 1 \end{pmatrix} \qquad\text{et}\qquad B = \begin{pmatrix} 2 & -2 & 1 \\ 3 & 0 & 5 \\ 1 & 1 & 2 \end{pmatrix}.$$

> [!success]- Corrigé
> On part de $(A \mid I)$ et on fait les mêmes opérations des deux côtés jusqu'à $(I \mid A^{-1})$.
>
> **Matrice $A$.**
> - $L_2 \leftarrow L_2 - 2L_1$ : $(0,\ -5,\ -1 \mid -2,\ 1,\ 0)$ ; $L_3 \leftarrow L_3 + 2L_1$ : $(0,\ 7,\ 1 \mid 2,\ 0,\ 1)$.
> - $L_2 \leftarrow -\frac15 L_2$ : $(0,\ 1,\ \frac15 \mid \frac25,\ -\frac15,\ 0)$.
> - $L_3 \leftarrow L_3 - 7L_2$ : $(0,\ 0,\ -\frac25 \mid -\frac45,\ \frac75,\ 1)$, puis $L_3 \leftarrow -\frac52 L_3$ : $(0,\ 0,\ 1 \mid 2,\ -\frac72,\ -\frac52)$.
> - On remonte : $L_2 \leftarrow L_2 - \frac15 L_3$ : $(0,\ 1,\ 0 \mid 0,\ \frac12,\ \frac12)$ ; $L_1 \leftarrow L_1 - 3L_2$ : $(1,\ 0,\ 0 \mid 1,\ -\frac32,\ -\frac32)$.
> $$A^{-1} = \begin{pmatrix} 1 & -\frac32 & -\frac32 \\ 0 & \frac12 & \frac12 \\ 2 & -\frac72 & -\frac52 \end{pmatrix} = \frac12\begin{pmatrix} 2 & -3 & -3 \\ 0 & 1 & 1 \\ 4 & -7 & -5 \end{pmatrix}.$$
>
> **Matrice $B$.** On commence par $L_1 \leftrightarrow L_3$ pour avoir un pivot égal à 1.
> - $(1,\ 1,\ 2 \mid 0,\ 0,\ 1)$ ; $L_2 \leftarrow L_2 - 3L_1$ : $(0,\ -3,\ -1 \mid 0,\ 1,\ -3)$ ; $L_3 \leftarrow L_3 - 2L_1$ : $(0,\ -4,\ -3 \mid 1,\ 0,\ -2)$.
> - $L_2 \leftarrow -\frac13 L_2$ : $(0,\ 1,\ \frac13 \mid 0,\ -\frac13,\ 1)$.
> - $L_3 \leftarrow L_3 + 4L_2$ : $(0,\ 0,\ -\frac53 \mid 1,\ -\frac43,\ 2)$, puis $L_3 \leftarrow -\frac35 L_3$ : $(0,\ 0,\ 1 \mid -\frac35,\ \frac45,\ -\frac65)$.
> - $L_2 \leftarrow L_2 - \frac13 L_3$ : $(0,\ 1,\ 0 \mid \frac15,\ -\frac35,\ \frac75)$ ; $L_1 \leftarrow L_1 - L_2 - 2L_3$ : $(1,\ 0,\ 0 \mid 1,\ -1,\ 2)$.
> $$B^{-1} = \begin{pmatrix} 1 & -1 & 2 \\ \frac15 & -\frac35 & \frac75 \\ -\frac35 & \frac45 & -\frac65 \end{pmatrix} = \frac15\begin{pmatrix} 5 & -5 & 10 \\ 1 & -3 & 7 \\ -3 & 4 & -6 \end{pmatrix}.$$
>
> **Vérification** (une ligne suffit à attraper beaucoup d'erreurs) : ligne 1 de $B$ · colonne 1 de $B^{-1}$ $= 2 \times 1 + (-2) \times \frac15 + 1 \times (-\frac35) = 2 - \frac25 - \frac35 = 1$ ✓.

> [!warning]- À surveiller
> - **Tout** ce qu'on fait à gauche, on le fait à droite, y compris les échanges de lignes.
> - Signes en remplaçant (ton erreur du 13/11) : écrire chaque produit, par ex. $1 - 7 \times \frac15 = -\frac25$.
> - Finir par une vérification $AA^{-1} = I$, au moins sur une ligne.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★

*Exo7, chapitre 8, mini-exercices du § 4, n° 3 (troisième et quatrième matrices).*

Calculer l'inverse des matrices
$$C = \begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 2 & -2 & 0 \\ -1 & 2 & 0 & 1 \\ 0 & 2 & 1 & 3 \end{pmatrix} \qquad\text{et}\qquad D = \begin{pmatrix} 2 & 1 & 1 & 1 \\ 1 & 0 & 0 & 1 \\ 0 & 1 & -1 & 2 \\ 0 & 1 & 1 & 0 \end{pmatrix}.$$

> [!success]- Corrigé
> Même méthode : $(C \mid I_4) \to (I_4 \mid C^{-1})$.
>
> **Matrice $C$.** Début : $L_3 \leftarrow L_3 + L_1$ (seul zéro à créer en colonne 1), puis $L_2 \leftarrow \frac12 L_2$, puis $L_3 \leftarrow L_3 - 2L_2$ et $L_4 \leftarrow L_4 - 2L_2$, etc.
> $$C^{-1} = \begin{pmatrix} \frac12 & \frac13 & -\frac12 & \frac16 \\ \frac12 & \frac16 & \frac12 & -\frac16 \\ \frac12 & -\frac13 & \frac12 & -\frac16 \\ -\frac12 & 0 & -\frac12 & \frac12 \end{pmatrix} = \frac16\begin{pmatrix} 3 & 2 & -3 & 1 \\ 3 & 1 & 3 & -1 \\ 3 & -2 & 3 & -1 \\ -3 & 0 & -3 & 3 \end{pmatrix}.$$
>
> **Matrice $D$.** Début conseillé : $L_1 \leftrightarrow L_2$ pour avoir le pivot 1, puis $L_2 \leftarrow L_2 - 2L_1$.
> $$D^{-1} = \begin{pmatrix} 1 & -1 & 0 & -1 \\ 1 & -2 & \frac12 & -\frac12 \\ -1 & 2 & -\frac12 & \frac32 \\ -1 & 2 & 0 & 1 \end{pmatrix}.$$
>
> **Vérification** : ligne 1 de $D$ · colonne 1 de $D^{-1}$ $= 2 + 1 - 1 - 1 = 1$ ✓ ; ligne 1 de $D$ · colonne 2 $= -2 - 2 + 2 + 2 = 0$ ✓.

> [!warning]- À surveiller
> - En $4 \times 4$, les erreurs viennent de la longueur, pas de la difficulté : écrire les 8 colonnes à chaque étape, numéroter les opérations.
> - Les fractions arrivent vite : choisir un pivot égal à 1 quand c'est possible (échange de lignes).
> - Vérifier au moins une ligne complète de $DD^{-1}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★

*Exo7, chapitre 8, mini-exercices du § 4, n° 3 (dernière matrice).*

Calculer l'inverse de
$$E = \begin{pmatrix} 1 & 1 & 1 & 0 & 0 \\ 0 & 1 & 2 & 0 & 0 \\ -1 & 1 & 2 & 0 & 0 \\ 0 & 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 5 & 3 \end{pmatrix}.$$

> [!success]- Corrigé
> **Observation** : les trois premières lignes n'ont des coefficients que dans les colonnes 1 à 3, les deux dernières que dans les colonnes 4 et 5. Les opérations de Gauss sur les lignes 1-3 ne touchent jamais les lignes 4-5, et inversement : on inverse séparément les deux **blocs**
> $$P = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ -1 & 1 & 2 \end{pmatrix} \qquad\text{et}\qquad Q = \begin{pmatrix} 2 & 1 \\ 5 & 3 \end{pmatrix}.$$
>
> - $Q$ : $ad - bc = 6 - 5 = 1$, donc $Q^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}$.
> - $P$ : Gauss sur $(P \mid I_3)$ : $L_3 \leftarrow L_3 + L_1$ donne $(0,\ 2,\ 3 \mid 1,\ 0,\ 1)$ ; $L_3 \leftarrow L_3 - 2L_2$ donne $(0,\ 0,\ -1 \mid 1,\ -2,\ 1)$ ; $L_3 \leftarrow -L_3$ : $(0,\ 0,\ 1 \mid -1,\ 2,\ -1)$ ; puis on remonte. On obtient $P^{-1} = \begin{pmatrix} 0 & 1 & -1 \\ 2 & -3 & 2 \\ -1 & 2 & -1 \end{pmatrix}$.
>
> D'où
> $$E^{-1} = \begin{pmatrix} 0 & 1 & -1 & 0 & 0 \\ 2 & -3 & 2 & 0 & 0 \\ -1 & 2 & -1 & 0 & 0 \\ 0 & 0 & 0 & 3 & -1 \\ 0 & 0 & 0 & -5 & 2 \end{pmatrix}.$$
>
> **Vérification** : ligne 1 de $P$ · colonne 1 de $P^{-1}$ $= 0 + 2 - 1 = 1$ ✓ ; ligne 3 de $P$ · colonne 3 de $P^{-1}$ $= 1 + 2 - 2 = 1$ ✓.

> [!warning]- À surveiller
> - Repérer la structure par blocs **avant** de se lancer : on passe d'un $5 \times 5$ à un $3 \times 3$ et un $2 \times 2$.
> - Les zéros hors des blocs restent des zéros dans l'inverse.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Systèmes et matrices élémentaires**

### Exercice 14 ★★

*Exo7, chapitre 8, mini-exercices du § 5, n° 1.*

Écrire les systèmes suivants sous la forme $AX = B$, puis les résoudre en inversant la matrice $A$ **quand c'est possible**. Si ça ne l'est pas, expliquer pourquoi et résoudre autrement.
$$\text{(1)}\ \begin{cases} 2x + 4y = 7 \\ -2x + 3y = -14 \end{cases} \qquad \text{(2)}\ \begin{cases} x + z = 1 \\ -2y + 3z = 1 \\ x + z = 1 \end{cases} \qquad \text{(3)}\ \begin{cases} x + t = \alpha \\ x - 2y = \beta \\ x + y + t = 2 \\ y + t = 4 \end{cases}$$

> [!success]- Corrigé
> **(1)** $A = \begin{pmatrix} 2 & 4 \\ -2 & 3 \end{pmatrix}$, $X = \begin{pmatrix} x \\ y \end{pmatrix}$, $B = \begin{pmatrix} 7 \\ -14 \end{pmatrix}$. $ad - bc = 6 + 8 = 14 \neq 0$, donc
> $$A^{-1} = \frac{1}{14}\begin{pmatrix} 3 & -4 \\ 2 & 2 \end{pmatrix}, \qquad X = A^{-1}B = \frac{1}{14}\begin{pmatrix} 21 + 56 \\ 14 - 28 \end{pmatrix} = \begin{pmatrix} \frac{11}{2} \\ -1 \end{pmatrix}.$$
> Vérification : $11 - 4 = 7$ ✓ ; $-11 - 3 = -14$ ✓.
>
> **(2)** $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & -2 & 3 \\ 1 & 0 & 1 \end{pmatrix}$, $B = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$. La ligne 3 est égale à la ligne 1 : $L_3 \leftarrow L_3 - L_1$ donne une ligne nulle, la forme échelonnée réduite n'est pas $I_3$, donc **$A$ n'est pas inversible** (Théorème 3). *(Le livre a sans doute une coquille ici.)* On résout par le pivot : il reste $x + z = 1$ et $-2y + 3z = 1$, avec $z$ libre :
> $$\mathcal{S} = \left\{ \left(1 - z,\ \tfrac{3z - 1}{2},\ z\right) \ \middle|\ z \in \mathbb{R} \right\}.$$
> Une infinité de solutions : cohérent avec « pas inversible → aucune ou une infinité ».
>
> **(3)** L'inconnue $z$ n'apparaît pas : il y a 4 équations et 3 inconnues $x, y, t$. $A = \begin{pmatrix} 1 & 0 & 1 \\ 1 & -2 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ est $4 \times 3$, **pas carrée** : on ne peut pas parler de son inverse. *(Autre coquille probable du livre.)* Par substitution : (1) donne $x = \alpha - t$ ; dans (3), $\alpha - t + y + t = 2$ donc $y = 2 - \alpha$ ; (4) donne $t = 4 - y = 2 + \alpha$ ; donc $x = -2$. Reste (2) : $x - 2y = -2 - 4 + 2\alpha$ doit valoir $\beta$.
> - Si $\beta = 2\alpha - 6$ : une seule solution, $(x, y, t) = (-2,\ 2 - \alpha,\ 2 + \alpha)$.
> - Sinon : aucune solution.

> [!warning]- À surveiller
> - Avant d'écrire $X = A^{-1}B$, vérifier que $A$ est **carrée** et **inversible**.
> - Paramètre : écrire $\mathcal{S}$ avec **un seul** paramètre et « $| z \in \mathbb{R}$ » (ton erreur du 13/11 : ensemble circulaire et « $| z \in \mathbb{R}$ » oublié).
> - Vérifier la solution dans **toutes** les équations.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★

*Exo7, chapitre 8, mini-exercices du § 5, n° 2.*

1. Écrire les matrices $4 \times 4$ correspondant aux opérations élémentaires $L_2 \leftarrow \frac13 L_2$, $L_3 \leftarrow L_3 - \frac14 L_2$, $L_1 \leftrightarrow L_4$.
2. Sans calculs, écrire leurs inverses.
3. Écrire la matrice $4 \times 4$ de l'opération $L_1 \leftarrow L_1 - 2L_3 + 3L_4$.

> [!success]- Corrigé
> Règle : la matrice d'une opération = **l'opération appliquée à $I_4$**.
>
> **1.**
> $$E_{L_2 \leftarrow \frac13 L_2} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & \frac13 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix},\quad E_{L_3 \leftarrow L_3 - \frac14 L_2} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & -\frac14 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix},\quad E_{L_1 \leftrightarrow L_4} = \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix}.$$
> Le $-\frac14$ est en position $(3, 2)$ : ligne modifiée 3, ligne utilisée 2.
>
> **2.** L'inverse d'une matrice élémentaire est la matrice de l'**opération inverse** :
> - $L_2 \leftarrow 3L_2$ : même matrice avec $3$ à la place de $\frac13$ ;
> - $L_3 \leftarrow L_3 + \frac14 L_2$ : même matrice avec $+\frac14$ en $(3,2)$ ;
> - $L_1 \leftrightarrow L_4$ : elle-même ($E^2 = I_4$).
>
> **3.** On ajoute à la ligne 1 de $I_4$ : $-2$ fois la ligne 3 et $3$ fois la ligne 4 :
> $$\begin{pmatrix} 1 & 0 & -2 & 3 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}.$$
> (C'est le produit $E_{L_1 \leftarrow L_1 - 2L_3}\,E_{L_1 \leftarrow L_1 + 3L_4}$ : deux opérations élémentaires à la suite.)

> [!warning]- À surveiller
> - Position du coefficient pour $L_i \leftarrow L_i + \lambda L_j$ : **ligne $i$, colonne $j$**. Ne pas inverser.
> - Multiplier à **gauche** par $E$ agit sur les **lignes** de $A$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★

*Exo7, chapitre 8, mini-exercices du § 5, n° 3.*

Écrire les matrices suivantes sous forme échelonnée, puis échelonnée réduite :
$$M_1 = \begin{pmatrix} 1 & 2 & 3 \\ 1 & 4 & 0 \\ -2 & -2 & -3 \end{pmatrix},\qquad M_2 = \begin{pmatrix} 1 & 0 & 2 \\ 1 & -1 & 1 \\ 2 & -2 & 3 \end{pmatrix},\qquad M_3 = \begin{pmatrix} 2 & 0 & -2 & 0 \\ 0 & -1 & 1 & 0 \\ 1 & -2 & 1 & 4 \\ -1 & 2 & -1 & -2 \end{pmatrix}.$$

> [!success]- Corrigé
> **$M_1$.** $L_2 \leftarrow L_2 - L_1$ : $(0, 2, -3)$ ; $L_3 \leftarrow L_3 + 2L_1$ : $(0, 2, 3)$ ; $L_3 \leftarrow L_3 - L_2$ : $(0, 0, 6)$.
> $$\text{échelonnée : } \begin{pmatrix} 1 & 2 & 3 \\ 0 & 2 & -3 \\ 0 & 0 & 6 \end{pmatrix}, \qquad \text{échelonnée réduite : } I_3.$$
> (Trois pivots non nuls → on les ramène à 1 puis on fait des zéros au-dessus : on tombe sur $I_3$, donc $M_1$ est inversible.)
>
> **$M_2$.** $L_2 \leftarrow L_2 - L_1$ : $(0, -1, -1)$ ; $L_3 \leftarrow L_3 - 2L_1$ : $(0, -2, -1)$ ; $L_3 \leftarrow L_3 - 2L_2$ : $(0, 0, 1)$.
> $$\text{échelonnée : } \begin{pmatrix} 1 & 0 & 2 \\ 0 & -1 & -1 \\ 0 & 0 & 1 \end{pmatrix}, \qquad \text{échelonnée réduite : } I_3.$$
>
> **$M_3$.** $L_3 \leftarrow L_3 - \frac12 L_1$ : $(0, -2, 2, 4)$ ; $L_4 \leftarrow L_4 + \frac12 L_1$ : $(0, 2, -2, -2)$. Puis $L_3 \leftarrow L_3 - 2L_2$ : $(0, 0, 0, 4)$ ; $L_4 \leftarrow L_4 + 2L_2$ : $(0, 0, 0, -2)$. Puis $L_4 \leftarrow L_4 + \frac12 L_3$ : ligne nulle.
> $$\text{échelonnée : } \begin{pmatrix} 2 & 0 & -2 & 0 \\ 0 & -1 & 1 & 0 \\ 0 & 0 & 0 & 4 \\ 0 & 0 & 0 & 0 \end{pmatrix}.$$
> Réduction : $L_1 \leftarrow \frac12 L_1$, $L_2 \leftarrow -L_2$, $L_3 \leftarrow \frac14 L_3$ (pivots à 1) ; les colonnes des pivots ont déjà des zéros ailleurs :
> $$\text{échelonnée réduite : } \begin{pmatrix} 1 & 0 & -1 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{pmatrix}.$$
> La colonne 3 n'a pas de pivot : elle peut garder des coefficients non nuls. $M_3$ n'est pas inversible (ligne nulle).

> [!warning]- À surveiller
> - La forme échelonnée n'est pas unique (elle dépend des opérations choisies), la forme échelonnée **réduite** l'est (Théorème 2) : compare-toi sur la réduite.
> - Réduite = pivots égaux à 1 **et** seuls non nuls de **leur colonne**. Les colonnes sans pivot ne sont pas concernées.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 6 — Triangulaires, transposée, trace, symétriques**

### Exercice 17 ★★

*Exo7, chapitre 8, mini-exercices du § 6, n° 1 et 2.*

Soient $A, B \in M_n(\mathbb{K})$.

1. Montrer que si $A$ et $B$ sont triangulaires supérieures, alors $A + B$ l'est aussi. Montrer que c'est aussi vrai pour $AB$.
2. Montrer que si $A$ est triangulaire supérieure, alors $A^T$ est triangulaire inférieure. Et si $A$ est diagonale ?

> [!success]- Corrigé
> Rappel : $A$ triangulaire supérieure $\iff$ pour tous $i, j$ : $i > j \Rightarrow a_{ij} = 0$.
>
> **1. Somme.** Soient $i > j$. Alors $a_{ij} = 0$ et $b_{ij} = 0$, donc le coefficient $(i,j)$ de $A + B$ vaut $a_{ij} + b_{ij} = 0$. Donc $A + B$ est triangulaire supérieure.
>
> **Produit.** Soient $i > j$. Le coefficient $(i, j)$ de $AB$ est
> $$c_{ij} = \sum_{k=1}^{n} a_{ik} b_{kj}.$$
> Pour chaque $k$ : si $k < i$, alors $a_{ik} = 0$ ; si $k \geqslant i$, alors $k \geqslant i > j$, donc $b_{kj} = 0$. Chaque terme $a_{ik}b_{kj}$ est nul (disjonction de cas sur $k$), donc $c_{ij} = 0$ : $AB$ est triangulaire supérieure.
>
> **2.** Le coefficient $(i, j)$ de $A^T$ est $a_{ji}$. Soient $i < j$ : alors $j > i$, donc $a_{ji} = 0$ ($A$ triangulaire supérieure). Ainsi $i < j \Rightarrow (A^T)_{ij} = 0$ : $A^T$ est triangulaire inférieure.
>
> Si $A$ est diagonale, elle est triangulaire supérieure et inférieure, donc $A^T$ aussi : $A^T$ est diagonale, et même $A^T = A$ (les coefficients diagonaux ne bougent pas, les autres sont nuls).

> [!warning]- À surveiller
> - Pour le produit, l'argument clé est la **disjonction de cas** sur l'indice $k$ ($k < i$ ou $k \geqslant i$) : c'est elle qu'il faut rédiger.
> - Commencer par « Soient $i > j$ » : on ne prouve quelque chose que pour les coefficients sous la diagonale.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★

*Exo7, chapitre 8, mini-exercices du § 6, n° 3 et 4.*

1. Soit $A = \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix}$. Calculer $A^T A$, puis $A A^T$.
2. Soit $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Calculer $\operatorname{tr}(A A^T)$.

> [!success]- Corrigé
> **1.** $A$ est $n \times 1$, $A^T = (x_1\ x_2\ \cdots\ x_n)$ est $1 \times n$.
> - $A^T A$ est $1 \times 1$ : $A^T A = \left(x_1^2 + x_2^2 + \cdots + x_n^2\right)$. C'est le produit scalaire de $A$ avec lui-même (carré de la longueur du vecteur).
> - $A A^T$ est $n \times n$, de coefficient $(i, j)$ égal à $x_i x_j$ :
> $$A A^T = \begin{pmatrix} x_1^2 & x_1x_2 & \cdots & x_1x_n \\ x_2x_1 & x_2^2 & \cdots & x_2x_n \\ \vdots & & \ddots & \vdots \\ x_nx_1 & x_nx_2 & \cdots & x_n^2 \end{pmatrix}.$$
> Elle est symétrique, comme le dit l'exemple 22 du cours.
>
> **2.** $A^T = \begin{pmatrix} a & c \\ b & d \end{pmatrix}$ et $A A^T = \begin{pmatrix} a^2 + b^2 & ac + bd \\ ca + db & c^2 + d^2 \end{pmatrix}$, donc
> $$\operatorname{tr}(A A^T) = a^2 + b^2 + c^2 + d^2,$$
> la somme des carrés de tous les coefficients. En particulier $\operatorname{tr}(AA^T) = 0 \iff A = 0$ (sur $\mathbb{R}$).

> [!warning]- À surveiller
> - Regarder les tailles d'abord : $A^TA$ et $AA^T$ n'ont pas du tout la même taille.
> - La trace ne demande que les coefficients **diagonaux** : inutile de calculer le reste pour la question 2.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★

*Exo7, chapitre 8, mini-exercices du § 6, n° 5.*

Soit $A$ une matrice $2 \times 2$ inversible. Montrer que si $A$ est symétrique, alors $A^{-1}$ aussi. Et si $A$ est antisymétrique ?

> [!success]- Corrigé
> **Symétrique.** $A = \begin{pmatrix} a & b \\ b & d \end{pmatrix}$ avec $ad - b^2 \neq 0$ (inversible). Par la formule du § 4 :
> $$A^{-1} = \frac{1}{ad - b^2}\begin{pmatrix} d & -b \\ -b & a \end{pmatrix},$$
> qui est symétrique (les deux coefficients hors diagonale sont égaux).
>
> *Preuve valable en toute taille* (Théorème 5, point 5) : $(A^{-1})^T = (A^T)^{-1} = A^{-1}$.
>
> **Antisymétrique.** Les coefficients diagonaux sont nuls : $A = \begin{pmatrix} 0 & b \\ -b & 0 \end{pmatrix}$, avec $ad - bc = 0 - (b)(-b) = b^2 \neq 0$, donc $b \neq 0$. Alors
> $$A^{-1} = \frac{1}{b^2}\begin{pmatrix} 0 & -b \\ b & 0 \end{pmatrix} = \begin{pmatrix} 0 & -\frac1b \\ \frac1b & 0 \end{pmatrix},$$
> qui est antisymétrique. En toute taille : $(A^{-1})^T = (A^T)^{-1} = (-A)^{-1} = -A^{-1}$.

> [!warning]- À surveiller
> - Antisymétrique $\Rightarrow$ diagonale nulle : $a_{ii} = -a_{ii}$ donne $a_{ii} = 0$. C'est ce qui fixe la forme de $A$.
> - $(-A)^{-1} = -A^{-1}$ : vérifier par $(-A)(-A^{-1}) = AA^{-1} = I$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★★

*Exo7, chapitre 8, mini-exercices du § 6, n° 6.*

Le cours montre que toute matrice carrée $A$ s'écrit $A = S + T$ avec $S$ symétrique et $T$ antisymétrique (exemple 24). Montrer que cette décomposition est **unique**.

> [!success]- Corrigé
> Méthode classique de l'unicité (comme pour l'inverse, Proposition 5) : on suppose **deux** décompositions et on montre qu'elles sont égales.
>
> Supposons $A = S + T = S' + T'$ avec $S, S'$ symétriques et $T, T'$ antisymétriques. Alors
> $$M := S - S' = T' - T.$$
> - $M = S - S'$ est symétrique : $M^T = S^T - S'^T = S - S' = M$.
> - $M = T' - T$ est antisymétrique : $M^T = T'^T - T^T = -T' + T = -M$.
>
> Donc $M = M^T = -M$, d'où $2M = 0$ et $M = 0$. Ainsi $S = S'$ et $T = T'$ : la décomposition est unique.
>
> *Bonus* : en transposant $A = S + T$, on obtient $A^T = S - T$, d'où $S = \frac12(A + A^T)$ et $T = \frac12(A - A^T)$ : les formules du cours sont les seules possibles.

> [!warning]- À surveiller
> - Unicité = « supposons deux objets qui conviennent, montrons qu'ils sont égaux ». Ne pas confondre avec l'existence (déjà faite dans le cours).
> - Une matrice à la fois symétrique et antisymétrique est nulle : c'est le cœur de la preuve, à justifier ($M = -M \Rightarrow M = 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiche Exo7 « Calculs sur les matrices »

*Énoncés de la fiche officielle [[30 - Cours gratuits/26 - Exo7 - Calculs sur les matrices (exercices).pdf|26 · Exo7]]. Corrigés rédigés pour toi, vérifiés par calcul exact.*

### Exercice 21 ★
*Exo7, fiche « Calculs sur les matrices », exercice 1.*

Effectuer le produit des matrices :
$$\begin{pmatrix} 2 & 1 \\ 3 & 2 \end{pmatrix} \times \begin{pmatrix} 1 & -1 \\ 1 & 2 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 2 & 0 \\ 3 & 1 & 4 \end{pmatrix} \times \begin{pmatrix} -1 & -1 & 0 \\ 1 & 4 & -1 \\ 2 & 1 & 2 \end{pmatrix}, \qquad \begin{pmatrix} a & b & c \\ c & b & a \\ 1 & 1 & 1 \end{pmatrix} \times \begin{pmatrix} 1 & a & c \\ 1 & b & b \\ 1 & c & a \end{pmatrix}.$$

> [!success]- Corrigé
> $$\begin{pmatrix} 3 & 0 \\ 5 & 1 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 7 & -2 \\ 6 & 5 & 7 \end{pmatrix}, \qquad \begin{pmatrix} a + b + c & a^2 + b^2 + c^2 & b^2 + 2ac \\ a + b + c & b^2 + 2ac & a^2 + b^2 + c^2 \\ 3 & a + b + c & a + b + c \end{pmatrix}.$$
> Exemple : coefficient $(1, 3)$ du troisième produit = $a \cdot c + b \cdot b + c \cdot a = b^2 + 2ac$.

> [!warning]- À surveiller
> - Le deuxième produit : $(2 \times 3)(3 \times 3) = 2 \times 3$. Vérifier les tailles avant de calculer.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Calculs sur les matrices », exercice 2.* ⚠️ *(formules de trigonométrie)*

Soit $A(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ pour $\theta \in \mathbb{R}$. Calculer $A(\theta) \times A(\theta')$ et $\big(A(\theta)\big)^n$ pour $n \geqslant 1$.

> [!tip]- Indication
> Utilise $\cos(\theta + \theta') = \cos\theta\cos\theta' - \sin\theta\sin\theta'$ et $\sin(\theta + \theta') = \sin\theta\cos\theta' + \cos\theta\sin\theta'$. Pour la puissance, récurrence.

> [!success]- Corrigé
> $$A(\theta)A(\theta') = \begin{pmatrix} \cos\theta\cos\theta' - \sin\theta\sin\theta' & -(\cos\theta\sin\theta' + \sin\theta\cos\theta') \\ \sin\theta\cos\theta' + \cos\theta\sin\theta' & \cos\theta\cos\theta' - \sin\theta\sin\theta' \end{pmatrix} = A(\theta + \theta').$$
> Par récurrence, $A(\theta)^n = A(n\theta)$ : vrai pour $n = 1$, et si $A(\theta)^n = A(n\theta)$, alors $A(\theta)^{n+1} = A(n\theta)A(\theta) = A((n+1)\theta)$.
> *(Géométriquement : composer deux rotations, c'est ajouter les angles.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★★
*Exo7, fiche « Calculs sur les matrices », exercice 3.*

Soient $A$ et $B \in \mathcal{M}_n(\mathbb{R})$ telles que pour tout $X \in \mathcal{M}_n(\mathbb{R})$, $\operatorname{tr}(AX) = \operatorname{tr}(BX)$. Montrer que $A = B$.

> [!tip]- Indication
> Choisis bien $X$ : la matrice $E_{ji}$ qui a un seul coefficient non nul, égal à $1$, en position $(j, i)$. Calcule $\operatorname{tr}(AE_{ji})$.

> [!success]- Corrigé
> Soient $i, j \in ⟦1, n⟧$ et $E_{ji}$ la matrice dont le seul coefficient non nul est un $1$ en position $(j, i)$. Le coefficient $(k, l)$ de $AE_{ji}$ est $\sum_m a_{km}(E_{ji})_{ml} = a_{kj}$ si $l = i$, et $0$ sinon. Sa trace est donc la somme des $(AE_{ji})_{kk}$, où seul $k = i$ contribue : $\operatorname{tr}(AE_{ji}) = a_{ij}$. De même $\operatorname{tr}(BE_{ji}) = b_{ij}$. L'hypothèse avec $X = E_{ji}$ donne $a_{ij} = b_{ij}$, pour tous $i, j$ : $A = B$.

> [!warning]- À surveiller
> - « Pour tout $X$ » permet de choisir des $X$ particuliers : c'est souvent la clé.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★
*Exo7, fiche « Calculs sur les matrices », exercice 4.*

Que peut-on dire d'une matrice $A \in \mathcal{M}_n(\mathbb{R})$ qui vérifie $\operatorname{tr}(A\,{}^t\!A) = 0$ ?

> [!tip]- Indication
> Calcule les coefficients diagonaux de $A\,{}^t\!A$ (tu l'as fait en taille 2 dans la partie 1).

> [!success]- Corrigé
> Le coefficient $(i, i)$ de $A\,{}^t\!A$ est $\sum_{j} a_{ij}a_{ij} = \sum_j a_{ij}^2$. Donc $\operatorname{tr}(A\,{}^t\!A) = \sum_{i,j} a_{ij}^2$, somme de carrés de réels. Elle est nulle si et seulement si tous les $a_{ij}$ sont nuls : **$A = 0$**.

> [!warning]- À surveiller
> - Le résultat utilise que les coefficients sont **réels** (dans $\mathbb{C}$, $i^2 + 1^2 = 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Calculs sur les matrices », exercice 5 (sauf la matrice à coefficient complexe $\alpha$).*

Calculer (s'il existe) l'inverse des matrices :
$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}, \qquad \begin{pmatrix} 1 & 2 & 1 \\ 1 & 2 & -1 \\ -2 & -2 & -1 \end{pmatrix}, \qquad \begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{pmatrix},$$
puis, pour $n \geqslant 2$, de la matrice $U \in \mathcal{M}_n(\mathbb{R})$ triangulaire supérieure dont tous les coefficients sur et au-dessus de la diagonale valent $1$, et de la matrice $V$ dont le coefficient $(i, j)$ vaut $j - i + 1$ si $j \geqslant i$ et $0$ sinon (première ligne $1, 2, 3, \ldots, n$).

> [!tip]- Indication
> La troisième est $J - I_4$ ($J$ remplie de $1$, $J^2 = 4J$) : cherche l'inverse sous la forme $aI_4 + bJ$. Pour $U$ et $V$ : écris $U = I + N + N^2 + \cdots + N^{n-1}$ avec $N$ la matrice des $1$ juste au-dessus de la diagonale ($N^n = 0$), et remarque que $V = U^2$.

> [!success]- Corrigé
> 1. Si $ad - bc \neq 0$ : $\frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$. Si $ad - bc = 0$, les lignes sont proportionnelles et la matrice n'est pas inversible.
> 2. Par la méthode de Gauss : $\begin{pmatrix} -1 & 0 & -1 \\ \frac34 & \frac14 & \frac12 \\ \frac12 & -\frac12 & 0 \end{pmatrix}$ (vérifié : le produit donne $I_3$).
> 3. $(J - I)(aI + bJ) = -aI + (a - b + 4b)J = -aI + (a + 3b)J$. Pour obtenir $I$ : $a = -1$ et $b = \frac13$. L'inverse est $\frac13 J - I_4$ : des $-\frac23$ sur la diagonale et des $\frac13$ ailleurs.
> 4. $U = I + N + \cdots + N^{n-1}$ et $(I - N)U = I - N^n = I$ (télescopage), de même $U(I - N) = I$. Donc $U^{-1} = I - N$ : des $1$ sur la diagonale, des $-1$ juste au-dessus, des $0$ ailleurs.
> 5. Le coefficient $(i, j)$ de $U^2$ est le nombre de $k$ tels que $i \leqslant k \leqslant j$, soit $j - i + 1$ : donc $V = U^2$ et $V^{-1} = (U^{-1})^2 = (I - N)^2 = I - 2N + N^2$ : des $1$ sur la diagonale, des $-2$ juste au-dessus, des $1$ encore au-dessus, des $0$ ailleurs.

> [!warning]- À surveiller
> - Repérer une structure ($J - I$, $I + N + N^2 + \cdots$) évite un pivot de Gauss en taille $n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★
*Exo7, fiche « Calculs sur les matrices », exercice 6.*

Soit $A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & -1 & 1 \\ 1 & -2 & 0 \end{pmatrix}$. Calculer $A^3 - A$. En déduire que $A$ est inversible, puis déterminer $A^{-1}$.

> [!tip]- Indication
> Même idée que la relation $2A - A^2 = I$ de la partie 1 : factorise par $A$.

> [!success]- Corrigé
> $A^2 = \begin{pmatrix} 3 & -4 & 2 \\ 1 & -1 & -1 \\ 1 & 2 & 0 \end{pmatrix}$ et $A^3 - A = 4I_3$. Donc $A \cdot \frac14(A^2 - I_3) = I_3 = \frac14(A^2 - I_3) \cdot A$ : $A$ est inversible et
> $$A^{-1} = \frac14(A^2 - I_3) = \frac14\begin{pmatrix} 2 & -4 & 2 \\ 1 & -2 & -1 \\ 1 & 2 & -1 \end{pmatrix}.$$

> [!warning]- À surveiller
> - $A^3 - A = A(A^2 - I_3)$ : le « $1$ » devient $I_3$ quand on factorise.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★★
*Exo7, fiche « Calculs sur les matrices », exercice 7.*

Soit $M \in \mathcal{M}_n(\mathbb{R})$ antisymétrique.
1. Montrer que $I + M$ est inversible.
2. Soit $A = (I - M)(I + M)^{-1}$. Montrer que ${}^t\!A = A^{-1}$.

> [!tip]- Indication
> 1. Avec le corollaire 1 du cours, il suffit de montrer que $(I + M)X = 0$ implique $X = 0$. Regarde le nombre ${}^t\!XMX$ et son transposé.
> 2. $I + M$ et $I - M$ commutent.

> [!success]- Corrigé
> 1. Soit $X$ une colonne telle que $(I + M)X = 0$, c'est-à-dire $MX = -X$. Le nombre (matrice $1 \times 1$) $s = {}^t\!XMX$ est égal à son transposé : $s = {}^t\!X\,{}^t\!M X = -{}^t\!XMX = -s$, donc $s = 0$. Mais $s = {}^t\!X(-X) = -(x_1^2 + \cdots + x_n^2)$. Donc $x_1^2 + \cdots + x_n^2 = 0$ et $X = 0$. Par le corollaire 1, $I + M$ est inversible.
> 2. $-M$ est aussi antisymétrique, donc $I - M$ est inversible (même raisonnement). On a ${}^t(I + M) = I - M$ et ${}^t(I - M) = I + M$, donc
> $${}^t\!A = {}^t\big((I + M)^{-1}\big)\,{}^t(I - M) = (I - M)^{-1}(I + M).$$
> Et $A^{-1} = (I + M)(I - M)^{-1}$. Or $(I - M)(I + M) = I - M^2 = (I + M)(I - M)$ ; en multipliant à gauche et à droite par $(I - M)^{-1}$, on obtient $(I + M)(I - M)^{-1} = (I - M)^{-1}(I + M)$. Donc ${}^t\!A = A^{-1}$.

> [!warning]- À surveiller
> - ${}^t(B^{-1}) = ({}^t B)^{-1}$ et ${}^t(BC) = {}^t C\,{}^t B$ : l'ordre s'inverse.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 28 ★★★
*Exo7, fiche « Calculs sur les matrices », exercice 8.*

Soit $A = (a_{i,j}) \in \mathcal{M}_n(\mathbb{R})$ telle que pour tout $i \in ⟦1, n⟧$, $|a_{i,i}| > \sum_{j \neq i} |a_{i,j}|$. Montrer que $A$ est inversible.

> [!tip]- Indication
> Par l'absurde, avec le corollaire 1 : suppose $AX = 0$ avec $X \neq 0$, et regarde la ligne $i$ où $|x_i|$ est le plus grand.

> [!success]- Corrigé
> Soit $X$ tel que $AX = 0$ ; supposons $X \neq 0$. Choisissons $i$ tel que $|x_i| = \max_j |x_j| > 0$. La ligne $i$ de $AX = 0$ donne $a_{ii}x_i = -\sum_{j \neq i} a_{ij}x_j$, d'où
> $$|a_{ii}|\,|x_i| \leqslant \sum_{j \neq i} |a_{ij}|\,|x_j| \leqslant \Big(\sum_{j \neq i} |a_{ij}|\Big)|x_i| < |a_{ii}|\,|x_i|,$$
> ce qui est absurde. Donc $AX = 0 \Rightarrow X = 0$, et $A$ est inversible (corollaire 1).

> [!warning]- À surveiller
> - Le choix du **plus grand** $|x_i|$ est l'idée : il permet de majorer tous les $|x_j|$ par $|x_i|$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales 2013 et 2017

*Deux extraits faisables avec le chapitre 8. Sujets complets dans [[20 - Annales PDF/2013 - Épreuve 2.pdf|2013, épreuve 2]] (page 1) et [[20 - Annales PDF/2017 - Épreuve 2.pdf|2017, épreuve 2]] (pages 6-7).*

**CAPES 2013, épreuve 2, problème 1 « Puissances de matrices », partie A** — *c'est celle qu'on a commencée ensemble pas à pas : ne déplie pas le corrigé avant d'avoir fini.*

Une suite de matrices converge si chacun de ses coefficients converge ; la limite est la matrice des limites. On considère les suites $(x_n)$ et $(y_n)$ définies par $x_0 \in \mathbb{R}$, $y_0 \in \mathbb{R}$ et, pour tout $n \in \mathbb{N}$,
$$x_{n+1} = \frac45 x_n + \frac25 y_n, \qquad y_{n+1} = \frac15 x_n + \frac35 y_n.$$
On pose $A = \frac15\begin{pmatrix} 4 & 2 \\ 1 & 3 \end{pmatrix}$.

### Exercice 29 ★★★ (annale)
1. Pour $n \in \mathbb{N}$, exprimer $\binom{x_n}{y_n}$ en fonction de $A^n$ et de $\binom{x_0}{y_0}$.
2. Montrer qu'il existe une matrice diagonale $D$ telle que $A = PDP^{-1}$, où $P = \begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}$.
3. Pour tout $n \in \mathbb{N}$, déterminer une expression de $A^n$ en fonction de $n$.
4. Établir que la suite $(A^n)_{n \in \mathbb{N}}$ est convergente et préciser sa limite.
5. Démontrer que les suites $(x_n)$ et $(y_n)$ convergent et déterminer leurs limites en fonction de $x_0$ et $y_0$.

> [!tip]- Indications
> 1. Pose $X_n = \binom{x_n}{y_n}$ et calcule $AX_n$. Puis récurrence.
> 2. Montre que $P$ est inversible, calcule $D = P^{-1}AP$ et constate qu'elle est diagonale.
> 3. Récurrence : $A^n = PD^nP^{-1}$.
> 4. $\left(\frac25\right)^n \to 0$.

> [!success]- Corrigé
> 1. Avec $X_n = \binom{x_n}{y_n}$ : $AX_n = \binom{\frac45x_n + \frac25y_n}{\frac15x_n + \frac35y_n} = X_{n+1}$. Par récurrence ($X_0 = A^0X_0$ ; si $X_n = A^nX_0$, alors $X_{n+1} = AX_n = A^{n+1}X_0$), on obtient $X_n = A^nX_0$ pour tout $n$.
> 2. $\det P = -2 - 1 = -3 \neq 0$, donc $P$ est inversible et $P^{-1} = \frac13\begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}$. Puis $AP = \begin{pmatrix} 2 & \frac25 \\ 1 & -\frac25 \end{pmatrix}$ et $D = P^{-1}AP = \begin{pmatrix} 1 & 0 \\ 0 & \frac25 \end{pmatrix}$, diagonale ; donc $A = PDP^{-1}$.
> 3. Par récurrence, $A^n = PD^nP^{-1}$ (même preuve que dans ton sujet d'entraînement). Avec $q = \left(\frac25\right)^n$ :
> $$A^n = \frac13\begin{pmatrix} 2 + q & 2 - 2q \\ 1 - q & 1 + 2q \end{pmatrix}.$$
> 4. $0 < \frac25 < 1$, donc $q \to 0$ ; chaque coefficient converge : $\lim A^n = \frac13\begin{pmatrix} 2 & 2 \\ 1 & 1 \end{pmatrix}$.
> 5. $x_n = \frac{(2 + q)x_0 + (2 - 2q)y_0}{3} \to \frac{2(x_0 + y_0)}{3}$ et $y_n = \frac{(1 - q)x_0 + (1 + 2q)y_0}{3} \to \frac{x_0 + y_0}{3}$.

> [!warning]- À surveiller
> - Question 2 : **justifier** que $P$ est inversible avant d'écrire $P^{-1}$.
> - Questions 1 et 3 : ce sont des récurrences, à rédiger comme telles (pas de « et ainsi de suite »).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2017, épreuve 2, problème 2 « PageRank », partie B : matrices stochastiques.**

Les vecteurs de $\mathbb{R}^n$ sont écrits **en ligne** : $X = (x_1, \ldots, x_n)$, de sorte que $XA$ a un sens. On dit que $X$ est une **densité de probabilité** si pour tout $i \in ⟦1, n⟧$, $x_i \geqslant 0$ et $x_1 + \cdots + x_n = 1$. On dit que $A \in \mathcal{M}_n(\mathbb{R})$ est une **matrice stochastique** si chaque ligne de $A$ est une densité de probabilité. Une suite de vecteurs (ou de matrices) converge si chaque coordonnée (chaque coefficient) converge.

### Exercice 30 ★★★ (annale)
1. *(B.I)* Soit $A \in \mathcal{M}_n(\mathbb{R})$ dont tous les coefficients sont positifs ou nuls. Montrer que $A$ est une matrice stochastique si et seulement si $A\begin{pmatrix} 1 \\ \vdots \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ \vdots \\ 1 \end{pmatrix}$.
2. *(B.III)* Soit $A$ une matrice stochastique et $X$ une densité de probabilité. Montrer que $XA$ est une densité de probabilité.
3. *(B.IV)* Soient $A$ et $B$ deux matrices stochastiques. Montrer que $AB$ est stochastique, puis que pour $\alpha \in [0, 1]$, $\alpha A + (1 - \alpha)B$ est stochastique.
4. *(B.V)* Soit $(X^{(k)})_{k \geqslant 0}$ une suite de vecteurs de $\mathbb{R}^n$ qui converge vers $X$. Montrer que si chaque $X^{(k)}$ est une densité de probabilité, alors $X$ aussi.
5. *(B.VI)* Soit $(A^{(k)})_{k \geqslant 0}$ une suite de matrices qui converge vers $A$. Montrer que si chaque $A^{(k)}$ est stochastique, alors $A$ aussi.

> [!tip]- Indications
> Note $U$ la colonne remplie de $1$.
> 1. La ligne $i$ de $AU$ est la somme des coefficients de la ligne $i$ de $A$.
> 2. Calcule une coordonnée de $XA$, puis la somme des coordonnées (échange des deux sommes).
> 3. Utilise la question 1 : $ABU = A(BU)$.
> 4. Passe à la limite dans $x_i^{(k)} \geqslant 0$ et dans la somme.
> 5. Applique 4 à chaque ligne.

> [!success]- Corrigé
> Notons $U$ la colonne de $n$ coefficients égaux à $1$.
> 1. Le coefficient $i$ de $AU$ est $a_{i1} + \cdots + a_{in}$, la somme de la ligne $i$. Les coefficients étant positifs, « chaque ligne est une densité » équivaut à « chaque somme de ligne vaut $1$ », c'est-à-dire $AU = U$.
> 2. Coordonnée $j$ de $XA$ : $\sum_i x_ia_{ij} \geqslant 0$ (somme de produits de positifs). Somme des coordonnées : $\sum_j\sum_i x_ia_{ij} = \sum_i x_i\big(\sum_j a_{ij}\big) = \sum_i x_i = 1$. Donc $XA$ est une densité.
> 3. Les coefficients de $AB$ sont des sommes de produits de positifs, donc positifs, et $ABU = A(BU) = AU = U$ : par 1, $AB$ est stochastique. Pour $\alpha \in [0, 1]$, les coefficients $\alpha a_{ij} + (1 - \alpha)b_{ij}$ sont positifs et $(\alpha A + (1 - \alpha)B)U = \alpha U + (1 - \alpha)U = U$.
> 4. Pour chaque $i$, $x_i^{(k)} \geqslant 0$ pour tout $k$, donc à la limite $x_i \geqslant 0$ (passage à la limite dans une inégalité large). Et $x_1^{(k)} + \cdots + x_n^{(k)} = 1$ pour tout $k$ ; la limite d'une somme **finie** est la somme des limites, donc $x_1 + \cdots + x_n = 1$.
> 5. Pour chaque $i$, la ligne $i$ de $A^{(k)}$ converge vers la ligne $i$ de $A$ (coefficient par coefficient) et c'est une densité pour tout $k$ ; par 4, la ligne $i$ de $A$ est une densité. Donc $A$ est stochastique.

> [!warning]- À surveiller
> - Question 4 : le passage à la limite conserve les inégalités **larges** ($\geqslant$), pas les strictes.
> - Bien distinguer ligne ($X$, $XA$) et colonne ($U$, $AU$) : les tailles doivent toujours être compatibles.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
