---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Raisonnement direct

> [!summary] Le principe
> Pour montrer $P \Rightarrow Q$ : on **suppose** $P$ vraie, et on en **déduit** $Q$ par une suite d'étapes justifiées.

## Quand l'utiliser

C'est **le réflexe par défaut**. On l'essaie en premier, sauf si l'énoncé a une forme qui appelle autre chose (voir [[00 - Choisir son raisonnement]]).

## Squelette de rédaction

> [!example] À recopier
> **Soit** $x \in E$. **Supposons** $P(x)$.
> … (étape 1, **car** propriété utilisée)
> … (étape 2, **car** …)
> **Donc** $Q(x)$.
> **Conclusion** : pour tout $x \in E$, $P(x) \Rightarrow Q(x)$.

Chaque « donc » doit être justifié par une définition, une propriété du cours ou une hypothèse, **nommée** quand ce n'est pas évident (« car la fonction carré est strictement croissante sur $[0, +\infty[$ »).

## Exemple rédigé (Exo7, ch. 1, exemple 1)

**Montrer que si $a, b \in \mathbb{Q}$, alors $a + b \in \mathbb{Q}$.**

Soient $a, b \in \mathbb{Q}$. Par définition, il existe $p, p' \in \mathbb{Z}$ et $q, q' \in \mathbb{N}^*$ tels que $a = \dfrac{p}{q}$ et $b = \dfrac{p'}{q'}$. Alors
$$a + b = \frac{p q' + q p'}{q q'}.$$
Or $p q' + q p' \in \mathbb{Z}$ et $q q' \in \mathbb{N}^*$. Donc $a + b \in \mathbb{Q}$.

## Cas fréquents qui se rédigent en direct

> [!tip] Montrer que $f$ est injective
> « **Soient** $x, x' \in E$ **tels que** $f(x) = f(x')$. … **Donc** $x = x'$. »

> [!tip] Montrer que $f$ est surjective
> « **Soit** $y \in F$. Cherchons $x \in E$ tel que $f(x) = y$ : … **posons** $x = \dots$, alors $f(x) = y$. »

> [!tip] Montrer une inclusion $A \subset B$
> « **Soit** $x \in A$. … **Donc** $x \in B$. » (voir [[08 - Double inclusion]])

## Pièges

- Partir de ce qu'on veut démontrer et « tomber sur » quelque chose de vrai : ça ne prouve rien. On part de l'**hypothèse**.
- Écrire « $\Rightarrow$ » entre les lignes à la place de « donc » sans justification : chaque passage doit avoir sa raison.
- Pour une inégalité stricte via une fonction, il faut la **stricte** croissance, et vérifier que les deux nombres sont dans l'intervalle où elle est croissante.
- Oublier la phrase de conclusion avec le « pour tout ».

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/ch1-04-preuve-x-moins-4|Montrer que x < −4 ⟹ x² + 3x − 4 > 0]]
- [[70 - Ardoise/exercices/m1-2-01-moyennes|Encadrer les moyennes]]
- [[70 - Ardoise/exercices/m2-3-02-bijection-reciproque|Montrer que x ↦ 1/(x−1) est bijective]]
