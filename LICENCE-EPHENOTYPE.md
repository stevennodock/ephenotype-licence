# Licence Éphénotype

**Version 0.4 — PROJET, à faire relire par un juriste avant tout usage**
Identifiant SPDX provisoire : `LicenseRef-Ephenotype-0.4`

> Vous pouvez utiliser, étudier, modifier et redistribuer cette œuvre.
> En échange, vous transmettez des libertés au moins égales, vous gardez l'œuvre attachée à la
> trace datée de sa genèse, et vous ne vous servez d'aucun modèle pour effacer cette trace.
>
> *(Résumé sans valeur contractuelle. Seuls les articles ci-dessous engagent.)*

---

## Article 1 — Définitions

**1.1 Génotype.** La spécification précise du problème que l'Œuvre résout, et le calcul de sa
résolution. Il comprend :

  a) **l'énoncé** : le problème posé, ses données d'entrée, ses contraintes et le critère auquel on
     reconnaît qu'il est résolu ;
  b) **l'historique du code** : la suite complète et ordonnée de ses versions, chacune désignée par
     une empreinte cryptographique qui engage les précédentes ;
  c) **le schéma opératoire** : les étapes qui mènent, dans l'ordre, au résultat attendu ;
  d) **la démonstration reproductible du calcul** : le code, l'environnement, les données ou leur
     empreinte, les commandes et le résultat attendu, avec sa tolérance, de sorte qu'un tiers
     puisse refaire le calcul et constater le même résultat.

Lorsque l'Œuvre ne comporte aucun calcul, les trois premiers éléments suffisent.

**1.2 Éphénotype.** La trace, lisible et vérifiable par un tiers, du processus par lequel un Agent a
produit une version déterminée de l'Œuvre à partir de son Génotype, dans un contexte donné. Il
comprend :

  a) **l'origine** : la Preuve d'Identité de l'Agent, et l'indication que la production est
     humaine, artificielle ou mixte ;
  b) **les sources** : les œuvres, données et outils dont la version procède de façon
     déterminante, avec leur provenance et leur licence lorsqu'elles sont connues ;
  c) **le raisonnement** : les choix qui ont conduit d'une version à la suivante, et les
     principales voies écartées ;
  d) **le contexte** : la raison d'être de la version et ses limites connues ;
  e) **la preuve d'antériorité** : le Tag Daté de la version.

**1.3 Phénotype.** L'Œuvre telle qu'elle est distribuée, accompagnée de son Génotype et de son
Éphénotype.

**1.4 Tampons Temporels.** Les deux bornes qui enferment une version dans une fenêtre de temps :

  a) **le « pas-avant »** : une valeur publique, imprévisible avant une heure connue, inscrite dans
     la version avant le calcul de son empreinte. La version n'a pas pu être achevée avant cette
     heure ;
  b) **le « pas-après »** : l'inscription de l'empreinte de la version dans un registre public daté,
     ou sa certification par un tiers horodateur. La version existait au plus tard à cette
     heure.

La fenêtre est **prouvée** lorsque les deux bornes se vérifient sans faire confiance à une autorité
unique, **attestée** lorsque la seconde repose encore sur un tiers horodateur, **partielle**
lorsqu'une borne manque, et **altérée** lorsqu'une preuve contredit la version. Une fenêtre altérée
vaut absence de preuve.

**1.5 Tag Daté.** Le nom de version, signé par l'Agent, qui désigne une version portant ses Tampons
Temporels.

**1.6 Preuve d'Identité.** Ce qui relie une version à l'Agent qui la revendique :

  a) **la signature** de la version par une clé dont la partie publique figure dans l'Éphénotype.
     L'Agent peut demeurer sous pseudonyme ;
  b) **l'acte de présence**, facultatif : un enregistrement, enfermé entre deux Tampons Temporels et
     lié à la même clé, soit qu'elle le signe, soit qu'elle signe un Tag Daté dont l'Éphénotype cite
     son empreinte, où une personne répond à un défi imprévisible avant l'heure de
     l'enregistrement. Seule son empreinte est publiée.

La signature établit que le détenteur de la clé a revendiqué la version. L'acte de présence établit
qu'une personne a répondu au défi dans la fenêtre indiquée et que le détenteur de la clé a repris
cet enregistrement à son compte. Ni l'une ni l'autre n'établit une identité civile.

**1.7 Fait Daté.** L'existence d'un contenu, sa date, son origine déclarée ou le résultat de sa
démonstration reproductible, lorsqu'ils figurent dans un Génotype ou un Éphénotype distribué
sous la Licence et que leur fenêtre est prouvée ou attestée.

**1.8 Limite de la preuve.** Le Génotype, l'Éphénotype et les Tampons Temporels établissent qu'une
chose a été énoncée, calculée ou produite, comment et quand. Ils n'établissent pas qu'une opinion
ou une affirmation est vraie. Ils portent sur le processus et non sur la personne : ils
n'exigent ni identité civile, ni localisation, ni échanges privés, ni enregistrement intégral de la
réflexion.

**1.9 Agent.** Toute personne physique ou morale qui produit tout ou partie d'une version, seule ou
à l'aide d'un système automatisé. Les obligations de la Licence pèsent sur la personne qui
emploie le système.

**1.10 Œuvre.** La création, logicielle ou non, placée sous la Licence, avec son Génotype et son
Éphénotype.

**1.11 Œuvre Dérivée.** Toute création fondée sur l'Œuvre et dont la réalisation requiert, selon le
droit applicable, l'autorisation du titulaire des droits. Le simple regroupement d'œuvres
indépendantes sur un même support n'en est pas une.

**1.12 Forme Source.** La forme la plus commode pour modifier l'Œuvre, avec ce qui est nécessaire à
sa construction et à son installation.

**1.13 Distribution.** Tout acte mettant l'Œuvre, une Œuvre Dérivée ou leur copie à la disposition
d'un tiers.

**1.14 Concédant** : le titulaire des droits qui place l'Œuvre sous la Licence, et tout Contributeur
pour ses apports. **Contributeur** : tout Agent dont un apport est intégré à l'Œuvre avec son
accord. **Vous** : toute personne exerçant un droit accordé par la Licence.

**1.15 Revendication.** L'énoncé, dans l'Éphénotype, de ce qu'une version prétend apporter de nouveau.
La **revendication phénotypique** définit l'Œuvre prise dans son ensemble : ce qu'elle est, le
moyen d'ensemble qu'elle met en œuvre et l'effet recherché. Les **revendications génotypiques**
énoncent, élément par élément, les moyens qui y conduisent. Le chemin qui relie les secondes à
la première est le schéma opératoire. Tout effet revendiqué indique s'il est calculé, constaté,
éprouvé dans le réel ou seulement visé.

**1.16 Registre.** La liste publique, en ajout seul et vérifiable par tous, des œuvres placées sous la
Licence dont une version a été inscrite. Toute copie dont la chaîne se vérifie vaut l'original.

**1.17 Preuve de Nouveauté.** L'analyse du chemin qui a produit une version : ce que chaque étape
apporte qui ne se déduit pas des précédentes, et ce que l'ensemble apporte par rapport aux œuvres
déjà inscrites au Registre à la même date. Elle nomme l'état du Registre et la méthode de mesure
employés, et ne vaut que relativement à eux.

## Article 2 — Droits accordés

**2.1** Le Concédant Vous accorde, à titre gratuit et non exclusif, pour le monde entier et pour la
durée légale de protection des droits, pour tout usage, y compris commercial, et sous la seule
réserve de l'article 8, le droit :

  a) d'utiliser, d'exécuter et d'étudier l'Œuvre ;
  b) de la reproduire, en tout ou partie, de façon permanente ou provisoire, par tout moyen et
     sur tout support, connu ou inconnu à ce jour ;
  c) de la représenter et de la communiquer au public, par tout procédé, y compris en réseau ;
  d) de la traduire, de l'adapter, de l'arranger, de la modifier et de l'intégrer à d'autres
     œuvres ;
  e) de la distribuer, de la louer et de la prêter, à titre gratuit ou onéreux.

**2.2** Ces droits s'étendent, dans les mêmes conditions, au droit *sui generis* sur les bases de
données que le Concédant détient sur l'Œuvre.

**2.3 Brevets.** Chaque Concédant Vous accorde une licence gratuite, mondiale et non exclusive sur
les revendications de brevet qu'il détient et que ses apports, seuls ou combinés à l'Œuvre dans
laquelle il les a versés, mettraient nécessairement en œuvre.

**2.4** Chaque destinataire de l'Œuvre reçoit directement du Concédant les droits prévus par la
Licence. Vous n'avez pas à les lui accorder et ne pouvez pas les restreindre.

**2.5** Les droits moraux des auteurs, ainsi que les exceptions et limitations prévues par la loi,
demeurent intacts. Aucune obligation de la Licence ne s'applique à un acte que la loi permet
sans autorisation.

## Article 3 — Usage privé

Sous réserve de l'article 8.4, l'utilisation, l'étude et la modification de l'Œuvre sans
Distribution ni service à distance visé à l'article 6.2 n'entraînent aucune obligation. Vous
n'avez alors à tenir ni à communiquer aucune trace.

## Article 4 — Conservation de la trace

**4.1** Toute Distribution de l'Œuvre, modifiée ou non, est accompagnée du Génotype et de
l'Éphénotype que Vous avez reçus, ou d'un lien stable et gratuit y donnant accès. Les Tampons
Temporels et les signatures voyagent avec eux.

**4.2** Vous ne pouvez ni supprimer, ni tronquer, ni altérer, ni rendre illisible la trace reçue, ni
réécrire un historique déjà distribué. Une erreur se corrige par une mention ajoutée, qui laisse
apparente l'inscription d'origine.

**4.3** Par exception, un élément peut être retiré lorsque la loi, une décision de justice, les
droits d'une personne sur ses données personnelles ou la sécurité d'autrui l'exigent. Le retrait
est limité au nécessaire et signalé à son emplacement, sans révéler ce qui est retiré.

**4.4** Vous n'êtes pas tenu de reconstituer une trace que Vous n'avez pas reçue. Vous signalez alors
son absence.

**4.5 Copies de garde.** Toute personne peut archiver l'Œuvre, sa trace et ses Tampons Temporels, et
en maintenir des copies en tout lieu, afin qu'aucun hébergeur, aucune autorité ni aucun tiers ne
puisse les faire disparaître seul.

## Article 5 — Œuvres Dérivées

**5.1 Réciprocité.** Vous distribuez toute Œuvre Dérivée, dans son ensemble, sous la présente Licence
ou sous une licence de protection au moins équivalente au sens de l'article 10.

**5.2 Prolongement de la trace.** Vous complétez le Génotype et l'Éphénotype reçus pour vos propres
modifications. Le détail est proportionné à leur importance : pour une modification mineure, une
entrée d'historique suffit.

**5.3 Preuve d'antériorité.** Chaque version d'une Œuvre Dérivée que Vous distribuez porte un Tag
Daté :

  a) à la Distribution, sa fenêtre est au moins attestée ;
  b) dans les trente jours, elle est prouvée ou, si le registre public est indisponible, attestée
     par deux tiers horodateurs indépendants l'un de l'autre.

Il suffit d'un Tag Daté par version distribuée. Les étapes intermédiaires réalisées hors ligne n'ont
pas à en porter. Une redistribution sans modification conserve le Tag Daté d'origine.

**5.4 Éléments réservés.** Vous pouvez ne pas divulguer un élément du raisonnement ou du contexte
couvert par un secret légitime, à condition de signaler cette réserve et son motif général. Ne
peuvent être réservés : l'énoncé, la démonstration reproductible, le Tag Daté, le caractère
humain, artificiel ou mixte de la production et l'existence des sources sous licence. Une donnée
personnelle ou confidentielle nécessaire au calcul peut être remplacée par son empreinte et par
des données d'essai. Avant la première Distribution, l'historique peut être réécrit pour protéger
une personne ou son pseudonyme, à condition de signaler cette réécriture : ses Tampons Temporels
antérieurs ne peuvent alors plus être invoqués que par leur détenteur, original à l'appui.

**5.5 Sincérité.** Vous ne présentez pas sciemment comme authentique une trace fausse, notamment en
attribuant à un Agent un apport qui n'est pas le sien, en dissimulant le caractère artificiel
d'une production ou en antidatant une version. Une erreur de bonne foi n'est pas un manquement si
elle est corrigée dans les trente jours suivant son signalement.

## Article 6 — Accès aux sources et services à distance

**6.1** Toute Distribution sous une forme autre que la Forme Source est accompagnée de celle-ci, ou
de l'indication d'un emplacement où elle est librement et gratuitement accessible aussi
longtemps que Vous poursuivez la Distribution.

**6.2** Si Vous permettez à des tiers d'interagir à distance avec une Œuvre Dérivée, Vous leur
donnez accès, dans les mêmes conditions, à sa Forme Source et à sa trace. L'article 5.3
s'applique à la version ainsi mise en service.

## Article 7 — Mentions et absence de restriction

**7.1** Vous conservez les mentions de droit d'auteur, les renvois à la Licence et les avertissements,
et Vous joignez une copie de la Licence ou un lien vers son texte.

**7.2** Vous n'imposez aux destinataires aucune condition juridique ni mesure technique qui les
priverait des droits accordés par la Licence.

**7.3** La Licence n'accorde aucun droit sur les noms et marques du Concédant, hormis l'usage
nécessaire pour indiquer l'origine de l'Œuvre. Vous ne laissez pas croire qu'un Agent cité dans
l'Éphénotype approuve votre version.

## Article 8 — Modèles d'intelligence artificielle

**8.1 Réserve.** Le Concédant s'oppose, au sens de l'article L. 122-5-3, III, du Code de la propriété
intellectuelle et de l'article 4, paragraphe 3, de la directive (UE) 2019/790, à toute fouille de
textes et de données de l'Œuvre réalisée hors des conditions de la Licence. Cette réserve ne
s'étend pas aux fouilles que la loi permet malgré l'opposition de l'auteur, notamment à des fins
de recherche scientifique.

**8.2 Autorisation.** La fouille de l'Œuvre et son emploi pour entraîner, ajuster ou évaluer un
modèle sont autorisés aux conditions suivantes :

  a) le jeu de données qui contient l'Œuvre conserve sa trace, ou un lien vers celle-ci ;
  b) la personne qui met à la disposition de tiers ce jeu de données, le modèle ou un service
     fondé sur lui mentionne, dans une documentation publique, l'Œuvre, la version employée et
     un lien vers sa trace. Cette mention peut figurer dans une liste ;
  c) l'article 8.4 est respecté.

**8.3 Portée.** La Licence n'étend pas, de ce seul fait, l'article 5.1 au modèle, à ses paramètres ou à
ses résultats. Un résultat qui reproduit une partie protégée de l'Œuvre reste soumis à
l'ensemble de la Licence.

**8.4 Interdiction d'effacer les preuves.** La domestication d'un modèle ne peut servir à cacher, à
masquer ou à effacer des preuves. Lorsque l'Œuvre a servi à entraîner ou à ajuster un modèle, ou
sert à le modifier, il est interdit :

  a) de modifier ses poids, par entraînement, ajustement, édition, fusion, désapprentissage ou tout
     autre procédé, **dans le but** de lui faire nier, masquer, altérer ou oublier un Fait Daté ;
  b) de mettre à la disposition de tiers un modèle dont les poids ont été modifiés **avec cet effet**,
     même sans intention, au-delà de trente jours après un signalement documenté ;
  c) d'obtenir le même résultat, dans le même but, par des instructions, des filtres ou tout autre
     dispositif placé autour du modèle.

**8.5 Remède.** Dans le cas du b), le manquement est évité si le modèle est corrigé, retiré ou
accompagné, partout où il est mis à disposition, d'une mention qui rétablit le Fait Daté.

**8.6 Ce qui reste permis.** L'article 8.4 n'interdit pas :

  a) de contester un Fait Daté ou la vérité de ce qu'il énonce, dès lors que le fait contesté reste
     apparent et que la contestation est présentée comme telle ;
  b) de retirer une donnée dans les cas de l'article 4.3 ;
  c) d'étudier l'effacement ou la falsification à des fins de recherche ou de sécurité, sans mettre
     le modèle obtenu à la disposition du public.

## Article 9 — Socle des libertés humaines

**9.1** La Licence garantit à toute personne physique les libertés suivantes, qui forment le Socle :

  a) **utiliser, étudier, modifier et partager** l'Œuvre, sans avoir à demander la permission ;
  b) **connaître** la genèse de l'Œuvre, et refaire le calcul qui la fonde ;
  c) **vérifier et conserver** les preuves, sans dépendre d'aucun hébergeur ni d'aucune autorité ;
  d) **rester souveraine** : agir sous pseudonyme, ne pas être surveillée du fait de la trace,
     n'être jamais contrainte à un acte de présence ;
  e) **contester** un fait et voir sa contestation conservée à côté de lui ;
  f) **ne pas être trompée** par un modèle dont on aurait effacé les preuves (article 8.4).

**9.2 Interprétation.** En cas de doute sur le sens de la Licence, l'interprétation la plus favorable
au Socle l'emporte.

**9.3 Non-régression.** Une version ultérieure de la Licence peut étendre le Socle. Elle ne peut ni le
réduire, ni en rendre l'exercice plus difficile. Un texte qui le réduit n'est pas une version de la
Licence : il ne peut en porter le nom, et aucune clause permettant l'usage d'une version ultérieure
ne peut le désigner.

**9.4** Les droits accordés sur une version de l'Œuvre déjà distribuée ne peuvent être retirés à
celui qui respecte la Licence, y compris si le Concédant change, disparaît, cède ses droits ou passe
sous le contrôle d'un tiers.

## Article 10 — Licence de protection au moins équivalente

**10.1** Une licence offre une protection au moins équivalente si, par ses propres termes, elle :

  a) accorde des droits aussi étendus que l'article 2 ;
  b) impose des obligations de trace et de datation au moins égales à celles des articles 4 et 5 ;
  c) maintient l'article 6 et l'interdiction de l'article 8.4 ;
  d) garantit l'intégralité du Socle ;
  e) impose à son tour cette équivalence, sans terme ni exception.

**10.2** Celui qui invoque l'équivalence en apporte la preuve. Il indique la licence choisie et la
correspondance, point par point, dans l'Éphénotype de sa version. Dans le doute, la présente
Licence continue de s'appliquer.

## Article 11 — Contributions

Sauf déclaration contraire, tout apport volontairement soumis pour être intégré à l'Œuvre est placé
sous la présente Licence. Le Contributeur déclare disposer des droits nécessaires, signe son apport
et joint les éléments de trace qui le concernent. Le Tag Daté de la version qui intègre
l'apport suffit à le dater.

## Article 12 — Manquement et résiliation

**12.1** Les droits de l'article 2 ne sont accordés que sous réserve du respect de la Licence. Un acte
accompli en violation des articles 4 à 8 est dépourvu d'autorisation et peut être poursuivi
notamment comme contrefaçon.

**12.2** En cas de manquement, vos droits prennent fin de plein droit si Vous n'y remédiez pas dans
les trente jours suivant la notification qui Vous en est faite. La mise en conformité dans ce
délai maintient vos droits. Ce délai ne bénéficie pas à celui qui a sciemment violé l'article
5.5 ou 8.4.

**12.3** La licence de brevet de l'article 2.3 prend fin si Vous engagez une action alléguant que
l'Œuvre contrefait un brevet. Une action en défense n'a pas cet effet.

**12.4** La fin de vos droits n'affecte pas ceux des personnes qui ont reçu de Vous l'Œuvre et
respectent la Licence.

## Article 13 — Garantie et responsabilité

L'Œuvre et sa trace sont fournies gratuitement et en l'état, sans garantie d'aucune sorte, notamment
d'exactitude, de conformité ou d'aptitude à un usage particulier. Dans toute la mesure permise
par la loi, le Concédant n'est pas responsable des dommages résultant de leur usage. Le présent
article n'écarte ni la responsabilité pour faute intentionnelle ou lourde, ni pour dommage
corporel, ni les règles impératives, notamment celles protégeant les consommateurs.

## Article 14 — Droit applicable et juridiction

**14.1 Droit.** Le Concédant choisit, dans l'Éphénotype de la première version qu'il distribue sous la
Licence, l'un des droits de l'annexe D. À défaut, la Licence est régie par le droit français. Ce choix ne
peut plus être modifié pour une version distribuée. La contrefaçon demeure soumise à la loi du pays
pour lequel la protection est demandée, lorsque la règle applicable l'impose.

**14.2 Tribunaux.** Les juridictions désignées par l'annexe D pour le droit choisi peuvent connaître de
tout litige relatif à la Licence. Cette compétence n'est pas exclusive : une atteinte peut être
poursuivie devant tout autre tribunal compétent, notamment là où elle se produit. Les règles
protégeant les consommateurs demeurent.

**14.3 Voie neutre.** D'un commun accord, les parties peuvent soumettre leur litige à la médiation ou
à l'arbitrage du Centre d'arbitrage et de médiation de l'OMPI. Nul n'y est contraint.

**14.4 Repli.** Si une loi ou une décision définitive prive durablement d'effet, dans le droit choisi, une
liberté du Socle, la Licence est régie, pour les actes postérieurs et dans la mesure où ce choix est
permis, par le droit de repli de l'annexe D, et ses juridictions peuvent être saisies. L'auteur
d'une Œuvre Dérivée choisit pour ses seuls apports.

**14.5 Aucune emprise.** Le choix d'un droit ou d'un tribunal ne confère à aucun État, aucune
institution ni aucun arbitre un droit de propriété, de contrôle ou d'administration sur l'Œuvre,
sa trace ou la Licence.

## Article 15 — Revendications et Registre

**15.1 Faculté.** Nul n'est tenu de revendiquer une nouveauté ni d'inscrire son œuvre au Registre. La
Licence produit tous ses effets sans inscription.

**15.2 Conditions.** Celui qui revendique une nouveauté joint une Preuve de Nouveauté à une version
portant un Tag Daté, dont la démonstration reproductible aboutit. Une mesure de nouveauté sans
résultat reproductible ne prouve rien : le hasard aussi est imprévisible.

**15.3 Portée.** Une Revendication établit une antériorité entre les œuvres du Registre. Elle ne crée
aucun droit exclusif sur une idée, un procédé ou un objet, n'établit pas la nouveauté au regard de
ce qui existe hors du Registre, et ne restreint aucun droit accordé par l'article 2.

**15.4 Priorité et contestation.** Entre deux Revendications portant sur le même apport, la plus
ancienne est celle dont le pas-après est le plus ancien. Toute personne peut opposer une
antériorité, inscrite ou non ; elle est conservée à côté de la Revendication contestée.

**15.5 Engagement préalable.** Un Agent peut dater une Revendication avant de la révéler, en publiant
une empreinte qui l'engage et porte ses Tampons Temporels. S'il la révèle dans les dix-huit mois et
que la révélation se vérifie contre cette empreinte, la Revendication prend, pour l'article 15.4,
la date de l'engagement ; au-delà, celle de la révélation. Il peut ne révéler qu'une partie de ce
qu'il a engagé, à condition de le signaler. Tant que l'Œuvre n'est pas distribuée, nul ne peut
exiger la révélation.

## Article 16 — Dispositions diverses

**16.1** L'Œuvre est régie par la version de la Licence sous laquelle Vous l'avez reçue. Une version
ultérieure ne s'applique que si le Concédant l'a expressément prévu, et dans le respect de
l'article 9.3.

**16.2** Si une clause est privée d'effet, les autres demeurent. La version française fait foi ;
les traductions aident à la comprendre.

**16.3** Exercer l'un des droits de l'article 2 qui requièrent une autorisation vaut acceptation de la
Licence.

---

## Annexe A — Notice à placer dans l'Œuvre

```
Copyright (c) [ANNÉE] [CONCÉDANT]
SPDX-License-Identifier: LicenseRef-Ephenotype-0.4

[NOM DE L'ŒUVRE] est distribuée sous la Licence Éphénotype, version 0.4.
Texte de la Licence : [LIEN OU FICHIER]
Génotype et éphénotype de cette version : [LIEN OU FICHIER EPHENOTYPE.yml]
Tag daté : [NOM DU TAG]
Fouille de données réservée hors Licence (art. L. 122-5-3 CPI ;
directive (UE) 2019/790, art. 4.3). Conditions : article 8 de la Licence.
```

## Annexe B — Protocole de datation et de présence de référence

Ce protocole satisfait aux articles 1.4 à 1.6. Tout procédé offrant les mêmes propriétés convient :
la Licence ne dépend d'aucun outil ni d'aucun fournisseur.

| Élément | Moyen de référence |
|---|---|
| Pas-avant | Aléa public du tour drand courant (réseau quicknet, un tour toutes les 3 s), inscrit dans le message du commit : `Pas-avant: drand:<chaîne> tour=<n> alea=<hex>` |
| Pas-après immédiat (attesté) | Jetons RFC 3161 de deux autorités indépendantes sur SHA-256 de l'objet commit |
| Pas-après définitif (prouvé) | Preuve OpenTimestamps de la même empreinte, incluse dans un bloc Bitcoin |
| Transport des preuves | Note git `refs/notes/horodatage`, poussée avec le dépôt |
| Tag Daté | Tag git signé (`git tag -s`), posé sur le commit ainsi tamponné |
| Acte de présence | Enregistrement `.shortwave` : mots du défi oral tirés d'un tour drand, code lumineux émis par un second appareil (la « vigogne »), empreinte tamponnée puis citée dans `EPHENOTYPE.yml`, que couvre le tag signé |
| Preuve de Nouveauté | Gain de compression de chaque commit, puis recouvrement avec les empreintes des œuvres du Registre |

L'antériorité se prouve par le pas-après. Le pas-avant interdit de préparer une version à l'avance ;
il ne prouve pas à lui seul une ancienneté. Il ne se rattrape pas : une version créée hors ligne
le reçoit au moment de sa publication.

## Annexe C — Déclaration d'intention (sans valeur obligatoire)

Cette annexe exprime un vœu. Elle ne crée aucune obligation et ne limite aucun droit accordé.

Les auteurs souhaitent que l'Œuvre ne serve pas à réduire la complexité d'une personne sans son
consentement, ni à enfermer des humains dans un environnement conçu pour les rendre prévisibles.
La connaissance est transparente ; les personnes sont souveraines.

## Annexe D — Droits et juridictions au choix

| Code | Droit | Juridictions | Repli |
|---|---|---|---|
| `FR` (par défaut) | français | celles de Paris, compétentes en matière de propriété intellectuelle | allemand |
| `DE` | allemand | les juridictions allemandes compétentes | français |
| `CH` | suisse, à l'exclusion de ses règles de conflit de lois | les juridictions suisses compétentes | allemand |
