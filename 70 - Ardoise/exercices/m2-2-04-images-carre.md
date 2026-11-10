---
titre: Images directes et réciproques par $x \mapsto x^2$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 14
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 2, n° 4.*

Pour la fonction $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = x^2$, représenter et calculer :

$f(\left[0, 1\right[)$, $\ f(\mathbb{R})$, $\ f(\left]-1, 2\right[)$, $\ f^{-1}(\left[1, 2\right[)$, $\ f^{-1}([-1, 1])$, $\ f^{-1}(\{3\})$, $\ f^{-1}(\mathbb{R} \setminus \mathbb{N})$.

## Corrigé
Rappels : $f(A) = \{f(x) \mid x \in A\}$ et $f^{-1}(B) = \{x \in \mathbb{R} \mid f(x) \in B\}$.

- $f(\left[0,1\right[) = \left[0, 1\right[$ : le carré est strictement croissant sur $[0, +\infty[$, et tout $y \in [0,1[$ est atteint en $\sqrt{y} \in [0,1[$.
- $f(\mathbb{R}) = \left[0, +\infty\right[$ : un carré est positif, et tout $y \geq 0$ vaut $(\sqrt{y})^2$.
- $f(\left]-1,2\right[) = \left[0, 4\right[$ : pour $x \in \left]-1, 2\right[$, $|x| < 2$ donc $0 \leq x^2 < 4$ ; tout $y \in [0,4[$ est atteint en $\sqrt{y} \in [0, 2[$. (Ce n'est pas $\left]1, 4\right[$ : la valeur $0$ est atteinte en $0$.)
- $f^{-1}(\left[1,2\right[) = \{x \mid 1 \leq x^2 < 2\} = \left]-\sqrt{2}, -1\right] \cup \left[1, \sqrt{2}\right[$.
- $f^{-1}([-1,1]) = \{x \mid -1 \leq x^2 \leq 1\} = \{x \mid x^2 \leq 1\} = [-1, 1]$.
- $f^{-1}(\{3\}) = \{x \mid x^2 = 3\} = \{-\sqrt{3}, \sqrt{3}\}$.
- $f^{-1}(\mathbb{R} \setminus \mathbb{N}) = \{x \mid x^2 \notin \mathbb{N}\} = \mathbb{R} \setminus \{\pm\sqrt{n} \mid n \in \mathbb{N}\}$.

## À surveiller
- $f(A)$ est une partie de l'**arrivée**, $f^{-1}(B)$ une partie du **départ**.
- $f^{-1}(B)$ existe même si $f$ n'est pas bijective : c'est une notation, pas une fonction réciproque.
- Penser aux valeurs négatives de $x$ pour l'image réciproque (deux morceaux symétriques).
