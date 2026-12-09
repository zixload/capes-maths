FICHIER = "TD 8 - Matrices.md"
PRINCIPAL = "ch8_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 8"
---

# TD 8 — Matrices

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/02 - Matrices et déterminants|Thème 2 — Matrices et déterminants]] · même thème : TD 12, TD 13 · en partie : TD 31.

**Cours** : [[15 - Notes de cours/02 - Matrices et déterminants/01 - Calcul matriciel et matrices inversibles|Calcul matriciel et matrices inversibles]] · livre Exo7 Algèbre, chapitre 8.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> - **Produit** : $AB$ existe si (colonnes de $A$) = (lignes de $B$) ; $(n \times p)(p \times q) = n \times q$ ; $c_{ij} = \sum_k a_{ik}b_{kj}$ (ligne $i$ de $A$ par colonne $j$ de $B$).
> - **Pièges** : $AB \neq BA$ en général ; $AB = 0 \not\Rightarrow A = 0$ ou $B = 0$ ; $AB = AC \not\Rightarrow B = C$ (sauf si $A$ est inversible).
> - **Binôme** : $(A + B)^n = \sum_k \binom nk A^{n-k}B^k$ **seulement si** $AB = BA$.
> - **Inverse** : $AB = BA = I_n$ ; $(AB)^{-1} = B^{-1}A^{-1}$ ; en taille 2, si $ad - bc \neq 0$, $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$.
> - **Méthode de Gauss** : $(A \mid I) \to (I \mid A^{-1})$, mêmes opérations des deux côtés. $A$ inversible $\iff$ sa forme échelonnée réduite est $I_n$ $\iff$ ($AX = 0 \Rightarrow X = 0$).
> - Une relation $A^2 + \alpha A + \beta I = 0$ avec $\beta \neq 0$ donne l'inverse sans calcul.
> - **Transposée** : $(AB)^T = B^TA^T$. **Trace** : $\operatorname{tr}(AB) = \operatorname{tr}(BA)$. Triangulaire inversible $\iff$ diagonale sans zéro.

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 8 d'Exo7 (les mêmes que dans Ardoise, avec leurs corrigés).*
"""

GROUPES = [
    ("**§ 1 — Définitions, somme**", [
        ("m8-1-01-sommes-de-matrices.md",),
        ("m8-1-02-regles-de-calcul.md",),
    ]),
    ("**§ 2 — Produit, puissances, binôme**", [
        ("m8-2-01-produits-possibles.md",),
        ("m8-2-02-carres-et-produits.md",),
        ("m8-2-03-puissances-binome.md", None, "★★"),
    ]),
    ("**§ 3 — Inverse : définition**", [
        ("m8-3-01-inverses-et-produits.md",),
        ("m8-3-02-inverse-3x3-systeme.md",),
        ("m8-3-03-inverse-sans-calcul.md", None, "★★"),
    ]),
    ("**§ 4 — Inverse : calcul**", [
        ("m8-4-01-inverses-2x2.md", None, "★★"),
        ("m8-4-02-inverse-rotation.md",),
        ("m8-4-03-inverses-3x3-gauss.md", None, "★★"),
        ("m8-4-04-inverses-4x4.md", None, "★★"),
        ("m8-4-05-inverse-5x5-blocs.md", None, "★★"),
    ]),
    ("**§ 5 — Systèmes et matrices élémentaires**", [
        ("m8-5-01-systemes-forme-matricielle.md", None, "★★"),
        ("m8-5-02-matrices-elementaires.md",),
        ("m8-5-03-echelonnee-reduite.md",),
    ]),
    ("**§ 6 — Triangulaires, transposée, trace, symétriques**", [
        ("m8-6-01-triangulaires.md", None, "★★"),
        ("m8-6-02-transposee-et-trace.md",),
        ("m8-6-03-inverse-symetrique.md", None, "★★"),
        ("m8-6-04-unicite-decomposition.md", None, "★★★"),
    ]),
]
