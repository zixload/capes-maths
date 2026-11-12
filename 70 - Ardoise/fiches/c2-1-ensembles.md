---
paquet: Ensembles
chapitre: 2 · Ensembles et applications
ordre: 1
---
## Que signifie $A \subset E$ ?
Tout élément de $A$ est un élément de $E$ :
$$\forall x,\ (x \in A \Rightarrow x \in E).$$

## Négation de « $A \subset B$ »
$$\exists x \in A,\ x \notin B.$$

## Comment prouve-t-on que deux ensembles $A$ et $B$ sont égaux ?
Par **double inclusion** : on montre $A \subset B$ **et** $B \subset A$.

## Définitions de $A \cup B$ et de $A \cap B$
$x \in A \cup B \iff x \in A$ **ou** $x \in B$.

$x \in A \cap B \iff x \in A$ **et** $x \in B$.

## Complémentaire $\complement_E A$ et différence $A \setminus B$
$\complement_E A = \{x \in E \mid x \notin A\}$.

$A \setminus B = \{x \in A \mid x \notin B\}$, c'est-à-dire $A \cap \complement B$.

## Lois de Morgan pour les ensembles
$$\complement(A \cap B) = \complement A \cup \complement B, \qquad \complement(A \cup B) = \complement A \cap \complement B.$$
C'est la traduction de « non($P$ et $Q$) = (non $P$) ou (non $Q$) ».

## Distributivité : $A \cap (B \cup C) = \ ?$
$$A \cap (B \cup C) = (A \cap B) \cup (A \cap C),$$
et $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$.

## Qu'est-ce que $\mathcal{P}(E)$ ?
L'ensemble de **toutes les parties** de $E$ :
$$A \in \mathcal{P}(E) \iff A \subset E.$$
Il contient toujours $\varnothing$ et $E$.

## Écris $\mathcal{P}(\{1, 2\})$
$$\mathcal{P}(\{1,2\}) = \big\{\varnothing,\ \{1\},\ \{2\},\ \{1,2\}\big\},$$
soit $4 = 2^2$ éléments.

## Vrai ou faux : $1 \in \mathcal{P}(\{1, 2\})$.
- [ ] Vrai
- [x] Faux
Les éléments de $\mathcal{P}(E)$ sont des **ensembles** : $\{1\} \in \mathcal{P}(\{1,2\})$, alors que $1 \in \{1,2\}$.

## Produit cartésien $E \times F$
L'ensemble des **couples** $(x, y)$ avec $x \in E$ et $y \in F$. Un couple est ordonné : $(1, 2) \neq (2, 1)$.
