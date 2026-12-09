FICHIER = "TD 11 - Dimension finie.md"
PRINCIPAL = "ch11_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 11"
---

# TD 11 — Dimension finie

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 9, TD 10, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/03 - Familles libres, génératrices et bases|Familles libres, génératrices et bases]] · [[15 - Notes de cours/01 - Algèbre linéaire/04 - Dimension finie|Dimension finie]] · livre Exo7 Algèbre, chapitre 11.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Famille libre** $(v_1, \ldots, v_p)$ : $\lambda_1v_1 + \cdots + \lambda_pv_p = 0 \Rightarrow \lambda_1 = \cdots = \lambda_p = 0$. Sinon elle est **liée** : l'un des vecteurs est combinaison linéaire des autres. Deux vecteurs sont liés si et seulement s'ils sont colinéaires. Une famille contenant le vecteur nul est liée.
>
> **Famille génératrice** de $E$ : $E = \operatorname{Vect}(v_1, \ldots, v_p)$, c'est-à-dire que tout vecteur de $E$ est combinaison linéaire des $v_i$.
>
> **Base** : famille libre **et** génératrice. Tout $v \in E$ s'écrit alors de façon **unique** $v = \lambda_1v_1 + \cdots + \lambda_nv_n$ ; les $\lambda_i$ sont les **coordonnées** de $v$ dans la base.
> - Base canonique de $\mathbb{K}^n$ : $(e_1, \ldots, e_n)$ ; de $\mathbb{K}_n[X]$ : $(1, X, \ldots, X^n)$, soit $n + 1$ vecteurs ; de $\mathcal{M}_{n,p}(\mathbb{K})$ : les $E_{ij}$, soit $np$ vecteurs.
> - **Base incomplète** : toute famille libre se complète en une base ; de toute famille génératrice on extrait une base.
>
> **Dimension** : toutes les bases ont le même nombre d'éléments, $\dim E$. Si $\dim E = n$ :
> - une famille libre a au plus $n$ vecteurs, une famille génératrice au moins $n$ ;
> - **pour une famille de exactement $n$ vecteurs : libre $\iff$ génératrice $\iff$ base**. C'est l'outil qui divise le travail par deux.
>
> **Sous-espaces** : si $F \subset E$, alors $\dim F \leqslant \dim E$, avec **égalité si et seulement si $F = E$**. Pour montrer $F = G$ : une inclusion et l'égalité des dimensions suffisent.
> - **Formule de Grassmann** (théorème des quatre dimensions) : $\dim(F + G) = \dim F + \dim G - \dim(F \cap G)$.
> - $E = F \oplus G$ $\iff$ $F \cap G = \{0\}$ et $\dim F + \dim G = \dim E$ $\iff$ $F + G = E$ et $\dim F + \dim G = \dim E$.
> - Pour calculer $\dim \operatorname{Vect}(v_1, \ldots, v_p)$ : on retire les vecteurs combinaisons linéaires des autres jusqu'à obtenir une famille libre (pivot de Gauss).
"""

GROUPES = []
