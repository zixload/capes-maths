---
paquet: Logique
chapitre: 1 · Logique et raisonnements
ordre: 1
---
## Le « ou » mathématique est-il exclusif ?
@ § 1.1 · L'opérateur « ou » (table de vérité)
Non, il est **inclusif** : « $P$ ou $Q$ » est vraie dès que l'une **au moins** des deux est vraie, y compris quand les deux le sont.

## Définition de l'implication : « $P \Rightarrow Q$ » est, par définition, l'assertion…
@ § 1.1 · L'implication (définition)
$$P \Rightarrow Q \quad\text{est}\quad (\text{non } P) \text{ ou } Q.$$

## Dans quel seul cas « $P \Rightarrow Q$ » est-elle fausse ?
@ § 1.1 · L'implication (table de vérité)
Quand $P$ est **vraie** et $Q$ **fausse**. Dans les trois autres cas de la table de vérité, l'implication est vraie.

## Si $P$ est fausse, que vaut « $P \Rightarrow Q$ » ?
@ § 1.1 · L'implication (table de vérité)
Elle est **vraie**, quelle que soit $Q$… mais elle n'apprend **rien** sur $Q$.

Exemple : « $2 + 2 = 5 \Rightarrow \sqrt 2 = 2$ » est vraie, et pourtant $\sqrt 2 \neq 2$.

## Si « $P \Rightarrow Q$ » est vraie et que $Q$ est vraie, que peut-on dire de $P$ ?
@ § 1.1 · L'implication (table de vérité)
- [ ] $P$ est vraie
- [ ] $P$ est fausse
- [x] On ne sait rien de $P$
Croire que $P$ est vraie, c'est confondre l'implication avec sa **réciproque** $Q \Rightarrow P$.

## Négation de « $P \Rightarrow Q$ »
@ § 1.1 · Implication + Proposition 1, point 4 sur 8
$$\text{non}(P \Rightarrow Q) \iff P \text{ et } (\text{non } Q).$$
On part de $(\text{non } P)$ ou $Q$ et on applique Morgan. La négation d'une implication **n'est pas** une implication.

## Vrai ou faux : la négation de « $P \Rightarrow Q$ » est « $P \Rightarrow \text{non } Q$ ».
@ § 1.1 · Implication + Proposition 1, point 4 sur 8
- [ ] Vrai
- [x] Faux
La négation est « $P$ et $(\text{non } Q)$ » : ce n'est pas une implication.

## Lois de Morgan : négations de « $P$ et $Q$ » et de « $P$ ou $Q$ »
@ § 1.1 · Proposition 1, points 4 et 5 sur 8 · 2 lois
$$\text{non}(P \text{ et } Q) \iff (\text{non } P) \text{ ou } (\text{non } Q)$$
$$\text{non}(P \text{ ou } Q) \iff (\text{non } P) \text{ et } (\text{non } Q)$$
La négation échange « et » et « ou ».

## Distributivité : « $P$ et $(Q$ ou $R)$ » équivaut à…
@ § 1.1 · Proposition 1, points 6 et 7 sur 8
$$(P \text{ et } Q) \text{ ou } (P \text{ et } R).$$
Et dans l'autre sens : « $P$ ou $(Q$ et $R)$ » $\iff$ « $(P$ ou $Q)$ et $(P$ ou $R)$ ».

## Réciproque de « $P \Rightarrow Q$ »
@ § 1.1 · L'implication (réciproque)
C'est $Q \Rightarrow P$. Elle n'a **aucun lien de vérité** avec l'implication de départ : l'une peut être vraie et l'autre fausse.

## Contraposée de « $P \Rightarrow Q$ »
@ § 1.1 · Proposition 1, point 8 sur 8
C'est $(\text{non } Q) \Rightarrow (\text{non } P)$. Elle est **équivalente** à $P \Rightarrow Q$ (même table de vérité).

## Laquelle de ces assertions est équivalente à « $P \Rightarrow Q$ » ?
@ § 1.1 · Proposition 1, point 8 sur 8
- [ ] $Q \Rightarrow P$
- [ ] $(\text{non } P) \Rightarrow (\text{non } Q)$
- [x] $(\text{non } Q) \Rightarrow (\text{non } P)$
- [ ] $P$ et $(\text{non } Q)$
La contraposée lui est équivalente. $Q \Rightarrow P$ est la réciproque (aucun lien), $(\text{non } P) \Rightarrow (\text{non } Q)$ est la contraposée de la réciproque, et « $P$ et non $Q$ » est la négation.

## Que signifie « $P \iff Q$ » ?
@ § 1.1 · L'équivalence
$(P \Rightarrow Q)$ et $(Q \Rightarrow P)$ : les deux assertions ont **la même valeur de vérité**.

## Négation de « $x > 2$ » (pour un réel $x$)
@ § 1.2 · La négation des quantificateurs (exemple)
$$x \leqslant 2.$$
Pas « $x < 2$ » : le cas $x = 2$ doit être dans la négation.

## Négation de « $\forall x \in E,\ P(x)$ »
@ § 1.2 · La négation des quantificateurs · règle 1 sur 2
$$\exists x \in E,\ \text{non } P(x).$$
Pour nier « tous », il suffit d'**un** élément qui ne vérifie pas $P$.

## Négation de « $\exists x \in E,\ P(x)$ »
@ § 1.2 · La négation des quantificateurs · règle 2 sur 2
$$\forall x \in E,\ \text{non } P(x).$$

## Négation de « $\forall x \in \mathbb{R},\ \exists y \in \mathbb{R},\ x + y > 0$ »
@ § 1.2 · La négation des quantificateurs
$$\exists x \in \mathbb{R},\ \forall y \in \mathbb{R},\ x + y \leqslant 0.$$
Méthode : on échange $\forall$ et $\exists$ **sans changer leur ordre**, et on nie la fin.

## Peut-on remplacer « $\forall x\ \exists y$ » par « $\exists y\ \forall x$ » ?
@ § 1.2 · Remarques (ordre des quantificateurs)
Non, l'ordre compte.

« $\forall x \in \mathbb{R},\ \exists y \in \mathbb{R},\ y > x$ » est vraie ($y$ peut dépendre de $x$).

« $\exists y \in \mathbb{R},\ \forall x \in \mathbb{R},\ y > x$ » est fausse (un même $y$ plus grand que tous les réels).

## Que signifie « $\exists !\, x \in E,\ P(x)$ » ?
@ § 1.2 · Remarques (∃!)
Il existe **un et un seul** $x \in E$ tel que $P(x)$.

## Vrai ou faux : « $\forall x \in \mathbb{R},\ x^2 > 4 \Rightarrow x > 2$ ».
@ § 2.5 · Contre-exemple
- [ ] Vrai
- [x] Faux
Contre-exemple : $x = -3$. On a $x^2 = 9 > 4$ ($P$ vraie) mais $x \leqslant 2$ ($Q$ fausse).

## Comment montrer que « $\forall x,\ P(x) \Rightarrow Q(x)$ » est fausse ?
@ § 2.5 · Contre-exemple
Avec **un contre-exemple** : un $x$ pour lequel $P(x)$ est **vraie** et $Q(x)$ **fausse**.

Chercher un $x$ où $P(x)$ est fausse ne sert à rien : là, l'implication est vraie.
