---
paquet: Raisonnements
chapitre: 1 · Logique et raisonnements
ordre: 2
---
## Raisonnement direct : comment rédiger la preuve de « $\forall x \in E,\ P(x) \Rightarrow Q(x)$ » ?
@ § 2.1 · Raisonnement 1 sur 6 : direct (Exemple 1)
« **Soit** $x \in E$. **Supposons** $P(x)$. … (étapes justifiées) … **Donc** $Q(x)$. »

Puis conclure : « Ainsi, pour tout $x \in E$, $P(x) \Rightarrow Q(x)$. »

## Raisonnement cas par cas : principe
@ § 2.2 · Raisonnement 2 sur 6 : cas par cas (Exemple 2)
Pour montrer $P(x)$ pour tout $x \in E$, on découpe $E$ en cas qui **couvrent tout** (par exemple $x \in A$ et $x \notin A$) et on prouve $P(x)$ dans chaque cas.

Exemple d'Exo7 : $|x - 1| \leqslant x^2 - x + 1$, en séparant $x \geqslant 1$ et $x < 1$.

## Raisonnement par contraposée : principe
@ § 2.3 · Raisonnement 3 sur 6 : contraposée
Pour montrer $P \Rightarrow Q$, on montre $(\text{non } Q) \Rightarrow (\text{non } P)$, qui lui est équivalente.

Exemple : « $n^2$ pair $\Rightarrow n$ pair » se prouve en montrant « $n$ impair $\Rightarrow n^2$ impair ».

## Pour montrer « $n^2$ pair $\Rightarrow n$ pair » par contraposée, on démontre…
@ § 2.3 · Contraposée (Exemple 3)
- [ ] « $n$ pair $\Rightarrow n^2$ pair »
- [x] « $n$ impair $\Rightarrow n^2$ impair »
- [ ] « $n^2$ impair $\Rightarrow n$ impair »
- [ ] « $n^2$ pair et $n$ impair »
La contraposée nie les deux côtés **et** les échange. « $n$ pair $\Rightarrow n^2$ pair » est la réciproque.

## Raisonnement par l'absurde : principe
@ § 2.4 · Raisonnement 4 sur 6 : absurde (Exemple 4)
Pour montrer $P \Rightarrow Q$, on suppose **à la fois** $P$ et $\text{non } Q$, et on aboutit à une **contradiction**. Donc $\text{non } Q$ est impossible quand $P$ est vraie.

## Quelle différence entre l'absurde et la contraposée ?
@ § 2.3 et 2.4 · Contraposée et absurde
**Contraposée** : on part de $\text{non } Q$ et on arrive précisément à $\text{non } P$.

**Absurde** : on suppose $P$ et $\text{non } Q$ ensemble, et on cherche **n'importe quelle** contradiction.

## Contre-exemple : à quoi sert-il ?
@ § 2.5 · Raisonnement 5 sur 6 : contre-exemple (Exemple 5)
À montrer qu'une assertion « $\forall x \in E,\ P(x)$ » est **fausse** : il suffit d'un seul $x$ tel que $P(x)$ soit fausse.

## Vrai ou faux : vérifier une assertion sur plusieurs exemples suffit à prouver « $\forall x,\ P(x)$ ».
@ § 2.5 · Contre-exemple
- [ ] Vrai
- [x] Faux
Des exemples ne prouvent jamais un « pour tout ». Un seul exemple suffit pour un « il existe », et un seul contre-exemple pour réfuter un « pour tout ».

## Récurrence : les trois étapes
@ § 2.6 · Raisonnement 6 sur 6 : récurrence · 3 étapes
1. **Initialisation** : $P(0)$ est vraie.
2. **Hérédité** : on fixe $n \geqslant 0$, on suppose $P(n)$ et on montre $P(n+1)$.
3. **Conclusion** : par le principe de récurrence, $P(n)$ est vraie pour tout $n \in \mathbb{N}$.

## Dans l'hérédité, suppose-t-on « $P(n)$ pour tout $n$ » ?
@ § 2.6 · Récurrence (Remarques)
Non. On **fixe un** $n$ et on suppose $P(n)$ pour ce $n$-là. Supposer « $\forall n,\ P(n)$ », c'est supposer ce qu'on veut démontrer.

## Si l'initialisation est faite au rang $n_0$, que conclut la récurrence ?
@ § 2.6 · Récurrence (Remarques)
$P(n)$ est vraie **pour tout** $n \geqslant n_0$.

## Hérédité de « $2^n > n$ » : comment passer au rang $n + 1$ ?
@ § 2.6 · Récurrence (Exemple 6)
On coupe $2^{n+1} = 2^n + 2^n$. L'hypothèse $2^n > n$ s'applique à un morceau, et l'autre vérifie $2^n \geqslant 1$ :
$$2^{n+1} = 2^n + 2^n > n + 1.$$
