---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 9"
---

# TD 9 — L'espace vectoriel ℝⁿ

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 10, TD 11, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/02 - Espaces vectoriels et sous-espaces|Espaces vectoriels]] · [[15 - Notes de cours/01 - Algèbre linéaire/05 - Applications linéaires et rang|Applications linéaires]] · livre Exo7 Algèbre, chapitre 9.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Vecteurs de $\mathbb{R}^n$** : $u = (u_1, \ldots, u_n)$, écrit en colonne ; somme et produit par un réel coordonnée par coordonnée ; un vecteur colonne est une matrice $n \times 1$. Produit scalaire $\langle u \mid v\rangle = u_1v_1 + \cdots + u_nv_n = u^Tv$.
>
> **Application linéaire** $f : \mathbb{R}^p \to \mathbb{R}^n$ : il existe une matrice $A \in \mathcal{M}_{n,p}(\mathbb{R})$ telle que $f(X) = AX$ pour tout $X$. Caractérisation (théorème 4) : $f$ est linéaire $\iff$ $f(u + v) = f(u) + f(v)$ et $f(\lambda u) = \lambda f(u)$. En particulier $f(0) = 0$.
> - **Les colonnes de $A$ sont les images des vecteurs de la base canonique** : la $j$-ème colonne est $f(e_j)$.
> - Attention à la taille : $A$ a $n$ lignes (arrivée) et $p$ colonnes (départ).
>
> **Composition** : la matrice de $g \circ f$ est le produit $BA$ (matrice de $g$ fois matrice de $f$, dans cet ordre). **Bijection** : $f : \mathbb{R}^n \to \mathbb{R}^n$ est bijective $\iff$ $A$ est inversible, et la matrice de $f^{-1}$ est $A^{-1}$.
>
> **Matrices de référence** : rotation d'angle $\theta$ du plan $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ ; réflexion d'axe $(Ox)$ $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ ; projection orthogonale sur $(Ox)$ $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ ; homothétie de rapport $k$ : $kI_n$.

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 9 d'Exo7, avec des corrigés rédigés pour toi.*

**§ 1 — Vecteurs de ℝⁿ**

### Exercice 1 ★
*Exo7, chapitre 9, mini-exercices du § 1, n° 1 et 2.*

Faire un dessin pour chacune des 8 propriétés qui font de $\mathbb{R}^2$ un espace vectoriel. Faire la même chose pour $\mathbb{R}^3$.

> [!success]- Corrigé
> Les 8 propriétés (théorème 1) et leur dessin :
> 1. $u + v = v + u$ : les deux chemins (d'abord $u$ puis $v$, ou l'inverse) arrivent au même sommet du **parallélogramme** construit sur $u$ et $v$.
> 2. $u + (v + w) = (u + v) + w$ : enchaîner trois flèches bout à bout, le point d'arrivée ne dépend pas de la façon de les regrouper.
> 3. $u + 0 = u$ : ajouter la flèche nulle ne déplace rien.
> 4. $u + (-u) = 0$ : la flèche opposée (même longueur, sens contraire) ramène au départ.
> 5. $1 \cdot u = u$.
> 6. $\lambda(\mu u) = (\lambda\mu)u$ : agrandir deux fois de suite revient à agrandir une fois par le produit des rapports.
> 7. $\lambda(u + v) = \lambda u + \lambda v$ : agrandir tout le parallélogramme (théorème de Thalès).
> 8. $(\lambda + \mu)u = \lambda u + \mu u$ : sur la droite portée par $u$, les longueurs s'ajoutent.
>
> Dans $\mathbb{R}^3$, mêmes dessins, en perspective (le parallélogramme est dans le plan contenant $u$ et $v$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, chapitre 9, mini-exercices du § 1, n° 3 et 4.*

1. Montrer que le produit scalaire vérifie $\langle u \mid v\rangle = \langle v \mid u\rangle$, $\langle u + v \mid w\rangle = \langle u \mid w\rangle + \langle v \mid w\rangle$ et $\langle \lambda u \mid v\rangle = \lambda\langle u \mid v\rangle$, pour tous $u, v, w \in \mathbb{R}^n$ et $\lambda \in \mathbb{R}$.
2. Soit $u \in \mathbb{R}^n$. Montrer que $\langle u \mid u\rangle \geqslant 0$, et que $\langle u \mid u\rangle = 0$ si et seulement si $u$ est le vecteur nul.

> [!success]- Corrigé
> 1. $\langle u \mid v\rangle = \sum_i u_iv_i = \sum_i v_iu_i = \langle v \mid u\rangle$ ; $\langle u + v \mid w\rangle = \sum_i (u_i + v_i)w_i = \sum_i u_iw_i + \sum_i v_iw_i$ ; $\langle \lambda u \mid v\rangle = \sum_i \lambda u_iv_i = \lambda\sum_i u_iv_i$.
> 2. $\langle u \mid u\rangle = u_1^2 + \cdots + u_n^2 \geqslant 0$, somme de carrés de réels. Elle est nulle si et seulement si chaque $u_i^2 = 0$, c'est-à-dire $u = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Exemples d'applications linéaires**

### Exercice 3 ★★
*Exo7, chapitre 9, mini-exercices du § 2, n° 1.*

Soit $A = \begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix}$ et soit $f$ l'application linéaire associée. Calculer et dessiner l'image par $f$ de $\binom10$, puis $\binom01$, et plus généralement de $\binom xy$. Dessiner l'image par $f$ du carré de sommets $\binom00, \binom10, \binom11, \binom01$. Dessiner l'image par $f$ du cercle inscrit dans ce carré.

> [!success]- Corrigé
> $f\binom10 = \binom11$ (première colonne), $f\binom01 = \binom23$ (deuxième colonne), et $f\binom xy = \binom{x + 2y}{x + 3y}$.
> Le carré a pour image le **parallélogramme** de sommets $\binom00, \binom11, \binom34, \binom23$ (une application linéaire envoie les segments sur des segments, et $f\binom11 = \binom11 + \binom23$).
> Le cercle inscrit (centre $\binom{1/2}{1/2}$, rayon $\frac12$) a pour image une **ellipse** de centre $f\binom{1/2}{1/2} = \binom{3/2}{2}$, inscrite dans le parallélogramme (tangente à ses quatre côtés en leurs milieux, images des points de contact du cercle).

> [!warning]- À surveiller
> - Réflexe : les **colonnes** de $A$ sont les images de $e_1$ et $e_2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★
*Exo7, chapitre 9, mini-exercices du § 2, n° 2.*

Soit $A = \begin{pmatrix} 1 & 2 & -1 \\ 0 & 1 & 0 \\ 2 & 1 & 1 \end{pmatrix}$ et soit $f$ l'application linéaire associée. Calculer l'image par $f$ de $e_1, e_2, e_3$ (vecteurs de la base canonique) et plus généralement de $(x, y, z)$.

> [!success]- Corrigé
> $f(e_1) = (1, 0, 2)$, $f(e_2) = (2, 1, 1)$, $f(e_3) = (-1, 0, 1)$ (les colonnes de $A$), et
> $$f(x, y, z) = (x + 2y - z,\ y,\ 2x + y + z).$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exo7, chapitre 9, mini-exercices du § 2, n° 3, 4 et 5.*

1. Écrire la matrice de la rotation du plan d'angle $\frac\pi4$ centrée à l'origine. Idem dans l'espace avec la rotation d'angle $\frac\pi4$ d'axe $(Ox)$.
2. Écrire la matrice de la réflexion du plan par rapport à la droite $(y = -x)$. Idem dans l'espace avec la réflexion par rapport au plan d'équation $(y = -x)$.
3. Écrire la matrice de la projection orthogonale de l'espace sur l'axe $(Oy)$.

> [!tip]- Indication
> Calcule les images des vecteurs de la base canonique, et range-les en colonnes.

> [!success]- Corrigé
> 1. Plan : $\frac{\sqrt2}{2}\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$. Espace, axe $(Ox)$ : $e_1$ est fixe et le plan $(Oyz)$ tourne : $\begin{pmatrix} 1 & 0 & 0 \\ 0 & \frac{\sqrt2}{2} & -\frac{\sqrt2}{2} \\ 0 & \frac{\sqrt2}{2} & \frac{\sqrt2}{2} \end{pmatrix}$.
> 2. La réflexion d'axe $y = -x$ envoie $(x, y)$ sur $(-y, -x)$ ($e_1 \mapsto -e_2$, $e_2 \mapsto -e_1$) : $\begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$. Dans l'espace, le plan $y = -x$ contient l'axe $(Oz)$ : $\begin{pmatrix} 0 & -1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$.
> 3. $(x, y, z) \mapsto (0, y, 0)$ : $\begin{pmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}$.

> [!warning]- À surveiller
> - Vérifier sur un vecteur : la réflexion doit fixer les points de son axe, par exemple $(1, -1) \mapsto (1, -1)$ ✓.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Propriétés des applications linéaires**

### Exercice 6 ★★
*Exo7, chapitre 9, mini-exercices du § 3, n° 1.*

Soit $f$ la réflexion du plan par rapport à l'axe $(Ox)$ et soit $g$ la rotation d'angle $\frac{2\pi}{3}$ centrée à l'origine. Calculer la matrice de $f \circ g$ de deux façons différentes (produit de matrices et image de la base canonique). Cette matrice est-elle inversible ? Si oui, calculer l'inverse. Interprétation géométrique. Même question avec $g \circ f$.

> [!success]- Corrigé
> $F = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $G = \begin{pmatrix} -\frac12 & -\frac{\sqrt3}{2} \\ \frac{\sqrt3}{2} & -\frac12 \end{pmatrix}$.
> - **$f \circ g$** : $FG = \begin{pmatrix} -\frac12 & -\frac{\sqrt3}{2} \\ -\frac{\sqrt3}{2} & \frac12 \end{pmatrix}$. Par la base : $g(e_1) = \left(-\frac12, \frac{\sqrt3}{2}\right)$ puis $f$ change le signe de la seconde coordonnée : $\left(-\frac12, -\frac{\sqrt3}{2}\right)$, première colonne ✓ ; de même pour $e_2$.
> - $(FG)^2 = I_2$ : inversible, **égale à son inverse**. C'est la matrice $\begin{pmatrix} \cos 2\alpha & \sin 2\alpha \\ \sin 2\alpha & -\cos 2\alpha \end{pmatrix}$ d'une **réflexion** d'axe la droite d'angle $\alpha$, avec $2\alpha = -\frac{2\pi}{3}$ : l'axe est la droite passant par $O$ d'angle $-\frac\pi3$.
> - **$g \circ f$** : $GF = \begin{pmatrix} -\frac12 & \frac{\sqrt3}{2} \\ \frac{\sqrt3}{2} & \frac12 \end{pmatrix}$, aussi sa propre inverse : réflexion d'axe la droite d'angle $\frac\pi3$. Et $f \circ g \neq g \circ f$.

> [!warning]- À surveiller
> - La matrice de $f \circ g$ est $FG$ (celle de $f$ **à gauche**) : on applique $g$ d'abord.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, chapitre 9, mini-exercices du § 3, n° 2.*

Soit $f$ la projection orthogonale de l'espace sur le plan $(Oxz)$ et soit $g$ la rotation d'angle $\frac\pi2$ d'axe $(Oy)$. Calculer la matrice de $f \circ g$ de deux façons différentes. Cette matrice est-elle inversible ? Interprétation géométrique. Même question avec $g \circ f$.

> [!success]- Corrigé
> $P = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ et, pour la rotation d'axe $(Oy)$ (qui fixe $e_2$, envoie $e_3$ sur $e_1$ et $e_1$ sur $-e_3$) : $G = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{pmatrix}$.
> $$PG = GP = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ -1 & 0 & 0 \end{pmatrix}.$$
> **Non inversible** (une ligne nulle) : la projection écrase la direction $(Oy)$. Géométriquement : on projette sur le plan $(Oxz)$ puis on tourne d'un quart de tour dans ce plan (ou l'inverse : ici les deux commutent, car la rotation se fait autour de l'axe orthogonal au plan de projection).
> *(Le sens de rotation dépend de la convention d'orientation ; avec l'autre sens, $G$ a ses coefficients $\pm1$ échangés de signe, et les conclusions sont les mêmes.)*

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*Les exercices 1 et 7 de la fiche Exo7 « Applications linéaires » (fic00018), reformulés avec les outils du chapitre 9 (la suite de la fiche, avec noyau, image et rang, est dans le TD 10), puis des exercices classiques rédigés pour toi.*

### Exercice 8 ★
*Exo7, fiche « Applications linéaires », exercice 1.*

Déterminer si les applications $f_i$ suivantes sont linéaires :
- $f_1 : \mathbb{R}^2 \to \mathbb{R}^2$, $f_1(x, y) = (2x + y,\ x - y)$ ;
- $f_2 : \mathbb{R}^3 \to \mathbb{R}^3$, $f_2(x, y, z) = (xy,\ x,\ y)$ ;
- $f_3 : \mathbb{R}^3 \to \mathbb{R}^3$, $f_3(x, y, z) = (2x + y + z,\ y - z,\ x + y)$ ;
- $f_4 : \mathbb{R}^2 \to \mathbb{R}^4$, $f_4(x, y) = (y,\ 0,\ x - 7y,\ x + y)$.

> [!tip]- Indication
> Une seule n'est pas linéaire. Pour les autres, trouve la matrice.

> [!success]- Corrigé
> - $f_1$, $f_3$, $f_4$ sont **linéaires** : chaque coordonnée de l'image est une combinaison linéaire des variables, donc $f(X) = AX$ avec
> $$A_1 = \begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}, \qquad A_3 = \begin{pmatrix} 2 & 1 & 1 \\ 0 & 1 & -1 \\ 1 & 1 & 0 \end{pmatrix}, \qquad A_4 = \begin{pmatrix} 0 & 1 \\ 0 & 0 \\ 1 & -7 \\ 1 & 1 \end{pmatrix}.$$
> - $f_2$ **n'est pas linéaire** : $f_2(2, 2, 0) = (4, 2, 2)$ alors que $2f_2(1, 1, 0) = (2, 2, 2)$, donc $f_2(2u) \neq 2f_2(u)$ pour $u = (1, 1, 0)$.

> [!warning]- À surveiller
> - Pour montrer la non-linéarité, **un** contre-exemple numérique vérifié suffit.
> - $A_4$ est $4 \times 2$ : $4$ lignes (arrivée $\mathbb{R}^4$), $2$ colonnes (départ $\mathbb{R}^2$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*D'après Exo7, fiche « Applications linéaires », exercice 7.*

Les applications $f_1, f_3, f_4$ de l'exercice précédent sont-elles injectives ? surjectives ? bijectives ? *(On utilisera : $f$ linéaire est injective $\iff$ « $f(X) = 0 \Rightarrow X = 0$ » ; $f : \mathbb{R}^n \to \mathbb{R}^n$ est bijective $\iff$ sa matrice est inversible.)*

> [!tip]- Indication
> Pour l'injectivité : si $f(X) = f(Y)$, alors $f(X - Y) = 0$ par linéarité.

> [!success]- Corrigé
> - $f_1$ : $\det A_1 = -2 - 1 = -3 \neq 0$, $A_1$ inversible : **bijective**.
> - $f_3$ : $A_3$ n'est pas inversible : sa troisième colonne $(1, -1, 0)$ est la première moins la deuxième. Concrètement $f_3(-1, 1, 1) = (0, 0, 0)$ : **pas injective**. **Pas surjective** non plus : toutes les images $(X, Y, Z)$ vérifient $-X - Y + 2Z = 0$ (vrai pour les trois colonnes, donc pour leurs combinaisons), donc $(0, 0, 1)$ n'est pas atteint.
> - $f_4$ : $f_4(x, y) = 0$ donne $y = 0$ puis $x = 0$ : **injective**. **Pas surjective** : la deuxième coordonnée d'une image est toujours $0$, donc $(0, 1, 0, 0)$ n'est pas atteint. Pas bijective.

> [!warning]- À surveiller
> - Une application linéaire de $\mathbb{R}^2$ dans $\mathbb{R}^4$ ne peut pas être surjective (« pas assez de place » au départ) : tu le démontreras proprement avec le théorème du rang (TD 11).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exercice classique (rédigé pour toi).*

Déterminer la matrice de l'application linéaire $f : \mathbb{R}^2 \to \mathbb{R}^2$ telle que $f(1, 1) = (3, 1)$ et $f(1, -1) = (1, -1)$.

> [!tip]- Indication
> Exprime $e_1$ et $e_2$ à l'aide de $(1, 1)$ et $(1, -1)$, puis utilise la linéarité.

> [!success]- Corrigé
> $e_1 = \frac12\big((1, 1) + (1, -1)\big)$ et $e_2 = \frac12\big((1, 1) - (1, -1)\big)$. Par linéarité : $f(e_1) = \frac12\big((3, 1) + (1, -1)\big) = (2, 0)$ et $f(e_2) = \frac12\big((3, 1) - (1, -1)\big) = (1, 1)$. Donc
> $$A = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}.$$
> Vérification : $A\binom11 = \binom31$ ✓ et $A\binom{1}{-1} = \binom{1}{-1}$ ✓.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★★
*Exercice classique (rédigé pour toi).*

1. Écrire la matrice $P$ de la projection orthogonale du plan sur la droite $D$ d'équation $y = x$, et la matrice $S$ de la réflexion d'axe $D$. Vérifier que $P^2 = P$ et $S^2 = I_2$.
2. Les applications suivantes sont-elles linéaires ? $g(x, y) = (x + 1, y)$ ; $h(x, y) = (x^2, y)$ ; $k(x, y) = (3y, x - y)$.

> [!tip]- Indication
> 1. Le projeté de $M = (x, y)$ sur $D$ est le point de $D$ le plus proche : $\left(\frac{x + y}{2}, \frac{x + y}{2}\right)$. Le symétrique est $2 \times$ projeté $- M$.

> [!success]- Corrigé
> 1. $P\binom xy = \binom{(x + y)/2}{(x + y)/2}$, donc $P = \frac12\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ ; $S = 2P - I_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ ($(x, y) \mapsto (y, x)$). On calcule $P^2 = \frac14\begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix} = P$ (projeter deux fois = projeter une fois) et $S^2 = I_2$ (le symétrique du symétrique est le point de départ).
> 2. $g$ **non** : $g(0, 0) = (1, 0) \neq (0, 0)$. $h$ **non** : $h(2, 0) = (4, 0) \neq 2h(1, 0) = (2, 0)$. $k$ **oui**, de matrice $\begin{pmatrix} 0 & 3 \\ 1 & -1 \end{pmatrix}$.

> [!warning]- À surveiller
> - Test rapide : une application linéaire envoie $0$ sur $0$. Si ce n'est pas le cas, elle n'est pas linéaire (mais $f(0) = 0$ ne suffit pas à prouver la linéarité).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exercice classique (rédigé pour toi).*

On note $R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ la matrice de la rotation d'angle $\theta$.
1. Montrer que $R_\theta R_\varphi = R_{\theta + \varphi}$. En déduire $R_\theta^{-1}$.
2. Calculer $R_{\pi/3}^3$ et l'interpréter.
3. Une réflexion $S$ et une rotation commutent-elles en général ? (Calculer $SR_\theta$ et $R_\theta S$ pour $S = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.)

> [!success]- Corrigé
> 1. Par les formules d'addition, $R_\theta R_\varphi = \begin{pmatrix} \cos(\theta + \varphi) & -\sin(\theta + \varphi) \\ \sin(\theta + \varphi) & \cos(\theta + \varphi) \end{pmatrix} = R_{\theta + \varphi}$ (composer deux rotations, c'est ajouter les angles). Donc $R_\theta R_{-\theta} = R_0 = I_2 = R_{-\theta}R_\theta$ : $R_\theta^{-1} = R_{-\theta} = R_\theta^T$.
> 2. $R_{\pi/3}^3 = R_\pi = -I_2$ : trois rotations de $60°$ font un demi-tour, la symétrie centrale de centre $O$.
> 3. $SR_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ -\sin\theta & -\cos\theta \end{pmatrix}$ et $R_\theta S = \begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix}$ : égales si et seulement si $\sin\theta = 0$. En général, **non** (on l'a vu dans la partie 1 avec $\theta = \frac{2\pi}{3}$). On remarque que $SR_\theta = R_{-\theta}S$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

**CAPES 2017, épreuve 1, problème 1 : le réseau $\mathbb{Z}^2$, parties A et B.** Sujet complet : [[20 - Annales PDF/2017 - Épreuve 1.pdf|2017, épreuve 1]], pages 1-2. Problème presque entièrement faisable avec ce chapitre et l'arithmétique (TD 4) ; la question B.II.1-2 utilise l'indépendance linéaire (TD 10) : elle est remplacée par une version adaptée.

Le plan $\mathbb{R}^2$ est représenté par des vecteurs colonnes ; $e_1 = \binom10$, $e_2 = \binom01$. On appelle **réseau** l'ensemble $\mathcal{R} = \mathbb{Z}^2$. Une famille $\mathcal{B} = (e'_1, e'_2)$ de deux vecteurs de $\mathbb{R}^2$ est une **$\mathbb{Z}$-base** de $\mathcal{R}$ si $e'_1, e'_2 \in \mathcal{R}$ et si tout élément $X$ de $\mathcal{R}$ s'écrit de façon unique $X = ae'_1 + be'_2$ avec $a, b \in \mathbb{Z}$.

### Exercice 13 ★★★ (annale 2017, partie A)
1. *(I)* Soit $\mathcal{C} = (e_1, e_2)$. Montrer que $\mathcal{C}$ est une $\mathbb{Z}$-base de $\mathcal{R}$.
2. *(II)* Soient $e'_1 = \binom{a_1}{b_1}$ et $e'_2 = \binom{a_2}{b_2}$ deux vecteurs de $\mathbb{R}^2$ ; on note $A = \begin{pmatrix} a_1 & a_2 \\ b_1 & b_2 \end{pmatrix}$.
   - (2.1) Soit $X \in \mathbb{R}^2$ et $x, y \in \mathbb{R}$. Montrer que $X = xe'_1 + ye'_2$ si et seulement si $X = A\binom xy$.
   - (2.2) On suppose que $(e'_1, e'_2)$ est une $\mathbb{Z}$-base de $\mathcal{R}$. (a) Montrer que $a_1, a_2, b_1, b_2 \in \mathbb{Z}$. (b) Montrer qu'il existe $(x_1, x_2, y_1, y_2) \in \mathbb{Z}^4$ tels que $x_1e'_1 + y_1e'_2 = e_1$ et $x_2e'_1 + y_2e'_2 = e_2$. (c) Soit $B = \begin{pmatrix} x_1 & x_2 \\ y_1 & y_2 \end{pmatrix}$ ; montrer que $AB = I_2$. (d) En déduire que $\det A \in \{-1, 1\}$.
   - (2.3) On suppose que $a_1, a_2, b_1, b_2 \in \mathbb{Z}$ et que $\det A \in \{-1, 1\}$. (a) Montrer que $A$ est inversible et que les coefficients de $A^{-1}$ sont des entiers relatifs. (b) Montrer que $(e'_1, e'_2)$ est une $\mathbb{Z}$-base de $\mathcal{R}$.
   - (2.4) Conclure.
3. *(III)* Soit $e'_1 = \binom{a_1}{b_1}$ un vecteur de $\mathcal{R}$.
   - (3.1) Montrer que si $e'_1$ est le premier vecteur d'une $\mathbb{Z}$-base de $\mathcal{R}$, alors $a_1$ et $b_1$ sont premiers entre eux.
   - (3.2) Réciproquement, montrer que si $a_1$ et $b_1$ sont premiers entre eux, alors il existe un vecteur $e'_2$ de $\mathcal{R}$ tel que $(e'_1, e'_2)$ soit une $\mathbb{Z}$-base de $\mathcal{R}$.
   - (3.3) Donner une $\mathbb{Z}$-base de $\mathcal{R}$ dont le premier vecteur est $\binom{7}{10}$.

> [!tip]- Indications
> II.2.(d) $\det(AB) = \det A\det B$ (vérifié au chapitre 6 en taille 2), et un déterminant de matrice à coefficients entiers est entier. III.1 et III.2 : Bézout (TD 4), avec $\det A = a_1b_2 - a_2b_1$.

> [!success]- Corrigé
> 1. $e_1, e_2 \in \mathcal{R}$, et tout $X = \binom xy \in \mathbb{Z}^2$ s'écrit $X = xe_1 + ye_2$ avec $x, y \in \mathbb{Z}$, de façon unique (ce sont ses coordonnées).
> 2. 
>    1. $xe'_1 + ye'_2 = \binom{a_1x + a_2y}{b_1x + b_2y} = A\binom xy$.
>    2. (a) $e'_1, e'_2 \in \mathcal{R} = \mathbb{Z}^2$. (b) $e_1$ et $e_2$ sont dans $\mathcal{R}$ : on les écrit dans la $\mathbb{Z}$-base. (c) Par II.1, $e_1 = A\binom{x_1}{y_1}$ et $e_2 = A\binom{x_2}{y_2}$ ; les colonnes de $AB$ sont $e_1$ et $e_2$ : $AB = I_2$. (d) $\det A\det B = \det(AB) = 1$, avec $\det A, \det B \in \mathbb{Z}$ : $\det A \in \{-1, 1\}$.
>    3. (a) $\det A = \pm1 \neq 0$ : $A$ est inversible et $A^{-1} = \frac{1}{\det A}\begin{pmatrix} b_2 & -a_2 \\ -b_1 & a_1 \end{pmatrix}$ est à coefficients entiers. (b) $e'_1, e'_2 \in \mathcal{R}$. Pour $X \in \mathcal{R}$ : $X = xe'_1 + ye'_2 \iff X = A\binom xy \iff \binom xy = A^{-1}X$. Il y a donc une unique écriture, et $A^{-1}X$ est à coordonnées entières.
>    4. $(e'_1, e'_2)$ est une $\mathbb{Z}$-base de $\mathcal{R}$ $\iff$ $A$ est à coefficients entiers et $\det A \in \{-1, 1\}$.
> 3. 
>    1. Si $(e'_1, e'_2)$ est une $\mathbb{Z}$-base, $a_1b_2 - a_2b_1 = \pm1$ : un diviseur commun de $a_1$ et $b_1$ divise $\pm1$, donc $\operatorname{pgcd}(a_1, b_1) = 1$.
>    2. Bézout : $ua_1 + vb_1 = 1$ avec $u, v \in \mathbb{Z}$. Avec $e'_2 = \binom{-v}{u}$ : $\det A = a_1u - (-v)b_1 = 1$, donc $(e'_1, e'_2)$ est une $\mathbb{Z}$-base par II.3.
>    3. $7 \times 3 + 10 \times (-2) = 1$, donc $u = 3$, $v = -2$ et $e'_2 = \binom23$ : la famille $\left(\binom{7}{10}, \binom23\right)$ convient ($\det = 21 - 20 = 1$).

> [!warning]- À surveiller
> - La $\mathbb{Z}$-base exige des coefficients **entiers** : une base ordinaire de $\mathbb{R}^2$ formée de vecteurs entiers ne suffit pas (par exemple $\left(\binom20, \binom01\right)$, de déterminant $2$, n'atteint pas $e_1$ avec des coefficients entiers).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★★ (annale 2017, partie B)
Soit $f : \mathbb{R}^2 \to \mathbb{R}^2$ une application linéaire, de matrice $A$ dans la base canonique.
1. *(I)* Montrer que $f(\mathcal{R}) \subset \mathcal{R}$ si et seulement si les coefficients de $A$ sont tous des entiers relatifs.
2. *(II, adapté)* On suppose $f(\mathcal{R}) = \mathcal{R}$.
   - (2.1) Montrer qu'il existe $X_1, X_2 \in \mathcal{R}$ tels que $f(X_1) = e_1$ et $f(X_2) = e_2$ ; en déduire que $A$ est inversible, donc que $f$ est bijective.
   - (2.2) Montrer que $f^{-1}(\mathcal{R}) \subset \mathcal{R}$.
   - (2.3) Justifier que les coefficients de $A^{-1}$ sont tous des entiers relatifs.
   - (2.4) Montrer que $\det A \in \{-1, 1\}$.
3. *(III)* On suppose que les coefficients de $A$ sont des entiers relatifs et que $\det A \in \{-1, 1\}$. Montrer que $(f(e_1), f(e_2))$ est une $\mathbb{Z}$-base de $\mathcal{R}$, puis que $f(\mathcal{R}) = \mathcal{R}$.
4. *(IV)* Conclure.

> [!success]- Corrigé
> 1. ($\Leftarrow$) Si $A$ est à coefficients entiers et $X \in \mathbb{Z}^2$, $AX \in \mathbb{Z}^2$. ($\Rightarrow$) $f(e_1)$ et $f(e_2)$, les colonnes de $A$, sont dans $\mathcal{R}$ : coefficients entiers.
> 2. 
>    1. $e_1, e_2 \in \mathcal{R} = f(\mathcal{R})$ : il existe $X_1, X_2 \in \mathcal{R}$ avec $AX_1 = e_1$ et $AX_2 = e_2$. Avec $B = (X_1\ X_2)$ : $AB = I_2$, donc $\det A\det B = 1$, $\det A \neq 0$, et $A$ est inversible : $f$ est bijective, de matrice inverse $A^{-1}$.
>    2. Soit $X \in \mathcal{R}$ : comme $f(\mathcal{R}) = \mathcal{R}$, $X = f(Y)$ avec $Y \in \mathcal{R}$, donc $f^{-1}(X) = Y \in \mathcal{R}$.
>    3. $f^{-1}$ est linéaire de matrice $A^{-1}$ et $f^{-1}(\mathcal{R}) \subset \mathcal{R}$ : par la question 1 appliquée à $f^{-1}$, $A^{-1}$ est à coefficients entiers.
>    4. $\det A$ et $\det A^{-1}$ sont des entiers de produit $\det I_2 = 1$ : $\det A = \pm1$.
> 3. $f(e_1)$ et $f(e_2)$ sont les colonnes de $A$, entières, de déterminant $\pm1$ : par A.II.3, c'est une $\mathbb{Z}$-base. Alors $f(\mathcal{R}) \subset \mathcal{R}$ (question 1), et tout $X \in \mathcal{R}$ s'écrit $X = af(e_1) + bf(e_2) = f(ae_1 + be_2)$ avec $a, b \in \mathbb{Z}$ : $X \in f(\mathcal{R})$. Donc $f(\mathcal{R}) = \mathcal{R}$.
> 4. $f(\mathcal{R}) = \mathcal{R}$ $\iff$ $A$ est à coefficients entiers et $\det A \in \{-1, 1\}$ (l'ensemble de ces matrices est le groupe $GL_2(\mathbb{Z})$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Questions vrai/faux de géométrie dans l'espace** (épreuve 1, problème 1 : dire si l'assertion est vraie ou fausse et justifier).

### Exercice 15 ★★ (annales 2022 et 2026)
1. *(2022, n° 13)* Dans l'espace muni d'un repère cartésien, la droite $\Delta$ définie par le système $\begin{cases} x + 2y + z = 2 \\ x + y - z = 0 \end{cases}$ : (a) passe par le point $A$ de coordonnées $(1, 0, 1)$ ; (b) a comme vecteur directeur le vecteur $\vec u$ de coordonnées $(1, 2, 1)$ ; (c) est contenue dans le plan $P$ d'équation $3x + 4y - z = 2$.
2. *(2026, n° 17)* Dans un espace affine euclidien de dimension 3, muni d'un repère orthonormé, on considère les deux plans $\mathcal{P}_1 : x - y - z = 2$ et $\mathcal{P}_2 : 3x - y + z = 4$. Ces plans sont sécants selon la droite passant par le point $A(1, -1, 0)$, dirigée par le vecteur $\vec v$ de composantes $(1, 2, -1)$.

> [!tip]- Indication
> Un vecteur directeur de la droite $\{L_1, L_2\}$ vérifie les deux équations **sans second membre**. Pour (c), cherche $\alpha, \beta$ tels que l'équation de $P$ soit $\alpha L_1 + \beta L_2$.

> [!success]- Corrigé
> 1. (a) **Vrai** : $1 + 0 + 1 = 2$ et $1 + 0 - 1 = 0$.
> (b) **Faux** : un vecteur directeur $(v_1, v_2, v_3)$ vérifie $v_1 + 2v_2 + v_3 = 0$ et $v_1 + v_2 - v_3 = 0$ ; or $1 + 4 + 1 = 6 \neq 0$. (En résolvant : $\vec u' = (3, -2, 1)$ convient.)
> (c) **Vrai** : $3x + 4y - z - 2 = (x + 2y + z - 2) + 2(x + y - z)$ ; tout point de $\Delta$ annule les deux parenthèses, donc vérifie l'équation de $P$.
> 2. **Vrai.** Les vecteurs normaux $(1, -1, -1)$ et $(3, -1, 1)$ ne sont pas colinéaires : les plans sont sécants selon une droite. $A$ est sur les deux plans ($1 + 1 - 0 = 2$ et $3 + 1 + 0 = 4$), et $\vec v \neq 0$ vérifie les deux équations homogènes ($1 - 2 + 1 = 0$ et $3 - 2 - 1 = 0$) : la droite d'intersection passe par $A$ et est dirigée par $\vec v$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
