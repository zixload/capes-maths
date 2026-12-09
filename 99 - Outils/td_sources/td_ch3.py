FICHIER = "TD 3 - Nombres complexes.md"
PRINCIPAL = "ch3_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Algèbre, chapitre 3"
---

# TD 3 — Nombres complexes

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/10 - Nombres complexes|Thème 10 — Nombres complexes]] · en partie : TD 34.

**Cours** : [[15 - Notes de cours/10 - Nombres complexes/01 - Module, argument et exponentielle complexe|Module, argument, exponentielle]] · [[15 - Notes de cours/10 - Nombres complexes/02 - Racines n-ièmes de l'unité|Racines n-ièmes]] · [[15 - Notes de cours/10 - Nombres complexes/03 - Trigonométrie|Trigonométrie]] · [[15 - Notes de cours/10 - Nombres complexes/04 - Équation du second degré|Second degré]] · [[15 - Notes de cours/10 - Nombres complexes/05 - Complexes et géométrie plane|Géométrie]] · livre Exo7 Algèbre, chapitre 3.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Calcul** : $z = a + ib$ ; $\bar z = a - ib$ ; $|z|^2 = z\bar z = a^2 + b^2$ ; pour enlever un dénominateur, multiplier par son conjugué : $\frac{1}{z} = \frac{\bar z}{|z|^2}$. Inégalité triangulaire $|z + z'| \leqslant |z| + |z'|$.
>
> **Forme exponentielle** : $z = re^{i\theta}$ avec $r = |z| > 0$ et $\theta = \arg z$ (modulo $2\pi$). $e^{i\theta}e^{i\theta'} = e^{i(\theta + \theta')}$ ; $\arg(zz') = \arg z + \arg z'$ ; Moivre $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$ ; Euler $\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}$, $\sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}$.
> - Astuce de l'angle moitié : $e^{iu} + e^{iv} = 2\cos\frac{u - v}{2}\,e^{i\frac{u + v}{2}}$ (attention au signe du cosinus pour lire le module).
>
> **Racines carrées de $a + ib$** : $\omega = \alpha + i\beta$ avec $\alpha^2 - \beta^2 = a$, $\alpha^2 + \beta^2 = |a + ib|$, $2\alpha\beta = b$ (qui fixe le signe).
>
> **Second degré** $az^2 + bz + c = 0$ : $\Delta = b^2 - 4ac$, $\delta^2 = \Delta$, $z = \frac{-b \pm \delta}{2a}$. Somme des racines $-\frac ba$, produit $\frac ca$.
>
> **Racines $n$-ièmes** : $z^n = 1 \iff z = e^{2ik\pi/n}$, $k \in ⟦0, n-1⟧$ ; leur somme est nulle ($n \geqslant 2$). Pour $z^n = Re^{i\varphi}$ : $z = R^{1/n}e^{i(\varphi + 2k\pi)/n}$.
>
> **Géométrie** : $|z - a|$ = distance ; $z \mapsto az + b$ avec $|a| = 1$, $a \neq 1$ : rotation de centre $\frac{b}{1 - a}$ et d'angle $\arg a$ ; $a = 1$ : translation.
"""

GROUPES = []
