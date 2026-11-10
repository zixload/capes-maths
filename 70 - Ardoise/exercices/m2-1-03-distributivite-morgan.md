---
titre: Distributivité et loi de Morgan pour les ensembles
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 3
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 1, n° 3.*

Soient $A, B, C$ des parties d'un ensemble $E$. Montrer :

1. $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$ ;
2. $\complement(A \cap B) = \complement A \cup \complement B$ (complémentaires dans $E$).

## Corrigé
On raisonne par équivalences, pour un élément $x$ de $E$ quelconque.

1. $x \in A \cup (B \cap C) \iff x \in A \text{ ou } (x \in B \text{ et } x \in C)$
   $\iff (x \in A \text{ ou } x \in B) \text{ et } (x \in A \text{ ou } x \in C)$ (distributivité du « ou » sur le « et », Proposition 1 du chapitre 1)
   $\iff x \in (A \cup B) \cap (A \cup C)$.
   Les deux ensembles ont les mêmes éléments, ils sont égaux.
2. $x \in \complement(A \cap B) \iff \text{non}(x \in A \text{ et } x \in B)$
   $\iff x \notin A \text{ ou } x \notin B$ (loi de Morgan)
   $\iff x \in \complement A \cup \complement B$.
   D'où l'égalité.

## À surveiller
- Traduire chaque opération : $\cup$ ↔ « ou », $\cap$ ↔ « et », $\complement$ ↔ « non ».
- Citer la règle logique utilisée à chaque étape.
- Conclure par l'égalité des ensembles (ou faire une double inclusion).
