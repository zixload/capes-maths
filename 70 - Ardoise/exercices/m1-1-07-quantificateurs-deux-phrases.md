---
titre: Quantifier deux phrases, puis les nier
chapitre: 1 · Logique et raisonnements (mini-exercices)
ordre: 7
---
## Énoncé
*Exo7, chapitre 1, mini-exercices du § 1, n° 7.*

Écrire à l'aide des quantificateurs, puis nier :

1. « Pour chaque réel, je peux trouver un entier relatif tel que leur produit soit strictement plus grand que 1. »
2. « Pour tout entier $n$, il existe un unique réel $x$ tel que $\exp(x)$ égale $n$. »

## Corrigé
1. $\forall x \in \mathbb{R}, \ \exists n \in \mathbb{Z}, \ xn > 1$.
   Négation : $\exists x \in \mathbb{R}, \ \forall n \in \mathbb{Z}, \ xn \leq 1$.
   (C'est la négation qui est vraie : $x = 0$ convient, car $0 \times n = 0 \leq 1$ pour tout $n$.)
2. $\forall n \in \mathbb{N}, \ \exists!\, x \in \mathbb{R}, \ \exp(x) = n$.
   « Il existe un unique » se nie en « il n'en existe aucun, ou il en existe au moins deux » :
   $\exists n \in \mathbb{N}, \ \big(\forall x \in \mathbb{R}, \ \exp(x) \neq n\big) \text{ ou } \big(\exists x, x' \in \mathbb{R}, \ x \neq x', \ \exp(x) = \exp(x') = n\big)$.
   (La négation est vraie : pour $n = 0$, aucun réel n'a une exponentielle nulle.)

## À surveiller
- L'ordre des quantificateurs compte : « $\forall x\ \exists n$ » (le $n$ dépend de $x$).
- Nier chaque quantificateur dans l'ordre, puis la propriété : $>$ devient $\leq$.
- $\exists!$ ne se nie pas seulement en « il en existe plusieurs » : il y a deux cas.
