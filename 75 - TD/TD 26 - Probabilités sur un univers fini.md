---
tags: [capes, td]
chapitre: "Exo7, fiches de probabilités (M. Quinio)"
---

# TD 26 — Probabilités sur un univers fini

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/15 - Probabilités|Thème 15 — Probabilités]] · même thème : TD 27, TD 28.

**Cours** : [[15 - Notes de cours/15 - Probabilités/01 - Espaces probabilisés finis|Espaces probabilisés finis]] · [[15 - Notes de cours/15 - Probabilités/02 - Conditionnement et indépendance|Conditionnement et indépendance]] · fiches Exo7 « Probabilité et dénombrement ; indépendance » et « Probabilité conditionnelle » (dossier 30 - Cours gratuits, n° 18 et 19).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Espace probabilisé fini** $(\Omega, P)$ : $P$ est définie sur les parties de $\Omega$, à valeurs dans $[0, 1]$, avec $P(\Omega) = 1$ et $P(A \cup B) = P(A) + P(B)$ si $A \cap B = \varnothing$. Elle est déterminée par les $P(\{\omega\})$, positifs et de somme $1$.
> - $P(\bar A) = 1 - P(A)$, $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, et $A \subset B \Rightarrow P(A) \leqslant P(B)$.
> - **Équiprobabilité** : $P(A) = \frac{\operatorname{Card} A}{\operatorname{Card}\Omega}$. Bien préciser l'univers choisi (listes ou parties, ordonné ou non).
>
> **Probabilité conditionnelle** : si $P(B) > 0$, $P_B(A) = P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, et $P_B$ est une probabilité.
> - **Formule des probabilités composées** : $P(A_1 \cap \cdots \cap A_n) = P(A_1)P_{A_1}(A_2)\cdots P_{A_1 \cap \cdots \cap A_{n-1}}(A_n)$.
> - **Formule des probabilités totales** : si $(B_1, \ldots, B_n)$ est un système complet d'événements (partition de $\Omega$) de probabilités non nulles, $P(A) = \sum_{i=1}^nP(B_i)P_{B_i}(A)$.
> - **Formule de Bayes** : $P_A(B_j) = \frac{P(B_j)P_{B_j}(A)}{\sum_iP(B_i)P_{B_i}(A)}$.
>
> **Indépendance** : $A$ et $B$ sont indépendants si $P(A \cap B) = P(A)P(B)$. Des événements $A_1, \ldots, A_n$ sont **mutuellement** indépendants si $P\big(\bigcap_{i \in I}A_i\big) = \prod_{i \in I}P(A_i)$ pour toute partie $I$ ; c'est plus fort que l'indépendance deux à deux. Si $A$ et $B$ sont indépendants, $\bar A$ et $B$ le sont aussi.
>
> **Méthode** : nommer les événements, traduire l'énoncé en probabilités (souvent conditionnelles), faire un arbre, puis appliquer probabilités totales ou Bayes.

## Partie 1 — Échauffement : dénombrement et indépendance

*La fiche Exo7 « Probabilité et dénombrement ; indépendance » (fic00150, exercices de Martine Quinio), en entier.*

**§ 1 — Équiprobabilité et dénombrement**

### Exercice 1 ★
*Exo7, fiche « Probabilité et dénombrement ; indépendance », exercices 1 et 3.*

1. Une entreprise doit classer $20$ candidats et tire le classement au hasard. Combien y a-t-il de classements possibles sans ex aequo ? avec exactement deux ex aequo (et tous les autres rangs distincts) ?
2. À un réveillon, $30$ personnes se font chacune deux bises (deux contacts entre deux joues) : combien de bises sont échangées en tout ?

> [!success]- Corrigé
> 1. Sans ex aequo, un classement est une permutation des $20$ candidats : $20!$. Avec exactement deux ex aequo : on choisit la paire d'ex aequo ($\binom{20}{2} = 190$ façons), puis on classe sans ex aequo les $19$ « objets » obtenus (la paire et les $18$ autres) : $190 \times 19!$ classements.
> 2. Il y a $\binom{30}{2} = 435$ paires de personnes et deux bises par paire : $870$ bises.

> [!warning]- À surveiller
> - En 2, compter « $30 \times 29$ » compte chaque paire deux fois (une fois par personne) : c'est un arrangement, pas une combinaison.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, fiche « Probabilité et dénombrement ; indépendance », exercices 2 et 6.*

1. Un étudiant prend au hasard un pantalon, un tee-shirt et une paire de chaussettes. Il y a $5$ pantalons dont $2$ noirs, $6$ tee-shirts dont $4$ noirs, $8$ paires de chaussettes dont $5$ noires. Combien y a-t-il de tenues ? Quelle est la probabilité d'être tout en noir ? que, des trois pièces, une seule soit noire ?
2. À une loterie, $300$ billets sont vendus, dont $4$ gagnants. J'achète $10$ billets. Quelle est la probabilité de gagner au moins un lot ?

> [!success]- Corrigé
> 1. $5 \times 6 \times 8 = 240$ tenues équiprobables. Tout en noir : $2 \times 4 \times 5 = 40$ tenues, probabilité $\frac16$. Une seule pièce noire : selon la pièce noire, $2 \times 2 \times 3 + 3 \times 4 \times 3 + 3 \times 2 \times 5 = 12 + 36 + 30 = 78$ tenues, probabilité $\frac{78}{240} = \frac{13}{40}$.
> 2. Univers : les parties à $10$ éléments parmi les $300$ billets, équiprobables. L'événement contraire, « aucun billet gagnant », correspond aux parties incluses dans les $296$ billets perdants :
> $$P = 1 - \frac{\binom{296}{10}}{\binom{300}{10}} = 1 - \frac{290 \times 289 \times 288 \times 287}{300 \times 299 \times 298 \times 297} \approx 0{,}127.$$

> [!warning]- À surveiller
> - « Au moins un » : passer presque toujours par le contraire.
> - En 2, $\frac{\binom{296}{10}}{\binom{300}{10}}$ se simplifie : écrire les factorielles et simplifier avant de calculer.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★
*Exo7, fiche « Probabilité et dénombrement ; indépendance », exercice 4.*

Un QCM comporte $10$ questions ; pour chacune, $4$ réponses sont proposées, dont une seule est exacte. Combien y a-t-il de grilles-réponses possibles ? Quelle est la probabilité de répondre au moins $6$ fois correctement en répondant au hasard ?

> [!success]- Corrigé
> Il y a $4^{10} = 1\,048\,576$ grilles. Les grilles sont équiprobables ; le nombre de grilles ayant exactement $k$ bonnes réponses est $\binom{10}{k}3^{10-k}$ (choix des $k$ questions justes, puis une mauvaise réponse parmi $3$ pour chacune des autres). Donc
> $$P(\text{au moins } 6) = \sum_{k=6}^{10}\binom{10}{k}\Big(\frac14\Big)^k\Big(\frac34\Big)^{10-k} \approx 0{,}0197.$$
> Le nombre de bonnes réponses suit la loi binomiale $\mathcal{B}\big(10, \frac14\big)$.

> [!warning]- À surveiller
> - Ne pas oublier le facteur $\binom{10}{k}$ : il compte les choix des questions justes.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Indépendance**

### Exercice 4 ★
*Exo7, fiche « Probabilité et dénombrement ; indépendance », exercices 5, 7 et 8.*

1. Amédée, Barnabé et Charles tirent sur un oiseau, indépendamment, avec des probabilités de succès $70\,\%$, $50\,\%$ et $90\,\%$. Quelle est la probabilité que l'oiseau soit touché ?
2. Une personne est atteinte d'une maladie $A$ avec la probabilité $p$, d'une maladie $B$ avec la probabilité $q$, les deux maladies étant indépendantes. Quelle est la probabilité d'être atteint des deux ? de l'une ou de l'autre ?
3. On tire une carte au hasard dans un jeu de $52$ cartes. Les événements « tirer un roi » et « tirer un pique » sont-ils indépendants ? Quelle est la probabilité de tirer un roi ou un pique ?

> [!success]- Corrigé
> 1. L'oiseau est épargné si les trois tirs échouent : par indépendance, avec probabilité $0{,}3 \times 0{,}5 \times 0{,}1 = 0{,}015$. Il est touché avec la probabilité $0{,}985$.
> 2. Les deux : $pq$. L'une ou l'autre (au moins une) : $p + q - pq$, ou $1 - (1 - p)(1 - q)$.
> 3. $P(R) = \frac{4}{52} = \frac{1}{13}$, $P(\spadesuit) = \frac{13}{52} = \frac14$ et $P(R \cap \spadesuit) = \frac{1}{52} = P(R)P(\spadesuit)$ : ils sont indépendants. $P(R \cup \spadesuit) = \frac{4 + 13 - 1}{52} = \frac{4}{13}$.

> [!warning]- À surveiller
> - Indépendant ne veut pas dire incompatible : deux événements incompatibles de probabilités non nulles ne sont **jamais** indépendants.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 5 ★★
*Exo7, fiche « Probabilité et dénombrement ; indépendance », exercice 9.*

Une famille a $n$ enfants ($n \geqslant 2$), chaque enfant étant une fille ou un garçon avec probabilité $\frac12$, indépendamment. On considère $A$ : « la famille a des enfants des deux sexes » et $B$ : « la famille a au plus une fille ». Les événements $A$ et $B$ sont-ils indépendants pour $n = 2$ ? pour $n = 3$ ? Généraliser.

> [!success]- Corrigé
> L'univers est $\{F, G\}^n$, muni de l'équiprobabilité ($2^n$ issues). $\bar A$ = « tous de même sexe » : $2$ issues, donc $P(A) = 1 - \frac{2}{2^n}$. $B$ : aucune fille ($1$ issue) ou exactement une ($n$ issues), donc $P(B) = \frac{n + 1}{2^n}$. $A \cap B$ = « exactement une fille » : $P(A \cap B) = \frac{n}{2^n}$.
> - $n = 2$ : $P(A)P(B) = \frac12 \cdot \frac34 = \frac38 \neq \frac12 = P(A \cap B)$ : non indépendants.
> - $n = 3$ : $P(A)P(B) = \frac34 \cdot \frac12 = \frac38 = P(A \cap B)$ : indépendants.
> - En général, l'indépendance équivaut à $n2^n = (2^n - 2)(n + 1)$, soit $2^n = 2(n + 1)$, c'est-à-dire $2^{n-1} = n + 1$. Pour $n \geqslant 4$, $2^{n-1} > n + 1$ (récurrence), donc $A$ et $B$ sont indépendants **seulement pour $n = 3$**.

> [!warning]- À surveiller
> - L'indépendance n'est pas une propriété « intuitive » : elle se vérifie par le calcul, et peut dépendre d'un paramètre de façon surprenante.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : probabilités conditionnelles

*La fiche Exo7 « Probabilité conditionnelle » (fic00151, exercices de Martine Quinio), en entier.*

**§ A — Probabilités totales et formule de Bayes**

### Exercice 6 ★
*Exo7, fiche « Probabilité conditionnelle », exercices 1 et 7.*

1. Dans une salle des professeurs, $60\,\%$ sont des femmes ; une femme sur trois porte des lunettes, et un homme sur deux. Quelle est la probabilité qu'un porteur de lunettes pris au hasard soit une femme ?
2. Dans une population, $40\,\%$ des individus ont les yeux bruns, $25\,\%$ les cheveux blonds, et $15\,\%$ les yeux bruns et les cheveux blonds. On choisit un individu au hasard. Calculer la probabilité qu'il ait les cheveux blonds sachant qu'il a les yeux bruns ; qu'il ait les yeux bruns sachant qu'il a les cheveux blonds ; qu'il n'ait pas les yeux bruns sachant qu'il a les cheveux blonds.

> [!success]- Corrigé
> 1. Avec $F$ (femme) et $L$ (lunettes) : $P(L) = P(F)P_F(L) + P(\bar F)P_{\bar F}(L) = 0{,}6 \times \frac13 + 0{,}4 \times \frac12 = 0{,}4$. Par Bayes, $P_L(F) = \frac{0{,}2}{0{,}4} = \frac12$.
> 2. Avec $Y$ (yeux bruns) et $C$ (cheveux blonds) : $P_Y(C) = \frac{0{,}15}{0{,}40} = \frac38$, $P_C(Y) = \frac{0{,}15}{0{,}25} = \frac35$, et $P_C(\bar Y) = 1 - \frac35 = \frac25$ ($P_C$ est une probabilité).

> [!warning]- À surveiller
> - Ne pas confondre $P_Y(C)$ et $P_C(Y)$ : l'erreur la plus fréquente en probabilités conditionnelles.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, fiche « Probabilité conditionnelle », exercices 2 et 6.*

1. Une fête réunit $35$ hommes, $40$ femmes et $25$ enfants. Trois urnes $H$, $F$, $E$ contiennent respectivement $10\,\%$, $40\,\%$ et $80\,\%$ de boules noires. On désigne une personne au hasard ; elle tire une boule dans l'urne $H$ si c'est un homme, $F$ si c'est une femme, $E$ si c'est un enfant. La boule tirée est noire : quelle est la probabilité qu'elle ait été tirée par un homme ? une femme ? un enfant ? Que doit-on pronostiquer pour se tromper le moins possible ?
2. En cas de migraine, trois patients sur cinq prennent de l'aspirine et deux sur cinq un médicament $M$. Avec l'aspirine, $75\,\%$ des patients sont soulagés ; avec $M$, $90\,\%$. Quel est le taux global de patients soulagés ? Quelle est la probabilité qu'un patient ait pris de l'aspirine sachant qu'il est soulagé ?

> [!success]- Corrigé
> 1. Probabilités totales avec le système complet $(H, F, E)$ :
> $$P(N) = 0{,}35 \times 0{,}1 + 0{,}40 \times 0{,}4 + 0{,}25 \times 0{,}8 = 0{,}035 + 0{,}16 + 0{,}2 = 0{,}395.$$
>       Par Bayes : $P_N(H) = \frac{0{,}035}{0{,}395} = \frac{7}{79}$, $P_N(F) = \frac{32}{79}$, $P_N(E) = \frac{40}{79}$. On pronostique un **enfant** (probabilité la plus grande, environ $0{,}51$).
> 2. $P(S) = 0{,}6 \times 0{,}75 + 0{,}4 \times 0{,}9 = 0{,}45 + 0{,}36 = 0{,}81$, et $P_S(A) = \frac{0{,}45}{0{,}81} = \frac59$.

> [!warning]- À surveiller
> - Un arbre bien fait (premier niveau : la cause, second niveau : l'observation) donne tout de suite les produits de la formule des probabilités totales ; Bayes « remonte » l'arbre.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★★
*Exo7, fiche « Probabilité conditionnelle », exercice 9.*

À une date donnée, $3\,\%$ d'une population est atteinte d'hépatite. Un test de dépistage est positif avec la probabilité $95\,\%$ si la personne est malade, et avec la probabilité $10\,\%$ si elle est saine. Quelle est la probabilité qu'une personne soit malade si son test est positif ? saine si son test est positif ? malade si son test est négatif ? saine si son test est négatif ?

> [!success]- Corrigé
> Avec $M$ (malade) et $T$ (test positif) : $P(T) = 0{,}03 \times 0{,}95 + 0{,}97 \times 0{,}10 = 0{,}0285 + 0{,}097 = 0{,}1255$.
> - $P_T(M) = \frac{0{,}0285}{0{,}1255} \approx 0{,}227$, et $P_T(\bar M) \approx 0{,}773$ ;
> - $P(\bar T) = 0{,}8745$ et $P_{\bar T}(M) = \frac{0{,}03 \times 0{,}05}{0{,}8745} \approx 0{,}0017$, donc $P_{\bar T}(\bar M) \approx 0{,}9983$.

> [!warning]- À surveiller
> - Le résultat surprend : avec un test positif, on n'a qu'environ une chance sur quatre d'être malade, parce que la maladie est rare ($3\,\%$) et que les faux positifs portent sur $97\,\%$ de la population. Un test sert surtout à **exclure** la maladie quand il est négatif.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ B — Probabilités composées, équiprobabilité**

### Exercice 9 ★
*Exo7, fiche « Probabilité conditionnelle », exercices 5 et 10.*

1. Dans des tablettes de chocolat, on trouve des images également réparties entre $5$ personnages, une image par tablette. Combien de tablettes faut-il acheter pour que la probabilité d'obtenir un personnage donné dépasse $80\,\%$ ? $90\,\%$ ?
2. Un trousseau contient $8$ clés semblables. J'essaie les clés au hasard, en écartant au fur et à mesure les mauvaises. Quelle est la probabilité que j'ouvre la porte au premier essai ? au troisième ? au cinquième ? au huitième ?

> [!success]- Corrigé
> 1. Les images sont indépendantes. La probabilité de ne pas avoir le personnage en $n$ tablettes est $\big(\frac45\big)^n$. On veut $1 - 0{,}8^n \geqslant 0{,}8$, soit $0{,}8^n \leqslant 0{,}2$, soit $n \geqslant \frac{\ln 0{,}2}{\ln 0{,}8} \approx 7{,}2$ : il faut $8$ tablettes. Pour $90\,\%$ : $0{,}8^n \leqslant 0{,}1$, $n \geqslant 10{,}3$ : $11$ tablettes.
> 2. Probabilités composées : ouvrir au $k$-ième essai, c'est échouer aux $k - 1$ premiers puis réussir. Par exemple, pour $k = 3$ : $\frac78 \times \frac67 \times \frac16 = \frac18$. En général, le produit télescope :
> $$\frac78 \times \frac67 \times \cdots \times \frac{9 - k}{10 - k} \times \frac{1}{9 - k} = \frac18.$$
>       La probabilité vaut $\frac18$ pour chaque $k \in [\![1, 8]\!]$ : le rang de la bonne clé est uniforme.

> [!warning]- À surveiller
> - En 1, diviser par $\ln 0{,}8 < 0$ **change le sens** de l'inégalité.
> - En 2, le résultat se voit aussi directement : l'ordre d'essai des clés est une permutation au hasard, et la bonne clé est à chaque place avec la même probabilité.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 10 ★★
*Exo7, fiche « Probabilité conditionnelle », exercices 8, 11 et 12.*

1. Un trimoteur a un moteur central de type A et deux moteurs d'aile de type B. Chaque moteur tombe en panne indépendamment des autres, avec la probabilité $p$ pour le type A et $q$ pour le type B. L'avion vole si le moteur central **ou** les deux moteurs d'aile fonctionnent. Quelle est la probabilité que l'avion vole ? Application : $p = 0{,}001\,\%$, $q = 0{,}02\,\%$.
2. Six couples dansent ; chaque homme danse avec une femme choisie au hasard (les couples de danse forment une permutation au hasard). Quelle est la probabilité que chacun des $6$ hommes danse avec sa femme ? qu'André danse avec sa femme ? qu'André et René dansent avec leur femme ? qu'André ou René danse avec sa femme ?
3. Au Loto, on choisit $6$ numéros parmi $49$. Combien y a-t-il de grilles ? Quelle est la probabilité de gagner avec une grille ? Quelle est la probabilité que la grille gagnante contienne (au moins) deux nombres consécutifs ?

> [!tip]- Indication
> 3. Les parties à $6$ éléments de $[\![1, 49]\!]$ sans entiers consécutifs sont en bijection avec les parties à $6$ éléments de $[\![1, 44]\!]$ : $\{a_1 < \cdots < a_6\} \mapsto \{a_1, a_2 - 1, \ldots, a_6 - 5\}$.

> [!success]- Corrigé
> 1. L'avion ne vole pas si le moteur central tombe en panne **et** si au moins un moteur d'aile tombe en panne : par indépendance, cela arrive avec la probabilité $p\big(1 - (1 - q)^2\big) = p(2q - q^2)$. L'avion vole avec la probabilité $1 - p(2q - q^2)$. Avec $p = 10^{-5}$ et $q = 2 \cdot 10^{-4}$ : $p(2q - q^2) \approx 4 \cdot 10^{-9}$.
> 2. Il y a $6! = 720$ permutations équiprobables.
>    - Tous avec leur femme : une seule permutation, $\frac{1}{720}$.
>    - André avec sa femme : les $5$ autres hommes sont quelconques, $\frac{5!}{6!} = \frac16$.
>    - André et René : $\frac{4!}{6!} = \frac{1}{30}$.
>    - André ou René : $\frac16 + \frac16 - \frac{1}{30} = \frac{3}{10}$.
> 3. $\binom{49}{6} = 13\,983\,816$ grilles ; probabilité de gagner $\frac{1}{13\,983\,816}$. Par la bijection de l'indication (la différence entre deux termes consécutifs de la nouvelle partie reste $\geqslant 1$), il y a $\binom{44}{6} = 7\,059\,052$ grilles sans nombres consécutifs, d'où
> $$P(\text{deux consécutifs}) = 1 - \frac{\binom{44}{6}}{\binom{49}{6}} \approx 0{,}495.$$

> [!warning]- À surveiller
> - En 3, presque une grille gagnante sur deux contient deux numéros consécutifs : l'intuition dit le contraire, d'où l'intérêt du calcul.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ C — Suites de probabilités**

### Exercice 11 ★★
*Exo7, fiche « Probabilité conditionnelle », exercices 3 et 4.*

1. Un fumeur essaie d'arrêter. Si un jour il n'a pas fumé, la probabilité qu'il ne fume pas le lendemain est $0{,}3$ ; s'il a fumé, la probabilité qu'il ne fume pas le lendemain est $0{,}9$. Exprimer la probabilité $P_{n+1}$ qu'il fume le jour $n + 1$ en fonction de $P_n$. Quelle est la limite de $P_n$ ? Va-t-il finir par s'arrêter ?
2. Un professeur oublie souvent ses clés. On note $P_n$ la probabilité qu'il les oublie le jour $n$, et $P_1 = a$. S'il les oublie un jour, il les oublie le lendemain avec la probabilité $\frac{1}{10}$ ; s'il ne les oublie pas, il les oublie le lendemain avec la probabilité $\frac{4}{10}$. Exprimer $P_{n+1}$ en fonction de $P_n$, puis $P_n$ en fonction de $n$ et $a$.

> [!success]- Corrigé
> 1. Probabilités totales avec le système complet (fumé le jour $n$, pas fumé le jour $n$) :
> $$P_{n+1} = 0{,}1\,P_n + 0{,}7\,(1 - P_n) = 0{,}7 - 0{,}6\,P_n.$$
>       C'est une suite arithmético-géométrique, de point fixe $\ell = \frac{0{,}7}{1{,}6} = \frac{7}{16}$ : $P_n - \frac{7}{16} = (-0{,}6)^{n-1}\big(P_1 - \frac{7}{16}\big) \to 0$. Donc $P_n \to \frac{7}{16}$ : à long terme, il fume encore presque un jour sur deux ($\approx 44\,\%$), il ne s'arrête pas.
> 2. $P_{n+1} = \frac{1}{10}P_n + \frac{4}{10}(1 - P_n) = \frac25 - \frac{3}{10}P_n$. Point fixe $\ell = \frac{4}{13}$, d'où
> $$P_n = \frac{4}{13} + \Big(-\frac{3}{10}\Big)^{n-1}\Big(a - \frac{4}{13}\Big) \longrightarrow \frac{4}{13}.$$

> [!warning]- À surveiller
> - Traduire correctement l'énoncé : « la probabilité qu'il ne fume pas le lendemain est $0{,}9$ » donne $P(\text{fume le jour } n + 1 \mid \text{a fumé le jour } n) = 0{,}1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, fiche « Probabilité conditionnelle », exercice 13.*

Un débutant joue plusieurs parties. À la première, il a autant de chances de gagner que de perdre. S'il gagne une partie, il gagne la suivante avec la probabilité $0{,}6$ ; s'il en perd une, il perd la suivante avec la probabilité $0{,}7$. Soit $G_n$ : « gagner la partie $n$ », $u_n = P(G_n)$ et $v_n = P(\overline{G_n})$.
1. Écrire deux relations entre $u_n$, $v_n$, $u_{n+1}$, $v_{n+1}$, sous forme matricielle.
2. En déduire $u_n$ et $v_n$, en utilisant $u_n + v_n = 1$.

> [!success]- Corrigé
> 1. Probabilités totales :
> $$u_{n+1} = 0{,}6\,u_n + 0{,}3\,v_n, \qquad v_{n+1} = 0{,}4\,u_n + 0{,}7\,v_n, \qquad \text{soit} \quad \begin{pmatrix}u_{n+1} \\ v_{n+1}\end{pmatrix} = \begin{pmatrix}0{,}6 & 0{,}3 \\ 0{,}4 & 0{,}7\end{pmatrix}\begin{pmatrix}u_n \\ v_n\end{pmatrix}.$$
> 2. Comme $v_n = 1 - u_n$ : $u_{n+1} = 0{,}3 + 0{,}3\,u_n$, de point fixe $\frac37$. Avec $u_1 = \frac12$ :
> $$u_n = \frac37 + \frac{1}{14}(0{,}3)^{n-1}, \qquad v_n = \frac47 - \frac{1}{14}(0{,}3)^{n-1}.$$
>       Les valeurs propres de la matrice sont $1$ et $0{,}3$ (trace $1{,}3$, déterminant $0{,}3$), ce qu'on retrouve dans la formule.

> [!warning]- À surveiller
> - La somme des coefficients de chaque **colonne** de la matrice vaut $1$ (chaque colonne est une loi conditionnelle) : c'est un bon contrôle. Avec des vecteurs lignes, ce serait chaque ligne (voir l'annale).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Un sujet antérieur à 2022 : une marche aléatoire sur un graphe, qui mêle probabilités totales et calcul matriciel (2017). La partie B de ce problème est au TD 8.*

**CAPES 2017, épreuve 2, problème 2, partie A : marche aléatoire sur un graphe.** Sujet complet : [[20 - Annales PDF/2017 - Épreuve 2.pdf|2017, épreuve 2]], pages 4 à 6. On considère un graphe orienté fini dont les sommets sont numérotés de $1$ à $n$. Un point se déplace d'un sommet à l'autre ; à chaque étape, il va du sommet où il se trouve vers l'un des sommets voisins, de façon équiprobable. On note $a_{i,j}$ la probabilité de passer du sommet $i$ au sommet $j$ (avec $a_{i,j} = 0$ s'il n'y a pas d'arête de $i$ vers $j$), et $A = (a_{i,j})$ la **matrice de transition**. Pour $k \in \mathbb{N}$, on note $P^{(k)} = \big(p_1^{(k)}, \ldots, p_n^{(k)}\big)$ le vecteur ligne où $p_i^{(k)}$ est la probabilité que le point soit sur le sommet $i$ à l'étape $k$. Une suite de vecteurs converge si chacune de ses coordonnées converge.

### Exercice 13 ★★ (annale 2017, épreuve 2, partie A, questions I et II)
1. Résultats généraux.
   - (1.1) Justifier que pour tout $k$, $p_1^{(k)} + \cdots + p_n^{(k)} = 1$.
   - (1.2) Montrer que pour tout $k$, $P^{(k+1)} = P^{(k)}A$.
   - (1.3) En déduire une expression de $P^{(k)}$ en fonction de $A$, $k$ et $P^{(0)}$.
   - (1.4) On suppose que $(P^{(k)})$ converge vers un vecteur $P = (p_1, \ldots, p_n)$. Montrer que $PA = P$ et que $p_1 + \cdots + p_n = 1$.
2. Marche sur un tétraèdre : le graphe a $4$ sommets, chacun relié aux trois autres dans les deux sens, et le point part du sommet $1$, soit $P^{(0)} = (1\ 0\ 0\ 0)$. On note $U$ la matrice $4 \times 4$ dont les coefficients diagonaux valent $0$ et les autres $1$.
   - (2.1) Exprimer $A$ en fonction de $U$, puis calculer $U^2$ et $U^3$.
   - (2.2) Montrer qu'il existe deux suites $(\alpha_k)$ et $(\beta_k)$ telles que $U^k$ a tous ses coefficients diagonaux égaux à $\alpha_k$ et tous les autres égaux à $\beta_k$, avec $\alpha_{k+1} = 3\beta_k$ et $\beta_{k+1} = \alpha_k + 2\beta_k$.
   - (2.3) En déduire que $\beta_{k+2} = 2\beta_{k+1} + 3\beta_k$, puis que $\beta_k = \frac{3^k - (-1)^k}{4}$ et $\alpha_k = \frac{3^k + 3(-1)^k}{4}$.
   - (2.4) En déduire $P^{(k)}$, puis montrer que $(P^{(k)})$ converge et déterminer sa limite.

> [!success]- Corrigé
> 1. Résultats généraux.
>    - (1.1) À l'étape $k$, le point est sur un et un seul sommet : les événements $S_i^{(k)}$ (« le point est en $i$ à l'étape $k$ ») forment un système complet, donc leurs probabilités ont pour somme $1$.
>    - (1.2) Probabilités totales avec ce système complet : $p_j^{(k+1)} = \sum_{i=1}^nP\big(S_i^{(k)}\big)P_{S_i^{(k)}}\big(S_j^{(k+1)}\big) = \sum_{i=1}^np_i^{(k)}a_{i,j}$, qui est le coefficient $j$ de $P^{(k)}A$. (Si $p_i^{(k)} = 0$, le terme est nul de toute façon.)
>    - (1.3) Par récurrence, $P^{(k)} = P^{(0)}A^k$.
>    - (1.4) Chaque coordonnée de $P^{(k)}A$ est une combinaison linéaire fixe des coordonnées de $P^{(k)}$ : en passant à la limite dans $P^{(k+1)} = P^{(k)}A$, on obtient $P = PA$. De même, la somme finie $p_1^{(k)} + \cdots + p_n^{(k)} = 1$ passe à la limite.
> 2. Le tétraèdre.
>    - (2.1) Chaque sommet a trois voisins, atteints avec la probabilité $\frac13$ : $A = \frac13U$. Avec $U = J - I_4$, où $J$ est la matrice dont tous les coefficients valent $1$ et $J^2 = 4J$ : $U^2 = J^2 - 2J + I_4 = 2J + I_4$ (diagonale $3$, autres coefficients $2$), et $U^3 = (J - I_4)(2J + I_4) = 7J - I_4$ (diagonale $6$, autres $7$).
>    - (2.2) Récurrence : $U^0 = I_4$ ($\alpha_0 = 1$, $\beta_0 = 0$). Si $U^k$ a la forme annoncée, le coefficient diagonal de $U^{k+1} = U^kU$ vaut $\alpha_k \cdot 0 + 3\beta_k$, et un coefficient non diagonal vaut $\alpha_k + 2\beta_k$ (le produit de la ligne $i$ de $U^k$ par la colonne $j \neq i$ de $U$).
>    - (2.3) $\beta_{k+2} = \alpha_{k+1} + 2\beta_{k+1} = 3\beta_k + 2\beta_{k+1}$. L'équation caractéristique $r^2 = 2r + 3$ a pour racines $3$ et $-1$ : $\beta_k = \lambda3^k + \mu(-1)^k$, avec $\beta_0 = 0$ et $\beta_1 = 1$, d'où $\lambda = -\mu = \frac14$. Puis $\alpha_k = 3\beta_{k-1} = \frac{3^k + 3(-1)^k}{4}$ pour $k \geqslant 1$, formule vraie aussi pour $k = 0$.
>    - (2.4) $P^{(k)} = P^{(0)}A^k = \frac{1}{3^k}\big(\alpha_k, \beta_k, \beta_k, \beta_k\big)$, soit
> $$P^{(k)} = \Big(\frac14 + \frac34\Big(-\frac13\Big)^k,\ \frac14 - \frac14\Big(-\frac13\Big)^k,\ \frac14 - \frac14\Big(-\frac13\Big)^k,\ \frac14 - \frac14\Big(-\frac13\Big)^k\Big).$$
>       Comme $\big(-\frac13\big)^k \to 0$, $P^{(k)} \to \big(\frac14, \frac14, \frac14, \frac14\big)$ : le point finit par être sur chaque sommet avec la même probabilité.

> [!warning]- À surveiller
> - Ici les vecteurs de probabilités sont des **lignes** et on multiplie à droite par $A$ : chaque **ligne** de $A$ est une loi (somme $1$). C'est la convention inverse de l'exercice du débutant.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2017, épreuve 2, problème 2, partie A (suite) : questions III et IV.** Même sujet, pages 5 et 6. Les notations sont celles de l'exercice précédent.

### Exercice 14 ★★★ (annale 2017, épreuve 2, partie A, questions III et IV)
1. Marche sur une pyramide tronquée à base carrée : le graphe a $8$ sommets, $1, 2, 3, 4$ (grand carré, dans cet ordre) et $5, 6, 7, 8$ (petit carré, dans cet ordre), reliés dans les deux sens par les arêtes $1$–$2$, $2$–$3$, $3$–$4$, $4$–$1$, $5$–$6$, $6$–$7$, $7$–$8$, $8$–$5$, $1$–$5$, $2$–$6$, $3$–$7$, $4$–$8$. Le point part du sommet $1$. On note $X = \{1, 3, 6, 8\}$ et $Y = \{2, 4, 5, 7\}$.
   - (1.1) Donner la matrice de transition $A$ et calculer $(1\ 1\ 1\ 1\ 1\ 1\ 1\ 1)A$.
   - (1.2) Montrer que si le point est sur un sommet de $X$ à une étape, il est sur un sommet de $Y$ à l'étape suivante, et inversement.
   - (1.3) Démontrer que les coefficients de $P^{(k)}$ d'indices dans $X$ sont nuls si $k$ est impair, et que ceux d'indices dans $Y$ sont nuls si $k$ est pair. La suite $(P^{(k)})$ converge-t-elle ?
2. Retour au cas général. Parmi « condition nécessaire », « condition suffisante » et « condition nécessaire et suffisante », quel lien relie les propositions suivantes ? Justifier, et formuler la réponse par une phrase puis par une implication ou une équivalence.
   - (i) la suite $(P^{(k)})$ converge ;
   - (ii) il existe $P = (p_1, \ldots, p_n)$ à coefficients positifs ou nuls, de somme $1$, tel que $PA = P$.

> [!success]- Corrigé
> 1. La pyramide tronquée.
>    - (1.1) Chaque sommet a exactement $3$ voisins : $a_{i,j} = \frac13$ si $i$ et $j$ sont reliés, $0$ sinon. $A$ est symétrique (les arêtes vont dans les deux sens), donc chaque colonne contient aussi trois coefficients $\frac13$ : $(1\ \cdots\ 1)A = (1\ \cdots\ 1)$. En particulier, le vecteur $\big(\frac18, \ldots, \frac18\big)$ vérifie $PA = P$.
>    - (1.2) Les voisins de $1$ sont $2, 4, 5$ ; ceux de $3$ sont $2, 4, 7$ ; ceux de $6$ sont $2, 5, 7$ ; ceux de $8$ sont $4, 5, 7$ : tous dans $Y$. Comme les arêtes sont symétriques, les voisins des sommets de $Y$ sont dans $X$.
>    - (1.3) Récurrence : à l'étape $0$, le point est en $1 \in X$ ; par 1.2, il est presque sûrement dans $Y$ aux étapes impaires et dans $X$ aux étapes paires. Si $(P^{(k)})$ convergeait vers $P$, alors $p_i = \lim p_i^{(2k+1)} = 0$ pour $i \in X$, et $p_i = \lim p_i^{(2k)} = 0$ pour $i \in Y$ : donc $P = 0$, ce qui contredit $p_1 + \cdots + p_8 = 1$ (question I.4). La suite ne converge pas.
> 2. (i) $\Rightarrow$ (ii) : si $P^{(k)} \to P$, alors $PA = P$ et la somme des $p_i$ vaut $1$ (I.4), et les $p_i$ sont $\geqslant 0$ comme limites de probabilités. La réciproque est fausse : pour la pyramide tronquée, $\big(\frac18, \ldots, \frac18\big)$ vérifie (ii) et pourtant (i) est fausse. En une phrase : **(ii) est une condition nécessaire, mais pas suffisante, pour (i)**. En formule : (i) $\Rightarrow$ (ii), et (ii) $\not\Rightarrow$ (i).

> [!warning]- À surveiller
> - Pour montrer qu'une implication est fausse, un seul contre-exemple suffit : ici, il vient de la question précédente, c'est l'intérêt de l'ordre des questions.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
