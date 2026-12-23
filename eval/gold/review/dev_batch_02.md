# Gold review: dev_batch_02 (22 questions)

Written by `python eval/gold/migrate.py draft`. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `dev_batch_02.answers.jsonl`, one JSON object per line. The candidate units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the chunks that have
the pattern at the start of a word, ignoring case.

## q45

**Question:** We resell another company's high-risk AI system under our own brand. Are we now treated as its provider?

- v2 note: Art. 25(1)(a): yes, whoever puts their name on it takes on the provider obligations
- expected articles (v2): AIA:art:25
- suggested type: `condition_or_exception`
- regulations: AIA
- evidence `AIA:art:25:1`: "they put their name or trademark on a high-risk AI system already placed on the market or put into service"

**Candidate units (5)**

`AIA:art:25:1`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 1: Any distributor, importer, deployer or other third-party shall be considered to be a provider of a high-risk AI system for the purposes of this Regulation and shall be subject to the obligations of the provider under Article 16, in any of the following circumstances:
> (a) they put their name or trademark on a high-risk AI system already placed on the market or put into service, without prejudice to contractual arrangements stipulating that the obligations are otherwise allocated;
> (b) they make a substantial modification to a high-risk AI system that has already been placed on the market or has already been put into service in such a way that it remains a high-risk AI system pursuant to Article 6;
> (c) they modify the intended purpose of an AI system, including a general-purpose AI system, which has not been classified as high-risk and has already been placed on the market or put into service in such a way that the AI system concerned becomes a high-risk AI system in accordance with Article 6.

`AIA:art:25:2`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 2: Where the circumstances referred to in paragraph 1 occur, the provider that initially placed the AI system on the market or put it into service shall no longer be considered to be a provider of that specific AI system for the purposes of this Regulation. That initial provider shall closely cooperate with new providers and shall make available the necessary information and provide the reasonably expected technical access and other assistance that are required for the fulfilment of the obligations set out in this Regulation, in particular regarding the compliance with the conformity assessment of high-risk AI systems. This paragraph shall not apply in cases where the initial provider has clearly specified that its AI system is not to be changed into a high-risk AI system and therefore does not fall under the obligation to hand over the documentation.

`AIA:art:25:3`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 3: In the case of high-risk AI systems that are safety components of products covered by the Union harmonisation legislation listed in Section A of Annex I, the product manufacturer shall be considered to be the provider of the high-risk AI system, and shall be subject to the obligations under Article 16 under either of the following circumstances:
> (a) the high-risk AI system is placed on the market together with the product under the name or trademark of the product manufacturer;
> (b) the high-risk AI system is put into service under the name or trademark of the product manufacturer after the product has been placed on the market.

`AIA:art:25:4`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 4: The provider of a high-risk AI system and the third party that supplies an AI system, tools, services, components, or processes that are used or integrated in a high-risk AI system shall, by written agreement, specify the necessary information, capabilities, technical access and other assistance based on the generally acknowledged state of the art, in order to enable the provider of the high-risk AI system to fully comply with the obligations set out in this Regulation. This paragraph shall not apply to third parties making accessible to the public tools, services, processes, or components, other than general-purpose AI models, under a free and open-source licence.
> The AI Office may develop and recommend voluntary model terms for contracts between providers of high-risk AI systems and third parties that supply tools, services, components or processes that are used for or integrated into high-risk AI systems. When developing those voluntary model terms, the AI Office shall take into account possible contractual requirements applicable in specific sectors or business cases. The voluntary model terms shall be published and be available free of charge in an easily usable electronic format.

`AIA:art:25:5`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 5: Paragraphs 2 and 3 are without prejudice to the need to observe and protect intellectual property rights, confidential business information and trade secrets in accordance with Union and national law.

**Answer**

```json
{"id": "q45", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q47

**Question:** Can I get my data out of one service in a usable file and move it to a competitor?

- v2 note: Art. 20(1): data portability
- expected articles (v2): GDPR:art:20
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:20:1`: "in a structured, commonly used and machine-readable format"

**Candidate units (4)**

`GDPR:art:20:1`

> GDPR Article 20 Right to data portability, paragraph 1: The data subject shall have the right to receive the personal data concerning him or her, which he or she has provided to a controller, in a structured, commonly used and machine-readable format and have the right to transmit those data to another controller without hindrance from the controller to which the personal data have been provided, where:
> (a) the processing is based on consent pursuant to point (a) of Article 6(1) or point (a) of Article 9(2) or on a contract pursuant to point (b) of Article 6(1); and
> (b) the processing is carried out by automated means.

`GDPR:art:20:2`

> GDPR Article 20 Right to data portability, paragraph 2: In exercising his or her right to data portability pursuant to paragraph 1, the data subject shall have the right to have the personal data transmitted directly from one controller to another, where technically feasible.

`GDPR:art:20:3`

> GDPR Article 20 Right to data portability, paragraph 3: The exercise of the right referred to in paragraph 1 of this Article shall be without prejudice to Article 17. That right shall not apply to processing necessary for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller.

`GDPR:art:20:4`

> GDPR Article 20 Right to data portability, paragraph 4: The right referred to in paragraph 1 shall not adversely affect the rights and freedoms of others.

**Answer**

```json
{"id": "q47", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q49

**Question:** How quickly does a company have to answer when I ask for a copy of my data?

- v2 note: Art. 12(3): one month, extendable by two. Art. 15 gives the right but no time limit, not in expected
- expected articles (v2): GDPR:art:12
- suggested type: `number_deadline_amount`
- regulations: GDPR
- evidence `GDPR:art:12:3`: "without undue delay and in any event within one month of receipt of the request"

**Candidate units (8)**

`GDPR:art:12:1`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 1: The controller shall take appropriate measures to provide any information referred to in Articles 13 and 14 and any communication under Articles 15 to 22 and 34 relating to processing to the data subject in a concise, transparent, intelligible and easily accessible form, using clear and plain language, in particular for any information addressed specifically to a child. The information shall be provided in writing, or by other means, including, where appropriate, by electronic means. When requested by the data subject, the information may be provided orally, provided that the identity of the data subject is proven by other means.

`GDPR:art:12:2`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 2: The controller shall facilitate the exercise of data subject rights under Articles 15 to 22. In the cases referred to in Article 11(2), the controller shall not refuse to act on the request of the data subject for exercising his or her rights under Articles 15 to 22, unless the controller demonstrates that it is not in a position to identify the data subject.

`GDPR:art:12:3`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 3: The controller shall provide information on action taken on a request under Articles 15 to 22 to the data subject without undue delay and in any event within one month of receipt of the request. That period may be extended by two further months where necessary, taking into account the complexity and number of the requests. The controller shall inform the data subject of any such extension within one month of receipt of the request, together with the reasons for the delay. Where the data subject makes the request by electronic form means, the information shall be provided by electronic means where possible, unless otherwise requested by the data subject.

`GDPR:art:12:4`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 4: If the controller does not take action on the request of the data subject, the controller shall inform the data subject without delay and at the latest within one month of receipt of the request of the reasons for not taking action and on the possibility of lodging a complaint with a supervisory authority and seeking a judicial remedy.

`GDPR:art:12:5`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 5: Information provided under Articles 13 and 14 and any communication and any actions taken under Articles 15 to 22 and 34 shall be provided free of charge. Where requests from a data subject are manifestly unfounded or excessive, in particular because of their repetitive character, the controller may either:
> (a) charge a reasonable fee taking into account the administrative costs of providing the information or communication or taking the action requested; or
> (b) refuse to act on the request.
> The controller shall bear the burden of demonstrating the manifestly unfounded or excessive character of the request.

`GDPR:art:12:6`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 6: Without prejudice to Article 11, where the controller has reasonable doubts concerning the identity of the natural person making the request referred to in Articles 15 to 21, the controller may request the provision of additional information necessary to confirm the identity of the data subject.

`GDPR:art:12:7`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 7: The information to be provided to data subjects pursuant to Articles 13 and 14 may be provided in combination with standardised icons in order to give in an easily visible, intelligible and clearly legible manner a meaningful overview of the intended processing. Where the icons are presented electronically they shall be machine-readable.

`GDPR:art:12:8`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 8: The Commission shall be empowered to adopt delegated acts in accordance with Article 92 for the purpose of determining the information to be presented by the icons and the procedures for providing standardised icons.

**Answer**

```json
{"id": "q49", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q51

**Question:** Must a company tell its customers that hackers stole their data if the data was encrypted?

- v2 note: Art. 34(3)(a): not required if the data were unintelligible. Art. 33 concerns the authority, not in expected
- expected articles (v2): GDPR:art:34
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:34:3`: "those that render the personal data unintelligible to any person who is not authorised to access it, such as encryption"

**Candidate units (4)**

`GDPR:art:34:1`

> GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 1: When the personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall communicate the personal data breach to the data subject without undue delay.

`GDPR:art:34:2`

> GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 2: The communication to the data subject referred to in paragraph 1 of this Article shall describe in clear and plain language the nature of the personal data breach and contain at least the information and measures referred to in points (b), (c) and (d) of Article 33(3).

`GDPR:art:34:3`

> GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 3: The communication to the data subject referred to in paragraph 1 shall not be required if any of the following conditions are met:
> (a) the controller has implemented appropriate technical and organisational protection measures, and those measures were applied to the personal data affected by the personal data breach, in particular those that render the personal data unintelligible to any person who is not authorised to access it, such as encryption;
> (b) the controller has taken subsequent measures which ensure that the high risk to the rights and freedoms of data subjects referred to in paragraph 1 is no longer likely to materialise;
> (c) it would involve disproportionate effort. In such a case, there shall instead be a public communication or similar measure whereby the data subjects are informed in an equally effective manner.

`GDPR:art:34:4`

> GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 4: If the controller has not already communicated the personal data breach to the data subject, the supervisory authority, having considered the likelihood of the personal data breach resulting in a high risk, may require it to do so or may decide that any of the conditions referred to in paragraph 3 are met.

**Answer**

```json
{"id": "q51", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q53

**Question:** How often must the PSUR of a class IIb device be updated?

- v2 note: Art. 86(1): at least annually
- expected articles (v2): MDR:art:86
- suggested type: `number_deadline_amount`
- regulations: MDR
- evidence `MDR:art:86:1`: "Manufacturers of class IIb and class III devices shall update the PSUR at least annually"

**Candidate units (3)**

`MDR:art:86:1`

> MDR Article 86 Periodic safety update report, paragraph 1: Manufacturers of class IIa, class IIb and class III devices shall prepare a periodic safety update report (‘PSUR’) for each device and where relevant for each category or group of devices summarising the results and conclusions of the analyses of the post-market surveillance data gathered as a result of the post-market surveillance plan referred to in Article 84 together with a rationale and description of any preventive and corrective actions taken. Throughout the lifetime of the device concerned, that PSUR shall set out:
> (a) the conclusions of the benefit-risk determination;
> (b) the main findings of the PMCF; and
> (c) the volume of sales of the device and an estimate evaluation of the size and other characteristics of the population using the device and, where practicable, the usage frequency of the device.
> Manufacturers of class IIb and class III devices shall update the PSUR at least annually. That PSUR shall, except in the case of custom-made devices, be part of the technical documentation as specified in Annexes II and III.
> Manufacturers of class IIa devices shall update the PSUR when necessary and at least every two years. That PSUR shall, except in the case of custom-made devices, be part of the technical documentation as specified in Annexes II and III.
> For custom-made devices, the PSUR shall be part of the documentation referred to in Section 2 of Annex XIII.

`MDR:art:86:2`

> MDR Article 86 Periodic safety update report, paragraph 2: For class III devices or implantable devices, manufacturers shall submit PSURs by means of the electronic system referred to in Article 92 to the notified body involved in the conformity assessment in accordance with Article 52. The notified body shall review the report and add its evaluation to that electronic system with details of any action taken. Such PSURs and the evaluation by the notified body shall be made available to competent authorities through that electronic system.

`MDR:art:86:3`

> MDR Article 86 Periodic safety update report, paragraph 3: For devices other than those referred to in paragraph 2, manufacturers shall make PSURs available to the notified body involved in the conformity assessment and, upon request, to competent authorities.

**Answer**

```json
{"id": "q53", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q55

**Question:** What may an advert for a medical device not say?

- v2 note: Art. 7(a)-(d)
- expected articles (v2): MDR:art:7
- suggested type: `direct_fact`
- regulations: MDR
- evidence `MDR:art:7`: "ascribing functions and properties to the device which the device does not have"

**Candidate units (1)**

`MDR:art:7`

> MDR Article 7 Claims: In the labelling, instructions for use, making available, putting into service and advertising of devices, it shall be prohibited to use text, names, trademarks, pictures and figurative or other signs that may mislead the user or the patient with regard to the device's intended purpose, safety and performance by:
> (a) ascribing functions and properties to the device which the device does not have;
> (b) creating a false impression regarding treatment or diagnosis, functions or properties which the device does not have;
> (c) failing to inform the user or the patient of a likely risk associated with the use of the device in line with its intended purpose;
> (d) suggesting uses for the device other than those stated to form part of the intended purpose for which the conformity assessment was carried out.

**Answer**

```json
{"id": "q55", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q57

**Question:** What check, declaration and marking does a high-risk AI system used for recruiting need before it can be sold?

- v2 note: Art. 43(2) internal control, Art. 47 declaration, Art. 48 CE marking. Art. 16 only lists the duties, not in expected
- expected articles (v2): AIA:art:43, AIA:art:47, AIA:art:48
- suggested type: `direct_fact`
- regulations: AIA
- evidence `AIA:art:43:2`: "providers shall follow the conformity assessment procedure based on internal control as referred to in Annex VI"
- evidence `AIA:art:47:1`: "The provider shall draw up a written machine readable, physical or electronically signed EU declaration of conformity for each high-risk AI system"
- evidence `AIA:art:48:3`: "The CE marking shall be affixed visibly, legibly and indelibly for high-risk AI systems"

**Candidate units (16)**

`AIA:art:43:1`

> AIA Article 43 Conformity assessment, paragraph 1: For high-risk AI systems listed in point 1 of Annex III, where, in demonstrating the compliance of a high-risk AI system with the requirements set out in Section 2, the provider has applied harmonised standards referred to in Article 40, or, where applicable, common specifications referred to in Article 41, the provider shall opt for one of the following conformity assessment procedures based on:
> (a) the internal control referred to in Annex VI; or
> (b) the assessment of the quality management system and the assessment of the technical documentation, with the involvement of a notified body, referred to in Annex VII.
> In demonstrating the compliance of a high-risk AI system with the requirements set out in Section 2, the provider shall follow the conformity assessment procedure set out in Annex VII where:
> (a) harmonised standards referred to in Article 40 do not exist, and common specifications referred to in Article 41 are not available;
> (b) the provider has not applied, or has applied only part of, the harmonised standard;
> (c) the common specifications referred to in point (a) exist, but the provider has not applied them;
> (d) one or more of the harmonised standards referred to in point (a) has been published with a restriction, and only on the part of the standard that was restricted.
> For the purposes of the conformity assessment procedure referred to in Annex VII, the provider may choose any of the notified bodies. However, where the high-risk AI system is intended to be put into service by law enforcement, immigration or asylum authorities or by Union institutions, bodies, offices or agencies, the market surveillance authority referred to in Article 74(8) or (9), as applicable, shall act as a notified body.

`AIA:art:43:2`

> AIA Article 43 Conformity assessment, paragraph 2: For high-risk AI systems referred to in points 2 to 8 of Annex III, providers shall follow the conformity assessment procedure based on internal control as referred to in Annex VI, which does not provide for the involvement of a notified body.

`AIA:art:43:3`

> AIA Article 43 Conformity assessment, paragraph 3: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, the provider shall follow the relevant conformity assessment procedure as required under those legal acts. The requirements set out in Section 2 of this Chapter shall apply to those high-risk AI systems and shall be part of that assessment. Points 4.3., 4.4., 4.5. and the fifth paragraph of point 4.6 of Annex VII shall also apply.
> For the purposes of that assessment, notified bodies which have been notified under those legal acts shall be entitled to control the conformity of the high-risk AI systems with the requirements set out in Section 2, provided that the compliance of those notified bodies with requirements laid down in Article 31(4), (5), (10) and (11) has been assessed in the context of the notification procedure under those legal acts.
> Where a legal act listed in Section A of Annex I enables the product manufacturer to opt out from a third-party conformity assessment, provided that that manufacturer has applied all harmonised standards covering all the relevant requirements, that manufacturer may use that option only if it has also applied harmonised standards or, where applicable, common specifications referred to in Article 41, covering all requirements set out in Section 2 of this Chapter.

`AIA:art:43:4`

> AIA Article 43 Conformity assessment, paragraph 4: High-risk AI systems that have already been subject to a conformity assessment procedure shall undergo a new conformity assessment procedure in the event of a substantial modification, regardless of whether the modified system is intended to be further distributed or continues to be used by the current deployer.
> For high-risk AI systems that continue to learn after being placed on the market or put into service, changes to the high-risk AI system and its performance that have been pre-determined by the provider at the moment of the initial conformity assessment and are part of the information contained in the technical documentation referred to in point 2(f) of Annex IV, shall not constitute a substantial modification.

`AIA:art:43:5`

> AIA Article 43 Conformity assessment, paragraph 5: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend Annexes VI and VII by updating them in light of technical progress.

`AIA:art:43:6`

> AIA Article 43 Conformity assessment, paragraph 6: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend paragraphs 1 and 2 of this Article in order to subject high-risk AI systems referred to in points 2 to 8 of Annex III to the conformity assessment procedure referred to in Annex VII or parts thereof. The Commission shall adopt such delegated acts taking into account the effectiveness of the conformity assessment procedure based on internal control referred to in Annex VI in preventing or minimising the risks to health and safety and protection of fundamental rights posed by such systems, as well as the availability of adequate capacities and resources among notified bodies.

`AIA:art:47:1`

> AIA Article 47 EU declaration of conformity, paragraph 1: The provider shall draw up a written machine readable, physical or electronically signed EU declaration of conformity for each high-risk AI system, and keep it at the disposal of the national competent authorities for 10 years after the high-risk AI system has been placed on the market or put into service. The EU declaration of conformity shall identify the high-risk AI system for which it has been drawn up. A copy of the EU declaration of conformity shall be submitted to the relevant national competent authorities upon request.

`AIA:art:47:2`

> AIA Article 47 EU declaration of conformity, paragraph 2: The EU declaration of conformity shall state that the high-risk AI system concerned meets the requirements set out in Section 2. The EU declaration of conformity shall contain the information set out in Annex V, and shall be translated into a language that can be easily understood by the national competent authorities of the Member States in which the high-risk AI system is placed on the market or made available.

`AIA:art:47:3`

> AIA Article 47 EU declaration of conformity, paragraph 3: Where high-risk AI systems are subject to other Union harmonisation legislation which also requires an EU declaration of conformity, a single EU declaration of conformity shall be drawn up in respect of all Union law applicable to the high-risk AI system. The declaration shall contain all the information required to identify the Union harmonisation legislation to which the declaration relates.

`AIA:art:47:4`

> AIA Article 47 EU declaration of conformity, paragraph 4: By drawing up the EU declaration of conformity, the provider shall assume responsibility for compliance with the requirements set out in Section 2. The provider shall keep the EU declaration of conformity up-to-date as appropriate.

`AIA:art:47:5`

> AIA Article 47 EU declaration of conformity, paragraph 5: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend Annex V by updating the content of the EU declaration of conformity set out in that Annex, in order to introduce elements that become necessary in light of technical progress.

`AIA:art:48:1`

> AIA Article 48 CE marking, paragraph 1: The CE marking shall be subject to the general principles set out in Article 30 of Regulation (EC) No 765/2008.

`AIA:art:48:2`

> AIA Article 48 CE marking, paragraph 2: For high-risk AI systems provided digitally, a digital CE marking shall be used, only if it can easily be accessed via the interface from which that system is accessed or via an easily accessible machine-readable code or other electronic means.

`AIA:art:48:3`

> AIA Article 48 CE marking, paragraph 3: The CE marking shall be affixed visibly, legibly and indelibly for high-risk AI systems. Where that is not possible or not warranted on account of the nature of the high-risk AI system, it shall be affixed to the packaging or to the accompanying documentation, as appropriate.

`AIA:art:48:4`

> AIA Article 48 CE marking, paragraph 4: Where applicable, the CE marking shall be followed by the identification number of the notified body responsible for the conformity assessment procedures set out in Article 43. The identification number of the notified body shall be affixed by the body itself or, under its instructions, by the provider or by the provider’s authorised representative. The identification number shall also be indicated in any promotional material which mentions that the high-risk AI system fulfils the requirements for CE marking.

`AIA:art:48:5`

> AIA Article 48 CE marking, paragraph 5: Where high-risk AI systems are subject to other Union law which also provides for the affixing of the CE marking, the CE marking shall indicate that the high-risk AI system also fulfil the requirements of that other law.

**Answer**

```json
{"id": "q57", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q59

**Question:** How much training compute makes a GPAI model count as one with systemic risk, and how soon must its provider notify the Commission?

- v2 note: Art. 51(2): the threshold, 10^25 FLOPs (the superscript was fixed in Subplan 13); Art. 52(1): two weeks
- expected articles (v2): AIA:art:51, AIA:art:52
- suggested type: `number_deadline_amount`
- regulations: AIA
- evidence `AIA:art:51:2`: "shall be presumed to have high impact capabilities"
- evidence `AIA:art:52:1`: "the relevant provider shall notify the Commission without delay and in any event within two weeks after that requirement is met"

**Candidate units (9)**

`AIA:art:51:1`

> AIA Article 51 Classification of general-purpose AI models as general-purpose AI models with systemic risk, paragraph 1: A general-purpose AI model shall be classified as a general-purpose AI model with systemic risk if it meets any of the following conditions:
> (a) it has high impact capabilities evaluated on the basis of appropriate technical tools and methodologies, including indicators and benchmarks;
> (b) based on a decision of the Commission, ex officio or following a qualified alert from the scientific panel, it has capabilities or an impact equivalent to those set out in point (a) having regard to the criteria set out in Annex XIII.

`AIA:art:51:2`

> AIA Article 51 Classification of general-purpose AI models as general-purpose AI models with systemic risk, paragraph 2: A general-purpose AI model shall be presumed to have high impact capabilities pursuant to paragraph 1, point (a), when the cumulative amount of computation used for its training measured in floating point operations is greater than 10^25.

`AIA:art:51:3`

> AIA Article 51 Classification of general-purpose AI models as general-purpose AI models with systemic risk, paragraph 3: The Commission shall adopt delegated acts in accordance with Article 97 to amend the thresholds listed in paragraphs 1 and 2 of this Article, as well as to supplement benchmarks and indicators in light of evolving technological developments, such as algorithmic improvements or increased hardware efficiency, when necessary, for these thresholds to reflect the state of the art.

`AIA:art:52:1`

> AIA Article 52 Procedure, paragraph 1: Where a general-purpose AI model meets the condition referred to in Article 51(1), point (a), the relevant provider shall notify the Commission without delay and in any event within two weeks after that requirement is met or it becomes known that it will be met. That notification shall include the information necessary to demonstrate that the relevant requirement has been met. If the Commission becomes aware of a general-purpose AI model presenting systemic risks of which it has not been notified, it may decide to designate it as a model with systemic risk.

`AIA:art:52:2`

> AIA Article 52 Procedure, paragraph 2: The provider of a general-purpose AI model that meets the condition referred to in Article 51(1), point (a), may present, with its notification, sufficiently substantiated arguments to demonstrate that, exceptionally, although it meets that requirement, the general-purpose AI model does not present, due to its specific characteristics, systemic risks and therefore should not be classified as a general-purpose AI model with systemic risk.

`AIA:art:52:3`

> AIA Article 52 Procedure, paragraph 3: Where the Commission concludes that the arguments submitted pursuant to paragraph 2 are not sufficiently substantiated and the relevant provider was not able to demonstrate that the general-purpose AI model does not present, due to its specific characteristics, systemic risks, it shall reject those arguments, and the general-purpose AI model shall be considered to be a general-purpose AI model with systemic risk.

`AIA:art:52:4`

> AIA Article 52 Procedure, paragraph 4: The Commission may designate a general-purpose AI model as presenting systemic risks, ex officio or following a qualified alert from the scientific panel pursuant to Article 90(1), point (a), on the basis of criteria set out in Annex XIII.
> The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend Annex XIII by specifying and updating the criteria set out in that Annex.

`AIA:art:52:5`

> AIA Article 52 Procedure, paragraph 5: Upon a reasoned request of a provider whose model has been designated as a general-purpose AI model with systemic risk pursuant to paragraph 4, the Commission shall take the request into account and may decide to reassess whether the general-purpose AI model can still be considered to present systemic risks on the basis of the criteria set out in Annex XIII. Such a request shall contain objective, detailed and new reasons that have arisen since the designation decision. Providers may request reassessment at the earliest six months after the designation decision. Where the Commission, following its reassessment, decides to maintain the designation as a general-purpose AI model with systemic risk, providers may request reassessment at the earliest six months after that decision.

`AIA:art:52:6`

> AIA Article 52 Procedure, paragraph 6: The Commission shall ensure that a list of general-purpose AI models with systemic risk is published and shall keep that list up to date, without prejudice to the need to observe and protect intellectual property rights and confidential business information or trade secrets in accordance with Union and national law.

**Answer**

```json
{"id": "q59", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q61

**Question:** Who has to enter a high-risk AI system in the EU register, and who can look at the entries?

- v2 note: Art. 49(1)-(3) and 71(4)
- expected articles (v2): AIA:art:49, AIA:art:71
- suggested type: `who_must_do_what`
- regulations: AIA
- evidence `AIA:art:49:1`: "shall register themselves and their system in the EU database referred to in Article 71"
- evidence `AIA:art:71:4`: "shall be accessible and publicly available in a user-friendly manner"

**Candidate units (11)**

`AIA:art:49:1`

> AIA Article 49 Registration, paragraph 1: Before placing on the market or putting into service a high-risk AI system listed in Annex III, with the exception of high-risk AI systems referred to in point 2 of Annex III, the provider or, where applicable, the authorised representative shall register themselves and their system in the EU database referred to in Article 71.

`AIA:art:49:2`

> AIA Article 49 Registration, paragraph 2: Before placing on the market or putting into service an AI system for which the provider has concluded that it is not high-risk according to Article 6(3), that provider or, where applicable, the authorised representative shall register themselves and that system in the EU database referred to in Article 71.

`AIA:art:49:3`

> AIA Article 49 Registration, paragraph 3: Before putting into service or using a high-risk AI system listed in Annex III, with the exception of high-risk AI systems listed in point 2 of Annex III, deployers that are public authorities, Union institutions, bodies, offices or agencies or persons acting on their behalf shall register themselves, select the system and register its use in the EU database referred to in Article 71.

`AIA:art:49:4`

> AIA Article 49 Registration, paragraph 4: For high-risk AI systems referred to in points 1, 6 and 7 of Annex III, in the areas of law enforcement, migration, asylum and border control management, the registration referred to in paragraphs 1, 2 and 3 of this Article shall be in a secure non-public section of the EU database referred to in Article 71 and shall include only the following information, as applicable, referred to in:
> (a) Section A, points 1 to 10, of Annex VIII, with the exception of points 6, 8 and 9;
> (b) Section B, points 1 to 5, and points 8 and 9 of Annex VIII;
> (c) Section C, points 1 to 3, of Annex VIII;
> (d) points 1, 2, 3 and 5, of Annex IX.
> Only the Commission and national authorities referred to in Article 74(8) shall have access to the respective restricted sections of the EU database listed in the first subparagraph of this paragraph.

`AIA:art:49:5`

> AIA Article 49 Registration, paragraph 5: High-risk AI systems referred to in point 2 of Annex III shall be registered at national level.

`AIA:art:71:1`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 1: The Commission shall, in collaboration with the Member States, set up and maintain an EU database containing information referred to in paragraphs 2 and 3 of this Article concerning high-risk AI systems referred to in Article 6(2) which are registered in accordance with Articles 49 and 60 and AI systems that are not considered as high-risk pursuant to Article 6(3) and which are registered in accordance with Article 6(4) and Article 49. When setting the functional specifications of such database, the Commission shall consult the relevant experts, and when updating the functional specifications of such database, the Commission shall consult the Board.

`AIA:art:71:2`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 2: The data listed in Sections A and B of Annex VIII shall be entered into the EU database by the provider or, where applicable, by the authorised representative.

`AIA:art:71:3`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 3: The data listed in Section C of Annex VIII shall be entered into the EU database by the deployer who is, or who acts on behalf of, a public authority, agency or body, in accordance with Article 49(3) and (4).

`AIA:art:71:4`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 4: With the exception of the section referred to in Article 49(4) and Article 60(4), point (c), the information contained in the EU database registered in accordance with Article 49 shall be accessible and publicly available in a user-friendly manner. The information should be easily navigable and machine-readable. The information registered in accordance with Article 60 shall be accessible only to market surveillance authorities and the Commission, unless the prospective provider or provider has given consent for also making the information accessible the public.

`AIA:art:71:5`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 5: The EU database shall contain personal data only in so far as necessary for collecting and processing information in accordance with this Regulation. That information shall include the names and contact details of natural persons who are responsible for registering the system and have the legal authority to represent the provider or the deployer, as applicable.

`AIA:art:71:6`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 6: The Commission shall be the controller of the EU database. It shall make available to providers, prospective providers and deployers adequate technical and administrative support. The EU database shall comply with the applicable accessibility requirements.

**Answer**

```json
{"id": "q61", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q63

**Question:** A company has wrong details about me. Can I have them fixed, and must it tell the others it passed them to?

- v2 note: Art. 16 and 19
- expected articles (v2): GDPR:art:16, GDPR:art:19
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:16`: "the rectification of inaccurate personal data concerning him or her"
- evidence `GDPR:art:19`: "to each recipient to whom the personal data have been disclosed, unless this proves impossible or involves disproportionate effort"

**Candidate units (2)**

`GDPR:art:16`

> GDPR Article 16 Right to rectification: The data subject shall have the right to obtain from the controller without undue delay the rectification of inaccurate personal data concerning him or her. Taking into account the purposes of the processing, the data subject shall have the right to have incomplete personal data completed, including by means of providing a supplementary statement.

`GDPR:art:19`

> GDPR Article 19 Notification obligation regarding rectification or erasure of personal data or restriction of processing: The controller shall communicate any rectification or erasure of personal data or restriction of processing carried out in accordance with Article 16, Article 17(1) and Article 18 to each recipient to whom the personal data have been disclosed, unless this proves impossible or involves disproportionate effort. The controller shall inform the data subject about those recipients if the data subject requests it.

**Answer**

```json
{"id": "q63", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q65

**Question:** When are two companies joint controllers rather than controller and processor, and what must be agreed in each case?

- v2 note: Art. 26(1) and 28(3). The definitions in Art. 4 are not in expected
- expected articles (v2): GDPR:art:26, GDPR:art:28
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:26:1`: "Where two or more controllers jointly determine the purposes and means of processing, they shall be joint controllers"
- evidence `GDPR:art:28:3`: "Processing by a processor shall be governed by a contract or other legal act under Union or Member State law"

**Candidate units (13)**

`GDPR:art:26:1`

> GDPR Article 26 Joint controllers, paragraph 1: Where two or more controllers jointly determine the purposes and means of processing, they shall be joint controllers. They shall in a transparent manner determine their respective responsibilities for compliance with the obligations under this Regulation, in particular as regards the exercising of the rights of the data subject and their respective duties to provide the information referred to in Articles 13 and 14, by means of an arrangement between them unless, and in so far as, the respective responsibilities of the controllers are determined by Union or Member State law to which the controllers are subject. The arrangement may designate a contact point for data subjects.

`GDPR:art:26:2`

> GDPR Article 26 Joint controllers, paragraph 2: The arrangement referred to in paragraph 1 shall duly reflect the respective roles and relationships of the joint controllers vis-à-vis the data subjects. The essence of the arrangement shall be made available to the data subject.

`GDPR:art:26:3`

> GDPR Article 26 Joint controllers, paragraph 3: Irrespective of the terms of the arrangement referred to in paragraph 1, the data subject may exercise his or her rights under this Regulation in respect of and against each of the controllers.

`GDPR:art:28:1`

> GDPR Article 28 Processor, paragraph 1: Where processing is to be carried out on behalf of a controller, the controller shall use only processors providing sufficient guarantees to implement appropriate technical and organisational measures in such a manner that processing will meet the requirements of this Regulation and ensure the protection of the rights of the data subject.

`GDPR:art:28:2`

> GDPR Article 28 Processor, paragraph 2: The processor shall not engage another processor without prior specific or general written authorisation of the controller. In the case of general written authorisation, the processor shall inform the controller of any intended changes concerning the addition or replacement of other processors, thereby giving the controller the opportunity to object to such changes.

`GDPR:art:28:3`

> GDPR Article 28 Processor, paragraph 3: Processing by a processor shall be governed by a contract or other legal act under Union or Member State law, that is binding on the processor with regard to the controller and that sets out the subject-matter and duration of the processing, the nature and purpose of the processing, the type of personal data and categories of data subjects and the obligations and rights of the controller. That contract or other legal act shall stipulate, in particular, that the processor:
> (a) processes the personal data only on documented instructions from the controller, including with regard to transfers of personal data to a third country or an international organisation, unless required to do so by Union or Member State law to which the processor is subject; in such a case, the processor shall inform the controller of that legal requirement before processing, unless that law prohibits such information on important grounds of public interest;
> (b) ensures that persons authorised to process the personal data have committed themselves to confidentiality or are under an appropriate statutory obligation of confidentiality;
> (c) takes all measures required pursuant to Article 32;
> (d) respects the conditions referred to in paragraphs 2 and 4 for engaging another processor;
> (e) taking into account the nature of the processing, assists the controller by appropriate technical and organisational measures, insofar as this is possible, for the fulfilment of the controller's obligation to respond to requests for exercising the data subject's rights laid down in Chapter III;
> (f) assists the controller in ensuring compliance with the obligations pursuant to Articles 32 to 36 taking into account the nature of processing and the information available to the processor;
> (g) at the choice of the controller, deletes or returns all the personal data to the controller after the end of the provision of services relating to processing, and deletes existing copies unless Union or Member State law requires storage of the personal data;
> (h) makes available to the controller all information necessary to demonstrate compliance with the obligations laid down in this Article and allow for and contribute to audits, including inspections, conducted by the controller or another auditor mandated by the controller.
> With regard to point (h) of the first subparagraph, the processor shall immediately inform the controller if, in its opinion, an instruction infringes this Regulation or other Union or Member State data protection provisions.

`GDPR:art:28:4`

> GDPR Article 28 Processor, paragraph 4: Where a processor engages another processor for carrying out specific processing activities on behalf of the controller, the same data protection obligations as set out in the contract or other legal act between the controller and the processor as referred to in paragraph 3 shall be imposed on that other processor by way of a contract or other legal act under Union or Member State law, in particular providing sufficient guarantees to implement appropriate technical and organisational measures in such a manner that the processing will meet the requirements of this Regulation. Where that other processor fails to fulfil its data protection obligations, the initial processor shall remain fully liable to the controller for the performance of that other processor's obligations.

`GDPR:art:28:5`

> GDPR Article 28 Processor, paragraph 5: Adherence of a processor to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate sufficient guarantees as referred to in paragraphs 1 and 4 of this Article.

`GDPR:art:28:6`

> GDPR Article 28 Processor, paragraph 6: Without prejudice to an individual contract between the controller and the processor, the contract or the other legal act referred to in paragraphs 3 and 4 of this Article may be based, in whole or in part, on standard contractual clauses referred to in paragraphs 7 and 8 of this Article, including when they are part of a certification granted to the controller or processor pursuant to Articles 42 and 43.

`GDPR:art:28:7`

> GDPR Article 28 Processor, paragraph 7: The Commission may lay down standard contractual clauses for the matters referred to in paragraph 3 and 4 of this Article and in accordance with the examination procedure referred to in Article 93(2).

`GDPR:art:28:8`

> GDPR Article 28 Processor, paragraph 8: A supervisory authority may adopt standard contractual clauses for the matters referred to in paragraph 3 and 4 of this Article and in accordance with the consistency mechanism referred to in Article 63.

`GDPR:art:28:9`

> GDPR Article 28 Processor, paragraph 9: The contract or the other legal act referred to in paragraphs 3 and 4 shall be in writing, including in electronic form.

`GDPR:art:28:10`

> GDPR Article 28 Processor, paragraph 10: Without prejudice to Articles 82, 83 and 84, if a processor infringes this Regulation by determining the purposes and means of processing, the processor shall be considered to be a controller in respect of that processing.

**Answer**

```json
{"id": "q65", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q67

**Question:** Can children, or adults who cannot consent themselves, take part in a study that tests a medical device?

- v2 note: Art. 65 (minors) and 64 (incapacitated subjects)
- expected articles (v2): MDR:art:64, MDR:art:65
- suggested type: `condition_or_exception`
- regulations: MDR
- evidence `MDR:art:64:1`: "the informed consent of their legally designated representative has been obtained"
- evidence `MDR:art:65`: "the informed consent of their legally designated representative has been obtained"

**Candidate units (3)**

`MDR:art:64:1`

> MDR Article 64 Clinical investigations on incapacitated subjects, paragraph 1: In the case of incapacitated subjects who have not given, or have not refused to give, informed consent before the onset of their incapacity, a clinical investigation may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
> (a) the informed consent of their legally designated representative has been obtained;
> (b) the incapacitated subjects have received the information referred to in Article 63(2) in a way that is adequate in view of their capacity to understand it;
> (c) the explicit wish of an incapacitated subject who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
> (d) no incentives or financial inducements are given to subjects or their legally designated representatives, except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
> (e) the clinical investigation is essential with respect to incapacitated subjects and data of comparable validity cannot be obtained in clinical investigations on persons able to give informed consent, or by other research methods;
> (f) the clinical investigation relates directly to a medical condition from which the subject suffers;
> (g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the incapacitated subject outweighing the risks and burdens involved.

`MDR:art:64:2`

> MDR Article 64 Clinical investigations on incapacitated subjects, paragraph 2: The subject shall as far as possible take part in the informed consent procedure.

`MDR:art:65`

> MDR Article 65 Clinical investigations on minors: A clinical investigation on minors may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
> (a) the informed consent of their legally designated representative has been obtained;
> (b) the minors have received the information referred to in Article 63(2) in a way adapted to their age and mental maturity and from investigators or members of the investigating team who are trained or experienced in working with children;
> (c) the explicit wish of a minor who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
> (d) no incentives or financial inducements are given to the subject or his or her legally designated representative except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
> (e) the clinical investigation is intended to investigate treatments for a medical condition that only occurs in minors or the clinical investigation is essential with respect to minors to validate data obtained in clinical investigations on persons able to give informed consent or by other research methods;
> (f) the clinical investigation either relates directly to a medical condition from which the minor concerned suffers or is of such a nature that it can only be carried out on minors;
> (g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the minor subject outweighing the risks and burdens involved;
> (h) the minor shall take part in the informed consent procedure in a way adapted to his or her age and mental maturity;
> (i) if during a clinical investigation the minor reaches the age of legal competence to give informed consent as defined in national law, his or her express informed consent shall be obtained before that subject can continue to participate in the clinical investigation.

**Answer**

```json
{"id": "q67", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q69

**Question:** We make AI-based medical devices and already run the quality management system the MDR asks for. Do we need a second one for the AI Act?

- v2 note: AIA Art. 17(3): may be integrated; MDR Art. 10(9): the MDR system
- expected articles (v2): AIA:art:17, MDR:art:10
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:17:3`: "may include the aspects listed in paragraph 1 as part of the quality management systems pursuant to that law"
- evidence `MDR:art:10:9`: "shall establish, document, implement, maintain, keep up to date and continually improve a quality management system"

**Candidate units (20)**

`AIA:art:17:1`

> AIA Article 17 Quality management system, paragraph 1: Providers of high-risk AI systems shall put a quality management system in place that ensures compliance with this Regulation. That system shall be documented in a systematic and orderly manner in the form of written policies, procedures and instructions, and shall include at least the following aspects:
> (a) a strategy for regulatory compliance, including compliance with conformity assessment procedures and procedures for the management of modifications to the high-risk AI system;
> (b) techniques, procedures and systematic actions to be used for the design, design control and design verification of the high-risk AI system;
> (c) techniques, procedures and systematic actions to be used for the development, quality control and quality assurance of the high-risk AI system;
> (d) examination, test and validation procedures to be carried out before, during and after the development of the high-risk AI system, and the frequency with which they have to be carried out;
> (e) technical specifications, including standards, to be applied and, where the relevant harmonised standards are not applied in full or do not cover all of the relevant requirements set out in Section 2, the means to be used to ensure that the high-risk AI system complies with those requirements;
> (f) systems and procedures for data management, including data acquisition, data collection, data analysis, data labelling, data storage, data filtration, data mining, data aggregation, data retention and any other operation regarding the data that is performed before and for the purpose of the placing on the market or the putting into service of high-risk AI systems;
> (g) the risk management system referred to in Article 9;
> (h) the setting-up, implementation and maintenance of a post-market monitoring system, in accordance with Article 72;
> (i) procedures related to the reporting of a serious incident in accordance with Article 73;
> (j) the handling of communication with national competent authorities, other relevant authorities, including those providing or supporting the access to data, notified bodies, other operators, customers or other interested parties;
> (k) systems and procedures for record-keeping of all relevant documentation and information;
> (l) resource management, including security-of-supply related measures;
> (m) an accountability framework setting out the responsibilities of the management and other staff with regard to all the aspects listed in this paragraph.

`AIA:art:17:2`

> AIA Article 17 Quality management system, paragraph 2: The implementation of the aspects referred to in paragraph 1 shall be proportionate to the size of the provider’s organisation. Providers shall, in any event, respect the degree of rigour and the level of protection required to ensure the compliance of their high-risk AI systems with this Regulation.

`AIA:art:17:3`

> AIA Article 17 Quality management system, paragraph 3: Providers of high-risk AI systems that are subject to obligations regarding quality management systems or an equivalent function under relevant sectoral Union law may include the aspects listed in paragraph 1 as part of the quality management systems pursuant to that law.

`AIA:art:17:4`

> AIA Article 17 Quality management system, paragraph 4: For providers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law, the obligation to put in place a quality management system, with the exception of paragraph 1, points (g), (h) and (i) of this Article, shall be deemed to be fulfilled by complying with the rules on internal governance arrangements or processes pursuant to the relevant Union financial services law. To that end, any harmonised standards referred to in Article 40 shall be taken into account.

`MDR:art:10:1`

> MDR Article 10 General obligations of manufacturers, paragraph 1: When placing their devices on the market or putting them into service, manufacturers shall ensure that they have been designed and manufactured in accordance with the requirements of this Regulation.

`MDR:art:10:2`

> MDR Article 10 General obligations of manufacturers, paragraph 2: Manufacturers shall establish, document, implement and maintain a system for risk management as described in Section 3 of Annex I.

`MDR:art:10:3`

> MDR Article 10 General obligations of manufacturers, paragraph 3: Manufacturers shall conduct a clinical evaluation in accordance with the requirements set out in Article 61 and Annex XIV, including a PMCF.

`MDR:art:10:4`

> MDR Article 10 General obligations of manufacturers, paragraph 4: Manufacturers of devices other than custom-made devices shall draw up and keep up to date technical documentation for those devices. The technical documentation shall be such as to allow the conformity of the device with the requirements of this Regulation to be assessed. The technical documentation shall include the elements set out in Annexes II and III.
> The Commission is empowered to adopt delegated acts in accordance with Article 115 amending, in the light of technical progress, the Annexes II and III.

`MDR:art:10:5`

> MDR Article 10 General obligations of manufacturers, paragraph 5: Manufacturers of custom-made devices shall draw up, keep up to date and keep available for competent authorities documentation in accordance with Section 2 of Annex XIII.

`MDR:art:10:6`

> MDR Article 10 General obligations of manufacturers, paragraph 6: Where compliance with the applicable requirements has been demonstrated following the applicable conformity assessment procedure, manufacturers of devices, other than custom-made or investigational devices, shall draw up an EU declaration of conformity in accordance with Article 19, and affix the CE marking of conformity in accordance with Article 20.

`MDR:art:10:7`

> MDR Article 10 General obligations of manufacturers, paragraph 7: Manufacturers shall comply with the obligations relating to the UDI system referred to in Article 27 and with the registration obligations referred to in Articles 29 and 31.

`MDR:art:10:8`

> MDR Article 10 General obligations of manufacturers, paragraph 8: Manufacturers shall keep the technical documentation, the EU declaration of conformity and, if applicable, a copy of any relevant certificate, including any amendments and supplements, issued in accordance with Article 56, available for the competent authorities for a period of at least 10 years after the last device covered by the EU declaration of conformity has been placed on the market. In the case of implantable devices, the period shall be at least 15 years after the last device has been placed on the market.
> Upon request by a competent authority, the manufacturer shall, as indicated therein, provide that technical documentation in its entirety or a summary thereof.
> A manufacturer with a registered place of business outside the Union shall, in order to allow its authorised representative to fulfil the tasks mentioned in Article 11(3), ensure that the authorised representative has the necessary documentation permanently available.

`MDR:art:10:9`

> MDR Article 10 General obligations of manufacturers, paragraph 9: Manufacturers shall ensure that procedures are in place to keep series production in conformity with the requirements of this Regulation. Changes in device design or characteristics and changes in the harmonised standards or CS by reference to which the conformity of a device is declared shall be adequately taken into account in a timely manner. Manufacturers of devices, other than investigational devices, shall establish, document, implement, maintain, keep up to date and continually improve a quality management system that shall ensure compliance with this Regulation in the most effective manner and in a manner that is proportionate to the risk class and the type of device.
> The quality management system shall cover all parts and elements of a manufacturer's organisation dealing with the quality of processes, procedures and devices. It shall govern the structure, responsibilities, procedures, processes and management resources required to implement the principles and actions necessary to achieve compliance with the provisions of this Regulation.
> The quality management system shall address at least the following aspects:
> (a) a strategy for regulatory compliance, including compliance with conformity assessment procedures and procedures for management of modifications to the devices covered by the system;
> (b) identification of applicable general safety and performance requirements and exploration of options to address those requirements;
> (c) responsibility of the management;
> (d) resource management, including selection and control of suppliers and sub-contractors;
> (e) risk management as set out in in Section 3 of Annex I;
> (f) clinical evaluation in accordance with Article 61 and Annex XIV, including PMCF;
> (g) product realisation, including planning, design, development, production and service provision;
> (h) verification of the UDI assignments made in accordance with Article 27(3) to all relevant devices and ensuring consistency and validity of information provided in accordance with Article 29;
> (i) setting-up, implementation and maintenance of a post-market surveillance system, in accordance with Article 83;
> (j) handling communication with competent authorities, notified bodies, other economic operators, customers and/or other stakeholders;
> (k) processes for reporting of serious incidents and field safety corrective actions in the context of vigilance;
> (l) management of corrective and preventive actions and verification of their effectiveness;
> (m) processes for monitoring and measurement of output, data analysis and product improvement.

`MDR:art:10:10`

> MDR Article 10 General obligations of manufacturers, paragraph 10: Manufacturers of devices shall implement and keep up to date the post-market surveillance system in accordance with Article 83.

`MDR:art:10:11`

> MDR Article 10 General obligations of manufacturers, paragraph 11: Manufacturers shall ensure that the device is accompanied by the information set out in Section 23 of Annex I in an official Union language(s) determined by the Member State in which the device is made available to the user or patient. The particulars on the label shall be indelible, easily legible and clearly comprehensible to the intended user or patient.

`MDR:art:10:12`

> MDR Article 10 General obligations of manufacturers, paragraph 12: Manufacturers who consider or have reason to believe that a device which they have placed on the market or put into service is not in conformity with this Regulation shall immediately take the necessary corrective action to bring that device into conformity, to withdraw it or to recall it, as appropriate. They shall inform the distributors of the device in question and, where applicable, the authorised representative and importers accordingly.
> Where the device presents a serious risk, manufacturers shall immediately inform the competent authorities of the Member States in which they made the device available and, where applicable, the notified body that issued a certificate for the device in accordance with Article 56, in particular, of the non-compliance and of any corrective action taken.

`MDR:art:10:13`

> MDR Article 10 General obligations of manufacturers, paragraph 13: Manufacturers shall have a system for recording and reporting of incidents and field safety corrective actions as described in Articles 87 and 88.

`MDR:art:10:14`

> MDR Article 10 General obligations of manufacturers, paragraph 14: Manufacturers shall, upon request by a competent authority, provide it with all the information and documentation necessary to demonstrate the conformity of the device, in an official Union language determined by the Member State concerned. The competent authority of the Member State in which the manufacturer has its registered place of business may require that the manufacturer provide samples of the device free of charge or, where that is impracticable, grant access to the device. Manufacturers shall cooperate with a competent authority, at its request, on any corrective action taken to eliminate or, if that is not possible, mitigate the risks posed by devices which they have placed on the market or put into service.
> If the manufacturer fails to cooperate or the information and documentation provided is incomplete or incorrect, the competent authority may, in order to ensure the protection of public health and patient safety, take all appropriate measures to prohibit or restrict the device's being made available on its national market, to withdraw the device from that market or to recall it until the manufacturer cooperates or provides complete and correct information.
> If a competent authority considers or has reason to believe that a device has caused damage, it shall, upon request, facilitate the provision of the information and documentation referred to in the first subparagraph to the potentially injured patient or user and, as appropriate, the patient's or user's successor in title, the patient's or user's health insurance company or other third parties affected by the damage caused to the patient or user, without prejudice to data protection rules and, unless there is an overriding public interest in disclosure, without prejudice to the protection of intellectual property rights.
> The competent authority need not comply with the obligation laid down in the third subparagraph where disclosure of the information and documentation referred to in the first subparagraph is ordinarily dealt with in the context of legal proceedings.

`MDR:art:10:15`

> MDR Article 10 General obligations of manufacturers, paragraph 15: Where manufacturers have their devices designed or manufactured by another legal or natural person the information on the identity of that person shall be part of the information to be submitted in accordance with Article 30(1).

`MDR:art:10:16`

> MDR Article 10 General obligations of manufacturers, paragraph 16: Natural or legal persons may claim compensation for damage caused by a defective device in accordance with applicable Union and national law.
> Manufacturers shall, in a manner that is proportionate to the risk class, type of device and the size of the enterprise, have measures in place to provide sufficient financial coverage in respect of their potential liability under Directive 85/374/EEC, without prejudice to more protective measures under national law.

**Answer**

```json
{"id": "q69", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q71

**Question:** Which can cost a company more: breaking the deployer duties of the AI Act or the basic data protection principles of the GDPR?

- v2 note: AIA Art. 99(4)(e): 15M / 3 %; GDPR Art. 83(5)(a): 20M / 4 %
- expected articles (v2): AIA:art:99, GDPR:art:83
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:99:4`: "administrative fines of up to EUR 15 000 000 or, if the offender is an undertaking, up to 3 % of its total worldwide annual turnover"
- evidence `GDPR:art:83:5`: "administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 %"

**Candidate units (20)**

`AIA:art:99:1`

> AIA Article 99 Penalties, paragraph 1: In accordance with the terms and conditions laid down in this Regulation, Member States shall lay down the rules on penalties and other enforcement measures, which may also include warnings and non-monetary measures, applicable to infringements of this Regulation by operators, and shall take all measures necessary to ensure that they are properly and effectively implemented, thereby taking into account the guidelines issued by the Commission pursuant to Article 96. The penalties provided for shall be effective, proportionate and dissuasive. They shall take into account the interests of SMEs, including start-ups, and their economic viability.

`AIA:art:99:2`

> AIA Article 99 Penalties, paragraph 2: The Member States shall, without delay and at the latest by the date of entry into application, notify the Commission of the rules on penalties and of other enforcement measures referred to in paragraph 1, and shall notify it, without delay, of any subsequent amendment to them.

`AIA:art:99:3`

> AIA Article 99 Penalties, paragraph 3: Non-compliance with the prohibition of the AI practices referred to in Article 5 shall be subject to administrative fines of up to EUR 35 000 000 or, if the offender is an undertaking, up to 7 % of its total worldwide annual turnover for the preceding financial year, whichever is higher.

`AIA:art:99:4`

> AIA Article 99 Penalties, paragraph 4: Non-compliance with any of the following provisions related to operators or notified bodies, other than those laid down in Articles 5, shall be subject to administrative fines of up to EUR 15 000 000 or, if the offender is an undertaking, up to 3 % of its total worldwide annual turnover for the preceding financial year, whichever is higher:
> (a) obligations of providers pursuant to Article 16;
> (b) obligations of authorised representatives pursuant to Article 22;
> (c) obligations of importers pursuant to Article 23;
> (d) obligations of distributors pursuant to Article 24;
> (e) obligations of deployers pursuant to Article 26;
> (f) requirements and obligations of notified bodies pursuant to Article 31, Article 33(1), (3) and (4) or Article 34;
> (g) transparency obligations for providers and deployers pursuant to Article 50.

`AIA:art:99:5`

> AIA Article 99 Penalties, paragraph 5: The supply of incorrect, incomplete or misleading information to notified bodies or national competent authorities in reply to a request shall be subject to administrative fines of up to EUR 7 500 000 or, if the offender is an undertaking, up to 1 % of its total worldwide annual turnover for the preceding financial year, whichever is higher.

`AIA:art:99:6`

> AIA Article 99 Penalties, paragraph 6: In the case of SMEs, including start-ups, each fine referred to in this Article shall be up to the percentages or amount referred to in paragraphs 3, 4 and 5, whichever thereof is lower.

`AIA:art:99:7`

> AIA Article 99 Penalties, paragraph 7: When deciding whether to impose an administrative fine and when deciding on the amount of the administrative fine in each individual case, all relevant circumstances of the specific situation shall be taken into account and, as appropriate, regard shall be given to the following:
> (a) the nature, gravity and duration of the infringement and of its consequences, taking into account the purpose of the AI system, as well as, where appropriate, the number of affected persons and the level of damage suffered by them;
> (b) whether administrative fines have already been applied by other market surveillance authorities to the same operator for the same infringement;
> (c) whether administrative fines have already been applied by other authorities to the same operator for infringements of other Union or national law, when such infringements result from the same activity or omission constituting a relevant infringement of this Regulation;
> (d) the size, the annual turnover and market share of the operator committing the infringement;
> (e) any other aggravating or mitigating factor applicable to the circumstances of the case, such as financial benefits gained, or losses avoided, directly or indirectly, from the infringement;
> (f) the degree of cooperation with the national competent authorities, in order to remedy the infringement and mitigate the possible adverse effects of the infringement;
> (g) the degree of responsibility of the operator taking into account the technical and organisational measures implemented by it;
> (h) the manner in which the infringement became known to the national competent authorities, in particular whether, and if so to what extent, the operator notified the infringement;
> (i) the intentional or negligent character of the infringement;
> (j) any action taken by the operator to mitigate the harm suffered by the affected persons.

`AIA:art:99:8`

> AIA Article 99 Penalties, paragraph 8: Each Member State shall lay down rules on to what extent administrative fines may be imposed on public authorities and bodies established in that Member State.

`AIA:art:99:9`

> AIA Article 99 Penalties, paragraph 9: Depending on the legal system of the Member States, the rules on administrative fines may be applied in such a manner that the fines are imposed by competent national courts or by other bodies, as applicable in those Member States. The application of such rules in those Member States shall have an equivalent effect.

`AIA:art:99:10`

> AIA Article 99 Penalties, paragraph 10: The exercise of powers under this Article shall be subject to appropriate procedural safeguards in accordance with Union and national law, including effective judicial remedies and due process.

`AIA:art:99:11`

> AIA Article 99 Penalties, paragraph 11: Member States shall, on an annual basis, report to the Commission about the administrative fines they have issued during that year, in accordance with this Article, and about any related litigation or judicial proceedings.

`GDPR:art:83:1`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 1: Each supervisory authority shall ensure that the imposition of administrative fines pursuant to this Article in respect of infringements of this Regulation referred to in paragraphs 4, 5 and 6 shall in each individual case be effective, proportionate and dissuasive.

`GDPR:art:83:2`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 2: Administrative fines shall, depending on the circumstances of each individual case, be imposed in addition to, or instead of, measures referred to in points (a) to (h) and (j) of Article 58(2). When deciding whether to impose an administrative fine and deciding on the amount of the administrative fine in each individual case due regard shall be given to the following:
> (a) the nature, gravity and duration of the infringement taking into account the nature scope or purpose of the processing concerned as well as the number of data subjects affected and the level of damage suffered by them;
> (b) the intentional or negligent character of the infringement;
> (c) any action taken by the controller or processor to mitigate the damage suffered by data subjects;
> (d) the degree of responsibility of the controller or processor taking into account technical and organisational measures implemented by them pursuant to Articles 25 and 32;
> (e) any relevant previous infringements by the controller or processor;
> (f) the degree of cooperation with the supervisory authority, in order to remedy the infringement and mitigate the possible adverse effects of the infringement;
> (g) the categories of personal data affected by the infringement;
> (h) the manner in which the infringement became known to the supervisory authority, in particular whether, and if so to what extent, the controller or processor notified the infringement;
> (i) where measures referred to in Article 58(2) have previously been ordered against the controller or processor concerned with regard to the same subject-matter, compliance with those measures;
> (j) adherence to approved codes of conduct pursuant to Article 40 or approved certification mechanisms pursuant to Article 42; and
> (k) any other aggravating or mitigating factor applicable to the circumstances of the case, such as financial benefits gained, or losses avoided, directly or indirectly, from the infringement.

`GDPR:art:83:3`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 3: If a controller or processor intentionally or negligently, for the same or linked processing operations, infringes several provisions of this Regulation, the total amount of the administrative fine shall not exceed the amount specified for the gravest infringement.

`GDPR:art:83:4`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 4: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 10 000 000 EUR, or in the case of an undertaking, up to 2 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the obligations of the controller and the processor pursuant to Articles 8, 11, 25 to 39 and 42 and 43;
> (b) the obligations of the certification body pursuant to Articles 42 and 43;
> (c) the obligations of the monitoring body pursuant to Article 41(4).

`GDPR:art:83:5`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 5: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the basic principles for processing, including conditions for consent, pursuant to Articles 5, 6, 7 and 9;
> (b) the data subjects' rights pursuant to Articles 12 to 22;
> (c) the transfers of personal data to a recipient in a third country or an international organisation pursuant to Articles 44 to 49;
> (d) any obligations pursuant to Member State law adopted under Chapter IX;
> (e) non-compliance with an order or a temporary or definitive limitation on processing or the suspension of data flows by the supervisory authority pursuant to Article 58(2) or failure to provide access in violation of Article 58(1).

`GDPR:art:83:6`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 6: Non-compliance with an order by the supervisory authority as referred to in Article 58(2) shall, in accordance with paragraph 2 of this Article, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher.

`GDPR:art:83:7`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 7: Without prejudice to the corrective powers of supervisory authorities pursuant to Article 58(2), each Member State may lay down the rules on whether and to what extent administrative fines may be imposed on public authorities and bodies established in that Member State.

`GDPR:art:83:8`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 8: The exercise by the supervisory authority of its powers under this Article shall be subject to appropriate procedural safeguards in accordance with Union and Member State law, including effective judicial remedy and due process.

`GDPR:art:83:9`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 9: Where the legal system of the Member State does not provide for administrative fines, this Article may be applied in such a manner that the fine is initiated by the competent supervisory authority and imposed by competent national courts, while ensuring that those legal remedies are effective and have an equivalent effect to the administrative fines imposed by supervisory authorities. In any event, the fines imposed shall be effective, proportionate and dissuasive. Those Member States shall notify to the Commission the provisions of their laws which they adopt pursuant to this paragraph by 25 May 2018 and, without delay, any subsequent amendment law or amendment affecting them.

**Answer**

```json
{"id": "q71", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q73

**Question:** We are a US firm that makes AI-based medical devices. Do we need a representative inside the EU under the AI Act and the MDR?

- v2 note: AIA Art. 22(1) and MDR Art. 11(1)
- expected articles (v2): AIA:art:22, MDR:art:11
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:22:1`: "providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union"
- evidence `MDR:art:11:1`: "the manufacturer designates a sole authorised representative"

**Candidate units (11)**

`AIA:art:22:1`

> AIA Article 22 Authorised representatives of providers of high-risk AI systems, paragraph 1: Prior to making their high-risk AI systems available on the Union market, providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union.

`AIA:art:22:2`

> AIA Article 22 Authorised representatives of providers of high-risk AI systems, paragraph 2: The provider shall enable its authorised representative to perform the tasks specified in the mandate received from the provider.

`AIA:art:22:3`

> AIA Article 22 Authorised representatives of providers of high-risk AI systems, paragraph 3: The authorised representative shall perform the tasks specified in the mandate received from the provider. It shall provide a copy of the mandate to the market surveillance authorities upon request, in one of the official languages of the institutions of the Union, as indicated by the competent authority. For the purposes of this Regulation, the mandate shall empower the authorised representative to carry out the following tasks:
> (a) verify that the EU declaration of conformity referred to in Article 47 and the technical documentation referred to in Article 11 have been drawn up and that an appropriate conformity assessment procedure has been carried out by the provider;
> (b) keep at the disposal of the competent authorities and national authorities or bodies referred to in Article 74(10), for a period of 10 years after the high-risk AI system has been placed on the market or put into service, the contact details of the provider that appointed the authorised representative, a copy of the EU declaration of conformity referred to in Article 47, the technical documentation and, if applicable, the certificate issued by the notified body;
> (c) provide a competent authority, upon a reasoned request, with all the information and documentation, including that referred to in point (b) of this subparagraph, necessary to demonstrate the conformity of a high-risk AI system with the requirements set out in Section 2, including access to the logs, as referred to in Article 12(1), automatically generated by the high-risk AI system, to the extent such logs are under the control of the provider;
> (d) cooperate with competent authorities, upon a reasoned request, in any action the latter take in relation to the high-risk AI system, in particular to reduce and mitigate the risks posed by the high-risk AI system;
> (e) where applicable, comply with the registration obligations referred to in Article 49(1), or, if the registration is carried out by the provider itself, ensure that the information referred to in point 3 of Section A of Annex VIII is correct.
> The mandate shall empower the authorised representative to be addressed, in addition to or instead of the provider, by the competent authorities, on all issues related to ensuring compliance with this Regulation.

`AIA:art:22:4`

> AIA Article 22 Authorised representatives of providers of high-risk AI systems, paragraph 4: The authorised representative shall terminate the mandate if it considers or has reason to consider the provider to be acting contrary to its obligations pursuant to this Regulation. In such a case, it shall immediately inform the relevant market surveillance authority, as well as, where applicable, the relevant notified body, about the termination of the mandate and the reasons therefor.

`MDR:art:11:1`

> MDR Article 11 Authorised representative, paragraph 1: Where the manufacturer of a device is not established in a Member State, the device may only be placed on the Union market if the manufacturer designates a sole authorised representative.

`MDR:art:11:2`

> MDR Article 11 Authorised representative, paragraph 2: The designation shall constitute the authorised representative's mandate, it shall be valid only when accepted in writing by the authorised representative and shall be effective at least for all devices of the same generic device group.

`MDR:art:11:3`

> MDR Article 11 Authorised representative, paragraph 3: The authorised representative shall perform the tasks specified in the mandate agreed between it and the manufacturer. The authorised representative shall provide a copy of the mandate to the competent authority, upon request.
> The mandate shall require, and the manufacturer shall enable, the authorised representative to perform at least the following tasks in relation to the devices that it covers:
> (a) verify that the EU declaration of conformity and technical documentation have been drawn up and, where applicable, that an appropriate conformity assessment procedure has been carried out by the manufacturer;
> (b) keep available a copy of the technical documentation, the EU declaration of conformity and, if applicable, a copy of the relevant certificate, including any amendments and supplements, issued in accordance with Article 56, at the disposal of competent authorities for the period referred to in Article 10(8);
> (c) comply with the registration obligations laid down in Article 31 and verify that the manufacturer has complied with the registration obligations laid down in Articles 27 and 29;
> (d) in response to a request from a competent authority, provide that competent authority with all the information and documentation necessary to demonstrate the conformity of a device, in an official Union language determined by the Member State concerned;
> (e) forward to the manufacturer any request by a competent authority of the Member State in which the authorised representative has its registered place of business for samples, or access to a device and verify that the competent authority receives the samples or is given access to the device;
> (f) cooperate with the competent authorities on any preventive or corrective action taken to eliminate or, if that is not possible, mitigate the risks posed by devices;
> (g) immediately inform the manufacturer about complaints and reports from healthcare professionals, patients and users about suspected incidents related to a device for which they have been designated;
> (h) terminate the mandate if the manufacturer acts contrary to its obligations under this Regulation.

`MDR:art:11:4`

> MDR Article 11 Authorised representative, paragraph 4: The mandate referred to in paragraph 3 of this Article shall not delegate the manufacturer's obligations laid down in Article 10(1), (2), (3), (4), (6), (7), (9), (10), (11) and (12).

`MDR:art:11:5`

> MDR Article 11 Authorised representative, paragraph 5: Without prejudice to paragraph 4 of this Article, where the manufacturer is not established in a Member State and has not complied with the obligations laid down in Article 10, the authorised representative shall be legally liable for defective devices on the same basis as, and jointly and severally with, the manufacturer.

`MDR:art:11:6`

> MDR Article 11 Authorised representative, paragraph 6: An authorised representative who terminates its mandate on the ground referred to in point (h) of paragraph 3 shall immediately inform the competent authority of the Member State in which it is established and, where applicable, the notified body that was involved in the conformity assessment for the device of the termination of the mandate and the reasons therefor.

`MDR:art:11:7`

> MDR Article 11 Authorised representative, paragraph 7: Any reference in this Regulation to the competent authority of the Member State in which the manufacturer has its registered place of business shall be understood as a reference to the competent authority of the Member State in which the authorised representative, designated by a manufacturer referred to in paragraph 1, has its registered place of business.

**Answer**

```json
{"id": "q73", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q75

**Question:** How independent must a notified body be from the company it assesses, for AI systems and for medical devices?

- v2 note: AIA Art. 31(4)-(6); MDR Annex VII 1.2. MDR Art. 36 only refers to the annex, not in expected
- expected articles (v2): AIA:art:31, MDR:anx:VII
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:31:4`: "Notified bodies shall be independent of the provider of a high-risk AI system in relation to which they perform conformity assessment activities"
- evidence `MDR:anx:VII:s2:p1`: "shall be a third-party body that is independent of the manufacturer of the device"

**Candidate units (49)**

`AIA:art:31:1`

> AIA Article 31 Requirements relating to notified bodies, paragraph 1: A notified body shall be established under the national law of a Member State and shall have legal personality.

`AIA:art:31:2`

> AIA Article 31 Requirements relating to notified bodies, paragraph 2: Notified bodies shall satisfy the organisational, quality management, resources and process requirements that are necessary to fulfil their tasks, as well as suitable cybersecurity requirements.

`AIA:art:31:3`

> AIA Article 31 Requirements relating to notified bodies, paragraph 3: The organisational structure, allocation of responsibilities, reporting lines and operation of notified bodies shall ensure confidence in their performance, and in the results of the conformity assessment activities that the notified bodies conduct.

`AIA:art:31:4`

> AIA Article 31 Requirements relating to notified bodies, paragraph 4: Notified bodies shall be independent of the provider of a high-risk AI system in relation to which they perform conformity assessment activities. Notified bodies shall also be independent of any other operator having an economic interest in high-risk AI systems assessed, as well as of any competitors of the provider. This shall not preclude the use of assessed high-risk AI systems that are necessary for the operations of the conformity assessment body, or the use of such high-risk AI systems for personal purposes.

`AIA:art:31:5`

> AIA Article 31 Requirements relating to notified bodies, paragraph 5: Neither a conformity assessment body, its top-level management nor the personnel responsible for carrying out its conformity assessment tasks shall be directly involved in the design, development, marketing or use of high-risk AI systems, nor shall they represent the parties engaged in those activities. They shall not engage in any activity that might conflict with their independence of judgement or integrity in relation to conformity assessment activities for which they are notified. This shall, in particular, apply to consultancy services.

`AIA:art:31:6`

> AIA Article 31 Requirements relating to notified bodies, paragraph 6: Notified bodies shall be organised and operated so as to safeguard the independence, objectivity and impartiality of their activities. Notified bodies shall document and implement a structure and procedures to safeguard impartiality and to promote and apply the principles of impartiality throughout their organisation, personnel and assessment activities.

`AIA:art:31:7`

> AIA Article 31 Requirements relating to notified bodies, paragraph 7: Notified bodies shall have documented procedures in place ensuring that their personnel, committees, subsidiaries, subcontractors and any associated body or personnel of external bodies maintain, in accordance with Article 78, the confidentiality of the information which comes into their possession during the performance of conformity assessment activities, except when its disclosure is required by law. The staff of notified bodies shall be bound to observe professional secrecy with regard to all information obtained in carrying out their tasks under this Regulation, except in relation to the notifying authorities of the Member State in which their activities are carried out.

`AIA:art:31:8`

> AIA Article 31 Requirements relating to notified bodies, paragraph 8: Notified bodies shall have procedures for the performance of activities which take due account of the size of a provider, the sector in which it operates, its structure, and the degree of complexity of the AI system concerned.

`AIA:art:31:9`

> AIA Article 31 Requirements relating to notified bodies, paragraph 9: Notified bodies shall take out appropriate liability insurance for their conformity assessment activities, unless liability is assumed by the Member State in which they are established in accordance with national law or that Member State is itself directly responsible for the conformity assessment.

`AIA:art:31:10`

> AIA Article 31 Requirements relating to notified bodies, paragraph 10: Notified bodies shall be capable of carrying out all their tasks under this Regulation with the highest degree of professional integrity and the requisite competence in the specific field, whether those tasks are carried out by notified bodies themselves or on their behalf and under their responsibility.

`AIA:art:31:11`

> AIA Article 31 Requirements relating to notified bodies, paragraph 11: Notified bodies shall have sufficient internal competences to be able effectively to evaluate the tasks conducted by external parties on their behalf. The notified body shall have permanent availability of sufficient administrative, technical, legal and scientific personnel who possess experience and knowledge relating to the relevant types of AI systems, data and data computing, and relating to the requirements set out in Section 2.

`AIA:art:31:12`

> AIA Article 31 Requirements relating to notified bodies, paragraph 12: Notified bodies shall participate in coordination activities as referred to in Article 38. They shall also take part directly, or be represented in, European standardisation organisations, or ensure that they are aware and up to date in respect of relevant standards.

`MDR:anx:VII:s1:p1`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1. ORGANISATIONAL AND GENERAL REQUIREMENTS 1.1. Legal status and organisational structure: 1.1.1. Each notified body shall be established under the national law of a Member State, or under the law of a third country with which the Union has concluded an agreement in this respect. Its legal personality and status shall be fully documented. Such documentation shall include information about ownership and the legal or natural persons exercising control over the notified body.
> 1.1.2. If the notified body is a legal entity that is part of a larger organisation, the activities of that organisation as well as its organisational structure and governance, and the relationship with the notified body shall be clearly documented. In such cases, the requirements of Section 1.2 are applicable to both the notified body and the organisation to which it belongs.
> 1.1.3. If a notified body wholly or partly owns legal entities established in a Member State or in a third country or is owned by another legal entity, the activities and responsibilities of those entities, as well as their legal and operational relationships with the notified body, shall be clearly defined and documented. Personnel of those entities performing conformity assessment activities under this Regulation shall be subject to the applicable requirements of this Regulation.
> 1.1.4. The organisational structure, allocation of responsibilities, reporting lines and operation of the notified body shall be such that they ensure that there is confidence in the performance by the notified body and in the results of the conformity assessment activities it conducts.
> 1.1.5. The notified body shall clearly document its organisational structure and the functions, responsibilities and authority of its top-level management and of other personnel who may have an influence upon the performance by the notified body and upon the results of its conformity assessment activities.
> 1.1.6. The notified body shall identify the persons in top-level management that have overall authority and responsibility for each of the following:
> — the provision of adequate resources for conformity assessment activities;
> — the development of procedures and policies for the operation of the notified body;
> — the supervision of implementation of the procedures, policies and quality management systems of the notified body;
> — the supervision of the notified body's finances;
> — the activities and decisions taken by the notified body, including contractual agreements;
> — the delegation of authority to personnel and/or committees, where necessary, for the performance of defined activities;

`MDR:anx:VII:s1:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1. ORGANISATIONAL AND GENERAL REQUIREMENTS 1.1. Legal status and organisational structure: — the interaction with the authority responsible for notified bodies and the obligations regarding communications with other competent authorities, the Commission and other notified bodies.

`MDR:anx:VII:s2:p1`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1.2. Independence and impartiality: 1.2.1. The notified body shall be a third-party body that is independent of the manufacturer of the device in relation to which it performs conformity assessment activities. The notified body shall also be independent of any other economic operator having an interest in the device as well as of any competitors of the manufacturer. This does not preclude the notified body from carrying out conformity assessment activities for competing manufacturers.
> 1.2.2. The notified body shall be organised and operated so as to safeguard the independence, objectivity and impartiality of its activities. The notified body shall document and implement a structure and procedures for safeguarding impartiality and for promoting and applying the principles of impartiality throughout its organisation, personnel and assessment activities. Such procedures shall provide for the identification, investigation and resolution of any case in which a conflict of interest may arise, including involvement in consultancy services in the field of devices prior to taking up employment with the notified body. The investigation, outcome and its resolution shall be documented.
> 1.2.3. The notified body, its top-level management and the personnel responsible for carrying out the conformity assessment tasks shall not:
> (a) be the designer, manufacturer, supplier, installer, purchaser, owner or maintainer of devices which they assess, nor the authorised representative of any of those parties. Such restriction shall not preclude the purchase and use of assessed devices that are necessary for the operations of the notified body and the conduct of the conformity assessment, or the use of such devices for personal purposes;
> (b) be involved in the design, manufacture or construction, marketing, installation and use, or maintenance of the devices for which they are designated, nor represent the parties engaged in those activities;
> (c) engage in any activity that may conflict with their independence of judgement or integrity in relation to conformity assessment activities for which they are designated;
> (d) offer or provide any service which may jeopardise the confidence in their independence, impartiality or objectivity. In particular, they shall not offer or provide consultancy services to the manufacturer, its authorised representative, a supplier or a commercial competitor as regards the design, construction, marketing or maintenance of devices or processes under assessment, and

`MDR:anx:VII:s2:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1.2. Independence and impartiality: (e) be linked to any organisation which itself provides consultancy services as referred to in point (d). Such restriction does not preclude general training activities that are not client specific and that relate to regulation of devices or to related standards.
> 1.2.4. Involvement in consultancy services in the field of devices prior to taking up employment with a notified body shall be fully documented at the time of employment and potential conflicts of interest shall be monitored and resolved in accordance with this Annex. Personnel who were formerly employed by a specific client, or provided consultancy services in the field of devices to that specific client prior to taking up employment with a notified body, shall not be assigned for conformity assessment activities for that specific client or companies belonging to the same group for a period of three years.
> 1.2.5. The impartiality of notified bodies, of their top-level management and of the assessment personnel shall be guaranteed. The level of the remuneration of the top-level management and assessment personnel of a notified body and subcontractors, involved in assessment activities shall not depend on the results of the assessments. Notified bodies shall make publicly available the declarations of interest of their top-level management.
> 1.2.6. If a notified body is owned by a public entity or institution, independence and absence of any conflict of interest shall be ensured and documented between, on the one hand, the authority responsible for notified bodies and/or the competent authority and, on the other hand, the notified body.
> 1.2.7. The notified body shall ensure and document that the activities of its subsidiaries or subcontractors, or of any associated body, including the activities of its owners do not affect its independence, impartiality or the objectivity of its conformity assessment activities.
> 1.2.8. The notified body shall operate in accordance with a set of consistent, fair and reasonable terms and conditions, taking into account the interests of small and medium-sized enterprises as defined in Recommendation 2003/361/EC in relation to fees.
> 1.2.9. The requirements laid down in this Section in no way preclude exchanges of technical information and regulatory guidance between a notified body and a manufacturer applying for conformity assessment.

`MDR:anx:VII:s3`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1.3. Confidentiality: 1.3.1. The notified body shall have documented procedures in place ensuring that its personnel, committees, subsidiaries, subcontractors, and any associated body or personnel of external bodies respect the confidentiality of the information which comes into its possession during the performance of conformity assessment activities, except when disclosure is required by law.
> 1.3.2. The personnel of a notified body shall observe professional secrecy in carrying out their tasks under this Regulation or any provision of national law giving effect to it, except in relation to the authorities responsible for notified bodies, competent authorities for medical devices in the Member States or the Commission. Proprietary rights shall be protected. The notified body shall have documented procedures in place in respect of the requirements of this Section.

`MDR:anx:VII:s4`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1.4. Liability: 1.4.1. The notified body shall take out appropriate liability insurance for its conformity assessment activities, unless liability is assumed by the Member State in question in accordance with national law or that Member State is directly responsible for the conformity assessment.
> 1.4.2. The scope and overall financial value of the liability insurance shall correspond to the level and geographic scope of activities of the notified body and be commensurate with the risk profile of the devices certified by the notified body. The liability insurance shall cover cases where the notified body may be obliged to withdraw, restrict or suspend certificates.

`MDR:anx:VII:s5`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1.5. Financial requirements: The notified body shall have at its disposal the financial resources required to conduct its conformity assessment activities within its scope of designation and related business operations. It shall document and provide evidence of its financial capacity and its long-term economic viability, taking into account, where relevant, any specific circumstances during an initial start-up phase.

`MDR:anx:VII:s6`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 1.6. Participation in coordination activities: 1.6.1. The notified body shall participate in, or ensure that its assessment personnel is informed of, any relevant standardisation activities and in the activities of the notified body coordination group referred to in Article 49 and that its assessment and decision-making personnel are informed of all relevant legislation, guidance and best practice documents adopted in the framework of this Regulation.
> 1.6.2. The notified body shall take into consideration guidance and best practice documents.

`MDR:anx:VII:s7`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 2. QUALITY MANAGEMENT REQUIREMENTS: 2.1. The notified body shall establish, document, implement, maintain and operate a quality management system that is appropriate to the nature, area and scale of its conformity assessment activities and is capable of supporting and demonstrating the consistent fulfilment of the requirements of this Regulation.
> 2.2. The quality management system of the notified body shall address at least the following:
> — management system structure and documentation, including policies and objectives for its activities;
> — policies for assignment of activities and responsibilities to personnel;
> — assessment and decision-making processes in accordance with the tasks, responsibilities and role of the notified body's personnel and top-level management;
> — the planning, conduct, evaluation and, if necessary, adaptation of its conformity assessment procedures;
> — control of documents;
> — control of records;
> — management reviews;
> — internal audits;
> — corrective and preventive actions;
> — complaints and appeals; and
> — continuous training.
> Where documents are used in various languages, the notified body shall ensure and control that they have the same content.
> 2.3. The top-level management of the notified body shall ensure that the quality management system is fully understood, implemented and maintained throughout the notified body organisation including subsidiaries and subcontractors involved in conformity assessment activities pursuant to this Regulation.
> 2.4. The notified body shall require all personnel to formally commit themselves by a signature or equivalent to comply with the procedures defined by the notified body. That commitment shall cover aspects relating to confidentiality and to independence from commercial and other interests, and any existing or prior association with clients. The personnel shall be required to complete written statements indicating their compliance with confidentiality, independence and impartiality principles.

`MDR:anx:VII:s8:p1`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3. RESOURCE REQUIREMENTS 3.1. General: 3.1.1. Notified bodies shall be capable of carrying out all the tasks falling to them under this Regulation with the highest degree of professional integrity and the requisite competence in the specific field, whether those tasks are carried out by notified bodies themselves or on their behalf and under their responsibility.
> In particular, notified bodies shall have the necessary personnel and possess or have access to all equipment, facilities and competence needed to perform properly the technical, scientific and administrative tasks entailed in the conformity assessment activities in relation to which they have been designated.
> Such requirement presupposes at all times and for each conformity assessment procedure and each type of devices in relation to which they have been designated, that the notified body has permanent availability of sufficient administrative, technical and scientific personnel who possess experience and knowledge relating to the relevant devices and the corresponding technologies. Such personnel shall be in sufficient numbers to ensure that the notified body in question can perform the conformity assessment tasks, including the assessment of the medical functionality, clinical evaluations and the performance and safety of devices, for which it has been designated, having regard to the requirements of this Regulation, in particular, those set out in Annex I.
> A notified body's cumulative competences shall be such as to enable it to assess the types of devices for which it is designated. The notified body shall have sufficient internal competence to critically evaluate assessments conducted by external expertise. Tasks which a notified body is precluded from subcontracting are set out in Section 4.1.
> Personnel involved in the management of the operation of a notified body's conformity assessment activities for devices shall have appropriate knowledge to set up and operate a system for the selection of assessment and verification staff, for verification of their competence, for authorisation and allocation of their tasks, for organisation of their initial and ongoing training and for the assignment of their duties and the monitoring of those staff, in order to ensure that personnel who carry out and perform assessment and verification operations are competent to fulfil the tasks required of them.
> The notified body shall identify at least one individual within its top-level management as having overall responsibility for all conformity assessment activities in relation to devices.
> 3.1.2. The notified body shall ensure that personnel involved in conformity assessment activities maintain their qualification and expertise by implementing a system for exchange of experience and a continuous training and education programme.

`MDR:anx:VII:s8:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3. RESOURCE REQUIREMENTS 3.1. General: 3.1.3. The notified body shall clearly document the extent and limits of duties and responsibilities and the level of authorisation of the personnel, including any subcontractors and external experts, involved in conformity assessment activities and inform those personnel accordingly.

`MDR:anx:VII:s9:p1`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3.2. Qualification criteria in relation to personnel: 3.2.1. The Notified Body shall establish and document qualification criteria and procedures for selection and authorisation of persons involved in conformity assessment activities, including as regards knowledge, experience and other competence required, and the required initial and ongoing training. The qualification criteria shall address the various functions within the conformity assessment process, such as auditing, product evaluation or testing, technical documentation review and decision-making, as well as the devices, technologies and areas, such as biocompatibility, sterilisation, tissues and cells of human and animal origin and clinical evaluation, covered by the scope of designation.
> 3.2.2. The qualification criteria referred to in Section 3.2.1 shall refer to the scope of a notified body's designation in accordance with the scope description used by the Member State for the notification referred to in Article 42(3), providing a sufficient level of detail for the required qualification within the subdivisions of the scope description.
> Specific qualification criteria shall be defined at least for the assessment of:
> — the pre-clinical evaluation,
> — clinical evaluation,
> — tissues and cells of human and animal origin,
> — functional safety,
> — software,
> — packaging,
> — devices that incorporate as an integral part a medicinal product,
> — devices that are composed of substances or of combinations of substances that are absorbed by or locally dispersed in the human body and
> — the different types of sterilisation processes.
> 3.2.3. The personnel responsible for establishing qualification criteria and for authorising other personnel to perform specific conformity assessment activities shall be employed by the notified body itself and shall not be external experts or subcontracted. They shall have proven knowledge and experience in all of the following:
> — Union devices legislation and relevant guidance documents;
> — the conformity assessment procedures provided for in this Regulation;
> — a broad base of knowledge of device technologies and the design and manufacture of devices;
> — the notified body's quality management system, related procedures and the required qualification criteria;
> — training relevant to personnel involved in conformity assessment activities in relation to devices;
> — adequate experience in conformity assessments under this Regulation or previously applicable law within a notified body.
> 3.2.4. The notified body shall have permanent availability of personnel with relevant clinical expertise and where possible such personnel shall be employed by the notified body itself. Such personnel shall be integrated throughout the notified body's assessment and decision-making process in order to:

`MDR:anx:VII:s9:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3.2. Qualification criteria in relation to personnel: — identify when specialist input is required for the assessment of the clinical evaluation conducted by the manufacturer and identify appropriately qualified experts;
> — appropriately train external clinical experts in the relevant requirements of this Regulation, CS, guidance and harmonised standards and ensure that the external clinical experts are fully aware of the context and implications of their assessment and the advice they provide;
> — be able to review and scientifically challenge the clinical data contained within the clinical evaluation, and any associated clinical investigations, and appropriately guide external clinical experts in the assessment of the clinical evaluation presented by the manufacturer;
> — be able to scientifically evaluate and, if necessary, challenge the clinical evaluation presented, and the results of the external clinical experts' assessment of the manufacturer's clinical evaluation;
> — be able to ascertain the comparability and consistency of the assessments of clinical evaluations conducted by clinical experts;
> — be able to make an assessment of the manufacturer's clinical evaluation and a clinical judgement of the opinion provided by any external expert and make a recommendation to the notified body's decision maker; and
> — be able to draw up records and reports demonstrating that the relevant conformity assessment activities have been appropriately carried out.
> 3.2.5. The personnel responsible for carrying out product-related reviews (product reviewers), such as technical documentation reviews or type examination, including aspects such as clinical evaluation, biological safety, sterilisation and software validation, shall have all of the following proven qualifications:
> — successful completion of a university or a technical college degree or equivalent qualification in relevant studies, e.g. medicine, pharmacy, engineering or other relevant sciences;
> — four years' professional experience in the field of healthcare products or related activities, such as in manufacturing, auditing or research, of which two years shall be in the design, manufacture, testing or use of the device or technology to be assessed or related to the scientific aspects to be assessed;
> — knowledge of device legislation, including the general safety and performance requirements set out in Annex I;
> — appropriate knowledge and experience of relevant harmonised standards, CS and guidance documents;
> — appropriate knowledge and experience of risk management and related device standards and guidance documents;
> — appropriate knowledge and experience of clinical evaluation;
> — appropriate knowledge of the devices which they are assessing;

`MDR:anx:VII:s9:p3`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3.2. Qualification criteria in relation to personnel: — appropriate knowledge and experience of the conformity assessment procedures laid down in Annexes IX to XI, in particular of the aspects of those procedures for which they are responsible, and adequate authorisation for carrying out those assessments;
> — the ability to draw up records and reports demonstrating that the relevant conformity assessment activities have been appropriately carried out.
> 3.2.6. The personnel responsible for carrying out audits of the manufacturer's quality management system (site auditors) shall have all of the following proven qualifications:
> — successful completion of a university or a technical college degree or equivalent qualification in relevant studies, such as medicine, pharmacy, engineering or other relevant sciences;
> — four years' professional experience in the field of healthcare products or related activities, such as in manufacturing, auditing or research, of which two years shall be in the area of quality management;
> — appropriate knowledge of devices legislation as well as related harmonised standards, CS and guidance documents;
> — appropriate knowledge and experience of risk management and related device standards and guidance documents;
> — appropriate knowledge of quality management systems and related standards and guidance documents;
> — appropriate knowledge and experience of the conformity assessment procedures laid down in Annexes IX to XI, in particular of the aspects of those procedures for which they are responsible, and adequate authorisation for carrying out those audits;
> — training in auditing techniques enabling them to challenge quality management systems;
> — the ability to draw up records and reports demonstrating that the relevant conformity assessment activities have been appropriately carried out.
> 3.2.7. The personnel with overall responsibility for final reviews and decision-making on certification shall be employed by the notified body itself and shall not be external experts or be subcontracted. Those personnel shall, as a group, have proven knowledge and comprehensive experience of all of the following:
> — devices legislation and relevant guidance documents;
> — the device conformity assessments relevant to this Regulation;
> — the types of qualifications, experience and expertise relevant to device conformity assessment;
> — a broad base of knowledge of device technologies, including sufficient experience of conformity assessment of devices being reviewed for certification, the device industry and the design and manufacture of devices;
> — the notified body's quality management system, related procedures and the required qualifications for personnel involved;
> — the ability to draw up records and reports demonstrating that the conformity assessment activities have been appropriately carried out.

`MDR:anx:VII:s10`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3.3. Documentation of qualification, training and authorisation of personnel: 3.3.1. The notified body shall have a procedure in place to fully document the qualification of each member of personnel involved in conformity assessment activities and the satisfaction of the qualification criteria referred to in Section 3.2. Where in exceptional circumstances the fulfilment of the qualification criteria set out in Section 3.2. cannot be fully demonstrated, the notified body shall justify to the authority responsible for notified bodies the authorisation of those members of personnel to carry out specific conformity assessment activities.
> 3.3.2. For all of its personnel referred to in Sections 3.2.3 to 3.2.7, the notified body shall establish and maintain up to date:
> — a matrix detailing the authorisations and responsibilities of the personnel in respect of conformity assessment activities; and
> — records attesting to the required knowledge and experience for the conformity assessment activity for which they are authorised. The records shall contain a rationale for defining the scope of the responsibilities for each of the assessment personnel and records of the conformity assessment activities carried out by each of them.

`MDR:anx:VII:s11`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3.4. Subcontractors and external experts: 3.4.1. Notified bodies may, without prejudice to Section 3.2, subcontract certain clearly defined component parts of a conformity assessment activity.
> The subcontracting of the auditing of quality management systems or of product related reviews as a whole shall not be permitted; nevertheless parts of those activities may be conducted by subcontractors and external auditors and experts working on behalf of the notified body. The notified body in question shall retain full responsibility for being able to produce appropriate evidence of the competence of subcontractors and experts to fulfil their specific tasks, for making a decision based on a subcontractor's assessment and for the work conducted by subcontractors and experts on its behalf.
> The following activities may not be subcontracted by notified bodies:
> — review of the qualifications and monitoring of the performance of external experts;
> — auditing and certification activities where the subcontracting in question is to auditing or certification organisations;
> — allocation of work to external experts for specific conformity assessment activities; and
> — final review and decision making functions.
> 3.4.2. Where a notified body subcontracts certain conformity assessment activities either to an organisation or an individual, it shall have a policy describing the conditions under which subcontracting may take place, and shall ensure that:
> — the subcontractor meets the relevant requirements of this Annex;
> — subcontractors and external experts do not further subcontract work to organisations or personnel; and
> — the natural or legal person that applied for conformity assessment has been informed of the requirements referred to in the first and second indent.
> Any subcontracting or consultation of external personnel shall be properly documented, shall not involve any intermediaries and shall be subject to a written agreement covering, among other things, confidentiality and conflicts of interest. The notified body in question shall take full responsibility for the tasks performed by subcontractors.
> 3.4.3. Where subcontractors or external experts are used in the context of a conformity assessment, in particular regarding novel, invasive and implantable devices or technologies, the notified body in question shall have internal competence in each product area for which it is designated that is adequate for the purpose of leading the overall conformity assessment, verifying the appropriateness and validity of expert opinions and making decisions on certification.

`MDR:anx:VII:s12`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 3.5. Monitoring of competences, training and exchange of experience: 3.5.1. The notified body shall establish procedures for the initial evaluation and on-going monitoring of the competence, conformity assessment activities and performance of all internal and external personnel, and subcontractors, involved in conformity assessment activities.
> 3.5.2. Notified bodies shall review at regular intervals, the competence of their personnel, identify training needs and draw up a training plan to maintain the required level of qualification and knowledge of individual personnel. That review shall at a minimum, verify that personnel:
> — are aware of Union and national law in force on devices, relevant harmonised standards, CS, guidance documents and the results of the coordination activities referred to in Section 1.6; and
> — take part in the internal exchange of experience and the continuous training and education programme referred to in Section 3.1.2.

`MDR:anx:VII:s13`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4. PROCESS REQUIREMENTS 4.1. General: The notified body shall have in place documented processes and sufficiently detailed procedures for the conduct of each conformity assessment activity for which it is designated, comprising the individual steps from pre-application activities up to decision making and surveillance and taking into account, when necessary, the respective specificities of the devices.
> The requirements laid down in Sections 4.3, 4.4, 4.7 and 4.8 shall be fulfilled as part of the internal activities of notified bodies and shall not be subcontracted.

`MDR:anx:VII:s14`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.2. Notified body quotations and pre-application activities: The notified body shall:
> (a) publish a publicly available description of the application procedure by which manufacturers can obtain certification from it. That description shall include which languages are acceptable for submission of documentation and for any related correspondence;
> (b) have documented procedures relating to, and documented details about, fees charged for specific conformity assessment activities and any other financial conditions relating to notified bodies' assessment activities for devices;
> (c) have documented procedures in relation to advertising of their conformity assessment services. Those procedures shall ensure that advertising or promotional activities in no way imply or are capable of leading to an inference that their conformity assessment will offer manufacturers earlier market access or be quicker, easier or less stringent than that of other notified bodies;
> (d) have documented procedures requiring the review of pre-application information, including the preliminary verification that the product is covered by this Regulation and its classification, prior to issuing any quotation to the manufacturer relating to a specific conformity assessment; and
> (e) ensure that all contracts relating to the conformity assessment activities covered by this Regulation are concluded directly between the manufacturer and the notified body and not with any other organisation.

`MDR:anx:VII:s15`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.3. Application review and contract: The notified body shall require a formal application signed by a manufacturer or an authorised representative containing all of the information and the manufacturer's declarations required by the relevant conformity assessment as referred to in Annexes IX to XI.
> The contract between a notified body and a manufacturer shall take the form of a written agreement signed by both parties. It shall be kept by the notified body. This contract shall have clear terms and conditions and contain obligations that enable the notified body to act as required under this Regulation, including an obligation on the manufacturer to inform the notified body of vigilance reports, the right of the notified body to suspend, restrict or withdraw certificates issued and the duty of the notified body to fulfil its information obligations.
> The notified body shall have documented procedures to review applications, addressing:
> (a) the completeness of those applications with respect to the requirements of the relevant conformity assessment procedure, as referred to in the corresponding Annex, under which approval has been sought,
> (b) the verification of the qualification of products covered by those applications as devices and their respective classifications,
> (c) whether the conformity assessment procedures chosen by the applicant are applicable to the device in question under this Regulation,
> (d) the ability of the notified body to assess the application based on its designation, and
> (e) the availability of sufficient and appropriate resources.
> The outcome of each review of an application shall be documented. Refusals or withdrawals of applications shall be notified to the electronic system referred to in Article 57 and shall be accessible to other notified bodies.

`MDR:anx:VII:s16`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.4. Allocation of resources: The notified body shall have documented procedures to ensure that all conformity assessment activities are conducted by appropriately authorised and qualified personnel who are sufficiently experienced in the evaluation of the devices, systems and processes and related documentation that are subject to conformity assessment.
> For each application, the notified body shall determine the resources needed and identify one individual responsible for ensuring that the assessment of that application is conducted in accordance with the relevant procedures and for ensuring that the appropriate resources including personnel are utilised for each of the tasks of the assessment. The allocation of tasks required to be carried out as part of the conformity assessment and any changes subsequently made to this allocation shall be documented.

`MDR:anx:VII:s17`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5. Conformity assessment activities 4.5.1. General: The notified body and its personnel shall carry out the conformity assessment activities with the highest degree of professional integrity and the requisite technical and scientific competence in the specific fields.
> The notified body shall have expertise, facilities and documented procedures that are sufficient to effectively conduct the conformity assessment activities for which the notified body in question is designated, taking account of the relevant requirements set out in Annexes IX to XI, and in particular all of the following requirements:
> — appropriately plan the conduct of each individual project,
> — ensure that the composition of the assessment teams is such that there is sufficient experience in relation to the technology concerned, and that there is continuous objectivity and independence, and to provide for rotation of the members of the assessment team at appropriate intervals,
> — specify the rationale for fixing time limits for completion of conformity assessment activities,
> — assess the manufacturer's technical documentation and the solutions adopted to meet the requirements laid down in Annex I,
> — review the manufacturer's procedures and documentation relating to the evaluation of pre-clinical aspects,
> — review the manufacturer's procedures and documentation relating to clinical evaluation,
> — address the interface between the manufacturer's risk management process and its appraisal and analysis of the pre-clinical and clinical evaluation and to evaluate their relevance for the demonstration of conformity with the relevant requirements in Annex I,
> — carry out the specific procedures referred to in Sections 5.2 to 5.4 of Annex IX,
> — in the case of class IIa or class IIb devices, assess the technical documentation of devices selected on a representative basis,
> — plan and periodically carry out appropriate surveillance audits and assessments, carry out or request certain tests to verify the proper functioning of the quality management system and to perform unannounced on site audits,
> — relating to the sampling of devices, verify that the manufactured device is in conformity with the technical documentation; such requirements shall define the relevant sampling criteria and testing procedure prior to sampling,
> — evaluate and verify a manufacturer's compliance with relevant Annexes.
> The notified body shall, where relevant, take into consideration available CS, guidance and best practice documents and harmonised standards, even if the manufacturer does not claim to be in compliance.

`MDR:anx:VII:s18:p1`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5.2. Quality management system auditing: (a) As part of the assessment of the quality management system, a notified body shall prior to an audit and in accordance with its documented procedures:
> — assess the documentation submitted in accordance with the relevant conformity assessment Annex, and draw up an audit programme which clearly identifies the number and sequence of activities required to demonstrate complete coverage of a manufacturer's quality management system and to determine whether it meets the requirements of this Regulation,
> — identify links between, and allocation of responsibilities among, the various manufacturing sites, and identify relevant suppliers and/or subcontractors of the manufacturer, and consider the need to specifically audit any of those suppliers or subcontractors or both,
> — clearly define, for each audit identified in the audit programme, the objectives, criteria and scope of the audit, and draw up an audit plan that adequately addresses and takes account of the specific requirements for the devices, technologies and processes involved,
> — draw up and keep up to date, for class IIa and class IIb devices, a sampling plan for the assessment of technical documentation as referred to in Annexes II and III covering the range of such devices covered by the manufacturer's application. That plan shall ensure that all devices covered by the certificate are sampled over the period of validity of the certificate, and
> — select and assign appropriately qualified and authorised personnel for conducting the individual audits. The respective roles, responsibilities and authorities of the team members shall be clearly defined and documented.
> (b) Based on the audit programme it has drawn up, the notified body shall, in accordance with its documented procedures:
> — audit the manufacturer's quality management system, in order to verify that the quality management system ensures that the devices covered conform to the relevant provisions of this Regulation which apply to devices at every stage, from design through final quality control to ongoing surveillance, and shall determine whether the requirements of this Regulation are met,
> — based on relevant technical documentation and in order to determine whether the manufacturer meets the requirements referred to in the relevant conformity assessment Annex, review and audit the manufacturer's processes and subsystems, in particular for:
> — design and development,
> — production and process controls,
> — product documentation,
> — purchasing controls including verification of purchased devices,
> — corrective and preventive actions, including for post-market surveillance, and
> — PMCF,

`MDR:anx:VII:s18:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5.2. Quality management system auditing: and review and audit requirements and provisions adopted by the manufacturer, including those in relation to fulfilling the general safety and performance requirements set out in Annex I.
> The documentation shall be sampled in such a manner as to reflect the risks associated with the intended use of the device, the complexity of the manufacturing technologies, the range and classes of devices produced and any available post-market surveillance information,
> — if not already covered by the audit programme, audit the control of processes on the premises of the manufacturer's suppliers, when the conformity of finished devices is significantly influenced by the activity of suppliers and, in particular when the manufacturer cannot demonstrate sufficient control over its suppliers,
> — conduct assessments of the technical documentation based on its sampling plan and taking account of Sections 4.5.4. and 4.5.5. for pre-clinical and clinical evaluations, and
> — the notified body shall ensure that audit findings are appropriately and consistently classified in accordance with the requirements of this Regulation and with relevant standards, or with best practice documents developed or adopted by the MDCG.

`MDR:anx:VII:s19`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5.3. Product verification Assessment of the technical documentation: For assessment of the technical documentation conducted in accordance with Chapter II of Annex IX, notified bodies shall have sufficient expertise, facilities and documented procedures for:
> — the allocation of appropriately qualified and authorised personnel for the examination of individual aspects such as use of the device, biocompatibility, clinical evaluation, risk management, and sterilisation, and
> — the assessment of conformity of the design with this Regulation, and for taking account of Sections 4.5.4. to 4.5.6. That assessment shall include examination of the implementation by manufacturers of incoming, in-process and final checks and the results thereof. If further tests or other evidence is required for the assessment of conformity with the requirements of this Regulation, the notified body in question shall carry out adequate physical or laboratory tests in relation to the device or request the manufacturer to carry out such tests.

`MDR:anx:VII:s20`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, Type-examinations: The notified body shall have documented procedures, sufficient expertise and facilities for the type-examination of devices in accordance with Annex X including the capacity to:
> — examine and assess the technical documentation taking account of Sections 4.5.4. to 4.5.6., and verify that the type has been manufactured in conformity with that documentation;
> — establish a test plan identifying all relevant and critical parameters which need to be tested by the notified body or under its responsibility;
> — document its rationale for the selection of those parameters;
> — carry out the appropriate examinations and tests in order to verify that the solutions adopted by the manufacturer meet the general safety and performance requirements set out in Annex I. Such examinations and tests shall include all tests necessary to verify that the manufacturer has in fact applied the relevant standards it has opted to use;
> — agree with the applicant as to where the necessary tests will be performed if they are not to be carried out directly by the notified body; and
> — assume full responsibility for test results. Test reports submitted by the manufacturer shall only be taken into account if they have been issued by conformity assessment bodies which are competent and independent of the manufacturer.

`MDR:anx:VII:s21`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, Verification by examination and testing of every product: The notified body shall:
> (a) have documented procedures, sufficient expertise and facilities for the verification by examination and testing of every product in accordance with Part B of Annex XI;
> (b) establish a test plan identifying all relevant and critical parameters which need to be tested by the notified body or under its responsibility in order to:
> — verify, for class IIb devices, the conformity of the device with the type described in the EU type-examination certificate and with the requirements of this Regulation which apply to those devices,
> — confirm, for class IIa devices, the conformity with the technical documentation referred to in Annexes II and III and with the requirements of this Regulation which apply to those devices;
> (c) document its rationale for the selection of the parameters referred to in point (b);
> (d) have documented procedures to carry out the appropriate assessments and tests in order to verify the conformity of the device with the requirements of this Regulation by examining and testing every product as specified in Section 15 of Annex XI;
> (e) have documented procedures providing for the reaching of an agreement with the applicant concerning when and where necessary tests that are not to be carried out by the notified body itself are to be performed; and
> (f) assume full responsibility for test results in accordance with documented procedures; test reports submitted by the manufacturer shall only be taken into account if they have been issued by conformity assessment bodies which are competent and independent of the manufacturer.

`MDR:anx:VII:s22`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5.4. Pre-clinical evaluation assessment: The notified body shall have documented procedures in place for the review of the manufacturer's procedures and documentation relating to the evaluation of pre-clinical aspects. The notified body shall examine, validate and verify that the manufacturer's procedures and documentation adequately address:
> (a) the planning, conduct, assessment, reporting and, where appropriate, updating of the pre-clinical evaluation, in particular of
> — the scientific pre-clinical literature search, and
> — the pre-clinical testing, for example laboratory testing, simulated use testing, computer modelling, the use of animal models,
> (b) the nature and duration of body contact and the specific associated biological risks,
> (c) the interface with the risk management process, and
> (d) the appraisal and analysis of the available pre-clinical data and its relevance with regard to demonstrating conformity with the relevant requirements in Annex I.
> The notified body's assessment of pre-clinical evaluation procedures and documentation shall address the results of literature searches and all validation, verification and testing performed and conclusions drawn, and shall typically include considering the use of alternative materials and substances and take account of the packaging, stability, including shelf life, of the finished device. Where no new testing has been undertaken by a manufacturer or where there are deviations from procedures, the notified body in question shall critically examine the justification presented by the manufacturer.

`MDR:anx:VII:s23`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5.5. Clinical evaluation assessment: The notified body shall have documented procedures in place relating to the assessment of a manufacturer's procedures and documentation relating to clinical evaluation both for initial conformity assessment and on an ongoing basis. The notified body shall examine, validate and verify that manufacturers' procedures and documentation adequately address:
> — the planning, conduct, assessment, reporting and updating of the clinical evaluation as referred to in Annex XIV,
> — post-market surveillance and PMCF,
> — the interface with the risk management process,
> — the appraisal and analysis of the available data and its relevance with regard to demonstrating conformity with the relevant requirements in Annex I, and
> — the conclusions drawn with regard to the clinical evidence and drawing up of the clinical evaluation report.
> These procedures referred to in the first paragraph shall take into consideration available CS, guidance and best practice documents.
> The notified body's assessment of clinical evaluations as referred to in Annex XIV shall cover:
> — the intended use specified by the manufacturer and claims for the device defined by it,
> — the planning of the clinical evaluation,
> — the methodology for the literature search,
> — relevant documentation from the literature search,
> — the clinical investigation,
> — validity of equivalence claimed in relation to other devices, the demonstration of equivalence, the suitability and conclusions data from equivalent and similar devices,
> — post-market surveillance and PMCF,
> — the clinical evaluation report, and
> — justifications in relation to non-performance of clinical investigations or PMCF.
> In relation to clinical data from clinical investigations included within the clinical evaluation, the notified body in question shall ensure that the conclusions drawn by the manufacturer are valid in the light of the approved clinical investigation plan.
> The notified body shall ensure that the clinical evaluation adequately addresses the relevant safety and performance requirements provided for in Annex I, that it is appropriately aligned with the risk management requirements, that it is conducted in accordance with Annex XIV and that it is appropriately reflected in the information provided relating to the device.

`MDR:anx:VII:s24`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.5.6. Specific Procedures: The notified body shall have documented procedures, sufficient expertise and facilities for the procedures referred to in Sections 5 and 6 of Annex IX, Section 6 of Annex X and Section 16 of Annex XI, for which they are designated.
> In the case of devices manufactured utilising tissues or cells of animal origin or their derivatives, such as from TSE susceptible species, as referred to in Regulation (EU) No 722/2012, the notified body shall have documented procedures in place that fulfil the requirements laid down in that Regulation, including for the preparation of a summary evaluation report for the relevant competent authority.

`MDR:anx:VII:s25`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.6. Reporting: The notified body shall:
> — ensure that all steps of the conformity assessment are documented so that the conclusions of the assessment are clear and demonstrate compliance with the requirements of this Regulation and can represent objective evidence of such compliance to persons that are not themselves involved in the assessment, for example personnel in designating authorities,
> — ensure that records that are sufficient to provide a discernible audit trail are available for quality management system audits,
> — clearly document the conclusions of its assessment of clinical evaluation in a clinical evaluation assessment report, and
> — for each specific project, provide a detailed report which shall be based on a standard format containing a minimum set of elements determined by the MDCG.
> The report of the notified body shall:
> — clearly document the outcome of its assessment and draw clear conclusions from the verification of the manufacturer's conformity with the requirements of this Regulation,
> — make a recommendation for a final review and for a final decision to be taken by the notified body; this recommendation shall be signed off by the member of personnel responsible in the notified body, and
> — be provided to the manufacturer in question.

`MDR:anx:VII:s26`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.7. Final review: The notified body shall prior to making a final decision:
> — ensure that the personnel assigned for the final review and decision-making on specific projects are appropriately authorised and are different from the personnel who have conducted the assessments,
> — verify that the report or reports and supporting documentation needed for decision making, including concerning resolution of non-conformities noted during assessment, are complete and sufficient with respect to the scope of the application, and
> — verify whether there are any unresolved non-conformities preventing issuance of a certificate.

`MDR:anx:VII:s27`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.8. Decisions and Certifications: The notified body shall have documented procedures for decision-making including as regards the allocation of responsibilities for the issuance, suspension, restriction and withdrawal of certificates. Those procedures shall include the notification requirements laid down in Chapter V of this Regulation. The procedures shall allow the notified body in question to:
> — decide, based on the assessment documentation and additional information available, whether the requirements of this Regulation are fulfilled,
> — decide, based on the results of its assessment of the clinical evaluation and risk management, whether the post-market surveillance plan, including the PMCF plan, is adequate,
> — decide on specific milestones for further review by the notified body of the up to date clinical evaluation,
> — decide whether specific conditions or provisions need to be defined for the certification,
> — decide, based on the novelty, risk classification, clinical evaluation and conclusions from the risk analysis of the device, on a period of certification not exceeding five years,
> — clearly document decision making and approval steps including approval by signature of the members of personnel responsible,
> — clearly document responsibilities and mechanisms for communication of decisions, in particular, where the final signatory of a certificate differs from the decision maker or decision makers or does not fulfil the requirements laid down in Section 3.2.7,
> — issue a certificate or certificates in accordance with the minimum requirements laid down in Annex XII for a period of validity not exceeding five years and shall indicate whether there are specific conditions or limitations associated with the certification,
> — issue a certificate or certificates for the applicant alone and shall not issue certificates covering multiple entities, and
> — ensure that the manufacturer is notified of the outcome of the assessment and the resultant decision and that they are entered into the electronic system referred to in Article 57.

`MDR:anx:VII:s28`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.9. Changes and modifications: The notified body shall have documented procedures and contractual arrangements with manufacturers in place relating to the manufacturers' information obligations and the assessment of changes to:
> — the approved quality management system or systems or to the product-range covered,
> — the approved design of a device,
> — the intended use of or claims made for the device,
> — the approved type of a device, and
> — any substance incorporated in or utilised for the manufacturing of a device and being subject to the specific procedures in accordance with Section 4.5.6.
> The procedures and contractual arrangements referred to in the first paragraph shall include measures for checking the significance of the changes referred to in the first paragraph.
> In accordance with its documented procedures, the notified body in question shall:
> — ensure that manufacturers submit for prior approval plans for changes as referred to in the first paragraph and relevant information relating to such changes,
> — assess the changes proposed and verify whether, after these changes, the quality management system, or the design of a device or type of a device, still meets the requirements of this Regulation, and
> — notify the manufacturer of its decision and provide a report or as applicable a supplementary report, which shall contain the justified conclusions of its assessment.

`MDR:anx:VII:s29:p1`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.10. Surveillance activities and post-certification monitoring: The notified body shall have documented procedures:
> — defining how and when surveillance activities of manufacturers are to be conducted. Those procedures shall include arrangements for unannounced on-site audits of manufacturers and, where applicable, subcontractors and suppliers carrying out product tests and the monitoring of compliance with any conditions binding manufacturers and associated with certification decisions, such as updates to clinical data at defined intervals,
> — for screening relevant sources of scientific and clinical data and post-market information relating to the scope of their designation. Such information shall be taken into account in the planning and conduct of surveillance activities, and
> — to review vigilance data to which they have access under Article 92(2) in order to estimate its impact, if any, on the validity of existing certificates. The results of the evaluation and any decisions taken shall be thoroughly documented.
> The notified body in question shall, upon receipt of information about vigilance cases from a manufacturer or competent authorities, decide which of the following options to apply:
> — not to take action on the basis that the vigilance case is clearly not related to the certification granted,
> — observe the manufacturer's and competent authority's activities and the results of the manufacturer's investigation so as to determine whether the certification granted is at risk or whether adequate corrective action has been taken,
> — perform extraordinary surveillance measures, such as document reviews, short-notice or unannounced audits and product testing, where it is likely that the certification granted is at risk,
> — increase the frequency of surveillance audits,
> — review specific products or processes on the occasion of the next audit of the manufacturer, or
> — take any other relevant measure.
> In relation to surveillance audits of manufacturers, the notified body shall have documented procedures to:
> — conduct surveillance audits of the manufacturer on at least an annual basis which shall be planned and conducted in line with the relevant requirements in Section 4.5,
> — ensure adequate assessment of the manufacturer's documentation on, and application of the provisions on, vigilance, the post-market surveillance, and PMCF,
> — sample and test devices and technical documentation, during audits, according to pre-defined sampling criteria and testing procedures to ensure that the manufacturer continuously applies the approved quality management system,

`MDR:anx:VII:s29:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.10. Surveillance activities and post-certification monitoring: — ensure that the manufacturer complies with the documentation and information obligations laid down in the relevant Annexes and that its procedures take into account best practices in the implementation of quality management systems,
> — ensure that the manufacturer does not use quality management system or device approvals in a misleading manner,
> — gather sufficient information to determine if the quality management system continues to comply with the requirements of this Regulation,
> — ask the manufacturer, if non-conformities are detected, for corrections, corrective actions and, where applicable, preventive actions, and
> — where necessary, impose specific restrictions on the relevant certificate, or suspend or withdraw it.
> The notified body shall, if listed as part of the conditions for certification:
> — conduct an in-depth review of the clinical evaluation as most recently updated by the manufacturer based on the manufacturer's post-market surveillance, on its PMCF and on clinical literature relevant to the condition being treated with the device or on clinical literature relevant to similar devices,
> — clearly document the outcome of the in-depth review and address any specific concerns to the manufacturer or impose any specific conditions on it, and
> — ensure that the clinical evaluation as most recently updated, is appropriately reflected in the instructions for use and, where applicable, the summary of safety and performance.

`MDR:anx:VII:s30`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.11. Re-certification: The notified body shall have documented procedures in place relating to the re-certification reviews and the renewal of certificates. Re-certification of approved quality management systems or EU technical documentation assessment certificates or EU type-examination certificates shall occur at least every five years.
> The notified body shall have documented procedures relating to renewals of EU technical documentation assessment certificates and EU type-examination certificates and those procedures shall require the manufacturer in question to submit a summary of changes and scientific findings for the device, including:
> (a) all changes to the originally approved device, including changes not yet notified,
> (b) experience gained from post-market surveillance,
> (c) experience from risk management,
> (d) experience from updating the proof of compliance with the general safety and performance requirements set out in Annex I,
> (e) experience from reviews of the clinical evaluation, including the results of any clinical investigations and PMCF,
> (f) changes to the requirements, to components of the device or to the scientific or regulatory environment,
> (g) changes to applied or new harmonised standards, CS or equivalent documents, and
> (h) changes in medical, scientific and technical knowledge, such as:
> — new treatments,
> — changes in test methods,
> — new scientific findings on materials and components, including findings on their biocompatibility,
> — experience from studies on comparable devices,
> — data from registers and registries,
> — experience from clinical investigations with comparable devices.
> The notified body shall have documented procedures to assess the information referred to in the second paragraph and shall pay particular attention to clinical data from post-market surveillance and PMCF activities undertaken since the previous certification or re-certification, including appropriate updates to manufacturers' clinical evaluation reports.
> For the decision on re-certification, the notified body in question shall use the same methods and principles as for the initial certification decision. If necessary, separate forms shall be established for re-certification taking into account the steps taken for certification such as application and application review.

**Answer**

```json
{"id": "q75", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q77

**Question:** Does an AI system that is a medical device go through one conformity assessment or two?

- v2 note: AIA Art. 43(3): the MDR procedure, with the AI requirements inside it; MDR Art. 52
- expected articles (v2): AIA:art:43, MDR:art:52
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:43:3`: "the provider shall follow the relevant conformity assessment procedure as required under those legal acts"
- evidence `MDR:art:52:1`: "in accordance with the applicable conformity assessment procedures set out in Annexes IX to XI"

**Candidate units (20)**

`AIA:art:43:1`

> AIA Article 43 Conformity assessment, paragraph 1: For high-risk AI systems listed in point 1 of Annex III, where, in demonstrating the compliance of a high-risk AI system with the requirements set out in Section 2, the provider has applied harmonised standards referred to in Article 40, or, where applicable, common specifications referred to in Article 41, the provider shall opt for one of the following conformity assessment procedures based on:
> (a) the internal control referred to in Annex VI; or
> (b) the assessment of the quality management system and the assessment of the technical documentation, with the involvement of a notified body, referred to in Annex VII.
> In demonstrating the compliance of a high-risk AI system with the requirements set out in Section 2, the provider shall follow the conformity assessment procedure set out in Annex VII where:
> (a) harmonised standards referred to in Article 40 do not exist, and common specifications referred to in Article 41 are not available;
> (b) the provider has not applied, or has applied only part of, the harmonised standard;
> (c) the common specifications referred to in point (a) exist, but the provider has not applied them;
> (d) one or more of the harmonised standards referred to in point (a) has been published with a restriction, and only on the part of the standard that was restricted.
> For the purposes of the conformity assessment procedure referred to in Annex VII, the provider may choose any of the notified bodies. However, where the high-risk AI system is intended to be put into service by law enforcement, immigration or asylum authorities or by Union institutions, bodies, offices or agencies, the market surveillance authority referred to in Article 74(8) or (9), as applicable, shall act as a notified body.

`AIA:art:43:2`

> AIA Article 43 Conformity assessment, paragraph 2: For high-risk AI systems referred to in points 2 to 8 of Annex III, providers shall follow the conformity assessment procedure based on internal control as referred to in Annex VI, which does not provide for the involvement of a notified body.

`AIA:art:43:3`

> AIA Article 43 Conformity assessment, paragraph 3: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, the provider shall follow the relevant conformity assessment procedure as required under those legal acts. The requirements set out in Section 2 of this Chapter shall apply to those high-risk AI systems and shall be part of that assessment. Points 4.3., 4.4., 4.5. and the fifth paragraph of point 4.6 of Annex VII shall also apply.
> For the purposes of that assessment, notified bodies which have been notified under those legal acts shall be entitled to control the conformity of the high-risk AI systems with the requirements set out in Section 2, provided that the compliance of those notified bodies with requirements laid down in Article 31(4), (5), (10) and (11) has been assessed in the context of the notification procedure under those legal acts.
> Where a legal act listed in Section A of Annex I enables the product manufacturer to opt out from a third-party conformity assessment, provided that that manufacturer has applied all harmonised standards covering all the relevant requirements, that manufacturer may use that option only if it has also applied harmonised standards or, where applicable, common specifications referred to in Article 41, covering all requirements set out in Section 2 of this Chapter.

`AIA:art:43:4`

> AIA Article 43 Conformity assessment, paragraph 4: High-risk AI systems that have already been subject to a conformity assessment procedure shall undergo a new conformity assessment procedure in the event of a substantial modification, regardless of whether the modified system is intended to be further distributed or continues to be used by the current deployer.
> For high-risk AI systems that continue to learn after being placed on the market or put into service, changes to the high-risk AI system and its performance that have been pre-determined by the provider at the moment of the initial conformity assessment and are part of the information contained in the technical documentation referred to in point 2(f) of Annex IV, shall not constitute a substantial modification.

`AIA:art:43:5`

> AIA Article 43 Conformity assessment, paragraph 5: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend Annexes VI and VII by updating them in light of technical progress.

`AIA:art:43:6`

> AIA Article 43 Conformity assessment, paragraph 6: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend paragraphs 1 and 2 of this Article in order to subject high-risk AI systems referred to in points 2 to 8 of Annex III to the conformity assessment procedure referred to in Annex VII or parts thereof. The Commission shall adopt such delegated acts taking into account the effectiveness of the conformity assessment procedure based on internal control referred to in Annex VI in preventing or minimising the risks to health and safety and protection of fundamental rights posed by such systems, as well as the availability of adequate capacities and resources among notified bodies.

`MDR:art:52:1`

> MDR Article 52 Conformity assessment procedures, paragraph 1: Prior to placing a device on the market, manufacturers shall undertake an assessment of the conformity of that device, in accordance with the applicable conformity assessment procedures set out in Annexes IX to XI.

`MDR:art:52:2`

> MDR Article 52 Conformity assessment procedures, paragraph 2: Prior to putting into service a device that is not placed on the market, manufacturers shall undertake an assessment of the conformity of that device, in accordance with the applicable conformity assessment procedures set out in Annexes IX to XI.

`MDR:art:52:3`

> MDR Article 52 Conformity assessment procedures, paragraph 3: Manufacturers of class III devices, other than custom-made or investigational devices, shall be subject to a conformity assessment as specified in Annex IX. Alternatively, the manufacturer may choose to apply a conformity assessment as specified in Annex X coupled with a conformity assessment as specified in Annex XI.

`MDR:art:52:4`

> MDR Article 52 Conformity assessment procedures, paragraph 4: Manufacturers of class IIb devices, other than custom-made or investigational devices, shall be subject to a conformity assessment as specified in Chapters I and III of Annex IX, and including an assessment of the technical documentation as specified in Section 4 of that Annex of at least one representative device per generic device group.
> However, for class IIb implantable devices, except sutures, staples, dental fillings, dental braces, tooth crowns, screws, wedges, plates, wires, pins, clips and connectors, the assessment of the technical documentation as specified in Section 4 of Annex IX shall apply for every device.
> Alternatively, the manufacturer may choose to apply a conformity assessment based on type examination as specified in Annex X coupled with a conformity assessment based on product conformity verification as specified in Annex XI.

`MDR:art:52:5`

> MDR Article 52 Conformity assessment procedures, paragraph 5: Where justified in view of well-established technologies, similar to those used in the exempted devices listed in the second subparagraph of paragraph 4 of this Article, being used in other class IIb implantable devices, or where justified in order to protect the health and safety of patients, users or other persons or other aspects of public health, the Commission is empowered to adopt delegated acts in accordance with Article 115 to amend that list by adding other types of class IIb implantable devices to that list or removing devices therefrom.

`MDR:art:52:6`

> MDR Article 52 Conformity assessment procedures, paragraph 6: Manufacturers of class IIa devices, other than custom-made or investigational devices, shall be subject to a conformity assessment as specified in Chapters I and III of Annex IX, and including an assessment of the technical documentation as specified in Section 4 of that Annex of at least one representative device for each category of devices.
> Alternatively, the manufacturer may choose to draw up the technical documentation set out in Annexes II and III coupled with a conformity assessment as specified in Section 10 or Section 18 of Annex XI. The assessment of the technical documentation shall apply for at least one representative device for each category of devices.

`MDR:art:52:7`

> MDR Article 52 Conformity assessment procedures, paragraph 7: Manufacturers of class I devices, other than custom-made or investigational devices, shall declare the conformity of their products by issuing the EU declaration of conformity referred to in Article 19 after drawing up the technical documentation set out in Annexes II and III. If those devices are placed on the market in sterile condition, have a measuring function or are reusable surgical instruments, the manufacturer shall apply the procedures set out in Chapters I and III of Annex IX, or in Part A of Annex XI. However, the involvement of the notified body in those procedures shall be limited:
> (a) in the case of devices placed on the market in sterile condition, to the aspects relating to establishing, securing and maintaining sterile conditions;
> (b) in the case of devices with a measuring function, to the aspects relating to the conformity of the devices with the metrological requirements;
> (c) in the case of reusable surgical instruments, to the aspects relating to the reuse of the device, in particular cleaning, disinfection, sterilization, maintenance and functional testing and the related instructions for use.

`MDR:art:52:8`

> MDR Article 52 Conformity assessment procedures, paragraph 8: Manufacturers of custom-made devices shall follow the procedure set out in Annex XIII and draw up the statement set out in Section 1 of that Annex before placing such devices on the market.
> In addition to the procedure applicable pursuant to the first subparagraph, manufacturers of class III custom-made implantable devices shall be subject to the conformity assessment as specified in Chapter I of Annex IX. Alternatively, the manufacturer may choose to apply a conformity assessment as specified in Part A of Annex XI.

`MDR:art:52:9`

> MDR Article 52 Conformity assessment procedures, paragraph 9: In addition to the procedures applicable pursuant to paragraph 3, 4, 6, or 7 of this Article, in the case of devices referred to in the first subparagraph of Article 1(8), the procedure specified in Section 5.2 of Annex IX or Section 6 of Annex X, as applicable, shall also apply.

`MDR:art:52:10`

> MDR Article 52 Conformity assessment procedures, paragraph 10: In addition to the procedures applicable pursuant to paragraph 3, 4, 6, or 7 of this Article, in the case of devices that are covered by this Regulation in accordance with point (f) or (g) of Article 1(6) and with the first subparagraph of Article 1(10), the procedure specified in Section 5.3 of Annex IX or Section 6 of Annex X, as applicable, shall also apply.

`MDR:art:52:11`

> MDR Article 52 Conformity assessment procedures, paragraph 11: In addition to the procedures applicable pursuant to paragraph 3, 4, 6, or 7, in the case of devices that are composed of substances or of combinations of substances that are intended to be introduced into the human body via a body orifice or applied to the skin and that are absorbed by or locally dispersed in the human body, the procedure specified in Section 5.4 of Annex IX or Section 6 of Annex X, as applicable, shall also apply.

`MDR:art:52:12`

> MDR Article 52 Conformity assessment procedures, paragraph 12: The Member State in which the notified body is established may require that all or certain documents, including the technical documentation, audit, assessment and inspection reports, relating to the procedures referred to in paragraphs 1 to 7 and 9 to 11 be made available in an official Union language(s) determined by that Member State. In the absence of such requirement, those documents shall be available in any official Union language acceptable to the notified body.

`MDR:art:52:13`

> MDR Article 52 Conformity assessment procedures, paragraph 13: Investigational devices shall be subject to the requirements set out in Articles 62 to 81.

`MDR:art:52:14`

> MDR Article 52 Conformity assessment procedures, paragraph 14: The Commission may, by means of implementing acts, specify detailed arrangements and procedural aspects with a view to ensuring the harmonised application of the conformity assessment procedures by the notified bodies for any of the following aspects:
> (a) the frequency and the sampling basis of the assessment of the technical documentation on a representative basis as set out in the third paragraph of Section 2.3 and in Section 3.5 of Annex IX in the case of class IIa and class IIb devices, and in Section 10.2 of Annex XI in the case of class IIa devices;
> (b) the minimum frequency of unannounced on-site audits and sample tests to be conducted by notified bodies in accordance with Section 3.4 of Annex IX, taking into account the risk-class and the type of device;
> (c) the physical, laboratory or other tests to be carried out by notified bodies in the context of sample tests, assessment of the technical documentation and type examination in accordance with Sections 3.4 and 4.3 of Annex IX, Section 3 of Annex X and Section 15 of Annex XI.
> The implementing acts referred to in the first subparagraph shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "q77", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q79

**Question:** Which public EU databases exist for high-risk AI systems and for medical devices, and who runs them?

- v2 note: AIA Art. 71 and MDR Art. 33 (Eudamed); the Commission runs both
- expected articles (v2): AIA:art:71, MDR:art:33
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:71:1`: "set up and maintain an EU database containing information"
- evidence `MDR:art:33:1`: "to enable the public to be adequately informed about devices placed on the market"

**Candidate units (15)**

`AIA:art:71:1`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 1: The Commission shall, in collaboration with the Member States, set up and maintain an EU database containing information referred to in paragraphs 2 and 3 of this Article concerning high-risk AI systems referred to in Article 6(2) which are registered in accordance with Articles 49 and 60 and AI systems that are not considered as high-risk pursuant to Article 6(3) and which are registered in accordance with Article 6(4) and Article 49. When setting the functional specifications of such database, the Commission shall consult the relevant experts, and when updating the functional specifications of such database, the Commission shall consult the Board.

`AIA:art:71:2`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 2: The data listed in Sections A and B of Annex VIII shall be entered into the EU database by the provider or, where applicable, by the authorised representative.

`AIA:art:71:3`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 3: The data listed in Section C of Annex VIII shall be entered into the EU database by the deployer who is, or who acts on behalf of, a public authority, agency or body, in accordance with Article 49(3) and (4).

`AIA:art:71:4`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 4: With the exception of the section referred to in Article 49(4) and Article 60(4), point (c), the information contained in the EU database registered in accordance with Article 49 shall be accessible and publicly available in a user-friendly manner. The information should be easily navigable and machine-readable. The information registered in accordance with Article 60 shall be accessible only to market surveillance authorities and the Commission, unless the prospective provider or provider has given consent for also making the information accessible the public.

`AIA:art:71:5`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 5: The EU database shall contain personal data only in so far as necessary for collecting and processing information in accordance with this Regulation. That information shall include the names and contact details of natural persons who are responsible for registering the system and have the legal authority to represent the provider or the deployer, as applicable.

`AIA:art:71:6`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 6: The Commission shall be the controller of the EU database. It shall make available to providers, prospective providers and deployers adequate technical and administrative support. The EU database shall comply with the applicable accessibility requirements.

`MDR:art:33:1`

> MDR Article 33 European database on medical devices, paragraph 1: The Commission, after consulting the MDCG, shall set up, maintain and manage the European database on medical devices (‘Eudamed’) for the following purposes:
> (a) to enable the public to be adequately informed about devices placed on the market, the corresponding certificates issued by notified bodies and about the relevant economic operators;
> (b) to enable unique identification of devices within the internal market and to facilitate their traceability;
> (c) to enable the public to be adequately informed about clinical investigations and to enable sponsors of clinical investigations to comply with obligations under Articles 62 to 80, Article 82, and any acts adopted pursuant to Article 81;
> (d) to enable manufacturers to comply with the information obligations laid down in Articles 87 to 90 or in any acts adopted pursuant to Article 91;
> (e) to enable the competent authorities of the Member States and the Commission to carry out their tasks relating to this Regulation on a well-informed basis and to enhance the cooperation between them.

`MDR:art:33:2`

> MDR Article 33 European database on medical devices, paragraph 2: Eudamed shall include the following electronic systems:
> (a) the electronic system for registration of devices referred to in Article 29(4);
> (b) the UDI-database referred to in Article 28;
> (c) the electronic system on registration of economic operators referred to in Article 30;
> (d) the electronic system on notified bodies and on certificates referred to in Article 57;
> (e) the electronic system on clinical investigations referred to in Article 73;
> (f) the electronic system on vigilance and post-market surveillance referred to in Article 92;
> (g) the electronic system on market surveillance referred to in Article 100.

`MDR:art:33:3`

> MDR Article 33 European database on medical devices, paragraph 3: When designing Eudamed the Commission shall give due consideration to compatibility with national databases and national web-interfaces to allow for import and export of data.

`MDR:art:33:4`

> MDR Article 33 European database on medical devices, paragraph 4: The data shall be entered into Eudamed by the Member States, notified bodies, economic operators and sponsors as specified in the provisions on the electronic systems referred to in paragraph 2. The Commission shall provide for technical and administrative support to users of Eudamed.

`MDR:art:33:5`

> MDR Article 33 European database on medical devices, paragraph 5: All the information collated and processed by Eudamed shall be accessible to the Member States and to the Commission. The information shall be accessible to notified bodies, economic operators, sponsors and the public to the extent specified in the provisions on the electronic systems referred to in paragraph 2.
> The Commission shall ensure that public parts of Eudamed are presented in a user-friendly and easily-searchable format.

`MDR:art:33:6`

> MDR Article 33 European database on medical devices, paragraph 6: Eudamed shall contain personal data only insofar as necessary for the electronic systems referred to in paragraph 2 of this Article to collate and process information in accordance with this Regulation. Personal data shall be kept in a form which permits identification of data subjects for periods no longer than those referred to in Article 10(8).

`MDR:art:33:7`

> MDR Article 33 European database on medical devices, paragraph 7: The Commission and the Member States shall ensure that data subjects may effectively exercise their rights to information, of access, to rectification and to object in accordance with Regulation (EC) No 45/2001 and Directive 95/46/EC, respectively. They shall also ensure that data subjects may effectively exercise the right of access to data relating to them, and the right to have inaccurate or incomplete data corrected and erased. Within their respective responsibilities, the Commission and the Member States shall ensure that inaccurate and unlawfully processed data are deleted, in accordance with the applicable legislation. Corrections and deletions shall be carried out as soon as possible, but no later than 60 days after a request is made by a data subject.

`MDR:art:33:8`

> MDR Article 33 European database on medical devices, paragraph 8: The Commission shall, by means of implementing acts, lay down the detailed arrangements necessary for the setting up and maintenance of Eudamed. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3). When adopting those implementing acts, the Commission shall ensure that, as far as possible, the system is developed in such a way as to avoid having to enter the same information twice within the same module or in different modules of the system.

`MDR:art:33:9`

> MDR Article 33 European database on medical devices, paragraph 9: In relation to its responsibilities under this Article and the processing of personal data involved therein, the Commission shall be considered to be the controller of Eudamed and its electronic systems.

**Answer**

```json
{"id": "q79", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q81

**Question:** Is a wellness or lifestyle app a medical device?

- v2 note: Recital 19: no. Art. 2(1) defines the term but does not name lifestyle software, not in expected
- expected articles (v2): MDR:rct:19
- suggested type: `condition_or_exception`
- regulations: MDR
- evidence `MDR:rct:19`: "software intended for life-style and well-being purposes is not a medical device"

**Candidate units (1)**

`MDR:rct:19`

> MDR Recital 19: It is necessary to clarify that software in its own right, when specifically intended by the manufacturer to be used for one or more of the medical purposes set out in the definition of a medical device, qualifies as a medical device, while software for general purposes, even when used in a healthcare setting, or software intended for life-style and well-being purposes is not a medical device. The qualification of software, either as a device or an accessory, is independent of the software's location or the type of interconnection between the software and a device.

**Answer**

```json
{"id": "q81", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q83

**Question:** Is a program that just follows if-then rules written by people an AI system under the AI Act?

- v2 note: Recital 12 says no; Art. 3(1) defines 'AI system'
- expected articles (v2): AIA:rct:12, AIA:art:3
- suggested type: `condition_or_exception`
- regulations: AIA
- evidence `AIA:rct:12`: "should not cover systems that are based on the rules defined solely by natural persons to automatically execute operations"
- evidence `AIA:art:3:p1`: "infers, from the input it receives, how to generate outputs"

**Candidate units (9)**

`AIA:rct:12`

> AIA Recital 12: The notion of ‘AI system’ in this Regulation should be clearly defined and should be closely aligned with the work of international organisations working on AI to ensure legal certainty, facilitate international convergence and wide acceptance, while providing the flexibility to accommodate the rapid technological developments in this field. Moreover, the definition should be based on key characteristics of AI systems that distinguish it from simpler traditional software systems or programming approaches and should not cover systems that are based on the rules defined solely by natural persons to automatically execute operations. A key characteristic of AI systems is their capability to infer. This capability to infer refers to the process of obtaining the outputs, such as predictions, content, recommendations, or decisions, which can influence physical and virtual environments, and to a capability of AI systems to derive models or algorithms, or both, from inputs or data. The techniques that enable inference while building an AI system include machine learning approaches that learn from data how to achieve certain objectives, and logic- and knowledge-based approaches that infer from encoded knowledge or symbolic representation of the task to be solved. The capacity of an AI system to infer transcends basic data processing by enabling learning, reasoning or modelling. The term ‘machine-based’ refers to the fact that AI systems run on machines. The reference to explicit or implicit objectives underscores that AI systems can operate according to explicit defined objectives or to implicit objectives. The objectives of the AI system may be different from the intended purpose of the AI system in a specific context. For the purposes of this Regulation, environments should be understood to be the contexts in which the AI systems operate, whereas outputs generated by the AI system reflect different functions performed by AI systems and include predictions, content, recommendations or decisions. AI systems are designed to operate with varying levels of autonomy, meaning that they have some degree of independence of actions from human involvement and of capabilities to operate without human intervention. The adaptiveness that an AI system could exhibit after deployment, refers to self-learning capabilities, allowing the system to change while in use. AI systems can be used on a stand-alone basis or as a component of a product, irrespective of whether the system is physically integrated into the product (embedded) or serves the functionality of the product without being integrated therein (non-embedded).

`AIA:art:3:p1`

> AIA Article 3 Definitions: For the purposes of this Regulation, the following definitions apply:
> (1) ‘AI system’ means a machine-based system that is designed to operate with varying levels of autonomy and that may exhibit adaptiveness after deployment, and that, for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments;
> (2) ‘risk’ means the combination of the probability of an occurrence of harm and the severity of that harm;
> (3) ‘provider’ means a natural or legal person, public authority, agency or other body that develops an AI system or a general-purpose AI model or that has an AI system or a general-purpose AI model developed and places it on the market or puts the AI system into service under its own name or trademark, whether for payment or free of charge;
> (4) ‘deployer’ means a natural or legal person, public authority, agency or other body using an AI system under its authority except where the AI system is used in the course of a personal non-professional activity;
> (5) ‘authorised representative’ means a natural or legal person located or established in the Union who has received and accepted a written mandate from a provider of an AI system or a general-purpose AI model to, respectively, perform and carry out on its behalf the obligations and procedures established by this Regulation;
> (6) ‘importer’ means a natural or legal person located or established in the Union that places on the market an AI system that bears the name or trademark of a natural or legal person established in a third country;
> (7) ‘distributor’ means a natural or legal person in the supply chain, other than the provider or the importer, that makes an AI system available on the Union market;
> (8) ‘operator’ means a provider, product manufacturer, deployer, authorised representative, importer or distributor;
> (9) ‘placing on the market’ means the first making available of an AI system or a general-purpose AI model on the Union market;
> (10) ‘making available on the market’ means the supply of an AI system or a general-purpose AI model for distribution or use on the Union market in the course of a commercial activity, whether in return for payment or free of charge;

`AIA:art:3:p2`

> AIA Article 3 Definitions: (11) ‘putting into service’ means the supply of an AI system for first use directly to the deployer or for own use in the Union for its intended purpose;
> (12) ‘intended purpose’ means the use for which an AI system is intended by the provider, including the specific context and conditions of use, as specified in the information supplied by the provider in the instructions for use, promotional or sales materials and statements, as well as in the technical documentation;
> (13) ‘reasonably foreseeable misuse’ means the use of an AI system in a way that is not in accordance with its intended purpose, but which may result from reasonably foreseeable human behaviour or interaction with other systems, including other AI systems;
> (14) ‘safety component’ means a component of a product or of an AI system which fulfils a safety function for that product or AI system, or the failure or malfunctioning of which endangers the health and safety of persons or property;
> (15) ‘instructions for use’ means the information provided by the provider to inform the deployer of, in particular, an AI system’s intended purpose and proper use;
> (16) ‘recall of an AI system’ means any measure aiming to achieve the return to the provider or taking out of service or disabling the use of an AI system made available to deployers;
> (17) ‘withdrawal of an AI system’ means any measure aiming to prevent an AI system in the supply chain being made available on the market;
> (18) ‘performance of an AI system’ means the ability of an AI system to achieve its intended purpose;
> (19) ‘notifying authority’ means the national authority responsible for setting up and carrying out the necessary procedures for the assessment, designation and notification of conformity assessment bodies and for their monitoring;
> (20) ‘conformity assessment’ means the process of demonstrating whether the requirements set out in Chapter III, Section 2 relating to a high-risk AI system have been fulfilled;
> (21) ‘conformity assessment body’ means a body that performs third-party conformity assessment activities, including testing, certification and inspection;
> (22) ‘notified body’ means a conformity assessment body notified in accordance with this Regulation and other relevant Union harmonisation legislation;

`AIA:art:3:p3`

> AIA Article 3 Definitions: (23) ‘substantial modification’ means a change to an AI system after its placing on the market or putting into service which is not foreseen or planned in the initial conformity assessment carried out by the provider and as a result of which the compliance of the AI system with the requirements set out in Chapter III, Section 2 is affected or results in a modification to the intended purpose for which the AI system has been assessed;
> (24) ‘CE marking’ means a marking by which a provider indicates that an AI system is in conformity with the requirements set out in Chapter III, Section 2 and other applicable Union harmonisation legislation providing for its affixing;
> (25) ‘post-market monitoring system’ means all activities carried out by providers of AI systems to collect and review experience gained from the use of AI systems they place on the market or put into service for the purpose of identifying any need to immediately apply any necessary corrective or preventive actions;
> (26) ‘market surveillance authority’ means the national authority carrying out the activities and taking the measures pursuant to Regulation (EU) 2019/1020;
> (27) ‘harmonised standard’ means a harmonised standard as defined in Article 2(1), point (c), of Regulation (EU) No 1025/2012;
> (28) ‘common specification’ means a set of technical specifications as defined in Article 2, point (4) of Regulation (EU) No 1025/2012, providing means to comply with certain requirements established under this Regulation;
> (29) ‘training data’ means data used for training an AI system through fitting its learnable parameters;
> (30) ‘validation data’ means data used for providing an evaluation of the trained AI system and for tuning its non-learnable parameters and its learning process in order, inter alia, to prevent underfitting or overfitting;
> (31) ‘validation data set’ means a separate data set or part of the training data set, either as a fixed or variable split;
> (32) ‘testing data’ means data used for providing an independent evaluation of the AI system in order to confirm the expected performance of that system before its placing on the market or putting into service;
> (33) ‘input data’ means data provided to or directly acquired by an AI system on the basis of which the system produces an output;

`AIA:art:3:p4`

> AIA Article 3 Definitions: (34) ‘biometric data’ means personal data resulting from specific technical processing relating to the physical, physiological or behavioural characteristics of a natural person, such as facial images or dactyloscopic data;
> (35) ‘biometric identification’ means the automated recognition of physical, physiological, behavioural, or psychological human features for the purpose of establishing the identity of a natural person by comparing biometric data of that individual to biometric data of individuals stored in a database;
> (36) ‘biometric verification’ means the automated, one-to-one verification, including authentication, of the identity of natural persons by comparing their biometric data to previously provided biometric data;
> (37) ‘special categories of personal data’ means the categories of personal data referred to in Article 9(1) of Regulation (EU) 2016/679, Article 10 of Directive (EU) 2016/680 and Article 10(1) of Regulation (EU) 2018/1725;
> (38) ‘sensitive operational data’ means operational data related to activities of prevention, detection, investigation or prosecution of criminal offences, the disclosure of which could jeopardise the integrity of criminal proceedings;
> (39) ‘emotion recognition system’ means an AI system for the purpose of identifying or inferring emotions or intentions of natural persons on the basis of their biometric data;
> (40) ‘biometric categorisation system’ means an AI system for the purpose of assigning natural persons to specific categories on the basis of their biometric data, unless it is ancillary to another commercial service and strictly necessary for objective technical reasons;
> (41) ‘remote biometric identification system’ means an AI system for the purpose of identifying natural persons, without their active involvement, typically at a distance through the comparison of a person’s biometric data with the biometric data contained in a reference database;
> (42) ‘real-time remote biometric identification system’ means a remote biometric identification system, whereby the capturing of biometric data, the comparison and the identification all occur without a significant delay, comprising not only instant identification, but also limited short delays in order to avoid circumvention;
> (43) ‘post-remote biometric identification system’ means a remote biometric identification system other than a real-time remote biometric identification system;

`AIA:art:3:p5`

> AIA Article 3 Definitions: (44) ‘publicly accessible space’ means any publicly or privately owned physical place accessible to an undetermined number of natural persons, regardless of whether certain conditions for access may apply, and regardless of the potential capacity restrictions;
> (45) ‘law enforcement authority’ means:
> (a) any public authority competent for the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including the safeguarding against and the prevention of threats to public security; or
> (b) any other body or entity entrusted by Member State law to exercise public authority and public powers for the purposes of the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including the safeguarding against and the prevention of threats to public security;
> (46) ‘law enforcement’ means activities carried out by law enforcement authorities or on their behalf for the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including safeguarding against and preventing threats to public security;
> (47) ‘AI Office’ means the Commission’s function of contributing to the implementation, monitoring and supervision of AI systems and general-purpose AI models, and AI governance, provided for in Commission Decision of 24 January 2024; references in this Regulation to the AI Office shall be construed as references to the Commission;
> (48) ‘national competent authority’ means a notifying authority or a market surveillance authority; as regards AI systems put into service or used by Union institutions, agencies, offices and bodies, references to national competent authorities or market surveillance authorities in this Regulation shall be construed as references to the European Data Protection Supervisor;
> (49) ‘serious incident’ means an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following:
> (a) the death of a person, or serious harm to a person’s health;
> (b) a serious and irreversible disruption of the management or operation of critical infrastructure;
> (c) the infringement of obligations under Union law intended to protect fundamental rights;
> (d) serious harm to property or the environment;
> (50) ‘personal data’ means personal data as defined in Article 4, point (1), of Regulation (EU) 2016/679;
> (51) ‘non-personal data’ means data other than personal data as defined in Article 4, point (1), of Regulation (EU) 2016/679;

`AIA:art:3:p6`

> AIA Article 3 Definitions: (52) ‘profiling’ means profiling as defined in Article 4, point (4), of Regulation (EU) 2016/679;
> (53) ‘real-world testing plan’ means a document that describes the objectives, methodology, geographical, population and temporal scope, monitoring, organisation and conduct of testing in real-world conditions;
> (54) ‘sandbox plan’ means a document agreed between the participating provider and the competent authority describing the objectives, conditions, timeframe, methodology and requirements for the activities carried out within the sandbox;
> (55) ‘AI regulatory sandbox’ means a controlled framework set up by a competent authority which offers providers or prospective providers of AI systems the possibility to develop, train, validate and test, where appropriate in real-world conditions, an innovative AI system, pursuant to a sandbox plan for a limited time under regulatory supervision;
> (56) ‘AI literacy’ means skills, knowledge and understanding that allow providers, deployers and affected persons, taking into account their respective rights and obligations in the context of this Regulation, to make an informed deployment of AI systems, as well as to gain awareness about the opportunities and risks of AI and possible harm it can cause;
> (57) ‘testing in real-world conditions’ means the temporary testing of an AI system for its intended purpose in real-world conditions outside a laboratory or otherwise simulated environment, with a view to gathering reliable and robust data and to assessing and verifying the conformity of the AI system with the requirements of this Regulation and it does not qualify as placing the AI system on the market or putting it into service within the meaning of this Regulation, provided that all the conditions laid down in Article 57 or 60 are fulfilled;
> (58) ‘subject’, for the purpose of real-world testing, means a natural person who participates in testing in real-world conditions;
> (59) ‘informed consent’ means a subject’s freely given, specific, unambiguous and voluntary expression of his or her willingness to participate in a particular testing in real-world conditions, after having been informed of all aspects of the testing that are relevant to the subject’s decision to participate;
> (60) ‘deep fake’ means AI-generated or manipulated image, audio or video content that resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful;

`AIA:art:3:p7`

> AIA Article 3 Definitions: (61) ‘widespread infringement’ means any act or omission contrary to Union law protecting the interest of individuals, which:
> (a) has harmed or is likely to harm the collective interests of individuals residing in at least two Member States other than the Member State in which:
> (i) the act or omission originated or took place;
> (ii) the provider concerned, or, where applicable, its authorised representative is located or established; or
> (iii) the deployer is established, when the infringement is committed by the deployer;
> (b) has caused, causes or is likely to cause harm to the collective interests of individuals and has common features, including the same unlawful practice or the same interest being infringed, and is occurring concurrently, committed by the same operator, in at least three Member States;
> (62) ‘critical infrastructure’ means critical infrastructure as defined in Article 2, point (4), of Directive (EU) 2022/2557;
> (63) ‘general-purpose AI model’ means an AI model, including where such an AI model is trained with a large amount of data using self-supervision at scale, that displays significant generality and is capable of competently performing a wide range of distinct tasks regardless of the way the model is placed on the market and that can be integrated into a variety of downstream systems or applications, except AI models that are used for research, development or prototyping activities before they are placed on the market;
> (64) ‘high-impact capabilities’ means capabilities that match or exceed the capabilities recorded in the most advanced general-purpose AI models;
> (65) ‘systemic risk’ means a risk that is specific to the high-impact capabilities of general-purpose AI models, having a significant impact on the Union market due to their reach, or due to actual or reasonably foreseeable negative effects on public health, safety, public security, fundamental rights, or the society as a whole, that can be propagated at scale across the value chain;
> (66) ‘general-purpose AI system’ means an AI system which is based on a general-purpose AI model and which has the capability to serve a variety of purposes, both for direct use as well as for integration in other AI systems;

`AIA:art:3:p8`

> AIA Article 3 Definitions: (67) ‘floating-point operation’ means any mathematical operation or assignment involving floating-point numbers, which are a subset of the real numbers typically represented on computers by an integer of fixed precision scaled by an integer exponent of a fixed base;
> (68) ‘downstream provider’ means a provider of an AI system, including a general-purpose AI system, which integrates an AI model, regardless of whether the AI model is provided by themselves and vertically integrated or provided by another entity based on contractual relations.

**Answer**

```json
{"id": "q83", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q85

**Question:** Must the maker of an industrial machine share its sensor data with a repair shop that the owner chooses?

- v2 note: Data Act (2023/2854), not indexed. GDPR Art. 20 covers personal data of a person, not machine data
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: GDPR

**Answer**

```json
{"id": "q85", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "Data Act (2023/2854), not indexed. GDPR Art. 20 covers personal data of a person, not machine data", "grep_check": [{"pattern": "Data Act", "hits": 0}, {"pattern": "2023/2854", "hits": 1}, {"pattern": "repair", "hits": 0}]}
```

## q87

**Question:** For how many years must the maker of a smart home camera provide security updates?

- v2 note: Cyber Resilience Act (2024/2847), not indexed
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: (to fill in)

**Answer**

```json
{"id": "q87", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "Cyber Resilience Act (2024/2847), not indexed", "grep_check": [{"pattern": "2024/2847", "hits": 0}, {"pattern": "Cyber Resilience", "hits": 1}, {"pattern": "security update", "hits": 0}]}
```
