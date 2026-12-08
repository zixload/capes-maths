FICHIER = "TD 5 - Polynômes.md"
PRINCIPAL = "ch5_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 5"
---

# TD 5 — Polynômes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/05 - Polynômes|Thème 5 — Polynômes]].

**Cours** : [[15 - Notes de cours/05 - Polynômes/01 - Arithmétique des polynômes|Arithmétique des polynômes]] · [[15 - Notes de cours/05 - Polynômes/02 - Racines et multiplicité|Racines et multiplicité]] · [[15 - Notes de cours/05 - Polynômes/03 - Factorisation dans R[X] et C[X]|Factorisation]] · livre Exo7 Algèbre, chapitre 5.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Degré** : $\deg(PQ) = \deg P + \deg Q$ ; $\deg(P + Q) \leqslant \max(\deg P, \deg Q)$, avec égalité si les degrés sont différents.
>
> **Division euclidienne** : pour $B \neq 0$, il existe un unique couple $(Q, R)$ avec $A = BQ + R$ et $\deg R < \deg B$.
> - **pgcd** (unitaire) par l'algorithme d'Euclide ; **Bézout** : $AU + BV = \operatorname{pgcd}(A, B)$ ; Gauss : $A \mid BC$ et $\operatorname{pgcd}(A, B) = 1 \Rightarrow A \mid C$.
>
> **Racines** : $P(\alpha) = 0 \iff (X - \alpha) \mid P$. $\alpha$ est racine de multiplicité $\geqslant k$ $\iff$ $P(\alpha) = P'(\alpha) = \cdots = P^{(k-1)}(\alpha) = 0$. Un polynôme non nul de degré $n$ a **au plus $n$ racines** : un polynôme de degré $\leqslant n$ qui s'annule en $n + 1$ points est nul.
>
> **Factorisation** (d'Alembert-Gauss) : dans $\mathbb{C}[X]$, tout polynôme est produit de facteurs de degré $1$. Dans $\mathbb{R}[X]$, les irréductibles sont les polynômes de degré $1$ et ceux de degré $2$ à discriminant $< 0$ ; on regroupe les racines conjuguées : $(X - \alpha)(X - \bar\alpha) = X^2 - 2\operatorname{Re}(\alpha)X + |\alpha|^2$.
> - Si $P$ est à coefficients réels et $P(\alpha) = 0$, alors $P(\bar\alpha) = 0$.
> - Racines de l'unité : $X^n - 1 = \prod_{k=0}^{n-1}(X - e^{2ik\pi/n})$.
>
> **Relations coefficients-racines** (degré 2) : somme $= -\frac ba$, produit $= \frac ca$.
"""

GROUPES = []
