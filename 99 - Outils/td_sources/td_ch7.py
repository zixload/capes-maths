FICHIER = "TD 7 - Systèmes linéaires.md"
PRINCIPAL = "ch7_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 7"
---

# TD 7 — Systèmes linéaires

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 9, TD 10, TD 11, TD 31 · en partie : TD 12.

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/01 - Systèmes linéaires et pivot de Gauss|Systèmes linéaires et pivot de Gauss]] · livre Exo7 Algèbre, chapitre 7.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> - Un système linéaire a **soit aucune solution, soit une seule, soit une infinité**.
> - **Opérations élémentaires** (elles donnent un système équivalent) : $L_i \leftarrow \lambda L_i$ avec $\lambda \neq 0$ ; $L_i \leftarrow L_i + \lambda L_j$ avec $j \neq i$ ; $L_i \leftrightarrow L_j$.
> - **Échelonné** : le nombre de zéros en tête de ligne augmente strictement. **Réduit** : en plus, chaque pivot vaut $1$ et est le seul non nul de sa colonne.
> - **Pivot de Gauss** : (A) échelonner de haut en bas ; (B) remonter pour réduire. Une ligne $0 = c$ avec $c \neq 0$ : aucune solution. Une inconnue sans pivot : inconnue **libre** (paramètre).
> - Écrire l'ensemble des solutions avec **un seul paramètre par inconnue libre** : $\mathcal{S} = \{(3 - z,\ 1,\ z) \mid z \in \mathbb{R}\}$.
> - Discussion selon un paramètre : on ne divise par une expression qu'après avoir traité à part les valeurs qui l'annulent.
> - Toujours **vérifier** la solution dans toutes les équations.

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 7 d'Exo7 (les mêmes que dans Ardoise, avec leurs corrigés).*
"""

GROUPES = [
    ("**§ 1 — Systèmes à deux inconnues**", [
        ("m7-1-01-systeme-trois-methodes.md",),
        ("m7-1-02-systeme-solution-fractionnaire.md",),
        ("m7-1-03-parametre-t-carre.md", None, "★★"),
        ("m7-1-04-discuter-parametre-a.md", None, "★★"),
        ("m7-1-05-discuter-parametre-b.md", None, "★★"),
    ]),
    ("**§ 2 — Généralités sur les systèmes**", [
        ("m7-2-01-construire-systemes-4x3.md", None, "★★"),
        ("m7-2-02-systeme-n-equations-cascade.md", None, "★★"),
        ("m7-2-04-trois-systemes-a.md",),
        ("m7-2-05-trois-systemes-b.md",),
        ("m7-2-06-trois-systemes-c.md",),
        ("m7-2-03-homogene-infinite.md", None, "★★"),
    ]),
    ("**§ 3 — Méthode du pivot de Gauss**", [
        ("m7-3-01-refaire-exemple-pivot.md",),
        ("m7-3-02-ecrire-systemes-echelonnes.md",),
        ("m7-3-03-resoudre-echelonnes.md",),
        ("m7-3-04-operation-inverse.md", None, "★★"),
        ("m7-3-05-pivot-3x3.md",),
        ("m7-3-06-pivot-3x4.md", None, "★★"),
        ("m7-3-07-discuter-a-b.md", None, "★★★"),
    ]),
]
