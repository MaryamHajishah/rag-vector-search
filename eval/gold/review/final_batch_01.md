# Gold review: final_batch_01 (30 questions)

Written by `python eval/gold/migrate.py draft`. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `final_batch_01.answers.jsonl`, one JSON object per line. The candidate units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the chunks that have
the pattern at the start of a word, ignoring case.

## f01

**Question:** I think a company is breaking the AI Act. Who can I report it to?

- v2 note: complaint by any person to the market surveillance authority
- expected articles (v2): AIA:art:85
- suggested type: `direct_fact`
- regulations: AIA
- evidence `AIA:art:85`: "may submit complaints to the relevant market surveillance authority"

**Candidate units (1)**

`AIA:art:85`

> AIA Article 85 Right to lodge a complaint with a market surveillance authority: Without prejudice to other administrative or judicial remedies, any natural or legal person having grounds to consider that there has been an infringement of the provisions of this Regulation may submit complaints to the relevant market surveillance authority.
> In accordance with Regulation (EU) 2019/1020, such complaints shall be taken into account for the purpose of conducting market surveillance activities, and shall be handled in line with the dedicated procedures established therefor by the market surveillance authorities.

**Answer**

```json
{"id": "f01", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f02

**Question:** Can a high-risk AI system be used in an emergency before its conformity assessment is finished?

- v2 note: authorised for a limited period for exceptional reasons; law enforcement may start before the authorisation
- expected articles (v2): AIA:art:46
- suggested type: `condition_or_exception`
- regulations: AIA
- evidence `AIA:art:46:1`: "That authorisation shall be for a limited period while the necessary conformity assessment procedures are being carried out"

**Candidate units (7)**

`AIA:art:46:1`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 1: By way of derogation from Article 43 and upon a duly justified request, any market surveillance authority may authorise the placing on the market or the putting into service of specific high-risk AI systems within the territory of the Member State concerned, for exceptional reasons of public security or the protection of life and health of persons, environmental protection or the protection of key industrial and infrastructural assets. That authorisation shall be for a limited period while the necessary conformity assessment procedures are being carried out, taking into account the exceptional reasons justifying the derogation. The completion of those procedures shall be undertaken without undue delay.

`AIA:art:46:2`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 2: In a duly justified situation of urgency for exceptional reasons of public security or in the case of specific, substantial and imminent threat to the life or physical safety of natural persons, law-enforcement authorities or civil protection authorities may put a specific high-risk AI system into service without the authorisation referred to in paragraph 1, provided that such authorisation is requested during or after the use without undue delay. If the authorisation referred to in paragraph 1 is refused, the use of the high-risk AI system shall be stopped with immediate effect and all the results and outputs of such use shall be immediately discarded.

`AIA:art:46:3`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 3: The authorisation referred to in paragraph 1 shall be issued only if the market surveillance authority concludes that the high-risk AI system complies with the requirements of Section 2. The market surveillance authority shall inform the Commission and the other Member States of any authorisation issued pursuant to paragraphs 1 and 2. This obligation shall not cover sensitive operational data in relation to the activities of law-enforcement authorities.

`AIA:art:46:4`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 4: Where, within 15 calendar days of receipt of the information referred to in paragraph 3, no objection has been raised by either a Member State or the Commission in respect of an authorisation issued by a market surveillance authority of a Member State in accordance with paragraph 1, that authorisation shall be deemed justified.

`AIA:art:46:5`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 5: Where, within 15 calendar days of receipt of the notification referred to in paragraph 3, objections are raised by a Member State against an authorisation issued by a market surveillance authority of another Member State, or where the Commission considers the authorisation to be contrary to Union law, or the conclusion of the Member States regarding the compliance of the system as referred to in paragraph 3 to be unfounded, the Commission shall, without delay, enter into consultations with the relevant Member State. The operators concerned shall be consulted and have the possibility to present their views. Having regard thereto, the Commission shall decide whether the authorisation is justified. The Commission shall address its decision to the Member State concerned and to the relevant operators.

`AIA:art:46:6`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 6: Where the Commission considers the authorisation unjustified, it shall be withdrawn by the market surveillance authority of the Member State concerned.

`AIA:art:46:7`

> AIA Article 46 Derogation from conformity assessment procedure, paragraph 7: For high-risk AI systems related to products covered by Union harmonisation legislation listed in Section A of Annex I, only the derogations from the conformity assessment established in that Union harmonisation legislation shall apply.

**Answer**

```json
{"id": "f02", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f03

**Question:** A shop keeps sending me ads. Can I stop it from using my data for that?

- v2 note: Art. 21(2)-(3): right to object to direct marketing at any time
- expected articles (v2): GDPR:art:21
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:21:3`: "the personal data shall no longer be processed for such purposes"

**Candidate units (6)**

`GDPR:art:21:1`

> GDPR Article 21 Right to object, paragraph 1: The data subject shall have the right to object, on grounds relating to his or her particular situation, at any time to processing of personal data concerning him or her which is based on point (e) or (f) of Article 6(1), including profiling based on those provisions. The controller shall no longer process the personal data unless the controller demonstrates compelling legitimate grounds for the processing which override the interests, rights and freedoms of the data subject or for the establishment, exercise or defence of legal claims.

`GDPR:art:21:2`

> GDPR Article 21 Right to object, paragraph 2: Where personal data are processed for direct marketing purposes, the data subject shall have the right to object at any time to processing of personal data concerning him or her for such marketing, which includes profiling to the extent that it is related to such direct marketing.

`GDPR:art:21:3`

> GDPR Article 21 Right to object, paragraph 3: Where the data subject objects to processing for direct marketing purposes, the personal data shall no longer be processed for such purposes.

`GDPR:art:21:4`

> GDPR Article 21 Right to object, paragraph 4: At the latest at the time of the first communication with the data subject, the right referred to in paragraphs 1 and 2 shall be explicitly brought to the attention of the data subject and shall be presented clearly and separately from any other information.

`GDPR:art:21:5`

> GDPR Article 21 Right to object, paragraph 5: In the context of the use of information society services, and notwithstanding Directive 2002/58/EC, the data subject may exercise his or her right to object by automated means using technical specifications.

`GDPR:art:21:6`

> GDPR Article 21 Right to object, paragraph 6: Where personal data are processed for scientific or historical research purposes or statistical purposes pursuant to Article 89(1), the data subject, on grounds relating to his or her particular situation, shall have the right to object to processing of personal data concerning him or her, unless the processing is necessary for the performance of a task carried out for reasons of public interest.

**Answer**

```json
{"id": "f03", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f04

**Question:** Can I make a company freeze my data while it checks whether the details are right?

- v2 note: Art. 18(1)(a): restriction while the accuracy is verified
- expected articles (v2): GDPR:art:18
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:18:1`: "the accuracy of the personal data is contested by the data subject, for a period enabling the controller to verify the accuracy"

**Candidate units (3)**

`GDPR:art:18:1`

> GDPR Article 18 Right to restriction of processing, paragraph 1: The data subject shall have the right to obtain from the controller restriction of processing where one of the following applies:
> (a) the accuracy of the personal data is contested by the data subject, for a period enabling the controller to verify the accuracy of the personal data;
> (b) the processing is unlawful and the data subject opposes the erasure of the personal data and requests the restriction of their use instead;
> (c) the controller no longer needs the personal data for the purposes of the processing, but they are required by the data subject for the establishment, exercise or defence of legal claims;
> (d) the data subject has objected to processing pursuant to Article 21(1) pending the verification whether the legitimate grounds of the controller override those of the data subject.

`GDPR:art:18:2`

> GDPR Article 18 Right to restriction of processing, paragraph 2: Where processing has been restricted under paragraph 1, such personal data shall, with the exception of storage, only be processed with the data subject's consent or for the establishment, exercise or defence of legal claims or for the protection of the rights of another natural or legal person or for reasons of important public interest of the Union or of a Member State.

`GDPR:art:18:3`

> GDPR Article 18 Right to restriction of processing, paragraph 3: A data subject who has obtained restriction of processing pursuant to paragraph 1 shall be informed by the controller before the restriction of processing is lifted.

**Answer**

```json
{"id": "f04", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f05

**Question:** Who counts as the manufacturer when a single-use device is reprocessed?

- v2 note: Art. 17(2): the reprocessor
- expected articles (v2): MDR:art:17
- suggested type: `who_must_do_what`
- regulations: MDR
- evidence `MDR:art:17:2`: "shall be considered to be the manufacturer of the reprocessed device"

**Candidate units (10)**

`MDR:art:17:1`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 1: Reprocessing and further use of single-use devices may only take place where permitted by national law and only in accordance with this Article.

`MDR:art:17:2`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 2: Any natural or legal person who reprocesses a single-use device to make it suitable for further use within the Union shall be considered to be the manufacturer of the reprocessed device and shall assume the obligations incumbent on manufacturers laid down in this Regulation, which include obligations relating to the traceability of the reprocessed device in accordance with Chapter III of this Regulation. The reprocessor of the device shall be considered to be a producer for the purpose of Article 3(1) of Directive 85/374/EEC.

`MDR:art:17:3`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 3: By way of derogation from paragraph 2, as regards single-use devices that are reprocessed and used within a health institution, Member States may decide not to apply all of the rules relating to manufacturers' obligations laid down in this Regulation provided that they ensure that:
> (a) the safety and performance of the reprocessed device is equivalent to that of the original device and the requirements in points (a), (b), (d), (e), (f), (g) and (h) of Article 5(5) are complied with;
> (b) the reprocessing is performed in accordance with CS detailing the requirements concerning:
> — risk management, including the analysis of the construction and material, related properties of the device (reverse engineering) and procedures to detect changes in the design of the original device as well as of its planned application after reprocessing,
> — the validation of procedures for the entire process, including cleaning steps,
> — the product release and performance testing,
> — the quality management system,
> — the reporting of incidents involving devices that have been reprocessed, and
> — the traceability of reprocessed devices.
> Member States shall encourage, and may require, health institutions to provide information to patients on the use of reprocessed devices within the health institution and, where appropriate, any other relevant information on the reprocessed devices that patients are treated with.
> Member States shall notify the Commission and the other Member States of the national provisions introduced pursuant to this paragraph and the grounds for introducing them. The Commission shall keep the information publicly available.

`MDR:art:17:4`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 4: Member States may choose to apply the provisions referred to in paragraph 3 also as regards single-use devices that are reprocessed by an external reprocessor at the request of a health institution, provided that the reprocessed device in its entirety is returned to that health institution and the external reprocessor complies with the requirements referred to in points (a) and (b) of paragraph 3.

`MDR:art:17:5`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 5: The Commission shall adopt, in accordance with Article 9(1), the necessary CS referred to in point (b) of paragraph 3 by 26 May 2020. Those CS shall be consistent with the latest scientific evidence and shall address the application of the general requirements on safety and performance laid down in in this Regulation. In the event that those CS are not adopted by 26 May 2020, reprocessing shall be performed in accordance with any relevant harmonised standards and national provisions that cover the aspects outlined in point (b) of paragraph 3. Compliance with CS or, in the absence of CS, with any relevant harmonised standards and national provisions, shall be certified by a notified body.

`MDR:art:17:6`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 6: Only single-use devices that have been placed on the market in accordance with this Regulation, or prior to 26 May 2020 in accordance with Directive 93/42/EEC, may be reprocessed.

`MDR:art:17:7`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 7: Only reprocessing of single-use devices that is considered safe according to the latest scientific evidence may be carried out.

`MDR:art:17:8`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 8: The name and address of the legal or natural person referred to in paragraph 2 and the other relevant information referred to in Section 23 of Annex I shall be indicated on the label and, where applicable, in the instructions for use of the reprocessed device.
> The name and address of the manufacturer of the original single-use device shall no longer appear on the label, but shall be mentioned in the instructions for use of the reprocessed device.

`MDR:art:17:9`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 9: A Member State that permits reprocessing of single-use devices may maintain or introduce national provisions that are stricter than those laid down in this Regulation and which restrict or prohibit, within its territory, the following:
> (a) the reprocessing of single-use devices and the transfer of single-use devices to another Member State or to a third country with a view to their reprocessing;
> (b) the making available or further use of reprocessed single-use devices.
> Member States shall notify the Commission and the other Member States of those national provisions. The Commission shall make such information publicly available.

`MDR:art:17:10`

> MDR Article 17 Single-use devices and their reprocessing, paragraph 10: The Commission shall by 27 May 2024 draw up a report on the operation of this Article and submit it to the European Parliament and to the Council. On the basis of that report, the Commission shall, if appropriate, make proposals for amendments to this Regulation.

**Answer**

```json
{"id": "f05", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f06

**Question:** Can a hospital make a device for its own patients without meeting all the MDR requirements?

- v2 note: Art. 5(5): only under conditions; the relevant Annex I requirements still apply
- expected articles (v2): MDR:art:5
- suggested type: `condition_or_exception`
- regulations: MDR
- evidence `MDR:art:5:5`: "devices, manufactured and used only within health institutions established in the Union, provided that all of the following conditions are met"

**Candidate units (6)**

`MDR:art:5:1`

> MDR Article 5 Placing on the market and putting into service, paragraph 1: A device may be placed on the market or put into service only if it complies with this Regulation when duly supplied and properly installed, maintained and used in accordance with its intended purpose.

`MDR:art:5:2`

> MDR Article 5 Placing on the market and putting into service, paragraph 2: A device shall meet the general safety and performance requirements set out in Annex I which apply to it, taking into account its intended purpose.

`MDR:art:5:3`

> MDR Article 5 Placing on the market and putting into service, paragraph 3: Demonstration of conformity with the general safety and performance requirements shall include a clinical evaluation in accordance with Article 61.

`MDR:art:5:4`

> MDR Article 5 Placing on the market and putting into service, paragraph 4: Devices that are manufactured and used within health institutions shall be considered as having been put into service.

`MDR:art:5:5`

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

`MDR:art:5:6`

> MDR Article 5 Placing on the market and putting into service, paragraph 6: In order to ensure the uniform application of Annex I, the Commission may adopt implementing acts to the extent necessary to resolve issues of divergent interpretation and of practical application. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "f06", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f07

**Question:** What is the minimum amount of liability insurance a device manufacturer must take out?

- v2 note: Art. 10(16) asks for sufficient financial coverage, proportionate to risk class, device type and size; no amount
- expected articles (v2): MDR:art:10
- suggested type: `no_fixed_value`
- regulations: MDR
- evidence `MDR:art:10:16`: "in a manner that is proportionate to the risk class, type of device and the size of the enterprise, have measures in place to provide sufficient financial coverage"

**Candidate units (16)**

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
{"id": "f07", "type": "no_fixed_value", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": true, "answerable": true}
```

## f08

**Question:** What does data protection by design ask of a company, and can a certification help it to prove that it complies?

- v2 note: Art. 25(1)-(3) and the Art. 42 certification
- expected articles (v2): GDPR:art:25, GDPR:art:42
- suggested type: `direct_fact`
- regulations: GDPR
- evidence `GDPR:art:25:3`: "An approved certification mechanism pursuant to Article 42 may be used as an element to demonstrate compliance"
- evidence `GDPR:art:42:4`: "does not reduce the responsibility of the controller or the processor for compliance with this Regulation"

**Candidate units (11)**

`GDPR:art:25:1`

> GDPR Article 25 Data protection by design and by default, paragraph 1: Taking into account the state of the art, the cost of implementation and the nature, scope, context and purposes of processing as well as the risks of varying likelihood and severity for rights and freedoms of natural persons posed by the processing, the controller shall, both at the time of the determination of the means for processing and at the time of the processing itself, implement appropriate technical and organisational measures, such as pseudonymisation, which are designed to implement data-protection principles, such as data minimisation, in an effective manner and to integrate the necessary safeguards into the processing in order to meet the requirements of this Regulation and protect the rights of data subjects.

`GDPR:art:25:2`

> GDPR Article 25 Data protection by design and by default, paragraph 2: The controller shall implement appropriate technical and organisational measures for ensuring that, by default, only personal data which are necessary for each specific purpose of the processing are processed. That obligation applies to the amount of personal data collected, the extent of their processing, the period of their storage and their accessibility. In particular, such measures shall ensure that by default personal data are not made accessible without the individual's intervention to an indefinite number of natural persons.

`GDPR:art:25:3`

> GDPR Article 25 Data protection by design and by default, paragraph 3: An approved certification mechanism pursuant to Article 42 may be used as an element to demonstrate compliance with the requirements set out in paragraphs 1 and 2 of this Article.

`GDPR:art:42:1`

> GDPR Article 42 Certification, paragraph 1: The Member States, the supervisory authorities, the Board and the Commission shall encourage, in particular at Union level, the establishment of data protection certification mechanisms and of data protection seals and marks, for the purpose of demonstrating compliance with this Regulation of processing operations by controllers and processors. The specific needs of micro, small and medium-sized enterprises shall be taken into account.

`GDPR:art:42:2`

> GDPR Article 42 Certification, paragraph 2: In addition to adherence by controllers or processors subject to this Regulation, data protection certification mechanisms, seals or marks approved pursuant to paragraph 5 of this Article may be established for the purpose of demonstrating the existence of appropriate safeguards provided by controllers or processors that are not subject to this Regulation pursuant to Article 3 within the framework of personal data transfers to third countries or international organisations under the terms referred to in point (f) of Article 46(2). Such controllers or processors shall make binding and enforceable commitments, via contractual or other legally binding instruments, to apply those appropriate safeguards, including with regard to the rights of data subjects.

`GDPR:art:42:3`

> GDPR Article 42 Certification, paragraph 3: The certification shall be voluntary and available via a process that is transparent.

`GDPR:art:42:4`

> GDPR Article 42 Certification, paragraph 4: A certification pursuant to this Article does not reduce the responsibility of the controller or the processor for compliance with this Regulation and is without prejudice to the tasks and powers of the supervisory authorities which are competent pursuant to Article 55 or 56.

`GDPR:art:42:5`

> GDPR Article 42 Certification, paragraph 5: A certification pursuant to this Article shall be issued by the certification bodies referred to in Article 43 or by the competent supervisory authority, on the basis of criteria approved by that competent supervisory authority pursuant to Article 58(3) or by the Board pursuant to Article 63. Where the criteria are approved by the Board, this may result in a common certification, the European Data Protection Seal.

`GDPR:art:42:6`

> GDPR Article 42 Certification, paragraph 6: The controller or processor which submits its processing to the certification mechanism shall provide the certification body referred to in Article 43, or where applicable, the competent supervisory authority, with all information and access to its processing activities which are necessary to conduct the certification procedure.

`GDPR:art:42:7`

> GDPR Article 42 Certification, paragraph 7: Certification shall be issued to a controller or processor for a maximum period of three years and may be renewed, under the same conditions, provided that the relevant requirements continue to be met. Certification shall be withdrawn, as applicable, by the certification bodies referred to in Article 43 or by the competent supervisory authority where the requirements for the certification are not or are no longer met.

`GDPR:art:42:8`

> GDPR Article 42 Certification, paragraph 8: The Board shall collate all certification mechanisms and data protection seals and marks in a register and shall make them publicly available by any appropriate means.

**Answer**

```json
{"id": "f08", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f09

**Question:** A company has offices in several EU countries. Which data protection authority takes the lead, and how do the others get a say in its decision?

- v2 note: Art. 56(1) lead authority; Art. 60(3)-(4) draft decision and objections
- expected articles (v2): GDPR:art:56, GDPR:art:60
- suggested type: `direct_fact`
- regulations: GDPR
- evidence `GDPR:art:56:1`: "the supervisory authority of the main establishment or of the single establishment of the controller or processor shall be competent to act as lead supervisory authority"
- evidence `GDPR:art:60:3`: "submit a draft decision to the other supervisory authorities concerned for their opinion and take due account of their views"

**Candidate units (18)**

`GDPR:art:56:1`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 1: Without prejudice to Article 55, the supervisory authority of the main establishment or of the single establishment of the controller or processor shall be competent to act as lead supervisory authority for the cross-border processing carried out by that controller or processor in accordance with the procedure provided in Article 60.

`GDPR:art:56:2`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 2: By derogation from paragraph 1, each supervisory authority shall be competent to handle a complaint lodged with it or a possible infringement of this Regulation, if the subject matter relates only to an establishment in its Member State or substantially affects data subjects only in its Member State.

`GDPR:art:56:3`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 3: In the cases referred to in paragraph 2 of this Article, the supervisory authority shall inform the lead supervisory authority without delay on that matter. Within a period of three weeks after being informed the lead supervisory authority shall decide whether or not it will handle the case in accordance with the procedure provided in Article 60, taking into account whether or not there is an establishment of the controller or processor in the Member State of which the supervisory authority informed it.

`GDPR:art:56:4`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 4: Where the lead supervisory authority decides to handle the case, the procedure provided in Article 60 shall apply. The supervisory authority which informed the lead supervisory authority may submit to the lead supervisory authority a draft for a decision. The lead supervisory authority shall take utmost account of that draft when preparing the draft decision referred to in Article 60(3).

`GDPR:art:56:5`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 5: Where the lead supervisory authority decides not to handle the case, the supervisory authority which informed the lead supervisory authority shall handle it according to Articles 61 and 62.

`GDPR:art:56:6`

> GDPR Article 56 Competence of the lead supervisory authority, paragraph 6: The lead supervisory authority shall be the sole interlocutor of the controller or processor for the cross-border processing carried out by that controller or processor.

`GDPR:art:60:1`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 1: The lead supervisory authority shall cooperate with the other supervisory authorities concerned in accordance with this Article in an endeavour to reach consensus. The lead supervisory authority and the supervisory authorities concerned shall exchange all relevant information with each other.

`GDPR:art:60:2`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 2: The lead supervisory authority may request at any time other supervisory authorities concerned to provide mutual assistance pursuant to Article 61 and may conduct joint operations pursuant to Article 62, in particular for carrying out investigations or for monitoring the implementation of a measure concerning a controller or processor established in another Member State.

`GDPR:art:60:3`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 3: The lead supervisory authority shall, without delay, communicate the relevant information on the matter to the other supervisory authorities concerned. It shall without delay submit a draft decision to the other supervisory authorities concerned for their opinion and take due account of their views.

`GDPR:art:60:4`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 4: Where any of the other supervisory authorities concerned within a period of four weeks after having been consulted in accordance with paragraph 3 of this Article, expresses a relevant and reasoned objection to the draft decision, the lead supervisory authority shall, if it does not follow the relevant and reasoned objection or is of the opinion that the objection is not relevant or reasoned, submit the matter to the consistency mechanism referred to in Article 63.

`GDPR:art:60:5`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 5: Where the lead supervisory authority intends to follow the relevant and reasoned objection made, it shall submit to the other supervisory authorities concerned a revised draft decision for their opinion. That revised draft decision shall be subject to the procedure referred to in paragraph 4 within a period of two weeks.

`GDPR:art:60:6`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 6: Where none of the other supervisory authorities concerned has objected to the draft decision submitted by the lead supervisory authority within the period referred to in paragraphs 4 and 5, the lead supervisory authority and the supervisory authorities concerned shall be deemed to be in agreement with that draft decision and shall be bound by it.

`GDPR:art:60:7`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 7: The lead supervisory authority shall adopt and notify the decision to the main establishment or single establishment of the controller or processor, as the case may be and inform the other supervisory authorities concerned and the Board of the decision in question, including a summary of the relevant facts and grounds. The supervisory authority with which a complaint has been lodged shall inform the complainant on the decision.

`GDPR:art:60:8`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 8: By derogation from paragraph 7, where a complaint is dismissed or rejected, the supervisory authority with which the complaint was lodged shall adopt the decision and notify it to the complainant and shall inform the controller thereof.

`GDPR:art:60:9`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 9: Where the lead supervisory authority and the supervisory authorities concerned agree to dismiss or reject parts of a complaint and to act on other parts of that complaint, a separate decision shall be adopted for each of those parts of the matter. The lead supervisory authority shall adopt the decision for the part concerning actions in relation to the controller, shall notify it to the main establishment or single establishment of the controller or processor on the territory of its Member State and shall inform the complainant thereof, while the supervisory authority of the complainant shall adopt the decision for the part concerning dismissal or rejection of that complaint, and shall notify it to that complainant and shall inform the controller or processor thereof.

`GDPR:art:60:10`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 10: After being notified of the decision of the lead supervisory authority pursuant to paragraphs 7 and 9, the controller or processor shall take the necessary measures to ensure compliance with the decision as regards processing activities in the context of all its establishments in the Union. The controller or processor shall notify the measures taken for complying with the decision to the lead supervisory authority, which shall inform the other supervisory authorities concerned.

`GDPR:art:60:11`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 11: Where, in exceptional circumstances, a supervisory authority concerned has reasons to consider that there is an urgent need to act in order to protect the interests of data subjects, the urgency procedure referred to in Article 66 shall apply.

`GDPR:art:60:12`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 12: The lead supervisory authority and the other supervisory authorities concerned shall supply the information required under this Article to each other by electronic means, using a standardised format.

**Answer**

```json
{"id": "f09", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f10

**Question:** If the Commission doubts that a GPAI provider follows the rules, can it ask for documents, have the model tested and get it taken off the market?

- v2 note: Art. 91 documents, Art. 92 evaluations (by the AI Office), Art. 93 measures including withdrawal
- expected articles (v2): AIA:art:91, AIA:art:92, AIA:art:93
- suggested type: `condition_or_exception`
- regulations: AIA
- evidence `AIA:art:91:1`: "The Commission may request the provider of the general-purpose AI model concerned to provide the documentation"
- evidence `AIA:art:92:1`: "may conduct evaluations of the general-purpose AI model concerned"
- evidence `AIA:art:93:1`: "restrict the making available on the market, withdraw or recall the model"

**Candidate units (15)**

`AIA:art:91:1`

> AIA Article 91 Power to request documentation and information, paragraph 1: The Commission may request the provider of the general-purpose AI model concerned to provide the documentation drawn up by the provider in accordance with Articles 53 and 55, or any additional information that is necessary for the purpose of assessing compliance of the provider with this Regulation.

`AIA:art:91:2`

> AIA Article 91 Power to request documentation and information, paragraph 2: Before sending the request for information, the AI Office may initiate a structured dialogue with the provider of the general-purpose AI model.

`AIA:art:91:3`

> AIA Article 91 Power to request documentation and information, paragraph 3: Upon a duly substantiated request from the scientific panel, the Commission may issue a request for information to a provider of a general-purpose AI model, where the access to information is necessary and proportionate for the fulfilment of the tasks of the scientific panel under Article 68(2).

`AIA:art:91:4`

> AIA Article 91 Power to request documentation and information, paragraph 4: The request for information shall state the legal basis and the purpose of the request, specify what information is required, set a period within which the information is to be provided, and indicate the fines provided for in Article 101 for supplying incorrect, incomplete or misleading information.

`AIA:art:91:5`

> AIA Article 91 Power to request documentation and information, paragraph 5: The provider of the general-purpose AI model concerned, or its representative shall supply the information requested. In the case of legal persons, companies or firms, or where the provider has no legal personality, the persons authorised to represent them by law or by their statutes, shall supply the information requested on behalf of the provider of the general-purpose AI model concerned. Lawyers duly authorised to act may supply information on behalf of their clients. The clients shall nevertheless remain fully responsible if the information supplied is incomplete, incorrect or misleading.

`AIA:art:92:1`

> AIA Article 92 Power to conduct evaluations, paragraph 1: The AI Office, after consulting the Board, may conduct evaluations of the general-purpose AI model concerned:
> (a) to assess compliance of the provider with obligations under this Regulation, where the information gathered pursuant to Article 91 is insufficient; or
> (b) to investigate systemic risks at Union level of general-purpose AI models with systemic risk, in particular following a qualified alert from the scientific panel in accordance with Article 90(1), point (a).

`AIA:art:92:2`

> AIA Article 92 Power to conduct evaluations, paragraph 2: The Commission may decide to appoint independent experts to carry out evaluations on its behalf, including from the scientific panel established pursuant to Article 68. Independent experts appointed for this task shall meet the criteria outlined in Article 68(2).

`AIA:art:92:3`

> AIA Article 92 Power to conduct evaluations, paragraph 3: For the purposes of paragraph 1, the Commission may request access to the general-purpose AI model concerned through APIs or further appropriate technical means and tools, including source code.

`AIA:art:92:4`

> AIA Article 92 Power to conduct evaluations, paragraph 4: The request for access shall state the legal basis, the purpose and reasons of the request and set the period within which the access is to be provided, and the fines provided for in Article 101 for failure to provide access.

`AIA:art:92:5`

> AIA Article 92 Power to conduct evaluations, paragraph 5: The providers of the general-purpose AI model concerned or its representative shall supply the information requested. In the case of legal persons, companies or firms, or where the provider has no legal personality, the persons authorised to represent them by law or by their statutes, shall provide the access requested on behalf of the provider of the general-purpose AI model concerned.

`AIA:art:92:6`

> AIA Article 92 Power to conduct evaluations, paragraph 6: The Commission shall adopt implementing acts setting out the detailed arrangements and the conditions for the evaluations, including the detailed arrangements for involving independent experts, and the procedure for the selection thereof. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 98(2).

`AIA:art:92:7`

> AIA Article 92 Power to conduct evaluations, paragraph 7: Prior to requesting access to the general-purpose AI model concerned, the AI Office may initiate a structured dialogue with the provider of the general-purpose AI model to gather more information on the internal testing of the model, internal safeguards for preventing systemic risks, and other internal procedures and measures the provider has taken to mitigate such risks.

`AIA:art:93:1`

> AIA Article 93 Power to request measures, paragraph 1: Where necessary and appropriate, the Commission may request providers to:
> (a) take appropriate measures to comply with the obligations set out in Articles 53 and 54;
> (b) implement mitigation measures, where the evaluation carried out in accordance with Article 92 has given rise to serious and substantiated concern of a systemic risk at Union level;
> (c) restrict the making available on the market, withdraw or recall the model.

`AIA:art:93:2`

> AIA Article 93 Power to request measures, paragraph 2: Before a measure is requested, the AI Office may initiate a structured dialogue with the provider of the general-purpose AI model.

`AIA:art:93:3`

> AIA Article 93 Power to request measures, paragraph 3: If, during the structured dialogue referred to in paragraph 2, the provider of the general-purpose AI model with systemic risk offers commitments to implement mitigation measures to address a systemic risk at Union level, the Commission may, by decision, make those commitments binding and declare that there are no further grounds for action.

**Answer**

```json
{"id": "f10", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f11

**Question:** Our high-risk AI system turns out to break the rules. What must we do, and what can the authority do if we fix nothing?

- v2 note: Art. 20(1) provider; Art. 79(5) authority
- expected articles (v2): AIA:art:20, AIA:art:79
- suggested type: `who_must_do_what`
- regulations: AIA
- evidence `AIA:art:20:1`: "shall immediately take the necessary corrective actions to bring that system into conformity, to withdraw it, to disable it, or to recall it"
- evidence `AIA:art:79:5`: "does not take adequate corrective action within the period referred to in paragraph 2, the market surveillance authority shall take all appropriate provisional measures"

**Candidate units (11)**

`AIA:art:20:1`

> AIA Article 20 Corrective actions and duty of information, paragraph 1: Providers of high-risk AI systems which consider or have reason to consider that a high-risk AI system that they have placed on the market or put into service is not in conformity with this Regulation shall immediately take the necessary corrective actions to bring that system into conformity, to withdraw it, to disable it, or to recall it, as appropriate. They shall inform the distributors of the high-risk AI system concerned and, where applicable, the deployers, the authorised representative and importers accordingly.

`AIA:art:20:2`

> AIA Article 20 Corrective actions and duty of information, paragraph 2: Where the high-risk AI system presents a risk within the meaning of Article 79(1) and the provider becomes aware of that risk, it shall immediately investigate the causes, in collaboration with the reporting deployer, where applicable, and inform the market surveillance authorities competent for the high-risk AI system concerned and, where applicable, the notified body that issued a certificate for that high-risk AI system in accordance with Article 44, in particular, of the nature of the non-compliance and of any relevant corrective action taken.

`AIA:art:79:1`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 1: AI systems presenting a risk shall be understood as a ‘product presenting a risk’ as defined in Article 3, point 19 of Regulation (EU) 2019/1020, in so far as they present risks to the health or safety, or to fundamental rights, of persons.

`AIA:art:79:2`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 2: Where the market surveillance authority of a Member State has sufficient reason to consider an AI system to present a risk as referred to in paragraph 1 of this Article, it shall carry out an evaluation of the AI system concerned in respect of its compliance with all the requirements and obligations laid down in this Regulation. Particular attention shall be given to AI systems presenting a risk to vulnerable groups. Where risks to fundamental rights are identified, the market surveillance authority shall also inform and fully cooperate with the relevant national public authorities or bodies referred to in Article 77(1). The relevant operators shall cooperate as necessary with the market surveillance authority and with the other national public authorities or bodies referred to in Article 77(1).
> Where, in the course of that evaluation, the market surveillance authority or, where applicable the market surveillance authority in cooperation with the national public authority referred to in Article 77(1), finds that the AI system does not comply with the requirements and obligations laid down in this Regulation, it shall without undue delay require the relevant operator to take all appropriate corrective actions to bring the AI system into compliance, to withdraw the AI system from the market, or to recall it within a period the market surveillance authority may prescribe, and in any event within the shorter of 15 working days, or as provided for in the relevant Union harmonisation legislation.
> The market surveillance authority shall inform the relevant notified body accordingly. Article 18 of Regulation (EU) 2019/1020 shall apply to the measures referred to in the second subparagraph of this paragraph.

`AIA:art:79:3`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 3: Where the market surveillance authority considers that the non-compliance is not restricted to its national territory, it shall inform the Commission and the other Member States without undue delay of the results of the evaluation and of the actions which it has required the operator to take.

`AIA:art:79:4`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 4: The operator shall ensure that all appropriate corrective action is taken in respect of all the AI systems concerned that it has made available on the Union market.

`AIA:art:79:5`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 5: Where the operator of an AI system does not take adequate corrective action within the period referred to in paragraph 2, the market surveillance authority shall take all appropriate provisional measures to prohibit or restrict the AI system’s being made available on its national market or put into service, to withdraw the product or the standalone AI system from that market or to recall it. That authority shall without undue delay notify the Commission and the other Member States of those measures.

`AIA:art:79:6`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 6: The notification referred to in paragraph 5 shall include all available details, in particular the information necessary for the identification of the non-compliant AI system, the origin of the AI system and the supply chain, the nature of the non-compliance alleged and the risk involved, the nature and duration of the national measures taken and the arguments put forward by the relevant operator. In particular, the market surveillance authorities shall indicate whether the non-compliance is due to one or more of the following:
> (a) non-compliance with the prohibition of the AI practices referred to in Article 5;
> (b) a failure of a high-risk AI system to meet requirements set out in Chapter III, Section 2;
> (c) shortcomings in the harmonised standards or common specifications referred to in Articles 40 and 41 conferring a presumption of conformity;
> (d) non-compliance with Article 50.

`AIA:art:79:7`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 7: The market surveillance authorities other than the market surveillance authority of the Member State initiating the procedure shall, without undue delay, inform the Commission and the other Member States of any measures adopted and of any additional information at their disposal relating to the non-compliance of the AI system concerned, and, in the event of disagreement with the notified national measure, of their objections.

`AIA:art:79:8`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 8: Where, within three months of receipt of the notification referred to in paragraph 5 of this Article, no objection has been raised by either a market surveillance authority of a Member State or by the Commission in respect of a provisional measure taken by a market surveillance authority of another Member State, that measure shall be deemed justified. This shall be without prejudice to the procedural rights of the concerned operator in accordance with Article 18 of Regulation (EU) 2019/1020. The three-month period referred to in this paragraph shall be reduced to 30 days in the event of non-compliance with the prohibition of the AI practices referred to in Article 5 of this Regulation.

`AIA:art:79:9`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 9: The market surveillance authorities shall ensure that appropriate restrictive measures are taken in respect of the product or the AI system concerned, such as withdrawal of the product or the AI system from their market, without undue delay.

**Answer**

```json
{"id": "f11", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f12

**Question:** What happens to our device certificate if we switch to another notified body, or if our notified body loses its designation?

- v2 note: Art. 58 voluntary change; Art. 46(7)-(9) designation withdrawn
- expected articles (v2): MDR:art:58, MDR:art:46
- suggested type: `direct_fact`
- regulations: MDR
- evidence `MDR:art:58:2`: "The outgoing notified body shall withdraw the certificates it has issued for the device concerned on the date on which they become invalid"
- evidence `MDR:art:46:9`: "where a designation has been withdrawn, the certificates shall remain valid for a period of nine months"

**Candidate units (11)**

`MDR:art:46:1`

> MDR Article 46 Changes to designations and notifications, paragraph 1: The authority responsible for notified bodies shall notify the Commission and the other Member States of any relevant changes to the designation of a notified body.
> The procedures described in Article 39 and in Article 42 shall apply to extensions of the scope of the designation.
> For changes to the designation other than extensions of its scope, the procedures laid down in the following paragraphs shall apply.

`MDR:art:46:2`

> MDR Article 46 Changes to designations and notifications, paragraph 2: The Commission shall immediately publish the amended notification in NANDO. The Commission shall immediately enter information on the changes to the designation of the notified body in the electronic system referred to in Article 57.

`MDR:art:46:3`

> MDR Article 46 Changes to designations and notifications, paragraph 3: Where a notified body decides to cease its conformity assessment activities it shall inform the authority responsible for notified bodies and the manufacturers concerned as soon as possible and in the case of a planned cessation one year before ceasing its activities. The certificates may remain valid for a temporary period of nine months after cessation of the notified body's activities on condition that another notified body has confirmed in writing that it will assume responsibilities for the devices covered by those certificates. The new notified body shall complete a full assessment of the devices affected by the end of that period before issuing new certificates for those devices. Where the notified body has ceased its activity, the authority responsible for notified bodies shall withdraw the designation.

`MDR:art:46:4`

> MDR Article 46 Changes to designations and notifications, paragraph 4: Where a authority responsible for notified bodies has ascertained that a notified body no longer meets the requirements set out in Annex VII, or that it is failing to fulfil its obligations or has not implemented the necessary corrective measures, the authority shall suspend, restrict, or fully or partially withdraw the designation, depending on the seriousness of the failure to meet those requirements or fulfil those obligations. A suspension shall not exceed a period of one year, renewable once for the same period.
> The authority responsible for notified bodies shall immediately inform the Commission and the other Member States of any suspension, restriction or withdrawal of a designation.

`MDR:art:46:5`

> MDR Article 46 Changes to designations and notifications, paragraph 5: Where its designation has been suspended, restricted, or fully or partially withdrawn, the notified body shall inform the manufacturers concerned at the latest within 10 days.

`MDR:art:46:6`

> MDR Article 46 Changes to designations and notifications, paragraph 6: In the event of restriction, suspension or withdrawal of a designation, the authority responsible for notified bodies shall take appropriate steps to ensure that the files of the notified body concerned are kept and make them available to authorities in other Member States responsible for notified bodies and to authorities responsible for market surveillance at their request.

`MDR:art:46:7`

> MDR Article 46 Changes to designations and notifications, paragraph 7: In the event of restriction, suspension or withdrawal of a designation, the authority responsible for notified bodies shall:
> (a) assess the impact on the certificates issued by the notified body;
> (b) submit a report on its findings to the Commission and the other Member States within three months of having notified the changes to the designation;
> (c) require the notified body to suspend or withdraw, within a reasonable period of time determined by the authority, any certificates which were unduly issued to ensure the safety of devices on the market;
> (d) enter into the electronic system referred to in Article 57 information in relation to certificates of which it has required their suspension or withdrawal;
> (e) inform the competent authority for medical devices of the Member State in which the manufacturer has its registered place of business through the electronic system referred to in Article 57 of the certificates for which it has required suspension or withdrawal. That competent authority shall take the appropriate measures, where necessary to avoid a potential risk to the health or safety of patients, users or others.

`MDR:art:46:8`

> MDR Article 46 Changes to designations and notifications, paragraph 8: With the exception of certificates unduly issued, and where a designation has been suspended or restricted, the certificates shall remain valid in the following circumstances:
> (a) the authority responsible for notified bodies has confirmed, within one month of the suspension or restriction, that there is no safety issue in relation to certificates affected by the suspension or restriction, and the authority responsible for notified bodies has outlined a timeline and actions anticipated to remedy the suspension or restriction; or
> (b) the authority responsible for notified bodies has confirmed that no certificates relevant to the suspension will be issued, amended or re-issued during the course of the suspension or restriction, and states whether the notified body has the capability of continuing to monitor and remain responsible for existing certificates issued for the period of the suspension or restriction. In the event that the authority responsible for notified bodies determines that the notified body does not have the capability to support existing certificates issued, the manufacturer shall provide, to the competent authority for medical devices of the Member State in which the manufacturer of the device covered by the certificate has its registered place of business, within three months of the suspension or restriction, a written confirmation that another qualified notified body is temporarily assuming the functions of the notified body to monitor and remain responsible for the certificates during the period of suspension or restriction.

`MDR:art:46:9`

> MDR Article 46 Changes to designations and notifications, paragraph 9: With the exception of certificates unduly issued, and where a designation has been withdrawn, the certificates shall remain valid for a period of nine months in the following circumstances:
> (a) where the competent authority for medical devices of the Member State in which the manufacturer of the device covered by the certificate has its registered place of business has confirmed that there is no safety issue associated with the devices in question; and
> (b) another notified body has confirmed in writing that it will assume immediate responsibilities for those devices and will have completed assessment of them within twelve months of the withdrawal of the designation.
> In the circumstances referred to in the first subparagraph, the competent authority for medical devices of the Member State in which the manufacturer of the device covered by the certificate has its place of business may extend the provisional validity of the certificates for further periods of three months, which altogether shall not exceed twelve months.
> The authority or the notified body assuming the functions of the notified body affected by the change of designation shall immediately inform the Commission, the other Member States and the other notified bodies thereof.

`MDR:art:58:1`

> MDR Article 58 Voluntary change of notified body, paragraph 1: In cases where a manufacturer terminates its contract with a notified body and enters into a contract with another notified body in respect of the conformity assessment of the same device, the detailed arrangements for the change of notified body shall be clearly defined in an agreement between the manufacturer, the incoming notified body and, where practicable the outgoing notified body. That agreement shall cover at least the following aspects:
> (a) the date on which the certificates issued by the outgoing notified body become invalid;
> (b) the date until which the identification number of the outgoing notified body may be indicated in the information supplied by the manufacturer, including any promotional material;
> (c) the transfer of documents, including confidentiality aspects and property rights;
> (d) the date after which the conformity assessment tasks of the outgoing notified body is assigned to the incoming notified body;
> (e) the last serial number or lot number for which the outgoing notified body is responsible.

`MDR:art:58:2`

> MDR Article 58 Voluntary change of notified body, paragraph 2: The outgoing notified body shall withdraw the certificates it has issued for the device concerned on the date on which they become invalid.

**Answer**

```json
{"id": "f12", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f13

**Question:** We hand our AI medical device's source code and trade secrets to the authorities. Must they keep them confidential under the AI Act and the MDR?

- v2 note: both acts protect trade secrets; the AI Act names source code
- expected articles (v2): AIA:art:78, MDR:art:109
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:78:1`: "the intellectual property rights and confidential business information or trade secrets of a natural or legal person, including source code"
- evidence `MDR:art:109:1`: "commercially confidential information and trade secrets of a natural or legal person, including intellectual property rights"

**Candidate units (9)**

`AIA:art:78:1`

> AIA Article 78 Confidentiality, paragraph 1: The Commission, market surveillance authorities and notified bodies and any other natural or legal person involved in the application of this Regulation shall, in accordance with Union or national law, respect the confidentiality of information and data obtained in carrying out their tasks and activities in such a manner as to protect, in particular:
> (a) the intellectual property rights and confidential business information or trade secrets of a natural or legal person, including source code, except in the cases referred to in Article 5 of Directive (EU) 2016/943 of the European Parliament and of the Council ;
> (b) the effective implementation of this Regulation, in particular for the purposes of inspections, investigations or audits;
> (c) public and national security interests;
> (d) the conduct of criminal or administrative proceedings;
> (e) information classified pursuant to Union or national law.

`AIA:art:78:2`

> AIA Article 78 Confidentiality, paragraph 2: The authorities involved in the application of this Regulation pursuant to paragraph 1 shall request only data that is strictly necessary for the assessment of the risk posed by AI systems and for the exercise of their powers in accordance with this Regulation and with Regulation (EU) 2019/1020. They shall put in place adequate and effective cybersecurity measures to protect the security and confidentiality of the information and data obtained, and shall delete the data collected as soon as it is no longer needed for the purpose for which it was obtained, in accordance with applicable Union or national law.

`AIA:art:78:3`

> AIA Article 78 Confidentiality, paragraph 3: Without prejudice to paragraphs 1 and 2, information exchanged on a confidential basis between the national competent authorities or between national competent authorities and the Commission shall not be disclosed without prior consultation of the originating national competent authority and the deployer when high-risk AI systems referred to in point 1, 6 or 7 of Annex III are used by law enforcement, border control, immigration or asylum authorities and when such disclosure would jeopardise public and national security interests. This exchange of information shall not cover sensitive operational data in relation to the activities of law enforcement, border control, immigration or asylum authorities.
> When the law enforcement, immigration or asylum authorities are providers of high-risk AI systems referred to in point 1, 6 or 7 of Annex III, the technical documentation referred to in Annex IV shall remain within the premises of those authorities. Those authorities shall ensure that the market surveillance authorities referred to in Article 74(8) and (9), as applicable, can, upon request, immediately access the documentation or obtain a copy thereof. Only staff of the market surveillance authority holding the appropriate level of security clearance shall be allowed to access that documentation or any copy thereof.

`AIA:art:78:4`

> AIA Article 78 Confidentiality, paragraph 4: Paragraphs 1, 2 and 3 shall not affect the rights or obligations of the Commission, Member States and their relevant authorities, as well as those of notified bodies, with regard to the exchange of information and the dissemination of warnings, including in the context of cross-border cooperation, nor shall they affect the obligations of the parties concerned to provide information under criminal law of the Member States.

`AIA:art:78:5`

> AIA Article 78 Confidentiality, paragraph 5: The Commission and Member States may exchange, where necessary and in accordance with relevant provisions of international and trade agreements, confidential information with regulatory authorities of third countries with which they have concluded bilateral or multilateral confidentiality arrangements guaranteeing an adequate level of confidentiality.

`MDR:art:109:1`

> MDR Article 109 Confidentiality, paragraph 1: Unless otherwise provided for in this Regulation and without prejudice to existing national provisions and practices in the Member States on confidentiality, all parties involved in the application of this Regulation shall respect the confidentiality of information and data obtained in carrying out their tasks in order to protect the following:
> (a) personal data, in accordance with Article 110;
> (b) commercially confidential information and trade secrets of a natural or legal person, including intellectual property rights; unless disclosure is in the public interest;
> (c) the effective implementation of this Regulation, in particular for the purpose of inspections, investigations or audits.

`MDR:art:109:2`

> MDR Article 109 Confidentiality, paragraph 2: Without prejudice to paragraph 1, information exchanged on a confidential basis between competent authorities and between competent authorities and the Commission shall not be disclosed without the prior agreement of the originating authority.

`MDR:art:109:3`

> MDR Article 109 Confidentiality, paragraph 3: Paragraphs 1 and 2 shall not affect the rights and obligations of the Commission, Member States and notified bodies with regard to exchange of information and the dissemination of warnings, nor the obligations of the persons concerned to provide information under criminal law.

`MDR:art:109:4`

> MDR Article 109 Confidentiality, paragraph 4: The Commission and Member States may exchange confidential information with regulatory authorities of third countries with which they have concluded bilateral or multilateral confidentiality arrangements.

**Answer**

```json
{"id": "f13", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f14

**Question:** Who may draw up a code of conduct under the AI Act and under the GDPR?

- v2 note: AI Act Art. 95(3) providers, deployers or their organisations; GDPR Art. 40(2) associations and other bodies
- expected articles (v2): AIA:art:95, GDPR:art:40
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:95:3`: "Codes of conduct may be drawn up by individual providers or deployers of AI systems or by organisations representing them or by both"
- evidence `GDPR:art:40:2`: "Associations and other bodies representing categories of controllers or processors may prepare codes of conduct"

**Candidate units (15)**

`AIA:art:95:1`

> AIA Article 95 Codes of conduct for voluntary application of specific requirements, paragraph 1: The AI Office and the Member States shall encourage and facilitate the drawing up of codes of conduct, including related governance mechanisms, intended to foster the voluntary application to AI systems, other than high-risk AI systems, of some or all of the requirements set out in Chapter III, Section 2 taking into account the available technical solutions and industry best practices allowing for the application of such requirements.

`AIA:art:95:2`

> AIA Article 95 Codes of conduct for voluntary application of specific requirements, paragraph 2: The AI Office and the Member States shall facilitate the drawing up of codes of conduct concerning the voluntary application, including by deployers, of specific requirements to all AI systems, on the basis of clear objectives and key performance indicators to measure the achievement of those objectives, including elements such as, but not limited to:
> (a) applicable elements provided for in Union ethical guidelines for trustworthy AI;
> (b) assessing and minimising the impact of AI systems on environmental sustainability, including as regards energy-efficient programming and techniques for the efficient design, training and use of AI;
> (c) promoting AI literacy, in particular that of persons dealing with the development, operation and use of AI;
> (d) facilitating an inclusive and diverse design of AI systems, including through the establishment of inclusive and diverse development teams and the promotion of stakeholders’ participation in that process;
> (e) assessing and preventing the negative impact of AI systems on vulnerable persons or groups of vulnerable persons, including as regards accessibility for persons with a disability, as well as on gender equality.

`AIA:art:95:3`

> AIA Article 95 Codes of conduct for voluntary application of specific requirements, paragraph 3: Codes of conduct may be drawn up by individual providers or deployers of AI systems or by organisations representing them or by both, including with the involvement of any interested stakeholders and their representative organisations, including civil society organisations and academia. Codes of conduct may cover one or more AI systems taking into account the similarity of the intended purpose of the relevant systems.

`AIA:art:95:4`

> AIA Article 95 Codes of conduct for voluntary application of specific requirements, paragraph 4: The AI Office and the Member States shall take into account the specific interests and needs of SMEs, including start-ups, when encouraging and facilitating the drawing up of codes of conduct.

`GDPR:art:40:1`

> GDPR Article 40 Codes of conduct, paragraph 1: The Member States, the supervisory authorities, the Board and the Commission shall encourage the drawing up of codes of conduct intended to contribute to the proper application of this Regulation, taking account of the specific features of the various processing sectors and the specific needs of micro, small and medium-sized enterprises.

`GDPR:art:40:2`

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

`GDPR:art:40:3`

> GDPR Article 40 Codes of conduct, paragraph 3: In addition to adherence by controllers or processors subject to this Regulation, codes of conduct approved pursuant to paragraph 5 of this Article and having general validity pursuant to paragraph 9 of this Article may also be adhered to by controllers or processors that are not subject to this Regulation pursuant to Article 3 in order to provide appropriate safeguards within the framework of personal data transfers to third countries or international organisations under the terms referred to in point (e) of Article 46(2). Such controllers or processors shall make binding and enforceable commitments, via contractual or other legally binding instruments, to apply those appropriate safeguards including with regard to the rights of data subjects.

`GDPR:art:40:4`

> GDPR Article 40 Codes of conduct, paragraph 4: A code of conduct referred to in paragraph 2 of this Article shall contain mechanisms which enable the body referred to in Article 41(1) to carry out the mandatory monitoring of compliance with its provisions by the controllers or processors which undertake to apply it, without prejudice to the tasks and powers of supervisory authorities competent pursuant to Article 55 or 56.

`GDPR:art:40:5`

> GDPR Article 40 Codes of conduct, paragraph 5: Associations and other bodies referred to in paragraph 2 of this Article which intend to prepare a code of conduct or to amend or extend an existing code shall submit the draft code, amendment or extension to the supervisory authority which is competent pursuant to Article 55. The supervisory authority shall provide an opinion on whether the draft code, amendment or extension complies with this Regulation and shall approve that draft code, amendment or extension if it finds that it provides sufficient appropriate safeguards.

`GDPR:art:40:6`

> GDPR Article 40 Codes of conduct, paragraph 6: Where the draft code, or amendment or extension is approved in accordance with paragraph 5, and where the code of conduct concerned does not relate to processing activities in several Member States, the supervisory authority shall register and publish the code.

`GDPR:art:40:7`

> GDPR Article 40 Codes of conduct, paragraph 7: Where a draft code of conduct relates to processing activities in several Member States, the supervisory authority which is competent pursuant to Article 55 shall, before approving the draft code, amendment or extension, submit it in the procedure referred to in Article 63 to the Board which shall provide an opinion on whether the draft code, amendment or extension complies with this Regulation or, in the situation referred to in paragraph 3 of this Article, provides appropriate safeguards.

`GDPR:art:40:8`

> GDPR Article 40 Codes of conduct, paragraph 8: Where the opinion referred to in paragraph 7 confirms that the draft code, amendment or extension complies with this Regulation, or, in the situation referred to in paragraph 3, provides appropriate safeguards, the Board shall submit its opinion to the Commission.

`GDPR:art:40:9`

> GDPR Article 40 Codes of conduct, paragraph 9: The Commission may, by way of implementing acts, decide that the approved code of conduct, amendment or extension submitted to it pursuant to paragraph 8 of this Article have general validity within the Union. Those implementing acts shall be adopted in accordance with the examination procedure set out in Article 93(2).

`GDPR:art:40:10`

> GDPR Article 40 Codes of conduct, paragraph 10: The Commission shall ensure appropriate publicity for the approved codes which have been decided as having general validity in accordance with paragraph 9.

`GDPR:art:40:11`

> GDPR Article 40 Codes of conduct, paragraph 11: The Board shall collate all approved codes of conduct, amendments and extensions in a register and shall make them publicly available by way of appropriate means.

**Answer**

```json
{"id": "f14", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f15

**Question:** If our product follows harmonised standards, is it presumed to meet the AI Act and the MDR?

- v2 note: presumption of conformity, as far as the standards cover the requirements
- expected articles (v2): AIA:art:40, MDR:art:8
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:40:1`: "shall be presumed to be in conformity with the requirements set out in Section 2 of this Chapter"
- evidence `MDR:art:8:1`: "shall be presumed to be in conformity with the requirements of this Regulation covered by those standards or parts thereof"

**Candidate units (5)**

`AIA:art:40:1`

> AIA Article 40 Harmonised standards and standardisation deliverables, paragraph 1: High-risk AI systems or general-purpose AI models which are in conformity with harmonised standards or parts thereof the references of which have been published in the Official Journal of the European Union in accordance with Regulation (EU) No 1025/2012 shall be presumed to be in conformity with the requirements set out in Section 2 of this Chapter or, as applicable, with the obligations set out in of Chapter V, Sections 2 and 3, of this Regulation, to the extent that those standards cover those requirements or obligations.

`AIA:art:40:2`

> AIA Article 40 Harmonised standards and standardisation deliverables, paragraph 2: In accordance with Article 10 of Regulation (EU) No 1025/2012, the Commission shall issue, without undue delay, standardisation requests covering all requirements set out in Section 2 of this Chapter and, as applicable, standardisation requests covering obligations set out in Chapter V, Sections 2 and 3, of this Regulation. The standardisation request shall also ask for deliverables on reporting and documentation processes to improve AI systems’ resource performance, such as reducing the high-risk AI system’s consumption of energy and of other resources during its lifecycle, and on the energy-efficient development of general-purpose AI models. When preparing a standardisation request, the Commission shall consult the Board and relevant stakeholders, including the advisory forum.
> When issuing a standardisation request to European standardisation organisations, the Commission shall specify that standards have to be clear, consistent, including with the standards developed in the various sectors for products covered by the existing Union harmonisation legislation listed in Annex I, and aiming to ensure that high-risk AI systems or general-purpose AI models placed on the market or put into service in the Union meet the relevant requirements or obligations laid down in this Regulation.
> The Commission shall request the European standardisation organisations to provide evidence of their best efforts to fulfil the objectives referred to in the first and the second subparagraph of this paragraph in accordance with Article 24 of Regulation (EU) No 1025/2012.

`AIA:art:40:3`

> AIA Article 40 Harmonised standards and standardisation deliverables, paragraph 3: The participants in the standardisation process shall seek to promote investment and innovation in AI, including through increasing legal certainty, as well as the competitiveness and growth of the Union market, to contribute to strengthening global cooperation on standardisation and taking into account existing international standards in the field of AI that are consistent with Union values, fundamental rights and interests, and to enhance multi-stakeholder governance ensuring a balanced representation of interests and the effective participation of all relevant stakeholders in accordance with Articles 5, 6, and 7 of Regulation (EU) No 1025/2012.

`MDR:art:8:1`

> MDR Article 8 Use of harmonised standards, paragraph 1: Devices that are in conformity with the relevant harmonised standards, or the relevant parts of those standards, the references of which have been published in the Official Journal of the European Union, shall be presumed to be in conformity with the requirements of this Regulation covered by those standards or parts thereof.
> The first subparagraph shall also apply to system or process requirements to be fulfilled in accordance with this Regulation by economic operators or sponsors, including those relating to quality management systems, risk management, post-market surveillance systems, clinical investigations, clinical evaluation or post-market clinical follow-up (‘PMCF’).
> References in this Regulation to harmonised standards shall be understood as meaning harmonised standards the references of which have been published in the Official Journal of the European Union.

`MDR:art:8:2`

> MDR Article 8 Use of harmonised standards, paragraph 2: References in this Regulation to harmonised standards shall also include the monographs of the European Pharmacopoeia adopted in accordance with the Convention on the Elaboration of a European Pharmacopoeia, in particular on surgical sutures and on interaction between medicinal products and materials used in devices containing such medicinal products, provided that references to those monographs have been published in the Official Journal of the European Union.

**Answer**

```json
{"id": "f15", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f16

**Question:** What must the instructions for use of an AI-based medical device say about how well it performs?

- v2 note: AI Act Art. 13(3)(b): accuracy and limits; MDR Annex I 23.4(e): performance characteristics
- expected articles (v2): AIA:art:13, MDR:anx:I
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:13:3`: "the characteristics, capabilities and limitations of performance of the high-risk AI system"
- evidence `MDR:anx:I:s24:p1`: "the performance characteristics of the device"

**Candidate units (36)**

`AIA:art:13:1`

> AIA Article 13 Transparency and provision of information to deployers, paragraph 1: High-risk AI systems shall be designed and developed in such a way as to ensure that their operation is sufficiently transparent to enable deployers to interpret a system’s output and use it appropriately. An appropriate type and degree of transparency shall be ensured with a view to achieving compliance with the relevant obligations of the provider and deployer set out in Section 3.

`AIA:art:13:2`

> AIA Article 13 Transparency and provision of information to deployers, paragraph 2: High-risk AI systems shall be accompanied by instructions for use in an appropriate digital format or otherwise that include concise, complete, correct and clear information that is relevant, accessible and comprehensible to deployers.

`AIA:art:13:3`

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

`MDR:anx:I:s1:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, CHAPTER I GENERAL REQUIREMENTS: 1. Devices shall achieve the performance intended by their manufacturer and shall be designed and manufactured in such a way that, during normal conditions of use, they are suitable for their intended purpose. They shall be safe and effective and shall not compromise the clinical condition or the safety of patients, or the safety and health of users or, where applicable, other persons, provided that any risks which may be associated with their use constitute acceptable risks when weighed against the benefits to the patient and are compatible with a high level of protection of health and safety, taking into account the generally acknowledged state of the art.
> 2. The requirement in this Annex to reduce risks as far as possible means the reduction of risks as far as possible without adversely affecting the benefit-risk ratio.
> 3. Manufacturers shall establish, implement, document and maintain a risk management system.
> Risk management shall be understood as a continuous iterative process throughout the entire lifecycle of a device, requiring regular systematic updating. In carrying out risk management manufacturers shall:
> (a) establish and document a risk management plan for each device;
> (b) identify and analyse the known and foreseeable hazards associated with each device;
> (c) estimate and evaluate the risks associated with, and occurring during, the intended use and during reasonably foreseeable misuse;
> (d) eliminate or control the risks referred to in point (c) in accordance with the requirements of Section 4;
> (e) evaluate the impact of information from the production phase and, in particular, from the post-market surveillance system, on hazards and the frequency of occurrence thereof, on estimates of their associated risks, as well as on the overall risk, benefit-risk ratio and risk acceptability; and
> (f) based on the evaluation of the impact of the information referred to in point (e), if necessary amend control measures in line with the requirements of Section 4.
> 4. Risk control measures adopted by manufacturers for the design and manufacture of the devices shall conform to safety principles, taking account of the generally acknowledged state of the art. To reduce risks, Manufacturers shall manage risks so that the residual risk associated with each hazard as well as the overall residual risk is judged acceptable. In selecting the most appropriate solutions, manufacturers shall, in the following order of priority:
> (a) eliminate or reduce risks as far as possible through safe design and manufacture;

`MDR:anx:I:s1:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, CHAPTER I GENERAL REQUIREMENTS: (b) where appropriate, take adequate protection measures, including alarms if necessary, in relation to risks that cannot be eliminated; and
> (c) provide information for safety (warnings/precautions/contra-indications) and, where appropriate, training to users.
> Manufacturers shall inform users of any residual risks.
> 5. In eliminating or reducing risks related to use error, the manufacturer shall:
> (a) reduce as far as possible the risks related to the ergonomic features of the device and the environment in which the device is intended to be used (design for patient safety), and
> (b) give consideration to the technical knowledge, experience, education, training and use environment, where applicable, and the medical and physical conditions of intended users (design for lay, professional, disabled or other users).
> 6. The characteristics and performance of a device shall not be adversely affected to such a degree that the health or safety of the patient or the user and, where applicable, of other persons are compromised during the lifetime of the device, as indicated by the manufacturer, when the device is subjected to the stresses which can occur during normal conditions of use and has been properly maintained in accordance with the manufacturer's instructions.
> 7. Devices shall be designed, manufactured and packaged in such a way that their characteristics and performance during their intended use are not adversely affected during transport and storage, for example, through fluctuations of temperature and humidity, taking account of the instructions and information provided by the manufacturer.
> 8. All known and foreseeable risks, and any undesirable side-effects, shall be minimised and be acceptable when weighed against the evaluated benefits to the patient and/or user arising from the achieved performance of the device during normal conditions of use.
> 9. For the devices referred to in Annex XVI, the general safety requirements set out in Sections 1 and 8 shall be understood to mean that the device, when used under the conditions and for the purposes intended, does not present a risk at all or presents a risk that is no more than the maximum acceptable risk related to the product's use which is consistent with a high level of protection for the safety and health of persons.

`MDR:anx:I:s2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, CHAPTER II REQUIREMENTS REGARDING DESIGN AND MANUFACTURE 10. Chemical, physical and biological properties: 10.1. Devices shall be designed and manufactured in such a way as to ensure that the characteristics and performance requirements referred to in Chapter I are fulfilled. Particular attention shall be paid to:
> (a) the choice of materials and substances used, particularly as regards toxicity and, where relevant, flammability;
> (b) the compatibility between the materials and substances used and biological tissues, cells and body fluids, taking account of the intended purpose of the device and, where relevant, absorption, distribution, metabolism and excretion;
> (c) the compatibility between the different parts of a device which consists of more than one implantable part;
> (d) the impact of processes on material properties;
> (e) where appropriate, the results of biophysical or modelling research the validity of which has been demonstrated beforehand;
> (f) the mechanical properties of the materials used, reflecting, where appropriate, matters such as strength, ductility, fracture resistance, wear resistance and fatigue resistance;
> (g) surface properties; and
> (h) the confirmation that the device meets any defined chemical and/or physical specifications.
> 10.2. Devices shall be designed, manufactured and packaged in such a way as to minimise the risk posed by contaminants and residues to patients, taking account of the intended purpose of the device, and to the persons involved in the transport, storage and use of the devices. Particular attention shall be paid to tissues exposed to those contaminants and residues and to the duration and frequency of exposure.
> 10.3. Devices shall be designed and manufactured in such a way that they can be used safely with the materials and substances, including gases, with which they enter into contact during their intended use; if the devices are intended to administer medicinal products they shall be designed and manufactured in such a way as to be compatible with the medicinal products concerned in accordance with the provisions and restrictions governing those medicinal products and that the performance of both the medicinal products and of the devices is maintained in accordance with their respective indications and intended use.

`MDR:anx:I:s3`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 10.4. Substances 10.4.1. Design and manufacture of devices: Devices shall be designed and manufactured in such a way as to reduce as far as possible the risks posed by substances or particles, including wear debris, degradation products and processing residues, that may be released from the device.
> Devices, or those parts thereof or those materials used therein that:
> — are invasive and come into direct contact with the human body,
> — (re)administer medicines, body liquids or other substances, including gases, to/from the body, or
> — transport or store such medicines, body fluids or substances, including gases, to be (re)administered to the body,
> shall only contain the following substances in a concentration that is above 0,1 % weight by weight (w/w) where justified pursuant to Section 10.4.2:
> (a) substances which are carcinogenic, mutagenic or toxic to reproduction (‘CMR’), of category 1A or 1B, in accordance with Part 3 of Annex VI to Regulation (EC) No 1272/2008 of the European Parliament and of the Council , or
> (b) substances having endocrine-disrupting properties for which there is scientific evidence of probable serious effects to human health and which are identified either in accordance with the procedure set out in Article 59 of Regulation (EC) No 1907/2006 of the European Parliament and of the Council or, once a delegated act has been adopted by the Commission pursuant to the first subparagraph of Article 5(3) of Regulation (EU) No 528/2012 of the European Parliament and the Council , in accordance with the criteria that are relevant to human health amongst the criteria established therein.

`MDR:anx:I:s4`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 10.4.2. Justification regarding the presence of CMR and/or endocrine-disrupting substances: The justification for the presence of such substances shall be based upon:
> (a) an analysis and estimation of potential patient or user exposure to the substance;
> (b) an analysis of possible alternative substances, materials or designs, including, where available, information about independent research, peer-reviewed studies, scientific opinions from relevant scientific committees and an analysis of the availability of such alternatives;
> (c) argumentation as to why possible substance and/ or material substitutes, if available, or design changes, if feasible, are inappropriate in relation to maintaining the functionality, performance and the benefit-risk ratios of the product; including taking into account if the intended use of such devices includes treatment of children or treatment of pregnant or breastfeeding women or treatment of other patient groups considered particularly vulnerable to such substances and/or materials; and
> (d) where applicable and available, the latest relevant scientific committee guidelines in accordance with Sections 10.4.3. and 10.4.4.

`MDR:anx:I:s5`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 10.4.3. Guidelines on phthalates: For the purposes of Section 10.4., the Commission shall, as soon as possible and by 26 May 2018, provide the relevant scientific committee with a mandate to prepare guidelines that shall be ready before 26 May 2020. The mandate for the committee shall encompass at least a benefit-risk assessment of the presence of phthalates which belong to either of the groups of substances referred to in points (a) and (b) of Section 10.4.1. The benefit-risk assessment shall take into account the intended purpose and context of the use of the device, as well as any available alternative substances and alternative materials, designs or medical treatments. When deemed appropriate on the basis of the latest scientific evidence, but at least every five years, the guidelines shall be updated.

`MDR:anx:I:s6`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 10.4.4. Guidelines on other CMR and endocrine-disrupting substances: Subsequently, the Commission shall mandate the relevant scientific committee to prepare guidelines as referred to in Section 10.4.3. also for other substances referred to in points (a) and (b) of Section 10.4.1., where appropriate.

`MDR:anx:I:s7`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 10.4.5. Labelling: Where devices, parts thereof or materials used therein as referred to in Section 10.4.1. contain substances referred to in points (a) or (b) of Section 10.4.1. in a concentration above 0,1 % weight by weight (w/w), the presence of those substances shall be labelled on the device itself and/or on the packaging for each unit or, where appropriate, on the sales packaging, with the list of such substances. If the intended use of such devices includes treatment of children or treatment of pregnant or breastfeeding women or treatment of other patient groups considered particularly vulnerable to such substances and/or materials, information on residual risks for those patient groups and, if applicable, on appropriate precautionary measures shall be given in the instructions for use.
> 10.5. Devices shall be designed and manufactured in such a way as to reduce as far as possible the risks posed by the unintentional ingress of substances into the device taking into account the device and the nature of the environment in which it is intended to be used.
> 10.6. Devices shall be designed and manufactured in such a way as to reduce as far as possible the risks linked to the size and the properties of particles which are or can be released into the patient's or user's body, unless they come into contact with intact skin only. Special attention shall be given to nanomaterials.

`MDR:anx:I:s8:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 11. Infection and microbial contamination: 11.1. Devices and their manufacturing processes shall be designed in such a way as to eliminate or to reduce as far as possible the risk of infection to patients, users and, where applicable, other persons. The design shall:
> (a) reduce as far as possible and appropriate the risks from unintended cuts and pricks, such as needle stick injuries,
> (b) allow easy and safe handling,
> (c) reduce as far as possible any microbial leakage from the device and/or microbial exposure during use, and
> (d) prevent microbial contamination of the device or its content such as specimens or fluids.
> 11.2. Where necessary devices shall be designed to facilitate their safe cleaning, disinfection, and/or re-sterilisation.
> 11.3. Devices labelled as having a specific microbial state shall be designed, manufactured and packaged to ensure that they remain in that state when placed on the market and remain so under the transport and storage conditions specified by the manufacturer.
> 11.4. Devices delivered in a sterile state shall be designed, manufactured and packaged in accordance with appropriate procedures, to ensure that they are sterile when placed on the market and that, unless the packaging which is intended to maintain their sterile condition is damaged, they remain sterile, under the transport and storage conditions specified by the manufacturer, until that packaging is opened at the point of use. It shall be ensured that the integrity of that packaging is clearly evident to the final user.
> 11.5. Devices labelled as sterile shall be processed, manufactured, packaged and, sterilised by means of appropriate, validated methods.
> 11.6. Devices intended to be sterilised shall be manufactured and packaged in appropriate and controlled conditions and facilities.
> 11.7. Packaging systems for non-sterile devices shall maintain the integrity and cleanliness of the product and, where the devices are to be sterilised prior to use, minimise the risk of microbial contamination; the packaging system shall be suitable taking account of the method of sterilisation indicated by the manufacturer.
> 11.8. The labelling of the device shall distinguish between identical or similar devices placed on the market in both a sterile and a non-sterile condition additional to the symbol used to indicate that devices are sterile.

`MDR:anx:I:s8:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 11. Infection and microbial contamination: 12. Devices incorporating a substance considered to be a medicinal product and devices that are composed of substances or of combinations of substances that are absorbed by or locally dispersed in the human body.
> 12.1. In the case of devices referred to in the first subparagraph of Article 1(8), the quality, safety and usefulness of the substance which, if used separately, would be considered to be a medicinal product within the meaning of point (2) of Article 1 of Directive 2001/83/EC, shall be verified by analogy with the methods specified in Annex I to Directive 2001/83/EC, as required by the applicable conformity assessment procedure under this Regulation.
> 12.2. Devices that are composed of substances or of combinations of substances that are intended to be introduced into the human body, and that are absorbed by or locally dispersed in the human body shall comply, where applicable and in a manner limited to the aspects not covered by this Regulation, with the relevant requirements laid down in Annex I to Directive 2001/83/EC for the evaluation of absorption, distribution, metabolism, excretion, local tolerance, toxicity, interaction with other devices, medicinal products or other substances and potential for adverse reactions, as required by the applicable conformity assessment procedure under this Regulation.

`MDR:anx:I:s9:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 13. Devices incorporating materials of biological origin: 13.1. For devices manufactured utilising derivatives of tissues or cells of human origin which are non-viable or are rendered non-viable covered by this Regulation in accordance with point (g) of Article 1(6), the following shall apply:
> (a) donation, procurement and testing of the tissues and cells shall be done in accordance with Directive 2004/23/EC;
> (b) processing, preservation and any other handling of those tissues and cells or their derivatives shall be carried out so as to provide safety for patients, users and, where applicable, other persons. In particular, safety with regard to viruses and other transmissible agents shall be addressed by appropriate methods of sourcing and by implementation of validated methods of elimination or inactivation in the course of the manufacturing process;
> (c) the traceability system for those devices shall be complementary and compatible with the traceability and data protection requirements laid down in Directive 2004/23/EC and in Directive 2002/98/EC.
> 13.2. For devices manufactured utilising tissues or cells of animal origin, or their derivatives, which are non-viable or rendered non-viable the following shall apply:
> (a) where feasible taking into account the animal species, tissues and cells of animal origin, or their derivatives, shall originate from animals that have been subjected to veterinary controls that are adapted to the intended use of the tissues. Information on the geographical origin of the animals shall be retained by manufacturers;
> (b) sourcing, processing, preservation, testing and handling of tissues, cells and substances of animal origin, or their derivatives, shall be carried out so as to provide safety for patients, users and, where applicable, other persons. In particular safety with regard to viruses and other transmissible agents shall be addressed by implementation of validated methods of elimination or viral inactivation in the course of the manufacturing process, except when the use of such methods would lead to unacceptable degradation compromising the clinical benefit of the device;
> (c) in the case of devices manufactured utilising tissues or cells of animal origin, or their derivatives, as referred to in Regulation (EU) No 722/2012 the particular requirements laid down in that Regulation shall apply.

`MDR:anx:I:s9:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 13. Devices incorporating materials of biological origin: 13.3. For devices manufactured utilising non-viable biological substances other than those referred to in Sections 13.1 and 13.2, the processing, preservation, testing and handling of those substances shall be carried out so as to provide safety for patients, users and, where applicable, other persons, including in the waste disposal chain. In particular, safety with regard to viruses and other transmissible agents shall be addressed by appropriate methods of sourcing and by implementation of validated methods of elimination or inactivation in the course of the manufacturing process.

`MDR:anx:I:s10:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 14. Construction of devices and interaction with their environment: 14.1. If the device is intended for use in combination with other devices or equipment the whole combination, including the connection system shall be safe and shall not impair the specified performance of the devices. Any restrictions on use applying to such combinations shall be indicated on the label and/or in the instructions for use. Connections which the user has to handle, such as fluid, gas transfer, electrical or mechanical coupling, shall be designed and constructed in such a way as to minimise all possible risks, such as misconnection.
> 14.2. Devices shall be designed and manufactured in such a way as to remove or reduce as far as possible:
> (a) the risk of injury, in connection with their physical features, including the volume/pressure ratio, dimensional and where appropriate ergonomic features;
> (b) risks connected with reasonably foreseeable external influences or environmental conditions, such as magnetic fields, external electrical and electromagnetic effects, electrostatic discharge, radiation associated with diagnostic or therapeutic procedures, pressure, humidity, temperature, variations in pressure and acceleration or radio signal interferences;
> (c) the risks associated with the use of the device when it comes into contact with materials, liquids, and substances, including gases, to which it is exposed during normal conditions of use;
> (d) the risks associated with the possible negative interaction between software and the IT environment within which it operates and interacts;
> (e) the risks of accidental ingress of substances into the device;
> (f) the risks of reciprocal interference with other devices normally used in the investigations or for the treatment given; and
> (g) risks arising where maintenance or calibration are not possible (as with implants), from ageing of materials used or loss of accuracy of any measuring or control mechanism.
> 14.3. Devices shall be designed and manufactured in such a way as to minimise the risks of fire or explosion during normal use and in single fault condition. Particular attention shall be paid to devices the intended use of which includes exposure to or use in association with flammable or explosive substances or substances which could cause combustion.
> 14.4. Devices shall be designed and manufactured in such a way that adjustment, calibration, and maintenance can be done safely and effectively.

`MDR:anx:I:s10:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 14. Construction of devices and interaction with their environment: 14.5. Devices that are intended to be operated together with other devices or products shall be designed and manufactured in such a way that the interoperability and compatibility are reliable and safe.
> 14.6 Any measurement, monitoring or display scale shall be designed and manufactured in line with ergonomic principles, taking account of the intended purpose, users and the environmental conditions in which the devices are intended to be used.
> 14.7. Devices shall be designed and manufactured in such a way as to facilitate their safe disposal and the safe disposal of related waste substances by the user, patient or other person. To that end, manufacturers shall identify and test procedures and measures as a result of which their devices can be safely disposed after use. Such procedures shall be described in the instructions for use.

`MDR:anx:I:s11`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 15. Devices with a diagnostic or measuring function: 15.1. Diagnostic devices and devices with a measuring function, shall be designed and manufactured in such a way as to provide sufficient accuracy, precision and stability for their intended purpose, based on appropriate scientific and technical methods. The limits of accuracy shall be indicated by the manufacturer.
> 15.2. The measurements made by devices with a measuring function shall be expressed in legal units conforming to the provisions of Council Directive 80/181/EEC .

`MDR:anx:I:s12`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 16. Protection against radiation 16.1. General: (a) Devices shall be designed, manufactured and packaged in such a way that exposure of patients, users and other persons to radiation is reduced as far as possible, and in a manner that is compatible with the intended purpose, whilst not restricting the application of appropriate specified levels for therapeutic and diagnostic purposes.
> (b) The operating instructions for devices emitting hazardous or potentially hazardous radiation shall contain detailed information as to the nature of the emitted radiation, the means of protecting the patient and the user, and on ways of avoiding misuse and of reducing the risks inherent to installation as far as possible and appropriate. Information regarding the acceptance and performance testing, the acceptance criteria, and the maintenance procedure shall also be specified.

`MDR:anx:I:s13`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 16.2. Intended radiation: (a) Where devices are designed to emit hazardous, or potentially hazardous, levels of ionizing and/or non-ionizing radiation necessary for a specific medical purpose the benefit of which is considered to outweigh the risks inherent to the emission, it shall be possible for the user to control the emissions. Such devices shall be designed and manufactured to ensure reproducibility of relevant variable parameters within an acceptable tolerance.
> (b) Where devices are intended to emit hazardous, or potentially hazardous, ionizing and/or non-ionizing radiation, they shall be fitted, where possible, with visual displays and/or audible warnings of such emissions.
> 16.3. Devices shall be designed and manufactured in such a way that exposure of patients, users and other persons to the emission of unintended, stray or scattered radiation is reduced as far as possible. Where possible and appropriate, methods shall be selected which reduce the exposure to radiation of patients, users and other persons who may be affected.

`MDR:anx:I:s14`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 16.4. Ionising radiation: (a) Devices intended to emit ionizing radiation shall be designed and manufactured taking into account the requirements of the Directive 2013/59/Euratom laying down basic safety standards for protection against the dangers arising from exposure to ionising radiation.
> (b) Devices intended to emit ionising radiation shall be designed and manufactured in such a way as to ensure that, where possible, taking into account the intended use, the quantity, geometry and quality of the radiation emitted can be varied and controlled, and, if possible, monitored during treatment.
> (c) Devices emitting ionising radiation intended for diagnostic radiology shall be designed and manufactured in such a way as to achieve an image and/or output quality that are appropriate to the intended medical purpose whilst minimising radiation exposure of the patient and user.
> (d) Devices that emit ionising radiation and are intended for therapeutic radiology shall be designed and manufactured in such a way as to enable reliable monitoring and control of the delivered dose, the beam type, energy and, where appropriate, the quality of radiation.

`MDR:anx:I:s15`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 17. Electronic programmable systems — devices that incorporate electronic programmable systems and software that are devices in themselves: 17.1. Devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, shall be designed to ensure repeatability, reliability and performance in line with their intended use. In the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks or impairment of performance.
> 17.2. For devices that incorporate software or for software that are devices in themselves, the software shall be developed and manufactured in accordance with the state of the art taking into account the principles of development life cycle, risk management, including information security, verification and validation.
> 17.3. Software referred to in this Section that is intended to be used in combination with mobile computing platforms shall be designed and manufactured taking into account the specific features of the mobile platform (e.g. size and contrast ratio of the screen) and the external factors related to their use (varying environment as regards level of light or noise).
> 17.4. Manufacturers shall set out minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

`MDR:anx:I:s16`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 18. Active devices and devices connected to them: 18.1. For non-implantable active devices, in the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks.
> 18.2. Devices where the safety of the patient depends on an internal power supply shall be equipped with a means of determining the state of the power supply and an appropriate warning or indication for when the capacity of the power supply becomes critical. If necessary, such warning or indication shall be given prior to the power supply becoming critical.
> 18.3. Devices where the safety of the patient depends on an external power supply shall include an alarm system to signal any power failure.
> 18.4. Devices intended to monitor one or more clinical parameters of a patient shall be equipped with appropriate alarm systems to alert the user of situations which could lead to death or severe deterioration of the patient's state of health.
> 18.5. Devices shall be designed and manufactured in such a way as to reduce as far as possible the risks of creating electromagnetic interference which could impair the operation of the device in question or other devices or equipment in the intended environment.
> 18.6. Devices shall be designed and manufactured in such a way as to provide a level of intrinsic immunity to electromagnetic interference such that is adequate to enable them to operate as intended.
> 18.7. Devices shall be designed and manufactured in such a way as to avoid, as far as possible, the risk of accidental electric shocks to the patient, user or any other person, both during normal use of the device and in the event of a single fault condition in the device, provided the device is installed and maintained as indicated by the manufacturer.
> 18.8. Devices shall be designed and manufactured in such a way as to protect, as far as possible, against unauthorised access that could hamper the device from functioning as intended.

`MDR:anx:I:s17`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 19. Particular requirements for active implantable devices: 19.1. Active implantable devices shall be designed and manufactured in such a way as to remove or minimize as far as possible:
> (a) risks connected with the use of energy sources with particular reference, where electricity is used, to insulation, leakage currents and overheating of the devices,
> (b) risks connected with medical treatment, in particular those resulting from the use of defibrillators or high-frequency surgical equipment, and
> (c) risks which may arise where maintenance and calibration are impossible, including:
> — excessive increase of leakage currents,
> — ageing of the materials used,
> — excess heat generated by the device,
> — decreased accuracy of any measuring or control mechanism.
> 19.2. Active implantable devices shall be designed and manufactured in such a way as to ensure
> — if applicable, the compatibility of the devices with the substances they are intended to administer, and
> — the reliability of the source of energy.
> 19.3. Active implantable devices and, if appropriate, their component parts shall be identifiable to allow any necessary measure to be taken following the discovery of a potential risk in connection with the devices or their component parts.
> 19.4. Active implantable devices shall bear a code by which they and their manufacturer can be unequivocally identified (particularly with regard to the type of device and its year of manufacture); it shall be possible to read this code, if necessary, without the need for a surgical operation.

`MDR:anx:I:s18`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 20. Protection against mechanical and thermal risks: 20.1. Devices shall be designed and manufactured in such a way as to protect patients and users against mechanical risks connected with, for example, resistance to movement, instability and moving parts.
> 20.2. Devices shall be designed and manufactured in such a way as to reduce to the lowest possible level the risks arising from vibration generated by the devices, taking account of technical progress and of the means available for limiting vibrations, particularly at source, unless the vibrations are part of the specified performance.
> 20.3. Devices shall be designed and manufactured in such a way as to reduce to the lowest possible level the risks arising from the noise emitted, taking account of technical progress and of the means available to reduce noise, particularly at source, unless the noise emitted is part of the specified performance.
> 20.4. Terminals and connectors to the electricity, gas or hydraulic and pneumatic energy supplies which the user or other person has to handle, shall be designed and constructed in such a way as to minimise all possible risks.
> 20.5. Errors likely to be made when fitting or refitting certain parts which could be a source of risk shall be made impossible by the design and construction of such parts or, failing this, by information given on the parts themselves and/or their housings.
> The same information shall be given on moving parts and/or their housings where the direction of movement needs to be known in order to avoid a risk.
> 20.6. Accessible parts of devices (excluding the parts or areas intended to supply heat or reach given temperatures) and their surroundings shall not attain potentially dangerous temperatures under normal conditions of use.

`MDR:anx:I:s19`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 21. Protection against the risks posed to the patient or user by devices supplying energy or substances: 21.1. Devices for supplying the patient with energy or substances shall be designed and constructed in such a way that the amount to be delivered can be set and maintained accurately enough to ensure the safety of the patient and of the user.
> 21.2. Devices shall be fitted with the means of preventing and/or indicating any inadequacies in the amount of energy delivered or substances delivered which could pose a danger. Devices shall incorporate suitable means to prevent, as far as possible, the accidental release of dangerous levels of energy or substances from an energy and/or substance source.
> 21.3. The function of the controls and indicators shall be clearly specified on the devices. Where a device bears instructions required for its operation or indicates operating or adjustment parameters by means of a visual system, such information shall be understandable to the user and, as appropriate, the patient.

`MDR:anx:I:s20`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 22. Protection against the risks posed by medical devices intended by the manufacturer for use by lay persons: 22.1. Devices for use by lay persons shall be designed and manufactured in such a way that they perform appropriately for their intended purpose taking into account the skills and the means available to lay persons and the influence resulting from variation that can be reasonably anticipated in the lay person's technique and environment. The information and instructions provided by the manufacturer shall be easy for the lay person to understand and apply.
> 22.2. Devices for use by lay persons shall be designed and manufactured in such a way as to:
> — ensure that the device can be used safely and accurately by the intended user at all stages of the procedure, if necessary after appropriate training and/or information,
> — reduce, as far as possible and appropriate, the risk from unintended cuts and pricks such as needle stick injuries, and
> — reduce as far as possible the risk of error by the intended user in the handling of the device and, if applicable, in the interpretation of the results.
> 22.3. Devices for use by lay persons shall, where appropriate, include a procedure by which the lay person:
> — can verify that, at the time of use, the device will perform as intended by the manufacturer, and
> — if applicable, is warned if the device has failed to provide a valid result.

`MDR:anx:I:s21:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, CHAPTER III REQUIREMENTS REGARDING THE INFORMATION SUPPLIED WITH THE DEVICE 23. Label and instructions for use 23.1. General requirements regarding the information supplied by the manufacturer: Each device shall be accompanied by the information needed to identify the device and its manufacturer, and by any safety and performance information relevant to the user, or any other person, as appropriate. Such information may appear on the device itself, on the packaging or in the instructions for use, and shall, if the manufacturer has a website, be made available and kept up to date on the website, taking into account the following:
> (a) The medium, format, content, legibility, and location of the label and instructions for use shall be appropriate to the particular device, its intended purpose and the technical knowledge, experience, education or training of the intended user(s). In particular, instructions for use shall be written in terms readily understood by the intended user and, where appropriate, supplemented with drawings and diagrams.
> (b) The information required on the label shall be provided on the device itself. If this is not practicable or appropriate, some or all of the information may appear on the packaging for each unit, and/or on the packaging of multiple devices.
> (c) Labels shall be provided in a human-readable format and may be supplemented by machine-readable information, such as radio-frequency identification (‘RFID’) or bar codes.
> (d) Instructions for use shall be provided together with devices. By way of exception, instructions for use shall not be required for class I and class IIa devices if such devices can be used safely without any such instructions and unless otherwise provided for elsewhere in this Section.
> (e) Where multiple devices are supplied to a single user and/or location, a single copy of the instructions for use may be provided if so agreed by the purchaser who in any case may request further copies to be provided free of charge.
> (f) Instructions for use may be provided to the user in non-paper format (e.g. electronic) to the extent, and only under the conditions, set out in Regulation (EU) No 207/2012 or in any subsequent implementing rules adopted pursuant to this Regulation.
> (g) Residual risks which are required to be communicated to the user and/or other person shall be included as limitations, contra-indications, precautions or warnings in the information supplied by the manufacturer.

`MDR:anx:I:s21:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, CHAPTER III REQUIREMENTS REGARDING THE INFORMATION SUPPLIED WITH THE DEVICE 23. Label and instructions for use 23.1. General requirements regarding the information supplied by the manufacturer: (h) Where appropriate, the information supplied by the manufacturer shall take the form of internationally recognised symbols. Any symbol or identification colour used shall conform to the harmonised standards or CS. In areas for which no harmonised standards or CS exist, the symbols and colours shall be described in the documentation supplied with the device.

`MDR:anx:I:s22:p1`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.2. Information on the label: The label shall bear all of the following particulars:
> (a) the name or trade name of the device;
> (b) the details strictly necessary for a user to identify the device, the contents of the packaging and, where it is not obvious for the user, the intended purpose of the device;
> (c) the name, registered trade name or registered trade mark of the manufacturer and the address of its registered place of business;
> (d) if the manufacturer has its registered place of business outside the Union, the name of the authorised representative and address of the registered place of business of the authorised representative;
> (e) where applicable, an indication that the device contains or incorporates:
> — a medicinal substance, including a human blood or plasma derivative, or
> — tissues or cells, or their derivatives, of human origin, or
> — tissues or cells of animal origin, or their derivatives, as referred to in Regulation (EU) No 722/2012;
> (f) where applicable, information labelled in accordance with Section 10.4.5.;
> (g) the lot number or the serial number of the device preceded by the words LOT NUMBER or SERIAL NUMBER or an equivalent symbol, as appropriate;
> (h) the UDI carrier referred to in Article 27(4) and Part C of Annex VII;
> (i) an unambiguous indication of t the time limit for using or implanting the device safely, expressed at least in terms of year and month, where this is relevant;
> (j) where there is no indication of the date until when it may be used safely, the date of manufacture. This date of manufacture may be included as part of the lot number or serial number, provided the date is clearly identifiable;
> (k) an indication of any special storage and/or handling condition that applies;
> (l) if the device is supplied sterile, an indication of its sterile state and the sterilisation method;
> (m) warnings or precautions to be taken that need to be brought to the immediate attention of the user of the device, and to any other person. This information may be kept to a minimum in which case more detailed information shall appear in the instructions for use, taking into account the intended users;
> (n) if the device is intended for single use, an indication of that fact. A manufacturer's indication of single use shall be consistent across the Union;

`MDR:anx:I:s22:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.2. Information on the label: (o) if the device is a single-use device that has been reprocessed, an indication of that fact, the number of reprocessing cycles already performed, and any limitation as regards the number of reprocessing cycles;
> (p) if the device is custom-made, the words ‘custom-made device’;
> (q) an indication that the device is a medical device. If the device is intended for clinical investigation only, the words ‘exclusively for clinical investigation’;
> (r) in the case of devices that are composed of substances or of combinations of substances that are intended to be introduced into the human body via a body orifice or applied to the skin and that are absorbed by or locally dispersed in the human body, the overall qualitative composition of the device and quantitative information on the main constituent or constituents responsible for achieving the principal intended action;
> (s) for active implantable devices, the serial number, and for other implantable devices, the serial number or the lot number.

`MDR:anx:I:s23`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.3. Information on the packaging which maintains the sterile condition of a device (‘sterile packaging’): The following particulars shall appear on the sterile packaging:
> (a) an indication permitting the sterile packaging to be recognised as such,
> (b) a declaration that the device is in a sterile condition,
> (c) the method of sterilisation,
> (d) the name and address of the manufacturer,
> (e) a description of the device,
> (f) if the device is intended for clinical investigations, the words ‘exclusively for clinical investigations’,
> (g) if the device is custom-made, the words ‘custom-made device’,
> (h) the month and year of manufacture,
> (i) an unambiguous indication of the time limit for using or implanting the device safely expressed at least in terms of year and month, and
> (j) an instruction to check the instructions for use for what to do if the sterile packaging is damaged or unintentionally opened before use.

`MDR:anx:I:s24:p1`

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

`MDR:anx:I:s24:p2`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.4. Information in the instructions for use: (m) if the device is supplied non-sterile with the intention that it is sterilised before use, the appropriate instructions for sterilisation;
> (n) if the device is reusable, information on the appropriate processes for allowing reuse, including cleaning, disinfection, packaging and, where appropriate, the validated method of re-sterilisation appropriate to the Member State or Member States in which the device has been placed on the market. Information shall be provided to identify when the device should no longer be reused, e.g. signs of material degradation or the maximum number of allowable reuses;
> (o) an indication, if appropriate, that a device can be reused only if it is reconditioned under the responsibility of the manufacturer to comply with the general safety and performance requirements;
> (p) if the device bears an indication that it is for single use, information on known characteristics and technical factors known to the manufacturer that could pose a risk if the device were to be re-used. This information shall be based on a specific section of the manufacturer's risk management documentation, where such characteristics and technical factors shall be addressed in detail. If in accordance with point (d) of Section 23.1. no instructions for use are required, this information shall be made available to the user upon request;
> (q) for devices intended for use together with other devices and/or general purpose equipment:
> — information to identify such devices or equipment, in order to obtain a safe combination, and/or
> — information on any known restrictions to combinations of devices and equipment;
> (r) if the device emits radiation for medical purposes:
> — detailed information as to the nature, type and where appropriate, the intensity and distribution of the emitted radiation,
> — the means of protecting the patient, user, or other person from unintended radiation during use of the device;
> (s) information that allows the user and/or patient to be informed of any warnings, precautions, contra-indications, measures to be taken and limitations of use regarding the device. That information shall, where relevant, allow the user to brief the patient about any warnings, precautions, contra-indications, measures to be taken and limitations of use regarding the device. The information shall cover, where appropriate:

`MDR:anx:I:s24:p3`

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

`MDR:anx:I:s24:p4`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.4. Information in the instructions for use: If in accordance with the point (d) of Section 23.1 no instructions for use are required, this information shall be made available to the user upon request;
> (w) for devices intended for use by lay persons, the circumstances in which the user should consult a healthcare professional;
> (x) for the devices covered by this Regulation pursuant to Article 1(2), information regarding the absence of a clinical benefit and the risks related to use of the device;
> (y) date of issue of the instructions for use or, if they have been revised, date of issue and identifier of the latest revision of the instructions for use;
> (z) a notice to the user and/or patient that any serious incident that has occurred in relation to the device should be reported to the manufacturer and the competent authority of the Member State in which the user and/or patient is established;
> (aa) information to be supplied to the patient with an implanted device in accordance with Article 18;
> (ab) for devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

**Answer**

```json
{"id": "f16", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f17

**Question:** I only use an AI app at home for private things. Do the AI Act and the GDPR put any duties on me?

- v2 note: AI Act Art. 2(10) and GDPR Art. 2(2)(c): no duties for purely personal use
- expected articles (v2): AIA:art:2, GDPR:art:2
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:2:10`: "does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity"
- evidence `GDPR:art:2:2`: "by a natural person in the course of a purely personal or household activity"

**Candidate units (16)**

`AIA:art:2:1`

> AIA Article 2 Scope, paragraph 1: This Regulation applies to:
> (a) providers placing on the market or putting into service AI systems or placing on the market general-purpose AI models in the Union, irrespective of whether those providers are established or located within the Union or in a third country;
> (b) deployers of AI systems that have their place of establishment or are located within the Union;
> (c) providers and deployers of AI systems that have their place of establishment or are located in a third country, where the output produced by the AI system is used in the Union;
> (d) importers and distributors of AI systems;
> (e) product manufacturers placing on the market or putting into service an AI system together with their product and under their own name or trademark;
> (f) authorised representatives of providers, which are not established in the Union;
> (g) affected persons that are located in the Union.

`AIA:art:2:2`

> AIA Article 2 Scope, paragraph 2: For AI systems classified as high-risk AI systems in accordance with Article 6(1) related to products covered by the Union harmonisation legislation listed in Section B of Annex I, only Article 6(1), Articles 102 to 109 and Article 112 apply. Article 57 applies only in so far as the requirements for high-risk AI systems under this Regulation have been integrated in that Union harmonisation legislation.

`AIA:art:2:3`

> AIA Article 2 Scope, paragraph 3: This Regulation does not apply to areas outside the scope of Union law, and shall not, in any event, affect the competences of the Member States concerning national security, regardless of the type of entity entrusted by the Member States with carrying out tasks in relation to those competences.
> This Regulation does not apply to AI systems where and in so far they are placed on the market, put into service, or used with or without modification exclusively for military, defence or national security purposes, regardless of the type of entity carrying out those activities.
> This Regulation does not apply to AI systems which are not placed on the market or put into service in the Union, where the output is used in the Union exclusively for military, defence or national security purposes, regardless of the type of entity carrying out those activities.

`AIA:art:2:4`

> AIA Article 2 Scope, paragraph 4: This Regulation applies neither to public authorities in a third country nor to international organisations falling within the scope of this Regulation pursuant to paragraph 1, where those authorities or organisations use AI systems in the framework of international cooperation or agreements for law enforcement and judicial cooperation with the Union or with one or more Member States, provided that such a third country or international organisation provides adequate safeguards with respect to the protection of fundamental rights and freedoms of individuals.

`AIA:art:2:5`

> AIA Article 2 Scope, paragraph 5: This Regulation shall not affect the application of the provisions on the liability of providers of intermediary services as set out in Chapter II of Regulation (EU) 2022/2065.

`AIA:art:2:6`

> AIA Article 2 Scope, paragraph 6: This Regulation does not apply to AI systems or AI models, including their output, specifically developed and put into service for the sole purpose of scientific research and development.

`AIA:art:2:7`

> AIA Article 2 Scope, paragraph 7: Union law on the protection of personal data, privacy and the confidentiality of communications applies to personal data processed in connection with the rights and obligations laid down in this Regulation. This Regulation shall not affect Regulation (EU) 2016/679 or (EU) 2018/1725, or Directive 2002/58/EC or (EU) 2016/680, without prejudice to Article 10(5) and Article 59 of this Regulation.

`AIA:art:2:8`

> AIA Article 2 Scope, paragraph 8: This Regulation does not apply to any research, testing or development activity regarding AI systems or AI models prior to their being placed on the market or put into service. Such activities shall be conducted in accordance with applicable Union law. Testing in real world conditions shall not be covered by that exclusion.

`AIA:art:2:9`

> AIA Article 2 Scope, paragraph 9: This Regulation is without prejudice to the rules laid down by other Union legal acts related to consumer protection and product safety.

`AIA:art:2:10`

> AIA Article 2 Scope, paragraph 10: This Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity.

`AIA:art:2:11`

> AIA Article 2 Scope, paragraph 11: This Regulation does not preclude the Union or Member States from maintaining or introducing laws, regulations or administrative provisions which are more favourable to workers in terms of protecting their rights in respect of the use of AI systems by employers, or from encouraging or allowing the application of collective agreements which are more favourable to workers.

`AIA:art:2:12`

> AIA Article 2 Scope, paragraph 12: This Regulation does not apply to AI systems released under free and open-source licences, unless they are placed on the market or put into service as high-risk AI systems or as an AI system that falls under Article 5 or 50.

`GDPR:art:2:1`

> GDPR Article 2 Material scope, paragraph 1: This Regulation applies to the processing of personal data wholly or partly by automated means and to the processing other than by automated means of personal data which form part of a filing system or are intended to form part of a filing system.

`GDPR:art:2:2`

> GDPR Article 2 Material scope, paragraph 2: This Regulation does not apply to the processing of personal data:
> (a) in the course of an activity which falls outside the scope of Union law;
> (b) by the Member States when carrying out activities which fall within the scope of Chapter 2 of Title V of the TEU;
> (c) by a natural person in the course of a purely personal or household activity;
> (d) by competent authorities for the purposes of the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including the safeguarding against and the prevention of threats to public security.

`GDPR:art:2:3`

> GDPR Article 2 Material scope, paragraph 3: For the processing of personal data by the Union institutions, bodies, offices and agencies, Regulation (EC) No 45/2001 applies. Regulation (EC) No 45/2001 and other Union legal acts applicable to such processing of personal data shall be adapted to the principles and rules of this Regulation in accordance with Article 98.

`GDPR:art:2:4`

> GDPR Article 2 Material scope, paragraph 4: This Regulation shall be without prejudice to the application of Directive 2000/31/EC, in particular of the liability rules of intermediary service providers in Articles 12 to 15 of that Directive.

**Answer**

```json
{"id": "f17", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f18

**Question:** Who sits on the European AI Board, and who sits on the EDPB?

- v2 note: AI Board: one representative per Member State; EDPB: head of one authority per Member State and the EDPS
- expected articles (v2): AIA:art:65, GDPR:art:68
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:65:2`: "The Board shall be composed of one representative per Member State"
- evidence `GDPR:art:68:3`: "the head of one supervisory authority of each Member State and of the European Data Protection Supervisor, or their respective representatives"

**Candidate units (14)**

`AIA:art:65:1`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 1: A European Artificial Intelligence Board (the ‘Board’) is hereby established.

`AIA:art:65:2`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 2: The Board shall be composed of one representative per Member State. The European Data Protection Supervisor shall participate as observer. The AI Office shall also attend the Board’s meetings, without taking part in the votes. Other national and Union authorities, bodies or experts may be invited to the meetings by the Board on a case by case basis, where the issues discussed are of relevance for them.

`AIA:art:65:3`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 3: Each representative shall be designated by their Member State for a period of three years, renewable once.

`AIA:art:65:4`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 4: Member States shall ensure that their representatives on the Board:
> (a) have the relevant competences and powers in their Member State so as to contribute actively to the achievement of the Board’s tasks referred to in Article 66;
> (b) are designated as a single contact point vis-à-vis the Board and, where appropriate, taking into account Member States’ needs, as a single contact point for stakeholders;
> (c) are empowered to facilitate consistency and coordination between national competent authorities in their Member State as regards the implementation of this Regulation, including through the collection of relevant data and information for the purpose of fulfilling their tasks on the Board.

`AIA:art:65:5`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 5: The designated representatives of the Member States shall adopt the Board’s rules of procedure by a two-thirds majority. The rules of procedure shall, in particular, lay down procedures for the selection process, the duration of the mandate of, and specifications of the tasks of, the Chair, detailed arrangements for voting, and the organisation of the Board’s activities and those of its sub-groups.

`AIA:art:65:6`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 6: The Board shall establish two standing sub-groups to provide a platform for cooperation and exchange among market surveillance authorities and notifying authorities about issues related to market surveillance and notified bodies respectively.
> The standing sub-group for market surveillance should act as the administrative cooperation group (ADCO) for this Regulation within the meaning of Article 30 of Regulation (EU) 2019/1020.
> The Board may establish other standing or temporary sub-groups as appropriate for the purpose of examining specific issues. Where appropriate, representatives of the advisory forum referred to in Article 67 may be invited to such sub-groups or to specific meetings of those subgroups as observers.

`AIA:art:65:7`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 7: The Board shall be organised and operated so as to safeguard the objectivity and impartiality of its activities.

`AIA:art:65:8`

> AIA Article 65 Establishment and structure of the European Artificial Intelligence Board, paragraph 8: The Board shall be chaired by one of the representatives of the Member States. The AI Office shall provide the secretariat for the Board, convene the meetings upon request of the Chair, and prepare the agenda in accordance with the tasks of the Board pursuant to this Regulation and its rules of procedure.

`GDPR:art:68:1`

> GDPR Article 68 European Data Protection Board, paragraph 1: The European Data Protection Board (the ‘Board’) is hereby established as a body of the Union and shall have legal personality.

`GDPR:art:68:2`

> GDPR Article 68 European Data Protection Board, paragraph 2: The Board shall be represented by its Chair.

`GDPR:art:68:3`

> GDPR Article 68 European Data Protection Board, paragraph 3: The Board shall be composed of the head of one supervisory authority of each Member State and of the European Data Protection Supervisor, or their respective representatives.

`GDPR:art:68:4`

> GDPR Article 68 European Data Protection Board, paragraph 4: Where in a Member State more than one supervisory authority is responsible for monitoring the application of the provisions pursuant to this Regulation, a joint representative shall be appointed in accordance with that Member State's law.

`GDPR:art:68:5`

> GDPR Article 68 European Data Protection Board, paragraph 5: The Commission shall have the right to participate in the activities and meetings of the Board without voting right. The Commission shall designate a representative. The Chair of the Board shall communicate to the Commission the activities of the Board.

`GDPR:art:68:6`

> GDPR Article 68 European Data Protection Board, paragraph 6: In the cases referred to in Article 65, the European Data Protection Supervisor shall have voting rights only on decisions which concern principles and rules applicable to the Union institutions, bodies, offices and agencies which correspond in substance to those of this Regulation.

**Answer**

```json
{"id": "f18", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f19

**Question:** Does a box that is already ticked count as my consent?

- v2 note: no; Recital 32
- expected articles (v2): GDPR:rct:32
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:rct:32`: "Silence, pre-ticked boxes or inactivity should not therefore constitute consent"

**Candidate units (1)**

`GDPR:rct:32`

> GDPR Recital 32: Consent should be given by a clear affirmative act establishing a freely given, specific, informed and unambiguous indication of the data subject's agreement to the processing of personal data relating to him or her, such as by a written statement, including by electronic means, or an oral statement. This could include ticking a box when visiting an internet website, choosing technical settings for information society services or another statement or conduct which clearly indicates in this context the data subject's acceptance of the proposed processing of his or her personal data. Silence, pre-ticked boxes or inactivity should not therefore constitute consent. Consent should cover all processing activities carried out for the same purpose or purposes. When the processing has multiple purposes, consent should be given for all of them. If the data subject's consent is to be given following a request by electronic means, the request must be clear, concise and not unnecessarily disruptive to the use of the service for which it is provided.

**Answer**

```json
{"id": "f19", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f20

**Question:** We give our AI tool away for free as open source but charge for technical support. Can we still use the AI Act's open-source exceptions?

- v2 note: no: monetised components, including through technical support, do not benefit (except between microenterprises)
- expected articles (v2): AIA:rct:103
- suggested type: `condition_or_exception`
- regulations: AIA
- evidence `AIA:rct:103`: "provided against a price or otherwise monetised, including through the provision of technical support or other services"

**Candidate units (1)**

`AIA:rct:103`

> AIA Recital 103: Free and open-source AI components covers the software and data, including models and general-purpose AI models, tools, services or processes of an AI system. Free and open-source AI components can be provided through different channels, including their development on open repositories. For the purposes of this Regulation, AI components that are provided against a price or otherwise monetised, including through the provision of technical support or other services, including through a software platform, related to the AI component, or the use of personal data for reasons other than exclusively for improving the security, compatibility or interoperability of the software, with the exception of transactions between microenterprises, should not benefit from the exceptions provided to free and open-source AI components. The fact of making AI components available through open repositories should not, in itself, constitute a monetisation.

**Answer**

```json
{"id": "f20", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## f21

**Question:** How does a researcher apply for a data permit to reuse patient records from several EU countries?

- v2 note: European Health Data Space Regulation (2025/327), not indexed. AI Act Recital 68 only mentions the data space
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "f21", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "European Health Data Space Regulation (2025/327), not indexed. AI Act Recital 68 only mentions the data space", "grep_check": [{"pattern": "data permit", "hits": 0}, {"pattern": "health data space", "hits": 1}, {"pattern": "2025/327", "hits": 0}]}
```

## f22

**Question:** What must a charity do to be registered as a data altruism organisation?

- v2 note: Data Governance Act (2022/868), not indexed. AI Act Recital 141 only cites its number
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "f22", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "Data Governance Act (2022/868), not indexed. AI Act Recital 141 only cites its number", "grep_check": [{"pattern": "altruism", "hits": 0}, {"pattern": "2022/868", "hits": 1}]}
```

## f23

**Question:** From what date must new industrial robots meet the EU's new Machinery Regulation?

- v2 note: Machinery Regulation (2023/1230), not indexed. The AI Act lists the older Directive 2006/42/EC in Annex I and gives no date for the new Regulation
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "f23", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "Machinery Regulation (2023/1230), not indexed. The AI Act lists the older Directive 2006/42/EC in Annex I and gives no date for the new Regulation", "grep_check": [{"pattern": "2023/1230", "hits": 0}, {"pattern": "2006/42", "hits": 3}, {"pattern": "machinery", "hits": 4}]}
```

## f24

**Question:** Which edition of EN 62304 does medical device software have to follow?

- v2 note: The MDR refers to harmonised standards in general and names no edition of EN 62304
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: MDR

**Answer**

```json
{"id": "f24", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "The MDR refers to harmonised standards in general and names no edition of EN 62304", "grep_check": [{"pattern": "62304", "hits": 0}, {"pattern": "EN ISO", "hits": 0}]}
```

## f25

**Question:** How many notified bodies are currently designated under the MDR?

- v2 note: The MDR says where the list is published, not how many bodies are designated today
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: MDR

**Answer**

```json
{"id": "f25", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "The MDR says where the list is published, not how many bodies are designated today", "grep_check": [{"pattern": "number of notified bodies", "hits": 1}, {"pattern": "list of notified bodies", "hits": 3}]}
```

## f26

**Question:** Will a German health insurer reimburse a CE-marked health app?

- v2 note: National health insurance law; a CE mark gives no right to reimbursement and the acts do not cover it
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "f26", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "National health insurance law; a CE mark gives no right to reimbursement and the acts do not cover it", "grep_check": [{"pattern": "reimburse", "hits": 2}, {"pattern": "health insur", "hits": 3}]}
```

## f27

**Question:** Who has to take back and recycle a hospital's old X-ray scanners free of charge?

- v2 note: WEEE Directive (2012/19), not indexed. The MDR covers the design for safe disposal, not take-back
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: MDR

**Answer**

```json
{"id": "f27", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "WEEE Directive (2012/19), not indexed. The MDR covers the design for safe disposal, not take-back", "grep_check": [{"pattern": "2012/19", "hits": 0}, {"pattern": "recycl", "hits": 0}, {"pattern": "take-back", "hits": 0}, {"pattern": "electronic equipment", "hits": 0}]}
```

## f28

**Question:** Which infections must donated blood be tested for before a transfusion?

- v2 note: Blood Directive (2002/98), not indexed. The MDR excludes human blood (Art. 1(6)) and names no tests
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: MDR

**Answer**

```json
{"id": "f28", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "Blood Directive (2002/98), not indexed. The MDR excludes human blood (Art. 1(6)) and names no tests", "grep_check": [{"pattern": "2002/98", "hits": 2}, {"pattern": "donated", "hits": 0}, {"pattern": "transfusion", "hits": 0}, {"pattern": "infections", "hits": 0}]}
```

## f29

**Question:** How many days of parental leave can a father take in Sweden?

- v2 note: Swedish family benefits law, off topic
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "f29", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "Swedish family benefits law, off topic", "grep_check": [{"pattern": "parental leave", "hits": 0}, {"pattern": "Sweden", "hits": 0}]}
```

## f30

**Question:** How fast may an electric scooter go in Berlin?

- v2 note: German road traffic law, off topic
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "f30", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "German road traffic law, off topic", "grep_check": [{"pattern": "scooter", "hits": 0}, {"pattern": "Berlin", "hits": 0}]}
```
