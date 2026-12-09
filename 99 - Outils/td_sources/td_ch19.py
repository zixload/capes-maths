FICHIER = "TD 19 - Intégrales.md"
PRINCIPAL = "ch19_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 6"
---

# TD 19 — Intégrales

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/12 - Calcul intégral et équations différentielles|Thème 12 — Calcul intégral et équations différentielles]] · même thème : TD 21, TD 24.

**Cours** : [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/01 - Intégrale sur un segment et sommes de Riemann|Intégrale sur un segment et sommes de Riemann]] · [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/02 - Primitives, intégration par parties et changement de variable|Primitives, intégration par parties et changement de variable]] · livre Exo7 Analyse, chapitre 6.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Intégrale de Riemann** (définition d'Exo7) : pour $f$ bornée sur $[a, b]$, $I^-(f)$ est la borne supérieure des intégrales des fonctions en escalier $\varphi \leqslant f$, et $I^+(f)$ la borne inférieure des intégrales des fonctions en escalier $\psi \geqslant f$. $f$ est **intégrable** si $I^-(f) = I^+(f)$, et cette valeur est $\int_a^b f(x)\,dx$.
> - Les fonctions continues et les fonctions monotones sur $[a, b]$ sont intégrables.
> - Linéarité, relation de Chasles, **croissance** ($f \leqslant g \Rightarrow \int_a^b f \leqslant \int_a^b g$ si $a \leqslant b$), $\big|\int_a^b f\big| \leqslant \int_a^b |f|$, et $m(b - a) \leqslant \int_a^b f \leqslant M(b - a)$ si $m \leqslant f \leqslant M$.
> - Si $f$ est **continue**, **positive** et d'intégrale nulle sur $[a, b]$, alors $f = 0$ sur $[a, b]$.
>
> **Sommes de Riemann** : si $f$ est continue sur $[a, b]$, $\frac{b - a}{n}\sum_{k=0}^{n-1} f\big(a + k\frac{b - a}{n}\big) \to \int_a^b f$ (de même avec $\sum_{k=1}^n$). Cas le plus fréquent : $\frac1n\sum_{k=1}^n f\big(\frac kn\big) \to \int_0^1 f$.
>
> **Primitives** : si $f$ est continue sur un intervalle $I$ et $a \in I$, $F(x) = \int_a^x f(t)\,dt$ est l'unique primitive de $f$ qui s'annule en $a$. Pour toute primitive $G$ de $f$ : $\int_a^b f = G(b) - G(a)$. Deux primitives sur un **intervalle** diffèrent d'une constante.
> - Primitives à connaître : $\frac{x^{\alpha+1}}{\alpha+1}$ ($\alpha \neq -1$), $\ln|x|$, $e^x$, $\pm\cos$, $\pm\sin$, $\arctan x$ pour $\frac{1}{1 + x^2}$, $\arcsin x$ pour $\frac{1}{\sqrt{1 - x^2}}$, $\ln|u|$ pour $\frac{u'}{u}$.
>
> **Intégration par parties** ($u, v$ de classe $\mathcal{C}^1$) : $\int_a^b u v' = \big[uv\big]_a^b - \int_a^b u'v$.
>
> **Changement de variable** ($\varphi$ de classe $\mathcal{C}^1$ sur $[a, b]$, $f$ continue) : $\int_{\varphi(a)}^{\varphi(b)} f(x)\,dx = \int_a^b f\big(\varphi(t)\big)\varphi'(t)\,dt$. En pratique : $x = \varphi(t)$, $dx = \varphi'(t)\,dt$, et on change les bornes.
>
> **Fractions rationnelles** : on décompose en éléments simples, puis $\frac{1}{(x - x_0)^k}$ s'intègre directement, et $\frac{\alpha x + \beta}{ax^2 + bx + c}$ (discriminant $< 0$) se coupe en un terme $\frac{u'}{u}$ et un terme en $\arctan$ après mise sous forme canonique. Pour une fraction en $\cos x$ et $\sin x$ : $t = \tan\frac x2$ donne $\cos x = \frac{1 - t^2}{1 + t^2}$, $\sin x = \frac{2t}{1 + t^2}$, $dx = \frac{2\,dt}{1 + t^2}$.
"""

GROUPES = []
