---
titre: Contraposée de « si $n^2$ est pair, alors $n$ est pair »
chapitre: 1 · Logique et raisonnements
ordre: 3
---
## Énoncé
Soit $n$ un entier naturel.

1. Écrire la **contraposée** de l'implication « si $n^2$ est pair, alors $n$ est pair ».
2. Démontrer, par contraposition, que pour tout $n \in \mathbb{N}$ : si $n^2$ est pair, alors $n$ est pair.

## Corrigé
1. La contraposée de $P \Rightarrow Q$ est $\text{non } Q \Rightarrow \text{non } P$. Ici : « si $n$ n'est pas pair, alors $n^2$ n'est pas pair », c'est-à-dire « si $n$ est impair, alors $n^2$ est impair ».
2. Une implication et sa contraposée sont équivalentes, donc il suffit de montrer : pour tout $n \in \mathbb{N}$, si $n$ est impair alors $n^2$ est impair.
   Soit $n \in \mathbb{N}$. Supposons $n$ impair : il existe $k \in \mathbb{N}$ tel que $n = 2k + 1$.
   Alors $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, avec $2k^2 + 2k \in \mathbb{N}$, donc $n^2$ est impair.
   On a montré la contraposée, donc par contraposition : pour tout $n \in \mathbb{N}$, si $n^2$ est pair, alors $n$ est pair.

## À surveiller
- Contraposée ≠ réciproque : on **inverse ET on nie** les deux assertions.
- La négation de « pair » est « impair » ; écrire la forme $2k + 1$ avec $k$ entier quantifié (« il existe $k \in \mathbb{N}$ »).
- Rappeler pourquoi la contraposée suffit (équivalence de $P \Rightarrow Q$ et non $Q \Rightarrow$ non $P$), puis conclure.
