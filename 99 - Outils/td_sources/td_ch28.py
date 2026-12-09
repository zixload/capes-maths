FICHIER = "TD 28 - Variables aléatoires discrètes.md"
PRINCIPAL = "ch28_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Variables aléatoires discrètes (M. Quinio) ; CAPES 2019 et 2021"
---

# TD 28 — Variables aléatoires discrètes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/15 - Probabilités|Thème 15 — Probabilités]] · même thème : TD 26, TD 27.

**Cours** : [[15 - Notes de cours/15 - Probabilités/05 - Variables discrètes, lois de Poisson et géométrique|Variables discrètes, lois de Poisson et géométrique]] · TD 23 (séries numériques) pour les outils sur les séries · fiche Exo7 « Variables aléatoires discrètes » (dossier 30 - Cours gratuits, n° 20).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Espace probabilisé** $(\Omega, \mathcal{A}, P)$ : $P(\Omega) = 1$ et $P$ est **$\sigma$-additive**, $P\big(\bigcup_nA_n\big) = \sum_nP(A_n)$ pour des $A_n$ deux à deux incompatibles. Conséquences : continuité croissante et décroissante, probabilités totales avec un système complet **dénombrable**.
>
> **Variable discrète** : $X(\Omega) = \{x_n\}$ est fini ou dénombrable ; sa loi est la donnée des $P(X = x_n)$, positifs et de somme $1$ (une série).
> - **Espérance** : $X$ admet une espérance si la série $\sum x_nP(X = x_n)$ **converge absolument**, et $E(X)$ est sa somme. Linéarité, positivité et transfert restent vrais : $E\big(g(X)\big) = \sum g(x_n)P(X = x_n)$ sous réserve de convergence absolue.
> - Si $X^2$ admet une espérance, $X$ aussi, et $V(X) = E(X^2) - E(X)^2$. On calcule souvent $E\big(X(X - 1)\big)$, puis $E(X^2) = E\big(X(X - 1)\big) + E(X)$.
> - Pour $X$ à valeurs dans $\mathbb{N}$ : $E(X) = \sum_{k \geqslant 0}P(X > k)$ (dans $[0, +\infty]$).
>
> **Outils sur les séries** : pour $|x| < 1$, $\sum_{k \geqslant 0}x^k = \frac{1}{1 - x}$, $\sum_{k \geqslant 1}kx^{k-1} = \frac{1}{(1 - x)^2}$, $\sum_{k \geqslant 2}k(k - 1)x^{k-2} = \frac{2}{(1 - x)^3}$, et $\sum_{k \geqslant 0}\frac{\lambda^k}{k!} = e^\lambda$ pour tout réel $\lambda$.
>
> **Loi géométrique** $\mathcal{G}(p)$, $0 < p < 1$, $q = 1 - p$ : rang du premier succès dans une suite d'épreuves de Bernoulli indépendantes de paramètre $p$.
> - $P(X = k) = pq^{k-1}$ pour $k \in \mathbb{N}^*$, $P(X > k) = q^k$.
> - $E(X) = \frac1p$, $V(X) = \frac{q}{p^2}$.
> - **Sans mémoire** : $P_{(X > m)}(X > m + n) = P(X > n)$. C'est la seule loi à valeurs dans $\mathbb{N}^*$ qui ait cette propriété.
>
> **Loi de Poisson** $\mathcal{P}(\lambda)$, $\lambda > 0$ : $P(X = k) = e^{-\lambda}\frac{\lambda^k}{k!}$ pour $k \in \mathbb{N}$, $E(X) = V(X) = \lambda$.
> - Si $X \sim \mathcal{P}(\lambda)$ et $Y \sim \mathcal{P}(\mu)$ sont indépendantes, $X + Y \sim \mathcal{P}(\lambda + \mu)$.
> - **Approximation** : si $X_n \sim \mathcal{B}(n, p_n)$ avec $np_n \to \lambda$, alors $P(X_n = k) \to e^{-\lambda}\frac{\lambda^k}{k!}$. En pratique, $\mathcal{B}(n, p) \approx \mathcal{P}(np)$ quand $n$ est grand et $p$ petit.
"""

GROUPES = []
