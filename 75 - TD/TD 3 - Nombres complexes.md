---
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

## Partie 1 — Échauffement : mini-exercices du livre

*Les mini-exercices du chapitre 3 d'Exo7, avec des corrigés rédigés pour toi.*

**§ 1 — Les nombres complexes**

### Exercice 1 ★
*Exo7, chapitre 3, mini-exercices du § 1, n° 1.*

Calculer $1 - 2i + \dfrac{i}{1 - 2i}$.

> [!success]- Corrigé
> On multiplie le dénominateur par son conjugué : $\frac{i}{1 - 2i} = \frac{i(1 + 2i)}{(1 - 2i)(1 + 2i)} = \frac{i - 2}{5} = -\frac25 + \frac15 i$. Donc
> $$1 - 2i + \frac{i}{1 - 2i} = \left(1 - \frac25\right) + \left(-2 + \frac15\right)i = \frac35 - \frac95 i.$$

> [!warning]- À surveiller
> - $(1 - 2i)(1 + 2i) = 1 + 4 = 5$ : c'est $a^2 + b^2$, toujours réel.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 2 ★
*Exo7, chapitre 3, mini-exercices du § 1, n° 2 et 3.*

1. Écrire sous la forme $a + ib$ les nombres complexes $(1 + i)^2$, $(1 + i)^3$, $(1 + i)^4$, $(1 + i)^8$.
2. En déduire $1 + (1 + i) + (1 + i)^2 + \cdots + (1 + i)^7$.

> [!tip]- Indication
> 2. C'est une somme géométrique de raison $q = 1 + i \neq 1$ : $1 + q + \cdots + q^7 = \frac{q^8 - 1}{q - 1}$.

> [!success]- Corrigé
> 1. $(1 + i)^2 = 1 + 2i - 1 = 2i$ ; $(1 + i)^3 = 2i(1 + i) = -2 + 2i$ ; $(1 + i)^4 = (2i)^2 = -4$ ; $(1 + i)^8 = (-4)^2 = 16$.
> 2. Somme géométrique de raison $1 + i \neq 1$ :
> $$\sum_{k=0}^{7} (1 + i)^k = \frac{(1 + i)^8 - 1}{(1 + i) - 1} = \frac{15}{i} = -15i.$$

> [!warning]- À surveiller
> - $\frac1i = -i$ (car $i \times (-i) = 1$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 3 ★★
*Exo7, chapitre 3, mini-exercices du § 1, n° 4.*

Soit $z \in \mathbb{C}$ tel que $|1 + iz| = |1 - iz|$. Montrer que $z \in \mathbb{R}$.

> [!tip]- Indication
> Écris $z = x + iy$, élève au carré et compare. (Ou géométriquement : $iz$ est à égale distance de $-1$ et de $1$.)

> [!success]- Corrigé
> Écrivons $z = x + iy$. Alors $1 + iz = (1 - y) + ix$ et $1 - iz = (1 + y) - ix$. L'égalité des modules équivaut à celle de leurs carrés :
> $$(1 - y)^2 + x^2 = (1 + y)^2 + x^2 \iff -2y = 2y \iff y = 0.$$
> Donc $z = x \in \mathbb{R}$.
> *(Géométriquement : $|iz - (-1)| = |iz - 1|$, donc $iz$ est sur la médiatrice de $[-1, 1]$, l'axe imaginaire ; $iz$ imaginaire pur, donc $z$ réel.)*

> [!warning]- À surveiller
> - Comparer des modules : passer aux **carrés** (ce sont des réels positifs, l'équivalence est conservée).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 4 ★★
*Exo7, chapitre 3, mini-exercices du § 1, n° 5 et 6.*

1. Montrer que si $|\operatorname{Re} z| \leqslant |\operatorname{Re} z'|$ et $|\operatorname{Im} z| \leqslant |\operatorname{Im} z'|$, alors $|z| \leqslant |z'|$, mais que la réciproque est fausse.
2. Montrer que $\dfrac{1}{\bar z} = \dfrac{z}{|z|^2}$ pour $z \neq 0$.

> [!success]- Corrigé
> 1. $|z|^2 = (\operatorname{Re} z)^2 + (\operatorname{Im} z)^2 \leqslant (\operatorname{Re} z')^2 + (\operatorname{Im} z')^2 = |z'|^2$, d'où $|z| \leqslant |z'|$ (racine carrée croissante). **Réciproque fausse** : $z = 1$, $z' = 2i$ vérifient $|z| = 1 \leqslant 2 = |z'|$, mais $|\operatorname{Re} z| = 1 > 0 = |\operatorname{Re} z'|$.
> 2. $\frac{1}{\bar z} = \frac{z}{z\bar z} = \frac{z}{|z|^2}$ (on multiplie haut et bas par $z \neq 0$).

> [!warning]- À surveiller
> - Une réciproque fausse se prouve par **un** contre-exemple vérifié.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 2 — Racines carrées, équation du second degré**

### Exercice 5 ★
*Exo7, chapitre 3, mini-exercices du § 2, n° 1.*

Calculer les racines carrées de $-i$ et de $3 - 4i$.

> [!success]- Corrigé
> - $-i = e^{-i\pi/2}$, donc ses racines carrées sont $\pm e^{-i\pi/4} = \pm\frac{\sqrt2}{2}(1 - i)$.
> - Pour $3 - 4i$ : on cherche $\alpha + i\beta$ avec $\alpha^2 - \beta^2 = 3$, $\alpha^2 + \beta^2 = |3 - 4i| = 5$ et $2\alpha\beta = -4$. D'où $\alpha^2 = 4$, $\beta^2 = 1$, et $\alpha\beta < 0$ : les racines sont $\pm(2 - i)$. Vérification : $(2 - i)^2 = 4 - 4i - 1 = 3 - 4i$ ✓.

> [!warning]- À surveiller
> - Le signe de $2\alpha\beta$ (celui de la partie imaginaire) dit si $\alpha$ et $\beta$ sont de même signe : sans lui, on trouve quatre « racines » dont deux fausses.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 6 ★★
*Exo7, chapitre 3, mini-exercices du § 2, n° 2.*

Résoudre les équations : $z^2 + z - 1 = 0$ et $2z^2 + (-10 - 10i)z + 24 - 10i = 0$.

> [!success]- Corrigé
> - $z^2 + z - 1 = 0$ : $\Delta = 5 > 0$, $z = \frac{-1 \pm \sqrt5}{2}$.
> - On divise la seconde par $2$ : $z^2 - (5 + 5i)z + 12 - 5i = 0$, puis $\Delta = (5 + 5i)^2 - 4(12 - 5i) = 50i - 48 + 20i = -48 + 70i$. Une racine carrée $\delta = \alpha + i\beta$ vérifie $\alpha^2 - \beta^2 = -48$, $\alpha^2 + \beta^2 = |\Delta| = \sqrt{7204} = 2\sqrt{1801}$ et $\alpha\beta = 35 > 0$, d'où $\alpha = \sqrt{\sqrt{1801} - 24}$ et $\beta = \sqrt{\sqrt{1801} + 24}$. Les solutions sont
> $$z = \frac{(5 + 5i) \pm \delta}{2} \approx 4{,}65 + 6{,}58i \quad\text{et}\quad 0{,}35 - 1{,}58i.$$
> *(Ces racines ne sont pas « jolies » : l'énoncé du livre n'a sans doute pas été conçu pour. Ce qui compte, c'est la méthode.)*

> [!warning]- À surveiller
> - Diviser d'abord par le coefficient de $z^2$ allège tous les calculs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 7 ★★
*Exo7, chapitre 3, mini-exercices du § 2, n° 3.*

Résoudre l'équation $z^2 + (i - \sqrt2)z - i\sqrt2 = 0$, puis l'équation $Z^4 + (i - \sqrt2)Z^2 - i\sqrt2 = 0$.

> [!tip]- Indication
> Cherche deux nombres de somme $\sqrt2 - i$ et de produit $-i\sqrt2$. Pour la seconde, pose $z = Z^2$.

> [!success]- Corrigé
> La somme des racines vaut $\sqrt2 - i$ et le produit $-i\sqrt2$ : $\sqrt2$ et $-i$ conviennent. En effet $(z - \sqrt2)(z + i) = z^2 + (i - \sqrt2)z - i\sqrt2$. Solutions : $\sqrt2$ et $-i$.
> Pour la seconde, $Z^2$ est solution de la première : $Z^2 = \sqrt2$ ou $Z^2 = -i$. Donc
> $$Z \in \left\{ 2^{1/4},\ -2^{1/4},\ \tfrac{\sqrt2}{2}(1 - i),\ -\tfrac{\sqrt2}{2}(1 - i) \right\}.$$

> [!warning]- À surveiller
> - Une équation bicarrée de degré 4 a **4** solutions dans $\mathbb{C}$ (deux pour chaque valeur de $Z^2$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 8 ★
*Exo7, chapitre 3, mini-exercices du § 2, n° 4 et 5.*

1. Montrer que si $P(z) = z^2 + bz + c$ possède pour racines $z_1, z_2 \in \mathbb{C}$, alors $z_1 + z_2 = -b$ et $z_1z_2 = c$.
2. Trouver les paires de nombres dont la somme vaut $i$ et le produit $1$.

> [!success]- Corrigé
> 1. $P(z) = (z - z_1)(z - z_2) = z^2 - (z_1 + z_2)z + z_1z_2$ ; en identifiant les coefficients avec $z^2 + bz + c$ : $z_1 + z_2 = -b$ et $z_1z_2 = c$.
> 2. Ce sont les racines de $z^2 - iz + 1 = 0$ : $\Delta = (-i)^2 - 4 = -5 = (i\sqrt5)^2$, donc $z = \frac{i \pm i\sqrt5}{2}$. La paire cherchée est $\left\{ \frac{1 + \sqrt5}{2}i,\ \frac{1 - \sqrt5}{2}i \right\}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 9 ★★
*Exo7, chapitre 3, mini-exercices du § 2, n° 6.*

Soit $P(z) = a_nz^n + a_{n-1}z^{n-1} + \cdots + a_0$ avec $a_i \in \mathbb{R}$ pour tout $i$. Montrer que si $z$ est racine de $P$, alors $\bar z$ aussi.

> [!success]- Corrigé
> Le conjugué d'une somme (d'un produit) est la somme (le produit) des conjugués, et $\bar a_k = a_k$ car $a_k$ est réel. Donc
> $$P(\bar z) = \sum_k a_k \bar z^k = \sum_k \overline{a_kz^k} = \overline{P(z)} = \bar 0 = 0.$$

> [!warning]- À surveiller
> - L'hypothèse « coefficients **réels** » est indispensable : $z^2 - i = 0$ a pour racine $e^{i\pi/4}$ mais pas son conjugué.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 3 — Argument et trigonométrie**

### Exercice 10 ★★
*Exo7, chapitre 3, mini-exercices du § 3, n° 1.*

Mettre sous la forme module-argument (notation exponentielle) : $1$, $i$, $-1$, $-i$, $3i$, $1 + i$, $\sqrt3 - i$, $\overline{\sqrt3 - i}$, $\dfrac{1}{\sqrt3 - i}$, $(\sqrt3 - i)^{2026}$.

> [!tip]- Indication
> Mets le module en facteur : $\sqrt3 - i = 2\left(\frac{\sqrt3}{2} - \frac12 i\right)$. Pour la puissance, réduis l'argument modulo $2\pi$.

> [!success]- Corrigé
> $1 = e^{i0}$ ; $i = e^{i\pi/2}$ ; $-1 = e^{i\pi}$ ; $-i = e^{-i\pi/2}$ ; $3i = 3e^{i\pi/2}$ ; $1 + i = \sqrt2\,e^{i\pi/4}$ ; $\sqrt3 - i = 2e^{-i\pi/6}$ ; $\overline{\sqrt3 - i} = 2e^{i\pi/6}$ ; $\frac{1}{\sqrt3 - i} = \frac12 e^{i\pi/6}$.
> Enfin $(\sqrt3 - i)^{2026} = 2^{2026}e^{-i\frac{2026\pi}{6}} = 2^{2026}e^{-i\frac{1013\pi}{3}}$. Comme $1013 = 6 \times 168 + 5$, $-\frac{1013\pi}{3} \equiv -\frac{5\pi}{3} \equiv \frac{\pi}{3} \pmod{2\pi}$ : $(\sqrt3 - i)^{2026} = 2^{2026}e^{i\pi/3}$.

> [!warning]- À surveiller
> - Arguments : $\arg \bar z = -\arg z$, $\arg\frac1z = -\arg z$, $\arg z^n = n\arg z$ (tout modulo $2\pi$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 11 ★
*Exo7, chapitre 3, mini-exercices du § 3, n° 2.*

Calculer les racines 5-ièmes de $i$.

> [!success]- Corrigé
> $i = e^{i\pi/2}$. Avec $z = e^{i\theta}$ ($|z|^5 = 1$ donne $|z| = 1$) : $z^5 = i \iff 5\theta \equiv \frac\pi2 \pmod{2\pi} \iff \theta = \frac{\pi}{10} + \frac{2k\pi}{5}$. Les cinq racines sont
> $$e^{i\pi/10},\quad e^{i\pi/2} = i,\quad e^{9i\pi/10},\quad e^{13i\pi/10},\quad e^{17i\pi/10}.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 12 ★★
*Exo7, chapitre 3, mini-exercices du § 3, n° 3.*

Calculer les racines carrées de $\frac{\sqrt3}{2} + \frac i2$ de deux façons différentes. En déduire les valeurs de $\cos\frac{\pi}{12}$ et $\sin\frac{\pi}{12}$.

> [!success]- Corrigé
> - **Forme exponentielle** : $\frac{\sqrt3}{2} + \frac i2 = e^{i\pi/6}$, racines $\pm e^{i\pi/12}$.
> - **Forme algébrique** : $\alpha^2 - \beta^2 = \frac{\sqrt3}{2}$, $\alpha^2 + \beta^2 = 1$, $2\alpha\beta = \frac12 > 0$, d'où $\alpha^2 = \frac{2 + \sqrt3}{4}$, $\beta^2 = \frac{2 - \sqrt3}{4}$ : racines $\pm\left(\frac{\sqrt{2 + \sqrt3}}{2} + i\frac{\sqrt{2 - \sqrt3}}{2}\right)$.
> - $e^{i\pi/12}$ a ses deux coordonnées positives : c'est la racine avec le signe $+$. Donc
> $$\cos\frac\pi{12} = \frac{\sqrt{2 + \sqrt3}}{2} = \frac{\sqrt6 + \sqrt2}{4}, \qquad \sin\frac\pi{12} = \frac{\sqrt{2 - \sqrt3}}{2} = \frac{\sqrt6 - \sqrt2}{4}.$$
> *(Pour la seconde écriture : $\left(\frac{\sqrt6 + \sqrt2}{4}\right)^2 = \frac{8 + 2\sqrt{12}}{16} = \frac{2 + \sqrt3}{4}$.)*

> [!warning]- À surveiller
> - Justifier le choix du signe (ici : $\cos\frac\pi{12} > 0$ et $\sin\frac\pi{12} > 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 13 ★
*Exo7, chapitre 3, mini-exercices du § 3, n° 4.*

Donner sans calcul la valeur de $\omega_0 + \omega_1 + \cdots + \omega_{n-1}$, où les $\omega_i$ sont les racines $n$-ièmes de $1$ ($n \geqslant 2$).

> [!success]- Corrigé
> **$0$.** Les $\omega_k = \omega^k$ avec $\omega = e^{2i\pi/n} \neq 1$, donc la somme est géométrique : $\sum_{k=0}^{n-1}\omega^k = \frac{1 - \omega^n}{1 - \omega} = 0$. (Ou : c'est la somme des racines de $z^n - 1$, égale à l'opposé du coefficient de $z^{n-1}$, qui est nul.)

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 14 ★★
*Exo7, chapitre 3, mini-exercices du § 3, n° 5.*

Développer $\cos(4\theta)$ ; linéariser $\cos^4\theta$ ; calculer une primitive de $\theta \mapsto \cos^4\theta$.

> [!tip]- Indication
> Développer : Moivre puis partie réelle. Linéariser : Euler puis binôme, en regroupant les termes conjugués.

> [!success]- Corrigé
> - **Développement** : $\cos 4\theta = \operatorname{Re}(\cos\theta + i\sin\theta)^4 = \cos^4\theta - 6\cos^2\theta\sin^2\theta + \sin^4\theta = 8\cos^4\theta - 8\cos^2\theta + 1$ (en remplaçant $\sin^2\theta = 1 - \cos^2\theta$).
> - **Linéarisation** : $\cos^4\theta = \frac{(e^{i\theta} + e^{-i\theta})^4}{16} = \frac{(e^{4i\theta} + e^{-4i\theta}) + 4(e^{2i\theta} + e^{-2i\theta}) + 6}{16} = \frac{\cos 4\theta + 4\cos 2\theta + 3}{8}$.
> - **Primitive** : $\theta \mapsto \frac{\sin 4\theta}{32} + \frac{\sin 2\theta}{4} + \frac{3\theta}{8}$.

> [!warning]- À surveiller
> - Vérifier la linéarisation en $\theta = 0$ : $\frac{1 + 4 + 3}{8} = 1 = \cos^4 0$ ✓.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**§ 4 — Nombres complexes et géométrie**

### Exercice 15 ★★
*Exo7, chapitre 3, mini-exercices du § 4, n° 1 et 2.*

1. Calculer l'équation complexe de la droite passant par $1$ et $i$.
2. Calculer l'équation complexe du cercle de centre $1 + 2i$ passant par $i$.

> [!tip]- Indication
> 1. Pars de l'équation cartésienne et remplace $x = \frac{z + \bar z}{2}$, $y = \frac{z - \bar z}{2i}$. 2. Cercle : $|z - \Omega| = r$, puis développe $(z - \Omega)\overline{(z - \Omega)} = r^2$.

> [!success]- Corrigé
> 1. La droite a pour équation $x + y = 1$. Avec $x = \frac{z + \bar z}{2}$ et $y = \frac{z - \bar z}{2i}$, en multipliant par $2i$ : $i(z + \bar z) + (z - \bar z) = 2i$, soit
> $$(1 + i)z - (1 - i)\bar z = 2i.$$
> Vérification : $z = 1$ donne $(1 + i) - (1 - i) = 2i$ ✓.
> 2. Rayon $r = |i - (1 + 2i)| = |-1 - i| = \sqrt2$. Équation $|z - (1 + 2i)|^2 = 2$, soit $(z - 1 - 2i)(\bar z - 1 + 2i) = 2$ :
> $$z\bar z - (1 - 2i)z - (1 + 2i)\bar z + 3 = 0.$$
> Vérification avec $z = i$ : $1 - (i + 2) + (i - 2) + 3 = 0$ ✓.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 16 ★★
*Exo7, chapitre 3, mini-exercices du § 4, n° 3 et 4.*

1. Calculer l'équation complexe des solutions de $\dfrac{|z - i|}{|z - 1|} = 1$, puis dessiner les solutions.
2. Même question avec $\dfrac{|z - i|}{|z - 1|} = 2$.

> [!success]- Corrigé
> 1. $|z - i|^2 = |z - 1|^2 \iff z\bar z + iz - i\bar z + 1 = z\bar z - z - \bar z + 1 \iff (1 + i)z + (1 - i)\bar z = 0$. C'est la **médiatrice** de $[1, i]$, la droite $y = x$.
> 2. $|z - i|^2 = 4|z - 1|^2 \iff 3z\bar z - (4 + i)z - (4 - i)\bar z + 3 = 0$. En cartésien : $3x^2 + 3y^2 - 8x + 2y + 3 = 0$, soit $\left(x - \frac43\right)^2 + \left(y + \frac13\right)^2 = \frac89$. C'est le **cercle** de centre $\frac{4 - i}{3}$ et de rayon $\frac{2\sqrt2}{3}$.

> [!warning]- À surveiller
> - Le point $z = 1$ (dénominateur nul) n'est jamais solution : le dire.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 2 — Entraînement : fiche Exo7 « Nombres complexes »

*Énoncés de la fiche officielle Exo7 « Nombres complexes » (fic00001, 17 exercices). Corrigés rédigés pour toi, calculs vérifiés.*

### Exercice 17 ★
*Exo7, fiche « Nombres complexes », exercice 1.*

Mettre sous la forme $a + ib$ ($a, b \in \mathbb{R}$) les nombres :
$$\frac{3 + 6i}{3 - 4i}, \qquad \left(\frac{1 + i}{2 - i}\right)^2 + \frac{3 + 6i}{3 - 4i}, \qquad \frac{2 + 5i}{1 - i} + \frac{2 - 5i}{1 + i}.$$

> [!tip]- Indication
> $\frac{z_1}{z_2} = \frac{z_1\bar z_2}{|z_2|^2}$. Pour le troisième, remarque que les deux termes sont conjugués.

> [!success]- Corrigé
> - $\frac{3 + 6i}{3 - 4i} = \frac{(3 + 6i)(3 + 4i)}{25} = \frac{-15 + 30i}{25} = -\frac35 + \frac65 i$.
> - $\frac{1 + i}{2 - i} = \frac{(1 + i)(2 + i)}{5} = \frac{1 + 3i}{5}$, dont le carré est $\frac{-8 + 6i}{25}$. Total : $-\frac{8}{25} + \frac{6}{25}i - \frac{15}{25} + \frac{30}{25}i = -\frac{23}{25} + \frac{36}{25}i$.
> - Le second terme est le conjugué du premier, donc la somme vaut $2\operatorname{Re}\frac{2 + 5i}{1 - i}$. Or $\frac{2 + 5i}{1 - i} = \frac{(2 + 5i)(1 + i)}{2} = \frac{-3 + 7i}{2}$. Somme : $-3$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 18 ★
*Exo7, fiche « Nombres complexes », exercice 2.*

Écrire sous la forme $a + ib$ : 1. le nombre de module $2$ et d'argument $\frac\pi3$ ; 2. le nombre de module $3$ et d'argument $-\frac\pi8$.

> [!tip]- Indication
> Pour $\cos\frac\pi8$ et $\sin\frac\pi8$, utilise $\cos 2\theta = 2\cos^2\theta - 1$ avec $2\theta = \frac\pi4$.

> [!success]- Corrigé
> 1. $2e^{i\pi/3} = 2\left(\frac12 + i\frac{\sqrt3}{2}\right) = 1 + i\sqrt3$.
> 2. Avec $\theta = \frac\pi8$ : $\cos^2\theta = \frac{1 + \cos\frac\pi4}{2} = \frac{2 + \sqrt2}{4}$ et $\sin^2\theta = \frac{2 - \sqrt2}{4}$, avec $\cos\theta, \sin\theta > 0$. Donc
> $$3e^{-i\pi/8} = \frac32\sqrt{2 + \sqrt2} - \frac32\sqrt{2 - \sqrt2}\,i.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 19 ★
*Exo7, fiche « Nombres complexes », exercice 3.*

Calculer le module et l'argument de $u = \dfrac{\sqrt6 - i\sqrt2}{2}$ et $v = 1 - i$. En déduire le module et l'argument de $w = \dfrac uv$.

> [!success]- Corrigé
> $u = \sqrt2\left(\frac{\sqrt3}{2} - \frac12 i\right) = \sqrt2\,e^{-i\pi/6}$ et $v = \sqrt2\,e^{-i\pi/4}$. Donc $w = e^{i(-\pi/6 + \pi/4)} = e^{i\pi/12}$ : **module $1$, argument $\frac{\pi}{12}$**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 20 ★★
*Exo7, fiche « Nombres complexes », exercice 4.*

Déterminer le module et l'argument des nombres complexes $e^{e^{i\alpha}}$ et $e^{i\theta} + e^{2i\theta}$.

> [!tip]- Indication
> Pour la somme, factorise par $e^{i\frac{3\theta}{2}}$ (angle moitié).

> [!success]- Corrigé
> - $e^{e^{i\alpha}} = e^{\cos\alpha + i\sin\alpha} = e^{\cos\alpha}\,e^{i\sin\alpha}$ : module $e^{\cos\alpha} > 0$, argument $\sin\alpha$.
> - $e^{i\theta} + e^{2i\theta} = e^{\frac{3i\theta}{2}}\left(e^{-\frac{i\theta}{2}} + e^{\frac{i\theta}{2}}\right) = 2\cos\frac\theta2\,e^{\frac{3i\theta}{2}}$. Si $\cos\frac\theta2 > 0$ : module $2\cos\frac\theta2$, argument $\frac{3\theta}{2}$. Si $\cos\frac\theta2 < 0$ : module $-2\cos\frac\theta2$, argument $\frac{3\theta}{2} + \pi$. Si $\cos\frac\theta2 = 0$, le nombre est nul (pas d'argument).

> [!warning]- À surveiller
> - Un **module est positif** : si le facteur réel est négatif, on l'absorbe avec $-1 = e^{i\pi}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 21 ★
*Exo7, fiche « Nombres complexes », exercice 5.*

Calculer les racines carrées de $1$, $i$, $3 + 4i$, $8 - 6i$ et $7 + 24i$.

> [!success]- Corrigé
> $\pm1$ ; $\pm\frac{\sqrt2}{2}(1 + i)$ ; $\pm(2 + i)$ ; $\pm(3 - i)$ ; $\pm(4 + 3i)$.
> Par exemple pour $8 - 6i$ : $\alpha^2 - \beta^2 = 8$, $\alpha^2 + \beta^2 = 10$, $2\alpha\beta = -6$, d'où $\alpha^2 = 9$, $\beta^2 = 1$, signes opposés. Vérification : $(3 - i)^2 = 9 - 6i - 1 = 8 - 6i$ ✓ ; $(4 + 3i)^2 = 16 + 24i - 9 = 7 + 24i$ ✓.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 22 ★★
*Exo7, fiche « Nombres complexes », exercice 6.*

1. Calculer les racines carrées de $\frac{1 + i}{\sqrt2}$. En déduire les valeurs de $\cos\frac\pi8$ et $\sin\frac\pi8$.
2. Calculer les valeurs de $\cos\frac\pi{12}$ et $\sin\frac\pi{12}$.

> [!success]- Corrigé
> 1. $\frac{1 + i}{\sqrt2} = e^{i\pi/4}$, de racines $\pm e^{i\pi/8}$. Par la méthode algébrique, les racines sont
> $$\pm\left(\tfrac12\sqrt{2 + \sqrt2} + \tfrac i2\sqrt{2 - \sqrt2}\right).$$
> Comme $\cos\frac\pi8 > 0$ : $\cos\frac\pi8 = \frac12\sqrt{2 + \sqrt2}$ et $\sin\frac\pi8 = \frac12\sqrt{2 - \sqrt2}$.
> 2. Même méthode avec $e^{i\pi/6} = \frac{\sqrt3}{2} + \frac i2$ (voir la partie 1) : $\cos\frac\pi{12} = \frac{\sqrt6 + \sqrt2}{4}$, $\sin\frac\pi{12} = \frac{\sqrt6 - \sqrt2}{4}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 23 ★★
*Exo7, fiche « Nombres complexes », exercice 7.*

Résoudre dans $\mathbb{C}$ les équations suivantes :
$$z^2 + z + 1 = 0\ ;\quad z^2 - (1 + 2i)z + i - 1 = 0\ ;\quad z^2 - \sqrt3\,z - i = 0\ ;\quad z^2 - (5 - 14i)z - 2(5i + 12) = 0\ ;$$
$$z^2 - (3 + 4i)z - 1 + 5i = 0\ ;\quad 4z^2 - 2z + 1 = 0\ ;\quad z^4 + 10z^2 + 169 = 0\ ;\quad z^4 + 2z^2 + 4 = 0.$$

> [!tip]- Indication
> Pour les équations de degré 4, pose $Z = z^2$.

> [!success]- Corrigé
> - $z^2 + z + 1 = 0$ : $\frac{-1 \pm i\sqrt3}{2}$ (ce sont $j$ et $j^2 = \bar j$).
> - $z^2 - (1 + 2i)z + i - 1 = 0$ : $\Delta = (1 + 2i)^2 - 4(i - 1) = 1$ ; solutions $1 + i$ et $i$.
> - $z^2 - \sqrt3 z - i = 0$ : $\Delta = 3 + 4i = (2 + i)^2$ ; solutions $\frac{\sqrt3 + 2 + i}{2}$ et $\frac{\sqrt3 - 2 - i}{2}$.
> - $z^2 - (5 - 14i)z - 2(5i + 12) = 0$ : solutions $5 - 12i$ et $-2i$ (somme $5 - 14i$ ✓, produit $(5 - 12i)(-2i) = -24 - 10i$ ✓).
> - $z^2 - (3 + 4i)z - 1 + 5i = 0$ : solutions $2 + 3i$ et $1 + i$ (produit $(2 + 3i)(1 + i) = -1 + 5i$ ✓).
> - $4z^2 - 2z + 1 = 0$ : $\frac{1 \pm i\sqrt3}{4}$.
> - $z^4 + 10z^2 + 169 = 0$ : $Z^2 + 10Z + 169 = 0$ donne $Z = -5 \pm 12i$, dont les racines carrées sont $\pm(2 + 3i)$ et $\pm(2 - 3i)$.
> - $z^4 + 2z^2 + 4 = 0$ : $Z = -1 \pm i\sqrt3 = 2e^{\pm 2i\pi/3}$, donc $z = \pm\sqrt2\,e^{\pm i\pi/3}$, soit $\pm\frac{\sqrt2}{2}(1 + i\sqrt3)$ et $\pm\frac{\sqrt2}{2}(1 - i\sqrt3)$.

> [!warning]- À surveiller
> - Contrôler avec somme et produit des racines : c'est rapide et ça attrape les erreurs.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 24 ★
*Exo7, fiche « Nombres complexes », exercice 8.*

Calculer la somme $S_n = 1 + z + z^2 + \cdots + z^n$.

> [!tip]- Indication
> Calcule $(1 - z)S_n$.

> [!success]- Corrigé
> $(1 - z)S_n = (1 + z + \cdots + z^n) - (z + \cdots + z^{n+1}) = 1 - z^{n+1}$ (télescopage). Donc $S_n = \frac{1 - z^{n+1}}{1 - z}$ si $z \neq 1$, et $S_n = n + 1$ si $z = 1$.

> [!warning]- À surveiller
> - Ne pas oublier le cas $z = 1$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 25 ★★
*Exo7, fiche « Nombres complexes », exercice 9.*

1. Résoudre $z^3 = 1$ et montrer que les racines s'écrivent $1, j, j^2$. Calculer $1 + j + j^2$ et en déduire les racines de $1 + z + z^2 = 0$.
2. Résoudre $z^n = 1$ et montrer que les racines s'écrivent $1, \varepsilon, \ldots, \varepsilon^{n-1}$. En déduire les racines de $1 + z + \cdots + z^{n-1} = 0$. Calculer, pour $p \in \mathbb{N}$, $1 + \varepsilon^p + \varepsilon^{2p} + \cdots + \varepsilon^{(n-1)p}$.

> [!success]- Corrigé
> 1. $z^3 = 1$ impose $|z| = 1$, $z = e^{i\theta}$ avec $3\theta \equiv 0 \pmod{2\pi}$ : $z \in \{1, j, j^2\}$ avec $j = e^{2i\pi/3}$. Somme géométrique : $1 + j + j^2 = \frac{1 - j^3}{1 - j} = 0$. Les racines de $1 + z + z^2$ (degré 2) sont donc $j$ et $j^2$.
> 2. De même $z^n = 1 \iff z = \varepsilon^k$, $k \in ⟦0, n - 1⟧$, avec $\varepsilon = e^{2i\pi/n}$. Pour $z \neq 1$, $1 + z + \cdots + z^{n-1} = \frac{1 - z^n}{1 - z}$ : les $n - 1$ nombres $\varepsilon, \ldots, \varepsilon^{n-1}$ sont racines, et il n'y en a pas d'autre (degré $n - 1$).
> Enfin, si $n$ divise $p$, $\varepsilon^p = 1$ et la somme vaut $n$ ; sinon $\varepsilon^p \neq 1$ et c'est une somme géométrique : $\frac{1 - (\varepsilon^p)^n}{1 - \varepsilon^p} = \frac{1 - (\varepsilon^n)^p}{1 - \varepsilon^p} = 0$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 26 ★★
*Exo7, fiche « Nombres complexes », exercice 10.*

Trouver les racines cubiques de $2 - 2i$ et de $11 + 2i$.

> [!tip]- Indication
> Pour $11 + 2i$, la forme exponentielle n'est pas simple : cherche une racine évidente de la forme $a + ib$ avec $a, b$ entiers petits, puis multiplie par $j$ et $j^2$.

> [!success]- Corrigé
> - $2 - 2i = 2\sqrt2\,e^{-i\pi/4}$ : racines cubiques $\sqrt2\,e^{i\theta}$ avec $\theta \in \left\{-\frac\pi{12}, \frac{7\pi}{12}, \frac{5\pi}{4}\right\}$ (la dernière vaut $-1 - i$).
> - $(-1 - 2i)^3 = (-1 - 2i)^2(-1 - 2i) = (-3 + 4i)(-1 - 2i) = 11 + 2i$. Les trois racines cubiques sont $-1 - 2i$, $(-1 - 2i)j$ et $(-1 - 2i)j^2$, avec $j = e^{2i\pi/3}$.

> [!warning]- À surveiller
> - Si $z_0$ est une racine cubique de $a$, toutes les autres sont $z_0j$ et $z_0j^2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 27 ★★★
*Exo7, fiche « Nombres complexes », exercice 11.*

1. Soient $z_1, z_2, z_3$ trois nombres complexes distincts ayant le même cube. Exprimer $z_2$ et $z_3$ en fonction de $z_1$.
2. Donner, sous forme polaire, les solutions dans $\mathbb{C}$ de $z^6 + (7 - i)z^3 - 8 - 8i = 0$. (Indication : poser $Z = z^3$ ; calculer $(9 + i)^2$.)

> [!success]- Corrigé
> 1. $z_1 \neq 0$ (sinon les trois seraient nuls). Alors $\left(\frac{z_2}{z_1}\right)^3 = \left(\frac{z_3}{z_1}\right)^3 = 1$, et $1, \frac{z_2}{z_1}, \frac{z_3}{z_1}$ sont trois racines cubiques de $1$ distinctes : ce sont $1, j, j^2$. Quitte à échanger $z_2$ et $z_3$ : $z_2 = jz_1$, $z_3 = j^2z_1$.
> 2. $Z = z^3$ vérifie $Z^2 + (7 - i)Z - 8 - 8i = 0$, de discriminant $(7 - i)^2 + 4(8 + 8i) = 80 + 18i = (9 + i)^2$. Donc $Z = \frac{-(7 - i) \pm (9 + i)}{2}$, soit $Z = 1 + i$ ou $Z = -8$.
>    - $z^3 = -8 = (-2)^3$ : $z \in \{-2,\ 2e^{i\pi/3},\ 2e^{-i\pi/3}\}$.
>    - $z^3 = 1 + i = \sqrt2\,e^{i\pi/4}$ : $z \in \{2^{1/6}e^{i\pi/12},\ 2^{1/6}e^{3i\pi/4},\ 2^{1/6}e^{17i\pi/12}\}$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 28 ★★
*Exo7, fiche « Nombres complexes », exercice 12.*

Déterminer l'ensemble des nombres complexes $z$ tels que : 1. $\left|\dfrac{z - 3}{z - 5}\right| = 1$ ; 2. $\left|\dfrac{z - 3}{z - 5}\right| = \dfrac{\sqrt2}{2}$.

> [!tip]- Indication
> Le premier ensemble est une droite, le second un cercle.

> [!success]- Corrigé
> $z = 5$ n'est jamais solution.
> 1. $|z - 3| = |z - 5|$ : les points à égale distance de $3$ et $5$, la **médiatrice** de $[3, 5]$, droite d'équation $x = 4$.
> 2. $|z - 3|^2 = \frac12|z - 5|^2$ ; avec $z = x + iy$ : $2(x - 3)^2 + 2y^2 = (x - 5)^2 + y^2 \iff x^2 - 2x + y^2 = 7 \iff (x - 1)^2 + y^2 = 8$. **Cercle** de centre $1$ et de rayon $2\sqrt2$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 29 ★
*Exo7, fiche « Nombres complexes », exercice 13.*

Montrer que pour $u, v \in \mathbb{C}$, $|u + v|^2 + |u - v|^2 = 2(|u|^2 + |v|^2)$. Donner une interprétation géométrique.

> [!success]- Corrigé
> $|u + v|^2 + |u - v|^2 = (u + v)(\bar u + \bar v) + (u - v)(\bar u - \bar v) = 2u\bar u + 2v\bar v = 2|u|^2 + 2|v|^2$ (les termes croisés $u\bar v + \bar uv$ s'annulent).
> **Identité du parallélogramme** : dans le parallélogramme de sommets $0, u, u + v, v$, la somme des carrés des diagonales ($|u + v|$, $|u - v|$) égale la somme des carrés des quatre côtés.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 30 ★★★
*Exo7, fiche « Nombres complexes », exercice 14.*

Soit $(A_0, A_1, A_2, A_3, A_4)$ un pentagone régulier de centre $O$, inscrit dans le cercle unité, avec $A_0$ d'affixe $1$ et les sommets numérotés dans le sens direct.
1. Donner les affixes $\omega_0, \ldots, \omega_4$ des points $A_0, \ldots, A_4$. Montrer que $\omega_k = \omega_1^k$ pour $0 \leqslant k \leqslant 4$. Montrer que $1 + \omega_1 + \omega_1^2 + \omega_1^3 + \omega_1^4 = 0$.
2. En déduire que $\cos\frac{2\pi}{5}$ est l'une des solutions de l'équation $4z^2 + 2z - 1 = 0$. En déduire la valeur de $\cos\frac{2\pi}{5}$.
3. On considère le point $B$ d'affixe $-1$. Calculer la longueur $BA_2$ en fonction de $\sin\frac\pi{10}$, puis de $\sqrt5$ (on remarquera que $\sin\frac\pi{10} = \cos\frac{2\pi}{5}$).
4. On considère le point $I$ d'affixe $\frac i2$, le cercle $\mathcal{C}$ de centre $I$ de rayon $\frac12$ et enfin le point $J$ d'intersection de $\mathcal{C}$ avec le segment $[BI]$. Calculer la longueur $BI$ puis la longueur $BJ$.
5. *Application* : dessiner un pentagone régulier à la règle et au compas. Expliquer.

> [!success]- Corrigé
> 1. $\omega_k = e^{2ik\pi/5} = \left(e^{2i\pi/5}\right)^k = \omega_1^k$. Comme $\omega_1 \neq 1$ et $\omega_1^5 = 1$ : $\sum_{k=0}^{4}\omega_1^k = \frac{1 - \omega_1^5}{1 - \omega_1} = 0$.
> 2. Partie réelle : $1 + 2\cos\frac{2\pi}{5} + 2\cos\frac{4\pi}{5} = 0$ (car $\omega_4 = \bar\omega_1$, $\omega_3 = \bar\omega_2$). Avec $\cos\frac{4\pi}{5} = 2\cos^2\frac{2\pi}{5} - 1$ : $4\cos^2\frac{2\pi}{5} + 2\cos\frac{2\pi}{5} - 1 = 0$. Les racines de $4z^2 + 2z - 1$ sont $\frac{-1 \pm \sqrt5}{4}$, et $\cos\frac{2\pi}{5} > 0$, donc $\cos\frac{2\pi}{5} = \frac{\sqrt5 - 1}{4}$.
> 3. $BA_2^2 = |\omega_2 + 1|^2 = 2 + 2\cos\frac{4\pi}{5} = 4\cos^2\frac{2\pi}{5}$, donc $BA_2 = 2\cos\frac{2\pi}{5} = 2\sin\frac\pi{10} = \frac{\sqrt5 - 1}{2}$.
> 4. $BI = \left|\frac i2 + 1\right| = \frac{\sqrt5}{2}$ et $BJ = BI - \frac12 = \frac{\sqrt5 - 1}{2}$.
> 5. $BJ = BA_2$ : le cercle de centre $B$ et de rayon $BJ$ coupe le cercle unité en $A_2$ et $A_3$. On reporte ensuite la longueur $A_2A_3$ (le côté) au compas pour obtenir $A_1$, $A_0$, $A_4$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 31 ★★
*Exo7, fiche « Nombres complexes », exercice 15.*

Soit $z$ un nombre complexe de module $\rho$, d'argument $\theta$, et soit $\bar z$ son conjugué. Calculer $(z + \bar z)(z^2 + \bar z^2)\cdots(z^n + \bar z^n)$ en fonction de $\rho$ et $\theta$.

> [!success]- Corrigé
> $z^k + \bar z^k = \rho^k(e^{ik\theta} + e^{-ik\theta}) = 2\rho^k\cos k\theta$. Donc le produit vaut
> $$\prod_{k=1}^{n} 2\rho^k\cos k\theta = 2^n\rho^{1 + 2 + \cdots + n}\prod_{k=1}^{n}\cos k\theta = 2^n\rho^{\frac{n(n+1)}{2}}\prod_{k=1}^{n}\cos k\theta.$$

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 32 ★★
*Exo7, fiche « Nombres complexes », exercice 16.*

En utilisant les nombres complexes, calculer $\cos 5\theta$ et $\sin 5\theta$ en fonction de $\cos\theta$ et $\sin\theta$.

> [!success]- Corrigé
> Avec $c = \cos\theta$, $s = \sin\theta$ et le binôme : $(c + is)^5 = c^5 + 5ic^4s - 10c^3s^2 - 10ic^2s^3 + 5cs^4 + is^5$. Par Moivre, c'est $\cos 5\theta + i\sin 5\theta$ ; en identifiant :
> $$\cos 5\theta = c^5 - 10c^3s^2 + 5cs^4, \qquad \sin 5\theta = 5c^4s - 10c^2s^3 + s^5.$$

> [!warning]- À surveiller
> - Les puissances de $i$ : $i^2 = -1$, $i^3 = -i$, $i^4 = 1$, $i^5 = i$. Une erreur de signe est vite arrivée.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 33 ★★★
*Exo7, fiche « Nombres complexes », exercice 17.*

Soit $\mathbb{Z}[i] = \{a + ib\ ;\ a, b \in \mathbb{Z}\}$.
1. Montrer que si $\alpha$ et $\beta$ sont dans $\mathbb{Z}[i]$, alors $\alpha + \beta$ et $\alpha\beta$ le sont aussi.
2. Trouver les éléments inversibles de $\mathbb{Z}[i]$, c'est-à-dire les $\alpha \in \mathbb{Z}[i]$ tels qu'il existe $\beta \in \mathbb{Z}[i]$ avec $\alpha\beta = 1$.
3. Vérifier que quel que soit $\omega \in \mathbb{C}$, il existe $\alpha \in \mathbb{Z}[i]$ tel que $|\omega - \alpha| < 1$.
4. Montrer qu'il existe sur $\mathbb{Z}[i]$ une division euclidienne : quels que soient $\alpha$ et $\beta \neq 0$ dans $\mathbb{Z}[i]$, il existe $q$ et $r$ dans $\mathbb{Z}[i]$ vérifiant $\alpha = \beta q + r$ avec $|r| < |\beta|$. (Indication : considérer $\frac\alpha\beta$.)

> [!success]- Corrigé
> 1. Avec $\alpha = a + ib$, $\beta = c + id$ : $\alpha + \beta = (a + c) + i(b + d)$ et $\alpha\beta = (ac - bd) + i(ad + bc)$, à parties réelle et imaginaire entières.
> 2. Si $\alpha\beta = 1$, alors $|\alpha|^2|\beta|^2 = 1$ avec $|\alpha|^2 = a^2 + b^2$ et $|\beta|^2$ entiers naturels non nuls : donc $|\alpha|^2 = 1$, soit $\alpha \in \{1, -1, i, -i\}$. Réciproquement, ces quatre nombres sont inversibles ($i \times (-i) = 1$). Les inversibles sont $\pm1$, $\pm i$.
> 3. Avec $\omega = x + iy$, on prend $m$ l'entier le plus proche de $x$ et $n$ le plus proche de $y$ : $|x - m| \leqslant \frac12$, $|y - n| \leqslant \frac12$, donc $|\omega - (m + in)| \leqslant \sqrt{\frac14 + \frac14} = \frac{\sqrt2}{2} < 1$.
> 4. Par 3, il existe $q \in \mathbb{Z}[i]$ tel que $\left|\frac\alpha\beta - q\right| < 1$. Posons $r = \alpha - \beta q \in \mathbb{Z}[i]$ (question 1) : $|r| = |\beta|\left|\frac\alpha\beta - q\right| < |\beta|$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

## Partie 3 — Vers le concours : annales

*Extraits faisables avec ce chapitre. Sujets complets dans le dossier* 20 - Annales PDF.

**CAPES 2019, épreuve 1, problème 1, partie A : rotations et translations du plan** (questions I à IV).

On se place dans un plan euclidien orienté $\mathcal{P}$, muni d'un repère orthonormé direct. Pour $\theta$ non congru à $0$ modulo $2\pi$ et $\Omega \in \mathcal{P}$, la rotation de centre $\Omega$ et d'angle $\theta$ est notée $r_{\Omega,\theta}$ ; la translation de vecteur $\vec u$ est notée $t_{\vec u}$.

### Exercice 34 ★★★ (annale 2019)
1. *(I, question de cours)* L'affixe de $\Omega$ est $\omega$, celle de $\vec u$ est $z_{\vec u}$. Soit $M$ d'affixe $z$. Déterminer l'affixe $z'$ de l'image de $M$ par $t_{\vec u}$, et l'affixe $z''$ de l'image de $M$ par $r_{\Omega,\theta}$.
2. *(II)* Soient $a$ un nombre complexe de module $1$ et $b$ un nombre complexe. On considère l'application $f$ qui à tout point d'affixe $z$ associe le point d'affixe $az + b$.
   - (2.1) Montrer que si $a = 1$, $f$ est une translation dont on précisera le vecteur.
   - (2.2) On suppose $a \neq 1$. Montrer que $f$ possède un unique point fixe $\Omega$, dont on précisera l'affixe $\omega$ ; montrer que l'image de $M$ d'affixe $z$ a pour affixe $a(z - \omega) + \omega$ ; en déduire que $f$ est une rotation dont on précisera le centre et l'angle.
3. *(III)* Soient $a_1, a_2$ de module $1$ et $b_1, b_2$ complexes ; $f_1 : z \mapsto a_1z + b_1$ et $f_2 : z \mapsto a_2z + b_2$. Calculer l'affixe de $f(M)$ pour $f = f_1 \circ f_2$, puis montrer que $f$ est une translation ou une rotation.
4. *(IV)* Soient $r_1$ la rotation de centre d'affixe $1$ et d'angle $\frac\pi2$, et $r_2$ la rotation de centre d'affixe $0$ et d'angle $-\frac\pi2$. Déterminer la nature et les éléments caractéristiques de $r_1 \circ r_2$ et $r_2 \circ r_1$.

> [!tip]- Indications
> 2. Un point fixe vérifie $\omega = a\omega + b$. 3. Applique la question 2 à $f$. 4. Écris $r_1$ et $r_2$ sous la forme $z \mapsto az + b$.

> [!success]- Corrigé
> 1. $z' = z + z_{\vec u}$ et $z'' = \omega + e^{i\theta}(z - \omega)$.
> 2. Si $a = 1$ : $z \mapsto z + b$, translation de vecteur d'affixe $b$. Si $a \neq 1$ : $\omega = a\omega + b \iff \omega = \frac{b}{1 - a}$, unique point fixe. Alors $az + b - \omega = az + b - (a\omega + b) = a(z - \omega)$, donc $f(z) = a(z - \omega) + \omega$. Comme $|a| = 1$, $a = e^{i\theta}$ avec $\theta \not\equiv 0$ (car $a \neq 1$) : par la question 1, $f$ est la rotation de centre $\Omega$ (d'affixe $\frac{b}{1 - a}$) et d'angle $\theta = \arg a$.
> 3. $f(z) = a_1(a_2z + b_2) + b_1 = a_1a_2z + (a_1b_2 + b_1)$, avec $|a_1a_2| = 1$. Par la question 2 : translation si $a_1a_2 = 1$, rotation d'angle $\arg(a_1a_2)$ sinon.
> 4. $r_1(z) = i(z - 1) + 1 = iz + 1 - i$ et $r_2(z) = -iz$. Alors $r_1 \circ r_2(z) = i(-iz) + 1 - i = z + 1 - i$ : **translation** de vecteur d'affixe $1 - i$. Et $r_2 \circ r_1(z) = -i(iz + 1 - i) = z - 1 - i$ : **translation** de vecteur d'affixe $-1 - i$. (Les angles $\frac\pi2$ et $-\frac\pi2$ s'annulent ; $r_1 \circ r_2 \neq r_2 \circ r_1$.)

> [!warning]- À surveiller
> - Une rotation s'écrit $z' - \omega = e^{i\theta}(z - \omega)$ : centre et angle se lisent directement.
> - L'ordre de composition compte : $r_1 \circ r_2$ et $r_2 \circ r_1$ sont deux translations **différentes**.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**CAPES 2018, épreuve 2, problème 2, partie B : polygones réguliers** (questions IX et XIII.1 à 4).

Un polygone $M_0 \ldots M_{n-1}$ ($n \geqslant 3$) est **régulier** s'il existe un point $O$ tel que $OM_0 = \cdots = OM_{n-1}$ et que les angles orientés $(\overrightarrow{OM_0}, \overrightarrow{OM_1}), (\overrightarrow{OM_1}, \overrightarrow{OM_2}), \ldots, (\overrightarrow{OM_{n-1}}, \overrightarrow{OM_0})$ sont tous égaux.

### Exercice 35 ★★★ (annale 2018)
1. *(IX.1)* Résoudre dans $\mathbb{C}$ l'équation $z^n = 1$.
2. *(IX.2)* Montrer que les points d'affixe les solutions de $z^n = 1$ forment un polygone régulier.
3. *(XIII)* On suppose $n = 5$ ; on pose $\omega = e^{2i\pi/5}$ et $\alpha = \omega + \bar\omega$.
   - (3.1) Justifier que $\alpha = 2\cos\frac{2\pi}{5}$.
   - (3.2) Montrer que $1 + \omega + \omega^2 + \omega^3 + \omega^4 = 0$.
   - (3.3) Montrer que $\alpha = \omega + \omega^4$ et que $\alpha^2 = \omega^2 + \omega^3 + 2$.
   - (3.4) En déduire que $-1 + \alpha + \alpha^2 = 0$, puis que $\cos\frac{2\pi}{5} = \frac{-1 + \sqrt5}{4}$.

> [!success]- Corrigé
> 1. $z^n = 1$ impose $|z| = 1$ ; avec $z = e^{i\theta}$ : $n\theta \equiv 0 \pmod{2\pi}$. Solutions : $z_k = e^{2ik\pi/n}$, $k \in ⟦0, n - 1⟧$ ($n$ solutions distinctes).
> 2. Avec $O$ l'origine : $OM_k = |z_k| = 1$ pour tout $k$. L'angle $(\overrightarrow{OM_k}, \overrightarrow{OM_{k+1}})$ a pour mesure $\arg\frac{z_{k+1}}{z_k} = \frac{2\pi}{n}$, et de même $(\overrightarrow{OM_{n-1}}, \overrightarrow{OM_0})$ : $\arg\frac{z_0}{z_{n-1}} = -\frac{2(n-1)\pi}{n} \equiv \frac{2\pi}{n}$. Tous les angles sont égaux : le polygone est régulier.
> 3. 
>    1. $\alpha = \omega + \bar\omega = 2\operatorname{Re}\omega = 2\cos\frac{2\pi}{5}$.
>    2. $\omega \neq 1$ et $\omega^5 = 1$ : $\sum_{k=0}^{4}\omega^k = \frac{1 - \omega^5}{1 - \omega} = 0$.
>    3. $|\omega| = 1$ donc $\bar\omega = \frac1\omega = \frac{\omega^5}{\omega} = \omega^4$, d'où $\alpha = \omega + \omega^4$. Puis $\alpha^2 = \omega^2 + 2\omega^5 + \omega^8 = \omega^2 + 2 + \omega^3$ (car $\omega^5 = 1$ et $\omega^8 = \omega^3$).
>    4. $-1 + \alpha + \alpha^2 = -1 + \omega + \omega^4 + \omega^2 + \omega^3 + 2 = 1 + \omega + \omega^2 + \omega^3 + \omega^4 = 0$. Donc $\alpha$ est racine de $X^2 + X - 1$, de racines $\frac{-1 \pm \sqrt5}{2}$. Comme $\frac{2\pi}{5} \in \left]0, \frac\pi2\right[$, $\alpha = 2\cos\frac{2\pi}{5} > 0$, donc $\alpha = \frac{-1 + \sqrt5}{2}$ et $\cos\frac{2\pi}{5} = \frac{-1 + \sqrt5}{4}$.

> [!warning]- À surveiller
> - Pour choisir entre deux racines, **justifier** le signe ($\cos\frac{2\pi}{5} > 0$).

- [ ] Fait
- [ ] Refait sans regarder (J+3)

**Questions vrai/faux des sessions 2025 et 2026** (épreuve 1, problème 1 : dire si l'assertion est vraie ou fausse et justifier).

### Exercice 36 ★★ (annale 2025)
*CAPES 2025, épreuve 1, problème 1, n° 23.*

Le nombre complexe $e^{\frac{2i\pi}{3}} + e^{-\frac{i\pi}{2}}$ admet $\frac{\pi}{12}$ pour argument.

> [!tip]- Indication
> Factorise par l'angle moitié $e^{i\frac{u + v}{2}}$, puis regarde le **signe** du cosinus.

> [!success]- Corrigé
> **Faux.** Avec $u = \frac{2\pi}{3}$ et $v = -\frac\pi2$ : $\frac{u + v}{2} = \frac{\pi}{12}$ et $\frac{u - v}{2} = \frac{7\pi}{12}$, donc
> $$e^{iu} + e^{iv} = 2\cos\frac{7\pi}{12}\,e^{i\frac{\pi}{12}}.$$
> Or $\cos\frac{7\pi}{12} < 0$ (car $\frac{7\pi}{12} \in \left]\frac\pi2, \pi\right[$) : le module est $-2\cos\frac{7\pi}{12}$ et un argument est $\frac\pi{12} + \pi = \frac{13\pi}{12}$, qui n'est pas congru à $\frac\pi{12}$. Vérification directe : le nombre vaut $-\frac12 + i\left(\frac{\sqrt3}{2} - 1\right)$, de parties réelle et imaginaire **négatives**, donc d'argument dans $\left]-\pi, -\frac\pi2\right[$.

> [!warning]- À surveiller
> - C'est exactement le piège de l'exercice sur $e^{i\theta} + e^{2i\theta}$ : $2\cos(\ldots)$ n'est un module que s'il est positif.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 37 ★ (annale 2026)
*CAPES 2026, épreuve 1, problème 1, n° 20.*

Soit $b \in \mathbb{C}$. On considère la transformation du plan complexe qui au point $M$ d'affixe $z$ associe le point $M'$ d'affixe $z' = -z + b$. Cette transformation est une symétrie centrale.

> [!success]- Corrigé
> **Vrai.** Le point d'affixe $\frac b2$ est fixe, et $z' - \frac b2 = -\left(z - \frac b2\right)$ : c'est la symétrie de centre le point d'affixe $\frac b2$ (rotation d'angle $\pi$). En effet le milieu de $[MM']$ a pour affixe $\frac{z + z'}{2} = \frac b2$ pour tout $z$.

- [ ] Fait
- [ ] Refait sans regarder (J+3)

### Exercice 38 ★ (annale 2026)
*CAPES 2026, épreuve 1, problème 1, n° 21.*

Soient $z$ et $z'$ deux nombres complexes. La contraposée de la proposition « si les nombres $z$ et $z'$ sont réels, alors le produit $zz'$ est réel » est « si le produit $zz'$ n'est pas réel, alors $z$ et $z'$ ne sont pas des nombres réels ».

> [!success]- Corrigé
> **Faux.** La contraposée de « $P \Rightarrow Q$ » est « $\operatorname{non} Q \Rightarrow \operatorname{non} P$ », et $\operatorname{non}(z \in \mathbb{R} \text{ et } z' \in \mathbb{R})$ est « $z \notin \mathbb{R}$ **ou** $z' \notin \mathbb{R}$ ». La contraposée correcte est donc « si $zz'$ n'est pas réel, alors $z$ **ou** $z'$ n'est pas réel ». L'énoncé proposé est d'ailleurs faux : $z = 1$, $z' = i$ donnent $zz' = i \notin \mathbb{R}$ alors que $z$ est réel.

> [!warning]- À surveiller
> - La négation d'un « et » est un « ou » (chapitre 1) : c'est le piège classique des contraposées.

- [ ] Fait
- [ ] Refait sans regarder (J+3)
