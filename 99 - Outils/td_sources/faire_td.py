"""Assemble un TD Obsidian : en-tête + exercices d'Ardoise (partie 1) + partie rédigée à la main."""
import re
import sys
from pathlib import Path

COFFRE = Path(r"C:\Users\ingam\Documents\CAPES")
EXOS = COFFRE / "70 - Ardoise" / "exercices"
ICI = Path(__file__).parent


def lire(nom):
    t = (EXOS / nom).read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    sections = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", m.group(2), re.S | re.M))
    return {k: v.strip("\n") for k, v in sections.items()}


def callout(genre, titre, texte):
    lignes = [f"> [!{genre}]- {titre}"]
    for l in texte.strip("\n").split("\n"):
        lignes.append("> " + l if l.strip() else ">")
    return "\n".join(lignes)


def exercice(nom, source=None, etoiles="★"):
    s = lire(nom)
    morceaux = [f"### Exercice @N {etoiles}"]
    enonce = s["Énoncé"]
    if source and not enonce.lstrip().startswith("*"):
        enonce = f"*{source}*\n\n" + enonce
    morceaux.append(enonce)
    if s.get("Corrigé"):
        morceaux.append(callout("success", "Corrigé", s["Corrigé"]))
    if s.get("À surveiller"):
        morceaux.append(callout("warning", "À surveiller", s["À surveiller"]))
    morceaux.append("- [ ] Fait\n- [ ] Refait sans regarder (J+3)")
    return "\n\n".join(morceaux)


def assembler(entete, groupes, principal, sortie):
    corps = [entete.strip()]
    for titre, noms in groupes:
        corps.append(titre)
        for entree in noms:
            corps.append(exercice(*entree))
    corps.append(principal.strip())
    texte = "\n\n".join(corps) + "\n"
    n = 0

    def numero(_):
        nonlocal n
        n += 1
        return str(n)

    texte = re.sub(r"@N", numero, texte)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(texte, encoding="utf-8")
    print(f"{sortie} : {n} exercices")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    chapitre = sys.argv[1]
    config = __import__(f"td_{chapitre}")
    assembler(config.ENTETE, config.GROUPES, (ICI / config.PRINCIPAL).read_text(encoding="utf-8"),
              COFFRE / "75 - TD" / config.FICHIER)
