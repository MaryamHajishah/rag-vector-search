# Gold review: validation_batch_02 (25 questions)

Written by `python eval/gold/migrate.py draft`. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `validation_batch_02.answers.jsonl`, one JSON object per line. The candidate units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the chunks that have
the pattern at the start of a word, ignoring case.

## q52

**Question:** Which implants do not need an implant card?

- v2 note: Art. 18(3)
- expected articles (v2): MDR:art:18
- suggested type: `direct_fact`
- regulations: MDR
- evidence `MDR:art:18:3`: "sutures, staples, dental fillings, dental braces, tooth crowns, screws, wedges, plates, wires, pins, clips and connectors"

**Candidate units (3)**

`MDR:art:18:1`

> MDR Article 18 Implant card and information to be supplied to the patient with an implanted device, paragraph 1: The manufacturer of an implantable device shall provide together with the device the following:
> (a) information allowing the identification of the device, including the device name, serial number, lot number, the UDI, the device model, as well as the name, address and the website of the manufacturer;
> (b) any warnings, precautions or measures to be taken by the patient or a healthcare professional with regard to reciprocal interference with reasonably foreseeable external influences, medical examinations or environmental conditions;
> (c) any information about the expected lifetime of the device and any necessary follow-up;
> (d) any other information to ensure safe use of the device by the patient, including the information in point (u) of Section 23.4 of Annex I.
> The information referred to in the first subparagraph shall be provided, for the purpose of making it available to the particular patient who has been implanted with the device, by any means that allow rapid access to that information and shall be stated in the language(s) determined by the concerned Member State. The information shall be written in a way that is readily understood by a lay person and shall be updated where appropriate. Updates of the information shall be made available to the patient via the website mentioned in point (a) of the first subparagraph.
> In addition, the manufacturer shall provide the information referred to in point (a) of the first subparagraph on an implant card delivered with the device.

`MDR:art:18:2`

> MDR Article 18 Implant card and information to be supplied to the patient with an implanted device, paragraph 2: Member States shall require health institutions to make the information referred to in paragraph 1 available, by any means that allow rapid access to that information, to any patients who have been implanted with the device, together with the implant card, which shall bear their identity.

`MDR:art:18:3`

> MDR Article 18 Implant card and information to be supplied to the patient with an implanted device, paragraph 3: The following implants shall be exempted from the obligations laid down in this Article: sutures, staples, dental fillings, dental braces, tooth crowns, screws, wedges, plates, wires, pins, clips and connectors. The Commission is empowered to adopt delegated acts in accordance with Article 115 to amend this list by adding other types of implants to it or by removing implants therefrom.

**Answer**

```json
{"id": "q52", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q54

**Question:** Our buyer outside the EU asks for a certificate of free sale for our medical device. Who issues it?

- v2 note: Art. 60(1): the Member State of the manufacturer's or authorised representative's registered place of business
- expected articles (v2): MDR:art:60
- suggested type: `direct_fact`
- regulations: MDR
- evidence `MDR:art:60:1`: "shall issue a certificate of free sale declaring"

**Candidate units (2)**

`MDR:art:60:1`

> MDR Article 60 Certificate of free sale, paragraph 1: For the purpose of export and upon request by a manufacturer or an authorised representative, the Member State in which the manufacturer or the authorised representative has its registered place of business shall issue a certificate of free sale declaring that the manufacturer or the authorised representative, as applicable, has its registered place of business on its territory and that the device in question bearing the CE marking in accordance with this Regulation may be marketed in the Union. The certificate of free sale shall set out the Basic UDI-DI of the device as provided to the UDI database under Article 29. Where a notified body has issued a certificate pursuant to Article 56, the certificate of free sale shall set out the unique number identifying the certificate issued by the notified body, as referred to in Section 3 of Chapter II of Annex XII.

`MDR:art:60:2`

> MDR Article 60 Certificate of free sale, paragraph 2: The Commission may, by means of implementing acts, establish a model for certificates of free sale, taking into account international practice as regards the use of certificates of free sale. Those implementing acts shall be adopted in accordance with the advisory procedure referred to in Article 114(2).

**Answer**

```json
{"id": "q54", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q56

**Question:** For which medical devices must the maker publish a summary of how safe the device is and how well it works?

- v2 note: Art. 32(1): implantable and class III devices, with exceptions
- expected articles (v2): MDR:art:32
- suggested type: `direct_fact`
- regulations: MDR
- evidence `MDR:art:32:1`: "the manufacturer shall draw up a summary of safety and clinical performance"

**Candidate units (3)**

`MDR:art:32:1`

> MDR Article 32 Summary of safety and clinical performance, paragraph 1: For implantable devices and for class III devices, other than custom-made or investigational devices, the manufacturer shall draw up a summary of safety and clinical performance.
> The summary of safety and clinical performance shall be written in a way that is clear to the intended user and, if relevant, to the patient and shall be made available to the public via Eudamed.
> The draft of the summary of safety and clinical performance shall be part of the documentation to be submitted to the notified body involved in the conformity assessment pursuant to Article 52 and shall be validated by that body. After its validation, the notified body shall upload the summary to Eudamed. The manufacturer shall mention on the label or instructions for use where the summary is available.

`MDR:art:32:2`

> MDR Article 32 Summary of safety and clinical performance, paragraph 2: The summary of safety and clinical performance shall include at least the following aspects:
> (a) the identification of the device and the manufacturer, including the Basic UDI-DI and, if already issued, the SRN;
> (b) the intended purpose of the device and any indications, contraindications and target populations;
> (c) a description of the device, including a reference to previous generation(s) or variants if such exist, and a description of the differences, as well as, where relevant, a description of any accessories, other devices and products, which are intended to be used in combination with the device;
> (d) possible diagnostic or therapeutic alternatives;
> (e) reference to any harmonised standards and CS applied;
> (f) the summary of clinical evaluation as referred to in Annex XIV, and relevant information on post-market clinical follow-up;
> (g) suggested profile and training for users;
> (h) information on any residual risks and any undesirable effects, warnings and precautions.

`MDR:art:32:3`

> MDR Article 32 Summary of safety and clinical performance, paragraph 3: The Commission may, by means of implementing acts, set out the form and the presentation of the data elements to be included in the summary of safety and clinical performance. Those implementing acts shall be adopted in accordance with the advisory procedure referred to in Article 114(2).

**Answer**

```json
{"id": "q56", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q58

**Question:** What must importers and distributors verify before they offer a high-risk AI system in the EU?

- v2 note: Art. 23(1) and 24(1)
- expected articles (v2): AIA:art:23, AIA:art:24
- suggested type: `direct_fact`
- regulations: AIA
- evidence `AIA:art:23:1`: "Before placing a high-risk AI system on the market, importers shall ensure that the system is in conformity with this Regulation"
- evidence `AIA:art:24:1`: "Before making a high-risk AI system available on the market, distributors shall verify that it bears the required CE marking"

**Candidate units (13)**

`AIA:art:23:1`

> AIA Article 23 Obligations of importers, paragraph 1: Before placing a high-risk AI system on the market, importers shall ensure that the system is in conformity with this Regulation by verifying that:
> (a) the relevant conformity assessment procedure referred to in Article 43 has been carried out by the provider of the high-risk AI system;
> (b) the provider has drawn up the technical documentation in accordance with Article 11 and Annex IV;
> (c) the system bears the required CE marking and is accompanied by the EU declaration of conformity referred to in Article 47 and instructions for use;
> (d) the provider has appointed an authorised representative in accordance with Article 22(1).

`AIA:art:23:2`

> AIA Article 23 Obligations of importers, paragraph 2: Where an importer has sufficient reason to consider that a high-risk AI system is not in conformity with this Regulation, or is falsified, or accompanied by falsified documentation, it shall not place the system on the market until it has been brought into conformity. Where the high-risk AI system presents a risk within the meaning of Article 79(1), the importer shall inform the provider of the system, the authorised representative and the market surveillance authorities to that effect.

`AIA:art:23:3`

> AIA Article 23 Obligations of importers, paragraph 3: Importers shall indicate their name, registered trade name or registered trade mark, and the address at which they can be contacted on the high-risk AI system and on its packaging or its accompanying documentation, where applicable.

`AIA:art:23:4`

> AIA Article 23 Obligations of importers, paragraph 4: Importers shall ensure that, while a high-risk AI system is under their responsibility, storage or transport conditions, where applicable, do not jeopardise its compliance with the requirements set out in Section 2.

`AIA:art:23:5`

> AIA Article 23 Obligations of importers, paragraph 5: Importers shall keep, for a period of 10 years after the high-risk AI system has been placed on the market or put into service, a copy of the certificate issued by the notified body, where applicable, of the instructions for use, and of the EU declaration of conformity referred to in Article 47.

`AIA:art:23:6`

> AIA Article 23 Obligations of importers, paragraph 6: Importers shall provide the relevant competent authorities, upon a reasoned request, with all the necessary information and documentation, including that referred to in paragraph 5, to demonstrate the conformity of a high-risk AI system with the requirements set out in Section 2 in a language which can be easily understood by them. For this purpose, they shall also ensure that the technical documentation can be made available to those authorities.

`AIA:art:23:7`

> AIA Article 23 Obligations of importers, paragraph 7: Importers shall cooperate with the relevant competent authorities in any action those authorities take in relation to a high-risk AI system placed on the market by the importers, in particular to reduce and mitigate the risks posed by it.

`AIA:art:24:1`

> AIA Article 24 Obligations of distributors, paragraph 1: Before making a high-risk AI system available on the market, distributors shall verify that it bears the required CE marking, that it is accompanied by a copy of the EU declaration of conformity referred to in Article 47 and instructions for use, and that the provider and the importer of that system, as applicable, have complied with their respective obligations as laid down in Article 16, points (b) and (c) and Article 23(3).

`AIA:art:24:2`

> AIA Article 24 Obligations of distributors, paragraph 2: Where a distributor considers or has reason to consider, on the basis of the information in its possession, that a high-risk AI system is not in conformity with the requirements set out in Section 2, it shall not make the high-risk AI system available on the market until the system has been brought into conformity with those requirements. Furthermore, where the high-risk AI system presents a risk within the meaning of Article 79(1), the distributor shall inform the provider or the importer of the system, as applicable, to that effect.

`AIA:art:24:3`

> AIA Article 24 Obligations of distributors, paragraph 3: Distributors shall ensure that, while a high-risk AI system is under their responsibility, storage or transport conditions, where applicable, do not jeopardise the compliance of the system with the requirements set out in Section 2.

`AIA:art:24:4`

> AIA Article 24 Obligations of distributors, paragraph 4: A distributor that considers or has reason to consider, on the basis of the information in its possession, a high-risk AI system which it has made available on the market not to be in conformity with the requirements set out in Section 2, shall take the corrective actions necessary to bring that system into conformity with those requirements, to withdraw it or recall it, or shall ensure that the provider, the importer or any relevant operator, as appropriate, takes those corrective actions. Where the high-risk AI system presents a risk within the meaning of Article 79(1), the distributor shall immediately inform the provider or importer of the system and the authorities competent for the high-risk AI system concerned, giving details, in particular, of the non-compliance and of any corrective actions taken.

`AIA:art:24:5`

> AIA Article 24 Obligations of distributors, paragraph 5: Upon a reasoned request from a relevant competent authority, distributors of a high-risk AI system shall provide that authority with all the information and documentation regarding their actions pursuant to paragraphs 1 to 4 necessary to demonstrate the conformity of that system with the requirements set out in Section 2.

`AIA:art:24:6`

> AIA Article 24 Obligations of distributors, paragraph 6: Distributors shall cooperate with the relevant competent authorities in any action those authorities take in relation to a high-risk AI system made available on the market by the distributors, in particular to reduce or mitigate the risk posed by it.

**Answer**

```json
{"id": "q58", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q60

**Question:** How long can we try out a high-risk AI system on real people before launch, and what must we tell them when asking for their agreement?

- v2 note: Art. 60(4)(f) and 61(1)
- expected articles (v2): AIA:art:60, AIA:art:61
- suggested type: `number_deadline_amount`
- regulations: AIA
- evidence `AIA:art:60:4:p2`: "in any case not longer than six months, which may be extended for an additional period of six months"
- evidence `AIA:art:61:1`: "freely-given informed consent shall be obtained from the subjects of testing prior to their participation in such testing"

**Candidate units (12)**

`AIA:art:60:1`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 1: Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes may be conducted by providers or prospective providers of high-risk AI systems listed in Annex III, in accordance with this Article and the real-world testing plan referred to in this Article, without prejudice to the prohibitions under Article 5.
> The Commission shall, by means of implementing acts, specify the detailed elements of the real-world testing plan. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 98(2).
> This paragraph shall be without prejudice to Union or national law on the testing in real world conditions of high-risk AI systems related to products covered by Union harmonisation legislation listed in Annex I.

`AIA:art:60:2`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 2: Providers or prospective providers may conduct testing of high-risk AI systems referred to in Annex III in real world conditions at any time before the placing on the market or the putting into service of the AI system on their own or in partnership with one or more deployers or prospective deployers.

`AIA:art:60:3`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 3: The testing of high-risk AI systems in real world conditions under this Article shall be without prejudice to any ethical review that is required by Union or national law.

`AIA:art:60:4:p1`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 4: Providers or prospective providers may conduct the testing in real world conditions only where all of the following conditions are met:
> (a) the provider or prospective provider has drawn up a real-world testing plan and submitted it to the market surveillance authority in the Member State where the testing in real world conditions is to be conducted;
> (b) the market surveillance authority in the Member State where the testing in real world conditions is to be conducted has approved the testing in real world conditions and the real-world testing plan; where the market surveillance authority has not provided an answer within 30 days, the testing in real world conditions and the real-world testing plan shall be understood to have been approved; where national law does not provide for a tacit approval, the testing in real world conditions shall remain subject to an authorisation;
> (c) the provider or prospective provider, with the exception of providers or prospective providers of high-risk AI systems referred to in points 1, 6 and 7 of Annex III in the areas of law enforcement, migration, asylum and border control management, and high-risk AI systems referred to in point 2 of Annex III has registered the testing in real world conditions in accordance with Article 71(4) with a Union-wide unique single identification number and with the information specified in Annex IX; the provider or prospective provider of high-risk AI systems referred to in points 1, 6 and 7 of Annex III in the areas of law enforcement, migration, asylum and border control management, has registered the testing in real-world conditions in the secure non-public section of the EU database according to Article 49(4), point (d), with a Union-wide unique single identification number and with the information specified therein; the provider or prospective provider of high-risk AI systems referred to in point 2 of Annex III has registered the testing in real-world conditions in accordance with Article 49(5);
> (d) the provider or prospective provider conducting the testing in real world conditions is established in the Union or has appointed a legal representative who is established in the Union;
> (e) data collected and processed for the purpose of the testing in real world conditions shall be transferred to third countries only provided that appropriate and applicable safeguards under Union law are implemented;

`AIA:art:60:4:p2`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 4: (f) the testing in real world conditions does not last longer than necessary to achieve its objectives and in any case not longer than six months, which may be extended for an additional period of six months, subject to prior notification by the provider or prospective provider to the market surveillance authority, accompanied by an explanation of the need for such an extension;
> (g) the subjects of the testing in real world conditions who are persons belonging to vulnerable groups due to their age or disability, are appropriately protected;
> (h) where a provider or prospective provider organises the testing in real world conditions in cooperation with one or more deployers or prospective deployers, the latter have been informed of all aspects of the testing that are relevant to their decision to participate, and given the relevant instructions for use of the AI system referred to in Article 13; the provider or prospective provider and the deployer or prospective deployer shall conclude an agreement specifying their roles and responsibilities with a view to ensuring compliance with the provisions for testing in real world conditions under this Regulation and under other applicable Union and national law;
> (i) the subjects of the testing in real world conditions have given informed consent in accordance with Article 61, or in the case of law enforcement, where the seeking of informed consent would prevent the AI system from being tested, the testing itself and the outcome of the testing in the real world conditions shall not have any negative effect on the subjects, and their personal data shall be deleted after the test is performed;
> (j) the testing in real world conditions is effectively overseen by the provider or prospective provider, as well as by deployers or prospective deployers through persons who are suitably qualified in the relevant field and have the necessary capacity, training and authority to perform their tasks;
> (k) the predictions, recommendations or decisions of the AI system can be effectively reversed and disregarded.

`AIA:art:60:5`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 5: Any subjects of the testing in real world conditions, or their legally designated representative, as appropriate, may, without any resulting detriment and without having to provide any justification, withdraw from the testing at any time by revoking their informed consent and may request the immediate and permanent deletion of their personal data. The withdrawal of the informed consent shall not affect the activities already carried out.

`AIA:art:60:6`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 6: In accordance with Article 75, Member States shall confer on their market surveillance authorities the powers of requiring providers and prospective providers to provide information, of carrying out unannounced remote or on-site inspections, and of performing checks on the conduct of the testing in real world conditions and the related high-risk AI systems. Market surveillance authorities shall use those powers to ensure the safe development of testing in real world conditions.

`AIA:art:60:7`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 7: Any serious incident identified in the course of the testing in real world conditions shall be reported to the national market surveillance authority in accordance with Article 73. The provider or prospective provider shall adopt immediate mitigation measures or, failing that, shall suspend the testing in real world conditions until such mitigation takes place, or otherwise terminate it. The provider or prospective provider shall establish a procedure for the prompt recall of the AI system upon such termination of the testing in real world conditions.

`AIA:art:60:8`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 8: Providers or prospective providers shall notify the national market surveillance authority in the Member State where the testing in real world conditions is to be conducted of the suspension or termination of the testing in real world conditions and of the final outcomes.

`AIA:art:60:9`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 9: The provider or prospective provider shall be liable under applicable Union and national liability law for any damage caused in the course of their testing in real world conditions.

`AIA:art:61:1`

> AIA Article 61 Informed consent to participate in testing in real world conditions outside AI regulatory sandboxes, paragraph 1: For the purpose of testing in real world conditions under Article 60, freely-given informed consent shall be obtained from the subjects of testing prior to their participation in such testing and after their having been duly informed with concise, clear, relevant, and understandable information regarding:
> (a) the nature and objectives of the testing in real world conditions and the possible inconvenience that may be linked to their participation;
> (b) the conditions under which the testing in real world conditions is to be conducted, including the expected duration of the subject or subjects’ participation;
> (c) their rights, and the guarantees regarding their participation, in particular their right to refuse to participate in, and the right to withdraw from, testing in real world conditions at any time without any resulting detriment and without having to provide any justification;
> (d) the arrangements for requesting the reversal or the disregarding of the predictions, recommendations or decisions of the AI system;
> (e) the Union-wide unique single identification number of the testing in real world conditions in accordance with Article 60(4) point (c), and the contact details of the provider or its legal representative from whom further information can be obtained.

`AIA:art:61:2`

> AIA Article 61 Informed consent to participate in testing in real world conditions outside AI regulatory sandboxes, paragraph 2: The informed consent shall be dated and documented and a copy shall be given to the subjects of testing or their legal representative.

**Answer**

```json
{"id": "q60", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q62

**Question:** What does a DPO have to do, and can the company fire them for doing it?

- v2 note: Art. 39(1) tasks; Art. 38(3) protection
- expected articles (v2): GDPR:art:38, GDPR:art:39
- suggested type: `who_must_do_what`
- regulations: GDPR
- evidence `GDPR:art:38:3`: "He or she shall not be dismissed or penalised by the controller or the processor for performing his tasks"
- evidence `GDPR:art:39:1`: "The data protection officer shall have at least the following tasks"

**Candidate units (8)**

`GDPR:art:38:1`

> GDPR Article 38 Position of the data protection officer, paragraph 1: The controller and the processor shall ensure that the data protection officer is involved, properly and in a timely manner, in all issues which relate to the protection of personal data.

`GDPR:art:38:2`

> GDPR Article 38 Position of the data protection officer, paragraph 2: The controller and processor shall support the data protection officer in performing the tasks referred to in Article 39 by providing resources necessary to carry out those tasks and access to personal data and processing operations, and to maintain his or her expert knowledge.

`GDPR:art:38:3`

> GDPR Article 38 Position of the data protection officer, paragraph 3: The controller and processor shall ensure that the data protection officer does not receive any instructions regarding the exercise of those tasks. He or she shall not be dismissed or penalised by the controller or the processor for performing his tasks. The data protection officer shall directly report to the highest management level of the controller or the processor.

`GDPR:art:38:4`

> GDPR Article 38 Position of the data protection officer, paragraph 4: Data subjects may contact the data protection officer with regard to all issues related to processing of their personal data and to the exercise of their rights under this Regulation.

`GDPR:art:38:5`

> GDPR Article 38 Position of the data protection officer, paragraph 5: The data protection officer shall be bound by secrecy or confidentiality concerning the performance of his or her tasks, in accordance with Union or Member State law.

`GDPR:art:38:6`

> GDPR Article 38 Position of the data protection officer, paragraph 6: The data protection officer may fulfil other tasks and duties. The controller or processor shall ensure that any such tasks and duties do not result in a conflict of interests.

`GDPR:art:39:1`

> GDPR Article 39 Tasks of the data protection officer, paragraph 1: The data protection officer shall have at least the following tasks:
> (a) to inform and advise the controller or the processor and the employees who carry out processing of their obligations pursuant to this Regulation and to other Union or Member State data protection provisions;
> (b) to monitor compliance with this Regulation, with other Union or Member State data protection provisions and with the policies of the controller or processor in relation to the protection of personal data, including the assignment of responsibilities, awareness-raising and training of staff involved in processing operations, and the related audits;
> (c) to provide advice where requested as regards the data protection impact assessment and monitor its performance pursuant to Article 35;
> (d) to cooperate with the supervisory authority;
> (e) to act as the contact point for the supervisory authority on issues relating to processing, including the prior consultation referred to in Article 36, and to consult, where appropriate, with regard to any other matter.

`GDPR:art:39:2`

> GDPR Article 39 Tasks of the data protection officer, paragraph 2: The data protection officer shall in the performance of his or her tasks have due regard to the risk associated with processing operations, taking into account the nature, scope, context and purposes of processing.

**Answer**

```json
{"id": "q62", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q64

**Question:** Someone is misusing my data. Where can I complain, and in which country can I take them to court?

- v2 note: Art. 77(1) and 79(2)
- expected articles (v2): GDPR:art:77, GDPR:art:79
- suggested type: `direct_fact`
- regulations: GDPR
- evidence `GDPR:art:77:1`: "every data subject shall have the right to lodge a complaint with a supervisory authority"
- evidence `GDPR:art:79:2`: "such proceedings may be brought before the courts of the Member State where the data subject has his or her habitual residence"

**Candidate units (4)**

`GDPR:art:77:1`

> GDPR Article 77 Right to lodge a complaint with a supervisory authority, paragraph 1: Without prejudice to any other administrative or judicial remedy, every data subject shall have the right to lodge a complaint with a supervisory authority, in particular in the Member State of his or her habitual residence, place of work or place of the alleged infringement if the data subject considers that the processing of personal data relating to him or her infringes this Regulation.

`GDPR:art:77:2`

> GDPR Article 77 Right to lodge a complaint with a supervisory authority, paragraph 2: The supervisory authority with which the complaint has been lodged shall inform the complainant on the progress and the outcome of the complaint including the possibility of a judicial remedy pursuant to Article 78.

`GDPR:art:79:1`

> GDPR Article 79 Right to an effective judicial remedy against a controller or processor, paragraph 1: Without prejudice to any available administrative or non-judicial remedy, including the right to lodge a complaint with a supervisory authority pursuant to Article 77, each data subject shall have the right to an effective judicial remedy where he or she considers that his or her rights under this Regulation have been infringed as a result of the processing of his or her personal data in non-compliance with this Regulation.

`GDPR:art:79:2`

> GDPR Article 79 Right to an effective judicial remedy against a controller or processor, paragraph 2: Proceedings against a controller or a processor shall be brought before the courts of the Member State where the controller or processor has an establishment. Alternatively, such proceedings may be brought before the courts of the Member State where the data subject has his or her habitual residence, unless the controller or processor is a public authority of a Member State acting in the exercise of its public powers.

**Answer**

```json
{"id": "q64", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q66

**Question:** What kind of post-market surveillance system does a device manufacturer need, and what is the plan behind it?

- v2 note: Art. 83 and 84. Annex III holds the plan's content, not in expected
- expected articles (v2): MDR:art:83, MDR:art:84
- suggested type: `direct_fact`
- regulations: MDR
- evidence `MDR:art:83:1`: "manufacturers shall plan, establish, document, implement, maintain and update a post-market surveillance system"
- evidence `MDR:art:84`: "shall be based on a post-market surveillance plan, the requirements for which are set out in Section 1.1 of Annex III"

**Candidate units (5)**

`MDR:art:83:1`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 1: For each device, manufacturers shall plan, establish, document, implement, maintain and update a post-market surveillance system in a manner that is proportionate to the risk class and appropriate for the type of device. That system shall be an integral part of the manufacturer's quality management system referred to in Article 10(9).

`MDR:art:83:2`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 2: The post-market surveillance system shall be suited to actively and systematically gathering, recording and analysing relevant data on the quality, performance and safety of a device throughout its entire lifetime, and to drawing the necessary conclusions and to determining, implementing and monitoring any preventive and corrective actions.

`MDR:art:83:3`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 3: Data gathered by the manufacturer's post-market surveillance system shall in particular be used:
> (a) to update the benefit-risk determination and to improve the risk management as referred to in Chapter I of Annex I;
> (b) to update the design and manufacturing information, the instructions for use and the labelling;
> (c) to update the clinical evaluation;
> (d) to update the summary of safety and clinical performance referred to in Article 32;
> (e) for the identification of needs for preventive, corrective or field safety corrective action;
> (f) for the identification of options to improve the usability, performance and safety of the device;
> (g) when relevant, to contribute to the post-market surveillance of other devices; and
> (h) to detect and report trends in accordance with Article 88.
> The technical documentation shall be updated accordingly.

`MDR:art:83:4`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 4: If, in the course of the post-market surveillance, a need for preventive or corrective action or both is identified, the manufacturer shall implement the appropriate measures and inform the competent authorities concerned and, where applicable, the notified body. Where a serious incident is identified or a field safety corrective action is implemented, it shall be reported in accordance with Article 87.

`MDR:art:84`

> MDR Article 84 Post-market surveillance plan: The post-market surveillance system referred to in Article 83 shall be based on a post-market surveillance plan, the requirements for which are set out in Section 1.1 of Annex III. For devices other than custom-made devices, the post-market surveillance plan shall be part of the technical documentation specified in Annex II.

**Answer**

```json
{"id": "q66", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q68

**Question:** What does a manufacturer have to register in Eudamed about itself and about its device before selling it?

- v2 note: Art. 31(1) (itself) and 29(4) (device)
- expected articles (v2): MDR:art:29, MDR:art:31
- suggested type: `who_must_do_what`
- regulations: MDR
- evidence `MDR:art:29:4`: "the manufacturer shall enter or if, already provided, verify in Eudamed the information"
- evidence `MDR:art:31:1`: "manufacturers, authorised representatives and importers shall, in order to register, submit to the electronic system referred to in Article 30"

**Candidate units (12)**

`MDR:art:29:1`

> MDR Article 29 Registration of devices, paragraph 1: Before placing a device, other than a custom-made device, on the market, the manufacturer shall, in accordance with the rules of the issuing entity referred to in Article 27(2), assign a Basic UDI-DI as defined in Part C of Annex VI to the device and shall provide it to the UDI database together with the other core data elements referred to in Part B of Annex VI related to that device.

`MDR:art:29:2`

> MDR Article 29 Registration of devices, paragraph 2: Before placing on the market a system or procedure pack pursuant to Article 22(1) and (3), that is not a custom-made device, the natural or legal person responsible shall assign to the system or procedure pack, in compliance with the rules of the issuing entity, a Basic UDI-DI and shall provide it to the UDI database together with the other core data elements referred to in Part B of Annex VI related to that system or procedure pack.

`MDR:art:29:3`

> MDR Article 29 Registration of devices, paragraph 3: For devices that are the subject of a conformity assessment as referred to in Article 52(3) and in the second and third subparagraphs of Article 52(4), the assignment of a Basic UDI-DI referred to in paragraph 1 of this Article shall be done before the manufacturer applies to a notified body for that assessment.
> For the devices referred to in the first subparagraph, the notified body shall include a reference to the Basic UDI-DI on the certificate issued in accordance with point (a) of Section 4 of Chapter I of Annex XII and confirm in Eudamed that the information referred to in Section 2.2 of Part A of Annex VI is correct. After the issuing of the relevant certificate and before placing the device on the market, the manufacturer shall provide the Basic UDI-DI to the UDI database together with the other core data elements referred to in Part B of Annex VI related to that device.

`MDR:art:29:4`

> MDR Article 29 Registration of devices, paragraph 4: Before placing a device on the market, other than a custom-made device, the manufacturer shall enter or if, already provided, verify in Eudamed the information referred to in Section 2 of Part A of Annex VI, with the exception of Section 2.2 thereof, and shall thereafter keep the information updated.

`MDR:art:31:1`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 1: Before placing a device, other than a custom-made device, on the market, manufacturers, authorised representatives and importers shall, in order to register, submit to the electronic system referred to in Article 30 the information referred to in Section 1 of Part A of Annex VI, provided that they have not already registered in accordance with this Article. In cases where the conformity assessment procedure requires the involvement of a notified body pursuant to Article 52, the information referred to in Section 1 of Part A of Annex VI shall be provided to that electronic system before applying to the notified body.

`MDR:art:31:2`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 2: After having verified the data entered pursuant to paragraph 1, the competent authority shall obtain a single registration number (‘SRN’) from the electronic system referred to in Article 30 and issue it to the manufacturer, the authorised representative or the importer.

`MDR:art:31:3`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 3: The manufacturer shall use the SRN when applying to a notified body for conformity assessment and for accessing Eudamed in order to fulfil its obligations under Article 29.

`MDR:art:31:4`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 4: Within one week of any change occurring in relation to the information referred to in paragraph 1 of this Article, the economic operator shall update the data in the electronic system referred to in Article 30.

`MDR:art:31:5`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 5: Not later than one year after submission of the information in accordance with paragraph 1, and every second year thereafter, the economic operator shall confirm the accuracy of the data. In the event of a failure to do so within six months of those deadlines, any Member State may take appropriate corrective measures within its territory until that economic operator complies with that obligation.

`MDR:art:31:6`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 6: Without prejudice to the economic operator's responsibility for the data, the competent authority shall verify the confirmed data referred to in Section 1 of Part A of Annex VI.

`MDR:art:31:7`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 7: The data entered pursuant to paragraph 1 of this Article in the electronic system referred to in Article 30 shall be accessible to the public.

`MDR:art:31:8`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 8: The competent authority may use the data to charge the manufacturer, the authorised representative or the importer a fee pursuant to Article 111.

**Answer**

```json
{"id": "q68", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q70

**Question:** Our AI diagnostic device already has a post-market surveillance system under the MDR. Can we use it for the AI Act's post-market monitoring too?

- v2 note: AIA Art. 72(4) and MDR Art. 83(1)
- expected articles (v2): AIA:art:72, MDR:art:83
- suggested type: `cross_regulation`
- regulations: AIA, MDR
- evidence `AIA:art:72:4`: "integrating, as appropriate, the necessary elements described in paragraphs 1, 2 and 3 using the template"
- evidence `MDR:art:83:1`: "That system shall be an integral part of the manufacturer's quality management system"

**Candidate units (8)**

`AIA:art:72:1`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 1: Providers shall establish and document a post-market monitoring system in a manner that is proportionate to the nature of the AI technologies and the risks of the high-risk AI system.

`AIA:art:72:2`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 2: The post-market monitoring system shall actively and systematically collect, document and analyse relevant data which may be provided by deployers or which may be collected through other sources on the performance of high-risk AI systems throughout their lifetime, and which allow the provider to evaluate the continuous compliance of AI systems with the requirements set out in Chapter III, Section 2. Where relevant, post-market monitoring shall include an analysis of the interaction with other AI systems. This obligation shall not cover sensitive operational data of deployers which are law-enforcement authorities.

`AIA:art:72:3`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 3: The post-market monitoring system shall be based on a post-market monitoring plan. The post-market monitoring plan shall be part of the technical documentation referred to in Annex IV. The Commission shall adopt an implementing act laying down detailed provisions establishing a template for the post-market monitoring plan and the list of elements to be included in the plan by 2 February 2026. That implementing act shall be adopted in accordance with the examination procedure referred to in Article 98(2).

`AIA:art:72:4`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 4: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, where a post-market monitoring system and plan are already established under that legislation, in order to ensure consistency, avoid duplications and minimise additional burdens, providers shall have a choice of integrating, as appropriate, the necessary elements described in paragraphs 1, 2 and 3 using the template referred in paragraph 3 into systems and plans already existing under that legislation, provided that it achieves an equivalent level of protection.
> The first subparagraph of this paragraph shall also apply to high-risk AI systems referred to in point 5 of Annex III placed on the market or put into service by financial institutions that are subject to requirements under Union financial services law regarding their internal governance, arrangements or processes.

`MDR:art:83:1`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 1: For each device, manufacturers shall plan, establish, document, implement, maintain and update a post-market surveillance system in a manner that is proportionate to the risk class and appropriate for the type of device. That system shall be an integral part of the manufacturer's quality management system referred to in Article 10(9).

`MDR:art:83:2`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 2: The post-market surveillance system shall be suited to actively and systematically gathering, recording and analysing relevant data on the quality, performance and safety of a device throughout its entire lifetime, and to drawing the necessary conclusions and to determining, implementing and monitoring any preventive and corrective actions.

`MDR:art:83:3`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 3: Data gathered by the manufacturer's post-market surveillance system shall in particular be used:
> (a) to update the benefit-risk determination and to improve the risk management as referred to in Chapter I of Annex I;
> (b) to update the design and manufacturing information, the instructions for use and the labelling;
> (c) to update the clinical evaluation;
> (d) to update the summary of safety and clinical performance referred to in Article 32;
> (e) for the identification of needs for preventive, corrective or field safety corrective action;
> (f) for the identification of options to improve the usability, performance and safety of the device;
> (g) when relevant, to contribute to the post-market surveillance of other devices; and
> (h) to detect and report trends in accordance with Article 88.
> The technical documentation shall be updated accordingly.

`MDR:art:83:4`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 4: If, in the course of the post-market surveillance, a need for preventive or corrective action or both is identified, the manufacturer shall implement the appropriate measures and inform the competent authorities concerned and, where applicable, the notified body. Where a serious incident is identified or a field safety corrective action is implemented, it shall be reported in accordance with Article 87.

**Answer**

```json
{"id": "q70", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q72

**Question:** Can we train an AI system in a sandbox on personal data collected for something else, despite the GDPR's purpose limitation?

- v2 note: AIA Art. 59(1) and GDPR Art. 5(1)(b)
- expected articles (v2): AIA:art:59, GDPR:art:5
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:59:1:p1`: "personal data lawfully collected for other purposes may be processed solely for the purpose of developing, training and testing certain AI systems in the sandbox"
- evidence `GDPR:art:5:1`: "not further processed in a manner that is incompatible with those purposes"

**Candidate units (6)**

`AIA:art:59:1:p1`

> AIA Article 59 Further processing of personal data for developing certain AI systems in the public interest in the AI regulatory sandbox, paragraph 1: In the AI regulatory sandbox, personal data lawfully collected for other purposes may be processed solely for the purpose of developing, training and testing certain AI systems in the sandbox when all of the following conditions are met:
> (a) AI systems shall be developed for safeguarding substantial public interest by a public authority or another natural or legal person and in one or more of the following areas:
> (i) public safety and public health, including disease detection, diagnosis prevention, control and treatment and improvement of health care systems;
> (ii) a high level of protection and improvement of the quality of the environment, protection of biodiversity, protection against pollution, green transition measures, climate change mitigation and adaptation measures;
> (iii) energy sustainability;
> (iv) safety and resilience of transport systems and mobility, critical infrastructure and networks;
> (v) efficiency and quality of public administration and public services;
> (b) the data processed are necessary for complying with one or more of the requirements referred to in Chapter III, Section 2 where those requirements cannot effectively be fulfilled by processing anonymised, synthetic or other non-personal data;
> (c) there are effective monitoring mechanisms to identify if any high risks to the rights and freedoms of the data subjects, as referred to in Article 35 of Regulation (EU) 2016/679 and in Article 39 of Regulation (EU) 2018/1725, may arise during the sandbox experimentation, as well as response mechanisms to promptly mitigate those risks and, where necessary, stop the processing;
> (d) any personal data to be processed in the context of the sandbox are in a functionally separate, isolated and protected data processing environment under the control of the prospective provider and only authorised persons have access to those data;
> (e) providers can further share the originally collected data only in accordance with Union data protection law; any personal data created in the sandbox cannot be shared outside the sandbox;
> (f) any processing of personal data in the context of the sandbox neither leads to measures or decisions affecting the data subjects nor does it affect the application of their rights laid down in Union law on the protection of personal data;

`AIA:art:59:1:p2`

> AIA Article 59 Further processing of personal data for developing certain AI systems in the public interest in the AI regulatory sandbox, paragraph 1: (g) any personal data processed in the context of the sandbox are protected by means of appropriate technical and organisational measures and deleted once the participation in the sandbox has terminated or the personal data has reached the end of its retention period;
> (h) the logs of the processing of personal data in the context of the sandbox are kept for the duration of the participation in the sandbox, unless provided otherwise by Union or national law;
> (i) a complete and detailed description of the process and rationale behind the training, testing and validation of the AI system is kept together with the testing results as part of the technical documentation referred to in Annex IV;
> (j) a short summary of the AI project developed in the sandbox, its objectives and expected results is published on the website of the competent authorities; this obligation shall not cover sensitive operational data in relation to the activities of law enforcement, border control, immigration or asylum authorities.

`AIA:art:59:2`

> AIA Article 59 Further processing of personal data for developing certain AI systems in the public interest in the AI regulatory sandbox, paragraph 2: For the purposes of the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including safeguarding against and preventing threats to public security, under the control and responsibility of law enforcement authorities, the processing of personal data in AI regulatory sandboxes shall be based on a specific Union or national law and subject to the same cumulative conditions as referred to in paragraph 1.

`AIA:art:59:3`

> AIA Article 59 Further processing of personal data for developing certain AI systems in the public interest in the AI regulatory sandbox, paragraph 3: Paragraph 1 is without prejudice to Union or national law which excludes processing of personal data for other purposes than those explicitly mentioned in that law, as well as to Union or national law laying down the basis for the processing of personal data which is necessary for the purpose of developing, testing or training of innovative AI systems or any other legal basis, in compliance with Union law on the protection of personal data.

`GDPR:art:5:1`

> GDPR Article 5 Principles relating to processing of personal data, paragraph 1: Personal data shall be:
> (a) processed lawfully, fairly and in a transparent manner in relation to the data subject (‘lawfulness, fairness and transparency’);
> (b) collected for specified, explicit and legitimate purposes and not further processed in a manner that is incompatible with those purposes; further processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes shall, in accordance with Article 89(1), not be considered to be incompatible with the initial purposes (‘purpose limitation’);
> (c) adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed (‘data minimisation’);
> (d) accurate and, where necessary, kept up to date; every reasonable step must be taken to ensure that personal data that are inaccurate, having regard to the purposes for which they are processed, are erased or rectified without delay (‘accuracy’);
> (e) kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which the personal data are processed; personal data may be stored for longer periods insofar as the personal data will be processed solely for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) subject to implementation of the appropriate technical and organisational measures required by this Regulation in order to safeguard the rights and freedoms of the data subject (‘storage limitation’);
> (f) processed in a manner that ensures appropriate security of the personal data, including protection against unauthorised or unlawful processing and against accidental loss, destruction or damage, using appropriate technical or organisational measures (‘integrity and confidentiality’).

`GDPR:art:5:2`

> GDPR Article 5 Principles relating to processing of personal data, paragraph 2: The controller shall be responsible for, and be able to demonstrate compliance with, paragraph 1 (‘accountability’).

**Answer**

```json
{"id": "q72", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q74

**Question:** A Canadian company offers a general-purpose AI model in the EU and tracks its European users. Which EU representatives must it name?

- v2 note: AIA Art. 54(1) and GDPR Art. 27(1)
- expected articles (v2): AIA:art:54, GDPR:art:27
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:54:1`: "providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union"
- evidence `GDPR:art:27:1`: "the controller or the processor shall designate in writing a representative in the Union"

**Candidate units (11)**

`AIA:art:54:1`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 1: Prior to placing a general-purpose AI model on the Union market, providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union.

`AIA:art:54:2`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 2: The provider shall enable its authorised representative to perform the tasks specified in the mandate received from the provider.

`AIA:art:54:3`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 3: The authorised representative shall perform the tasks specified in the mandate received from the provider. It shall provide a copy of the mandate to the AI Office upon request, in one of the official languages of the institutions of the Union. For the purposes of this Regulation, the mandate shall empower the authorised representative to carry out the following tasks:
> (a) verify that the technical documentation specified in Annex XI has been drawn up and all obligations referred to in Article 53 and, where applicable, Article 55 have been fulfilled by the provider;
> (b) keep a copy of the technical documentation specified in Annex XI at the disposal of the AI Office and national competent authorities, for a period of 10 years after the general-purpose AI model has been placed on the market, and the contact details of the provider that appointed the authorised representative;
> (c) provide the AI Office, upon a reasoned request, with all the information and documentation, including that referred to in point (b), necessary to demonstrate compliance with the obligations in this Chapter;
> (d) cooperate with the AI Office and competent authorities, upon a reasoned request, in any action they take in relation to the general-purpose AI model, including when the model is integrated into AI systems placed on the market or put into service in the Union.

`AIA:art:54:4`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 4: The mandate shall empower the authorised representative to be addressed, in addition to or instead of the provider, by the AI Office or the competent authorities, on all issues related to ensuring compliance with this Regulation.

`AIA:art:54:5`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 5: The authorised representative shall terminate the mandate if it considers or has reason to consider the provider to be acting contrary to its obligations pursuant to this Regulation. In such a case, it shall also immediately inform the AI Office about the termination of the mandate and the reasons therefor.

`AIA:art:54:6`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 6: The obligation set out in this Article shall not apply to providers of general-purpose AI models that are released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available, unless the general-purpose AI models present systemic risks.

`GDPR:art:27:1`

> GDPR Article 27 Representatives of controllers or processors not established in the Union, paragraph 1: Where Article 3(2) applies, the controller or the processor shall designate in writing a representative in the Union.

`GDPR:art:27:2`

> GDPR Article 27 Representatives of controllers or processors not established in the Union, paragraph 2: The obligation laid down in paragraph 1 of this Article shall not apply to:
> (a) processing which is occasional, does not include, on a large scale, processing of special categories of data as referred to in Article 9(1) or processing of personal data relating to criminal convictions and offences referred to in Article 10, and is unlikely to result in a risk to the rights and freedoms of natural persons, taking into account the nature, context, scope and purposes of the processing; or
> (b) a public authority or body.

`GDPR:art:27:3`

> GDPR Article 27 Representatives of controllers or processors not established in the Union, paragraph 3: The representative shall be established in one of the Member States where the data subjects, whose personal data are processed in relation to the offering of goods or services to them, or whose behaviour is monitored, are.

`GDPR:art:27:4`

> GDPR Article 27 Representatives of controllers or processors not established in the Union, paragraph 4: The representative shall be mandated by the controller or processor to be addressed in addition to or instead of the controller or the processor by, in particular, supervisory authorities and data subjects, on all issues related to processing, for the purposes of ensuring compliance with this Regulation.

`GDPR:art:27:5`

> GDPR Article 27 Representatives of controllers or processors not established in the Union, paragraph 5: The designation of a representative by the controller or processor shall be without prejudice to legal actions which could be initiated against the controller or the processor themselves.

**Answer**

```json
{"id": "q74", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q76

**Question:** An employer uses AI to pick job applicants without human involvement. What must applicants be told under the AI Act and the GDPR?

- v2 note: AIA Art. 26(11); GDPR Art. 13(2)(f)
- expected articles (v2): AIA:art:26, GDPR:art:13
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:26:11`: "shall inform the natural persons that they are subject to the use of the high-risk AI system"
- evidence `GDPR:art:13:2`: "the existence of automated decision-making, including profiling"

**Candidate units (17)**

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

**Answer**

```json
{"id": "q76", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q78

**Question:** How must a high-risk AI system and the personal data it handles be protected against hackers?

- v2 note: AIA Art. 15(5) and GDPR Art. 32(1)
- expected articles (v2): AIA:art:15, GDPR:art:32
- suggested type: `cross_regulation`
- regulations: AIA, GDPR
- evidence `AIA:art:15:5`: "High-risk AI systems shall be resilient against attempts by unauthorised third parties to alter their use, outputs or performance"
- evidence `GDPR:art:32:1`: "appropriate technical and organisational measures to ensure a level of security appropriate to the risk"

**Candidate units (9)**

`AIA:art:15:1`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 1: High-risk AI systems shall be designed and developed in such a way that they achieve an appropriate level of accuracy, robustness, and cybersecurity, and that they perform consistently in those respects throughout their lifecycle.

`AIA:art:15:2`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 2: To address the technical aspects of how to measure the appropriate levels of accuracy and robustness set out in paragraph 1 and any other relevant performance metrics, the Commission shall, in cooperation with relevant stakeholders and organisations such as metrology and benchmarking authorities, encourage, as appropriate, the development of benchmarks and measurement methodologies.

`AIA:art:15:3`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 3: The levels of accuracy and the relevant accuracy metrics of high-risk AI systems shall be declared in the accompanying instructions of use.

`AIA:art:15:4`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 4: High-risk AI systems shall be as resilient as possible regarding errors, faults or inconsistencies that may occur within the system or the environment in which the system operates, in particular due to their interaction with natural persons or other systems. Technical and organisational measures shall be taken in this regard.
> The robustness of high-risk AI systems may be achieved through technical redundancy solutions, which may include backup or fail-safe plans.
> High-risk AI systems that continue to learn after being placed on the market or put into service shall be developed in such a way as to eliminate or reduce as far as possible the risk of possibly biased outputs influencing input for future operations (feedback loops), and as to ensure that any such feedback loops are duly addressed with appropriate mitigation measures.

`AIA:art:15:5`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 5: High-risk AI systems shall be resilient against attempts by unauthorised third parties to alter their use, outputs or performance by exploiting system vulnerabilities.
> The technical solutions aiming to ensure the cybersecurity of high-risk AI systems shall be appropriate to the relevant circumstances and the risks.
> The technical solutions to address AI specific vulnerabilities shall include, where appropriate, measures to prevent, detect, respond to, resolve and control for attacks trying to manipulate the training data set (data poisoning), or pre-trained components used in training (model poisoning), inputs designed to cause the AI model to make a mistake (adversarial examples or model evasion), confidentiality attacks or model flaws.

`GDPR:art:32:1`

> GDPR Article 32 Security of processing, paragraph 1: Taking into account the state of the art, the costs of implementation and the nature, scope, context and purposes of processing as well as the risk of varying likelihood and severity for the rights and freedoms of natural persons, the controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, including inter alia as appropriate:
> (a) the pseudonymisation and encryption of personal data;
> (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services;
> (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident;
> (d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing.

`GDPR:art:32:2`

> GDPR Article 32 Security of processing, paragraph 2: In assessing the appropriate level of security account shall be taken in particular of the risks that are presented by processing, in particular from accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data transmitted, stored or otherwise processed.

`GDPR:art:32:3`

> GDPR Article 32 Security of processing, paragraph 3: Adherence to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate compliance with the requirements set out in paragraph 1 of this Article.

`GDPR:art:32:4`

> GDPR Article 32 Security of processing, paragraph 4: The controller and processor shall take steps to ensure that any natural person acting under the authority of the controller or the processor who has access to personal data does not process them except on instructions from the controller, unless he or she is required to do so by Union or Member State law.

**Answer**

```json
{"id": "q78", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q80

**Question:** If I pull out of a study that tests a medical device, can the data collected so far still be used? What do the MDR and the GDPR say about taking back consent?

- v2 note: MDR Art. 62(5) and GDPR Art. 7(3)
- expected articles (v2): MDR:art:62, GDPR:art:7
- suggested type: `cross_regulation`
- regulations: MDR, GDPR
- evidence `MDR:art:62:5`: "shall not affect the activities already carried out and the use of data obtained based on informed consent before its withdrawal"
- evidence `GDPR:art:7:3`: "The data subject shall have the right to withdraw his or her consent at any time"

**Candidate units (12)**

`GDPR:art:7:1`

> GDPR Article 7 Conditions for consent, paragraph 1: Where processing is based on consent, the controller shall be able to demonstrate that the data subject has consented to processing of his or her personal data.

`GDPR:art:7:2`

> GDPR Article 7 Conditions for consent, paragraph 2: If the data subject's consent is given in the context of a written declaration which also concerns other matters, the request for consent shall be presented in a manner which is clearly distinguishable from the other matters, in an intelligible and easily accessible form, using clear and plain language. Any part of such a declaration which constitutes an infringement of this Regulation shall not be binding.

`GDPR:art:7:3`

> GDPR Article 7 Conditions for consent, paragraph 3: The data subject shall have the right to withdraw his or her consent at any time. The withdrawal of consent shall not affect the lawfulness of processing based on consent before its withdrawal. Prior to giving consent, the data subject shall be informed thereof. It shall be as easy to withdraw as to give consent.

`GDPR:art:7:4`

> GDPR Article 7 Conditions for consent, paragraph 4: When assessing whether consent is freely given, utmost account shall be taken of whether, inter alia, the performance of a contract, including the provision of a service, is conditional on consent to the processing of personal data that is not necessary for the performance of that contract.

`MDR:art:62:1`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 1: Clinical investigations shall be designed, authorised, conducted, recorded and reported in accordance with the provisions of this Article and of Articles 63 to 80, the acts adopted pursuant to Article 81, and Annex XV, where carried out as part of the clinical evaluation for conformity assessment purposes, for one or more of the following purposes:
> (a) to establish and verify that, under normal conditions of use, a device is designed, manufactured and packaged in such a way that it is suitable for one or more of the specific purposes listed in point (1) of Article 2, and achieves the performance intended as specified by its manufacturer;
> (b) to establish and verify the clinical benefits of a device as specified by its manufacturer;
> (c) to establish and verify the clinical safety of the device and to determine any undesirable side-effects, under normal conditions of use of the device, and assess whether they constitute acceptable risks when weighed against the benefits to be achieved by the device.

`MDR:art:62:2`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 2: Where the sponsor of a clinical investigation is not established in the Union, that sponsor shall ensure that a natural or legal person is established in the Union as its legal representative. Such legal representative shall be responsible for ensuring compliance with the sponsor's obligations pursuant to this Regulation, and shall be the addressee for all communications with the sponsor provided for in this Regulation. Any communication with that legal representative shall be deemed to be a communication with the sponsor.
> Member States may choose not to apply the first subparagraph to clinical investigations to be conducted solely on their territory, or on their territory and the territory of a third country, provided that they ensure that the sponsor establishes at least a contact person on their territory in respect of that clinical investigation who shall be the addressee for all communications with the sponsor provided for in this Regulation.

`MDR:art:62:3`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 3: Clinical investigations shall be designed and conducted in such a way that the rights, safety, dignity and well-being of the subjects participating in a clinical investigation are protected and prevail over all other interests and the clinical data generated are scientifically valid, reliable and robust.
> Clinical investigations shall be subject to scientific and ethical review. The ethical review shall be performed by an ethics committee in accordance with national law. Member States shall ensure that the procedures for review by ethics committees are compatible with the procedures set out in this Regulation for the assessment of the application for authorisation of a clinical investigation. At least one lay person shall participate in the ethical review.

`MDR:art:62:4:p1`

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

`MDR:art:62:4:p2`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 4: (l) the investigational device(s) in question conform(s) to the applicable general safety and performance requirements set out in Annex I apart from the aspects covered by the clinical investigation and that, with regard to those aspects, every precaution has been taken to protect the health and safety of the subjects. This includes, where appropriate, technical and biological safety testing and pre-clinical evaluation, as well as provisions in the field of occupational safety and accident prevention, taking into consideration the state of the art;
> (m) the requirements of Annex XV are fulfilled.

`MDR:art:62:5`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 5: Any subject, or, where the subject is not able to give informed consent, his or her legally designated representative, may, without any resulting detriment and without having to provide any justification, withdraw from the clinical investigation at any time by revoking his or her informed consent. Without prejudice to Directive 95/46/EC, the withdrawal of the informed consent shall not affect the activities already carried out and the use of data obtained based on informed consent before its withdrawal.

`MDR:art:62:6`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 6: The investigator shall be a person exercising a profession which is recognised in the Member State concerned as qualifying for the role of investigator on account of having the necessary scientific knowledge and experience in patient care. Other personnel involved in conducting a clinical investigation shall be suitably qualified, by education, training or experience in the relevant medical field and in clinical research methodology, to perform their tasks.

`MDR:art:62:7`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 7: The facilities where the clinical investigation is to be conducted shall be suitable for the clinical investigation and shall be similar to the facilities where the device is intended to be used.

**Answer**

```json
{"id": "q80", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q82

**Question:** Does the GDPR still apply once data has been fully anonymised?

- v2 note: Recital 26: no
- expected articles (v2): GDPR:rct:26
- suggested type: `condition_or_exception`
- regulations: GDPR
- evidence `GDPR:rct:26`: "The principles of data protection should therefore not apply to anonymous information"

**Candidate units (1)**

`GDPR:rct:26`

> GDPR Recital 26: The principles of data protection should apply to any information concerning an identified or identifiable natural person. Personal data which have undergone pseudonymisation, which could be attributed to a natural person by the use of additional information should be considered to be information on an identifiable natural person. To determine whether a natural person is identifiable, account should be taken of all the means reasonably likely to be used, such as singling out, either by the controller or by another person to identify the natural person directly or indirectly. To ascertain whether means are reasonably likely to be used to identify the natural person, account should be taken of all objective factors, such as the costs of and the amount of time required for identification, taking into consideration the available technology at the time of the processing and technological developments. The principles of data protection should therefore not apply to anonymous information, namely information which does not relate to an identified or identifiable natural person or to personal data rendered anonymous in such a manner that the data subject is not or no longer identifiable. This Regulation does not therefore concern the processing of such anonymous information, including for statistical or research purposes.

**Answer**

```json
{"id": "q82", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q84

**Question:** Which risk class does a COVID-19 self-test fall under?

- v2 note: In vitro diagnostics are classified by the IVDR (2017/746), not indexed; the MDR excludes them (Art. 1(6)(a))
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: MDR

**Answer**

```json
{"id": "q84", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "In vitro diagnostics are classified by the IVDR (2017/746), not indexed; the MDR excludes them (Art. 1(6)(a))", "grep_check": [{"pattern": "COVID", "hits": 0}, {"pattern": "self-test", "hits": 0}]}
```

## q86

**Question:** Within how many hours must a hospital send the early warning about a major cyberattack that exposed no personal data?

- v2 note: NIS2 (2022/2555), not indexed. GDPR Art. 33 covers personal data breaches only
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: GDPR

**Answer**

```json
{"id": "q86", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "NIS2 (2022/2555), not indexed. GDPR Art. 33 covers personal data breaches only", "grep_check": [{"pattern": "2022/2555", "hits": 0}, {"pattern": "early warning", "hits": 0}, {"pattern": "cyberattack", "hits": 2}]}
```

## q88

**Question:** How many monthly users make a platform a very large online platform?

- v2 note: Digital Services Act (2022/2065), not indexed; the AI Act mentions these platforms but not the user threshold
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "q88", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "Digital Services Act (2022/2065), not indexed; the AI Act mentions these platforms but not the user threshold", "grep_check": [{"pattern": "very large online platform", "hits": 3}, {"pattern": "45 million", "hits": 0}]}
```

## q90

**Question:** What is the minimum AES key length the GDPR requires for stored personal data?

- v2 note: GDPR Art. 32(1)(a) names encryption as a security measure but sets no algorithm or key length. Correct answer: no fixed key length; appropriate measures such as encryption
- expected articles (v2): GDPR:art:32
- suggested type: `no_fixed_value`
- regulations: GDPR
- evidence `GDPR:art:32:1`: "(a) the pseudonymisation and encryption of personal data"

**Candidate units (4)**

`GDPR:art:32:1`

> GDPR Article 32 Security of processing, paragraph 1: Taking into account the state of the art, the costs of implementation and the nature, scope, context and purposes of processing as well as the risk of varying likelihood and severity for the rights and freedoms of natural persons, the controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, including inter alia as appropriate:
> (a) the pseudonymisation and encryption of personal data;
> (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services;
> (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident;
> (d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing.

`GDPR:art:32:2`

> GDPR Article 32 Security of processing, paragraph 2: In assessing the appropriate level of security account shall be taken in particular of the risks that are presented by processing, in particular from accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data transmitted, stored or otherwise processed.

`GDPR:art:32:3`

> GDPR Article 32 Security of processing, paragraph 3: Adherence to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate compliance with the requirements set out in paragraph 1 of this Article.

`GDPR:art:32:4`

> GDPR Article 32 Security of processing, paragraph 4: The controller and processor shall take steps to ensure that any natural person acting under the authority of the controller or the processor who has access to personal data does not process them except on instructions from the controller, unless he or she is required to do so by Union or Member State law.

**Answer**

```json
{"id": "q90", "type": "no_fixed_value", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": true, "answerable": true}
```

## q92

**Question:** Who owns the copyright in a picture made with an AI image generator?

- v2 note: Copyright ownership of AI output is not covered; AIA Art. 53 only requires a copyright policy from GPAI providers
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: AIA

**Answer**

```json
{"id": "q92", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "Copyright ownership of AI output is not covered; AIA Art. 53 only requires a copyright policy from GPAI providers", "grep_check": [{"pattern": "copyright", "hits": 8}]}
```

## q94

**Question:** How many days does the EU medicines agency have to assess a new medicine before it can be approved?

- v2 note: Medicines law (Regulation 726/2004, Directive 2001/83/EC), not indexed. The MDR consultation deadlines concern device assessments
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: MDR

**Answer**

```json
{"id": "q94", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "Medicines law (Regulation 726/2004, Directive 2001/83/EC), not indexed. The MDR consultation deadlines concern device assessments", "grep_check": [{"pattern": "marketing authorisation", "hits": 2}, {"pattern": "726/2004", "hits": 3}]}
```

## q96

**Question:** How many employees does the Italian data protection authority have?

- v2 note: A specific national figure; GDPR Art. 52(4) only requires sufficient resources
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: GDPR

**Answer**

```json
{"id": "q96", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "A specific national figure; GDPR Art. 52(4) only requires sufficient resources", "grep_check": [{"pattern": "Garante", "hits": 0}, {"pattern": "Italian", "hits": 0}]}
```

## q98

**Question:** How much compensation do I get if my flight is delayed by four hours?

- v2 note: Regulation 261/2004, off topic
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "q98", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "Regulation 261/2004, off topic", "grep_check": [{"pattern": "flight", "hits": 0}, {"pattern": "261/2004", "hits": 0}]}
```

## q100

**Question:** What notice period must a software engineer in Spain give before quitting?

- v2 note: Spanish labour law, off topic
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_national_law`
- regulations: (to fill in)

**Answer**

```json
{"id": "q100", "type": "unanswerable_national_law", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "Spanish labour law, off topic", "grep_check": [{"pattern": "notice period", "hits": 0}, {"pattern": "resign", "hits": 1}]}
```
