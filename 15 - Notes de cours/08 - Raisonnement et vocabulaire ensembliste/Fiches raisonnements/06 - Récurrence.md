---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Raisonnement par récurrence

> [!summary] Le principe
> Pour montrer $P(n)$ pour tout $n \in \mathbb{N}$ : on montre $P(0)$ (**initialisation**), puis que $P(n)$ entraîne $P(n + 1)$ pour tout $n$ (**hérédité**). Comme des dominos : le premier tombe, et chacun fait tomber le suivant.

## Quand l'utiliser

Quand la propriété dépend d'un **entier $n$** et que le rang $n + 1$ se construit à partir du rang $n$ :
- formules de **sommes** ($1 + 2 + \dots + n$) ;
- **inégalités** avec des puissances ($2^n > n$, Bernoulli) ;
- **suites** définies par récurrence ($u_{n+1} = f(u_n)$) : encadrements, monotonie ;
- divisibilité ($n^3 - n$ divisible par 3…).

## Squelette de rédaction

> [!example] À recopier
> Pour $n \in \mathbb{N}$, notons $P(n)$ l'assertion : « … ».
>
> **Initialisation.** Pour $n = 0$ : … donc $P(0)$ est vraie.
>
> **Hérédité.** **Fixons** $n \geqslant 0$ et **supposons** $P(n)$ vraie. Montrons $P(n + 1)$, c'est-à-dire « … » (écrire la cible).
> … (calcul **où l'on utilise $P(n)$**, en le signalant : « par hypothèse de récurrence »)
> Donc $P(n + 1)$ est vraie.
>
> **Conclusion.** Par le principe de récurrence, $P(n)$ est vraie pour tout $n \in \mathbb{N}$.

Si la propriété est à montrer pour $n \geqslant n_0$, on initialise au rang $n_0$ et on conclut « pour tout $n \geqslant n_0$ ».

## Exemple rédigé (Exo7, ch. 1, exemple 6)

**Montrer que pour tout $n \in \mathbb{N}$, $2^n > n$.**

Pour $n \in \mathbb{N}$, notons $P(n)$ : « $2^n > n$ ».

**Initialisation.** $2^0 = 1 > 0$, donc $P(0)$ est vraie.

**Hérédité.** Fixons $n \geqslant 0$ et supposons $2^n > n$. Montrons $2^{n+1} > n + 1$.
$$2^{n+1} = 2^n + 2^n > n + 2^n \geqslant n + 1,$$
où la première inégalité vient de l'hypothèse de récurrence, et la seconde de $2^n \geqslant 1$. Donc $P(n + 1)$ est vraie.

**Conclusion.** Par le principe de récurrence, $2^n > n$ pour tout $n \in \mathbb{N}$.

## Pièges (tirés de tes copies)

- Supposer « $P(n)$ **pour tout** $n$ » dans l'hérédité : c'est supposer ce qu'on veut montrer. On **fixe un** $n$.
- Placer « car $P(n)$ » à côté d'une égalité de calcul qui ne l'utilise pas : signaler l'hypothèse **exactement** là où elle sert.
- Ne pas écrire la **cible** $P(n + 1)$ avant le calcul.
- Oublier la **phrase de conclusion** (erreur de ta copie du 08/11).

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/ch1-05-recurrence-3n|Montrer par récurrence que 3ⁿ > n]] (raté le 10/11, à refaire)
- [[70 - Ardoise/exercices/m1-2-06-somme-entiers|1 + 2 + … + n = n(n+1)/2]]
- [[70 - Ardoise/exercices/m1-2-07-bernoulli|Inégalité de Bernoulli]]
- [[70 - Ardoise/exercices/m7-2-02-systeme-n-equations-cascade|Système en cascade]] (une récurrence **descendante**)
