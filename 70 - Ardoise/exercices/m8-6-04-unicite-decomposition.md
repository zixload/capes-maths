---
titre: Unicité de la décomposition symétrique + antisymétrique
chapitre: 8 · Matrices (mini-exercices)
ordre: 20
---
## Énoncé
*Exo7, chapitre 8, mini-exercices du § 6, n° 6.*

Le cours montre que toute matrice carrée $A$ s'écrit $A = S + T$ avec $S$ symétrique et $T$ antisymétrique (exemple 24). Montrer que cette décomposition est **unique**.

## Corrigé
Méthode classique de l'unicité (comme pour l'inverse, Proposition 5) : on suppose **deux** décompositions et on montre qu'elles sont égales.

Supposons $A = S + T = S' + T'$ avec $S, S'$ symétriques et $T, T'$ antisymétriques. Alors
$$M := S - S' = T' - T.$$
- $M = S - S'$ est symétrique : $M^T = S^T - S'^T = S - S' = M$.
- $M = T' - T$ est antisymétrique : $M^T = T'^T - T^T = -T' + T = -M$.

Donc $M = M^T = -M$, d'où $2M = 0$ et $M = 0$. Ainsi $S = S'$ et $T = T'$ : la décomposition est unique.

*Bonus* : en transposant $A = S + T$, on obtient $A^T = S - T$, d'où $S = \frac12(A + A^T)$ et $T = \frac12(A - A^T)$ : les formules du cours sont les seules possibles.

## À surveiller
- Unicité = « supposons deux objets qui conviennent, montrons qu'ils sont égaux ». Ne pas confondre avec l'existence (déjà faite dans le cours).
- Une matrice à la fois symétrique et antisymétrique est nulle : c'est le cœur de la preuve, à justifier ($M = -M \Rightarrow M = 0$).
