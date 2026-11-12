---
paquet: Ensembles finis et dénombrement
chapitre: 2 · Ensembles et applications
ordre: 4
---
## Définition : $E$ est fini, de cardinal $n$
Il existe une **bijection** de $E$ vers $\{1, 2, \dots, n\}$. Cet entier $n$ est unique, c'est $\mathrm{Card}\,E$. Par définition, $\mathrm{Card}\,\varnothing = 0$.

## $\mathrm{Card}(A \cup B)$ pour deux ensembles finis quelconques
$$\mathrm{Card}(A \cup B) = \mathrm{Card}\,A + \mathrm{Card}\,B - \mathrm{Card}(A \cap B).$$
On retire l'intersection, comptée deux fois.

## $E$, $F$ finis et $f : E \to F$ injective, surjective, bijective : que dire des cardinaux ?
**Injective** : $\mathrm{Card}\,E \leqslant \mathrm{Card}\,F$.

**Surjective** : $\mathrm{Card}\,E \geqslant \mathrm{Card}\,F$.

**Bijective** : $\mathrm{Card}\,E = \mathrm{Card}\,F$.

## Si $E$ et $F$ sont finis avec $\mathrm{Card}\,E = \mathrm{Card}\,F$, que dire de $f : E \to F$ ?
$$f \text{ injective} \iff f \text{ surjective} \iff f \text{ bijective}.$$
Faux pour des ensembles infinis : $n \mapsto n + 1$ est injective de $\mathbb{N}$ dans $\mathbb{N}$, mais pas surjective.

## Principe des tiroirs
Si l'on range $n$ paires de chaussettes dans $k$ tiroirs avec $n > k$, un tiroir contient au moins deux paires.

En termes d'applications : si $\mathrm{Card}\,E > \mathrm{Card}\,F$, aucune application $E \to F$ n'est injective.

## Nombre d'applications de $E$ ($n$ éléments) dans $F$ ($p$ éléments)
$$p^n.$$
Chacun des $n$ éléments de $E$ a $p$ images possibles.

## Combien y a-t-il d'applications d'un ensemble à 3 éléments dans un ensemble à 2 éléments ?
- [ ] $6$
- [x] $8$
- [ ] $9$
- [ ] $5$
$p^n = 2^3 = 8$ : chacun des 3 éléments a 2 choix. Pas $3^2$.

## Nombre d'injections de $E$ ($n$ éléments) dans $F$ ($p$ éléments), avec $n \leqslant p$
$$p \times (p-1) \times \cdots \times (p - n + 1) = \frac{p!}{(p-n)!}.$$
Le premier élément a $p$ choix, le suivant $p - 1$ (une image est déjà prise), etc.

## Nombre de bijections d'un ensemble à $n$ éléments dans lui-même
$$n!$$

## Vrai ou faux : $0! = 0$.
- [ ] Vrai
- [x] Faux
Par convention $0! = 1$ (et $1! = 1$).

## Combien de parties a un ensemble à $n$ éléments ?
$$\mathrm{Card}\,\mathcal{P}(E) = 2^n.$$
Chaque élément est dans la partie ou n'y est pas : 2 choix, $n$ fois.

## Que compte $\binom{n}{k}$ ?
Le nombre de **parties à $k$ éléments** d'un ensemble à $n$ éléments.

## Formule de $\binom{n}{k}$ avec des factorielles
$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}.$$

## Que vaut $\binom{n}{n-k}$, et pourquoi ?
$$\binom{n}{n-k} = \binom{n}{k}.$$
Choisir les $k$ éléments qu'on garde revient à choisir les $n - k$ qu'on laisse.

## Formule de Pascal
$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k} \qquad (0 < k < n).$$
On fixe un élément $a$ : les parties à $k$ éléments le contiennent ou non.

## Que vaut $\displaystyle\sum_{k=0}^{n} \binom{n}{k}$ ?
$$2^n.$$
On compte toutes les parties, rangées selon leur nombre d'éléments.

## Formule du binôme de Newton
$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k.$$

## Développe $(a + b)^3$
$$a^3 + 3a^2 b + 3a b^2 + b^3.$$
Coefficients $1, 3, 3, 1$ : la ligne 3 du triangle de Pascal.
