FICHIER = "TD 17 - Fonctions usuelles.md"
PRINCIPAL = "ch17_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 4"
---

# TD 17 — Fonctions usuelles

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/11 - Fonctions d'une variable réelle|Thème 11 — Fonctions d'une variable réelle]] · même thème : TD 16, TD 18, TD 22.

**Cours** : livre Exo7 Analyse, chapitre 4 (le coffre n'a pas encore de note de cours sur ce chapitre). Comme le livre, ce TD utilise les dérivées de terminale et la formule de la dérivée d'une réciproque, démontrée au chapitre 5.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Logarithme et exponentielle** : $\ln$ est l'unique fonction dérivable sur $]0, +\infty[$ telle que $\ln'(x) = \frac1x$ et $\ln 1 = 0$.
> - $\ln(xy) = \ln x + \ln y$, et $\ln$ est une bijection strictement croissante de $]0, +\infty[$ sur $\mathbb{R}$ ; sa réciproque est $\exp$, avec $\exp(x + y) = \exp x \exp y$ et $\exp' = \exp$.
> - Pour $a > 0$ : $a^x = e^{x\ln a}$, et $\log_a x = \frac{\ln x}{\ln a}$ ($a \neq 1$) ; $\log_{10}$ est le logarithme décimal.
> - Croissances comparées : $\frac{e^x}{x^n} \to +\infty$ et $\frac{\ln x}{x} \to 0$ en $+\infty$, $x\ln x \to 0$ en $0^+$.
>
> **Fonctions circulaires réciproques** :
> - $\arccos : [-1, 1] \to [0, \pi]$, $\arcsin : [-1, 1] \to \big[-\frac\pi2, \frac\pi2\big]$, $\arctan : \mathbb{R} \to \big]-\frac\pi2, \frac\pi2\big[$.
> - $\cos(\arccos x) = x$ pour tout $x \in [-1, 1]$, mais $\arccos(\cos x) = x$ **seulement** pour $x \in [0, \pi]$ (de même avec $\big[-\frac\pi2, \frac\pi2\big]$ pour $\arcsin$ et $\arctan$).
> - Dérivées : $\arccos'(x) = \frac{-1}{\sqrt{1 - x^2}}$ et $\arcsin'(x) = \frac{1}{\sqrt{1 - x^2}}$ sur $]-1, 1[$ ; $\arctan'(x) = \frac{1}{1 + x^2}$ sur $\mathbb{R}$.
>
> **Fonctions hyperboliques** : $\operatorname{ch} x = \frac{e^x + e^{-x}}{2}$ (paire), $\operatorname{sh} x = \frac{e^x - e^{-x}}{2}$ (impaire), $\operatorname{th} x = \frac{\operatorname{sh} x}{\operatorname{ch} x}$.
> - $\operatorname{ch} x + \operatorname{sh} x = e^x$, $\operatorname{ch}^2 x - \operatorname{sh}^2 x = 1$, $\operatorname{ch}(a + b) = \operatorname{ch} a \operatorname{ch} b + \operatorname{sh} a \operatorname{sh} b$, $\operatorname{sh}(a + b) = \operatorname{sh} a \operatorname{ch} b + \operatorname{ch} a \operatorname{sh} b$.
> - Dérivées : $\operatorname{ch}' = \operatorname{sh}$, $\operatorname{sh}' = \operatorname{ch}$, $\operatorname{th}' = 1 - \operatorname{th}^2 = \frac{1}{\operatorname{ch}^2}$.
> - Réciproques : $\operatorname{argsh} : \mathbb{R} \to \mathbb{R}$, $\operatorname{argch} : [1, +\infty[ \, \to [0, +\infty[$, $\operatorname{argth} : \, ]-1, 1[ \, \to \mathbb{R}$, avec $\operatorname{argsh} x = \ln\big(x + \sqrt{x^2 + 1}\big)$, $\operatorname{argch} x = \ln\big(x + \sqrt{x^2 - 1}\big)$ et $\operatorname{argth} x = \frac12\ln\frac{1 + x}{1 - x}$.
>
> **Dérivée d'une réciproque** : si $f$ est une bijection dérivable de $I$ sur $J$ et si $f'$ ne s'annule pas, $(f^{-1})'(y) = \frac{1}{f'\big(f^{-1}(y)\big)}$.
"""

GROUPES = []
