FICHIER = "TD 16 - Limites et fonctions continues.md"
PRINCIPAL = "ch16_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 3"
---

# TD 16 — Limites et fonctions continues

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 17, TD 18, TD 22.

**Cours** : [[15 - Notes de cours/11 - Fonctions d'une variable réelle/01 - Continuité et théorème des valeurs intermédiaires|Continuité et théorème des valeurs intermédiaires]] · livre Exo7 Analyse, chapitre 3.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Limite en un point** : soit $f$ définie sur un intervalle $I$ et $x_0$ un point de $I$ ou une extrémité de $I$. On a $\lim_{x_0} f = \ell$ si pour tout $\varepsilon > 0$, il existe $\delta > 0$ tel que pour tout $x \in I$, $|x - x_0| < \delta \Rightarrow |f(x) - \ell| < \varepsilon$. En $+\infty$ : pour tout $\varepsilon > 0$, il existe $A$ tel que $x > A \Rightarrow |f(x) - \ell| < \varepsilon$.
> - La limite est **unique** ; une fonction qui a une limite finie en $x_0$ est **bornée au voisinage** de $x_0$.
> - Opérations, passage à la limite dans les inégalités larges et **gendarmes**, comme pour les suites ; **composition** : si $f \to \ell$ en $x_0$ et $g \to m$ en $\ell$, alors $g \circ f \to m$ en $x_0$.
> - **Caractérisation séquentielle** : $\lim_{x_0} f = \ell$ si et seulement si, pour toute suite $(u_n)$ de $I$ qui tend vers $x_0$, $f(u_n) \to \ell$. Deux suites $u_n, v_n \to x_0$ avec $\lim f(u_n) \neq \lim f(v_n)$ prouvent que $f$ n'a pas de limite en $x_0$.
>
> **Continuité** : $f$ est continue en $x_0 \in I$ si $\lim_{x_0} f = f(x_0)$ ; continue sur $I$ si elle l'est en tout point de $I$. Les sommes, produits, quotients (dénominateur non nul) et composées de fonctions continues sont continues. Si $f$ est définie sur $I \setminus \{x_0\}$ et a une limite finie $\ell$ en $x_0$, on la **prolonge par continuité** en posant $f(x_0) = \ell$.
>
> **Théorèmes sur un intervalle** (pour $f$ continue) :
> - **Valeurs intermédiaires** : si $a < b$ sont dans $I$, $f$ prend toute valeur comprise entre $f(a)$ et $f(b)$. Forme équivalente : **l'image d'un intervalle est un intervalle**.
> - **Bornes** : une fonction continue sur un **segment** $[a, b]$ est bornée et atteint ses bornes ; $f([a, b])$ est un segment $[m, M]$.
> - **Bijection** : si $f$ est continue et **strictement monotone** sur $I$, elle réalise une bijection de $I$ sur l'intervalle $J = f(I)$, et $f^{-1}$ est continue et strictement monotone sur $J$, de même sens que $f$.
>
> **Limites usuelles de terminale** (admises : $\ln$ et $\exp$ sont au chapitre 4 du livre, la dérivée au chapitre 5) : $\frac{\sin x}{x} \to 1$, $\frac{e^x - 1}{x} \to 1$ et $\frac{\ln(1 + x)}{x} \to 1$ en $0$ ; croissances comparées $\frac{e^x}{x^n} \to +\infty$ et $\frac{\ln x}{x} \to 0$ en $+\infty$, $x\ln x \to 0$ en $0^+$.
"""

GROUPES = []
