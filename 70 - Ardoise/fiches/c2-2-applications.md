---
paquet: Applications
chapitre: 2 · Ensembles et applications
ordre: 2
---
## Qu'est-ce qu'une application $f : E \to F$ ?
@ § 2.1 · Définitions : application
Une correspondance qui associe à **chaque** élément $x \in E$ **un unique** élément $f(x) \in F$.

## Graphe d'une application $f : E \to F$
@ § 2.1 · Définitions : graphe
$$\Gamma_f = \{(x, f(x)) \mid x \in E\} \subset E \times F,$$
autrement dit $(x, y) \in \Gamma_f \iff y = f(x)$.

## Quand deux applications $f, g : E \to F$ sont-elles égales ?
@ § 2.1 · Définitions : égalité
Quand $\forall x \in E,\ f(x) = g(x)$.

Négation : $\exists x \in E,\ f(x) \neq g(x)$.

## Que vaut $g \circ f(x)$, et dans quel ordre agit-on ?
@ § 2.1 · Définitions : composition
$$g \circ f(x) = g\big(f(x)\big).$$
On applique **d'abord $f$, puis $g$** : « $g$ rond $f$ » se lit de droite à gauche.

## Avec $f(x) = 2x$ et $g(x) = x + 3$, que vaut $g \circ f(x)$ ?
@ § 2.1 · Composition (exemple)
- [x] $2x + 3$
- [ ] $2x + 6$
- [ ] $2x(x + 3)$
- [ ] $3x + 3$
$g \circ f(x) = g(2x) = 2x + 3$. En revanche, $f \circ g(x) = 2(x + 3) = 2x + 6$. Composer n'est **pas** multiplier.

## Vrai ou faux : en général, $g \circ f = f \circ g$.
@ § 2.1 · Composition
- [ ] Vrai
- [x] Faux
Avec $f(x) = x + 1$ et $g(x) = x^2$ : $g \circ f(x) = (x+1)^2$ mais $f \circ g(x) = x^2 + 1$.

## L'application identité $\mathrm{id}_E$
@ § 2.1 · Exemple 2 : l'identité
$\mathrm{id}_E : E \to E,\ x \mapsto x$.

## Image directe $f(A)$, pour $A \subset E$
@ § 2.2 · Définition 1 : image directe
$$f(A) = \{f(x) \mid x \in A\} \subset F.$$
C'est l'ensemble des images des éléments de $A$.

## Image réciproque $f^{-1}(B)$, pour $B \subset F$
@ § 2.2 · Définition 2 : image réciproque
$$f^{-1}(B) = \{x \in E \mid f(x) \in B\} \subset E,$$
autrement dit $x \in f^{-1}(B) \iff f(x) \in B$.

## La notation $f^{-1}(B)$ exige-t-elle que $f$ soit bijective ?
@ § 2.2 · Définition 2 (Remarque)
Non. L'**image réciproque** $f^{-1}(B)$ existe pour **toute** application. Ce n'est pas la bijection réciproque $f^{-1}$, qui n'existe que si $f$ est bijective.

## Avec $f : \mathbb{R} \to \mathbb{R},\ x \mapsto x^2$, que vaut $f^{-1}([0, 4])$ ?
@ § 2.2 · Définition 2 (exemple)
- [ ] $[0, 2]$
- [x] $[-2, 2]$
- [ ] $[0, 16]$
- [ ] $[-4, 4]$
On cherche tous les $x$ tels que $0 \leqslant x^2 \leqslant 4$ : c'est $[-2, 2]$. Les négatifs comptent aussi.

## Avec $f(x) = x^2$, que vaut $f([-1, 2])$ ?
@ § 2.2 · Définition 1 (exemple)
$$f([-1, 2]) = [0, 4].$$
Pas $[1, 4]$ : quand $x$ parcourt $[-1, 2]$, il passe par $0$, dont l'image est $0$.

## Antécédent de $y$ par $f$
@ § 2.3 · Antécédents
Un $x \in E$ tel que $f(x) = y$. Un $y$ peut avoir **zéro, un ou plusieurs** antécédents. L'ensemble des antécédents de $y$ est $f^{-1}(\{y\})$.
