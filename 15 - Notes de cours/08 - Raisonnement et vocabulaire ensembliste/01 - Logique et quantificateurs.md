---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
source:
statut: À faire
tags: [capes, notes]
---

# Logique et quantificateurs

## Définitions

## Théorèmes et propriétés

*Signaler les démonstrations à savoir refaire.*

## Méthodes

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
