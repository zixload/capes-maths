---
paquet: Injection, surjection, bijection
chapitre: 2 · Ensembles et applications
ordre: 3
---
## Définition : $f : E \to F$ est injective
@ § 3.1 · Définition 3 : injective
$$\forall x, x' \in E,\ f(x) = f(x') \Rightarrow x = x'.$$
Deux éléments qui ont la même image sont égaux.

## Définition : $f : E \to F$ est surjective
@ § 3.1 · Définition 4 : surjective
$$\forall y \in F,\ \exists x \in E,\ y = f(x).$$
Autrement dit $f(E) = F$ : tout l'ensemble d'arrivée est atteint.

## Définition : $f : E \to F$ est bijective
@ § 3.2 · Définition 5 : bijective
Injective **et** surjective. Cela équivaut à :
$$\forall y \in F,\ \exists !\, x \in E,\ y = f(x).$$

## En nombre d'antécédents de chaque $y \in F$ : injective, surjective, bijective
@ § 3.1 et 3.2 · Définitions 3, 4, 5 (Remarques)
**Injective** : au plus un antécédent.

**Surjective** : au moins un.

**Bijective** : exactement un.

## Vrai ou faux : « $f$ injective » équivaut à « $\forall x, x' \in E,\ x \neq x' \Rightarrow f(x) \neq f(x')$ ».
@ § 3.1 · Définition 3 (contraposée)
- [x] Vrai
- [ ] Faux
C'est la contraposée de la définition : deux éléments distincts ont des images distinctes.

## Comment rédiger la preuve que $f$ est injective ?
@ § 3.1 · Définition 3 (Exemple 3)
« **Soient** $x, x' \in E$ **tels que** $f(x) = f(x')$. … **Donc** $x = x'$. »

## Comment prouver que $f$ n'est pas injective ?
@ § 3.1 · Définition 3 (Exemple 3)
Trouver $x \neq x'$ avec $f(x) = f(x')$.

Exemple : pour $x \mapsto x^2$ sur $\mathbb{R}$, $f(-1) = f(1)$.

## Comment prouver que $f$ n'est pas surjective ?
@ § 3.1 · Définition 4
Trouver un $y \in F$ qui n'a **aucun** antécédent.

Exemple : pour $x \mapsto x^2$ de $\mathbb{R}$ dans $\mathbb{R}$, $y = -1$.

## L'application $f : \mathbb{R} \to \mathbb{R},\ x \mapsto x^2$ est…
@ § 3.1 · Exemple 3
- [ ] injective, mais pas surjective
- [ ] surjective, mais pas injective
- [ ] bijective
- [x] ni injective, ni surjective
$f(-1) = f(1)$ et $-1$ n'a pas d'antécédent. Mais de $[0, +\infty[$ dans $[0, +\infty[$, elle est bijective : les ensembles de départ et d'arrivée font partie de l'application.

## Caractérisation : $f : E \to F$ est bijective si et seulement s'il existe…
@ § 3.2 · Proposition 1
… une application $g : F \to E$ telle que
$$f \circ g = \mathrm{id}_F \quad\text{et}\quad g \circ f = \mathrm{id}_E.$$
Cette $g$ est unique, bijective : c'est la bijection réciproque $f^{-1}$.

## Comment trouve-t-on la bijection réciproque de $f : \mathbb{R} \to \mathbb{R},\ x \mapsto 2x + 1$ ?
@ § 3.2 · Proposition 1 (bijection réciproque)
On résout $y = 2x + 1$ en $x$ : pour tout $y$, il y a une unique solution $x = \dfrac{y - 1}{2}$. Donc
$$f^{-1}(y) = \frac{y - 1}{2}.$$

## Si $f$ et $g$ sont bijectives, que vaut $(g \circ f)^{-1}$ ?
@ § 3.2 · Proposition 2
$$(g \circ f)^{-1} = f^{-1} \circ g^{-1}.$$
L'ordre s'inverse : on enlève les chaussures avant les chaussettes.
