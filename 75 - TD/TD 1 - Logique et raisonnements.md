---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 1"
---

# TD 1 — Logique et raisonnements

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : déplie l'**Indication** (quand il y en a une). Le **Corrigé** seulement une fois ta rédaction finie.
> - Lis toujours **À surveiller** : ce sont les points que les correcteurs sanctionnent (et tes erreurs du journal).
> - Coche **Fait**, puis refais l'exercice **sans regarder trois jours plus tard**.
> - Difficulté : ★ application directe du cours · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/08 - Raisonnement et vocabulaire ensembliste|Thème 8 — Raisonnement et vocabulaire ensembliste]] · même thème : TD 2.

**Cours** : [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/01 - Logique et quantificateurs|Logique et quantificateurs]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/02 - Types de raisonnement|Types de raisonnement]] · [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/Fiches raisonnements/00 - Choisir son raisonnement|Choisir son raisonnement]] · livre Exo7 Algèbre, chapitre 1.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Négations**
> - $\operatorname{non}(P \text{ et } Q) \equiv (\operatorname{non} P) \text{ ou } (\operatorname{non} Q)$ ; $\operatorname{non}(P \text{ ou } Q) \equiv (\operatorname{non} P) \text{ et } (\operatorname{non} Q)$.
> - $\operatorname{non}(P \Rightarrow Q) \equiv P \text{ et } (\operatorname{non} Q)$ : la négation d'une implication n'est **pas** une implication.
> - $\operatorname{non}(\forall x,\ P(x)) \equiv \exists x,\ \operatorname{non} P(x)$ ; $\operatorname{non}(\exists x,\ P(x)) \equiv \forall x,\ \operatorname{non} P(x)$. On échange tous les quantificateurs **dans l'ordre**, puis on nie la fin.
> - $\operatorname{non}(a < b) \equiv a \geqslant b$ : une inégalité stricte devient large, et inversement.
>
> **Implication**
> - $P \Rightarrow Q \equiv (\operatorname{non} P) \text{ ou } Q$ ; elle n'est fausse que si $P$ est vraie et $Q$ fausse.
> - **Réciproque** : $Q \Rightarrow P$, aucun lien de vérité avec $P \Rightarrow Q$.
> - **Contraposée** : $(\operatorname{non} Q) \Rightarrow (\operatorname{non} P)$, toujours **équivalente** à $P \Rightarrow Q$.
>
> **Raisonnements** : direct (« Soit $x$… Supposons $P$… donc $Q$ ») · cas par cas · contraposée · absurde · contre-exemple (pour réfuter un « pour tout ») · récurrence (initialisation, hérédité, **conclusion**).

## Partie 1 — Échauffement : exercices du livre

*Les mini-exercices du chapitre 1 d'Exo7 et les exercices complémentaires d'Ardoise (les mêmes que dans l'appli, avec leurs corrigés).*

**§ 1 — Logique**

### Exercice 1 ★

*Exo7, chapitre 1, mini-exercices du § 1, n° 1.*

Écrire la table de vérité du « ou exclusif » (le « ou » de « fromage ou dessert » : l'un ou l'autre, mais pas les deux).

> [!success]- Corrigé
> Le « ou exclusif » de $P$ et $Q$ est vrai quand **exactement une** des deux assertions est vraie.
>
> | $P$ | $Q$ | $P$ ou exclusif $Q$ |
> |---|---|---|
> | V | V | F |
> | V | F | V |
> | F | V | V |
> | F | F | F |
>
> Il diffère du « ou » mathématique (inclusif) uniquement sur la première ligne. On peut l'écrire « $(P \text{ ou } Q)$ et non$(P \text{ et } Q)$ ».

> [!warning]- À surveiller
> - Les quatre lignes doivent y être, dans un ordre clair.
> - Bien distinguer du « ou » inclusif des maths, qui est vrai sur la première ligne.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★

*Exo7, chapitre 1, mini-exercices du § 1, n° 2.*

Écrire la table de vérité de « non $(P \text{ et } Q)$ ». Que remarquez-vous ?

> [!success]- Corrigé
> | $P$ | $Q$ | $P$ et $Q$ | non $(P$ et $Q)$ |
> |---|---|---|---|
> | V | V | V | F |
> | V | F | F | V |
> | F | V | F | V |
> | F | F | F | V |
>
> On remarque que c'est exactement la table de « $(\text{non } P)$ ou $(\text{non } Q)$ » : faux seulement quand $P$ et $Q$ sont vraies. C'est une **loi de Morgan** : non$(P$ et $Q) \iff (\text{non } P)$ ou $(\text{non } Q)$.

> [!warning]- À surveiller
> - Passer par la colonne intermédiaire « $P$ et $Q$ ».
> - Formuler la remarque comme une équivalence (même table), pas seulement « c'est l'inverse ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★

*Exo7, chapitre 1, mini-exercices du § 1, n° 3.*

Écrire la négation de « $P \Rightarrow Q$ ». Justifier.

> [!success]- Corrigé
> Par définition, $P \Rightarrow Q$ est équivalente à « $(\text{non } P)$ ou $Q$ ».
>
> Sa négation est donc non$\big((\text{non } P) \text{ ou } Q\big)$, c'est-à-dire, par la loi de Morgan, $\text{non}(\text{non } P)$ et $(\text{non } Q)$, soit :
>
> $$\text{non}(P \Rightarrow Q) \iff P \text{ et } (\text{non } Q).$$
>
> C'est cohérent avec la table de vérité : $P \Rightarrow Q$ n'est fausse que lorsque $P$ est vraie et $Q$ fausse.

> [!warning]- À surveiller
> - La négation d'une implication **n'est pas une implication** (ni « $P \Rightarrow \text{non } Q$ », ni la réciproque).
> - Justifier par la définition « $(\text{non } P)$ ou $Q$ » ou par la table, pas seulement donner la réponse.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★

*Exo7, chapitre 1, mini-exercices du § 1, n° 4.*

Soient $P$, $Q$, $R$ trois assertions. Démontrer les équivalences de la Proposition 1 que le cours n'a pas démontrées :

1. $P \iff \text{non}(\text{non}(P))$
2. $(P \text{ et } Q) \iff (Q \text{ et } P)$
3. $(P \text{ ou } Q) \iff (Q \text{ ou } P)$
5. $\text{non}(P \text{ ou } Q) \iff (\text{non } P) \text{ et } (\text{non } Q)$
7. $P \text{ ou } (Q \text{ et } R) \iff (P \text{ ou } Q) \text{ et } (P \text{ ou } R)$
8. $(P \Rightarrow Q) \iff (\text{non}(Q) \Rightarrow \text{non}(P))$

> [!success]- Corrigé
> Deux assertions sont équivalentes quand elles ont la même table de vérité.
>
> 1. Si $P$ est vraie, non $P$ est fausse et non(non $P$) est vraie ; si $P$ est fausse, non $P$ est vraie et non(non $P$) est fausse. Même table que $P$.
> 2. et 3. « et » est vrai seulement quand les deux sont vraies, « ou » est faux seulement quand les deux sont fausses : ces définitions ne dépendent pas de l'ordre, donc les tables de $P$ et $Q$ / $Q$ et $P$ (resp. ou) sont identiques.
> 5. | $P$ | $Q$ | non$(P$ ou $Q)$ | non $P$ et non $Q$ |
>    |---|---|---|---|
>    | V | V | F | F |
>    | V | F | F | F |
>    | F | V | F | F |
>    | F | F | V | V |
> 7. Cas par cas sur $P$. Si $P$ est vraie, les deux membres sont vrais (un « ou » avec $P$ vraie est vrai). Si $P$ est fausse, le membre de gauche vaut « $Q$ et $R$ » et celui de droite « $Q$ et $R$ » aussi. Les deux membres ont toujours la même valeur.
> 8. $P \Rightarrow Q$ équivaut à « $(\text{non } P)$ ou $Q$ ». De même, non $Q \Rightarrow$ non $P$ équivaut à « non(non $Q$) ou (non $P$) », c'est-à-dire « $Q$ ou (non $P$) » par 1., puis à « (non $P$) ou $Q$ » par 3. Les deux assertions sont donc équivalentes.

> [!warning]- À surveiller
> - Une table de vérité complète a 4 lignes pour 2 assertions, 8 lignes pour 3 (ou un raisonnement cas par cas propre).
> - Pour 8., citer les équivalences déjà prouvées que l'on utilise.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★

*Exo7, chapitre 1, mini-exercices du § 1, n° 5.*

Écrire la négation de « $P \text{ et } (Q \text{ ou } R)$ ».

> [!success]- Corrigé
> Par la loi de Morgan sur le « et » : non$\big(P \text{ et } (Q \text{ ou } R)\big) \iff (\text{non } P) \text{ ou } \text{non}(Q \text{ ou } R)$.
>
> Puis par la loi de Morgan sur le « ou » : $\text{non}(Q \text{ ou } R) \iff (\text{non } Q) \text{ et } (\text{non } R)$.
>
> D'où : $\text{non}\big(P \text{ et } (Q \text{ ou } R)\big) \iff (\text{non } P) \text{ ou } \big((\text{non } Q) \text{ et } (\text{non } R)\big)$.

> [!warning]- À surveiller
> - La négation change « et » en « ou » **et** « ou » en « et » : les deux, à chaque niveau.
> - Garder les parenthèses.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★

*Exo7, chapitre 1, mini-exercices du § 1, n° 6.*

Écrire à l'aide des quantificateurs la phrase : « Pour tout nombre réel, son carré est positif ». Puis écrire sa négation.

> [!success]- Corrigé
> La phrase s'écrit : $\forall x \in \mathbb{R}, \ x^2 \geq 0$ (« positif » signifie $\geq 0$).
>
> Sa négation : $\exists x \in \mathbb{R}, \ x^2 < 0$.
>
> (L'assertion est vraie, sa négation est donc fausse.)

> [!warning]- À surveiller
> - Nier : $\forall$ devient $\exists$, et la propriété est niée.
> - La négation de « $\geq$ » est « $<$ », pas « $\leq$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★

*Exo7, chapitre 1, mini-exercices du § 1, n° 7.*

Écrire à l'aide des quantificateurs, puis nier :

1. « Pour chaque réel, je peux trouver un entier relatif tel que leur produit soit strictement plus grand que 1. »
2. « Pour tout entier $n$, il existe un unique réel $x$ tel que $\exp(x)$ égale $n$. »

> [!success]- Corrigé
> 1. $\forall x \in \mathbb{R}, \ \exists n \in \mathbb{Z}, \ xn > 1$.
>    Négation : $\exists x \in \mathbb{R}, \ \forall n \in \mathbb{Z}, \ xn \leq 1$.
>    (C'est la négation qui est vraie : $x = 0$ convient, car $0 \times n = 0 \leq 1$ pour tout $n$.)
> 2. $\forall n \in \mathbb{N}, \ \exists!\, x \in \mathbb{R}, \ \exp(x) = n$.
>    « Il existe un unique » se nie en « il n'en existe aucun, ou il en existe au moins deux » :
>    $\exists n \in \mathbb{N}, \ \big(\forall x \in \mathbb{R}, \ \exp(x) \neq n\big) \text{ ou } \big(\exists x, x' \in \mathbb{R}, \ x \neq x', \ \exp(x) = \exp(x') = n\big)$.
>    (La négation est vraie : pour $n = 0$, aucun réel n'a une exponentielle nulle.)

> [!warning]- À surveiller
> - L'ordre des quantificateurs compte : « $\forall x\ \exists n$ » (le $n$ dépend de $x$).
> - Nier chaque quantificateur dans l'ordre, puis la propriété : $>$ devient $\leq$.
> - $\exists!$ ne se nie pas seulement en « il en existe plusieurs » : il y a deux cas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★

*Exercice complémentaire.*

On sait que l'assertion « pour tout réel $x$, $x \geq 3 \Rightarrow x^2 \geq 9$ » est vraie.

1. Écrire sa **réciproque**.
2. Cette réciproque est-elle vraie ? Justifier par une rédaction complète.

> [!success]- Corrigé
> 1. La réciproque est : « pour tout réel $x$, $x^2 \geq 9 \Rightarrow x \geq 3$ ».
> 2. Elle est **fausse**. Il suffit d'un contre-exemple, c'est-à-dire un réel pour lequel $x^2 \geq 9$ est vraie et $x \geq 3$ est fausse.
>    Prenons $x = -4$. On a $x^2 = 16 \geq 9$, mais $-4 < 3$.
>    Donc l'assertion « pour tout réel $x$, $x^2 \geq 9 \Rightarrow x \geq 3$ » est fausse : la réciproque n'est pas vraie.

> [!warning]- À surveiller
> - Croire que la réciproque d'une implication vraie est vraie : il n'y a aucun lien de vérité entre les deux.
> - Le contre-exemple doit être **vérifié par écrit** : montrer que l'hypothèse est vraie ET que la conclusion est fausse.
> - La négation de « $x \geq 3$ » est « $x < 3$ » (pas « $x \leq 3$ »).
> - Terminer par une phrase de conclusion.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★

*Exercice complémentaire.*

Montrer que l'assertion suivante est **fausse** :

« Pour tout réel $\theta$, $\sin\theta = 0 \Rightarrow \theta = 0$. »

> [!success]- Corrigé
> Pour montrer qu'une assertion « pour tout $\theta$, $P(\theta) \Rightarrow Q(\theta)$ » est fausse, il suffit de trouver un réel $\theta$ pour lequel $P(\theta)$ est vraie et $Q(\theta)$ est fausse (c'est la négation : il existe $\theta$ tel que $P(\theta)$ et non $Q(\theta)$).
>
> Prenons $\theta = \pi$. On a $\sin \pi = 0$, donc l'hypothèse est vraie, mais $\pi \neq 0$, donc la conclusion est fausse.
>
> Ainsi l'assertion « pour tout réel $\theta$, $\sin\theta = 0 \Rightarrow \theta = 0$ » est fausse.

> [!warning]- À surveiller
> - Un seul contre-exemple suffit, mais il faut écrire les **deux** vérifications (hypothèse vraie, conclusion fausse).
> - Ne pas chercher un cas où l'hypothèse est fausse : dans ce cas l'implication est vraie et ne réfute rien.
> - Conclure par une phrase.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★

*Exercice complémentaire.*

Soit $n$ un entier naturel.

1. Écrire la **contraposée** de l'implication « si $n^2$ est pair, alors $n$ est pair ».
2. Démontrer, par contraposition, que pour tout $n \in \mathbb{N}$ : si $n^2$ est pair, alors $n$ est pair.

> [!success]- Corrigé
> 1. La contraposée de $P \Rightarrow Q$ est $\text{non } Q \Rightarrow \text{non } P$. Ici : « si $n$ n'est pas pair, alors $n^2$ n'est pas pair », c'est-à-dire « si $n$ est impair, alors $n^2$ est impair ».
> 2. Une implication et sa contraposée sont équivalentes, donc il suffit de montrer : pour tout $n \in \mathbb{N}$, si $n$ est impair alors $n^2$ est impair.
>    Soit $n \in \mathbb{N}$. Supposons $n$ impair : il existe $k \in \mathbb{N}$ tel que $n = 2k + 1$.
>    Alors $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, avec $2k^2 + 2k \in \mathbb{N}$, donc $n^2$ est impair.
>    On a montré la contraposée, donc par contraposition : pour tout $n \in \mathbb{N}$, si $n^2$ est pair, alors $n$ est pair.

> [!warning]- À surveiller
> - Contraposée ≠ réciproque : on **inverse ET on nie** les deux assertions.
> - La négation de « pair » est « impair » ; écrire la forme $2k + 1$ avec $k$ entier quantifié (« il existe $k \in \mathbb{N}$ »).
> - Rappeler pourquoi la contraposée suffit (équivalence de $P \Rightarrow Q$ et non $Q \Rightarrow$ non $P$), puis conclure.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Raisonnements**

### Exercice 11 ★

*Exo7, chapitre 1, mini-exercices du § 2, n° 1 (raisonnement direct).*

Soient $a, b \in \mathbb{R}_+$. Montrer que si $a \leq b$, alors
$$a \leq \frac{a+b}{2} \leq b \qquad \text{et} \qquad a \leq \sqrt{ab} \leq b.$$

> [!success]- Corrigé
> Soient $a, b \in \mathbb{R}_+$. Supposons $a \leq b$.
>
> **Moyenne arithmétique.** En ajoutant $a$ aux deux membres de $a \leq b$ : $2a \leq a + b$. En ajoutant $b$ : $a + b \leq 2b$. Donc $2a \leq a + b \leq 2b$, et en divisant par $2 > 0$ : $a \leq \frac{a+b}{2} \leq b$.
>
> **Moyenne géométrique.** Comme $a \geq 0$, multiplier $a \leq b$ par $a$ conserve le sens : $a^2 \leq ab$. Comme $b \geq 0$, multiplier $a \leq b$ par $b$ donne $ab \leq b^2$. Donc $a^2 \leq ab \leq b^2$, trois nombres de $[0, +\infty[$.
> La fonction racine carrée est croissante sur $[0, +\infty[$, donc $\sqrt{a^2} \leq \sqrt{ab} \leq \sqrt{b^2}$. Comme $a, b \geq 0$, $\sqrt{a^2} = a$ et $\sqrt{b^2} = b$ : $a \leq \sqrt{ab} \leq b$.

> [!warning]- À surveiller
> - Multiplier une inégalité par un nombre : dire qu'il est **positif** (ici $a \geq 0$, $b \geq 0$).
> - Pour appliquer la croissance de la racine, vérifier que les nombres sont dans $[0, +\infty[$.
> - $\sqrt{a^2} = a$ seulement parce que $a \geq 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★

*Exo7, chapitre 1, mini-exercices du § 2, n° 2 (cas par cas).*

Montrer que pour tout $n \in \mathbb{N}$, $n(n+1)$ est divisible par $2$ (distinguer les $n$ pairs des $n$ impairs).

> [!success]- Corrigé
> Soit $n \in \mathbb{N}$. Tout entier est pair ou impair ; on traite les deux cas.
>
> - **$n$ pair** : il existe $k \in \mathbb{N}$ tel que $n = 2k$. Alors $n(n+1) = 2\,k(2k+1)$, avec $k(2k+1) \in \mathbb{N}$ : c'est un multiple de $2$.
> - **$n$ impair** : il existe $k \in \mathbb{N}$ tel que $n = 2k + 1$. Alors $n + 1 = 2k + 2 = 2(k+1)$ et $n(n+1) = 2\,(2k+1)(k+1)$ : c'est un multiple de $2$.
>
> Dans tous les cas, $n(n+1)$ est divisible par $2$, et ce pour tout $n \in \mathbb{N}$.

> [!warning]- À surveiller
> - Annoncer le découpage (« tout entier est pair ou impair ») : les cas doivent couvrir toutes les possibilités.
> - Quantifier $k$ (« il existe $k \in \mathbb{N}$ »).
> - Conclure pour tous les cas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★★

*Exo7, chapitre 1, mini-exercices du § 2, n° 3 (contraposée ou absurde).*

Soient $a, b \in \mathbb{Q}$. Montrer que si $b \neq 0$, alors $a + b\sqrt{2} \notin \mathbb{Q}$. (On utilisera que $\sqrt{2} \notin \mathbb{Q}$.)

> [!success]- Corrigé
> Soient $a, b \in \mathbb{Q}$ avec $b \neq 0$. Raisonnons par l'absurde : supposons $a + b\sqrt{2} \in \mathbb{Q}$, et notons $r = a + b\sqrt{2}$.
>
> Comme $b \neq 0$, on peut écrire $\sqrt{2} = \dfrac{r - a}{b}$.
>
> Or $r$, $a$ et $b$ sont rationnels et $b \neq 0$ : la différence et le quotient de rationnels sont rationnels, donc $\dfrac{r - a}{b} \in \mathbb{Q}$, c'est-à-dire $\sqrt{2} \in \mathbb{Q}$.
>
> C'est absurde, car $\sqrt{2} \notin \mathbb{Q}$. Donc $a + b\sqrt{2} \notin \mathbb{Q}$.

> [!warning]- À surveiller
> - Annoncer « par l'absurde, supposons… » et dire où est la contradiction.
> - Utiliser $b \neq 0$ au moment de diviser : c'est là que l'hypothèse sert.
> - Justifier que $\frac{r-a}{b}$ est rationnel (stabilité de $\mathbb{Q}$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★

*Exo7, chapitre 1, mini-exercices du § 2, n° 4 (absurde).*

Soit $n \in \mathbb{N}^*$. Montrer que $\sqrt{n^2 + 1}$ n'est pas un entier.

> [!success]- Corrigé
> Soit $n \in \mathbb{N}^*$. Raisonnons par l'absurde : supposons que $p = \sqrt{n^2 + 1}$ soit un entier. Comme une racine carrée est positive, $p \in \mathbb{N}$, et $p^2 = n^2 + 1$.
>
> On a $p^2 = n^2 + 1 > n^2$, et $p, n \geq 0$, donc $p > n$ (la fonction carré est strictement croissante sur $[0, +\infty[$). Comme $p$ et $n$ sont des entiers, $p \geq n + 1$.
>
> Alors $p^2 \geq (n+1)^2 = n^2 + 2n + 1$. Or $n \geq 1$, donc $2n + 1 \geq 3 > 1$, et $p^2 > n^2 + 1$.
>
> C'est absurde puisque $p^2 = n^2 + 1$. Donc $\sqrt{n^2 + 1}$ n'est pas un entier.

> [!warning]- À surveiller
> - Passer de $p > n$ à $p \geq n + 1$ : c'est là qu'on utilise que ce sont des **entiers**.
> - Utiliser l'hypothèse $n \geq 1$ (pour $n = 0$, $\sqrt{1} = 1$ est un entier !).
> - Croissance **stricte** du carré pour garder l'inégalité stricte.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 15 ★

*Exo7, chapitre 1, mini-exercices du § 2, n° 5 (contre-exemple).*

Est-ce que pour tout $x \in \mathbb{R}$, on a $x < 2 \Rightarrow x^2 < 4$ ? Justifier.

> [!success]- Corrigé
> Non. Pour montrer que l'assertion « $\forall x \in \mathbb{R}, \ x < 2 \Rightarrow x^2 < 4$ » est fausse, il suffit d'un réel $x$ tel que $x < 2$ soit vraie et $x^2 < 4$ soit fausse.
>
> Prenons $x = -3$ : on a bien $-3 < 2$, mais $x^2 = 9 \geq 4$.
>
> L'assertion est donc fausse.

> [!warning]- À surveiller
> - Vérifier par écrit les **deux** points du contre-exemple : l'hypothèse vraie, la conclusion fausse.
> - La négation de « $x^2 < 4$ » est « $x^2 \geq 4$ ».
> - Ne pas chercher un $x$ avec $x \geq 2$ : l'implication y est vraie.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★

*Exo7, chapitre 1, mini-exercices du § 2, n° 6 (récurrence).*

Montrer que pour tout $n \geq 1$ : $1 + 2 + \cdots + n = \dfrac{n(n+1)}{2}$.

> [!success]- Corrigé
> Pour $n \geq 1$, notons $P(n)$ l'assertion « $1 + 2 + \cdots + n = \frac{n(n+1)}{2}$ ».
>
> **Initialisation.** Pour $n = 1$ : le membre de gauche vaut $1$ et celui de droite $\frac{1 \times 2}{2} = 1$. Donc $P(1)$ est vraie.
>
> **Hérédité.** Soit $n \geq 1$. Supposons $P(n)$ vraie. Montrons $P(n+1)$ : $1 + \cdots + (n+1) = \frac{(n+1)(n+2)}{2}$.
> $$1 + 2 + \cdots + n + (n+1) = \frac{n(n+1)}{2} + (n+1) \quad \text{(par hypothèse de récurrence)}$$
> $$= (n+1)\left(\frac{n}{2} + 1\right) = \frac{(n+1)(n+2)}{2}.$$
> Donc $P(n+1)$ est vraie.
>
> **Conclusion.** $P(1)$ est vraie et $P(n) \Rightarrow P(n+1)$ pour tout $n \geq 1$ : par récurrence, $P(n)$ est vraie pour tout $n \geq 1$.

> [!warning]- À surveiller
> - Annoncer en mots ce qu'on veut montrer au rang $n+1$.
> - Écrire « par hypothèse de récurrence » exactement à la ligne où on l'utilise.
> - Factoriser par $(n+1)$ plutôt que tout développer.
> - **Ne pas oublier la conclusion de récurrence.**

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 17 ★★

*Exo7, chapitre 1, mini-exercices du § 2, n° 7 (récurrence).*

Fixons un réel $x \geq 0$. Montrer que pour tout entier $n \geq 1$ : $(1 + x)^n \geq 1 + nx$.

> [!success]- Corrigé
> Soit $x \geq 0$ fixé. Pour $n \geq 1$, notons $P(n)$ l'assertion « $(1+x)^n \geq 1 + nx$ ».
>
> **Initialisation.** Pour $n = 1$ : $(1+x)^1 = 1 + x = 1 + 1 \cdot x$, donc $P(1)$ est vraie (avec égalité).
>
> **Hérédité.** Soit $n \geq 1$. Supposons $P(n)$ vraie : $(1+x)^n \geq 1 + nx$. Montrons $(1+x)^{n+1} \geq 1 + (n+1)x$.
> Comme $1 + x > 0$, on peut multiplier l'hypothèse de récurrence par $1 + x$ sans changer le sens :
> $$(1+x)^{n+1} = (1+x)^n (1+x) \geq (1 + nx)(1 + x) = 1 + (n+1)x + nx^2.$$
> Or $nx^2 \geq 0$, donc $1 + (n+1)x + nx^2 \geq 1 + (n+1)x$. Ainsi $(1+x)^{n+1} \geq 1 + (n+1)x$ : $P(n+1)$ est vraie.
>
> **Conclusion.** Par récurrence, pour tout $n \geq 1$, $(1+x)^n \geq 1 + nx$.

> [!warning]- À surveiller
> - Justifier le signe de $1 + x$ avant de multiplier l'inégalité.
> - Justifier $nx^2 \geq 0$.
> - Écrire la conclusion de récurrence.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★

*Exercice complémentaire.*

Montrer que pour tout réel $x$ :

$$x \in \left]-\infty, -4\right[ \implies x^2 + 3x - 4 > 0.$$

Rédiger avec le modèle « Soit $x$… Supposons… donc… ».

> [!success]- Corrigé
> Soit $x$ un réel. Supposons $x < -4$.
>
> On factorise : $x^2 + 3x - 4 = (x - 1)(x + 4)$ (en développant, $(x-1)(x+4) = x^2 + 4x - x - 4 = x^2 + 3x - 4$).
>
> Comme $x < -4$, on a $x + 4 < 0$. De plus $x < -4 < 1$, donc $x - 1 < 0$.
>
> Le produit de deux réels strictement négatifs est strictement positif, donc $(x - 1)(x + 4) > 0$, c'est-à-dire $x^2 + 3x - 4 > 0$.
>
> Ainsi, pour tout réel $x$, si $x < -4$ alors $x^2 + 3x - 4 > 0$.

> [!warning]- À surveiller
> - Commencer par « Soit $x$ un réel. Supposons… » et finir par la phrase de conclusion avec « pour tout réel $x$ ».
> - Justifier chaque signe (pourquoi $x - 1 < 0$ ?) et vérifier la factorisation.
> - Inégalités strictes : garder « strictement » d'un bout à l'autre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★

*Exercice complémentaire.*

Montrer par récurrence que pour tout $n \in \mathbb{N}$ : $3^n > n$.

Écrire les trois étapes (initialisation, hérédité, conclusion).

> [!success]- Corrigé
> Pour $n \in \mathbb{N}$, notons $P(n)$ l'assertion « $3^n > n$ ».
>
> **Initialisation.** Pour $n = 0$ : $3^0 = 1 > 0$, donc $P(0)$ est vraie.
>
> **Hérédité.** Soit $n \in \mathbb{N}$. Supposons $P(n)$ vraie, c'est-à-dire $3^n > n$. Montrons $P(n+1)$ : $3^{n+1} > n + 1$.
> On écrit $3^{n+1} = 3 \cdot 3^n = 3^n + 2 \cdot 3^n$.
> Par hypothèse de récurrence, $3^n > n$. De plus $3^n \geq 1$ (car $n \geq 0$), donc $2 \cdot 3^n \geq 2 > 1$.
> En additionnant membre à membre (une inégalité stricte et une large donnent une stricte) : $3^{n+1} = 3^n + 2 \cdot 3^n > n + 1$.
> Donc $P(n+1)$ est vraie.
>
> **Conclusion.** $P(0)$ est vraie et, pour tout $n \in \mathbb{N}$, $P(n) \Rightarrow P(n+1)$. Par le principe de récurrence, $3^n > n$ pour tout $n \in \mathbb{N}$.

> [!warning]- À surveiller
> - Annoncer en mots ce qu'on veut montrer au rang $n+1$ (pas de ligne « $n + 1 = n + 1$ »).
> - Placer « par hypothèse de récurrence » exactement à l'endroit où on l'utilise, pas à côté d'une égalité de calcul.
> - Justifier $3^n \geq 1$.
> - Revenir à $3^{n+1}$ à la fin de l'hérédité.
> - **Ne pas oublier la conclusion de récurrence.**

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiche Exo7 « Logique, ensembles, raisonnements »

*Énoncés de la fiche officielle [[30 - Cours gratuits/21 - Exo7 - Logique, ensembles, raisonnements (exercices).pdf|21 · Exo7]] (exercices 1 à 8 et 13 à 17 ; les exercices 9 à 12 sur les ensembles sont dans le TD 2). Corrigés rédigés pour toi.*

### Exercice 20 ★
*Exo7, fiche « Logique », exercice 1.*

Compléter les pointillés par le connecteur logique qui s'impose : $\Leftrightarrow$, $\Leftarrow$, $\Rightarrow$.
1. $x \in \mathbb{R}$ : $x^2 = 4 \;\ldots\; x = 2$ ;
2. $z \in \mathbb{C}$ : $\bar z = z \;\ldots\; z \in \mathbb{R}$ ⚠️ *(nombres complexes)* ;
3. $x \in \mathbb{R}$ : $x = \pi \;\ldots\; e^{2ix} = 1$ ⚠️ *(nombres complexes)*.

> [!tip]- Indication
> Pour chaque sens, demande-toi : « si la partie gauche est vraie, la droite l'est-elle forcément ? », puis l'inverse. Un seul contre-exemple suffit pour exclure un sens.

> [!success]- Corrigé
> 1. $x^2 = 4 \Leftarrow x = 2$. Si $x = 2$, alors $x^2 = 4$ ; mais $x^2 = 4$ n'implique pas $x = 2$ (contre-exemple $x = -2$).
> 2. $\bar z = z \Leftrightarrow z \in \mathbb{R}$ : si $z = a + ib$, $\bar z = a - ib$, et $\bar z = z \iff b = 0$.
> 3. $x = \pi \Rightarrow e^{2ix} = 1$ : $e^{2i\pi} = 1$. La réciproque est fausse : $x = 0$ donne aussi $e^{0} = 1$.

> [!warning]- À surveiller
> - « $\Rightarrow$ » va de l'hypothèse vers la conclusion : on écrit $x = 2 \Rightarrow x^2 = 4$, donc $x^2 = 4 \Leftarrow x = 2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★★
*Exo7, fiche « Logique », exercice 2.*

Soient les quatre assertions suivantes :
- (a) $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad x + y > 0$ ;
- (b) $\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad x + y > 0$ ;
- (c) $\forall x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad x + y > 0$ ;
- (d) $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad y^2 > x$.

1. Les assertions (a), (b), (c), (d) sont-elles vraies ou fausses ?
2. Donner leur négation.

> [!tip]- Indication
> La négation d'une inégalité stricte est une inégalité large : $\operatorname{non}(x + y > 0)$ est $x + y \leqslant 0$. Pour (a) et (b), l'ordre des quantificateurs change tout : dans (b), $y$ peut dépendre de $x$ ; dans (a), $x$ doit marcher pour tous les $y$ à la fois.

> [!success]- Corrigé
> - **(a) est fausse.** Sa négation $\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad x + y \leqslant 0$ est vraie : pour $x$ donné, $y = -(x + 1)$ donne $x + y = -1 \leqslant 0$.
> - **(b) est vraie** : pour $x$ donné, $y = -x + 1$ donne $x + y = 1 > 0$. Négation : $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}\quad x + y \leqslant 0$.
> - **(c) est fausse** : $x = -1$, $y = 0$ donne $x + y = -1$. Négation : $\exists x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad x + y \leqslant 0$.
> - **(d) est vraie** : $x = -1$ convient, car $y^2 \geqslant 0 > -1$ pour tout $y$. Négation : $\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}\quad y^2 \leqslant x$.

> [!warning]- À surveiller
> - (a) et (b) ne diffèrent que par l'ordre $\exists\forall$ / $\forall\exists$, et pourtant l'une est fausse et l'autre vraie.
> - Pour montrer un « il existe », il suffit d'exhiber **un** exemple ; pour un « pour tout », il faut un raisonnement avec un $x$ quelconque.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★★
*Exo7, fiche « Logique », exercice 3.*

Dans $\mathbb{R}^2$, on définit les ensembles $F_1 = \{(x, y) \in \mathbb{R}^2,\ y \leqslant 0\}$ et $F_2 = \{(x, y) \in \mathbb{R}^2,\ xy \geqslant 1,\ x \geqslant 0\}$. On note $M_1M_2$ la distance usuelle entre deux points $M_1$ et $M_2$ de $\mathbb{R}^2$. Évaluer les propositions suivantes :
1. $\forall \varepsilon \in \,]0, +\infty[\ \ \exists M_1 \in F_1\ \ \exists M_2 \in F_2\quad M_1M_2 < \varepsilon$ ;
2. $\exists M_1 \in F_1\ \ \exists M_2 \in F_2\ \ \forall \varepsilon \in \,]0, +\infty[\quad M_1M_2 < \varepsilon$ ;
3. $\exists \varepsilon \in \,]0, +\infty[\ \ \forall M_1 \in F_1\ \ \forall M_2 \in F_2\quad M_1M_2 < \varepsilon$ ;
4. $\forall M_1 \in F_1\ \ \forall M_2 \in F_2\ \ \exists \varepsilon \in \,]0, +\infty[\quad M_1M_2 < \varepsilon$.

Quand elles sont fausses, donner leur négation.

> [!tip]- Indication
> Fais un dessin : $F_1$ est le demi-plan sous l'axe des abscisses, $F_2$ la région au-dessus de l'hyperbole $y = \frac1x$ pour $x > 0$. Demande-toi si la difficulté vient de $\varepsilon$ « petit » (proche de 0) ou de $\varepsilon$ « grand ».

> [!success]- Corrigé
> 1. **Vraie.** Soit $\varepsilon > 0$. On prend $M_1 = \left(\frac2\varepsilon, 0\right) \in F_1$ et $M_2 = \left(\frac2\varepsilon, \frac\varepsilon2\right) \in F_2$ (car $\frac2\varepsilon \cdot \frac\varepsilon2 = 1$). Alors $M_1M_2 = \frac\varepsilon2 < \varepsilon$. L'hyperbole se rapproche de l'axe des abscisses sans le toucher.
> 2. **Fausse.** Si deux points fixés vérifiaient $M_1M_2 < \varepsilon$ pour tout $\varepsilon > 0$, leur distance serait nulle, donc $M_1 = M_2$ ; or $F_1$ et $F_2$ sont disjoints ($y \leqslant 0$ d'un côté, $y \geqslant \frac1x > 0$ de l'autre). Négation : $\forall M_1 \in F_1\ \forall M_2 \in F_2\ \exists \varepsilon > 0\quad M_1M_2 \geqslant \varepsilon$.
> 3. **Fausse.** Supposons-la vraie avec un certain $\varepsilon$ ; $M_1 = (\varepsilon + 2, 0)$ et $M_2 = (1, 1)$ vérifient $M_1M_2 > \varepsilon + 1 > \varepsilon$ : absurde. Négation : $\forall \varepsilon > 0\ \exists M_1 \in F_1\ \exists M_2 \in F_2\quad M_1M_2 \geqslant \varepsilon$ (on trouve des points aussi éloignés qu'on veut).
> 4. **Vraie** : pour $M_1, M_2$ donnés, $\varepsilon = M_1M_2 + 1$ convient. Elle dit seulement qu'une distance est un nombre fini.

> [!warning]- À surveiller
> - Les quatre propositions ont les mêmes ingrédients ; seul l'ordre des quantificateurs change. C'est tout l'enjeu de l'exercice.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★
*Exo7, fiche « Logique », exercice 4.*

Nier la proposition : « tous les habitants de la rue du Havre qui ont les yeux bleus gagneront au loto et prendront leur retraite avant 50 ans ».

> [!success]- Corrigé
> La phrase a la forme « pour tout habitant $h$ : ($h$ a les yeux bleus) $\Rightarrow$ ($h$ gagne **et** part avant 50 ans) ». Sa négation : « il existe un habitant de la rue du Havre qui a les yeux bleus **et** qui ne gagnera pas au loto **ou** prendra sa retraite à 50 ans ou plus ».

> [!warning]- À surveiller
> - $\operatorname{non}(P \Rightarrow Q) \equiv P \text{ et } \operatorname{non} Q$ : on garde « yeux bleus ».
> - $\operatorname{non}(A \text{ et } B) \equiv \operatorname{non} A \text{ ou } \operatorname{non} B$.
> - Le contraire de « avant 50 ans » est « à 50 ans ou après ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★★
*Exo7, fiche « Logique », exercice 5.*

Nier les assertions suivantes :
1. tout triangle rectangle possède un angle droit ;
2. dans toutes les écuries, tous les chevaux sont noirs ;
3. pour tout entier $x$, il existe un entier $y$ tel que, pour tout entier $z$, la relation $z < x$ implique la relation $z < x + 1$ ;
4. $\forall \varepsilon > 0\ \exists \alpha > 0\quad \left(|x - 7/5| < \alpha \Rightarrow |5x - 7| < \varepsilon\right)$.

> [!success]- Corrigé
> 1. « Il existe un triangle rectangle qui n'a pas d'angle droit » (phrase fausse, évidemment).
> 2. « Il existe une écurie dans laquelle il y a au moins un cheval qui n'est pas noir ».
> 3. L'assertion s'écrit $\forall x \in \mathbb{Z}\ \exists y \in \mathbb{Z}\ \forall z \in \mathbb{Z}\quad (z < x \Rightarrow z < x + 1)$. Négation : $\exists x \in \mathbb{Z}\ \forall y \in \mathbb{Z}\ \exists z \in \mathbb{Z}\quad (z < x \text{ et } z \geqslant x + 1)$.
> 4. $\exists \varepsilon > 0\ \forall \alpha > 0\quad \left(|x - 7/5| < \alpha \text{ et } |5x - 7| \geqslant \varepsilon\right)$.

> [!warning]- À surveiller
> - On échange **tous** les quantificateurs, dans l'ordre, puis on nie la fin.
> - La négation d'une implication n'est pas une implication : c'est un « et ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Logique », exercice 6.*

Soient $f, g$ deux fonctions de $\mathbb{R}$ dans $\mathbb{R}$. Traduire en termes de quantificateurs les expressions suivantes :
1. $f$ est majorée ;
2. $f$ est bornée ;
3. $f$ est paire ;
4. $f$ est impaire ;
5. $f$ ne s'annule jamais ;
6. $f$ est périodique ;
7. $f$ est croissante ;
8. $f$ est strictement décroissante ;
9. $f$ n'est pas la fonction nulle ;
10. $f$ n'a jamais les mêmes valeurs en deux points distincts ;
11. $f$ atteint toutes les valeurs de $\mathbb{N}$ ;
12. $f$ est inférieure à $g$ ;
13. $f$ n'est pas inférieure à $g$.

> [!success]- Corrigé
> 1. $\exists M \in \mathbb{R}\ \forall x \in \mathbb{R}\quad f(x) \leqslant M$ ;
> 2. $\exists m \in \mathbb{R}\ \exists M \in \mathbb{R}\ \forall x \in \mathbb{R}\quad m \leqslant f(x) \leqslant M$ ;
> 3. $\forall x \in \mathbb{R}\quad f(-x) = f(x)$ ;
> 4. $\forall x \in \mathbb{R}\quad f(-x) = -f(x)$ ;
> 5. $\forall x \in \mathbb{R}\quad f(x) \neq 0$ ;
> 6. $\exists a \in \mathbb{R}^*\ \forall x \in \mathbb{R}\quad f(x + a) = f(x)$ ;
> 7. $\forall (x, y) \in \mathbb{R}^2\quad (x \leqslant y \Rightarrow f(x) \leqslant f(y))$ ;
> 8. $\forall (x, y) \in \mathbb{R}^2\quad (x < y \Rightarrow f(x) > f(y))$ ;
> 9. $\exists x \in \mathbb{R}\quad f(x) \neq 0$ ;
> 10. $\forall (x, y) \in \mathbb{R}^2\quad (x \neq y \Rightarrow f(x) \neq f(y))$ (c'est l'injectivité) ;
> 11. $\forall n \in \mathbb{N}\ \exists x \in \mathbb{R}\quad f(x) = n$ ;
> 12. $\forall x \in \mathbb{R}\quad f(x) \leqslant g(x)$ ;
> 13. $\exists x \in \mathbb{R}\quad f(x) > g(x)$.

> [!warning]- À surveiller
> - Majorée : le **même** $M$ pour tous les $x$, donc $\exists M$ **avant** $\forall x$. Avec $\forall x\ \exists M$, la phrase serait toujours vraie ($M = f(x)$).
> - Périodique : la période $a$ doit être non nulle ($a = 0$ marcherait pour toute fonction).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★
*Exo7, fiche « Logique », exercice 7.*

Soit $f$ une application de $\mathbb{R}$ dans $\mathbb{R}$. Nier, de la manière la plus précise possible, les énoncés qui suivent :
1. Pour tout $x \in \mathbb{R}$, $f(x) \leqslant 1$.
2. L'application $f$ est croissante.
3. L'application $f$ est croissante et positive.
4. Il existe $x \in \mathbb{R}^+$ tel que $f(x) \leqslant 0$.
5. Il existe $x \in \mathbb{R}$ tel que quel que soit $y \in \mathbb{R}$, si $x < y$ alors $f(x) > f(y)$.

On ne demande pas de démontrer quoi que ce soit, juste d'écrire le contraire d'un énoncé.

> [!success]- Corrigé
> 1. Il existe $x \in \mathbb{R}$ tel que $f(x) > 1$.
> 2. « $f$ croissante » s'écrit $\forall (x_1, x_2) \in \mathbb{R}^2\ (x_1 \leqslant x_2 \Rightarrow f(x_1) \leqslant f(x_2))$. Négation : il existe $x_1, x_2 \in \mathbb{R}$ tels que $x_1 \leqslant x_2$ **et** $f(x_1) > f(x_2)$.
> 3. « $f$ n'est pas croissante **ou** n'est pas positive » : il existe $x_1, x_2 \in \mathbb{R}$ tels que $x_1 \leqslant x_2$ et $f(x_1) > f(x_2)$, **ou** il existe $x \in \mathbb{R}$ tel que $f(x) < 0$.
> 4. Pour tout $x \in \mathbb{R}^+$, $f(x) > 0$.
> 5. Pour tout $x \in \mathbb{R}$, il existe $y \in \mathbb{R}$ tel que $x < y$ et $f(x) \leqslant f(y)$.
>
> *(La correction officielle d'Exo7 écrit au 3 « $x_1 < x_2$ et $f(x_1) \geqslant f(x_2)$ », ce qui est une négation de « strictement croissante » : c'est une coquille.)*

> [!warning]- À surveiller
> - « Non croissante » ne veut **pas** dire « décroissante » : une fonction peut n'être ni l'une ni l'autre (par exemple $x \mapsto x^2$).
> - Le contraire de « positive » ($f \geqslant 0$) est « il existe un point où $f < 0$ ».

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★★
*Exo7, fiche « Logique », exercice 8.*

Montrer que
$$\forall \varepsilon > 0\quad \exists N \in \mathbb{N} \text{ tel que } \left(n \geqslant N \Rightarrow 2 - \varepsilon < \frac{2n + 1}{n + 2} < 2 + \varepsilon\right).$$

> [!tip]- Indication
> On a toujours $\frac{2n+1}{n+2} \leqslant 2$, donc l'inégalité de droite est gratuite. Pour celle de gauche, cherche une condition sur $n$ (en fonction de $\varepsilon$) qui la rend vraie.

> [!success]- Corrigé
> Soit $\varepsilon > 0$.
> - **Inégalité de droite** : pour tout $n \in \mathbb{N}$, $2n + 1 < 2(n + 2)$, donc $\frac{2n+1}{n+2} < 2 < 2 + \varepsilon$.
> - **Inégalité de gauche** : comme $n + 2 > 0$,
> $$2 - \varepsilon < \frac{2n+1}{n+2} \iff (2 - \varepsilon)(n + 2) < 2n + 1 \iff 3 < \varepsilon(n + 2) \iff n > \frac3\varepsilon - 2.$$
> - On choisit un entier $N > \frac3\varepsilon - 2$. Pour tout $n \geqslant N$, $n > \frac3\varepsilon - 2$, donc les deux inégalités sont vraies.
>
> Conclusion : pour tout $\varepsilon > 0$, on a trouvé un $N$ qui convient. On vient de prouver que $\frac{2n+1}{n+2} \to 2$ (c'est la définition d'une limite).

> [!warning]- À surveiller
> - Structure « $\forall \varepsilon\ \exists N$ » : on commence par « Soit $\varepsilon > 0$ », puis on **construit** $N$ en fonction de $\varepsilon$.
> - Multiplier une inégalité par $n + 2$ demande de savoir que $n + 2 > 0$ : le dire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 28 ★★
*Exo7, fiche « Logique », exercice 13.*

Soit $(f_n)_{n \in \mathbb{N}}$ une suite d'applications de l'ensemble $\mathbb{N}$ dans lui-même. On définit une application $f$ de $\mathbb{N}$ dans $\mathbb{N}$ en posant $f(n) = f_n(n) + 1$. Démontrer qu'il n'existe aucun $p \in \mathbb{N}$ tel que $f = f_p$.

> [!tip]- Indication
> Par l'absurde : suppose qu'un tel $p$ existe, puis évalue $f$ et $f_p$ en une valeur bien choisie.

> [!success]- Corrigé
> Par l'absurde, supposons qu'il existe $p \in \mathbb{N}$ tel que $f = f_p$. Deux applications égales prennent les mêmes valeurs : pour tout $n \in \mathbb{N}$, $f(n) = f_p(n)$. En particulier, pour $n = p$ : $f(p) = f_p(p)$. Mais par définition de $f$, $f(p) = f_p(p) + 1$. On obtient $f_p(p) = f_p(p) + 1$, soit $0 = 1$ : contradiction. Donc pour tout $p \in \mathbb{N}$, $f \neq f_p$.

> [!warning]- À surveiller
> - C'est l'**argument diagonal** de Cantor : $f$ diffère de chaque $f_n$ au moins en $n$.
> - Écrire clairement l'hypothèse absurde, puis la contradiction, puis la conclusion.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 29 ★★
*Exo7, fiche « Logique », exercice 14.*

1. Soient $p_1, p_2, \ldots, p_r$ des nombres premiers. Montrer que l'entier $N = p_1p_2\cdots p_r + 1$ n'est divisible par aucun des entiers $p_i$.
2. Utiliser la question précédente pour montrer par l'absurde qu'il existe une infinité de nombres premiers.

> [!tip]- Indication
> Pour la question 1, raisonne par contraposée ou par l'absurde : si $p_i$ divisait $N$, il diviserait aussi $N - p_1\cdots p_r$. On admet que tout entier $\geqslant 2$ a au moins un diviseur premier (thème Arithmétique).

> [!success]- Corrigé
> 1. Par l'absurde, supposons qu'un $p_i$ divise $N$ : $N = kp_i$ avec $k \in \mathbb{Z}$. Comme $p_i$ divise aussi le produit $p_1\cdots p_r$, il divise la différence $N - p_1\cdots p_r = 1$. Donc $p_i = 1$, ce qui contredit « $p_i$ premier » (un nombre premier est $\geqslant 2$). Donc aucun $p_i$ ne divise $N$.
> 2. Par l'absurde, supposons qu'il n'existe qu'un nombre fini de nombres premiers, $p_1, \ldots, p_r$ (tous). Posons $N = p_1\cdots p_r + 1 \geqslant 3$. $N$ a au moins un diviseur premier $q$, qui doit être l'un des $p_i$ (ce sont tous les premiers). Mais d'après la question 1, aucun $p_i$ ne divise $N$ : contradiction. Il existe donc une infinité de nombres premiers.

> [!warning]- À surveiller
> - On ne dit pas « $N$ est premier » : on dit « $N$ a un diviseur premier qui n'est aucun des $p_i$ ». C'est plus sûr et ça suffit.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 30 ★
*Exo7, fiche « Logique », exercice 15.*

Montrer :
1. $\displaystyle\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$ pour tout $n \in \mathbb{N}^*$ ;
2. $\displaystyle\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$ pour tout $n \in \mathbb{N}^*$.

> [!success]- Corrigé
> 1. Même preuve que dans la partie 1 (récurrence).
> 2. Notons $\mathcal{P}(n)$ : $\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$.
> - **Initialisation** : $\sum_{k=1}^{1} k^2 = 1$ et $\frac{1 \cdot 2 \cdot 3}{6} = 1$.
> - **Hérédité** : soit $n \in \mathbb{N}^*$ tel que $\mathcal{P}(n)$. Alors
> $$\sum_{k=1}^{n+1} k^2 = \frac{n(n+1)(2n+1)}{6} + (n+1)^2 = \frac{(n+1)\big(n(2n+1) + 6(n+1)\big)}{6},$$
> $$\text{soit} \quad \sum_{k=1}^{n+1} k^2 = \frac{(n+1)(2n^2 + 7n + 6)}{6} = \frac{(n+1)(n+2)(2n+3)}{6},$$
> qui est bien $\frac{(n+1)\big((n+1)+1\big)\big(2(n+1)+1\big)}{6}$ : $\mathcal{P}(n+1)$ est vraie.
> - **Conclusion** : par récurrence, $\mathcal{P}(n)$ est vraie pour tout $n \in \mathbb{N}^*$.

> [!warning]- À surveiller
> - Factoriser par $(n+1)$ **avant** de développer : le calcul est bien plus court.
> - Écrire ce qu'on veut obtenir ($\mathcal{P}(n+1)$) pour savoir où aller.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 31 ★★
*Exo7, fiche « Logique », exercice 16.*

Soit $X$ un ensemble. Pour $f \in \mathcal{F}(X, X)$, on définit $f^0 = \mathrm{id}$ et, par récurrence, pour $n \in \mathbb{N}$ : $f^{n+1} = f^n \circ f$.
1. Montrer que pour tout $n \in \mathbb{N}$, $f^{n+1} = f \circ f^n$.
2. Montrer que si $f$ est bijective, alors pour tout $n \in \mathbb{N}$, $(f^{-1})^n = (f^n)^{-1}$.

> [!tip]- Indication
> Deux récurrences. Utilise l'associativité de $\circ$ et, pour la 2, la formule $(g \circ h)^{-1} = h^{-1} \circ g^{-1}$.

> [!success]- Corrigé
> 1. Notons $\mathcal{A}_n$ : $f^{n+1} = f \circ f^n$. Pour $n = 0$ : $f^1 = f^0 \circ f = f$ et $f \circ f^0 = f$. Soit $n$ tel que $\mathcal{A}_n$ : 
> $$f^{n+2} = f^{n+1} \circ f = (f \circ f^n) \circ f = f \circ (f^n \circ f) = f \circ f^{n+1}$$
> (définition, hypothèse de récurrence, associativité, définition). Donc $\mathcal{A}_{n+1}$, et par récurrence $\mathcal{A}_n$ est vraie pour tout $n$.
> 2. Notons $\mathcal{B}_n$ : $(f^{-1})^n = (f^n)^{-1}$. Pour $n = 0$ : $\mathrm{id} = \mathrm{id}^{-1}$. Soit $n$ tel que $\mathcal{B}_n$ :
> $$(f^{-1})^{n+1} = (f^{-1})^n \circ f^{-1} = (f^n)^{-1} \circ f^{-1} = (f \circ f^n)^{-1} = (f^{n+1})^{-1},$$
> en utilisant $(g \circ h)^{-1} = h^{-1} \circ g^{-1}$ puis la question 1. Par récurrence, $\mathcal{B}_n$ est vraie pour tout $n$.

> [!warning]- À surveiller
> - Justifier chaque égalité de la chaîne (définition, hypothèse, associativité…).
> - L'inverse d'une composée **inverse l'ordre**, comme pour les matrices : $(AB)^{-1} = B^{-1}A^{-1}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 32 ★★★
*Exo7, fiche « Logique », exercice 17.*

Soit la suite $(x_n)_{n \in \mathbb{N}}$ définie par $x_0 = 4$ et $x_{n+1} = \dfrac{2x_n^2 - 3}{x_n + 2}$.
1. Montrer que pour tout $n \in \mathbb{N}$, $x_n > 3$.
2. Montrer que pour tout $n \in \mathbb{N}$, $x_{n+1} - 3 > \frac32(x_n - 3)$.
3. Montrer que pour tout $n \in \mathbb{N}$, $x_n \geqslant \left(\frac32\right)^n + 3$.
4. La suite $(x_n)_{n \in \mathbb{N}}$ est-elle convergente ?

> [!tip]- Indication
> 1. Récurrence : calculer $x_{n+1} - 3$ et le factoriser.
> 2. Calculer $x_{n+1} - 3 - \frac32(x_n - 3)$.
> 3. Récurrence, avec la question 2.

> [!success]- Corrigé
> 1. Récurrence. $x_0 = 4 > 3$. Si $x_n > 3$ :
> $$x_{n+1} - 3 = \frac{2x_n^2 - 3 - 3x_n - 6}{x_n + 2} = \frac{2x_n^2 - 3x_n - 9}{x_n + 2} = \frac{(2x_n + 3)(x_n - 3)}{x_n + 2} > 0,$$
> car les trois facteurs sont strictement positifs. Donc $x_{n+1} > 3$, et par récurrence $x_n > 3$ pour tout $n$.
> 2. Avec la factorisation précédente :
> $$x_{n+1} - 3 - \tfrac32(x_n - 3) = (x_n - 3)\left(\frac{2x_n + 3}{x_n + 2} - \frac32\right) = (x_n - 3)\,\frac{x_n}{2(x_n + 2)} > 0$$
> puisque $x_n > 3$.
> 3. Récurrence. $n = 0$ : $x_0 = 4 = \left(\frac32\right)^0 + 3$. Si $x_n - 3 \geqslant \left(\frac32\right)^n$, la question 2 donne $x_{n+1} - 3 > \frac32(x_n - 3) \geqslant \left(\frac32\right)^{n+1}$. D'où le résultat pour tout $n$.
> 4. $\left(\frac32\right)^n \to +\infty$ car $\frac32 > 1$, donc $x_n \to +\infty$ par comparaison : la suite **ne converge pas**.
>
> *(Exo7 écrit « $>$ » à la question 3 dans sa correction, mais c'est faux pour $n = 0$ : il y a égalité. Il faut bien « $\geqslant$ ».)*

> [!warning]- À surveiller
> - Toujours tester l'initialisation : elle peut faire tomber une inégalité stricte.
> - Factoriser $2x^2 - 3x - 9$ : $3$ est racine, donc $(x - 3)(2x + 3)$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annale 2014, partie B

*CAPES 2014 (session normale), épreuve 1, problème 1, **partie B : endomorphisme de l'anneau ℝ**. Sujet complet : [[20 - Annales PDF/2014 normale - Épreuve 1.pdf|2014 normale, épreuve 1]], page 1. Uniquement du raisonnement : c'est exactement le niveau d'une question de concours sur ce chapitre.*

Soit $\varphi$ une application de $\mathbb{R}$ dans $\mathbb{R}$ telle que pour tous nombres réels $x$ et $y$ :
$$\varphi(x + y) = \varphi(x) + \varphi(y), \qquad \varphi(xy) = \varphi(x)\varphi(y) \qquad\text{et}\qquad \varphi(1) = 1.$$

### Exercice 33 ★★★ (annale)
1. Montrer que $\varphi(0) = 0$ et que pour tous nombres réels $x$ et $y$, $\varphi(x - y) = \varphi(x) - \varphi(y)$.
2. Montrer que pour tout nombre réel $x$ et pour tout nombre réel non nul $y$, $\varphi\!\left(\dfrac{x}{y}\right) = \dfrac{\varphi(x)}{\varphi(y)}$.
3. Montrer que pour tout entier naturel $n$, $\varphi(n) = n$.
4. Montrer que pour tout nombre rationnel $r$, $\varphi(r) = r$.
5. Soient $a$ et $b$ deux nombres réels tels que $a \leqslant b$. Montrer que $\varphi(a) \leqslant \varphi(b)$. On pourra utiliser l'égalité $b - a = \left(\sqrt{b - a}\right)^2$.
6. Soit $x$ un nombre réel et soit $\varepsilon$ un nombre réel strictement positif.
   - (6.1) Montrer l'existence de deux nombres rationnels $x'$ et $x''$ tels que $x - \varepsilon \leqslant x' \leqslant x \leqslant x'' \leqslant x + \varepsilon$. ⚠️ *(densité de $\mathbb{Q}$ : thème 09, tu peux l'admettre)*
   - (6.2) En déduire que $x - \varepsilon \leqslant \varphi(x) \leqslant x + \varepsilon$.
   - (6.3) En déduire que $\varphi = \mathrm{Id}_{\mathbb{R}}$.

> [!tip]- Indications
> 1. Applique la première relation à $x = y = 0$, puis à $(x - y) + y$.
> 2. Commence par montrer que $\varphi(y) \neq 0$ en calculant $\varphi(y)\,\varphi\!\left(\frac1y\right)$.
> 3. Récurrence, en écrivant $n + 1$ comme une somme.
> 4. Traite d'abord les entiers négatifs avec la question 1, puis écris $r = \frac{p}{q}$.
> 5. Calcule $\varphi(b) - \varphi(a)$ et utilise la multiplicativité sur $\sqrt{b-a} \cdot \sqrt{b-a}$.
> 6.2. Applique la question 5 aux encadrements, puis la question 4. — 6.3. Un réel qui est à distance $\leqslant \varepsilon$ de $x$ pour **tout** $\varepsilon > 0$ est égal à $x$ (par l'absurde).

> [!success]- Corrigé
> 1. Avec $x = y = 0$ : $\varphi(0) = \varphi(0 + 0) = 2\varphi(0)$, donc $\varphi(0) = 0$. Pour $x, y$ réels : $\varphi(x) = \varphi\big((x - y) + y\big) = \varphi(x - y) + \varphi(y)$, d'où $\varphi(x - y) = \varphi(x) - \varphi(y)$.
> 2. Soit $y \neq 0$. On a $\varphi(y)\,\varphi\!\left(\frac1y\right) = \varphi\!\left(y \cdot \frac1y\right) = \varphi(1) = 1$, donc $\varphi(y) \neq 0$ (le quotient a un sens) et $\varphi\!\left(\frac1y\right) = \frac{1}{\varphi(y)}$. Alors $\varphi\!\left(\frac xy\right) = \varphi\!\left(x \cdot \frac1y\right) = \varphi(x) \cdot \frac{1}{\varphi(y)} = \frac{\varphi(x)}{\varphi(y)}$.
> 3. Récurrence : $\varphi(0) = 0$ (question 1). Si $\varphi(n) = n$, alors $\varphi(n + 1) = \varphi(n) + \varphi(1) = n + 1$. Donc $\varphi(n) = n$ pour tout $n \in \mathbb{N}$.
> 4. Pour $n \in \mathbb{N}$ : $\varphi(-n) = \varphi(0 - n) = \varphi(0) - \varphi(n) = -n$ (question 1). Donc $\varphi(p) = p$ pour tout $p \in \mathbb{Z}$. Un rationnel s'écrit $r = \frac pq$ avec $p \in \mathbb{Z}$, $q \in \mathbb{N}^*$ ; par la question 2, $\varphi(r) = \frac{\varphi(p)}{\varphi(q)} = \frac pq = r$.
> 5. Soit $a \leqslant b$ et $s = \sqrt{b - a}$ (défini car $b - a \geqslant 0$). Alors
> $$\varphi(b) - \varphi(a) = \varphi(b - a) = \varphi(s \cdot s) = \varphi(s)^2 \geqslant 0,$$
> donc $\varphi(a) \leqslant \varphi(b)$ : $\varphi$ est croissante.
> 6. 
>    1. *(Densité de $\mathbb{Q}$.)* Soit $k \in \mathbb{N}$ tel que $10^{-k} \leqslant \varepsilon$, et $m = \lfloor 10^k x \rfloor$ (partie entière). Alors $x' = \frac{m}{10^k}$ et $x'' = \frac{m+1}{10^k}$ sont rationnels et $x - 10^{-k} < x' \leqslant x < x'' \leqslant x + 10^{-k}$, d'où l'encadrement demandé.
>    2. Par la question 5 (croissance) appliquée à $x' \leqslant x \leqslant x''$ : $\varphi(x') \leqslant \varphi(x) \leqslant \varphi(x'')$, c'est-à-dire, par la question 4, $x' \leqslant \varphi(x) \leqslant x''$. Avec l'encadrement de 6.1 : $x - \varepsilon \leqslant \varphi(x) \leqslant x + \varepsilon$.
>    3. Soit $x \in \mathbb{R}$. D'après 6.2, $|\varphi(x) - x| \leqslant \varepsilon$ pour **tout** $\varepsilon > 0$. Par l'absurde, si $d = |\varphi(x) - x| > 0$, le choix $\varepsilon = \frac d2$ donnerait $d \leqslant \frac d2$, impossible. Donc $\varphi(x) = x$ pour tout réel $x$ : $\varphi = \mathrm{Id}_{\mathbb{R}}$.

> [!warning]- À surveiller (d'après ce que sanctionnent les correcteurs)
> - Question 2 : justifier que $\varphi(y) \neq 0$ **avant** de diviser.
> - Question 4 : ne pas oublier les entiers **négatifs** (la question 3 ne traite que $\mathbb{N}$).
> - Question 6.3 : « inférieur à $\varepsilon$ pour tout $\varepsilon$ » implique « nul » se **démontre** (absurde), ce n'est pas évident.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
