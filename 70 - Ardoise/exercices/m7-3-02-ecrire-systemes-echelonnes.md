---
titre: Écrire des systèmes échelonnés, réduits ou non
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 13
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 3, n° 1.*

Écrire un système linéaire à 4 équations et 5 inconnues qui soit échelonné mais pas réduit. Idem avec échelonné, non réduit, dont tous les coefficients sont 0 ou $+1$. Idem avec échelonné et réduit. Justifier à chaque fois.

## Corrigé
Beaucoup de réponses possibles. Il faut que le nombre de zéros en début de ligne augmente **strictement** d'une ligne à la suivante.

**Échelonné, pas réduit :**
$$\begin{cases} 2x_1 + x_2 + x_3 + x_4 + x_5 = 1 \\ \phantom{2x_1 + {}} x_2 + 3x_3 + x_4 + x_5 = 2 \\ \phantom{2x_1 + x_2 + 3{}} x_3 + x_4 + x_5 = 3 \\ \phantom{2x_1 + x_2 + 3x_3 + {}} x_4 + 2x_5 = 4 \end{cases}$$
Zéros en tête : 0, 1, 2, 3, donc échelonné. Pas réduit : le premier coefficient de $L_1$ vaut 2 (et non 1).

**Échelonné, non réduit, coefficients 0 ou 1 :**
$$\begin{cases} x_1 + x_2 + x_3 + x_4 + x_5 = 1 \\ \phantom{x_1 + {}} x_2 + x_3 + x_4 + x_5 = 1 \\ \phantom{x_1 + x_2 + {}} x_3 + x_4 + x_5 = 1 \\ \phantom{x_1 + x_2 + x_3 + {}} x_4 + x_5 = 1 \end{cases}$$
Échelonné, chaque pivot vaut 1, mais pas réduit : la colonne de $x_2$ contient un autre 1 que le pivot (dans $L_1$).

**Échelonné réduit :**
$$\begin{cases} x_1 + 2x_5 = 1 \\ x_2 - x_5 = 2 \\ x_3 + 3x_5 = 0 \\ x_4 + x_5 = 4 \end{cases}$$
Chaque pivot vaut 1 et c'est le seul coefficient non nul de sa colonne ($x_1$, $x_2$, $x_3$, $x_4$). La colonne de $x_5$ n'a pas de pivot : elle peut contenir n'importe quoi.

## À surveiller
- Réduit = **deux** conditions en plus d'échelonné : pivots égaux à 1, et seul non nul de **leur** colonne. Les colonnes sans pivot ne sont pas concernées.
- Justifier en citant la définition (compter les zéros en tête, regarder les colonnes des pivots), pas seulement « on voit que ».
