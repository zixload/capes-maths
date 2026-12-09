FICHIER = "TD 24 - Intégrales généralisées.md"
PRINCIPAL = "ch24_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, cours Intégrales impropres"
---

# TD 24 — Intégrales généralisées

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/12 - Calcul intégral et équations différentielles|Thème 12 — Calcul intégral et équations différentielles]] · même thème : TD 19, TD 21.

**Cours** : [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/04 - Intégrales généralisées|Intégrales généralisées]] · cours Exo7 « Intégrales impropres » (dossier 30 - Cours gratuits, n° 17).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Définition** : si $f$ est continue sur $[a, b[$ (avec $b$ réel ou $+\infty$), l'intégrale $\int_a^b f$ **converge** si $x \mapsto \int_a^x f$ a une limite finie quand $x \to b^-$. Même chose en une borne gauche. Avec deux points incertains, on coupe en un point $c$ et les **deux** morceaux doivent converger.
> - Si $f$ se prolonge par continuité en $b$ (réel), l'intégrale converge : ce n'est pas un vrai point incertain.
> - Linéarité, relation de Chasles et positivité restent vraies pour des intégrales convergentes.
>
> **Références** :
> - **Riemann** : $\int_1^{+\infty}\frac{dt}{t^\alpha}$ converge si et seulement si $\alpha > 1$ ; $\int_0^1\frac{dt}{t^\alpha}$ converge si et seulement si $\alpha < 1$ ;
> - $\int_0^{+\infty}e^{-\lambda t}\,dt = \frac1\lambda$ pour $\lambda > 0$ ; $\int_0^1\ln t\,dt = -1$ ;
> - **Bertrand** : $\int_2^{+\infty}\frac{dt}{t(\ln t)^\beta}$ converge si et seulement si $\beta > 1$.
>
> **Fonctions positives** (au voisinage du point incertain) :
> - **comparaison** : si $0 \leqslant f \leqslant g$, $\int g$ converge $\Rightarrow$ $\int f$ converge ; même chose si $f = O(g)$ ou $f = o(g)$, avec $g \geqslant 0$ ;
> - **équivalents** : si $f \sim g$ et $g$ de signe constant, les intégrales sont de même nature.
>
> **Convergence absolue** : si $\int|f|$ converge, alors $\int f$ converge. La réciproque est fausse : $\int_1^{+\infty}\frac{\sin t}{t}\,dt$ converge sans converger absolument.
>
> **Calcul** : intégration par parties et changement de variable se font **sur un segment** $[a, x]$, puis on passe à la limite. Un changement de variable $\varphi$ de classe $\mathcal{C}^1$ et strictement monotone transforme une intégrale convergente en une intégrale convergente (et réciproquement).
"""

GROUPES = []
