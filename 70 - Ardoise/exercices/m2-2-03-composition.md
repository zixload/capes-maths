---
titre: Composer trois fonctions
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 13
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 2, n° 3.*

Soient $f, g, h : \mathbb{R} \to \mathbb{R}$ définies par
$$f(x) = x^2, \qquad g(x) = 2x + 1, \qquad h(x) = x^3 - 1.$$

1. Calculer $f \circ (g \circ h)(x)$ pour tout réel $x$.
2. Calculer $(f \circ g) \circ h(x)$ pour tout réel $x$.
3. Que constate-t-on ?

## Corrigé
1. Pour tout réel $x$ : $g \circ h(x) = g(h(x)) = 2(x^3 - 1) + 1 = 2x^3 - 1$.
   Donc $f \circ (g \circ h)(x) = f(2x^3 - 1) = (2x^3 - 1)^2$.
2. Pour tout réel $x$ : $f \circ g(x) = f(g(x)) = (2x + 1)^2$.
   Donc $(f \circ g) \circ h(x) = (f \circ g)(h(x)) = \big(2(x^3 - 1) + 1\big)^2 = (2x^3 - 1)^2$.
3. Les deux applications sont égales : $f \circ (g \circ h) = (f \circ g) \circ h$. La composition est **associative**, on peut donc écrire $f \circ g \circ h$ sans parenthèses. (Elle n'est pas commutative pour autant.)

## À surveiller
- $g \circ f(x) = g(f(x))$ : on applique d'abord la fonction de **droite**.
- Composer n'est pas multiplier : ne jamais écrire « $gf(x)$ » ni faire le produit $g(x) \times f(x)$.
- Écrire les étapes intermédiaires ($g \circ h(x) = \dots$ avant $f \circ (g \circ h)(x)$).
