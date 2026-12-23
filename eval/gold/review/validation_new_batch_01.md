# New questions: validation_new_batch_01 (18 drafts)

Written by `python eval/gold/new_questions.py draft`. Drafted by `qwen/qwen3.8-27b` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `validation_new_batch_01.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; an edit changes the wording only.
The gold may be other units than the sampled passage.

## validation-n001

**Draft question:** By what date must EU countries post online instructions for reaching their AI oversight contact points?

- model's answer: The states must publish details on reaching their contact points electronically by 2 August 2025.
- intended type: `condition_or_exception`
- act: AIA; title: Designation of national competent authorities and single points of contact
- draw: 1

**Sampled passage** `AIA:art:70:2`

> AIA Article 70 Designation of national competent authorities and single points of contact, paragraph 2: Member States shall communicate to the Commission the identity of the notifying authorities and the market surveillance authorities and the tasks of those authorities, as well as any subsequent changes thereto. Member States shall make publicly available information on how competent authorities and single points of contact can be contacted, through electronic communication means by 2 August 2025. Member States shall designate a market surveillance authority to act as the single point of contact for this Regulation, and shall notify the Commission of the identity of the single point of contact. The Commission shall make a list of the single points of contact publicly available.

Neighbour `AIA:art:70:1`

> AIA Article 70 Designation of national competent authorities and single points of contact, paragraph 1: Each Member State shall establish or designate as national competent authorities at least one notifying authority and at least one market surveillance authority for the purposes of this Regulation. Those national competent authorities shall exercise their powers independently, impartially and without bias so as to safeguard the objectivity of their activities and tasks, and to ensure the application and implementation of this Regulation. The members of those authorities shall refrain from any action incompatible with their duties. Provided that those principles are observed, such activities and tasks may be performed by one or more designated authorities, in accordance with the organisational needs of the Member State.

Neighbour `AIA:art:70:3`

> AIA Article 70 Designation of national competent authorities and single points of contact, paragraph 3: Member States shall ensure that their national competent authorities are provided with adequate technical, financial and human resources, and with infrastructure to fulfil their tasks effectively under this Regulation. In particular, the national competent authorities shall have a sufficient number of personnel permanently available whose competences and expertise shall include an in-depth understanding of AI technologies, data and data computing, personal data protection, cybersecurity, fundamental rights, health and safety risks and knowledge of existing standards and legal requirements. Member States shall assess and, if necessary, update competence and resource requirements referred to in this paragraph on an annual basis.

**Answer**

```json
{"id": "validation-n001", "question": "By what date must EU countries post online instructions for reaching their AI oversight contact points?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n002

**Draft question:** Which main topics does the AI Act cover regarding market entry, high-risk systems, transparency, and small business support?

- model's answer: It addresses market access, prohibited practices, high-risk system requirements, transparency rules, general-purpose models, oversight, and innovation support for small businesses.
- intended type: `condition_or_exception`
- act: AIA; title: Subject matter`
- draw: 2

**Sampled passage** `AIA:art:1:2`

> AIA Article 1 Subject matter`, paragraph 2: This Regulation lays down:
> (a) harmonised rules for the placing on the market, the putting into service, and the use of AI systems in the Union;
> (b) prohibitions of certain AI practices;
> (c) specific requirements for high-risk AI systems and obligations for operators of such systems;
> (d) harmonised transparency rules for certain AI systems;
> (e) harmonised rules for the placing on the market of general-purpose AI models;
> (f) rules on market monitoring, market surveillance, governance and enforcement;
> (g) measures to support innovation, with a particular focus on SMEs, including start-ups.

Neighbour `AIA:art:1:1`

> AIA Article 1 Subject matter`, paragraph 1: The purpose of this Regulation is to improve the functioning of the internal market and promote the uptake of human-centric and trustworthy artificial intelligence (AI), while ensuring a high level of protection of health, safety, fundamental rights enshrined in the Charter, including democracy, the rule of law and environmental protection, against the harmful effects of AI systems in the Union and supporting innovation.

**Answer**

```json
{"id": "validation-n002", "question": "Which main topics does the AI Act cover regarding market entry, high-risk systems, transparency, and small business support?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n004

**Draft question:** If a high-risk AI system keeps violating rules, who must restrict, prohibit or pull it from the market?

- model's answer: Market surveillance authorities must restrict, prohibit, recall or withdraw persistently non-compliant high-risk AI systems from the market.
- intended type: `who_must_do_what`
- act: AIA; title: Formal non-compliance
- draw: 4

**Sampled passage** `AIA:art:83:2`

> AIA Article 83 Formal non-compliance, paragraph 2: Where the non-compliance referred to in paragraph 1 persists, the market surveillance authority of the Member State concerned shall take appropriate and proportionate measures to restrict or prohibit the high-risk AI system being made available on the market or to ensure that it is recalled or withdrawn from the market without delay.

Neighbour `AIA:art:83:1`

> AIA Article 83 Formal non-compliance, paragraph 1: Where the market surveillance authority of a Member State makes one of the following findings, it shall require the relevant provider to put an end to the non-compliance concerned, within a period it may prescribe:
> (a) the CE marking has been affixed in violation of Article 48;
> (b) the CE marking has not been affixed;
> (c) the EU declaration of conformity referred to in Article 47 has not been drawn up;
> (d) the EU declaration of conformity referred to in Article 47 has not been drawn up correctly;
> (e) the registration in the EU database referred to in Article 71 has not been carried out;
> (f) where applicable, no authorised representative has been appointed;
> (g) technical documentation is not available.

**Answer**

```json
{"id": "validation-n004", "question": "If a high-risk AI system keeps violating rules, who must restrict, prohibit or pull it from the market?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n005

**Draft question:** Can someone participating in real-world testing of a high-risk AI system stop their participation and request their data be deleted without providing a reason?

- model's answer: If an individual takes part in real-world testing of a high-risk AI system, they can stop at any moment without giving a reason and ask for their personal information to be erased forever.
- intended type: `direct_fact`
- act: AIA; title: Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes
- draw: 5

**Sampled passage** `AIA:art:60:5`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 5: Any subjects of the testing in real world conditions, or their legally designated representative, as appropriate, may, without any resulting detriment and without having to provide any justification, withdraw from the testing at any time by revoking their informed consent and may request the immediate and permanent deletion of their personal data. The withdrawal of the informed consent shall not affect the activities already carried out.

Neighbour `AIA:art:60:4:p2`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 4: (f) the testing in real world conditions does not last longer than necessary to achieve its objectives and in any case not longer than six months, which may be extended for an additional period of six months, subject to prior notification by the provider or prospective provider to the market surveillance authority, accompanied by an explanation of the need for such an extension;
> (g) the subjects of the testing in real world conditions who are persons belonging to vulnerable groups due to their age or disability, are appropriately protected;
> (h) where a provider or prospective provider organises the testing in real world conditions in cooperation with one or more deployers or prospective deployers, the latter have been informed of all aspects of the testing that are relevant to their decision to participate, and given the relevant instructions for use of the AI system referred to in Article 13; the provider or prospective provider and the deployer or prospective deployer shall conclude an agreement specifying their roles and responsibilities with a view to ensuring compliance with the provisions for testing in real world conditions under this Regulation and under other applicable Union and national law;
> (i) the subjects of the testing in real world conditions have given informed consent in accordance with Article 61, or in the case of law enforcement, where the seeking of informed consent would prevent the AI system from being tested, the testing itself and the outcome of the testing in the real world conditions shall not have any negative effect on the subjects, and their personal data shall be deleted after the test is performed;
> (j) the testing in real world conditions is effectively overseen by the provider or prospective provider, as well as by deployers or prospective deployers through persons who are suitably qualified in the relevant field and have the necessary capacity, training and authority to perform their tasks;
> (k) the predictions, recommendations or decisions of the AI system can be effectively reversed and disregarded.

Neighbour `AIA:art:60:6`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 6: In accordance with Article 75, Member States shall confer on their market surveillance authorities the powers of requiring providers and prospective providers to provide information, of carrying out unannounced remote or on-site inspections, and of performing checks on the conduct of the testing in real world conditions and the related high-risk AI systems. Market surveillance authorities shall use those powers to ensure the safe development of testing in real world conditions.

**Answer**

```json
{"id": "validation-n005", "question": "Can someone participating in real-world testing of a high-risk AI system stop their participation and request their data be deleted without providing a reason?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n006

**Draft question:** How frequently must the European Commission's coordination group for medical device notified bodies hold meetings?

- model's answer: At least once a year.
- intended type: `direct_fact`
- act: MDR; title: Coordination of notified bodies
- draw: 6

**Sampled passage** `MDR:art:49`

> MDR Article 49 Coordination of notified bodies: The Commission shall ensure that appropriate coordination and cooperation between notified bodies is put in place and operated in the form of a coordination group of notified bodies in the field of medical devices, including in vitro diagnostic medical devices. This group shall meet on a regular basis and at least annually.
> The bodies notified under this Regulation shall participate in the work of that group.
> The Commission may establish the specific arrangements for the functioning of the coordination group of notified bodies.

**Answer**

```json
{"id": "validation-n006", "question": "How frequently must the European Commission's coordination group for medical device notified bodies hold meetings?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n007

**Draft question:** How should the reporting structure differ for GDPR staff supporting the Board versus those assisting the Supervisor?

- model's answer: GDPR staff helping the Board must report separately from staff assisting the Supervisor directly.
- intended type: `who_must_do_what`
- act: GDPR; title: Secretariat
- draw: 7

**Sampled passage** `GDPR:art:75:3`

> GDPR Article 75 Secretariat, paragraph 3: The staff of the European Data Protection Supervisor involved in carrying out the tasks conferred on the Board by this Regulation shall be subject to separate reporting lines from the staff involved in carrying out tasks conferred on the European Data Protection Supervisor.

Neighbour `GDPR:art:75:2`

> GDPR Article 75 Secretariat, paragraph 2: The secretariat shall perform its tasks exclusively under the instructions of the Chair of the Board.

Neighbour `GDPR:art:75:4`

> GDPR Article 75 Secretariat, paragraph 4: Where appropriate, the Board and the European Data Protection Supervisor shall establish and publish a Memorandum of Understanding implementing this Article, determining the terms of their cooperation, and applicable to the staff of the European Data Protection Supervisor involved in carrying out the tasks conferred on the Board by this Regulation.

**Answer**

```json
{"id": "validation-n007", "question": "How should the reporting structure differ for GDPR staff supporting the Board versus those assisting the Supervisor?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n008

**Draft question:** When the Commission carries out evaluations and reviews, what inputs from other bodies must it take into account?

- model's answer: When completing evaluations and reviews, the Commission must consider the positions and findings from the Board, European Parliament, Council, and other relevant bodies or sources.
- intended type: `condition_or_exception`
- act: AIA; title: Evaluation and review
- draw: 8

**Sampled passage** `AIA:art:112:9`

> AIA Article 112 Evaluation and review, paragraph 9: In carrying out the evaluations and reviews referred to in paragraphs 1 to 7, the Commission shall take into account the positions and findings of the Board, of the European Parliament, of the Council, and of other relevant bodies or sources.

Neighbour `AIA:art:112:8`

> AIA Article 112 Evaluation and review, paragraph 8: For the purposes of paragraphs 1 to 7, the Board, the Member States and national competent authorities shall provide the Commission with information upon its request and without undue delay.

Neighbour `AIA:art:112:10`

> AIA Article 112 Evaluation and review, paragraph 10: The Commission shall, if necessary, submit appropriate proposals to amend this Regulation, in particular taking into account developments in technology, the effect of AI systems on health and safety, and on fundamental rights, and in light of the state of progress in the information society.

**Answer**

```json
{"id": "validation-n008", "question": "When the Commission carries out evaluations and reviews, what inputs from other bodies must it take into account?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n009

**Draft question:** Can EU member states charge fees for Medical Device Regulation activities, and if so, what rules apply to setting those amounts?

- model's answer: Yes, Member States may charge fees for MDR activities, but they must set the amounts transparently based on cost-recovery principles.
- intended type: `direct_fact`
- act: MDR; title: Levying of fees
- draw: 9

**Sampled passage** `MDR:art:111:1`

> MDR Article 111 Levying of fees, paragraph 1: This Regulation shall be without prejudice to the possibility for Member States to levy fees for the activities set out in this Regulation, provided that the level of the fees is set in a transparent manner and on the basis of cost-recovery principles.

Neighbour `MDR:art:111:2`

> MDR Article 111 Levying of fees, paragraph 2: Member States shall inform the Commission and the other Member States at least three months before the structure and level of fees is to be adopted. The structure and level of fees shall be made publicly available on request.

**Answer**

```json
{"id": "validation-n009", "question": "Can EU member states charge fees for Medical Device Regulation activities, and if so, what rules apply to setting those amounts?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n010

**Draft question:** For specific quality management duties, can a notified body use external consultants or subcontractors instead of their own staff?

- model's answer: These must be hired directly by the notified body, not contracted from outside organizations.
- intended type: `direct_fact`
- act: MDR; title: Requirements relating to notified bodies
- draw: 10

**Sampled passage** `MDR:art:36:1`

> MDR Article 36 Requirements relating to notified bodies, paragraph 1: Notified bodies shall fulfil the tasks for which they are designated in accordance with this Regulation. They shall satisfy the organisational and general requirements and the quality management, resource and process requirements that are necessary to fulfil those tasks. In particular, notified bodies shall comply with Annex VII.
> In order to meet the requirements referred to in the first subparagraph, notified bodies shall have permanent availability of sufficient administrative, technical and scientific personnel in accordance with Section 3.1.1 of Annex VII and personnel with relevant clinical expertise in accordance with Section 3.2.4 of Annex VII, where possible employed by the notified body itself.
> The personnel referred to in Sections 3.2.3 and 3.2.7 of Annex VII shall be employed by the notified body itself and shall not be external experts or subcontractors.

Neighbour `MDR:art:36:2`

> MDR Article 36 Requirements relating to notified bodies, paragraph 2: Notified bodies shall make available and submit upon request all relevant documentation, including the manufacturer's documentation, to the authority responsible for notified bodies to allow it to conduct its assessment, designation, notification, monitoring and surveillance activities and to facilitate the assessment outlined in this Chapter.

**Answer**

```json
{"id": "validation-n010", "question": "For specific quality management duties, can a notified body use external consultants or subcontractors instead of their own staff?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n011

**Draft question:** How often must the Commission report on the evaluation of the AI Act to Parliament and the Council after August 2029?

- model's answer: The report is due by 2 August 2029 and must be repeated every four years.
- intended type: `number_deadline_amount`
- act: AIA; title: Evaluation and review
- draw: 11

**Sampled passage** `AIA:art:112:3`

> AIA Article 112 Evaluation and review, paragraph 3: By 2 August 2029 and every four years thereafter, the Commission shall submit a report on the evaluation and review of this Regulation to the European Parliament and to the Council. The report shall include an assessment with regard to the structure of enforcement and the possible need for a Union agency to resolve any identified shortcomings. On the basis of the findings, that report shall, where appropriate, be accompanied by a proposal for amendment of this Regulation. The reports shall be made public.

Neighbour `AIA:art:112:2`

> AIA Article 112 Evaluation and review, paragraph 2: By 2 August 2028 and every four years thereafter, the Commission shall evaluate and report to the European Parliament and to the Council on the following:
> (a) the need for amendments extending existing area headings or adding new area headings in Annex III;
> (b) amendments to the list of AI systems requiring additional transparency measures in Article 50;
> (c) amendments enhancing the effectiveness of the supervision and governance system.

Neighbour `AIA:art:112:4`

> AIA Article 112 Evaluation and review, paragraph 4: The reports referred to in paragraph 2 shall pay specific attention to the following:
> (a) the status of the financial, technical and human resources of the national competent authorities in order to effectively perform the tasks assigned to them under this Regulation;
> (b) the state of penalties, in particular administrative fines as referred to in Article 99(1), applied by Member States for infringements of this Regulation;
> (c) adopted harmonised standards and common specifications developed to support this Regulation;
> (d) the number of undertakings that enter the market after the entry into application of this Regulation, and how many of them are SMEs.

**Answer**

```json
{"id": "validation-n011", "question": "How often must the Commission report on the evaluation of the AI Act to Parliament and the Council after August 2029?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n012

**Draft question:** When must a notifying body use the specific steps for extending the scope versus other changes to a notification?

- model's answer: For expanding the scope of a notification, the steps from the earlier sections are used, but for other modifications, the later listed steps apply.
- intended type: `condition_or_exception`
- act: AIA; title: Changes to notifications
- draw: 12

**Sampled passage** `AIA:art:36:2`

> AIA Article 36 Changes to notifications, paragraph 2: The procedures laid down in Articles 29 and 30 shall apply to extensions of the scope of the notification.
> For changes to the notification other than extensions of its scope, the procedures laid down in paragraphs (3) to (9) shall apply.

Neighbour `AIA:art:36:1`

> AIA Article 36 Changes to notifications, paragraph 1: The notifying authority shall notify the Commission and the other Member States of any relevant changes to the notification of a notified body via the electronic notification tool referred to in Article 30(2).

Neighbour `AIA:art:36:3`

> AIA Article 36 Changes to notifications, paragraph 3: Where a notified body decides to cease its conformity assessment activities, it shall inform the notifying authority and the providers concerned as soon as possible and, in the case of a planned cessation, at least one year before ceasing its activities. The certificates of the notified body may remain valid for a period of nine months after cessation of the notified body’s activities, on condition that another notified body has confirmed in writing that it will assume responsibilities for the high-risk AI systems covered by those certificates. The latter notified body shall complete a full assessment of the high-risk AI systems affected by the end of that nine-month-period before issuing new certificates for those systems. Where the notified body has ceased its activity, the notifying authority shall withdraw the designation.

**Answer**

```json
{"id": "validation-n012", "question": "When must a notifying body use the specific steps for extending the scope versus other changes to a notification?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n013

**Draft question:** Do translations or repackaging a medical device count as a compliance-affecting modification under the MDR?

- model's answer: Changes like translating information or repackaging a device are not considered modifications that affect compliance, provided the original sterile condition is preserved if applicable.
- intended type: `condition_or_exception`
- act: MDR; title: Cases in which obligations of manufacturers apply to importers, distributors or other persons
- draw: 13

**Sampled passage** `MDR:art:16:2`

> MDR Article 16 Cases in which obligations of manufacturers apply to importers, distributors or other persons, paragraph 2: For the purposes of point (c) of paragraph 1, the following shall not be considered to be a modification of a device that could affect its compliance with the applicable requirements:
> (a) provision, including translation, of the information supplied by the manufacturer, in accordance with Section 23 of Annex I, relating to a device already placed on the market and of further information which is necessary in order to market the device in the relevant Member State;
> (b) changes to the outer packaging of a device already placed on the market, including a change of pack size, if the repackaging is necessary in order to market the device in the relevant Member State and if it is carried out in such conditions that the original condition of the device cannot be affected by it. In the case of devices placed on the market in sterile condition, it shall be presumed that the original condition of the device is adversely affected if the packaging that is necessary for maintaining the sterile condition is opened, damaged or otherwise negatively affected by the repackaging.

Neighbour `MDR:art:16:1`

> MDR Article 16 Cases in which obligations of manufacturers apply to importers, distributors or other persons, paragraph 1: A distributor, importer or other natural or legal person shall assume the obligations incumbent on manufacturers if it does any of the following:
> (a) makes available on the market a device under its name, registered trade name or registered trade mark, except in cases where a distributor or importer enters into an agreement with a manufacturer whereby the manufacturer is identified as such on the label and is responsible for meeting the requirements placed on manufacturers in this Regulation;
> (b) changes the intended purpose of a device already placed on the market or put into service;
> (c) modifies a device already placed on the market or put into service in such a way that compliance with the applicable requirements may be affected.
> The first subparagraph shall not apply to any person who, while not considered a manufacturer as defined in point (30) of Article 2, assembles or adapts for an individual patient a device already on the market without changing its intended purpose.

Neighbour `MDR:art:16:3`

> MDR Article 16 Cases in which obligations of manufacturers apply to importers, distributors or other persons, paragraph 3: A distributor or importer that carries out any of the activities mentioned in points (a) and (b) of paragraph 2 shall indicate on the device or, where that is impracticable, on its packaging or in a document accompanying the device, the activity carried out together with its name, registered trade name or registered trade mark, registered place of business and the address at which it can be contacted, so that its location can be established.
> Distributors and importers shall ensure that they have in place a quality management system that includes procedures which ensure that the translation of information is accurate and up-to-date, and that the activities mentioned in points (a) and (b) of paragraph 2 are performed by a means and under conditions that preserve the original condition of the device and that the packaging of the repackaged device is not defective, of poor quality or untidy. The quality management system shall cover, inter alia, procedures ensuring that the distributor or importer is informed of any corrective action taken by the manufacturer in relation to the device in question in order to respond to safety issues or to bring it into conformity with this Regulation.

**Answer**

```json
{"id": "validation-n013", "question": "Do translations or repackaging a medical device count as a compliance-affecting modification under the MDR?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n014

**Draft question:** By 2028, who needs to review how well the AI Office is running and report the outcome to lawmakers?

- model's answer: By mid-2028, the European Commission must assess the AI Office's capabilities and resources, then share its findings with the Parliament and Council.
- intended type: `who_must_do_what`
- act: AIA; title: Evaluation and review
- draw: 14

**Sampled passage** `AIA:art:112:5`

> AIA Article 112 Evaluation and review, paragraph 5: By 2 August 2028, the Commission shall evaluate the functioning of the AI Office, whether the AI Office has been given sufficient powers and competences to fulfil its tasks, and whether it would be relevant and needed for the proper implementation and enforcement of this Regulation to upgrade the AI Office and its enforcement competences and to increase its resources. The Commission shall submit a report on its evaluation to the European Parliament and to the Council.

Neighbour `AIA:art:112:4`

> AIA Article 112 Evaluation and review, paragraph 4: The reports referred to in paragraph 2 shall pay specific attention to the following:
> (a) the status of the financial, technical and human resources of the national competent authorities in order to effectively perform the tasks assigned to them under this Regulation;
> (b) the state of penalties, in particular administrative fines as referred to in Article 99(1), applied by Member States for infringements of this Regulation;
> (c) adopted harmonised standards and common specifications developed to support this Regulation;
> (d) the number of undertakings that enter the market after the entry into application of this Regulation, and how many of them are SMEs.

Neighbour `AIA:art:112:6`

> AIA Article 112 Evaluation and review, paragraph 6: By 2 August 2028 and every four years thereafter, the Commission shall submit a report on the review of the progress on the development of standardisation deliverables on the energy-efficient development of general-purpose AI models, and asses the need for further measures or actions, including binding measures or actions. The report shall be submitted to the European Parliament and to the Council, and it shall be made public.

**Answer**

```json
{"id": "validation-n014", "question": "By 2028, who needs to review how well the AI Office is running and report the outcome to lawmakers?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n015

**Draft question:** How long do the European Parliament and Council have to object to a new AI rule before it becomes active?

- model's answer: Delegated acts take effect after three months unless the European Parliament or the Council objects.
- intended type: `number_deadline_amount`
- act: AIA; title: Exercise of the delegation
- draw: 15

**Sampled passage** `AIA:art:97:6`

> AIA Article 97 Exercise of the delegation, paragraph 6: Any delegated act adopted pursuant to Article 6(6) or (7), Article 7(1) or (3), Article 11(3), Article 43(5) or (6), Article 47(5), Article 51(3), Article 52(4) or Article 53(5) or (6) shall enter into force only if no objection has been expressed by either the European Parliament or the Council within a period of three months of notification of that act to the European Parliament and the Council or if, before the expiry of that period, the European Parliament and the Council have both informed the Commission that they will not object. That period shall be extended by three months at the initiative of the European Parliament or of the Council.

Neighbour `AIA:art:97:5`

> AIA Article 97 Exercise of the delegation, paragraph 5: As soon as it adopts a delegated act, the Commission shall notify it simultaneously to the European Parliament and to the Council.

**Answer**

```json
{"id": "validation-n015", "question": "How long do the European Parliament and Council have to object to a new AI rule before it becomes active?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n016

**Draft question:** How long does the EU data protection board normally have to reach a decision on a case they review?

- model's answer: The General Data Protection Board must adopt its opinion within eight weeks, extendable by six more weeks for complex issues.
- intended type: `number_deadline_amount`
- act: GDPR; title: Opinion of the Board
- draw: 16

**Sampled passage** `GDPR:art:64:3`

> GDPR Article 64 Opinion of the Board, paragraph 3: In the cases referred to in paragraphs 1 and 2, the Board shall issue an opinion on the matter submitted to it provided that it has not already issued an opinion on the same matter. That opinion shall be adopted within eight weeks by simple majority of the members of the Board. That period may be extended by a further six weeks, taking into account the complexity of the subject matter. Regarding the draft decision referred to in paragraph 1 circulated to the members of the Board in accordance with paragraph 5, a member which has not objected within a reasonable period indicated by the Chair, shall be deemed to be in agreement with the draft decision.

Neighbour `GDPR:art:64:2`

> GDPR Article 64 Opinion of the Board, paragraph 2: Any supervisory authority, the Chair of the Board or the Commission may request that any matter of general application or producing effects in more than one Member State be examined by the Board with a view to obtaining an opinion, in particular where a competent supervisory authority does not comply with the obligations for mutual assistance in accordance with Article 61 or for joint operations in accordance with Article 62.

Neighbour `GDPR:art:64:4`

> GDPR Article 64 Opinion of the Board, paragraph 4: Supervisory authorities and the Commission shall, without undue delay, communicate by electronic means to the Board, using a standardised format any relevant information, including as the case may be a summary of the facts, the draft decision, the grounds which make the enactment of such measure necessary, and the views of other supervisory authorities concerned.

**Answer**

```json
{"id": "validation-n016", "question": "How long does the EU data protection board normally have to reach a decision on a case they review?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n018

**Draft question:** How long does the Commission's power to adopt specific delegated acts last, starting in August 2024?

- model's answer: For the specific powers mentioned, the European Commission's authority lasts five years, starting 1 August 2024.
- intended type: `direct_fact`
- act: AIA; title: Exercise of the delegation
- draw: 18

**Sampled passage** `AIA:art:97:2`

> AIA Article 97 Exercise of the delegation, paragraph 2: The power to adopt delegated acts referred to in Article 6(6) and (7), Article 7(1) and (3), Article 11(3), Article 43(5) and (6), Article 47(5), Article 51(3), Article 52(4) and Article 53(5) and (6) shall be conferred on the Commission for a period of five years from 1 August 2024. The Commission shall draw up a report in respect of the delegation of power not later than nine months before the end of the five-year period. The delegation of power shall be tacitly extended for periods of an identical duration, unless the European Parliament or the Council opposes such extension not later than three months before the end of each period.

Neighbour `AIA:art:97:1`

> AIA Article 97 Exercise of the delegation, paragraph 1: The power to adopt delegated acts is conferred on the Commission subject to the conditions laid down in this Article.

Neighbour `AIA:art:97:3`

> AIA Article 97 Exercise of the delegation, paragraph 3: The delegation of power referred to in Article 6(6) and (7), Article 7(1) and (3), Article 11(3), Article 43(5) and (6), Article 47(5), Article 51(3), Article 52(4) and Article 53(5) and (6) may be revoked at any time by the European Parliament or by the Council. A decision of revocation shall put an end to the delegation of power specified in that decision. It shall take effect the day following that of its publication in the Official Journal of the European Union or at a later date specified therein. It shall not affect the validity of any delegated acts already in force.

**Answer**

```json
{"id": "validation-n018", "question": "How long does the Commission's power to adopt specific delegated acts last, starting in August 2024?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n019

**Draft question:** Does the yearly check of the high-risk and forbidden AI lists continue forever or does it stop at a set point in time?

- model's answer: The yearly review of the high-risk and prohibited lists stops once the power-granting deadline expires.
- intended type: `condition_or_exception`
- act: AIA; title: Evaluation and review
- draw: 19

**Sampled passage** `AIA:art:112:1`

> AIA Article 112 Evaluation and review, paragraph 1: The Commission shall assess the need for amendment of the list set out in Annex III and of the list of prohibited AI practices laid down in Article 5, once a year following the entry into force of this Regulation, and until the end of the period of the delegation of power laid down in Article 97. The Commission shall submit the findings of that assessment to the European Parliament and the Council.

Neighbour `AIA:art:112:2`

> AIA Article 112 Evaluation and review, paragraph 2: By 2 August 2028 and every four years thereafter, the Commission shall evaluate and report to the European Parliament and to the Council on the following:
> (a) the need for amendments extending existing area headings or adding new area headings in Annex III;
> (b) amendments to the list of AI systems requiring additional transparency measures in Article 50;
> (c) amendments enhancing the effectiveness of the supervision and governance system.

**Answer**

```json
{"id": "validation-n019", "question": "Does the yearly check of the high-risk and forbidden AI lists continue forever or does it stop at a set point in time?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## validation-n020

**Draft question:** Until what date do the previous EU medical device rules still apply to specific older devices?

- model's answer: For products covered by the transitional provisions, the older EU device rules stay valid until 27 May 2025.
- intended type: `number_deadline_amount`
- act: MDR; title: Repeal
- draw: 20

**Sampled passage** `MDR:art:122:p1`

> MDR Article 122 Repeal: Without prejudice to Articles 120(3) and (4) of this Regulation, and without prejudice to the obligations of the Member States and manufacturers as regards vigilance and to the obligations of manufacturers as regards the making available of documentation, under Directives 90/385/EEC and 93/42/EEC, those Directives are repealed with effect from 26 May 2020, with the exception of:
> — Articles 8 and 10, points (b) and (c) of Article 10b(1), Article 10b(2) and Article 10b(3) of Directive 90/385/EEC, and the obligations relating to vigilance and clinical investigations provided for in the corresponding Annexes, which are repealed with effect from the later of the dates referred to in point (d) of Article 123(3) of this Regulation;
> — Article 10a and point (a) of Article 10b(1) of Directive 90/385/EEC, and the obligations relating to registration of devices and economic operators, and to certificate notifications, provided for in the corresponding Annexes, which are repealed with effect from 18 months after the later of the dates referred to in point (d) of Article 123(3) of this Regulation;
> — Article 10, points (c) and (d) of Article 14a(1), Article 14a(2), Article 14a(3) and Article 15 of Directive 93/42/EEC, and the obligations relating to vigilance and clinical investigations provided for in the corresponding Annexes, which are repealed with effect from the later of the dates referred to in point (d) of Article 123(3) of this Regulation; and
> — Article 14(1) and (2) and points (a) and (b) of Article 14a(1) of Directive 93/42/EEC, and the obligations relating to registration of devices and economic operators, and to certificate notifications, provided for in the corresponding Annexes, which are repealed with effect from 18 months after the later of the dates referred to in point (d) of Article 123(3) of this Regulation.
> As regards the devices referred to in Article 120 (3) and (4) of this Regulation, the Directives referred to in the first paragraph shall continue to apply until 27 May 2025 to the extent necessary for the application of those paragraphs.

Neighbour `MDR:art:122:p2`

> MDR Article 122 Repeal: Notwithstanding the first paragraph, Regulations (EU) No 207/2012 and (EU) No 722/2012 shall remain in force and continue to apply unless and until repealed by implementing acts adopted by the Commission pursuant to this Regulation.
> References to the repealed Directives shall be understood as references to this Regulation and shall be read in accordance with the correlation table laid down in Annex XVII to this Regulation.

**Answer**

```json
{"id": "validation-n020", "question": "Until what date do the previous EU medical device rules still apply to specific older devices?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
