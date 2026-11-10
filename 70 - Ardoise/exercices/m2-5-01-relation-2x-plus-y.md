---
titre: La relation $\frac{2x+y}{3} \in \mathbb{N}$ et ses 3 classes
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 41
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 5, n° 1.*

Montrer que la relation définie sur $\mathbb{N}$ par
$$x \,\mathcal{R}\, y \iff \frac{2x + y}{3} \in \mathbb{N}$$
est une relation d'équivalence. Montrer qu'il y a 3 classes d'équivalence.

## Corrigé
Pour $x, y \in \mathbb{N}$, on a $2x + y \geq 0$, donc $x \,\mathcal{R}\, y \iff 2x + y$ est un multiple de $3$.

**Réflexivité.** Soit $x \in \mathbb{N}$ : $\frac{2x + x}{3} = x \in \mathbb{N}$, donc $x \,\mathcal{R}\, x$.

**Symétrie.** Soient $x, y \in \mathbb{N}$ avec $x \,\mathcal{R}\, y$ : $2x + y = 3k$ avec $k \in \mathbb{N}$. Alors
$$2y + x = 3(x + y) - (2x + y) = 3(x + y - k),$$
multiple de $3$, et $2y + x \geq 0$, donc $\frac{2y + x}{3} \in \mathbb{N}$ : $y \,\mathcal{R}\, x$.

**Transitivité.** Soient $x, y, z$ avec $2x + y = 3k$ et $2y + z = 3k'$. En additionnant : $2x + 3y + z = 3(k + k')$, donc $2x + z = 3(k + k' - y)$ est un multiple de $3$, positif : $x \,\mathcal{R}\, z$.

$\mathcal{R}$ est donc une relation d'équivalence.

**Les classes.** Comme $2x + y = 3x - (x - y)$, on a : $x \,\mathcal{R}\, y \iff 3$ divise $x - y$. Ainsi :
- tout $x \in \mathbb{N}$ est en relation avec son reste $r \in \{0, 1, 2\}$ dans la division par $3$ (car $x - r$ est un multiple de $3$), donc $\operatorname{cl}(x) = \operatorname{cl}(r)$ ;
- $0$, $1$ et $2$ ne sont pas en relation deux à deux (les différences $1$, $2$, $1$ ne sont pas des multiples de $3$), donc leurs classes sont distinctes.

Il y a exactement 3 classes :
$$\operatorname{cl}(0) = \{0, 3, 6, \dots\}, \quad \operatorname{cl}(1) = \{1, 4, 7, \dots\}, \quad \operatorname{cl}(2) = \{2, 5, 8, \dots\}.$$

## À surveiller
- Les trois propriétés se rédigent chacune avec « Soient… supposons… donc… », comme une implication.
- Pour « exactement 3 classes » il faut deux choses : **au plus** 3 (tout élément est dans l'une des trois) et **au moins** 3 (elles sont distinctes).
