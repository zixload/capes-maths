FICHIER = "TD 23 - Séries numériques.md"
PRINCIPAL = "ch23_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, cours Séries numériques"
---

# TD 23 — Séries numériques

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/09 - Nombres réels et suites réelles|Thème 9 — Nombres réels et suites réelles]] · même thème : TD 14, TD 15.

**Cours** : [[15 - Notes de cours/09 - Nombres réels et suites réelles/06 - Séries numériques|Séries numériques]] · cours Exo7 « Séries numériques » (dossier 30 - Cours gratuits, n° 12).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Définitions** : la série $\sum u_k$ **converge** si la suite des sommes partielles $S_n = \sum_{k=0}^n u_k$ a une limite finie $S$ ; on note alors $S = \sum_{k=0}^{+\infty} u_k$, et le **reste** $R_n = S - S_n = \sum_{k=n+1}^{+\infty} u_k$ tend vers $0$.
> - Si $\sum u_k$ converge, alors $u_k \to 0$. Si $u_k \not\to 0$, la série **diverge grossièrement**. La réciproque est fausse : $\sum \frac1k$ diverge.
> - **Série géométrique** : $\sum q^k$ converge si et seulement si $|q| < 1$, et alors $\sum_{k=0}^{+\infty} q^k = \frac{1}{1 - q}$.
> - **Télescopage** : $\sum (a_k - a_{k+1})$ converge si et seulement si $(a_k)$ converge, et $\sum_{k=0}^{+\infty}(a_k - a_{k+1}) = a_0 - \lim a_k$.
> - **Riemann** : $\sum \frac{1}{k^\alpha}$ converge si et seulement si $\alpha > 1$.
>
> **Séries à termes positifs** ($u_k \geqslant 0$) : $\sum u_k$ converge si et seulement si $(S_n)$ est majorée.
> - **Comparaison** : si $0 \leqslant u_k \leqslant v_k$ à partir d'un rang, $\sum v_k$ converge $\Rightarrow$ $\sum u_k$ converge (et $\sum u_k$ diverge $\Rightarrow$ $\sum v_k$ diverge). Même conclusion si $u_k = O(v_k)$ ou $u_k = o(v_k)$, avec $v_k \geqslant 0$.
> - **Équivalents** : si $u_k \sim v_k$ et $v_k \geqslant 0$, les séries sont de même nature.
> - **D'Alembert** : si $u_k > 0$ et $\frac{u_{k+1}}{u_k} \to \ell$ : convergence si $\ell < 1$, divergence grossière si $\ell > 1$, on ne peut rien dire si $\ell = 1$. **Cauchy** : même énoncé avec $\sqrt[k]{u_k} \to \ell$.
> - **Comparaison série-intégrale** : si $f$ est continue, positive et décroissante sur $[1, +\infty[$, alors $f(k + 1) \leqslant \int_k^{k+1} f \leqslant f(k)$, et $\sum f(k)$ converge si et seulement si $\int_1^n f$ a une limite finie.
>
> **Convergence absolue** : si $\sum |u_k|$ converge, alors $\sum u_k$ converge (aussi pour $u_k \in \mathbb{C}$). La réciproque est fausse.
>
> **Critère des séries alternées (Leibniz)** : si $(a_k)$ est **positive, décroissante et de limite nulle**, alors $\sum (-1)^ka_k$ converge, la somme est comprise entre deux sommes partielles consécutives et $|R_n| \leqslant a_{n+1}$.
"""

GROUPES = []
