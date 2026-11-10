---
titre: Dans $\mathbb{R}^2$, la relation $x + y' = x' + y$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 42
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 5, n° 2.*

Dans $\mathbb{R}^2$, montrer que la relation définie par
$$(x, y) \,\mathcal{R}\, (x', y') \iff x + y' = x' + y$$
est une relation d'équivalence. Montrer que deux points $(x, y)$ et $(x', y')$ sont dans une même classe si et seulement s'ils appartiennent à une même droite dont vous déterminerez la direction.

## Corrigé
On remarque que $x + y' = x' + y \iff x - y = x' - y'$ : deux points sont en relation quand ils ont la même valeur de $x - y$.

**Réflexivité.** $x - y = x - y$, donc $(x, y) \,\mathcal{R}\, (x, y)$.

**Symétrie.** Si $x - y = x' - y'$, alors $x' - y' = x - y$.

**Transitivité.** Si $x - y = x' - y'$ et $x' - y' = x'' - y''$, alors $x - y = x'' - y''$.

$\mathcal{R}$ est donc une relation d'équivalence.

**Les classes.** La classe de $(x_0, y_0)$, avec $c = x_0 - y_0$, est
$$\{(x, y) \in \mathbb{R}^2 \mid x - y = c\} = \{(x, y) \mid y = x - c\},$$
c'est-à-dire la droite d'équation $y = x - c$, de direction le vecteur $(1, 1)$ (parallèle à la première bissectrice $y = x$).

Donc : $(x, y)$ et $(x', y')$ sont dans la même classe $\iff$ $x - y = x' - y'$ $\iff$ ils sont sur une même droite de vecteur directeur $(1, 1)$.

(Pour le dernier « $\iff$ » : si $x - y = x' - y'$, posons $t = x' - x$, alors $y' - y = t$ aussi, donc $(x', y') = (x, y) + t(1, 1)$ ; réciproquement, si $(x', y') = (x + t, y + t)$, alors $x' - y' = x - y$.)

Les classes d'équivalence sont les droites parallèles à $y = x$ : elles forment une partition du plan.

## À surveiller
- Réécrire la relation sous la forme « même valeur de $x - y$ » rend les trois propriétés immédiates : le dire explicitement.
- Donner la direction précisément (vecteur $(1, 1)$), pas seulement « une droite ».
