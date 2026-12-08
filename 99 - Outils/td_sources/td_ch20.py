FICHIER = "TD 20 - Développements limités.md"
PRINCIPAL = "ch20_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 7"
---

# TD 20 — Développements limités

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/13 - Analyse asymptotique|Thème 13 — Analyse asymptotique]].

**Cours** : [[15 - Notes de cours/13 - Analyse asymptotique/02 - Développements limités|Développements limités]] · [[15 - Notes de cours/13 - Analyse asymptotique/01 - Relations de comparaison|Relations de comparaison]] · [[15 - Notes de cours/12 - Calcul intégral et équations différentielles/03 - Formule de Taylor avec reste intégral|Formule de Taylor avec reste intégral]] · livre Exo7 Analyse, chapitre 7.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Formules de Taylor** en $a$, à l'ordre $n$ :
> - **reste intégral** ($f$ de classe $\mathcal{C}^{n+1}$) : $f(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x - a)^k + \int_a^x \frac{f^{(n+1)}(t)}{n!}(x - t)^n\,dt$ ;
> - **Taylor-Lagrange** ($f$ $n + 1$ fois dérivable) : le reste s'écrit $\frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$ avec $c$ entre $a$ et $x$ ; d'où l'**inégalité** $|\text{reste}| \leqslant M\frac{|x - a|^{n+1}}{(n+1)!}$ si $|f^{(n+1)}| \leqslant M$ ;
> - **Taylor-Young** ($f$ de classe $\mathcal{C}^n$) : le reste est $o\big((x - a)^n\big)$.
>
> **DL** : $f$ admet un DL à l'ordre $n$ en $a$ s'il existe $c_0, \ldots, c_n$ tels que $f(x) = c_0 + c_1(x - a) + \cdots + c_n(x - a)^n + o\big((x - a)^n\big)$. Il est **unique**. Le DL de $f$ en $a$ est celui de $h \mapsto f(a + h)$ en $0$. Un DL à l'ordre $0$ en $a$ équivaut à une limite en $a$ ; à l'ordre $1$, à la dérivabilité en $a$ (si $f$ est définie en $a$).
>
> **DL usuels en 0** :
> - $e^x = \sum_{k=0}^n \frac{x^k}{k!} + o(x^n)$ ; $\operatorname{ch} x$ et $\operatorname{sh} x$ : termes pairs et impairs de $e^x$ ;
> - $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$, $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots$ ;
> - $(1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2!}x^2 + \cdots + \frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}x^n + o(x^n)$ ;
> - $\frac{1}{1 - x} = 1 + x + \cdots + x^n + o(x^n)$, $\ln(1 + x) = x - \frac{x^2}{2} + \cdots + (-1)^{n-1}\frac{x^n}{n} + o(x^n)$ ;
> - $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots$, $\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^6)$.
>
> **Opérations** : somme et produit (on tronque à l'ordre $n$), composée $g \circ f$ si $f(0) = 0$, quotient en écrivant $\frac{1}{1 + u} = 1 - u + u^2 - \cdots$ avec $u \to 0$, et **intégration** terme à terme. On ne dérive pas un DL en général.
>
> **Équivalents** : $f \sim g$ en $a$ si $f = g(1 + \varepsilon)$ avec $\varepsilon \to 0$ (si $g$ ne s'annule pas près de $a$ : $\frac fg \to 1$). Le premier terme non nul d'un DL donne un équivalent. On peut multiplier et diviser des équivalents, **jamais les additionner**.
>
> **Applications** : limites (formes indéterminées), position par rapport à la tangente (signe du premier terme après le terme de degré 1), asymptotes en $\pm\infty$ (DL de $\frac{f(x)}{x}$ en posant $h = \frac1x$).
"""

GROUPES = []
