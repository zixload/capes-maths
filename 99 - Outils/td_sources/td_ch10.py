FICHIER = "TD 10 - Espaces vectoriels.md"
PRINCIPAL = "ch10_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 10"
---

# TD 10 — Espaces vectoriels

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 9, TD 11, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/02 - Espaces vectoriels et sous-espaces|Espaces vectoriels et sous-espaces]] · [[15 - Notes de cours/01 - Algèbre linéaire/05 - Applications linéaires et rang|Applications linéaires]] · [[15 - Notes de cours/01 - Algèbre linéaire/06 - Homothéties, projections et symétries|Projections et symétries]] · livre Exo7 Algèbre, chapitre 10.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Espace vectoriel** sur $\mathbb{K}$ ($\mathbb{K} = \mathbb{R}$ ou $\mathbb{C}$) : un ensemble $E$ muni d'une addition et d'une multiplication par les scalaires vérifiant les **8 axiomes** (commutativité, associativité, neutre $0_E$, opposé ; $1 \cdot u = u$, $\lambda(\mu u) = (\lambda\mu)u$, $\lambda(u + v) = \lambda u + \lambda v$, $(\lambda + \mu)u = \lambda u + \mu u$). Exemples de référence : $\mathbb{R}^n$, $\mathcal{F}(I, \mathbb{R})$, $\mathbb{R}^{\mathbb{N}}$ (suites), $\mathbb{R}[X]$, $\mathbb{R}_n[X]$, $\mathcal{M}_{n,p}(\mathbb{R})$. Règles de calcul : $\lambda u = 0_E \iff (\lambda = 0$ ou $u = 0_E)$ ; $(-1)u = -u$.
>
> **Sous-espace vectoriel** : $F \subset E$ est un sous-espace vectoriel si et seulement si $0_E \in F$ et $\lambda u + \mu v \in F$ pour tous $u, v \in F$ et $\lambda, \mu \in \mathbb{K}$ (théorème 3). C'est alors lui-même un espace vectoriel : **c'est la méthode standard pour prouver qu'un ensemble est un espace vectoriel** (le voir dans un espace connu).
> - Pour prouver que $F$ **n'est pas** un sous-espace : $0_E \notin F$, ou un contre-exemple numérique à la stabilité.
> - L'intersection de deux sous-espaces est un sous-espace ; la réunion, en général, **non**.
>
> **Sous-espace engendré** : $\operatorname{Vect}(v_1, \ldots, v_n) = \{\lambda_1v_1 + \cdots + \lambda_nv_n \mid \lambda_i \in \mathbb{K}\}$, le plus petit sous-espace contenant les $v_i$. Pour montrer $\operatorname{Vect}(v_1, \ldots, v_n) \subset F$ ($F$ sous-espace), il suffit que chaque $v_i \in F$.
>
> **Somme** : $F + G = \{u + v \mid u \in F, v \in G\}$, le plus petit sous-espace contenant $F$ et $G$. **Somme directe** $E = F \oplus G$ (supplémentaires) $\iff$ $F \cap G = \{0_E\}$ **et** $F + G = E$ $\iff$ tout $u \in E$ s'écrit **de façon unique** $u = v + w$ avec $v \in F$, $w \in G$.
>
> **Application linéaire** $f : E \to F$ : $f(\lambda u + \mu v) = \lambda f(u) + \mu f(v)$. Alors $f(0_E) = 0_F$. $\mathcal{L}(E, F)$ est un espace vectoriel ; la composée de deux applications linéaires est linéaire ; la réciproque d'une application linéaire bijective (**isomorphisme**) est linéaire. Un **endomorphisme** est une application linéaire de $E$ dans $E$.
> - **Noyau** $\operatorname{Ker} f = \{u \in E \mid f(u) = 0_F\}$ : sous-espace de $E$. **Image** $\operatorname{Im} f = f(E)$ : sous-espace de $F$.
> - $f$ est **injective** $\iff$ $\operatorname{Ker} f = \{0_E\}$ (théorème 5). $f$ est **surjective** $\iff$ $\operatorname{Im} f = F$.
>
> **Projection et symétrie** (pour $E = F \oplus G$, $u = v + w$) : la projection sur $F$ parallèlement à $G$ est $p(u) = v$ ; la symétrie par rapport à $F$ parallèlement à $G$ est $s(u) = v - w$. On a $p \circ p = p$ et $s \circ s = \mathrm{id}_E$.
"""

GROUPES = []
