# Licence Éphénotype — texte et vérificateur

*English summary below.*

Une œuvre sous **Licence Éphénotype** circule avec la preuve datée du chemin qui l'a produite. Ce dépôt contient le texte de la
licence et de quoi vérifier une œuvre, sans faire confiance à son auteur ni à son hébergeur.

> **Projet v0.4.** Le texte n'a pas été relu par un juriste.

| Fichier | Contenu |
|---|---|
| `LICENCE-EPHENOTYPE.md` | Le texte, en français. Il fait foi |
| `LICENCE-EPHENOTYPE.en.md` | Traduction anglaise, pour information |
| `src/ephenotype/` | Le vérificateur |
| `ci/ephenotype.gitlab-ci.yml` | Les mêmes contrôles dans un pipeline GitLab |
| `exemple/` | Un engagement et sa révélation, pour essayer |

## Essayer

```bash
pip install .
ephenotype revelation exemple/engagement.json exemple/revelation.json
```

## Vérifier une œuvre

```bash
git clone <œuvre> && cd <œuvre>
git fetch origin refs/notes/horodatage:refs/notes/horodatage
ephenotype verifier . ephen-v1.0.0                     # signature, licence, dates, engagements
ephenotype demontrer . --tag ephen-v1.0.0 --installer  # refait le calcul
```

**`demontrer` exécute le code de l'œuvre.** Lisez-le d'abord, ou lancez la commande dans un conteneur jetable.

## Ce que cela prouve, et ne prouve pas

- **Prouvé :** un contenu existait à une date ; il est signé par la clé indiquée ; le calcul redonne le résultat annoncé.
- **Pas prouvé :** que l'œuvre est vraie, sûre ou nouvelle, ni qui est son auteur à l'état civil. On peut dater un mensonge.
- Les dates s'appuient sur drand, deux autorités RFC 3161 et Bitcoin (OpenTimestamps), interrogés sur des serveurs publics. Une
  date « attestée » repose encore sur une autorité ; « prouvée », sur Bitcoin.
- Une révélation partielle est signalée. L'existence d'autres engagements non révélés ne peut pas être détectée.

L'outil de l'auteur (questionnaire, engagement, sceau) n'est pas publié ici. La licence n'en dépend pas : tout procédé offrant les
mêmes propriétés convient (annexe B).

## Statut

- **Le code** du vérificateur, le modèle GitLab et l'exemple : licence MIT (`LICENSE`).
- **Le texte** de la Licence Éphénotype : chacun peut le copier et le distribuer sans le modifier. Un texte modifié ne peut pas en
  porter le nom s'il réduit le Socle des libertés (article 9.3).

## English

A work under the **Ephenotype Licence** travels with dated evidence of how it was made. This repository holds the licence (French
text is authoritative, English translation provided) and a verifier that trusts neither the author nor the host. Install with
`pip install .`, then run the commands above. It proves dates, integrity, signature and reproducibility; it does not prove that a
work is true, safe or new. The code is under the MIT licence; the licence text may be copied and distributed verbatim. `demontrer` runs the work's own code: use a disposable container.
