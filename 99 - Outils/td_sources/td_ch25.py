FICHIER = "TD 25 - Dénombrement.md"
PRINCIPAL = "ch25_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Dénombrements (J.-L. Rouget)"
---

# TD 25 — Dénombrement

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/14 - Dénombrement|Thème 14 — Dénombrement]] · en partie : TD 2.

**Cours** : [[15 - Notes de cours/14 - Dénombrement/01 - Cardinaux, listes et combinaisons|Cardinaux, listes et combinaisons]] · [[15 - Notes de cours/14 - Dénombrement/02 - Formule du binôme|Formule du binôme]]. Les premiers exercices de dénombrement (mini-exercices du livre et fiche Exo7 « Dénombrement ») sont au TD 2.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Principes** : si $A$ et $B$ sont finis et disjoints, $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B$ ; $\operatorname{Card}(A \times B) = \operatorname{Card} A \times \operatorname{Card} B$ ; deux ensembles en bijection ont le même cardinal.
> - $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B - \operatorname{Card}(A \cap B)$, et pour trois ensembles on ajoute $\operatorname{Card}(A \cap B \cap C)$ après avoir retranché les trois intersections deux à deux (formule du crible).
> - $\operatorname{Card}(\complement_E A) = \operatorname{Card} E - \operatorname{Card} A$ : compter le contraire est souvent plus simple (« au moins un »).
>
> **Listes et combinaisons** (avec $\operatorname{Card} E = n$) :
> - **$p$-listes** (applications de $[\![1, p]\!]$ dans $E$) : $n^p$ ;
> - **$p$-listes d'éléments distincts** (injections) : $n(n - 1)\cdots(n - p + 1) = \frac{n!}{(n - p)!}$ pour $p \leqslant n$ ; **permutations** de $E$ : $n!$ ;
> - **parties à $p$ éléments** (combinaisons) : $\binom np = \frac{n!}{p!\,(n - p)!}$ ; toutes les parties : $2^n$.
>
> **Coefficients binomiaux** : $\binom np = \binom{n}{n-p}$, **Pascal** $\binom{n}{p-1} + \binom np = \binom{n+1}{p}$, et $p\binom np = n\binom{n-1}{p-1}$.
>
> **Binôme de Newton** (dans un anneau commutatif, ou pour $a$ et $b$ qui commutent) : $(a + b)^n = \sum_{k=0}^n\binom nka^kb^{n-k}$. En particulier $\sum_k\binom nk = 2^n$ et $\sum_k(-1)^k\binom nk = 0$ pour $n \geqslant 1$.
>
> **Méthode** : décrire précisément l'objet compté (ordonné ou non ? répétitions permises ?), puis le construire étape par étape (principe multiplicatif) ou le mettre en bijection avec un ensemble connu.
"""

GROUPES = []
