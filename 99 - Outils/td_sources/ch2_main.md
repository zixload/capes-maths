## Partie 2 — Entraînement : fiches Exo7

*Énoncés des fiches officielles [[30 - Cours gratuits/21 - Exo7 - Logique, ensembles, raisonnements (exercices).pdf|21]] (exercices 9 à 12), [[30 - Cours gratuits/22 - Exo7 - Injection, surjection, bijection (exercices).pdf|22]], [[30 - Cours gratuits/23 - Exo7 - Dénombrement (exercices).pdf|23]] et [[30 - Cours gratuits/24 - Exo7 - Relations d'équivalence et d'ordre (exercices).pdf|24]]. Corrigés rédigés pour toi. Les exercices 5 et 6 de la fiche 22 (exponentielle complexe) sont gardés pour le thème Nombres complexes.*

**Ensembles**

### Exercice @N ★
*Exo7, fiche « Logique, ensembles, raisonnements », exercice 9.*

Soient $A, B$ deux parties d'un ensemble $E$. Montrer que $\complement(A \cup B) = \complement A \cap \complement B$ et $\complement(A \cap B) = \complement A \cup \complement B$.

> [!tip]- Indication
> Prends un élément $x \in E$ et raisonne par équivalences : $x \in \complement F \iff x \notin F$.

> [!success]- Corrigé
> Soit $x \in E$.
> $$x \in \complement(A \cup B) \iff x \notin A \cup B \iff (x \notin A \text{ et } x \notin B) \iff (x \in \complement A \text{ et } x \in \complement B) \iff x \in \complement A \cap \complement B.$$
> $$x \in \complement(A \cap B) \iff x \notin A \cap B \iff (x \notin A \text{ ou } x \notin B) \iff x \in \complement A \cup \complement B.$$
> Les deux ensembles ont les mêmes éléments : ils sont égaux. (Ce sont les lois de Morgan, traduction de $\operatorname{non}(P \text{ ou } Q) \equiv \operatorname{non} P \text{ et } \operatorname{non} Q$.)

> [!warning]- À surveiller
> - Une égalité d'ensembles se prouve par une chaîne d'**équivalences** sur un élément quelconque, ou par **double inclusion**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique, ensembles, raisonnements », exercice 10.*

Montrer par contraposition les assertions suivantes, $E$ étant un ensemble :
1. $\forall A, B \in \mathcal{P}(E)\quad (A \cap B = A \cup B) \Rightarrow A = B$ ;
2. $\forall A, B, C \in \mathcal{P}(E)\quad (A \cap B = A \cap C \text{ et } A \cup B = A \cup C) \Rightarrow B = C$.

> [!tip]- Indication
> Contraposée de la 1 : « si $A \neq B$, alors $A \cap B \neq A \cup B$ ». Dire $A \neq B$, c'est dire qu'il existe un élément dans l'un et pas dans l'autre.

> [!success]- Corrigé
> 1. Supposons $A \neq B$. Il existe un élément dans l'un des deux ensembles qui n'est pas dans l'autre ; quitte à échanger $A$ et $B$, soit $x \in A \setminus B$. Alors $x \in A \cup B$ mais $x \notin A \cap B$ (car $x \notin B$). Donc $A \cap B \neq A \cup B$. Par contraposition, l'assertion est démontrée.
> 2. Supposons $B \neq C$ ; quitte à échanger $B$ et $C$, soit $x \in B \setminus C$. Deux cas :
>    - si $x \in A$ : $x \in A \cap B$ mais $x \notin A \cap C$, donc $A \cap B \neq A \cap C$ ;
>    - si $x \notin A$ : $x \in A \cup B$ mais $x \notin A \cup C$ ($x$ n'est ni dans $A$ ni dans $C$), donc $A \cup B \neq A \cup C$.
>
>    Dans les deux cas, $\operatorname{non}(A \cap B = A \cap C \text{ et } A \cup B = A \cup C)$. Par contraposition, l'assertion est démontrée.

> [!warning]- À surveiller
> - La contraposée de « ($P$ et $Q$) $\Rightarrow R$ » est « $\operatorname{non} R \Rightarrow$ ($\operatorname{non} P$ ou $\operatorname{non} Q$) » : il suffit de faire tomber **une** des deux égalités.
> - « Quitte à échanger » : à écrire quand les rôles sont symétriques, pour ne traiter qu'un cas.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique, ensembles, raisonnements », exercice 11.*

Soient $E$ et $F$ deux ensembles, $f : E \to F$. Démontrer que :
1. $\forall A, B \in \mathcal{P}(E)\quad (A \subset B) \Rightarrow (f(A) \subset f(B))$ ;
2. $\forall A, B \in \mathcal{P}(E)\quad f(A \cap B) \subset f(A) \cap f(B)$ ;
3. $\forall A, B \in \mathcal{P}(E)\quad f(A \cup B) = f(A) \cup f(B)$ ;
4. $\forall A, B \in \mathcal{P}(F)\quad f^{-1}(A \cup B) = f^{-1}(A) \cup f^{-1}(B)$ ;
5. $\forall A \in \mathcal{P}(F)\quad f^{-1}(F \setminus A) = E \setminus f^{-1}(A)$.

> [!tip]- Indication
> Reviens aux définitions : $y \in f(A) \iff \exists x \in A,\ y = f(x)$, et $x \in f^{-1}(B) \iff f(x) \in B$.

> [!success]- Corrigé
> 1. Supposons $A \subset B$. Soit $y \in f(A)$ : il existe $x \in A$ tel que $y = f(x)$ ; comme $x \in B$, $y \in f(B)$. Donc $f(A) \subset f(B)$.
> 2. Soit $y \in f(A \cap B)$ : il existe $x \in A \cap B$ tel que $y = f(x)$. Comme $x \in A$, $y \in f(A)$ ; comme $x \in B$, $y \in f(B)$. Donc $y \in f(A) \cap f(B)$. *(L'inclusion réciproque est fausse : $f(x) = x^2$, $A = \{-1\}$, $B = \{1\}$.)*
> 3. $A \subset A \cup B$ et $B \subset A \cup B$ donnent, par le 1, $f(A) \cup f(B) \subset f(A \cup B)$. Réciproquement, soit $y \in f(A \cup B)$ : $y = f(x)$ avec $x \in A$ ou $x \in B$, donc $y \in f(A)$ ou $y \in f(B)$. D'où l'égalité.
> 4. $x \in f^{-1}(A \cup B) \iff f(x) \in A \cup B \iff (f(x) \in A \text{ ou } f(x) \in B) \iff x \in f^{-1}(A) \cup f^{-1}(B)$.
> 5. $x \in f^{-1}(F \setminus A) \iff f(x) \in F \setminus A \iff f(x) \notin A \iff x \notin f^{-1}(A) \iff x \in E \setminus f^{-1}(A)$.

> [!warning]- À surveiller
> - L'image réciproque se comporte bien avec **tout** (réunion, intersection, complémentaire) ; l'image directe seulement avec la réunion.
> - Ne pas écrire $f^{-1}$ comme si $f$ était bijective : $f^{-1}(B)$ a un sens pour toute application.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Logique, ensembles, raisonnements », exercice 12.*

Montrer que chacun des ensembles suivants est un intervalle, que l'on calculera :
$$I = \bigcap_{n=1}^{+\infty} \left[-\frac1n,\ 2 + \frac1n\right] \qquad\text{et}\qquad J = \bigcup_{n=2}^{+\infty} \left[1 + \frac1n,\ n\right].$$

> [!tip]- Indication
> Une intersection : les $x$ qui sont dans **tous** les intervalles. Une réunion : les $x$ qui sont dans **au moins un**. Dessine les premiers intervalles.

> [!success]- Corrigé
> - **$I = [0, 2]$.** Si $x \in [0, 2]$, alors $-\frac1n \leqslant 0 \leqslant x \leqslant 2 \leqslant 2 + \frac1n$ pour tout $n$, donc $x \in I$. Réciproquement, si $x < 0$, il existe $n$ tel que $\frac1n < -x$, donc $x < -\frac1n$ et $x \notin I$ ; de même si $x > 2$, un $n$ tel que $\frac1n < x - 2$ donne $x > 2 + \frac1n$. Donc $I \subset [0, 2]$.
> - **$J = \,]1, +\infty[$.** Chaque intervalle est inclus dans $]1, +\infty[$ (car $1 + \frac1n > 1$), donc $J \subset \,]1, +\infty[$. Réciproquement, soit $x > 1$ : on choisit $n \geqslant 2$ tel que $\frac1n \leqslant x - 1$ et $n \geqslant x$ ; alors $1 + \frac1n \leqslant x \leqslant n$, donc $x \in J$.

> [!warning]- À surveiller
> - Il faut les **deux** inclusions. Les bornes $0$ et $2$ sont atteintes dans $I$ ; la borne $1$ n'est **jamais** atteinte dans $J$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Injection, surjection, bijection**

### Exercice @N ★
*Exo7, fiche « Injection, surjection, bijection », exercice 1.*

Soient $f : \mathbb{R} \to \mathbb{R}$ et $g : \mathbb{R} \to \mathbb{R}$ telles que $f(x) = 3x + 1$ et $g(x) = x^2 - 1$. A-t-on $f \circ g = g \circ f$ ?

> [!success]- Corrigé
> **Non.** Deux applications sont égales si elles prennent la même valeur en **tout** point ; un seul point suffit pour les distinguer. En $x = 0$ : $f \circ g(0) = f(-1) = -2$ et $g \circ f(0) = g(1) = 0$. Donc $f \circ g \neq g \circ f$. (En général, $f \circ g(x) = 3x^2 - 2$ et $g \circ f(x) = 9x^2 + 6x$.)

> [!warning]- À surveiller
> - $f \circ g$ = « $g$ d'abord, puis $f$ » : $f \circ g(x) = f(g(x))$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Injection, surjection, bijection », exercice 2.*

Soit $f : [0, 1] \to [0, 1]$ définie par $f(x) = x$ si $x \in [0, 1] \cap \mathbb{Q}$, et $f(x) = 1 - x$ sinon. Démontrer que $f \circ f = \mathrm{id}$.

> [!tip]- Indication
> $f \circ f = \mathrm{id}$ signifie $f(f(x)) = x$ pour tout $x \in [0, 1]$. Disjonction de cas : $x$ rationnel ou non.

> [!success]- Corrigé
> Soit $x \in [0, 1]$.
> - Si $x \in \mathbb{Q}$ : $f(x) = x$, donc $f(f(x)) = f(x) = x$.
> - Si $x \notin \mathbb{Q}$ : $f(x) = 1 - x$, et $1 - x \notin \mathbb{Q}$ (sinon $x = 1 - (1 - x)$ serait rationnel, comme différence de deux rationnels). Donc $f(f(x)) = f(1 - x) = 1 - (1 - x) = x$.
>
> Dans tous les cas $f \circ f(x) = x$ : $f \circ f = \mathrm{id}$. En particulier $f$ est bijective et $f^{-1} = f$.

> [!warning]- À surveiller
> - Le point délicat est de **justifier** que $1 - x$ est irrationnel (par l'absurde).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★
*Exo7, fiche « Injection, surjection, bijection », exercice 3.*

Soit $f : [1, +\infty[\ \to [0, +\infty[$ telle que $f(x) = x^2 - 1$. $f$ est-elle bijective ?

> [!success]- Corrigé
> **Oui.**
> - **Injective** : soient $x, y \geqslant 1$ tels que $f(x) = f(y)$. Alors $x^2 = y^2$, donc $x = y$ ou $x = -y$ ; comme $x$ et $y$ sont positifs, $x = y$.
> - **Surjective** : soit $y \geqslant 0$. Le réel $x = \sqrt{y + 1}$ vérifie $x \geqslant 1$ et $f(x) = y$.
>
> $f$ est bijective, de réciproque $y \mapsto \sqrt{y + 1}$.

> [!warning]- À surveiller
> - Pour la surjectivité, vérifier que l'antécédent trouvé est bien dans l'**ensemble de départ** ($\sqrt{y+1} \geqslant 1$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Injection, surjection, bijection », exercice 4.*

Les applications suivantes sont-elles injectives, surjectives, bijectives ?
1. $f : \mathbb{N} \to \mathbb{N}$, $n \mapsto n + 1$ ;
2. $g : \mathbb{Z} \to \mathbb{Z}$, $n \mapsto n + 1$ ;
3. $h : \mathbb{R}^2 \to \mathbb{R}^2$, $(x, y) \mapsto (x + y,\ x - y)$ ;
4. $k : \mathbb{R} \setminus \{1\} \to \mathbb{R}$, $x \mapsto \dfrac{x + 1}{x - 1}$.

> [!success]- Corrigé
> 1. **Injective** ($n + 1 = n' + 1 \Rightarrow n = n'$), **pas surjective** ($0$ n'a pas d'antécédent dans $\mathbb{N}$), donc pas bijective.
> 2. **Bijective** : la réciproque est $m \mapsto m - 1$, qui reste dans $\mathbb{Z}$.
> 3. **Bijective.** On résout $h(x, y) = (X, Y)$ : $x + y = X$ et $x - y = Y$ donnent, par somme et différence, $x = \frac{X + Y}{2}$ et $y = \frac{X - Y}{2}$. Tout $(X, Y)$ a donc un unique antécédent ; $h^{-1}(X, Y) = \left(\frac{X+Y}{2}, \frac{X-Y}{2}\right)$.
> 4. **Injective, pas surjective.** On résout $k(x) = y$ avec $x \neq 1$ : $x + 1 = y(x - 1) \iff x(y - 1) = y + 1$. Si $y \neq 1$, l'unique solution est $x = \frac{y+1}{y-1}$ (elle vaut bien $\neq 1$). Si $y = 1$ : $0 = 2$, aucune solution. Donc chaque $y$ a au plus un antécédent (injective), et $1$ n'en a aucun (pas surjective).

> [!warning]- À surveiller
> - La même formule ($n \mapsto n + 1$) peut être bijective ou non selon les ensembles de départ et d'arrivée.
> - Résoudre $f(x) = y$ en fonction de $y$ donne d'un coup l'injectivité (au plus une solution) et la surjectivité (au moins une).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Injection, surjection, bijection », exercice 7.*

On considère quatre ensembles $A, B, C, D$ et des applications $f : A \to B$, $g : B \to C$, $h : C \to D$. Montrer que :
1. $g \circ f$ injective $\Rightarrow$ $f$ injective ;
2. $g \circ f$ surjective $\Rightarrow$ $g$ surjective ;
3. ($g \circ f$ et $h \circ g$ sont bijectives) $\iff$ ($f$, $g$ et $h$ sont bijectives).

> [!tip]- Indication
> Pour 1 : « Supposons $g \circ f$ injective. Soient $a, a' \in A$ tels que $f(a) = f(a')$… donc $a = a'$ ». Pour 3, sens direct : montre d'abord que $g$ est bijective avec 1 et 2.

> [!success]- Corrigé
> 1. Supposons $g \circ f$ injective. Soient $a, a' \in A$ tels que $f(a) = f(a')$. Alors $g(f(a)) = g(f(a'))$, et l'injectivité de $g \circ f$ donne $a = a'$. Donc $f$ est injective.
> 2. Supposons $g \circ f$ surjective. Soit $c \in C$ : il existe $a \in A$ tel que $g(f(a)) = c$ ; alors $b = f(a)$ vérifie $g(b) = c$. Donc $g$ est surjective.
> 3. ($\Leftarrow$) Une composée de bijections est une bijection.
> ($\Rightarrow$) $g \circ f$ est surjective, donc $g$ est surjective (question 2) ; $h \circ g$ est injective, donc $g$ est injective (question 1, appliquée à $h \circ g$). Ainsi $g$ est bijective. Alors $f = g^{-1} \circ (g \circ f)$ et $h = (h \circ g) \circ g^{-1}$ sont des composées de bijections, donc bijectives.

> [!warning]- À surveiller
> - Bien repérer **laquelle** des deux applications hérite de la propriété : injectivité → celle de **droite** ($f$), surjectivité → celle de **gauche** ($g$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Injection, surjection, bijection », exercice 8.*

Soit $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = \dfrac{2x}{1 + x^2}$.
1. $f$ est-elle injective ? surjective ?
2. Montrer que $f(\mathbb{R}) = [-1, 1]$.
3. Montrer que la restriction $g : [-1, 1] \to [-1, 1]$, $g(x) = f(x)$, est une bijection.
4. Retrouver ce résultat en étudiant les variations de $f$.

> [!tip]- Indication
> 1. Ni l'un ni l'autre : cherche deux réels de même image, et une valeur sans antécédent. 2. Pour $y$ fixé, résous $f(x) = y$ : c'est une équation du second degré en $x$. 3. Exhibe l'inverse.

> [!success]- Corrigé
> 1. **Pas injective** : $f(2) = \frac45 = f\!\left(\frac12\right)$. **Pas surjective** : $f(x) = 2 \iff x^2 - x + 1 = 0$, de discriminant $-3 < 0$, sans solution réelle.
> 2. Pour $y \in \mathbb{R}$ : $f(x) = y \iff yx^2 - 2x + y = 0$. Si $y = 0$, $x = 0$ convient. Si $y \neq 0$, il y a une solution réelle si et seulement si $\Delta = 4 - 4y^2 \geqslant 0$, c'est-à-dire $y \in [-1, 1]$. Donc $f(\mathbb{R}) = [-1, 1]$.
> 3. Pour $y \in [-1, 1] \setminus \{0\}$, les solutions sont $x = \frac{1 \pm \sqrt{1 - y^2}}{y}$. Seule $x = \frac{1 - \sqrt{1-y^2}}{y} = \frac{y}{1 + \sqrt{1 - y^2}}$ est dans $[-1, 1]$ (l'autre a une valeur absolue $\geqslant 1$, et égale à $1$ seulement si $y = \pm1$, où les deux solutions coïncident). Pour $y = 0$, seule $x = 0$. Tout $y \in [-1, 1]$ a donc un unique antécédent dans $[-1, 1]$ : $g$ est bijective, de réciproque $y \mapsto \frac{y}{1 + \sqrt{1 - y^2}}$.
> 4. $f'(x) = \frac{2(1 - x^2)}{(1 + x^2)^2} > 0$ sur $]-1, 1[$ : $f$ est strictement croissante sur $[-1, 1]$, continue, avec $f(-1) = -1$ et $f(1) = 1$. Par le théorème des valeurs intermédiaires (strictement monotone), $g$ est une bijection de $[-1, 1]$ sur $[-1, 1]$.

> [!warning]- À surveiller
> - Une même formule peut être non bijective sur $\mathbb{R}$ et bijective après restriction du départ **et** de l'arrivée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Dénombrement**

### Exercice @N ★★
*Exo7, fiche « Dénombrement », exercice 1.*

Pour $A, B$ deux parties d'un ensemble fini $E$, on note $A \Delta B = (A \cup B) \setminus (A \cap B)$. Montrer que $\operatorname{Card}(A \Delta B) = \operatorname{Card} A + \operatorname{Card} B - 2\operatorname{Card}(A \cap B)$.

> [!tip]- Indication
> Fais un dessin. Commence par (re)démontrer $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B - \operatorname{Card}(A \cap B)$.

> [!success]- Corrigé
> On découpe $A \cup B$ en trois parties deux à deux disjointes : $A \setminus (A \cap B)$, $B \setminus (A \cap B)$ et $A \cap B$. Comme $\operatorname{Card}(S \setminus R) = \operatorname{Card} S - \operatorname{Card} R$ quand $R \subset S$ :
> $$\operatorname{Card}(A \cup B) = (\operatorname{Card} A - \operatorname{Card}(A \cap B)) + (\operatorname{Card} B - \operatorname{Card}(A \cap B)) + \operatorname{Card}(A \cap B),$$
> $$\text{soit} \quad \operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B - \operatorname{Card}(A \cap B).$$
> Puis, comme $A \cap B \subset A \cup B$ :
> $$\operatorname{Card}(A \Delta B) = \operatorname{Card}(A \cup B) - \operatorname{Card}(A \cap B) = \operatorname{Card} A + \operatorname{Card} B - 2\operatorname{Card}(A \cap B).$$

> [!warning]- À surveiller
> - On n'additionne les cardinaux que de parties **disjointes** : c'est pour ça qu'on découpe.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Dénombrement », exercice 2.*

En utilisant la fonction $x \mapsto (1 + x)^n$, calculer :
$$\sum_{k=0}^{n} \binom{n}{k}, \qquad \sum_{k=0}^{n} (-1)^k\binom{n}{k}, \qquad \sum_{k=1}^{n} k\binom{n}{k}, \qquad \sum_{k=0}^{n} \frac{1}{k + 1}\binom{n}{k}.$$
⚠️ *La troisième utilise une dérivée, la quatrième une primitive (niveau lycée).*

> [!tip]- Indication
> Écris $(1 + x)^n = \sum_{k=0}^{n} \binom{n}{k}x^k$ (binôme), puis évalue en $x = 1$, en $x = -1$ ; dérive avant d'évaluer pour la troisième ; intègre entre $0$ et $1$ pour la quatrième.

> [!success]- Corrigé
> Soit $f(x) = (1 + x)^n = \sum_{k=0}^{n} \binom{n}{k}x^k$ (on suppose $n \geqslant 1$).
> 1. $f(1)$ : $\sum_{k=0}^{n} \binom{n}{k} = 2^n$.
> 2. $f(-1)$ : $\sum_{k=0}^{n} (-1)^k\binom{n}{k} = 0$.
> 3. $f'(x) = n(1 + x)^{n-1} = \sum_{k=1}^{n} k\binom{n}{k}x^{k-1}$, puis en $x = 1$ : $\sum_{k=1}^{n} k\binom{n}{k} = n\,2^{n-1}$.
> 4. $\int_0^1 (1 + x)^n\,dx = \frac{2^{n+1} - 1}{n + 1}$ et $\int_0^1 \sum_k \binom{n}{k}x^k\,dx = \sum_{k=0}^{n} \frac{1}{k+1}\binom{n}{k}$. Donc $\sum_{k=0}^{n} \frac{1}{k+1}\binom{n}{k} = \frac{2^{n+1} - 1}{n + 1}$.

> [!warning]- À surveiller
> - La 2 demande $n \geqslant 1$ (pour $n = 0$, la somme vaut $1$).
> - Interprétation de la 1 : un ensemble à $n$ éléments a $2^n$ parties.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Dénombrement », exercice 3.*

En utilisant la formule du binôme, démontrer que :
1. $2^n + 1$ est divisible par $3$ si et seulement si $n$ est impair ;
2. $3^{2n+1} + 2^{4n+2}$ est divisible par $7$.

> [!tip]- Indication
> 1. Écris $2^n = (3 - 1)^n$ et isole le dernier terme du binôme. 2. Écris $3^{2n+1} = 3 \cdot 9^n$ et $2^{4n+2} = 4 \cdot 16^n$, puis $9 = 7 + 2$ et $16 = 14 + 2$.

> [!success]- Corrigé
> 1. $2^n = (3 - 1)^n = \sum_{k=0}^{n} \binom nk 3^k(-1)^{n-k}$. Tous les termes avec $k \geqslant 1$ sont multiples de $3$ ; il reste le terme $k = 0$, $(-1)^n$. Donc $2^n = 3p + (-1)^n$ avec $p \in \mathbb{Z}$.
>    - $n$ impair : $2^n + 1 = 3p$, divisible par $3$.
>    - $n$ pair : $2^n + 1 = 3p + 2$, pas divisible par $3$.
> 2. Par le binôme, $9^n = (7 + 2)^n = 7a + 2^n$ et $16^n = (14 + 2)^n = 14b + 2^n$ avec $a, b \in \mathbb{N}$ (tous les termes sauf le dernier contiennent un facteur $7$ ou $14$). Donc
> $$3^{2n+1} + 2^{4n+2} = 3(7a + 2^n) + 4(14b + 2^n) = 7(3a + 8b) + 7 \cdot 2^n = 7(3a + 8b + 2^n).$$

> [!warning]- À surveiller
> - Un « si et seulement si » demande les **deux** sens (ici : $n$ impair donne divisible, $n$ pair donne non divisible).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Dénombrement », exercice 4.*

On part du point de coordonnées $(0, 0)$ pour rejoindre le point de coordonnées $(p, q)$ ($p$ et $q$ entiers naturels donnés) en se déplaçant à chaque étape d'une unité vers la droite ou vers le haut. Combien y a-t-il de chemins possibles ?

> [!tip]- Indication
> Code un chemin par un mot : $D$ pour droite, $H$ pour haut. Combien de lettres ? Combien de $H$ ?

> [!success]- Corrigé
> Un chemin est un mot de $p + q$ lettres contenant exactement $p$ lettres $D$ et $q$ lettres $H$, et inversement chaque tel mot donne un chemin (bijection). Un tel mot est déterminé par les positions des $q$ lettres $H$ parmi les $p + q$ : il y a $\binom{p+q}{q}$ chemins (autant que $\binom{p+q}{p}$).

> [!warning]- À surveiller
> - Dénombrer = trouver une **bijection** avec un ensemble qu'on sait compter (ici, les parties à $q$ éléments).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Dénombrement », exercice 5.*

On considère les mains de 5 cartes que l'on peut extraire d'un jeu de 52 cartes (4 couleurs, 13 valeurs ; l'ordre des cartes ne compte pas).
1. Combien y a-t-il de mains différentes ?
2. Combien y a-t-il de mains comprenant exactement un as ?
3. Combien y a-t-il de mains comprenant au moins un valet ?
4. Combien y a-t-il de mains comprenant (à la fois) au moins un roi et au moins une dame ?

> [!tip]- Indication
> 3. Compte plutôt les mains **sans** valet (complémentaire). 4. Compte les mains sans roi **ou** sans dame, avec la formule $\operatorname{Card}(A \cup B) = \operatorname{Card} A + \operatorname{Card} B - \operatorname{Card}(A \cap B)$.

> [!success]- Corrigé
> 1. $\binom{52}{5} = 2\,598\,960$.
> 2. $4$ choix pour l'as, puis $4$ cartes parmi les $48$ qui ne sont pas des as : $4\binom{48}{4} = 778\,320$.
> 3. Mains sans valet : $\binom{48}{5}$. Donc $\binom{52}{5} - \binom{48}{5} = 886\,656$.
> 4. Mains sans roi : $\binom{48}{5}$ ; sans dame : $\binom{48}{5}$ ; ni roi ni dame : $\binom{44}{5}$. Mains sans roi ou sans dame : $2\binom{48}{5} - \binom{44}{5}$. Réponse : $\binom{52}{5} - 2\binom{48}{5} + \binom{44}{5} = 260\,360$.

> [!warning]- À surveiller
> - « Au moins un » : presque toujours plus simple par le **complémentaire**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Dénombrement », exercice 6.*

Combien y a-t-il de bijections $f$ de $\{1, \ldots, 12\}$ dans lui-même possédant :
1. la propriété : $n$ est pair $\Rightarrow$ $f(n)$ est pair ?
2. la propriété : $n$ est divisible par $3$ $\Rightarrow$ $f(n)$ est divisible par $3$ ?
3. ces deux propriétés à la fois ?
4. Reprendre les questions précédentes en remplaçant « bijection » par « application ».

> [!success]- Corrigé
> 1. Les $6$ pairs doivent aller sur des pairs ; $f$ étant injective, ils occupent les $6$ pairs (une bijection des pairs : $6!$), et les $6$ impairs vont alors sur les $6$ impairs ($6!$). Total : $(6!)^2$.
> 2. Les $4$ multiples de $3$ sur les multiples de $3$ ($4!$), les $8$ autres sur les $8$ autres ($8!$) : $4! \times 8!$.
> 3. On sépare en quatre groupes : $\{6, 12\}$ (multiples de $6$) doivent aller sur des multiples de $6$ : $2!$ ; $\{2, 4, 8, 10\}$ sur les pairs restants : $4!$ ; $\{3, 9\}$ sur les multiples de $3$ restants : $2!$ ; $\{1, 5, 7, 11\}$ sur le reste : $4!$. Total : $2! \times 2! \times 4! \times 4!$.
> 4. Pour des applications, chaque image se choisit indépendamment : (1) $6^6 \times 12^6$ ; (2) $4^4 \times 12^8$ ; (3) $2^2 \times 6^4 \times 4^2 \times 12^4$.

> [!warning]- À surveiller
> - Bijection : les choix **se consomment** (factorielles). Application : chaque image est libre (puissances).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Dénombrement », exercice 7.*

Soit $E$ un ensemble à $n$ éléments, et $A \subset E$ une partie à $p$ éléments. Quel est le nombre de parties de $E$ qui contiennent un et un seul élément de $A$ ?

> [!tip]- Indication
> Combien de choix pour l'élément de $A$ ? Combien de choix pour la partie de $E \setminus A$ qu'on lui ajoute ?

> [!success]- Corrigé
> Une telle partie s'écrit de façon unique $\{a\} \cup X$ avec $a \in A$ ($p$ choix) et $X \subset E \setminus A$ ($2^{n-p}$ choix, nombre de parties d'un ensemble à $n - p$ éléments). Réponse : $p \cdot 2^{n-p}$.

> [!warning]- À surveiller
> - Principe multiplicatif : vérifier que la décomposition est **unique** (sinon on compte en double).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Relations d'équivalence et d'ordre**

### Exercice @N ★
*Exo7, fiche « Relations d'équivalence et d'ordre », exercice 1.* ⚠️ *(module d'un nombre complexe)*

Dans $\mathbb{C}$, on définit la relation $\mathcal{R}$ par : $z \mathrel{\mathcal{R}} z' \iff |z| = |z'|$.
1. Montrer que $\mathcal{R}$ est une relation d'équivalence.
2. Déterminer la classe d'équivalence de chaque $z \in \mathbb{C}$.

> [!success]- Corrigé
> 1. Réflexive : $|z| = |z|$. Symétrique : $|z| = |z'| \Rightarrow |z'| = |z|$. Transitive : $|z| = |z'|$ et $|z'| = |z''|$ donnent $|z| = |z''|$. (On ne fait que traduire les propriétés de l'égalité.)
> 2. La classe de $z$ est l'ensemble des complexes de module $|z|$ : le **cercle** de centre $0$ et de rayon $|z|$ (réduit au point $0$ si $z = 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★
*Exo7, fiche « Relations d'équivalence et d'ordre », exercice 2.*

Montrer que la relation $\mathcal{R}$ définie sur $\mathbb{R}$ par $x \mathrel{\mathcal{R}} y \iff xe^y = ye^x$ est une relation d'équivalence. Préciser, pour $x$ fixé dans $\mathbb{R}$, le nombre d'éléments de la classe de $x$.

> [!tip]- Indication
> Divise par $e^xe^y$ : $x \mathrel{\mathcal{R}} y \iff f(x) = f(y)$ avec $f(t) = te^{-t}$. Puis étudie les variations de $f$.

> [!success]- Corrigé
> En divisant par $e^{x+y} > 0$ : $x \mathrel{\mathcal{R}} y \iff xe^{-x} = ye^{-y} \iff f(x) = f(y)$, avec $f(t) = te^{-t}$.
> - **Équivalence** : « avoir la même image par $f$ » est toujours réflexif, symétrique et transitif (propriétés de l'égalité).
> - **Classe de $x$** : $\{y \mid f(y) = f(x)\} = f^{-1}(\{f(x)\})$. Or $f'(t) = (1 - t)e^{-t}$ : $f$ croît strictement sur $]-\infty, 1]$ (de $-\infty$ à $\frac1e$) et décroît strictement sur $[1, +\infty[$ (de $\frac1e$ vers $0$, sans l'atteindre).
>   - si $x \leqslant 0$ : $f(x) \leqslant 0$, une seule valeur prend cette image, la classe a **1 élément** ;
>   - si $x = 1$ : $f(x) = \frac1e$, atteint seulement en $1$ : **1 élément** ;
>   - si $x > 0$ et $x \neq 1$ : $f(x) \in \,]0, \frac1e[$, atteint une fois sur $]0, 1[$ et une fois sur $]1, +\infty[$ : **2 éléments**.

> [!warning]- À surveiller
> - Une relation « $f(x) = f(y)$ » est toujours une relation d'équivalence ; ses classes sont les $f^{-1}(\{c\})$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★
*Exo7, fiche « Relations d'équivalence et d'ordre », exercice 3.*

Soit $(E, \leqslant)$ un ensemble ordonné. On définit sur $\mathcal{P}(E) \setminus \{\varnothing\}$ la relation $\prec$ par : $X \prec Y \iff \big(X = Y \text{ ou } \forall x \in X\ \forall y \in Y\quad x \leqslant y\big)$. Vérifier que c'est une relation d'ordre.

> [!success]- Corrigé
> - **Réflexive** : $X \prec X$ car $X = X$.
> - **Antisymétrique** : supposons $X \prec Y$ et $Y \prec X$, avec $X \neq Y$ (sinon c'est fini). Alors pour tous $x \in X$, $y \in Y$ : $x \leqslant y$ et $y \leqslant x$, donc $x = y$. Comme $X$ et $Y$ sont non vides, cela force $X = Y = \{a\}$ (un singleton) : contradiction avec $X \neq Y$. Donc $X = Y$.
> - **Transitive** : supposons $X \prec Y$ et $Y \prec Z$. Si $X = Y$ ou $Y = Z$, c'est immédiat. Sinon, soient $x \in X$, $z \in Z$ ; comme $Y \neq \varnothing$, prenons $y \in Y$ : $x \leqslant y$ et $y \leqslant z$, donc $x \leqslant z$. Ainsi $X \prec Z$.

> [!warning]- À surveiller
> - On a besoin que les parties soient **non vides** (pour prendre un $y \in Y$) : c'est pour ça qu'on a retiré $\varnothing$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : questions vrai/faux des annales 2023-2026

*Questions du **problème 1 (vrai-faux)** de l'épreuve 1 des sessions 2023 à 2026 qui portent sur ce chapitre. Consigne du concours : dire si l'assertion est vraie ou fausse et **justifier** ; une réponse non argumentée ne rapporte rien. Ces sujets servent aussi pour les examens blancs de février.*

### Exercice @N ★ (annale 2023)
*CAPES 2023, épreuve 1, problème 1, n° 22.*

Le nombre de parties d'un ensemble à $10$ éléments est égal à $100$.

> [!success]- Corrigé
> **Faux.** Un ensemble à $n$ éléments a $2^n$ parties (pour chaque élément : on le prend ou non). Ici $2^{10} = 1024 \neq 100$.

> [!warning]- À surveiller
> - Justifier la formule $2^n$ en une phrase (choix binaire pour chaque élément, ou somme des $\binom{n}{k}$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★ (annale 2023)
*CAPES 2023, épreuve 1, problème 1, n° 23.*

Étant donné un entier naturel $n$ supérieur ou égal à $3$, on trace dans un plan $n$ droites de sorte qu'il n'existe pas parmi elles deux droites parallèles ni trois droites concourantes. Le nombre de triangles ainsi obtenus est égal à $\dfrac{n(n-1)(n-2)}{6}$.

> [!tip]- Indication
> Un triangle formé par ces droites est déterminé par ses trois côtés. Combien de façons de choisir trois droites ?

> [!success]- Corrigé
> **Vrai.** Choisissons trois des droites. Deux à deux, elles se coupent (pas de parallèles), en trois points distincts (pas trois droites concourantes) : elles forment un triangle. Inversement, un triangle formé par ces droites est déterminé par les trois droites qui portent ses côtés. Les triangles sont donc en bijection avec les parties à $3$ éléments de l'ensemble des $n$ droites, d'où $\binom{n}{3} = \frac{n(n-1)(n-2)}{6}$ triangles.

> [!warning]- À surveiller
> - Dire où servent les **deux** hypothèses : pas de parallèles (les droites se coupent), pas de concourantes (les trois points sont distincts).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★ (annale 2024)
*CAPES 2024, épreuve 1, problème 1, n° 18.*

Soit $E$ un ensemble fini non vide dont un des éléments est noté $a$. Il y a autant de parties de $E$ contenant $a$ que de parties ne le contenant pas.

> [!tip]- Indication
> Trouve une bijection entre les deux familles de parties : que faire à une partie qui ne contient pas $a$ ?

> [!success]- Corrigé
> **Vrai.** Notons $\mathcal{A}$ les parties contenant $a$ et $\mathcal{B}$ celles qui ne le contiennent pas. L'application $\varphi : \mathcal{B} \to \mathcal{A}$, $X \mapsto X \cup \{a\}$ est bijective, de réciproque $Y \mapsto Y \setminus \{a\}$ (les deux composées sont l'identité). Donc $\operatorname{Card} \mathcal{A} = \operatorname{Card} \mathcal{B}$, et chacune vaut $2^{n-1}$ si $\operatorname{Card} E = n$.

> [!warning]- À surveiller
> - « Autant que » se prouve idéalement par une **bijection** explicite ; le calcul $2^{n-1}$ est une alternative (les parties ne contenant pas $a$ sont les parties de $E \setminus \{a\}$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★ (annale 2024)
*CAPES 2024, épreuve 1, problème 1, n° 19.*

On considère un quadrillage de $7$ carreaux en largeur et $3$ carreaux en hauteur. On va du coin en bas à gauche (départ) au coin en haut à droite (arrivée) en suivant les lignes du quadrillage. Le nombre de trajets les plus courts pour aller du départ à l'arrivée est égal à $120$.

> [!tip]- Indication
> Un trajet le plus court n'avance que vers la droite ou vers le haut. Code-le par un mot (même idée que l'exercice des chemins de la partie 2).

> [!success]- Corrigé
> **Vrai.** Un trajet le plus court est une suite de $7$ pas vers la droite et $3$ pas vers le haut, dans un ordre quelconque : c'est un mot de $10$ lettres contenant $3$ lettres $H$. Il est déterminé par la position des $3$ lettres $H$ : $\binom{10}{3} = \frac{10 \times 9 \times 8}{6} = 120$ trajets.

> [!warning]- À surveiller
> - Justifier pourquoi un trajet le plus court ne recule jamais (sinon il ferait plus de $10$ pas).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★ (annale 2025)
*CAPES 2025, épreuve 1, problème 1, n° 5.*

Soit $f : \mathbb{N} \to \mathbb{N}$ l'application définie pour tout $n \in \mathbb{N}$ par $f(n) = 8n^2 - 10n + 3$. L'application $f$ est injective.

> [!tip]- Indication
> Suppose $f(n) = f(m)$ avec $n \neq m$ et factorise $f(n) - f(m)$.

> [!success]- Corrigé
> **Vrai.** Soient $n, m \in \mathbb{N}$ tels que $f(n) = f(m)$. Alors $8(n^2 - m^2) - 10(n - m) = 0$, soit $(n - m)\big(8(n + m) - 10\big) = 0$. Si $n \neq m$, on aurait $n + m = \frac{10}{8} = \frac54$, impossible pour des entiers naturels. Donc $n = m$ : $f$ est injective.
> *(Sur $\mathbb{R}$, $f$ ne serait pas injective : $f(0) = f\!\left(\frac54\right) = 3$.)*

> [!warning]- À surveiller
> - L'ensemble de départ compte : c'est parce que $n, m$ sont **entiers** que $n + m = \frac54$ est impossible.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★ (annale 2026)
*CAPES 2026, épreuve 1, problème 1, n° 22.*

On dispose d'un sac contenant des jetons indiscernables au toucher : cinq jetons rouges, portant les numéros de $1$ à $5$, et quatre jetons verts, portant les numéros $1$ à $4$. Un tirage consiste à piocher dans le sac $2$ jetons simultanément. Il y a $10$ tirages différents avec exactement un jeton rouge et exactement un jeton portant le numéro $2$.

> [!tip]- Indication
> Exactement un rouge sur deux jetons : un rouge et un vert. Qui porte le numéro $2$ ? Sépare les cas.

> [!success]- Corrigé
> **Faux.** Un tirage avec exactement un rouge est formé d'un rouge et d'un vert. Exactement un des deux porte le $2$ :
> - le rouge est le $2$ et le vert ne l'est pas : $1 \times 3 = 3$ tirages ;
> - le vert est le $2$ et le rouge ne l'est pas : $4 \times 1 = 4$ tirages.
>
> Les deux cas sont disjoints : $3 + 4 = 7 \neq 10$.

> [!warning]- À surveiller
> - Le piège : compter aussi le tirage « rouge 2 + vert 2 », qui contient **deux** jetons numérotés $2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice @N ★★★ (annale 2026)
*CAPES 2026, épreuve 1, problème 1, n° 23.*

On répartit quatre boules numérotées de $1$ à $4$ dans trois urnes numérotées de $1$ à $3$. Une urne peut donc contenir plusieurs boules. Il y a $3 \times 2^4$ façons de disposer les boules de sorte qu'au moins une urne soit vide.

> [!tip]- Indication
> Une disposition est une application de $\{1, 2, 3, 4\}$ (boules) dans $\{1, 2, 3\}$ (urnes). Compte les dispositions où l'urne $i$ est vide, puis attention à celles comptées plusieurs fois.

> [!success]- Corrigé
> **Faux.** Une disposition est une application $\{1, 2, 3, 4\} \to \{1, 2, 3\}$ : il y en a $3^4 = 81$. Notons $V_i$ l'ensemble des dispositions où l'urne $i$ est vide : $\operatorname{Card} V_i = 2^4$, $\operatorname{Card}(V_i \cap V_j) = 1$ pour $i \neq j$ (toutes les boules dans la troisième urne), et $V_1 \cap V_2 \cap V_3 = \varnothing$. Par la formule du crible :
> $$\operatorname{Card}(V_1 \cup V_2 \cup V_3) = 3 \times 2^4 - 3 \times 1 + 0 = 45 \neq 48.$$
> Le nombre $3 \times 2^4$ compte deux fois chacune des $3$ dispositions où deux urnes sont vides. (Vérification : il reste $81 - 45 = 36$ dispositions sans urne vide.)

> [!warning]- À surveiller
> - « Au moins une » : la somme $\sum \operatorname{Card} V_i$ compte plusieurs fois les éléments des intersections. Il faut corriger (crible) ou passer par le complémentaire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
