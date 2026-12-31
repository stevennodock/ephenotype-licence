# Licence Éphénotype

**Une licence qui voyage avec sa nouveauté et sa preuve datée du chemin de création.**

Une œuvre n'est pas seulement un résultat. C'est aussi un chemin : des essais, des choix, des abandons, des aides. Cette licence attache ce chemin à l'œuvre, le date et permet à chacun de le contrôler. L'outil de vérification est développé pour être utilisé par des agents IA, autant que par des humains.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/01-sombre.svg">
  <img alt="Le chemin d'une œuvre : idée, essais, abandon, choix, sceau daté, puis publication avec sa trace" src="docs/schemas/01-clair.svg" width="100%">
</picture>

*Le génotype est la recette : le problème et le calcul. L'éphénotype est ce chemin, daté et signé. Le phénotype est l'œuvre que l'on reçoit. Les trois voyagent ensemble.*

Projet, version 0.4. Le texte n'a pas été relu par un juriste. [Lire la licence](LICENCE-EPHENOTYPE.md), [English translation](LICENCE-EPHENOTYPE.en.md).

[Le gravage](#gravage) · [Pourquoi Git](#git) · [Public et privé](#donnees) · [Rester ouvert](#ouverture) · [Les versions](#versions) · [Vérifier](#verifier) · [Limites](#limites) · [En pratique](#pratique) · [English](#english)

<a id="gravage"></a>

## Graver, c'est dater et signer une version. L'IA aide, l'auteur décide.

Une IA peut lire le projet, poser les bonnes questions et préparer la trace. Elle ne valide rien à la place de l'auteur, et ne connaît jamais sa phrase secrète.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/02-sombre.svg">
  <img alt="Quatre lignes : l'auteur, l'IA, l'outil et les témoins publics. L'auteur valide les réponses et tape sa phrase secrète ; l'IA questionne et rédige ; l'outil contrôle et scelle ; les témoins publics donnent l'heure" src="docs/schemas/02-clair.svg" width="100%">
</picture>

*Seule une empreinte part vers les témoins : une suite de chiffres qui ne révèle pas le contenu. La phrase secrète reste entre l'auteur et son ordinateur.*

- **Avant : engager sans révéler.** L'auteur peut dater une idée en gardant le texte secret, puis le révéler plus tard. L'empreinte déjà datée montre que les mots n'ont pas changé.
- **Pendant : ne rien enjoliver.** Chaque effet annoncé est marqué comme calculé, constaté, essayé ou seulement visé. Les voies abandonnées restent dans la trace.
- **Après : ne plus toucher.** Une version scellée ne se modifie pas. Une erreur se corrige par une nouvelle version, qui laisse voir l'ancienne.

<a id="git"></a>

## Sans Git, il n'y a pas de chemin à prouver

Git est un carnet de bord pour fichiers. Linus Torvalds l'a créé en 2005 pour que des milliers de personnes puissent écrire ensemble le code de Linux sans se perdre. Il sert aujourd'hui à la plupart des logiciels, et convient aussi bien à un texte, un plan ou un calcul.

À chaque enregistrement, Git note qui, quand et quoi, puis donne à cette version un numéro unique : son **empreinte**. Déposez donc votre travail dans Git **dès le début**, pas le jour de la publication.

### L'empreinte : un chiffre changé, et tout change

Un calcul transforme le contenu en une courte suite de caractères. Le même contenu donne toujours la même empreinte. Elle ne permet pas de lire le contenu, sauf s'il est assez court pour être deviné. Et personne ne sait, en pratique, écrire un autre texte qui aurait la même.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/03-sombre.svg">
  <img alt="Deux phrases qui diffèrent d'un seul chiffre donnent deux empreintes sans ressemblance. La comparaison montre le mot retiré et le mot ajouté" src="docs/schemas/03-clair.svg" width="100%">
</picture>

*Empreintes réelles de ces deux phrases, calculées avec la méthode SHA-256.*

- **Comparer deux versions.** La fonction « diff » affiche les lignes retirées et ajoutées dans un texte. Pour une photo ou un modèle 3D, Git sait qu'il a changé, mais il faut un autre outil pour voir en quoi.
- **Sceller une version.** L'auteur pose une étiquette, le « tag », sur la version choisie et la signe avec sa clé. Modifier ensuite un seul mot donnerait une autre empreinte : le sceau ne correspondrait plus.
- **Faire lire l'histoire à une IA.** Une IA peut parcourir ces versions, résumer ce qui a changé et repérer les tournants. Elle peut se tromper : chaque étape reste là pour vérifier.

### Des versions attachées les unes aux autres

Chaque version contient l'empreinte de celle d'avant. Changer un ancien mot changerait donc toutes les empreintes qui suivent, et cela se verrait.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/04-sombre.svg">
  <img alt="Une chaîne de versions reliées par leurs empreintes ; une contribution part de la chaîne et y revient ; une version falsifiée ne se raccorde plus" src="docs/schemas/04-clair.svg" width="100%">
</picture>

*Un dossier envoyé par messagerie ou un simple PDF peut être daté, mais il ne montre ni les étapes, ni qui a apporté quoi.*

- **Le suivi des versions.** Ce qui a changé, quand, et pourquoi. C'est la matière première de la preuve de nouveauté.
- **Le suivi des contributions.** Chacun est reconnu pour sa part, humaine ou assistée par une IA, y compris sous pseudonyme.
- **Des copies partout.** Chaque copie du dépôt contient toute l'histoire. Aucun hébergeur ne peut la faire disparaître seul.

<a id="donnees"></a>

## Le chemin est public. Votre vie privée ne l'est pas.

Un historique Git ne s'efface pas vraiment une fois copié. Le tri se fait donc **avant** la première publication, sur la version et sur tout son passé.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/05-sombre.svg">
  <img alt="Quatre contrôles laissent passer les données publiques et retiennent les données privées" src="docs/schemas/05-clair.svg" width="100%">
</picture>

*Un contrôle automatique peut manquer un visage ou un nom. Il aide à respecter le RGPD ; il ne remplace ni la relecture par une personne, ni un juriste.*

- **Public ne veut pas dire libre.** Une donnée personnelle publiée reste protégée par la loi. La personne garde ses droits, dont celui de demander son retrait.
- **L'accord du photographe ne suffit pas.** Une photo sous licence libre ne donne pas l'accord de la personne photographiée. Dans le doute, on floute.
- **Le pseudonyme suffit.** La preuve relie l'œuvre à une clé, pas à un état civil. La licence n'exige jamais votre vrai nom.

La version 0.4 permet déjà de réserver ou de retirer une donnée personnelle (articles 4.3 et 5.4). La distinction complète entre données publiques et données privées est proposée pour la version 0.5.

<a id="ouverture"></a>

## Un chemin visible est une arme contre la fermeture abusive

Un système intelligent peut absorber un travail ouvert, en oublier l'origine, puis le revendre fermé. Quand le chemin est public et daté, cette fermeture laisse des traces, et la licence donne une prise pour la contester.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/06-sombre.svg">
  <img alt="Sans trace, une œuvre absorbée par un système fermé perd son origine. Avec la trace, l'origine reste visible et contestable" src="docs/schemas/06-clair.svg" width="100%">
</picture>

*La trace ne force pas la porte d'un système fermé. Elle empêche de prétendre qu'il n'y avait rien avant.*

| La fermeture | Ce que le chemin y oppose | Ce qu'il ne peut pas faire |
| --- | --- | --- |
| **Refermer une version modifiée**, ou la proposer seulement en ligne | La version modifiée reste sous la même protection, avec ses sources et sa trace (articles 5.1 et 6.2) | Agir seule : c'est à l'auteur de faire valoir ses droits |
| **Breveter** ce qui a déjà été publié | Ce qui est public n'est en principe plus brevetable, par personne. L'éphénotype prouve la date et désigne le créateur ([voir ci-dessous](#brevet)) | Compter une idée restée secrète, ni bloquer un brevet sur une amélioration vraiment nouvelle |
| **Entraîner un modèle** et taire la source | L'entraînement est permis à condition de citer publiquement l'œuvre, sa version et sa trace (article 8.2) | Obliger à ouvrir le modèle entier (article 8.3), ni limiter les fouilles que la loi autorise |
| **Faire oublier l'origine** à un modèle | Il est interdit de le modifier dans le but de nier ou d'effacer un fait daté (article 8.4) | Voir à l'intérieur d'un modèle secret : il faut des indices et une comparaison |
| **Fermer le site** qui héberge l'œuvre | Chacun peut garder une copie complète et vérifiable (article 4.5) | Exister sans copies : faites-en |

<a id="brevet"></a>

### Publier ferme la porte du brevet, pas celle de la reconnaissance

Un brevet exige une invention nouvelle. Une fois le projet montré au public, il ne l'est plus : ni un concurrent, ni l'auteur lui-même ne peut en principe le breveter. L'éphénotype prend alors le relais. Il montre **ce qui existait, à quelle date, et sous la signature de qui**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/07-sombre.svg">
  <img alt="Ligne du temps : le créateur travaille et date ses étapes, puis publie. Un brevet demandé ensuite par un tiers se heurte à la publication, et la trace désigne le créateur" src="docs/schemas/07-clair.svg" width="100%">
</picture>

*La preuve n'agit pas seule : il faut la présenter à l'office des brevets ou au juge, qui en apprécie la valeur.*

- **Ce qui revient au créateur.** Ses textes, ses plans, ses calculs et son code lui appartiennent par le droit d'auteur. L'éphénotype aide à prouver qu'ils viennent de lui.
- **Ce qui est partagé.** L'idée technique n'appartient plus à personne. Chacun peut s'en servir, et celui qui prétend l'avoir eue plus tôt doit le prouver à son tour.
- **À décider avant de publier.** Le choix est sans retour. Quelques pays, dont les États-Unis, laissent un an à l'auteur ; l'Europe, sauf rare exception, aucun délai. Si le brevet vous tente, consultez d'abord un spécialiste.

<a id="versions"></a>

## La licence suit son propre principe : elle évolue en public

Une œuvre garde les droits de la version sous laquelle elle a été distribuée. Une nouvelle version peut étendre le socle des libertés, jamais le réduire (articles 9.3 et 9.4).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schemas/08-sombre.svg">
  <img alt="Versions de la licence : 0.2 et 0.3 brouillons, 0.4 publiée le 28 décembre 2026, 0.5 en discussion" src="docs/schemas/08-clair.svg" width="100%">
</picture>

*La version 0.5 n'est pas adoptée. Ses sujets sont indiqués pour que chacun puisse les discuter.*

<a id="verifier"></a>

## Ne nous croyez pas : vérifiez

L'outil rend un résultat lisible par un humain, ou un objet JSON pour un agent IA. Il ne demande ni compte, ni confiance dans l'hébergeur.

```bash
pip install git+https://github.com/stevennodock/ephenotype-licence.git
git clone https://github.com/stevennodock/dirtwing.git
cd dirtwing
git fetch origin refs/notes/horodatage:refs/notes/horodatage
ephenotype verifier . ephen-v0.13.0
ephenotype verifier . ephen-v0.13.0 --format json    # pour un agent
```

Un agent trouve ses règles dans [AGENTS.md](AGENTS.md) : quoi lancer, comment lire le verdict, quand demander l'accord de son utilisateur, et ce qu'il ne doit jamais affirmer.

L'exemple est le [Techno-Dirt](https://github.com/stevennodock/dirtwing), un véhicule à une roue équilibré par une aile. Il est calculé et dessiné, mais **n'a jamais été construit ni essayé**, et sa trace le dit.

<a id="limites"></a>

## Ce que la licence ne prouve pas

- **Ni la vérité, ni la sûreté.** On peut dater une erreur ou un mensonge.
- **Ni la nouveauté face au monde.** « Sa nouveauté » est celle que l'auteur déclare. Elle ne remplace pas une recherche de brevets.
- **Ni l'identité civile.** La signature montre que la même clé a signé, rien de plus.
- **Aucun monopole.** La licence couvre les fichiers et les plans, pas l'idée. [Publier une invention](#brevet) ferme en principe la voie du brevet.

<a id="pratique"></a>

## En pratique

| Fichier | Contenu |
|---|---|
| [`LICENCE-EPHENOTYPE.md`](LICENCE-EPHENOTYPE.md) | Le texte, en français. Il fait foi |
| [`LICENCE-EPHENOTYPE.en.md`](LICENCE-EPHENOTYPE.en.md) | Traduction anglaise, pour information |
| [`docs/index.html`](docs/index.html) | Cette page en version web, à télécharger puis ouvrir dans un navigateur |
| [`AGENTS.md`](AGENTS.md) | Mode d'emploi du vérificateur pour les agents IA |
| `src/ephenotype/` | Le vérificateur |
| `ci/ephenotype.gitlab-ci.yml` | Les mêmes contrôles dans un pipeline GitLab |
| `exemple/` | Un engagement et sa révélation, pour essayer |

Essayer sur l'exemple, depuis une copie de ce dépôt :

```bash
pip install .
ephenotype revelation exemple/engagement.json exemple/revelation.json
```

Refaire le calcul d'une œuvre :

```bash
ephenotype demontrer . --tag <tag> --installer
```

**`demontrer` exécute le code de l'œuvre.** Lisez-le d'abord, ou lancez la commande dans un conteneur jetable.

- **Les dates** s'appuient sur drand, deux autorités RFC 3161 et Bitcoin (OpenTimestamps), interrogés sur des serveurs publics. Une
  date « attestée » repose encore sur une autorité ; « prouvée », sur Bitcoin.
- **Une révélation partielle** est signalée. L'existence d'autres engagements non révélés ne peut pas être détectée.
- **L'outil de l'auteur** (questionnaire, contrôle avant publication, engagement, sceau) n'est pas publié ici. La licence n'en dépend
  pas : tout procédé offrant les mêmes propriétés convient (annexe B).

### Droits sur ce dépôt

- **Le code** du vérificateur, le modèle GitLab et l'exemple : licence MIT ([`LICENSE`](LICENSE)).
- **Le texte** de la Licence Éphénotype : chacun peut le copier et le distribuer sans le modifier. Un texte modifié ne peut pas en
  porter le nom s'il réduit le Socle des libertés (article 9.3).

<a id="english"></a>

## English

A work under the **Ephenotype Licence** travels with dated evidence of how it was made. This repository holds the licence (French
text is authoritative, English translation provided) and a verifier, built for AI agents and humans alike, that trusts neither the
author nor the host. Install with `pip install .`, then run the commands above; add `--format json` for a structured result. It proves
dates, integrity, signature and reproducibility; it does not prove that a work is true, safe or new. The text has not been reviewed by
a lawyer. The code is under the MIT licence; the licence text may be copied and distributed verbatim. `demontrer` runs the work's own
code: use a disposable container.

---

Licence Éphénotype 0.4, projet non relu par un juriste. Le texte français fait foi. Page écrite avec l'aide d'une IA. Une critique, une faille ? [Écrivez-nous](https://github.com/stevennodock/ephenotype-licence/issues).
