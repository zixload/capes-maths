---
titre: Encadrer les moyennes arithmétique et géométrique
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 11
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 2, n° 1 (raisonnement direct).*

Soient $a, b \in \mathbb{R}_+$. Montrer que si $a \leq b$, alors
$$a \leq \frac{a+b}{2} \leq b \qquad \text{et} \qquad a \leq \sqrt{ab} \leq b.$$

## Corrigé
Soient $a, b \in \mathbb{R}_+$. Supposons $a \leq b$.

**Moyenne arithmétique.** En ajoutant $a$ aux deux membres de $a \leq b$ : $2a \leq a + b$. En ajoutant $b$ : $a + b \leq 2b$. Donc $2a \leq a + b \leq 2b$, et en divisant par $2 > 0$ : $a \leq \frac{a+b}{2} \leq b$.

**Moyenne géométrique.** Comme $a \geq 0$, multiplier $a \leq b$ par $a$ conserve le sens : $a^2 \leq ab$. Comme $b \geq 0$, multiplier $a \leq b$ par $b$ donne $ab \leq b^2$. Donc $a^2 \leq ab \leq b^2$, trois nombres de $[0, +\infty[$.
La fonction racine carrée est croissante sur $[0, +\infty[$, donc $\sqrt{a^2} \leq \sqrt{ab} \leq \sqrt{b^2}$. Comme $a, b \geq 0$, $\sqrt{a^2} = a$ et $\sqrt{b^2} = b$ : $a \leq \sqrt{ab} \leq b$.

## À surveiller
- Multiplier une inégalité par un nombre : dire qu'il est **positif** (ici $a \geq 0$, $b \geq 0$).
- Pour appliquer la croissance de la racine, vérifier que les nombres sont dans $[0, +\infty[$.
- $\sqrt{a^2} = a$ seulement parce que $a \geq 0$.
