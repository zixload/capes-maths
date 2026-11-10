---
titre: Montrer que $x \mapsto \frac{1}{x-1}$ est bijective et calculer sa réciproque
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 22
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 3, n° 2.*

Montrer que la fonction $f : \left]1, +\infty\right[ \to \left]0, +\infty\right[$ définie par $f(x) = \dfrac{1}{x - 1}$ est bijective. Calculer sa bijection réciproque.

## Corrigé
D'abord, $f$ est bien définie : si $x > 1$, alors $x - 1 > 0$ et $f(x) = \frac{1}{x-1} > 0$.

Soit $y \in \left]0, +\infty\right[$. On cherche les $x \in \left]1, +\infty\right[$ tels que $f(x) = y$ :
$$\frac{1}{x - 1} = y \iff x - 1 = \frac{1}{y} \iff x = 1 + \frac{1}{y}$$
(on peut inverser car $y \neq 0$ et $x - 1 \neq 0$).
Et $x = 1 + \frac{1}{y}$ appartient bien à $\left]1, +\infty\right[$, puisque $\frac{1}{y} > 0$.

Ainsi tout $y \in \left]0, +\infty\right[$ a **exactement un** antécédent : $f$ est bijective. Sa bijection réciproque est
$$f^{-1} : \left]0, +\infty\right[ \to \left]1, +\infty\right[, \qquad y \mapsto 1 + \frac{1}{y}.$$

(Vérification : $f(f^{-1}(y)) = \frac{1}{1/y} = y$ et $f^{-1}(f(x)) = 1 + (x - 1) = x$.)

## À surveiller
- Vérifier que l'antécédent trouvé est dans l'**ensemble de départ** $\left]1, +\infty\right[$.
- « Exactement un antécédent » donne à la fois l'injectivité (au plus un) et la surjectivité (au moins un).
- Donner $f^{-1}$ avec son départ et son arrivée.
