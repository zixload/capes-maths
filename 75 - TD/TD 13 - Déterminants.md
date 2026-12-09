---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 13"
---

# TD 13 — Déterminants

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/02 - Matrices et déterminants|Thème 2 — Matrices et déterminants]] · même thème : TD 8, TD 12 · en partie : TD 31.

**Cours** : [[15 - Notes de cours/02 - Matrices et déterminants/04 - Déterminants|Déterminants]] · livre Exo7 Algèbre, chapitre 13.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Petites tailles** : $\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$. En taille 3, **règle de Sarrus** : on ajoute les trois produits « descendants » (parallèles à la diagonale) et on retranche les trois produits « montants ». Elle ne marche **qu'en taille 3**.
> - $|\det(u, v)|$ est l'aire du parallélogramme construit sur $u, v \in \mathbb{R}^2$ ; $|\det(u, v, w)|$ est le volume du parallélépipède construit sur $u, v, w \in \mathbb{R}^3$.
>
> **Définition** : $\det$ est l'unique application de $\mathcal{M}_n(\mathbb{K})$ dans $\mathbb{K}$ linéaire par rapport à chaque colonne, qui change de signe quand on échange deux colonnes, et telle que $\det I_n = 1$.
>
> **Opérations élémentaires** (sur les colonnes, et aussi sur les lignes) :
> - $C_i \leftarrow \lambda C_i$ multiplie le déterminant par $\lambda$ ; donc $\det(\lambda A) = \lambda^n \det A$ ;
> - $C_i \leftarrow C_i + \lambda C_j$ ($j \neq i$) ne le change pas ;
> - $C_i \leftrightarrow C_j$ le change en son opposé.
> - Si les colonnes (ou les lignes) sont liées, en particulier si deux sont égales ou si l'une est nulle, $\det A = 0$.
> - Le déterminant d'une matrice **triangulaire** est le produit des coefficients diagonaux.
>
> **Propriétés** : $\det(AB) = \det A \det B$ ; $\det({}^tA) = \det A$ ; $A$ est inversible $\iff$ $\det A \neq 0$, et alors $\det(A^{-1}) = \frac{1}{\det A}$. Deux matrices semblables ont même déterminant : c'est le **déterminant de l'endomorphisme**.
>
> **Développement** suivant la ligne $i$ : $\det A = \sum_{j=1}^{n} a_{ij}C_{ij}$, où le **cofacteur** $C_{ij} = (-1)^{i+j}\det A_{ij}$ et $A_{ij}$ est la matrice extraite en supprimant la ligne $i$ et la colonne $j$ (signes en damier, $+$ en haut à gauche). De même suivant une colonne. On développe suivant une ligne ou une colonne **riche en zéros**, après en avoir fabriqué par opérations élémentaires.
>
> **Comatrice** : $A \times {}^t\operatorname{Com}(A) = {}^t\operatorname{Com}(A) \times A = (\det A)I_n$, donc $A^{-1} = \frac{1}{\det A}\,{}^t\operatorname{Com}(A)$ si $\det A \neq 0$.
>
> **Applications** :
> - **Cramer** : si $\det A \neq 0$, l'unique solution de $AX = B$ est donnée par $x_j = \frac{\det A_j}{\det A}$, où $A_j$ est $A$ dont la $j$-ième colonne est remplacée par $B$.
> - $n$ vecteurs de $\mathbb{K}^n$ forment une base $\iff$ le déterminant de leurs coordonnées est non nul.
> - Le rang d'une matrice est la taille maximale d'une matrice carrée extraite de déterminant non nul (un **mineur** non nul).

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 13 d'Exo7, avec des corrigés rédigés pour toi. Réflexe du chapitre : avant de développer, fabriquer des zéros par opérations élémentaires.*

**§ 1 — Déterminant en dimension 2 et 3**

### Exercice 1 ★
*Exo7, chapitre 13, mini-exercices du § 1, n° 1 à 3.*

1. Pour $A = \begin{pmatrix} 1 & 2 \\ 5 & 3 \end{pmatrix}$ et $B = \begin{pmatrix} -7 & 8 \\ -9 & 5 \end{pmatrix}$, calculer les déterminants de $A$, $B$, $AB$, $A + B$, $A^{-1}$, $\lambda A$ et ${}^tA$.
2. Mêmes questions pour $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ et $B = \begin{pmatrix} a' & 0 \\ c' & d' \end{pmatrix}$.
3. Mêmes questions pour
   $$A = \begin{pmatrix} 2 & 0 & 1 \\ 2 & -1 & 2 \\ 3 & 1 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 2 & 2 \\ 0 & 0 & 3 \end{pmatrix}.$$

> [!success]- Corrigé
> 1. $\det A = 3 - 10 = -7$ et $\det B = -35 + 72 = 37$.
>    - $\det(AB) = \det A \times \det B = -259$, sans calculer $AB$.
>    - $A + B = \begin{pmatrix} -6 & 10 \\ -4 & 8 \end{pmatrix}$, donc $\det(A + B) = -48 + 40 = -8$, alors que $\det A + \det B = 30$.
>    - $\det(A^{-1}) = -\frac17$, $\det(\lambda A) = \lambda^2 \det A = -7\lambda^2$, $\det({}^tA) = -7$.
> 2. $\det A = ad - bc$ et $\det B = a'd'$ ($B$ est triangulaire).
>    - $\det(AB) = (ad - bc)a'd'$ et $\det(A + B) = (a + a')(d + d') - b(c + c')$.
>    - Si $ad - bc \neq 0$, $\det(A^{-1}) = \frac{1}{ad - bc}$. Enfin $\det(\lambda A) = \lambda^2(ad - bc)$ et $\det({}^tA) = ad - bc$.
> 3. Par Sarrus, $\det A = \big(2 \cdot (-1) \cdot 0 + 0 \cdot 2 \cdot 3 + 1 \cdot 2 \cdot 1\big) - \big(1 \cdot (-1) \cdot 3 + 2 \cdot 2 \cdot 1 + 0 \cdot 2 \cdot 0\big) = 2 - 1 = 1$, et $\det B = 1 \cdot 2 \cdot 3 = 6$ ($B$ est triangulaire).
>    - $\det(AB) = 6$, $\det(A^{-1}) = 1$, $\det(\lambda A) = \lambda^3$ et $\det({}^tA) = 1$.
>    - $A + B = \begin{pmatrix} 3 & 2 & 4 \\ 2 & 1 & 4 \\ 3 & 1 & 3 \end{pmatrix}$ et, en développant suivant la première ligne, $\det(A + B) = 3(3 - 4) - 2(6 - 12) + 4(2 - 3) = 5$.

> [!warning]- À surveiller
> - $\det(AB) = \det A \det B$, mais **$\det(A + B) \neq \det A + \det B$** en général : le déterminant n'est pas linéaire.
> - $\det(\lambda A) = \lambda^n \det A$ en taille $n$, et pas $\lambda \det A$ : chaque colonne est multipliée par $\lambda$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, chapitre 13, mini-exercices du § 1, n° 4 et 5.*

1. Calculer l'aire du parallélogramme construit sur les vecteurs $(7, 3)$ et $(1, 4)$.
2. Calculer le volume du parallélépipède construit sur les vecteurs $(2, 1, 1)$, $(1, 1, 4)$ et $(1, 3, 1)$.

> [!success]- Corrigé
> 1. Aire $= \left|\det\begin{pmatrix} 7 & 1 \\ 3 & 4 \end{pmatrix}\right| = |28 - 3| = 25$.
> 2. On place les vecteurs en colonnes et on développe suivant la première ligne :
>    $$\begin{vmatrix} 2 & 1 & 1 \\ 1 & 1 & 3 \\ 1 & 4 & 1 \end{vmatrix} = 2(1 - 12) - 1(1 - 3) + 1(4 - 1) = -22 + 2 + 3 = -17.$$
>    Le volume est la valeur absolue : $17$.

> [!warning]- À surveiller
> - Le déterminant est une aire (un volume) **orientée** : il peut être négatif. L'aire, elle, est sa valeur absolue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Définition du déterminant**

### Exercice 3 ★
*Exo7, chapitre 13, mini-exercices du § 2, n° 1 à 3.*

1. En utilisant la linéarité du déterminant, calculer $\det(-I_n)$.
2. Pour $A \in \mathcal{M}_n(\mathbb{K})$, calculer $\det(\lambda A)$ en fonction de $\det A$.
3. Montrer que le déterminant ne change pas par l'opération $C_i \leftarrow C_i + \sum_{j \neq i} \lambda_jC_j$ (on ajoute à une colonne une combinaison linéaire des autres colonnes).

> [!tip]- Indication
> 3. Commence par montrer qu'un déterminant ayant deux colonnes égales est nul : que se passe-t-il quand on échange ces deux colonnes ?

> [!success]- Corrigé
> 1. Les $n$ colonnes de $-I_n$ sont celles de $I_n$ multipliées par $-1$. Par linéarité par rapport à chaque colonne, $\det(-I_n) = (-1)^n \det I_n = (-1)^n$.
> 2. De même, chacune des $n$ colonnes de $\lambda A$ est multipliée par $\lambda$ : $\det(\lambda A) = \lambda^n \det A$.
> 3. Si deux colonnes sont égales, les échanger ne change pas la matrice mais change le signe du déterminant : $\det A = -\det A$, donc $\det A = 0$. Par linéarité par rapport à la colonne $i$,
>    $$\det(C_1, \ldots, C_i + \textstyle\sum_{j \neq i} \lambda_jC_j, \ldots, C_n) = \det A + \sum_{j \neq i} \lambda_j \det(C_1, \ldots, C_j, \ldots, C_n),$$
>    où, dans chaque terme de la somme, $C_j$ est placée en position $i$. Chacun de ces déterminants a deux colonnes égales (en positions $i$ et $j$) : il est nul. Il reste $\det A$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Propriétés du déterminant**

### Exercice 4 ★
*Exo7, chapitre 13, mini-exercices du § 3, n° 1.*

Soient $A = \begin{pmatrix} a & 1 & 3 \\ 0 & b & 2 \\ 0 & 0 & c \end{pmatrix}$ et $B = \begin{pmatrix} 1 & 0 & 2 \\ 0 & d & 0 \\ -2 & 0 & 1 \end{pmatrix}$. Calculer, lorsque c'est possible, les déterminants des matrices $A$, $B$, $A^{-1}$, $B^{-1}$, ${}^tA$, ${}^tB$, $AB$ et $BA$.

> [!success]- Corrigé
> - $A$ est triangulaire : $\det A = abc$.
> - Pour $B$, l'opération $L_3 \leftarrow L_3 + 2L_1$ donne la ligne $(0, 0, 5)$ et une matrice triangulaire : $\det B = 1 \times d \times 5 = 5d$.
> - $A^{-1}$ existe si et seulement si $abc \neq 0$, et alors $\det(A^{-1}) = \frac{1}{abc}$. De même, si $d \neq 0$, $\det(B^{-1}) = \frac{1}{5d}$.
> - $\det({}^tA) = abc$, $\det({}^tB) = 5d$, et $\det(AB) = \det(BA) = 5abcd$ (même si $AB \neq BA$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exo7, chapitre 13, mini-exercices du § 3, n° 2.*

Calculer le déterminant de chacune des matrices suivantes en se ramenant, par des opérations élémentaires, à une matrice triangulaire ($j = e^{2i\pi/3}$) :
$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}, \qquad \begin{pmatrix} 1 & 0 & 6 \\ 3 & 4 & 15 \\ 5 & 6 & 21 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 1 & 1 \\ 1 & j & j^2 \\ 1 & j^2 & j \end{pmatrix}, \qquad \begin{pmatrix} 1 & 2 & 4 & 8 \\ 1 & 3 & 9 & 27 \\ 1 & 4 & 16 & 64 \\ 1 & 5 & 25 & 125 \end{pmatrix}.$$

> [!tip]- Indication
> Pour la matrice avec $j$ : $j^2 - 1 = (j - 1)(j + 1)$, puis utilise $1 + j + j^2 = 0$ pour simplifier.

> [!success]- Corrigé
> - **Taille 2.** Si $a \neq 0$, $L_2 \leftarrow L_2 - \frac{c}{a}L_1$ donne $\begin{pmatrix} a & b \\ 0 & d - \frac{bc}{a} \end{pmatrix}$, de déterminant $a\big(d - \frac{bc}{a}\big) = ad - bc$. Si $a = 0$, on échange les lignes (le signe change) : $-\det\begin{pmatrix} c & d \\ 0 & b \end{pmatrix} = -bc = ad - bc$.
> - **Deuxième matrice.** $L_2 \leftarrow L_2 - 3L_1$ et $L_3 \leftarrow L_3 - 5L_1$ donnent les lignes $(0, 4, -3)$ et $(0, 6, -9)$, puis $L_3 \leftarrow L_3 - \frac32L_2$ donne $\big(0, 0, -\frac92\big)$. Le déterminant vaut $1 \times 4 \times \big(-\frac92\big) = -18$.
> - **Matrice avec $j$.** $L_2 \leftarrow L_2 - L_1$ et $L_3 \leftarrow L_3 - L_1$ donnent $(0, j - 1, j^2 - 1)$ et $(0, j^2 - 1, j - 1)$. Comme $j^2 - 1 = (j + 1)(j - 1)$, l'opération $L_3 \leftarrow L_3 - (j + 1)L_2$ donne le dernier coefficient
>    $$(j - 1) - (j + 1)^2(j - 1) = (j - 1)(-j^2 - 2j) = -j(j - 1)(j + 2).$$
>    Le déterminant vaut $(j - 1) \times \big(-j(j - 1)(j + 2)\big) = -j(j - 1)^2(j + 2)$. Avec $j^2 = -1 - j$ : $(j - 1)^2 = -3j$, d'où $\det = 3j^2(j + 2) = 3 + 6j^2 = 3(j^2 - j) = -3i\sqrt3$.
> - **Matrice $4 \times 4$.** $L_i \leftarrow L_i - L_1$ ($i = 2, 3, 4$) donne $(0, 1, 5, 19)$, $(0, 2, 12, 56)$, $(0, 3, 21, 117)$. Puis $L_3 \leftarrow L_3 - 2L_2$ et $L_4 \leftarrow L_4 - 3L_2$ donnent $(0, 0, 2, 18)$ et $(0, 0, 6, 60)$, et enfin $L_4 \leftarrow L_4 - 3L_3$ donne $(0, 0, 0, 6)$. Le déterminant vaut $1 \times 1 \times 2 \times 6 = 12$.

> [!warning]- À surveiller
> - Seules les opérations $L_i \leftarrow L_i + \lambda L_j$ ($j \neq i$) laissent le déterminant inchangé. Si tu remplaces $L_i$ par $\mu L_i + \lambda L_j$, le déterminant est multiplié par $\mu$.
> - Les deux dernières matrices sont des **matrices de Vandermonde** (exercice 7 de la partie 2) : $(3 - 2)(4 - 2)(5 - 2)(4 - 3)(5 - 3)(5 - 4) = 12$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Calculs de déterminants : cofacteurs et développement**

### Exercice 6 ★★
*Exo7, chapitre 13, mini-exercices du § 4, n° 1.*

Soient $A = \begin{pmatrix} 2 & 0 & -2 \\ 0 & 1 & -1 \\ 2 & 0 & 0 \end{pmatrix}$ et $B = \begin{pmatrix} t & 0 & t \\ 0 & t & 0 \\ -t & 0 & t \end{pmatrix}$. Calculer les matrices extraites, les mineurs d'ordre 2 et les cofacteurs de chacune des matrices $A$ et $B$. En déduire le déterminant de $A$ et de $B$, puis leur inverse lorsque c'est possible.

> [!tip]- Indication
> Le cofacteur $C_{ij}$ est le mineur $\det A_{ij}$ affecté du signe $(-1)^{i+j}$ (damier $+ - +$ / $- + -$ / $+ - +$). Puis $A^{-1} = \frac{1}{\det A}\,{}^t\operatorname{Com}(A)$.

> [!success]- Corrigé
> - **Matrice $A$.** Par exemple $A_{11} = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$, de mineur $0$ ; $A_{12} = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix}$, de mineur $2$, d'où $C_{12} = -2$. Les neuf cofacteurs forment la comatrice
>    $$\operatorname{Com}(A) = \begin{pmatrix} 0 & -2 & -2 \\ 0 & 4 & 0 \\ 2 & 2 & 2 \end{pmatrix}.$$
>    Développement suivant la première ligne : $\det A = 2 \times 0 + 0 \times (-2) + (-2) \times (-2) = 4$. Donc
>    $$A^{-1} = \frac14\,{}^t\operatorname{Com}(A) = \frac14\begin{pmatrix} 0 & 0 & 2 \\ -2 & 4 & 2 \\ -2 & 0 & 2 \end{pmatrix}.$$
> - **Matrice $B$.** Le même calcul donne
>    $$\operatorname{Com}(B) = t^2\begin{pmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ -1 & 0 & 1 \end{pmatrix}, \qquad \det B = t \times t^2 + 0 + t \times t^2 = 2t^3.$$
>    Si $t \neq 0$, $B^{-1} = \frac{1}{2t^3}\,{}^t\operatorname{Com}(B) = \frac{1}{2t}\begin{pmatrix} 1 & 0 & -1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{pmatrix}$ ; si $t = 0$, $B = 0$ n'est pas inversible.

> [!warning]- À surveiller
> - Ne pas oublier la **transposée** : $A^{-1} = \frac{1}{\det A}\,{}^t\operatorname{Com}(A)$. Vérifie toujours une case de $AA^{-1} = I_3$.
> - La comatrice coûte neuf déterminants $2 \times 2$ : pour inverser une matrice $3 \times 3$ concrète, le pivot de Gauss est souvent plus rapide. La comatrice sert surtout en théorie (voir l'exercice sur les matrices entières de la partie 2).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★
*Exo7, chapitre 13, mini-exercices du § 4, n° 2 et 3.*

1. Par développement suivant une ligne ou une colonne bien choisie, calculer
   $$\begin{vmatrix} 1 & 0 & 1 & 2 \\ 0 & 0 & 0 & 1 \\ 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & -1 \end{vmatrix}, \qquad \begin{vmatrix} t & 0 & 1 & 0 \\ 1 & t & 0 & 0 \\ 0 & 1 & t & 0 \\ 0 & 0 & 0 & t \end{vmatrix}.$$
2. En utilisant le développement suivant une ligne ou une colonne, recalculer le déterminant d'une matrice triangulaire.

> [!success]- Corrigé
> 1. Pour le premier, la quatrième ligne est l'opposée de la deuxième : les lignes sont liées, le déterminant est **nul**. Pour le second, on développe suivant la dernière colonne (un seul coefficient non nul, $t$ en position $(4, 4)$), puis Sarrus :
>    $$t\begin{vmatrix} t & 0 & 1 \\ 1 & t & 0 \\ 0 & 1 & t \end{vmatrix} = t\big((t^3 + 0 + 1) - (0 + 0 + 0)\big) = t(t^3 + 1).$$
> 2. Récurrence sur la taille $n$ pour $T$ triangulaire supérieure. Pour $n = 1$, c'est clair. Sinon, la première colonne de $T$ est $(t_{11}, 0, \ldots, 0)$ : en développant suivant elle, $\det T = t_{11}\det T'$, où $T'$ (on enlève la première ligne et la première colonne) est triangulaire supérieure de taille $n - 1$, de coefficients diagonaux $t_{22}, \ldots, t_{nn}$. Par hypothèse de récurrence, $\det T = t_{11}t_{22}\cdots t_{nn}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Applications des déterminants**

### Exercice 8 ★★
*Exo7, chapitre 13, mini-exercices du § 5, n° 1.*

Résoudre, en fonction du paramètre $t \in \mathbb{R}$, le système
$$\left\{\begin{aligned} ty + z &= 1 \\ 2x + ty &= 2 \\ -y + tz &= 3. \end{aligned}\right.$$

> [!tip]- Indication
> Calcule le déterminant du système : s'il ne s'annule jamais, la règle de Cramer s'applique pour tout $t$.

> [!success]- Corrigé
> - La matrice du système est $A = \begin{pmatrix} 0 & t & 1 \\ 2 & t & 0 \\ 0 & -1 & t \end{pmatrix}$. En développant suivant la première colonne, $\det A = -2\begin{vmatrix} t & 1 \\ -1 & t \end{vmatrix} = -2(t^2 + 1)$, qui ne s'annule jamais : le système a une **unique solution** pour tout $t$.
> - Par Cramer, en remplaçant successivement chaque colonne par le second membre $(1, 2, 3)$ :
>    $$\begin{vmatrix} 1 & t & 1 \\ 2 & t & 0 \\ 3 & -1 & t \end{vmatrix} = -(t + 1)(t + 2), \qquad \begin{vmatrix} 0 & 1 & 1 \\ 2 & 2 & 0 \\ 0 & 3 & t \end{vmatrix} = 6 - 2t, \qquad \begin{vmatrix} 0 & t & 1 \\ 2 & t & 2 \\ 0 & -1 & 3 \end{vmatrix} = -6t - 2.$$
> - Donc $x = \dfrac{(t + 1)(t + 2)}{2(t^2 + 1)}$, $y = \dfrac{t - 3}{t^2 + 1}$, $z = \dfrac{3t + 1}{t^2 + 1}$. Contrôle pour $t = 0$ : $(x, y, z) = (1, -3, 1)$, et en effet $z = 1$, $2x = 2$, $-y = 3$.

> [!warning]- À surveiller
> - Cramer ne s'applique que si $\det A \neq 0$. Quand le déterminant s'annule pour certaines valeurs du paramètre, il faut étudier ces cas à part (par pivot de Gauss).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, chapitre 13, mini-exercices du § 5, n° 2 et 3.*

1. Pour quelles valeurs de $a, b \in \mathbb{R}$ les vecteurs $(a, 1, b)$, $(2a, 1, b)$ et $(3a, 1, -2b)$ forment-ils une base de $\mathbb{R}^3$ ?
2. Calculer le rang de la matrice $\begin{pmatrix} 1 & 2 & b \\ 0 & a & 1 \\ 1 & 0 & 2 \\ 1 & 2 & 1 \end{pmatrix}$ selon les paramètres $a, b \in \mathbb{R}$.

> [!success]- Corrigé
> 1. On met les vecteurs en colonnes ; on factorise $a$ dans la première ligne et $b$ dans la troisième, puis $L_3 \leftarrow L_3 - L_2$ :
>    $$\begin{vmatrix} a & 2a & 3a \\ 1 & 1 & 1 \\ b & b & -2b \end{vmatrix} = ab\begin{vmatrix} 1 & 2 & 3 \\ 1 & 1 & 1 \\ 0 & 0 & -3 \end{vmatrix} = ab \times (-3) \times (1 - 2) = 3ab.$$
>    **Base si et seulement si $a \neq 0$ et $b \neq 0$.**
> 2. Le rang est au moins 2 : le mineur extrait des lignes 1 et 3 et des colonnes 1 et 2 vaut $\begin{vmatrix} 1 & 2 \\ 1 & 0 \end{vmatrix} = -2 \neq 0$. Il est au plus 3 (trois colonnes), et il vaut 3 si et seulement si l'un des quatre mineurs d'ordre 3 (on enlève une ligne) est non nul :
>    - sans la ligne 1 : $\begin{vmatrix} 0 & a & 1 \\ 1 & 0 & 2 \\ 1 & 2 & 1 \end{vmatrix} = a + 2$ ; sans la ligne 2 : $\begin{vmatrix} 1 & 2 & b \\ 1 & 0 & 2 \\ 1 & 2 & 1 \end{vmatrix} = 2b - 2$ ;
>    - sans la ligne 3 : $a(1 - b)$ ; sans la ligne 4 : $2a + 2 - ab$.
>    - Tous sont nuls si et seulement si $a = -2$ et $b = 1$ (les deux derniers s'annulent alors aussi). **Rang 2 si $(a, b) = (-2, 1)$, rang 3 sinon.**

> [!warning]- À surveiller
> - Pour le rang, il suffit de trouver **un** mineur non nul pour minorer, mais il faut que **tous** les mineurs d'une taille soient nuls pour majorer.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 6 — Complément du programme 2027 : déterminant d'un endomorphisme**

### Exercice 10 ★★
*Exercice classique : le programme demande le déterminant d'un endomorphisme, pas seulement d'une matrice.*

Soit $E$ un espace vectoriel de dimension finie $n$ et $f \in \mathcal{L}(E)$.
1. Soient $\mathcal{B}$ et $\mathcal{B}'$ deux bases de $E$. Montrer que $\det\operatorname{Mat}_{\mathcal{B}}(f) = \det\operatorname{Mat}_{\mathcal{B}'}(f)$. Ce nombre est le **déterminant de $f$**, noté $\det f$.
2. Montrer que $\det(g \circ f) = \det g \times \det f$, et que $f$ est bijective si et seulement si $\det f \neq 0$.
3. Calculer le déterminant de $f : P \mapsto P + P'$ sur $\mathbb{R}_2[X]$.
4. Calculer le déterminant de la transposition $T : M \mapsto {}^tM$ sur $\mathcal{M}_2(\mathbb{R})$, puis sur $\mathcal{M}_n(\mathbb{R})$.

> [!tip]- Indication
> 4. Dans la base $(E_{11}, E_{12}, E_{21}, E_{22})$, $T$ échange deux vecteurs et fixe les deux autres. Pour $n$ quelconque, penser aux matrices symétriques et antisymétriques.

> [!success]- Corrigé
> 1. Avec $P$ la matrice de passage, $A' = P^{-1}AP$, et $\det A' = \det(P)^{-1}\det A\det P = \det A$.
> 2. Dans une même base, la matrice de $g \circ f$ est le produit des matrices, d'où la formule. $f$ est bijective si et seulement si sa matrice est inversible, c'est-à-dire de déterminant non nul.
> 3. Dans la base $(1, X, X^2)$ : $f(1) = 1$, $f(X) = X + 1$, $f(X^2) = X^2 + 2X$, donc
> $$\operatorname{Mat}(f) = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{pmatrix}, \qquad \det f = 1.$$
>    En particulier $f$ est bijective : toute équation $P + P' = Q$ a une unique solution dans $\mathbb{R}_2[X]$.
> 4. $T$ fixe $E_{11}$ et $E_{22}$ et échange $E_{12}$ et $E_{21}$ : sa matrice est une matrice de permutation d'une transposition, $\det T = -1$. Pour $n$ quelconque, $\mathcal{M}_n = \mathcal{S}_n \oplus \mathcal{A}_n$ ; dans une base adaptée, $T$ est diagonale avec $\frac{n(n+1)}{2}$ coefficients $1$ (matrices symétriques) et $\frac{n(n-1)}{2}$ coefficients $-1$ (antisymétriques). Donc $\det T = (-1)^{n(n-1)/2}$.

> [!warning]- À surveiller
> - On peut calculer $\det f$ dans **n'importe quelle** base : choisir la plus commode (souvent une base de vecteurs propres, ou une base qui rend la matrice triangulaire).
> - Le déterminant d'un endomorphisme n'a de sens qu'en **dimension finie**, et pour $f : E \to E$ (même espace au départ et à l'arrivée).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Calculs de déterminants » (fic00161) en entier, puis deux exercices classiques rédigés pour toi. Les corrigés d'Exo7 sont parfois refaits par un autre chemin, plus court.*

### Exercice 11 ★
*Exo7, fiche « Calculs de déterminants », exercice 1 (matrices de taille 2 et 3).*

Calculer les déterminants des matrices suivantes :
$$\begin{pmatrix} 7 & 11 \\ -8 & 4 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 0 & 6 \\ 3 & 4 & 15 \\ 5 & 6 & 21 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 0 & 2 \\ 3 & 4 & 5 \\ 5 & 6 & 7 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 0 & -1 \\ 2 & 3 & 5 \\ 4 & 1 & 3 \end{pmatrix}.$$

> [!success]- Corrigé
> - $7 \times 4 - 11 \times (-8) = 28 + 88 = 116$.
> - Par Sarrus : $(1 \cdot 4 \cdot 21 + 0 \cdot 15 \cdot 5 + 6 \cdot 3 \cdot 6) - (6 \cdot 4 \cdot 5 + 1 \cdot 15 \cdot 6 + 0 \cdot 3 \cdot 21) = 192 - 210 = -18$.
> - $L_2 \leftarrow L_2 - 3L_1$ et $L_3 \leftarrow L_3 - 5L_1$ donnent $(0, 4, -1)$ et $(0, 6, -3)$. Puis on développe suivant la première colonne : $1 \times \big(4 \times (-3) - (-1) \times 6\big) = -6$.
> - Développement suivant la première ligne : $1 \times (9 - 5) - 0 + (-1) \times (2 - 12) = 4 + 10 = 14$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Calculs de déterminants », exercice 1 (matrices de taille 4).*

Calculer les déterminants des matrices suivantes :
$$\begin{pmatrix} 0 & 1 & 2 & 3 \\ 1 & 2 & 3 & 0 \\ 2 & 3 & 0 & 1 \\ 3 & 0 & 1 & 2 \end{pmatrix}, \qquad \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 2 & 1 & 2 \\ 1 & 3 & 1 & 3 \\ 2 & 1 & 0 & 6 \\ 1 & 1 & 1 & 7 \end{pmatrix}.$$

> [!tip]- Indication
> Pour la première, toutes les lignes ont la même somme : ajoute toutes les colonnes à la première.

> [!success]- Corrigé
> - **Première.** $C_1 \leftarrow C_1 + C_2 + C_3 + C_4$ donne la colonne $(6, 6, 6, 6)$ ; on factorise $6$, puis $L_i \leftarrow L_i - L_1$ ($i = 2, 3, 4$) et on développe suivant la première colonne :
>    $$6\begin{vmatrix} 1 & 1 & 2 & 3 \\ 1 & 2 & 3 & 0 \\ 1 & 3 & 0 & 1 \\ 1 & 0 & 1 & 2 \end{vmatrix} = 6\begin{vmatrix} 1 & 1 & -3 \\ 2 & -2 & -2 \\ -1 & -1 & -1 \end{vmatrix} = 6\big(1 \times 0 - 1 \times (-4) + (-3) \times (-4)\big) = 6 \times 16 = 96.$$
> - **Deuxième.** $L_3 \leftarrow L_3 - L_2$ et $L_4 \leftarrow L_4 - L_2$ donnent $(0, 1, 0, 0)$ et $(0, 1, 1, -1)$. La première colonne n'a plus qu'un coefficient non nul, $1$ en position $(2, 1)$, de signe $(-1)^{2+1} = -1$ :
>    $$-\begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 0 \\ 1 & 1 & -1 \end{vmatrix} = -(-1)\begin{vmatrix} 1 & 1 \\ 1 & 0 \end{vmatrix} = -1$$
>    (développement suivant la dernière colonne).
> - **Troisième.** $L_2 \leftarrow L_2 - L_1$, $L_3 \leftarrow L_3 - 2L_1$, $L_4 \leftarrow L_4 - L_1$, puis développement suivant la première colonne, puis suivant la deuxième colonne :
>    $$\begin{vmatrix} 1 & 0 & 1 \\ -3 & -2 & 2 \\ -1 & 0 & 5 \end{vmatrix} = -2\begin{vmatrix} 1 & 1 \\ -1 & 5 \end{vmatrix} = -2 \times 6 = -12.$$

> [!warning]- À surveiller
> - Le signe du cofacteur dépend de la **position** du coefficient : $(-1)^{i+j}$. C'est l'erreur la plus fréquente.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★
*Exo7, fiche « Calculs de déterminants », exercice 2.*

1. Calculer l'aire du parallélogramme construit sur les vecteurs $\vec u = (2, 3)$ et $\vec v = (1, 4)$.
2. Calculer le volume du parallélépipède construit sur les vecteurs $\vec u = (1, 2, 0)$, $\vec v = (0, 1, 3)$ et $\vec w = (1, 1, 1)$.
3. Montrer que le volume d'un parallélépipède dont les sommets sont des points de $\mathbb{R}^3$ à coordonnées entières est un nombre entier.

> [!success]- Corrigé
> 1. Aire $= |2 \times 4 - 1 \times 3| = 5$.
> 2. Vecteurs en colonnes, développement suivant la première ligne : $\begin{vmatrix} 1 & 0 & 1 \\ 2 & 1 & 1 \\ 0 & 3 & 1 \end{vmatrix} = 1 \times (1 - 3) - 0 + 1 \times (6 - 0) = 4$. Le volume vaut $4$.
> 3. Si $O'$ est un sommet et $A, B, C$ les trois sommets voisins, le parallélépipède est construit sur $\overrightarrow{O'A}$, $\overrightarrow{O'B}$, $\overrightarrow{O'C}$, dont les coordonnées sont des différences d'entiers, donc des entiers. Le déterminant d'une matrice à coefficients entiers est un entier (c'est une somme de produits de coefficients), et le volume est sa valeur absolue.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, fiche « Calculs de déterminants », exercice 3, n° 1 à 4.*

Calculer les déterminants des matrices suivantes :
$$\begin{pmatrix} a & b & c \\ c & a & b \\ b & c & a \end{pmatrix}, \qquad \begin{pmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 \\ 2 & 3 & 1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} -1 & 1 & 1 & 1 \\ 1 & -1 & 1 & 1 \\ 1 & 1 & -1 & 1 \\ 1 & 1 & 1 & -1 \end{pmatrix}, \qquad \begin{pmatrix} 10 & 0 & -5 & 15 \\ -2 & 7 & 3 & 0 \\ 8 & 14 & 0 & 2 \\ 0 & -21 & 1 & -1 \end{pmatrix}.$$

> [!tip]- Indication
> 1. Sarrus. 2. Développer suivant la deuxième ligne. 3. Faire apparaître des zéros dans la première colonne. 4. Utiliser la linéarité par rapport à chaque ligne et à chaque colonne pour sortir des facteurs communs.

> [!success]- Corrigé
> 1. Par Sarrus : $(a^3 + b^3 + c^3) - (abc + abc + abc) = a^3 + b^3 + c^3 - 3abc$.
> 2. La deuxième ligne n'a qu'un coefficient non nul, $1$ en position $(2, 2)$, de signe $+$. On développe, puis on développe suivant la première ligne :
>    $$\begin{vmatrix} 1 & 0 & 1 \\ 1 & 1 & 1 \\ 2 & 1 & 1 \end{vmatrix} = 1 \times (1 - 1) - 0 + 1 \times (1 - 2) = -1.$$
> 3. $L_i \leftarrow L_i + L_1$ ($i = 2, 3, 4$) donne $(0, 0, 2, 2)$, $(0, 2, 0, 2)$, $(0, 2, 2, 0)$. On développe suivant la première colonne et on sort un facteur $2$ de chaque ligne :
>    $$-1 \times 2^3\begin{vmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{vmatrix} = -8 \times 2 = -16.$$
> 4. On sort $5$ de la première ligne, puis $2$ de la première colonne et $7$ de la deuxième colonne :
>    $$5 \times 2 \times 7\begin{vmatrix} 1 & 0 & -1 & 3 \\ -1 & 1 & 3 & 0 \\ 4 & 2 & 0 & 2 \\ 0 & -3 & 1 & -1 \end{vmatrix}.$$
>    $L_2 \leftarrow L_2 + L_1$ et $L_3 \leftarrow L_3 - 4L_1$ donnent $(0, 1, 2, 3)$ et $(0, 2, 4, -10)$ ; on développe suivant la première colonne, puis $L_2 \leftarrow L_2 - 2L_1$ :
>    $$\begin{vmatrix} 1 & 2 & 3 \\ 2 & 4 & -10 \\ -3 & 1 & -1 \end{vmatrix} = \begin{vmatrix} 1 & 2 & 3 \\ 0 & 0 & -16 \\ -3 & 1 & -1 \end{vmatrix} = -16 \times (-1)^{2+3}\begin{vmatrix} 1 & 2 \\ -3 & 1 \end{vmatrix} = 16 \times 7 = 112.$$
>    Le déterminant vaut $70 \times 112 = 7840$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★★
*Exo7, fiche « Calculs de déterminants », exercice 3, n° 5 à 7.*

Calculer les déterminants suivants :
$$\Delta_5 = \begin{vmatrix} a & a & b & 0 \\ a & a & 0 & b \\ c & 0 & a & a \\ 0 & c & a & a \end{vmatrix}, \qquad \Delta_6 = \begin{vmatrix} 1 & 0 & 3 & 0 & 0 \\ 0 & 1 & 0 & 3 & 0 \\ a & 0 & a & 0 & 3 \\ b & a & 0 & a & 0 \\ 0 & b & 0 & 0 & a \end{vmatrix}, \qquad \Delta_7 = \begin{vmatrix} 1 & 0 & 0 & 1 & 0 \\ 0 & -4 & 3 & 0 & 0 \\ -3 & 0 & 0 & -3 & -2 \\ 0 & 1 & 7 & 0 & 0 \\ 4 & 0 & 0 & 7 & 1 \end{vmatrix}.$$

> [!tip]- Indication
> Faire apparaître des zéros, puis développer suivant une ligne ou une colonne qui n'a plus qu'un coefficient non nul. Pour $\Delta_5$, commence par $L_2 \leftarrow L_2 - L_1$ et $L_4 \leftarrow L_4 - L_3$.

> [!success]- Corrigé
> - **$\Delta_5$.** $L_2 \leftarrow L_2 - L_1$ et $L_4 \leftarrow L_4 - L_3$ donnent $(0, 0, -b, b)$ et $(-c, c, 0, 0)$. Puis $C_2 \leftarrow C_2 + C_1$ et $C_3 \leftarrow C_3 + C_4$ donnent
>    $$\Delta_5 = \begin{vmatrix} a & 2a & b & 0 \\ 0 & 0 & 0 & b \\ c & c & 2a & a \\ -c & 0 & 0 & 0 \end{vmatrix} = (-c)(-1)^{4+1}\begin{vmatrix} 2a & b & 0 \\ 0 & 0 & b \\ c & 2a & a \end{vmatrix} = c \times b(-1)^{2+3}\begin{vmatrix} 2a & b \\ c & 2a \end{vmatrix}.$$
>    Donc $\Delta_5 = -bc(4a^2 - bc) = bc(bc - 4a^2)$.
> - **$\Delta_6$.** $L_3 \leftarrow L_3 - aL_1$ et $L_4 \leftarrow L_4 - bL_1$ vident la première colonne ; on développe suivant elle :
>    $$\Delta_6 = \begin{vmatrix} 1 & 0 & 3 & 0 \\ 0 & -2a & 0 & 3 \\ a & -3b & a & 0 \\ b & 0 & 0 & a \end{vmatrix}.$$
>    On recommence : $L_3 \leftarrow L_3 - aL_1$ et $L_4 \leftarrow L_4 - bL_1$, puis développement suivant la première colonne et Sarrus :
>    $$\Delta_6 = \begin{vmatrix} -2a & 0 & 3 \\ -3b & -2a & 0 \\ 0 & -3b & a \end{vmatrix} = \big(4a^3 + 0 + 27b^2\big) - (0 + 0 + 0) = 4a^3 + 27b^2.$$
> - **$\Delta_7$.** $L_3 \leftarrow L_3 + 3L_1$ et $L_5 \leftarrow L_5 - 4L_1$ donnent $(0, 0, 0, 0, -2)$ et $(0, 0, 0, 3, 1)$. On développe suivant la première colonne, puis suivant la troisième colonne (seul coefficient non nul : $3$ en position $(4, 3)$), puis suivant la dernière colonne :
>    $$\Delta_7 = \begin{vmatrix} -4 & 3 & 0 & 0 \\ 0 & 0 & 0 & -2 \\ 1 & 7 & 0 & 0 \\ 0 & 0 & 3 & 1 \end{vmatrix} = -3\begin{vmatrix} -4 & 3 & 0 \\ 0 & 0 & -2 \\ 1 & 7 & 0 \end{vmatrix} = -3 \times 2\begin{vmatrix} -4 & 3 \\ 1 & 7 \end{vmatrix} = -6 \times (-31) = 186.$$

> [!warning]- À surveiller
> - Dans $\Delta_6$, la matrice $3 \times 3$ finale donne $(-2a)(-2a)a = 4a^3$ et $3 \cdot (-3b)(-3b) = 27b^2$ par Sarrus.
> - Dans $\Delta_7$, les lignes 2 et 4 ne touchent que les colonnes 2 et 3 : la matrice est « triangulaire par blocs » après permutation, d'où le facteur $\begin{vmatrix} -4 & 3 \\ 1 & 7 \end{vmatrix}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Calculs de déterminants », exercice 4.*

Calculer les déterminants $n \times n$ suivants ($n \geqslant 2$) :
- $\Delta_1$, dont le coefficient $(i, j)$ vaut $a_{j-i+1}$ si $j \geqslant i$ et $a_1$ si $j < i$ ;
- $\Delta_2$, qui a des $1$ sur la diagonale, juste sous la diagonale et en position $(1, n)$, et des $0$ ailleurs ;
- $\Delta_3$, qui a des $a + b$ sur la diagonale et des $a$ ailleurs.

$$\Delta_1 = \begin{vmatrix} a_1 & a_2 & \cdots & a_n \\ a_1 & a_1 & \ddots & \vdots \\ \vdots & \ddots & \ddots & a_2 \\ a_1 & \cdots & a_1 & a_1 \end{vmatrix}, \qquad \Delta_2 = \begin{vmatrix} 1 & & & 1 \\ 1 & 1 & & \\ & \ddots & \ddots & \\ & & 1 & 1 \end{vmatrix}, \qquad \Delta_3 = \begin{vmatrix} a + b & a & \cdots & a \\ a & a + b & \ddots & \vdots \\ \vdots & \ddots & \ddots & a \\ a & \cdots & a & a + b \end{vmatrix}.$$

> [!tip]- Indication
> $\Delta_1$ : $L_i \leftarrow L_i - L_{i+1}$ pour $i = 1, \ldots, n - 1$. $\Delta_2$ : développer suivant la première ligne. $\Delta_3$ : ajouter toutes les colonnes à la première.

> [!success]- Corrigé
> - **$\Delta_1$.** On fait $L_i \leftarrow L_i - L_{i+1}$ pour $i = 1, 2, \ldots, n - 1$, dans cet ordre (chaque opération utilise une ligne $L_{i+1}$ encore intacte). La nouvelle ligne $i$ a des zéros dans les colonnes $1$ à $i$ et le coefficient $a_2 - a_1$ en colonne $i + 1$ ; la dernière ligne reste $(a_1, \ldots, a_1)$. En développant suivant la première colonne (seul $a_1$ en position $(n, 1)$), il reste une matrice triangulaire supérieure de diagonale $a_2 - a_1$ :
>    $$\Delta_1 = (-1)^{n+1}a_1(a_2 - a_1)^{n-1} = a_1(a_1 - a_2)^{n-1}.$$
> - **$\Delta_2$.** On développe suivant la première ligne. Le $1$ en position $(1, 1)$ donne la matrice extraite triangulaire inférieure à diagonale de $1$ : contribution $1$. Le $1$ en position $(1, n)$ donne une matrice extraite (lignes $2$ à $n$, colonnes $1$ à $n - 1$) triangulaire supérieure à diagonale de $1$ : contribution $(-1)^{1+n}$. Donc $\Delta_2 = 1 + (-1)^{n+1} = 1 - (-1)^n$, soit $0$ si $n$ est pair et $2$ si $n$ est impair.
> - **$\Delta_3$.** $C_1 \leftarrow C_1 + C_2 + \cdots + C_n$ remplit la première colonne de $na + b$, qu'on factorise. Puis $L_i \leftarrow L_i - L_1$ ($i \geqslant 2$) donne une matrice triangulaire de diagonale $1, b, \ldots, b$ :
>    $$\Delta_3 = (na + b)b^{n-1}.$$

> [!warning]- À surveiller
> - Contrôle sur $n = 2$ : $\Delta_1 = a_1^2 - a_1a_2$, $\Delta_2 = 1 - 1 = 0$, $\Delta_3 = (a + b)^2 - a^2 = (2a + b)b$. Tester les petites tailles évite bien des erreurs de signe.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Calculs de déterminants », exercice 5.*

Soit $(a_0, \ldots, a_{n-1}) \in \mathbb{C}^n$ et $x \in \mathbb{C}$. Calculer le déterminant $\Delta_n$ de taille $n$ qui a des $x$ sur la diagonale (sauf le dernier coefficient diagonal, $x + a_{n-1}$), des $-1$ juste sous la diagonale, la dernière colonne $(a_0, a_1, \ldots, a_{n-2}, x + a_{n-1})$, et des $0$ ailleurs :
$$\Delta_n = \begin{vmatrix} x & 0 & \cdots & 0 & a_0 \\ -1 & x & \ddots & \vdots & a_1 \\ 0 & \ddots & \ddots & 0 & \vdots \\ \vdots & \ddots & -1 & x & a_{n-2} \\ 0 & \cdots & 0 & -1 & x + a_{n-1} \end{vmatrix}.$$

> [!tip]- Indication
> Remplace la première ligne par $L_1 + xL_2 + x^2L_3 + \cdots + x^{n-1}L_n$.

> [!success]- Corrigé
> - L'opération $L_1 \leftarrow L_1 + xL_2 + x^2L_3 + \cdots + x^{n-1}L_n$ ne change pas le déterminant (on ajoute à $L_1$ une combinaison des autres lignes).
> - Dans la colonne $j < n$, seules les lignes $j$ (coefficient $x$) et $j + 1$ (coefficient $-1$) sont non nulles : la nouvelle première ligne y vaut $x^{j-1} \cdot x + x^j \cdot (-1) = 0$.
> - Dans la dernière colonne, elle vaut $a_0 + xa_1 + \cdots + x^{n-2}a_{n-2} + x^{n-1}(x + a_{n-1}) = P(x)$, où $P = X^n + a_{n-1}X^{n-1} + \cdots + a_1X + a_0$.
> - On développe suivant cette ligne $(0, \ldots, 0, P(x))$. La matrice extraite (lignes $2$ à $n$, colonnes $1$ à $n - 1$) est triangulaire supérieure de diagonale $-1$ :
>    $$\Delta_n = (-1)^{1+n}P(x) \times (-1)^{n-1} = P(x) = x^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0.$$

> [!warning]- À surveiller
> - C'est la **matrice compagnon** de $P$ : son polynôme caractéristique est $\pm P$. Elle reviendra au chapitre sur la réduction.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★
*Exo7, fiche « Calculs de déterminants », exercice 6.*

Soit $a$ un réel et $n \geqslant 2$. On note $\Delta_n$ le déterminant de taille $n$ qui a des $a$ sur la diagonale, la dernière colonne $(n - 1, n - 2, \ldots, 1, a)$, la dernière ligne $(n - 1, n - 2, \ldots, 1, a)$, et des $0$ ailleurs :
$$\Delta_n = \begin{vmatrix} a & 0 & \cdots & 0 & n - 1 \\ 0 & a & \ddots & \vdots & \vdots \\ \vdots & \ddots & \ddots & 0 & 2 \\ 0 & \cdots & 0 & a & 1 \\ n - 1 & \cdots & 2 & 1 & a \end{vmatrix}.$$
1. Calculer $\Delta_n$ en fonction de $\Delta_{n-1}$ (pour $n \geqslant 3$).
2. Démontrer que pour tout $n \geqslant 2$, $\Delta_n = a^n - a^{n-2}\sum_{i=1}^{n-1} i^2$.

> [!tip]- Indication
> Développer suivant la première colonne : on obtient $a\Delta_{n-1}$ et un autre déterminant, facile à calculer en le développant suivant sa première ligne.

> [!success]- Corrigé
> 1. La première colonne a deux coefficients non nuls : $a$ en position $(1, 1)$ et $n - 1$ en position $(n, 1)$.
>    - En supprimant la ligne 1 et la colonne 1, on obtient le même type de déterminant, de taille $n - 1$ : contribution $a\Delta_{n-1}$.
>    - En supprimant la ligne $n$ et la colonne 1, on obtient une matrice $M$ dont la première ligne est $(0, \ldots, 0, n - 1)$ ; en la développant suivant cette ligne, il reste $\operatorname{diag}(a, \ldots, a)$ de taille $n - 2$, donc $\det M = (-1)^{1+(n-1)}(n - 1)a^{n-2} = (-1)^n(n - 1)a^{n-2}$.
>    - Avec le signe $(-1)^{n+1}$ du cofacteur : $\Delta_n = a\Delta_{n-1} + (n - 1)(-1)^{n+1}(-1)^n(n - 1)a^{n-2} = a\Delta_{n-1} - (n - 1)^2a^{n-2}$.
> 2. Récurrence. Pour $n = 2$ : $\Delta_2 = \begin{vmatrix} a & 1 \\ 1 & a \end{vmatrix} = a^2 - 1$, ce que donne la formule. Si la formule est vraie au rang $n - 1$, alors
>    $$\Delta_n = a\Big(a^{n-1} - a^{n-3}\sum_{i=1}^{n-2} i^2\Big) - (n - 1)^2a^{n-2} = a^n - a^{n-2}\sum_{i=1}^{n-1} i^2.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★
*Exo7, fiche « Calculs de déterminants », exercice 7 : déterminant de Vandermonde.*

Montrer que, pour $n \geqslant 2$ et $t_1, \ldots, t_n \in \mathbb{K}$,
$$V(t_1, \ldots, t_n) = \begin{vmatrix} 1 & t_1 & t_1^2 & \cdots & t_1^{n-1} \\ 1 & t_2 & t_2^2 & \cdots & t_2^{n-1} \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & t_n & t_n^2 & \cdots & t_n^{n-1} \end{vmatrix} = \prod_{1 \leqslant i < j \leqslant n} (t_j - t_i).$$

> [!tip]- Indication
> Fais les opérations $C_n \leftarrow C_n - t_nC_{n-1}$, puis $C_{n-1} \leftarrow C_{n-1} - t_nC_{n-2}$, …, jusqu'à $C_2 \leftarrow C_2 - t_nC_1$. Développe suivant la dernière ligne et reconnais le même déterminant au rang $n - 1$.

> [!success]- Corrigé
> - On fait les opérations $C_k \leftarrow C_k - t_nC_{k-1}$ pour $k = n, n - 1, \ldots, 2$, dans cet ordre (chacune utilise une colonne $C_{k-1}$ encore intacte). La ligne $i$ devient
>    $$\big(1, \ t_i - t_n, \ t_i(t_i - t_n), \ \ldots, \ t_i^{n-2}(t_i - t_n)\big),$$
>    et la dernière ligne devient $(1, 0, \ldots, 0)$.
> - On développe suivant la dernière ligne (coefficient $1$ en position $(n, 1)$, signe $(-1)^{n+1}$). Dans la matrice extraite, on sort le facteur $t_i - t_n$ de chaque ligne $i \leqslant n - 1$ : il reste $V(t_1, \ldots, t_{n-1})$. Donc
>    $$V(t_1, \ldots, t_n) = (-1)^{n+1}\prod_{i=1}^{n-1}(t_i - t_n) \times V(t_1, \ldots, t_{n-1}) = \prod_{i=1}^{n-1}(t_n - t_i) \times V(t_1, \ldots, t_{n-1}),$$
>    car $(-1)^{n+1} = (-1)^{n-1}$ compense le changement de signe des $n - 1$ facteurs.
> - Récurrence : $V(t_1, t_2) = t_2 - t_1$, et la relation précédente ajoute exactement les facteurs $t_n - t_i$ pour $i < n$. D'où la formule.

> [!warning]- À surveiller
> - Conséquence : $V \neq 0$ si et seulement si les $t_i$ sont deux à deux distincts. C'est l'outil de l'interpolation de Lagrange (TD 5) et de l'annale 2016 (partie 3).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★
*Exercice classique (rédigé pour toi).*

1. Une matrice $A \in \mathcal{M}_n(\mathbb{R})$ est **antisymétrique** si ${}^tA = -A$. Montrer que si $n$ est impair, $\det A = 0$. Est-ce encore vrai pour $n$ pair ?
2. Montrer qu'il n'existe pas de matrice $A \in \mathcal{M}_3(\mathbb{R})$ telle que $A^2 = -I_3$. Et dans $\mathcal{M}_2(\mathbb{R})$ ?

> [!success]- Corrigé
> 1. $\det A = \det({}^tA) = \det(-A) = (-1)^n\det A = -\det A$ si $n$ est impair, donc $\det A = 0$. Pour $n$ pair, c'est faux : $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ est antisymétrique de déterminant $1$.
> 2. Si $A^2 = -I_3$, alors $(\det A)^2 = \det(A^2) = \det(-I_3) = -1$, impossible pour un réel. En taille 2, $\det(-I_2) = 1$ et il n'y a pas d'obstruction : la rotation d'angle $\frac{\pi}{2}$, de matrice $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, vérifie $A^2 = -I_2$.

> [!warning]- À surveiller
> - Plus généralement, $A^2 = -I_n$ est impossible dans $\mathcal{M}_n(\mathbb{R})$ dès que $n$ est impair. Le déterminant est souvent un **obstacle** rapide à l'existence d'une matrice.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★
*Exercice classique (rédigé pour toi).*

Soit $A \in \mathcal{M}_n(\mathbb{Z})$ (coefficients entiers). Montrer que $A$ est inversible **et** que $A^{-1}$ est à coefficients entiers si et seulement si $\det A \in \{-1, 1\}$. Application : inverser $\begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix}$, et dire pourquoi l'inverse de $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ n'est pas à coefficients entiers.

> [!success]- Corrigé
> - Le déterminant d'une matrice à coefficients entiers est un entier (somme de produits de coefficients).
> - $\Rightarrow$ : si $A^{-1} \in \mathcal{M}_n(\mathbb{Z})$, alors $\det A \times \det(A^{-1}) = \det I_n = 1$ est un produit de deux entiers, donc $\det A = \pm 1$.
> - $\Leftarrow$ : si $\det A = \pm 1$, $A$ est inversible et $A^{-1} = \frac{1}{\det A}\,{}^t\operatorname{Com}(A) = \pm{}^t\operatorname{Com}(A)$. Les cofacteurs sont des déterminants de matrices extraites à coefficients entiers, donc des entiers.
> - Application : $\det\begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix} = 1$ et l'inverse est $\begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$. En revanche $\det\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix} = 2$, et l'inverse $\operatorname{diag}\big(\frac12, 1\big)$ n'est pas entier.

> [!warning]- À surveiller
> - C'est la formule de la comatrice qui fait marcher le sens $\Leftarrow$ : le pivot de Gauss, lui, introduit des fractions en cours de route.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Les questions des annales 2016 laissées de côté aux TD 7 et 12 parce qu'elles demandaient les déterminants, puis le début du problème 2 du même sujet.*

**CAPES 2016, épreuve 1, problème 1, partie D : déterminant de Vandermonde (questions I et III).** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], page 3. Au TD 12 (question D.II), on a montré que la matrice de Vandermonde $A$, de coefficients $a_{ij} = a_i^{\,j-1}$ ($n \geqslant 2$, $a_1, \ldots, a_n$ réels), est inversible si et seulement si les $a_k$ sont deux à deux distincts. Voici la « seconde méthode » du sujet.

### Exercice 22 ★★ (annale 2016, questions D.I et D.III)
1. *(D.I)* Calculer le déterminant de $A$ lorsque $n = 2$ et $n = 3$.
2. *(D.III)* On considère le polynôme $P(X) = (X - a_1)\cdots(X - a_{n-1})$.
   - (2.1) Montrer qu'il existe des réels $\lambda_0, \ldots, \lambda_{n-2}$ tels que $P(X) = X^{n-1} + \lambda_{n-2}X^{n-2} + \cdots + \lambda_1X + \lambda_0$.
   - (2.2) On note $C_1, \ldots, C_n$ les colonnes de $A$. Montrer que la colonne $C_n + \lambda_{n-2}C_{n-1} + \cdots + \lambda_0C_1$ vaut $\big(0, \ldots, 0, P(a_n)\big)$.
   - (2.3) En déduire que $\det A = P(a_n) \times V_{n-1}$, où $V_{n-1}$ est le déterminant de Vandermonde de $a_1, \ldots, a_{n-1}$ (taille $n - 1$).
   - (2.4) Montrer que $\det A = \prod_{1 \leqslant k < l \leqslant n} (a_l - a_k)$.
   - (2.5) Conclure.

> [!success]- Corrigé
> 1. Pour $n = 2$ : $\begin{vmatrix} 1 & a_1 \\ 1 & a_2 \end{vmatrix} = a_2 - a_1$. Pour $n = 3$ : $L_2 \leftarrow L_2 - L_1$ et $L_3 \leftarrow L_3 - L_1$, puis développement suivant la première colonne :
>    $$\begin{vmatrix} a_2 - a_1 & a_2^2 - a_1^2 \\ a_3 - a_1 & a_3^2 - a_1^2 \end{vmatrix} = (a_2 - a_1)(a_3 - a_1)\begin{vmatrix} 1 & a_2 + a_1 \\ 1 & a_3 + a_1 \end{vmatrix} = (a_2 - a_1)(a_3 - a_1)(a_3 - a_2).$$
> 2. 
>    1. $P$ est un produit de $n - 1$ polynômes unitaires de degré 1 : il est unitaire de degré $n - 1$, et ses autres coefficients sont des réels $\lambda_0, \ldots, \lambda_{n-2}$.
>    2. La ligne $i$ de cette colonne vaut $a_i^{\,n-1} + \lambda_{n-2}a_i^{\,n-2} + \cdots + \lambda_0 = P(a_i)$. Pour $i \leqslant n - 1$, $a_i$ est racine de $P$ : $P(a_i) = 0$. Il reste $P(a_n)$ en dernière ligne.
>    3. Remplacer $C_n$ par $C_n + \sum_{k < n} \lambda_{k-1}C_k$ ne change pas le déterminant. On développe alors suivant la dernière colonne, qui n'a que $P(a_n)$ en position $(n, n)$, de signe $+$ : la matrice extraite est la matrice de Vandermonde de $a_1, \ldots, a_{n-1}$.
>    4. Récurrence sur $n$, initialisée par le 1 : $P(a_n) = \prod_{k=1}^{n-1}(a_n - a_k)$, donc le 3 ajoute exactement les facteurs $(a_n - a_k)$ pour $k < n$ au produit du rang $n - 1$.
>    5. $\det A \neq 0$ $\iff$ tous les facteurs $a_l - a_k$ ($k < l$) sont non nuls : **$A$ est inversible si et seulement si les $a_k$ sont deux à deux distincts**, ce qui confirme la première méthode (TD 12).

> [!warning]- À surveiller
> - Même idée que l'exercice 7 de la partie 2, présentée autrement : une combinaison de colonnes qui fait apparaître un polynôme évalué en chaque $a_i$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2016, épreuve 1, problème 1, partie E : recherche de paraboles (questions I.3.b à II.2).** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], page 4. Rappel du TD 7 : on cherche les paraboles passant par trois points distincts $A_i = (a_i, b_i)$ ($i = 1, 2, 3$) du plan, dans un repère orthonormé où la droite $D$ a pour équation $x = 0$. Les paraboles d'axe parallèle à $D$ sont les courbes $y = \alpha x^2 + \beta x + \gamma$ avec $\alpha \neq 0$. Passer par les trois points équivaut au système
$$(S) : \quad \gamma + a_i\beta + a_i^2\alpha = b_i \quad (i = 1, 2, 3).$$
On a montré (questions I.2 et I.3.a) que si deux des $a_i$ sont égaux, $(S)$ n'a pas de solution, et que si les $a_i$ sont deux à deux distincts, $(S)$ a une unique solution $(\gamma, \beta, \alpha)$.

### Exercice 23 ★★★ (annale 2016, questions E.I.3.b à E.II.2)
1. *(I.3.b)* On suppose les $a_i$ deux à deux distincts. Exprimer $\alpha$ sous forme d'un quotient de déterminants.
2. *(I.3.c)* Montrer que les conditions suivantes sont équivalentes : (i) $\alpha = 0$ ; (ii) le déterminant ci-dessous est nul ; (iii) $A_1$, $A_2$, $A_3$ sont alignés.
   $$\begin{vmatrix} a_2 - a_1 & b_2 - b_1 \\ a_3 - a_1 & b_3 - b_1 \end{vmatrix}$$
3. *(I.4)* Montrer que le problème (trouver une parabole d'axe parallèle à $D$ passant par les trois points) admet une solution si et seulement si $A_1, A_2, A_3$ ne sont pas alignés et aucune des droites $(A_1A_2)$, $(A_2A_3)$, $(A_1A_3)$ n'est parallèle à $D$.
4. *(II.1)* On suppose $A_1$, $A_2$, $A_3$ alignés. Montrer qu'il n'existe aucune parabole passant par $A_1$, $A_2$ et $A_3$.
5. *(II.2)* On suppose $A_1$, $A_2$, $A_3$ non alignés. Montrer qu'il existe une infinité de paraboles passant par ces trois points, et préciser les directions de leurs axes.

> [!tip]- Indication
> 1. Règle de Cramer, avec les inconnues dans l'ordre $(\gamma, \beta, \alpha)$. 4 et 5. Toute parabole a un axe : choisis le repère en fonction de cet axe et applique la partie I.

> [!success]- Corrigé
> 1. Le déterminant du système est un Vandermonde, $\Delta = \begin{vmatrix} 1 & a_1 & a_1^2 \\ 1 & a_2 & a_2^2 \\ 1 & a_3 & a_3^2 \end{vmatrix} = (a_2 - a_1)(a_3 - a_1)(a_3 - a_2) \neq 0$. Par Cramer, $\alpha$ (troisième inconnue) s'obtient en remplaçant la troisième colonne par le second membre :
>    $$\alpha = \frac{1}{\Delta}\begin{vmatrix} 1 & a_1 & b_1 \\ 1 & a_2 & b_2 \\ 1 & a_3 & b_3 \end{vmatrix}.$$
> 2. (i) $\iff$ le numérateur est nul. Avec $L_2 \leftarrow L_2 - L_1$, $L_3 \leftarrow L_3 - L_1$ et un développement suivant la première colonne, ce numérateur vaut exactement le déterminant de (ii) : (i) $\iff$ (ii). Enfin (ii) signifie que les vecteurs $\overrightarrow{A_1A_2} = (a_2 - a_1, b_2 - b_1)$ et $\overrightarrow{A_1A_3}$ sont colinéaires, c'est-à-dire (iii).
> 3. Une solution du problème est une solution de $(S)$ avec $\alpha \neq 0$.
>    - Si deux $a_i$ sont égaux, $(S)$ n'a pas de solution ; or $a_i = a_j$ signifie que la droite $(A_iA_j)$ est verticale, c'est-à-dire parallèle à $D$.
>    - Sinon, $(S)$ a une unique solution, et elle convient si et seulement si $\alpha \neq 0$, c'est-à-dire (question 2) si et seulement si les points ne sont pas alignés.
>    - Le problème a donc une solution (d'ailleurs unique) si et seulement si aucune droite $(A_iA_j)$ n'est parallèle à $D$ et les points ne sont pas alignés.
> 4. Une parabole a un axe ; prenons $D$ parallèle à cet axe et un repère orthonormé où $D$ a pour équation $x = 0$. Dans ce repère, la parabole a une équation $y = \alpha x^2 + \beta x + \gamma$ avec $\alpha \neq 0$. Si elle passait par trois points alignés, cela contredirait la question 3. Aucune parabole ne passe donc par trois points alignés.
> 5. Soit $\vec d$ une direction qui n'est celle d'aucune des trois droites $(A_1A_2)$, $(A_2A_3)$, $(A_1A_3)$. Par la question 3 appliquée avec $D$ dirigée par $\vec d$, il existe une (unique) parabole d'axe de direction $\vec d$ passant par les trois points. Il y a une infinité de telles directions, d'où une infinité de paraboles. Inversement, par la question 3, l'axe ne peut avoir la direction d'aucune des trois droites. **Les axes possibles sont toutes les directions sauf celles des trois côtés du triangle $A_1A_2A_3$.**

> [!warning]- À surveiller
> - Au 1, l'ordre des inconnues compte : $\alpha$ est la **troisième** inconnue dans $(S)$, c'est donc la troisième colonne qu'on remplace.
> - Le déterminant de (ii) est le critère d'alignement à connaître par cœur : $\det(\overrightarrow{A_1A_2}, \overrightarrow{A_1A_3}) = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2016, épreuve 1, problème 2, partie A : calcul d'un déterminant et applications (questions I, II.1 à II.3).** Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], pages 4-5. Pour $n \geqslant 1$, $A_n$ est la matrice de taille $n$ qui a des $2$ sur la diagonale, des $-1$ juste au-dessus et juste au-dessous de la diagonale, et des $0$ ailleurs. On note $D_n = \det A_n$.

### Exercice 24 ★★★ (annale 2016, problème 2, questions A.I et A.II.1 à A.II.3)
1. *(I)* 
   - (1.1) Calculer $D_1$, $D_2$ et $D_3$.
   - (1.2) Montrer que pour tout $n \geqslant 3$, $D_n = 2D_{n-1} - D_{n-2}$.
   - (1.3) En déduire une expression de $D_n$.
   - (1.4) Montrer que pour tout $n \geqslant 1$, $A_n$ est inversible.
2. *(II)* Soient $B = (b_1, \ldots, b_n)$ et $U = (u_1, \ldots, u_n)$ deux colonnes de $\mathbb{R}^n$.
   - (2.1) Montrer que $U = A_n^{-1}B$ si et seulement si, pour tout $i \in [\![1, n]\!]$, $2u_i - u_{i-1} - u_{i+1} = b_i$, à condition de poser $u_0 = u_{n+1} = 0$. On suppose désormais $U = A_n^{-1}B$.
   - (2.2) On suppose que $b_i = 1$ pour tout $i$. Montrer que $u_i = \frac{i(n + 1 - i)}{2}$ pour tout $i \in [\![0, n + 1]\!]$. En déduire que $\max(u_1, \ldots, u_n) \leqslant \frac{(n + 1)^2}{8}$.
   - (2.3) On suppose que $b_i \geqslant 0$ pour tout $i$. Soit $j$ le plus grand indice tel que $u_j = \min(u_1, \ldots, u_n)$. En raisonnant par l'absurde, montrer que $j = 1$ ou $j = n$. En déduire que toutes les composantes de $U$ sont positives ou nulles.

> [!tip]- Indication
> 1.2. Développe suivant la première ligne ; le second déterminant obtenu se développe suivant sa première colonne.
> 2.3. Si $1 < j < n$, écris $b_j = (u_j - u_{j-1}) + (u_j - u_{j+1})$ et regarde le signe de chaque terme.

> [!success]- Corrigé
> 1. 
>    1. $D_1 = 2$, $D_2 = 4 - 1 = 3$, et en développant suivant la première ligne, $D_3 = 2 \times 3 - (-1) \times (-2) = 4$.
>    2. On développe suivant la première ligne $(2, -1, 0, \ldots, 0)$. Le $2$ donne $2D_{n-1}$. Le $-1$ en position $(1, 2)$ a pour cofacteur $-\det M$, où $M$ (sans la ligne 1 ni la colonne 2) a pour première colonne $(-1, 0, \ldots, 0)$ ; en développant $M$ suivant celle-ci, $\det M = -D_{n-2}$. Contribution : $(-1) \times \big(-(-D_{n-2})\big) = -D_{n-2}$. Donc $D_n = 2D_{n-1} - D_{n-2}$.
>    3. $D_n - D_{n-1} = D_{n-1} - D_{n-2} = \cdots = D_2 - D_1 = 1$ : la suite est arithmétique de raison 1, et $D_n = n + 1$.
>    4. $D_n = n + 1 \neq 0$ : $A_n$ est inversible.
> 2. 
>    1. $A_n$ étant inversible, $U = A_n^{-1}B \iff A_nU = B$. La ligne $i$ de $A_nU$ vaut $-u_{i-1} + 2u_i - u_{i+1}$, avec la convention $u_0 = u_{n+1} = 0$ pour les lignes $1$ et $n$ : d'où l'équivalence.
>    2. Posons $v_i = \frac{i(n + 1 - i)}{2}$ pour $0 \leqslant i \leqslant n + 1$. Alors $v_0 = v_{n+1} = 0$ et, comme $v_i = \frac{n + 1}{2}i - \frac{i^2}{2}$ et que $(i - 1)^2 + (i + 1)^2 - 2i^2 = 2$, on a $2v_i - v_{i-1} - v_{i+1} = \frac12 \times 2 = 1$. Par le 1, la colonne $(v_1, \ldots, v_n)$ est $A_n^{-1}B = U$. Enfin, $i(n + 1 - i) \leqslant \big(\frac{n + 1}{2}\big)^2$ (le produit de deux réels de somme $n + 1$ est maximal quand ils sont égaux), donc $u_i \leqslant \frac{(n + 1)^2}{8}$.
>    3. Supposons $1 < j < n$. Alors $b_j = 2u_j - u_{j-1} - u_{j+1} = (u_j - u_{j-1}) + (u_j - u_{j+1})$, avec $u_j - u_{j-1} \leqslant 0$ ($u_j$ est le minimum) et $u_j - u_{j+1} < 0$ ($j$ est le **plus grand** indice du minimum, donc $u_{j+1} > u_j$). D'où $b_j < 0$ : absurde. Donc $j = 1$ ou $j = n$.
>    - Si $j = 1$ : $b_1 = 2u_1 - u_2 \geqslant 0$ (car $u_0 = 0$), donc $u_1 \geqslant u_2 - u_1 \geqslant 0$, puisque $u_1 \leqslant u_2$.
>    - Si $j = n$ : de même $b_n = 2u_n - u_{n-1} \geqslant 0$ donne $u_n \geqslant u_{n-1} - u_n \geqslant 0$.
>    - Dans les deux cas, le minimum des $u_i$ est positif ou nul : toutes les composantes de $U$ sont $\geqslant 0$.

> [!warning]- À surveiller
> - Au 1.2, deux développements successifs : le signe $(-1)^{1+2}$ du cofacteur, puis le $-1$ en tête de la matrice extraite. Contrôle : la formule redonne bien $D_3 = 2 \times 3 - 2 = 4$.
> - Le 2.3 est un **principe du maximum** discret : si $b \geqslant 0$, alors $A_n^{-1}b \geqslant 0$. C'est l'analogue de « $-u'' \geqslant 0$ avec $u = 0$ au bord entraîne $u \geqslant 0$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)
