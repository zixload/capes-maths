FICHIER = "TD 4 - Arithmétique.md"
PRINCIPAL = "ch4_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 4"
---

# TD 4 — Arithmétique

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/04 - Arithmétique des entiers|Thème 4 — Arithmétique des entiers]] · même thème : TD 34.

**Cours** : [[15 - Notes de cours/04 - Arithmétique des entiers/01 - Divisibilité, PGCD, PPCM et algorithme d'Euclide|Divisibilité, PGCD, Euclide]] · [[15 - Notes de cours/04 - Arithmétique des entiers/02 - Nombres premiers|Nombres premiers]] · [[15 - Notes de cours/04 - Arithmétique des entiers/04 - Congruences et anneaux Z-nZ|Congruences]] · [[15 - Notes de cours/04 - Arithmétique des entiers/05 - Restes chinois et petit théorème de Fermat|Fermat]] · livre Exo7 Algèbre, chapitre 4.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Division euclidienne** : pour $a \in \mathbb{Z}$, $b \geqslant 1$, il existe un unique couple $(q, r)$ avec $a = bq + r$ et $0 \leqslant r < b$.
>
> **PGCD** : $\operatorname{pgcd}(a, b) = \operatorname{pgcd}(b, r)$ (algorithme d'Euclide : le dernier reste non nul). **Bézout** : il existe $u, v \in \mathbb{Z}$ avec $au + bv = \operatorname{pgcd}(a, b)$, obtenus en « remontant » Euclide. Corollaire : $a$ et $b$ sont premiers entre eux $\iff$ il existe $u, v$ avec $au + bv = 1$.
> - **Gauss** : si $a \mid bc$ et $\operatorname{pgcd}(a, b) = 1$, alors $a \mid c$. **Euclide** : si $p$ premier divise $bc$, il divise $b$ ou $c$.
> - $ax + by = c$ a des solutions entières $\iff \operatorname{pgcd}(a, b) \mid c$ ; si $(x_0, y_0)$ est une solution et $d = \operatorname{pgcd}(a, b)$, les solutions sont $\left(x_0 + k\frac bd,\ y_0 - k\frac ad\right)$, $k \in \mathbb{Z}$.
> - $\operatorname{pgcd}(a, b) \times \operatorname{ppcm}(a, b) = |ab|$.
>
> **Nombres premiers** : décomposition unique $n = p_1^{\alpha_1}\cdots p_r^{\alpha_r}$ ; pgcd = plus petits exposants, ppcm = plus grands ; nombre de diviseurs $(\alpha_1 + 1)\cdots(\alpha_r + 1)$ ; il y en a une infinité.
>
> **Congruences** : $a \equiv b \pmod n \iff n \mid a - b$ ; compatibles avec $+$ et $\times$ (donc avec les puissances), **pas** avec la division. $ax \equiv b \pmod n$ avec $\operatorname{pgcd}(a, n) = 1$ : multiplier par l'inverse de $a$ modulo $n$ (Bézout).
> - **Petit théorème de Fermat** : $p$ premier, $a^p \equiv a \pmod p$ ; si $p \nmid a$, $a^{p-1} \equiv 1 \pmod p$.
"""

GROUPES = []
