---
paquet: Relations d'équivalence et $\mathbb{Z}/n\mathbb{Z}$
chapitre: 2 · Ensembles et applications
ordre: 5
---
## Les trois propriétés d'une relation d'équivalence $\mathcal{R}$ sur $E$
@ § 5.1 · Définition 8 · 3 propriétés
**Réflexive** : $\forall x \in E,\ x \,\mathcal{R}\, x$.

**Symétrique** : $\forall x, y \in E,\ x \,\mathcal{R}\, y \Rightarrow y \,\mathcal{R}\, x$.

**Transitive** : $\forall x, y, z \in E,\ (x \,\mathcal{R}\, y \text{ et } y \,\mathcal{R}\, z) \Rightarrow x \,\mathcal{R}\, z$.

## Sur l'ensemble des droites du plan, laquelle est une relation d'équivalence ?
@ § 5.2 · Exemple 9
- [x] « être parallèle à »
- [ ] « être perpendiculaire à »
- [ ] « couper en exactement un point »
« Perpendiculaire » n'est ni réflexive ni transitive. « Couper en exactement un point » n'est pas réflexive : une droite se coupe elle-même en une infinité de points.

## Pourquoi $\leqslant$ sur $\mathbb{R}$ n'est-elle pas une relation d'équivalence ?
@ § 5.2 · Exemple 9
Elle n'est pas **symétrique** : $1 \leqslant 2$ mais on n'a pas $2 \leqslant 1$.

## Classe d'équivalence de $x$
@ § 5.3 · Définition 9 : classe d'équivalence
$$\mathrm{cl}(x) = \{y \in E \mid y \,\mathcal{R}\, x\} \subset E,$$
notée aussi $\overline{x}$. Tout $y \in \mathrm{cl}(x)$ est un **représentant** de cette classe.

## $\mathrm{cl}(x) = \mathrm{cl}(y)$ équivaut à…
@ § 5.3 · Proposition 13, point 1 sur 3
$$x \,\mathcal{R}\, y.$$

## Deux classes d'équivalence sont toujours…
@ § 5.3 · Proposition 13, point 2 sur 3
Soit **égales**, soit **disjointes** : $\mathrm{cl}(x) = \mathrm{cl}(y)$ ou $\mathrm{cl}(x) \cap \mathrm{cl}(y) = \varnothing$.

## Que forment les classes d'équivalence ?
@ § 5.3 · Proposition 13 : partition
Une **partition** de $E$ : chaque élément de $E$ est dans une et une seule classe.

## Définition : $a \equiv b \pmod n$
@ § 5.3 · Exemple 10 : congruence
$a - b$ est un **multiple de $n$** :
$$\exists k \in \mathbb{Z},\ a - b = kn.$$
Cela revient à dire que $a$ et $b$ ont le même reste dans la division euclidienne par $n$.

## Vrai ou faux : $-1 \equiv 20 \pmod 7$.
@ § 5.3 · Exemple 10
- [x] Vrai
- [ ] Faux
$-1 - 20 = -21 = (-3) \times 7$, qui est un multiple de 7.

## Dans $\mathbb{Z}/n\mathbb{Z}$, qu'est-ce que la classe $\overline{a}$ ?
@ § 5.4 · L'ensemble ℤ/nℤ
$$\overline{a} = \{b \in \mathbb{Z} \mid b \equiv a \pmod n\} = \{a + kn \mid k \in \mathbb{Z}\} = a + n\mathbb{Z}.$$

## Les éléments de $\mathbb{Z}/n\mathbb{Z}$ ; combien y en a-t-il ?
@ § 5.4 · ℤ/nℤ · n éléments
$$\mathbb{Z}/n\mathbb{Z} = \{\overline{0}, \overline{1}, \dots, \overline{n-1}\} :$$
exactement $n$ éléments, car $\overline{n} = \overline{0}$, $\overline{n+1} = \overline{1}$, etc.

## Dans $\mathbb{Z}/7\mathbb{Z}$, la classe $\overline{23}$ est égale à…
@ § 5.4 · ℤ/nℤ (exemple)
- [ ] $\overline{0}$
- [x] $\overline{2}$
- [ ] $\overline{3}$
- [ ] aucune : $23 > 7$
$23 = 3 \times 7 + 2$, donc $23 \equiv 2 \pmod 7$ et $\overline{23} = \overline{2}$.

## Addition et multiplication dans $\mathbb{Z}/n\mathbb{Z}$
@ § 5.4 · ℤ/nℤ : opérations
$$\overline{p} + \overline{q} = \overline{p + q}, \qquad \overline{p} \times \overline{q} = \overline{p \times q}.$$
Dans $\mathbb{Z}/6\mathbb{Z}$ : $\overline{4} + \overline{5} = \overline{9} = \overline{3}$.

## Vrai ou faux : dans $\mathbb{Z}/6\mathbb{Z}$, le produit de deux classes non nulles est toujours non nul.
@ § 5.4 · ℤ/nℤ (Remarque)
- [ ] Vrai
- [x] Faux
$\overline{2} \times \overline{3} = \overline{6} = \overline{0}$. Tes tables de $\mathbb{Z}/5\mathbb{Z}$ montrent qu'avec $n = 5$ cela n'arrive pas.
