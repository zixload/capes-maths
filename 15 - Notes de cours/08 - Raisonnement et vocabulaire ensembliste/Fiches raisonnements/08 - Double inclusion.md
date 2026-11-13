---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Double inclusion (égalité d'ensembles)

> [!summary] Le principe
> $A = B \iff (A \subset B \text{ et } B \subset A)$. Pour montrer que deux ensembles sont égaux, on montre **chaque inclusion**. Et une inclusion $A \subset B$ se montre en prenant un élément quelconque de $A$ et en prouvant qu'il est dans $B$.

C'est la version « ensembles » de [[07 - Équivalence|l'équivalence]] : $x \in A \iff x \in B$.

## Quand l'utiliser

- « Montrer que $A = B$ » pour des ensembles : lois de Morgan, distributivité ;
- images directes et réciproques : $f^{-1}(B \cap C) = f^{-1}(B) \cap f^{-1}(C)$… ;
- plus tard en algèbre linéaire : égalité de sous-espaces, noyau, image.

## Squelette de rédaction

> [!example] À recopier
> **($\subset$)** **Soit** $x \in A$. … **Donc** $x \in B$. Ainsi $A \subset B$.
>
> **($\supset$)** **Soit** $x \in B$. … **Donc** $x \in A$. Ainsi $B \subset A$.
>
> Par double inclusion, $A = B$.

## Exemple rédigé

**Montrer que $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$.**

**($\subset$)** Soit $x \in A \cap (B \cup C)$. Alors $x \in A$, et $x \in B$ ou $x \in C$.
- Si $x \in B$ : $x \in A \cap B$.
- Si $x \in C$ : $x \in A \cap C$.

Dans les deux cas, $x \in (A \cap B) \cup (A \cap C)$.

**($\supset$)** Soit $x \in (A \cap B) \cup (A \cap C)$.
- Si $x \in A \cap B$ : $x \in A$ et $x \in B \subset B \cup C$.
- Si $x \in A \cap C$ : $x \in A$ et $x \in C \subset B \cup C$.

Dans les deux cas, $x \in A \cap (B \cup C)$.

Par double inclusion, les deux ensembles sont égaux.

*Remarque : chaque inclusion s'est faite [[02 - Disjonction de cas|par cas]], à cause du « ou ».*

## Pièges

- Ne faire qu'**une** inclusion.
- Raisonner sur un **dessin** (diagramme de Venn) : il aide à comprendre, mais ne prouve rien.
- Prendre un élément **particulier** au lieu d'un élément quelconque (« Soit $x$… »).
- Pour montrer $A \neq B$, pas de double inclusion : il suffit d'un élément de l'un qui n'est pas dans l'autre (contre-exemple).

## Pour s'entraîner dans Ardoise

- [[70 - Ardoise/exercices/m2-1-03-distributivite-morgan|Distributivité et loi de Morgan pour les ensembles]]
- [[70 - Ardoise/exercices/m2-1-01-a-different-de-b|Caractériser A ≠ B]]
