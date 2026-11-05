---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
source: "Exo7 Algèbre, ch. 1 « Logique et raisonnements », § 1.1 (pages PDF 9-10)"
statut: En cours
tags: [capes, notes]
---

# I. Logique et quantificateurs

## Définitions

### Assertion

Une **assertion** est une phrase soit vraie, soit fausse, pas les deux en même temps.
Exemples : « $2 + 2 = 4$ » (vraie), « $2 \times 3 = 7$ » (fausse), « pour tout $x \in \mathbb{R}$, $x^2 \geq 0$ » (vraie).

À partir de deux assertions $P$ et $Q$, on construit de nouvelles assertions avec les **connecteurs** ci-dessous. Chacun est défini par sa **table de vérité**, qui évite de dépendre du sens flou des mots français « et », « ou ».

### « et »

$P$ et $Q$ est vraie **si $P$ et $Q$ sont vraies toutes les deux**, fausse sinon.

| $P \backslash Q$ | V | F |
|---|---|---|
| **V** | V | F |
| **F** | F | F |

*Exemple : $P$ = « la carte est un as », $Q$ = « la carte est un cœur » : « $P$ et $Q$ » n'est vraie que pour l'as de cœur.*

### « ou » (inclusif)

$P$ ou $Q$ est vraie **si au moins une des deux est vraie**, fausse seulement si les deux sont fausses.

| $P \backslash Q$ | V | F |
|---|---|---|
| **V** | V | V |
| **F** | V | F |

*Même exemple : vraie pour tout as et tout cœur, **y compris** l'as de cœur. Le « ou » mathématique n'est pas le « ou » exclusif de « fromage ou dessert ».*

### « non »

non $P$ est vraie si $P$ est fausse, fausse si $P$ est vraie.

| $P$ | V | F |
|---|---|---|
| **non $P$** | F | V |

### Implication $P \Rightarrow Q$

> [!important] Définition
> L'assertion « $(\text{non } P) \text{ ou } Q$ » est notée $P \Rightarrow Q$. Elle se lit « $P$ implique $Q$ » ou « si $P$, alors $Q$ ».

| $P \backslash Q$ | V | F |
|---|---|---|
| **V** | V | **F** |
| **F** | V | V |

- **Seul cas faux : $P$ vrai et $Q$ faux.** D'où : $\text{non}(P \Rightarrow Q) \iff P \text{ et } (\text{non } Q)$. La négation d'une implication n'est pas une implication.
- **Lecture de la table avec le « ou »** : si $P$ est faux, non $P$ est vrai, donc « (non $P$) ou $Q$ » est vrai quel que soit $Q$. Si $P$ est vrai, non $P$ est faux, donc l'implication a **exactement la valeur de $Q$**.
- En français : $P \Rightarrow Q$ vraie signifie « **chaque fois que $P$ est vrai, $Q$ est vrai** » ; le cas « $P$ vrai et $Q$ faux » n'arrive jamais.
- Si $P$ est faux, $P \Rightarrow Q$ est vraie mais **n'apprend rien sur $Q$** : « $2 + 2 = 5 \Rightarrow \sqrt{2} = 2$ » est vraie, et $\sqrt{2} = 2$ reste faux.
- $\Rightarrow$ n'est **ni une cause ni un « donc »** : c'est une règle conditionnelle. « $P$, donc $Q$ » dans une preuve, c'est autre chose : on sait que $P$ est vrai **et** que $P \Rightarrow Q$ est vraie, on en conclut $Q$.

**Vocabulaire.**
- **Réciproque** de $P \Rightarrow Q$ : l'implication $Q \Rightarrow P$ (on inverse les deux assertions). **Aucun lien de vérité** avec l'implication de départ : « $x > 2 \Rightarrow x^2 > 4$ » est vraie, sa réciproque « $x^2 > 4 \Rightarrow x > 2$ » est fausse ($x = -3$).
- **Contraposée** de $P \Rightarrow Q$ : l'implication $(\text{non } Q) \Rightarrow (\text{non } P)$. Elle a toujours la même valeur que $P \Rightarrow Q$ (Proposition 1, point 8, page suivante du cours).

*Exemples Exo7 :* « $0 \leq x \leq 25 \Rightarrow \sqrt{x} \leq 5$ » vraie (racine croissante) ; « $x \in\, ]-\infty, -4[\ \Rightarrow x^2 + 3x - 4 > 0$ » vraie (étudier le trinôme) ; « $\sin\theta = 0 \Rightarrow \theta = 0$ » fausse ($\theta = 2\pi$).

### Équivalence $P \iff Q$

> [!important] Définition
> $P \iff Q$ est l'assertion « $(P \Rightarrow Q)$ et $(Q \Rightarrow P)$ ». Elle se lit « $P$ équivaut à $Q$ » ou « $P$ si et seulement si $Q$ ».

| $P \backslash Q$ | V | F |
|---|---|---|
| **V** | V | F |
| **F** | F | V |

- Vraie **quand $P$ et $Q$ ont la même valeur** (vraies toutes les deux, ou fausses toutes les deux).
- C'est une implication **et** sa réciproque, toutes les deux vraies.
- Exemples Exo7 : pour $x, x' \in \mathbb{R}$, « $x \cdot x' = 0 \iff (x = 0 \text{ ou } x' = 0)$ » est vraie ; « $P \iff \text{non}(P)$ » est toujours fausse.

> [!warning] Convention d'écriture
> En dehors de ce chapitre, écrire « $P \Rightarrow Q$ » ou « $P \iff Q$ » sous-entend que l'assertion est **vraie**. Mais rien ne dit que $P$ et $Q$ sont vraies : $P \iff Q$ dit seulement qu'elles sont vraies en même temps ou fausses en même temps.

### Trois signes à ne pas mélanger

| Signe | Entre quoi | Ce qu'il dit | Exemple |
|---|---|---|---|
| $=$ | deux objets (nombres, fonctions…) | c'est le même objet | $\sqrt{25} = 5$ |
| $\iff$ | deux assertions | même valeur de vérité (même table) | $(P \Rightarrow Q) \iff (\text{non } P \text{ ou } Q)$ |
| $\Rightarrow$ ou « donc » | deux étapes d'un raisonnement | la première entraîne la seconde | $x \leq 25$ donc $\sqrt{x} \leq 5$ |

## Théorèmes et propriétés

*Signaler les démonstrations à savoir refaire.*

## Méthodes

### Démontrer ou réfuter une implication

La façon de répondre dépend de la formulation de la question. Il y a trois cas.

| Ce que dit l'énoncé                                                                                                              | Ce que tu sais déjà                 | Ce que tu fais                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | --------------------------------------------------------------------------------------- |
| « **Montrer que** $P \Rightarrow Q$ »                                                                                            | c'est vrai, l'énoncé te le garantit | modèle A directement, sans tester de valeurs                                            |
| « $P \Rightarrow Q$ **est-elle vraie ?** », « **Vrai ou faux** », « **la réciproque est-elle vraie ?** », « **déterminer si**… » | rien                                | tester au brouillon (chercher un $x$ avec $P$ vrai et $Q$ faux), puis modèle A **ou** B |
| « **Montrer que** $P \Rightarrow Q$ **est fausse** »                                                                             | c'est faux                          | modèle B directement : un contre-exemple                                                |

Deux remarques :

- Dans le cas du milieu, répondre « vrai » ou « faux » sans justification ne rapporte rien. Il faut quand même la preuve (A) ou le contre-exemple (B). La seule différence, c'est que tu dois d'abord décider lequel des deux.
- Au CAPES, la formulation « Montrer que… » est de loin la plus fréquente. Mais la question « la réciproque est-elle vraie ? » tombe très souvent juste après, et c'est le cas du milieu.

Ce qui ne change jamais, c'est l'ossature de la preuve quand c'est vrai (Soit… Supposons… donc… Ainsi…) et celle du contre-exemple quand c'est faux.

**Modèle A — l'implication est vraie**

> Soit $x \in$ [ensemble]. Supposons [P].
> [Étape], car [justification]…
> Donc [Q].
> Ainsi, pour tout $x \in$ [ensemble], [P] $\Rightarrow$ [Q].

**Modèle B — l'implication est fausse**

> L'implication est fausse. Contre-exemple : $x =$ [valeur].
> On a [P] : [calcul qui montre que P est vrai].
> Mais [Q] est faux : [calcul qui montre que Q est faux].
> Donc l'assertion « pour tout $x$, P $\Rightarrow$ Q » est fausse.

**Mon exemple (rédigé seul le 05/11/2026)** — Montrer que, pour tout réel $x$, $x \geq 5 \Rightarrow x^2 \geq 25$.

> Soit $x$ un réel. Supposons que $x \geq 5$.
> Alors $x \geq 5 > 0$, donc $x$ *et 5* appartiennent bien à $[0\,;+\infty[$.
> La fonction carré est croissante sur $[0\,;+\infty[$. De $x \geq 5$, on peut en déduire que $x^2 \geq 5^2$, soit $x^2 \geq 25$.
> *Ainsi, pour tout réel $x$,* $x \geq 5 \Rightarrow x^2 \geq 25$.

![[2026-11-05 - preuve implication x2 25.jpg|400]]

*En italique : les deux ajouts de la correction. La croissance compare deux nombres, les deux doivent être dans l'intervalle ; et c'est le « Soit $x$ un réel » qui donne le droit de conclure « pour tout ».* « Croissante » suffit car l'inégalité est large ; pour une inégalité stricte ($x > 2 \Rightarrow x^2 > 4$), il faut « **strictement** croissante ».

## Exemples et contre-exemples

## Questions à éclaircir

## Banque d'exercices-types

*Pour t'entraîner : lis l'énoncé, refais l'exercice de tête, puis déplie « Mécanisme » et « Corrigé » pour vérifier.*

### 1. Prouver une équivalence avec une table de vérité

**Énoncé.** À l'aide d'une table de vérité, montrer que les assertions $\text{non}(P \text{ ou } Q)$ et $(\text{non } P) \text{ et } (\text{non } Q)$ sont équivalentes.

> [!tip]- Mécanisme
> Une ligne par combinaison de valeurs de vérité ($2^n$ lignes pour $n$ assertions). On calcule chaque colonne ; deux assertions sont équivalentes quand leurs colonnes coïncident sur toutes les lignes.

> [!check]- Corrigé
> | $P$ | $Q$ | $P$ ou $Q$ | non$(P$ ou $Q)$ | non $P$ | non $Q$ | (non $P$) et (non $Q$) |
> |---|---|---|---|---|---|---|
> | V | V | V | F | F | F | F |
> | V | F | V | F | F | V | F |
> | F | V | V | F | V | F | F |
> | F | F | F | V | V | V | V |
>
> Les colonnes de $\text{non}(P \text{ ou } Q)$ et de $(\text{non } P) \text{ et } (\text{non } Q)$ sont identiques ligne par ligne : les deux assertions sont équivalentes. C'est une des lois de De Morgan.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 2. Dire si une implication est vraie ou fausse

**Énoncé.** Dire si chaque assertion est vraie ou fausse, en justifiant.

1. $\forall x \in \mathbb{R},\ x \geq 3 \Rightarrow x^2 \geq 9$
2. $\forall x \in \mathbb{R},\ x^2 \geq 9 \Rightarrow x \geq 3$
3. $1 = 2 \Rightarrow 3 = 5$

> [!tip]- Mécanisme
> Pour prouver $P \Rightarrow Q$ : supposer $P$ vraie et en déduire $Q$. Pour la réfuter : exhiber un cas où $P$ est vraie et $Q$ fausse. Si $P$ est fausse, l'implication est vraie.

> [!check]- Corrigé
> 1. **Vraie.** Soit $x \in \mathbb{R}$ tel que $x \geq 3$. Alors $x > 0$ ; en multipliant l'inégalité $x \geq 3$ par $x > 0$, on obtient $x^2 \geq 3x$, et $3x \geq 9$. Donc $x^2 \geq 9$.
> 2. **Fausse.** Pour $x = -4$ : $x^2 = 16 \geq 9$, mais $-4 < 3$. C'est un contre-exemple : $P$ vraie et $Q$ fausse.
> 3. **Vraie**, car la prémisse $1 = 2$ est fausse. L'implication ne dit rien sur $3 = 5$, qui reste faux.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 3. Nier une implication

**Énoncé.** Écrire la négation de chacune des assertions suivantes.

1. « S'il pleut, alors je prends mon parapluie. »
2. L'entier $n$ étant fixé : « si $n$ est pair, alors $n^2$ est pair ».
3. $P \Rightarrow (Q \text{ ou } R)$

> [!tip]- Mécanisme
> $\text{non}(P \Rightarrow Q) \iff \big(P \text{ et } (\text{non } Q)\big)$. La négation d'une implication n'est pas une implication.

> [!check]- Corrigé
> 1. « Il pleut et je ne prends pas mon parapluie. »
> 2. « $n$ est pair et $n^2$ est impair. »
> 3. $P \text{ et } \text{non}(Q \text{ ou } R)$, c'est-à-dire, par De Morgan, $P \text{ et } (\text{non } Q) \text{ et } (\text{non } R)$.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 4. Contraposée et réciproque

**Énoncé.** Soit $x$ un réel. On considère l'implication (I) : « si $x^2 \neq 1$, alors $x \neq 1$ ».

1. Écrire la contraposée et la réciproque de (I).
2. Démontrer (I) en passant par sa contraposée.
3. La réciproque de (I) est-elle vraie ?

> [!tip]- Mécanisme
> Contraposée de $P \Rightarrow Q$ : $(\text{non } Q) \Rightarrow (\text{non } P)$, toujours équivalente à l'implication. Réciproque : $Q \Rightarrow P$, une autre assertion, à étudier à part.

> [!check]- Corrigé
> 1. Contraposée : « si $x = 1$, alors $x^2 = 1$ ». Réciproque : « si $x \neq 1$, alors $x^2 \neq 1$ ».
> 2. Si $x = 1$, alors $x^2 = 1^2 = 1$. La contraposée est vraie, donc (I) est vraie. La contraposée transforme deux « $\neq$ », peu maniables, en deux « $=$ ».
> 3. Non : pour $x = -1$, on a $x \neq 1$ mais $x^2 = 1$. Une implication vraie peut avoir une réciproque fausse.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 5. Démontrer une équivalence

**Énoncé.** Montrer que, pour tout réel $x$ : $x^2 = x \iff (x = 0 \text{ ou } x = 1)$.

> [!tip]- Mécanisme
> Soit démontrer les deux implications ($\Rightarrow$ puis $\Leftarrow$), soit enchaîner des équivalences en justifiant chacune.

> [!check]- Corrigé
> Soit $x \in \mathbb{R}$.
> $$x^2 = x \iff x^2 - x = 0 \iff x(x - 1) = 0 \iff (x = 0 \text{ ou } x - 1 = 0).$$
> Chaque étape est réversible : on retranche $x$ aux deux membres, on factorise, puis on utilise qu'un produit de réels est nul si et seulement si l'un des facteurs est nul. D'où $x^2 = x \iff (x = 0 \text{ ou } x = 1)$.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 6. Nier une phrase quantifiée

**Énoncé.** $f$ désigne une fonction de $\mathbb{R}$ dans $\mathbb{R}$, $(u_n)$ une suite réelle et $\ell$ un réel. Écrire la négation de :

1. $\forall x \in \mathbb{R},\ f(x) \geq 0$
2. $\exists x \in \mathbb{R},\ f(x) = 0$
3. $\forall x \in \mathbb{R},\ \exists y \in \mathbb{R},\ y > x$
4. $\forall \varepsilon > 0,\ \exists N \in \mathbb{N},\ \forall n \geq N,\ |u_n - \ell| < \varepsilon$

> [!tip]- Mécanisme
> On parcourt l'énoncé de gauche à droite : chaque $\forall$ devient $\exists$, chaque $\exists$ devient $\forall$, les ensembles ne changent pas, et on nie la propriété finale.

> [!check]- Corrigé
> 1. $\exists x \in \mathbb{R},\ f(x) < 0$
> 2. $\forall x \in \mathbb{R},\ f(x) \neq 0$
> 3. $\exists x \in \mathbb{R},\ \forall y \in \mathbb{R},\ y \leq x$
> 4. $\exists \varepsilon > 0,\ \forall N \in \mathbb{N},\ \exists n \geq N,\ |u_n - \ell| \geq \varepsilon$
>
> Le 4 est la définition de « $(u_n)$ converge vers $\ell$ » : sa négation dit que $(u_n)$ ne converge pas vers $\ell$. La condition $\varepsilon > 0$ ne se nie pas : elle fait partie de l'ensemble parcouru.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 7. Traduire avec des quantificateurs (l'ordre compte)

**Énoncé.**

1. Traduire avec des quantificateurs, puis dire si c'est vrai : « tout réel admet un réel qui lui est strictement supérieur » ; « il existe un réel supérieur ou égal à tous les réels ».
2. Écrire avec des quantificateurs « $f$ est majorée sur $\mathbb{R}$ », puis sa négation.

> [!tip]- Mécanisme
> L'ordre des quantificateurs compte : dans $\forall x,\ \exists y$, le $y$ peut dépendre de $x$ ; dans $\exists y,\ \forall x$, un même $y$ doit convenir pour tous les $x$.

> [!check]- Corrigé
> 1. Première phrase : $\forall x \in \mathbb{R},\ \exists y \in \mathbb{R},\ y > x$. **Vraie** : pour $x$ donné, $y = x + 1$ convient. Seconde phrase : $\exists y \in \mathbb{R},\ \forall x \in \mathbb{R},\ y \geq x$. **Fausse** : si un tel $y$ existait, $x = y + 1$ donnerait $y \geq y + 1$, soit $0 \geq 1$, absurde. Les deux phrases ne diffèrent que par l'ordre des quantificateurs.
> 2. $\exists M \in \mathbb{R},\ \forall x \in \mathbb{R},\ f(x) \leq M$. Négation : $\forall M \in \mathbb{R},\ \exists x \in \mathbb{R},\ f(x) > M$ (« $f$ n'est pas majorée »).

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

### 8. Réfuter un énoncé universel par un contre-exemple

**Énoncé.** Vrai ou faux ?

1. $\forall x \in \mathbb{R},\ x^2 \geq x$
2. Pour tout $n \in \mathbb{N}$, l'entier $n^2 + n + 41$ est premier.
3. $\forall x \in \mathbb{R},\ x^2 > 4 \Rightarrow x > 2$

> [!tip]- Mécanisme
> La négation de $\forall x,\ P(x)$ est $\exists x,\ \text{non } P(x)$ : un seul contre-exemple suffit, mais il faut le vérifier explicitement.

> [!check]- Corrigé
> 1. **Faux** : pour $x = \frac{1}{2}$, $x^2 = \frac{1}{4} < \frac{1}{2}$.
> 2. **Faux** : pour $n = 40$, $40^2 + 40 + 41 = 1681 = 41^2$, qui n'est pas premier. La formule donne pourtant des nombres premiers pour $n = 0, 1, \dots, 39$ : tester des valeurs ne prouve jamais un énoncé « pour tout ».
> 3. **Faux** : pour $x = -3$, $x^2 = 9 > 4$, mais $-3 \leq 2$.

- Exercices de référence :
- Rejoué de tête :
	- [ ] J+1
	- [ ] J+3
	- [ ] J+7
	- [ ] J+21

## Critères de maîtrise

- [ ] Je rejoue de tête toute la banque d'exercices-types, sans erreur, à J+7
- [ ] … et encore à J+21
- [ ] Je restitue de mémoire définitions et énoncés, et je refais les démonstrations clés
- [ ] Je rédige sur papier un exercice connu sans aucune faute de rigueur
- [ ] Je réussis environ 80 % d'une fiche d'exercices jamais vus
- [ ] Je traite correctement la partie d'un sujet d'annales sur ce chapitre
