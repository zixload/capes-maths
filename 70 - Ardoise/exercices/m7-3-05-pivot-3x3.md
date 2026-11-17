---
titre: Pivot de Gauss sur un système 3 × 3
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 16
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 3, n° 4 (premier système).*

Résoudre par la méthode du pivot de Gauss :
$$\begin{cases} 2x + y + z = 3 \\ x - y + 3z = 8 \\ x + 2y - z = -3 \end{cases}$$

## Corrigé
On place en premier une ligne qui commence par $x$ avec le coefficient 1 : $L_1 \leftrightarrow L_2$.
$$\begin{cases} x - y + 3z = 8 \\ 2x + y + z = 3 \\ x + 2y - z = -3 \end{cases}$$
- $L_2 \leftarrow L_2 - 2L_1$ : $3y - 5z = -13$.
- $L_3 \leftarrow L_3 - L_1$ : $3y - 4z = -11$.
- $L_3 \leftarrow L_3 - L_2$ : $z = 2$.

Système échelonné, 3 pivots : solution unique. On remonte : $3y = -13 + 5z = -3$ donc $y = -1$ ; $x = 8 + y - 3z = 8 - 1 - 6 = 1$.
$$\mathcal{S} = \{(1,\ -1,\ 2)\}.$$

**Vérification** : $2 - 1 + 2 = 3$ ✓ ; $1 + 1 + 6 = 8$ ✓ ; $1 - 2 - 2 = -3$ ✓.

## À surveiller
- Échanger les lignes pour avoir un pivot égal à 1 évite les fractions : c'est permis ($L_i \leftrightarrow L_j$).
- $L_2 - 2L_1$ : $1 - 2 \times (-1) = 3$ pour $y$, $1 - 2 \times 3 = -5$ pour $z$, $3 - 2 \times 8 = -13$. Attention aux signes, écrire les produits.
