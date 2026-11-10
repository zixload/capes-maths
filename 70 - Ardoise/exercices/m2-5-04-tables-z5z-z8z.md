---
titre: Tables de $\mathbb{Z}/5\mathbb{Z}$ et de $\mathbb{Z}/8\mathbb{Z}$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 44
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 5, n° 3 (suite).*

Mêmes questions que pour $\mathbb{Z}/6\mathbb{Z}$ avec $\mathbb{Z}/5\mathbb{Z}$, puis $\mathbb{Z}/8\mathbb{Z}$ : calculer la table d'addition $\overline{p} + \overline{q} = \overline{p + q}$ et la table de multiplication $\overline{p} \times \overline{q} = \overline{p \times q}$.

*Conseil : sur ton cahier puis photo, c'est plus confortable qu'à la souris.*

## Corrigé
On écrit $k$ pour $\overline{k}$.

**$\mathbb{Z}/5\mathbb{Z}$, addition**

| $+$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **0** | 0 | 1 | 2 | 3 | 4 |
| **1** | 1 | 2 | 3 | 4 | 0 |
| **2** | 2 | 3 | 4 | 0 | 1 |
| **3** | 3 | 4 | 0 | 1 | 2 |
| **4** | 4 | 0 | 1 | 2 | 3 |

**$\mathbb{Z}/5\mathbb{Z}$, multiplication**

| $\times$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **0** | 0 | 0 | 0 | 0 | 0 |
| **1** | 0 | 1 | 2 | 3 | 4 |
| **2** | 0 | 2 | 4 | 1 | 3 |
| **3** | 0 | 3 | 1 | 4 | 2 |
| **4** | 0 | 4 | 3 | 2 | 1 |

**$\mathbb{Z}/8\mathbb{Z}$, addition**

| $+$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| **0** | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| **1** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 0 |
| **2** | 2 | 3 | 4 | 5 | 6 | 7 | 0 | 1 |
| **3** | 3 | 4 | 5 | 6 | 7 | 0 | 1 | 2 |
| **4** | 4 | 5 | 6 | 7 | 0 | 1 | 2 | 3 |
| **5** | 5 | 6 | 7 | 0 | 1 | 2 | 3 | 4 |
| **6** | 6 | 7 | 0 | 1 | 2 | 3 | 4 | 5 |
| **7** | 7 | 0 | 1 | 2 | 3 | 4 | 5 | 6 |

**$\mathbb{Z}/8\mathbb{Z}$, multiplication**

| $\times$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **1** | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| **2** | 0 | 2 | 4 | 6 | 0 | 2 | 4 | 6 |
| **3** | 0 | 3 | 6 | 1 | 4 | 7 | 2 | 5 |
| **4** | 0 | 4 | 0 | 4 | 0 | 4 | 0 | 4 |
| **5** | 0 | 5 | 2 | 7 | 4 | 1 | 6 | 3 |
| **6** | 0 | 6 | 4 | 2 | 0 | 6 | 4 | 2 |
| **7** | 0 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

**À remarquer :**
- Dans $\mathbb{Z}/5\mathbb{Z}$, chaque ligne non nulle de la multiplication contient $1$ : tout $\overline{p} \neq \overline{0}$ a un inverse ($\overline{2} \times \overline{3} = \overline{1}$, $\overline{4} \times \overline{4} = \overline{1}$), et un produit n'est nul que si un facteur l'est.
- Dans $\mathbb{Z}/8\mathbb{Z}$ (comme dans $\mathbb{Z}/6\mathbb{Z}$), ce n'est pas le cas : $\overline{2} \times \overline{4} = \overline{0}$, $\overline{4} \times \overline{4} = \overline{0}$, et $\overline{2}$ n'a pas d'inverse (sa ligne ne contient pas $1$).
- La différence vient de ce que $5$ est premier, pas $6$ ni $8$ : on le reverra en arithmétique.

## À surveiller
- Réduire chaque résultat modulo $n$ (reste de la division par $n$).
- Astuce de vérification : $\overline{n - 1} = \overline{-1}$, donc la dernière ligne de la multiplication est la ligne $1$ à l'envers.
