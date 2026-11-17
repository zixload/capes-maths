---
titre: Trois systèmes (3/3) — 4 équations, 4 inconnues
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 10
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 2, n° 3 (troisième système).*

Résoudre :
$$\begin{cases} x_1 + x_2 = 1 \\ x_2 + x_3 = 2 \\ x_3 + x_4 = 3 \\ x_1 + 2x_2 + 2x_3 + x_4 = 0 \end{cases}$$

## Corrigé
Les trois premières lignes sont déjà échelonnées ; on élimine dans $L_4$ avec chaque pivot, l'un après l'autre :
- $L_4 \leftarrow L_4 - L_1$ : $x_2 + 2x_3 + x_4 = -1$ ;
- $L_4 \leftarrow L_4 - L_2$ : $x_3 + x_4 = -3$ ;
- $L_4 \leftarrow L_4 - L_3$ : $0 = -6$.

La dernière ligne dit $0 = -6$, ce qui est impossible : le système n'a **aucune solution**, $\mathcal{S} = \emptyset$.

**Lecture directe** : $L_1 + L_2 + L_3$ donne $x_1 + 2x_2 + 2x_3 + x_4 = 6$, alors que $L_4$ impose que cette même expression vaille $0$.

Les trois systèmes du n° 3 couvrent ainsi les trois cas du théorème 1 : une infinité, une seule, aucune.

## À surveiller
- Une ligne « $0 = c$ » avec $c \neq 0$ : le système est **incompatible**, on s'arrête et on conclut $\mathcal{S} = \emptyset$. Une ligne « $0 = 0$ » est au contraire une équation redondante, qu'on supprime.
- Conclure par une phrase : « Le système n'a pas de solution », pas seulement « $0 = -6$ ».
