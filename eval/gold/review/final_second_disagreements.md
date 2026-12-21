# Second annotation, final: 63 disagreements

Written by `python eval/gold/second_annotation.py disagreements`. Primary: claude. Second: cohere/command-a-03-2025. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `final_adjudication.answers.jsonl`, one JSON object per line.

## f02: units

**Question:** Can a high-risk AI system be used in an emergency before its conformity assessment is finished?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - On a duly justified request, a market surveillance authority may authorise placing on the market or putting into service a specific high-risk AI system in its Member State for exceptional reasons of public security, protection of life and health, environmental protection or protection of key industrial and infrastructural assets, for a limited period while the conformity assessment is completed without undue delay. (`AIA:art:46:1`)
  - The authorisation may be issued only if the authority concludes that the system complies with the requirements of Chapter III Section 2. (`AIA:art:46:3`)
  - In a duly justified urgency, law enforcement or civil protection authorities may put such a system into service before the authorisation, provided they request it during or after the use without undue delay; if it is refused, use must stop immediately and all results and outputs must be discarded. (`AIA:art:46:2`)
  - For high-risk AI systems related to products under the Section A Annex I legislation, only the derogations of that legislation apply. (`AIA:art:46:7`)
- reference answer: Only exceptionally. A market surveillance authority may, on a justified request, authorise a specific high-risk AI system for a limited period while its conformity assessment is completed, for exceptional reasons of public security, life and health, the environment or key industrial and infrastructural assets, and only if it concludes that the system meets the Section 2 requirements. In urgent cases law enforcement or civil protection authorities may start using it before the authorisation if they request it without undue delay, but must stop and discard all outputs if it is refused; for products under the Annex I Section A legislation only that legislation's derogations apply.
- second annotator's reason: P12 states that in a duly justified situation of urgency for exceptional reasons of public security or in the case of specific, substantial and imminent threat to the life or physical safety of natural persons, law-enforcement authorities or civil protection authorities may put a specific high-risk AI system into service without the authorisation referred to in paragraph 1, provided that such authorisation is requested during or after the use without undue delay.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:43:4` | none | no |
| P2 | `AIA:art:60:2` | none | no |
| P3 | `AIA:anx:III:p2` | none | no |
| P4 | `AIA:art:17:1` | none | no |
| P5 | `AIA:art:20:1` | none | no |
| P6 | `AIA:art:46:1` | gold | no |
| P7 | `AIA:art:46:7` | gold | no |
| P8 | `AIA:rct:123` | none | no |
| P9 | `AIA:art:6:4` | none | no |
| P10 | `AIA:art:46:3` | gold | no |
| P11 | `AIA:rct:58:p2` | none | no |
| P12 | `AIA:art:46:2` | gold | yes |
| P13 | `AIA:rct:51` | none | no |
| P14 | `AIA:rct:125` | none | no |

P6 `AIA:art:46:1`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 1: By way of derogation from Article 43 and upon a duly justified request, any market surveillance authority may authorise the placing on the market or the putting into service of specific high-risk AI systems within the territory of the Member State concerned, for exceptional reasons of public security or the protection of life and health of persons, environmental protection or the protection of key industrial and infrastructural assets. That authorisation shall be for a limited period while the necessary conformity assessment procedures are being carried out, taking into account the exceptional reasons justifying the derogation. The completion of those procedures shall be undertaken without undue delay.

P7 `AIA:art:46:7`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 7: For high-risk AI systems related to products covered by Union harmonisation legislation listed in Section A of Annex I, only the derogations from the conformity assessment established in that Union harmonisation legislation shall apply.

P10 `AIA:art:46:3`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 3: The authorisation referred to in paragraph 1 shall be issued only if the market surveillance authority concludes that the high-risk AI system complies with the requirements of Section 2. The market surveillance authority shall inform the Commission and the other Member States of any authorisation issued pursuant to paragraphs 1 and 2. This obligation shall not cover sensitive operational data in relation to the activities of law-enforcement authorities.

P12 `AIA:art:46:2`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 2: In a duly justified situation of urgency for exceptional reasons of public security or in the case of specific, substantial and imminent threat to the life or physical safety of natural persons, law-enforcement authorities or civil protection authorities may put a specific high-risk AI system into service without the authorisation referred to in paragraph 1, provided that such authorisation is requested during or after the use without undue delay. If the authorisation referred to in paragraph 1 is refused, the use of the high-risk AI system shall be stopped with immediate effect and all the results and outputs of such use shall be immediately discarded.

## f05: units

**Question:** Who counts as the manufacturer when a single-use device is reprocessed?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Any natural or legal person who reprocesses a single-use device to make it suitable for further use in the Union is considered the manufacturer of the reprocessed device and assumes the manufacturer's obligations, including traceability. (`MDR:art:17:2`)
- reference answer: The reprocessor: whoever reprocesses a single-use device for further use in the Union is considered the manufacturer of the reprocessed device and takes on the manufacturer's obligations, including traceability (and is a producer under Directive 85/374/EEC).
- second annotator's reason: P7 and P9 state that the reprocessor of a single-use device is considered the manufacturer of the reprocessed device, assuming the obligations of a manufacturer under the MDR. P2 adds that the reprocessor's details must be on the label, while the original manufacturer's details are removed from the label but mentioned in the instructions for use.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:17:9` | none | no |
| P2 | `MDR:art:17:8` | none | yes |
| P3 | `MDR:art:17:4` | none | no |
| P4 | `MDR:art:17:3` | none | no |
| P5 | `MDR:art:17:10` | none | no |
| P6 | `MDR:art:11:1` | none | no |
| P7 | `MDR:art:17:2` | gold | yes |
| P8 | `MDR:art:17:1` | none | no |
| P9 | `MDR:rct:38` | acceptable instead of MDR:art:17:2 | yes |
| P10 | `MDR:anx:I:s22:p2` | none | no |
| P11 | `MDR:art:61:5` | none | no |
| P12 | `MDR:art:17:6` | none | no |
| P13 | `MDR:art:27:3` | none | no |
| P14 | `MDR:art:17:7` | none | no |

P2 `MDR:art:17:8`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 8: The name and address of the legal or natural person referred to in paragraph 2 and the other relevant information referred to in Section 23 of Annex I shall be indicated on the label and, where applicable, in the instructions for use of the reprocessed device.
> The name and address of the manufacturer of the original single-use device shall no longer appear on the label, but shall be mentioned in the instructions for use of the reprocessed device.

P7 `MDR:art:17:2`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 2: Any natural or legal person who reprocesses a single-use device to make it suitable for further use within the Union shall be considered to be the manufacturer of the reprocessed device and shall assume the obligations incumbent on manufacturers laid down in this Regulation, which include obligations relating to the traceability of the reprocessed device in accordance with Chapter III of this Regulation. The reprocessor of the device shall be considered to be a producer for the purpose of Article 3(1) of Directive 85/374/EEC.

P9 `MDR:rct:38`

> MDR Recital 38: The reprocessing and further use of single-use devices should only take place where permitted by national law and while complying with the requirements laid down in this Regulation. The reprocessor of a single-use device should be considered to be the manufacturer of the reprocessed device and should assume the obligations incumbent on manufacturers under this Regulation. Nevertheless, Member States should have the possibility of deciding that the obligations relating to reprocessing and re-use of single-use devices within a health institution or by an external reprocessor acting on its behalf may differ from the obligations on a manufacturer described in this Regulation. In principle, such divergence should only be permitted where reprocessing and reuse of single-use devices within a health institution or by an external reprocessor are compliant with CS that have been adopted, or, in the absence of such CS, with relevant harmonised standards and national provisions. The reprocessing of such devices should ensure an equivalent level of safety and performance to that of the corresponding initial single-use device.

## f06: units

**Question:** Can a hospital make a device for its own patients without meeting all the MDR requirements?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Except for the relevant general safety and performance requirements of Annex I, the MDR requirements do not apply to devices manufactured and used only within health institutions established in the Union, provided all the conditions are met. (`MDR:art:5:5`)
  - The devices must not be transferred to another legal entity, must be made and used under appropriate quality management systems, and the institution must justify that the patients' needs cannot be met, or not at the appropriate level of performance, by an equivalent device on the market. (`MDR:art:5:5`)
  - The institution must give its competent authority information on use on request, publish a declaration identifying itself and the devices and stating that they meet Annex I (with justification for any requirement not fully met), keep documentation on the facility, process, design and performance, manufacture according to it, and review clinical experience and take corrective actions. (`MDR:art:5:5`)
  - The exemption does not cover devices manufactured on an industrial scale, and Member States may require further information, restrict such devices and inspect the institutions. (`MDR:art:5:5`)
- reference answer: Yes, under conditions: devices made and used only within an EU health institution are exempt from the MDR except for the relevant Annex I general safety and performance requirements, provided they are not transferred to another legal entity, are made and used under appropriate quality management systems, and the institution justifies that no equivalent marketed device meets the patients' needs. The institution must also inform its competent authority on request, publish a declaration of conformity with Annex I, keep detailed documentation, manufacture accordingly and review clinical experience with corrective actions. The exemption does not cover industrial-scale manufacture, and Member States may restrict such devices and inspect the institutions.
- second annotator's reason: P7 states that the MDR requirements do not apply to devices manufactured and used only within health institutions, provided that certain conditions are met. P3 supports this by stating that health institutions should have the possibility of manufacturing devices in-house to address specific patient needs, with certain rules not applying.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:17:3` | none | no |
| P2 | `MDR:art:2:p1` | none | no |
| P3 | `MDR:rct:30` | none | yes |
| P4 | `MDR:art:1:15` | none | no |
| P5 | `MDR:art:97:1` | none | no |
| P6 | `MDR:rct:19` | none | no |
| P7 | `MDR:art:5:5` | gold | yes |
| P8 | `MDR:art:21:2` | none | no |
| P9 | `MDR:art:1:7` | none | no |
| P10 | `MDR:art:61:5` | none | no |
| P11 | `MDR:art:1:3` | none | no |
| P12 | `MDR:art:62:7` | none | no |
| P13 | `MDR:anx:I:s1:p1` | none | no |
| P14 | `MDR:anx:XIII` | none | no |

P3 `MDR:rct:30`

> MDR Recital 30: Health institutions should have the possibility of manufacturing, modifying and using devices in-house and thereby address, on a non-industrial scale, the specific needs of target patient groups which cannot be met at the appropriate level of performance by an equivalent device available on the market. In that context, it is appropriate to provide that certain rules of this Regulation, as regards medical devices manufactured and used only within health institutions, including hospitals as well as institutions, such as laboratories and public health institutes that support the healthcare system and/or address patient needs, but which do not treat or care for patients directly, should not apply, since the aims of this Regulation would still be met in a proportionate manner. It should be noted that the concept of ‘health institution’ does not cover establishments primarily claiming to pursue health interests or healthy lifestyles, such as gyms, spas, wellness and fitness centres. As a result, the exemption applicable to health institutions does not apply to such establishments.

P7 `MDR:art:5:5`

> MDR Article 5 Placing on the market and putting into service, paragraph 5: With the exception of the relevant general safety and performance requirements set out in Annex I, the requirements of this Regulation shall not apply to devices, manufactured and used only within health institutions established in the Union, provided that all of the following conditions are met:
> (a) the devices are not transferred to another legal entity,
> (b) manufacture and use of the devices occur under appropriate quality management systems,
> (c) the health institution justifies in its documentation that the target patient group's specific needs cannot be met, or cannot be met at the appropriate level of performance by an equivalent device available on the market,
> (d) the health institution provides information upon request on the use of such devices to its competent authority, which shall include a justification of their manufacturing, modification and use;
> (e) the health institution draws up a declaration which it shall make publicly available, including:
> (i) the name and address of the manufacturing health institution;
> (ii) the details necessary to identify the devices;
> (iii) a declaration that the devices meet the general safety and performance requirements set out in Annex I to this Regulation and, where applicable, information on which requirements are not fully met with a reasoned justification therefor,
> (f) the health institution draws up documentation that makes it possible to have an understanding of the manufacturing facility, the manufacturing process, the design and performance data of the devices, including the intended purpose, and that is sufficiently detailed to enable the competent authority to ascertain that the general safety and performance requirements set out in Annex I to this Regulation are met;
> (g) the health institution takes all necessary measures to ensure that all devices are manufactured in accordance with the documentation referred to in point (f), and
> (h) the health institution reviews experience gained from clinical use of the devices and takes all necessary corrective actions.
> Member States may require that such health institutions submit to the competent authority any further relevant information about such devices which have been manufactured and used on their territory. Member States shall retain the right to restrict the manufacture and the use of any specific type of such devices and shall be permitted access to inspect the activities of the health institutions.
> This paragraph shall not apply to devices that are manufactured on an industrial scale.

## f07: answerability

**Question:** What is the minimum amount of liability insurance a device manufacturer must take out?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The MDR sets no minimum amount: manufacturers must, proportionately to the risk class, type of device and size of the enterprise, have measures in place to provide sufficient financial coverage for their potential liability under Directive 85/374/EEC, without prejudice to more protective national measures. (`MDR:art:10:16`)
- reference answer: The MDR sets no amount. Manufacturers must have measures in place to provide sufficient financial coverage for their potential liability under Directive 85/374/EEC, proportionate to the risk class, type of device and size of the enterprise, and national law may require more.
- second annotator's reason: None of the passages provide information about the minimum amount of liability insurance a device manufacturer must take out. The passages discuss general obligations of manufacturers, distributors, and notified bodies, as well as risk management and safety requirements, but do not specify any insurance amount.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:10:1` | none | no |
| P2 | `MDR:art:14:2` | none | no |
| P3 | `MDR:rct:35` | none | no |
| P4 | `MDR:art:10:16` | gold | no |
| P5 | `MDR:anx:I:s1:p2` | none | no |
| P6 | `MDR:art:14:1` | none | no |
| P7 | `MDR:art:10:12` | none | no |
| P8 | `MDR:anx:I:s1:p1` | none | no |
| P9 | `MDR:anx:I:s19` | none | no |
| P10 | `AIA:art:31:9` | none | no |
| P11 | `MDR:anx:VII:s4` | none | no |
| P12 | `MDR:rct:31` | acceptable instead of MDR:art:10:16 | no |
| P13 | `MDR:art:95:1` | none | no |
| P14 | `MDR:art:10:14` | none | no |

P4 `MDR:art:10:16`

> MDR Article 10 General obligations of manufacturers, paragraph 16: Natural or legal persons may claim compensation for damage caused by a defective device in accordance with applicable Union and national law.
> Manufacturers shall, in a manner that is proportionate to the risk class, type of device and the size of the enterprise, have measures in place to provide sufficient financial coverage in respect of their potential liability under Directive 85/374/EEC, without prejudice to more protective measures under national law.

P12 `MDR:rct:31`

> MDR Recital 31: In view of the fact that natural or legal persons can claim compensation for damage caused by a defective device in accordance with applicable Union and national law, it is appropriate to require manufacturers to have measures in place to provide sufficient financial coverage in respect of their potential liability under Council Directive 85/374/EEC . Such measures should be proportionate to the risk class, type of device and the size of the enterprise. In this context, it is also appropriate to lay down rules concerning the facilitation, by a competent authority, of the provision of information to persons who may have been injured by a defective device.

## f08: units

**Question:** What does data protection by design ask of a company, and can a certification help it to prove that it complies?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - Both when determining the means of processing and during the processing, the controller must implement appropriate technical and organisational measures, such as pseudonymisation, designed to implement data protection principles such as data minimisation effectively and to integrate the necessary safeguards, taking into account the state of the art, the cost, the nature, scope, context and purposes of processing and the risks. (`GDPR:art:25:1`)
  - An approved certification mechanism under Article 42 may be used as an element to demonstrate compliance with data protection by design and by default. (`GDPR:art:25:3`)
  - Certification does not reduce the responsibility of the controller or processor for compliance with the GDPR. (`GDPR:art:42:4`)
- reference answer: Data protection by design requires the company, both when deciding how to process data and during processing, to implement appropriate technical and organisational measures such as pseudonymisation that put data protection principles like data minimisation into effect and build the necessary safeguards into the processing, taking into account the state of the art, cost, the nature and purposes of processing and the risks. An approved Article 42 certification can be used as an element to demonstrate compliance, but it does not reduce the company's responsibility for complying.
- second annotator's reason: P6 and P8 state what data protection by design asks of a company. P14 states that certification can help prove compliance.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:43:2` | none | no |
| P2 | `GDPR:rct:100` | none | no |
| P3 | `GDPR:art:43:9` | none | no |
| P4 | `GDPR:art:42:5` | none | no |
| P5 | `GDPR:art:42:2` | none | no |
| P6 | `GDPR:art:25:1` | gold | yes |
| P7 | `GDPR:art:42:7` | none | no |
| P8 | `GDPR:rct:78` | none | yes |
| P9 | `GDPR:art:42:4` | gold | no |
| P10 | `GDPR:art:43:6` | none | no |
| P11 | `GDPR:art:42:8` | none | no |
| P12 | `GDPR:art:42:1` | none | no |
| P13 | `GDPR:art:42:3` | none | no |
| P14 | `GDPR:art:25:3` | gold | yes |

P6 `GDPR:art:25:1`

> GDPR Article 25 Data protection by design and by default, paragraph 1: Taking into account the state of the art, the cost of implementation and the nature, scope, context and purposes of processing as well as the risks of varying likelihood and severity for rights and freedoms of natural persons posed by the processing, the controller shall, both at the time of the determination of the means for processing and at the time of the processing itself, implement appropriate technical and organisational measures, such as pseudonymisation, which are designed to implement data-protection principles, such as data minimisation, in an effective manner and to integrate the necessary safeguards into the processing in order to meet the requirements of this Regulation and protect the rights of data subjects.

P8 `GDPR:rct:78`

> GDPR Recital 78: The protection of the rights and freedoms of natural persons with regard to the processing of personal data require that appropriate technical and organisational measures be taken to ensure that the requirements of this Regulation are met. In order to be able to demonstrate compliance with this Regulation, the controller should adopt internal policies and implement measures which meet in particular the principles of data protection by design and data protection by default. Such measures could consist, inter alia, of minimising the processing of personal data, pseudonymising personal data as soon as possible, transparency with regard to the functions and processing of personal data, enabling the data subject to monitor the data processing, enabling the controller to create and improve security features. When developing, designing, selecting and using applications, services and products that are based on the processing of personal data or process personal data to fulfil their task, producers of the products, services and applications should be encouraged to take into account the right to data protection when developing and designing such products, services and applications and, with due regard to the state of the art, to make sure that controllers and processors are able to fulfil their data protection obligations. The principles of data protection by design and by default should also be taken into consideration in the context of public tenders.

P9 `GDPR:art:42:4`

> GDPR Article 42 Certification, paragraph 4: A certification pursuant to this Article does not reduce the responsibility of the controller or the processor for compliance with this Regulation and is without prejudice to the tasks and powers of the supervisory authorities which are competent pursuant to Article 55 or 56.

P14 `GDPR:art:25:3`

> GDPR Article 25 Data protection by design and by default, paragraph 3: An approved certification mechanism pursuant to Article 42 may be used as an element to demonstrate compliance with the requirements set out in paragraphs 1 and 2 of this Article.

## f09: units

**Question:** A company has offices in several EU countries. Which data protection authority takes the lead, and how do the others get a say in its decision?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - The supervisory authority of the main establishment (or single establishment) of the controller or processor is competent to act as lead supervisory authority for its cross-border processing. (`GDPR:art:56:1`)
  - The lead authority must communicate the relevant information to the other supervisory authorities concerned and submit a draft decision to them for their opinion, taking due account of their views. (`GDPR:art:60:3`)
  - Within four weeks, any authority concerned may express a relevant and reasoned objection; if the lead authority does not follow it or considers it not relevant or reasoned, it must submit the matter to the consistency mechanism of Article 63. (`GDPR:art:60:4`)
- reference answer: The authority of the company's main establishment in the EU acts as lead supervisory authority for its cross-border processing. It must share the relevant information with the other authorities concerned and submit a draft decision for their opinion, taking due account of their views; any of them can raise a relevant and reasoned objection within four weeks, and if the lead authority does not follow it, the matter goes to the consistency mechanism of Article 63.
- second annotator's reason: P5 and P8 state that the supervisory authority of the main establishment acts as the lead. P4 and P7 state how other authorities get a say: the lead shares a draft, they can object, and if they do, the lead must follow a procedure. P1 adds that other authorities can handle local cases with the lead's approval.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:127` | none | yes |
| P2 | `GDPR:art:68:4` | none | no |
| P3 | `GDPR:art:37:3` | none | no |
| P4 | `GDPR:art:60:3` | gold | yes |
| P5 | `GDPR:art:56:1` | gold | yes |
| P6 | `GDPR:art:68:6` | none | no |
| P7 | `GDPR:art:60:4` | gold | yes |
| P8 | `GDPR:rct:124` | acceptable instead of GDPR:art:56:1 | yes |
| P9 | `AIA:art:70:9` | none | no |
| P10 | `AIA:art:100:4` | none | no |
| P11 | `GDPR:art:60:9` | none | no |
| P12 | `GDPR:art:64:2` | none | no |
| P13 | `GDPR:art:60:7` | none | no |
| P14 | `GDPR:art:68:3` | none | no |

P1 `GDPR:rct:127`

> GDPR Recital 127: Each supervisory authority not acting as the lead supervisory authority should be competent to handle local cases where the controller or processor is established in more than one Member State, but the subject matter of the specific processing concerns only processing carried out in a single Member State and involves only data subjects in that single Member State, for example, where the subject matter concerns the processing of employees' personal data in the specific employment context of a Member State. In such cases, the supervisory authority should inform the lead supervisory authority without delay about the matter. After being informed, the lead supervisory authority should decide, whether it will handle the case pursuant to the provision on cooperation between the lead supervisory authority and other supervisory authorities concerned (‘one-stop-shop mechanism’), or whether the supervisory authority which informed it should handle the case at local level. When deciding whether it will handle the case, the lead supervisory authority should take into account whether there is an establishment of the controller or processor in the Member State of the supervisory authority which informed it in order to ensure effective enforcement of a decision vis-à-vis the controller or processor. Where the lead supervisory authority decides to handle the case, the supervisory authority which informed it should have the possibility to submit a draft for a decision, of which the lead supervisory authority should take utmost account when preparing its draft decision in that one-stop-shop mechanism.

P4 `GDPR:art:60:3`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 3: The lead supervisory authority shall, without delay, communicate the relevant information on the matter to the other supervisory authorities concerned. It shall without delay submit a draft decision to the other supervisory authorities concerned for their opinion and take due account of their views.

P5 `GDPR:art:56:1`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 1: Without prejudice to Article 55, the supervisory authority of the main establishment or of the single establishment of the controller or processor shall be competent to act as lead supervisory authority for the cross-border processing carried out by that controller or processor in accordance with the procedure provided in Article 60.

P7 `GDPR:art:60:4`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 4: Where any of the other supervisory authorities concerned within a period of four weeks after having been consulted in accordance with paragraph 3 of this Article, expresses a relevant and reasoned objection to the draft decision, the lead supervisory authority shall, if it does not follow the relevant and reasoned objection or is of the opinion that the objection is not relevant or reasoned, submit the matter to the consistency mechanism referred to in Article 63.

P8 `GDPR:rct:124`

> GDPR Recital 124: Where the processing of personal data takes place in the context of the activities of an establishment of a controller or a processor in the Union and the controller or processor is established in more than one Member State, or where processing taking place in the context of the activities of a single establishment of a controller or processor in the Union substantially affects or is likely to substantially affect data subjects in more than one Member State, the supervisory authority for the main establishment of the controller or processor or for the single establishment of the controller or processor should act as lead authority. It should cooperate with the other authorities concerned, because the controller or processor has an establishment on the territory of their Member State, because data subjects residing on their territory are substantially affected, or because a complaint has been lodged with them. Also where a data subject not residing in that Member State has lodged a complaint, the supervisory authority with which such complaint has been lodged should also be a supervisory authority concerned. Within its tasks to issue guidelines on any question covering the application of this Regulation, the Board should be able to issue guidelines in particular on the criteria to be taken into account in order to ascertain whether the processing in question substantially affects data subjects in more than one Member State and on what constitutes a relevant and reasoned objection.

## f10: units

**Question:** If the Commission doubts that a GPAI provider follows the rules, can it ask for documents, have the model tested and get it taken off the market?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - The Commission may request the provider to provide the documentation drawn up under Articles 53 and 55 or any additional information necessary to assess compliance. (`AIA:art:91:1`)
  - The AI Office, after consulting the Board, may evaluate the model to assess compliance where the information gathered under Article 91 is insufficient, or to investigate systemic risks at Union level, in particular after a qualified alert from the scientific panel. (`AIA:art:92:1`)
  - The Commission may appoint independent experts, including from the scientific panel, to carry out evaluations on its behalf. (`AIA:art:92:2`)
  - Where necessary and appropriate, the Commission may request the provider to take measures to comply with Articles 53 and 54, to implement mitigation measures where an evaluation raised serious and substantiated concern of a systemic risk, or to restrict the making available on the market, withdraw or recall the model. (`AIA:art:93:1`)
- reference answer: Yes to all three. The Commission may request the documentation drawn up under Articles 53 and 55 and any additional information needed to assess compliance; the AI Office, after consulting the Board, may evaluate the model where that information is insufficient or to investigate systemic risks, possibly through independent experts. Where necessary and appropriate, the Commission may request the provider to take compliance or mitigation measures, or to restrict the model's availability on the market, withdraw it or recall it.
- second annotator's reason: P13 states that the Commission can request documentation from GPAI providers. P9 and P11 state that the AI Office can conduct evaluations and request measures, including withdrawal of the model. P11(c) specifically mentions the power to restrict the making available on the market, withdraw or recall the model. P14 supports this by stating that the AI Office can request measures from providers, including withdrawal of the model.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:76:4` | none | no |
| P2 | `AIA:art:92:7` | none | no |
| P3 | `AIA:art:76:5` | none | no |
| P4 | `AIA:art:88:2` | none | no |
| P5 | `AIA:art:77:3` | none | no |
| P6 | `AIA:art:52:3` | none | no |
| P7 | `AIA:art:46:3` | none | no |
| P8 | `AIA:art:92:2` | gold | no |
| P9 | `AIA:art:92:1` | gold | yes |
| P10 | `AIA:art:101:2` | none | no |
| P11 | `AIA:art:93:1` | gold | yes |
| P12 | `AIA:art:52:5` | none | no |
| P13 | `AIA:art:91:1` | gold | yes |
| P14 | `AIA:rct:164` | acceptable instead of AIA:art:91:1, AIA:art:92:2, AIA:art:93:1 | yes |

P8 `AIA:art:92:2`

> AIA Article 92 Power to conduct evaluations, paragraph 2: The Commission may decide to appoint independent experts to carry out evaluations on its behalf, including from the scientific panel established pursuant to Article 68. Independent experts appointed for this task shall meet the criteria outlined in Article 68(2).

P9 `AIA:art:92:1`

> AIA Article 92 Power to conduct evaluations, paragraph 1: The AI Office, after consulting the Board, may conduct evaluations of the general-purpose AI model concerned:
> (a) to assess compliance of the provider with obligations under this Regulation, where the information gathered pursuant to Article 91 is insufficient; or
> (b) to investigate systemic risks at Union level of general-purpose AI models with systemic risk, in particular following a qualified alert from the scientific panel in accordance with Article 90(1), point (a).

P11 `AIA:art:93:1`

> AIA Article 93 Power to request measures, paragraph 1: Where necessary and appropriate, the Commission may request providers to:
> (a) take appropriate measures to comply with the obligations set out in Articles 53 and 54;
> (b) implement mitigation measures, where the evaluation carried out in accordance with Article 92 has given rise to serious and substantiated concern of a systemic risk at Union level;
> (c) restrict the making available on the market, withdraw or recall the model.

P13 `AIA:art:91:1`

> AIA Article 91 Power to request documentation and information, paragraph 1: The Commission may request the provider of the general-purpose AI model concerned to provide the documentation drawn up by the provider in accordance with Articles 53 and 55, or any additional information that is necessary for the purpose of assessing compliance of the provider with this Regulation.

P14 `AIA:rct:164`

> AIA Recital 164: The AI Office should be able to take the necessary actions to monitor the effective implementation of and compliance with the obligations for providers of general-purpose AI models laid down in this Regulation. The AI Office should be able to investigate possible infringements in accordance with the powers provided for in this Regulation, including by requesting documentation and information, by conducting evaluations, as well as by requesting measures from providers of general-purpose AI models. When conducting evaluations, in order to make use of independent expertise, the AI Office should be able to involve independent experts to carry out the evaluations on its behalf. Compliance with the obligations should be enforceable, inter alia, through requests to take appropriate measures, including risk mitigation measures in the case of identified systemic risks as well as restricting the making available on the market, withdrawing or recalling the model. As a safeguard, where needed beyond the procedural rights provided for in this Regulation, providers of general-purpose AI models should have the procedural rights provided for in Article 18 of Regulation (EU) 2019/1020, which should apply mutatis mutandis, without prejudice to more specific procedural rights provided for by this Regulation.

## f11: units

**Question:** Our high-risk AI system turns out to break the rules. What must we do, and what can the authority do if we fix nothing?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - A provider that considers its high-risk AI system not in conformity must immediately take the necessary corrective actions to bring it into conformity, withdraw, disable or recall it, and inform the distributors and, where applicable, the deployers, authorised representative and importers. (`AIA:art:20:1`)
  - Where the system presents a risk and the provider becomes aware of it, the provider must immediately investigate the causes, with the reporting deployer where applicable, and inform the competent market surveillance authorities and, where applicable, the notified body of the non-compliance and corrective actions. (`AIA:art:20:2`)
  - A market surveillance authority that finds non-compliance must require the operator to take corrective action, withdraw or recall the system within a period it sets, and in any event within the shorter of 15 working days or the period in the relevant Union harmonisation legislation. (`AIA:art:79:2`)
  - If the operator does not take adequate corrective action within that period, the authority must take provisional measures to prohibit or restrict the system's being made available or put into service on its national market, or to withdraw or recall it, and notify the Commission and the other Member States. (`AIA:art:79:5`)
- reference answer: You must immediately take corrective action to bring the system into conformity, or withdraw, disable or recall it, inform distributors and, where applicable, deployers, the authorised representative and importers, and, if the system presents a risk, investigate the causes and inform the market surveillance authority and notified body. The authority can require corrective action, withdrawal or recall within a period it sets, at most 15 working days; if you fix nothing, it must take provisional measures to prohibit or restrict the system on its market or withdraw or recall it, and notify the Commission and other Member States.
- second annotator's reason: P2 states that the provider must investigate and inform the authority of non-compliance and corrective actions. P3 states that if the operator does not take adequate corrective action, the market surveillance authority can prohibit or restrict the AI system's availability, withdraw it, or recall it. P13 states that providers must take necessary corrective actions to bring the system into conformity, withdraw, disable, or recall it.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:14:1` | none | no |
| P2 | `AIA:art:20:2` | gold | yes |
| P3 | `AIA:art:79:5` | gold | yes |
| P4 | `AIA:art:6:1` | none | no |
| P5 | `AIA:art:80:1` | none | no |
| P6 | `AIA:art:80:2` | none | no |
| P7 | `AIA:art:6:2` | none | no |
| P8 | `AIA:rct:61` | none | no |
| P9 | `AIA:art:14:4` | none | no |
| P10 | `AIA:art:26:5` | none | no |
| P11 | `AIA:art:79:2` | gold | no |
| P12 | `AIA:rct:26` | none | no |
| P13 | `AIA:art:20:1` | gold | yes |
| P14 | `AIA:rct:93` | none | no |

P2 `AIA:art:20:2`

> AIA Article 20 Corrective actions and duty of information, paragraph 2: Where the high-risk AI system presents a risk within the meaning of Article 79(1) and the provider becomes aware of that risk, it shall immediately investigate the causes, in collaboration with the reporting deployer, where applicable, and inform the market surveillance authorities competent for the high-risk AI system concerned and, where applicable, the notified body that issued a certificate for that high-risk AI system in accordance with Article 44, in particular, of the nature of the non-compliance and of any relevant corrective action taken.

P3 `AIA:art:79:5`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 5: Where the operator of an AI system does not take adequate corrective action within the period referred to in paragraph 2, the market surveillance authority shall take all appropriate provisional measures to prohibit or restrict the AI system’s being made available on its national market or put into service, to withdraw the product or the standalone AI system from that market or to recall it. That authority shall without undue delay notify the Commission and the other Member States of those measures.

P11 `AIA:art:79:2`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 2: Where the market surveillance authority of a Member State has sufficient reason to consider an AI system to present a risk as referred to in paragraph 1 of this Article, it shall carry out an evaluation of the AI system concerned in respect of its compliance with all the requirements and obligations laid down in this Regulation. Particular attention shall be given to AI systems presenting a risk to vulnerable groups. Where risks to fundamental rights are identified, the market surveillance authority shall also inform and fully cooperate with the relevant national public authorities or bodies referred to in Article 77(1). The relevant operators shall cooperate as necessary with the market surveillance authority and with the other national public authorities or bodies referred to in Article 77(1).
> Where, in the course of that evaluation, the market surveillance authority or, where applicable the market surveillance authority in cooperation with the national public authority referred to in Article 77(1), finds that the AI system does not comply with the requirements and obligations laid down in this Regulation, it shall without undue delay require the relevant operator to take all appropriate corrective actions to bring the AI system into compliance, to withdraw the AI system from the market, or to recall it within a period the market surveillance authority may prescribe, and in any event within the shorter of 15 working days, or as provided for in the relevant Union harmonisation legislation.
> The market surveillance authority shall inform the relevant notified body accordingly. Article 18 of Regulation (EU) 2019/1020 shall apply to the measures referred to in the second subparagraph of this paragraph.

P13 `AIA:art:20:1`

> AIA Article 20 Corrective actions and duty of information, paragraph 1: Providers of high-risk AI systems which consider or have reason to consider that a high-risk AI system that they have placed on the market or put into service is not in conformity with this Regulation shall immediately take the necessary corrective actions to bring that system into conformity, to withdraw it, to disable it, or to recall it, as appropriate. They shall inform the distributors of the high-risk AI system concerned and, where applicable, the deployers, the authorised representative and importers accordingly.

## f12: units

**Question:** What happens to our device certificate if we switch to another notified body, or if our notified body loses its designation?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - When a manufacturer switches notified body, the arrangements are set in an agreement between the manufacturer, the incoming and where practicable the outgoing notified body, covering at least the date the outgoing body's certificates become invalid, the date until which its identification number may be used, the transfer of documents, the date tasks pass to the incoming body and the last serial or lot number for which the outgoing body is responsible. (`MDR:art:58:1`)
  - The outgoing notified body withdraws the certificates it issued for the device on the date they become invalid. (`MDR:art:58:2`)
  - If the notified body's designation is withdrawn, its certificates (except unduly issued ones) remain valid for nine months, provided the competent authority of the manufacturer's Member State confirms there is no safety issue and another notified body confirms in writing that it assumes immediate responsibility and will complete its assessment within twelve months. (`MDR:art:46:9`)
  - That competent authority may extend the provisional validity by further periods of three months, not exceeding twelve months in total. (`MDR:art:46:9`)
- reference answer: If you switch voluntarily, an agreement between you, the new and where practicable the old notified body sets when the old certificates become invalid, how long the old body's number may be used, the transfer of documents, when the tasks pass over and the last serial or lot number covered, and the old body withdraws its certificates on that date. If your notified body's designation is withdrawn, its certificates (unless unduly issued) remain valid for nine months, provided your competent authority confirms there is no safety issue and another notified body takes over immediately and completes its assessment within twelve months; the authority may extend the validity by three-month periods up to twelve months in total.
- second annotator's reason: P2 and P8 state what happens to certificates if a notified body ceases activities or loses designation. P11 and P13 state what happens if a manufacturer switches notified bodies. The question asks about both, so the passages together answer it.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:92:9` | none | no |
| P2 | `MDR:art:46:3` | none | yes |
| P3 | `AIA:art:36:3` | none | no |
| P4 | `MDR:anx:XII:s1` | none | no |
| P5 | `MDR:art:46:8` | none | no |
| P6 | `MDR:art:95:2` | none | no |
| P7 | `MDR:anx:XII:s2` | none | no |
| P8 | `MDR:art:46:9` | gold | yes |
| P9 | `MDR:art:46:7` | none | no |
| P10 | `AIA:art:36:8` | none | no |
| P11 | `MDR:art:58:1` | gold | yes |
| P12 | `MDR:art:46:1` | none | no |
| P13 | `MDR:art:58:2` | gold | yes |
| P14 | `MDR:art:46:6` | none | no |

P2 `MDR:art:46:3`

> MDR Article 46 Changes to designations and notifications, paragraph 3: Where a notified body decides to cease its conformity assessment activities it shall inform the authority responsible for notified bodies and the manufacturers concerned as soon as possible and in the case of a planned cessation one year before ceasing its activities. The certificates may remain valid for a temporary period of nine months after cessation of the notified body's activities on condition that another notified body has confirmed in writing that it will assume responsibilities for the devices covered by those certificates. The new notified body shall complete a full assessment of the devices affected by the end of that period before issuing new certificates for those devices. Where the notified body has ceased its activity, the authority responsible for notified bodies shall withdraw the designation.

P8 `MDR:art:46:9`

> MDR Article 46 Changes to designations and notifications, paragraph 9: With the exception of certificates unduly issued, and where a designation has been withdrawn, the certificates shall remain valid for a period of nine months in the following circumstances:
> (a) where the competent authority for medical devices of the Member State in which the manufacturer of the device covered by the certificate has its registered place of business has confirmed that there is no safety issue associated with the devices in question; and
> (b) another notified body has confirmed in writing that it will assume immediate responsibilities for those devices and will have completed assessment of them within twelve months of the withdrawal of the designation.
> In the circumstances referred to in the first subparagraph, the competent authority for medical devices of the Member State in which the manufacturer of the device covered by the certificate has its place of business may extend the provisional validity of the certificates for further periods of three months, which altogether shall not exceed twelve months.
> The authority or the notified body assuming the functions of the notified body affected by the change of designation shall immediately inform the Commission, the other Member States and the other notified bodies thereof.

P11 `MDR:art:58:1`

> MDR Article 58 Voluntary change of notified body, paragraph 1: In cases where a manufacturer terminates its contract with a notified body and enters into a contract with another notified body in respect of the conformity assessment of the same device, the detailed arrangements for the change of notified body shall be clearly defined in an agreement between the manufacturer, the incoming notified body and, where practicable the outgoing notified body. That agreement shall cover at least the following aspects:
> (a) the date on which the certificates issued by the outgoing notified body become invalid;
> (b) the date until which the identification number of the outgoing notified body may be indicated in the information supplied by the manufacturer, including any promotional material;
> (c) the transfer of documents, including confidentiality aspects and property rights;
> (d) the date after which the conformity assessment tasks of the outgoing notified body is assigned to the incoming notified body;
> (e) the last serial number or lot number for which the outgoing notified body is responsible.

P13 `MDR:art:58:2`

> MDR Article 58 Voluntary change of notified body, paragraph 2: The outgoing notified body shall withdraw the certificates it has issued for the device concerned on the date on which they become invalid.

## f13: units

**Question:** We hand our AI medical device's source code and trade secrets to the authorities. Must they keep them confidential under the AI Act and the MDR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, the Commission, market surveillance authorities, notified bodies and anyone else involved in applying the Regulation must respect the confidentiality of information obtained, in particular to protect intellectual property rights, confidential business information and trade secrets, including source code, except in the cases of Article 5 of the Trade Secrets Directive (EU) 2016/943. (`AIA:art:78:1`)
  - Under the MDR, all parties involved in applying the Regulation must respect the confidentiality of information obtained in their tasks, to protect commercially confidential information and trade secrets, including intellectual property rights, unless disclosure is in the public interest. (`MDR:art:109:1`)
- reference answer: Yes, under both. The AI Act requires the Commission, market surveillance authorities, notified bodies and others applying it to keep information confidential so as to protect intellectual property, confidential business information and trade secrets, expressly including source code (except in the cases of Article 5 of Directive (EU) 2016/943). The MDR requires all parties applying it to protect commercially confidential information and trade secrets, including intellectual property rights, unless disclosure is in the public interest.
- second annotator's reason: P1 and P12 state that the authorities must keep trade secrets confidential. P10 and P13 state that market surveillance authorities must keep information and documentation confidential under Article 78 of the AI Act. P6 and P10 state that information and documentation obtained by market surveillance authorities, including trade secrets, shall be treated in accordance with the confidentiality obligations set out in Article 78.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:109:1` | gold | yes |
| P2 | `AIA:art:74:3` | none | no |
| P3 | `AIA:art:55:3` | none | no |
| P4 | `AIA:art:78:3` | none | no |
| P5 | `MDR:art:10:14` | none | no |
| P6 | `AIA:art:53:7` | none | yes |
| P7 | `AIA:rct:107` | none | no |
| P8 | `AIA:rct:159` | none | no |
| P9 | `AIA:art:74:13` | none | no |
| P10 | `AIA:art:74:14` | none | yes |
| P11 | `AIA:art:74:12` | none | no |
| P12 | `AIA:art:78:1` | gold | yes |
| P13 | `AIA:art:75:3` | none | yes |
| P14 | `AIA:art:52:6` | none | no |

P1 `MDR:art:109:1`

> MDR Article 109 Confidentiality, paragraph 1: Unless otherwise provided for in this Regulation and without prejudice to existing national provisions and practices in the Member States on confidentiality, all parties involved in the application of this Regulation shall respect the confidentiality of information and data obtained in carrying out their tasks in order to protect the following:
> (a) personal data, in accordance with Article 110;
> (b) commercially confidential information and trade secrets of a natural or legal person, including intellectual property rights; unless disclosure is in the public interest;
> (c) the effective implementation of this Regulation, in particular for the purpose of inspections, investigations or audits.

P6 `AIA:art:53:7`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 7: Any information or documentation obtained pursuant to this Article, including trade secrets, shall be treated in accordance with the confidentiality obligations set out in Article 78.

P10 `AIA:art:74:14`

> AIA Article 74 Market surveillance and control of AI systems in the Union market, paragraph 14: Any information or documentation obtained by market surveillance authorities shall be treated in accordance with the confidentiality obligations set out in Article 78.

P12 `AIA:art:78:1`

> AIA Article 78 Confidentiality, paragraph 1: The Commission, market surveillance authorities and notified bodies and any other natural or legal person involved in the application of this Regulation shall, in accordance with Union or national law, respect the confidentiality of information and data obtained in carrying out their tasks and activities in such a manner as to protect, in particular:
> (a) the intellectual property rights and confidential business information or trade secrets of a natural or legal person, including source code, except in the cases referred to in Article 5 of Directive (EU) 2016/943 of the European Parliament and of the Council ;
> (b) the effective implementation of this Regulation, in particular for the purposes of inspections, investigations or audits;
> (c) public and national security interests;
> (d) the conduct of criminal or administrative proceedings;
> (e) information classified pursuant to Union or national law.

P13 `AIA:art:75:3`

> AIA Article 75 Mutual assistance, market surveillance and control of general-purpose AI systems, paragraph 3: Where a market surveillance authority is unable to conclude its investigation of the high-risk AI system because of its inability to access certain information related to the general-purpose AI model despite having made all appropriate efforts to obtain that information, it may submit a reasoned request to the AI Office, by which access to that information shall be enforced. In that case, the AI Office shall supply to the applicant authority without delay, and in any event within 30 days, any information that the AI Office considers to be relevant in order to establish whether a high-risk AI system is non-compliant. Market surveillance authorities shall safeguard the confidentiality of the information that they obtain in accordance with Article 78 of this Regulation. The procedure provided for in Chapter VI of Regulation (EU) 2019/1020 shall apply mutatis mutandis.

## f14: units

**Question:** Who may draw up a code of conduct under the AI Act and under the GDPR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, codes of conduct may be drawn up by individual providers or deployers of AI systems, by organisations representing them, or by both, including with the involvement of interested stakeholders such as civil society organisations and academia. (`AIA:art:95:3`)
  - Under the GDPR, associations and other bodies representing categories of controllers or processors may prepare, amend or extend codes of conduct. (`GDPR:art:40:2`)
- reference answer: Under the AI Act, individual providers or deployers of AI systems, organisations representing them, or both may draw up codes of conduct, possibly with stakeholders such as civil society and academia. Under the GDPR, associations and other bodies representing categories of controllers or processors may prepare, amend or extend codes of conduct.
- second annotator's reason: P1 and P7 state who may draw up codes of conduct under the AI Act and GDPR respectively. P1 states that individual providers or deployers of AI systems, or organisations representing them, may draw up codes of conduct. P7 states that associations or other bodies representing categories of controllers or processors may draw up codes of conduct.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:95:3` | gold | yes |
| P2 | `AIA:art:95:4` | none | no |
| P3 | `AIA:rct:117` | none | no |
| P4 | `GDPR:art:40:6` | none | no |
| P5 | `GDPR:art:40:9` | none | no |
| P6 | `AIA:art:50:7` | none | no |
| P7 | `GDPR:rct:98` | acceptable instead of GDPR:art:40:2 | yes |
| P8 | `GDPR:art:40:4` | none | no |
| P9 | `GDPR:art:40:1` | none | no |
| P10 | `GDPR:art:40:7` | none | no |
| P11 | `GDPR:rct:99` | none | no |
| P12 | `GDPR:art:40:5` | none | no |
| P13 | `GDPR:art:40:2` | gold | no |
| P14 | `AIA:art:95:1` | none | no |

P1 `AIA:art:95:3`

> AIA Article 95 Codes of conduct for voluntary application of specific requirements, paragraph 3: Codes of conduct may be drawn up by individual providers or deployers of AI systems or by organisations representing them or by both, including with the involvement of any interested stakeholders and their representative organisations, including civil society organisations and academia. Codes of conduct may cover one or more AI systems taking into account the similarity of the intended purpose of the relevant systems.

P7 `GDPR:rct:98`

> GDPR Recital 98: Associations or other bodies representing categories of controllers or processors should be encouraged to draw up codes of conduct, within the limits of this Regulation, so as to facilitate the effective application of this Regulation, taking account of the specific characteristics of the processing carried out in certain sectors and the specific needs of micro, small and medium enterprises. In particular, such codes of conduct could calibrate the obligations of controllers and processors, taking into account the risk likely to result from the processing for the rights and freedoms of natural persons.

P13 `GDPR:art:40:2`

> GDPR Article 40 Codes of conduct, paragraph 2: Associations and other bodies representing categories of controllers or processors may prepare codes of conduct, or amend or extend such codes, for the purpose of specifying the application of this Regulation, such as with regard to:
> (a) fair and transparent processing;
> (b) the legitimate interests pursued by controllers in specific contexts;
> (c) the collection of personal data;
> (d) the pseudonymisation of personal data;
> (e) the information provided to the public and to data subjects;
> (f) the exercise of the rights of data subjects;
> (g) the information provided to, and the protection of, children, and the manner in which the consent of the holders of parental responsibility over children is to be obtained;
> (h) the measures and procedures referred to in Articles 24 and 25 and the measures to ensure security of processing referred to in Article 32;
> (i) the notification of personal data breaches to supervisory authorities and the communication of such personal data breaches to data subjects;
> (j) the transfer of personal data to third countries or international organisations; or
> (k) out-of-court proceedings and other dispute resolution procedures for resolving disputes between controllers and data subjects with regard to processing, without prejudice to the rights of data subjects pursuant to Articles 77 and 79.

## f15: units

**Question:** If our product follows harmonised standards, is it presumed to meet the AI Act and the MDR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, high-risk AI systems or general-purpose AI models in conformity with harmonised standards whose references are published in the Official Journal are presumed to conform to the requirements of Chapter III Section 2 or the obligations of Chapter V Sections 2 and 3, to the extent the standards cover them. (`AIA:art:40:1`)
  - Under the MDR, devices in conformity with the relevant harmonised standards published in the Official Journal are presumed to conform to the MDR requirements covered by those standards or parts of them, including system and process requirements such as quality management, risk management and post-market surveillance. (`MDR:art:8:1`)
- reference answer: Yes, but only as far as the standards reach. Under the AI Act, conformity with harmonised standards published in the Official Journal gives a presumption of conformity with the high-risk requirements (or the GPAI obligations) to the extent the standards cover them, and under the MDR conformity with published harmonised standards gives a presumption of conformity with the MDR requirements those standards cover, including system and process requirements such as quality and risk management.
- second annotator's reason: P8 and P10 state that conformity with harmonised standards means presumed conformity with the MDR and the AI Act respectively. P12 adds that the AI Act's requirements are part of the conformity assessment under the MDR. P5 and P9 state that a product must comply with all applicable acts, so conformity with harmonised standards under one act does not mean presumed conformity under another.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:122` | none | no |
| P2 | `AIA:rct:124` | none | no |
| P3 | `MDR:rct:22` | none | no |
| P4 | `MDR:art:71:3` | none | no |
| P5 | `AIA:rct:64` | none | yes |
| P6 | `AIA:rct:87` | none | no |
| P7 | `AIA:rct:121` | none | no |
| P8 | `MDR:art:8:1` | gold | yes |
| P9 | `AIA:rct:46` | none | yes |
| P10 | `AIA:art:40:1` | gold | yes |
| P11 | `AIA:rct:51` | none | no |
| P12 | `AIA:art:43:3` | none | yes |
| P13 | `AIA:art:40:3` | none | no |
| P14 | `AIA:art:8:2` | none | no |

P5 `AIA:rct:64`

> AIA Recital 64: To mitigate the risks from high-risk AI systems placed on the market or put into service and to ensure a high level of trustworthiness, certain mandatory requirements should apply to high-risk AI systems, taking into account the intended purpose and the context of use of the AI system and according to the risk-management system to be established by the provider. The measures adopted by the providers to comply with the mandatory requirements of this Regulation should take into account the generally acknowledged state of the art on AI, be proportionate and effective to meet the objectives of this Regulation. Based on the New Legislative Framework, as clarified in Commission notice ‘The “Blue Guide” on the implementation of EU product rules 2022’, the general rule is that more than one legal act of Union harmonisation legislation may be applicable to one product, since the making available or putting into service can take place only when the product complies with all applicable Union harmonisation legislation. The hazards of AI systems covered by the requirements of this Regulation concern different aspects than the existing Union harmonisation legislation and therefore the requirements of this Regulation would complement the existing body of the Union harmonisation legislation. For example, machinery or medical devices products incorporating an AI system might present risks not addressed by the essential health and safety requirements set out in the relevant Union harmonised legislation, as that sectoral law does not deal with risks specific to AI systems. This calls for a simultaneous and complementary application of the various legislative acts. To ensure consistency and to avoid an unnecessary administrative burden and unnecessary costs, providers of a product that contains one or more high-risk AI system, to which the requirements of this Regulation and of the Union harmonisation legislation based on the New Legislative Framework and listed in an annex to this Regulation apply, should have flexibility with regard to operational decisions on how to ensure compliance of a product that contains one or more AI systems with all the applicable requirements of that Union harmonised legislation in an optimal manner. That flexibility could mean, for example a decision by the provider to integrate a part of the necessary testing and reporting processes, information and documentation required under this Regulation into already existing documentation and procedures required under existing Union harmonisation legislation based on the New Legislative Framework and listed in an annex to this Regulation. This should not, in any way, undermine the obligation of the provider to comply with all the applicable requirements.

P8 `MDR:art:8:1`

> MDR Article 8 Use of harmonised standards, paragraph 1: Devices that are in conformity with the relevant harmonised standards, or the relevant parts of those standards, the references of which have been published in the Official Journal of the European Union, shall be presumed to be in conformity with the requirements of this Regulation covered by those standards or parts thereof.
> The first subparagraph shall also apply to system or process requirements to be fulfilled in accordance with this Regulation by economic operators or sponsors, including those relating to quality management systems, risk management, post-market surveillance systems, clinical investigations, clinical evaluation or post-market clinical follow-up (‘PMCF’).
> References in this Regulation to harmonised standards shall be understood as meaning harmonised standards the references of which have been published in the Official Journal of the European Union.

P9 `AIA:rct:46`

> AIA Recital 46: High-risk AI systems should only be placed on the Union market, put into service or used if they comply with certain mandatory requirements. Those requirements should ensure that high-risk AI systems available in the Union or whose output is otherwise used in the Union do not pose unacceptable risks to important Union public interests as recognised and protected by Union law. On the basis of the New Legislative Framework, as clarified in the Commission notice ‘The “Blue Guide” on the implementation of EU product rules 2022’ , the general rule is that more than one legal act of Union harmonisation legislation, such as Regulations (EU) 2017/745 and (EU) 2017/746 of the European Parliament and of the Council or Directive 2006/42/EC of the European Parliament and of the Council , may be applicable to one product, since the making available or putting into service can take place only when the product complies with all applicable Union harmonisation legislation. To ensure consistency and avoid unnecessary administrative burdens or costs, providers of a product that contains one or more high-risk AI systems, to which the requirements of this Regulation and of the Union harmonisation legislation listed in an annex to this Regulation apply, should have flexibility with regard to operational decisions on how to ensure compliance of a product that contains one or more AI systems with all applicable requirements of the Union harmonisation legislation in an optimal manner. AI systems identified as high-risk should be limited to those that have a significant harmful impact on the health, safety and fundamental rights of persons in the Union and such limitation should minimise any potential restriction to international trade.

P10 `AIA:art:40:1`

> AIA Article 40 Harmonised standards and standardisation deliverables, paragraph 1: High-risk AI systems or general-purpose AI models which are in conformity with harmonised standards or parts thereof the references of which have been published in the Official Journal of the European Union in accordance with Regulation (EU) No 1025/2012 shall be presumed to be in conformity with the requirements set out in Section 2 of this Chapter or, as applicable, with the obligations set out in of Chapter V, Sections 2 and 3, of this Regulation, to the extent that those standards cover those requirements or obligations.

P12 `AIA:art:43:3`

> AIA Article 43 Conformity assessment, paragraph 3: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, the provider shall follow the relevant conformity assessment procedure as required under those legal acts. The requirements set out in Section 2 of this Chapter shall apply to those high-risk AI systems and shall be part of that assessment. Points 4.3., 4.4., 4.5. and the fifth paragraph of point 4.6 of Annex VII shall also apply.
> For the purposes of that assessment, notified bodies which have been notified under those legal acts shall be entitled to control the conformity of the high-risk AI systems with the requirements set out in Section 2, provided that the compliance of those notified bodies with requirements laid down in Article 31(4), (5), (10) and (11) has been assessed in the context of the notification procedure under those legal acts.
> Where a legal act listed in Section A of Annex I enables the product manufacturer to opt out from a third-party conformity assessment, provided that that manufacturer has applied all harmonised standards covering all the relevant requirements, that manufacturer may use that option only if it has also applied harmonised standards or, where applicable, common specifications referred to in Article 41, covering all requirements set out in Section 2 of this Chapter.

## f16: units

**Question:** What must the instructions for use of an AI-based medical device say about how well it performs?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, the instructions for use must state the characteristics, capabilities and limitations of performance of the high-risk AI system, including its intended purpose and the level of accuracy, with its metrics, robustness and cybersecurity against which it was tested and validated and which can be expected, and any known and foreseeable circumstances that may affect that level. (`AIA:art:13:3`)
  - They must also state, where appropriate, its performance regarding specific persons or groups, known or foreseeable circumstances that may lead to risks to health, safety or fundamental rights, and information enabling deployers to interpret its output. (`AIA:art:13:3`)
  - Under the MDR, the instructions for use must contain the performance characteristics of the device and, where applicable, the clinical benefits to be expected. (`MDR:anx:I:s24:p1`)
- reference answer: Under the AI Act the instructions must describe the system's capabilities and limitations of performance: its intended purpose, the expected level of accuracy with its metrics, robustness and cybersecurity as tested and validated, circumstances that may affect that level or lead to risks, and where appropriate its performance for specific persons or groups and information to interpret its output. Under the MDR (Annex I, Section 23.4) the instructions must state the device's performance characteristics and, where applicable, the expected clinical benefits.
- second annotator's reason: P8 states the answer: the instructions for use must include the characteristics, capabilities and limitations of performance of the high-risk AI system, including its intended purpose, level of accuracy, robustness and cybersecurity, and performance regarding specific persons or groups of persons on which the system is intended to be used.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:I:s20` | none | no |
| P2 | `AIA:art:13:2` | none | no |
| P3 | `AIA:rct:91` | none | no |
| P4 | `AIA:art:15:3` | none | yes |
| P5 | `MDR:rct:39` | none | no |
| P6 | `AIA:rct:72` | none | yes |
| P7 | `MDR:art:32:1` | none | no |
| P8 | `AIA:art:13:3` | gold | yes |
| P9 | `MDR:rct:48` | none | no |
| P10 | `MDR:anx:I:s24:p4` | none | no |
| P11 | `AIA:rct:71` | none | no |
| P12 | `MDR:anx:I:s24:p1` | gold | no |
| P13 | `MDR:rct:63` | none | no |
| P14 | `AIA:rct:74` | none | yes |

P4 `AIA:art:15:3`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 3: The levels of accuracy and the relevant accuracy metrics of high-risk AI systems shall be declared in the accompanying instructions of use.

P6 `AIA:rct:72`

> AIA Recital 72: To address concerns related to opacity and complexity of certain AI systems and help deployers to fulfil their obligations under this Regulation, transparency should be required for high-risk AI systems before they are placed on the market or put it into service. High-risk AI systems should be designed in a manner to enable deployers to understand how the AI system works, evaluate its functionality, and comprehend its strengths and limitations. High-risk AI systems should be accompanied by appropriate information in the form of instructions of use. Such information should include the characteristics, capabilities and limitations of performance of the AI system. Those would cover information on possible known and foreseeable circumstances related to the use of the high-risk AI system, including deployer action that may influence system behaviour and performance, under which the AI system can lead to risks to health, safety, and fundamental rights, on the changes that have been pre-determined and assessed for conformity by the provider and on the relevant human oversight measures, including the measures to facilitate the interpretation of the outputs of the AI system by the deployers. Transparency, including the accompanying instructions for use, should assist deployers in the use of the system and support informed decision making by them. Deployers should, inter alia, be in a better position to make the correct choice of the system that they intend to use in light of the obligations applicable to them, be educated about the intended and precluded uses, and use the AI system correctly and as appropriate. In order to enhance legibility and accessibility of the information included in the instructions of use, where appropriate, illustrative examples, for instance on the limitations and on the intended and precluded uses of the AI system, should be included. Providers should ensure that all documentation, including the instructions for use, contains meaningful, comprehensive, accessible and understandable information, taking into account the needs and foreseeable knowledge of the target deployers. Instructions for use should be made available in a language which can be easily understood by target deployers, as determined by the Member State concerned.

P8 `AIA:art:13:3`

> AIA Article 13 Transparency and provision of information to deployers, paragraph 3: The instructions for use shall contain at least the following information:
> (a) the identity and the contact details of the provider and, where applicable, of its authorised representative;
> (b) the characteristics, capabilities and limitations of performance of the high-risk AI system, including:
> (i) its intended purpose;
> (ii) the level of accuracy, including its metrics, robustness and cybersecurity referred to in Article 15 against which the high-risk AI system has been tested and validated and which can be expected, and any known and foreseeable circumstances that may have an impact on that expected level of accuracy, robustness and cybersecurity;
> (iii) any known or foreseeable circumstance, related to the use of the high-risk AI system in accordance with its intended purpose or under conditions of reasonably foreseeable misuse, which may lead to risks to the health and safety or fundamental rights referred to in Article 9(2);
> (iv) where applicable, the technical capabilities and characteristics of the high-risk AI system to provide information that is relevant to explain its output;
> (v) when appropriate, its performance regarding specific persons or groups of persons on which the system is intended to be used;
> (vi) when appropriate, specifications for the input data, or any other relevant information in terms of the training, validation and testing data sets used, taking into account the intended purpose of the high-risk AI system;
> (vii) where applicable, information to enable deployers to interpret the output of the high-risk AI system and use it appropriately;
> (c) the changes to the high-risk AI system and its performance which have been pre-determined by the provider at the moment of the initial conformity assessment, if any;
> (d) the human oversight measures referred to in Article 14, including the technical measures put in place to facilitate the interpretation of the outputs of the high-risk AI systems by the deployers;
> (e) the computational and hardware resources needed, the expected lifetime of the high-risk AI system and any necessary maintenance and care measures, including their frequency, to ensure the proper functioning of that AI system, including as regards software updates;
> (f) where relevant, a description of the mechanisms included within the high-risk AI system that allows deployers to properly collect, store and interpret the logs in accordance with Article 12.

P12 `MDR:anx:I:s24:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.4. Information in the instructions for use: The instructions for use shall contain all of the following particulars:
> (a) the particulars referred to in points (a), (c), (e), (f), (k), (l), (n) and (r) of Section 23.2;
> (b) the device's intended purpose with a clear specification of indications, contra-indications, the patient target group or groups, and of the intended users, as appropriate;
> (c) where applicable, a specification of the clinical benefits to be expected.
> (d) where applicable, links to the summary of safety and clinical performance referred to in Article 32;
> (e) the performance characteristics of the device;
> (f) where applicable, information allowing the healthcare professional to verify if the device is suitable and select the corresponding software and accessories;
> (g) any residual risks, contra-indications and any undesirable side-effects, including information to be conveyed to the patient in this regard;
> (h) specifications the user requires to use the device appropriately, e.g. if the device has a measuring function, the degree of accuracy claimed for it;
> (i) details of any preparatory treatment or handling of the device before it is ready for use or during its use, such as sterilisation, final assembly, calibration, etc., including the levels of disinfection required to ensure patient safety and all available methods for achieving those levels of disinfection;
> (j) any requirements for special facilities, or special training, or particular qualifications of the device user and/or other persons;
> (k) the information needed to verify whether the device is properly installed and is ready to perform safely and as intended by the manufacturer, together with, where relevant:
> — details of the nature, and frequency, of preventive and regular maintenance, and of any preparatory cleaning or disinfection,
> — identification of any consumable components and how to replace them,
> — information on any necessary calibration to ensure that the device operates properly and safely during its intended lifetime, and
> — methods for eliminating the risks encountered by persons involved in installing, calibrating or servicing devices;
> (l) if the device is supplied sterile, instructions in the event of the sterile packaging being damaged or unintentionally opened before use;

P14 `AIA:rct:74`

> AIA Recital 74: High-risk AI systems should perform consistently throughout their lifecycle and meet an appropriate level of accuracy, robustness and cybersecurity, in light of their intended purpose and in accordance with the generally acknowledged state of the art. The Commission and relevant organisations and stakeholders are encouraged to take due consideration of the mitigation of risks and the negative impacts of the AI system. The expected level of performance metrics should be declared in the accompanying instructions of use. Providers are urged to communicate that information to deployers in a clear and easily understandable way, free of misunderstandings or misleading statements. Union law on legal metrology, including Directives 2014/31/EU and 2014/32/EU of the European Parliament and of the Council, aims to ensure the accuracy of measurements and to help the transparency and fairness of commercial transactions. In that context, in cooperation with relevant stakeholders and organisation, such as metrology and benchmarking authorities, the Commission should encourage, as appropriate, the development of benchmarks and measurement methodologies for AI systems. In doing so, the Commission should take note and collaborate with international partners working on metrology and relevant measurement indicators relating to AI.

## f17: units

**Question:** I only use an AI app at home for private things. Do the AI Act and the GDPR put any duties on me?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - The AI Act does not apply to the obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity. (`AIA:art:2:10`)
  - The GDPR does not apply to processing of personal data by a natural person in the course of a purely personal or household activity. (`GDPR:art:2:2`)
- reference answer: No. The AI Act does not apply to the obligations of deployers who are natural persons using AI systems for a purely personal non-professional activity, and the GDPR does not apply to processing by a natural person in the course of a purely personal or household activity.
- second annotator's reason: P1 states that the AI Act does not apply to natural persons using AI systems in the course of a purely personal non-professional activity. P3 states that the GDPR does not apply to the processing of personal data by a natural person in the course of a purely personal or household activity. P9 further clarifies that the GDPR does not apply to such activities, including online activity undertaken within the context of personal or household activities.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:2:10` | gold | yes |
| P2 | `AIA:rct:13` | acceptable instead of AIA:art:2:10 | no |
| P3 | `GDPR:art:2:2` | gold | yes |
| P4 | `AIA:rct:10` | none | no |
| P5 | `GDPR:rct:71:p1` | none | no |
| P6 | `AIA:art:59:3` | none | no |
| P7 | `AIA:art:2:12` | none | no |
| P8 | `AIA:rct:161` | none | no |
| P9 | `GDPR:rct:18` | acceptable instead of GDPR:art:2:2 | yes |
| P10 | `AIA:rct:92` | none | no |
| P11 | `AIA:art:59:1:p1` | none | no |
| P12 | `AIA:rct:24` | none | no |
| P13 | `AIA:rct:69` | none | no |
| P14 | `AIA:rct:25` | none | no |

P1 `AIA:art:2:10`

> AIA Article 2 Scope, paragraph 10: This Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity.

P2 `AIA:rct:13`

> AIA Recital 13: The notion of ‘deployer’ referred to in this Regulation should be interpreted as any natural or legal person, including a public authority, agency or other body, using an AI system under its authority, except where the AI system is used in the course of a personal non-professional activity. Depending on the type of AI system, the use of the system may affect persons other than the deployer.

P3 `GDPR:art:2:2`

> GDPR Article 2 Material scope, paragraph 2: This Regulation does not apply to the processing of personal data:
> (a) in the course of an activity which falls outside the scope of Union law;
> (b) by the Member States when carrying out activities which fall within the scope of Chapter 2 of Title V of the TEU;
> (c) by a natural person in the course of a purely personal or household activity;
> (d) by competent authorities for the purposes of the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including the safeguarding against and the prevention of threats to public security.

P9 `GDPR:rct:18`

> GDPR Recital 18: This Regulation does not apply to the processing of personal data by a natural person in the course of a purely personal or household activity and thus with no connection to a professional or commercial activity. Personal or household activities could include correspondence and the holding of addresses, or social networking and online activity undertaken within the context of such activities. However, this Regulation applies to controllers or processors which provide the means for processing personal data for such personal or household activities.

## f18: units

**Question:** Who sits on the European AI Board, and who sits on the EDPB?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - The European AI Board is composed of one representative per Member State; the European Data Protection Supervisor participates as observer and the AI Office attends without voting. (`AIA:art:65:2`)
  - The EDPB is composed of the head of one supervisory authority of each Member State and the European Data Protection Supervisor, or their representatives. (`GDPR:art:68:3`)
- reference answer: The AI Board consists of one representative per Member State, with the European Data Protection Supervisor as observer and the AI Office attending without a vote. The EDPB consists of the head of one supervisory authority of each Member State and the European Data Protection Supervisor, or their representatives.
- second annotator's reason: P1 and P14 state who sits on the EDPB. P3, P4, P7, P8 and P10 state who sits on the European AI Board.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:139` | acceptable instead of GDPR:art:68:3 | yes |
| P2 | `AIA:art:65:5` | none | no |
| P3 | `AIA:rct:149` | none | yes |
| P4 | `AIA:art:65:4` | none | yes |
| P5 | `GDPR:art:68:2` | none | no |
| P6 | `AIA:art:65:1` | none | no |
| P7 | `AIA:art:65:3` | none | yes |
| P8 | `AIA:art:65:2` | gold | yes |
| P9 | `GDPR:rct:140` | none | no |
| P10 | `AIA:art:65:8` | none | yes |
| P11 | `AIA:art:65:6` | none | no |
| P12 | `AIA:art:65:7` | none | no |
| P13 | `AIA:art:66:p1` | none | no |
| P14 | `GDPR:art:68:3` | gold | yes |

P1 `GDPR:rct:139`

> GDPR Recital 139: In order to promote the consistent application of this Regulation, the Board should be set up as an independent body of the Union. To fulfil its objectives, the Board should have legal personality. The Board should be represented by its Chair. It should replace the Working Party on the Protection of Individuals with Regard to the Processing of Personal Data established by Directive 95/46/EC. It should consist of the head of a supervisory authority of each Member State and the European Data Protection Supervisor or their respective representatives. The Commission should participate in the Board's activities without voting rights and the European Data Protection Supervisor should have specific voting rights. The Board should contribute to the consistent application of this Regulation throughout the Union, including by advising the Commission, in particular on the level of protection in third countries or international organisations, and promoting cooperation of the supervisory authorities throughout the Union. The Board should act independently when performing its tasks.

P3 `AIA:rct:149`

> AIA Recital 149: In order to facilitate a smooth, effective and harmonised implementation of this Regulation a Board should be established. The Board should reflect the various interests of the AI eco-system and be composed of representatives of the Member States. The Board should be responsible for a number of advisory tasks, including issuing opinions, recommendations, advice or contributing to guidance on matters related to the implementation of this Regulation, including on enforcement matters, technical specifications or existing standards regarding the requirements established in this Regulation and providing advice to the Commission and the Member States and their national competent authorities on specific questions related to AI. In order to give some flexibility to Member States in the designation of their representatives in the Board, such representatives may be any persons belonging to public entities who should have the relevant competences and powers to facilitate coordination at national level and contribute to the achievement of the Board’s tasks. The Board should establish two standing sub-groups to provide a platform for cooperation and exchange among market surveillance authorities and notifying authorities on issues related, respectively, to market surveillance and notified bodies. The standing subgroup for market surveillance should act as the administrative cooperation group (ADCO) for this Regulation within the meaning of Article 30 of Regulation (EU) 2019/1020. In accordance with Article 33 of that Regulation, the Commission should support the activities of the standing subgroup for market surveillance by undertaking market evaluations or studies, in particular with a view to identifying aspects of this Regulation requiring specific and urgent coordination among market surveillance authorities. The Board may establish other standing or temporary sub-groups as appropriate for the purpose of examining specific issues. The Board should also cooperate, as appropriate, with relevant Union bodies, experts groups and networks active in the context of relevant Union law, including in particular those active under relevant Union law on data, digital products and services.

P4 `AIA:art:65:4`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 4: Member States shall ensure that their representatives on the Board:
> (a) have the relevant competences and powers in their Member State so as to contribute actively to the achievement of the Board’s tasks referred to in Article 66;
> (b) are designated as a single contact point vis-à-vis the Board and, where appropriate, taking into account Member States’ needs, as a single contact point for stakeholders;
> (c) are empowered to facilitate consistency and coordination between national competent authorities in their Member State as regards the implementation of this Regulation, including through the collection of relevant data and information for the purpose of fulfilling their tasks on the Board.

P7 `AIA:art:65:3`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 3: Each representative shall be designated by their Member State for a period of three years, renewable once.

P8 `AIA:art:65:2`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 2: The Board shall be composed of one representative per Member State. The European Data Protection Supervisor shall participate as observer. The AI Office shall also attend the Board’s meetings, without taking part in the votes. Other national and Union authorities, bodies or experts may be invited to the meetings by the Board on a case by case basis, where the issues discussed are of relevance for them.

P10 `AIA:art:65:8`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 8: The Board shall be chaired by one of the representatives of the Member States. The AI Office shall provide the secretariat for the Board, convene the meetings upon request of the Chair, and prepare the agenda in accordance with the tasks of the Board pursuant to this Regulation and its rules of procedure.

P14 `GDPR:art:68:3`

> GDPR Article 68 European Data Protection Board, paragraph 3: The Board shall be composed of the head of one supervisory authority of each Member State and of the European Data Protection Supervisor, or their respective representatives.

## f31: units

**Question:** For how long must a class IIa medical device maker retain its conformity paperwork after the final unit is sold?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - Manufacturers must keep the technical documentation, the EU declaration of conformity and any relevant certificates available for the competent authorities for at least 10 years after the last device covered by the declaration has been placed on the market. (`MDR:art:10:8`)
  - For implantable devices, the period is at least 15 years after the last device has been placed on the market. (`MDR:art:10:8`)
- reference answer: At least 10 years after the last device covered by the EU declaration of conformity has been placed on the market: the technical documentation, the declaration and any relevant certificates must stay available to the competent authorities. If the device is implantable, the period is at least 15 years.
- second annotator's reason: P4 and P11 state the retention period for class IIa devices' conformity paperwork, which is 10 years after the last device has been placed on the market. P6 also supports this, stating that manufacturers shall keep the technical documentation, the EU declaration of conformity, and any relevant certificates for at least 10 years after the last device has been placed on the market.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:IX:s4:p3` | none | no |
| P2 | `MDR:anx:XI:s5` | none | no |
| P3 | `MDR:art:52:6` | none | no |
| P4 | `MDR:anx:XI:s10` | none | yes |
| P5 | `MDR:art:52:4` | none | no |
| P6 | `MDR:art:10:8` | gold | yes |
| P7 | `MDR:anx:X:s7` | none | no |
| P8 | `MDR:art:52:7` | none | no |
| P9 | `MDR:anx:XI:s2` | none | no |
| P10 | `MDR:anx:IX:s7:p2` | none | no |
| P11 | `MDR:anx:XI:s6` | none | yes |
| P12 | `MDR:anx:IX:s12` | none | no |
| P13 | `MDR:anx:XI:s9` | none | no |
| P14 | `MDR:rct:60` | none | no |

P4 `MDR:anx:XI:s10`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 18. Application to class IIa devices: 18.1. By way of derogation from Section 11, by virtue of the EU declaration of conformity the manufacturer shall be deemed to ensure and to declare that the class IIa devices in question are manufactured in conformity with the technical documentation referred to in Annexes II and III and meet the requirements of this Regulation which apply to them.
> 18.2. The verification conducted by the notified body in accordance with Section 14 is intended to confirm the conformity of the class IIa devices in question with the technical documentation referred to in Annexes II and III and with the requirements of this Regulation which apply to them.
> 18.3. If the verification referred to in Section 18.2 confirms that the class IIa devices in question conform to the technical documentation referred to in Annexes II and III and meet the requirements of this Regulation which apply to them, the notified body shall issue a certificate pursuant to this Part of this Annex.
> 18.4. By way of derogation from Section 17, the manufacturer or its authorised representative shall, for a period ending no sooner than 10 years after the last device has been placed on the market, keep at the disposal of the competent authorities:
> — the EU declaration of conformity,
> — the technical documentation referred to in Annexes II and III, and
> — the certificate referred to in Section 18.3.
> Section 8 of Annex IX shall apply.

P6 `MDR:art:10:8`

> MDR Article 10 General obligations of manufacturers, paragraph 8: Manufacturers shall keep the technical documentation, the EU declaration of conformity and, if applicable, a copy of any relevant certificate, including any amendments and supplements, issued in accordance with Article 56, available for the competent authorities for a period of at least 10 years after the last device covered by the EU declaration of conformity has been placed on the market. In the case of implantable devices, the period shall be at least 15 years after the last device has been placed on the market.
> Upon request by a competent authority, the manufacturer shall, as indicated therein, provide that technical documentation in its entirety or a summary thereof.
> A manufacturer with a registered place of business outside the Union shall, in order to allow its authorised representative to fulfil the tasks mentioned in Article 11(3), ensure that the authorised representative has the necessary documentation permanently available.

P11 `MDR:anx:XI:s6`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 10. Application to class IIa devices: 10.1. By way of derogation from Section 5, by virtue of the EU declaration of conformity the manufacturer shall be deemed to ensure and to declare that the class IIa devices in question are manufactured in conformity with the technical documentation referred to in Annexes II and III and meet the requirements of this Regulation which apply to them.
> 10.2. For class IIa devices the notified body shall assess, as part of the assessment referred to in Section 6.3, whether the technical documentation as referred to in Annexes II and III for the devices selected on a representative basis is compliant with this Regulation.
> In choosing a representative sample or samples of devices, the notified body shall take into account the novelty of the technology, similarities in design, technology, manufacturing and sterilisation methods, the intended use and the results of any previous relevant assessments (e.g. with regard to physical, chemical, biological or clinical properties) that have been carried out in accordance with this Regulation. The notified body shall document its rationale for the sample or samples of devices taken.
> 10.3. Where the assessment under Section 10.2. confirms that the class IIa devices in question conform to the technical documentation referred to in Annexes II and III and meet the requirements of this Regulation which apply to them, the notified body shall issue a certificate pursuant to this Part of this Annex.
> 10.4. Samples additional to those taken for the initial conformity assessment of devices shall be assessed by the notified body as part of the surveillance assessment referred to in Section 7.
> 10.5. By way of derogation from Section 6, the manufacturer or its authorised representative shall, for a period ending no sooner than 10 years after the last device has been placed on the market, keep at the disposal of the competent authorities:
> — the EU declaration of conformity,
> — the technical documentation referred to in Annexes II and III, and
> — the certificate referred to in Section 10.3.
> Section 8 of Annex IX shall apply.

## f32: units

**Question:** What specific AI Act rules apply when drafting aviation rules for AI systems that are safety components?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - When the Commission adopts implementing or delegated acts under the aviation safety Regulation (EU) 2018/1139 concerning AI systems that are safety components, the requirements for high-risk AI systems in Chapter III, Section 2 of the AI Act must be taken into account. (`AIA:art:108`)
- reference answer: The requirements for high-risk AI systems in Chapter III, Section 2 of the AI Act. The Commission must take them into account when it adopts implementing or delegated acts under the aviation safety Regulation (EU) 2018/1139 on AI systems that are safety components.
- second annotator's reason: P1 and P3 together state the answer: P1 defines high-risk AI systems, including those used as safety components, and P3 mandates that aviation rules for such systems must consider the requirements in Chapter III, Section 2 of the AI Act. P8, P9, P10, and P11 further reinforce this by specifying that the requirements of Chapter III, Section 2 must be taken into account when drafting aviation rules for AI systems that are safety components.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:6:1` | none | yes |
| P2 | `AIA:art:6:8` | none | no |
| P3 | `AIA:art:107` | none | yes |
| P4 | `AIA:art:1:2` | none | no |
| P5 | `AIA:art:2:2` | none | no |
| P6 | `AIA:art:106` | none | no |
| P7 | `AIA:art:6:7` | none | no |
| P8 | `AIA:art:108` | gold | yes |
| P9 | `AIA:art:109` | none | yes |
| P10 | `AIA:rct:49` | acceptable instead of AIA:art:108 | yes |
| P11 | `AIA:art:105` | none | yes |
| P12 | `AIA:art:6:5` | none | no |
| P13 | `AIA:art:6:6` | none | no |
| P14 | `AIA:art:73:10` | none | no |

P1 `AIA:art:6:1`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 1: Irrespective of whether an AI system is placed on the market or put into service independently of the products referred to in points (a) and (b), that AI system shall be considered to be high-risk where both of the following conditions are fulfilled:
> (a) the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I;
> (b) the product whose safety component pursuant to point (a) is the AI system, or the AI system itself as a product, is required to undergo a third-party conformity assessment, with a view to the placing on the market or the putting into service of that product pursuant to the Union harmonisation legislation listed in Annex I.

P3 `AIA:art:107`

> AIA Article 107 Amendment to Regulation (EU) 2018/858: In Article 5 of Regulation (EU) 2018/858 the following paragraph is added:
> ‘4. When adopting delegated acts pursuant to paragraph 3 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.

P8 `AIA:art:108`

> AIA Article 108 Amendments to Regulation (EU) 2018/1139: Regulation (EU) 2018/1139 is amended as follows:
> (1) in Article 17, the following paragraph is added:
> ‘3. Without prejudice to paragraph 2, when adopting implementing acts pursuant to paragraph 1 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.
> (2) in Article 19, the following paragraph is added:
> ‘4. When adopting delegated acts pursuant to paragraphs 1 and 2 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.’ ;
> (3) in Article 43, the following paragraph is added:
> ‘4. When adopting implementing acts pursuant to paragraph 1 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.’ ;
> (4) in Article 47, the following paragraph is added:
> ‘3. When adopting delegated acts pursuant to paragraphs 1 and 2 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.’ ;
> (5) in Article 57, the following subparagraph is added:
> ‘When adopting those implementing acts concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.’;
> (6) in Article 58, the following paragraph is added:
> ‘3. When adopting delegated acts pursuant to paragraphs 1 and 2 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.’.

P9 `AIA:art:109`

> AIA Article 109 Amendment to Regulation (EU) 2019/2144: In Article 11 of Regulation (EU) 2019/2144, the following paragraph is added:
> ‘3. When adopting the implementing acts pursuant to paragraph 2, concerning artificial intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.

P10 `AIA:rct:49`

> AIA Recital 49: As regards high-risk AI systems that are safety components of products or systems, or which are themselves products or systems falling within the scope of Regulation (EC) No 300/2008 of the European Parliament and of the Council , Regulation (EU) No 167/2013 of the European Parliament and of the Council , Regulation (EU) No 168/2013 of the European Parliament and of the Council , Directive 2014/90/EU of the European Parliament and of the Council , Directive (EU) 2016/797 of the European Parliament and of the Council , Regulation (EU) 2018/858 of the European Parliament and of the Council , Regulation (EU) 2018/1139 of the European Parliament and of the Council , and Regulation (EU) 2019/2144 of the European Parliament and of the Council , it is appropriate to amend those acts to ensure that the Commission takes into account, on the basis of the technical and regulatory specificities of each sector, and without interfering with existing governance, conformity assessment and enforcement mechanisms and authorities established therein, the mandatory requirements for high-risk AI systems laid down in this Regulation when adopting any relevant delegated or implementing acts on the basis of those acts.

P11 `AIA:art:105`

> AIA Article 105 Amendment to Directive 2014/90/EU: In Article 8 of Directive 2014/90/EU, the following paragraph is added:
> ‘5. For Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, when carrying out its activities pursuant to paragraph 1 and when adopting technical specifications and testing standards in accordance with paragraphs 2 and 3, the Commission shall take into account the requirements set out in Chapter III, Section 2, of that Regulation.

## f33: answerability

**Question:** When an AI system is being supervised in an AI regulatory sandbox, what specific compliance check do market surveillance authorities perform during real-world testing?

- type: `direct_fact`
- answerable: primary True, second False (valid)
- key facts:
  - Where testing in real world conditions is done for AI systems supervised in an AI regulatory sandbox, the market surveillance authorities verify compliance with Article 60 (the conditions for testing in real world conditions) as part of their supervisory role for the sandbox. (`AIA:art:76:2`)
- reference answer: They verify, as part of their supervision of the sandbox, that the testing complies with Article 60 of the AI Act, which sets the conditions for testing in real world conditions.
- second annotator's reason: P1 states that market surveillance authorities verify compliance with Article 60 when supervising testing in real-world conditions within an AI regulatory sandbox. However, it does not specify the exact compliance checks performed. P3, P5, and P6 provide details on compliance checks for testing outside sandboxes, but these are not directly applicable to sandbox testing. P13 mentions agreeing on terms and conditions for sandbox testing but does not specify compliance checks. Therefore, the passages do not fully answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:76:2` | gold | no |
| P2 | `AIA:rct:139:p1` | none | no |
| P3 | `AIA:art:60:4:p1` | none | no |
| P4 | `AIA:art:60:8` | none | no |
| P5 | `AIA:art:60:6` | none | no |
| P6 | `AIA:art:60:7` | none | no |
| P7 | `AIA:art:76:5` | none | no |
| P8 | `AIA:art:74:11` | none | no |
| P9 | `AIA:art:57:7` | none | no |
| P10 | `AIA:art:75:1` | none | no |
| P11 | `AIA:art:57:5` | none | no |
| P12 | `AIA:art:60:1` | none | no |
| P13 | `AIA:art:58:4` | none | no |
| P14 | `AIA:rct:139:p2` | none | no |

P1 `AIA:art:76:2`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 2: Where testing in real world conditions is conducted for AI systems that are supervised within an AI regulatory sandbox under Article 58, the market surveillance authorities shall verify the compliance with Article 60 as part of their supervisory role for the AI regulatory sandbox. Those authorities may, as appropriate, allow the testing in real world conditions to be conducted by the provider or prospective provider, in derogation from the conditions set out in Article 60(4), points (f) and (g).

## f36: units

**Question:** Can a person block the use of their personal data for scientific, historical, or statistical research, and are there any limits?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Where personal data are processed for scientific or historical research or statistical purposes under Article 89(1), the data subject has the right to object on grounds relating to his or her particular situation, unless the processing is necessary for the performance of a task carried out for reasons of public interest. (`GDPR:art:21:6`)
- reference answer: Yes, on grounds relating to your particular situation, you can object to processing of your data for scientific or historical research or statistical purposes. The objection does not apply where the processing is necessary for a task carried out for reasons of public interest.
- second annotator's reason: P11 states that a data subject has the right to object to the processing of their personal data for scientific, historical, or statistical purposes, unless the processing is necessary for a task carried out for reasons of public interest. P1 and P14 provide additional context on derogations from certain rights, including the right to object, under specific conditions and safeguards. P3 and P12 mention safeguards and the principle of data minimisation, which are relevant to the limits of this right.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:89:3` | none | yes |
| P2 | `MDR:art:73:4` | none | no |
| P3 | `GDPR:rct:156` | none | yes |
| P4 | `GDPR:rct:159` | none | no |
| P5 | `GDPR:rct:65` | none | no |
| P6 | `GDPR:art:14:5` | none | no |
| P7 | `GDPR:rct:33` | none | no |
| P8 | `GDPR:rct:160` | none | no |
| P9 | `GDPR:rct:62` | none | no |
| P10 | `GDPR:rct:18` | none | no |
| P11 | `GDPR:art:21:6` | gold | yes |
| P12 | `GDPR:art:89:1` | none | yes |
| P13 | `GDPR:rct:162` | none | no |
| P14 | `GDPR:art:89:2` | none | yes |

P1 `GDPR:art:89:3`

> GDPR Article 89 Safeguards and derogations relating to processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, paragraph 3: Where personal data are processed for archiving purposes in the public interest, Union or Member State law may provide for derogations from the rights referred to in Articles 15, 16, 18, 19, 20 and 21 subject to the conditions and safeguards referred to in paragraph 1 of this Article in so far as such rights are likely to render impossible or seriously impair the achievement of the specific purposes, and such derogations are necessary for the fulfilment of those purposes.

P3 `GDPR:rct:156`

> GDPR Recital 156: The processing of personal data for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes should be subject to appropriate safeguards for the rights and freedoms of the data subject pursuant to this Regulation. Those safeguards should ensure that technical and organisational measures are in place in order to ensure, in particular, the principle of data minimisation. The further processing of personal data for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes is to be carried out when the controller has assessed the feasibility to fulfil those purposes by processing data which do not permit or no longer permit the identification of data subjects, provided that appropriate safeguards exist (such as, for instance, pseudonymisation of the data). Member States should provide for appropriate safeguards for the processing of personal data for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes. Member States should be authorised to provide, under specific conditions and subject to appropriate safeguards for data subjects, specifications and derogations with regard to the information requirements and rights to rectification, to erasure, to be forgotten, to restriction of processing, to data portability, and to object when processing personal data for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes. The conditions and safeguards in question may entail specific procedures for data subjects to exercise those rights if this is appropriate in the light of the purposes sought by the specific processing along with technical and organisational measures aimed at minimising the processing of personal data in pursuance of the proportionality and necessity principles. The processing of personal data for scientific purposes should also comply with other relevant legislation such as on clinical trials.

P11 `GDPR:art:21:6`

> GDPR Article 21 Right to object, paragraph 6: Where personal data are processed for scientific or historical research purposes or statistical purposes pursuant to Article 89(1), the data subject, on grounds relating to his or her particular situation, shall have the right to object to processing of personal data concerning him or her, unless the processing is necessary for the performance of a task carried out for reasons of public interest.

P12 `GDPR:art:89:1`

> GDPR Article 89 Safeguards and derogations relating to processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, paragraph 1: Processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, shall be subject to appropriate safeguards, in accordance with this Regulation, for the rights and freedoms of the data subject. Those safeguards shall ensure that technical and organisational measures are in place in particular in order to ensure respect for the principle of data minimisation. Those measures may include pseudonymisation provided that those purposes can be fulfilled in that manner. Where those purposes can be fulfilled by further processing which does not permit or no longer permits the identification of data subjects, those purposes shall be fulfilled in that manner.

P14 `GDPR:art:89:2`

> GDPR Article 89 Safeguards and derogations relating to processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, paragraph 2: Where personal data are processed for scientific or historical research purposes or statistical purposes, Union or Member State law may provide for derogations from the rights referred to in Articles 15, 16, 18 and 21 subject to the conditions and safeguards referred to in paragraph 1 of this Article in so far as such rights are likely to render impossible or seriously impair the achievement of the specific purposes, and such derogations are necessary for the fulfilment of those purposes.

## f37: units

**Question:** In an MDR type-examination, if the manufacturer has chosen to apply harmonised standards, what must the notified body do about tests and its report?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - The notified body must carry out or arrange for the appropriate assessments and the physical or laboratory tests needed to verify whether the harmonised standards the manufacturer has chosen to apply have actually been applied. (`MDR:anx:X:s3:p2`)
  - It must agree with the applicant on the place where the necessary assessments and tests are carried out. (`MDR:anx:X:s3:p2`)
  - It must draw up an EU type-examination report on the results of the assessments and tests. (`MDR:anx:X:s3:p2`)
- reference answer: It must carry out or arrange for the assessments and the physical or laboratory tests needed to verify that the harmonised standards the manufacturer chose have actually been applied, and agree with the applicant where these are carried out. It must then draw up an EU type-examination report on the results.
- second annotator's reason: P3 and P6 state parts of the answer. P3 states that the notified body must carry out or arrange for the appropriate assessments and the physical or laboratory tests necessary to verify whether, in the event that the manufacturer has chosen to apply the relevant harmonised standards, those standards have actually been applied. P6 states that the notified body must carry out the appropriate examinations and tests in order to verify that the solutions adopted by the manufacturer meet the general safety and performance requirements set out in Annex I. Such examinations and tests shall include all tests necessary to verify that the manufacturer has in fact applied the relevant standards it has opted to use.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:VII:s17` | none | no |
| P2 | `MDR:anx:VII:s21` | none | no |
| P3 | `MDR:anx:X:s3:p2` | gold | yes |
| P4 | `MDR:rct:76` | none | no |
| P5 | `MDR:anx:VII:s23` | none | no |
| P6 | `MDR:anx:VII:s20` | none | yes |
| P7 | `MDR:anx:VII:s30` | none | no |
| P8 | `MDR:anx:VII:s19` | none | no |
| P9 | `MDR:anx:VII:s25` | none | no |
| P10 | `MDR:anx:IX:s3:p1` | none | no |
| P11 | `MDR:anx:VII:s29:p1` | none | no |
| P12 | `MDR:anx:VII:s29:p2` | none | no |
| P13 | `MDR:anx:X:s3:p1` | none | no |
| P14 | `MDR:anx:X:s2` | none | no |

P3 `MDR:anx:X:s3:p2`

> MDR Annex X CONFORMITY ASSESSMENT BASED ON TYPE-EXAMINATION, 3. Assessment: (g) carry out or arrange for the appropriate assessments and the physical or laboratory tests necessary to verify whether, in the event that the manufacturer has chosen to apply the relevant harmonised standards, those standards have actually been applied;
> (h) agree with the applicant on the place where the necessary assessments and tests are to be carried out; and
> (i) draw up an EU type-examination report on the results of the assessments and tests carried out under points (a) to (g).

P6 `MDR:anx:VII:s20`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, Type-examinations: The notified body shall have documented procedures, sufficient expertise and facilities for the type-examination of devices in accordance with Annex X including the capacity to:
> — examine and assess the technical documentation taking account of Sections 4.5.4. to 4.5.6., and verify that the type has been manufactured in conformity with that documentation;
> — establish a test plan identifying all relevant and critical parameters which need to be tested by the notified body or under its responsibility;
> — document its rationale for the selection of those parameters;
> — carry out the appropriate examinations and tests in order to verify that the solutions adopted by the manufacturer meet the general safety and performance requirements set out in Annex I. Such examinations and tests shall include all tests necessary to verify that the manufacturer has in fact applied the relevant standards it has opted to use;
> — agree with the applicant as to where the necessary tests will be performed if they are not to be carried out directly by the notified body; and
> — assume full responsibility for test results. Test reports submitted by the manufacturer shall only be taken into account if they have been issued by conformity assessment bodies which are competent and independent of the manufacturer.

## f41: units

**Question:** What action can a market surveillance authority take if it is aware of a serious incident during real-world testing of an AI system?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Where a market surveillance authority is informed of a serious incident or has other grounds to consider that the conditions of Articles 60 and 61 are not met, it may decide on its territory to suspend or terminate the testing in real world conditions. (`AIA:art:76:3`)
  - It may instead require the provider or prospective provider and the deployer or prospective deployer to modify any aspect of the testing. (`AIA:art:76:3`)
- reference answer: It may suspend or terminate the testing in real world conditions on its territory, or require the provider and the deployer to modify any aspect of the testing. It can do so when it is informed of a serious incident or has other grounds to consider that the conditions of Articles 60 and 61 are not met.
- second annotator's reason: P12 states that a market surveillance authority, when informed of a serious incident or having grounds to believe testing conditions are not met, may decide to suspend or terminate real-world testing or require modifications. P9 adds that the authority must take appropriate measures within seven days of receiving a serious incident report, as per Regulation (EU) 2019/1020.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:60:7` | none | no |
| P2 | `AIA:art:76:1` | none | no |
| P3 | `AIA:art:20:2` | none | no |
| P4 | `AIA:art:74:13` | none | no |
| P5 | `AIA:art:73:1` | none | no |
| P6 | `AIA:art:76:5` | none | no |
| P7 | `AIA:art:60:8` | none | no |
| P8 | `AIA:art:80:2` | none | no |
| P9 | `AIA:art:73:8` | none | yes |
| P10 | `AIA:rct:155` | none | no |
| P11 | `AIA:art:79:5` | none | no |
| P12 | `AIA:art:76:3` | gold | yes |
| P13 | `AIA:art:60:6` | none | no |
| P14 | `AIA:art:77:3` | none | no |

P9 `AIA:art:73:8`

> AIA Article 73 Reporting of serious incidents, paragraph 8: The market surveillance authority shall take appropriate measures, as provided for in Article 19 of Regulation (EU) 2019/1020, within seven days from the date it received the notification referred to in paragraph 1 of this Article, and shall follow the notification procedures as provided in that Regulation.

P12 `AIA:art:76:3`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 3: Where a market surveillance authority has been informed by the prospective provider, the provider or any third party of a serious incident or has other grounds for considering that the conditions set out in Articles 60 and 61 are not met, it may take either of the following decisions on its territory, as appropriate:
> (a) to suspend or terminate the testing in real world conditions;
> (b) to require the provider or prospective provider and the deployer or prospective deployer to modify any aspect of the testing in real world conditions.

## f42: units

**Question:** How long do the Parliament and Council have to object before a delegated act takes effect, and can that time be extended?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - A delegated act under the MDR enters into force only if neither the European Parliament nor the Council objects within three months of being notified of it, or if both inform the Commission before then that they will not object. (`MDR:art:115:6`)
  - That period is extended by three months at the initiative of the European Parliament or of the Council. (`MDR:art:115:6`)
- reference answer: Three months from notification; the delegated act enters into force only if neither institution objects within that period, or earlier if both say they will not object. Yes, the period is extended by three months at the initiative of the European Parliament or the Council.
- second annotator's reason: Passages P4, P5, and P11 state that the Parliament and Council have three months to object, and this period can be extended by three months at their initiative. These passages fully answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:97:4` | none | no |
| P2 | `MDR:art:115:2` | none | no |
| P3 | `MDR:art:115:5` | none | no |
| P4 | `GDPR:art:92:5` | none | yes |
| P5 | `MDR:art:115:6` | gold | yes |
| P6 | `MDR:art:42:7` | none | no |
| P7 | `GDPR:art:92:4` | none | no |
| P8 | `AIA:art:97:2` | none | no |
| P9 | `MDR:art:115:3` | none | no |
| P10 | `AIA:art:97:5` | none | no |
| P11 | `AIA:art:97:6` | none | yes |
| P12 | `AIA:art:97:3` | none | no |
| P13 | `MDR:rct:90` | none | no |
| P14 | `MDR:art:115:4` | none | no |

P4 `GDPR:art:92:5`

> GDPR Article 92 Exercise of the delegation, paragraph 5: A delegated act adopted pursuant to Article 12(8) and Article 43(8) shall enter into force only if no objection has been expressed by either the European Parliament or the Council within a period of three months of notification of that act to the European Parliament and the Council or if, before the expiry of that period, the European Parliament and the Council have both informed the Commission that they will not object. That period shall be extended by three months at the initiative of the European Parliament or of the Council.

P5 `MDR:art:115:6`

> MDR Article 115 Exercise of the delegation, paragraph 6: A delegated act adopted pursuant to Articles 1(5), 3, 10(4), 18(3), 19(4), 27(10), 44(11), 52(5), 56(6), 61(8), 70(8) and 106(15) shall enter into force only if no objection has been expressed either by the European Parliament or by the Council within a period of three months of notification of that act to the European Parliament and the Council or if, before the expiry of that period, the European Parliament and the Council have both informed the Commission that they will not object. That period shall be extended by three months at the initiative of the European Parliament or of the Council.

P11 `AIA:art:97:6`

> AIA Article 97 Exercise of the delegation, paragraph 6: Any delegated act adopted pursuant to Article 6(6) or (7), Article 7(1) or (3), Article 11(3), Article 43(5) or (6), Article 47(5), Article 51(3), Article 52(4) or Article 53(5) or (6) shall enter into force only if no objection has been expressed by either the European Parliament or the Council within a period of three months of notification of that act to the European Parliament and the Council or if, before the expiry of that period, the European Parliament and the Council have both informed the Commission that they will not object. That period shall be extended by three months at the initiative of the European Parliament or of the Council.

## f45: units

**Question:** What must a maker send to the notified body when releasing a batch of device that uses human blood or plasma?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - On completing each batch of devices incorporating a medicinal substance derived from human blood or plasma, the manufacturer must inform the notified body of the release of the batch and send it the official certificate for the release of the batch of the blood or plasma derivative used in the device, issued by a Member State laboratory or a laboratory designated by a Member State under Directive 2001/83/EC. (`MDR:anx:XI:s8`)
- reference answer: It must inform the notified body that the batch is released and send it the official certificate for the release of the batch of human blood or plasma derivative used in the device. That certificate is issued by a Member State laboratory or a laboratory designated by a Member State under Directive 2001/83/EC.
- second annotator's reason: P2 and P6 state that the maker must send the notified body the official certificate concerning the release of the batch of human blood or plasma derivative used in the device, issued by a Member State laboratory or a laboratory designated for that purpose by a Member State in accordance with Article 114(2) of Directive 2001/83/EC.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:VIII:s17` | none | no |
| P2 | `MDR:anx:XI:s4` | none | yes |
| P3 | `MDR:art:1:8` | none | no |
| P4 | `MDR:anx:IX:s7:p1` | none | no |
| P5 | `MDR:anx:XV:s5:p2` | none | no |
| P6 | `MDR:anx:XI:s8` | gold | yes |
| P7 | `MDR:anx:I:s22:p2` | none | no |
| P8 | `MDR:anx:IX:s10` | none | no |
| P9 | `MDR:anx:XIII` | none | no |
| P10 | `MDR:anx:IX:s11` | none | no |
| P11 | `MDR:anx:I:s22:p1` | none | no |
| P12 | `MDR:anx:VII:s9:p1` | none | no |
| P13 | `MDR:anx:IX:s8:p2` | none | no |
| P14 | `MDR:anx:II:s10:p1` | none | no |

P2 `MDR:anx:XI:s4`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 7. Surveillance: Section 3.1, the first, second and fourth indents of Section 3.2, Sections 3.3, 3.4, 3.6 and 3.7 of Annex IX shall apply.
> In the case of class III devices, surveillance shall also include a check that the quantities of produced or purchased raw material or crucial components approved for the type and correspond to the quantities of finished devices.
> 8. Batch verification in the case of devices incorporating, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in Article 1(8).
> Upon completing the manufacture of each batch of devices that incorporate, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in the first subparagraph of Article 1(8), the manufacturer shall inform the notified body of the release of the batch of devices and send it the official certificate concerning the release of the batch of human blood or plasma derivative used in the device, issued by a Member State laboratory or a laboratory designated for that purpose by a Member State in accordance with Article 114(2) of Directive 2001/83/EC.

P6 `MDR:anx:XI:s8`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 15. Verification by examination and testing of every product: 15.1. Every device shall be examined individually and the appropriate physical or laboratory tests as defined in the relevant standard or standards referred to in Article 8, or equivalent tests and assessments, shall be carried out in order to verify, where appropriate, the conformity of the devices with the type described in the EU type-examination certificate and with the requirements of this Regulation which apply to them.
> 15.2. The notified body shall affix, or have affixed, its identification number to each approved device and shall draw up an EU product verification certificate relating to the tests and assessments carried out.
> 16. Batch verification in the case of devices incorporating, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in Article 1(8).
> Upon completing the manufacture of each batch of devices that incorporate, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in the first subparagraph of Article 1(8), the manufacturer shall inform the notified body of the release of the batch of devices and send it the official certificate concerning the release of the batch of human blood or plasma derivative used in the device, issued by a Member State laboratory or a laboratory designated for that purpose by a Member State in accordance with Article 114(2) of Directive 2001/83/EC.

## f46: units

**Question:** How does the AI Act define a publicly accessible space, even when it has entry rules or capacity limits?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - A publicly accessible space is any publicly or privately owned physical place accessible to an undetermined number of natural persons, regardless of whether certain conditions for access apply and regardless of potential capacity restrictions. (`AIA:art:3:p5`)
- reference answer: It is any physical place, publicly or privately owned, that an undetermined number of people can access, even if certain conditions for access apply and regardless of capacity restrictions.
- second annotator's reason: P3 and P13 together define a publicly accessible space as any physical space accessible to an undetermined number of natural persons, regardless of ownership, use, or access conditions like tickets or registration. P3 provides detailed examples and exceptions, while P13 offers a concise definition. Both passages are necessary for a complete answer.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:77:1` | none | no |
| P2 | `AIA:rct:157` | none | no |
| P3 | `AIA:rct:19` | none | yes |
| P4 | `AIA:art:3:p1` | none | no |
| P5 | `AIA:art:2:12` | none | no |
| P6 | `AIA:art:1:2` | none | no |
| P7 | `AIA:rct:68` | none | no |
| P8 | `AIA:rct:1` | none | no |
| P9 | `AIA:art:57:5` | none | no |
| P10 | `AIA:rct:118` | none | no |
| P11 | `AIA:art:71:4` | none | no |
| P12 | `AIA:art:58:2:p1` | none | no |
| P13 | `AIA:art:3:p5` | gold | yes |
| P14 | `AIA:rct:138` | none | no |

P3 `AIA:rct:19`

> AIA Recital 19: For the purposes of this Regulation the notion of ‘publicly accessible space’ should be understood as referring to any physical space that is accessible to an undetermined number of natural persons, and irrespective of whether the space in question is privately or publicly owned, irrespective of the activity for which the space may be used, such as for commerce, for example, shops, restaurants, cafés; for services, for example, banks, professional activities, hospitality; for sport, for example, swimming pools, gyms, stadiums; for transport, for example, bus, metro and railway stations, airports, means of transport; for entertainment, for example, cinemas, theatres, museums, concert and conference halls; or for leisure or otherwise, for example, public roads and squares, parks, forests, playgrounds. A space should also be classified as being publicly accessible if, regardless of potential capacity or security restrictions, access is subject to certain predetermined conditions which can be fulfilled by an undetermined number of persons, such as the purchase of a ticket or title of transport, prior registration or having a certain age. In contrast, a space should not be considered to be publicly accessible if access is limited to specific and defined natural persons through either Union or national law directly related to public safety or security or through the clear manifestation of will by the person having the relevant authority over the space. The factual possibility of access alone, such as an unlocked door or an open gate in a fence, does not imply that the space is publicly accessible in the presence of indications or circumstances suggesting the contrary, such as. signs prohibiting or restricting access. Company and factory premises, as well as offices and workplaces that are intended to be accessed only by relevant employees and service providers, are spaces that are not publicly accessible. Publicly accessible spaces should not include prisons or border control. Some other spaces may comprise both publicly accessible and non-publicly accessible spaces, such as the hallway of a private residential building necessary to access a doctor’s office or an airport. Online spaces are not covered, as they are not physical spaces. Whether a given space is accessible to the public should however be determined on a case-by-case basis, having regard to the specificities of the individual situation at hand.

P13 `AIA:art:3:p5`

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

## f51: units

**Question:** How long does another EU country have to object to a temporary AI enforcement measure by a different country before it is considered valid?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - A provisional measure taken by a market surveillance authority is deemed justified if no market surveillance authority of another Member State and not the Commission objects within three months of receiving its notification. (`AIA:art:79:8`)
  - For non-compliance with the prohibition of AI practices of Article 5, that period is reduced to 30 days. (`AIA:art:79:8`)
- reference answer: Three months from the notification: if no other Member State's market surveillance authority and not the Commission objects in that time, the provisional measure is deemed justified. For prohibited AI practices the period is 30 days.
- second annotator's reason: P7 and P13 state the time limits for objections to temporary AI enforcement measures. P7 covers when no objection is raised, and P13 covers when an objection is raised. Together, they provide a complete answer to the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:3` | none | no |
| P2 | `AIA:rct:156` | none | no |
| P3 | `GDPR:rct:129` | none | no |
| P4 | `GDPR:art:62:7` | none | no |
| P5 | `AIA:art:2:4` | none | no |
| P6 | `AIA:art:46:5` | none | no |
| P7 | `AIA:art:79:8` | gold | yes |
| P8 | `AIA:art:81:3` | none | no |
| P9 | `AIA:rct:22` | none | no |
| P10 | `AIA:rct:179` | none | no |
| P11 | `AIA:art:81:2` | none | no |
| P12 | `AIA:art:79:2` | none | no |
| P13 | `AIA:art:81:1` | none | yes |
| P14 | `GDPR:art:66:1` | none | no |

P7 `AIA:art:79:8`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 8: Where, within three months of receipt of the notification referred to in paragraph 5 of this Article, no objection has been raised by either a market surveillance authority of a Member State or by the Commission in respect of a provisional measure taken by a market surveillance authority of another Member State, that measure shall be deemed justified. This shall be without prejudice to the procedural rights of the concerned operator in accordance with Article 18 of Regulation (EU) 2019/1020. The three-month period referred to in this paragraph shall be reduced to 30 days in the event of non-compliance with the prohibition of the AI practices referred to in Article 5 of this Regulation.

P13 `AIA:art:81:1`

> AIA Article 81 Union safeguard procedure, paragraph 1: Where, within three months of receipt of the notification referred to in Article 79(5), or within 30 days in the case of non-compliance with the prohibition of the AI practices referred to in Article 5, objections are raised by the market surveillance authority of a Member State to a measure taken by another market surveillance authority, or where the Commission considers the measure to be contrary to Union law, the Commission shall without undue delay enter into consultation with the market surveillance authority of the relevant Member State and the operator or operators, and shall evaluate the national measure. On the basis of the results of that evaluation, the Commission shall, within six months, or within 60 days in the case of non-compliance with the prohibition of the AI practices referred to in Article 5, starting from the notification referred to in Article 79(5), decide whether the national measure is justified and shall notify its decision to the market surveillance authority of the Member State concerned. The Commission shall also inform all other market surveillance authorities of its decision.

## f52: units

**Question:** In an urgent case, for how long can a data protection authority's provisional measures under the GDPR's urgency procedure stay in force?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - In exceptional circumstances, where a supervisory authority concerned considers there is an urgent need to act to protect data subjects' rights and freedoms, it may immediately adopt provisional measures on its own territory with a specified period of validity that does not exceed three months. (`GDPR:art:66:1`)
- reference answer: At most three months. In exceptional circumstances of urgency, a supervisory authority concerned may immediately adopt provisional measures on its own territory, with a period of validity that does not exceed three months.
- second annotator's reason: P7 and P9 state that provisional measures under the urgency procedure can stay in force for a specified period not exceeding three months. P7 provides the legal basis for a supervisory authority to adopt such measures, while P9 reiterates the same duration in the context of justifying provisional measures.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:61:2` | none | no |
| P2 | `GDPR:art:60:11` | none | no |
| P3 | `GDPR:art:99:1` | none | no |
| P4 | `GDPR:art:66:4` | none | no |
| P5 | `GDPR:art:62:7` | none | no |
| P6 | `GDPR:art:66:3` | none | no |
| P7 | `GDPR:art:66:1` | gold | yes |
| P8 | `GDPR:art:99:2` | none | no |
| P9 | `GDPR:rct:137` | none | yes |
| P10 | `GDPR:art:61:8` | none | no |
| P11 | `GDPR:art:66:2` | none | no |
| P12 | `GDPR:rct:133` | none | no |
| P13 | `GDPR:rct:171` | none | no |
| P14 | `GDPR:art:33:1` | none | no |

P7 `GDPR:art:66:1`

> GDPR Article 66 Urgency procedure, paragraph 1: In exceptional circumstances, where a supervisory authority concerned considers that there is an urgent need to act in order to protect the rights and freedoms of data subjects, it may, by way of derogation from the consistency mechanism referred to in Articles 63, 64 and 65 or the procedure referred to in Article 60, immediately adopt provisional measures intended to produce legal effects on its own territory with a specified period of validity which shall not exceed three months. The supervisory authority shall, without delay, communicate those measures and the reasons for adopting them to the other supervisory authorities concerned, to the Board and to the Commission.

P9 `GDPR:rct:137`

> GDPR Recital 137: There may be an urgent need to act in order to protect the rights and freedoms of data subjects, in particular when the danger exists that the enforcement of a right of a data subject could be considerably impeded. A supervisory authority should therefore be able to adopt duly justified provisional measures on its territory with a specified period of validity which should not exceed three months.

## f53: units

**Question:** If a market surveillance authority decides a non-high-risk AI system is actually high-risk, what does it tell the provider to do?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - If the market surveillance authority finds that the AI system is high-risk, it must without undue delay require the provider to take all necessary actions to bring the system into compliance with the AI Act and to take appropriate corrective action within a period the authority may prescribe. (`AIA:art:80:2`)
- reference answer: It must, without undue delay, require the provider to take all necessary actions to bring the AI system into compliance with the AI Act's requirements and obligations, and to take appropriate corrective action within a period the authority may set.
- second annotator's reason: P12 states that if a market surveillance authority finds an AI system classified as non-high-risk is actually high-risk, it requires the provider to take all necessary actions to bring the system into compliance with the AI Act's requirements and obligations, and to take appropriate corrective action within a prescribed period. P5 and P14 add that the provider must ensure all necessary action and corrective action are taken, but P12 fully answers the question by specifying the authority's requirement to the provider.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:6:4` | none | no |
| P2 | `AIA:art:74:13` | none | no |
| P3 | `AIA:art:80:1` | none | no |
| P4 | `AIA:art:82:1` | none | no |
| P5 | `AIA:art:80:4` | none | yes |
| P6 | `AIA:art:74:3` | none | no |
| P7 | `AIA:art:74:6` | none | no |
| P8 | `AIA:art:80:7` | none | no |
| P9 | `AIA:art:20:2` | none | no |
| P10 | `AIA:art:83:2` | none | no |
| P11 | `AIA:art:80:3` | none | no |
| P12 | `AIA:art:80:2` | gold | yes |
| P13 | `AIA:art:80:8` | none | no |
| P14 | `AIA:art:80:5` | none | yes |

P5 `AIA:art:80:4`

> AIA Article 80 Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III, paragraph 4: The provider shall ensure that all necessary action is taken to bring the AI system into compliance with the requirements and obligations laid down in this Regulation. Where the provider of an AI system concerned does not bring the AI system into compliance with those requirements and obligations within the period referred to in paragraph 2 of this Article, the provider shall be subject to fines in accordance with Article 99.

P12 `AIA:art:80:2`

> AIA Article 80 Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III, paragraph 2: Where, in the course of that evaluation, the market surveillance authority finds that the AI system concerned is high-risk, it shall without undue delay require the relevant provider to take all necessary actions to bring the AI system into compliance with the requirements and obligations laid down in this Regulation, as well as take appropriate corrective action within a period the market surveillance authority may prescribe.

P14 `AIA:art:80:5`

> AIA Article 80 Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III, paragraph 5: The provider shall ensure that all appropriate corrective action is taken in respect of all the AI systems concerned that it has made available on the Union market.

## f54: units

**Question:** When planning a medical device study, what specific elements does the required protocol document need to cover?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - The clinical investigation plan must set out the rationale of the clinical investigation. (`MDR:anx:XV:s6`)
  - It must set out the objectives. (`MDR:anx:XV:s6`)
  - It must set out the design methodology. (`MDR:anx:XV:s6`)
  - It must set out the monitoring. (`MDR:anx:XV:s6`)
  - It must set out the conduct of the investigation. (`MDR:anx:XV:s6`)
  - It must set out the record-keeping. (`MDR:anx:XV:s6`)
  - It must set out the method of analysis. (`MDR:anx:XV:s6`)
- reference answer: The clinical investigation plan must set out the rationale, objectives, design methodology, monitoring, conduct, record-keeping and method of analysis of the investigation. It must contain in particular the information listed in Annex XV, and any part submitted in a separate document must be referenced in it.
- second annotator's reason: P3, P6, and P11 together provide a comprehensive list of elements required in the protocol document for a medical device study, covering design, methodology, ethical considerations, and reporting. P4 and P10 provide context on the general requirements and purposes of clinical investigations, which are necessary to understand the scope of the protocol document.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:rct:48` | none | no |
| P2 | `MDR:anx:IX:s6:p1` | none | no |
| P3 | `MDR:anx:XV:s7:p2` | none | yes |
| P4 | `MDR:art:62:4:p2` | none | yes |
| P5 | `MDR:anx:XV:s3` | none | no |
| P6 | `MDR:anx:XV:s6` | gold | yes |
| P7 | `MDR:anx:XV:s9:p1` | none | no |
| P8 | `MDR:anx:XV:s8` | none | no |
| P9 | `MDR:anx:II:s2` | none | no |
| P10 | `MDR:art:62:1` | none | yes |
| P11 | `MDR:anx:XV:s9:p2` | none | yes |
| P12 | `MDR:art:1:7` | none | no |
| P13 | `MDR:anx:II:s9` | none | no |
| P14 | `MDR:rct:71` | none | no |

P3 `MDR:anx:XV:s7:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3.1. General: 3.6.4. Details of measures to be taken to minimise bias, such as randomisation, and management of potential confounding factors.
> 3.6.5. Description of the clinical procedures and diagnostic methods relating to the clinical investigation and in particular highlighting any deviation from normal clinical practice.
> 3.6.6. Monitoring plan.
> 3.7. Statistical considerations, with justification, including a power calculation for the sample size, if applicable.
> 3.8. Data management.
> 3.9. Information about any amendments to the CIP.
> 3.10. Policy regarding follow-up and management of any deviations from the CIP at the investigational site and clear prohibition of use of waivers from the CIP.
> 3.11. Accountability regarding the device, in particular control of access to the device, follow-up in relation to the device used in the clinical investigation and the return of unused, expired or malfunctioning devices.
> 3.12. Statement of compliance with the recognised ethical principles for medical research involving humans, and the principles of good clinical practice in the field of clinical investigations of devices, as well as with the applicable regulatory requirements.
> 3.13. Description of the Informed consent process.
> 3.14. Safety reporting, including definitions of adverse events and serious adverse events, device deficiencies, procedures and timelines for reporting.
> 3.15. Criteria and procedures for follow-up of subjects following the end, temporary halt or early termination of an investigation, for follow-up of subjects who have withdrawn their consent and procedures for subjects lost to follow-up. Such procedures shall for implantable devices, cover as a minimum traceability.
> 3.16. A description of the arrangements for taking care of the subjects after their participation in the clinical investigation has ended, where such additional care is necessary because of the subjects' participation in the clinical investigation and where it differs from that normally expected for the medical condition in question.
> 3.17. Policy as regards the establishment of the clinical investigation report and publication of results in accordance with the legal requirements and the ethical principles referred to in Section 1 of Chapter I.
> 3.18. List of the technical and functional features of the device, with specific mention of those covered by the investigation.
> 3.19. Bibliography.

P4 `MDR:art:62:4:p2`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 4: (l) the investigational device(s) in question conform(s) to the applicable general safety and performance requirements set out in Annex I apart from the aspects covered by the clinical investigation and that, with regard to those aspects, every precaution has been taken to protect the health and safety of the subjects. This includes, where appropriate, technical and biological safety testing and pre-clinical evaluation, as well as provisions in the field of occupational safety and accident prevention, taking into consideration the state of the art;
> (m) the requirements of Annex XV are fulfilled.

P6 `MDR:anx:XV:s6`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3. Clinical Investigation Plan: The clinical investigation plan (CIP) shall set out the rationale, objectives, design methodology, monitoring, conduct, record-keeping and the method of analysis for the clinical investigation. It shall contain in particular the information as laid down in this Annex. If part of this information is submitted in a separate document, it shall be referenced in the CIP.

P10 `MDR:art:62:1`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 1: Clinical investigations shall be designed, authorised, conducted, recorded and reported in accordance with the provisions of this Article and of Articles 63 to 80, the acts adopted pursuant to Article 81, and Annex XV, where carried out as part of the clinical evaluation for conformity assessment purposes, for one or more of the following purposes:
> (a) to establish and verify that, under normal conditions of use, a device is designed, manufactured and packaged in such a way that it is suitable for one or more of the specific purposes listed in point (1) of Article 2, and achieves the performance intended as specified by its manufacturer;
> (b) to establish and verify the clinical benefits of a device as specified by its manufacturer;
> (c) to establish and verify the clinical safety of the device and to determine any undesirable side-effects, under normal conditions of use of the device, and assess whether they constitute acceptable risks when weighed against the benefits to be achieved by the device.

P11 `MDR:anx:XV:s9:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, CHAPTER III OTHER OBLIGATIONS OF THE SPONSOR: — A summary of the clinical investigation plan covering objectives, design, ethical aspects, monitoring and quality measures, selection criteria, target patient populations, sample size, treatment schedules, follow-up duration, concomitant treatments, statistical plan, including hypothesis, sample size calculation and analysis methods, as well as a justification.
> — Results of the clinical investigation covering, with rationale and justification, subject demographics, analysis of results related to chosen endpoints, details of subgroup analysis, as well as compliance with the CIP, and covering follow-up of missing data and of patients withdrawing from the clinical investigation, or lost to follow-up.
> — Summary of serious adverse events, adverse device effects, device deficiencies and any relevant corrective actions.
> — Discussion and overall conclusions covering safety and performance results, assessment of risks and clinical benefits, discussion of clinical relevance in accordance with clinical state of the art, any specific precautions for specific patient populations, implications for the investigational device, limitations of the investigation.

## f57: units

**Question:** May a distributor sell a high-risk AI system it believes is not compliant, and whom must it tell if the system presents a risk?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - A distributor that considers, or has reason to consider, that a high-risk AI system does not conform to the requirements must not make it available on the market until it has been brought into conformity. (`AIA:art:24:2`)
  - If the system presents a risk within the meaning of Article 79(1), the distributor must inform the provider or the importer of the system, as applicable. (`AIA:art:24:2`)
- reference answer: No. A distributor that considers or has reason to consider that the system does not meet the requirements must not make it available until it has been brought into conformity. If the system presents a risk, the distributor must also inform the provider or the importer, as applicable.
- second annotator's reason: P13 states that a distributor must not sell a high-risk AI system it believes is not compliant. P12 states that if the system presents a risk, the distributor must tell the provider or importer and the competent authorities.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:24:3` | none | no |
| P2 | `AIA:art:24:5` | none | no |
| P3 | `AIA:art:6:1` | none | no |
| P4 | `AIA:art:24:6` | none | no |
| P5 | `AIA:art:25:1` | none | no |
| P6 | `AIA:rct:51` | none | no |
| P7 | `AIA:art:20:1` | none | no |
| P8 | `AIA:rct:84` | none | no |
| P9 | `AIA:art:26:8` | none | no |
| P10 | `AIA:art:82:1` | none | no |
| P11 | `AIA:art:26:5` | none | no |
| P12 | `AIA:art:24:4` | none | yes |
| P13 | `AIA:art:24:2` | gold | yes |
| P14 | `AIA:art:23:2` | none | no |

P12 `AIA:art:24:4`

> AIA Article 24 Obligations of distributors, paragraph 4: A distributor that considers or has reason to consider, on the basis of the information in its possession, a high-risk AI system which it has made available on the market not to be in conformity with the requirements set out in Section 2, shall take the corrective actions necessary to bring that system into conformity with those requirements, to withdraw it or recall it, or shall ensure that the provider, the importer or any relevant operator, as appropriate, takes those corrective actions. Where the high-risk AI system presents a risk within the meaning of Article 79(1), the distributor shall immediately inform the provider or importer of the system and the authorities competent for the high-risk AI system concerned, giving details, in particular, of the non-compliance and of any corrective actions taken.

P13 `AIA:art:24:2`

> AIA Article 24 Obligations of distributors, paragraph 2: Where a distributor considers or has reason to consider, on the basis of the information in its possession, that a high-risk AI system is not in conformity with the requirements set out in Section 2, it shall not make the high-risk AI system available on the market until the system has been brought into conformity with those requirements. Furthermore, where the high-risk AI system presents a risk within the meaning of Article 79(1), the distributor shall inform the provider or the importer of the system, as applicable, to that effect.

## f58: units

**Question:** What key sections must a finished study report for a medical device trial contain?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - The clinical investigation report must include cover pages with the title, the investigational device, the single identification number, the CIP number and the details and signatures of the coordinating and principal investigators. (`MDR:anx:XV:s9:p1`)
  - It must include the details of the author and the date of the report. (`MDR:anx:XV:s9:p1`)
  - It must include a summary of the investigation, covering its title, purpose, description, design and methods, results and conclusion, the completion date and details of any early termination, temporary halt or suspension. (`MDR:anx:XV:s9:p1`)
  - It must include a description of the investigational device, in particular its clearly defined intended purpose. (`MDR:anx:XV:s9:p1`)
  - It must include a summary of the clinical investigation plan, including objectives, design, ethical aspects, monitoring, selection criteria, sample size, statistical plan and a justification. (`MDR:anx:XV:s9:p2`)
  - It must include the results, with subject demographics, analysis of the endpoints, subgroup analyses, compliance with the CIP and follow-up of missing data and of withdrawn or lost patients. (`MDR:anx:XV:s9:p2`)
  - It must include a summary of serious adverse events, adverse device effects, device deficiencies and corrective actions. (`MDR:anx:XV:s9:p2`)
  - It must include a discussion and overall conclusions on safety and performance, risks and clinical benefits, clinical relevance, precautions for specific patient populations, implications for the device and limitations. (`MDR:anx:XV:s9:p2`)
- reference answer: The sponsor's clinical investigation report must include cover pages identifying the investigation, device and investigators, the author and date, a summary of the investigation (including completion date and any early termination or halt), and a description of the device and its intended purpose. It must then summarise the clinical investigation plan, present the results (demographics, endpoint and subgroup analyses, compliance with the plan, missing data and withdrawals), and summarise serious adverse events, adverse device effects, device deficiencies and corrective actions. It ends with a discussion and overall conclusions on safety, performance, risks and benefits, clinical relevance, precautions, implications for the device and limitations.
- second annotator's reason: P2, P3 and P5 together list the key sections that a finished study report for a medical device trial must contain. P2 lists sections 3.6.4 to 3.19, P3 lists the cover page, author details, a summary of the investigation, and the investigational device description, and P5 lists a summary of the clinical investigation plan, results of the clinical investigation, a summary of serious adverse events, and discussion and overall conclusions.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:77:6` | none | no |
| P2 | `MDR:anx:XV:s7:p2` | none | yes |
| P3 | `MDR:anx:XV:s9:p1` | gold | yes |
| P4 | `MDR:art:62:1` | none | no |
| P5 | `MDR:anx:XV:s9:p2` | gold | yes |
| P6 | `MDR:art:32:1` | none | no |
| P7 | `MDR:art:77:7` | none | no |
| P8 | `MDR:art:62:7` | none | no |
| P9 | `MDR:art:61:11` | none | no |
| P10 | `MDR:anx:XV:s4:p1` | none | no |
| P11 | `MDR:art:61:12` | none | no |
| P12 | `MDR:art:77:5` | none | no |
| P13 | `MDR:rct:48` | none | no |
| P14 | `MDR:anx:II:s9` | none | no |

P2 `MDR:anx:XV:s7:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3.1. General: 3.6.4. Details of measures to be taken to minimise bias, such as randomisation, and management of potential confounding factors.
> 3.6.5. Description of the clinical procedures and diagnostic methods relating to the clinical investigation and in particular highlighting any deviation from normal clinical practice.
> 3.6.6. Monitoring plan.
> 3.7. Statistical considerations, with justification, including a power calculation for the sample size, if applicable.
> 3.8. Data management.
> 3.9. Information about any amendments to the CIP.
> 3.10. Policy regarding follow-up and management of any deviations from the CIP at the investigational site and clear prohibition of use of waivers from the CIP.
> 3.11. Accountability regarding the device, in particular control of access to the device, follow-up in relation to the device used in the clinical investigation and the return of unused, expired or malfunctioning devices.
> 3.12. Statement of compliance with the recognised ethical principles for medical research involving humans, and the principles of good clinical practice in the field of clinical investigations of devices, as well as with the applicable regulatory requirements.
> 3.13. Description of the Informed consent process.
> 3.14. Safety reporting, including definitions of adverse events and serious adverse events, device deficiencies, procedures and timelines for reporting.
> 3.15. Criteria and procedures for follow-up of subjects following the end, temporary halt or early termination of an investigation, for follow-up of subjects who have withdrawn their consent and procedures for subjects lost to follow-up. Such procedures shall for implantable devices, cover as a minimum traceability.
> 3.16. A description of the arrangements for taking care of the subjects after their participation in the clinical investigation has ended, where such additional care is necessary because of the subjects' participation in the clinical investigation and where it differs from that normally expected for the medical condition in question.
> 3.17. Policy as regards the establishment of the clinical investigation report and publication of results in accordance with the legal requirements and the ethical principles referred to in Section 1 of Chapter I.
> 3.18. List of the technical and functional features of the device, with specific mention of those covered by the investigation.
> 3.19. Bibliography.

P3 `MDR:anx:XV:s9:p1`

> MDR Annex XV CLINICAL INVESTIGATIONS, CHAPTER III OTHER OBLIGATIONS OF THE SPONSOR: 1. The sponsor shall undertake to keep available for the competent national authorities any documentation necessary to provide evidence for the documentation referred to in Chapter II of this Annex. If the sponsor is not the natural or legal person responsible for the manufacture of the investigational device, that obligation may be fulfilled by that person on behalf of the sponsor.
> 2. The Sponsor shall have an agreement in place to ensure that any serious adverse events or any other event as referred to in Article 80(2) are reported by the investigator or investigators to the sponsor in a timely manner.
> 3. The documentation mentioned in this Annex shall be kept for a period of at least 10 years after the clinical investigation with the device in question has ended, or, in the event that the device is subsequently placed on the market, at least 10 years after the last device has been placed on the market. In the case of implantable devices, the period shall be at least 15 years.
> Each Member State shall require that this documentation is kept at the disposal of the competent authorities for the period referred to in the first subparagraph in case the sponsor, or its contact person or legal representative as referred to in Article 62(2) established within its territory, goes bankrupt or ceases its activity prior to the end of this period.
> 4. The Sponsor shall appoint a monitor that is independent from the investigational site to ensure that the investigation is conducted in accordance with the CIP, the principles of good clinical practice and this Regulation.
> 5. The Sponsor shall complete the follow-up of investigation subjects.
> 6. The Sponsor shall provide evidence that the investigation is being conducted in line with good clinical practice, for instance through internal or external inspection.
> 7. The Sponsor shall prepare a clinical investigation report which includes at least the following:
> — Cover/introductory page or pages indicating the title of the investigation, the investigational device, the single identification number, the CIP number and the details with signatures of the coordinating investigators and the principal investigators from each investigational site.
> — Details of the author and date of the report.
> — A summary of the investigation covering the title, purpose of the investigation, description of the investigation, investigational design and methods used, the results of the investigation and conclusion of the investigation. The completion date of the investigation, and in particular details of early termination, temporary halts or suspensions of investigations.
> — Investigational device description, in particular clearly defined intended purpose.

P5 `MDR:anx:XV:s9:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, CHAPTER III OTHER OBLIGATIONS OF THE SPONSOR: — A summary of the clinical investigation plan covering objectives, design, ethical aspects, monitoring and quality measures, selection criteria, target patient populations, sample size, treatment schedules, follow-up duration, concomitant treatments, statistical plan, including hypothesis, sample size calculation and analysis methods, as well as a justification.
> — Results of the clinical investigation covering, with rationale and justification, subject demographics, analysis of results related to chosen endpoints, details of subgroup analysis, as well as compliance with the CIP, and covering follow-up of missing data and of patients withdrawing from the clinical investigation, or lost to follow-up.
> — Summary of serious adverse events, adverse device effects, device deficiencies and any relevant corrective actions.
> — Discussion and overall conclusions covering safety and performance results, assessment of risks and clinical benefits, discussion of clinical relevance in accordance with clinical state of the art, any specific precautions for specific patient populations, implications for the investigational device, limitations of the investigation.

## f61: units

**Question:** When regulators review a notified body's work, what specific things related to the manufacturer's paperwork and the body's conclusions do they verify?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - The authority responsible for notified bodies reviews whether the notified body's assessment was conducted appropriately, checking the procedures used, the associated documentation and the notified body's conclusions. (`MDR:art:45:3`)
  - The check includes the manufacturer's technical documentation and clinical evaluation documentation on which the notified body based its assessment, and the reviews are conducted using common specifications. (`MDR:art:45:3`)
- reference answer: The authority responsible for notified bodies checks whether the assessment was conducted appropriately, looking at the procedures used, the associated documentation and the notified body's conclusions. This includes the manufacturer's technical documentation and clinical evaluation documentation on which the assessment was based, and the review uses common specifications.
- second annotator's reason: P1 and P3 state that regulators verify the notified body's conclusions based on the manufacturer's technical and clinical evaluation documentation. P3 adds that they check the procedures used and associated documentation. P11 mentions that regulators review the notified body's assessments of the manufacturer's technical documentation, particularly clinical evaluation documentation, as outlined in Article 45, which aligns with P1 and P3.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:45:1` | none | yes |
| P2 | `MDR:art:53:2` | none | no |
| P3 | `MDR:art:45:3` | gold | yes |
| P4 | `MDR:art:44:5` | none | no |
| P5 | `MDR:anx:VII:s28` | none | no |
| P6 | `MDR:rct:51` | none | no |
| P7 | `MDR:anx:VII:s15` | none | no |
| P8 | `MDR:anx:VII:s25` | none | no |
| P9 | `MDR:anx:VII:s29:p1` | none | no |
| P10 | `MDR:anx:VII:s22` | none | no |
| P11 | `MDR:art:44:8` | none | yes |
| P12 | `MDR:anx:VII:s29:p2` | none | no |
| P13 | `MDR:art:44:2` | none | no |
| P14 | `MDR:art:36:2` | none | no |

P1 `MDR:art:45:1`

> MDR Article 45 Review of notified body assessment of technical documentation and clinical evaluation documentation, paragraph 1: The authority responsible for notified bodies, as part of its ongoing monitoring of notified bodies, shall review an appropriate number of notified body assessments of manufacturers' technical documentation, in particular the clinical evaluation documentation as referred to in points (c) and (d) of Section 6.1 of Annex II to verify the conclusions drawn by the notified body based on the information presented by the manufacturer. The reviews by the authority responsible for notified bodies shall be conducted both off-site and on-site.

P3 `MDR:art:45:3`

> MDR Article 45 Review of notified body assessment of technical documentation and clinical evaluation documentation, paragraph 3: The authority responsible for notified bodies shall review whether the assessment by the notified body was conducted appropriately and shall check the procedures used, associated documentation and the conclusions drawn by the notified body. Such checking shall include the technical documentation and clinical evaluation documentation of the manufacturer upon which the notified body has based its assessment. Such reviews shall be conducted utilising CS.

P11 `MDR:art:44:8`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 8: The authority responsible for notified bodies shall review the assessments by notified bodies of manufacturers' technical documentation, in particular the clinical evaluation documentation as further outlined in Article 45.

## f67: units

**Question:** Which specific microenterprises are permitted to meet AI quality management duties in a simplified way under the new EU AI rules?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Microenterprises within the meaning of Recommendation 2003/361/EC may comply with certain elements of the quality management system in a simplified manner, provided that they have no partner enterprises or linked enterprises. (`AIA:art:63:1`)
- reference answer: Microenterprises as defined in Recommendation 2003/361/EC that have no partner or linked enterprises may comply with certain elements of the quality management system in a simplified manner; the Commission issues guidelines on which elements.
- second annotator's reason: P10 states that microenterprises within the meaning of Recommendation 2003/361/EC may comply with certain elements of the quality management system required by Article 17 of the AI Act in a simplified manner, provided they do not have partner or linked enterprises. P4 supports this by explaining the rationale for allowing microenterprises to fulfill quality management duties in a simplified way, focusing on reducing administrative burden and costs without compromising protection levels.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:143:p1` | none | no |
| P2 | `AIA:art:62:1` | none | no |
| P3 | `AIA:art:58:2:p1` | none | no |
| P4 | `AIA:rct:146` | none | yes |
| P5 | `AIA:rct:139:p1` | none | no |
| P6 | `AIA:rct:143:p2` | none | no |
| P7 | `AIA:rct:9:p1` | none | no |
| P8 | `AIA:art:96:1` | none | no |
| P9 | `AIA:rct:145` | none | no |
| P10 | `AIA:art:63:1` | gold | yes |
| P11 | `AIA:rct:109` | none | no |
| P12 | `AIA:art:58:3` | none | no |
| P13 | `AIA:rct:8` | none | no |
| P14 | `AIA:art:1:2` | none | no |

P4 `AIA:rct:146`

> AIA Recital 146: Moreover, in light of the very small size of some operators and in order to ensure proportionality regarding costs of innovation, it is appropriate to allow microenterprises to fulfil one of the most costly obligations, namely to establish a quality management system, in a simplified manner which would reduce the administrative burden and the costs for those enterprises without affecting the level of protection and the need for compliance with the requirements for high-risk AI systems. The Commission should develop guidelines to specify the elements of the quality management system to be fulfilled in this simplified manner by microenterprises.

P10 `AIA:art:63:1`

> AIA Article 63 Derogations for specific operators, paragraph 1: Microenterprises within the meaning of Recommendation 2003/361/EC may comply with certain elements of the quality management system required by Article 17 of this Regulation in a simplified manner, provided that they do not have partner enterprises or linked enterprises within the meaning of that Recommendation. For that purpose, the Commission shall develop guidelines on the elements of the quality management system which may be complied with in a simplified manner considering the needs of microenterprises, without affecting the level of protection or the need for compliance with the requirements in respect of high-risk AI systems.

## f68: units

**Question:** What specific protection requirement must be met before international mutual assistance in enforcing personal data rules can be given to other nations?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - International mutual assistance in enforcing data protection legislation with third countries and international organisations, including notification, complaint referral, investigative assistance and information exchange, is subject to appropriate safeguards for the protection of personal data and other fundamental rights and freedoms. (`GDPR:art:50`)
- reference answer: It must be subject to appropriate safeguards for the protection of personal data and other fundamental rights and freedoms.
- second annotator's reason: P1 and P14 state that a transfer of personal data to a third country or international organisation may take place where the Commission has decided that the third country, a territory or one or more specified sectors within that third country, or the international organisation in question ensures an adequate level of protection. P7 further specifies the elements to be taken into account when assessing the adequacy of the level of protection, including the rule of law, respect for human rights, and the existence of independent supervisory authorities. P9 mentions that international mutual assistance in the enforcement of legislation for the protection of personal data should be subject to appropriate safeguards for the protection of personal data and other fundamental rights and freedoms.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:102` | none | yes |
| P2 | `GDPR:rct:107` | none | no |
| P3 | `GDPR:art:61:1` | none | no |
| P4 | `GDPR:rct:105` | none | no |
| P5 | `GDPR:rct:115` | none | no |
| P6 | `GDPR:rct:11` | none | no |
| P7 | `GDPR:art:45:2` | none | yes |
| P8 | `GDPR:rct:116` | none | no |
| P9 | `GDPR:art:50` | gold | yes |
| P10 | `MDR:art:110:1` | none | no |
| P11 | `GDPR:rct:10` | none | no |
| P12 | `GDPR:art:61:6` | none | no |
| P13 | `GDPR:rct:101` | none | no |
| P14 | `GDPR:art:45:1` | none | yes |

P1 `GDPR:rct:102`

> GDPR Recital 102: This Regulation is without prejudice to international agreements concluded between the Union and third countries regulating the transfer of personal data including appropriate safeguards for the data subjects. Member States may conclude international agreements which involve the transfer of personal data to third countries or international organisations, as far as such agreements do not affect this Regulation or any other provisions of Union law and include an appropriate level of protection for the fundamental rights of the data subjects.

P7 `GDPR:art:45:2`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 2: When assessing the adequacy of the level of protection, the Commission shall, in particular, take account of the following elements:
> (a) the rule of law, respect for human rights and fundamental freedoms, relevant legislation, both general and sectoral, including concerning public security, defence, national security and criminal law and the access of public authorities to personal data, as well as the implementation of such legislation, data protection rules, professional rules and security measures, including rules for the onward transfer of personal data to another third country or international organisation which are complied with in that country or international organisation, case-law, as well as effective and enforceable data subject rights and effective administrative and judicial redress for the data subjects whose personal data are being transferred;
> (b) the existence and effective functioning of one or more independent supervisory authorities in the third country or to which an international organisation is subject, with responsibility for ensuring and enforcing compliance with the data protection rules, including adequate enforcement powers, for assisting and advising the data subjects in exercising their rights and for cooperation with the supervisory authorities of the Member States; and
> (c) the international commitments the third country or international organisation concerned has entered into, or other obligations arising from legally binding conventions or instruments as well as from its participation in multilateral or regional systems, in particular in relation to the protection of personal data.

P9 `GDPR:art:50`

> GDPR Article 50 International cooperation for the protection of personal data: In relation to third countries and international organisations, the Commission and supervisory authorities shall take appropriate steps to:
> (a) develop international cooperation mechanisms to facilitate the effective enforcement of legislation for the protection of personal data;
> (b) provide international mutual assistance in the enforcement of legislation for the protection of personal data, including through notification, complaint referral, investigative assistance and information exchange, subject to appropriate safeguards for the protection of personal data and other fundamental rights and freedoms;
> (c) engage relevant stakeholders in discussion and activities aimed at furthering international cooperation in the enforcement of legislation for the protection of personal data;
> (d) promote the exchange and documentation of personal data protection legislation and practice, including on jurisdictional conflicts with third countries.

P14 `GDPR:art:45:1`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 1: A transfer of personal data to a third country or an international organisation may take place where the Commission has decided that the third country, a territory or one or more specified sectors within that third country, or the international organisation in question ensures an adequate level of protection. Such a transfer shall not require any specific authorisation.

## f73: invalid

**Question:** What kinds of technical and clinical criteria do expert panels advise manufacturers on regarding device conformity assessment?

- type: `direct_fact`
- answerable: primary True, second None (invalid)
- key facts:
  - The Commission facilitates access for Member States, notified bodies and manufacturers to advice from expert panels and expert laboratories on, among other things, the criteria for an appropriate data set for assessing conformity, in particular the clinical data required for clinical evaluation. (`MDR:art:106:11`)
  - The advice also covers physico-chemical characterisation and microbiological, biocompatibility, mechanical, electrical, electronic and non-clinical toxicological testing. (`MDR:art:106:11`)
- reference answer: The advice covers, among other things, the criteria for an appropriate data set for assessing conformity, in particular the clinical data required for clinical evaluation. It also covers physico-chemical characterisation and microbiological, biocompatibility, mechanical, electrical, electronic and non-clinical toxicological testing.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:106:10` | none | - |
| P2 | `MDR:art:55:3` | none | - |
| P3 | `MDR:anx:IX:s6:p1` | none | - |
| P4 | `MDR:anx:IX:s5:p1` | none | - |
| P5 | `MDR:anx:IX:s5:p2` | none | - |
| P6 | `MDR:anx:IX:s6:p3` | none | - |
| P7 | `MDR:art:61:2` | none | - |
| P8 | `MDR:anx:VII:s9:p2` | none | - |
| P9 | `MDR:art:106:11` | gold | - |
| P10 | `MDR:anx:IX:s6:p2` | none | - |
| P11 | `MDR:art:52:6` | none | - |
| P12 | `MDR:art:52:4` | none | - |
| P13 | `MDR:rct:56` | none | - |
| P14 | `MDR:art:106:1` | none | - |

P9 `MDR:art:106:11`

> MDR Article 106 Provision of scientific, technical and clinical opinions and advice, paragraph 11: The Commission, shall facilitate the access of Member States and notified bodies and manufacturers to advice provided by expert panels and expert laboratories concerning, inter alia, the criteria for an appropriate data set for assessment of the conformity of a device, in particular with regard to the clinical data required for clinical evaluation, with regard to physico-chemical characterisation, and with regard to microbiological, biocompatibility, mechanical, electrical, electronic and non-clinical toxicological testing.

## f76: units

**Question:** If a software-based medical device experiences one fault, what kind of actions must be taken to handle the resulting risks?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - For devices that incorporate electronic programmable systems, including software, or software that is a device in itself, appropriate means must be adopted in the event of a single fault condition to eliminate or reduce as far as possible the consequent risks or impairment of performance. (`MDR:anx:I:s15`)
- reference answer: Appropriate means must be adopted to eliminate or reduce as far as possible the risks or loss of performance that follow from the single fault.
- second annotator's reason: P1 and P7 state the answer. P1 requires appropriate means to eliminate or reduce consequent risks for non-implantable active devices, while P7 mandates the same for devices incorporating electronic programmable systems or software, ensuring repeatability, reliability, and performance in line with intended use.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:I:s16` | none | yes |
| P2 | `MDR:rct:33` | none | no |
| P3 | `MDR:rct:19` | none | no |
| P4 | `MDR:anx:I:s1:p2` | none | no |
| P5 | `MDR:art:87:11` | none | no |
| P6 | `MDR:rct:32` | none | no |
| P7 | `MDR:anx:I:s15` | gold | yes |
| P8 | `MDR:art:89:3` | none | no |
| P9 | `MDR:art:89:8` | none | no |
| P10 | `MDR:art:89:1` | none | no |
| P11 | `MDR:art:95:1` | none | no |
| P12 | `MDR:art:95:3` | none | no |
| P13 | `MDR:rct:31` | none | no |
| P14 | `MDR:anx:I:s1:p1` | none | no |

P1 `MDR:anx:I:s16`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 18. Active devices and devices connected to them: 18.1. For non-implantable active devices, in the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks.
> 18.2. Devices where the safety of the patient depends on an internal power supply shall be equipped with a means of determining the state of the power supply and an appropriate warning or indication for when the capacity of the power supply becomes critical. If necessary, such warning or indication shall be given prior to the power supply becoming critical.
> 18.3. Devices where the safety of the patient depends on an external power supply shall include an alarm system to signal any power failure.
> 18.4. Devices intended to monitor one or more clinical parameters of a patient shall be equipped with appropriate alarm systems to alert the user of situations which could lead to death or severe deterioration of the patient's state of health.
> 18.5. Devices shall be designed and manufactured in such a way as to reduce as far as possible the risks of creating electromagnetic interference which could impair the operation of the device in question or other devices or equipment in the intended environment.
> 18.6. Devices shall be designed and manufactured in such a way as to provide a level of intrinsic immunity to electromagnetic interference such that is adequate to enable them to operate as intended.
> 18.7. Devices shall be designed and manufactured in such a way as to avoid, as far as possible, the risk of accidental electric shocks to the patient, user or any other person, both during normal use of the device and in the event of a single fault condition in the device, provided the device is installed and maintained as indicated by the manufacturer.
> 18.8. Devices shall be designed and manufactured in such a way as to protect, as far as possible, against unauthorised access that could hamper the device from functioning as intended.

P7 `MDR:anx:I:s15`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 17. Electronic programmable systems — devices that incorporate electronic programmable systems and software that are devices in themselves: 17.1. Devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, shall be designed to ensure repeatability, reliability and performance in line with their intended use. In the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks or impairment of performance.
> 17.2. For devices that incorporate software or for software that are devices in themselves, the software shall be developed and manufactured in accordance with the state of the art taking into account the principles of development life cycle, risk management, including information security, verification and validation.
> 17.3. Software referred to in this Section that is intended to be used in combination with mobile computing platforms shall be designed and manufactured taking into account the specific features of the mobile platform (e.g. size and contrast ratio of the screen) and the external factors related to their use (varying environment as regards level of light or noise).
> 17.4. Manufacturers shall set out minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

## f78: answerability

**Question:** When is the EU allowed to update the details needed for unique medical device identification?

- type: `condition_or_exception`
- answerable: primary True, second False (valid)
- key facts:
  - The Commission may adopt delegated acts amending the list of information in Part B of Annex VI in the light of technical progress. (`MDR:art:27:10`)
  - It may adopt delegated acts amending Annex VI in the light of international developments and technical progress in the field of Unique Device Identification. (`MDR:art:27:10`)
- reference answer: The Commission may amend the UDI information by delegated acts: the list in Part B of Annex VI in the light of technical progress, and Annex VI as a whole in the light of international developments and technical progress in Unique Device Identification.
- second annotator's reason: None of the passages provide information on when the EU is allowed to update the details needed for unique medical device identification. The passages focus on the UDI system's requirements, information storage, and database setup, but do not address the EU's authority to update these details.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:27:1` | none | no |
| P2 | `MDR:art:27:6` | none | no |
| P3 | `MDR:art:27:9` | none | no |
| P4 | `MDR:rct:41` | none | no |
| P5 | `MDR:art:27:3` | none | no |
| P6 | `MDR:art:33:1` | none | no |
| P7 | `MDR:art:27:7` | none | no |
| P8 | `MDR:rct:44` | none | no |
| P9 | `MDR:art:27:10` | gold | no |
| P10 | `MDR:art:27:12` | none | no |
| P11 | `MDR:art:46:9` | none | no |
| P12 | `MDR:anx:VI:s3` | none | no |
| P13 | `MDR:art:70:2` | none | no |
| P14 | `MDR:art:117` | none | no |

P9 `MDR:art:27:10`

> MDR Article 27 Unique Device Identification system, paragraph 10: The Commission is empowered to adopt delegated acts in accordance with Article 115:
> (a) amending the list of information set out in Part B of Annex VI in the light of technical progress; and
> (b) amending Annex VI in the light of international developments and technical progress in the field of Unique Device Identification.

## f80: units

**Question:** Who must give permission for minors or incapacitated people to join a clinical trial under the MDR?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - For minors and incapacitated subjects, informed consent means an authorisation or agreement from their legally designated representative to include them in the clinical investigation. (`MDR:art:2:p7`)
- reference answer: Their legally designated representative. For minors and incapacitated subjects, informed consent under the MDR is the authorisation or agreement of the legally designated representative to include them in the clinical investigation.
- second annotator's reason: P1, P2, P4, P7, P10, and P13 state that the legally designated representative of minors or incapacitated people must give permission for their participation in clinical trials. P7 and P10 also mention additional conditions for minors and incapacitated subjects, respectively.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:63:1` | none | yes |
| P2 | `MDR:art:63:7` | none | yes |
| P3 | `MDR:art:72:1` | none | no |
| P4 | `MDR:art:68:2` | none | yes |
| P5 | `MDR:art:63:3` | none | no |
| P6 | `MDR:art:63:2` | none | no |
| P7 | `MDR:art:65` | none | yes |
| P8 | `MDR:anx:XV:s4:p1` | none | no |
| P9 | `MDR:art:64:2` | none | no |
| P10 | `MDR:art:64:1` | none | yes |
| P11 | `MDR:rct:65` | none | no |
| P12 | `MDR:art:68:3` | none | no |
| P13 | `MDR:art:2:p7` | gold | yes |
| P14 | `MDR:art:62:4:p1` | none | no |

P1 `MDR:art:63:1`

> MDR Article 63 Informed consent, paragraph 1: Informed consent shall be written, dated and signed by the person performing the interview referred to in point (c) of paragraph 2, and by the subject or, where the subject is not able to give informed consent, his or her legally designated representative after having been duly informed in accordance with paragraph 2. Where the subject is unable to write, consent may be given and recorded through appropriate alternative means in the presence of at least one impartial witness. In that case, the witness shall sign and date the informed consent document. The subject or, where the subject is not able to give informed consent, his or her legally designated representative shall be provided with a copy of the document or the record, as appropriate, by which informed consent has been given. The informed consent shall be documented. Adequate time shall be given for the subject or his or her legally designated representative to consider his or her decision to participate in the clinical investigation.

P2 `MDR:art:63:7`

> MDR Article 63 Informed consent, paragraph 7: This Regulation is without prejudice to national law requiring that, in addition to the informed consent given by the legally designated representative, a minor who is capable of forming an opinion and assessing the information given to him or her, shall also assent in order to participate in a clinical investigation.

P4 `MDR:art:68:2`

> MDR Article 68 Clinical investigations in emergency situations, paragraph 2: Following an intervention pursuant to paragraph 1 of this Article, informed consent in accordance with Article 63 shall be sought to continue the participation of the subject in the clinical investigation, and information on the clinical investigation shall be given, in accordance with the following requirements:
> (a) regarding incapacitated subjects and minors, the informed consent shall be sought by the investigator from his or her legally designated representative without undue delay and the information referred to in Article 63(2) shall be given as soon as possible to the subject and to his or her legally designated representative;
> (b) regarding other subjects, the informed consent shall be sought by the investigator without undue delay from the subject or his or her legally designated representative, whichever can be done sooner, and the information referred to in Article 63(2) shall be given as soon as possible to the subject or his or her legally designated representative, as applicable.
> For the purposes of point (b) where informed consent has been obtained from the legally designated representative, informed consent to continue the participation in the clinical investigation shall be obtained from the subject as soon as he or she is capable of giving informed consent.

P7 `MDR:art:65`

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

P10 `MDR:art:64:1`

> MDR Article 64 Clinical investigations on incapacitated subjects, paragraph 1: In the case of incapacitated subjects who have not given, or have not refused to give, informed consent before the onset of their incapacity, a clinical investigation may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
> (a) the informed consent of their legally designated representative has been obtained;
> (b) the incapacitated subjects have received the information referred to in Article 63(2) in a way that is adequate in view of their capacity to understand it;
> (c) the explicit wish of an incapacitated subject who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
> (d) no incentives or financial inducements are given to subjects or their legally designated representatives, except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
> (e) the clinical investigation is essential with respect to incapacitated subjects and data of comparable validity cannot be obtained in clinical investigations on persons able to give informed consent, or by other research methods;
> (f) the clinical investigation relates directly to a medical condition from which the subject suffers;
> (g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the incapacitated subject outweighing the risks and burdens involved.

P13 `MDR:art:2:p7`

> MDR Article 2 Definitions: (55) ‘informed consent’ means a subject's free and voluntary expression of his or her willingness to participate in a particular clinical investigation, after having been informed of all aspects of the clinical investigation that are relevant to the subject's decision to participate or, in the case of minors and of incapacitated subjects, an authorisation or agreement from their legally designated representative to include them in the clinical investigation;
> (56) ‘ethics committee’ means an independent body established in a Member State in accordance with the law of that Member State and empowered to give opinions for the purposes of this Regulation, taking into account the views of laypersons, in particular patients or patients' organisations;
> (57) ‘adverse event’ means any untoward medical occurrence, unintended disease or injury or any untoward clinical signs, including an abnormal laboratory finding, in subjects, users or other persons, in the context of a clinical investigation, whether or not related to the investigational device;
> (58) ‘serious adverse event’ means any adverse event that led to any of the following:
> (a) death,
> (b) serious deterioration in the health of the subject, that resulted in any of the following:
> (i) life-threatening illness or injury,
> (ii) permanent impairment of a body structure or a body function,
> (iii) hospitalisation or prolongation of patient hospitalisation,
> (iv) medical or surgical intervention to prevent life-threatening illness or injury or permanent impairment to a body structure or a body function,
> (v) chronic disease,
> (c) foetal distress, foetal death or a congenital physical or mental impairment or birth defect;
> (59) ‘device deficiency’ means any inadequacy in the identity, quality, durability, reliability, safety or performance of an investigational device, including malfunction, use errors or inadequacy in information supplied by the manufacturer;
> (60) ‘post-market surveillance’ means all activities carried out by manufacturers in cooperation with other economic operators to institute and keep up to date a systematic procedure to proactively collect and review experience gained from devices they place on the market, make available on the market or put into service for the purpose of identifying any need to immediately apply any necessary corrective or preventive actions;

## f82: units

**Question:** Who has the sole responsibility for monitoring and enforcing the rules on general-purpose AI model providers?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - The Commission has exclusive powers to supervise and enforce the obligations of providers of general-purpose AI models (Chapter V), taking into account the procedural guarantees of Article 94, and entrusts the implementation of these tasks to the AI Office. (`AIA:art:88:1`)
- reference answer: The Commission. It has exclusive powers to supervise and enforce the rules for providers of general-purpose AI models and entrusts these tasks to the AI Office.
- second annotator's reason: P1 states that the Commission has exclusive powers to supervise and enforce Chapter V of the AIA, which pertains to the obligations of providers of general-purpose AI models. P11 further clarifies that the powers of supervision and enforcement should be a competence of the Commission, with the AI Office carrying out necessary actions to monitor the effective implementation of the Regulation as regards general-purpose AI models.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:88:1` | gold | yes |
| P2 | `AIA:rct:161` | none | no |
| P3 | `AIA:art:53:2` | none | no |
| P4 | `AIA:art:53:3` | none | no |
| P5 | `AIA:art:54:1` | none | no |
| P6 | `AIA:rct:164` | none | no |
| P7 | `AIA:rct:97` | none | no |
| P8 | `AIA:art:54:6` | none | no |
| P9 | `AIA:art:53:4` | none | no |
| P10 | `AIA:rct:114` | none | no |
| P11 | `AIA:rct:162` | none | yes |
| P12 | `AIA:art:75:1` | none | no |
| P13 | `AIA:art:89:1` | none | no |
| P14 | `AIA:rct:101` | none | no |

P1 `AIA:art:88:1`

> AIA Article 88 Enforcement of the obligations of providers of general-purpose AI models, paragraph 1: The Commission shall have exclusive powers to supervise and enforce Chapter V, taking into account the procedural guarantees under Article 94. The Commission shall entrust the implementation of these tasks to the AI Office, without prejudice to the powers of organisation of the Commission and the division of competences between Member States and the Union based on the Treaties.

P11 `AIA:rct:162`

> AIA Recital 162: To make best use of the centralised Union expertise and synergies at Union level, the powers of supervision and enforcement of the obligations on providers of general-purpose AI models should be a competence of the Commission. The AI Office should be able to carry out all necessary actions to monitor the effective implementation of this Regulation as regards general-purpose AI models. It should be able to investigate possible infringements of the rules on providers of general-purpose AI models both on its own initiative, following the results of its monitoring activities, or upon request from market surveillance authorities in line with the conditions set out in this Regulation. To support effective monitoring of the AI Office, it should provide for the possibility that downstream providers lodge complaints about possible infringements of the rules on providers of general-purpose AI models and systems.

## f86: units

**Question:** Which groups need to support making data privacy codes for small businesses and varied processing fields under the GDPR?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - The Member States, the supervisory authorities, the Board and the Commission must encourage the drawing up of codes of conduct, taking account of the specific features of the various processing sectors and the specific needs of micro, small and medium-sized enterprises. (`GDPR:art:40:1`)
- reference answer: The Member States, the supervisory authorities, the European Data Protection Board and the Commission must encourage codes of conduct that take account of the specific features of the processing sectors and the needs of micro, small and medium-sized enterprises.
- second annotator's reason: P2 and P13 state that the Member States, supervisory authorities, the Board, the Commission, and associations or other bodies representing categories of controllers or processors should support the creation of data privacy codes for small businesses and varied processing fields. P2 specifically mentions the need to take into account the specific features of the various processing sectors and the specific needs of micro, small, and medium-sized enterprises.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:132` | none | no |
| P2 | `GDPR:art:40:1` | gold | yes |
| P3 | `GDPR:art:40:2` | none | no |
| P4 | `GDPR:art:40:3` | none | no |
| P5 | `GDPR:art:42:1` | none | no |
| P6 | `GDPR:rct:99` | none | no |
| P7 | `GDPR:art:30:2` | none | no |
| P8 | `GDPR:rct:77` | none | no |
| P9 | `GDPR:art:35:8` | none | no |
| P10 | `GDPR:rct:81` | none | no |
| P11 | `GDPR:art:30:5` | none | no |
| P12 | `GDPR:art:88:2` | none | no |
| P13 | `GDPR:rct:98` | none | yes |
| P14 | `GDPR:rct:13` | none | no |

P2 `GDPR:art:40:1`

> GDPR Article 40 Codes of conduct, paragraph 1: The Member States, the supervisory authorities, the Board and the Commission shall encourage the drawing up of codes of conduct intended to contribute to the proper application of this Regulation, taking account of the specific features of the various processing sectors and the specific needs of micro, small and medium-sized enterprises.

P13 `GDPR:rct:98`

> GDPR Recital 98: Associations or other bodies representing categories of controllers or processors should be encouraged to draw up codes of conduct, within the limits of this Regulation, so as to facilitate the effective application of this Regulation, taking account of the specific characteristics of the processing carried out in certain sectors and the specific needs of micro, small and medium enterprises. In particular, such codes of conduct could calibrate the obligations of controllers and processors, taking into account the risk likely to result from the processing for the rights and freedoms of natural persons.

## f93: units

**Question:** Under the AI Act, who carries out post-market monitoring, that is, collecting and reviewing experience from the use of AI systems to find any need for corrective action?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - The post-market monitoring system is defined as all activities carried out by providers of AI systems to collect and review experience gained from the use of the AI systems they place on the market or put into service, in order to identify any need to immediately apply corrective or preventive actions. (`AIA:art:3:p3`)
- reference answer: The providers of the AI systems. Post-market monitoring means all activities providers carry out to collect and review experience from the use of the systems they place on the market or put into service, to identify any need for immediate corrective or preventive action.
- second annotator's reason: P13 defines post-market monitoring as activities carried out by providers, and P14 states that providers shall establish a post-market monitoring system. P4 and P10 describe the post-market monitoring system's activities, which include collecting and reviewing experience from the use of AI systems to identify any need for corrective action.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:72:4` | none | no |
| P2 | `AIA:art:75:1` | none | no |
| P3 | `AIA:art:82:2` | none | no |
| P4 | `AIA:art:72:2` | none | yes |
| P5 | `AIA:art:74:6` | none | no |
| P6 | `AIA:art:74:3` | none | no |
| P7 | `AIA:art:80:2` | none | no |
| P8 | `AIA:art:20:2` | none | no |
| P9 | `MDR:art:83:4` | none | no |
| P10 | `AIA:rct:155` | none | yes |
| P11 | `AIA:art:79:5` | none | no |
| P12 | `AIA:art:72:3` | none | no |
| P13 | `AIA:art:3:p3` | gold | yes |
| P14 | `AIA:art:72:1` | none | yes |

P4 `AIA:art:72:2`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 2: The post-market monitoring system shall actively and systematically collect, document and analyse relevant data which may be provided by deployers or which may be collected through other sources on the performance of high-risk AI systems throughout their lifetime, and which allow the provider to evaluate the continuous compliance of AI systems with the requirements set out in Chapter III, Section 2. Where relevant, post-market monitoring shall include an analysis of the interaction with other AI systems. This obligation shall not cover sensitive operational data of deployers which are law-enforcement authorities.

P10 `AIA:rct:155`

> AIA Recital 155: In order to ensure that providers of high-risk AI systems can take into account the experience on the use of high-risk AI systems for improving their systems and the design and development process or can take any possible corrective action in a timely manner, all providers should have a post-market monitoring system in place. Where relevant, post-market monitoring should include an analysis of the interaction with other AI systems including other devices and software. Post-market monitoring should not cover sensitive operational data of deployers which are law enforcement authorities. This system is also key to ensure that the possible risks emerging from AI systems which continue to ‘learn’ after being placed on the market or put into service can be more efficiently and timely addressed. In this context, providers should also be required to have a system in place to report to the relevant authorities any serious incidents resulting from the use of their AI systems, meaning incident or malfunctioning leading to death or serious damage to health, serious and irreversible disruption of the management and operation of critical infrastructure, infringements of obligations under Union law intended to protect fundamental rights or serious damage to property or the environment.

P13 `AIA:art:3:p3`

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

P14 `AIA:art:72:1`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 1: Providers shall establish and document a post-market monitoring system in a manner that is proportionate to the nature of the AI technologies and the risks of the high-risk AI system.

## f94: invalid

**Question:** What disposal safety warnings are required for medical devices that might leave behind needles or contaminated items for staff to handle?

- type: `direct_fact`
- answerable: primary True, second None (invalid)
- key facts:
  - The instructions for use must contain warnings or precautions to facilitate the safe disposal of the device, its accessories and the consumables used with it. (`MDR:anx:I:s24:p3`)
  - Where appropriate, this information must cover infection or microbial hazards, such as explants, needles or surgical equipment contaminated with potentially infectious substances of human origin. (`MDR:anx:I:s24:p3`)
  - Where appropriate, it must also cover physical hazards, such as from sharps. (`MDR:anx:I:s24:p3`)
- reference answer: The instructions for use must include warnings or precautions for the safe disposal of the device, its accessories and consumables. Where appropriate, they must cover infection or microbial hazards, such as explants, needles or surgical equipment contaminated with potentially infectious human substances, and physical hazards such as sharps.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:I:s1:p2` | none | - |
| P2 | `MDR:anx:I:s19` | none | - |
| P3 | `MDR:anx:I:s16` | none | - |
| P4 | `MDR:art:17:3` | none | - |
| P5 | `MDR:anx:I:s10:p2` | none | - |
| P6 | `MDR:anx:I:s13` | none | - |
| P7 | `MDR:anx:I:s8:p1` | none | - |
| P8 | `MDR:anx:I:s8:p2` | none | - |
| P9 | `MDR:anx:I:s20` | none | - |
| P10 | `MDR:anx:I:s24:p1` | none | - |
| P11 | `MDR:anx:I:s9:p2` | none | - |
| P12 | `MDR:anx:I:s21:p1` | none | - |
| P13 | `MDR:anx:I:s24:p3` | gold | - |
| P14 | `MDR:anx:I:s24:p2` | none | - |

P13 `MDR:anx:I:s24:p3`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.4. Information in the instructions for use: — warnings, precautions and/or measures to be taken in the event of malfunction of the device or changes in its performance that may affect safety,
> — warnings, precautions and/or measures to be taken as regards the exposure to reasonably foreseeable external influences or environmental conditions, such as magnetic fields, external electrical and electromagnetic effects, electrostatic discharge, radiation associated with diagnostic or therapeutic procedures, pressure, humidity, or temperature,
> — warnings, precautions and/or measures to be taken as regards the risks of interference posed by the reasonably foreseeable presence of the device during specific diagnostic investigations, evaluations, or therapeutic treatment or other procedures such as electromagnetic interference emitted by the device affecting other equipment,
> — if the device is intended to administer medicinal products, tissues or cells of human or animal origin, or their derivatives, or biological substances, any limitations or incompatibility in the choice of substances to be delivered,
> — warnings, precautions and/or limitations related to the medicinal substance or biological material that is incorporated into the device as an integral part of the device; and
> — precautions related to materials incorporated into the device that contain or consist of CMR substances or endocrine-disrupting substances, or that could result in sensitisation or an allergic reaction by the patient or user;
> (t) in the case of devices that are composed of substances or of combinations of substances that are intended to be introduced into the human body and that are absorbed by or locally dispersed in the human body, warnings and precautions, where appropriate, related to the general profile of interaction of the device and its products of metabolism with other devices, medicinal products and other substances as well as contra-indications, undesirable side-effects and risks relating to overdose;
> (u) in the case of implantable devices, the overall qualitative and quantitative information on the materials and substances to which patients can be exposed;
> (v) warnings or precautions to be taken in order to facilitate the safe disposal of the device, its accessories and the consumables used with it, if any. This information shall cover, where appropriate:
> — infection or microbial hazards such as explants, needles or surgical equipment contaminated with potentially infectious substances of human origin, and
> — physical hazards such as from sharps.

## f95: units

**Question:** When the EU sets up common rules for AI regulatory sandboxes, what three main areas must those rules cover?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - The Commission's implementing acts on AI regulatory sandboxes must include common principles on eligibility and selection criteria for participation. (`AIA:art:58:1`)
  - They must include common principles on the procedures for application, participation, monitoring, exiting and termination, including the sandbox plan and the exit report. (`AIA:art:58:1`)
  - They must include common principles on the terms and conditions applicable to the participants. (`AIA:art:58:1`)
- reference answer: Eligibility and selection criteria for participation; the procedures for application, participation, monitoring, exiting and termination, including the sandbox plan and the exit report; and the terms and conditions applicable to participants.
- second annotator's reason: P12 states that the Commission shall adopt implementing acts specifying the detailed arrangements for the establishment, development, implementation, operation and supervision of the AI regulatory sandboxes, including common principles on eligibility and selection criteria, procedures for application, participation, monitoring, exiting from and termination, and the terms and conditions applicable to the participants. P3 provides further details on the areas that the implementing acts shall ensure, including transparency and fairness of eligibility and selection criteria, broad and equal access, flexibility for national competent authorities, free access for SMEs, facilitation of compliance with conformity assessment obligations, involvement of other relevant actors, simple and streamlined procedures, and appropriate participation periods. P14 adds that the sandboxes shall facilitate the development of tools and infrastructure for testing, benchmarking, assessing and explaining dimensions of AI systems relevant for regulatory learning.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:57:3` | none | no |
| P2 | `AIA:art:57:1` | none | no |
| P3 | `AIA:art:58:2:p1` | none | yes |
| P4 | `AIA:art:57:2` | none | no |
| P5 | `AIA:rct:139:p1` | none | no |
| P6 | `AIA:art:57:15` | none | no |
| P7 | `AIA:art:58:3` | none | no |
| P8 | `AIA:art:57:17` | none | no |
| P9 | `AIA:art:57:5` | none | no |
| P10 | `AIA:art:57:9` | none | no |
| P11 | `AIA:art:57:4` | none | no |
| P12 | `AIA:art:58:1` | gold | yes |
| P13 | `AIA:art:57:13` | none | no |
| P14 | `AIA:art:58:2:p2` | none | yes |

P3 `AIA:art:58:2:p1`

> AIA Article 58 Detailed arrangements for, and functioning of, AI regulatory sandboxes, paragraph 2: The implementing acts referred to in paragraph 1 shall ensure:
> (a) that AI regulatory sandboxes are open to any applying provider or prospective provider of an AI system who fulfils eligibility and selection criteria, which shall be transparent and fair, and that national competent authorities inform applicants of their decision within three months of the application;
> (b) that AI regulatory sandboxes allow broad and equal access and keep up with demand for participation; providers and prospective providers may also submit applications in partnerships with deployers and other relevant third parties;
> (c) that the detailed arrangements for, and conditions concerning AI regulatory sandboxes support, to the best extent possible, flexibility for national competent authorities to establish and operate their AI regulatory sandboxes;
> (d) that access to the AI regulatory sandboxes is free of charge for SMEs, including start-ups, without prejudice to exceptional costs that national competent authorities may recover in a fair and proportionate manner;
> (e) that they facilitate providers and prospective providers, by means of the learning outcomes of the AI regulatory sandboxes, in complying with conformity assessment obligations under this Regulation and the voluntary application of the codes of conduct referred to in Article 95;
> (f) that AI regulatory sandboxes facilitate the involvement of other relevant actors within the AI ecosystem, such as notified bodies and standardisation organisations, SMEs, including start-ups, enterprises, innovators, testing and experimentation facilities, research and experimentation labs and European Digital Innovation Hubs, centres of excellence, individual researchers, in order to allow and facilitate cooperation with the public and private sectors;
> (g) that procedures, processes and administrative requirements for application, selection, participation and exiting the AI regulatory sandbox are simple, easily intelligible, and clearly communicated in order to facilitate the participation of SMEs, including start-ups, with limited legal and administrative capacities and are streamlined across the Union, in order to avoid fragmentation and that participation in an AI regulatory sandbox established by a Member State, or by the European Data Protection Supervisor is mutually and uniformly recognised and carries the same legal effects across the Union;
> (h) that participation in the AI regulatory sandbox is limited to a period that is appropriate to the complexity and scale of the project and that may be extended by the national competent authority;

P12 `AIA:art:58:1`

> AIA Article 58 Detailed arrangements for, and functioning of, AI regulatory sandboxes, paragraph 1: In order to avoid fragmentation across the Union, the Commission shall adopt implementing acts specifying the detailed arrangements for the establishment, development, implementation, operation and supervision of the AI regulatory sandboxes. The implementing acts shall include common principles on the following issues:
> (a) eligibility and selection criteria for participation in the AI regulatory sandbox;
> (b) procedures for the application, participation, monitoring, exiting from and termination of the AI regulatory sandbox, including the sandbox plan and the exit report;
> (c) the terms and conditions applicable to the participants.
> Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 98(2).

P14 `AIA:art:58:2:p2`

> AIA Article 58 Detailed arrangements for, and functioning of, AI regulatory sandboxes, paragraph 2: (i) that AI regulatory sandboxes facilitate the development of tools and infrastructure for testing, benchmarking, assessing and explaining dimensions of AI systems relevant for regulatory learning, such as accuracy, robustness and cybersecurity, as well as measures to mitigate risks to fundamental rights and society at large.

## f97: units

**Question:** When regulators check medical devices, what specific information sources must they consider to guide their actions?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - In their checks on devices, the competent authorities must take account in particular of established principles regarding risk assessment and risk management. (`MDR:art:93:1`)
  - They must take account of vigilance data. (`MDR:art:93:1`)
  - They must take account of complaints. (`MDR:art:93:1`)
- reference answer: They must take account in particular of established principles on risk assessment and risk management, of vigilance data and of complaints. Their checks cover the conformity characteristics and performance of devices, with document reviews and physical or laboratory checks on adequate samples where appropriate.
- second annotator's reason: P2 states that regulators must consider established principles of risk assessment and management, vigilance data, and complaints when performing checks on medical devices. P4 adds that regulators should evaluate devices based on data from vigilance or market surveillance activities or other information if they suspect a device presents an unacceptable risk or is non-compliant. P5 mentions that notified bodies must ensure manufacturers comply with documentation and information obligations, including best practices in quality management systems, and gather sufficient information to determine ongoing compliance. P6 highlights the role of the European database on medical devices (Eudamed) in collating and processing information for market surveillance and coordination. P8 notes that international guidance, particularly from the IMDRF, should be taken into account to promote global regulatory convergence and high safety standards.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:rct:46` | none | no |
| P2 | `MDR:art:93:1` | gold | yes |
| P3 | `MDR:rct:39` | none | no |
| P4 | `MDR:art:94` | none | yes |
| P5 | `MDR:anx:VII:s29:p2` | none | yes |
| P6 | `MDR:rct:44` | none | yes |
| P7 | `MDR:rct:63` | none | no |
| P8 | `MDR:rct:5` | none | yes |
| P9 | `MDR:rct:4` | none | no |
| P10 | `MDR:rct:56` | none | no |
| P11 | `MDR:art:4:3` | none | no |
| P12 | `MDR:art:1:1` | none | no |
| P13 | `MDR:rct:6` | none | no |
| P14 | `MDR:art:1:7` | none | no |

P2 `MDR:art:93:1`

> MDR Article 93 Market surveillance activities, paragraph 1: The competent authorities shall perform appropriate checks on the conformity characteristics and performance of devices including, where appropriate, a review of documentation and physical or laboratory checks on the basis of adequate samples. The competent authorities shall, in particular, take account of established principles regarding risk assessment and risk management, vigilance data and complaints.

P4 `MDR:art:94`

> MDR Article 94 Evaluation of devices suspected of presenting an unacceptable risk or other non-compliance: Where the competent authorities of a Member State, based on data obtained by vigilance or market surveillance activities or on other information, have reason to believe that a device:
> (a) may present an unacceptable risk to the health or safety of patients, users or other persons, or to other aspects of the protection of public health; or
> (b) otherwise does not comply with the requirements laid down in this Regulation,
> they shall carry out an evaluation of the device concerned covering all requirements laid down in this Regulation relating to the risk presented by the device, or to any other non-compliance of the device.
> The relevant economic operators shall cooperate with the competent authorities.

P5 `MDR:anx:VII:s29:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.10. Surveillance activities and post-certification monitoring: — ensure that the manufacturer complies with the documentation and information obligations laid down in the relevant Annexes and that its procedures take into account best practices in the implementation of quality management systems,
> — ensure that the manufacturer does not use quality management system or device approvals in a misleading manner,
> — gather sufficient information to determine if the quality management system continues to comply with the requirements of this Regulation,
> — ask the manufacturer, if non-conformities are detected, for corrections, corrective actions and, where applicable, preventive actions, and
> — where necessary, impose specific restrictions on the relevant certificate, or suspend or withdraw it.
> The notified body shall, if listed as part of the conditions for certification:
> — conduct an in-depth review of the clinical evaluation as most recently updated by the manufacturer based on the manufacturer's post-market surveillance, on its PMCF and on clinical literature relevant to the condition being treated with the device or on clinical literature relevant to similar devices,
> — clearly document the outcome of the in-depth review and address any specific concerns to the manufacturer or impose any specific conditions on it, and
> — ensure that the clinical evaluation as most recently updated, is appropriately reflected in the instructions for use and, where applicable, the summary of safety and performance.

P6 `MDR:rct:44`

> MDR Recital 44: One key aspect in fulfilling the objectives of this Regulation is the creation of a European database on medical devices (Eudamed) that should integrate different electronic systems to collate and process information regarding devices on the market and the relevant economic operators, certain aspects of conformity assessment, notified bodies, certificates, clinical investigations, vigilance and market surveillance. The objectives of the database are to enhance overall transparency, including through better access to information for the public and healthcare professionals, to avoid multiple reporting requirements, to enhance coordination between Member States and to streamline and facilitate the flow of information between economic operators, notified bodies or sponsors and Member States as well as between Member States among themselves and with the Commission. Within the internal market, this can be ensured effectively only at Union level and the Commission should therefore further develop and manage the European databank on medical devices set up by Commission Decision 2010/227/EU .

P8 `MDR:rct:5`

> MDR Recital 5: To the extent possible, guidance developed for medical devices at international level, in particular in the context of the Global Harmonization Task Force (GHTF) and its follow-up initiative, the International Medical Devices Regulators Forum (IMDRF), should be taken into account to promote the global convergence of regulations which contributes to a high level of safety protection worldwide, and to facilitate trade, in particular in the provisions on Unique Device Identification, general safety and performance requirements, technical documentation, classification rules, conformity assessment procedures and clinical investigations.

## f100: units

**Question:** What must a high-risk AI system enable the people assigned to oversee it to do?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - They must be enabled to properly understand the system's relevant capacities and limitations and duly monitor its operation, including to detect and address anomalies, dysfunctions and unexpected performance. (`AIA:art:14:4`)
  - They must be enabled to remain aware of the possible tendency to rely or over-rely automatically on the system's output (automation bias). (`AIA:art:14:4`)
  - They must be enabled to correctly interpret the system's output. (`AIA:art:14:4`)
  - They must be enabled to decide, in any particular situation, not to use the system or to disregard, override or reverse its output. (`AIA:art:14:4`)
  - They must be enabled to intervene in the system's operation or interrupt it through a stop button or a similar procedure that brings it to a halt in a safe state. (`AIA:art:14:4`)
- reference answer: As appropriate and proportionate, the people assigned to human oversight must be able to understand the system's capacities and limitations and monitor its operation, detecting anomalies, dysfunctions and unexpected performance, and to stay aware of automation bias. They must be able to interpret its output correctly and to decide not to use it or to disregard, override or reverse the output. They must also be able to intervene or stop the system through a stop button or similar procedure that halts it in a safe state.
- second annotator's reason: P7 states the answer, listing the five things that a high-risk AI system must enable the people assigned to oversee it to do. P3 and P9 state the same list, except for the point about automation bias, which P3 does not mention. P13 states that the people assigned to oversee a high-risk AI system must have the necessary competence, training and authority, as well as the necessary support, but does not say what the system must enable them to do.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:14:3` | none | no |
| P2 | `AIA:art:26:12` | none | no |
| P3 | `AIA:rct:73` | none | yes |
| P4 | `AIA:art:25:4` | none | no |
| P5 | `AIA:art:26:7` | none | no |
| P6 | `AIA:rct:72` | none | no |
| P7 | `AIA:art:14:4` | gold | yes |
| P8 | `AIA:rct:93` | none | no |
| P9 | `AIA:art:14:1` | none | yes |
| P10 | `AIA:art:22:2` | none | no |
| P11 | `AIA:art:26:11` | none | no |
| P12 | `AIA:art:26:8` | none | no |
| P13 | `AIA:art:26:2` | none | no |
| P14 | `AIA:rct:91` | none | no |

P3 `AIA:rct:73`

> AIA Recital 73: High-risk AI systems should be designed and developed in such a way that natural persons can oversee their functioning, ensure that they are used as intended and that their impacts are addressed over the system’s lifecycle. To that end, appropriate human oversight measures should be identified by the provider of the system before its placing on the market or putting into service. In particular, where appropriate, such measures should guarantee that the system is subject to in-built operational constraints that cannot be overridden by the system itself and is responsive to the human operator, and that the natural persons to whom human oversight has been assigned have the necessary competence, training and authority to carry out that role. It is also essential, as appropriate, to ensure that high-risk AI systems include mechanisms to guide and inform a natural person to whom human oversight has been assigned to make informed decisions if, when and how to intervene in order to avoid negative consequences or risks, or stop the system if it does not perform as intended. Considering the significant consequences for persons in the case of an incorrect match by certain biometric identification systems, it is appropriate to provide for an enhanced human oversight requirement for those systems so that no action or decision may be taken by the deployer on the basis of the identification resulting from the system unless this has been separately verified and confirmed by at least two natural persons. Those persons could be from one or more entities and include the person operating or using the system. This requirement should not pose unnecessary burden or delays and it could be sufficient that the separate verifications by the different persons are automatically recorded in the logs generated by the system. Given the specificities of the areas of law enforcement, migration, border control and asylum, this requirement should not apply where Union or national law considers the application of that requirement to be disproportionate.

P7 `AIA:art:14:4`

> AIA Article 14 Human oversight, paragraph 4: For the purpose of implementing paragraphs 1, 2 and 3, the high-risk AI system shall be provided to the deployer in such a way that natural persons to whom human oversight is assigned are enabled, as appropriate and proportionate:
> (a) to properly understand the relevant capacities and limitations of the high-risk AI system and be able to duly monitor its operation, including in view of detecting and addressing anomalies, dysfunctions and unexpected performance;
> (b) to remain aware of the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias), in particular for high-risk AI systems used to provide information or recommendations for decisions to be taken by natural persons;
> (c) to correctly interpret the high-risk AI system’s output, taking into account, for example, the interpretation tools and methods available;
> (d) to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system;
> (e) to intervene in the operation of the high-risk AI system or interrupt the system through a ‘stop’ button or a similar procedure that allows the system to come to a halt in a safe state.

P9 `AIA:art:14:1`

> AIA Article 14 Human oversight, paragraph 1: High-risk AI systems shall be designed and developed in such a way, including with appropriate human-machine interface tools, that they can be effectively overseen by natural persons during the period in which they are in use.

## f101: units

**Question:** Who may issue a GDPR certification, and on the basis of which criteria?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - A GDPR certification is issued by the accredited certification bodies or by the competent supervisory authority, on the basis of criteria approved by that supervisory authority or by the Board. (`GDPR:art:42:5`)
  - Where the criteria are approved by the Board, this may result in a common certification, the European Data Protection Seal. (`GDPR:art:42:5`)
- reference answer: It is issued by an accredited certification body or by the competent supervisory authority, on the basis of criteria approved by that supervisory authority or by the European Data Protection Board. Criteria approved by the Board can lead to a common certification, the European Data Protection Seal.
- second annotator's reason: P2 states that certification is issued by certification bodies (Article 43) or the competent supervisory authority, based on criteria approved by the supervisory authority (Article 58(3)) or the Board (Article 63). P11 adds that certification bodies must have appropriate expertise and be accredited by the supervisory authority or a national body, following specific criteria. P12 specifies that accreditation is based on criteria approved by the supervisory authority or the Board.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:43:8` | none | no |
| P2 | `GDPR:art:42:5` | gold | yes |
| P3 | `GDPR:art:42:3` | none | no |
| P4 | `GDPR:art:25:3` | none | no |
| P5 | `GDPR:art:43:4` | none | no |
| P6 | `GDPR:art:43:5` | none | no |
| P7 | `GDPR:art:42:7` | none | no |
| P8 | `GDPR:art:43:6` | none | no |
| P9 | `GDPR:art:42:6` | none | no |
| P10 | `GDPR:art:42:4` | none | no |
| P11 | `GDPR:art:43:1` | none | yes |
| P12 | `GDPR:art:43:3` | none | yes |
| P13 | `GDPR:art:70:1:p2` | none | no |
| P14 | `GDPR:art:43:2` | none | no |

P2 `GDPR:art:42:5`

> GDPR Article 42 Certification, paragraph 5: A certification pursuant to this Article shall be issued by the certification bodies referred to in Article 43 or by the competent supervisory authority, on the basis of criteria approved by that competent supervisory authority pursuant to Article 58(3) or by the Board pursuant to Article 63. Where the criteria are approved by the Board, this may result in a common certification, the European Data Protection Seal.

P11 `GDPR:art:43:1`

> GDPR Article 43 Certification bodies, paragraph 1: Without prejudice to the tasks and powers of the competent supervisory authority under Articles 57 and 58, certification bodies which have an appropriate level of expertise in relation to data protection shall, after informing the supervisory authority in order to allow it to exercise its powers pursuant to point (h) of Article 58(2) where necessary, issue and renew certification. Member States shall ensure that those certification bodies are accredited by one or both of the following:
> (a) the supervisory authority which is competent pursuant to Article 55 or 56;
> (b) the national accreditation body named in accordance with Regulation (EC) No 765/2008 of the European Parliament and of the Council in accordance with EN-ISO/IEC 17065/2012 and with the additional requirements established by the supervisory authority which is competent pursuant to Article 55 or 56.

P12 `GDPR:art:43:3`

> GDPR Article 43 Certification bodies, paragraph 3: The accreditation of certification bodies as referred to in paragraphs 1 and 2 of this Article shall take place on the basis of criteria approved by the supervisory authority which is competent pursuant to Article 55 or 56 or by the Board pursuant to Article 63. In the case of accreditation pursuant to point (b) of paragraph 1 of this Article, those requirements shall complement those envisaged in Regulation (EC) No 765/2008 and the technical rules that describe the methods and procedures of the certification bodies.

## f104: units

**Question:** How must providers label the outputs from AI tools that create synthetic audio, images, video or text to show they are artificial?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - Providers of AI systems generating synthetic audio, image, video or text content must ensure that the outputs are marked in a machine-readable format and detectable as artificially generated or manipulated. (`AIA:art:50:2`)
  - Their technical solutions must be effective, interoperable, robust and reliable as far as technically feasible, taking into account the type of content, the costs of implementation and the state of the art. (`AIA:art:50:2`)
- reference answer: Providers must ensure that the outputs are marked in a machine-readable format and detectable as artificially generated or manipulated. Their technical solutions must be effective, interoperable, robust and reliable as far as technically feasible, taking into account the type of content, the costs and the state of the art.
- second annotator's reason: P10 states that providers of AI systems generating synthetic content must mark outputs in a machine-readable format as artificially generated or manipulated. P2 and P6 add that deployers must label deep fake content as artificially created or manipulated, with exceptions for artistic works and human-reviewed text. P4 requires providers to embed technical solutions for marking and detection, using methods like watermarks or metadata.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:120` | none | no |
| P2 | `AIA:rct:134` | none | yes |
| P3 | `AIA:rct:107` | none | no |
| P4 | `AIA:rct:133` | none | yes |
| P5 | `AIA:rct:99` | none | no |
| P6 | `AIA:art:50:4` | none | yes |
| P7 | `AIA:rct:89` | none | no |
| P8 | `AIA:rct:105` | none | no |
| P9 | `AIA:rct:29:p1` | none | no |
| P10 | `AIA:art:50:2` | gold | yes |
| P11 | `AIA:rct:108` | none | no |
| P12 | `AIA:art:3:p6` | none | no |
| P13 | `AIA:rct:136` | none | no |
| P14 | `AIA:rct:88` | none | no |

P2 `AIA:rct:134`

> AIA Recital 134: Further to the technical solutions employed by the providers of the AI system, deployers who use an AI system to generate or manipulate image, audio or video content that appreciably resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful (deep fakes), should also clearly and distinguishably disclose that the content has been artificially created or manipulated by labelling the AI output accordingly and disclosing its artificial origin. Compliance with this transparency obligation should not be interpreted as indicating that the use of the AI system or its output impedes the right to freedom of expression and the right to freedom of the arts and sciences guaranteed in the Charter, in particular where the content is part of an evidently creative, satirical, artistic, fictional or analogous work or programme, subject to appropriate safeguards for the rights and freedoms of third parties. In those cases, the transparency obligation for deep fakes set out in this Regulation is limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work, including its normal exploitation and use, while maintaining the utility and quality of the work. In addition, it is also appropriate to envisage a similar disclosure obligation in relation to AI-generated or manipulated text to the extent it is published with the purpose of informing the public on matters of public interest unless the AI-generated content has undergone a process of human review or editorial control and a natural or legal person holds editorial responsibility for the publication of the content.

P4 `AIA:rct:133`

> AIA Recital 133: A variety of AI systems can generate large quantities of synthetic content that becomes increasingly hard for humans to distinguish from human-generated and authentic content. The wide availability and increasing capabilities of those systems have a significant impact on the integrity and trust in the information ecosystem, raising new risks of misinformation and manipulation at scale, fraud, impersonation and consumer deception. In light of those impacts, the fast technological pace and the need for new methods and techniques to trace origin of information, it is appropriate to require providers of those systems to embed technical solutions that enable marking in a machine readable format and detection that the output has been generated or manipulated by an AI system and not a human. Such techniques and methods should be sufficiently reliable, interoperable, effective and robust as far as this is technically feasible, taking into account available techniques or a combination of such techniques, such as watermarks, metadata identifications, cryptographic methods for proving provenance and authenticity of content, logging methods, fingerprints or other techniques, as may be appropriate. When implementing this obligation, providers should also take into account the specificities and the limitations of the different types of content and the relevant technological and market developments in the field, as reflected in the generally acknowledged state of the art. Such techniques and methods can be implemented at the level of the AI system or at the level of the AI model, including general-purpose AI models generating content, thereby facilitating fulfilment of this obligation by the downstream provider of the AI system. To remain proportionate, it is appropriate to envisage that this marking obligation should not cover AI systems performing primarily an assistive function for standard editing or AI systems not substantially altering the input data provided by the deployer or the semantics thereof.

P6 `AIA:art:50:4`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 4: Deployers of an AI system that generates or manipulates image, audio or video content constituting a deep fake, shall disclose that the content has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offence. Where the content forms part of an evidently artistic, creative, satirical, fictional or analogous work or programme, the transparency obligations set out in this paragraph are limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work.
> Deployers of an AI system that generates or manipulates text which is published with the purpose of informing the public on matters of public interest shall disclose that the text has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offences or where the AI-generated content has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility for the publication of the content.

P10 `AIA:art:50:2`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 2: Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated. Providers shall ensure their technical solutions are effective, interoperable, robust and reliable as far as this is technically feasible, taking into account the specificities and limitations of various types of content, the costs of implementation and the generally acknowledged state of the art, as may be reflected in relevant technical standards. This obligation shall not apply to the extent the AI systems perform an assistive function for standard editing or do not substantially alter the input data provided by the deployer or the semantics thereof, or where authorised by law to detect, prevent, investigate or prosecute criminal offences.

## f105: units

**Question:** After finishing a fundamental rights impact assessment, when must a deployer tell the market surveillance authority about the result?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Once the fundamental rights impact assessment has been performed, the deployer must notify the market surveillance authority of its results, submitting the filled-out template as part of the notification. (`AIA:art:27:3`)
  - In the case of an emergency derogation under Article 46(1), deployers may be exempt from the obligation to notify. (`AIA:art:27:3`)
- reference answer: As soon as the assessment has been performed, the deployer must notify the market surveillance authority of the results, submitting the filled-out template. Deployers may be exempt in the case of an emergency derogation under Article 46(1).
- second annotator's reason: P2 states that the deployer must notify the market surveillance authority of the results of the fundamental rights impact assessment after it has been performed. P13 also mentions that the deployer should notify the relevant market surveillance authority after performing the impact assessment. These passages directly answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:27:5` | none | no |
| P2 | `AIA:art:27:3` | gold | yes |
| P3 | `AIA:art:27:1` | none | no |
| P4 | `GDPR:rct:94` | none | no |
| P5 | `AIA:art:76:3` | none | no |
| P6 | `AIA:art:46:3` | none | no |
| P7 | `MDR:art:93:7` | none | no |
| P8 | `AIA:art:79:2` | none | no |
| P9 | `AIA:art:77:3` | none | no |
| P10 | `AIA:art:86:1` | none | no |
| P11 | `AIA:art:85` | none | no |
| P12 | `AIA:art:27:4` | none | no |
| P13 | `AIA:rct:96:p1` | none | yes |
| P14 | `AIA:art:27:2` | none | no |

P2 `AIA:art:27:3`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 3: Once the assessment referred to in paragraph 1 of this Article has been performed, the deployer shall notify the market surveillance authority of its results, submitting the filled-out template referred to in paragraph 5 of this Article as part of the notification. In the case referred to in Article 46(1), deployers may be exempt from that obligation to notify.

P13 `AIA:rct:96:p1`

> AIA Recital 96: In order to efficiently ensure that fundamental rights are protected, deployers of high-risk AI systems that are bodies governed by public law, or private entities providing public services and deployers of certain high-risk AI systems listed in an annex to this Regulation, such as banking or insurance entities, should carry out a fundamental rights impact assessment prior to putting it into use. Services important for individuals that are of public nature may also be provided by private entities. Private entities providing such public services are linked to tasks in the public interest such as in the areas of education, healthcare, social services, housing, administration of justice. The aim of the fundamental rights impact assessment is for the deployer to identify the specific risks to the rights of individuals or groups of individuals likely to be affected, identify measures to be taken in the case of a materialisation of those risks. The impact assessment should be performed prior to deploying the high-risk AI system, and should be updated when the deployer considers that any of the relevant factors have changed. The impact assessment should identify the deployer’s relevant processes in which the high-risk AI system will be used in line with its intended purpose, and should include a description of the period of time and frequency in which the system is intended to be used as well as of specific categories of natural persons and groups who are likely to be affected in the specific context of use. The assessment should also include the identification of specific risks of harm likely to have an impact on the fundamental rights of those persons or groups. While performing this assessment, the deployer should take into account information relevant to a proper assessment of the impact, including but not limited to the information given by the provider of the high-risk AI system in the instructions for use. In light of the risks identified, deployers should determine measures to be taken in the case of a materialisation of those risks, including for example governance arrangements in that specific context of use, such as arrangements for human oversight according to the instructions of use or, complaint handling and redress procedures, as they could be instrumental in mitigating risks to fundamental rights in concrete use-cases. After performing that impact assessment, the deployer should notify the relevant market surveillance authority.

## f106: units

**Question:** Does an AI-based medical device need a separate CE marking for the AI Act, or is one CE marking enough?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the MDR, devices other than custom-made or investigational devices that are considered to conform to the MDR must bear the CE marking of conformity as presented in Annex V. (`MDR:art:20:1`)
  - Under the AI Act, where a high-risk AI system is subject to other Union law that also provides for the CE marking, the CE marking indicates that the system also fulfils the requirements of that other law. (`AIA:art:48:5`)
- reference answer: One CE marking is enough. The MDR requires devices that conform to it to bear the CE marking, and under the AI Act, where a high-risk AI system is also subject to other Union law providing for the CE marking, that marking indicates that the system fulfils the requirements of both.
- second annotator's reason: P6 and P11 state that when a product is subject to multiple EU laws requiring CE marking, one CE marking indicates conformity with all applicable laws. P13 clarifies that high-risk AI systems bear the CE marking for conformity with the AI Act. Since AI-based medical devices fall under both the MDR and the AI Act, one CE marking suffices.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:117` | none | no |
| P2 | `MDR:rct:40` | none | no |
| P3 | `AIA:art:48:3` | none | no |
| P4 | `MDR:art:74:2` | none | no |
| P5 | `MDR:art:20:1` | gold | no |
| P6 | `AIA:art:48:5` | gold | yes |
| P7 | `MDR:art:22:1` | none | no |
| P8 | `AIA:art:48:2` | none | no |
| P9 | `MDR:rct:19` | none | no |
| P10 | `AIA:art:24:1` | none | no |
| P11 | `MDR:art:20:6` | none | yes |
| P12 | `MDR:rct:6` | none | no |
| P13 | `AIA:rct:129` | none | yes |
| P14 | `AIA:art:48:4` | none | no |

P5 `MDR:art:20:1`

> MDR Article 20 CE marking of conformity, paragraph 1: Devices, other than custom-made or investigational devices, considered to be in conformity with the requirements of this Regulation shall bear the CE marking of conformity, as presented in Annex V.

P6 `AIA:art:48:5`

> AIA Article 48 CE marking, paragraph 5: Where high-risk AI systems are subject to other Union law which also provides for the affixing of the CE marking, the CE marking shall indicate that the high-risk AI system also fulfil the requirements of that other law.

P11 `MDR:art:20:6`

> MDR Article 20 CE marking of conformity, paragraph 6: Where devices are subject to other Union legislation which also provides for the affixing of the CE marking, the CE marking shall indicate that the devices also fulfil the requirements of that other legislation.

P13 `AIA:rct:129`

> AIA Recital 129: High-risk AI systems should bear the CE marking to indicate their conformity with this Regulation so that they can move freely within the internal market. For high-risk AI systems embedded in a product, a physical CE marking should be affixed, and may be complemented by a digital CE marking. For high-risk AI systems only provided digitally, a digital CE marking should be used. Member States should not create unjustified obstacles to the placing on the market or the putting into service of high-risk AI systems that comply with the requirements laid down in this Regulation and bear the CE marking.

## f109: units

**Question:** We plan to change the AI model in our certified class III medical device. When does the AI Act require a new conformity assessment, and what does the MDR require before we make the change?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, a high-risk AI system that has undergone a conformity assessment must undergo a new one in the event of a substantial modification. (`AIA:art:43:4`)
  - For systems that continue to learn, changes pre-determined by the provider at the initial conformity assessment and described in the technical documentation are not a substantial modification. (`AIA:art:43:4`)
  - Under the MDR, changes to an approved class III device that could affect its safety and performance or the conditions for its use require approval from the notified body that issued the technical documentation assessment certificate, which the manufacturer must inform of the planned change. (`MDR:anx:IX:s5:p3`)
  - The notified body assesses the planned change and decides whether it requires a new conformity assessment or can be addressed by a supplement to the certificate. (`MDR:anx:IX:s5:p3`)
- reference answer: Under the AI Act, a new conformity assessment is needed if the change is a substantial modification; for a system that continues to learn, changes pre-determined by the provider at the initial assessment and described in the technical documentation do not count as substantial. Under the MDR, you must inform the notified body that issued your certificate of a planned change that could affect safety, performance or conditions of use, and it must approve the change. The notified body decides whether a new conformity assessment is needed or a supplement to the certificate is enough.
- second annotator's reason: P7 and P11 state that the AI Act requires a new conformity assessment when a substantial modification occurs, which includes changes affecting compliance or the intended purpose. P12 and P14 state that the MDR requires approval from the notified body for changes to the approved device, and a new conformity assessment if the changes affect safety, performance, or intended purpose.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:52:3` | none | no |
| P2 | `MDR:anx:XI:s6` | none | no |
| P3 | `MDR:rct:60` | none | no |
| P4 | `MDR:anx:XI:s10` | none | no |
| P5 | `MDR:anx:IX:s6:p1` | none | no |
| P6 | `AIA:art:43:3` | none | no |
| P7 | `AIA:rct:128` | none | yes |
| P8 | `MDR:art:52:8` | none | no |
| P9 | `MDR:anx:IX:s5:p1` | none | no |
| P10 | `MDR:anx:X:s3:p1` | none | no |
| P11 | `AIA:art:43:4` | gold | yes |
| P12 | `MDR:anx:X:s5` | none | yes |
| P13 | `MDR:art:52:6` | none | no |
| P14 | `MDR:anx:IX:s5:p3` | gold | yes |

P7 `AIA:rct:128`

> AIA Recital 128: In line with the commonly established notion of substantial modification for products regulated by Union harmonisation legislation, it is appropriate that whenever a change occurs which may affect the compliance of a high-risk AI system with this Regulation (e.g. change of operating system or software architecture), or when the intended purpose of the system changes, that AI system should be considered to be a new AI system which should undergo a new conformity assessment. However, changes occurring to the algorithm and the performance of AI systems which continue to ‘learn’ after being placed on the market or put into service, namely automatically adapting how functions are carried out, should not constitute a substantial modification, provided that those changes have been pre-determined by the provider and assessed at the moment of the conformity assessment.

P11 `AIA:art:43:4`

> AIA Article 43 Conformity assessment, paragraph 4: High-risk AI systems that have already been subject to a conformity assessment procedure shall undergo a new conformity assessment procedure in the event of a substantial modification, regardless of whether the modified system is intended to be further distributed or continues to be used by the current deployer.
> For high-risk AI systems that continue to learn after being placed on the market or put into service, changes to the high-risk AI system and its performance that have been pre-determined by the provider at the moment of the initial conformity assessment and are part of the information contained in the technical documentation referred to in point 2(f) of Annex IV, shall not constitute a substantial modification.

P12 `MDR:anx:X:s5`

> MDR Annex X CONFORMITY ASSESSMENT BASED ON TYPE-EXAMINATION, 5. Changes to the type: 5.1. The applicant shall inform the notified body which issued the EU type-examination certificate of any planned change to the approved type or of its intended purpose and conditions of use.
> 5.2. Changes to the approved device including limitations of its intended purpose and conditions of use shall require approval from the notified body which issued the EU type-examination certificate where such changes may affect conformity with the general safety and performance requirements or with the conditions prescribed for use of the product. The notified body shall examine the planned changes, notify the manufacturer of its decision and provide him with a supplement to the EU type-examination report. The approval of any change to the approved type shall take the form of a supplement to the EU type-examination certificate.
> 5.3. Changes to the intended purpose and conditions of use of the approved device, with the exception of limitations of the intended purpose and conditions of use, shall necessitate a new application for a conformity assessment.

P14 `MDR:anx:IX:s5:p3`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, CHAPTER II ASSESSMENT OF THE TECHNICAL DOCUMENTATION 4. Assessment of the technical documentation applicable to class III devices and to the class IIb devices referred to in the second subparagraph of Article 52(4): 4.10. Changes to the approved device shall require approval from the notified body which issued the EU technical documentation assessment certificate where such changes could affect the safety and performance of the device or the conditions prescribed for use of the device. Where the manufacturer plans to introduce any of the above-mentioned changes it shall inform the notified body which issued the EU technical documentation assessment certificate thereof. The notified body shall assess the planned changes and decide whether the planned changes require a new conformity assessment in accordance with Article 52 or whether they could be addressed by means of a supplement to the EU technical documentation assessment certificate. In the latter case, the notified body shall assess the changes, notify the manufacturer of its decision and, where the changes are approved, provide it with a supplement to the EU technical documentation assessment certificate.

## f110: units

**Question:** If no harmonised standard exists, can the Commission set common specifications under the AI Act and under the MDR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, the Commission may adopt implementing acts with common specifications for the high-risk requirements or the general-purpose AI model obligations only if it has requested a harmonised standard and the request was not accepted, the standard was not delivered in time, insufficiently addresses fundamental rights concerns or does not comply with the request. (`AIA:art:41:1`)
  - In addition, no reference to a harmonised standard covering those requirements may have been published in the Official Journal or be expected within a reasonable period. (`AIA:art:41:1`)
  - Under the MDR, where no harmonised standards exist, where they are not sufficient, or where public health concerns need to be addressed, the Commission may, after consulting the MDCG, adopt common specifications by implementing acts for the general safety and performance requirements, technical documentation, clinical evaluation and post-market clinical follow-up, or clinical investigation requirements. (`MDR:art:9:1`)
- reference answer: Yes under both, on different conditions. Under the AI Act the Commission may adopt common specifications only after requesting a harmonised standard that was not accepted, not delivered in time, does not sufficiently address fundamental rights or does not comply with the request, and only if no reference to such a standard is published or expected soon. Under the MDR it may adopt them, after consulting the MDCG, where harmonised standards do not exist or are insufficient or to address public health concerns.
- second annotator's reason: P2 and P4 state that the Commission can set common specifications under the AI Act when no harmonised standard exists. P3 and P10 state that the Commission can set common specifications under the MDR when no harmonised standard exists. Together, these passages answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:64` | none | no |
| P2 | `AIA:rct:121` | none | yes |
| P3 | `MDR:rct:23` | none | yes |
| P4 | `AIA:art:41:1` | gold | yes |
| P5 | `AIA:art:96:1` | none | no |
| P6 | `AIA:art:40:2` | none | no |
| P7 | `AIA:art:40:1` | none | no |
| P8 | `AIA:art:41:4` | none | no |
| P9 | `MDR:rct:24` | none | no |
| P10 | `MDR:art:9:1` | gold | yes |
| P11 | `AIA:rct:122` | none | no |
| P12 | `AIA:art:41:6` | none | no |
| P13 | `AIA:rct:117` | none | no |
| P14 | `AIA:art:41:5` | none | no |

P2 `AIA:rct:121`

> AIA Recital 121: Standardisation should play a key role to provide technical solutions to providers to ensure compliance with this Regulation, in line with the state of the art, to promote innovation as well as competitiveness and growth in the single market. Compliance with harmonised standards as defined in Article 2, point (1)(c), of Regulation (EU) No 1025/2012 of the European Parliament and of the Council , which are normally expected to reflect the state of the art, should be a means for providers to demonstrate conformity with the requirements of this Regulation. A balanced representation of interests involving all relevant stakeholders in the development of standards, in particular SMEs, consumer organisations and environmental and social stakeholders in accordance with Articles 5 and 6 of Regulation (EU) No 1025/2012 should therefore be encouraged. In order to facilitate compliance, the standardisation requests should be issued by the Commission without undue delay. When preparing the standardisation request, the Commission should consult the advisory forum and the Board in order to collect relevant expertise. However, in the absence of relevant references to harmonised standards, the Commission should be able to establish, via implementing acts, and after consultation of the advisory forum, common specifications for certain requirements under this Regulation. The common specification should be an exceptional fall back solution to facilitate the provider’s obligation to comply with the requirements of this Regulation, when the standardisation request has not been accepted by any of the European standardisation organisations, or when the relevant harmonised standards insufficiently address fundamental rights concerns, or when the harmonised standards do not comply with the request, or when there are delays in the adoption of an appropriate harmonised standard. Where such a delay in the adoption of a harmonised standard is due to the technical complexity of that standard, this should be considered by the Commission before contemplating the establishment of common specifications. When developing common specifications, the Commission is encouraged to cooperate with international partners and international standardisation bodies.

P3 `MDR:rct:23`

> MDR Recital 23: Directive 98/79/EC of the European Parliament and of the Council allows the Commission to adopt common technical specifications for specific categories of in vitro diagnostic medical devices. In areas where no harmonised standards exist or where they are insufficient, the Commission should be empowered to lay down common specifications which provide a means of complying with the general safety and performance requirements, and the requirements for clinical investigations and clinical evaluation and/or post-market clinical follow-up, laid down in this Regulation.

P4 `AIA:art:41:1`

> AIA Article 41 Common specifications, paragraph 1: The Commission may adopt, implementing acts establishing common specifications for the requirements set out in Section 2 of this Chapter or, as applicable, for the obligations set out in Sections 2 and 3 of Chapter V where the following conditions have been fulfilled:
> (a) the Commission has requested, pursuant to Article 10(1) of Regulation (EU) No 1025/2012, one or more European standardisation organisations to draft a harmonised standard for the requirements set out in Section 2 of this Chapter, or, as applicable, for the obligations set out in Sections 2 and 3 of Chapter V, and:
> (i) the request has not been accepted by any of the European standardisation organisations; or
> (ii) the harmonised standards addressing that request are not delivered within the deadline set in accordance with Article 10(1) of Regulation (EU) No 1025/2012; or
> (iii) the relevant harmonised standards insufficiently address fundamental rights concerns; or
> (iv) the harmonised standards do not comply with the request; and
> (b) no reference to harmonised standards covering the requirements referred to in Section 2 of this Chapter or, as applicable, the obligations referred to in Sections 2 and 3 of Chapter V has been published in the Official Journal of the European Union in accordance with Regulation (EU) No 1025/2012, and no such reference is expected to be published within a reasonable period.
> When drafting the common specifications, the Commission shall consult the advisory forum referred to in Article 67.
> The implementing acts referred to in the first subparagraph of this paragraph shall be adopted in accordance with the examination procedure referred to in Article 98(2).

P10 `MDR:art:9:1`

> MDR Article 9 Common specifications, paragraph 1: Without prejudice to Article 1(2) and 17(5) and the deadline laid down in those provisions, where no harmonised standards exist or where relevant harmonised standards are not sufficient, or where there is a need to address public health concerns, the Commission, after having consulted the MDCG, may, by means of implementing acts, adopt common specifications (CS) in respect of the general safety and performance requirements set out in Annex I, the technical documentation set out in Annexes II and III, the clinical evaluation and post-market clinical follow-up set out in Annex XIV or the requirements regarding clinical investigation set out in Annex XV. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

## f111: invalid

**Question:** Who supervises high-risk biometric AI systems used by the police under the AI Act, and what is that authority's role under the GDPR?

- type: `cross_regulation`
- answerable: primary True, second None (invalid)
- key facts:
  - Under the AI Act, for high-risk biometric AI systems used for law enforcement, border management, justice and democracy, and for the systems in points 6 to 8 of Annex III, Member States must designate as market surveillance authorities either the competent data protection supervisory authorities under the GDPR or Directive (EU) 2016/680, or another authority designated under the same conditions. (`AIA:art:74:8`)
  - Under the GDPR, a supervisory authority is an independent public authority provided by each Member State to monitor the application of the GDPR, to protect people's fundamental rights in relation to processing and to facilitate the free flow of personal data in the Union. (`GDPR:art:51:1`)
- reference answer: Under the AI Act, Member States must make the data protection supervisory authorities (under the GDPR or Directive (EU) 2016/680), or another authority designated on the same conditions, the market surveillance authorities for high-risk biometric AI systems used for law enforcement and the other listed areas. Under the GDPR, a supervisory authority is the independent public authority that monitors the application of the GDPR to protect fundamental rights in processing and the free flow of personal data.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:51:1` | gold | - |
| P2 | `AIA:rct:159` | none | - |
| P3 | `AIA:art:74:8` | gold | - |
| P4 | `AIA:rct:39` | none | - |
| P5 | `AIA:rct:93` | none | - |
| P6 | `AIA:anx:III:p1` | none | - |
| P7 | `AIA:rct:54` | none | - |
| P8 | `AIA:rct:157` | none | - |
| P9 | `AIA:rct:131:p1` | none | - |
| P10 | `AIA:rct:73` | none | - |
| P11 | `AIA:rct:59:p1` | none | - |
| P12 | `AIA:rct:161` | none | - |
| P13 | `AIA:rct:38` | none | - |
| P14 | `AIA:art:26:10:p1` | none | - |

P1 `GDPR:art:51:1`

> GDPR Article 51 Supervisory authority, paragraph 1: Each Member State shall provide for one or more independent public authorities to be responsible for monitoring the application of this Regulation, in order to protect the fundamental rights and freedoms of natural persons in relation to processing and to facilitate the free flow of personal data within the Union (‘supervisory authority’).

P3 `AIA:art:74:8`

> AIA Article 74 Market surveillance and control of AI systems in the Union market, paragraph 8: For high-risk AI systems listed in point 1 of Annex III to this Regulation, in so far as the systems are used for law enforcement purposes, border management and justice and democracy, and for high-risk AI systems listed in points 6, 7 and 8 of Annex III to this Regulation, Member States shall designate as market surveillance authorities for the purposes of this Regulation either the competent data protection supervisory authorities under Regulation (EU) 2016/679 or Directive (EU) 2016/680, or any other authority designated pursuant to the same conditions laid down in Articles 41 to 44 of Directive (EU) 2016/680. Market surveillance activities shall in no way affect the independence of judicial authorities, or otherwise interfere with their activities when acting in their judicial capacity.

## f113: answerability

**Question:** Can consumer organisations bring representative actions for AI Act infringements, and can a not-for-profit body act for me under the GDPR?

- type: `cross_regulation`
- answerable: primary True, second False (inconsistent)
- key facts:
  - The AI Act adds itself to Annex I of Directive (EU) 2020/1828 on representative actions for the protection of the collective interests of consumers. (`AIA:art:110`)
  - Under the GDPR, a data subject may mandate a properly constituted not-for-profit body with public-interest objectives active in data protection to lodge a complaint, to exercise the rights to remedies on their behalf, and to claim compensation on their behalf where Member State law provides for it. (`GDPR:art:80:1`)
- reference answer: Yes. The AI Act adds itself to the list of Union law covered by Directive (EU) 2020/1828 on representative actions for consumers' collective interests. Under the GDPR, you can mandate a properly constituted not-for-profit data protection body to lodge a complaint and exercise your rights to remedies on your behalf, and to claim compensation for you where national law allows.
- second annotator's reason: P6 and P12 state that a not-for-profit body can act for a data subject under the GDPR. No passage states whether consumer organisations can bring representative actions for AI Act infringements.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:110` | gold | no |
| P2 | `AIA:art:74:3` | none | no |
| P3 | `GDPR:art:27:5` | none | no |
| P4 | `AIA:rct:156` | none | no |
| P5 | `GDPR:art:80:2` | none | no |
| P6 | `GDPR:art:80:1` | gold | yes |
| P7 | `GDPR:rct:131` | none | no |
| P8 | `AIA:rct:162` | none | no |
| P9 | `GDPR:rct:80` | none | no |
| P10 | `AIA:rct:165` | none | no |
| P11 | `AIA:art:74:4` | none | no |
| P12 | `GDPR:rct:142` | acceptable instead of GDPR:art:80:1 | yes |
| P13 | `GDPR:art:27:4` | none | no |
| P14 | `AIA:art:74:2` | none | no |

P1 `AIA:art:110`

> AIA Article 110 Amendment to Directive (EU) 2020/1828: In Annex I to Directive (EU) 2020/1828 of the European Parliament and of the Council , the following point is added:
> ‘(68) Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence and amending Regulations (EC) No 300/2008, (EU) No 167/2013, (EU) No 168/2013, (EU) 2018/858, (EU) 2018/1139 and (EU) 2019/2144 and Directives 2014/90/EU, (EU) 2016/797 and (EU) 2020/1828 (Artificial Intelligence Act) (OJ L, 2024/1689, 12.7.2024, ELI: http://data.europa.eu/eli/reg/2024/1689/oj).’.

P6 `GDPR:art:80:1`

> GDPR Article 80 Representation of data subjects, paragraph 1: The data subject shall have the right to mandate a not-for-profit body, organisation or association which has been properly constituted in accordance with the law of a Member State, has statutory objectives which are in the public interest, and is active in the field of the protection of data subjects' rights and freedoms with regard to the protection of their personal data to lodge the complaint on his or her behalf, to exercise the rights referred to in Articles 77, 78 and 79 on his or her behalf, and to exercise the right to receive compensation referred to in Article 82 on his or her behalf where provided for by Member State law.

P12 `GDPR:rct:142`

> GDPR Recital 142: Where a data subject considers that his or her rights under this Regulation are infringed, he or she should have the right to mandate a not-for-profit body, organisation or association which is constituted in accordance with the law of a Member State, has statutory objectives which are in the public interest and is active in the field of the protection of personal data to lodge a complaint on his or her behalf with a supervisory authority, exercise the right to a judicial remedy on behalf of data subjects or, if provided for in Member State law, exercise the right to receive compensation on behalf of data subjects. A Member State may provide for such a body, organisation or association to have the right to lodge a complaint in that Member State, independently of a data subject's mandate, and the right to an effective judicial remedy where it has reasons to consider that the rights of a data subject have been infringed as a result of the processing of personal data which infringes this Regulation. That body, organisation or association may not be allowed to claim compensation on a data subject's behalf independently of the data subject's mandate.

## f114: units

**Question:** Our AI system processes personal data. Does complying with the AI Act free us from the GDPR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, Union law on the protection of personal data applies to personal data processed in connection with the AI Act, and the AI Act does not affect the GDPR, without prejudice to its Articles 10(5) and 59. (`AIA:art:2:7`)
  - The GDPR applies to the processing of personal data wholly or partly by automated means and to manual processing of data in a filing system. (`GDPR:art:2:1`)
- reference answer: No. The AI Act states that Union data protection law applies to personal data processed in connection with it and that it does not affect the GDPR (apart from its specific rules in Articles 10(5) and 59). The GDPR applies to any processing of personal data by automated means, so an AI system that processes personal data remains subject to it.
- second annotator's reason: P4 and P7 state that the AI Act does not affect the GDPR. P1, P3, P10, P11, P12 and P14 state that processing personal data with AI systems must comply with the GDPR. No passage suggests that the AI Act frees systems from the GDPR.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:69` | none | yes |
| P2 | `AIA:art:59:1:p1` | none | no |
| P3 | `AIA:rct:63` | none | yes |
| P4 | `AIA:rct:10` | none | yes |
| P5 | `AIA:art:59:1:p2` | none | no |
| P6 | `GDPR:rct:71:p1` | none | no |
| P7 | `AIA:art:2:7` | gold | yes |
| P8 | `GDPR:art:11:1` | none | no |
| P9 | `AIA:rct:122` | none | no |
| P10 | `AIA:rct:94` | none | yes |
| P11 | `AIA:art:59:3` | none | yes |
| P12 | `AIA:art:10:5` | none | yes |
| P13 | `GDPR:art:2:1` | gold | no |
| P14 | `AIA:rct:39` | none | yes |

P1 `AIA:rct:69`

> AIA Recital 69: The right to privacy and to protection of personal data must be guaranteed throughout the entire lifecycle of the AI system. In this regard, the principles of data minimisation and data protection by design and by default, as set out in Union data protection law, are applicable when personal data are processed. Measures taken by providers to ensure compliance with those principles may include not only anonymisation and encryption, but also the use of technology that permits algorithms to be brought to the data and allows training of AI systems without the transmission between parties or copying of the raw or structured data themselves, without prejudice to the requirements on data governance provided for in this Regulation.

P3 `AIA:rct:63`

> AIA Recital 63: The fact that an AI system is classified as a high-risk AI system under this Regulation should not be interpreted as indicating that the use of the system is lawful under other acts of Union law or under national law compatible with Union law, such as on the protection of personal data, on the use of polygraphs and similar tools or other systems to detect the emotional state of natural persons. Any such use should continue to occur solely in accordance with the applicable requirements resulting from the Charter and from the applicable acts of secondary Union law and national law. This Regulation should not be understood as providing for the legal ground for processing of personal data, including special categories of personal data, where relevant, unless it is specifically otherwise provided for in this Regulation.

P4 `AIA:rct:10`

> AIA Recital 10: The fundamental right to the protection of personal data is safeguarded in particular by Regulations (EU) 2016/679 and (EU) 2018/1725 of the European Parliament and of the Council and Directive (EU) 2016/680 of the European Parliament and of the Council . Directive 2002/58/EC of the European Parliament and of the Council additionally protects private life and the confidentiality of communications, including by way of providing conditions for any storing of personal and non-personal data in, and access from, terminal equipment. Those Union legal acts provide the basis for sustainable and responsible data processing, including where data sets include a mix of personal and non-personal data. This Regulation does not seek to affect the application of existing Union law governing the processing of personal data, including the tasks and powers of the independent supervisory authorities competent to monitor compliance with those instruments. It also does not affect the obligations of providers and deployers of AI systems in their role as data controllers or processors stemming from Union or national law on the protection of personal data in so far as the design, the development or the use of AI systems involves the processing of personal data. It is also appropriate to clarify that data subjects continue to enjoy all the rights and guarantees awarded to them by such Union law, including the rights related to solely automated individual decision-making, including profiling. Harmonised rules for the placing on the market, the putting into service and the use of AI systems established under this Regulation should facilitate the effective implementation and enable the exercise of the data subjects’ rights and other remedies guaranteed under Union law on the protection of personal data and of other fundamental rights.

P7 `AIA:art:2:7`

> AIA Article 2 Scope, paragraph 7: Union law on the protection of personal data, privacy and the confidentiality of communications applies to personal data processed in connection with the rights and obligations laid down in this Regulation. This Regulation shall not affect Regulation (EU) 2016/679 or (EU) 2018/1725, or Directive 2002/58/EC or (EU) 2016/680, without prejudice to Article 10(5) and Article 59 of this Regulation.

P10 `AIA:rct:94`

> AIA Recital 94: Any processing of biometric data involved in the use of AI systems for biometric identification for the purpose of law enforcement needs to comply with Article 10 of Directive (EU) 2016/680, that allows such processing only where strictly necessary, subject to appropriate safeguards for the rights and freedoms of the data subject, and where authorised by Union or Member State law. Such use, when authorised, also needs to respect the principles laid down in Article 4 (1) of Directive (EU) 2016/680 including lawfulness, fairness and transparency, purpose limitation, accuracy and storage limitation.

P11 `AIA:art:59:3`

> AIA Article 59 Further processing of personal data for developing certain AI systems in the public interest in the AI regulatory sandbox, paragraph 3: Paragraph 1 is without prejudice to Union or national law which excludes processing of personal data for other purposes than those explicitly mentioned in that law, as well as to Union or national law laying down the basis for the processing of personal data which is necessary for the purpose of developing, testing or training of innovative AI systems or any other legal basis, in compliance with Union law on the protection of personal data.

P12 `AIA:art:10:5`

> AIA Article 10 Data and data governance, paragraph 5: To the extent that it is strictly necessary for the purpose of ensuring bias detection and correction in relation to the high-risk AI systems in accordance with paragraph (2), points (f) and (g) of this Article, the providers of such systems may exceptionally process special categories of personal data, subject to appropriate safeguards for the fundamental rights and freedoms of natural persons. In addition to the provisions set out in Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680, all the following conditions must be met in order for such processing to occur:
> (a) the bias detection and correction cannot be effectively fulfilled by processing other data, including synthetic or anonymised data;
> (b) the special categories of personal data are subject to technical limitations on the re-use of the personal data, and state-of-the-art security and privacy-preserving measures, including pseudonymisation;
> (c) the special categories of personal data are subject to measures to ensure that the personal data processed are secured, protected, subject to suitable safeguards, including strict controls and documentation of the access, to avoid misuse and ensure that only authorised persons have access to those personal data with appropriate confidentiality obligations;
> (d) the special categories of personal data are not to be transmitted, transferred or otherwise accessed by other parties;
> (e) the special categories of personal data are deleted once the bias has been corrected or the personal data has reached the end of its retention period, whichever comes first;
> (f) the records of processing activities pursuant to Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680 include the reasons why the processing of special categories of personal data was strictly necessary to detect and correct biases, and why that objective could not be achieved by processing other data.

P13 `GDPR:art:2:1`

> GDPR Article 2 Material scope, paragraph 1: This Regulation applies to the processing of personal data wholly or partly by automated means and to the processing other than by automated means of personal data which form part of a filing system or are intended to form part of a filing system.

P14 `AIA:rct:39`

> AIA Recital 39: Any processing of biometric data and other personal data involved in the use of AI systems for biometric identification, other than in connection to the use of real-time remote biometric identification systems in publicly accessible spaces for the purpose of law enforcement as regulated by this Regulation, should continue to comply with all requirements resulting from Article 10 of Directive (EU) 2016/680. For purposes other than law enforcement, Article 9(1) of Regulation (EU) 2016/679 and Article 10(1) of Regulation (EU) 2018/1725 prohibit the processing of biometric data subject to limited exceptions as provided in those Articles. In the application of Article 9(1) of Regulation (EU) 2016/679, the use of remote biometric identification for purposes other than law enforcement has already been subject to prohibition decisions by national data protection authorities.

## f118: units

**Question:** What must a medical device study safeguard about participants' privacy, and does the GDPR treat information about someone's medical treatment as health data?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the MDR, a clinical investigation may be conducted only if the subjects' rights to physical and mental integrity, to privacy and to the protection of data concerning them are safeguarded. (`MDR:art:62:4:p1`)
  - Under the GDPR, data concerning health are personal data related to a person's physical or mental health, including the provision of health care services, which reveal information about their health status. (`GDPR:art:4:p2`)
- reference answer: Under the MDR, a clinical investigation may only be conducted if the participants' rights to physical and mental integrity, privacy and the protection of their data are safeguarded. Under the GDPR, yes: data concerning health include personal data about the provision of health care services that reveal information about a person's health status.
- second annotator's reason: P11 states that a clinical investigation may only be conducted if the rights of the subject to privacy and data protection are safeguarded. P13 specifies that a description of measures to ensure confidentiality of records and personal data of subjects, and to mitigate data security breaches, must be provided. P1 states that information about someone's medical treatment is considered health data under the GDPR. P10 defines 'data concerning health' as personal data related to physical or mental health, including health care services.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:35` | none | yes |
| P2 | `MDR:rct:39` | none | no |
| P3 | `MDR:art:27:12` | none | no |
| P4 | `GDPR:rct:63` | none | no |
| P5 | `GDPR:art:9:2:p2` | none | no |
| P6 | `GDPR:rct:159` | none | no |
| P7 | `GDPR:rct:53` | none | no |
| P8 | `GDPR:rct:157` | none | no |
| P9 | `GDPR:rct:33` | none | no |
| P10 | `GDPR:art:4:p2` | gold | yes |
| P11 | `MDR:art:62:4:p1` | gold | yes |
| P12 | `GDPR:rct:156` | none | no |
| P13 | `MDR:anx:XV:s8` | none | yes |
| P14 | `MDR:art:2:p1` | none | no |

P1 `GDPR:rct:35`

> GDPR Recital 35: Personal data concerning health should include all data pertaining to the health status of a data subject which reveal information relating to the past, current or future physical or mental health status of the data subject. This includes information about the natural person collected in the course of the registration for, or the provision of, health care services as referred to in Directive 2011/24/EU of the European Parliament and of the Council to that natural person; a number, symbol or particular assigned to a natural person to uniquely identify the natural person for health purposes; information derived from the testing or examination of a body part or bodily substance, including from genetic data and biological samples; and any information on, for example, a disease, disability, disease risk, medical history, clinical treatment or the physiological or biomedical state of the data subject independent of its source, for example from a physician or other health professional, a hospital, a medical device or an in vitro diagnostic test.

P10 `GDPR:art:4:p2`

> GDPR Article 4 Definitions: (9) ‘recipient’ means a natural or legal person, public authority, agency or another body, to which the personal data are disclosed, whether a third party or not. However, public authorities which may receive personal data in the framework of a particular inquiry in accordance with Union or Member State law shall not be regarded as recipients; the processing of those data by those public authorities shall be in compliance with the applicable data protection rules according to the purposes of the processing;
> (10) ‘third party’ means a natural or legal person, public authority, agency or body other than the data subject, controller, processor and persons who, under the direct authority of the controller or processor, are authorised to process personal data;
> (11) ‘consent’ of the data subject means any freely given, specific, informed and unambiguous indication of the data subject's wishes by which he or she, by a statement or by a clear affirmative action, signifies agreement to the processing of personal data relating to him or her;
> (12) ‘personal data breach’ means a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data transmitted, stored or otherwise processed;
> (13) ‘genetic data’ means personal data relating to the inherited or acquired genetic characteristics of a natural person which give unique information about the physiology or the health of that natural person and which result, in particular, from an analysis of a biological sample from the natural person in question;
> (14) ‘biometric data’ means personal data resulting from specific technical processing relating to the physical, physiological or behavioural characteristics of a natural person, which allow or confirm the unique identification of that natural person, such as facial images or dactyloscopic data;
> (15) ‘data concerning health’ means personal data related to the physical or mental health of a natural person, including the provision of health care services, which reveal information about his or her health status;
> (16) ‘main establishment’ means:
> (a) as regards a controller with establishments in more than one Member State, the place of its central administration in the Union, unless the decisions on the purposes and means of the processing of personal data are taken in another establishment of the controller in the Union and the latter establishment has the power to have such decisions implemented, in which case the establishment having taken such decisions is to be considered to be the main establishment;

P11 `MDR:art:62:4:p1`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 4: A clinical investigation as referred to in paragraph 1 may be conducted only where all of the following conditions are met:
> (a) the clinical investigation is the subject of an authorisation by the Member State(s) in which the clinical investigation is to be conducted, in accordance with this Regulation, unless otherwise stated;
> (b) an ethics committee, set up in accordance with national law, has not issued a negative opinion in relation to the clinical investigation, which is valid for that entire Member State under its national law;
> (c) the sponsor, or its legal representative or a contact person pursuant to paragraph 2, is established in the Union;
> (d) vulnerable populations and subjects are appropriately protected in accordance with Articles 64 to 68;
> (e) the anticipated benefits to the subjects or to public health justify the foreseeable risks and inconveniences and compliance with this condition is constantly monitored;
> (f) the subject or, where the subject is not able to give informed consent, his or her legally designated representative has given informed consent in accordance with Article 63;
> (g) the subject or, where the subject is not able to give informed consent, his or her legally designated representative, has been provided with the contact details of an entity where further information can be received in case of need;
> (h) the rights of the subject to physical and mental integrity, to privacy and to the protection of the data concerning him or her in accordance with Directive 95/46/EC are safeguarded;
> (i) the clinical investigation has been designed to involve as little pain, discomfort, fear and any other foreseeable risk as possible for the subjects, and both the risk threshold and the degree of distress are specifically defined in the clinical investigation plan and constantly monitored;
> (j) the medical care provided to the subjects is the responsibility of an appropriately qualified medical doctor or, where appropriate, a qualified dental practitioner or any other person entitled by national law to provide the relevant patient care under clinical investigation conditions;
> (k) no undue influence, including that of a financial nature, is exerted on the subject, or, where applicable, on his or her legally designated representatives, to participate in the clinical investigation;

P13 `MDR:anx:XV:s8`

> MDR Annex XV CLINICAL INVESTIGATIONS, 4. Other information: 4.1. A signed statement by the natural or legal person responsible for the manufacture of the investigational device that the device in question conforms to the general safety and performance requirements apart from the aspects covered by the clinical investigation and that, with regard to those aspects, every precaution has been taken to protect the health and safety of the subject.
> 4.2. Where applicable according to national law, copy of the opinion or opinions of the ethics committee or committees concerned. Where according to national law the opinion or opinions of the ethics committee or committees is not required at the time of the submission of the application, a copy of the opinion or opinions shall be submitted as soon as available.
> 4.3. Proof of insurance cover or indemnification of subjects in case of injury, pursuant to Article 69 and the corresponding national law.
> 4.4. Documents to be used to obtain informed consent, including the patient information sheet and the informed consent document.
> 4.5. Description of the arrangements to comply with the applicable rules on the protection and confidentiality of personal data, in particular:
> — organisational and technical arrangements that will be implemented to avoid unauthorised access, disclosure, dissemination, alteration or loss of information and personal data processed;
> — a description of measures that will be implemented to ensure confidentiality of records and personal data of subjects; and
> — a description of measures that will be implemented in case of a data security breach in order to mitigate the possible adverse effects.
> 4.6. Full details of the available technical documentation, for example detailed risk analysis/management documentation or specific test reports, shall, upon request, be submitted to the competent authority reviewing an application.

## f119: units

**Question:** If I am harmed in a medical device study, what compensation arrangement must exist under the MDR, and who is liable under the GDPR if my study data are processed unlawfully?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the MDR, Member States must ensure that systems for compensating any damage a subject suffers from participating in a clinical investigation on their territory are in place, as insurance, a guarantee or an equivalent arrangement appropriate to the nature and extent of the risk. (`MDR:art:69:1`)
  - Under the GDPR, any controller involved in the processing is liable for damage caused by processing that infringes the GDPR; a processor is liable only where it has not complied with its own obligations or has acted outside or contrary to the controller's lawful instructions. (`GDPR:art:82:2`)
- reference answer: Under the MDR, the Member State must ensure that a compensation system, such as insurance or a guarantee appropriate to the risk, covers damage you suffer from taking part in the study. Under the GDPR, any controller involved is liable for damage caused by processing that infringes the GDPR, while a processor is liable only if it breached its own obligations or acted outside or against the controller's lawful instructions.
- second annotator's reason: P13 states that Member States must ensure compensation systems for harm in clinical investigations, but does not specify the arrangement. P1 and P5 state that under the GDPR, the controller or processor is liable for unlawful data processing, but do not address medical device studies. P9 mentions proof of insurance or indemnification, but this is for the application process, not the compensation arrangement.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:82:1` | none | yes |
| P2 | `GDPR:rct:146` | none | no |
| P3 | `MDR:anx:XV:s4:p1` | none | no |
| P4 | `MDR:art:72:3` | none | no |
| P5 | `GDPR:art:82:2` | gold | yes |
| P6 | `MDR:rct:69` | none | no |
| P7 | `MDR:art:80:4` | none | no |
| P8 | `MDR:art:33:7` | none | no |
| P9 | `MDR:anx:XV:s8` | none | no |
| P10 | `MDR:art:1:7` | none | no |
| P11 | `GDPR:art:82:4` | none | no |
| P12 | `MDR:rct:31` | none | no |
| P13 | `MDR:art:69:1` | gold | yes |
| P14 | `MDR:art:72:4` | none | no |

P1 `GDPR:art:82:1`

> GDPR Article 82 Right to compensation and liability, paragraph 1: Any person who has suffered material or non-material damage as a result of an infringement of this Regulation shall have the right to receive compensation from the controller or processor for the damage suffered.

P5 `GDPR:art:82:2`

> GDPR Article 82 Right to compensation and liability, paragraph 2: Any controller involved in processing shall be liable for the damage caused by processing which infringes this Regulation. A processor shall be liable for the damage caused by processing only where it has not complied with obligations of this Regulation specifically directed to processors or where it has acted outside or contrary to lawful instructions of the controller.

P13 `MDR:art:69:1`

> MDR Article 69 Damage compensation, paragraph 1: Member States shall ensure that systems for compensation for any damage suffered by a subject resulting from participation in a clinical investigation conducted on their territory are in place in the form of insurance, a guarantee, or a similar arrangement that is equivalent as regards its purpose and which is appropriate to the nature and the extent of the risk.

## f120: units

**Question:** What IT security requirements must the maker of medical device software set out under the MDR, and what does data protection by default require under the GDPR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the MDR, manufacturers must set out minimum requirements concerning hardware, IT network characteristics and IT security measures, including protection against unauthorised access, needed to run the software as intended. (`MDR:anx:I:s15`)
  - Under the GDPR, the controller must implement measures ensuring that by default only personal data necessary for each specific purpose are processed, which applies to the amount collected, the extent of processing, the storage period and accessibility. (`GDPR:art:25:2`)
  - In particular, by default personal data must not be made accessible to an indefinite number of people without the individual's intervention. (`GDPR:art:25:2`)
- reference answer: Under the MDR, the manufacturer must set out minimum requirements for hardware, IT network characteristics and IT security measures, including protection against unauthorised access, needed to run the software as intended. Under the GDPR, data protection by default means only the personal data necessary for each purpose are processed (in amount, extent, storage period and accessibility), and by default they are not made accessible to an indefinite number of people without the person's intervention.
- second annotator's reason: P5 and P4 state the IT security requirements for medical device software under the MDR. P8 states what data protection by default requires under the GDPR.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:21:2` | none | no |
| P2 | `MDR:anx:XIII` | none | no |
| P3 | `MDR:art:2:p1` | none | no |
| P4 | `MDR:anx:I:s24:p4` | none | yes |
| P5 | `MDR:anx:I:s15` | gold | yes |
| P6 | `MDR:anx:I:s21:p1` | none | no |
| P7 | `MDR:anx:I:s1:p1` | none | no |
| P8 | `GDPR:art:25:2` | gold | yes |
| P9 | `MDR:rct:19` | none | no |
| P10 | `MDR:art:27:12` | none | no |
| P11 | `MDR:art:33:1` | none | no |
| P12 | `MDR:anx:XV:s8` | none | no |
| P13 | `MDR:anx:I:s1:p2` | none | no |
| P14 | `MDR:art:1:7` | none | no |

P4 `MDR:anx:I:s24:p4`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.4. Information in the instructions for use: If in accordance with the point (d) of Section 23.1 no instructions for use are required, this information shall be made available to the user upon request;
> (w) for devices intended for use by lay persons, the circumstances in which the user should consult a healthcare professional;
> (x) for the devices covered by this Regulation pursuant to Article 1(2), information regarding the absence of a clinical benefit and the risks related to use of the device;
> (y) date of issue of the instructions for use or, if they have been revised, date of issue and identifier of the latest revision of the instructions for use;
> (z) a notice to the user and/or patient that any serious incident that has occurred in relation to the device should be reported to the manufacturer and the competent authority of the Member State in which the user and/or patient is established;
> (aa) information to be supplied to the patient with an implanted device in accordance with Article 18;
> (ab) for devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

P5 `MDR:anx:I:s15`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 17. Electronic programmable systems — devices that incorporate electronic programmable systems and software that are devices in themselves: 17.1. Devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, shall be designed to ensure repeatability, reliability and performance in line with their intended use. In the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks or impairment of performance.
> 17.2. For devices that incorporate software or for software that are devices in themselves, the software shall be developed and manufactured in accordance with the state of the art taking into account the principles of development life cycle, risk management, including information security, verification and validation.
> 17.3. Software referred to in this Section that is intended to be used in combination with mobile computing platforms shall be designed and manufactured taking into account the specific features of the mobile platform (e.g. size and contrast ratio of the screen) and the external factors related to their use (varying environment as regards level of light or noise).
> 17.4. Manufacturers shall set out minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

P8 `GDPR:art:25:2`

> GDPR Article 25 Data protection by design and by default, paragraph 2: The controller shall implement appropriate technical and organisational measures for ensuring that, by default, only personal data which are necessary for each specific purpose of the processing are processed. That obligation applies to the amount of personal data collected, the extent of their processing, the period of their storage and their accessibility. In particular, such measures shall ensure that by default personal data are not made accessible without the individual's intervention to an indefinite number of natural persons.

## f122: invalid

**Question:** How does the MDR define informed consent to take part in a clinical investigation, and how does the GDPR define consent?

- type: `cross_regulation`
- answerable: primary True, second None (invalid)
- key facts:
  - Under the MDR, informed consent is a subject's free and voluntary expression of willingness to participate in a clinical investigation after being informed of all relevant aspects, or, for minors and incapacitated subjects, an authorisation or agreement from their legally designated representative. (`MDR:art:2:p7`)
  - Under the GDPR, consent is any freely given, specific, informed and unambiguous indication of the data subject's wishes, by a statement or by a clear affirmative action, signifying agreement to the processing of personal data relating to them. (`GDPR:art:4:p2`)
- reference answer: Under the MDR, informed consent is the subject's free and voluntary expression of willingness to take part after being informed of all relevant aspects of the investigation, or, for minors and incapacitated subjects, the authorisation of their legally designated representative. Under the GDPR, consent is a freely given, specific, informed and unambiguous indication of wishes, by a statement or clear affirmative action, agreeing to the processing of one's personal data.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:62:5` | none | - |
| P2 | `MDR:anx:XV:s8` | none | - |
| P3 | `GDPR:art:4:p2` | gold | - |
| P4 | `MDR:art:63:6` | none | - |
| P5 | `MDR:art:62:4:p1` | none | - |
| P6 | `MDR:art:64:1` | none | - |
| P7 | `MDR:art:65` | none | - |
| P8 | `MDR:art:68:2` | none | - |
| P9 | `MDR:art:63:7` | none | - |
| P10 | `MDR:art:63:1` | none | - |
| P11 | `MDR:art:63:2` | none | - |
| P12 | `MDR:art:68:3` | none | - |
| P13 | `MDR:art:2:p7` | gold | - |
| P14 | `MDR:art:68:1` | none | - |

P3 `GDPR:art:4:p2`

> GDPR Article 4 Definitions: (9) ‘recipient’ means a natural or legal person, public authority, agency or another body, to which the personal data are disclosed, whether a third party or not. However, public authorities which may receive personal data in the framework of a particular inquiry in accordance with Union or Member State law shall not be regarded as recipients; the processing of those data by those public authorities shall be in compliance with the applicable data protection rules according to the purposes of the processing;
> (10) ‘third party’ means a natural or legal person, public authority, agency or body other than the data subject, controller, processor and persons who, under the direct authority of the controller or processor, are authorised to process personal data;
> (11) ‘consent’ of the data subject means any freely given, specific, informed and unambiguous indication of the data subject's wishes by which he or she, by a statement or by a clear affirmative action, signifies agreement to the processing of personal data relating to him or her;
> (12) ‘personal data breach’ means a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data transmitted, stored or otherwise processed;
> (13) ‘genetic data’ means personal data relating to the inherited or acquired genetic characteristics of a natural person which give unique information about the physiology or the health of that natural person and which result, in particular, from an analysis of a biological sample from the natural person in question;
> (14) ‘biometric data’ means personal data resulting from specific technical processing relating to the physical, physiological or behavioural characteristics of a natural person, which allow or confirm the unique identification of that natural person, such as facial images or dactyloscopic data;
> (15) ‘data concerning health’ means personal data related to the physical or mental health of a natural person, including the provision of health care services, which reveal information about his or her health status;
> (16) ‘main establishment’ means:
> (a) as regards a controller with establishments in more than one Member State, the place of its central administration in the Union, unless the decisions on the purposes and means of the processing of personal data are taken in another establishment of the controller in the Union and the latter establishment has the power to have such decisions implemented, in which case the establishment having taken such decisions is to be considered to be the main establishment;

P13 `MDR:art:2:p7`

> MDR Article 2 Definitions: (55) ‘informed consent’ means a subject's free and voluntary expression of his or her willingness to participate in a particular clinical investigation, after having been informed of all aspects of the clinical investigation that are relevant to the subject's decision to participate or, in the case of minors and of incapacitated subjects, an authorisation or agreement from their legally designated representative to include them in the clinical investigation;
> (56) ‘ethics committee’ means an independent body established in a Member State in accordance with the law of that Member State and empowered to give opinions for the purposes of this Regulation, taking into account the views of laypersons, in particular patients or patients' organisations;
> (57) ‘adverse event’ means any untoward medical occurrence, unintended disease or injury or any untoward clinical signs, including an abnormal laboratory finding, in subjects, users or other persons, in the context of a clinical investigation, whether or not related to the investigational device;
> (58) ‘serious adverse event’ means any adverse event that led to any of the following:
> (a) death,
> (b) serious deterioration in the health of the subject, that resulted in any of the following:
> (i) life-threatening illness or injury,
> (ii) permanent impairment of a body structure or a body function,
> (iii) hospitalisation or prolongation of patient hospitalisation,
> (iv) medical or surgical intervention to prevent life-threatening illness or injury or permanent impairment to a body structure or a body function,
> (v) chronic disease,
> (c) foetal distress, foetal death or a congenital physical or mental impairment or birth defect;
> (59) ‘device deficiency’ means any inadequacy in the identity, quality, durability, reliability, safety or performance of an investigational device, including malfunction, use errors or inadequacy in information supplied by the manufacturer;
> (60) ‘post-market surveillance’ means all activities carried out by manufacturers in cooperation with other economic operators to institute and keep up to date a systematic procedure to proactively collect and review experience gained from devices they place on the market, make available on the market or put into service for the purpose of identifying any need to immediately apply any necessary corrective or preventive actions;

## f124: answerability

**Question:** How often must a provider of a high-risk AI system analyse the data from its post-market monitoring?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no interval: the post-market monitoring system must actively and systematically collect, document and analyse relevant data on the system's performance throughout its lifetime, so that the provider can evaluate its continuous compliance. (`AIA:art:72:2`)
- reference answer: The AI Act sets no interval. The post-market monitoring system must actively and systematically collect, document and analyse relevant data on the system's performance throughout its lifetime, so that the provider can evaluate whether it continuously complies with the requirements.
- second annotator's reason: None of the passages provide a specific frequency or interval for how often a provider of a high-risk AI system must analyse the data from its post-market monitoring. The passages focus on the establishment, documentation, and requirements of the post-market monitoring system but do not specify a frequency for data analysis.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:74:13` | none | no |
| P2 | `AIA:art:80:2` | none | no |
| P3 | `AIA:art:80:1` | none | no |
| P4 | `AIA:art:60:2` | none | no |
| P5 | `AIA:art:72:1` | none | no |
| P6 | `AIA:rct:155` | none | no |
| P7 | `AIA:rct:84` | none | no |
| P8 | `AIA:art:6:4` | none | no |
| P9 | `AIA:art:72:2` | gold | no |
| P10 | `AIA:art:26:5` | none | no |
| P11 | `AIA:rct:71` | none | no |
| P12 | `AIA:rct:65` | none | no |
| P13 | `AIA:art:72:3` | none | no |
| P14 | `AIA:art:72:4` | none | no |

P9 `AIA:art:72:2`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 2: The post-market monitoring system shall actively and systematically collect, document and analyse relevant data which may be provided by deployers or which may be collected through other sources on the performance of high-risk AI systems throughout their lifetime, and which allow the provider to evaluate the continuous compliance of AI systems with the requirements set out in Chapter III, Section 2. Where relevant, post-market monitoring shall include an analysis of the interaction with other AI systems. This obligation shall not cover sensitive operational data of deployers which are law-enforcement authorities.

## f125: answerability

**Question:** How many test runs must a high-risk AI system pass before it is placed on the market?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no number: testing must be performed as appropriate throughout development and in any event before placing on the market or putting into service, against prior defined metrics and probabilistic thresholds appropriate to the intended purpose. (`AIA:art:9:8`)
- reference answer: The AI Act sets no number of tests. Testing must be done as appropriate throughout development and in any case before the system is placed on the market or put into service, against metrics and probabilistic thresholds defined in advance and appropriate to the intended purpose.
- second annotator's reason: None of the passages specify the exact number of test runs required for high-risk AI systems before they are placed on the market. The passages discuss testing requirements, post-market monitoring, and conformity assessments but do not provide a specific figure for the number of test runs.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:155` | none | no |
| P2 | `AIA:art:60:2` | none | no |
| P3 | `AIA:art:60:7` | none | no |
| P4 | `AIA:rct:123` | none | no |
| P5 | `AIA:art:6:1` | none | no |
| P6 | `AIA:art:60:3` | none | no |
| P7 | `AIA:art:9:6` | none | no |
| P8 | `AIA:art:49:1` | none | no |
| P9 | `AIA:art:82:1` | none | no |
| P10 | `AIA:art:15:4` | none | no |
| P11 | `AIA:art:9:8` | gold | no |
| P12 | `AIA:art:2:12` | none | no |
| P13 | `AIA:art:80:2` | none | no |
| P14 | `AIA:art:111:2` | none | no |

P11 `AIA:art:9:8`

> AIA Article 9 Risk management system, paragraph 8: The testing of high-risk AI systems shall be performed, as appropriate, at any time throughout the development process, and, in any event, prior to their being placed on the market or put into service. Testing shall be carried out against prior defined metrics and probabilistic thresholds that are appropriate to the intended purpose of the high-risk AI system.

## f126: answerability

**Question:** What percentage of a high-risk AI system's training data must be checked for bias?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no percentage: data governance practices must include an examination of the data sets for possible biases likely to affect health and safety, have a negative impact on fundamental rights or lead to prohibited discrimination. (`AIA:art:10:2`)
  - They must also include appropriate measures to detect, prevent and mitigate the biases identified. (`AIA:art:10:2`)
- reference answer: The AI Act sets no percentage. The data governance practices for training, validation and testing data must include an examination for possible biases that could affect health and safety, harm fundamental rights or lead to prohibited discrimination, and appropriate measures to detect, prevent and mitigate the biases found.
- second annotator's reason: None of the passages provide a specific percentage of training data that must be checked for bias in high-risk AI systems. The passages focus on the requirements for data governance, bias detection, and mitigation but do not specify a percentage.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:10:2` | gold | no |
| P2 | `AIA:art:6:2` | none | no |
| P3 | `AIA:art:10:6` | none | no |
| P4 | `AIA:rct:67` | none | no |
| P5 | `AIA:art:9:8` | none | no |
| P6 | `AIA:art:15:4` | none | no |
| P7 | `AIA:art:10:3` | none | no |
| P8 | `AIA:art:15:5` | none | no |
| P9 | `AIA:art:10:5` | none | no |
| P10 | `AIA:art:14:4` | none | no |
| P11 | `AIA:art:10:1` | none | no |
| P12 | `AIA:rct:70` | none | no |
| P13 | `AIA:art:9:6` | none | no |
| P14 | `AIA:rct:123` | none | no |

P1 `AIA:art:10:2`

> AIA Article 10 Data and data governance, paragraph 2: Training, validation and testing data sets shall be subject to data governance and management practices appropriate for the intended purpose of the high-risk AI system. Those practices shall concern in particular:
> (a) the relevant design choices;
> (b) data collection processes and the origin of data, and in the case of personal data, the original purpose of the data collection;
> (c) relevant data-preparation processing operations, such as annotation, labelling, cleaning, updating, enrichment and aggregation;
> (d) the formulation of assumptions, in particular with respect to the information that the data are supposed to measure and represent;
> (e) an assessment of the availability, quantity and suitability of the data sets that are needed;
> (f) examination in view of possible biases that are likely to affect the health and safety of persons, have a negative impact on fundamental rights or lead to discrimination prohibited under Union law, especially where data outputs influence inputs for future operations;
> (g) appropriate measures to detect, prevent and mitigate possible biases identified according to point (f);
> (h) the identification of relevant data gaps or shortcomings that prevent compliance with this Regulation, and how those gaps and shortcomings can be addressed.

## f127: answerability

**Question:** How many log entries per day must a high-risk AI system record?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no number: high-risk AI systems must technically allow for the automatic recording of events (logs) over the lifetime of the system. (`AIA:art:12:1`)
- reference answer: The AI Act sets no number. High-risk AI systems must technically allow events to be recorded automatically in logs over the whole lifetime of the system.
- second annotator's reason: None of the passages specify a required number of log entries per day for high-risk AI systems. The passages focus on the types of information to be logged, the duration logs must be kept, and the purpose of logging, but do not set a daily quantity.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:9:8` | none | no |
| P2 | `AIA:art:12:3` | none | no |
| P3 | `AIA:rct:131:p1` | none | no |
| P4 | `AIA:rct:66` | none | no |
| P5 | `AIA:art:19:1` | none | no |
| P6 | `AIA:rct:72` | none | no |
| P7 | `AIA:rct:65` | none | no |
| P8 | `AIA:art:12:2` | none | no |
| P9 | `AIA:art:26:7` | none | no |
| P10 | `AIA:rct:71` | none | no |
| P11 | `AIA:art:26:8` | none | no |
| P12 | `AIA:art:12:1` | gold | no |
| P13 | `AIA:art:26:6` | none | no |
| P14 | `AIA:art:6:3` | none | no |

P12 `AIA:art:12:1`

> AIA Article 12 Record-keeping, paragraph 1: High-risk AI systems shall technically allow for the automatic recording of events (logs) over the lifetime of the system.

## f129: answerability

**Question:** How large a budget must a company give its data protection officer?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The GDPR sets no amount: the controller and processor must support the data protection officer by providing the resources necessary to carry out the tasks, access to personal data and processing operations, and the means to maintain expert knowledge. (`GDPR:art:38:2`)
- reference answer: The GDPR sets no amount. The company must support its data protection officer with the resources necessary to carry out the tasks, access to personal data and processing operations, and what is needed to maintain their expert knowledge.
- second annotator's reason: None of the passages specify a required budget for a data protection officer. The GDPR focuses on the tasks, position, and support for the DPO, but does not mandate a specific budget size.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:39:1` | none | no |
| P2 | `GDPR:art:37:6` | none | no |
| P3 | `GDPR:art:39:2` | none | no |
| P4 | `GDPR:art:38:3` | none | no |
| P5 | `GDPR:art:38:5` | none | no |
| P6 | `GDPR:art:35:2` | none | no |
| P7 | `GDPR:art:38:6` | none | no |
| P8 | `GDPR:rct:91` | none | no |
| P9 | `GDPR:art:37:5` | none | no |
| P10 | `GDPR:art:57:3` | none | no |
| P11 | `GDPR:art:37:1` | none | no |
| P12 | `GDPR:art:37:2` | none | no |
| P13 | `GDPR:art:38:1` | none | no |
| P14 | `GDPR:art:38:2` | gold | no |

P14 `GDPR:art:38:2`

> GDPR Article 38 Position of the data protection officer, paragraph 2: The controller and processor shall support the data protection officer in performing the tasks referred to in Article 39 by providing resources necessary to carry out those tasks and access to personal data and processing operations, and to maintain his or her expert knowledge.

## f130: answerability

**Question:** How soon after a design change must a manufacturer update the technical documentation of its medical device?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The MDR sets no deadline: manufacturers of devices other than custom-made devices must draw up and keep up to date technical documentation that allows the device's conformity with the MDR to be assessed. (`MDR:art:10:4`)
- reference answer: The MDR sets no deadline. Manufacturers (except of custom-made devices) must keep the technical documentation up to date, so that it always allows the device's conformity with the MDR to be assessed.
- second annotator's reason: None of the passages provide a specific timeframe for updating technical documentation after a design change. While P13 mentions that manufacturers must keep technical documentation up to date, it does not specify how soon after a design change this must be done. Other passages discuss the process of assessing and approving changes but do not address the timing of documentation updates.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:VII:s28` | none | no |
| P2 | `MDR:anx:II:s5` | none | no |
| P3 | `MDR:art:61:5` | none | no |
| P4 | `MDR:anx:XIII` | none | no |
| P5 | `MDR:anx:IX:s7:p2` | none | no |
| P6 | `MDR:rct:74` | none | no |
| P7 | `MDR:art:83:3` | none | no |
| P8 | `MDR:anx:IX:s12` | none | no |
| P9 | `MDR:art:70:2` | none | no |
| P10 | `MDR:art:10:8` | none | no |
| P11 | `MDR:anx:IX:s5:p1` | none | no |
| P12 | `MDR:anx:IX:s5:p2` | none | no |
| P13 | `MDR:art:10:4` | gold | no |
| P14 | `MDR:anx:IX:s5:p3` | none | no |

P13 `MDR:art:10:4`

> MDR Article 10 General obligations of manufacturers, paragraph 4: Manufacturers of devices other than custom-made devices shall draw up and keep up to date technical documentation for those devices. The technical documentation shall be such as to allow the conformity of the device with the requirements of this Regulation to be assessed. The technical documentation shall include the elements set out in Annexes II and III.
> The Commission is empowered to adopt delegated acts in accordance with Article 115 amending, in the light of technical progress, the Annexes II and III.
