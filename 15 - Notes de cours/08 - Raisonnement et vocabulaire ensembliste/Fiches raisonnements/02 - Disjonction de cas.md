---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Disjonction de cas (cas par cas)

> [!summary] Le principe
> Pour montrer $P(x)$ pour tout $x \in E$, on découpe $E$ en morceaux qui **couvrent tout** (par exemple $x \in A$ et $x \notin A$), et on démontre $P(x)$ **dans chaque cas**.

## Quand l'utiliser

Quand l'expression change de forme selon les valeurs :
- une **valeur absolue** $|x - a|$ (selon le signe de $x - a$) ;
- la **parité** d'un entier ($n$ pair ou impair) ;
- un **signe** ($x \geqslant 0$ ou $x < 0$), un $\max$, un $\min$ ;
- une hypothèse en « **ou** » (« $x \in B$ ou $x \in C$ ») ;
- un paramètre qui annule un dénominateur ou un déterminant (systèmes avec paramètre).

## Squelette de rédaction

> [!example] À recopier
> **Soit** $x \in E$. Distinguons deux cas.
> - **Cas 1 : $x \geqslant a$.** … donc $P(x)$.
> - **Cas 2 : $x < a$.** … donc $P(x)$.
>
> **Dans tous les cas**, $P(x)$ est vraie. Ceci pour tout $x \in E$.

## Exemple rédigé (Exo7, ch. 1, exemple 2)

**Montrer que pour tout $x \in \mathbb{R}$, $|x - 1| \leqslant x^2 - x + 1$.**

Soit $x \in \mathbb{R}$.

- **Cas 1 : $x \geqslant 1$.** Alors $|x - 1| = x - 1$ et
$$x^2 - x + 1 - (x - 1) = x^2 - 2x + 2 = (x - 1)^2 + 1 \geqslant 0.$$
- **Cas 2 : $x < 1$.** Alors $|x - 1| = -x + 1$ et
$$x^2 - x + 1 - (-x + 1) = x^2 \geqslant 0.$$

Dans les deux cas, $|x - 1| \leqslant x^2 - x + 1$, et ceci pour tout réel $x$.

## Pièges

- Les cas doivent **couvrir toutes** les possibilités : $x > 1$ et $x < 1$ oublie $x = 1$.
- Annoncer les cas **avant** de calculer, et conclure « dans tous les cas ».
- Ne pas multiplier les cas inutilement : si un seul calcul marche pour tout le monde, pas besoin de cas.

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/m1-2-02-cas-par-cas|n(n+1) est divisible par 2]]
- [[70 - Ardoise/exercices/m7-1-04-discuter-parametre-a|Discuter un système suivant t]] (les cas viennent des valeurs qui annulent le déterminant)
