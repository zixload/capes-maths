---
titre: Trois systèmes (2/3) — 3 équations, 3 inconnues
chapitre: 7 · Systèmes linéaires (mini-exercices)
ordre: 9
---
## Énoncé
*Exo7, chapitre 7, mini-exercices du § 2, n° 3 (deuxième système).*

Résoudre par la méthode du pivot de Gauss :
$$\begin{cases} x_1 + 2x_2 + 3x_3 = 1 \\ x_1 + x_2 + x_3 = 2 \\ x_1 - x_2 + x_3 = 3 \end{cases}$$

## Corrigé
Pivot $x_1$ dans $L_1$ ; on élimine $x_1$ dessous :
$$\begin{cases} x_1 + 2x_2 + 3x_3 = 1 \\ \phantom{x_1} - x_2 - 2x_3 = 1 & L_2 \leftarrow L_2 - L_1 \\ \phantom{x_1} - 3x_2 - 2x_3 = 2 & L_3 \leftarrow L_3 - L_1 \end{cases}$$
Pivot $-x_2$ dans $L_2$ ; on élimine $x_2$ dans $L_3$ :
$$L_3 \leftarrow L_3 - 3L_2 : \quad 4x_3 = -1.$$
Système échelonné, 3 pivots pour 3 inconnues : une solution unique. On remonte :
- $x_3 = -\dfrac{1}{4}$ ;
- $-x_2 = 1 + 2x_3 = 1 - \dfrac{1}{2} = \dfrac{1}{2}$, donc $x_2 = -\dfrac{1}{2}$ ;
- $x_1 = 1 - 2x_2 - 3x_3 = 1 + 1 + \dfrac{3}{4} = \dfrac{11}{4}$.

$$\mathcal{S} = \left\{\left(\tfrac{11}{4},\ -\tfrac{1}{2},\ -\tfrac{1}{4}\right)\right\}.$$

**Vérification** : $\frac{11}{4} - 1 - \frac{3}{4} = 1$ ✓ ; $\frac{11}{4} - \frac{2}{4} - \frac{1}{4} = 2$ ✓ ; $\frac{11}{4} + \frac{2}{4} - \frac{1}{4} = 3$ ✓.

## À surveiller
- $L_3 - 3L_2$ : $-2x_3 - 3 \times (-2x_3) = +4x_3$ et $2 - 3 \times 1 = -1$. Bien distribuer le $-3$ sur **toute** la ligne, second membre compris.
- Écrire chaque opération ($L_2 \leftarrow L_2 - L_1$…) à côté de la ligne modifiée : c'est attendu au CAPES.
- Solution unique : on écrit quand même un **ensemble**, $\mathcal{S} = \{(\dots)\}$, avec les accolades.
