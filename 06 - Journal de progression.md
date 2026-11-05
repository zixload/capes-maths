---
tags: [capes]
---

# Journal de progression

*Mis à jour à chaque séance. Le haut de la note dit toujours où reprendre.*

> [!note] Où reprendre
> **Fichier** : [[30 - Cours gratuits/01 - Exo7 - Algèbre (cours L1).pdf|01 - Exo7 - Algèbre (cours L1)]]
> **Position** : chapitre 1 « Logique et raisonnements », section 1.1 lue jusqu'à l'équivalence incluse (fin de la page PDF 10)
> **Prochaine notion** : la Proposition 1 (lois logiques, page 11), puis 1.2 Quantificateurs (page 11)
> **Exercices en cours** : b) réciproque de « x ≥ 3 ⟹ x² ≥ 9 » ; c) réfuter « sin θ = 0 ⟹ θ = 0 »
> **Note de chapitre** : [[15 - Notes de cours/08 - Raisonnement et vocabulaire ensembliste/01 - Logique et quantificateurs|Logique et quantificateurs]]

## En attente de vérification

- [ ] Questions sur l'implication (de tête) :
	1. ~~Négation de « P ⟹ Q »~~ ✓ Raisonnement juste. À savoir écrire directement : **non(P ⟹ Q) ≡ P et (non Q)** (c'est la négation, pas l'implication elle-même, qui reste P ⟹ Q ≡ (non P) ou Q).
	2. ~~Vrai ou faux : « pour tout réel x, x² > 4 ⟹ x > 2 »~~ ✓ avec aide (faux, contre-exemple x = −3). Erreurs : négation de « > » écrite « < » au lieu de « ≤ » ; parti sur non P au lieu de chercher P vrai et Q faux.
	3. Contraposée de « si n² est pair, alors n est pair »
	4. Rédiger la preuve de « x ∈ ]−∞, −4[ ⟹ x² + 3x − 4 > 0 » (Soit x… Supposons… donc…)
	5. b) La réciproque de « x ≥ 3 ⟹ x² ≥ 9 » est-elle vraie ? (cas du milieu, rédaction complète)
	6. c) Montrer que « pour tout réel θ, sin θ = 0 ⟹ θ = 0 » est fausse (contre-exemple rédigé)
- [ ] Quiz de fin de section 1 « Logique » (avant la section 2 « Raisonnements »)

## Temps de révision

| Date | Total | Par matière |
|---|---|---|
| 05/11/2026 | 1 h 02 | Algèbre 1 h 02 |

## Séances

### 05/11/2026
- **Vu** : comment prouver une implication (exemples Exo7 p. 10) ; relecture de la table de vérité à partir de « (non P) ou Q ».
- **Acquis** :
	- Prouver P ⟹ Q vraie : « Soit x… Supposons P. … Donc Q. » ; chaque étape justifiée (ex. racine croissante sur [0, +∞[).
	- Prouver qu'un « pour tout… P ⟹ Q » est faux : un seul contre-exemple avec P vrai et Q faux.
	- Quand P est vrai, P ⟹ Q a exactement la valeur de Q.
	- P ⟹ Q vraie et P vrai ⟹ Q vrai ✓ (modus ponens).
	- P ⟹ Q vraie et Q vrai ⟹ on ne sait rien de P ✓ (ne pas confondre avec la réciproque).
	- Réciproque de P ⟹ Q = Q ⟹ P ; aucun lien de vérité avec l'implication.
	- = entre objets, ≡ / ⟺ entre formules logiques (même table), ⟹ / « donc » entre étapes. ⟹ = règle conditionnelle ; « donc » = l'appliquer à un cas où P est vrai.
	- P ⟹ Q fausse ⟺ P vrai et Q faux (et seulement là).
	- Première preuve rédigée seul : « x > 2 ⟹ x² > 4 » (bonne structure).
	- Trois cas selon l'énoncé : « Montrer que » → preuve directe ; « vrai ou faux / la réciproque est-elle vraie » → tester puis preuve ou contre-exemple ; « montrer que c'est faux » → contre-exemple.
	- ✓ **Preuve seul sur papier** : « x ≥ 5 ⟹ x² ≥ 25 » juste (croissante, pas strictement, bien choisi). Reste : dire que 5 aussi est dans [0, +∞[, et conclure par « pour tout réel x ».
- **Blocage levé** : « tester au minimum » → c'est la croissance qui rend l'idée rigoureuse (de 3 ≤ x on déduit 3² ≤ x² pour tous les x d'un coup).
- **À corriger** :
	- Formulation « non P sera toujours vrai » → pas de « toujours » ; justifier par la table, pas seulement donner la réponse.
	- Preuve x > 2 ⟹ x² > 4 : « x² > 4 est bien défini » (n'a pas de sens, x² existe toujours) ; il faut **strictement** croissante pour une inégalité stricte ; vérifier que x **et 2** sont dans [0, +∞[ ; écrire 2² = 4 et une phrase de conclusion.

### 04/11/2026
- **Vu** : assertions ; connecteurs non, et, ou (inclusif) ; implication (définition « (non P) ou Q », table de vérité).
- **Acquis** :
	- Définition : **P ⟹ Q ≡ (non P) ou Q**.
	- P ⟹ Q n'est fausse que si P est vrai et Q faux ; sa négation est donc **non(P ⟹ Q) ≡ P et (non Q)**.
	- Si P est faux, P ⟹ Q est vraie mais n'apprend rien sur Q.
	- ⟹ n'est ni une cause ni un « donc » : « si P alors Q » est conditionnel.
	- L'implication est un « ou » non symétrique : P ⟹ Q ≠ Q ⟹ P (réciproque).
- **Erreur corrigée** : avoir lu « 2 + 2 = 5 ⟹ √2 = 2 » comme si Q devenait vrai. → à reporter dans « Erreurs à ne plus faire ».
- **Reste à produire seul** : négation, contraposée, réciproque.
