FICHIER = "TD 30 - Séries entières.md"
PRINCIPAL = "ch30_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7, fiche Séries entières (J.-L. Rouget) ; CAPES 2018"
---

# TD 30 — Séries entières

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/03 - Suites et séries de fonctions|Thème 3 — Suites et séries de fonctions]] · même thème : TD 29.

**Cours** : [[15 - Notes de cours/03 - Suites et séries de fonctions/04 - Séries entières et rayon de convergence|Séries entières et rayon de convergence]] · [[15 - Notes de cours/03 - Suites et séries de fonctions/05 - Développements en série entière usuels|Développements en série entière usuels]] · fiche Exo7 « Séries entières » (dossier 30 - Cours gratuits, n° 15).

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Rayon de convergence** de $\sum a_nz^n$ : $R = \sup\{r \geqslant 0 : (a_nr^n) \text{ est bornée}\} \in [0, +\infty]$ (lemme d'Abel). La série converge absolument pour $|z| < R$ et diverge grossièrement pour $|z| > R$ ; sur le cercle $|z| = R$, tout peut arriver.
> - **D'Alembert** : si $\big|\frac{a_{n+1}}{a_n}\big| \to \ell$, alors $R = \frac1\ell$ (avec $\frac10 = +\infty$). Pour une série lacunaire ($\sum a_nz^{2n}$…), appliquer la règle à la série numérique $\sum|a_nz^{2n}|$, à $z$ fixé.
> - **Comparaison** : si $|a_n| \leqslant |b_n|$, alors $R_a \geqslant R_b$ ; si $a_n \sim b_n$, mêmes rayons. Si $(a_nz_0^n)$ est bornée, $R \geqslant |z_0|$ ; si $\sum a_nz_0^n$ diverge, $R \leqslant |z_0|$.
> - $\sum a_nz^n$, $\sum na_nz^{n-1}$ et $\sum\frac{a_n}{n + 1}z^{n+1}$ ont le même rayon.
>
> **Régularité** (variable réelle, $R > 0$) : la série converge normalement sur tout $[-r, r]$, $r < R$. Sa somme $f$ est continue, et même $C^\infty$, sur $]-R, R[$ ; on la dérive et on l'intègre terme à terme, et $a_n = \frac{f^{(n)}(0)}{n!}$. **Unicité** des coefficients : si deux séries entières ont la même somme près de $0$, elles ont les mêmes coefficients.
>
> **Développements usuels** :
> - $R = +\infty$ : $e^x = \sum\frac{x^n}{n!}$, $\operatorname{ch}x = \sum\frac{x^{2n}}{(2n)!}$, $\operatorname{sh}x = \sum\frac{x^{2n+1}}{(2n+1)!}$, $\cos x = \sum\frac{(-1)^nx^{2n}}{(2n)!}$, $\sin x = \sum\frac{(-1)^nx^{2n+1}}{(2n+1)!}$ ;
> - $R = 1$ : $\frac{1}{1 - x} = \sum x^n$, $\ln(1 + x) = \sum_{n \geqslant 1}\frac{(-1)^{n-1}x^n}{n}$, $\arctan x = \sum\frac{(-1)^nx^{2n+1}}{2n + 1}$ ;
> - $R = 1$ si $\alpha \notin \mathbb{N}$ : $(1 + x)^\alpha = \sum_n\frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}x^n$.
>
> **Méthodes pour développer $f$** : opérations sur les développements connus (somme, produit de Cauchy, décomposition en éléments simples), dérivation ou intégration terme à terme, équation différentielle vérifiée par $f$, ou majoration du reste de Taylor.
"""

GROUPES = []
