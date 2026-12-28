# Ephenotype Licence

**Version 0.4 — DRAFT, to be reviewed by a lawyer before any use**
Provisional SPDX identifier: `LicenseRef-Ephenotype-0.4`

**Translation for information. The French version is authoritative (article 16.2).**

> You may use, study, modify and share this work.
> In return, you pass on freedoms that are at least equal, you keep the work attached to the dated
> trace of its making, and you use no model to erase that trace.
>
> *(Summary with no contractual value. Only the articles below are binding.)*

---

## Article 1 — Definitions

**1.1 Genotype.** The precise specification of the problem the Work solves, and the computation of its
solution. It comprises:

  a) **the statement**: the problem, its input data, its constraints and the criterion by which it is
     recognised as solved;
  b) **the code history**: the complete, ordered sequence of its versions, each designated by a
     cryptographic digest that commits to the previous ones;
  c) **the operating scheme**: the steps that lead, in order, to the expected result;
  d) **the reproducible demonstration of the computation**: the code, the environment, the data or
     their digest, the commands and the expected result with its tolerance, so that a third party can
     redo the computation and observe the same result.

Where the Work involves no computation, the first three elements suffice.

**1.2 Ephenotype.** The trace, readable and verifiable by a third party, of the process by which an
Agent produced a given version of the Work from its Genotype, in a given context. It comprises:

  a) **the origin**: the Agent's Proof of Identity, and whether the production is human, artificial or
     mixed;
  b) **the sources**: the works, data and tools from which the version decisively derives, with their
     provenance and licence where known;
  c) **the reasoning**: the choices that led from one version to the next, and the main paths
     discarded;
  d) **the context**: the purpose of the version and its known limits;
  e) **the proof of anteriority**: the Dated Tag of the version.

**1.3 Phenotype.** The Work as distributed, together with its Genotype and its Ephenotype.

**1.4 Time Stamps.** The two bounds that enclose a version in a time window:

  a) **the "not-before"**: a public value, unpredictable before a known time, written into the version
     before its digest is computed. The version cannot have been completed before that time;
  b) **the "not-after"**: the recording of the version's digest in a dated public register, or its
     certification by a third-party time-stamping authority. The version existed at that time at the
     latest.

The window is **proven** when both bounds can be verified without trusting any single authority,
**attested** when the second still relies on a time-stamping third party, **partial** when a bound is
missing, and **altered** when a proof contradicts the version. An altered window amounts to no proof.

**1.5 Dated Tag.** The version name, signed by the Agent, that designates a version bearing its Time
Stamps.

**1.6 Proof of Identity.** What links a version to the Agent who claims it:

  a) **the signature** of the version by a key whose public part appears in the Ephenotype. The Agent
     may remain pseudonymous;
  b) **the act of presence**, optional: a recording, enclosed between two Time Stamps and linked to
     the same key, either because the key signs it or because the key signs a Dated Tag whose
     Ephenotype cites its digest, in which a person answers a challenge that was unpredictable before
     the time of recording. Only its digest is published.

The signature establishes that the key holder claimed the version. The act of presence establishes
that a person answered the challenge within the stated window and that the key holder adopted that
recording. Neither establishes a civil identity.

**1.7 Dated Fact.** The existence of a content, its date, its declared origin or the result of its
reproducible demonstration, where they appear in a Genotype or Ephenotype distributed under the
Licence and their window is proven or attested.

**1.8 Limit of the proof.** The Genotype, the Ephenotype and the Time Stamps establish that something
was stated, computed or produced, how and when. They do not establish that an opinion or a
statement is true. They concern the process and not the person: they require neither civil
identity, nor location, nor private exchanges, nor a full recording of the reasoning.

**1.9 Agent.** Any natural or legal person who produces all or part of a version, alone or with the help
of an automated system. The obligations of the Licence fall on the person who employs the system.

**1.10 Work.** The creation, whether software or not, placed under the Licence, with its Genotype and its
Ephenotype.

**1.11 Derivative Work.** Any creation based on the Work whose making requires, under applicable law,
the authorisation of the rights holder. The mere gathering of independent works on the same medium
is not one.

**1.12 Source Form.** The form most convenient for modifying the Work, with what is needed to build and
install it.

**1.13 Distribution.** Any act making the Work, a Derivative Work or a copy of either available to a
third party.

**1.14 Licensor**: the rights holder who places the Work under the Licence, and any Contributor for
their contributions. **Contributor**: any Agent whose contribution is integrated into the Work with
their consent. **You**: any person exercising a right granted by the Licence.

**1.15 Claim.** The statement, in the Ephenotype, of what a version purports to bring that is new. The
**phenotypic claim** defines the Work as a whole: what it is, the overall means it employs and the
effect sought. The **genotypic claims** state, element by element, the means that lead to it. The
path linking the latter to the former is the operating scheme. Every claimed effect states whether
it is computed, observed, tested in the real world or merely intended.

**1.16 Register.** The public, append-only list, verifiable by all, of works placed under the Licence of
which a version has been entered. Any copy whose chain verifies is equivalent to the original.

**1.17 Proof of Novelty.** The analysis of the path that produced a version: what each step brings that
cannot be deduced from the previous ones, and what the whole brings compared with the works already
in the Register on the same date. It names the state of the Register and the measuring method used,
and holds only relative to them.

## Article 2 — Rights granted

**2.1** The Licensor grants You, free of charge and non-exclusively, worldwide and for the legal term of
protection, for any use, including commercial use, and subject only to article 8, the right to:

  a) use, run and study the Work;
  b) reproduce it, in whole or in part, permanently or temporarily, by any means and on any medium,
     known or unknown today;
  c) perform it and communicate it to the public, by any process, including over networks;
  d) translate, adapt, arrange and modify it, and integrate it into other works;
  e) distribute, rent and lend it, free of charge or for payment.

**2.2** These rights extend, on the same terms, to the *sui generis* database right the Licensor holds
over the Work.

**2.3 Patents.** Each Licensor grants You a free, worldwide, non-exclusive licence over the patent claims
they hold and that their contributions, alone or combined with the Work into which they
contributed them, would necessarily infringe.

**2.4** Each recipient of the Work receives the rights provided by the Licence directly from the Licensor.
You do not have to grant them and may not restrict them.

**2.5** Authors' moral rights, and the exceptions and limitations provided by law, remain intact. No
obligation of the Licence applies to an act that the law permits without authorisation.

## Article 3 — Private use

Subject to article 8.4, using, studying and modifying the Work without Distribution or a remote service
within the meaning of article 6.2 entails no obligation. You then have no trace to keep or
communicate.

## Article 4 — Preservation of the trace

**4.1** Every Distribution of the Work, modified or not, is accompanied by the Genotype and the Ephenotype
You received, or by a stable and free link giving access to them. The Time Stamps and signatures
travel with them.

**4.2** You may not delete, truncate, alter or make unreadable the trace received, nor rewrite a history
already distributed. An error is corrected by an added note that leaves the original entry
visible.

**4.3** By exception, an element may be removed where the law, a court decision, a person's rights over
their personal data or the safety of others require it. The removal is limited to what is
necessary and marked in place, without revealing what was removed.

**4.4** You are not required to reconstruct a trace You did not receive. You then report its absence.

**4.5 Safekeeping copies.** Anyone may archive the Work, its trace and its Time Stamps, and keep copies of
them anywhere, so that no host, authority or third party can make them disappear alone.

## Article 5 — Derivative Works

**5.1 Reciprocity.** You distribute any Derivative Work, as a whole, under this Licence or under a licence
of at least equivalent protection within the meaning of article 10.

**5.2 Extending the trace.** You complete the Genotype and the Ephenotype received for your own
modifications. The level of detail is proportionate to their importance: for a minor modification,
a history entry suffices.

**5.3 Proof of anteriority.** Each version of a Derivative Work that You distribute bears a Dated Tag:

  a) upon Distribution, its window is at least attested;
  b) within thirty days, it is proven or, if the public register is unavailable, attested by two
     time-stamping third parties independent of each other.

One Dated Tag per distributed version suffices. Intermediate steps made offline need not bear one. A
redistribution without modification keeps the original Dated Tag.

**5.4 Reserved elements.** You may withhold an element of the reasoning or context covered by a legitimate
secret, provided You report this reservation and its general reason. The following may not be
reserved: the statement, the reproducible demonstration, the Dated Tag, the human, artificial or
mixed nature of the production, and the existence of sources under licence. Personal or
confidential data needed for the computation may be replaced by its digest and by test data. Before
the first Distribution, the history may be rewritten to protect a person or their pseudonym,
provided this rewriting is reported: its earlier Time Stamps may then be relied upon only by their
holder, on production of the original.

**5.5 Sincerity.** You do not knowingly present a false trace as authentic, in particular by attributing to
an Agent a contribution that is not theirs, by concealing the artificial nature of a production or
by backdating a version. An error made in good faith is not a breach if it is corrected within
thirty days of being reported.

## Article 6 — Access to sources and remote services

**6.1** Every Distribution in a form other than the Source Form is accompanied by the latter, or by an
indication of where it is freely accessible at no charge for as long as You continue the
Distribution.

**6.2** If You allow third parties to interact remotely with a Derivative Work, You give them access, on
the same terms, to its Source Form and its trace. Article 5.3 applies to the version thus put into
service.

## Article 7 — Notices and absence of restriction

**7.1** You keep the copyright notices, the references to the Licence and the disclaimers, and You attach a
copy of the Licence or a link to its text.

**7.2** You impose on recipients no legal condition or technical measure that would deprive them of the
rights granted by the Licence.

**7.3** The Licence grants no right over the Licensor's names and marks, except the use necessary to state
the origin of the Work. You do not suggest that an Agent cited in the Ephenotype endorses your
version.

## Article 8 — Artificial intelligence models

**8.1 Reservation.** The Licensor objects, within the meaning of article L. 122-5-3, III, of the French
Intellectual Property Code and article 4(3) of Directive (EU) 2019/790, to any text and data mining
of the Work outside the terms of the Licence. This reservation does not extend to mining that the
law permits despite the author's objection, in particular for scientific research.

**8.2 Authorisation.** Mining the Work, and using it to train, tune or evaluate a model, are authorised on
the following conditions:

  a) the dataset containing the Work keeps its trace, or a link to it;
  b) the person who makes that dataset, the model or a service based on it available to third parties
     states, in public documentation, the Work, the version used and a link to its trace. This
     statement may appear in a list;
  c) article 8.4 is complied with.

**8.3 Scope.** The Licence does not, by that fact alone, extend article 5.1 to the model, its parameters or
its outputs. An output that reproduces a protected part of the Work remains subject to the whole
Licence.

**8.4 Prohibition on erasing evidence.** The domestication of a model may not serve to hide, mask or erase
evidence. Where the Work has been used to train or tune a model, or is used to modify it, it is
prohibited:

  a) to modify its weights, by training, tuning, editing, merging, unlearning or any other process,
     **with the aim** of making it deny, mask, alter or forget a Dated Fact;
  b) to make available to third parties a model whose weights have been modified **with that effect**,
     even unintentionally, more than thirty days after a documented report;
  c) to obtain the same result, with the same aim, through instructions, filters or any other device
     placed around the model.

**8.5 Remedy.** In case b), the breach is avoided if the model is corrected, withdrawn or accompanied,
wherever it is made available, by a statement that restores the Dated Fact.

**8.6 What remains permitted.** Article 8.4 does not prohibit:

  a) disputing a Dated Fact or the truth of what it states, provided the disputed fact remains visible
     and the dispute is presented as such;
  b) removing data in the cases of article 4.3;
  c) studying erasure or falsification for research or security purposes, without making the resulting
     model available to the public.

## Article 9 — Floor of human freedoms

**9.1** The Licence guarantees every natural person the following freedoms, which form the Floor:

  a) **to use, study, modify and share** the Work, without having to ask permission;
  b) **to know** how the Work came about, and to redo the computation on which it rests;
  c) **to verify and preserve** the evidence, without depending on any host or authority;
  d) **to remain sovereign**: to act under a pseudonym, not to be monitored because of the trace, never
     to be compelled to an act of presence;
  e) **to dispute** a fact and see that dispute preserved beside it;
  f) **not to be deceived** by a model whose evidence has been erased (article 8.4).

**9.2 Interpretation.** In case of doubt as to the meaning of the Licence, the interpretation most
favourable to the Floor prevails.

**9.3 Non-regression.** A later version of the Licence may extend the Floor. It may neither reduce it nor
make its exercise more difficult. A text that reduces it is not a version of the Licence: it may
not bear its name, and no clause permitting the use of a later version may designate it.

**9.4** The rights granted over a version of the Work already distributed may not be withdrawn from anyone
who complies with the Licence, including if the Licensor changes, disappears, assigns their rights
or comes under the control of a third party.

## Article 10 — Licence of at least equivalent protection

**10.1** A licence offers at least equivalent protection if, by its own terms, it:

  a) grants rights as broad as article 2;
  b) imposes trace and dating obligations at least equal to those of articles 4 and 5;
  c) maintains article 6 and the prohibition of article 8.4;
  d) guarantees the whole of the Floor;
  e) in turn imposes this equivalence, without term or exception.

**10.2** Whoever relies on equivalence bears the burden of proving it. They state the licence chosen and
the correspondence, point by point, in the Ephenotype of their version. In case of doubt, this
Licence continues to apply.

## Article 11 — Contributions

Unless stated otherwise, any contribution voluntarily submitted for integration into the Work is placed
under this Licence. The Contributor declares that they hold the necessary rights, signs their
contribution and attaches the trace elements that concern it. The Dated Tag of the version that
integrates the contribution suffices to date it.

## Article 12 — Breach and termination

**12.1** The rights of article 2 are granted only subject to compliance with the Licence. An act carried
out in breach of articles 4 to 8 is unauthorised and may be pursued, in particular, as infringement.

**12.2** In case of breach, your rights end automatically if You do not remedy it within thirty days of
being notified. Compliance within that period maintains your rights. That period does not benefit
anyone who knowingly breached article 5.5 or 8.4.

**12.3** The patent licence of article 2.3 ends if You bring an action alleging that the Work infringes a
patent. A defensive action does not have this effect.

**12.4** The end of your rights does not affect those of persons who received the Work from You and comply
with the Licence.

## Article 13 — Warranty and liability

The Work and its trace are provided free of charge and as is, without warranty of any kind, in
particular as to accuracy, conformity or fitness for a particular purpose. To the full extent
permitted by law, the Licensor is not liable for damage resulting from their use. This article
excludes neither liability for wilful or gross misconduct, nor for bodily injury, nor mandatory
rules, in particular those protecting consumers.

## Article 14 — Governing law and jurisdiction

**14.1 Law.** The Licensor chooses, in the Ephenotype of the first version they distribute under the
Licence, one of the laws of annex D. Failing that, the Licence is governed by French law. This
choice may no longer be changed for a distributed version. Infringement remains subject to the law
of the country for which protection is claimed, where the applicable rule so requires.

**14.2 Courts.** The courts designated by annex D for the chosen law may hear any dispute relating to the
Licence. This jurisdiction is not exclusive: an infringement may be pursued before any other
competent court, in particular where it occurs. The rules protecting consumers remain.

**14.3 Neutral route.** By mutual agreement, the parties may submit their dispute to mediation or
arbitration by the WIPO Arbitration and Mediation Center. No one is compelled to do so.

**14.4 Fallback.** If a law or a final decision durably deprives a freedom of the Floor of effect under the
chosen law, the Licence is governed, for subsequent acts and to the extent this choice is
permitted, by the fallback law of annex D, and its courts may be seised. The author of a Derivative
Work chooses for their own contributions only.

**14.5 No hold.** The choice of a law or a court confers on no State, institution or arbitrator any right of
ownership, control or administration over the Work, its trace or the Licence.

## Article 15 — Claims and Register

**15.1 Option.** No one is required to claim novelty or to enter their work in the Register. The Licence
takes full effect without entry.

**15.2 Conditions.** Whoever claims novelty attaches a Proof of Novelty to a version bearing a Dated Tag,
whose reproducible demonstration succeeds. A measure of novelty without a reproducible result
proves nothing: chance, too, is unpredictable.

**15.3 Scope.** A Claim establishes anteriority among the works of the Register. It creates no exclusive
right over an idea, a process or an object, does not establish novelty with regard to what exists
outside the Register, and restricts no right granted by article 2.

**15.4 Priority and dispute.** Between two Claims concerning the same contribution, the earlier is the one
whose not-after is earlier. Anyone may raise an anteriority, entered or not; it is preserved beside
the disputed Claim.

**15.5 Prior commitment.** An Agent may date a Claim before revealing it, by publishing a digest that
commits to it and bears its Time Stamps. If they reveal it within eighteen months and the
revelation verifies against that digest, the Claim takes, for article 15.4, the date of the
commitment; beyond that, the date of the revelation. They may reveal only part of what they
committed to, provided they report it. As long as the Work is not distributed, no one may demand
the revelation.

## Article 16 — Miscellaneous

**16.1** The Work is governed by the version of the Licence under which You received it. A later version
applies only if the Licensor has expressly so provided, and in compliance with article 9.3.

**16.2** If a clause is deprived of effect, the others remain. The French version is authoritative;
translations help to understand it.

**16.3** Exercising one of the rights of article 2 that require authorisation amounts to acceptance of the
Licence.

---

## Annex A — Notice to place in the Work

```
Copyright (c) [YEAR] [LICENSOR]
SPDX-License-Identifier: LicenseRef-Ephenotype-0.4

[NAME OF THE WORK] is distributed under the Ephenotype Licence, version 0.4.
Licence text: [LINK OR FILE]
Genotype and ephenotype of this version: [LINK OR FILE EPHENOTYPE.yml]
Dated tag: [TAG NAME]
Data mining reserved outside the Licence (art. L. 122-5-3 CPI;
Directive (EU) 2019/790, art. 4(3)). Conditions: article 8 of the Licence.
```

## Annex B — Reference protocol for dating and presence

This protocol satisfies articles 1.4 to 1.6. Any process offering the same properties is suitable: the
Licence depends on no tool and no provider.

| Element | Reference means |
|---|---|
| Not-before | Public randomness of the current drand round (quicknet network, one round every 3 s), written in the commit message: `Pas-avant: drand:<chain> tour=<n> alea=<hex>` |
| Immediate not-after (attested) | RFC 3161 tokens from two independent authorities over the SHA-256 of the commit object |
| Final not-after (proven) | OpenTimestamps proof of the same digest, included in a Bitcoin block |
| Transport of proofs | Git note `refs/notes/horodatage`, pushed with the repository |
| Dated Tag | Signed git tag (`git tag -s`), placed on the commit so stamped |
| Act of presence | `.shortwave` recording: words of the oral challenge drawn from a drand round, light code emitted by a second device (the "vigogne"), digest stamped then cited in `EPHENOTYPE.yml`, which the signed tag covers |
| Proof of Novelty | Compression gain of each commit, then overlap with the fingerprints of the works in the Register |

Anteriority is proven by the not-after. The not-before prevents a version from being prepared in
advance; it does not by itself prove age. It cannot be caught up: a version created offline receives
it at the time of publication.

## Annex C — Declaration of intent (not binding)

This annex expresses a wish. It creates no obligation and limits no right granted.

The authors wish that the Work not be used to reduce the complexity of a person without their consent,
nor to enclose humans in an environment designed to make them predictable. Knowledge is transparent;
people are sovereign.

## Annex D — Laws and courts to choose from

| Code | Law | Courts | Fallback |
|---|---|---|---|
| `FR` (default) | French | those of Paris competent in intellectual property matters | German |
| `DE` | German | the competent German courts | French |
| `CH` | Swiss, excluding its conflict-of-laws rules | the competent Swiss courts | German |
