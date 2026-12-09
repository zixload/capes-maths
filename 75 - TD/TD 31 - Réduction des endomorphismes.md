---
tags: [capes, td]
chapitre: "Exo7, cours Valeurs propres et Diagonalisation ; CAPES 2014 (session exceptionnelle)"
---

# TD 31 — Réduction des endomorphismes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 9, TD 10, TD 11 · en partie : TD 12 · touche aussi : thème 2 (Matrices et déterminants).

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/07 - Réduction des endomorphismes|Réduction des endomorphismes]] · [[15 - Notes de cours/02 - Matrices et déterminants/03 - Équivalence et similitude|Équivalence et similitude]] · cours Exo7 « Valeurs propres, vecteurs propres » et « Diagonalisation » (dossier 30 - Cours gratuits, n° 09 et 10).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Éléments propres** de $u \in \mathcal{L}(E)$, $\dim E = n$ : $\lambda$ est **valeur propre** s'il existe $x \neq 0$ tel que $u(x) = \lambda x$, c'est-à-dire si $u - \lambda\,\mathrm{Id}$ n'est pas injectif. Le **sous-espace propre** est $E_\lambda = \operatorname{Ker}(u - \lambda\,\mathrm{Id})$.
> - **Polynôme caractéristique** : $\chi_A(X) = \det(XI_n - A)$, unitaire de degré $n$, avec $\chi_A = X^n - (\operatorname{tr}A)X^{n-1} + \cdots + (-1)^n\det A$. Ses racines sont les valeurs propres.
> - Des vecteurs propres associés à des valeurs propres distinctes forment une famille libre : il y a au plus $n$ valeurs propres, et les $E_\lambda$ sont en somme directe.
> - $1 \leqslant \dim E_\lambda \leqslant m(\lambda)$, multiplicité de $\lambda$ comme racine de $\chi$.
>
> **Diagonalisation** : $u$ est diagonalisable s'il existe une base de vecteurs propres, c'est-à-dire $E = \bigoplus E_\lambda$.
> - $u$ diagonalisable $\iff$ $\sum\dim E_\lambda = n$ $\iff$ $\chi$ est scindé et $\dim E_\lambda = m(\lambda)$ pour tout $\lambda$.
> - Condition suffisante : $n$ valeurs propres distinctes.
> - **Polynôme annulateur** : si $P(u) = 0$, les valeurs propres sont des racines de $P$ ; $u$ est diagonalisable si et seulement s'il annule un polynôme **scindé à racines simples**.
> - **Méthode** : $A = PDP^{-1}$, où les colonnes de $P$ sont des vecteurs propres ; alors $A^k = PD^kP^{-1}$.
>
> **Trigonalisation** : $u$ est trigonalisable si et seulement si $\chi$ est scindé ; c'est toujours le cas sur $\mathbb{C}$. Alors $\operatorname{tr}A$ est la somme des valeurs propres et $\det A$ leur produit (avec multiplicités).
>
> **Similitude et équivalence** : $A$ et $B$ sont **semblables** si $B = P^{-1}AP$ (le même endomorphisme dans deux bases) ; elles ont alors même polynôme caractéristique, même trace, même déterminant, même rang. $A$ et $B$ sont **équivalentes** si $B = QAP$ avec $P$, $Q$ inversibles, ce qui équivaut à avoir le même rang.

## Partie 1 — Échauffement : exercices classiques

*La méthode complète sur des exemples : polynôme caractéristique, sous-espaces propres, matrice de passage, puissances.*

**§ 1 — Diagonaliser**

### Exercice 1 ★
*Exercice classique : la matrice $I + J$.*

Soit
$$A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix} = I_3 + J,$$
où $J$ est la matrice dont tous les coefficients valent $1$.
1. Calculer $J^2$. Déterminer les valeurs propres et les sous-espaces propres de $J$.
2. En déduire que $A$ est diagonalisable, et donner $P$ inversible et $D$ diagonale telles que $A = PDP^{-1}$.
3. Calculer $A^n$ pour $n \in \mathbb{N}$, en utilisant que $I_3$ et $J$ commutent.

> [!success]- Corrigé
> 1. $J^2 = 3J$. $J$ est de rang $1$ : $\operatorname{Ker}J$ est le plan $x + y + z = 0$, de dimension $2$. Et $J(1, 1, 1) = 3(1, 1, 1)$. Valeurs propres de $J$ : $0$ (sous-espace propre de dimension $2$) et $3$ (droite engendrée par $(1, 1, 1)$).
> 2. $Ax = x + Jx$ : $A$ a les mêmes vecteurs propres que $J$, de valeurs propres $1$ (dimension $2$) et $4$. La somme des dimensions vaut $3$ : $A$ est diagonalisable, avec
> $$P = \begin{pmatrix} 1 & 1 & 1 \\ -1 & 0 & 1 \\ 0 & -1 & 1 \end{pmatrix}, \qquad D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{pmatrix}.$$
> 3. Pour $k \geqslant 1$, $J^k = 3^{k-1}J$. Par la formule du binôme (licite car $I_3J = JI_3$) :
> $$A^n = I_3 + \sum_{k=1}^n\binom nk3^{k-1}J = I_3 + \frac{4^n - 1}{3}J.$$

> [!warning]- À surveiller
> - Une matrice de rang $r$ a $0$ comme valeur propre avec $\dim E_0 = n - r$ (théorème du rang) : c'est souvent la façon la plus rapide de trouver un gros sous-espace propre.
> - Le binôme de Newton pour les matrices exige que les deux matrices **commutent**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★★
*Exercice classique : diagonalisable ou non, selon un paramètre.*

Pour $a \in \mathbb{R}$, on pose
$$A_a = \begin{pmatrix} 1 & a & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{pmatrix}.$$
Pour quelles valeurs de $a$ la matrice $A_a$ est-elle diagonalisable ?

> [!success]- Corrigé
> $A_a$ est triangulaire : $\chi(X) = (X - 1)^2(X - 2)$. La valeur propre $2$ est simple, donc $\dim E_2 = 1$. Tout dépend de $\dim E_1 = 3 - \operatorname{rg}(A_a - I_3)$, avec
> $$A_a - I_3 = \begin{pmatrix} 0 & a & 1 \\ 0 & 0 & 1 \\ 0 & 0 & 1 \end{pmatrix}.$$
> - Si $a \neq 0$, ce rang vaut $2$, donc $\dim E_1 = 1 < 2$ : $A_a$ n'est pas diagonalisable.
> - Si $a = 0$, ce rang vaut $1$, donc $\dim E_1 = 2$ : $A_a$ est diagonalisable.

> [!warning]- À surveiller
> - Seules les valeurs propres **multiples** demandent un calcul : pour une valeur propre simple, $\dim E_\lambda = 1$ automatiquement.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exercice classique : la matrice de rotation.*

Soit $\theta \in \mathbb{R}$ et
$$R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.$$
1. Calculer le polynôme caractéristique de $R_\theta$. Pour quels $\theta$ la matrice $R_\theta$ a-t-elle une valeur propre réelle ?
2. Montrer que $R_\theta$ est diagonalisable dans $\mathcal{M}_2(\mathbb{C})$, et donner une base de vecteurs propres.

> [!success]- Corrigé
> 1. $\chi(X) = X^2 - 2\cos\theta\,X + 1$, de racines $e^{i\theta}$ et $e^{-i\theta}$. Elles sont réelles si et seulement si $\theta \in \pi\mathbb{Z}$, et alors $R_\theta = \pm I_2$.
> 2. Si $\theta \notin \pi\mathbb{Z}$, les deux valeurs propres sont distinctes : $R_\theta$ est diagonalisable dans $\mathcal{M}_2(\mathbb{C})$. On vérifie que $(1, -i)$ est propre pour $e^{i\theta}$ et $(1, i)$ pour $e^{-i\theta}$. Si $\theta \in \pi\mathbb{Z}$, $R_\theta = \pm I_2$ est déjà diagonale.

> [!warning]- À surveiller
> - « Diagonalisable » dépend du corps : $R_{\pi/2}$ n'a aucune valeur propre réelle, mais elle est diagonalisable sur $\mathbb{C}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Trigonaliser, calculer des puissances**

### Exercice 4 ★★
*Exercice classique : trigonaliser une matrice $2 \times 2$.*

Soit
$$A = \begin{pmatrix} 2 & -1 \\ 1 & 0 \end{pmatrix}.$$
1. Montrer que $A$ n'est pas diagonalisable.
2. Trouver $P$ inversible telle que $P^{-1}AP = T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
3. En déduire $A^n$ pour $n \in \mathbb{N}$.

> [!success]- Corrigé
> 1. $\chi(X) = X^2 - 2X + 1 = (X - 1)^2$. Si $A$ était diagonalisable, elle serait semblable à $I_2$, donc égale à $I_2$ : absurde.
> 2. $A - I_2 = \begin{pmatrix} 1 & -1 \\ 1 & -1 \end{pmatrix}$ : $e_1' = (1, 1)$ est propre. On cherche $e_2'$ avec $Ae_2' = e_1' + e_2'$, c'est-à-dire $(A - I_2)e_2' = e_1'$ : $e_2' = (1, 0)$ convient. Donc
> $$P = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}, \qquad P^{-1} = \begin{pmatrix} 0 & 1 \\ 1 & -1 \end{pmatrix}.$$
> 3. $T^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$ (récurrence, ou binôme avec $T = I_2 + N$, $N^2 = 0$), donc
> $$A^n = PT^nP^{-1} = \begin{pmatrix} 1 + n & -n \\ n & 1 - n \end{pmatrix}.$$

> [!warning]- À surveiller
> - Pour trigonaliser, on complète un vecteur propre en une base ; choisir le second vecteur en résolvant $(A - \lambda I)e_2' = e_1'$ donne directement le $1$ au-dessus de la diagonale.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exercice classique : suites récurrentes couplées.*

Soient $(u_n)$ et $(v_n)$ définies par $u_0 = 1$, $v_0 = 0$ et, pour tout $n$, $u_{n+1} = u_n + 2v_n$ et $v_{n+1} = 2u_n + v_n$. Exprimer $u_n$ et $v_n$ en fonction de $n$.

> [!success]- Corrigé
> Avec $X_n = \begin{pmatrix} u_n \\ v_n \end{pmatrix}$ et $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, on a $X_{n+1} = AX_n$, donc $X_n = A^nX_0$. $\chi(X) = (X - 1)^2 - 4 = (X - 3)(X + 1)$, avec les vecteurs propres $(1, 1)$ pour $3$ et $(1, -1)$ pour $-1$. Comme $X_0 = \frac12(1, 1) + \frac12(1, -1)$ :
> $$X_n = \frac{3^n}{2}\begin{pmatrix} 1 \\ 1 \end{pmatrix} + \frac{(-1)^n}{2}\begin{pmatrix} 1 \\ -1 \end{pmatrix}, \qquad u_n = \frac{3^n + (-1)^n}{2}, \quad v_n = \frac{3^n - (-1)^n}{2}.$$

> [!warning]- À surveiller
> - Inutile de calculer $P^{-1}$ : décomposer $X_0$ sur les vecteurs propres suffit, et $A^n$ agit sur chaque vecteur propre par multiplication par $\lambda^n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Similitude et équivalence**

### Exercice 6 ★
*Exercice classique : invariants de similitude.*

1. Montrer que deux matrices semblables ont le même polynôme caractéristique, la même trace, le même déterminant et le même rang.
2. Les matrices $N = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ et $I_2$ sont-elles semblables ? Équivalentes ?
3. Montrer que $\begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ est semblable à $\begin{pmatrix} 1 & 0 \\ 0 & 3 \end{pmatrix}$, et que $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ est semblable à $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$.

> [!success]- Corrigé
> 1. $XI_n - P^{-1}AP = P^{-1}(XI_n - A)P$, donc les déterminants sont égaux : même $\chi$, donc même trace et même déterminant (coefficients de $\chi$). Le rang ne change pas quand on multiplie par des matrices inversibles.
> 2. Toute matrice semblable à $I_2$ vaut $P^{-1}I_2P = I_2$ : $N$ n'est pas semblable à $I_2$, bien qu'elles aient le même polynôme caractéristique. En revanche, elles ont le même rang $2$ : elles sont équivalentes.
> 3. La première a deux valeurs propres distinctes $1$ et $3$, donc elle est diagonalisable, semblable à $\operatorname{diag}(1, 3)$ (vecteurs propres $(1, 0)$ et $(1, 1)$). Pour la seconde, l'endomorphisme $u$ défini par $u(e_1) = 0$, $u(e_2) = e_1$ a pour matrice $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ dans la base $(e_2, e_1)$.

> [!warning]- À surveiller
> - Les invariants de similitude (trace, déterminant, $\chi$, rang) permettent de prouver que deux matrices **ne sont pas** semblables ; ils ne suffisent pas à prouver qu'elles le sont.
> - L'équivalence est bien plus grossière que la similitude : seul le rang compte.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement

*Les mini-exercices des cours Exo7 « Valeurs propres, vecteurs propres » et « Diagonalisation » (A. Bodin, d'après S. Delaunay et A. Tchoudjem).*

### Exercice 7 ★
*Exo7, cours « Valeurs propres, vecteurs propres », mini-exercice 1 du § 3.*

Soit
$$A = \begin{pmatrix} -4 & 5 & 0 \\ 0 & 1 & 0 \\ -7 & 7 & 3 \end{pmatrix}.$$
Calculer les valeurs propres de $A$ et un vecteur propre pour chacune. Trouver $P$ telle que $D = P^{-1}AP$ soit diagonale, calculer $P^{-1}$, puis $A^k$ pour $k \in \mathbb{N}$.

> [!success]- Corrigé
> En développant selon la deuxième ligne, $\chi(X) = (X - 1)(X + 4)(X - 3)$ : trois valeurs propres distinctes, $A$ est diagonalisable. Vecteurs propres : $(1, 0, 1)$ pour $-4$, $(0, 0, 1)$ pour $3$, $(1, 1, 0)$ pour $1$. D'où
> $$P = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}, \qquad P^{-1} = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 1 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad D = \begin{pmatrix} -4 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
> Puis $A^k = PD^kP^{-1}$ :
> $$A^k = \begin{pmatrix} (-4)^k & 1 - (-4)^k & 0 \\ 0 & 1 & 0 \\ (-4)^k - 3^k & 3^k - (-4)^k & 3^k \end{pmatrix}.$$

> [!warning]- À surveiller
> - Vérifier le résultat pour $k = 0$ (on doit trouver $I_3$) et $k = 1$ (on doit retrouver $A$) : c'est rapide et ça attrape la plupart des erreurs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, cours « Diagonalisation », mini-exercice 3 du § 2, complété.*

Pour $\alpha \in \mathbb{R}$, on pose
$$A = \begin{pmatrix} -1 & \alpha + 1 & 0 \\ 1 & \alpha & 1 \\ 3 & -\alpha - 1 & 2 \end{pmatrix}.$$
1. Calculer le polynôme caractéristique de $A$ et montrer que $-1$ est valeur propre. En déduire les autres valeurs propres et leurs multiplicités.
2. Trouver un vecteur propre pour chaque valeur propre, quand $\alpha \notin \{-1, 2\}$.
3. Pour quelles valeurs de $\alpha$ la matrice $A$ est-elle diagonalisable ?

> [!success]- Corrigé
> 1. En développant selon la première ligne, puis en factorisant par $(X + 1)$, on obtient $\chi(X) = (X + 1)(X - \alpha)(X - 2)$. Les valeurs propres $-1$, $\alpha$, $2$ sont distinctes, sauf si $\alpha = -1$ ($-1$ double) ou $\alpha = 2$ ($2$ double).
> 2. Pour $\alpha \notin \{-1, 2\}$ :
>    - $(1, 0, -1)$ pour $-1$ ;
>    - $(1, 1, -1)$ pour $\alpha$ ;
>    - $(\alpha + 1, 3, 5 - 4\alpha)$ pour $2$.
> 3. Si $\alpha \notin \{-1, 2\}$, trois valeurs propres distinctes : $A$ est diagonalisable. Pour les deux cas restants :
>    - $\alpha = 2$ : $A - 2I_3$ est de rang $2$, donc $\dim E_2 = 1 < 2$, $A$ n'est pas diagonalisable ;
>    - $\alpha = -1$ : $A + I_3$ a ses deux dernières lignes proportionnelles et sa première nulle, elle est de rang $1$, donc $\dim E_{-1} = 2$ et $A$ est diagonalisable.

> [!warning]- À surveiller
> - Une valeur propre double ne rend pas automatiquement la matrice non diagonalisable : il faut calculer la dimension du sous-espace propre (ici, les deux cas se produisent).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★
*Exo7, cours « Diagonalisation », mini-exercices 2 et 3 du § 3 ; cours « Valeurs propres », mini-exercice 4 du § 3.*

1. Soit $J_n \in \mathcal{M}_n(\mathbb{R})$ la matrice dont tous les coefficients valent $1$. Calculer son polynôme caractéristique, ses sous-espaces propres. Est-elle diagonalisable ?
2. Soit $A_n$ la matrice de taille $n \geqslant 2$ qui a des $1$ sur la diagonale et juste au-dessus, et des $0$ ailleurs. Calculer son polynôme caractéristique et la dimension de ses sous-espaces propres. Est-elle diagonalisable ?
3. Plus généralement, soit $T$ triangulaire, non diagonale, dont tous les coefficients diagonaux valent $1$. Montrer que $T$ n'est pas diagonalisable.

> [!success]- Corrigé
> 1. $J_n$ est de rang $1$ : $\dim E_0 = n - 1$ ($E_0$ est l'hyperplan $x_1 + \cdots + x_n = 0$). Et $J_n(1, \ldots, 1) = n(1, \ldots, 1)$, donc $E_n$ est la droite engendrée par $(1, \ldots, 1)$. Les dimensions font $n$ : $J_n$ est diagonalisable, et $\chi(X) = X^{n-1}(X - n)$.
> 2. $\chi(X) = (X - 1)^n$. $A_n - I_n$ est de rang $n - 1$, donc $\dim E_1 = 1 < n$ : $A_n$ n'est pas diagonalisable.
> 3. La seule valeur propre est $1$. Si $T$ était diagonalisable, elle serait semblable à $I_n$, donc égale à $I_n$ : contradiction.

> [!warning]- À surveiller
> - L'argument de 3 est à connaître : une matrice diagonalisable avec une seule valeur propre $\lambda$ est égale à $\lambda I_n$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, cours « Diagonalisation », mini-exercices 2, 3 et 5 du § 1 et 4 du § 2.*

Soient $f$ et $g$ deux endomorphismes de $E$, de dimension finie $n$.
1. Vrai ou faux ? Justifier.
   - (1.1) Si $\lambda_1$ et $\lambda_2$ sont valeurs propres de $f$, alors $\lambda_1 + \lambda_2$ aussi.
   - (1.2) Si $v_1$ et $v_2$ sont vecteurs propres de $f$, alors $v_1 + v_2$ aussi.
   - (1.3) Si $v$ est vecteur propre de $f$ et de $g$, alors $v$ est vecteur propre de $f + g$.
   - (1.4) Si $\lambda$ est valeur propre de $f$ et de $g$, alors $\lambda$ est valeur propre de $f + g$.
2. On suppose $f^2 = f$. Montrer que $E_0 = \operatorname{Ker}f$ et $E_1 = \operatorname{Im}f$, puis que $f$ est diagonalisable.
3. On suppose $f^n = 0$. Montrer que $0$ est la seule valeur propre possible, et que $\chi_f = X^n$. Un tel $f$ non nul peut-il être diagonalisable ?

> [!success]- Corrigé
> 1. Vrai ou faux.
>    - (1.1) Faux : $\operatorname{diag}(1, 2)$ n'a pas $3$ pour valeur propre.
>    - (1.2) Faux : pour $\operatorname{diag}(1, 2)$, $f(e_1 + e_2) = e_1 + 2e_2$ n'est pas colinéaire à $e_1 + e_2$. C'est vrai si $v_1$ et $v_2$ ont la même valeur propre et $v_1 + v_2 \neq 0$.
>    - (1.3) Vrai : $(f + g)(v) = (\lambda + \mu)v$ avec $v \neq 0$.
>    - (1.4) Faux : $f = g = \mathrm{Id}$ ont la valeur propre $1$, mais $f + g = 2\,\mathrm{Id}$ ne l'a pas.
> 2. $E_0 = \operatorname{Ker}f$ par définition. Si $f(x) = x$, alors $x \in \operatorname{Im}f$ ; réciproquement, si $y = f(x)$, alors $f(y) = f^2(x) = f(x) = y$. Enfin, $x = \big(x - f(x)\big) + f(x)$ avec $x - f(x) \in \operatorname{Ker}f$ et $f(x) \in \operatorname{Im}f$ : $E = E_0 + E_1$, et la somme est directe. Donc $f$ est diagonalisable : c'est un projecteur.
> 3. Si $f(x) = \lambda x$ avec $x \neq 0$, alors $0 = f^n(x) = \lambda^nx$, donc $\lambda = 0$. Sur $\mathbb{C}$, $\chi_f$ est scindé de degré $n$ et sa seule racine est $0$ : $\chi_f = X^n$. Si $f$ était diagonalisable, sa seule valeur propre étant $0$, on aurait $f = 0$.

> [!warning]- À surveiller
> - Pour un contre-exemple, toujours essayer d'abord les matrices diagonales $2 \times 2$ et l'identité.
> - En 2, on peut aussi dire que $f$ annule $X^2 - X = X(X - 1)$, scindé à racines simples.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Le problème « matrices d'ordre fini » de la session exceptionnelle 2014. Les questions A.2.1 et A.2.2 ont été faites au TD 6, les questions B.2 et B.4 au TD 12 ; voici le reste des parties A et B, puis la partie C.*

**CAPES 2014 (session exceptionnelle), épreuve 2, problème 1, partie A : préliminaires.** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 2.pdf|2014 exceptionnelle, épreuve 2]], pages 1 et 2. Une matrice $A \in \mathcal{M}_n(\mathbb{C})$ est **d'ordre fini** s'il existe $k \in \mathbb{N}^*$ tel que $A^k = I_n$ ; le plus petit de ces entiers est l'**ordre** de $A$, noté $o(A)$. On rappelle (TD 6) qu'une telle matrice est inversible et que $A^k = I_n$ si et seulement si $o(A)$ divise $k$.

### Exercice 11 ★★ (annale 2014, questions A.1, A.2.3, A.2.4 et A.3)
1. (A.1) Rappels de cours. Soit $A \in \mathcal{M}_n(\mathbb{R})$ et $P \in \mathbb{R}[X]$ non nul tel que $P(A) = 0$.
   - (1.1) Donner une condition suffisante sur $P$ pour que $A$ soit trigonalisable dans $\mathcal{M}_n(\mathbb{R})$, puis pour qu'elle soit diagonalisable dans $\mathcal{M}_n(\mathbb{R})$.
   - (1.2) Que deviennent ces conditions pour la trigonalisation ou la diagonalisation de $A \in \mathcal{M}_n(\mathbb{C})$ dans $\mathcal{M}_n(\mathbb{C})$ ?
2. (A.2) Soit $B \in \mathcal{M}_n(\mathbb{C})$ d'ordre fini, et $b = o(B)$.
   - (2.1) Démontrer que les valeurs propres de $B$ sont des racines $b$-ièmes de l'unité.
   - (2.2) Démontrer que $B$ est diagonalisable dans $\mathcal{M}_n(\mathbb{C})$.
3. (A.3) Soit $C \in \mathcal{M}_n(\mathbb{C})$ diagonalisable, de valeurs propres $\lambda_1, \ldots, \lambda_n$, chaque $\lambda_i$ étant une racine de l'unité. On note $k_i$ le plus petit entier $k \geqslant 1$ tel que $\lambda_i^k = 1$.
   - (3.1) Démontrer que $C$ est d'ordre fini et que $o(C)$ divise $\operatorname{ppcm}(k_1, \ldots, k_n)$.
   - (3.2) Démontrer que $o(C) = \operatorname{ppcm}(k_1, \ldots, k_n)$.

> [!success]- Corrigé
> 1. Rappels de cours.
>    - (1.1) Si $P$ est scindé sur $\mathbb{R}$, $A$ est trigonalisable dans $\mathcal{M}_n(\mathbb{R})$ ; si $P$ est scindé à racines simples sur $\mathbb{R}$, $A$ est diagonalisable dans $\mathcal{M}_n(\mathbb{R})$.
>    - (1.2) Sur $\mathbb{C}$, tout polynôme est scindé (théorème de d'Alembert-Gauss) : toute matrice complexe est trigonalisable, et $A$ est diagonalisable dès que $P$ est à racines simples.
> 2. Le polynôme $X^b - 1$.
>    - (2.1) Si $BX = \lambda X$ avec $X \neq 0$, alors $X = B^bX = \lambda^bX$, donc $\lambda^b = 1$.
>    - (2.2) $B$ annule $X^b - 1 = \prod_{k=0}^{b-1}(X - e^{2ik\pi/b})$, scindé à racines simples sur $\mathbb{C}$ : $B$ est diagonalisable.
> 3. Écrivons $C = PDP^{-1}$, $D = \operatorname{diag}(\lambda_1, \ldots, \lambda_n)$, et $m = \operatorname{ppcm}(k_1, \ldots, k_n)$.
>    - (3.1) $\lambda_i^m = 1$ pour tout $i$, donc $D^m = I_n$ et $C^m = PD^mP^{-1} = I_n$ : $C$ est d'ordre fini et $o(C)$ divise $m$.
>    - (3.2) Avec $o = o(C)$ : $D^o = P^{-1}C^oP = I_n$, donc $\lambda_i^o = 1$ et $k_i$ divise $o$ (même argument que pour les matrices, dans le groupe $\mathbb{C}^*$). Donc $m$ divise $o$, et $o = m$.

> [!warning]- À surveiller
> - Le critère « polynôme annulateur scindé à racines simples » est la clé de tout le problème : il évite de calculer les sous-espaces propres.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 2, problème 1, partie B : matrices d'ordre fini à coefficients réels (questions 1, 6 et 7).** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 2.pdf|2014 exceptionnelle, épreuve 2]], pages 2 et 3. Soit $A \in \mathcal{M}_3(\mathbb{R})$ d'ordre fini. On admet le résultat des questions B.2 à B.5 : si toutes les valeurs propres complexes de $A$ sont réelles, alors $A$ est diagonalisable. Les spectres sont comptés avec multiplicité.

### Exercice 12 ★★★ (annale 2014, questions B.1, B.6 et B.7)
1. (B.1) Démontrer que si toutes les valeurs propres de $A$ dans $\mathbb{C}$ sont réelles, alors $\operatorname{Sp}(A) \subset \{-1, 1\}$.
2. (B.6) On suppose que $A$ admet une valeur propre non réelle.
   - (2.1) Démontrer qu'il existe $\theta \in 2\pi\mathbb{Q} \setminus \pi\mathbb{Z}$ tel que $\operatorname{Sp}(A) = \{e^{i\theta}, e^{-i\theta}, 1\}$ ou $\{e^{i\theta}, e^{-i\theta}, -1\}$. On pourra considérer le polynôme caractéristique de $A$.
   - (2.2) Démontrer que $A$ est diagonalisable dans $\mathcal{M}_3(\mathbb{C})$.
3. (B.7) Soit $A \in \mathcal{M}_3(\mathbb{R})$. Démontrer que $A$ est d'ordre fini si et seulement si $A$ est diagonalisable dans $\mathcal{M}_3(\mathbb{C})$ et qu'il existe $\theta \in 2\pi\mathbb{Q}$ tel que $\operatorname{Sp}(A) = \{e^{i\theta}, e^{-i\theta}, 1\}$ ou $\{e^{i\theta}, e^{-i\theta}, -1\}$.

> [!success]- Corrigé
> 1. Les valeurs propres sont des racines de l'unité (A.2) ; les seules racines de l'unité réelles sont $1$ et $-1$.
> 2. Le cas non réel.
>    - (2.1) $\chi_A$ est à coefficients réels, de degré $3$ : si $\lambda$ est une racine non réelle, $\bar\lambda$ en est une autre, et la troisième racine $\mu$ est réelle. Comme $\lambda^b = 1$, $|\lambda| = 1$ et $\lambda = e^{i\theta}$ avec $\theta = \frac{2k\pi}{b} \in 2\pi\mathbb{Q}$, et $\theta \notin \pi\mathbb{Z}$ puisque $\lambda \notin \mathbb{R}$. Enfin, $\mu$ est une racine de l'unité réelle : $\mu = \pm1$.
>    - (2.2) Les trois valeurs propres $e^{i\theta}$, $e^{-i\theta}$, $\pm1$ sont distinctes : $A$ est diagonalisable. On peut aussi invoquer directement A.2.
> 3. Sens direct : $A$ est diagonalisable par A.2. Si une valeur propre n'est pas réelle, on applique 2. Sinon, $\operatorname{Sp}(A) \subset \{-1, 1\}$ avec multiplicités, et l'on prend $\theta = 0$ (qui donne $\{1, 1, \pm1\}$) ou $\theta = \pi$ (qui donne $\{-1, -1, \pm1\}$). Réciproque : si $\theta = 2\pi\frac pq$, alors $e^{\pm i\theta}$ sont des racines $q$-ièmes de l'unité ; $A$ est diagonalisable à valeurs propres racines de l'unité, donc d'ordre fini par A.3.

> [!warning]- À surveiller
> - En 3, ne pas oublier les spectres réels : ils sont couverts par $\theta = 0$ et $\theta = \pi$, car le spectre est compté **avec multiplicité**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2014 (session exceptionnelle), épreuve 2, problème 1, partie C : matrices d'ordre fini à coefficients entiers.** Sujet complet : [[20 - Annales PDF/2014 exceptionnelle - Épreuve 2.pdf|2014 exceptionnelle, épreuve 2]], page 3. Soit $A \in \mathcal{M}_3(\mathbb{Z})$ d'ordre fini. D'après la partie B, $\operatorname{Sp}(A) = \{e^{i\theta}, e^{-i\theta}, \varepsilon\}$ avec $\theta \in 2\pi\mathbb{Q}$ et $\varepsilon = \pm1$.

### Exercice 13 ★★★ (annale 2014, partie C)
1. Démontrer que $2\cos\theta \in \mathbb{Z}$. On pourra considérer la trace de $A$.
2. Donner les valeurs possibles de $\theta$.
3. Donner les spectres possibles pour $A$, puis démontrer que $o(A) \in \{1, 2, 3, 4, 6\}$.
4. Construction de matrices de chaque ordre.
   - (4.1) Donner des matrices de $\mathcal{M}_3(\mathbb{Z})$ d'ordre $1$ et d'ordre $2$.
   - (4.2) Pour $(a, b, c) \in \mathbb{C}^3$, calculer le polynôme caractéristique de
$$M = \begin{pmatrix} 0 & 0 & -a \\ 1 & 0 & -b \\ 0 & 1 & -c \end{pmatrix}.$$
   - (4.3) Construire une matrice de $\mathcal{M}_3(\mathbb{Z})$ de valeurs propres $1$, $e^{2i\pi/3}$ et $e^{-2i\pi/3}$, et démontrer qu'elle est d'ordre $3$.
   - (4.4) Construire des matrices de $\mathcal{M}_3(\mathbb{Z})$ d'ordre $4$ et d'ordre $6$.

> [!success]- Corrigé
> 1. $\operatorname{tr}A \in \mathbb{Z}$, et $\operatorname{tr}A = e^{i\theta} + e^{-i\theta} + \varepsilon = 2\cos\theta + \varepsilon$, donc $2\cos\theta \in \mathbb{Z}$.
> 2. $2\cos\theta \in \{-2, -1, 0, 1, 2\}$, donc, modulo $2\pi$ et au signe près, $\theta \in \big\{0, \frac\pi3, \frac\pi2, \frac{2\pi}{3}, \pi\big\}$.
> 3. Les spectres sont $\{1, 1, \varepsilon\}$, $\{-1, -1, \varepsilon\}$, $\{e^{\pm i\pi/3}, \varepsilon\}$, $\{\pm i, \varepsilon\}$ et $\{e^{\pm 2i\pi/3}, \varepsilon\}$. Les racines de l'unité qui apparaissent ont pour ordres $1$, $2$, $6$, $4$ et $3$, et $\varepsilon$ est d'ordre $1$ ou $2$. Par A.3.2, $o(A)$ est le ppcm de ces ordres : on obtient $1$, $2$, $3$, $4$ ou $6$ (par exemple $\operatorname{ppcm}(3, 2) = 6$).
> 4. Construction.
>    - (4.1) $I_3$ est d'ordre $1$, $-I_3$ d'ordre $2$.
>    - (4.2) En développant, $\det(XI_3 - M) = X^3 + cX^2 + bX + a$.
>    - (4.3) $(X - 1)(X^2 + X + 1) = X^3 - 1$ : $a = -1$, $b = c = 0$, d'où
> $$M_3 = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.$$
>       Ses trois valeurs propres sont distinctes, donc elle est diagonalisable, et son ordre est $\operatorname{ppcm}(1, 3, 3) = 3$ (directement : $M_3^3 = I_3$, c'est la matrice d'un $3$-cycle).
>    - (4.4) Ordre $4$ : $(X - 1)(X^2 + 1) = X^3 - X^2 + X - 1$, d'où $(a, b, c) = (-1, 1, -1)$. Ordre $6$ : $(X + 1)(X^2 - X + 1) = X^3 + 1$, d'où $(a, b, c) = (1, 0, 0)$. Les matrices correspondantes sont
> $$M_4 = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & -1 \\ 0 & 1 & 1 \end{pmatrix}, \qquad M_6 = \begin{pmatrix} 0 & 0 & -1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.$$

> [!warning]- À surveiller
> - C'est la **restriction cristallographique** : une isométrie qui préserve un réseau (comme $\mathbb{Z}^3$, ou $\mathbb{Z}^2$ au TD 9) ne peut avoir que les ordres $1$, $2$, $3$, $4$ ou $6$. Il n'y a pas de pavage périodique à symétrie d'ordre $5$.
> - La matrice compagnon de 4.2 permet de fabriquer une matrice de polynôme caractéristique donné ; c'est aussi la réponse au mini-exercice Exo7 « trouver une matrice ni diagonale ni triangulaire de polynôme caractéristique donné ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)
