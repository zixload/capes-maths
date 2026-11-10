---
titre: Injectives, surjectives, bijectives ? (cinq fonctions)
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 21
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 3, n° 1.*

Les fonctions suivantes sont-elles injectives, surjectives, bijectives ? Justifier.

1. $f_1 : \mathbb{R} \to [0, +\infty[$, $x \mapsto x^2$.
2. $f_2 : [0, +\infty[ \to [0, +\infty[$, $x \mapsto x^2$.
3. $f_3 : \mathbb{N} \to \mathbb{N}$, $x \mapsto x^2$.
4. $f_4 : \mathbb{Z} \to \mathbb{Z}$, $x \mapsto x - 7$.
5. $f_5 : \mathbb{R} \to [0, +\infty[$, $x \mapsto |x|$.

## Corrigé
1. $f_1$ **n'est pas injective** : $f_1(-1) = f_1(1) = 1$ avec $-1 \neq 1$. **Surjective** : pour $y \geq 0$, $x = \sqrt{y} \in \mathbb{R}$ vérifie $f_1(x) = y$. **Pas bijective.**
2. $f_2$ **injective** : si $x, x' \geq 0$ et $x^2 = x'^2$, alors $(x - x')(x + x') = 0$ ; si $x + x' = 0$, comme $x, x' \geq 0$, $x = x' = 0$ ; sinon $x = x'$. **Surjective** : pour $y \geq 0$, $\sqrt{y} \in [0, +\infty[$ est un antécédent. **Bijective.**
3. $f_3$ **injective** : même argument que $f_2$ (les entiers naturels sont positifs). **Pas surjective** : $2$ n'a pas d'antécédent, car $1^2 = 1 < 2 < 4 = 2^2$ et le carré est croissant sur $\mathbb{N}$. **Pas bijective.**
4. $f_4$ **injective** : $x - 7 = x' - 7 \Rightarrow x = x'$. **Surjective** : pour $y \in \mathbb{Z}$, $x = y + 7 \in \mathbb{Z}$ et $f_4(x) = y$. **Bijective** (sa réciproque est $y \mapsto y + 7$).
5. $f_5$ **n'est pas injective** : $|-1| = |1|$. **Surjective** : pour $y \geq 0$, $|y| = y$. **Pas bijective.**

## À surveiller
- Injectivité : « soient $x, x'$ tels que $f(x) = f(x')$ » → $x = x'$ ; pour la réfuter, un contre-exemple $x \neq x'$.
- Surjectivité : « soit $y$ dans l'**arrivée** » → un antécédent qui est bien dans le **départ** (pour $f_3$, $\sqrt{2} \notin \mathbb{N}$).
- La même formule change de propriétés selon les ensembles de départ et d'arrivée.
