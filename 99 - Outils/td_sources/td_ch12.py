FICHIER = "TD 12 - Matrices et applications linéaires.md"
PRINCIPAL = "ch12_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 12"
---

# TD 12 — Matrices et applications linéaires

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/02 - Matrices et déterminants|Thème 2 — Matrices et déterminants]] · même thème : TD 8, TD 13 · en partie : TD 31 · touche aussi : thème 1 (Algèbre linéaire).

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/05 - Applications linéaires et rang|Applications linéaires et rang]] · [[15 - Notes de cours/02 - Matrices et déterminants/02 - Matrices et applications linéaires, changement de base|Matrices et applications linéaires, changement de base]] · livre Exo7 Algèbre, chapitre 12.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Rang d'une famille** : $\operatorname{rg}(v_1, \ldots, v_p) = \dim \operatorname{Vect}(v_1, \ldots, v_p)$. **Rang d'une matrice** : le rang de la famille de ses colonnes. Il ne change pas par opérations élémentaires sur les colonnes (ni sur les lignes), et $\operatorname{rg} A = \operatorname{rg} {}^tA$. On le lit sur une forme échelonnée : c'est le nombre de colonnes non nulles.
>
> **Application linéaire en dimension finie** : $f$ est entièrement déterminée par les images des vecteurs d'une base, et ces images peuvent être choisies librement. Le **rang** de $f$ est $\operatorname{rg} f = \dim \operatorname{Im} f$ ; si $(e_1, \ldots, e_n)$ est une base de $E$, alors $\operatorname{Im} f = \operatorname{Vect}\big(f(e_1), \ldots, f(e_n)\big)$.
> - **Théorème du rang** : $\dim E = \dim \operatorname{Ker} f + \operatorname{rg} f$.
> - Si $\dim E = \dim F$ (en particulier pour un endomorphisme) : **$f$ injective $\iff$ $f$ surjective $\iff$ $f$ bijective**.
>
> **Matrice d'une application linéaire** : $\operatorname{Mat}_{\mathcal{B}, \mathcal{B}'}(f)$ a pour $j$-ième colonne les coordonnées de $f(e_j)$ dans la base d'arrivée $\mathcal{B}'$. Si $X$ et $Y$ sont les colonnes des coordonnées de $x$ et de $f(x)$, alors $Y = AX$.
> - La composée correspond au produit : $\operatorname{Mat}(g \circ f) = \operatorname{Mat}(g) \times \operatorname{Mat}(f)$ (avec des bases compatibles).
> - $f$ est bijective si et seulement si sa matrice (carrée) est inversible, et alors $\operatorname{Mat}(f^{-1}) = \operatorname{Mat}(f)^{-1}$. Le rang de $f$ est le rang de sa matrice.
>
> **Changement de bases** : la **matrice de passage** $P = P_{\mathcal{B}, \mathcal{B}'}$ a pour colonnes les coordonnées des vecteurs de la **nouvelle** base $\mathcal{B}'$ dans l'**ancienne** $\mathcal{B}$. Elle est inversible, $P^{-1} = P_{\mathcal{B}', \mathcal{B}}$.
> - Vecteurs : $X = PX'$ (ancienne colonne $= P \times$ nouvelle colonne), donc $X' = P^{-1}X$.
> - Endomorphismes : si $A = \operatorname{Mat}_{\mathcal{B}}(f)$ et $B = \operatorname{Mat}_{\mathcal{B}'}(f)$, alors **$B = P^{-1}AP$**.
> - $A$ et $B$ sont **semblables** s'il existe $P$ inversible avec $B = P^{-1}AP$ : ce sont les matrices d'un même endomorphisme dans deux bases. Alors $B^n = P^{-1}A^nP$, et $A$, $B$ ont même rang et même **trace** ($\operatorname{tr} A = \sum a_{ii}$, avec $\operatorname{tr}(AB) = \operatorname{tr}(BA)$).
"""

GROUPES = []
