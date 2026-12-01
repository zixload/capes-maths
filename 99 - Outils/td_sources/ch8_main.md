## Partie 2 — Entraînement : fiche Exo7 « Calculs sur les matrices »

*Énoncés de la fiche officielle [[30 - Cours gratuits/26 - Exo7 - Calculs sur les matrices (exercices).pdf|26 · Exo7]]. Corrigés rédigés pour toi, vérifiés par calcul exact.*

### Exercice @N ★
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

### Exercice @N ★★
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

### Exercice @N ★★★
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

### Exercice @N ★★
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

### Exercice @N ★★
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

### Exercice @N ★★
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

### Exercice @N ★★★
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

### Exercice @N ★★★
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

### Exercice @N ★★★ (annale)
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

### Exercice @N ★★★ (annale)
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
