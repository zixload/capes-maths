FICHIER = "TD 2 - Ensembles et applications.md"
PRINCIPAL = "ch2_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 2"
---

# TD 2 — Ensembles et applications

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Thème 8 — Raisonnement et vocabulaire ensembliste]] · même thème : TD 1 · touche aussi : thème 14 (Dénombrement).

**Cours** : [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/03 - Ensembles et applications|Ensembles et applications]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/04 - Relations d'ordre et d'équivalence|Relations d'ordre et d'équivalence]] · [[15 - Notes de cours/14 - Dénombrement/01 - Cardinaux, listes et combinaisons|Dénombrement]] · livre Exo7 Algèbre, chapitre 2.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Ensembles**
> - $A \subset B \iff \forall x\ (x \in A \Rightarrow x \in B)$ ; $A = B \iff$ ($A \subset B$ et $B \subset A$) : **double inclusion**.
> - Lois de Morgan : $\complement(A \cup B) = \complement A \cap \complement B$ et $\complement(A \cap B) = \complement A \cup \complement B$.
> - $\in$ relie un élément à un ensemble, $\subset$ relie deux ensembles.
>
> **Applications** ($f : E \to F$)
> - Image directe : $y \in f(A) \iff \exists x \in A,\ y = f(x)$. Image réciproque : $x \in f^{-1}(B) \iff f(x) \in B$ (a un sens pour toute $f$).
> - **Injective** : $\forall x, x' \in E\ (f(x) = f(x') \Rightarrow x = x')$. **Surjective** : $\forall y \in F\ \exists x \in E,\ f(x) = y$. **Bijective** : les deux ; tout $y$ a un unique antécédent.
> - $g \circ f(x) = g(f(x))$ (« $f$ d'abord »). $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
>
> **Dénombrement** : $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B - \operatorname{Card}(A \cap B)$ ; $\operatorname{Card} \mathcal{P}(E) = 2^n$ ; $p$-listes : $n^p$ ; arrangements : $\frac{n!}{(n-p)!}$ ; parties à $p$ éléments : $\binom np$ ; binôme $(a + b)^n = \sum_{k=0}^{n} \binom nk a^kb^{n-k}$.
>
> **Relation d'équivalence** : réflexive, symétrique, transitive ; classes = paquets d'éléments en relation, qui forment une partition.

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 2 d'Exo7 et les exercices complémentaires d'Ardoise.*
"""

C = "Exercice complémentaire."
GROUPES = [
    ("**§ 1 — Ensembles**", [
        ("m2-1-01-a-different-de-b.md",),
        ("m2-1-02-parties.md",),
        ("m2-1-03-distributivite-morgan.md",),
        ("m2-1-04-produit-cartesien.md",),
        ("m2-1-05-parties-du-plan.md",),
    ]),
    ("**§ 2 — Applications**", [
        ("m2-2-01-negation-egalite-applications.md",),
        ("m2-2-02-graphe-4-sur-n-plus-1.md",),
        ("m2-2-03-composition.md",),
        ("m2-2-04-images-carre.md", None, "★★"),
        ("ch2-01-graphe-2x-plus-1.md", C),
        ("ch2-03-image-directe-carre.md", C, "★★"),
    ]),
    ("**§ 3 — Injection, surjection, bijection**", [
        ("m2-3-01-injective-surjective.md", None, "★★"),
        ("m2-3-02-bijection-reciproque.md", None, "★★"),
    ]),
    ("**§ 4 — Ensembles finis, dénombrement**", [
        ("m2-4-01-injections-n-dans-n-plus-1.md", None, "★★"),
        ("m2-4-02-surjections-n-plus-1-sur-n.md", None, "★★★"),
        ("m2-4-03-cinq-cartes.md",),
        ("m2-4-04-listes-k-elements.md",),
        ("m2-4-05-developper-binome.md",),
        ("m2-4-06-parties-paires-impaires.md", None, "★★"),
        ("ch2-04-cardinal-union.md", C),
    ]),
    ("**§ 5 — Relations d'équivalence**", [
        ("m2-5-01-relation-2x-plus-y.md", None, "★★"),
        ("m2-5-02-relation-plan-droites.md",),
        ("m2-5-03-tables-z6z.md",),
        ("m2-5-04-tables-z5z-z8z.md",),
    ]),
]
