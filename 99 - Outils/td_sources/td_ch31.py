FICHIER = "TD 31 - Réduction des endomorphismes.md"
PRINCIPAL = "ch31_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, cours Valeurs propres et Diagonalisation ; CAPES 2014 (session exceptionnelle)"
---

# TD 31 — Réduction des endomorphismes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/01 - Algèbre linéaire|Thème 1 — Algèbre linéaire]] · même thème : TD 7, TD 9, TD 10, TD 11 · en partie : TD 12 · touche aussi : thème 2 (Matrices et déterminants).

**Cours** : [[15 - Notes de cours/01 - Algèbre linéaire/07 - Réduction des endomorphismes|Réduction des endomorphismes]] · [[15 - Notes de cours/02 - Matrices et déterminants/03 - Équivalence et similitude|Équivalence et similitude]] · cours Exo7 « Valeurs propres, vecteurs propres » et « Diagonalisation » (dossier 30 - Cours gratuits, n° 09 et 10).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Éléments propres** de $u \in \mathcal{L}(E)$, $\dim E = n$ : $\lambda$ est **valeur propre** s'il existe $x \neq 0$ tel que $u(x) = \lambda x$, c'est-à-dire si $u - \lambda\,\mathrm{Id}$ n'est pas injectif. Le **sous-espace propre** est $E_\lambda = \operatorname{Ker}(u - \lambda\,\mathrm{Id})$.
> - **Polynôme caractéristique** : $\chi_A(X) = \det(XI_n - A)$, unitaire de degré $n$, avec $\chi_A = X^n - (\operatorname{tr}A)X^{n-1} + \cdots + (-1)^n\det A$. Ses racines sont les valeurs propres.
> - Des vecteurs propres associés à des valeurs propres distinctes forment une famille libre : il y a au plus $n$ valeurs propres, et les $E_\lambda$ sont en somme directe.
> - $1 \leqslant \dim E_\lambda \leqslant m(\lambda)$, multiplicité de $\lambda$ comme racine de $\chi$.
>
> **Diagonalisation** : $u$ est diagonalisable s'il existe une base de vecteurs propres, c'est-à-dire $E = \bigoplus E_\lambda$.
> - $u$ diagonalisable $\iff$ $\sum\dim E_\lambda = n$ $\iff$ $\chi$ est scindé et $\dim E_\lambda = m(\lambda)$ pour tout $\lambda$.
> - Condition suffisante : $n$ valeurs propres distinctes.
> - **Polynôme annulateur** : si $P(u) = 0$, les valeurs propres sont des racines de $P$ ; $u$ est diagonalisable si et seulement s'il annule un polynôme **scindé à racines simples**.
> - **Méthode** : $A = PDP^{-1}$, où les colonnes de $P$ sont des vecteurs propres ; alors $A^k = PD^kP^{-1}$.
>
> **Trigonalisation** : $u$ est trigonalisable si et seulement si $\chi$ est scindé ; c'est toujours le cas sur $\mathbb{C}$. Alors $\operatorname{tr}A$ est la somme des valeurs propres et $\det A$ leur produit (avec multiplicités).
>
> **Similitude et équivalence** : $A$ et $B$ sont **semblables** si $B = P^{-1}AP$ (le même endomorphisme dans deux bases) ; elles ont alors même polynôme caractéristique, même trace, même déterminant, même rang. $A$ et $B$ sont **équivalentes** si $B = QAP$ avec $P$, $Q$ inversibles, ce qui équivaut à avoir le même rang.
"""

GROUPES = []
