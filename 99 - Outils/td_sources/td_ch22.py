FICHIER = "TD 22 - Courbes paramétrées.md"
PRINCIPAL = "ch22_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 8"
---

# TD 22 — Courbes paramétrées

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 16, TD 17, TD 18.

**Cours** : [[15 - Notes de cours/11 - Fonctions d'une variable réelle/04 - Courbes paramétrées|Courbes paramétrées]] · [[15 - Notes de cours/11 - Fonctions d'une variable réelle/03 - Fonctions à valeurs complexes et dans R²|Fonctions à valeurs complexes et dans R²]] · livre Exo7 Analyse, chapitre 8.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Courbe paramétrée** : $t \mapsto M(t) = \big(x(t), y(t)\big)$, définie sur une partie $D$ de $\mathbb{R}$. Les points multiples sont les $M(t) = M(u)$ avec $t \neq u$.
>
> **Réduction du domaine d'étude** :
> - si $x$ et $y$ sont $T$-périodiques, on étudie sur un intervalle de longueur $T$ ;
> - $M(-t) = (x, -y)$ : symétrie d'axe $(Ox)$ ; $M(-t) = (-x, y)$ : axe $(Oy)$ ; $M(-t) = (-x, -y)$ : centre $O$ ; $M(-t) = (y, x)$ : droite $y = x$ ;
> - on compose ces symétries quand plusieurs relations sont vraies (par exemple avec $t \mapsto \pi - t$ ou $t \mapsto \pi + t$).
>
> **Tangente** : si $M'(t_0) = \big(x'(t_0), y'(t_0)\big) \neq \vec 0$ (point **régulier**), la tangente en $M(t_0)$ est dirigée par $M'(t_0)$. En un point **singulier** ($M'(t_0) = \vec 0$) : soit $p$ le plus petit entier tel que $M^{(p)}(t_0) \neq \vec 0$, et $q > p$ le plus petit tel que $M^{(q)}(t_0)$ ne soit pas colinéaire à $M^{(p)}(t_0)$. La tangente est dirigée par $M^{(p)}(t_0)$, et :
> - $p$ impair, $q$ pair : point d'allure ordinaire ; $p$ impair, $q$ impair : point d'inflexion ;
> - $p$ pair, $q$ impair : rebroussement de première espèce ; $p$ pair, $q$ pair : rebroussement de seconde espèce.
>
> En pratique, on écrit $M(t_0 + h) = M(t_0) + h^p\vec u + h^q\vec v + o(h^q)$ avec des DL.
>
> **Branches infinies** (quand $t \to t_0$, avec $t_0$ fini ou infini) :
> - $x \to \pm\infty$ et $y \to b$ : asymptote horizontale $y = b$ ; $x \to a$ et $y \to \pm\infty$ : asymptote verticale $x = a$ ;
> - $x, y \to \pm\infty$ : on étudie $\frac yx$. Si $\frac yx \to a$ et $y - ax \to b$, la droite $y = ax + b$ est asymptote, et le signe de $y - (ax + b)$ donne la position. Si $\frac yx \to 0$ ou $\pm\infty$, ou si $y - ax \to \pm\infty$, c'est une branche parabolique.
>
> **Plan d'étude** : domaine, réduction, variations de $x$ et de $y$ dans un même tableau, points singuliers, branches infinies, points multiples, tracé.
>
> **Coordonnées polaires** : $M(\theta) = r(\theta)\vec u_\theta$ avec $\vec u_\theta = (\cos\theta, \sin\theta)$ et $\vec v_\theta = (-\sin\theta, \cos\theta)$. Alors $M'(\theta) = r'(\theta)\vec u_\theta + r(\theta)\vec v_\theta$. Si $r(\theta_0) = 0$, la tangente à l'origine est la droite d'angle polaire $\theta_0$.
"""

GROUPES = []
