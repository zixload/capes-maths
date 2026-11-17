---
titre: Revenir en arrière après une opération élémentaire
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 15
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 3, n° 3.*

Si l'on passe d'un système $(S)$ par une des trois opérations élémentaires à un système $(S')$, quelle opération permet de passer de $(S')$ à $(S)$ ? Traiter les trois opérations, et expliquer ce que cela entraîne pour les solutions de $(S)$ et $(S')$.

## Corrigé
**$L_i \leftarrow \lambda L_i$ avec $\lambda \neq 0$** : on revient par $L_i \leftarrow \frac{1}{\lambda} L_i$. C'est possible justement parce que $\lambda \neq 0$. Avec $\lambda = 0$, la ligne deviendrait $0 = 0$ et on aurait perdu l'équation.

**$L_i \leftarrow L_i + \lambda L_j$ avec $j \neq i$** : on revient par $L_i \leftarrow L_i - \lambda L_j$. Ça marche parce que $L_j$ n'a pas changé : $(L_i + \lambda L_j) - \lambda L_j = L_i$. La condition $j \neq i$ est indispensable : avec $L_i \leftarrow L_i - L_i$, la ligne deviendrait $0 = 0$.

**$L_i \leftrightarrow L_j$** : on revient par la même opération, $L_i \leftrightarrow L_j$.

**Conséquence.** Chaque équation de $(S')$ est une combinaison des équations de $(S)$, donc toute solution de $(S)$ est solution de $(S')$. Et comme on peut revenir de $(S')$ à $(S)$ par une opération élémentaire, toute solution de $(S')$ est solution de $(S)$. Les deux systèmes ont donc le même ensemble de solutions : ils sont **équivalents**. C'est ce qui justifie la méthode du pivot.

## À surveiller
- C'est une preuve par **double inclusion** (chapitre 2) : solutions de $(S)$ ⊂ solutions de $(S')$, puis l'inverse.
- Savoir dire **pourquoi** $\lambda \neq 0$ et $j \neq i$ : sans ces conditions, on perd une équation et on ne peut plus revenir en arrière.
