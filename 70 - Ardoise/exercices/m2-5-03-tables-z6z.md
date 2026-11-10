---
titre: Tables d'addition et de multiplication de $\mathbb{Z}/6\mathbb{Z}$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 43
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 5, n° 3 (première partie).*

On définit une addition sur $\mathbb{Z}/n\mathbb{Z}$ par $\overline{p} + \overline{q} = \overline{p + q}$. Calculer la table d'addition dans $\mathbb{Z}/6\mathbb{Z}$ (c'est-à-dire toutes les sommes $\overline{p} + \overline{q}$ pour $\overline{p}, \overline{q} \in \mathbb{Z}/6\mathbb{Z}$). Même chose avec la multiplication $\overline{p} \times \overline{q} = \overline{p \times q}$.

*Conseil : sur ton cahier puis photo, c'est plus confortable qu'à la souris.*

## Corrigé
On calcule $p + q$ (ou $p \times q$) puis on prend le reste de la division par $6$. Dans les tables, on écrit $k$ pour $\overline{k}$.

**Addition dans $\mathbb{Z}/6\mathbb{Z}$**

| $+$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **0** | 0 | 1 | 2 | 3 | 4 | 5 |
| **1** | 1 | 2 | 3 | 4 | 5 | 0 |
| **2** | 2 | 3 | 4 | 5 | 0 | 1 |
| **3** | 3 | 4 | 5 | 0 | 1 | 2 |
| **4** | 4 | 5 | 0 | 1 | 2 | 3 |
| **5** | 5 | 0 | 1 | 2 | 3 | 4 |

**Multiplication dans $\mathbb{Z}/6\mathbb{Z}$**

| $\times$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **0** | 0 | 0 | 0 | 0 | 0 | 0 |
| **1** | 0 | 1 | 2 | 3 | 4 | 5 |
| **2** | 0 | 2 | 4 | 0 | 2 | 4 |
| **3** | 0 | 3 | 0 | 3 | 0 | 3 |
| **4** | 0 | 4 | 2 | 0 | 4 | 2 |
| **5** | 0 | 5 | 4 | 3 | 2 | 1 |

Par exemple $\overline{4} \times \overline{5} = \overline{20} = \overline{2}$ car $20 = 3 \times 6 + 2$.

**À remarquer :** $\overline{2} \times \overline{3} = \overline{6} = \overline{0}$ alors que $\overline{2} \neq \overline{0}$ et $\overline{3} \neq \overline{0}$ : dans $\mathbb{Z}/6\mathbb{Z}$, un produit peut être nul sans qu'aucun facteur ne le soit.

## À surveiller
- Toujours réduire le résultat dans $\{0, 1, \dots, 5\}$ (reste de la division par 6).
- Les tables sont symétriques par rapport à la diagonale (l'addition et la multiplication sont commutatives) : ça permet de vérifier.
