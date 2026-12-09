FICHIER = "TD 6 - Groupes.md"
PRINCIPAL = "ch6_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 6"
---

# TD 6 — Groupes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/06 - Groupes|Thème 6 — Groupes]] · même thème : TD 33 · en partie : TD 34.

**Cours** : [[15 - Notes de cours/06 - Groupes/01 - Groupes, sous-groupes et morphismes|Groupes, sous-groupes, morphismes]] · [[15 - Notes de cours/06 - Groupes/02 - Groupes monogènes et cycliques|Groupes cycliques]] · [[15 - Notes de cours/06 - Groupes/03 - Ordre d'un élément et indicatrice d'Euler|Ordre d'un élément]] · [[15 - Notes de cours/06 - Groupes/04 - Groupe symétrique|Groupe symétrique]] · livre Exo7 Algèbre, chapitre 6.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Groupe** $(G, \star)$ : loi interne, associative, élément neutre $e$, tout élément a un inverse. Commutatif (abélien) si $x \star y = y \star x$. Règles : $(x \star y)^{-1} = y^{-1} \star x^{-1}$ ; on peut simplifier : $x \star y = x \star z \Rightarrow y = z$.
>
> **Sous-groupe** : $H \subset G$ est un sous-groupe $\iff$ $e \in H$ et pour tous $x, y \in H$, $x \star y^{-1} \in H$. Les sous-groupes de $(\mathbb{Z}, +)$ sont les $n\mathbb{Z}$.
>
> **Morphisme** $f : G \to G'$ : $f(x \star y) = f(x) \diamond f(y)$ ; alors $f(e) = e'$, $f(x^{-1}) = f(x)^{-1}$. $\operatorname{Ker} f = f^{-1}(\{e'\})$ et $\operatorname{Im} f$ sont des sous-groupes ; **$f$ injectif $\iff \operatorname{Ker} f = \{e\}$**. Isomorphisme = morphisme bijectif.
>
> **$\mathbb{Z}/n\mathbb{Z}$** : classes modulo $n$, $\bar p + \bar q = \overline{p + q}$ ; tout groupe cyclique d'ordre $n$ (engendré par un $a$ avec $a^n = e$) est isomorphe à $\mathbb{Z}/n\mathbb{Z}$ par $\bar k \mapsto a^k$.
>
> **Compléments du programme** (pas dans le chapitre 6 du livre, mais dans ton coffre) :
> - **Ordre** d'un élément $x$ : le plus petit $k \geqslant 1$ tel que $x^k = e$ ; et $x^m = e \iff$ l'ordre divise $m$.
> - **Théorème de Lagrange** : dans un groupe fini, l'ordre d'un sous-groupe divise l'ordre du groupe ; donc l'ordre de tout élément divise $|G|$, et $x^{|G|} = e$.
> - **Permutations** : décomposition unique en cycles à supports disjoints (qui commutent) ; l'ordre est le ppcm des longueurs des cycles ; un $k$-cycle a pour **signature** $(-1)^{k-1}$, et la signature $\varepsilon : S_n \to \{-1, 1\}$ est un morphisme.
"""

GROUPES = []
