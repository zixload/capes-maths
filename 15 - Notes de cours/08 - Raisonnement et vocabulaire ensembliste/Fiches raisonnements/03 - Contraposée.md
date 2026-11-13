---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Raisonnement par contraposée

> [!summary] Le principe
> $P \Rightarrow Q$ est **équivalente** à sa contraposée $(\text{non } Q) \Rightarrow (\text{non } P)$. Pour montrer l'une, on peut montrer l'autre, par un raisonnement direct.

## Contraposée ou réciproque ? (ta confusion du 12/11)

| | Forme | Lien avec $P \Rightarrow Q$ |
|---|---|---|
| **Contraposée** | $\text{non } Q \Rightarrow \text{non } P$ | **même sens**, toujours |
| **Réciproque** | $Q \Rightarrow P$ | **aucun lien** : l'une peut être vraie et l'autre fausse |

> [!example] Avec une phrase
> « S'il pleut, le sol est mouillé. »
> - Contraposée : « Si le sol n'est pas mouillé, il ne pleut pas. » → dit **la même chose**.
> - Réciproque : « Si le sol est mouillé, il pleut. » → **autre chose** (on a pu arroser).

Il n'y a donc qu'**une** assertion équivalente parmi les deux : la contraposée.

## Quand l'utiliser

Quand l'hypothèse $P$ est difficile à exploiter, mais que $\text{non } Q$ donne une information **concrète** à manipuler. Signaux typiques :
- $P$ porte sur $n^2$, $Q$ sur $n$ : « $n^2$ pair $\Rightarrow n$ pair » (avec $n$ impair, on écrit $n = 2k + 1$) ;
- $Q$ est une affirmation « négative » (« $x = 0$ », « est pair ») dont la négation s'écrit facilement ;
- en analyse : « si $f(x) \neq f(y)$ alors $x \neq y$ » se démontre souvent en contraposant.

## Squelette de rédaction

> [!example] À recopier
> Montrons la **contraposée** : $(\text{non } Q) \Rightarrow (\text{non } P)$.
> **Supposons** $\text{non } Q$. … **Donc** $\text{non } P$.
> Par contraposée, on a bien $P \Rightarrow Q$.

Toujours **annoncer** qu'on raisonne par contraposée, et **écrire** la contraposée exacte avant de commencer.

## Exemple rédigé (Exo7, ch. 1, exemple 3)

**Soit $n \in \mathbb{N}$. Montrer que si $n^2$ est pair, alors $n$ est pair.**

Montrons la contraposée : si $n$ est impair, alors $n^2$ est impair.

Supposons $n$ impair : il existe $k \in \mathbb{N}$ tel que $n = 2k + 1$. Alors
$$n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,$$
avec $2k^2 + 2k \in \mathbb{N}$. Donc $n^2$ est impair.

Par contraposée, si $n^2$ est pair, alors $n$ est pair.

## Pièges

- Écrire la **réciproque** au lieu de la contraposée (« $n$ pair $\Rightarrow n^2$ pair » : c'est vrai, mais ce n'est pas ce qu'on demande).
- Mal nier : la négation de « $n$ est pair » est « $n$ est impair », celle de « $x > 2$ » est « $x \leqslant 2$ ».
- Ne pas dire qu'on raisonne par contraposée : le correcteur doit pouvoir suivre.

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/ch1-03-contraposee-n2-pair|Contraposée de « n² pair ⟹ n pair »]] (raté le 10/11, à refaire)
