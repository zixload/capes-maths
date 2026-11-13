---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Montrer une équivalence

> [!summary] Le principe
> $P \iff Q$ signifie $(P \Rightarrow Q)$ **et** $(Q \Rightarrow P)$. On démontre donc **deux implications**, chacune avec le raisonnement qui lui convient.

## Quand l'utiliser

- « **si et seulement si** », « **équivaut à** », « $\iff$ » ;
- une **caractérisation** : « $f$ est bijective si et seulement s'il existe $g$ telle que… » ;
- résoudre une équation en gardant **toutes** les solutions et **seulement** elles.

## Squelette de rédaction

> [!example] À recopier
> **($\Rightarrow$)** Supposons $P$. … Donc $Q$.
>
> **($\Leftarrow$)** Supposons $Q$. … Donc $P$.
>
> On a montré les deux implications, donc $P \iff Q$.

Les deux sens peuvent utiliser des raisonnements différents (un direct, l'autre par contraposée…).

## Exemple rédigé

**Montrer que pour tout réel $x$ : $x^2 = x \iff (x = 0 \text{ ou } x = 1)$.**

Soit $x \in \mathbb{R}$.

**($\Rightarrow$)** Supposons $x^2 = x$. Alors $x^2 - x = 0$, soit $x(x - 1) = 0$. Un produit de réels est nul si et seulement si l'un des facteurs l'est, donc $x = 0$ ou $x = 1$.

**($\Leftarrow$)** Si $x = 0$ : $0^2 = 0$. Si $x = 1$ : $1^2 = 1$. Dans les deux cas $x^2 = x$.

D'où l'équivalence.

## Chaîne d'équivalences : permise, mais attention

On peut écrire $x^2 = x \iff x(x - 1) = 0 \iff (x = 0 \text{ ou } x = 1)$ **à condition que chaque étape soit réversible**. Les étapes qui ne le sont pas :
- **élever au carré** : $a = b \Rightarrow a^2 = b^2$, mais pas l'inverse ($(-2)^2 = 2^2$) ;
- **diviser par une quantité qui peut être nulle** ;
- appliquer une fonction **non injective**.

Dans le doute, faire les **deux sens séparément**.

## Pièges

- Ne démontrer qu'**un seul** sens (souvent le facile) et conclure à l'équivalence.
- Mettre des « $\iff$ » partout par habitude alors qu'une étape n'est qu'une implication.

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/m1-1-04-proposition-1|Démontrer les équivalences de la Proposition 1]]
- [[70 - Ardoise/exercices/m2-1-01-a-different-de-b|Caractériser A ≠ B]]
