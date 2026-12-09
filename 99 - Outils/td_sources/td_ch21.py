FICHIER = "TD 21 - Équations différentielles.md"
PRINCIPAL = "ch21_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 9"
---

# TD 21 — Équations différentielles

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/12 - Calcul intégral et équations différentielles|Thème 12 — Calcul intégral et équations différentielles]] · même thème : TD 19, TD 24.

**Cours** : [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/05 - Équations différentielles linéaires|Équations différentielles linéaires]] · livre Exo7 Analyse, chapitre 9.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Structure** : pour une équation **linéaire** $(E)$, l'ensemble des solutions de l'équation homogène $(E_0)$ est un espace vectoriel, et les solutions de $(E)$ sont $y_0 + y$ avec $y_0$ solution particulière et $y$ solution de $(E_0)$. **Superposition** : si $y_1$ résout $(E)$ avec le second membre $g_1$ et $y_2$ avec $g_2$, alors $y_1 + y_2$ la résout avec $g_1 + g_2$.
>
> **Ordre 1** : $y' = a(x)y + b(x)$, avec $a$ et $b$ continues sur un **intervalle** $I$, et $A$ une primitive de $a$.
> - Solutions homogènes : $y = ke^{A(x)}$, $k \in \mathbb{R}$.
> - **Variation de la constante** : on cherche $y_0 = k(x)e^{A(x)}$ ; il reste $k'(x) = b(x)e^{-A(x)}$.
> - **Problème de Cauchy** : pour $x_0 \in I$ et $y_0 \in \mathbb{R}$, il existe une unique solution avec $y(x_0) = y_0$.
> - Pour $\alpha(x)y' + \beta(x)y = \gamma(x)$, on résout sur chaque intervalle où $\alpha$ ne s'annule pas, puis on étudie le **raccordement** (continuité, dérivabilité) aux points où $\alpha$ s'annule.
>
> **Variables séparées** : $g(y)y' = f(x)$ donne $G(y) = F(x) + c$, où $F$ et $G$ sont des primitives de $f$ et $g$.
>
> **Ordre 2 à coefficients constants** : $ay'' + by' + cy = g(x)$ avec $a \neq 0$. On pose l'**équation caractéristique** $ar^2 + br + c = 0$, de discriminant $\Delta$ :
> - $\Delta > 0$, racines $r_1 \neq r_2$ : $y = \lambda e^{r_1x} + \mu e^{r_2x}$ ;
> - $\Delta = 0$, racine double $r$ : $y = (\lambda x + \mu)e^{rx}$ ;
> - $\Delta < 0$, racines $\alpha \pm i\beta$ : $y = e^{\alpha x}(\lambda\cos\beta x + \mu\sin\beta x)$.
>
> Le problème de Cauchy $y(x_0) = y_0$, $y'(x_0) = y_1$ a une unique solution.
>
> **Second membre** $P(x)e^{mx}$ ($P$ polynôme, $m \in \mathbb{C}$) : on cherche $y_0 = Q(x)e^{mx}$ avec $Q$ polynôme, de degré $\deg P$ si $m$ n'est pas racine, de la forme $xR(x)$ si $m$ est racine simple, $x^2R(x)$ si $m$ est racine double ($\deg R = \deg P$). Pour $P(x)e^{\alpha x}\cos\beta x$ ou $P(x)e^{\alpha x}\sin\beta x$ : partie réelle ou imaginaire de la solution trouvée pour $P(x)e^{(\alpha + i\beta)x}$.
>
> **Variation des constantes** (ordre 2, $y_1, y_2$ base des solutions homogènes) : $y_0 = \lambda(x)y_1 + \mu(x)y_2$ avec $\lambda'y_1 + \mu'y_2 = 0$ et $\lambda'y_1' + \mu'y_2' = \frac{g(x)}{a}$.
"""

GROUPES = []
