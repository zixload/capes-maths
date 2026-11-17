---
titre: Trois systèmes (1/3) — 3 équations, 4 inconnues
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 8
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 2, n° 3 (premier système).*

Résoudre le système
$$\begin{cases} x_1 + 2x_2 + 3x_3 + 4x_4 = 0 \\ \phantom{x_1 + {}} x_2 + 2x_3 + 3x_4 = 9 \\ \phantom{x_1 + x_2 + {}} x_3 + 2x_4 = 0 \end{cases}$$
et donner l'ensemble des solutions.

## Corrigé
Le système est déjà **échelonné** : on remonte depuis la dernière ligne. Il y a 4 inconnues et 3 pivots ($x_1$, $x_2$, $x_3$), donc une variable libre : $x_4$.

- $L_3$ : $x_3 = -2x_4$.
- $L_2$ : $x_2 = 9 - 2x_3 - 3x_4 = 9 + 4x_4 - 3x_4 = 9 + x_4$.
- $L_1$ : $x_1 = -2x_2 - 3x_3 - 4x_4 = -18 - 2x_4 + 6x_4 - 4x_4 = -18$.

$$\mathcal{S} = \{(-18,\ 9 + x_4,\ -2x_4,\ x_4) \mid x_4 \in \mathbb{R}\}.$$
Une infinité de solutions, avec un paramètre. $x_1$ vaut toujours $-18$ : une coordonnée constante n'a rien d'anormal.

**Vérification** avec $x_4 = 1$, soit $(-18, 10, -2, 1)$ : $-18 + 20 - 6 + 4 = 0$ ✓, $10 - 4 + 3 = 9$ ✓, $-2 + 2 = 0$ ✓.

## À surveiller
- Erreur du 13/11 : signe en remplaçant. Ici $-3x_3 = -3 \times (-2x_4) = +6x_4$ : écrire le produit avant de simplifier.
- Un seul paramètre ($x_4$), et **toutes** les coordonnées écrites avec lui, y compris $x_4$ lui-même en 4e position. Ne pas oublier « $\mid x_4 \in \mathbb{R}$ ».
- Vérifier dans le système **de départ** avec une valeur du paramètre.
