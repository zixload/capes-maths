FICHIER = "TD 1 - Logique et raisonnements.md"
PRINCIPAL = "ch1_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 1"
---

# TD 1 — Logique et raisonnements

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : déplie l'**Indication** (quand il y en a une). Le **Corrigé** seulement une fois ta rédaction finie.
> - Lis toujours **À surveiller** : ce sont les points que les correcteurs sanctionnent (et tes erreurs du journal).
> - Coche **Fait**, puis refais l'exercice **sans regarder trois jours plus tard**.
> - Difficulté : ★ application directe du cours · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Thème 8 — Raisonnement et vocabulaire ensembliste]] · même thème : TD 2.

**Cours** : [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/01 - Logique et quantificateurs|Logique et quantificateurs]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/02 - Types de raisonnement|Types de raisonnement]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/Fiches raisonnements/00 - Choisir son raisonnement|Choisir son raisonnement]] · livre Exo7 Algèbre, chapitre 1.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Négations**
> - $\operatorname{non}(P \text{ et } Q) \equiv (\operatorname{non} P) \text{ ou } (\operatorname{non} Q)$ ; $\operatorname{non}(P \text{ ou } Q) \equiv (\operatorname{non} P) \text{ et } (\operatorname{non} Q)$.
> - $\operatorname{non}(P \Rightarrow Q) \equiv P \text{ et } (\operatorname{non} Q)$ : la négation d'une implication n'est **pas** une implication.
> - $\operatorname{non}(\forall x,\ P(x)) \equiv \exists x,\ \operatorname{non} P(x)$ ; $\operatorname{non}(\exists x,\ P(x)) \equiv \forall x,\ \operatorname{non} P(x)$. On échange tous les quantificateurs **dans l'ordre**, puis on nie la fin.
> - $\operatorname{non}(a < b) \equiv a \geqslant b$ : une inégalité stricte devient large, et inversement.
>
> **Implication**
> - $P \Rightarrow Q \equiv (\operatorname{non} P) \text{ ou } Q$ ; elle n'est fausse que si $P$ est vraie et $Q$ fausse.
> - **Réciproque** : $Q \Rightarrow P$, aucun lien de vérité avec $P \Rightarrow Q$.
> - **Contraposée** : $(\operatorname{non} Q) \Rightarrow (\operatorname{non} P)$, toujours **équivalente** à $P \Rightarrow Q$.
>
> **Raisonnements** : direct (« Soit $x$… Supposons $P$… donc $Q$ ») · cas par cas · contraposée · absurde · contre-exemple (pour réfuter un « pour tout ») · récurrence (initialisation, hérédité, **conclusion**).

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 1 d'Exo7 et les exercices complémentaires d'Ardoise (les mêmes que dans l'appli, avec leurs corrigés).*
"""

GROUPES = [
    ("**§ 1 — Logique**", [
        ("m1-1-01-ou-exclusif.md", None),
        ("m1-1-02-non-p-et-q.md", None),
        ("m1-1-03-negation-implication.md", None),
        ("m1-1-04-proposition-1.md", None, "★★"),
        ("m1-1-05-negation-et-ou.md", None),
        ("m1-1-06-quantificateurs-carre.md", None),
        ("m1-1-07-quantificateurs-deux-phrases.md", None),
        ("ch1-01-reciproque-x-3.md", "Exercice complémentaire."),
        ("ch1-02-sin-theta.md", "Exercice complémentaire."),
        ("ch1-03-contraposee-n2-pair.md", "Exercice complémentaire."),
    ]),
    ("**§ 2 — Raisonnements**", [
        ("m1-2-01-moyennes.md", None),
        ("m1-2-02-cas-par-cas.md", None),
        ("m1-2-03-racine-2-irrationnel.md", None, "★★"),
        ("m1-2-04-racine-n2-plus-1.md", None, "★★"),
        ("m1-2-05-contre-exemple.md", None),
        ("m1-2-06-somme-entiers.md", None),
        ("m1-2-07-bernoulli.md", None, "★★"),
        ("ch1-04-preuve-x-moins-4.md", "Exercice complémentaire."),
        ("ch1-05-recurrence-3n.md", "Exercice complémentaire."),
    ]),
]
