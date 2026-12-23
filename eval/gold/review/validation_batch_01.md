# Gold review: validation_batch_01 (25 questions)

Written by `python eval/gold/migrate.py draft`. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `validation_batch_01.answers.jsonl`, one JSON object per line. The candidate units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the chunks that have
the pattern at the start of a word, ignoring case.

## q02

**Question:** How long must the provider of a high-risk AI system hold on to its technical documentation?

- v2 note: AIA Art. 18(1): 10 years after the system is placed on the market or put into service
- expected articles (v2): AIA:art:18
- suggested type: `number_deadline_amount`
- regulations: AIA

**Candidate units (3)**

`AIA:art:18:1`

> AIA Article 18 Documentation keeping, paragraph 1: The provider shall, for a period ending 10 years after the high-risk AI system has been placed on the market or put into service, keep at the disposal of the national competent authorities:
> (a) the technical documentation referred to in Article 11;
> (b) the documentation concerning the quality management system referred to in Article 17;
> (c) the documentation concerning the changes approved by notified bodies, where applicable;
> (d) the decisions and other documents issued by the notified bodies, where applicable;
> (e) the EU declaration of conformity referred to in Article 47.

`AIA:art:18:2`

> AIA Article 18 Documentation keeping, paragraph 2: Each Member State shall determine conditions under which the documentation referred to in paragraph 1 remains at the disposal of the national competent authorities for the period indicated in that paragraph for the cases when a provider or its authorised representative established on its territory goes bankrupt or ceases its activity prior to the end of that period.

`AIA:art:18:3`

> AIA Article 18 Documentation keeping, paragraph 3: Providers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law shall maintain the technical documentation as part of the documentation kept under the relevant Union financial services law.

**Answer**

```json
{"id": "q02", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q04

**Question:** Do people have to be told that they are chatting with an AI and not a human?

- v2 note: AIA Art. 50(1): systems that interact directly with people must inform them, unless it is obvious
- expected articles (v2): AIA:art:50
- suggested type: `condition_or_exception`
- regulations: AIA

**Candidate units (7)**

`AIA:art:50:1`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 1: Providers shall ensure that AI systems intended to interact directly with natural persons are designed and developed in such a way that the natural persons concerned are informed that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and the context of use. This obligation shall not apply to AI systems authorised by law to detect, prevent, investigate or prosecute criminal offences, subject to appropriate safeguards for the rights and freedoms of third parties, unless those systems are available for the public to report a criminal offence.

`AIA:art:50:2`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 2: Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated. Providers shall ensure their technical solutions are effective, interoperable, robust and reliable as far as this is technically feasible, taking into account the specificities and limitations of various types of content, the costs of implementation and the generally acknowledged state of the art, as may be reflected in relevant technical standards. This obligation shall not apply to the extent the AI systems perform an assistive function for standard editing or do not substantially alter the input data provided by the deployer or the semantics thereof, or where authorised by law to detect, prevent, investigate or prosecute criminal offences.

`AIA:art:50:3`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 3: Deployers of an emotion recognition system or a biometric categorisation system shall inform the natural persons exposed thereto of the operation of the system, and shall process the personal data in accordance with Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680, as applicable. This obligation shall not apply to AI systems used for biometric categorisation and emotion recognition, which are permitted by law to detect, prevent or investigate criminal offences, subject to appropriate safeguards for the rights and freedoms of third parties, and in accordance with Union law.

`AIA:art:50:4`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 4: Deployers of an AI system that generates or manipulates image, audio or video content constituting a deep fake, shall disclose that the content has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offence. Where the content forms part of an evidently artistic, creative, satirical, fictional or analogous work or programme, the transparency obligations set out in this paragraph are limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work.
> Deployers of an AI system that generates or manipulates text which is published with the purpose of informing the public on matters of public interest shall disclose that the text has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offences or where the AI-generated content has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility for the publication of the content.

`AIA:art:50:5`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 5: The information referred to in paragraphs 1 to 4 shall be provided to the natural persons concerned in a clear and distinguishable manner at the latest at the time of the first interaction or exposure. The information shall conform to the applicable accessibility requirements.

`AIA:art:50:6`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 6: Paragraphs 1 to 4 shall not affect the requirements and obligations set out in Chapter III, and shall be without prejudice to other transparency obligations laid down in Union or national law for deployers of AI systems.

`AIA:art:50:7`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 7: The AI Office shall encourage and facilitate the drawing up of codes of practice at Union level to facilitate the effective implementation of the obligations regarding the detection and labelling of artificially generated or manipulated content. The Commission may adopt implementing acts to approve those codes of practice in accordance with the procedure laid down in Article 56 (6). If it deems the code is not adequate, the Commission may adopt an implementing act specifying common rules for the implementation of those obligations in accordance with the examination procedure laid down in Article 98(2).

**Answer**

```json
{"id": "q04", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q06

**Question:** How much time does a company have to tell the regulator after it gets hacked and customer data leaks?

- v2 note: GDPR Art. 33(1): without undue delay and, where feasible, not later than 72 hours after becoming aware of it
- expected articles (v2): GDPR:art:33
- suggested type: `number_deadline_amount`
- regulations: GDPR

**Candidate units (5)**

`GDPR:art:33:1`

> GDPR Article 33 Notification of a personal data breach to the supervisory authority, paragraph 1: In the case of a personal data breach, the controller shall without undue delay and, where feasible, not later than 72 hours after having become aware of it, notify the personal data breach to the supervisory authority competent in accordance with Article 55, unless the personal data breach is unlikely to result in a risk to the rights and freedoms of natural persons. Where the notification to the supervisory authority is not made within 72 hours, it shall be accompanied by reasons for the delay.

`GDPR:art:33:2`

> GDPR Article 33 Notification of a personal data breach to the supervisory authority, paragraph 2: The processor shall notify the controller without undue delay after becoming aware of a personal data breach.

`GDPR:art:33:3`

> GDPR Article 33 Notification of a personal data breach to the supervisory authority, paragraph 3: The notification referred to in paragraph 1 shall at least:
> (a) describe the nature of the personal data breach including where possible, the categories and approximate number of data subjects concerned and the categories and approximate number of personal data records concerned;
> (b) communicate the name and contact details of the data protection officer or other contact point where more information can be obtained;
> (c) describe the likely consequences of the personal data breach;
> (d) describe the measures taken or proposed to be taken by the controller to address the personal data breach, including, where appropriate, measures to mitigate its possible adverse effects.

`GDPR:art:33:4`

> GDPR Article 33 Notification of a personal data breach to the supervisory authority, paragraph 4: Where, and in so far as, it is not possible to provide the information at the same time, the information may be provided in phases without undue further delay.

`GDPR:art:33:5`

> GDPR Article 33 Notification of a personal data breach to the supervisory authority, paragraph 5: The controller shall document any personal data breaches, comprising the facts relating to the personal data breach, its effects and the remedial action taken. That documentation shall enable the supervisory authority to verify compliance with this Article.

**Answer**

```json
{"id": "q06", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q08

**Question:** At what age can a child agree to an online service using their data without a parent's consent?

- v2 note: GDPR Art. 8(1): 16 years; Member States may set a lower age, not below 13
- expected articles (v2): GDPR:art:8
- suggested type: `number_deadline_amount`
- regulations: GDPR

**Candidate units (3)**

`GDPR:art:8:1`

> GDPR Article 8 Conditions applicable to child's consent in relation to information society services, paragraph 1: Where point (a) of Article 6(1) applies, in relation to the offer of information society services directly to a child, the processing of the personal data of a child shall be lawful where the child is at least 16 years old. Where the child is below the age of 16 years, such processing shall be lawful only if and to the extent that consent is given or authorised by the holder of parental responsibility over the child.
> Member States may provide by law for a lower age for those purposes provided that such lower age is not below 13 years.

`GDPR:art:8:2`

> GDPR Article 8 Conditions applicable to child's consent in relation to information society services, paragraph 2: The controller shall make reasonable efforts to verify in such cases that consent is given or authorised by the holder of parental responsibility over the child, taking into consideration available technology.

`GDPR:art:8:3`

> GDPR Article 8 Conditions applicable to child's consent in relation to information society services, paragraph 3: Paragraph 1 shall not affect the general contract law of Member States such as the rules on the validity, formation or effect of a contract in relation to a child.

**Answer**

```json
{"id": "q08", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q10

**Question:** When does an organisation have to appoint a DPO?

- v2 note: GDPR Art. 37(1)(a)-(c): public authorities, large-scale regular monitoring, large-scale special-category data. The act never writes 'DPO'
- expected articles (v2): GDPR:art:37
- suggested type: `condition_or_exception`
- regulations: GDPR

**Candidate units (7)**

`GDPR:art:37:1`

> GDPR Article 37 Designation of the data protection officer, paragraph 1: The controller and the processor shall designate a data protection officer in any case where:
> (a) the processing is carried out by a public authority or body, except for courts acting in their judicial capacity;
> (b) the core activities of the controller or the processor consist of processing operations which, by virtue of their nature, their scope and/or their purposes, require regular and systematic monitoring of data subjects on a large scale; or
> (c) the core activities of the controller or the processor consist of processing on a large scale of special categories of data pursuant to Article 9 and personal data relating to criminal convictions and offences referred to in Article 10.

`GDPR:art:37:2`

> GDPR Article 37 Designation of the data protection officer, paragraph 2: A group of undertakings may appoint a single data protection officer provided that a data protection officer is easily accessible from each establishment.

`GDPR:art:37:3`

> GDPR Article 37 Designation of the data protection officer, paragraph 3: Where the controller or the processor is a public authority or body, a single data protection officer may be designated for several such authorities or bodies, taking account of their organisational structure and size.

`GDPR:art:37:4`

> GDPR Article 37 Designation of the data protection officer, paragraph 4: In cases other than those referred to in paragraph 1, the controller or processor or associations and other bodies representing categories of controllers or processors may or, where required by Union or Member State law shall, designate a data protection officer. The data protection officer may act for such associations and other bodies representing controllers or processors.

`GDPR:art:37:5`

> GDPR Article 37 Designation of the data protection officer, paragraph 5: The data protection officer shall be designated on the basis of professional qualities and, in particular, expert knowledge of data protection law and practices and the ability to fulfil the tasks referred to in Article 39.

`GDPR:art:37:6`

> GDPR Article 37 Designation of the data protection officer, paragraph 6: The data protection officer may be a staff member of the controller or processor, or fulfil the tasks on the basis of a service contract.

`GDPR:art:37:7`

> GDPR Article 37 Designation of the data protection officer, paragraph 7: The controller or the processor shall publish the contact details of the data protection officer and communicate them to the supervisory authority.

**Answer**

```json
{"id": "q10", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q12

**Question:** Who has to give a medical device its UDI, and when?

- v2 note: MDR Art. 27(3): the manufacturer assigns the UDI before placing the device on the market
- expected articles (v2): MDR:art:27
- suggested type: `who_must_do_what`
- regulations: MDR

**Candidate units (12)**

`MDR:art:27:1`

> MDR Article 27 Unique Device Identification system, paragraph 1: The Unique Device Identification system (‘UDI system’) described in Part C of Annex VI shall allow the identification and facilitate the traceability of devices, other than custom-made and investigational devices, and shall consist of the following:
> (a) production of a UDI that comprises the following:
> (i) a UDI device identifier (‘UDI-DI’) specific to a manufacturer and a device, providing access to the information laid down in Part B of Annex VI;
> (ii) a UDI production identifier (‘UDI-PI’) that identifies the unit of device production and if applicable the packaged devices, as specified in Part C of Annex VI;
> (b) placing of the UDI on the label of the device or on its packaging;
> (c) storage of the UDI by economic operators, health institutions and healthcare professionals, in accordance with the conditions laid down in paragraphs 8 and 9 of this Article respectively;
> (d) establishment of an electronic system for Unique Device Identification (‘UDI database’) in accordance with Article 28.

`MDR:art:27:2`

> MDR Article 27 Unique Device Identification system, paragraph 2: The Commission shall, by means of implementing acts, designate one or several entities to operate a system for assignment of UDIs pursuant to this Regulation (‘issuing entity’). That entity or those entities shall satisfy all of the following criteria:
> (a) the entity is an organisation with legal personality;
> (b) its system for the assignment of UDIs is adequate to identify a device throughout its distribution and use in accordance with the requirements of this Regulation;
> (c) its system for the assignment of UDIs conforms to the relevant international standards;
> (d) the entity gives access to its system for the assignment of UDIs to all interested users in accordance with a set of predetermined and transparent terms and conditions;
> (e) the entity undertakes to do the following:
> (i) operate its system for the assignment of UDIs for at least 10 years after its designation;
> (ii) make available to the Commission and to the Member States, upon request, information concerning its system for the assignment of UDIs;
> (iii) remain in compliance with the criteria for designation and the terms of designation.
> When designating issuing entities, the Commission shall endeavour to ensure that UDI carriers, as defined in Part C of Annex VI, are universally readable regardless of the system used by the issuing entity, with a view to minimising financial and administrative burdens for economic operators and health institutions.

`MDR:art:27:3`

> MDR Article 27 Unique Device Identification system, paragraph 3: Before placing a device, other than a custom-made device, on the market, the manufacturer shall assign to the device and, if applicable, to all higher levels of packaging, a UDI created in compliance with the rules of the issuing entity designated by the Commission in accordance with paragraph 2.
> Before a device, other than a custom-made or investigational device, is placed on the market the manufacturer shall ensure that the information referred to in Part B of Annex VI of the device in question are correctly submitted and transferred to the UDI database referred to in Article 28.

`MDR:art:27:4`

> MDR Article 27 Unique Device Identification system, paragraph 4: UDI carriers shall be placed on the label of the device and on all higher levels of packaging. Higher levels of packaging shall not be understood to include shipping containers.

`MDR:art:27:5`

> MDR Article 27 Unique Device Identification system, paragraph 5: The UDI shall be used for reporting serious incidents and field safety corrective actions in accordance with Article 87.

`MDR:art:27:6`

> MDR Article 27 Unique Device Identification system, paragraph 6: The Basic UDI-DI, as defined in Part C of Annex VI, of the device shall appear on the EU declaration of conformity referred to in Article 19.

`MDR:art:27:7`

> MDR Article 27 Unique Device Identification system, paragraph 7: As part of the technical documentation referred to in Annex II, the manufacturer shall keep up-to-date a list of all UDIs that it has assigned.

`MDR:art:27:8`

> MDR Article 27 Unique Device Identification system, paragraph 8: Economic operators shall store and keep, preferably by electronic means, the UDI of the devices which they have supplied or with which they have been supplied, if those devices belong to:
> — class III implantable devices;
> — the devices, categories or groups of devices determined by a measure referred to in point (a) of paragraph 11.

`MDR:art:27:9`

> MDR Article 27 Unique Device Identification system, paragraph 9: Health institutions shall store and keep preferably by electronic means the UDI of the devices which they have supplied or with which they have been supplied, if those devices belong to class III implantable devices.
> For devices other than class III implantable devices, Member States shall encourage, and may require, health institutions to store and keep, preferably by electronic means, the UDI of the devices with which they have been supplied.
> Member States shall encourage, and may require, healthcare professionals to store and keep preferably by electronic means, the UDI of the devices with which they have been supplied with.

`MDR:art:27:10`

> MDR Article 27 Unique Device Identification system, paragraph 10: The Commission is empowered to adopt delegated acts in accordance with Article 115:
> (a) amending the list of information set out in Part B of Annex VI in the light of technical progress; and
> (b) amending Annex VI in the light of international developments and technical progress in the field of Unique Device Identification.

`MDR:art:27:11`

> MDR Article 27 Unique Device Identification system, paragraph 11: The Commission may, by means of implementing acts, specify the detailed arrangements and the procedural aspects for the UDI system with a view to ensuring its harmonised application in relation to any of the following:
> (a) determining the devices, categories or groups of devices to which the obligation laid down in paragraph 8 is to apply;
> (b) specifying the data to be included in the UDI-PI of specific devices or device groups;
> The implementing acts referred to in the first subparagraph shall be adopted in accordance with the examination procedure referred to in Article 114(3).

`MDR:art:27:12`

> MDR Article 27 Unique Device Identification system, paragraph 12: When adopting the measures referred to in paragraph 11, the Commission shall take into account all of the following:
> (a) confidentiality and data protection as referred to in Articles 109 and 110 respectively;
> (b) the risk-based approach;
> (c) the cost-effectiveness of the measures;
> (d) the convergence of UDI systems developed at international level;
> (e) the need to avoid duplications in the UDI system;
> (f) the needs of the healthcare systems of the Member States, and where possible, compatibility with other medical device identification systems that are used by stakeholders.

**Answer**

```json
{"id": "q12", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q14

**Question:** How long is a notified body's certificate for a medical device valid?

- v2 note: MDR Art. 56(2): the period it indicates, at most five years, extendable by further periods of at most five years
- expected articles (v2): MDR:art:56
- suggested type: `number_deadline_amount`
- regulations: MDR

**Candidate units (6)**

`MDR:art:56:1`

> MDR Article 56 Certificates of conformity, paragraph 1: The certificates issued by the notified bodies in accordance with Annexes IX, X and XI shall be in an official Union language determined by the Member State in which the notified body is established or otherwise in an official Union language acceptable to the notified body. The minimum content of the certificates shall be as set out in Annex XII.

`MDR:art:56:2`

> MDR Article 56 Certificates of conformity, paragraph 2: The certificates shall be valid for the period they indicate, which shall not exceed five years. On application by the manufacturer, the validity of the certificate may be extended for further periods, each not exceeding five years, based on a re-assessment in accordance with the applicable conformity assessment procedures. Any supplement to a certificate shall remain valid as long as the certificate which it supplements is valid.

`MDR:art:56:3`

> MDR Article 56 Certificates of conformity, paragraph 3: Notified bodies may impose restrictions to the intended purpose of a device to certain groups of patients or require manufacturers to undertake specific PMCF studies pursuant to Part B of Annex XIV.

`MDR:art:56:4`

> MDR Article 56 Certificates of conformity, paragraph 4: Where a notified body finds that the requirements of this Regulation are no longer met by the manufacturer, it shall, taking account of the principle of proportionality, suspend or withdraw the certificate issued or impose any restrictions on it unless compliance with such requirements is ensured by appropriate corrective action taken by the manufacturer within an appropriate deadline set by the notified body. The notified body shall give the reasons for its decision.

`MDR:art:56:5`

> MDR Article 56 Certificates of conformity, paragraph 5: The notified body shall enter in the electronic system referred to in Article 57 any information regarding certificates issued, including amendments and supplements thereto, and regarding suspended, reinstated, withdrawn or refused certificates and restrictions imposed on certificates. Such information shall be accessible to the public.

`MDR:art:56:6`

> MDR Article 56 Certificates of conformity, paragraph 6: In the light of technical progress, the Commission is empowered to adopt delegated acts in accordance with Article 115 amending the minimum content of the certificates set out in Annex XII.

**Answer**

```json
{"id": "q14", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q16

**Question:** How do I find out whether my AI system counts as high-risk, and which use cases are on the list?

- v2 note: AIA Art. 6(1)-(3): classification rules and the exception; Annex III: the list of areas
- expected articles (v2): AIA:art:6, AIA:anx:III
- suggested type: `direct_fact`
- regulations: AIA

**Candidate units (11)**

`AIA:art:6:1`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 1: Irrespective of whether an AI system is placed on the market or put into service independently of the products referred to in points (a) and (b), that AI system shall be considered to be high-risk where both of the following conditions are fulfilled:
> (a) the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I;
> (b) the product whose safety component pursuant to point (a) is the AI system, or the AI system itself as a product, is required to undergo a third-party conformity assessment, with a view to the placing on the market or the putting into service of that product pursuant to the Union harmonisation legislation listed in Annex I.

`AIA:art:6:2`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 2: In addition to the high-risk AI systems referred to in paragraph 1, AI systems referred to in Annex III shall be considered to be high-risk.

`AIA:art:6:3`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 3: By derogation from paragraph 2, an AI system referred to in Annex III shall not be considered to be high-risk where it does not pose a significant risk of harm to the health, safety or fundamental rights of natural persons, including by not materially influencing the outcome of decision making.
> The first subparagraph shall apply where any of the following conditions is fulfilled:
> (a) the AI system is intended to perform a narrow procedural task;
> (b) the AI system is intended to improve the result of a previously completed human activity;
> (c) the AI system is intended to detect decision-making patterns or deviations from prior decision-making patterns and is not meant to replace or influence the previously completed human assessment, without proper human review; or
> (d) the AI system is intended to perform a preparatory task to an assessment relevant for the purposes of the use cases listed in Annex III.
> Notwithstanding the first subparagraph, an AI system referred to in Annex III shall always be considered to be high-risk where the AI system performs profiling of natural persons.

`AIA:art:6:4`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 4: A provider who considers that an AI system referred to in Annex III is not high-risk shall document its assessment before that system is placed on the market or put into service. Such provider shall be subject to the registration obligation set out in Article 49(2). Upon request of national competent authorities, the provider shall provide the documentation of the assessment.

`AIA:art:6:5`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 5: The Commission shall, after consulting the European Artificial Intelligence Board (the ‘Board’), and no later than 2 February 2026, provide guidelines specifying the practical implementation of this Article in line with Article 96 together with a comprehensive list of practical examples of use cases of AI systems that are high-risk and not high-risk.

`AIA:art:6:6`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 6: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend paragraph 3, second subparagraph, of this Article by adding new conditions to those laid down therein, or by modifying them, where there is concrete and reliable evidence of the existence of AI systems that fall under the scope of Annex III, but do not pose a significant risk of harm to the health, safety or fundamental rights of natural persons.

`AIA:art:6:7`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 7: The Commission shall adopt delegated acts in accordance with Article 97 in order to amend paragraph 3, second subparagraph, of this Article by deleting any of the conditions laid down therein, where there is concrete and reliable evidence that this is necessary to maintain the level of protection of health, safety and fundamental rights provided for by this Regulation.

`AIA:art:6:8`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 8: Any amendment to the conditions laid down in paragraph 3, second subparagraph, adopted in accordance with paragraphs 6 and 7 of this Article shall not decrease the overall level of protection of health, safety and fundamental rights provided for by this Regulation and shall ensure consistency with the delegated acts adopted pursuant to Article 7(1), and take account of market and technological developments.

`AIA:anx:III:p1`

> AIA Annex III High-risk AI systems referred to in Article 6(2): High-risk AI systems pursuant to Article 6(2) are the AI systems listed in any of the following areas:
> 1. Biometrics, in so far as their use is permitted under relevant Union or national law:
> (a) remote biometric identification systems.
> This shall not include AI systems intended to be used for biometric verification the sole purpose of which is to confirm that a specific natural person is the person he or she claims to be;
> (b) AI systems intended to be used for biometric categorisation, according to sensitive or protected attributes or characteristics based on the inference of those attributes or characteristics;
> (c) AI systems intended to be used for emotion recognition.
> 2. Critical infrastructure: AI systems intended to be used as safety components in the management and operation of critical digital infrastructure, road traffic, or in the supply of water, gas, heating or electricity.
> 3. Education and vocational training:
> (a) AI systems intended to be used to determine access or admission or to assign natural persons to educational and vocational training institutions at all levels;
> (b) AI systems intended to be used to evaluate learning outcomes, including when those outcomes are used to steer the learning process of natural persons in educational and vocational training institutions at all levels;
> (c) AI systems intended to be used for the purpose of assessing the appropriate level of education that an individual will receive or will be able to access, in the context of or within educational and vocational training institutions at all levels;
> (d) AI systems intended to be used for monitoring and detecting prohibited behaviour of students during tests in the context of or within educational and vocational training institutions at all levels.
> 4. Employment, workers’ management and access to self-employment:
> (a) AI systems intended to be used for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates;
> (b) AI systems intended to be used to make decisions affecting terms of work-related relationships, the promotion or termination of work-related contractual relationships, to allocate tasks based on individual behaviour or personal traits or characteristics or to monitor and evaluate the performance and behaviour of persons in such relationships.
> 5. Access to and enjoyment of essential private services and essential public services and benefits:

`AIA:anx:III:p2`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (a) AI systems intended to be used by public authorities or on behalf of public authorities to evaluate the eligibility of natural persons for essential public assistance benefits and services, including healthcare services, as well as to grant, reduce, revoke, or reclaim such benefits and services;
> (b) AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score, with the exception of AI systems used for the purpose of detecting financial fraud;
> (c) AI systems intended to be used for risk assessment and pricing in relation to natural persons in the case of life and health insurance;
> (d) AI systems intended to evaluate and classify emergency calls by natural persons or to be used to dispatch, or to establish priority in the dispatching of, emergency first response services, including by police, firefighters and medical aid, as well as of emergency healthcare patient triage systems.
> 6. Law enforcement, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies in support of law enforcement authorities or on their behalf to assess the risk of a natural person becoming the victim of criminal offences;
> (b) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities as polygraphs or similar tools;
> (c) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies, in support of law enforcement authorities to evaluate the reliability of evidence in the course of the investigation or prosecution of criminal offences;
> (d) AI systems intended to be used by law enforcement authorities or on their behalf or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for assessing the risk of a natural person offending or re-offending not solely on the basis of the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680, or to assess personality traits and characteristics or past criminal behaviour of natural persons or groups;

`AIA:anx:III:p3`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (e) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680 in the course of the detection, investigation or prosecution of criminal offences.
> 7. Migration, asylum and border control management, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies as polygraphs or similar tools;
> (b) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies to assess a risk, including a security risk, a risk of irregular migration, or a health risk, posed by a natural person who intends to enter or who has entered into the territory of a Member State;
> (c) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies to assist competent public authorities for the examination of applications for asylum, visa or residence permits and for associated complaints with regard to the eligibility of the natural persons applying for a status, including related assessments of the reliability of evidence;
> (d) AI systems intended to be used by or on behalf of competent public authorities, or by Union institutions, bodies, offices or agencies, in the context of migration, asylum or border control management, for the purpose of detecting, recognising or identifying natural persons, with the exception of the verification of travel documents.
> 8. Administration of justice and democratic processes:
> (a) AI systems intended to be used by a judicial authority or on their behalf to assist a judicial authority in researching and interpreting facts and the law and in applying the law to a concrete set of facts, or to be used in a similar way in alternative dispute resolution;
> (b) AI systems intended to be used for influencing the outcome of an election or referendum or the voting behaviour of natural persons in the exercise of their vote in elections or referenda. This does not include AI systems to the output of which natural persons are not directly exposed, such as tools used to organise, optimise or structure political campaigns from an administrative or logistical point of view.

**Answer**

```json
{"id": "q16", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q18

**Question:** What must a company tell me about how it uses my data, both when it collects the data from me and when it gets it from someone else?

- v2 note: GDPR Art. 13(1)-(2): data collected from the person; Art. 14(1)-(2): data obtained elsewhere, plus the source
- expected articles (v2): GDPR:art:13, GDPR:art:14
- suggested type: `direct_fact`
- regulations: GDPR

**Candidate units (9)**

`GDPR:art:13:1`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 1: Where personal data relating to a data subject are collected from the data subject, the controller shall, at the time when personal data are obtained, provide the data subject with all of the following information:
> (a) the identity and the contact details of the controller and, where applicable, of the controller's representative;
> (b) the contact details of the data protection officer, where applicable;
> (c) the purposes of the processing for which the personal data are intended as well as the legal basis for the processing;
> (d) where the processing is based on point (f) of Article 6(1), the legitimate interests pursued by the controller or by a third party;
> (e) the recipients or categories of recipients of the personal data, if any;
> (f) where applicable, the fact that the controller intends to transfer personal data to a third country or international organisation and the existence or absence of an adequacy decision by the Commission, or in the case of transfers referred to in Article 46 or 47, or the second subparagraph of Article 49(1), reference to the appropriate or suitable safeguards and the means by which to obtain a copy of them or where they have been made available.

`GDPR:art:13:2`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 2: In addition to the information referred to in paragraph 1, the controller shall, at the time when personal data are obtained, provide the data subject with the following further information necessary to ensure fair and transparent processing:
> (a) the period for which the personal data will be stored, or if that is not possible, the criteria used to determine that period;
> (b) the existence of the right to request from the controller access to and rectification or erasure of personal data or restriction of processing concerning the data subject or to object to processing as well as the right to data portability;
> (c) where the processing is based on point (a) of Article 6(1) or point (a) of Article 9(2), the existence of the right to withdraw consent at any time, without affecting the lawfulness of processing based on consent before its withdrawal;
> (d) the right to lodge a complaint with a supervisory authority;
> (e) whether the provision of personal data is a statutory or contractual requirement, or a requirement necessary to enter into a contract, as well as whether the data subject is obliged to provide the personal data and of the possible consequences of failure to provide such data;
> (f) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

`GDPR:art:13:3`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 3: Where the controller intends to further process the personal data for a purpose other than that for which the personal data were collected, the controller shall provide the data subject prior to that further processing with information on that other purpose and with any relevant further information as referred to in paragraph 2.

`GDPR:art:13:4`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 4: Paragraphs 1, 2 and 3 shall not apply where and insofar as the data subject already has the information.

`GDPR:art:14:1`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 1: Where personal data have not been obtained from the data subject, the controller shall provide the data subject with the following information:
> (a) the identity and the contact details of the controller and, where applicable, of the controller's representative;
> (b) the contact details of the data protection officer, where applicable;
> (c) the purposes of the processing for which the personal data are intended as well as the legal basis for the processing;
> (d) the categories of personal data concerned;
> (e) the recipients or categories of recipients of the personal data, if any;
> (f) where applicable, that the controller intends to transfer personal data to a recipient in a third country or international organisation and the existence or absence of an adequacy decision by the Commission, or in the case of transfers referred to in Article 46 or 47, or the second subparagraph of Article 49(1), reference to the appropriate or suitable safeguards and the means to obtain a copy of them or where they have been made available.

`GDPR:art:14:2`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 2: In addition to the information referred to in paragraph 1, the controller shall provide the data subject with the following information necessary to ensure fair and transparent processing in respect of the data subject:
> (a) the period for which the personal data will be stored, or if that is not possible, the criteria used to determine that period;
> (b) where the processing is based on point (f) of Article 6(1), the legitimate interests pursued by the controller or by a third party;
> (c) the existence of the right to request from the controller access to and rectification or erasure of personal data or restriction of processing concerning the data subject and to object to processing as well as the right to data portability;
> (d) where processing is based on point (a) of Article 6(1) or point (a) of Article 9(2), the existence of the right to withdraw consent at any time, without affecting the lawfulness of processing based on consent before its withdrawal;
> (e) the right to lodge a complaint with a supervisory authority;
> (f) from which source the personal data originate, and if applicable, whether it came from publicly accessible sources;
> (g) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

`GDPR:art:14:3`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 3: The controller shall provide the information referred to in paragraphs 1 and 2:
> (a) within a reasonable period after obtaining the personal data, but at the latest within one month, having regard to the specific circumstances in which the personal data are processed;
> (b) if the personal data are to be used for communication with the data subject, at the latest at the time of the first communication to that data subject; or
> (c) if a disclosure to another recipient is envisaged, at the latest when the personal data are first disclosed.

`GDPR:art:14:4`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 4: Where the controller intends to further process the personal data for a purpose other than that for which the personal data were obtained, the controller shall provide the data subject prior to that further processing with information on that other purpose and with any relevant further information as referred to in paragraph 2.

`GDPR:art:14:5`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 5: Paragraphs 1 to 4 shall not apply where and insofar as:
> (a) the data subject already has the information;
> (b) the provision of such information proves impossible or would involve a disproportionate effort, in particular for processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, subject to the conditions and safeguards referred to in Article 89(1) or in so far as the obligation referred to in paragraph 1 of this Article is likely to render impossible or seriously impair the achievement of the objectives of that processing. In such cases the controller shall take appropriate measures to protect the data subject's rights and freedoms and legitimate interests, including making the information publicly available;
> (c) obtaining or disclosure is expressly laid down by Union or Member State law to which the controller is subject and which provides appropriate measures to protect the data subject's legitimate interests; or
> (d) where the personal data must remain confidential subject to an obligation of professional secrecy regulated by Union or Member State law, including a statutory obligation of secrecy.

**Answer**

```json
{"id": "q18", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q20

**Question:** When do I have to assess the risks of a processing operation before starting it, and when do I have to ask the regulator first?

- v2 note: GDPR Art. 35(1),(3): when an impact assessment is required; Art. 36(1): prior consultation when high risk remains
- expected articles (v2): GDPR:art:35, GDPR:art:36
- suggested type: `condition_or_exception`
- regulations: GDPR

**Candidate units (16)**

`GDPR:art:35:1`

> GDPR Article 35 Data protection impact assessment, paragraph 1: Where a type of processing in particular using new technologies, and taking into account the nature, scope, context and purposes of the processing, is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall, prior to the processing, carry out an assessment of the impact of the envisaged processing operations on the protection of personal data. A single assessment may address a set of similar processing operations that present similar high risks.

`GDPR:art:35:2`

> GDPR Article 35 Data protection impact assessment, paragraph 2: The controller shall seek the advice of the data protection officer, where designated, when carrying out a data protection impact assessment.

`GDPR:art:35:3`

> GDPR Article 35 Data protection impact assessment, paragraph 3: A data protection impact assessment referred to in paragraph 1 shall in particular be required in the case of:
> (a) a systematic and extensive evaluation of personal aspects relating to natural persons which is based on automated processing, including profiling, and on which decisions are based that produce legal effects concerning the natural person or similarly significantly affect the natural person;
> (b) processing on a large scale of special categories of data referred to in Article 9(1), or of personal data relating to criminal convictions and offences referred to in Article 10; or
> (c) a systematic monitoring of a publicly accessible area on a large scale.

`GDPR:art:35:4`

> GDPR Article 35 Data protection impact assessment, paragraph 4: The supervisory authority shall establish and make public a list of the kind of processing operations which are subject to the requirement for a data protection impact assessment pursuant to paragraph 1. The supervisory authority shall communicate those lists to the Board referred to in Article 68.

`GDPR:art:35:5`

> GDPR Article 35 Data protection impact assessment, paragraph 5: The supervisory authority may also establish and make public a list of the kind of processing operations for which no data protection impact assessment is required. The supervisory authority shall communicate those lists to the Board.

`GDPR:art:35:6`

> GDPR Article 35 Data protection impact assessment, paragraph 6: Prior to the adoption of the lists referred to in paragraphs 4 and 5, the competent supervisory authority shall apply the consistency mechanism referred to in Article 63 where such lists involve processing activities which are related to the offering of goods or services to data subjects or to the monitoring of their behaviour in several Member States, or may substantially affect the free movement of personal data within the Union.

`GDPR:art:35:7`

> GDPR Article 35 Data protection impact assessment, paragraph 7: The assessment shall contain at least:
> (a) a systematic description of the envisaged processing operations and the purposes of the processing, including, where applicable, the legitimate interest pursued by the controller;
> (b) an assessment of the necessity and proportionality of the processing operations in relation to the purposes;
> (c) an assessment of the risks to the rights and freedoms of data subjects referred to in paragraph 1; and
> (d) the measures envisaged to address the risks, including safeguards, security measures and mechanisms to ensure the protection of personal data and to demonstrate compliance with this Regulation taking into account the rights and legitimate interests of data subjects and other persons concerned.

`GDPR:art:35:8`

> GDPR Article 35 Data protection impact assessment, paragraph 8: Compliance with approved codes of conduct referred to in Article 40 by the relevant controllers or processors shall be taken into due account in assessing the impact of the processing operations performed by such controllers or processors, in particular for the purposes of a data protection impact assessment.

`GDPR:art:35:9`

> GDPR Article 35 Data protection impact assessment, paragraph 9: Where appropriate, the controller shall seek the views of data subjects or their representatives on the intended processing, without prejudice to the protection of commercial or public interests or the security of processing operations.

`GDPR:art:35:10`

> GDPR Article 35 Data protection impact assessment, paragraph 10: Where processing pursuant to point (c) or (e) of Article 6(1) has a legal basis in Union law or in the law of the Member State to which the controller is subject, that law regulates the specific processing operation or set of operations in question, and a data protection impact assessment has already been carried out as part of a general impact assessment in the context of the adoption of that legal basis, paragraphs 1 to 7 shall not apply unless Member States deem it to be necessary to carry out such an assessment prior to processing activities.

`GDPR:art:35:11`

> GDPR Article 35 Data protection impact assessment, paragraph 11: Where necessary, the controller shall carry out a review to assess if processing is performed in accordance with the data protection impact assessment at least when there is a change of the risk represented by processing operations.

`GDPR:art:36:1`

> GDPR Article 36 Prior consultation, paragraph 1: The controller shall consult the supervisory authority prior to processing where a data protection impact assessment under Article 35 indicates that the processing would result in a high risk in the absence of measures taken by the controller to mitigate the risk.

`GDPR:art:36:2`

> GDPR Article 36 Prior consultation, paragraph 2: Where the supervisory authority is of the opinion that the intended processing referred to in paragraph 1 would infringe this Regulation, in particular where the controller has insufficiently identified or mitigated the risk, the supervisory authority shall, within period of up to eight weeks of receipt of the request for consultation, provide written advice to the controller and, where applicable to the processor, and may use any of its powers referred to in Article 58. That period may be extended by six weeks, taking into account the complexity of the intended processing. The supervisory authority shall inform the controller and, where applicable, the processor, of any such extension within one month of receipt of the request for consultation together with the reasons for the delay. Those periods may be suspended until the supervisory authority has obtained information it has requested for the purposes of the consultation.

`GDPR:art:36:3`

> GDPR Article 36 Prior consultation, paragraph 3: When consulting the supervisory authority pursuant to paragraph 1, the controller shall provide the supervisory authority with:
> (a) where applicable, the respective responsibilities of the controller, joint controllers and processors involved in the processing, in particular for processing within a group of undertakings;
> (b) the purposes and means of the intended processing;
> (c) the measures and safeguards provided to protect the rights and freedoms of data subjects pursuant to this Regulation;
> (d) where applicable, the contact details of the data protection officer;
> (e) the data protection impact assessment provided for in Article 35; and
> (f) any other information requested by the supervisory authority.

`GDPR:art:36:4`

> GDPR Article 36 Prior consultation, paragraph 4: Member States shall consult the supervisory authority during the preparation of a proposal for a legislative measure to be adopted by a national parliament, or of a regulatory measure based on such a legislative measure, which relates to processing.

`GDPR:art:36:5`

> GDPR Article 36 Prior consultation, paragraph 5: Notwithstanding paragraph 1, Member State law may require controllers to consult with, and obtain prior authorisation from, the supervisory authority in relation to processing by a controller for the performance of a task carried out by the controller in the public interest, including processing in relation to social protection and public health.

**Answer**

```json
{"id": "q20", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q22

**Question:** What do importers and distributors of medical devices need to check before selling a device?

- v2 note: MDR Art. 13(2): importer checks; Art. 14(2): distributor checks
- expected articles (v2): MDR:art:13, MDR:art:14
- suggested type: `who_must_do_what`
- regulations: MDR

**Candidate units (16)**

`MDR:art:13:1`

> MDR Article 13 General obligations of importers, paragraph 1: Importers shall place on the Union market only devices that are in conformity with this Regulation.

`MDR:art:13:2`

> MDR Article 13 General obligations of importers, paragraph 2: In order to place a device on the market, importers shall verify that:
> (a) the device has been CE marked and that the EU declaration of conformity of the device has been drawn up;
> (b) a manufacturer is identified and that an authorised representative in accordance with Article 11 has been designated by the manufacturer;
> (c) the device is labelled in accordance with this Regulation and accompanied by the required instructions for use;
> (d) where applicable, a UDI has been assigned by the manufacturer in accordance with Article 27.
> Where an importer considers or has reason to believe that a device is not in conformity with the requirements of this Regulation, it shall not place the device on the market until it has been brought into conformity and shall inform the manufacturer and the manufacturer's authorised representative. Where the importer considers or has reason to believe that the device presents a serious risk or is a falsified device, it shall also inform the competent authority of the Member State in which the importer is established.

`MDR:art:13:3`

> MDR Article 13 General obligations of importers, paragraph 3: Importers shall indicate on the device or on its packaging or in a document accompanying the device their name, registered trade name or registered trade mark, their registered place of business and the address at which they can be contacted, so that their location can be established. They shall ensure that any additional label does not obscure any information on the label provided by the manufacturer.

`MDR:art:13:4`

> MDR Article 13 General obligations of importers, paragraph 4: Importers shall verify that the device is registered in the electronic system in accordance with Article 29. Importers shall add their details to the registration in accordance with Article 31.

`MDR:art:13:5`

> MDR Article 13 General obligations of importers, paragraph 5: Importers shall ensure that, while a device is under their responsibility, storage or transport conditions do not jeopardise its compliance with the general safety and performance requirements set out in Annex I and shall comply with the conditions set by the manufacturer, where available.

`MDR:art:13:6`

> MDR Article 13 General obligations of importers, paragraph 6: Importers shall keep a register of complaints, of non-conforming devices and of recalls and withdrawals, and provide the manufacturer, authorised representative and distributors with any information requested by them, in order to allow them to investigate complaints.

`MDR:art:13:7`

> MDR Article 13 General obligations of importers, paragraph 7: Importers who consider or have reason to believe that a device which they have placed on the market is not in conformity with this Regulation shall immediately inform the manufacturer and its authorised representative. Importers shall co-operate with the manufacturer, the manufacturer's authorised representative and the competent authorities to ensure that the necessary corrective action to bring that device into conformity, to withdraw or recall it is taken. Where the device presents a serious risk, they shall also immediately inform the competent authorities of the Member States in which they made the device available and, if applicable, the notified body that issued a certificate in accordance with Article 56 for the device in question, giving details, in particular, of the non-compliance and of any corrective action taken.

`MDR:art:13:8`

> MDR Article 13 General obligations of importers, paragraph 8: Importers who have received complaints or reports from healthcare professionals, patients or users about suspected incidents related to a device which they have placed on the market shall immediately forward this information to the manufacturer and its authorised representative.

`MDR:art:13:9`

> MDR Article 13 General obligations of importers, paragraph 9: Importers shall, for the period referred to in Article 10(8), keep a copy of the EU declaration of conformity and, if applicable, a copy of any relevant certificate, including any amendments and supplements, issued in accordance with Article 56.

`MDR:art:13:10`

> MDR Article 13 General obligations of importers, paragraph 10: Importers shall cooperate with competent authorities, at the latters' request, on any action taken to eliminate or, if that is not possible, mitigate the risks posed by devices which they have placed on the market. Importers, upon request by a competent authority of the Member State in which the importer has its registered place of business, shall provide samples of the device free of charge or, where that is impracticable, grant access to the device.

`MDR:art:14:1`

> MDR Article 14 General obligations of distributors, paragraph 1: When making a device available on the market, distributors shall, in the context of their activities, act with due care in relation to the requirements applicable.

`MDR:art:14:2`

> MDR Article 14 General obligations of distributors, paragraph 2: Before making a device available on the market, distributors shall verify that all of the following requirements are met:
> (a) the device has been CE marked and that the EU declaration of conformity of the device has been drawn up;
> (b) the device is accompanied by the information to be supplied by the manufacturer in accordance with Article 10(11);
> (c) for imported devices, the importer has complied with the requirements set out in Article 13(3);
> (d) that, where applicable, a UDI has been assigned by the manufacturer.
> In order to meet the requirements referred to in points (a), (b) and (d) of the first subparagraph the distributor may apply a sampling method that is representative of the devices supplied by that distributor.
> Where a distributor considers or has reason to believe that a device is not in conformity with the requirements of this Regulation, it shall not make the device available on the market until it has been brought into conformity, and shall inform the manufacturer and, where applicable, the manufacturer's authorised representative, and the importer. Where the distributor considers or has reason to believe that the device presents a serious risk or is a falsified device, it shall also inform the competent authority of the Member State in which it is established.

`MDR:art:14:3`

> MDR Article 14 General obligations of distributors, paragraph 3: Distributors shall ensure that, while the device is under their responsibility, storage or transport conditions comply with the conditions set by the manufacturer.

`MDR:art:14:4`

> MDR Article 14 General obligations of distributors, paragraph 4: Distributors that consider or have reason to believe that a device which they have made available on the market is not in conformity with this Regulation shall immediately inform the manufacturer and, where applicable, the manufacturer's authorised representative and the importer. Distributors shall co-operate with the manufacturer and, where applicable, the manufacturer's authorised representative, and the importer, and with competent authorities to ensure that the necessary corrective action to bring that device into conformity, to withdraw or to recall it, as appropriate, is taken. Where the distributor considers or has reason to believe that the device presents a serious risk, it shall also immediately inform the competent authorities of the Member States in which it made the device available, giving details, in particular, of the non-compliance and of any corrective action taken.

`MDR:art:14:5`

> MDR Article 14 General obligations of distributors, paragraph 5: Distributors that have received complaints or reports from healthcare professionals, patients or users about suspected incidents related to a device they have made available, shall immediately forward this information to the manufacturer and, where applicable, the manufacturer's authorised representative, and the importer. They shall keep a register of complaints, of non-conforming devices and of recalls and withdrawals, and keep the manufacturer and, where available, the authorised representative and the importer informed of such monitoring and provide them with any information upon their request.

`MDR:art:14:6`

> MDR Article 14 General obligations of distributors, paragraph 6: Distributors shall, upon request by a competent authority, provide it with all the information and documentation that is at their disposal and is necessary to demonstrate the conformity of a device.
> Distributors shall be considered to have fulfilled the obligation referred to in the first subparagraph when the manufacturer or, where applicable, the authorised representative for the device in question provides the required information. Distributors shall cooperate with competent authorities, at their request, on any action taken to eliminate the risks posed by devices which they have made available on the market. Distributors, upon request by a competent authority, shall provide free samples of the device or, where that is impracticable, grant access to the device.

**Answer**

```json
{"id": "q22", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q24

**Question:** Can a provider use sensitive personal data such as ethnic origin to check its AI system for bias, given that the GDPR restricts such data?

- v2 note: AIA Art. 10(5): exceptional processing for bias detection, with safeguards; GDPR Art. 9(1)-(2): ban and exceptions
- expected articles (v2): AIA:art:10, GDPR:art:9
- suggested type: `cross_regulation`
- regulations: AIA, GDPR

**Candidate units (11)**

`AIA:art:10:1`

> AIA Article 10 Data and data governance, paragraph 1: High-risk AI systems which make use of techniques involving the training of AI models with data shall be developed on the basis of training, validation and testing data sets that meet the quality criteria referred to in paragraphs 2 to 5 whenever such data sets are used.

`AIA:art:10:2`

> AIA Article 10 Data and data governance, paragraph 2: Training, validation and testing data sets shall be subject to data governance and management practices appropriate for the intended purpose of the high-risk AI system. Those practices shall concern in particular:
> (a) the relevant design choices;
> (b) data collection processes and the origin of data, and in the case of personal data, the original purpose of the data collection;
> (c) relevant data-preparation processing operations, such as annotation, labelling, cleaning, updating, enrichment and aggregation;
> (d) the formulation of assumptions, in particular with respect to the information that the data are supposed to measure and represent;
> (e) an assessment of the availability, quantity and suitability of the data sets that are needed;
> (f) examination in view of possible biases that are likely to affect the health and safety of persons, have a negative impact on fundamental rights or lead to discrimination prohibited under Union law, especially where data outputs influence inputs for future operations;
> (g) appropriate measures to detect, prevent and mitigate possible biases identified according to point (f);
> (h) the identification of relevant data gaps or shortcomings that prevent compliance with this Regulation, and how those gaps and shortcomings can be addressed.

`AIA:art:10:3`

> AIA Article 10 Data and data governance, paragraph 3: Training, validation and testing data sets shall be relevant, sufficiently representative, and to the best extent possible, free of errors and complete in view of the intended purpose. They shall have the appropriate statistical properties, including, where applicable, as regards the persons or groups of persons in relation to whom the high-risk AI system is intended to be used. Those characteristics of the data sets may be met at the level of individual data sets or at the level of a combination thereof.

`AIA:art:10:4`

> AIA Article 10 Data and data governance, paragraph 4: Data sets shall take into account, to the extent required by the intended purpose, the characteristics or elements that are particular to the specific geographical, contextual, behavioural or functional setting within which the high-risk AI system is intended to be used.

`AIA:art:10:5`

> AIA Article 10 Data and data governance, paragraph 5: To the extent that it is strictly necessary for the purpose of ensuring bias detection and correction in relation to the high-risk AI systems in accordance with paragraph (2), points (f) and (g) of this Article, the providers of such systems may exceptionally process special categories of personal data, subject to appropriate safeguards for the fundamental rights and freedoms of natural persons. In addition to the provisions set out in Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680, all the following conditions must be met in order for such processing to occur:
> (a) the bias detection and correction cannot be effectively fulfilled by processing other data, including synthetic or anonymised data;
> (b) the special categories of personal data are subject to technical limitations on the re-use of the personal data, and state-of-the-art security and privacy-preserving measures, including pseudonymisation;
> (c) the special categories of personal data are subject to measures to ensure that the personal data processed are secured, protected, subject to suitable safeguards, including strict controls and documentation of the access, to avoid misuse and ensure that only authorised persons have access to those personal data with appropriate confidentiality obligations;
> (d) the special categories of personal data are not to be transmitted, transferred or otherwise accessed by other parties;
> (e) the special categories of personal data are deleted once the bias has been corrected or the personal data has reached the end of its retention period, whichever comes first;
> (f) the records of processing activities pursuant to Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680 include the reasons why the processing of special categories of personal data was strictly necessary to detect and correct biases, and why that objective could not be achieved by processing other data.

`AIA:art:10:6`

> AIA Article 10 Data and data governance, paragraph 6: For the development of high-risk AI systems not using techniques involving the training of AI models, paragraphs 2 to 5 apply only to the testing data sets.

`GDPR:art:9:1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 1: Processing of personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, or trade union membership, and the processing of genetic data, biometric data for the purpose of uniquely identifying a natural person, data concerning health or data concerning a natural person's sex life or sexual orientation shall be prohibited.

`GDPR:art:9:2:p1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 2: Paragraph 1 shall not apply if one of the following applies:
> (a) the data subject has given explicit consent to the processing of those personal data for one or more specified purposes, except where Union or Member State law provide that the prohibition referred to in paragraph 1 may not be lifted by the data subject;
> (b) processing is necessary for the purposes of carrying out the obligations and exercising specific rights of the controller or of the data subject in the field of employment and social security and social protection law in so far as it is authorised by Union or Member State law or a collective agreement pursuant to Member State law providing for appropriate safeguards for the fundamental rights and the interests of the data subject;
> (c) processing is necessary to protect the vital interests of the data subject or of another natural person where the data subject is physically or legally incapable of giving consent;
> (d) processing is carried out in the course of its legitimate activities with appropriate safeguards by a foundation, association or any other not-for-profit body with a political, philosophical, religious or trade union aim and on condition that the processing relates solely to the members or to former members of the body or to persons who have regular contact with it in connection with its purposes and that the personal data are not disclosed outside that body without the consent of the data subjects;
> (e) processing relates to personal data which are manifestly made public by the data subject;
> (f) processing is necessary for the establishment, exercise or defence of legal claims or whenever courts are acting in their judicial capacity;
> (g) processing is necessary for reasons of substantial public interest, on the basis of Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject;
> (h) processing is necessary for the purposes of preventive or occupational medicine, for the assessment of the working capacity of the employee, medical diagnosis, the provision of health or social care or treatment or the management of health or social care systems and services on the basis of Union or Member State law or pursuant to contract with a health professional and subject to the conditions and safeguards referred to in paragraph 3;

`GDPR:art:9:2:p2`

> GDPR Article 9 Processing of special categories of personal data, paragraph 2: (i) processing is necessary for reasons of public interest in the area of public health, such as protecting against serious cross-border threats to health or ensuring high standards of quality and safety of health care and of medicinal products or medical devices, on the basis of Union or Member State law which provides for suitable and specific measures to safeguard the rights and freedoms of the data subject, in particular professional secrecy;
> (j) processing is necessary for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) based on Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject.

`GDPR:art:9:3`

> GDPR Article 9 Processing of special categories of personal data, paragraph 3: Personal data referred to in paragraph 1 may be processed for the purposes referred to in point (h) of paragraph 2 when those data are processed by or under the responsibility of a professional subject to the obligation of professional secrecy under Union or Member State law or rules established by national competent bodies or by another person also subject to an obligation of secrecy under Union or Member State law or rules established by national competent bodies.

`GDPR:art:9:4`

> GDPR Article 9 Processing of special categories of personal data, paragraph 4: Member States may maintain or introduce further conditions, including limitations, with regard to the processing of genetic data, biometric data or data concerning health.

**Answer**

```json
{"id": "q24", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q26

**Question:** We deploy a high-risk AI system that processes personal data. How does the AI Act tie in with the DPIA we have to do under the GDPR?

- v2 note: AIA Art. 26(9): use the provider's Art. 13 information for the DPIA; GDPR Art. 35. AIA Art. 27(4) (impact assessment complements the DPIA) also relevant, not in expected
- expected articles (v2): AIA:art:26, GDPR:art:35
- suggested type: `cross_regulation`
- regulations: AIA, GDPR

**Candidate units (24)**

`AIA:art:26:1`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 1: Deployers of high-risk AI systems shall take appropriate technical and organisational measures to ensure they use such systems in accordance with the instructions for use accompanying the systems, pursuant to paragraphs 3 and 6.

`AIA:art:26:2`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 2: Deployers shall assign human oversight to natural persons who have the necessary competence, training and authority, as well as the necessary support.

`AIA:art:26:3`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 3: The obligations set out in paragraphs 1 and 2, are without prejudice to other deployer obligations under Union or national law and to the deployer’s freedom to organise its own resources and activities for the purpose of implementing the human oversight measures indicated by the provider.

`AIA:art:26:4`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 4: Without prejudice to paragraphs 1 and 2, to the extent the deployer exercises control over the input data, that deployer shall ensure that input data is relevant and sufficiently representative in view of the intended purpose of the high-risk AI system.

`AIA:art:26:5`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 5: Deployers shall monitor the operation of the high-risk AI system on the basis of the instructions for use and, where relevant, inform providers in accordance with Article 72. Where deployers have reason to consider that the use of the high-risk AI system in accordance with the instructions may result in that AI system presenting a risk within the meaning of Article 79(1), they shall, without undue delay, inform the provider or distributor and the relevant market surveillance authority, and shall suspend the use of that system. Where deployers have identified a serious incident, they shall also immediately inform first the provider, and then the importer or distributor and the relevant market surveillance authorities of that incident. If the deployer is not able to reach the provider, Article 73 shall apply mutatis mutandis. This obligation shall not cover sensitive operational data of deployers of AI systems which are law enforcement authorities.
> For deployers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law, the monitoring obligation set out in the first subparagraph shall be deemed to be fulfilled by complying with the rules on internal governance arrangements, processes and mechanisms pursuant to the relevant financial service law.

`AIA:art:26:6`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 6: Deployers of high-risk AI systems shall keep the logs automatically generated by that high-risk AI system to the extent such logs are under their control, for a period appropriate to the intended purpose of the high-risk AI system, of at least six months, unless provided otherwise in applicable Union or national law, in particular in Union law on the protection of personal data.
> Deployers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law shall maintain the logs as part of the documentation kept pursuant to the relevant Union financial service law.

`AIA:art:26:7`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 7: Before putting into service or using a high-risk AI system at the workplace, deployers who are employers shall inform workers’ representatives and the affected workers that they will be subject to the use of the high-risk AI system. This information shall be provided, where applicable, in accordance with the rules and procedures laid down in Union and national law and practice on information of workers and their representatives.

`AIA:art:26:8`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 8: Deployers of high-risk AI systems that are public authorities, or Union institutions, bodies, offices or agencies shall comply with the registration obligations referred to in Article 49. When such deployers find that the high-risk AI system that they envisage using has not been registered in the EU database referred to in Article 71, they shall not use that system and shall inform the provider or the distributor.

`AIA:art:26:9`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 9: Where applicable, deployers of high-risk AI systems shall use the information provided under Article 13 of this Regulation to comply with their obligation to carry out a data protection impact assessment under Article 35 of Regulation (EU) 2016/679 or Article 27 of Directive (EU) 2016/680.

`AIA:art:26:10:p1`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 10: Without prejudice to Directive (EU) 2016/680, in the framework of an investigation for the targeted search of a person suspected or convicted of having committed a criminal offence, the deployer of a high-risk AI system for post-remote biometric identification shall request an authorisation, ex ante, or without undue delay and no later than 48 hours, by a judicial authority or an administrative authority whose decision is binding and subject to judicial review, for the use of that system, except when it is used for the initial identification of a potential suspect based on objective and verifiable facts directly linked to the offence. Each use shall be limited to what is strictly necessary for the investigation of a specific criminal offence.
> If the authorisation requested pursuant to the first subparagraph is rejected, the use of the post-remote biometric identification system linked to that requested authorisation shall be stopped with immediate effect and the personal data linked to the use of the high-risk AI system for which the authorisation was requested shall be deleted.
> In no case shall such high-risk AI system for post-remote biometric identification be used for law enforcement purposes in an untargeted way, without any link to a criminal offence, a criminal proceeding, a genuine and present or genuine and foreseeable threat of a criminal offence, or the search for a specific missing person. It shall be ensured that no decision that produces an adverse legal effect on a person may be taken by the law enforcement authorities based solely on the output of such post-remote biometric identification systems.
> This paragraph is without prejudice to Article 9 of Regulation (EU) 2016/679 and Article 10 of Directive (EU) 2016/680 for the processing of biometric data.
> Regardless of the purpose or deployer, each use of such high-risk AI systems shall be documented in the relevant police file and shall be made available to the relevant market surveillance authority and the national data protection authority upon request, excluding the disclosure of sensitive operational data related to law enforcement. This subparagraph shall be without prejudice to the powers conferred by Directive (EU) 2016/680 on supervisory authorities.
> Deployers shall submit annual reports to the relevant market surveillance and national data protection authorities on their use of post-remote biometric identification systems, excluding the disclosure of sensitive operational data related to law enforcement. The reports may be aggregated to cover more than one deployment.

`AIA:art:26:10:p2`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 10: Member States may introduce, in accordance with Union law, more restrictive laws on the use of post-remote biometric identification systems.

`AIA:art:26:11`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 11: Without prejudice to Article 50 of this Regulation, deployers of high-risk AI systems referred to in Annex III that make decisions or assist in making decisions related to natural persons shall inform the natural persons that they are subject to the use of the high-risk AI system. For high-risk AI systems used for law enforcement purposes Article 13 of Directive (EU) 2016/680 shall apply.

`AIA:art:26:12`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 12: Deployers shall cooperate with the relevant competent authorities in any action those authorities take in relation to the high-risk AI system in order to implement this Regulation.

`GDPR:art:35:1`

> GDPR Article 35 Data protection impact assessment, paragraph 1: Where a type of processing in particular using new technologies, and taking into account the nature, scope, context and purposes of the processing, is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall, prior to the processing, carry out an assessment of the impact of the envisaged processing operations on the protection of personal data. A single assessment may address a set of similar processing operations that present similar high risks.

`GDPR:art:35:2`

> GDPR Article 35 Data protection impact assessment, paragraph 2: The controller shall seek the advice of the data protection officer, where designated, when carrying out a data protection impact assessment.

`GDPR:art:35:3`

> GDPR Article 35 Data protection impact assessment, paragraph 3: A data protection impact assessment referred to in paragraph 1 shall in particular be required in the case of:
> (a) a systematic and extensive evaluation of personal aspects relating to natural persons which is based on automated processing, including profiling, and on which decisions are based that produce legal effects concerning the natural person or similarly significantly affect the natural person;
> (b) processing on a large scale of special categories of data referred to in Article 9(1), or of personal data relating to criminal convictions and offences referred to in Article 10; or
> (c) a systematic monitoring of a publicly accessible area on a large scale.

`GDPR:art:35:4`

> GDPR Article 35 Data protection impact assessment, paragraph 4: The supervisory authority shall establish and make public a list of the kind of processing operations which are subject to the requirement for a data protection impact assessment pursuant to paragraph 1. The supervisory authority shall communicate those lists to the Board referred to in Article 68.

`GDPR:art:35:5`

> GDPR Article 35 Data protection impact assessment, paragraph 5: The supervisory authority may also establish and make public a list of the kind of processing operations for which no data protection impact assessment is required. The supervisory authority shall communicate those lists to the Board.

`GDPR:art:35:6`

> GDPR Article 35 Data protection impact assessment, paragraph 6: Prior to the adoption of the lists referred to in paragraphs 4 and 5, the competent supervisory authority shall apply the consistency mechanism referred to in Article 63 where such lists involve processing activities which are related to the offering of goods or services to data subjects or to the monitoring of their behaviour in several Member States, or may substantially affect the free movement of personal data within the Union.

`GDPR:art:35:7`

> GDPR Article 35 Data protection impact assessment, paragraph 7: The assessment shall contain at least:
> (a) a systematic description of the envisaged processing operations and the purposes of the processing, including, where applicable, the legitimate interest pursued by the controller;
> (b) an assessment of the necessity and proportionality of the processing operations in relation to the purposes;
> (c) an assessment of the risks to the rights and freedoms of data subjects referred to in paragraph 1; and
> (d) the measures envisaged to address the risks, including safeguards, security measures and mechanisms to ensure the protection of personal data and to demonstrate compliance with this Regulation taking into account the rights and legitimate interests of data subjects and other persons concerned.

`GDPR:art:35:8`

> GDPR Article 35 Data protection impact assessment, paragraph 8: Compliance with approved codes of conduct referred to in Article 40 by the relevant controllers or processors shall be taken into due account in assessing the impact of the processing operations performed by such controllers or processors, in particular for the purposes of a data protection impact assessment.

`GDPR:art:35:9`

> GDPR Article 35 Data protection impact assessment, paragraph 9: Where appropriate, the controller shall seek the views of data subjects or their representatives on the intended processing, without prejudice to the protection of commercial or public interests or the security of processing operations.

`GDPR:art:35:10`

> GDPR Article 35 Data protection impact assessment, paragraph 10: Where processing pursuant to point (c) or (e) of Article 6(1) has a legal basis in Union law or in the law of the Member State to which the controller is subject, that law regulates the specific processing operation or set of operations in question, and a data protection impact assessment has already been carried out as part of a general impact assessment in the context of the adoption of that legal basis, paragraphs 1 to 7 shall not apply unless Member States deem it to be necessary to carry out such an assessment prior to processing activities.

`GDPR:art:35:11`

> GDPR Article 35 Data protection impact assessment, paragraph 11: Where necessary, the controller shall carry out a review to assess if processing is performed in accordance with the data protection impact assessment at least when there is a change of the risk represented by processing operations.

**Answer**

```json
{"id": "q26", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q28

**Question:** Can a supermarket use cameras that recognise shoppers' faces? What do the AI Act and the GDPR say?

- v2 note: AIA Annex III point 1(a): remote biometric identification is high-risk (via Art. 6(2)); the Art. 5(1)(h) ban covers only law enforcement. GDPR Art. 9(1): biometric data for unique identification (defined in Art. 4(14))
- expected articles (v2): AIA:anx:III, GDPR:art:9
- suggested type: `cross_regulation`
- regulations: AIA, GDPR

**Candidate units (8)**

`AIA:anx:III:p1`

> AIA Annex III High-risk AI systems referred to in Article 6(2): High-risk AI systems pursuant to Article 6(2) are the AI systems listed in any of the following areas:
> 1. Biometrics, in so far as their use is permitted under relevant Union or national law:
> (a) remote biometric identification systems.
> This shall not include AI systems intended to be used for biometric verification the sole purpose of which is to confirm that a specific natural person is the person he or she claims to be;
> (b) AI systems intended to be used for biometric categorisation, according to sensitive or protected attributes or characteristics based on the inference of those attributes or characteristics;
> (c) AI systems intended to be used for emotion recognition.
> 2. Critical infrastructure: AI systems intended to be used as safety components in the management and operation of critical digital infrastructure, road traffic, or in the supply of water, gas, heating or electricity.
> 3. Education and vocational training:
> (a) AI systems intended to be used to determine access or admission or to assign natural persons to educational and vocational training institutions at all levels;
> (b) AI systems intended to be used to evaluate learning outcomes, including when those outcomes are used to steer the learning process of natural persons in educational and vocational training institutions at all levels;
> (c) AI systems intended to be used for the purpose of assessing the appropriate level of education that an individual will receive or will be able to access, in the context of or within educational and vocational training institutions at all levels;
> (d) AI systems intended to be used for monitoring and detecting prohibited behaviour of students during tests in the context of or within educational and vocational training institutions at all levels.
> 4. Employment, workers’ management and access to self-employment:
> (a) AI systems intended to be used for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates;
> (b) AI systems intended to be used to make decisions affecting terms of work-related relationships, the promotion or termination of work-related contractual relationships, to allocate tasks based on individual behaviour or personal traits or characteristics or to monitor and evaluate the performance and behaviour of persons in such relationships.
> 5. Access to and enjoyment of essential private services and essential public services and benefits:

`AIA:anx:III:p2`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (a) AI systems intended to be used by public authorities or on behalf of public authorities to evaluate the eligibility of natural persons for essential public assistance benefits and services, including healthcare services, as well as to grant, reduce, revoke, or reclaim such benefits and services;
> (b) AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score, with the exception of AI systems used for the purpose of detecting financial fraud;
> (c) AI systems intended to be used for risk assessment and pricing in relation to natural persons in the case of life and health insurance;
> (d) AI systems intended to evaluate and classify emergency calls by natural persons or to be used to dispatch, or to establish priority in the dispatching of, emergency first response services, including by police, firefighters and medical aid, as well as of emergency healthcare patient triage systems.
> 6. Law enforcement, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies in support of law enforcement authorities or on their behalf to assess the risk of a natural person becoming the victim of criminal offences;
> (b) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities as polygraphs or similar tools;
> (c) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies, in support of law enforcement authorities to evaluate the reliability of evidence in the course of the investigation or prosecution of criminal offences;
> (d) AI systems intended to be used by law enforcement authorities or on their behalf or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for assessing the risk of a natural person offending or re-offending not solely on the basis of the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680, or to assess personality traits and characteristics or past criminal behaviour of natural persons or groups;

`AIA:anx:III:p3`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (e) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680 in the course of the detection, investigation or prosecution of criminal offences.
> 7. Migration, asylum and border control management, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies as polygraphs or similar tools;
> (b) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies to assess a risk, including a security risk, a risk of irregular migration, or a health risk, posed by a natural person who intends to enter or who has entered into the territory of a Member State;
> (c) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies to assist competent public authorities for the examination of applications for asylum, visa or residence permits and for associated complaints with regard to the eligibility of the natural persons applying for a status, including related assessments of the reliability of evidence;
> (d) AI systems intended to be used by or on behalf of competent public authorities, or by Union institutions, bodies, offices or agencies, in the context of migration, asylum or border control management, for the purpose of detecting, recognising or identifying natural persons, with the exception of the verification of travel documents.
> 8. Administration of justice and democratic processes:
> (a) AI systems intended to be used by a judicial authority or on their behalf to assist a judicial authority in researching and interpreting facts and the law and in applying the law to a concrete set of facts, or to be used in a similar way in alternative dispute resolution;
> (b) AI systems intended to be used for influencing the outcome of an election or referendum or the voting behaviour of natural persons in the exercise of their vote in elections or referenda. This does not include AI systems to the output of which natural persons are not directly exposed, such as tools used to organise, optimise or structure political campaigns from an administrative or logistical point of view.

`GDPR:art:9:1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 1: Processing of personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, or trade union membership, and the processing of genetic data, biometric data for the purpose of uniquely identifying a natural person, data concerning health or data concerning a natural person's sex life or sexual orientation shall be prohibited.

`GDPR:art:9:2:p1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 2: Paragraph 1 shall not apply if one of the following applies:
> (a) the data subject has given explicit consent to the processing of those personal data for one or more specified purposes, except where Union or Member State law provide that the prohibition referred to in paragraph 1 may not be lifted by the data subject;
> (b) processing is necessary for the purposes of carrying out the obligations and exercising specific rights of the controller or of the data subject in the field of employment and social security and social protection law in so far as it is authorised by Union or Member State law or a collective agreement pursuant to Member State law providing for appropriate safeguards for the fundamental rights and the interests of the data subject;
> (c) processing is necessary to protect the vital interests of the data subject or of another natural person where the data subject is physically or legally incapable of giving consent;
> (d) processing is carried out in the course of its legitimate activities with appropriate safeguards by a foundation, association or any other not-for-profit body with a political, philosophical, religious or trade union aim and on condition that the processing relates solely to the members or to former members of the body or to persons who have regular contact with it in connection with its purposes and that the personal data are not disclosed outside that body without the consent of the data subjects;
> (e) processing relates to personal data which are manifestly made public by the data subject;
> (f) processing is necessary for the establishment, exercise or defence of legal claims or whenever courts are acting in their judicial capacity;
> (g) processing is necessary for reasons of substantial public interest, on the basis of Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject;
> (h) processing is necessary for the purposes of preventive or occupational medicine, for the assessment of the working capacity of the employee, medical diagnosis, the provision of health or social care or treatment or the management of health or social care systems and services on the basis of Union or Member State law or pursuant to contract with a health professional and subject to the conditions and safeguards referred to in paragraph 3;

`GDPR:art:9:2:p2`

> GDPR Article 9 Processing of special categories of personal data, paragraph 2: (i) processing is necessary for reasons of public interest in the area of public health, such as protecting against serious cross-border threats to health or ensuring high standards of quality and safety of health care and of medicinal products or medical devices, on the basis of Union or Member State law which provides for suitable and specific measures to safeguard the rights and freedoms of the data subject, in particular professional secrecy;
> (j) processing is necessary for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) based on Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject.

`GDPR:art:9:3`

> GDPR Article 9 Processing of special categories of personal data, paragraph 3: Personal data referred to in paragraph 1 may be processed for the purposes referred to in point (h) of paragraph 2 when those data are processed by or under the responsibility of a professional subject to the obligation of professional secrecy under Union or Member State law or rules established by national competent bodies or by another person also subject to an obligation of secrecy under Union or Member State law or rules established by national competent bodies.

`GDPR:art:9:4`

> GDPR Article 9 Processing of special categories of personal data, paragraph 4: Member States may maintain or introduce further conditions, including limitations, with regard to the processing of genetic data, biometric data or data concerning health.

**Answer**

```json
{"id": "q28", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q30

**Question:** If an AI-based medical device is involved in a serious incident, does it have to be reported under the AI Act as well as under the MDR?

- v2 note: AIA Art. 73(10): for MDR devices only incidents under Art. 3(49)(c) (fundamental rights) are reported under the AI Act; MDR Art. 87: everything else
- expected articles (v2): AIA:art:73, MDR:art:87
- suggested type: `cross_regulation`
- regulations: AIA, MDR

**Candidate units (22)**

`AIA:art:73:1`

> AIA Article 73 Reporting of serious incidents, paragraph 1: Providers of high-risk AI systems placed on the Union market shall report any serious incident to the market surveillance authorities of the Member States where that incident occurred.

`AIA:art:73:2`

> AIA Article 73 Reporting of serious incidents, paragraph 2: The report referred to in paragraph 1 shall be made immediately after the provider has established a causal link between the AI system and the serious incident or the reasonable likelihood of such a link, and, in any event, not later than 15 days after the provider or, where applicable, the deployer, becomes aware of the serious incident.
> The period for the reporting referred to in the first subparagraph shall take account of the severity of the serious incident.

`AIA:art:73:3`

> AIA Article 73 Reporting of serious incidents, paragraph 3: Notwithstanding paragraph 2 of this Article, in the event of a widespread infringement or a serious incident as defined in Article 3, point (49)(b), the report referred to in paragraph 1 of this Article shall be provided immediately, and not later than two days after the provider or, where applicable, the deployer becomes aware of that incident.

`AIA:art:73:4`

> AIA Article 73 Reporting of serious incidents, paragraph 4: Notwithstanding paragraph 2, in the event of the death of a person, the report shall be provided immediately after the provider or the deployer has established, or as soon as it suspects, a causal relationship between the high-risk AI system and the serious incident, but not later than 10 days after the date on which the provider or, where applicable, the deployer becomes aware of the serious incident.

`AIA:art:73:5`

> AIA Article 73 Reporting of serious incidents, paragraph 5: Where necessary to ensure timely reporting, the provider or, where applicable, the deployer, may submit an initial report that is incomplete, followed by a complete report.

`AIA:art:73:6`

> AIA Article 73 Reporting of serious incidents, paragraph 6: Following the reporting of a serious incident pursuant to paragraph 1, the provider shall, without delay, perform the necessary investigations in relation to the serious incident and the AI system concerned. This shall include a risk assessment of the incident, and corrective action.
> The provider shall cooperate with the competent authorities, and where relevant with the notified body concerned, during the investigations referred to in the first subparagraph, and shall not perform any investigation which involves altering the AI system concerned in a way which may affect any subsequent evaluation of the causes of the incident, prior to informing the competent authorities of such action.

`AIA:art:73:7`

> AIA Article 73 Reporting of serious incidents, paragraph 7: Upon receiving a notification related to a serious incident referred to in Article 3, point (49)(c), the relevant market surveillance authority shall inform the national public authorities or bodies referred to in Article 77(1). The Commission shall develop dedicated guidance to facilitate compliance with the obligations set out in paragraph 1 of this Article. That guidance shall be issued by 2 August 2025, and shall be assessed regularly.

`AIA:art:73:8`

> AIA Article 73 Reporting of serious incidents, paragraph 8: The market surveillance authority shall take appropriate measures, as provided for in Article 19 of Regulation (EU) 2019/1020, within seven days from the date it received the notification referred to in paragraph 1 of this Article, and shall follow the notification procedures as provided in that Regulation.

`AIA:art:73:9`

> AIA Article 73 Reporting of serious incidents, paragraph 9: For high-risk AI systems referred to in Annex III that are placed on the market or put into service by providers that are subject to Union legislative instruments laying down reporting obligations equivalent to those set out in this Regulation, the notification of serious incidents shall be limited to those referred to in Article 3, point (49)(c).

`AIA:art:73:10`

> AIA Article 73 Reporting of serious incidents, paragraph 10: For high-risk AI systems which are safety components of devices, or are themselves devices, covered by Regulations (EU) 2017/745 and (EU) 2017/746, the notification of serious incidents shall be limited to those referred to in Article 3, point (49)(c) of this Regulation, and shall be made to the national competent authority chosen for that purpose by the Member States where the incident occurred.

`AIA:art:73:11`

> AIA Article 73 Reporting of serious incidents, paragraph 11: National competent authorities shall immediately notify the Commission of any serious incident, whether or not they have taken action on it, in accordance with Article 20 of Regulation (EU) 2019/1020.

`MDR:art:87:1`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 1: Manufacturers of devices made available on the Union market, other than investigational devices, shall report, to the relevant competent authorities, in accordance with Articles 92(5) and (7), the following:
> (a) any serious incident involving devices made available on the Union market, except expected side-effects which are clearly documented in the product information and quantified in the technical documentation and are subject to trend reporting pursuant to Article 88;
> (b) any field safety corrective action in respect of devices made available on the Union market, including any field safety corrective action undertaken in a third country in relation to a device which is also legally made available on the Union market, if the reason for the field safety corrective action is not limited to the device made available in the third country.
> The reports referred to in the first subparagraph shall be submitted through the electronic system referred to in Article 92.

`MDR:art:87:2`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 2: As a general rule, the period for the reporting referred to in paragraph 1 shall take account of the severity of the serious incident.

`MDR:art:87:3`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 3: Manufacturers shall report any serious incident as referred to in point (a) of paragraph 1 immediately after they have established the causal relationship between that incident and their device or that such causal relationship is reasonably possible and not later than 15 days after they become aware of the incident.

`MDR:art:87:4`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 4: Notwithstanding paragraph 3, in the event of a serious public health threat the report referred to in paragraph 1 shall be provided immediately, and not later than 2 days after the manufacturer becomes aware of that threat.

`MDR:art:87:5`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 5: Notwithstanding paragraph 3, in the event of death or an unanticipated serious deterioration in a person's state of health the report shall be provided immediately after the manufacturer has established or as soon as it suspects a causal relationship between the device and the serious incident but not later than 10 days after the date on which the manufacturer becomes aware of the serious incident.

`MDR:art:87:6`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 6: Where necessary to ensure timely reporting, the manufacturer may submit an initial report that is incomplete followed up by a complete report.

`MDR:art:87:7`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 7: If, after becoming aware of a potentially reportable incident, the manufacturer is uncertain about whether the incident is reportable, it shall nevertheless submit a report within the timeframe required in accordance with paragraphs 2 to 5.

`MDR:art:87:8`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 8: Except in cases of urgency in which the manufacturer needs to undertake field safety corrective action immediately, the manufacturer shall, without undue delay, report the field safety corrective action referred to in point (b) of paragraph 1 in advance of the field safety corrective action being undertaken.

`MDR:art:87:9`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 9: For similar serious incidents that occur with the same device or device type and for which the root cause has been identified or a field safety corrective action implemented or where the incidents are common and well documented, the manufacturer may provide periodic summary reports instead of individual serious incident reports, on condition that the coordinating competent authority referred to in Article 89(9), in consultation with the competent authorities referred to in point (a) of Article 92(8), has agreed with the manufacturer on the format, content and frequency of the periodic summary reporting. Where a single competent authority is referred to in points (a) and (b) of Article 92(8), the manufacturer may provide periodic summary reports following agreement with that competent authority.

`MDR:art:87:10`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 10: The Member States shall take appropriate measures such as organising targeted information campaigns, to encourage and enable healthcare professionals, users and patients to report to the competent authorities suspected serious incidents referred to in point (a) of paragraph 1.
> The competent authorities shall record centrally at national level reports they receive from healthcare professionals, users and patients.

`MDR:art:87:11`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 11: Where a competent authority of a Member State obtains such reports on suspected serious incidents referred to in point (a) of paragraph 1 from healthcare professionals, users or patients, it shall take the necessary steps to ensure that the manufacturer of the device concerned is informed of the suspected serious incident without delay.
> Where the manufacturer of the device concerned considers that the incident is a serious incident, it shall provide a report in accordance with paragraphs 1 to 5 of this Article on that serious incident to the competent authority of the Member State in which that serious incident occurred and shall take the appropriate follow-up action in accordance with Article 89.
> Where the manufacturer of the device concerned considers that the incident is not a serious incident or is an expected undesirable side-effect, which will be covered by trend reporting in accordance with Article 88, it shall provide an explanatory statement. If the competent authority does not agree with the conclusion of the explanatory statement, it may require the manufacturer to provide a report in accordance with paragraphs 1 to 5 of this Article and require it to ensure that appropriate follow-up action is taken in accordance with Article 89.

**Answer**

```json
{"id": "q30", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q32

**Question:** Why does the AI Act ban AI that reads people's emotions at work and in schools?

- v2 note: AIA Recital 44 gives the reasons (weak scientific basis, power imbalance); Art. 5(1)(f): the ban itself
- expected articles (v2): AIA:rct:44, AIA:art:5
- suggested type: `direct_fact`
- regulations: AIA

**Candidate units (10)**

`AIA:rct:44`

> AIA Recital 44: There are serious concerns about the scientific basis of AI systems aiming to identify or infer emotions, particularly as expression of emotions vary considerably across cultures and situations, and even within a single individual. Among the key shortcomings of such systems are the limited reliability, the lack of specificity and the limited generalisability. Therefore, AI systems identifying or inferring emotions or intentions of natural persons on the basis of their biometric data may lead to discriminatory outcomes and can be intrusive to the rights and freedoms of the concerned persons. Considering the imbalance of power in the context of work or education, combined with the intrusive nature of these systems, such systems could lead to detrimental or unfavourable treatment of certain natural persons or whole groups thereof. Therefore, the placing on the market, the putting into service, or the use of AI systems intended to be used to detect the emotional state of individuals in situations related to the workplace and education should be prohibited. That prohibition should not cover AI systems placed on the market strictly for medical or safety reasons, such as systems intended for therapeutical use.

`AIA:art:5:1:p1`

> AIA Article 5 Prohibited AI practices, paragraph 1: The following AI practices shall be prohibited:
> (a) the placing on the market, the putting into service or the use of an AI system that deploys subliminal techniques beyond a person’s consciousness or purposefully manipulative or deceptive techniques, with the objective, or the effect of materially distorting the behaviour of a person or a group of persons by appreciably impairing their ability to make an informed decision, thereby causing them to take a decision that they would not have otherwise taken in a manner that causes or is reasonably likely to cause that person, another person or group of persons significant harm;
> (b) the placing on the market, the putting into service or the use of an AI system that exploits any of the vulnerabilities of a natural person or a specific group of persons due to their age, disability or a specific social or economic situation, with the objective, or the effect, of materially distorting the behaviour of that person or a person belonging to that group in a manner that causes or is reasonably likely to cause that person or another person significant harm;
> (c) the placing on the market, the putting into service or the use of AI systems for the evaluation or classification of natural persons or groups of persons over a certain period of time based on their social behaviour or known, inferred or predicted personal or personality characteristics, with the social score leading to either or both of the following:
> (i) detrimental or unfavourable treatment of certain natural persons or groups of persons in social contexts that are unrelated to the contexts in which the data was originally generated or collected;
> (ii) detrimental or unfavourable treatment of certain natural persons or groups of persons that is unjustified or disproportionate to their social behaviour or its gravity;
> (d) the placing on the market, the putting into service for this specific purpose, or the use of an AI system for making risk assessments of natural persons in order to assess or predict the risk of a natural person committing a criminal offence, based solely on the profiling of a natural person or on assessing their personality traits and characteristics; this prohibition shall not apply to AI systems used to support the human assessment of the involvement of a person in a criminal activity, which is already based on objective and verifiable facts directly linked to a criminal activity;

`AIA:art:5:1:p2`

> AIA Article 5 Prohibited AI practices, paragraph 1: (e) the placing on the market, the putting into service for this specific purpose, or the use of AI systems that create or expand facial recognition databases through the untargeted scraping of facial images from the internet or CCTV footage;
> (f) the placing on the market, the putting into service for this specific purpose, or the use of AI systems to infer emotions of a natural person in the areas of workplace and education institutions, except where the use of the AI system is intended to be put in place or into the market for medical or safety reasons;
> (g) the placing on the market, the putting into service for this specific purpose, or the use of biometric categorisation systems that categorise individually natural persons based on their biometric data to deduce or infer their race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation; this prohibition does not cover any labelling or filtering of lawfully acquired biometric datasets, such as images, based on biometric data or categorizing of biometric data in the area of law enforcement;
> (h) the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement, unless and in so far as such use is strictly necessary for one of the following objectives:
> (i) the targeted search for specific victims of abduction, trafficking in human beings or sexual exploitation of human beings, as well as the search for missing persons;
> (ii) the prevention of a specific, substantial and imminent threat to the life or physical safety of natural persons or a genuine and present or genuine and foreseeable threat of a terrorist attack;
> (iii) the localisation or identification of a person suspected of having committed a criminal offence, for the purpose of conducting a criminal investigation or prosecution or executing a criminal penalty for offences referred to in Annex II and punishable in the Member State concerned by a custodial sentence or a detention order for a maximum period of at least four years.
> Point (h) of the first subparagraph is without prejudice to Article 9 of Regulation (EU) 2016/679 for the processing of biometric data for purposes other than law enforcement.

`AIA:art:5:2`

> AIA Article 5 Prohibited AI practices, paragraph 2: The use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement for any of the objectives referred to in paragraph 1, first subparagraph, point (h), shall be deployed for the purposes set out in that point only to confirm the identity of the specifically targeted individual, and it shall take into account the following elements:
> (a) the nature of the situation giving rise to the possible use, in particular the seriousness, probability and scale of the harm that would be caused if the system were not used;
> (b) the consequences of the use of the system for the rights and freedoms of all persons concerned, in particular the seriousness, probability and scale of those consequences.
> In addition, the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement for any of the objectives referred to in paragraph 1, first subparagraph, point (h), of this Article shall comply with necessary and proportionate safeguards and conditions in relation to the use in accordance with the national law authorising the use thereof, in particular as regards the temporal, geographic and personal limitations. The use of the ‘real-time’ remote biometric identification system in publicly accessible spaces shall be authorised only if the law enforcement authority has completed a fundamental rights impact assessment as provided for in Article 27 and has registered the system in the EU database according to Article 49. However, in duly justified cases of urgency, the use of such systems may be commenced without the registration in the EU database, provided that such registration is completed without undue delay.

`AIA:art:5:3`

> AIA Article 5 Prohibited AI practices, paragraph 3: For the purposes of paragraph 1, first subparagraph, point (h) and paragraph 2, each use for the purposes of law enforcement of a ‘real-time’ remote biometric identification system in publicly accessible spaces shall be subject to a prior authorisation granted by a judicial authority or an independent administrative authority whose decision is binding of the Member State in which the use is to take place, issued upon a reasoned request and in accordance with the detailed rules of national law referred to in paragraph 5. However, in a duly justified situation of urgency, the use of such system may be commenced without an authorisation provided that such authorisation is requested without undue delay, at the latest within 24 hours. If such authorisation is rejected, the use shall be stopped with immediate effect and all the data, as well as the results and outputs of that use shall be immediately discarded and deleted.
> The competent judicial authority or an independent administrative authority whose decision is binding shall grant the authorisation only where it is satisfied, on the basis of objective evidence or clear indications presented to it, that the use of the ‘real-time’ remote biometric identification system concerned is necessary for, and proportionate to, achieving one of the objectives specified in paragraph 1, first subparagraph, point (h), as identified in the request and, in particular, remains limited to what is strictly necessary concerning the period of time as well as the geographic and personal scope. In deciding on the request, that authority shall take into account the elements referred to in paragraph 2. No decision that produces an adverse legal effect on a person may be taken based solely on the output of the ‘real-time’ remote biometric identification system.

`AIA:art:5:4`

> AIA Article 5 Prohibited AI practices, paragraph 4: Without prejudice to paragraph 3, each use of a ‘real-time’ remote biometric identification system in publicly accessible spaces for law enforcement purposes shall be notified to the relevant market surveillance authority and the national data protection authority in accordance with the national rules referred to in paragraph 5. The notification shall, as a minimum, contain the information specified under paragraph 6 and shall not include sensitive operational data.

`AIA:art:5:5`

> AIA Article 5 Prohibited AI practices, paragraph 5: A Member State may decide to provide for the possibility to fully or partially authorise the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement within the limits and under the conditions listed in paragraph 1, first subparagraph, point (h), and paragraphs 2 and 3. Member States concerned shall lay down in their national law the necessary detailed rules for the request, issuance and exercise of, as well as supervision and reporting relating to, the authorisations referred to in paragraph 3. Those rules shall also specify in respect of which of the objectives listed in paragraph 1, first subparagraph, point (h), including which of the criminal offences referred to in point (h)(iii) thereof, the competent authorities may be authorised to use those systems for the purposes of law enforcement. Member States shall notify those rules to the Commission at the latest 30 days following the adoption thereof. Member States may introduce, in accordance with Union law, more restrictive laws on the use of remote biometric identification systems.

`AIA:art:5:6`

> AIA Article 5 Prohibited AI practices, paragraph 6: National market surveillance authorities and the national data protection authorities of Member States that have been notified of the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for law enforcement purposes pursuant to paragraph 4 shall submit to the Commission annual reports on such use. For that purpose, the Commission shall provide Member States and national market surveillance and data protection authorities with a template, including information on the number of the decisions taken by competent judicial authorities or an independent administrative authority whose decision is binding upon requests for authorisations in accordance with paragraph 3 and their result.

`AIA:art:5:7`

> AIA Article 5 Prohibited AI practices, paragraph 7: The Commission shall publish annual reports on the use of real-time remote biometric identification systems in publicly accessible spaces for law enforcement purposes, based on aggregated data in Member States on the basis of the annual reports referred to in paragraph 6. Those annual reports shall not include sensitive operational data of the related law enforcement activities.

`AIA:art:5:8`

> AIA Article 5 Prohibited AI practices, paragraph 8: This Article shall not affect the prohibitions that apply where an AI practice infringes other Union law.

**Answer**

```json
{"id": "q32", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q34

**Question:** What does the US FDA require before AI-based medical software can be sold in the United States?

- v2 note: US rules are not in the corpus (no 'FDA' or 'United States')
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "q34", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "US rules are not in the corpus (no 'FDA' or 'United States')", "grep_check": [{"pattern": "FDA", "hits": 0}, {"pattern": "United States", "hits": 0}]}
```

## q36

**Question:** How much must a company pay its data protection officer?

- v2 note: GDPR Art. 38 covers the DPO's position (independence, no dismissal for doing the job) but says nothing about pay
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: GDPR

**Answer**

```json
{"id": "q36", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "GDPR Art. 38 covers the DPO's position (independence, no dismissal for doing the job) but says nothing about pay", "grep_check": []}
```

## q38

**Question:** Which programming languages may be used to build a high-risk AI system?

- v2 note: The AI Act sets requirements, not technologies (no 'programming language' in the corpus)
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: AIA

**Answer**

```json
{"id": "q38", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "The AI Act sets requirements, not technologies (no 'programming language' in the corpus)", "grep_check": [{"pattern": "programming language", "hits": 0}]}
```

## q40

**Question:** What is the minimum wage for software engineers in Germany?

- v2 note: Wages and employment law are not in the three acts
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "q40", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "Wages and employment law are not in the three acts", "grep_check": []}
```

## q42

**Question:** For how long must the provider of a high-risk AI system keep the automatically generated logs?

- v2 note: Art. 19(1): at least six months, for logs under the provider's control. Art. 26(6) is the deployer's duty, not in expected
- expected articles (v2): AIA:art:19
- suggested type: `number_deadline_amount`
- regulations: AIA
- evidence `AIA:art:19:1`: "of at least six months, unless provided otherwise in the applicable Union or national law"

**Candidate units (2)**

`AIA:art:19:1`

> AIA Article 19 Automatically generated logs, paragraph 1: Providers of high-risk AI systems shall keep the logs referred to in Article 12(1), automatically generated by their high-risk AI systems, to the extent such logs are under their control. Without prejudice to applicable Union or national law, the logs shall be kept for a period appropriate to the intended purpose of the high-risk AI system, of at least six months, unless provided otherwise in the applicable Union or national law, in particular in Union law on the protection of personal data.

`AIA:art:19:2`

> AIA Article 19 Automatically generated logs, paragraph 2: Providers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law shall maintain the logs automatically generated by their high-risk AI systems as part of the documentation kept under the relevant financial services law.

**Answer**

```json
{"id": "q42", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q44

**Question:** How big a fine can the Commission give the provider of a general-purpose AI model?

- v2 note: Art. 101(1)
- expected articles (v2): AIA:art:101
- suggested type: `direct_fact`
- regulations: AIA
- evidence `AIA:art:101:1`: "fines not exceeding 3 % of their annual total worldwide turnover in the preceding financial year or EUR 15 000 000, whichever is higher"

**Candidate units (6)**

`AIA:art:101:1`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 1: The Commission may impose on providers of general-purpose AI models fines not exceeding 3 % of their annual total worldwide turnover in the preceding financial year or EUR 15 000 000, whichever is higher., when the Commission finds that the provider intentionally or negligently:
> (a) infringed the relevant provisions of this Regulation;
> (b) failed to comply with a request for a document or for information pursuant to Article 91, or supplied incorrect, incomplete or misleading information;
> (c) failed to comply with a measure requested under Article 93;
> (d) failed to make available to the Commission access to the general-purpose AI model or general-purpose AI model with systemic risk with a view to conducting an evaluation pursuant to Article 92.
> In fixing the amount of the fine or periodic penalty payment, regard shall be had to the nature, gravity and duration of the infringement, taking due account of the principles of proportionality and appropriateness. The Commission shall also into account commitments made in accordance with Article 93(3) or made in relevant codes of practice in accordance with Article 56.

`AIA:art:101:2`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 2: Before adopting the decision pursuant to paragraph 1, the Commission shall communicate its preliminary findings to the provider of the general-purpose AI model and give it an opportunity to be heard.

`AIA:art:101:3`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 3: Fines imposed in accordance with this Article shall be effective, proportionate and dissuasive.

`AIA:art:101:4`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 4: Information on fines imposed under this Article shall also be communicated to the Board as appropriate.

`AIA:art:101:5`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 5: The Court of Justice of the European Union shall have unlimited jurisdiction to review decisions of the Commission fixing a fine under this Article. It may cancel, reduce or increase the fine imposed.

`AIA:art:101:6`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 6: The Commission shall adopt implementing acts containing detailed arrangements and procedural safeguards for proceedings in view of the possible adoption of decisions pursuant to paragraph 1 of this Article. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 98(2).

**Answer**

```json
{"id": "q44", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q46

**Question:** How many people must confirm a match from a high-risk face recognition system before anyone acts on it?

- v2 note: Art. 14(5): at least two
- expected articles (v2): AIA:art:14
- suggested type: `number_deadline_amount`
- regulations: AIA
- evidence `AIA:art:14:5`: "unless that identification has been separately verified and confirmed by at least two natural persons"

**Candidate units (5)**

`AIA:art:14:1`

> AIA Article 14 Human oversight, paragraph 1: High-risk AI systems shall be designed and developed in such a way, including with appropriate human-machine interface tools, that they can be effectively overseen by natural persons during the period in which they are in use.

`AIA:art:14:2`

> AIA Article 14 Human oversight, paragraph 2: Human oversight shall aim to prevent or minimise the risks to health, safety or fundamental rights that may emerge when a high-risk AI system is used in accordance with its intended purpose or under conditions of reasonably foreseeable misuse, in particular where such risks persist despite the application of other requirements set out in this Section.

`AIA:art:14:3`

> AIA Article 14 Human oversight, paragraph 3: The oversight measures shall be commensurate with the risks, level of autonomy and context of use of the high-risk AI system, and shall be ensured through either one or both of the following types of measures:
> (a) measures identified and built, when technically feasible, into the high-risk AI system by the provider before it is placed on the market or put into service;
> (b) measures identified by the provider before placing the high-risk AI system on the market or putting it into service and that are appropriate to be implemented by the deployer.

`AIA:art:14:4`

> AIA Article 14 Human oversight, paragraph 4: For the purpose of implementing paragraphs 1, 2 and 3, the high-risk AI system shall be provided to the deployer in such a way that natural persons to whom human oversight is assigned are enabled, as appropriate and proportionate:
> (a) to properly understand the relevant capacities and limitations of the high-risk AI system and be able to duly monitor its operation, including in view of detecting and addressing anomalies, dysfunctions and unexpected performance;
> (b) to remain aware of the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias), in particular for high-risk AI systems used to provide information or recommendations for decisions to be taken by natural persons;
> (c) to correctly interpret the high-risk AI system’s output, taking into account, for example, the interpretation tools and methods available;
> (d) to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system;
> (e) to intervene in the operation of the high-risk AI system or interrupt the system through a ‘stop’ button or a similar procedure that allows the system to come to a halt in a safe state.

`AIA:art:14:5`

> AIA Article 14 Human oversight, paragraph 5: For high-risk AI systems referred to in point 1(a) of Annex III, the measures referred to in paragraph 3 of this Article shall be such as to ensure that, in addition, no action or decision is taken by the deployer on the basis of the identification resulting from the system unless that identification has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority.
> The requirement for a separate verification by at least two natural persons shall not apply to high-risk AI systems used for the purposes of law enforcement, migration, border control or asylum, where Union or national law considers the application of this requirement to be disproportionate.

**Answer**

```json
{"id": "q46", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q48

**Question:** Does a company with 100 employees have to keep a written list of what it does with personal data?

- v2 note: Art. 30(5): exempt under 250 persons, with exceptions
- expected articles (v2): GDPR:art:30
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:30:5`: "an enterprise or an organisation employing fewer than 250 persons unless the processing it carries out is likely to result in a risk"

**Candidate units (5)**

`GDPR:art:30:1`

> GDPR Article 30 Records of processing activities, paragraph 1: Each controller and, where applicable, the controller's representative, shall maintain a record of processing activities under its responsibility. That record shall contain all of the following information:
> (a) the name and contact details of the controller and, where applicable, the joint controller, the controller's representative and the data protection officer;
> (b) the purposes of the processing;
> (c) a description of the categories of data subjects and of the categories of personal data;
> (d) the categories of recipients to whom the personal data have been or will be disclosed including recipients in third countries or international organisations;
> (e) where applicable, transfers of personal data to a third country or an international organisation, including the identification of that third country or international organisation and, in the case of transfers referred to in the second subparagraph of Article 49(1), the documentation of suitable safeguards;
> (f) where possible, the envisaged time limits for erasure of the different categories of data;
> (g) where possible, a general description of the technical and organisational security measures referred to in Article 32(1).

`GDPR:art:30:2`

> GDPR Article 30 Records of processing activities, paragraph 2: Each processor and, where applicable, the processor's representative shall maintain a record of all categories of processing activities carried out on behalf of a controller, containing:
> (a) the name and contact details of the processor or processors and of each controller on behalf of which the processor is acting, and, where applicable, of the controller's or the processor's representative, and the data protection officer;
> (b) the categories of processing carried out on behalf of each controller;
> (c) where applicable, transfers of personal data to a third country or an international organisation, including the identification of that third country or international organisation and, in the case of transfers referred to in the second subparagraph of Article 49(1), the documentation of suitable safeguards;
> (d) where possible, a general description of the technical and organisational security measures referred to in Article 32(1).

`GDPR:art:30:3`

> GDPR Article 30 Records of processing activities, paragraph 3: The records referred to in paragraphs 1 and 2 shall be in writing, including in electronic form.

`GDPR:art:30:4`

> GDPR Article 30 Records of processing activities, paragraph 4: The controller or the processor and, where applicable, the controller's or the processor's representative, shall make the record available to the supervisory authority on request.

`GDPR:art:30:5`

> GDPR Article 30 Records of processing activities, paragraph 5: The obligations referred to in paragraphs 1 and 2 shall not apply to an enterprise or an organisation employing fewer than 250 persons unless the processing it carries out is likely to result in a risk to the rights and freedoms of data subjects, the processing is not occasional, or the processing includes special categories of data as referred to in Article 9(1) or personal data relating to criminal convictions and offences referred to in Article 10.

**Answer**

```json
{"id": "q48", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q50

**Question:** Can I get money from a company whose GDPR violation caused me harm?

- v2 note: Art. 82(1)
- expected articles (v2): GDPR:art:82
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:art:82:1`: "shall have the right to receive compensation from the controller or processor for the damage suffered"

**Candidate units (6)**

`GDPR:art:82:1`

> GDPR Article 82 Right to compensation and liability, paragraph 1: Any person who has suffered material or non-material damage as a result of an infringement of this Regulation shall have the right to receive compensation from the controller or processor for the damage suffered.

`GDPR:art:82:2`

> GDPR Article 82 Right to compensation and liability, paragraph 2: Any controller involved in processing shall be liable for the damage caused by processing which infringes this Regulation. A processor shall be liable for the damage caused by processing only where it has not complied with obligations of this Regulation specifically directed to processors or where it has acted outside or contrary to lawful instructions of the controller.

`GDPR:art:82:3`

> GDPR Article 82 Right to compensation and liability, paragraph 3: A controller or processor shall be exempt from liability under paragraph 2 if it proves that it is not in any way responsible for the event giving rise to the damage.

`GDPR:art:82:4`

> GDPR Article 82 Right to compensation and liability, paragraph 4: Where more than one controller or processor, or both a controller and a processor, are involved in the same processing and where they are, under paragraphs 2 and 3, responsible for any damage caused by processing, each controller or processor shall be held liable for the entire damage in order to ensure effective compensation of the data subject.

`GDPR:art:82:5`

> GDPR Article 82 Right to compensation and liability, paragraph 5: Where a controller or processor has, in accordance with paragraph 4, paid full compensation for the damage suffered, that controller or processor shall be entitled to claim back from the other controllers or processors involved in the same processing that part of the compensation corresponding to their part of responsibility for the damage, in accordance with the conditions set out in paragraph 2.

`GDPR:art:82:6`

> GDPR Article 82 Right to compensation and liability, paragraph 6: Court proceedings for exercising the right to receive compensation shall be brought before the courts competent under the law of the Member State referred to in Article 79(2).

**Answer**

```json
{"id": "q50", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
