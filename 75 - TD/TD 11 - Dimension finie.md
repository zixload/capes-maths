---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 11"
---

# TD 11 — Dimension finie

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 9, TD 10, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/03 - Familles libres, génératrices et bases|Familles libres, génératrices et bases]] · [[15 - Notes de cours/01 - Algèbre linéaire/04 - Dimension finie|Dimension finie]] · livre Exo7 Algèbre, chapitre 11.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Famille libre** $(v_1, \ldots, v_p)$ : $\lambda_1v_1 + \cdots + \lambda_pv_p = 0 \Rightarrow \lambda_1 = \cdots = \lambda_p = 0$. Sinon elle est **liée** : l'un des vecteurs est combinaison linéaire des autres. Deux vecteurs sont liés si et seulement s'ils sont colinéaires. Une famille contenant le vecteur nul est liée.
>
> **Famille génératrice** de $E$ : $E = \operatorname{Vect}(v_1, \ldots, v_p)$, c'est-à-dire que tout vecteur de $E$ est combinaison linéaire des $v_i$.
>
> **Base** : famille libre **et** génératrice. Tout $v \in E$ s'écrit alors de façon **unique** $v = \lambda_1v_1 + \cdots + \lambda_nv_n$ ; les $\lambda_i$ sont les **coordonnées** de $v$ dans la base.
> - Base canonique de $\mathbb{K}^n$ : $(e_1, \ldots, e_n)$ ; de $\mathbb{K}_n[X]$ : $(1, X, \ldots, X^n)$, soit $n + 1$ vecteurs ; de $\mathcal{M}_{n,p}(\mathbb{K})$ : les $E_{ij}$, soit $np$ vecteurs.
> - **Base incomplète** : toute famille libre se complète en une base ; de toute famille génératrice on extrait une base.
>
> **Dimension** : toutes les bases ont le même nombre d'éléments, $\dim E$. Si $\dim E = n$ :
> - une famille libre a au plus $n$ vecteurs, une famille génératrice au moins $n$ ;
> - **pour une famille de exactement $n$ vecteurs : libre $\iff$ génératrice $\iff$ base**. C'est l'outil qui divise le travail par deux.
>
> **Sous-espaces** : si $F \subset E$, alors $\dim F \leqslant \dim E$, avec **égalité si et seulement si $F = E$**. Pour montrer $F = G$ : une inclusion et l'égalité des dimensions suffisent.
> - **Formule de Grassmann** (théorème des quatre dimensions) : $\dim(F + G) = \dim F + \dim G - \dim(F \cap G)$.
> - $E = F \oplus G$ $\iff$ $F \cap G = \{0\}$ et $\dim F + \dim G = \dim E$ $\iff$ $F + G = E$ et $\dim F + \dim G = \dim E$.
> - Pour calculer $\dim \operatorname{Vect}(v_1, \ldots, v_p)$ : on retire les vecteurs combinaisons linéaires des autres jusqu'à obtenir une famille libre (pivot de Gauss).

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 11 d'Exo7, avec des corrigés rédigés pour toi. Les calculs se font par combinaisons de vecteurs ou par pivot de Gauss : les déterminants $3 \times 3$ viendront au chapitre 13.*

**§ 1 — Familles libres**

### Exercice 1 ★★
*Exo7, chapitre 11, mini-exercices du § 1, n° 1.*

1. Pour quelles valeurs de $t \in \mathbb{R}$ la famille $\big((-1, t), (t^2, -t)\big)$ est-elle libre dans $\mathbb{R}^2$ ?
2. Même question avec la famille $\big((1, t, t^2), (t^2, 1, 1), (1, t, 1)\big)$ de $\mathbb{R}^3$.

> [!tip]- Indication
> 2. Calcule $u - w$ (premier vecteur moins le troisième), puis travaille avec la famille $(u - w, v, w)$, qui engendre le même espace et a la même liberté.

> [!success]- Corrigé
> 1. Deux vecteurs de $\mathbb{R}^2$ sont liés si et seulement s'ils sont colinéaires, c'est-à-dire si $\det = (-1)(-t) - t \cdot t^2 = t - t^3 = t(1 - t)(1 + t)$ est nul. La famille est **libre si et seulement si $t \notin \{-1, 0, 1\}$**.
> 2. Notons $u, v, w$ les trois vecteurs. On a $u - w = (0, 0, t^2 - 1)$.
>    - Si $t = 1$ ou $t = -1$ : $u = w$ (les deux valent $(1, t, 1)$), la famille est **liée**.
>    - Sinon, $e_3 = \frac{1}{t^2 - 1}(u - w)$ est dans $\operatorname{Vect}(u, v, w)$, et une relation $au + bv + cw = 0$ s'écrit $a(u - w) + bv + (a + c)w = 0$. Les deux premières coordonnées donnent $b(t^2, 1) + (a + c)(1, t) = (0, 0)$, et $(t^2, 1)$, $(1, t)$ ne sont pas colinéaires car $t^3 - 1 \neq 0$ ($t \neq 1$) : donc $b = 0$ et $a + c = 0$, puis la troisième coordonnée donne $a(t^2 - 1) = 0$, donc $a = 0 = c$. La famille est **libre**.
>    - Bilan : libre si et seulement si $t \notin \{-1, 1\}$.

> [!warning]- À surveiller
> - Remplacer un vecteur par lui-même moins un autre ne change ni l'espace engendré ni la liberté : c'est le pivot de Gauss sur les vecteurs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, chapitre 11, mini-exercices du § 1, n° 2 à 5.*

1. Montrer que toute famille contenant une famille liée est liée.
2. Montrer que toute famille incluse dans une famille libre est libre.
3. Montrer que si $f : E \to F$ est linéaire et que $(v_1, \ldots, v_p)$ est liée dans $E$, alors $(f(v_1), \ldots, f(v_p))$ est liée dans $F$.
4. Montrer que si $f : E \to F$ est linéaire **injective** et que $(v_1, \ldots, v_p)$ est libre dans $E$, alors $(f(v_1), \ldots, f(v_p))$ est libre dans $F$.

> [!success]- Corrigé
> 1. Une relation non triviale entre les vecteurs de la sous-famille, complétée par des coefficients nuls devant les autres vecteurs, est une relation non triviale dans la grande famille.
> 2. C'est la contraposée du 1.
> 3. Si $\sum \lambda_iv_i = 0$ avec les $\lambda_i$ non tous nuls, alors $\sum \lambda_if(v_i) = f\left(\sum \lambda_iv_i\right) = f(0) = 0$ : même relation non triviale.
> 4. Si $\sum \lambda_if(v_i) = 0$, alors $f\left(\sum \lambda_iv_i\right) = 0$, donc $\sum \lambda_iv_i \in \operatorname{Ker} f = \{0\}$, puis tous les $\lambda_i$ sont nuls par liberté.

> [!warning]- À surveiller
> - Au 4, l'injectivité est indispensable : l'application nulle envoie toute famille sur une famille liée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Familles génératrices**

### Exercice 3 ★★
*Exo7, chapitre 11, mini-exercices du § 2, n° 1 et 2.*

1. À quelle condition sur $t \in \mathbb{R}$ la famille $\big((0, t - 1), (t, -t), (t^2 - t, t - 1)\big)$ est-elle génératrice de $\mathbb{R}^2$ ?
2. Même question avec la famille $\big((1, 0, t), (1, t, t^2), (1, t^2, 1)\big)$ de $\mathbb{R}^3$.

> [!tip]- Indication
> 1. Une famille de $\mathbb{R}^2$ est génératrice si et seulement si elle contient deux vecteurs non colinéaires.
> 2. Trois vecteurs dans $\mathbb{R}^3$ (de dimension 3) : génératrice $\iff$ libre.

> [!success]- Corrigé
> 1. Les déterminants $2 \times 2$ des paires valent $-t(t - 1)$, $-t(t - 1)^2$ et $t(t - 1)(t + 1)$. Ils sont tous nuls si et seulement si $t \in \{0, 1\}$. Pour $t = 0$, les trois vecteurs sont sur l'axe des ordonnées ; pour $t = 1$, il ne reste que $(1, -1)$ et deux vecteurs nuls. La famille est **génératrice si et seulement si $t \notin \{0, 1\}$**.
> 2. Notons $u, v, w$ les vecteurs. Pour $t = 0$, $u = v = (1, 0, 0)$ ; pour $t = 1$, $v = w = (1, 1, 1)$ : liée, donc pas génératrice. Sinon, $v - u = (0, t, t^2 - t)$ et $w - u = (0, t^2, 1 - t)$ ont pour déterminant (sur les deux dernières coordonnées) $t(1 - t) - t^2(t^2 - t) = t(1 - t)(1 + t^2) \neq 0$ : ils ne sont pas colinéaires, et avec $u$ (seul à avoir une première coordonnée non nulle) on obtient une famille libre. Trois vecteurs libres dans $\mathbb{R}^3$ forment une base. **Génératrice si et seulement si $t \notin \{0, 1\}$.**

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exo7, chapitre 11, mini-exercices du § 2, n° 3 et 4.*

1. Montrer qu'une famille contenant une famille génératrice de $E$ est encore génératrice de $E$.
2. Montrer que si $f : E \to F$ est linéaire **surjective** et que $(v_1, \ldots, v_p)$ engendre $E$, alors $(f(v_1), \ldots, f(v_p))$ engendre $F$.

> [!success]- Corrigé
> 1. Tout vecteur de $E$ est combinaison linéaire des vecteurs de la petite famille, donc de la grande (coefficients nuls devant les vecteurs ajoutés).
> 2. Soit $y \in F$ : $y = f(x)$ pour un $x \in E$ (surjectivité), et $x = \sum \lambda_iv_i$, donc $y = \sum \lambda_if(v_i)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Bases**

### Exercice 5 ★★
*Exo7, chapitre 11, mini-exercices du § 3, n° 1 et 2.*

1. Trouver toutes les façons d'obtenir une base de $\mathbb{R}^2$ avec les vecteurs $v_1 = (-1, -3)$, $v_2 = (3, 3)$, $v_3 = (0, 0)$, $v_4 = (2, 0)$, $v_5 = (2, 6)$.
2. Montrer que la famille des vecteurs $v_1 = (2, 1, -3)$, $v_2 = (2, 3, -1)$, $v_3 = (-1, 2, 4)$, $v_4 = (1, 1, -1)$ engendre le sous-espace $P$ d'équation $2x - y + z = 0$ de $\mathbb{R}^3$. En extraire une base.

> [!tip]- Indication
> 2. Quelle est la dimension de $P$ ?

> [!success]- Corrigé
> 1. Une base de $\mathbb{R}^2$ est formée de deux vecteurs non colinéaires. On écarte $v_3 = 0$. Parmi $v_1, v_2, v_4, v_5$, une seule paire est colinéaire : $v_5 = -2v_1$. Il y a donc **5 bases** (à l'ordre près) : $(v_1, v_2)$, $(v_1, v_4)$, $(v_2, v_4)$, $(v_2, v_5)$, $(v_4, v_5)$.
> 2. Les quatre vecteurs vérifient l'équation ($4 - 1 - 3 = 0$, $4 - 3 - 1 = 0$, $-2 - 2 + 4 = 0$, $2 - 1 - 1 = 0$), donc sont dans $P$. Or $P = \{(x, y, -2x + y)\} = \operatorname{Vect}\big((1, 0, -2), (0, 1, 1)\big)$ est de dimension 2. $v_1$ et $v_2$ ne sont pas colinéaires : c'est une famille libre de 2 vecteurs dans un plan, donc **une base de $P$**. A fortiori, la famille $(v_1, v_2, v_3, v_4)$ engendre $P$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7, chapitre 11, mini-exercices du § 3, n° 3 et 4.*

1. Déterminer une base du sous-espace $E_1$ de $\mathbb{R}^3$ d'équation $x + 3y - 2z = 0$, et la compléter en une base de $\mathbb{R}^3$. Même chose avec le sous-espace $E_2$ défini par les deux équations $x + 3y - 2z = 0$ et $y = z$.
2. Donner une base de l'espace des matrices $3 \times 3$ à diagonale nulle. Même chose avec l'espace des polynômes $P \in \mathbb{R}_n[X]$ tels que $P(0) = 0$ et $P'(0) = 0$ ($n \geqslant 2$).

> [!success]- Corrigé
> 1. $E_1$ : $x = -3y + 2z$, donc $E_1 = \operatorname{Vect}\big((-3, 1, 0), (2, 0, 1)\big)$, deux vecteurs non colinéaires : base de $E_1$. On complète avec $(1, 0, 0) \notin E_1$ : un plan et un vecteur hors du plan donnent une famille libre de 3 vecteurs, donc une base de $\mathbb{R}^3$. $E_2$ : $y = z$ et $x = -3z + 2z = -z$, donc $E_2 = \operatorname{Vect}\big((-1, 1, 1)\big)$. On complète par exemple avec $e_1 = (1, 0, 0)$ et $e_2 = (0, 1, 0)$ : si $a(-1, 1, 1) + be_1 + ce_2 = 0$, la troisième coordonnée donne $a = 0$, puis $b = c = 0$.
> 2. Les six matrices $E_{ij}$ avec $i \neq j$ : elles engendrent les matrices à diagonale nulle, et sont libres (sous-famille de la base canonique). Pour les polynômes : $P = a_0 + a_1X + \cdots + a_nX^n$ vérifie $P(0) = a_0$ et $P'(0) = a_1$, donc l'espace est $\operatorname{Vect}(X^2, X^3, \ldots, X^n)$, de base $(X^2, \ldots, X^n)$ et de dimension $n - 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Dimension**

### Exercice 7 ★★
*Exo7, chapitre 11, mini-exercices du § 4.*

Dire si les assertions suivantes sont vraies ou fausses ; justifier par un résultat du cours ou un contre-exemple. $E$ est un espace vectoriel de dimension $n$.
1. Une famille de $p \geqslant n$ vecteurs de $E$ est génératrice.
2. Une famille de $p > n$ vecteurs de $E$ est liée.
3. Une famille de $p < n$ vecteurs de $E$ est libre.
4. Une famille génératrice de $p \leqslant n$ vecteurs de $E$ est libre.
5. Une famille de $p \neq n$ vecteurs de $E$ n'est pas une base.
6. Toute famille libre à $p$ éléments de $E$ se complète, par une famille d'exactement $n - p$ éléments, en une base de $E$.

> [!success]- Corrigé
> 1. **Faux** : $n$ fois le même vecteur (ou le vecteur nul) n'engendre pas $E$ dès que $n \geqslant 2$.
> 2. **Vrai** : une famille libre a au plus $n$ éléments.
> 3. **Faux** : $(v, 2v)$ est liée, quel que soit $n \geqslant 3$.
> 4. **Vrai** : une famille génératrice a au moins $n$ éléments, donc $p = n$, et une famille génératrice de $n$ vecteurs en dimension $n$ est une base.
> 5. **Vrai** : toutes les bases ont exactement $n$ éléments.
> 6. **Vrai** : par la base incomplète on obtient une base, qui a $n$ éléments, donc on a ajouté exactement $n - p$ vecteurs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 5 — Dimension des sous-espaces**

### Exercice 8 ★★
*Exo7, chapitre 11, mini-exercices du § 5, n° 1 et 2.*

1. Soient $F = \operatorname{Vect}\big((1, 2, 3), (3, -1, 2)\big)$ et $G = \operatorname{Vect}\big((-7, 7, 0), (6, 5, 11)\big)$. Montrer que $F = G$.
2. Dans $\mathbb{R}^3$, on considère $F = \operatorname{Vect}\big((1, t, -1), (t, 1, 1)\big)$ et $G = \operatorname{Vect}\big((1, 1, 1)\big)$. Calculer les dimensions de $F$, $G$, $F \cap G$ et $F + G$ en fonction de $t \in \mathbb{R}$.

> [!tip]- Indication
> 1. Une seule inclusion, puis les dimensions.
> 2. Quand les deux générateurs de $F$ sont-ils colinéaires ? Quand $(1, 1, 1)$ est-il dans $F$ ?

> [!success]- Corrigé
> 1. $(-7, 7, 0) = 2(1, 2, 3) - 3(3, -1, 2)$ et $(6, 5, 11) = 3(1, 2, 3) + (3, -1, 2)$, donc $G \subset F$. Les deux générateurs de $F$ ne sont pas colinéaires, ceux de $G$ non plus : $\dim F = \dim G = 2$. Inclusion et même dimension : $F = G$.
> 2. $\dim G = 1$. Les vecteurs $u = (1, t, -1)$ et $v = (t, 1, 1)$ sont colinéaires si et seulement si $t = -1$ (alors $v = -u$).
>    - **$t = -1$** : $\dim F = 1$, $F = \operatorname{Vect}\big((1, -1, -1)\big) \neq G$, donc $F \cap G = \{0\}$ (deux droites distinctes), $\dim(F \cap G) = 0$ et $\dim(F + G) = 2$.
>    - **$t = 1$** : $v = (1, 1, 1)$, donc $G \subset F$ : $\dim F = 2$, $\dim(F \cap G) = 1$, $\dim(F + G) = 2$.
>    - **$t \neq \pm1$** : $\dim F = 2$. Si $(1, 1, 1) = au + bv$, la troisième coordonnée donne $b = 1 + a$, la première $a + t(1 + a) = 1$ et la deuxième $at + 1 + a = 1$, soit $a(t + 1) = 0$, donc $a = 0$ puis $t = 1$ : exclu. Donc $F \cap G = \{0\}$, et par Grassmann $\dim(F + G) = 3$ : $F \oplus G = \mathbb{R}^3$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, chapitre 11, mini-exercices du § 5, n° 3 à 5.*

1. Dans un espace vectoriel de dimension 7, on considère des sous-espaces $F$ et $G$ tels que $\dim F = 3$ et $\dim G \leqslant 2$. Que peut-on dire de $\dim(F \cap G)$ ? De $\dim(F + G)$ ?
2. Dans un espace vectoriel $E$ de dimension finie, montrer l'équivalence entre : (i) $F \oplus G = E$ ; (ii) $F + G = E$ et $\dim F + \dim G = \dim E$ ; (iii) $F \cap G = \{0_E\}$ et $\dim F + \dim G = \dim E$.
3. Soit $H$ un **hyperplan** d'un espace $E$ de dimension finie $n$ (c'est-à-dire un sous-espace de dimension $n - 1$), et soit $v \in E \setminus H$. Montrer que $H$ et $\operatorname{Vect}(v)$ sont supplémentaires dans $E$.

> [!success]- Corrigé
> 1. $F \cap G \subset G$, donc $0 \leqslant \dim(F \cap G) \leqslant \dim G \leqslant 2$. Par Grassmann, $\dim(F + G) = 3 + \dim G - \dim(F \cap G)$ ; comme $F \subset F + G$ et $\dim G - \dim(F \cap G) \leqslant 2$ : $3 \leqslant \dim(F + G) \leqslant 5$. Toutes ces valeurs sont possibles.
> 2. Toutes les implications découlent de Grassmann, $\dim(F + G) = \dim F + \dim G - \dim(F \cap G)$.
>    - (i) $\Rightarrow$ (ii) : $F + G = E$ et $F \cap G = \{0\}$ donnent $\dim E = \dim F + \dim G$.
>    - (ii) $\Rightarrow$ (iii) : $\dim E = \dim F + \dim G - \dim(F \cap G) = \dim E - \dim(F \cap G)$, donc $\dim(F \cap G) = 0$.
>    - (iii) $\Rightarrow$ (i) : $\dim(F + G) = \dim F + \dim G = \dim E$ et $F + G \subset E$, donc $F + G = E$ ; avec $F \cap G = \{0\}$, c'est (i).
> 3. Si $\lambda v \in H$ avec $\lambda \neq 0$, alors $v \in H$ : exclu. Donc $H \cap \operatorname{Vect}(v) = \{0\}$, et $\dim H + \dim \operatorname{Vect}(v) = (n - 1) + 1 = n$ : par le 2, $E = H \oplus \operatorname{Vect}(v)$.

> [!warning]- À surveiller
> - Comparer avec l'exercice « plan et droite de $\mathbb{R}^3$ » du TD 10 : la dimension remplace le calcul explicite de la décomposition.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*La fiche Exo7 « Espaces vectoriels de dimension finie » (fic00019) en entier, puis les exercices des fiches « Espaces vectoriels » et « Applications linéaires » qui avaient besoin des bases et de la dimension (gardés depuis le TD 10). Ceux qui utilisent le théorème du rang sont pour le TD 12.*

### Exercice 10 ★
*Exo7, fiche « Dimension finie », exercice 1.*

1. Montrer que $v_1 = (0, 1, 1)$, $v_2 = (1, 0, 1)$, $v_3 = (1, 1, 0)$ forment une base de $\mathbb{R}^3$. Trouver les coordonnées de $w = (1, 1, 1)$ dans cette base.
2. Montrer que $v_1 = (1, 1, 1)$, $v_2 = (-1, 1, 0)$, $v_3 = (1, 0, -1)$ forment une base de $\mathbb{R}^3$. Trouver les coordonnées de $e_1, e_2, e_3$ et de $w = (1, 2, -3)$ dans cette base.
3. Dans $\mathbb{R}^3$, donner un exemple de famille libre qui n'est pas génératrice, et de famille génératrice qui n'est pas libre.

> [!tip]- Indication
> Trois vecteurs dans $\mathbb{R}^3$ : il suffit de prouver qu'ils sont libres. Pour les coordonnées, résous $av_1 + bv_2 + cv_3 = (x, y, z)$ une fois pour toutes, avec $x, y, z$ en paramètres.

> [!success]- Corrigé
> 1. $av_1 + bv_2 + cv_3 = (x, y, z)$ s'écrit $b + c = x$, $a + c = y$, $a + b = z$. En ajoutant les trois, $a + b + c = \frac{x + y + z}{2}$, d'où $a = \frac{-x + y + z}{2}$, $b = \frac{x - y + z}{2}$, $c = \frac{x + y - z}{2}$. Le système a une solution **unique** pour tout $(x, y, z)$ : la famille est génératrice, et libre (seule solution $a = b = c = 0$ pour $(0, 0, 0)$), donc une base. Pour $w$ : coordonnées $\left(\frac12, \frac12, \frac12\right)$.
> 2. Le même calcul donne $e_1 = \frac13(v_1 - v_2 + v_3)$, $e_2 = \frac13(v_1 + 2v_2 + v_3)$, $e_3 = \frac13(v_1 - v_2 - 2v_3)$. Comme $e_1, e_2, e_3 \in \operatorname{Vect}(v_1, v_2, v_3)$, la famille est génératrice ; 3 vecteurs générateurs en dimension 3 : base. Puis $w = e_1 + 2e_2 - 3e_3 = 2v_2 + 3v_3$ : coordonnées $(0, 2, 3)$. Vérification : $2(-1, 1, 0) + 3(1, 0, -1) = (1, 2, -3)$.
> 3. $\big((1, 0, 0), (0, 1, 0)\big)$ est libre mais n'engendre pas $\mathbb{R}^3$ (2 vecteurs $< 3$). $\big(e_1, e_2, e_3, (1, 1, 1)\big)$ engendre $\mathbb{R}^3$ mais est liée (4 vecteurs $> 3$).

> [!warning]- À surveiller
> - Les coordonnées dépendent de l'**ordre** des vecteurs de la base : $(0, 2, 3)$ dans $(v_1, v_2, v_3)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★
*Exo7, fiche « Dimension finie », exercices 2 et 3.*

1. Dans $\mathbb{R}^4$, soit $E = \{(x_1, x_2, x_3, x_4) \mid x_1 + x_2 + x_3 + x_4 = 0\}$. Montrer que $E$ est un sous-espace vectoriel de $\mathbb{R}^4$ et en donner une base.
2. Déterminer pour quelles valeurs de $t \in \mathbb{R}$ les vecteurs $(1, 0, t)$, $(1, 1, t)$, $(t, 0, 1)$ forment une base de $\mathbb{R}^3$.

> [!success]- Corrigé
> 1. Équation linéaire sans second membre : sous-espace. $x_1 = -x_2 - x_3 - x_4$, donc $(x_1, x_2, x_3, x_4) = x_2(-1, 1, 0, 0) + x_3(-1, 0, 1, 0) + x_4(-1, 0, 0, 1)$ : ces trois vecteurs engendrent $E$, et ils sont libres (regarder les coordonnées 2, 3, 4). Base de $E$, et $\dim E = 3$.
> 2. Trois vecteurs dans $\mathbb{R}^3$ : base $\iff$ libres. $a(1, 0, t) + b(1, 1, t) + c(t, 0, 1) = 0$ donne $b = 0$ (deuxième coordonnée), puis $a + tc = 0$ et $at + c = 0$, d'où $a = -tc$ et $(1 - t^2)c = 0$. Si $t \neq \pm1$ : $c = 0$, $a = 0$, **base**. Si $t = 1$ : le premier et le troisième vecteurs sont égaux. Si $t = -1$ : le troisième est l'opposé du premier. **Base si et seulement si $t \neq \pm1$.**

> [!warning]- À surveiller
> - Un hyperplan de $\mathbb{R}^n$ (une équation non triviale) est de dimension $n - 1$ : on paramètre par les $n - 1$ inconnues libres.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Dimension finie », exercice 4.*

1. Montrer que $v_1 = (1, -1, i)$, $v_2 = (-1, i, 1)$, $v_3 = (i, 1, -1)$ forment une base de $\mathbb{C}^3$.
2. Calculer les coordonnées de $v = (1 + i, 1 - i, i)$ dans cette base.

> [!tip]- Indication
> C'est comme dans $\mathbb{R}^3$, mais les coefficients sont complexes. Dans le système, additionne les deux premières équations pour éliminer $a$.

> [!success]- Corrigé
> 1. $av_1 + bv_2 + cv_3 = 0$ s'écrit $a - b + ic = 0$, $-a + ib + c = 0$, $ia + b - c = 0$. La somme des deux premières donne $(i - 1)b + (1 + i)c = 0$, soit $b = -\frac{1 + i}{i - 1}c = ic$ (car $\frac{1 + i}{-1 + i} = -i$). Alors $a = b - ic = 0$, et la troisième équation donne $ic - c = (i - 1)c = 0$, donc $c = 0$ et $b = 0$. Libre, 3 vecteurs dans $\mathbb{C}^3$ (de dimension 3 sur $\mathbb{C}$) : base.
> 2. On résout $av_1 + bv_2 + cv_3 = v$ de la même façon : $a = 0$, $b = \frac{1 - i}{2}$, $c = \frac{1 - 3i}{2}$. Vérification sur la première coordonnée : $-\frac{1 - i}{2} + i\frac{1 - 3i}{2} = \frac{-1 + i + i + 3}{2} = 1 + i$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★
*Exo7, fiche « Dimension finie », exercice 5.*

1. Soit $E = \mathbb{R}_n[X]$. Montrer que toute famille de polynômes $(P_0, P_1, \ldots, P_n)$ avec $\deg P_i = i$ pour tout $i$ est une base de $E$.
2. Écrire $F = 3X - X^2 + 8X^3$ sous la forme $F = a + b(1 - X) + c(X - X^2) + d(X^2 - X^3)$, puis sous la forme $F = \alpha + \beta(1 + X) + \gamma(1 + X + X^2) + \delta(1 + X + X^2 + X^3)$.

> [!tip]- Indication
> 1. Il suffit de montrer que la famille est libre (pourquoi ?). Prends une combinaison linéaire nulle et regarde le coefficient de plus haut degré.
> 2. Identifie les coefficients en commençant par $X^3$.

> [!success]- Corrigé
> 1. La famille a $n + 1$ vecteurs et $\dim \mathbb{R}_n[X] = n + 1$ : il suffit qu'elle soit libre. Soit $\lambda_0P_0 + \cdots + \lambda_nP_n = 0$. Si les $\lambda_i$ n'étaient pas tous nuls, soit $k$ le plus grand indice tel que $\lambda_k \neq 0$ : la combinaison serait de degré exactement $k$ (seul $P_k$ apporte un terme en $X^k$, de coefficient non nul), donc non nulle. Contradiction : tous les $\lambda_i$ sont nuls.
> 2. Coefficient de $X^3$ : $-d = 8$ ; de $X^2$ : $-c + d = -1$ ; de $X$ : $-b + c = 3$ ; constant : $a + b = 0$. D'où $d = -8$, $c = -7$, $b = -10$, $a = 10$. Pour la seconde forme : $\delta = 8$, $\gamma + \delta = -1$, $\beta + \gamma + \delta = 3$, $\alpha + \beta + \gamma + \delta = 0$, d'où $\gamma = -9$, $\beta = 4$, $\alpha = -3$.

> [!warning]- À surveiller
> - Cet argument « degrés échelonnés » resservira souvent (polynômes de Taylor $(X - a)^k$, de Lagrange, de Bernstein en partie 3).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★★
*Exo7, fiche « Dimension finie », exercice 6.*

Soit $E$ un espace vectoriel de dimension finie, et $F, G$ deux sous-espaces de $E$. Montrer la formule de Grassmann :
$$\dim(F + G) = \dim F + \dim G - \dim(F \cap G).$$

> [!tip]- Indication
> Pars d'une base $(e_1, \ldots, e_k)$ de $F \cap G$, complète-la en une base $(e_1, \ldots, e_k, f_1, \ldots, f_\ell)$ de $F$ et en une base $(e_1, \ldots, e_k, g_1, \ldots, g_m)$ de $G$. Montre que $(e_1, \ldots, e_k, f_1, \ldots, f_\ell, g_1, \ldots, g_m)$ est une base de $F + G$.

> [!success]- Corrigé
> Avec les notations de l'indication, $k = \dim(F \cap G)$, $k + \ell = \dim F$ et $k + m = \dim G$. Soit $\mathcal{B} = (e_1, \ldots, e_k, f_1, \ldots, f_\ell, g_1, \ldots, g_m)$.
> - **Génératrice de $F + G$** : $F$ et $G$ sont contenus dans $\operatorname{Vect}(\mathcal{B})$, donc $F + G$ aussi ; et $\operatorname{Vect}(\mathcal{B}) \subset F + G$.
> - **Libre** : soit $\sum a_ie_i + \sum b_jf_j + \sum c_kg_k = 0$. Le vecteur $g = \sum c_kg_k$ est dans $G$, et $g = -\sum a_ie_i - \sum b_jf_j \in F$. Donc $g \in F \cap G$ : $g = \sum d_ie_i$. Alors $\sum c_kg_k - \sum d_ie_i = 0$ est une relation dans la base $(e, g)$ de $G$ : tous les $c_k$ (et $d_i$) sont nuls. Il reste $\sum a_ie_i + \sum b_jf_j = 0$, relation dans la base $(e, f)$ de $F$ : tous les coefficients sont nuls.
> - **Conclusion** : $\dim(F + G) = k + \ell + m = \dim F + \dim G - \dim(F \cap G)$.

> [!warning]- À surveiller
> - Point délicat : ne pas dire « $g_k \notin F$ donc $g = 0$ » (une combinaison de vecteurs hors de $F$ peut être dans $F$) ; il faut passer par $F \cap G$ et la liberté de la base de $G$.
> - Cette preuve est une **démonstration de cours classique** : à savoir refaire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★★
*Exo7, fiche « Dimension finie », exercice 7.*

Dans $\mathbb{R}^4$, on considère $v_1 = (1, 2, 3, 4)$, $v_2 = (1, 1, 1, 3)$, $v_3 = (2, 1, 1, 1)$, $v_4 = (-1, 0, -1, 2)$, $v_5 = (2, 3, 0, 1)$. Soit $F = \operatorname{Vect}(v_1, v_2, v_3)$ et $G = \operatorname{Vect}(v_4, v_5)$. Calculer les dimensions de $F$, $G$, $F \cap G$ et $F + G$. *(Question ajoutée : donner une base de $F \cap G$.)*

> [!tip]- Indication
> Montre que $(v_1, v_2, v_3, v_4)$ est libre (soustrais la deuxième coordonnée de la troisième), puis utilise Grassmann.

> [!success]- Corrigé
> - $\dim G = 2$ ($v_4$, $v_5$ non colinéaires).
> - $(v_1, v_2, v_3, v_4)$ est libre : $av_1 + bv_2 + cv_3 + dv_4 = 0$ donne $a + b + 2c - d = 0$, $2a + b + c = 0$, $3a + b + c - d = 0$, $4a + 3b + c + 2d = 0$. La troisième moins la deuxième donne $d = a$ ; puis $b + 2c = 0$, $2a + b + c = 0$, d'où $c = 2a$, $b = -4a$, et la quatrième devient $6a - 12a + 2a = -4a = 0$. Tout est nul.
> - Donc $\dim F = 3$ (sous-famille libre), et $F + G \supset \operatorname{Vect}(v_1, \ldots, v_4)$, de dimension 4 : $F + G = \mathbb{R}^4$.
> - Grassmann : $\dim(F \cap G) = 3 + 2 - 4 = 1$.
> - En résolvant $av_1 + bv_2 + cv_3 = dv_4 + ev_5$, on trouve $5v_1 - 18v_2 + 14v_3 = -11v_4 + 2v_5 = (15, 6, 11, -20)$. Ce vecteur non nul est une base de la droite $F \cap G$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, fiche « Dimension finie », exercice 8.*

Montrer que tout sous-espace vectoriel $F$ d'un espace vectoriel $E$ de dimension finie $n$ est de dimension finie, et que $\dim F \leqslant n$.

> [!tip]- Indication
> Une famille libre de $F$ est aussi libre dans $E$. Prends une famille libre de $F$ ayant le plus grand nombre possible d'éléments.

> [!success]- Corrigé
> Toute famille libre de $F$ est libre dans $E$, donc a au plus $n$ éléments. On peut donc choisir une famille libre $(u_1, \ldots, u_p)$ de $F$ de cardinal $p$ **maximal** ($p \leqslant n$). Elle engendre $F$ : pour $x \in F$, la famille $(u_1, \ldots, u_p, x)$ a $p + 1$ éléments, donc est liée, avec un coefficient non nul devant $x$ (sinon on aurait une relation non triviale entre les $u_i$) ; donc $x \in \operatorname{Vect}(u_1, \ldots, u_p)$. Ainsi $(u_1, \ldots, u_p)$ est une base de $F$, et $\dim F = p \leqslant n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★
*Exo7, fiche « Espaces vectoriels », exercices 3, 10 et 12 (questions mises de côté au TD 10).*

1. Décrire les sous-espaces vectoriels de $\mathbb{R}$, de $\mathbb{R}^2$ et de $\mathbb{R}^3$.
2. Reprendre avec la dimension : deux droites vectorielles de $\mathbb{R}^3$ ne sont jamais supplémentaires ; deux plans vectoriels non plus ; un plan $P$ et une droite $D$ le sont si et seulement si $D \not\subset P$.
3. Avec $v_1 = (0, 1, -2, 1)$, $v_2 = (1, 0, 2, -1)$, $v_3 = (3, 2, 2, -1)$, $v_4 = (0, 0, 1, 0)$ (on a vu au TD 10 que $v_3 = 2v_1 + 3v_2$) : vrai ou faux ? (a) $\dim\big(\operatorname{Vect}(v_1, v_2) \cap \operatorname{Vect}(v_2, v_3, v_4)\big) = 1$ ; (b) $\operatorname{Vect}(v_1, v_2) + \operatorname{Vect}(v_2, v_3, v_4) = \mathbb{R}^4$.

> [!success]- Corrigé
> 1. Un sous-espace de $\mathbb{R}^n$ a une dimension $d \in \{0, \ldots, n\}$, et une base à $d$ vecteurs. Donc : dans $\mathbb{R}$, $\{0\}$ et $\mathbb{R}$. Dans $\mathbb{R}^2$, $\{0\}$, les droites $\operatorname{Vect}(u)$ ($u \neq 0$) et $\mathbb{R}^2$. Dans $\mathbb{R}^3$, $\{0\}$, les droites, les plans $\operatorname{Vect}(u, v)$ ($u, v$ non colinéaires) et $\mathbb{R}^3$ (un sous-espace de dimension $n$ est l'espace tout entier).
> 2. Deux droites : $\dim(D + D') \leqslant 1 + 1 = 2 < 3$. Deux plans : $\dim(P \cap P') = 2 + 2 - \dim(P + P') \geqslant 4 - 3 = 1$. Plan et droite : $\dim P + \dim D = 3$, donc supplémentaires $\iff P \cap D = \{0\} \iff D \not\subset P$ (l'intersection est un sous-espace de la droite $D$ : $\{0\}$ ou $D$).
> 3. (a) **Faux** : $\operatorname{Vect}(v_1, v_2) = \operatorname{Vect}(v_2, v_3) \subset \operatorname{Vect}(v_2, v_3, v_4)$, donc l'intersection est $\operatorname{Vect}(v_1, v_2)$, de dimension 2. (b) **Faux** : la somme vaut $\operatorname{Vect}(v_1, v_2, v_4)$, engendré par 3 vecteurs, donc de dimension $\leqslant 3 < 4$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★★★
*Exo7, fiche « Espaces vectoriels », exercice 9.*

Pour $\alpha \in \mathbb{R}$, soit $f_\alpha : \mathbb{R} \to \mathbb{R}$, $x \mapsto e^{\alpha x}$. Montrer que la famille $(f_\alpha)_{\alpha \in \mathbb{R}}$ est libre dans $\mathcal{F}(\mathbb{R}, \mathbb{R})$.

> [!tip]- Indication
> Une famille infinie est libre si toutes ses sous-familles **finies** le sont. Prends $\alpha_1 > \alpha_2 > \cdots > \alpha_n$ et $\lambda_1f_{\alpha_1} + \cdots + \lambda_nf_{\alpha_n} = 0$ ; factorise par le terme dominant $e^{\alpha_1x}$ et fais tendre $x$ vers $+\infty$.

> [!success]- Corrigé
> Soient $\alpha_1 > \cdots > \alpha_n$ et $\lambda_1, \ldots, \lambda_n$ tels que $\sum \lambda_ie^{\alpha_ix} = 0$ pour tout $x$. En divisant par $e^{\alpha_1x} > 0$ :
> $$\lambda_1 + \lambda_2e^{(\alpha_2 - \alpha_1)x} + \cdots + \lambda_ne^{(\alpha_n - \alpha_1)x} = 0 \quad \text{pour tout } x.$$
> Pour $i \geqslant 2$, $\alpha_i - \alpha_1 < 0$, donc $e^{(\alpha_i - \alpha_1)x} \to 0$ quand $x \to +\infty$ : à la limite, $\lambda_1 = 0$. On recommence avec les $n - 1$ termes restants : par récurrence, tous les $\lambda_i$ sont nuls. Toute sous-famille finie est libre : la famille est libre.

> [!warning]- À surveiller
> - Conséquence : $\mathcal{F}(\mathbb{R}, \mathbb{R})$ contient une famille libre infinie, donc **n'est pas de dimension finie**.
> - Même méthode (terme dominant) pour $(x \mapsto x^\alpha)$ sur $]0, +\infty[$, ou $(\cos(nx))_n$ avec d'autres outils.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★★★
*Exo7, fiche « Applications linéaires », exercice 2.*

Soit $E$ un espace vectoriel de dimension $n$ et $\varphi$ un endomorphisme de $E$ tel que $\varphi^n = 0$ et $\varphi^{n-1} \neq 0$ (on dit que $\varphi$ est **nilpotent d'indice $n$**). Soit $x \in E$ tel que $\varphi^{n-1}(x) \neq 0$. Montrer que $(x, \varphi(x), \varphi^2(x), \ldots, \varphi^{n-1}(x))$ est une base de $E$.

> [!tip]- Indication
> Prends une combinaison linéaire nulle et applique-lui $\varphi^{n-1}$.

> [!success]- Corrigé
> Il y a $n$ vecteurs en dimension $n$ : il suffit de montrer la liberté. Soit $\lambda_0x + \lambda_1\varphi(x) + \cdots + \lambda_{n-1}\varphi^{n-1}(x) = 0$. En appliquant $\varphi^{n-1}$ : tous les termes $\varphi^{n-1+k}(x)$ avec $k \geqslant 1$ sont nuls (car $\varphi^n = 0$), il reste $\lambda_0\varphi^{n-1}(x) = 0$, donc $\lambda_0 = 0$. En appliquant ensuite $\varphi^{n-2}$ à la relation restante, on obtient $\lambda_1 = 0$, et ainsi de suite : tous les coefficients sont nuls.

> [!warning]- À surveiller
> - Dans cette base, la matrice de $\varphi$ est remplie de $0$ sauf des $1$ juste sous la diagonale : c'est le prototype de matrice nilpotente (TD 12).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★★
*Exo7, fiche « Applications linéaires », exercice 9.*

Soient $E$ et $F$ de dimensions finies et $\varphi : E \to F$ linéaire. Montrer que $\varphi$ est un isomorphisme si et seulement si l'image par $\varphi$ de toute base de $E$ est une base de $F$. En déduire que deux espaces isomorphes ont la même dimension.

> [!tip]- Indication
> Pour $(e_1, \ldots, e_n)$ base de $E$, considère $(\varphi(e_1), \ldots, \varphi(e_n))$ : l'injectivité donne la liberté, la surjectivité donne le caractère générateur (partie 1, exercice 2 et § 2).

> [!success]- Corrigé
> - ($\Rightarrow$) Si $\varphi$ est un isomorphisme et $(e_1, \ldots, e_n)$ une base de $E$ : $\varphi$ injective, donc $(\varphi(e_i))$ est libre ; $\varphi$ surjective, donc $(\varphi(e_i))$ engendre $F$. C'est une base de $F$.
> - ($\Leftarrow$) Soit $(e_i)$ une base de $E$ ; $(\varphi(e_i))$ est une base de $F$. **Surjectivité** : $\operatorname{Im}\varphi$ contient les $\varphi(e_i)$, qui engendrent $F$. **Injectivité** : si $\varphi\left(\sum \lambda_ie_i\right) = \sum \lambda_i\varphi(e_i) = 0$, alors tous les $\lambda_i$ sont nuls par liberté, donc $\operatorname{Ker}\varphi = \{0\}$.
> - Un isomorphisme envoie une base de $E$ ($n$ vecteurs) sur une base de $F$ : $\dim F = n = \dim E$.

> [!warning]- À surveiller
> - C'est cet exercice qui permet de conclure « $\theta$ est un isomorphisme de $E_a$ sur $\mathbb{R}^3$, donc $\dim E_a = 3$ » dans l'annale 2021 (partie 3).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Les questions des annales du TD 10 qui demandaient la dimension, puis la structure des quaternions (2019).*

**CAPES 2021, épreuve 2, problème 1 : fin de la partie D.** Sujet : [[20 - Annales PDF/2021 - Épreuve 2.pdf|2021, épreuve 2]], page 3. Rappel du TD 10 : $E_a$ est l'ensemble des suites vérifiant $u_{n+3} = (a + 3)u_{n+2} - (3a + 2)u_{n+1} + 2au_n$ ; on a montré que $E_a$ est un sous-espace de $\mathbb{R}^{\mathbb{N}}$, que $\theta : u \mapsto (u_2, u_1, u_0)$ est un isomorphisme de $E_a$ sur $\mathbb{R}^3$, que $E_0 = \operatorname{Vect}\big((e_n), (2^n), (1)\big)$ (avec $e_0 = 1$, $e_n = 0$ sinon) et que $E_3 = \operatorname{Vect}\big((1), (2^n), (3^n)\big)$.

### Exercice 21 ★★ (annale 2021, questions XIV.3 et XV)
1. *(XIV.3)* En déduire la dimension de l'espace vectoriel $E_a$.
2. *(XV)* En prenant appui sur les parties précédentes, déterminer une base de $E_0$ et une base de $E_3$.

> [!success]- Corrigé
> 1. $\theta$ est un isomorphisme de $E_a$ sur $\mathbb{R}^3$, donc $\dim E_a = \dim \mathbb{R}^3 = 3$ (partie 2, dernier exercice).
> 2. $\big((e_n), (2^n), (1)\big)$ engendre $E_0$, qui est de dimension 3 : 3 vecteurs générateurs en dimension 3, c'est une **base** de $E_0$. De même, $\big((1), (2^n), (3^n)\big)$ est une base de $E_3$.

> [!warning]- À surveiller
> - Sans la dimension, il faudrait prouver la liberté à la main (par exemple en regardant les trois premiers termes). La dimension évite ce calcul.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session normale), épreuve 1, problème 2, fin de la partie A : wronskien.** Sujet : [[20 - Annales PDF/2014 normale - Épreuve 1.pdf|2014 normale, épreuve 1]], pages 3-4. Rappel du TD 10 : pour l'équation $(E_H) : y'' + a(t)y' + b(t)y = 0$ sur $I$ ($a, b$ continues), $\mathrm{Sol}(E_H)$ est un sous-espace de $\mathcal{C}^2(I, \mathbb{R})$ et, grâce au théorème de Cauchy-Lipschitz, $\varphi_{t_0} : y \mapsto (y(t_0), y'(t_0))$ est un isomorphisme de $\mathrm{Sol}(E_H)$ sur $\mathbb{R}^2$.

### Exercice 22 ★★★ (annale 2014, questions A.3 à A.5)
1. *(A.3)* En déduire que $\mathrm{Sol}(E_H)$ est un sous-espace vectoriel de $\mathcal{C}^2(I, \mathbb{R})$ de dimension 2.
2. *(A.4)* Soit $(y_1, y_2)$ une base de $\mathrm{Sol}(E_H)$ et $p$ une solution particulière de $(E) : y'' + a(t)y' + b(t)y = c(t)$. Démontrer que les solutions de $(E)$ sont les fonctions $y = \alpha_1y_1 + \alpha_2y_2 + p$, avec $(\alpha_1, \alpha_2) \in \mathbb{R}^2$.
3. *(A.5)* Soient $y_1, y_2$ deux solutions de $(E_H)$, et $w(t) = y_1(t)y'_2(t) - y'_1(t)y_2(t)$ (le **wronskien**).
   - (3.1) Démontrer que $w$ est dérivable sur $I$ et que $w' + a(t)w = 0$.
   - (3.2) En déduire que les deux propriétés suivantes sont équivalentes : $w$ est identiquement nulle ; $w$ s'annule au moins une fois.
   - (3.3) On veut montrer que si $(y_1, y_2)$ est une base de $\mathrm{Sol}(E_H)$, alors $w$ ne s'annule pas sur $I$. Par contraposée, on suppose $w = 0$ ; si $y_1$ est la fonction nulle la famille est liée, sinon on prend $t_0 \in I$ tel que $y_1(t_0) \neq 0$, et on pose $z = y_1(t_0)y_2 - y_2(t_0)y_1$. Démontrer que $z$ est solution de $(E_H)$ avec $z(t_0) = z'(t_0) = 0$, en déduire que $(y_1, y_2)$ est liée, et conclure.

> [!tip]- Indication
> 3.2. Si $A$ est une primitive de $a$ sur $I$, dérive $t \mapsto w(t)e^{A(t)}$.

> [!success]- Corrigé
> 1. Un isomorphisme conserve la dimension : $\dim \mathrm{Sol}(E_H) = \dim \mathbb{R}^2 = 2$.
> 2. Par le TD 10, $y \in \mathrm{Sol}(E) \iff y - p \in \mathrm{Sol}(E_H)$, et comme $(y_1, y_2)$ est une base, $y - p \in \mathrm{Sol}(E_H) \iff y - p = \alpha_1y_1 + \alpha_2y_2$ pour un $(\alpha_1, \alpha_2) \in \mathbb{R}^2$.
> 3. 
>    1. $w$ est dérivable (produits de fonctions $\mathcal{C}^2$), et $w' = y'_1y'_2 + y_1y''_2 - y''_1y_2 - y'_1y'_2 = y_1y''_2 - y''_1y_2$. Avec $y''_i = -ay'_i - by_i$ : $w' = y_1(-ay'_2 - by_2) - (-ay'_1 - by_1)y_2 = -a(y_1y'_2 - y'_1y_2) = -aw$.
>    2. $(we^A)' = (w' + aw)e^A = 0$ sur l'intervalle $I$, donc $w(t)e^{A(t)}$ est constante : $w(t) = w(t_0)e^{A(t_0) - A(t)}$. Si $w(t_0) = 0$ pour un $t_0$, alors $w = 0$ partout ; la réciproque est évidente.
>    3. $z$ est une combinaison linéaire de solutions, donc $z \in \mathrm{Sol}(E_H)$. $z(t_0) = y_1(t_0)y_2(t_0) - y_2(t_0)y_1(t_0) = 0$ et $z'(t_0) = y_1(t_0)y'_2(t_0) - y_2(t_0)y'_1(t_0) = w(t_0) = 0$. Par unicité dans Cauchy-Lipschitz, $z = 0$ : $y_1(t_0)y_2 - y_2(t_0)y_1 = 0$ avec $y_1(t_0) \neq 0$, relation non triviale, donc $(y_1, y_2)$ est liée. Par contraposée : si $(y_1, y_2)$ est une base, $w$ n'est pas identiquement nulle, donc (question 3.2) ne s'annule jamais.

> [!warning]- À surveiller
> - Le wronskien est un « déterminant » $\begin{vmatrix} y_1 & y_2 \\ y'_1 & y'_2 \end{vmatrix}$ : une base de solutions correspond à un déterminant qui ne s'annule pas (même idée qu'au chapitre 13).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2020, épreuve 1, problème 2, fin de la question VII : polynômes de Bernstein.** Sujet : [[20 - Annales PDF/2020 - Épreuve 1.pdf|2020, épreuve 1]], page 5. Rappel du TD 10 : $B_{n,k} = \binom nk X^k(1 - X)^{n-k}$, et $\Phi_n$, $\Psi_n$ sont des endomorphismes de $\mathbb{R}_n[X]$ avec $\Phi_n(B_{n,k}) = kB_{n,k}$ et $\Psi_n(P) = \sum_{k=0}^n P\left(\frac kn\right)B_{n,k}$. La partie « $\Phi_n$ est diagonalisable » sera traitée en réduction.

### Exercice 23 ★★★ (annale 2020, questions VII.3 et VII.4)
1. *(VII.3, adaptée)* Démontrer que $(B_{n,0}, B_{n,1}, \ldots, B_{n,n})$ est une base de $\mathbb{R}_n[X]$.
2. *(VII.4, seconde moitié)* Démontrer que $\Psi_n$ est bijectif.

> [!tip]- Indication
> 1. Le terme de plus **bas** degré de $B_{n,k}$ est $\binom nk X^k$ : c'est l'argument des degrés échelonnés « à l'envers ».
> 2. Injectivité : coordonnées dans la base des $B_{n,k}$, puis racines. Surjectivité : interpolation de Lagrange (TD 5).

> [!success]- Corrigé
> 1. Il y a $n + 1$ polynômes dans $\mathbb{R}_n[X]$, de dimension $n + 1$ : il suffit de prouver la liberté. Soit $\sum \lambda_kB_{n,k} = 0$ avec des $\lambda_k$ non tous nuls ; soit $k_0$ le plus petit indice tel que $\lambda_{k_0} \neq 0$. Les $B_{n,k}$ avec $k > k_0$ sont multiples de $X^{k_0+1}$, donc le coefficient de $X^{k_0}$ dans la somme est $\lambda_{k_0}\binom{n}{k_0} \neq 0$ : contradiction. La famille est libre, c'est une base.
> 2. **Injectivité** : si $\Psi_n(P) = 0$, les coordonnées de $\Psi_n(P)$ dans la base des $B_{n,k}$ sont nulles : $P\left(\frac kn\right) = 0$ pour $k = 0, \ldots, n$. Ainsi $P$, de degré $\leqslant n$, a $n + 1$ racines distinctes : $P = 0$. **Surjectivité** : soit $Q = \sum c_kB_{n,k} \in \mathbb{R}_n[X]$ ; l'interpolation de Lagrange fournit $P \in \mathbb{R}_n[X]$ tel que $P\left(\frac kn\right) = c_k$ pour tout $k$, et alors $\Psi_n(P) = Q$.

> [!warning]- À surveiller
> - Au TD 12, le théorème du rang dira qu'**en dimension finie, un endomorphisme injectif est automatiquement bijectif** : la surjectivité deviendra gratuite.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2019, épreuve 1, problème 1, partie C : structure des quaternions.** Sujet : [[20 - Annales PDF/2019 - Épreuve 1.pdf|2019, épreuve 1]], pages 2-3. La partie A de ce problème est dans les TD 3 et 6.

Pour $a, b \in \mathbb{C}$, on note $M(a, b) = \begin{pmatrix} a & -\overline{b} \\ b & \overline{a} \end{pmatrix}$. Une telle matrice est appelée un **quaternion**. On pose $E = M(1, 0)$, $I = M(i, 0)$, $J = M(0, 1)$, $K = M(0, i)$ (attention : $I$ n'est pas la matrice identité $I_2 = E$), et $\mathbb{H} = \{M(a, b) \mid (a, b) \in \mathbb{C}^2\}$.

### Exercice 24 ★★★ (annale 2019, partie C)
1. *(VIII.1)* Donner sans justification une base du $\mathbb{C}$-espace vectoriel $\mathcal{M}_2(\mathbb{C})$, puis une base du $\mathbb{R}$-espace vectoriel $\mathcal{M}_2(\mathbb{C})$.
2. *(VIII.2)* Montrer que $\mathbb{H}$ est un sous-espace vectoriel du $\mathbb{R}$-espace vectoriel $\mathcal{M}_2(\mathbb{C})$, dont une base est $(E, I, J, K)$. *(En conséquence, tout quaternion s'écrit de manière unique $q = xE + yI + zJ + tK$ avec $x, y, z, t \in \mathbb{R}$.)*
3. *(VIII.3)* Calculer $M(a, b)M(a', b')$. En déduire que $\mathbb{H}$ est stable par produit.
4. *(IX)* Calculer les produits deux à deux de $E, I, J, K$ (tableau à double entrée). La multiplication dans $\mathbb{H}$ est-elle commutative ?
5. *(X)* Montrer que tout quaternion $q = M(a, b)$ avec $(a, b) \neq (0, 0)$ est inversible, d'inverse un quaternion.
6. *(XI)* Montrer que $\{q \in \mathbb{H} \mid \forall r \in \mathbb{H},\ qr = rq\} = \{xE \mid x \in \mathbb{R}\}$.

> [!tip]- Indication
> 2. Écris $a = x + iy$ et $b = z + it$ et calcule $xE + yI + zJ + tK$.
> 6. Il suffit d'écrire que $q$ commute avec $I$ et avec $J$, et d'utiliser le tableau.

> [!success]- Corrigé
> 1. Sur $\mathbb{C}$ : $(E_{11}, E_{12}, E_{21}, E_{22})$, dimension 4. Sur $\mathbb{R}$ : $(E_{11}, E_{12}, E_{21}, E_{22}, iE_{11}, iE_{12}, iE_{21}, iE_{22})$, dimension 8 (chaque coefficient complexe compte pour deux réels).
> 2. $I = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $K = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$. Pour $a = x + iy$ et $b = z + it$ :
>    $$xE + yI + zJ + tK = \begin{pmatrix} x + iy & -z + it \\ z + it & x - iy \end{pmatrix} = M(a, b).$$
>    Donc $\mathbb{H} = \operatorname{Vect}_{\mathbb{R}}(E, I, J, K)$ : c'est un sous-espace du $\mathbb{R}$-espace vectoriel $\mathcal{M}_2(\mathbb{C})$, engendré par $(E, I, J, K)$. Liberté : si $xE + yI + zJ + tK = 0$, alors $M(a, b) = 0$, donc $a = b = 0$, donc $x = y = z = t = 0$. C'est une base, et $\dim_{\mathbb{R}}\mathbb{H} = 4$.
> 3. Le calcul donne $M(a, b)M(a', b') = \begin{pmatrix} aa' - \overline{b}b' & -a\overline{b'} - \overline{b}\,\overline{a'} \\ ba' + \overline{a}b' & -b\overline{b'} + \overline{a}\,\overline{a'} \end{pmatrix} = M(aa' - \overline{b}b',\ ba' + \overline{a}b')$ (vérifier que les coefficients de la seconde colonne sont bien $-\overline{\beta}$ et $\overline{\alpha}$ pour $\alpha = aa' - \overline{b}b'$ et $\beta = ba' + \overline{a}b'$). Donc $\mathbb{H}$ est stable par produit.
> 4. $E$ est neutre, $I^2 = J^2 = K^2 = -E$, et (ligne $\times$ colonne)
>
> | $\times$ | $I$ | $J$ | $K$ |
> |---|---|---|---|
> | $I$ | $-E$ | $-K$ | $J$ |
> | $J$ | $K$ | $-E$ | $-I$ |
> | $K$ | $-J$ | $I$ | $-E$ |
>
> **Pas commutative** : $IJ = -K \neq K = JI$.
> 5. $\det M(a, b) = a\overline{a} + b\overline{b} = |a|^2 + |b|^2 > 0$, donc $q$ est inversible, et $q^{-1} = \frac{1}{|a|^2 + |b|^2}\begin{pmatrix} \overline{a} & \overline{b} \\ -b & a \end{pmatrix} = M\left(\frac{\overline{a}}{|a|^2 + |b|^2}, \frac{-b}{|a|^2 + |b|^2}\right) \in \mathbb{H}$.
> 6. Les $xE$ commutent avec tout. Inversement, soit $q = xE + yI + zJ + tK$ qui commute avec tout quaternion. Avec le tableau : $qI - Iq = z(JI - IJ) + t(KI - IK) = 2zK - 2tJ$, nul seulement si $z = t = 0$ (liberté) ; $qJ - Jq = y(IJ - JI) + t(KJ - JK) = -2yK + 2tI$, d'où $y = 0$. Donc $q = xE$.

> [!warning]- À surveiller
> - Bien distinguer $\dim_{\mathbb{C}}\mathcal{M}_2(\mathbb{C}) = 4$ et $\dim_{\mathbb{R}}\mathcal{M}_2(\mathbb{C}) = 8$ : la dimension dépend du **corps** des scalaires. $\mathbb{H}$ n'est d'ailleurs **pas** un sous-espace du $\mathbb{C}$-espace vectoriel ($iJ \notin \mathbb{H}$).
> - Avec ce choix de matrices, $IJ = -K$ (et non $K$ comme dans la convention de Hamilton) : ne pas « corriger » le sujet, calculer.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
