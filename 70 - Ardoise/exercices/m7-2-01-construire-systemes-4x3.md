---
titre: Fabriquer des systèmes de 4 équations à 3 inconnues
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 6
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 2, n° 1.*

Écrire un système linéaire de 4 équations et 3 inconnues qui n'a aucune solution. Idem avec une infinité de solutions. Idem avec une solution unique. Justifier à chaque fois.

## Corrigé
Beaucoup de réponses sont possibles ; voici une méthode simple.

**Aucune solution** : deux équations contradictoires suffisent.
$$\begin{cases} x + y + z = 1 \\ x + y + z = 2 \\ x = 0 \\ y = 0 \end{cases}$$
Les deux premières équations ne peuvent pas être vraies en même temps ($1 \neq 2$) : le système est incompatible.

**Infinité de solutions** : quatre fois « la même » équation (ou des multiples).
$$\begin{cases} x + y + z = 1 \\ 2x + 2y + 2z = 2 \\ 3x + 3y + 3z = 3 \\ -x - y - z = -1 \end{cases}$$
Toutes les équations équivalent à $x + y + z = 1$ ; par exemple $(1, 0, 0)$ et $(0, 1, 0)$ sont solutions, et plus généralement tous les $(x, y, 1 - x - y)$ avec $x, y \in \mathbb{R}$.

**Solution unique** : on impose chaque inconnue, puis on ajoute une équation compatible.
$$\begin{cases} x = 1 \\ y = 2 \\ z = 3 \\ x + y + z = 6 \end{cases}$$
Les trois premières équations forcent $(x, y, z) = (1, 2, 3)$, qui vérifie aussi la quatrième ($1 + 2 + 3 = 6$). L'ensemble des solutions est $\{(1, 2, 3)\}$.

## À surveiller
- Justifier : pour « aucune », montrer la contradiction ; pour « infinité », exhiber au moins deux solutions différentes (le théorème 1 donne alors l'infinité) ou décrire l'ensemble ; pour « unique », montrer que les équations forcent les valeurs **et** que ces valeurs vérifient toutes les équations.
- Dans le cas « unique », la 4e équation doit être compatible avec les autres, sinon on retombe sur « aucune solution ».
