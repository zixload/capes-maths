---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Contre-exemple

> [!summary] Le principe
> Pour montrer qu'une assertion « $\forall x \in E,\ P(x)$ » est **fausse**, il suffit d'**un seul** $x$ pour lequel $P(x)$ est fausse.

## Quand l'utiliser

- « **Vrai ou faux** ? » : on teste quelques valeurs ; si on trouve un cas qui casse l'énoncé, c'est un contre-exemple.
- « **La réciproque est-elle vraie ?** » : on teste la réciproque de la même façon.
- « **Montrer que … est faux** », « $f$ n'est **pas** injective / surjective ».

## Le cas des implications (ton erreur du 05/11)

Pour réfuter « $\forall x,\ P(x) \Rightarrow Q(x)$ », il faut un $x$ avec **$P(x)$ vraie et $Q(x)$ fausse**. Un $x$ où $P(x)$ est fausse ne sert à rien : là, l'implication est vraie.

## Squelette de rédaction

> [!example] À recopier
> L'assertion est **fausse**. **Contre-exemple** : prenons $x = \dots$.
> - On a bien [hypothèse] : … (calcul).
> - Mais [conclusion] est fausse : … (calcul).
>
> Donc l'assertion « $\forall x, \dots$ » est fausse.

## Exemple rédigé

**Vrai ou faux : pour tout réel $x$, $x^2 > 4 \Rightarrow x > 2$.**

C'est faux. Contre-exemple : $x = -3$. On a $x^2 = 9 > 4$, mais $x = -3 \leqslant 2$. L'hypothèse est vraie et la conclusion fausse, donc l'implication est fausse pour $x = -3$, et l'assertion « pour tout réel $x$… » est fausse.

## Contre-exemples dans les applications

- **Pas injective** : deux éléments **distincts** de même image. Pour $x \mapsto x^2$ sur $\mathbb{R}$ : $f(-1) = f(1)$.
- **Pas surjective** : un élément de l'arrivée **sans antécédent**. Pour $x \mapsto x^2$ de $\mathbb{R}$ dans $\mathbb{R}$ : $-1$.

## Pièges

- Un exemple **ne prouve jamais** un « pour tout » : vérifier sur des valeurs ne remplace pas une preuve.
- Le contre-exemple doit être **explicite** (une valeur précise), avec le calcul qui montre qu'il marche.
- Rédiger la conclusion : dire **ce qui** est faux.

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/ch1-02-sin-theta|Réfuter « sin θ = 0 ⟹ θ = 0 »]]
- [[70 - Ardoise/exercices/ch1-01-reciproque-x-3|La réciproque de « x ≥ 3 ⟹ x² ≥ 9 » est-elle vraie ?]]
- [[70 - Ardoise/exercices/m1-2-05-contre-exemple|A-t-on x < 2 ⟹ x² < 4 pour tout réel ?]]
