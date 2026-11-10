---
titre: Démontrer les équivalences de la Proposition 1
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 4
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 1, n° 4.*

Soient $P$, $Q$, $R$ trois assertions. Démontrer les équivalences de la Proposition 1 que le cours n'a pas démontrées :

1. $P \iff \text{non}(\text{non}(P))$
2. $(P \text{ et } Q) \iff (Q \text{ et } P)$
3. $(P \text{ ou } Q) \iff (Q \text{ ou } P)$
5. $\text{non}(P \text{ ou } Q) \iff (\text{non } P) \text{ et } (\text{non } Q)$
7. $P \text{ ou } (Q \text{ et } R) \iff (P \text{ ou } Q) \text{ et } (P \text{ ou } R)$
8. $(P \Rightarrow Q) \iff (\text{non}(Q) \Rightarrow \text{non}(P))$

## Corrigé
Deux assertions sont équivalentes quand elles ont la même table de vérité.

1. Si $P$ est vraie, non $P$ est fausse et non(non $P$) est vraie ; si $P$ est fausse, non $P$ est vraie et non(non $P$) est fausse. Même table que $P$.
2. et 3. « et » est vrai seulement quand les deux sont vraies, « ou » est faux seulement quand les deux sont fausses : ces définitions ne dépendent pas de l'ordre, donc les tables de $P$ et $Q$ / $Q$ et $P$ (resp. ou) sont identiques.
5. | $P$ | $Q$ | non$(P$ ou $Q)$ | non $P$ et non $Q$ |
   |---|---|---|---|
   | V | V | F | F |
   | V | F | F | F |
   | F | V | F | F |
   | F | F | V | V |
7. Cas par cas sur $P$. Si $P$ est vraie, les deux membres sont vrais (un « ou » avec $P$ vraie est vrai). Si $P$ est fausse, le membre de gauche vaut « $Q$ et $R$ » et celui de droite « $Q$ et $R$ » aussi. Les deux membres ont toujours la même valeur.
8. $P \Rightarrow Q$ équivaut à « $(\text{non } P)$ ou $Q$ ». De même, non $Q \Rightarrow$ non $P$ équivaut à « non(non $Q$) ou (non $P$) », c'est-à-dire « $Q$ ou (non $P$) » par 1., puis à « (non $P$) ou $Q$ » par 3. Les deux assertions sont donc équivalentes.

## À surveiller
- Une table de vérité complète a 4 lignes pour 2 assertions, 8 lignes pour 3 (ou un raisonnement cas par cas propre).
- Pour 8., citer les équivalences déjà prouvées que l'on utilise.
