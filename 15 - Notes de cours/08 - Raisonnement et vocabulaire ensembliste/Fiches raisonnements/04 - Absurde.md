---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Raisonnement par l'absurde

> [!summary] Le principe
> On **suppose le contraire** de ce qu'on veut montrer, et on aboutit à une **contradiction** (quelque chose d'impossible, ou qui contredit une hypothèse). Le contraire est donc faux, et ce qu'on voulait est vrai.
>
> Pour montrer $P \Rightarrow Q$ : on suppose **à la fois** $P$ et $\text{non } Q$, et on cherche une contradiction.

## Absurde ou contraposée ?

- **Contraposée** : on part de $\text{non } Q$ et on doit arriver **précisément** à $\text{non } P$.
- **Absurde** : on suppose $P$ **et** $\text{non } Q$, et **n'importe quelle** contradiction fait l'affaire. C'est plus souple.

## Quand l'utiliser

Quand la conclusion est **négative** ou difficile à atteindre directement :
- « $\sqrt 2$ est **irrationnel** », « $\sqrt{n^2 + 1}$ n'est **pas** un entier » ;
- « il n'existe **pas** de… », « l'équation n'a **pas** de solution » ;
- **l'unicité** : on suppose qu'il y en a deux distincts ;
- « il y a une **infinité** de… » : on suppose qu'il y en a un nombre fini.

## Squelette de rédaction

> [!example] À recopier
> Raisonnons **par l'absurde** et supposons que [négation de ce qu'on veut].
> … (calculs)
> … ce qui est **impossible** car [raison].
> Notre supposition est donc fausse : [ce qu'on voulait montrer].

## Exemple rédigé (Exo7, ch. 1, exemple 4)

**Soient $a, b \geqslant 0$. Montrer que si $\dfrac{a}{1 + b} = \dfrac{b}{1 + a}$, alors $a = b$.**

Raisonnons par l'absurde : supposons $\dfrac{a}{1 + b} = \dfrac{b}{1 + a}$ et $a \neq b$.

En multipliant par $(1 + a)(1 + b) > 0$ : $a(1 + a) = b(1 + b)$, donc $a^2 - b^2 = b - a$, soit $(a - b)(a + b) = -(a - b)$.

Comme $a \neq b$, on peut diviser par $a - b$ : $a + b = -1$. C'est impossible, car $a, b \geqslant 0$ donc $a + b \geqslant 0$.

Donc $a = b$.

## Exemple classique : $\sqrt 2$ est irrationnel

Raisonnons par l'absurde et supposons $\sqrt 2 = \dfrac{p}{q}$ avec $p \in \mathbb{N}$, $q \in \mathbb{N}^*$ et la fraction **irréductible**.

Alors $p^2 = 2q^2$, donc $p^2$ est pair, donc $p$ est pair (par [[03 - Contraposée|contraposée]] !). Écrivons $p = 2k$ : $4k^2 = 2q^2$, donc $q^2 = 2k^2$ est pair, donc $q$ est pair.

$p$ et $q$ sont tous les deux pairs : la fraction n'est pas irréductible. Contradiction. Donc $\sqrt 2$ est irrationnel.

## Pièges

- **Annoncer** l'absurde et écrire **exactement** ce qu'on suppose (la négation correcte).
- Dire clairement **quelle** est la contradiction (« impossible car $a + b \geqslant 0$ »).
- Ne pas utiliser l'absurde par réflexe : si un raisonnement direct marche, il est plus clair.

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/m1-2-03-racine-2-irrationnel|a + b√2 n'est pas rationnel]]
- [[70 - Ardoise/exercices/m1-2-04-racine-n2-plus-1|√(n²+1) n'est pas un entier]]
