---
titre: Représenter deux parties de $\mathbb{R}^2$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 5
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 1, n° 5.*

Représenter les sous-ensembles de $\mathbb{R}^2$ suivants :

1. $\big(\left]0, 1\right[ \cup \left[2, 3\right[\big) \times [-1, 1]$ ;
2. $\big(\mathbb{R} \setminus (\left]0, 1\right[ \cup \left[2, 3\right[)\big) \times \big((\mathbb{R} \setminus [-1, 1]) \cap [0, 2]\big)$.

Faire le dessin dans ton cahier et préciser quels bords sont inclus.

## Corrigé
1. C'est l'ensemble des points $(x, y)$ avec $x \in \left]0,1\right[ \cup \left[2,3\right[$ et $y \in [-1, 1]$ : **deux rectangles** verticaux, $\left]0,1\right[ \times [-1,1]$ et $\left[2,3\right[ \times [-1,1]$.
   Bords : les côtés horizontaux $y = \pm 1$ sont inclus ; les côtés verticaux $x = 0$, $x = 1$ et $x = 3$ sont exclus, le côté $x = 2$ est inclus.
2. On simplifie chaque facteur :
   - $\mathbb{R} \setminus (\left]0,1\right[ \cup \left[2,3\right[) = \left]-\infty, 0\right] \cup \left[1, 2\right[ \cup \left[3, +\infty\right[$ ;
   - $(\mathbb{R} \setminus [-1,1]) \cap [0,2] = \left]1, 2\right]$.

   C'est donc $\big(\left]-\infty, 0\right] \cup \left[1, 2\right[ \cup \left[3, +\infty\right[\big) \times \left]1, 2\right]$ : une bande horizontale entre $y = 1$ (exclu) et $y = 2$ (inclus), dont on a retiré les parties au-dessus de $\left]0,1\right[$ et de $\left[2,3\right[$. On obtient trois morceaux : une demi-bande à gauche ($x \leq 0$), un rectangle $\left[1,2\right[ \times \left]1,2\right]$, et une demi-bande à droite ($x \geq 3$).

## À surveiller
- Simplifier chaque facteur avant de dessiner.
- Un produit $I \times J$ d'intervalles est un rectangle (ou une bande) : $x$ dans $I$, $y$ dans $J$.
- Bien marquer les bords inclus (trait plein) et exclus (pointillés).
