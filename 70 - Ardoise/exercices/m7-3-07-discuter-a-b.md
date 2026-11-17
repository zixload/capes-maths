---
titre: Discuter un système selon deux paramètres
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 18
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 3, n° 5.*

Résoudre le système suivant, selon les valeurs de $a, b \in \mathbb{R}$ :
$$\begin{cases} x + y - z = a \\ -x + 2z = b \\ 2y + 2z = 4 \end{cases}$$

## Corrigé
- $L_2 \leftarrow L_2 + L_1$ : $y + z = a + b$.
- $L_3 \leftarrow L_3 - 2L_2$ : $0 = 4 - 2(a + b)$.

Le système est équivalent à
$$\begin{cases} x + y - z = a \\ y + z = a + b \\ 0 = 4 - 2(a + b) \end{cases}$$

**Cas $a + b \neq 2$** : la dernière ligne est fausse, $\mathcal{S} = \emptyset$.

**Cas $a + b = 2$** : la dernière ligne devient $0 = 0$, on la supprime. Il reste $y + z = 2$ et $x + y - z = a$. Variable libre $z$ : $y = 2 - z$, puis $x = a - y + z = a - 2 + 2z$.
$$\mathcal{S} = \{(a - 2 + 2z,\ 2 - z,\ z) \mid z \in \mathbb{R}\}.$$
Vérification de $L_2$ : $-(a - 2 + 2z) + 2z = 2 - a = b$ ✓, puisque $a + b = 2$.

Il n'y a jamais de solution unique : soit aucune, soit une droite de solutions.

## À surveiller
- Avec des paramètres, on mène le pivot **sans diviser par une expression qui peut s'annuler**, puis on fait des cas seulement à la fin, sur la ligne qui pose problème.
- Annoncer clairement chaque cas (« Si $a + b \neq 2$… », « Si $a + b = 2$… ») et conclure chacun.
- Dans le cas $a + b = 2$, $b$ a disparu du résultat : c'est normal, $b = 2 - a$ est imposé.
