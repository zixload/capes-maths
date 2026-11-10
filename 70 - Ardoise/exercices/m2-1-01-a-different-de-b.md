---
titre: Caractériser $A \neq B$
chapitre: 2 · Ensembles et applications (mini-exercices)
ordre: 1
---
## Énoncé
*Exo7, chapitre 2, mini-exercices du § 1, n° 1.*

En utilisant les définitions, montrer : $A \neq B$ si et seulement s'il existe $a \in A \setminus B$ ou $b \in B \setminus A$.

## Corrigé
Par définition, $A = B \iff (A \subset B \text{ et } B \subset A)$. En niant (loi de Morgan) :
$$A \neq B \iff \text{non}(A \subset B) \text{ ou } \text{non}(B \subset A).$$

Or $A \subset B$ signifie $\forall x \in A, \ x \in B$. Sa négation est $\exists a \in A, \ a \notin B$, c'est-à-dire : il existe $a \in A \setminus B$.

De même, non$(B \subset A)$ signifie : il existe $b \in B \setminus A$.

Donc $A \neq B$ si et seulement s'il existe $a \in A \setminus B$ ou $b \in B \setminus A$.

## À surveiller
- Partir de la définition de l'égalité d'ensembles (double inclusion).
- Nier « et » en « ou », et « $\forall$ » en « $\exists$ ».
- $A \setminus B$ = les éléments de $A$ qui ne sont pas dans $B$.
