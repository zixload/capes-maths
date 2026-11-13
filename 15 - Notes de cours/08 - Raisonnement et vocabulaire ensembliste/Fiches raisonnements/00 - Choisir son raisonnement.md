---
theme: "[[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Raisonnement et vocabulaire ensembliste]]"
tags: [capes, raisonnement, fiche]
---

# Choisir son raisonnement

*La forme de l'énoncé dit presque toujours quel raisonnement employer. Lis d'abord ce qu'on te demande de montrer, repère sa forme, puis ouvre la fiche correspondante.*

## Selon la forme de ce qu'on demande

| On te demande… | Raisonnement | Fiche |
|---|---|---|
| Montrer « $P \Rightarrow Q$ » ou « pour tout $x$, $P(x) \Rightarrow Q(x)$ » | **Direct** (le réflexe par défaut) | [[01 - Raisonnement direct]] |
| La propriété dépend du signe, de la parité, d'une valeur absolue, d'un « ou » dans l'hypothèse | **Disjonction de cas** | [[02 - Disjonction de cas]] |
| Montrer « $P \Rightarrow Q$ » mais l'hypothèse $P$ est difficile à exploiter, alors que $\text{non } Q$ donne quelque chose de concret | **Contraposée** | [[03 - Contraposée]] |
| Montrer qu'une chose **n'existe pas**, **n'est pas** (irrationnel, pas entier, pas de solution), ou qu'il y a **unicité** | **Absurde** | [[04 - Absurde]] |
| « Vrai ou faux », « la réciproque est-elle vraie ? », « montrer que c'est faux » | **Tester**, puis **contre-exemple** si c'est faux | [[05 - Contre-exemple]] |
| Montrer une propriété **pour tout entier $n$**, quand le rang $n + 1$ se déduit du rang $n$ | **Récurrence** | [[06 - Récurrence]] |
| Montrer « $P \iff Q$ », « si et seulement si », une caractérisation | **Deux implications** | [[07 - Équivalence]] |
| Montrer que deux **ensembles** sont égaux | **Double inclusion** | [[08 - Double inclusion]] |

## Les deux gestes de base, valables partout

> [!important] Montrer un « pour tout »
> « **Soit** $x \in E$. » puis on raisonne sur ce $x$ **quelconque** (on ne choisit pas sa valeur). À la fin : « Ceci étant vrai pour tout $x \in E$, … »

> [!important] Montrer un « il existe »
> On **exhibe** un élément : « **Posons** $x = \dots$ » puis on **vérifie** qu'il convient. Un seul exemple suffit.

Et pour **réfuter** : un « pour tout » se réfute par **un** contre-exemple ; un « il existe » se réfute en montrant un « pour tout non… ».

## Ce qui revient le plus au CAPES

- **Le raisonnement direct** est de loin le plus fréquent : la grande majorité des questions d'un sujet se traitent par « Soit… Supposons… Donc… ».
- **La récurrence** est omniprésente dès qu'il y a des suites, des sommes, des puissances, des formules en $n$.
- **L'absurde** sert surtout pour l'irrationalité ($\sqrt 2$), l'unicité, « il y a une infinité de… », « ne s'annule pas ».
- **La contraposée** est plus rare, mais c'est elle qu'il faut sentir quand « $\text{non } Q$ » est bien plus simple à écrire que $P$ (parité, « n'est pas nul »…).
- **Le contre-exemple** tombe dans les questions « vrai ou faux » et les réciproques, très courantes à l'oral comme à l'écrit.
- **Les cas** apparaissent en complément, à l'intérieur d'une autre preuve (signe, parité, valeur absolue).

## Les raisonnements se combinent

Une vraie preuve en enchaîne souvent plusieurs : une **récurrence** dont l'hérédité est un **raisonnement direct** ; une **double inclusion** où chaque inclusion se fait **par cas** ; un **absurde** qui utilise un lemme prouvé par **contraposée** (c'est exactement la preuve de l'irrationalité de $\sqrt 2$, voir [[04 - Absurde]]).

## Les erreurs à ne plus faire (tirées de ton journal)

- Confondre **réciproque** ($Q \Rightarrow P$, aucun lien) et **contraposée** ($\text{non } Q \Rightarrow \text{non } P$, équivalente).
- Pour réfuter « $\forall x,\ P(x) \Rightarrow Q(x)$ », chercher un $x$ où $P$ est fausse : il faut **$P$ vraie et $Q$ fausse**.
- Nier « $>$ » en « $<$ » : la négation de $x > 2$ est $x \leqslant 2$.
- Oublier la **phrase de conclusion** (récurrence, « pour tout $x$ »).

*Plus tard dans l'année : l'**analyse-synthèse** (trouver la forme d'une solution, puis vérifier qu'elle convient). Elle n'est pas dans le chapitre 1 d'Exo7 ; on lui fera une fiche quand tu la rencontreras.*
