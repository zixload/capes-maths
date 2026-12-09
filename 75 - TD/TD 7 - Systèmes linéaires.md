---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 7"
---

# TD 7 — Systèmes linéaires

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 9, TD 10, TD 11, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/01 - Systèmes linéaires et pivot de Gauss|Systèmes linéaires et pivot de Gauss]] · livre Exo7 Algèbre, chapitre 7.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> - Un système linéaire a **soit aucune solution, soit une seule, soit une infinité**.
> - **Opérations élémentaires** (elles donnent un système équivalent) : $L_i \leftarrow \lambda L_i$ avec $\lambda \neq 0$ ; $L_i \leftarrow L_i + \lambda L_j$ avec $j \neq i$ ; $L_i \leftrightarrow L_j$.
> - **Échelonné** : le nombre de zéros en tête de ligne augmente strictement. **Réduit** : en plus, chaque pivot vaut $1$ et est le seul non nul de sa colonne.
> - **Pivot de Gauss** : (A) échelonner de haut en bas ; (B) remonter pour réduire. Une ligne $0 = c$ avec $c \neq 0$ : aucune solution. Une inconnue sans pivot : inconnue **libre** (paramètre).
> - Écrire l'ensemble des solutions avec **un seul paramètre par inconnue libre** : $\mathcal{S} = \{(3 - z,\ 1,\ z) \mid z \in \mathbb{R}\}$.
> - Discussion selon un paramètre : on ne divise par une expression qu'après avoir traité à part les valeurs qui l'annulent.
> - Toujours **vérifier** la solution dans toutes les équations.

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 7 d'Exo7 (les mêmes que dans Ardoise, avec leurs corrigés).*

**§ 1 — Systèmes à deux inconnues**

### Exercice 1 ★

*Exo7, chapitre 7, mini-exercices du § 1, n° 1 (premier système).*

Tracer les droites d'équations $x - 2y = -1$ et $-x + 3y = 3$, puis résoudre le système
$$\begin{cases} x - 2y = -1 \\ -x + 3y = 3 \end{cases}$$
de trois façons différentes : par substitution, par la méthode de Cramer, puis avec l'inverse d'une matrice.

> [!success]- Corrigé
> **Les droites.** $x - 2y = -1$ passe par $(-1, 0)$ et $(1, 1)$ ; $-x + 3y = 3$ passe par $(-3, 0)$ et $(0, 1)$. Leurs pentes ($\tfrac12$ et $\tfrac13$) sont différentes : elles se coupent en un seul point, donc le système a une unique solution.
>
> **Substitution.** La première équation donne $x = 2y - 1$. On remplace dans la seconde : $-(2y - 1) + 3y = 3$, soit $y + 1 = 3$, donc $y = 2$, puis $x = 2 \times 2 - 1 = 3$.
>
> **Cramer.** Le déterminant vaut $\begin{vmatrix} 1 & -2 \\ -1 & 3 \end{vmatrix} = 1 \times 3 - (-2)(-1) = 1 \neq 0$, donc il y a une unique solution :
> $$x = \frac{\begin{vmatrix} -1 & -2 \\ 3 & 3 \end{vmatrix}}{1} = -3 + 6 = 3, \qquad y = \frac{\begin{vmatrix} 1 & -1 \\ -1 & 3 \end{vmatrix}}{1} = 3 - 1 = 2.$$
>
> **Inverse de matrice.** $A = \begin{pmatrix} 1 & -2 \\ -1 & 3 \end{pmatrix}$, $\det A = 1$, donc $A^{-1} = \dfrac{1}{1}\begin{pmatrix} 3 & 2 \\ 1 & 1 \end{pmatrix}$ et
> $$X = A^{-1} Y = \begin{pmatrix} 3 & 2 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} -1 \\ 3 \end{pmatrix} = \begin{pmatrix} -3 + 6 \\ -1 + 3 \end{pmatrix} = \begin{pmatrix} 3 \\ 2 \end{pmatrix}.$$
>
> **Vérification** : $3 - 4 = -1$ et $-3 + 6 = 3$. L'ensemble des solutions est $\{(3, 2)\}$.

> [!warning]- À surveiller
> - Cramer : au numérateur de $x$, on remplace la **première** colonne par le second membre ; pour $y$, la **seconde**. Le dénominateur est toujours le déterminant.
> - Inverse d'une matrice $2 \times 2$ : on **échange** $a$ et $d$, on **change le signe** de $b$ et $c$, on divise par $ad - bc$.
> - Toujours vérifier la solution dans les deux équations, et conclure par l'ensemble des solutions.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★

*Exo7, chapitre 7, mini-exercices du § 1, n° 1 (second système).*

Tracer les droites d'équations $2x - y = 4$ et $3x + 3y = -5$, puis résoudre le système
$$\begin{cases} 2x - y = 4 \\ 3x + 3y = -5 \end{cases}$$
par substitution, par la méthode de Cramer, puis avec l'inverse d'une matrice.

> [!success]- Corrigé
> **Les droites.** $2x - y = 4$ (pente $2$) passe par $(2, 0)$ et $(0, -4)$ ; $3x + 3y = -5$ (pente $-1$) passe par $(0, -\tfrac53)$ et $(-\tfrac53, 0)$. Pentes différentes : un seul point d'intersection.
>
> **Substitution.** La première équation donne $y = 2x - 4$. Dans la seconde : $3x + 3(2x - 4) = -5$, soit $9x = 7$, donc $x = \dfrac79$, puis $y = \dfrac{14}{9} - 4 = -\dfrac{22}{9}$.
>
> **Cramer.** $\begin{vmatrix} 2 & -1 \\ 3 & 3 \end{vmatrix} = 6 + 3 = 9 \neq 0$, et
> $$x = \frac{\begin{vmatrix} 4 & -1 \\ -5 & 3 \end{vmatrix}}{9} = \frac{12 - 5}{9} = \frac79, \qquad y = \frac{\begin{vmatrix} 2 & 4 \\ 3 & -5 \end{vmatrix}}{9} = \frac{-10 - 12}{9} = -\frac{22}{9}.$$
>
> **Inverse de matrice.** $A^{-1} = \dfrac19\begin{pmatrix} 3 & 1 \\ -3 & 2 \end{pmatrix}$, donc
> $$X = A^{-1}\begin{pmatrix} 4 \\ -5 \end{pmatrix} = \frac19\begin{pmatrix} 12 - 5 \\ -12 - 10 \end{pmatrix} = \begin{pmatrix} 7/9 \\ -22/9 \end{pmatrix}.$$
>
> **Vérification** : $\tfrac{14}{9} + \tfrac{22}{9} = 4$ et $\tfrac{21}{9} - \tfrac{66}{9} = -5$. L'ensemble des solutions est $\left\{\left(\tfrac79, -\tfrac{22}{9}\right)\right\}$.

> [!warning]- À surveiller
> - Les signes dans les déterminants : $\begin{vmatrix} 2 & -1 \\ 3 & 3 \end{vmatrix} = 2 \times 3 - (-1) \times 3 = 9$, pas $3$.
> - Garder les fractions exactes, ne pas passer aux décimaux.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★

*Exo7, chapitre 7, mini-exercices du § 1, n° 2.*

Résoudre, suivant la valeur du paramètre $t \in \mathbb{R}$ :
$$\begin{cases} 2x - y = t^2 \\ 4x - 3y = t \end{cases}$$

> [!success]- Corrigé
> Le déterminant du système est
> $$\begin{vmatrix} 2 & -1 \\ 4 & -3 \end{vmatrix} = 2 \times (-3) - (-1) \times 4 = -6 + 4 = -2.$$
> Il ne dépend pas de $t$ et n'est jamais nul : pour **tout** $t$, le système a une unique solution. Par Cramer :
> $$x = \frac{\begin{vmatrix} t^2 & -1 \\ t & -3 \end{vmatrix}}{-2} = \frac{-3t^2 + t}{-2} = \frac{3t^2 - t}{2}, \qquad y = \frac{\begin{vmatrix} 2 & t^2 \\ 4 & t \end{vmatrix}}{-2} = \frac{2t - 4t^2}{-2} = 2t^2 - t.$$
>
> **Vérification** : $2 \cdot \frac{3t^2 - t}{2} - (2t^2 - t) = t^2$ et $4 \cdot \frac{3t^2 - t}{2} - 3(2t^2 - t) = t$.
>
> Pour tout $t \in \mathbb{R}$, l'ensemble des solutions est $\left\{\left(\frac{3t^2 - t}{2},\ 2t^2 - t\right)\right\}$.

> [!warning]- À surveiller
> - Le paramètre est dans le **second membre** seulement : le déterminant ne dépend pas de $t$, donc pas de discussion de cas.
> - Le déterminant est négatif : attention aux signes en divisant par $-2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★

*Exo7, chapitre 7, mini-exercices du § 1, n° 3 (premier système).*

Discuter et résoudre suivant la valeur du paramètre $t \in \mathbb{R}$ :
$$\begin{cases} (t - 1)x + y = 1 \\ 2x + t y = -1 \end{cases}$$

> [!success]- Corrigé
> Le déterminant vaut
> $$\begin{vmatrix} t - 1 & 1 \\ 2 & t \end{vmatrix} = t(t - 1) - 2 = t^2 - t - 2 = (t - 2)(t + 1).$$
>
> **Premier cas : $t \neq 2$ et $t \neq -1$.** Le déterminant est non nul, il y a une unique solution :
> $$x = \frac{\begin{vmatrix} 1 & 1 \\ -1 & t \end{vmatrix}}{(t-2)(t+1)} = \frac{t + 1}{(t-2)(t+1)} = \frac{1}{t - 2}, \qquad y = \frac{\begin{vmatrix} t - 1 & 1 \\ 2 & -1 \end{vmatrix}}{(t-2)(t+1)} = \frac{-t - 1}{(t-2)(t+1)} = -\frac{1}{t - 2}.$$
> L'ensemble des solutions est $\left\{\left(\frac{1}{t-2}, -\frac{1}{t-2}\right)\right\}$.
>
> **Deuxième cas : $t = 2$.** Le système devient $x + y = 1$ et $2x + 2y = -1$, c'est-à-dire $x + y = -\tfrac12$ : les deux équations sont incompatibles. L'ensemble des solutions est $\varnothing$.
>
> **Troisième cas : $t = -1$.** Le système devient $-2x + y = 1$ et $2x - y = -1$ : la seconde équation est la première multipliée par $-1$. Il reste une seule équation, $y = 1 + 2x$, et une infinité de solutions : $\{(x, 1 + 2x) \mid x \in \mathbb{R}\}$.

> [!warning]- À surveiller
> - Factoriser le déterminant pour trouver les valeurs **interdites** ($t = 2$ et $t = -1$), puis traiter chacune à part : en ces valeurs, Cramer ne s'applique plus.
> - On ne simplifie par $t + 1$ que parce qu'on est dans le cas $t \neq -1$.
> - Dans les cas particuliers, remplacer $t$ par sa valeur dans le système de départ et conclure : aucune solution ou une infinité (avec l'ensemble écrit).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★

*Exo7, chapitre 7, mini-exercices du § 1, n° 3 (second système).*

Discuter et résoudre suivant la valeur du paramètre $t \in \mathbb{R}$ :
$$\begin{cases} t x - y = 1 \\ x + (t - 2) y = -1 \end{cases}$$

> [!success]- Corrigé
> Le déterminant vaut
> $$\begin{vmatrix} t & -1 \\ 1 & t - 2 \end{vmatrix} = t(t - 2) - (-1) \times 1 = t^2 - 2t + 1 = (t - 1)^2.$$
>
> **Premier cas : $t \neq 1$.** Unique solution :
> $$x = \frac{\begin{vmatrix} 1 & -1 \\ -1 & t - 2 \end{vmatrix}}{(t-1)^2} = \frac{t - 3}{(t-1)^2}, \qquad y = \frac{\begin{vmatrix} t & 1 \\ 1 & -1 \end{vmatrix}}{(t-1)^2} = \frac{-t - 1}{(t-1)^2}.$$
> Vérification de la première équation : $\dfrac{t(t - 3) + (t + 1)}{(t-1)^2} = \dfrac{t^2 - 2t + 1}{(t-1)^2} = 1$.
>
> L'ensemble des solutions est $\left\{\left(\frac{t-3}{(t-1)^2}, -\frac{t+1}{(t-1)^2}\right)\right\}$.
>
> **Second cas : $t = 1$.** Le système devient $x - y = 1$ et $x - y = -1$ : incompatible. L'ensemble des solutions est $\varnothing$.

> [!warning]- À surveiller
> - Reconnaître l'identité remarquable $t^2 - 2t + 1 = (t - 1)^2$ : une seule valeur interdite.
> - Le signe dans le déterminant : $-(-1) \times 1 = +1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Généralités sur les systèmes**

### Exercice 6 ★★

*Exo7, chapitre 7, mini-exercices du § 2, n° 1.*

Écrire un système linéaire de 4 équations et 3 inconnues qui n'a aucune solution. Idem avec une infinité de solutions. Idem avec une solution unique. Justifier à chaque fois.

> [!success]- Corrigé
> Beaucoup de réponses sont possibles ; voici une méthode simple.
>
> **Aucune solution** : deux équations contradictoires suffisent.
> $$\begin{cases} x + y + z = 1 \\ x + y + z = 2 \\ x = 0 \\ y = 0 \end{cases}$$
> Les deux premières équations ne peuvent pas être vraies en même temps ($1 \neq 2$) : le système est incompatible.
>
> **Infinité de solutions** : quatre fois « la même » équation (ou des multiples).
> $$\begin{cases} x + y + z = 1 \\ 2x + 2y + 2z = 2 \\ 3x + 3y + 3z = 3 \\ -x - y - z = -1 \end{cases}$$
> Toutes les équations équivalent à $x + y + z = 1$ ; par exemple $(1, 0, 0)$ et $(0, 1, 0)$ sont solutions, et plus généralement tous les $(x, y, 1 - x - y)$ avec $x, y \in \mathbb{R}$.
>
> **Solution unique** : on impose chaque inconnue, puis on ajoute une équation compatible.
> $$\begin{cases} x = 1 \\ y = 2 \\ z = 3 \\ x + y + z = 6 \end{cases}$$
> Les trois premières équations forcent $(x, y, z) = (1, 2, 3)$, qui vérifie aussi la quatrième ($1 + 2 + 3 = 6$). L'ensemble des solutions est $\{(1, 2, 3)\}$.

> [!warning]- À surveiller
> - Justifier : pour « aucune », montrer la contradiction ; pour « infinité », exhiber au moins deux solutions différentes (le théorème 1 donne alors l'infinité) ou décrire l'ensemble ; pour « unique », montrer que les équations forcent les valeurs **et** que ces valeurs vérifient toutes les équations.
> - Dans le cas « unique », la 4e équation doit être compatible avec les autres, sinon on retombe sur « aucune solution ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★

*Exo7, chapitre 7, mini-exercices du § 2, n° 2.*

Soit $n \geqslant 2$. Résoudre le système à $n$ équations et $n$ inconnues $x_1, \dots, x_n$ dont les équations sont
$$(L_i) : x_i - x_{i+1} = 1 \quad \text{pour } i = 1, \dots, n - 1, \qquad\text{et}\qquad (L_n) : x_n = 1.$$

> [!success]- Corrigé
> On remonte depuis la dernière équation. $(L_n)$ donne $x_n = 1$. Puis $(L_{n-1})$ donne $x_{n-1} = x_n + 1 = 2$, $(L_{n-2})$ donne $x_{n-2} = 3$, etc. On conjecture
> $$x_i = n - i + 1 \quad \text{pour tout } i \in \{1, \dots, n\}.$$
>
> **Les valeurs sont forcées** (récurrence descendante). Pour $i = n$ : $x_n = 1 = n - n + 1$. Si $x_{i+1} = n - i$ pour un certain $i \leqslant n - 1$, alors $(L_i)$ donne $x_i = x_{i+1} + 1 = n - i + 1$. Donc toute solution vérifie $x_i = n - i + 1$ pour tout $i$.
>
> **Réciproquement, c'est bien une solution** : $x_n = 1$, et pour $i \leqslant n - 1$, $x_i - x_{i+1} = (n - i + 1) - (n - i) = 1$.
>
> Le système a une unique solution : $(x_1, \dots, x_n) = (n, n - 1, \dots, 2, 1)$.

> [!warning]- À surveiller
> - Calculer quelques valeurs pour deviner la formule est une bonne idée, mais il faut ensuite la **justifier** (récurrence, ici descendante).
> - Penser à la réciproque : vérifier que le $n$-uplet trouvé satisfait **toutes** les équations.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★

*Exo7, chapitre 7, mini-exercices du § 2, n° 3 (premier système).*

Résoudre le système
$$\begin{cases} x_1 + 2x_2 + 3x_3 + 4x_4 = 0 \\ \phantom{x_1 + {}} x_2 + 2x_3 + 3x_4 = 9 \\ \phantom{x_1 + x_2 + {}} x_3 + 2x_4 = 0 \end{cases}$$
et donner l'ensemble des solutions.

> [!success]- Corrigé
> Le système est déjà **échelonné** : on remonte depuis la dernière ligne. Il y a 4 inconnues et 3 pivots ($x_1$, $x_2$, $x_3$), donc une variable libre : $x_4$.
>
> - $L_3$ : $x_3 = -2x_4$.
> - $L_2$ : $x_2 = 9 - 2x_3 - 3x_4 = 9 + 4x_4 - 3x_4 = 9 + x_4$.
> - $L_1$ : $x_1 = -2x_2 - 3x_3 - 4x_4 = -18 - 2x_4 + 6x_4 - 4x_4 = -18$.
>
> $$\mathcal{S} = \{(-18,\ 9 + x_4,\ -2x_4,\ x_4) \mid x_4 \in \mathbb{R}\}.$$
> Une infinité de solutions, avec un paramètre. $x_1$ vaut toujours $-18$ : une coordonnée constante n'a rien d'anormal.
>
> **Vérification** avec $x_4 = 1$, soit $(-18, 10, -2, 1)$ : $-18 + 20 - 6 + 4 = 0$ ✓, $10 - 4 + 3 = 9$ ✓, $-2 + 2 = 0$ ✓.

> [!warning]- À surveiller
> - Erreur du 13/11 : signe en remplaçant. Ici $-3x_3 = -3 \times (-2x_4) = +6x_4$ : écrire le produit avant de simplifier.
> - Un seul paramètre ($x_4$), et **toutes** les coordonnées écrites avec lui, y compris $x_4$ lui-même en 4e position. Ne pas oublier « $\mid x_4 \in \mathbb{R}$ ».
> - Vérifier dans le système **de départ** avec une valeur du paramètre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★

*Exo7, chapitre 7, mini-exercices du § 2, n° 3 (deuxième système).*

Résoudre par la méthode du pivot de Gauss :
$$\begin{cases} x_1 + 2x_2 + 3x_3 = 1 \\ x_1 + x_2 + x_3 = 2 \\ x_1 - x_2 + x_3 = 3 \end{cases}$$

> [!success]- Corrigé
> Pivot $x_1$ dans $L_1$ ; on élimine $x_1$ dessous :
> $$\begin{cases} x_1 + 2x_2 + 3x_3 = 1 \\ \phantom{x_1} - x_2 - 2x_3 = 1 & L_2 \leftarrow L_2 - L_1 \\ \phantom{x_1} - 3x_2 - 2x_3 = 2 & L_3 \leftarrow L_3 - L_1 \end{cases}$$
> Pivot $-x_2$ dans $L_2$ ; on élimine $x_2$ dans $L_3$ :
> $$L_3 \leftarrow L_3 - 3L_2 : \quad 4x_3 = -1.$$
> Système échelonné, 3 pivots pour 3 inconnues : une solution unique. On remonte :
> - $x_3 = -\dfrac{1}{4}$ ;
> - $-x_2 = 1 + 2x_3 = 1 - \dfrac{1}{2} = \dfrac{1}{2}$, donc $x_2 = -\dfrac{1}{2}$ ;
> - $x_1 = 1 - 2x_2 - 3x_3 = 1 + 1 + \dfrac{3}{4} = \dfrac{11}{4}$.
>
> $$\mathcal{S} = \left\{\left(\tfrac{11}{4},\ -\tfrac{1}{2},\ -\tfrac{1}{4}\right)\right\}.$$
>
> **Vérification** : $\frac{11}{4} - 1 - \frac{3}{4} = 1$ ✓ ; $\frac{11}{4} - \frac{2}{4} - \frac{1}{4} = 2$ ✓ ; $\frac{11}{4} + \frac{2}{4} - \frac{1}{4} = 3$ ✓.

> [!warning]- À surveiller
> - $L_3 - 3L_2$ : $-2x_3 - 3 \times (-2x_3) = +4x_3$ et $2 - 3 \times 1 = -1$. Bien distribuer le $-3$ sur **toute** la ligne, second membre compris.
> - Écrire chaque opération ($L_2 \leftarrow L_2 - L_1$…) à côté de la ligne modifiée : c'est attendu au CAPES.
> - Solution unique : on écrit quand même un **ensemble**, $\mathcal{S} = \{(\dots)\}$, avec les accolades.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★

*Exo7, chapitre 7, mini-exercices du § 2, n° 3 (troisième système).*

Résoudre :
$$\begin{cases} x_1 + x_2 = 1 \\ x_2 + x_3 = 2 \\ x_3 + x_4 = 3 \\ x_1 + 2x_2 + 2x_3 + x_4 = 0 \end{cases}$$

> [!success]- Corrigé
> Les trois premières lignes sont déjà échelonnées ; on élimine dans $L_4$ avec chaque pivot, l'un après l'autre :
> - $L_4 \leftarrow L_4 - L_1$ : $x_2 + 2x_3 + x_4 = -1$ ;
> - $L_4 \leftarrow L_4 - L_2$ : $x_3 + x_4 = -3$ ;
> - $L_4 \leftarrow L_4 - L_3$ : $0 = -6$.
>
> La dernière ligne dit $0 = -6$, ce qui est impossible : le système n'a **aucune solution**, $\mathcal{S} = \emptyset$.
>
> **Lecture directe** : $L_1 + L_2 + L_3$ donne $x_1 + 2x_2 + 2x_3 + x_4 = 6$, alors que $L_4$ impose que cette même expression vaille $0$.
>
> Les trois systèmes du n° 3 couvrent ainsi les trois cas du théorème 1 : une infinité, une seule, aucune.

> [!warning]- À surveiller
> - Une ligne « $0 = c$ » avec $c \neq 0$ : le système est **incompatible**, on s'arrête et on conclut $\mathcal{S} = \emptyset$. Une ligne « $0 = 0$ » est au contraire une équation redondante, qu'on supprime.
> - Conclure par une phrase : « Le système n'a pas de solution », pas seulement « $0 = -6$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★

*Exo7, chapitre 7, mini-exercices du § 2, n° 4.*

Montrer que si un système linéaire homogène a une solution $(x_1, \dots, x_p) \neq (0, \dots, 0)$, alors il admet une infinité de solutions.

> [!success]- Corrigé
> Notons le système homogène $a_{i1} x_1 + \dots + a_{ip} x_p = 0$ pour $i = 1, \dots, n$, et soit $(s_1, \dots, s_p) \neq (0, \dots, 0)$ une solution.
>
> **Tous les multiples sont solutions.** Soit $\lambda \in \mathbb{R}$. Pour tout $i$,
> $$a_{i1}(\lambda s_1) + \dots + a_{ip}(\lambda s_p) = \lambda\,(a_{i1} s_1 + \dots + a_{ip} s_p) = \lambda \times 0 = 0,$$
> donc $(\lambda s_1, \dots, \lambda s_p)$ est solution.
>
> **Ils sont deux à deux distincts.** Comme la solution n'est pas nulle, il existe $k$ tel que $s_k \neq 0$. Si $\lambda \neq \mu$, alors $\lambda s_k \neq \mu s_k$ (car $(\lambda - \mu) s_k \neq 0$), donc $(\lambda s_1, \dots, \lambda s_p) \neq (\mu s_1, \dots, \mu s_p)$.
>
> On obtient ainsi une solution différente pour chaque réel $\lambda$ : il y en a une infinité.
>
> (Variante : $(0, \dots, 0)$ et $(s_1, \dots, s_p)$ sont deux solutions distinctes, donc par le théorème 1 il y en a une infinité. La preuve directe ci-dessus est plus instructive.)

> [!warning]- À surveiller
> - Le cœur de la preuve est la mise en facteur $\lambda(a_{i1} s_1 + \dots) = \lambda \times 0$ : l'écrire pour une équation $i$ quelconque, pas sur un exemple.
> - Ne pas oublier de montrer que les solutions obtenues sont **différentes** : c'est là que sert l'hypothèse « non nulle ». C'est l'injectivité de $\lambda \mapsto \lambda s$, vue au chapitre 2.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Méthode du pivot de Gauss**

### Exercice 12 ★

*Exo7, chapitre 7, § 3.3 (l'exemple du cours, à refaire sans regarder).*

Résoudre par la méthode du pivot de Gauss, en écrivant chaque opération élémentaire :
$$\begin{cases} \phantom{x_1} - x_2 + 2x_3 + 13x_4 = 5 \\ x_1 - 2x_2 + 3x_3 + 17x_4 = 4 \\ -x_1 + 3x_2 - 3x_3 - 20x_4 = -1 \end{cases}$$
Aller jusqu'à la forme échelonnée **réduite**, puis donner l'ensemble des solutions.

> [!success]- Corrigé
> **Partie A : forme échelonnée.** Le premier coefficient de $L_1$ est nul : $L_1 \leftrightarrow L_2$.
> $$\begin{cases} x_1 - 2x_2 + 3x_3 + 17x_4 = 4 \\ \phantom{x_1} - x_2 + 2x_3 + 13x_4 = 5 \\ -x_1 + 3x_2 - 3x_3 - 20x_4 = -1 \end{cases}$$
> - $L_3 \leftarrow L_3 + L_1$ : $x_2 - 3x_4 = 3$.
> - $L_2 \leftarrow -L_2$ : $x_2 - 2x_3 - 13x_4 = -5$.
> - $L_3 \leftarrow L_3 - L_2$ : $2x_3 + 10x_4 = 8$, puis $L_3 \leftarrow \frac{1}{2} L_3$ : $x_3 + 5x_4 = 4$.
>
> **Partie B : forme réduite** (du bas vers le haut).
> - $L_2 \leftarrow L_2 + 2L_3$ : $x_2 - 3x_4 = 3$.
> - $L_1 \leftarrow L_1 - 3L_3$ : $x_1 - 2x_2 + 2x_4 = -8$.
> - $L_1 \leftarrow L_1 + 2L_2$ : $x_1 - 4x_4 = -2$.
> $$\begin{cases} x_1 - 4x_4 = -2 \\ x_2 - 3x_4 = 3 \\ x_3 + 5x_4 = 4 \end{cases}$$
>
> **Partie C : solutions.** $x_4$ n'a pas de pivot, c'est la variable libre :
> $$\mathcal{S} = \{(4x_4 - 2,\ 3x_4 + 3,\ -5x_4 + 4,\ x_4) \mid x_4 \in \mathbb{R}\}.$$
>
> **Vérification** avec $x_4 = 0$, soit $(-2, 3, 4, 0)$ : $-3 + 8 = 5$ ✓ ; $-2 - 6 + 12 = 4$ ✓ ; $2 + 9 - 12 = -1$ ✓.

> [!warning]- À surveiller
> - Partie A : de haut en bas, on crée des zéros **sous** chaque pivot. Partie B : de bas en haut, on crée des zéros **au-dessus**.
> - Le pivot sert à éliminer, mais on ne le modifie pas pendant qu'on s'en sert : une seule ligne change à chaque opération.
> - Résultat sous forme d'ensemble, avec le paramètre et « $\mid x_4 \in \mathbb{R}$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★

*Exo7, chapitre 7, mini-exercices du § 3, n° 1.*

Écrire un système linéaire à 4 équations et 5 inconnues qui soit échelonné mais pas réduit. Idem avec échelonné, non réduit, dont tous les coefficients sont 0 ou $+1$. Idem avec échelonné et réduit. Justifier à chaque fois.

> [!success]- Corrigé
> Beaucoup de réponses possibles. Il faut que le nombre de zéros en début de ligne augmente **strictement** d'une ligne à la suivante.
>
> **Échelonné, pas réduit :**
> $$\begin{cases} 2x_1 + x_2 + x_3 + x_4 + x_5 = 1 \\ \phantom{2x_1 + {}} x_2 + 3x_3 + x_4 + x_5 = 2 \\ \phantom{2x_1 + x_2 + 3{}} x_3 + x_4 + x_5 = 3 \\ \phantom{2x_1 + x_2 + 3x_3 + {}} x_4 + 2x_5 = 4 \end{cases}$$
> Zéros en tête : 0, 1, 2, 3, donc échelonné. Pas réduit : le premier coefficient de $L_1$ vaut 2 (et non 1).
>
> **Échelonné, non réduit, coefficients 0 ou 1 :**
> $$\begin{cases} x_1 + x_2 + x_3 + x_4 + x_5 = 1 \\ \phantom{x_1 + {}} x_2 + x_3 + x_4 + x_5 = 1 \\ \phantom{x_1 + x_2 + {}} x_3 + x_4 + x_5 = 1 \\ \phantom{x_1 + x_2 + x_3 + {}} x_4 + x_5 = 1 \end{cases}$$
> Échelonné, chaque pivot vaut 1, mais pas réduit : la colonne de $x_2$ contient un autre 1 que le pivot (dans $L_1$).
>
> **Échelonné réduit :**
> $$\begin{cases} x_1 + 2x_5 = 1 \\ x_2 - x_5 = 2 \\ x_3 + 3x_5 = 0 \\ x_4 + x_5 = 4 \end{cases}$$
> Chaque pivot vaut 1 et c'est le seul coefficient non nul de sa colonne ($x_1$, $x_2$, $x_3$, $x_4$). La colonne de $x_5$ n'a pas de pivot : elle peut contenir n'importe quoi.

> [!warning]- À surveiller
> - Réduit = **deux** conditions en plus d'échelonné : pivots égaux à 1, et seul non nul de **leur** colonne. Les colonnes sans pivot ne sont pas concernées.
> - Justifier en citant la définition (compter les zéros en tête, regarder les colonnes des pivots), pas seulement « on voit que ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★

*Exo7, chapitre 7, mini-exercices du § 3, n° 2.*

Résoudre les systèmes échelonnés suivants :
$$\text{(a)}\ \begin{cases} 2x_1 - x_2 + x_4 = 1 \\ x_2 + x_3 - 2x_4 = 3 \\ 2x_3 + x_4 = 4 \\ x_4 = -2 \end{cases} \qquad \text{(b)}\ \begin{cases} x_1 + x_2 + x_4 = 0 \\ x_2 + x_3 = 0 \\ 2x_3 + x_4 = 0 \end{cases} \qquad \text{(c)}\ \begin{cases} x_1 + 2x_2 + x_4 = 0 \\ 2x_3 - 3x_4 = 0 \end{cases}$$

> [!success]- Corrigé
> **(a)** 4 pivots pour 4 inconnues : solution unique. On remonte :
> $x_4 = -2$ ; $2x_3 = 4 - x_4 = 6$ donc $x_3 = 3$ ; $x_2 = 3 - x_3 + 2x_4 = 3 - 3 - 4 = -4$ ; $2x_1 = 1 + x_2 - x_4 = 1 - 4 + 2 = -1$ donc $x_1 = -\frac{1}{2}$.
> $$\mathcal{S} = \left\{\left(-\tfrac{1}{2},\ -4,\ 3,\ -2\right)\right\}.$$
> Vérification de $L_1$ : $-1 + 4 - 2 = 1$ ✓.
>
> **(b)** Homogène, 3 équations pour 4 inconnues : une infinité de solutions (théorème 2). Pivots $x_1, x_2, x_3$ ; variable libre $x_4$.
> $x_3 = -\frac{x_4}{2}$ ; $x_2 = -x_3 = \frac{x_4}{2}$ ; $x_1 = -x_2 - x_4 = -\frac{3x_4}{2}$.
> $$\mathcal{S} = \left\{\left(-\tfrac{3}{2}x_4,\ \tfrac{1}{2}x_4,\ -\tfrac{1}{2}x_4,\ x_4\right) \mid x_4 \in \mathbb{R}\right\}.$$
> En posant $x_4 = 2t$, on peut écrire plus joliment $\mathcal{S} = \{(-3t,\ t,\ -t,\ 2t) \mid t \in \mathbb{R}\}$. Vérification avec $t = 1$ : $-3 + 1 + 2 = 0$ ✓, $1 - 1 = 0$ ✓, $-2 + 2 = 0$ ✓.
>
> **(c)** Pivots $x_1$ (colonne 1) et $x_3$ (colonne 3) ; variables libres $x_2$ et $x_4$.
> $x_3 = \frac{3}{2}x_4$ ; $x_1 = -2x_2 - x_4$.
> $$\mathcal{S} = \left\{\left(-2x_2 - x_4,\ x_2,\ \tfrac{3}{2}x_4,\ x_4\right) \mid x_2, x_4 \in \mathbb{R}\right\}.$$
> **Deux** paramètres. Vérification avec $x_2 = 0$, $x_4 = 2$ : $(-2, 0, 3, 2)$ donne $-2 + 2 = 0$ ✓ et $6 - 6 = 0$ ✓.

> [!warning]- À surveiller
> - Les variables libres sont celles dont la colonne **n'a pas de pivot**, pas forcément « les dernières ». En (c), c'est $x_2$ et $x_4$.
> - Nombre de paramètres = nombre d'inconnues − nombre de pivots : 0 en (a), 1 en (b), 2 en (c).
> - Avec deux paramètres, écrire « $\mid x_2, x_4 \in \mathbb{R}$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★

*Exo7, chapitre 7, mini-exercices du § 3, n° 3.*

Si l'on passe d'un système $(S)$ par une des trois opérations élémentaires à un système $(S')$, quelle opération permet de passer de $(S')$ à $(S)$ ? Traiter les trois opérations, et expliquer ce que cela entraîne pour les solutions de $(S)$ et $(S')$.

> [!success]- Corrigé
> **$L_i \leftarrow \lambda L_i$ avec $\lambda \neq 0$** : on revient par $L_i \leftarrow \frac{1}{\lambda} L_i$. C'est possible justement parce que $\lambda \neq 0$. Avec $\lambda = 0$, la ligne deviendrait $0 = 0$ et on aurait perdu l'équation.
>
> **$L_i \leftarrow L_i + \lambda L_j$ avec $j \neq i$** : on revient par $L_i \leftarrow L_i - \lambda L_j$. Ça marche parce que $L_j$ n'a pas changé : $(L_i + \lambda L_j) - \lambda L_j = L_i$. La condition $j \neq i$ est indispensable : avec $L_i \leftarrow L_i - L_i$, la ligne deviendrait $0 = 0$.
>
> **$L_i \leftrightarrow L_j$** : on revient par la même opération, $L_i \leftrightarrow L_j$.
>
> **Conséquence.** Chaque équation de $(S')$ est une combinaison des équations de $(S)$, donc toute solution de $(S)$ est solution de $(S')$. Et comme on peut revenir de $(S')$ à $(S)$ par une opération élémentaire, toute solution de $(S')$ est solution de $(S)$. Les deux systèmes ont donc le même ensemble de solutions : ils sont **équivalents**. C'est ce qui justifie la méthode du pivot.

> [!warning]- À surveiller
> - C'est une preuve par **double inclusion** (chapitre 2) : solutions de $(S)$ ⊂ solutions de $(S')$, puis l'inverse.
> - Savoir dire **pourquoi** $\lambda \neq 0$ et $j \neq i$ : sans ces conditions, on perd une équation et on ne peut plus revenir en arrière.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★

*Exo7, chapitre 7, mini-exercices du § 3, n° 4 (premier système).*

Résoudre par la méthode du pivot de Gauss :
$$\begin{cases} 2x + y + z = 3 \\ x - y + 3z = 8 \\ x + 2y - z = -3 \end{cases}$$

> [!success]- Corrigé
> On place en premier une ligne qui commence par $x$ avec le coefficient 1 : $L_1 \leftrightarrow L_2$.
> $$\begin{cases} x - y + 3z = 8 \\ 2x + y + z = 3 \\ x + 2y - z = -3 \end{cases}$$
> - $L_2 \leftarrow L_2 - 2L_1$ : $3y - 5z = -13$.
> - $L_3 \leftarrow L_3 - L_1$ : $3y - 4z = -11$.
> - $L_3 \leftarrow L_3 - L_2$ : $z = 2$.
>
> Système échelonné, 3 pivots : solution unique. On remonte : $3y = -13 + 5z = -3$ donc $y = -1$ ; $x = 8 + y - 3z = 8 - 1 - 6 = 1$.
> $$\mathcal{S} = \{(1,\ -1,\ 2)\}.$$
>
> **Vérification** : $2 - 1 + 2 = 3$ ✓ ; $1 + 1 + 6 = 8$ ✓ ; $1 - 2 - 2 = -3$ ✓.

> [!warning]- À surveiller
> - Échanger les lignes pour avoir un pivot égal à 1 évite les fractions : c'est permis ($L_i \leftrightarrow L_j$).
> - $L_2 - 2L_1$ : $1 - 2 \times (-1) = 3$ pour $y$, $1 - 2 \times 3 = -5$ pour $z$, $3 - 2 \times 8 = -13$. Attention aux signes, écrire les produits.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★

*Exo7, chapitre 7, mini-exercices du § 3, n° 4 (second système).*

Résoudre par la méthode du pivot de Gauss :
$$\begin{cases} 2x_1 + 4x_2 - 6x_3 - 2x_4 = 2 \\ 3x_1 + 6x_2 - 7x_3 + 4x_4 = 2 \\ 5x_1 + 10x_2 - 11x_3 + 6x_4 = 3 \end{cases}$$

> [!success]- Corrigé
> $L_1 \leftarrow \frac{1}{2} L_1$ : $x_1 + 2x_2 - 3x_3 - x_4 = 1$.
> - $L_2 \leftarrow L_2 - 3L_1$ : $2x_3 + 7x_4 = -1$.
> - $L_3 \leftarrow L_3 - 5L_1$ : $4x_3 + 11x_4 = -2$.
>
> En éliminant $x_1$, le $x_2$ a disparu aussi : **la colonne de $x_2$ n'aura pas de pivot**. Le pivot suivant est $2x_3$ dans $L_2$.
> - $L_3 \leftarrow L_3 - 2L_2$ : $-3x_4 = 0$, donc $x_4 = 0$.
>
> On remonte : $2x_3 = -1 - 7x_4 = -1$, donc $x_3 = -\frac{1}{2}$ ; puis $x_1 = 1 - 2x_2 + 3x_3 + x_4 = -\frac{1}{2} - 2x_2$, avec $x_2$ libre.
>
> (Forme réduite : $x_1 + 2x_2 = -\frac{1}{2}$, $x_3 = -\frac{1}{2}$, $x_4 = 0$.)
> $$\mathcal{S} = \left\{\left(-\tfrac{1}{2} - 2x_2,\ x_2,\ -\tfrac{1}{2},\ 0\right) \mid x_2 \in \mathbb{R}\right\}.$$
>
> **Vérification** avec $x_2 = 0$, soit $\left(-\frac{1}{2}, 0, -\frac{1}{2}, 0\right)$ : $-1 + 3 = 2$ ✓ ; $-\frac{3}{2} + \frac{7}{2} = 2$ ✓ ; $-\frac{5}{2} + \frac{11}{2} = 3$ ✓.

> [!warning]- À surveiller
> - Quand une colonne se vide sous le pivot précédent, on **saute** à la colonne suivante : le pivot n'est pas toujours sur la diagonale. L'inconnue sautée devient libre.
> - Ici $x_4 = 0$ n'est pas une variable libre : elle a un pivot (dans $L_3$). Libre = colonne sans pivot.
> - $L_3 - 5L_1$ : $-11 - 5 \times (-3) = 4$ et $6 - 5 \times (-1) = 11$. Les signes, encore.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★★

*Exo7, chapitre 7, mini-exercices du § 3, n° 5.*

Résoudre le système suivant, selon les valeurs de $a, b \in \mathbb{R}$ :
$$\begin{cases} x + y - z = a \\ -x + 2z = b \\ 2y + 2z = 4 \end{cases}$$

> [!success]- Corrigé
> - $L_2 \leftarrow L_2 + L_1$ : $y + z = a + b$.
> - $L_3 \leftarrow L_3 - 2L_2$ : $0 = 4 - 2(a + b)$.
>
> Le système est équivalent à
> $$\begin{cases} x + y - z = a \\ y + z = a + b \\ 0 = 4 - 2(a + b) \end{cases}$$
>
> **Cas $a + b \neq 2$** : la dernière ligne est fausse, $\mathcal{S} = \emptyset$.
>
> **Cas $a + b = 2$** : la dernière ligne devient $0 = 0$, on la supprime. Il reste $y + z = 2$ et $x + y - z = a$. Variable libre $z$ : $y = 2 - z$, puis $x = a - y + z = a - 2 + 2z$.
> $$\mathcal{S} = \{(a - 2 + 2z,\ 2 - z,\ z) \mid z \in \mathbb{R}\}.$$
> Vérification de $L_2$ : $-(a - 2 + 2z) + 2z = 2 - a = b$ ✓, puisque $a + b = 2$.
>
> Il n'y a jamais de solution unique : soit aucune, soit une droite de solutions.

> [!warning]- À surveiller
> - Avec des paramètres, on mène le pivot **sans diviser par une expression qui peut s'annuler**, puis on fait des cas seulement à la fin, sur la ligne qui pose problème.
> - Annoncer clairement chaque cas (« Si $a + b \neq 2$… », « Si $a + b = 2$… ») et conclure chacun.
> - Dans le cas $a + b = 2$, $b$ a disparu du résultat : c'est normal, $b = 2 - a$ est imposé.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiche Exo7 « Systèmes d'équations linéaires »

*Énoncés de la fiche officielle [[30 - Cours gratuits/25 - Exo7 - Systèmes linéaires (exercices).pdf|25 · Exo7]] (exercices 1 à 5 ; le 6 demande les polynômes et les intégrales, pour plus tard). Corrigés rédigés pour toi, vérifiés par calcul exact.*

### Exercice 19 ★★
*Exo7, fiche « Systèmes linéaires », exercice 1.*

1. Résoudre de trois manières différentes le système suivant : par substitution, par la méthode du pivot de Gauss, en inversant la matrice des coefficients. *(La fiche demande aussi les formules de Cramer, qui utilisent les déterminants : à garder pour plus tard.)*
$$\begin{cases} 2x + y = 1 \\ 3x + 7y = -2 \end{cases}$$
2. Choisir la méthode qui paraît la plus rapide pour résoudre, selon les valeurs de $a$, les systèmes suivants :
$$\begin{cases} ax + y = 2 \\ (a^2 + 1)x + 2ay = 1 \end{cases} \qquad\qquad \begin{cases} (a + 1)x + (a - 1)y = 1 \\ (a - 1)x + (a + 1)y = 1 \end{cases}$$

> [!tip]- Indication
> Pour le deuxième système de la question 2, additionne puis soustrais les deux équations.

> [!success]- Corrigé
> 1. **Substitution** : $y = 1 - 2x$, puis $3x + 7(1 - 2x) = -2$, soit $-11x = -9$ : $x = \frac{9}{11}$ et $y = 1 - \frac{18}{11} = -\frac{7}{11}$.
> **Pivot** : $L_2 \leftarrow 2L_2 - 3L_1$ donne $11y = -7$, d'où $y = -\frac7{11}$, puis $2x = 1 - y = \frac{18}{11}$.
> **Inverse** : $A = \begin{pmatrix} 2 & 1 \\ 3 & 7 \end{pmatrix}$, $ad - bc = 11$, $A^{-1} = \frac1{11}\begin{pmatrix} 7 & -1 \\ -3 & 2 \end{pmatrix}$, $X = A^{-1}\begin{pmatrix} 1 \\ -2 \end{pmatrix} = \frac1{11}\begin{pmatrix} 9 \\ -7 \end{pmatrix}$.
> $\mathcal{S} = \left\{\left(\frac9{11}, -\frac7{11}\right)\right\}$. Vérification : $\frac{18 - 7}{11} = 1$ ✓ ; $\frac{27 - 49}{11} = -2$ ✓.
> 2. **Premier système.** $ad - bc = 2a^2 - (a^2 + 1) = a^2 - 1$.
>    - Si $a \neq \pm 1$ : solution unique (formule de l'inverse) $x = \frac{4a - 1}{a^2 - 1}$, $y = -\frac{2a^2 - a + 2}{a^2 - 1}$.
>    - Si $a = 1$ : $x + y = 2$ et $2x + 2y = 1$, soit $x + y = \frac12$ : contradiction, $\mathcal{S} = \varnothing$.
>    - Si $a = -1$ : $-x + y = 2$ et $2x - 2y = 1$, soit $-x + y = -\frac12$ : $\mathcal{S} = \varnothing$.
>
>    **Second système.** La somme donne $2a(x + y) = 2$, la différence $2(x - y) = 0$ : le système équivaut à $a(x + y) = 1$ et $x = y$.
>    - Si $a \neq 0$ : $x = y = \frac{1}{2a}$.
>    - Si $a = 0$ : $x + y$ devrait vérifier $0 = 1$ : $\mathcal{S} = \varnothing$.

> [!warning]- À surveiller
> - Vérifier la solution dans **les deux** équations (ton erreur du 13/11 : pas de vérification).
> - Discussion : traiter **à part** les valeurs qui annulent $ad - bc$ ou par lesquelles on divise.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★
*Exo7, fiche « Systèmes linéaires », exercice 2.*

Résoudre les systèmes suivants :
$$\begin{cases} x + y - z = 0 \\ x - y = 0 \\ x + 4y + z = 0 \end{cases} \qquad \begin{cases} x + y + 2z = 5 \\ x - y - z = 1 \\ x + z = 3 \end{cases} \qquad \begin{cases} 3x - y + 2z = a \\ -x + 2y - 3z = b \\ x + 2y + z = c \end{cases}$$

> [!success]- Corrigé
> 1. $L_2$ donne $x = y$ ; $L_1$ donne alors $z = 2x$ ; $L_3$ : $x + 4x + 2x = 7x = 0$. Donc $\mathcal{S} = \{(0, 0, 0)\}$.
> 2. $L_3$ : $x = 3 - z$ ; $L_2$ : $3 - z - y - z = 1$, soit $y = 2 - 2z$ ; $L_1$ : $(3 - z) + (2 - 2z) + 2z = 5$, soit $z = 0$. Donc $\mathcal{S} = \{(3, 2, 0)\}$. Vérification : $3 + 2 + 0 = 5$, $3 - 2 - 0 = 1$, $3 + 0 = 3$ ✓.
> 3. Le pivot (ou l'inverse de la matrice, de « déterminant » $18$) donne, pour tous $a, b, c$, la solution unique
> $$x = \frac{8a + 5b - c}{18}, \qquad y = \frac{-2a + b + 7c}{18}, \qquad z = \frac{-4a - 7b + 5c}{18}.$$
> Vérification sur la première équation : $\frac{3(8a + 5b - c) - (-2a + b + 7c) + 2(-4a - 7b + 5c)}{18} = \frac{18a}{18} = a$ ✓.

> [!warning]- À surveiller
> - Un système homogène (seconds membres nuls) a toujours la solution nulle ; la question est de savoir s'il en a d'autres.
> - Avec un second membre littéral, faire **toutes** les opérations aussi sur $a, b, c$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★
*Exo7, fiche « Systèmes linéaires », exercice 3.*

Trouver les solutions de
$$\begin{cases} 3x + 2z = 0 \\ 3y + z + 3t = 0 \\ x + y + z + t = 0 \\ 2x - y + z - t = 0 \end{cases}$$

> [!success]- Corrigé
> Le pivot de Gauss donne la forme échelonnée réduite
> $$\begin{cases} x + \frac23 z = 0 \\ y + \frac13 z + t = 0 \end{cases}$$
> (les deux dernières équations deviennent $0 = 0$). Il y a deux inconnues libres, $z$ et $t$ :
> $$\mathcal{S} = \left\{\left(-\tfrac23 z,\ -\tfrac13 z - t,\ z,\ t\right) \ \middle|\ z, t \in \mathbb{R}\right\}.$$
> Vérification sur la quatrième équation : $-\frac43 z + \frac13 z + t + z - t = 0$ ✓.

> [!warning]- À surveiller
> - Une infinité de solutions à **deux** paramètres (un plan dans $\mathbb{R}^4$) : bien écrire « $| z, t \in \mathbb{R}$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★★
*Exo7, fiche « Systèmes linéaires », exercice 4.*

Étudier l'existence de solutions du système :
$$\begin{cases} ax + by + z = 1 \\ x + aby + z = b \\ x + by + az = 1 \end{cases}$$

> [!tip]- Indication
> Traite d'abord $b = 0$. Si $b \neq 0$, pose $u = by$ : la matrice en $(x, u, z)$ est la même que celle du système $(S_m)$ de ton sujet d'entraînement n° 1. Additionne les trois équations.

> [!success]- Corrigé
> **Cas $b = 0$.** Le système devient $ax + z = 1$, $x + z = 0$, $x + az = 1$ ($y$ n'apparaît plus). Avec $z = -x$ : $(a - 1)x = 1$ et $(1 - a)x = 1$ ; en additionnant, $0 = 2$. **Aucune solution.**
>
> **Cas $b \neq 0$.** On pose $u = by$ : $ax + u + z = 1$, $x + au + z = b$, $x + u + az = 1$. La somme donne $(a + 2)(x + u + z) = 2 + b$.
> - **$a \notin \{1, -2\}$** : solution unique. Avec $s = x + u + z = \frac{2 + b}{a + 2}$, chaque équation s'écrit $(a - 1)x + s = 1$, etc. :
> $$x = z = \frac{a - b}{(a - 1)(a + 2)}, \qquad u = \frac{ab + b - 2}{(a - 1)(a + 2)}, \qquad y = \frac ub.$$
> - **$a = 1$** : les trois équations sont $x + u + z = 1$, $= b$, $= 1$. Solutions si et seulement si $b = 1$ (alors une infinité : le plan $x + y + z = 1$).
> - **$a = -2$** : la somme donne $0 = 2 + b$. Si $b \neq -2$, aucune solution. Si $b = -2$ : on trouve $u = x + 1$ et $z = x$, donc une infinité de solutions $\left(x,\ -\frac{x + 1}{2},\ x\right)$, $x \in \mathbb{R}$.
>
> **Bilan** : il existe des solutions si et seulement si $b \neq 0$ et ($a \notin \{1, -2\}$, ou $a = b = 1$, ou $a = b = -2$).

> [!warning]- À surveiller
> - Organiser la discussion **avant** de calculer : quelles valeurs annulent un coefficient par lequel on divise ?
> - Un changement d'inconnue ($u = by$) n'est légitime que si on peut revenir en arrière : ici il faut $b \neq 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★★
*Exo7, fiche « Systèmes linéaires », exercice 5.*

Discuter et résoudre suivant les valeurs des réels $\lambda, a, b, c, d$ le système :
$$(S)\quad \begin{cases} (1 + \lambda)x + y + z + t = a \\ x + (1 + \lambda)y + z + t = b \\ x + y + (1 + \lambda)z + t = c \\ x + y + z + (1 + \lambda)t = d \end{cases}$$

> [!tip]- Indication
> Pose $s = x + y + z + t$ : chaque équation s'écrit $\lambda x + s = a$, etc. Additionne les quatre équations pour trouver $s$.

> [!success]- Corrigé
> Avec $s = x + y + z + t$ et $\sigma = a + b + c + d$, le système s'écrit $\lambda x + s = a$, $\lambda y + s = b$, $\lambda z + s = c$, $\lambda t + s = d$, et la somme donne $(\lambda + 4)s = \sigma$.
> - **$\lambda \notin \{0, -4\}$** : $s = \frac{\sigma}{\lambda + 4}$ et la solution est **unique** : $x = \frac{a - s}{\lambda}$, $y = \frac{b - s}{\lambda}$, $z = \frac{c - s}{\lambda}$, $t = \frac{d - s}{\lambda}$.
> - **$\lambda = 0$** : les quatre équations sont $x + y + z + t = a = b = c = d$. Si $a, b, c, d$ ne sont pas tous égaux, **aucune** solution ; sinon une infinité (trois paramètres) : $\{(x, y, z, a - x - y - z)\}$.
> - **$\lambda = -4$** : la somme donne $0 = \sigma$. Si $\sigma \neq 0$, **aucune** solution. Si $\sigma = 0$ : $x = \frac{s - a}{4}$, …, $t = \frac{s - d}{4}$, et la condition $x + y + z + t = s$ est automatiquement vérifiée ($s - \frac{\sigma}{4} = s$). Infinité de solutions à un paramètre :
> $$\mathcal{S} = \left\{\left(\tfrac{s - a}{4}, \tfrac{s - b}{4}, \tfrac{s - c}{4}, \tfrac{s - d}{4}\right) \ \middle|\ s \in \mathbb{R}\right\}.$$

> [!warning]- À surveiller
> - La matrice est $\lambda I_4 + J$ avec $J$ remplie de $1$ : même astuce que dans ton sujet d'entraînement (partie C). Reconnaître une structure fait gagner beaucoup de temps.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annale 2016, recherche de paraboles

*CAPES 2016, épreuve 1, problème 1, **partie E, questions I.1 à I.3.a**. Sujet complet : [[20 - Annales PDF/2016 - Épreuve 1.pdf|2016, épreuve 1]], page 4. La suite de la partie E utilise les déterminants : pour plus tard.*

On fixe trois points distincts $A_1, A_2, A_3$ du plan affine euclidien. On recherche toutes les paraboles de ce plan passant par $A_1$, $A_2$ et $A_3$. On impose en plus aux paraboles recherchées d'avoir un axe parallèle à une droite $D$ donnée. On choisit un repère orthonormé du plan tel que $D$ ait pour équation $x = 0$. Par définition, les paraboles d'axe parallèle à $D$ sont les courbes d'équation $y = \alpha x^2 + \beta x + \gamma$, avec $(\alpha, \beta, \gamma) \in \mathbb{R}^3$, $\alpha \neq 0$. Les coordonnées du point $A_i$ dans ce repère sont notées $(a_i, b_i)$ pour $1 \leqslant i \leqslant 3$.

### Exercice 24 ★★★ (annale)
1. Montrer que la recherche des paraboles d'axe parallèle à $D$ et passant par les points $A_1$, $A_2$ et $A_3$ est équivalente à la recherche des solutions $(\gamma, \beta, \alpha)$, avec $\alpha \neq 0$, du système :
$$(S) : \begin{cases} \gamma + a_1\beta + a_1^2\alpha = b_1 \\ \gamma + a_2\beta + a_2^2\alpha = b_2 \\ \gamma + a_3\beta + a_3^2\alpha = b_3 \end{cases}$$
2. Montrer que si deux des points $A_i$ ont la même abscisse, $(S)$ n'a aucune solution.
3. On suppose que les abscisses des points $A_i$ sont deux à deux distinctes. Montrer que le système $(S)$ possède une unique solution $(\gamma, \beta, \alpha)$.

> [!tip]- Indications
> 1. Un point $(a, b)$ est sur la courbe $y = \alpha x^2 + \beta x + \gamma$ si et seulement si ses coordonnées vérifient l'équation.
> 2. Si $a_1 = a_2$, compare les premiers membres de $L_1$ et $L_2$. Deux points distincts de même abscisse ont des ordonnées différentes.
> 3. Pivot : $L_2 - L_1$ et $L_3 - L_1$, puis divise par $a_2 - a_1$ et $a_3 - a_1$ (non nuls). Factorise $a_2^2 - a_1^2$.

> [!success]- Corrigé
> 1. La parabole $\mathcal{P}$ d'équation $y = \alpha x^2 + \beta x + \gamma$ ($\alpha \neq 0$) passe par $A_i$ si et seulement si $b_i = \alpha a_i^2 + \beta a_i + \gamma$. Elle passe par les trois points si et seulement si ces trois égalités sont vraies, c'est-à-dire si $(\gamma, \beta, \alpha)$ est solution de $(S)$. Et réciproquement, toute solution avec $\alpha \neq 0$ définit une telle parabole. D'où l'équivalence.
> 2. Supposons par exemple $a_1 = a_2$ (les autres cas sont identiques). Les points étant distincts, $b_1 \neq b_2$. Mais les premiers membres de $L_1$ et $L_2$ sont égaux : $\gamma + a_1\beta + a_1^2\alpha = \gamma + a_2\beta + a_2^2\alpha$. Une solution donnerait $b_1 = b_2$ : contradiction. $(S)$ n'a aucune solution.
> 3. $L_2 \leftarrow L_2 - L_1$ et $L_3 \leftarrow L_3 - L_1$ donnent
> $$(a_2 - a_1)\beta + (a_2^2 - a_1^2)\alpha = b_2 - b_1, \qquad (a_3 - a_1)\beta + (a_3^2 - a_1^2)\alpha = b_3 - b_1.$$
> Comme $a_2 \neq a_1$ et $a_3 \neq a_1$, on divise, avec $a_k^2 - a_1^2 = (a_k - a_1)(a_k + a_1)$ :
> $$\beta + (a_1 + a_2)\alpha = p_{12}, \qquad \beta + (a_1 + a_3)\alpha = p_{13}, \qquad\text{où } p_{1k} = \frac{b_k - b_1}{a_k - a_1}.$$
> La différence donne $(a_3 - a_2)\alpha = p_{13} - p_{12}$, et $a_3 \neq a_2$, donc $\alpha = \frac{p_{13} - p_{12}}{a_3 - a_2}$ est unique. Puis $\beta = p_{12} - (a_1 + a_2)\alpha$ et $\gamma = b_1 - a_1\beta - a_1^2\alpha$ sont uniques. Le système échelonné a trois pivots non nuls : $(S)$ a une **unique** solution.
> *(Remarque : rien ne garantit $\alpha \neq 0$. C'est l'objet de la question 3.c du sujet : $\alpha = 0$ exactement quand les trois points sont alignés.)*

> [!warning]- À surveiller (d'après les attentes des correcteurs)
> - Question 1 : une **équivalence** se justifie dans les deux sens, et il ne faut pas oublier la condition $\alpha \neq 0$.
> - Question 3 : dire **pourquoi** on a le droit de diviser ($a_i$ deux à deux distincts).

- [ ] Fait
- [ ] Refait sans regarder (J+3)
