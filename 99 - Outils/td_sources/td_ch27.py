FICHIER = "TD 27 - Variables aléatoires finies.md"
PRINCIPAL = "ch27_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Variables aléatoires discrètes (M. Quinio)"
---

# TD 27 — Variables aléatoires finies

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/15 - Probabilités|Thème 15 — Probabilités]] · même thème : TD 26, TD 28.

**Cours** : [[15 - Notes de cours/15 - Probabilités/03 - Variables aléatoires finies et lois usuelles|Variables aléatoires finies et lois usuelles]] · [[15 - Notes de cours/15 - Probabilités/04 - Espérance, variance et écart-type|Espérance, variance et écart-type]] · fiche Exo7 « Variables aléatoires discrètes » (dossier 30 - Cours gratuits, n° 20).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Variable aléatoire** sur $(\Omega, P)$ fini : une application $X : \Omega \to \mathbb{R}$. Sa **loi** est la donnée des $P(X = x)$ pour $x \in X(\Omega)$ (positifs, de somme $1$).
>
> **Espérance** : $E(X) = \sum_{x \in X(\Omega)}xP(X = x)$.
> - **Linéarité** : $E(aX + bY + c) = aE(X) + bE(Y) + c$, même si $X$ et $Y$ ne sont pas indépendantes ; **positivité** : $X \geqslant 0 \Rightarrow E(X) \geqslant 0$.
> - **Théorème de transfert** : $E\big(g(X)\big) = \sum_xg(x)P(X = x)$.
> - **Indicatrice** : $E(\mathbf{1}_A) = P(A)$. Écrire une variable de comptage comme une somme d'indicatrices est la méthode la plus efficace.
>
> **Variance** : $V(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$ (Koenig-Huygens), $V(aX + b) = a^2V(X)$, écart-type $\sigma(X) = \sqrt{V(X)}$. Si $X$ et $Y$ sont **indépendantes**, $E(XY) = E(X)E(Y)$ et $V(X + Y) = V(X) + V(Y)$.
>
> **Indépendance** : $X$ et $Y$ sont indépendantes si $P(X = x, Y = y) = P(X = x)P(Y = y)$ pour tous $x$, $y$.
>
> **Lois usuelles** :
> - **uniforme** sur $[\![1, n]\!]$ : $P(X = k) = \frac1n$, $E(X) = \frac{n + 1}{2}$, $V(X) = \frac{n^2 - 1}{12}$ ;
> - **Bernoulli** $\mathcal{B}(p)$ : $P(X = 1) = p$, $P(X = 0) = 1 - p$, $E(X) = p$, $V(X) = p(1 - p)$ ;
> - **binomiale** $\mathcal{B}(n, p)$ : nombre de succès dans $n$ épreuves de Bernoulli indépendantes de paramètre $p$ ; $P(X = k) = \binom nkp^k(1 - p)^{n-k}$, $E(X) = np$, $V(X) = np(1 - p)$.
>
> **Inégalités** : **Markov** $P(Y \geqslant a) \leqslant \frac{E(Y)}{a}$ pour $Y \geqslant 0$ et $a > 0$ ; **Bienaymé-Tchebychev** $P\big(|X - E(X)| \geqslant a\big) \leqslant \frac{V(X)}{a^2}$.
"""

GROUPES = []
