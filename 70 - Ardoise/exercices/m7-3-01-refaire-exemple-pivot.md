---
titre: Refaire seul l'exemple du pivot de Gauss
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 12
---
## Énoncé
*Exo7, chapitre 7, § 3.3 (l'exemple du cours, à refaire sans regarder).*

Résoudre par la méthode du pivot de Gauss, en écrivant chaque opération élémentaire :
$$\begin{cases} \phantom{x_1} - x_2 + 2x_3 + 13x_4 = 5 \\ x_1 - 2x_2 + 3x_3 + 17x_4 = 4 \\ -x_1 + 3x_2 - 3x_3 - 20x_4 = -1 \end{cases}$$
Aller jusqu'à la forme échelonnée **réduite**, puis donner l'ensemble des solutions.

## Corrigé
**Partie A : forme échelonnée.** Le premier coefficient de $L_1$ est nul : $L_1 \leftrightarrow L_2$.
$$\begin{cases} x_1 - 2x_2 + 3x_3 + 17x_4 = 4 \\ \phantom{x_1} - x_2 + 2x_3 + 13x_4 = 5 \\ -x_1 + 3x_2 - 3x_3 - 20x_4 = -1 \end{cases}$$
- $L_3 \leftarrow L_3 + L_1$ : $x_2 - 3x_4 = 3$.
- $L_2 \leftarrow -L_2$ : $x_2 - 2x_3 - 13x_4 = -5$.
- $L_3 \leftarrow L_3 - L_2$ : $2x_3 + 10x_4 = 8$, puis $L_3 \leftarrow \frac{1}{2} L_3$ : $x_3 + 5x_4 = 4$.

**Partie B : forme réduite** (du bas vers le haut).
- $L_2 \leftarrow L_2 + 2L_3$ : $x_2 - 3x_4 = 3$.
- $L_1 \leftarrow L_1 - 3L_3$ : $x_1 - 2x_2 + 2x_4 = -8$.
- $L_1 \leftarrow L_1 + 2L_2$ : $x_1 - 4x_4 = -2$.
$$\begin{cases} x_1 - 4x_4 = -2 \\ x_2 - 3x_4 = 3 \\ x_3 + 5x_4 = 4 \end{cases}$$

**Partie C : solutions.** $x_4$ n'a pas de pivot, c'est la variable libre :
$$\mathcal{S} = \{(4x_4 - 2,\ 3x_4 + 3,\ -5x_4 + 4,\ x_4) \mid x_4 \in \mathbb{R}\}.$$

**Vérification** avec $x_4 = 0$, soit $(-2, 3, 4, 0)$ : $-3 + 8 = 5$ ✓ ; $-2 - 6 + 12 = 4$ ✓ ; $2 + 9 - 12 = -1$ ✓.

## À surveiller
- Partie A : de haut en bas, on crée des zéros **sous** chaque pivot. Partie B : de bas en haut, on crée des zéros **au-dessus**.
- Le pivot sert à éliminer, mais on ne le modifie pas pendant qu'on s'en sert : une seule ligne change à chaque opération.
- Résultat sous forme d'ensemble, avec le paramètre et « $\mid x_4 \in \mathbb{R}$ ».
