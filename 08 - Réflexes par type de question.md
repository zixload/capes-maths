---
tags: [capes, methode]
---

# Réflexes par type de question

*Chapitres couverts : **1** Logique et raisonnements · **2** Ensembles et applications · **7** Systèmes linéaires · **8** Matrices. Une section s'ajoute à chaque nouveau chapitre lu.*

> [!tip] Mode d'emploi
> 1. Devant une question, repère **le verbe et l'objet** (« montrer que … injective », « calculer $A^n$ »…).
> 2. Cherche **10 à 15 min seul** avec la procédure ci-dessous.
> 3. Bloqué : trouve la ligne de la question ici et essaie les réflexes **dans l'ordre**.
> 4. Toujours bloqué : le livre. Puis **ajoute ce qui t'a manqué** dans « Mes ajouts » du chapitre : c'est comme ça que la page devient la tienne.

## La procédure, pour toutes les questions

1. **Verbe + objet** : qu'est-ce qu'on me demande exactement ?
2. **Traduire la conclusion par sa définition** et l'écrire en haut de la réponse (« Montrons que … », « Soit … »). La moitié du travail est là.
3. **Traduire les hypothèses** : qu'est-ce que je sais, concrètement ?
4. **Chercher l'outil** : quel théorème a cette conclusion ? Ses hypothèses sont-elles vérifiées ?
5. **Si bloqué** : petits cas ($n = 1, 2, 3$) · relire la question précédente (au CAPES elle sert presque toujours) · dessin · si je doute que ce soit vrai, chercher un contre-exemple.
6. **Rédiger** : Soit… Supposons… donc… ce qui conclut.

## Logique et raisonnements (ch. 1)

Note de cours : [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/01 - Logique et quantificateurs|Logique et quantificateurs]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/02 - Types de raisonnement|Types de raisonnement]]

- **Montrer « $\forall x \in E,\ P(x)$ »** → « Soit $x \in E$. » puis montrer $P(x)$ pour ce $x$ quelconque. Jamais un exemple.
- **Montrer « $\exists x,\ P(x)$ »** → exhiber un $x$ explicite, puis vérifier $P(x)$. Pour le trouver : au brouillon, supposer qu'il existe et en déduire sa valeur.
- **Montrer qu'une affirmation « pour tout… » est fausse** → un contre-exemple explicite, vérifié par le calcul.
- **Montrer $P \Rightarrow Q$** → ① direct : « Supposons $P$. … donc $Q$. » ② contraposée « non $Q$ ⟹ non $P$ » quand non $Q$ donne une information plus maniable (« $n^2$ pair ⟹ $n$ pair » : on suppose $n$ impair) ③ absurde : supposer $P$ et non $Q$, aboutir à une contradiction.
- **Montrer $P \Leftrightarrow Q$** → deux implications, rédigées séparément (⟹ puis ⟸).
- **Nier une phrase** → $\forall \leftrightarrow \exists$ en gardant leur **ordre** ; « et » ↔ « ou » ; $\text{non}(P \Rightarrow Q) \equiv P \text{ et non } Q$ ; la négation de $>$ est $\leqslant$.
- **Montrer une propriété pour tout $n \geqslant n_0$** → récurrence : initialisation ; hérédité (« Supposons $P(n)$ vraie pour un $n \geqslant n_0$ fixé, montrons $P(n+1)$ ») ; conclusion. Besoin de $P(n)$ et $P(n-1)$ : récurrence double. Besoin de tous les précédents : récurrence forte.
- **Montrer l'unicité** → supposer que $x$ et $x'$ conviennent tous les deux, montrer $x = x'$.
- **Trouver toutes les solutions / « il existe un unique »** → analyse-synthèse : analyse (si une solution existe, elle vaut forcément…), puis synthèse (on vérifie qu'elle convient).
- **Valeur absolue, parité, signe dans l'énoncé** → disjonction des cas, tous les cas couverts.

> [!warning] Pièges
> - Un contre-exemple à « $P \Rightarrow Q$ » rend $P$ **vraie** et $Q$ **fausse** (ton erreur du 08/11 : tu étais parti sur non $P$).
> - La négation de « $x > 2$ » est « $x \leqslant 2$ », pas « $x < 2$ ».
> - La contraposée de $P \Rightarrow Q$ est équivalente à $P \Rightarrow Q$ ; la réciproque $Q \Rightarrow P$ ne l'est pas.

### Mes ajouts

| Question | Ce qui m'a manqué | Exercice |
|---|---|---|
|  |  |  |

## Ensembles et applications (ch. 2)

Note de cours : [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/03 - Ensembles et applications|Ensembles et applications]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/04 - Relations d'ordre et d'équivalence|Relations d'ordre et d'équivalence]]

- **Montrer $A \subset B$** → « Soit $x \in A$. Montrons que $x \in B$. »
- **Montrer $A = B$** → double inclusion. (Une chaîne d'équivalences seulement si chaque étape est vraiment réversible.)
- **Montrer $y \in f(A)$** → trouver $a \in A$ tel que $f(a) = y$.
- **Montrer $x \in f^{-1}(B)$** → montrer que $f(x) \in B$ (c'est la définition).
- **Montrer $f$ injective** → « Soient $x, x' \in E$ tels que $f(x) = f(x')$. Montrons que $x = x'$. » Pour une fonction réelle : strictement monotone ⟹ injective.
- **Montrer $f$ non injective** → deux éléments **distincts** de même image.
- **Montrer $f$ surjective** → « Soit $y \in F$. Cherchons $x \in E$ tel que $f(x) = y$. » : résoudre en $x$, puis vérifier que ce $x$ est bien dans $E$.
- **Montrer $f$ non surjective** → un $y \in F$ sans antécédent.
- **Montrer $f$ bijective** → ① injective + surjective ② résoudre $y = f(x)$ : une unique solution $x$ pour chaque $y \in F$ (ce qui donne aussi $f^{-1}$) ③ trouver $g$ avec $g \circ f = \mathrm{id}_E$ et $f \circ g = \mathrm{id}_F$.
- **Calculer $f^{-1}$** → résoudre $y = f(x)$ en $x$.
- **Composées** → $g \circ f$ injective ⟹ $f$ injective ; $g \circ f$ surjective ⟹ $g$ surjective.
- **Dénombrer** → l'ordre compte-t-il ? répétitions possibles ? ① $p$-listes : $n^p$ ② arrangements : $\frac{n!}{(n-p)!}$ ③ combinaisons : $\binom{n}{p}$ ④ parties d'un ensemble à $n$ éléments : $2^n$ ⑤ « au moins un » : passer au complémentaire ⑥ mettre en bijection avec un ensemble qu'on sait compter.
- **Montrer une relation d'équivalence** → réflexive, symétrique, transitive, chacune rédigée.
- **Montrer une relation d'ordre** → réflexive, **anti**symétrique, transitive.

> [!warning] Pièges
> - $f^{-1}(B)$ (image réciproque) existe **toujours**, même si $f$ n'est pas bijective.
> - $\in$ pour un élément, $\subset$ pour un ensemble ; $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}$.
> - La surjectivité dépend de l'ensemble d'arrivée : $x \mapsto x^2$ est surjective de $\mathbb{R}$ dans $\mathbb{R}_+$, pas dans $\mathbb{R}$.

### Mes ajouts

| Question | Ce qui m'a manqué | Exercice |
|---|---|---|
|  |  |  |

## Systèmes linéaires (ch. 7)

Note de cours : [[15 - Notes de cours/01 - Algèbre linéaire/01 - Systèmes linéaires et pivot de Gauss|Systèmes linéaires et pivot de Gauss]]

- **Résoudre un système** → pivot de Gauss : échelonner avec $L_i \leftarrow L_i + \lambda L_j$, $L_i \leftrightarrow L_j$, $L_i \leftarrow \lambda L_i$ ($\lambda \neq 0$), puis lire : une ligne « $0 = c$ » avec $c \neq 0$ → aucune solution ; sinon inconnues principales exprimées en fonction des paramètres libres.
- **Décrire l'ensemble des solutions** → l'écrire avec les paramètres libres. 0 paramètre : un point ; 1 : une droite ; 2 : un plan.
- **Discuter selon un paramètre $\lambda$** → pivot en gardant $\lambda$ ; chaque fois qu'un pivot dépend de $\lambda$ ou qu'on divise par une expression en $\lambda$, **séparer les cas** où elle s'annule ; finir par un récapitulatif cas par cas.
- **Système homogène** → $(0, \ldots, 0)$ est toujours solution ; la vraie question est : y en a-t-il d'autres ? Plus d'inconnues que d'équations ⟹ une infinité.
- **Pour quels seconds membres $(a, b, c)$ y a-t-il des solutions ?** → échelonner en gardant $a, b, c$ ; les lignes devenues nulles à gauche donnent les conditions sur $a, b, c$.
- **Montrer qu'un système carré a une unique solution** → $n$ pivots non nuls après Gauss (⟺ matrice inversible, voir ch. 8).
- **Intersection de droites ou de plans** → écrire le système de leurs équations et le résoudre.

> [!warning] Pièges
> - Ne pas faire $L_1 \leftarrow L_1 - L_2$ **et** $L_2 \leftarrow L_2 - L_1$ en même temps : on perd une équation.
> - Diviser par $\lambda - 1$ suppose $\lambda \neq 1$ : le cas $\lambda = 1$ se traite à part.
> - Vérifier la solution trouvée dans le système **de départ**.

### Mes ajouts

| Question | Ce qui m'a manqué | Exercice |
|---|---|---|
|  |  |  |

## Matrices (ch. 8)

Note de cours : [[15 - Notes de cours/02 - Matrices et déterminants/01 - Calcul matriciel et matrices inversibles|Calcul matriciel et matrices inversibles]]

- **Calculer un produit** → vérifier les tailles : $(n \times p)(p \times q)$ donne $n \times q$ ; $c_{ij} = \sum_k a_{ik} b_{kj}$ (ligne $i$ de $A$ · colonne $j$ de $B$).
- **Calculer $A^n$** → ① calculer $A^2$, $A^3$, deviner, démontrer par récurrence ② écrire $A = I + N$ (ou $\lambda I + N$) avec $N$ nilpotente, puis binôme : la somme s'arrête dès que $N^k = 0$ ③ diagonale : puissance de chaque coefficient ④ *(plus tard : diagonaliser, $A^n = PD^nP^{-1}$)*.
- **Calculer $(A + B)^n$** → vérifier **d'abord** que $AB = BA$ ; sinon, pas de binôme.
- **Montrer $A$ inversible / calculer $A^{-1}$** → ① deviner $B$ et vérifier $AB = I$ (un seul côté suffit pour des matrices carrées : § 5 du chapitre) ② relation donnée, comme $A^2 - 3A + 2I = 0$ : isoler $I$, ce qui donne $A \cdot \frac{3I - A}{2} = I$ ③ Gauss sur $(A \mid I)$ ④ en $2 \times 2$ : inversible ⟺ $ad - bc \neq 0$, et $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$.
- **Montrer $A$ non inversible** → ① trouver $X \neq 0$ avec $AX = 0$ ② trouver $B \neq 0$ avec $AB = 0$ ③ une ligne de zéros apparaît pendant Gauss.
- **Résoudre $AX = B$** → si $A$ est inversible, $X = A^{-1}B$ (à gauche !).
- **Simplifier $AC = BC$** → seulement si $C$ est inversible : on multiplie à droite par $C^{-1}$.
- **Inverse ou transposée d'un produit** → $(AB)^{-1} = B^{-1}A^{-1}$ ; ${}^t(AB) = {}^tB\,{}^tA$ ; $({}^tA)^{-1} = {}^t(A^{-1})$.
- **Question avec une trace** → linéarité, $\operatorname{tr}(AB) = \operatorname{tr}(BA)$, $\operatorname{tr}({}^tA) = \operatorname{tr} A$. « Montrer que $AB - BA = I_n$ est impossible » : prendre la trace des deux côtés ($0 \neq n$).
- **Symétrique / antisymétrique** → ${}^tA = A$ / ${}^tA = -A$ ; décomposition $A = \frac{A + {}^tA}{2} + \frac{A - {}^tA}{2}$.
- **Triangulaire** → un produit de triangulaires supérieures est triangulaire supérieur ; une triangulaire est inversible ⟺ aucun zéro sur la diagonale.
- **Suite $X_{n+1} = AX_n$** (annales) → récurrence : $X_n = A^n X_0$, puis calculer $A^n$.
- **Limite d'une suite de matrices** (annales) → coefficient par coefficient.

> [!warning] Pièges
> - $AB \neq BA$ en général, donc $(A + B)^2 = A^2 + AB + BA + B^2$.
> - $AB = 0$ n'implique **pas** $A = 0$ ou $B = 0$.
> - $A^2 = I$ n'implique pas $A = \pm I$.
> - $(AB)^n \neq A^n B^n$ en général.
> - $A^n$ n'a de sens que pour une matrice **carrée**.

### Mes ajouts

| Question | Ce qui m'a manqué | Exercice |
|---|---|---|
|  |  |  |
