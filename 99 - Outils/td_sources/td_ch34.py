FICHIER = "TD 34 - Congruences, Z-nZ, restes chinois et indicatrice d'Euler.md"
PRINCIPAL = "ch34_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiches Congruence et Lemme chinois (V. Gritsenko, J.-F. Barraud) ; CAPES 2012 et 2019"
---

# TD 34 — Congruences, ℤ/nℤ, restes chinois et indicatrice d'Euler

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/04 - Arithmétique des entiers|Thème 4 — Arithmétique des entiers]] · même thème : TD 4 · touche aussi : thème 6 (Groupes), thème 10 (Nombres complexes).

**Cours** : [[15 - Notes de cours/04 - Arithmétique des entiers/03 - Sous-groupes de Z|Sous-groupes de ℤ]] · [[15 - Notes de cours/04 - Arithmétique des entiers/04 - Congruences et anneaux Z-nZ|Congruences et anneaux ℤ/nℤ]] · [[15 - Notes de cours/04 - Arithmétique des entiers/05 - Restes chinois et petit théorème de Fermat|Restes chinois et petit théorème de Fermat]] · [[15 - Notes de cours/06 - Groupes/03 - Ordre d'un élément et indicatrice d'Euler|Ordre d'un élément et indicatrice d'Euler]] · [[15 - Notes de cours/10 - Nombres complexes/02 - Racines n-ièmes de l'unité|Racines n-ièmes de l'unité]] · fiches Exo7 « Congruence » et « Lemme chinois » (dossier 30 - Cours gratuits, n° 02 et 03).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Sous-groupes de $\mathbb{Z}$** : ce sont les $n\mathbb{Z}$, $n \in \mathbb{N}$. En particulier $a\mathbb{Z} + b\mathbb{Z} = (a \wedge b)\mathbb{Z}$ (Bézout) et $a\mathbb{Z} \cap b\mathbb{Z} = (a \vee b)\mathbb{Z}$.
>
> **L'anneau $\mathbb{Z}/n\mathbb{Z}$** ($n \geqslant 2$) : les classes $\bar0, \dots, \overline{n - 1}$, avec $\bar a + \bar b = \overline{a + b}$ et $\bar a\,\bar b = \overline{ab}$.
> - $\bar a$ est **inversible** si et seulement si $a \wedge n = 1$ ; un inverse se calcule par l'algorithme d'Euclide étendu ($au + nv = 1$ donne $\bar a^{-1} = \bar u$).
> - $\mathbb{Z}/n\mathbb{Z}$ est un **corps** si et seulement si $n$ est premier.
> - Le groupe des inversibles $(\mathbb{Z}/n\mathbb{Z})^\times$ a pour cardinal l'**indicatrice d'Euler** $\varphi(n) = \operatorname{card}\{k \in [\![1, n]\!],\ k \wedge n = 1\}$.
>
> **Fermat et Euler** :
> - **Petit théorème de Fermat** : si $p$ est premier et $p \nmid a$, alors $a^{p-1} \equiv 1 \pmod p$ ; pour tout $a$, $a^p \equiv a \pmod p$.
> - **Théorème d'Euler** : si $a \wedge n = 1$, alors $a^{\varphi(n)} \equiv 1 \pmod n$ (Lagrange dans $(\mathbb{Z}/n\mathbb{Z})^\times$).
> - $\varphi(p^\alpha) = p^\alpha - p^{\alpha - 1}$ ; $\varphi(mn) = \varphi(m)\varphi(n)$ si $m \wedge n = 1$ ; d'où $\varphi(n) = n\prod_{p \mid n}\left(1 - \frac1p\right)$.
>
> **Théorème des restes chinois** : si $m \wedge n = 1$, l'application $\bar x \mapsto (\dot x, \tilde x)$ est un isomorphisme d'anneaux $\mathbb{Z}/mn\mathbb{Z} \simeq \mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$. Un système $x \equiv a \pmod m$, $x \equiv b \pmod n$ a donc une unique solution modulo $mn$ : avec $mu + nv = 1$, c'est $x = bmu + anv$.
>
> **Groupes cycliques** :
> - $\bar k$ engendre $(\mathbb{Z}/n\mathbb{Z}, +)$ si et seulement si $k \wedge n = 1$ ; plus généralement, l'ordre de $\bar k$ est $\frac{n}{k \wedge n}$.
> - Le groupe $\mathbb{U}_n$ des racines $n$-ièmes de l'unité est cyclique d'ordre $n$, isomorphe à $\mathbb{Z}/n\mathbb{Z}$ par $\bar k \mapsto e^{2ik\pi/n}$. Ses générateurs, les **racines primitives**, sont les $e^{2ik\pi/n}$ avec $k \wedge n = 1$ : il y en a $\varphi(n)$.
> - $\sum_{d \mid n}\varphi(d) = n$.
"""

GROUPES = []
