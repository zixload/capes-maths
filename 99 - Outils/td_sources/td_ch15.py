FICHIER = "TD 15 - Les suites.md"
PRINCIPAL = "ch15_main.md"

ENTETE = r"""---
tags: [capes, td]
chapitre: "Exo7 Analyse, chapitre 2"
---

# TD 15 — Les suites

> [!info] Mode d'emploi
> - Chaque exercice se fait **d'abord seul, sur le cahier**, sans rien déplier.
> - Bloqué depuis plus de 10 minutes : l'**Indication** (quand il y en a une), puis le **Corrigé** une fois ta rédaction finie.
> - Lis toujours **À surveiller**.
> - Difficulté : ★ application directe · ★★ demande une idée · ★★★ niveau concours.

**Thème** : [[10 - Thèmes/09 - Nombres réels et suites réelles|Thème 9 — Nombres réels et suites réelles]] · même thème : TD 14, TD 23.

**Cours** : [[15 - Notes de cours/09 - Nombres réels et suites réelles/04 - Suites réelles et limites|Suites réelles et limites]] · [[15 - Notes de cours/09 - Nombres réels et suites réelles/05 - Théorèmes d'existence et suites extraites|Théorèmes d'existence et suites extraites]] · livre Exo7 Analyse, chapitre 2.

## Rappels essentiels

> [!abstract] À savoir par cœur avant de commencer
> **Vocabulaire** : $(u_n)$ est **croissante** si $u_{n+1} \geqslant u_n$ pour tout $n$ ; **majorée** s'il existe $M$ avec $u_n \leqslant M$ pour tout $n$ ; **bornée** si elle est majorée et minorée, c'est-à-dire s'il existe $M$ avec $|u_n| \leqslant M$ pour tout $n$.
>
> **Limite** : $u_n \to \ell$ si pour tout $\varepsilon > 0$, il existe $N$ tel que $n \geqslant N \Rightarrow |u_n - \ell| < \varepsilon$. $u_n \to +\infty$ si pour tout $A$, il existe $N$ tel que $n \geqslant N \Rightarrow u_n > A$.
> - La limite est **unique** ; toute suite convergente est **bornée**.
> - Opérations : somme, produit, quotient (limite du dénominateur non nulle) ; formes indéterminées « $\infty - \infty$ », « $0 \times \infty$ », « $\frac{\infty}{\infty}$ », « $\frac00$ ».
> - **Passage à la limite** dans une inégalité large : si $u_n \leqslant v_n$, alors $\lim u_n \leqslant \lim v_n$ (une inégalité stricte devient large).
> - **Gendarmes** : si $v_n \leqslant u_n \leqslant w_n$ et $v_n, w_n \to \ell$, alors $u_n \to \ell$. En particulier, si $|u_n| \leqslant w_n \to 0$, alors $u_n \to 0$.
>
> **Exemples remarquables** : $a^n \to 0$ si $|a| < 1$, $a^n \to +\infty$ si $a > 1$, divergence si $a \leqslant -1$. Pour $a \neq 1$ : $1 + a + \cdots + a^n = \frac{1 - a^{n+1}}{1 - a}$. Si $\big|\frac{u_{n+1}}{u_n}\big| \leqslant \ell < 1$ à partir d'un certain rang, alors $u_n \to 0$.
>
> **Théorèmes d'existence** :
> - Toute suite **croissante et majorée** converge (vers sa borne supérieure) ; croissante non majorée, elle tend vers $+\infty$.
> - **Suites adjacentes** : $(u_n)$ croissante, $(v_n)$ décroissante et $v_n - u_n \to 0$. Elles convergent alors vers une même limite $\ell$, avec $u_n \leqslant \ell \leqslant v_n$ pour tout $n$.
> - **Suites extraites** : si $u_n \to \ell$, toute suite extraite $(u_{\varphi(n)})$ tend vers $\ell$. Deux suites extraites de limites différentes prouvent la divergence. Si $u_{2n} \to \ell$ et $u_{2n+1} \to \ell$, alors $u_n \to \ell$.
> - **Bolzano-Weierstrass** : toute suite bornée admet une suite extraite convergente.
>
> **Suites récurrentes** $u_{n+1} = f(u_n)$ :
> - vérifier que la suite est bien définie (un intervalle $I$ stable : $f(I) \subset I$) ;
> - si $f$ est **croissante** sur $I$, $(u_n)$ est monotone (on compare $u_0$ et $u_1$) ; si $f$ est **décroissante**, $f \circ f$ est croissante et $(u_{2n})$, $(u_{2n+1})$ sont monotones, de sens contraires ;
> - si $u_n \to \ell$ et si $f$ est **continue** en $\ell$, alors $f(\ell) = \ell$ : la limite est un **point fixe**. (La continuité est l'objet du chapitre 3 ; on utilise ici ce résultat pour les fonctions usuelles.)
"""

GROUPES = []
