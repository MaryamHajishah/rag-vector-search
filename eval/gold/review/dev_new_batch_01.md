# New questions: dev_new_batch_01 (25 drafts)

Written by `python eval/gold/new_questions.py draft`. Drafted by `qwen/qwen3.8-27b` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `dev_new_batch_01.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; an edit changes the wording only.
The gold may be other units than the sampled passage.

## dev-n001

**Draft question:** How many months does the Commission have to decide on a national measure before it is automatically considered justified?

- model's answer: The period is eight months.
- intended type: `number_deadline_amount`
- act: MDR; title: Procedure for evaluating national measures at Union level
- draw: 1

**Sampled passage** `MDR:art:96:2`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 2: Where the Commission considers the national measure to be justified as referred to in paragraph 1 of this Article, the second subparagraph of Article 95(7) shall apply. If the Commission considers the national measure to be unjustified, the Member State concerned shall withdraw the measure.
> Where the Commission does not adopt a decision pursuant to paragraph 1 of this Article within eight months of receipt of the notification referred to in Article 95(4), the national measure shall be considered to be justified.

Neighbour `MDR:art:96:1`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 1: Where, within two months of receipt of the notification referred to in Article 95(4), objections are raised by a Member State against a measure taken by another Member State, or where the Commission considers the measure to be contrary to Union law, the Commission shall, after consulting the competent authorities concerned and, where necessary, the economic operators concerned, evaluate that national measure. On the basis of the results of that evaluation, the Commission may decide, by means of implementing acts, whether or not the national measure is justified. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

Neighbour `MDR:art:96:3`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 3: Where a Member State or the Commission considers that the risk to health and safety emanating from a device cannot be mitigated satisfactorily by means of measures taken by the Member State or Member States concerned, the Commission, at the request of a Member State or on its own initiative, may take, by means of implementing acts, the necessary and duly justified measures to ensure the protection of health and safety, including measures restricting or prohibiting the placing on the market and putting into service of the device concerned. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "dev-n001", "question": "How many months does the Commission have to decide on a national measure before it is automatically considered justified?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n002

**Draft question:** Who must re-check accredited medical device companies yearly, and what should those inspections cover?

- model's answer: National regulators must re-evaluate accredited organizations yearly via on-site checks to ensure they meet MDR standards and follow their annual inspection schedule.
- intended type: `who_must_do_what`
- act: MDR; title: Monitoring and re-assessment of notified bodies
- draw: 2

**Sampled passage** `MDR:art:44:4`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 4: At least once a year, the authorities responsible for notified bodies shall re-assess whether the notified bodies established on their respective territory and, where appropriate, the subsidiaries and subcontractors under the responsibility of those notified bodies still satisfy the requirements and fulfil their obligations set out in Annex VII. That review shall include an on-site audit of each notified body and, where necessary, of its subsidiaries and subcontractors.
> The authority responsible for notified bodies shall conduct its monitoring and assessment activities according to an annual assessment plan to ensure that it can effectively monitor the continued compliance of the notified body with the requirements of this Regulation. That plan shall provide a reasoned schedule for the frequency of assessment of the notified body and, in particular, associated subsidiaries and subcontractors. The authority shall submit its annual plan for monitoring or assessment for each notified body for which it is responsible to the MDCG and to the Commission.

Neighbour `MDR:art:44:3`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 3: Where the Commission or the authority of a Member State submits a request to a notified body established on the territory of another Member State relating to a conformity assessment carried out by that notified body, it shall send a copy of that request to the authority responsible for notified bodies of that other Member State. The notified body concerned shall respond without delay and within 15 days at the latest to the request. The authority responsible for notified bodies of the Member State in which the body is established shall ensure that requests submitted by authorities of any other Member State or by the Commission are resolved by the notified body unless there is a legitimate reason for not doing so in which case the matter may be referred to the MDCG.

Neighbour `MDR:art:44:5`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 5: The monitoring of notified bodies by the authority responsible for notified bodies shall include observed audits of notified body personnel, including where necessary any personnel from subsidiaries and subcontractors, as that personnel is in the process of conducting quality management system assessments at a manufacturer's facility.

**Answer**

```json
{"id": "dev-n002", "question": "Who must re-check accredited medical device companies yearly, and what should those inspections cover?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n003

**Draft question:** Who is responsible for making sure medical device trial monitoring protects patient safety and guarantees trustworthy data?

- model's answer: Sponsors must guarantee proper oversight of clinical trials to protect participant welfare, confirm data accuracy, and ensure regulatory adherence.
- intended type: `who_must_do_what`
- act: MDR; title: Conduct of a clinical investigation
- draw: 3

**Sampled passage** `MDR:art:72:2`

> MDR Article 72 Conduct of a clinical investigation, paragraph 2: In order to verify that the rights, safety and well-being of subjects are protected, that the reported data are reliable and robust, and that the conduct of the clinical investigation is in compliance with the requirements of this Regulation, the sponsor shall ensure adequate monitoring of the conduct of a clinical investigation. The extent and nature of the monitoring shall be determined by the sponsor on the basis of an assessment that takes into consideration all characteristics of the clinical investigation including the following:
> (a) the objective and methodology of the clinical investigation; and
> (b) the degree of deviation of the intervention from normal clinical practice.

Neighbour `MDR:art:72:1`

> MDR Article 72 Conduct of a clinical investigation, paragraph 1: The sponsor and the investigator shall ensure that the clinical investigation is conducted in accordance with the approved clinical investigation plan.

Neighbour `MDR:art:72:3`

> MDR Article 72 Conduct of a clinical investigation, paragraph 3: All clinical investigation information shall be recorded, processed, handled, and stored by the sponsor or investigator, as applicable, in such a way that it can be accurately reported, interpreted and verified while the confidentiality of records and the personal data of the subjects remain protected in accordance with the applicable law on personal data protection.

**Answer**

```json
{"id": "dev-n003", "question": "Who is responsible for making sure medical device trial monitoring protects patient safety and guarantees trustworthy data?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n004

**Draft question:** If you hire a sub-processor, what specific rule must apply to them and who stays fully liable to the customer if they fail?

- model's answer: If you hire a sub-processor, you must give them the same rules as your main contract and remain fully responsible to the client if they fail.
- intended type: `direct_fact`
- act: GDPR; title: Processor
- draw: 4

**Sampled passage** `GDPR:art:28:4`

> GDPR Article 28 Processor, paragraph 4: Where a processor engages another processor for carrying out specific processing activities on behalf of the controller, the same data protection obligations as set out in the contract or other legal act between the controller and the processor as referred to in paragraph 3 shall be imposed on that other processor by way of a contract or other legal act under Union or Member State law, in particular providing sufficient guarantees to implement appropriate technical and organisational measures in such a manner that the processing will meet the requirements of this Regulation. Where that other processor fails to fulfil its data protection obligations, the initial processor shall remain fully liable to the controller for the performance of that other processor's obligations.

Neighbour `GDPR:art:28:3`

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

Neighbour `GDPR:art:28:5`

> GDPR Article 28 Processor, paragraph 5: Adherence of a processor to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate sufficient guarantees as referred to in paragraphs 1 and 4 of this Article.

**Answer**

```json
{"id": "dev-n004", "question": "If you hire a sub-processor, what specific rule must apply to them and who stays fully liable to the customer if they fail?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n005

**Draft question:** How many days does the Commission have to decide if a national measure against banned AI is justified?

- model's answer: Sixty days
- intended type: `number_deadline_amount`
- act: AIA; title: Union safeguard procedure
- draw: 5

**Sampled passage** `AIA:art:81:1`

> AIA Article 81 Union safeguard procedure, paragraph 1: Where, within three months of receipt of the notification referred to in Article 79(5), or within 30 days in the case of non-compliance with the prohibition of the AI practices referred to in Article 5, objections are raised by the market surveillance authority of a Member State to a measure taken by another market surveillance authority, or where the Commission considers the measure to be contrary to Union law, the Commission shall without undue delay enter into consultation with the market surveillance authority of the relevant Member State and the operator or operators, and shall evaluate the national measure. On the basis of the results of that evaluation, the Commission shall, within six months, or within 60 days in the case of non-compliance with the prohibition of the AI practices referred to in Article 5, starting from the notification referred to in Article 79(5), decide whether the national measure is justified and shall notify its decision to the market surveillance authority of the Member State concerned. The Commission shall also inform all other market surveillance authorities of its decision.

Neighbour `AIA:art:81:2`

> AIA Article 81 Union safeguard procedure, paragraph 2: Where the Commission considers the measure taken by the relevant Member State to be justified, all Member States shall ensure that they take appropriate restrictive measures in respect of the AI system concerned, such as requiring the withdrawal of the AI system from their market without undue delay, and shall inform the Commission accordingly. Where the Commission considers the national measure to be unjustified, the Member State concerned shall withdraw the measure and shall inform the Commission accordingly.

**Answer**

```json
{"id": "dev-n005", "question": "How many days does the Commission have to decide if a national measure against banned AI is justified?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n006

**Draft question:** When judging GDPR security levels, what specific personal data threats must controllers and processors consider?

- model's answer: Accidental or unlawful destruction, loss, alteration, unauthorised disclosure, or access to personal data.
- intended type: `direct_fact`
- act: GDPR; title: Security of processing
- draw: 6

**Sampled passage** `GDPR:art:32:2`

> GDPR Article 32 Security of processing, paragraph 2: In assessing the appropriate level of security account shall be taken in particular of the risks that are presented by processing, in particular from accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data transmitted, stored or otherwise processed.

Neighbour `GDPR:art:32:1`

> GDPR Article 32 Security of processing, paragraph 1: Taking into account the state of the art, the costs of implementation and the nature, scope, context and purposes of processing as well as the risk of varying likelihood and severity for the rights and freedoms of natural persons, the controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, including inter alia as appropriate:
> (a) the pseudonymisation and encryption of personal data;
> (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services;
> (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident;
> (d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing.

Neighbour `GDPR:art:32:3`

> GDPR Article 32 Security of processing, paragraph 3: Adherence to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate compliance with the requirements set out in paragraph 1 of this Article.

**Answer**

```json
{"id": "dev-n006", "question": "When judging GDPR security levels, what specific personal data threats must controllers and processors consider?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n007

**Draft question:** What three qualities must national penalties have when applying to GDPR breaches that are not fined administratively?

- model's answer: Any punishments for violations not covered by administrative fines must be effective, proportionate, and dissuasive.
- intended type: `direct_fact`
- act: GDPR; title: Penalties
- draw: 7

**Sampled passage** `GDPR:art:84:1`

> GDPR Article 84 Penalties, paragraph 1: Member States shall lay down the rules on other penalties applicable to infringements of this Regulation in particular for infringements which are not subject to administrative fines pursuant to Article 83, and shall take all measures necessary to ensure that they are implemented. Such penalties shall be effective, proportionate and dissuasive.

Neighbour `GDPR:art:84:2`

> GDPR Article 84 Penalties, paragraph 2: Each Member State shall notify to the Commission the provisions of its law which it adopts pursuant to paragraph 1, by 25 May 2018 and, without delay, any subsequent amendment affecting them.

**Answer**

```json
{"id": "dev-n007", "question": "What three qualities must national penalties have when applying to GDPR breaches that are not fined administratively?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n008

**Draft question:** If national actions fail to control a device's health risk, what can the EU Commission do about selling that equipment?

- model's answer: If risks cannot be managed locally, the Commission may restrict or ban the device's market presence.
- intended type: `who_must_do_what`
- act: MDR; title: Procedure for evaluating national measures at Union level
- draw: 8

**Sampled passage** `MDR:art:96:3`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 3: Where a Member State or the Commission considers that the risk to health and safety emanating from a device cannot be mitigated satisfactorily by means of measures taken by the Member State or Member States concerned, the Commission, at the request of a Member State or on its own initiative, may take, by means of implementing acts, the necessary and duly justified measures to ensure the protection of health and safety, including measures restricting or prohibiting the placing on the market and putting into service of the device concerned. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

Neighbour `MDR:art:96:2`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 2: Where the Commission considers the national measure to be justified as referred to in paragraph 1 of this Article, the second subparagraph of Article 95(7) shall apply. If the Commission considers the national measure to be unjustified, the Member State concerned shall withdraw the measure.
> Where the Commission does not adopt a decision pursuant to paragraph 1 of this Article within eight months of receipt of the notification referred to in Article 95(4), the national measure shall be considered to be justified.

**Answer**

```json
{"id": "dev-n008", "question": "If national actions fail to control a device's health risk, what can the EU Commission do about selling that equipment?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n009

**Draft question:** What factors must a data manager weigh before reusing collected records for a new goal without fresh permission?

- model's answer: A person managing data must evaluate the connection between initial and new uses, collection context, data sensitivity, potential harm, and security measures like encryption.
- intended type: `who_must_do_what`
- act: GDPR; title: Lawfulness of processing
- draw: 9

**Sampled passage** `GDPR:art:6:4`

> GDPR Article 6 Lawfulness of processing, paragraph 4: Where the processing for a purpose other than that for which the personal data have been collected is not based on the data subject's consent or on a Union or Member State law which constitutes a necessary and proportionate measure in a democratic society to safeguard the objectives referred to in Article 23(1), the controller shall, in order to ascertain whether processing for another purpose is compatible with the purpose for which the personal data are initially collected, take into account, inter alia:
> (a) any link between the purposes for which the personal data have been collected and the purposes of the intended further processing;
> (b) the context in which the personal data have been collected, in particular regarding the relationship between data subjects and the controller;
> (c) the nature of the personal data, in particular whether special categories of personal data are processed, pursuant to Article 9, or whether personal data related to criminal convictions and offences are processed, pursuant to Article 10;
> (d) the possible consequences of the intended further processing for data subjects;
> (e) the existence of appropriate safeguards, which may include encryption or pseudonymisation.

Neighbour `GDPR:art:6:3`

> GDPR Article 6 Lawfulness of processing, paragraph 3: The basis for the processing referred to in point (c) and (e) of paragraph 1 shall be laid down by:
> (a) Union law; or
> (b) Member State law to which the controller is subject.
> The purpose of the processing shall be determined in that legal basis or, as regards the processing referred to in point (e) of paragraph 1, shall be necessary for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller. That legal basis may contain specific provisions to adapt the application of rules of this Regulation, inter alia: the general conditions governing the lawfulness of processing by the controller; the types of data which are subject to the processing; the data subjects concerned; the entities to, and the purposes for which, the personal data may be disclosed; the purpose limitation; storage periods; and processing operations and processing procedures, including measures to ensure lawful and fair processing such as those for other specific processing situations as provided for in Chapter IX. The Union or the Member State law shall meet an objective of public interest and be proportionate to the legitimate aim pursued.

**Answer**

```json
{"id": "dev-n009", "question": "What factors must a data manager weigh before reusing collected records for a new goal without fresh permission?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n010

**Draft question:** If multiple parties are involved in data processing that causes harm, must each responsible party pay the full compensation?

- model's answer: When both a controller and a processor are involved in the same processing and cause damage, each is liable for the entire amount of that damage.
- intended type: `direct_fact`
- act: GDPR; title: Right to compensation and liability
- draw: 10

**Sampled passage** `GDPR:art:82:4`

> GDPR Article 82 Right to compensation and liability, paragraph 4: Where more than one controller or processor, or both a controller and a processor, are involved in the same processing and where they are, under paragraphs 2 and 3, responsible for any damage caused by processing, each controller or processor shall be held liable for the entire damage in order to ensure effective compensation of the data subject.

Neighbour `GDPR:art:82:3`

> GDPR Article 82 Right to compensation and liability, paragraph 3: A controller or processor shall be exempt from liability under paragraph 2 if it proves that it is not in any way responsible for the event giving rise to the damage.

Neighbour `GDPR:art:82:5`

> GDPR Article 82 Right to compensation and liability, paragraph 5: Where a controller or processor has, in accordance with paragraph 4, paid full compensation for the damage suffered, that controller or processor shall be entitled to claim back from the other controllers or processors involved in the same processing that part of the compensation corresponding to their part of responsibility for the damage, in accordance with the conditions set out in paragraph 2.

**Answer**

```json
{"id": "dev-n010", "question": "If multiple parties are involved in data processing that causes harm, must each responsible party pay the full compensation?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n011

**Draft question:** When a field safety fix report is sent through the electronic system, which national authorities receive it automatically?

- model's answer: To any country where the safety fix is happening and to the country where the maker is officially registered.
- intended type: `direct_fact`
- act: MDR; title: Electronic system on vigilance and on post-market surveillance
- draw: 11

**Sampled passage** `MDR:art:92:7`

> MDR Article 92 Electronic system on vigilance and on post-market surveillance, paragraph 7: The reports on field safety corrective actions referred to in point (b) of Article 87(1) shall be automatically transmitted upon receipt via the electronic system referred to in paragraph 1 of this Article to the competent authorities of the following Member States:
> (a) the Member States in which the field safety corrective action is being or is to be undertaken;
> (b) the Member State in which the manufacturer has its registered place of business.

Neighbour `MDR:art:92:6`

> MDR Article 92 Electronic system on vigilance and on post-market surveillance, paragraph 6: The trend reports referred to in Article 88(1) shall be automatically transmitted upon receipt via the electronic system referred to in paragraph 1 of this Article to the competent authorities of the Member State in which the incidents occurred.

Neighbour `MDR:art:92:8`

> MDR Article 92 Electronic system on vigilance and on post-market surveillance, paragraph 8: The periodic summary reports referred to in Article 87(9) shall be automatically transmitted upon receipt via the electronic system referred to in paragraph 1 of this Article to the competent authority of:
> (a) the Member State or Member States participating in the coordination procedure in accordance with Article 89(9) and which have agreed on the periodic summary report;
> (b) the Member State in which the manufacturer has its registered place of business.

**Answer**

```json
{"id": "dev-n011", "question": "When a field safety fix report is sent through the electronic system, which national authorities receive it automatically?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n012

**Draft question:** What kinds of rules can the EU Commission adopt to handle medical device incident reporting and safety actions?

- model's answer: They allow the Commission to set detailed rules for device incident types, reporting schedules, and safety action timelines.
- intended type: `direct_fact`
- act: MDR; title: Implementing acts
- draw: 12

**Sampled passage** `MDR:art:91`

> MDR Article 91 Implementing acts: The Commission may, by means of implementing acts, and after consultation of the MDCG, adopt the detailed arrangements and procedural aspects necessary for the implementation of Articles 85 to 90 and 92 as regards the following:
> (a) the typology of serious incidents and field safety corrective actions in relation to specific devices, or categories or groups of devices;
> (b) the reporting of serious incidents and field safety corrective actions and field safety notices, and the provision of periodic summary reports, post-market surveillance reports, PSURs and trend reports by manufacturers as referred to in Articles 85, 86, 87, 88 and 89 respectively;
> (c) standard structured forms for electronic and non-electronic reporting, including a minimum data set for reporting of suspected serious incidents by healthcare professionals, users and patients;
> (d) timelines for the reporting of field safety corrective actions, and for the provision by manufacturers of periodic summary reports and trend reports, taking into account the severity of the incident to be reported as referred to in Article 87;
> (e) harmonised forms for the exchange of information between competent authorities as referred to in Article 89;
> (f) procedures for the designation of a coordinating competent authority; the coordinated evaluation process, including tasks and responsibilities of the coordinating competent authority and involvement of other competent authorities in this process.
> The implementing acts referred to in the first paragraph shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "dev-n012", "question": "What kinds of rules can the EU Commission adopt to handle medical device incident reporting and safety actions?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n014

**Draft question:** When an experimental AI tool in a testing sandbox handles personal data, which other agencies are required to join the supervision?

- model's answer: The competent national data protection bodies and other relevant regulators must join the sandbox activities and oversee those specific parts of the system.
- intended type: `direct_fact`
- act: AIA; title: AI regulatory sandboxes
- draw: 14

**Sampled passage** `AIA:art:57:10`

> AIA Article 57 AI regulatory sandboxes, paragraph 10: National competent authorities shall ensure that, to the extent the innovative AI systems involve the processing of personal data or otherwise fall under the supervisory remit of other national authorities or competent authorities providing or supporting access to data, the national data protection authorities and those other national or competent authorities are associated with the operation of the AI regulatory sandbox and involved in the supervision of those aspects to the extent of their respective tasks and powers.

Neighbour `AIA:art:57:9`

> AIA Article 57 AI regulatory sandboxes, paragraph 9: The establishment of AI regulatory sandboxes shall aim to contribute to the following objectives:
> (a) improving legal certainty to achieve regulatory compliance with this Regulation or, where relevant, other applicable Union and national law;
> (b) supporting the sharing of best practices through cooperation with the authorities involved in the AI regulatory sandbox;
> (c) fostering innovation and competitiveness and facilitating the development of an AI ecosystem;
> (d) contributing to evidence-based regulatory learning;
> (e) facilitating and accelerating access to the Union market for AI systems, in particular when provided by SMEs, including start-ups.

Neighbour `AIA:art:57:11`

> AIA Article 57 AI regulatory sandboxes, paragraph 11: The AI regulatory sandboxes shall not affect the supervisory or corrective powers of the competent authorities supervising the sandboxes, including at regional or local level. Any significant risks to health and safety and fundamental rights identified during the development and testing of such AI systems shall result in an adequate mitigation. National competent authorities shall have the power to temporarily or permanently suspend the testing process, or the participation in the sandbox if no effective mitigation is possible, and shall inform the AI Office of such decision. National competent authorities shall exercise their supervisory powers within the limits of the relevant law, using their discretionary powers when implementing legal provisions in respect of a specific AI regulatory sandbox project, with the objective of supporting innovation in AI in the Union.

**Answer**

```json
{"id": "dev-n014", "question": "When an experimental AI tool in a testing sandbox handles personal data, which other agencies are required to join the supervision?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n015

**Draft question:** If a supervisory authority fails to act on a joint operation request, how long do they have before others can act alone?

- model's answer: The statutory period is one month.
- intended type: `number_deadline_amount`
- act: GDPR; title: Joint operations of supervisory authorities
- draw: 15

**Sampled passage** `GDPR:art:62:7`

> GDPR Article 62 Joint operations of supervisory authorities, paragraph 7: Where a joint operation is intended and a supervisory authority does not, within one month, comply with the obligation laid down in the second sentence of paragraph 2 of this Article, the other supervisory authorities may adopt a provisional measure on the territory of its Member State in accordance with Article 55. In that case, the urgent need to act under Article 66(1) shall be presumed to be met and require an opinion or an urgent binding decision from the Board pursuant to Article 66(2).

Neighbour `GDPR:art:62:6`

> GDPR Article 62 Joint operations of supervisory authorities, paragraph 6: Without prejudice to the exercise of its rights vis-à-vis third parties and with the exception of paragraph 5, each Member State shall refrain, in the case provided for in paragraph 1, from requesting reimbursement from another Member State in relation to damage referred to in paragraph 4.

**Answer**

```json
{"id": "dev-n015", "question": "If a supervisory authority fails to act on a joint operation request, how long do they have before others can act alone?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n017

**Draft question:** How many days after approving rules for law-enforcement facial recognition does a country have to inform the EU Commission?

- model's answer: National regulators must send the rules to the European Commission within thirty days of approving them.
- intended type: `number_deadline_amount`
- act: AIA; title: Prohibited AI practices
- draw: 17

**Sampled passage** `AIA:art:5:5`

> AIA Article 5 Prohibited AI practices, paragraph 5: A Member State may decide to provide for the possibility to fully or partially authorise the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement within the limits and under the conditions listed in paragraph 1, first subparagraph, point (h), and paragraphs 2 and 3. Member States concerned shall lay down in their national law the necessary detailed rules for the request, issuance and exercise of, as well as supervision and reporting relating to, the authorisations referred to in paragraph 3. Those rules shall also specify in respect of which of the objectives listed in paragraph 1, first subparagraph, point (h), including which of the criminal offences referred to in point (h)(iii) thereof, the competent authorities may be authorised to use those systems for the purposes of law enforcement. Member States shall notify those rules to the Commission at the latest 30 days following the adoption thereof. Member States may introduce, in accordance with Union law, more restrictive laws on the use of remote biometric identification systems.

Neighbour `AIA:art:5:4`

> AIA Article 5 Prohibited AI practices, paragraph 4: Without prejudice to paragraph 3, each use of a ‘real-time’ remote biometric identification system in publicly accessible spaces for law enforcement purposes shall be notified to the relevant market surveillance authority and the national data protection authority in accordance with the national rules referred to in paragraph 5. The notification shall, as a minimum, contain the information specified under paragraph 6 and shall not include sensitive operational data.

Neighbour `AIA:art:5:6`

> AIA Article 5 Prohibited AI practices, paragraph 6: National market surveillance authorities and the national data protection authorities of Member States that have been notified of the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for law enforcement purposes pursuant to paragraph 4 shall submit to the Commission annual reports on such use. For that purpose, the Commission shall provide Member States and national market surveillance and data protection authorities with a template, including information on the number of the decisions taken by competent judicial authorities or an independent administrative authority whose decision is binding upon requests for authorisations in accordance with paragraph 3 and their result.

**Answer**

```json
{"id": "dev-n017", "question": "How many days after approving rules for law-enforcement facial recognition does a country have to inform the EU Commission?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n018

**Draft question:** What must the body overseeing notified entities do when a country designates them under the Medical Device Regulation?

- model's answer: This role involves creating and running procedures to evaluate, designate and notify conformity assessors, while also overseeing them, their subcontractors and subsidiaries.
- intended type: `direct_fact`
- act: MDR; title: Authorities responsible for notified bodies
- draw: 18

**Sampled passage** `MDR:art:35:1`

> MDR Article 35 Authorities responsible for notified bodies, paragraph 1: Any Member State that intends to designate a conformity assessment body as a notified body, or has designated a notified body, to carry out conformity assessment activities under this Regulation shall appoint an authority (‘authority responsible for notified bodies’), which may consist of separate constituent entities under national law and shall be responsible for setting up and carrying out the necessary procedures for the assessment, designation and notification of conformity assessment bodies and for the monitoring of notified bodies, including subcontractors and subsidiaries of those bodies.

Neighbour `MDR:art:35:2`

> MDR Article 35 Authorities responsible for notified bodies, paragraph 2: The authority responsible for notified bodies shall be established, organised and operated so as to safeguard the objectivity and impartiality of its activities and to avoid any conflicts of interests with conformity assessment bodies.

**Answer**

```json
{"id": "dev-n018", "question": "What must the body overseeing notified entities do when a country designates them under the Medical Device Regulation?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n019

**Draft question:** How long do I have to tell a person I have their data if I did not get it from them directly?

- model's answer: Within a reasonable period after obtaining the personal data, but at the latest within one month, having regard to the specific circumstances in which the personal data are processed.
- intended type: `number_deadline_amount`
- act: GDPR; title: Information to be provided where personal data have not been obtained from the data subject
- draw: 19

**Sampled passage** `GDPR:art:14:3`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 3: The controller shall provide the information referred to in paragraphs 1 and 2:
> (a) within a reasonable period after obtaining the personal data, but at the latest within one month, having regard to the specific circumstances in which the personal data are processed;
> (b) if the personal data are to be used for communication with the data subject, at the latest at the time of the first communication to that data subject; or
> (c) if a disclosure to another recipient is envisaged, at the latest when the personal data are first disclosed.

Neighbour `GDPR:art:14:2`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 2: In addition to the information referred to in paragraph 1, the controller shall provide the data subject with the following information necessary to ensure fair and transparent processing in respect of the data subject:
> (a) the period for which the personal data will be stored, or if that is not possible, the criteria used to determine that period;
> (b) where the processing is based on point (f) of Article 6(1), the legitimate interests pursued by the controller or by a third party;
> (c) the existence of the right to request from the controller access to and rectification or erasure of personal data or restriction of processing concerning the data subject and to object to processing as well as the right to data portability;
> (d) where processing is based on point (a) of Article 6(1) or point (a) of Article 9(2), the existence of the right to withdraw consent at any time, without affecting the lawfulness of processing based on consent before its withdrawal;
> (e) the right to lodge a complaint with a supervisory authority;
> (f) from which source the personal data originate, and if applicable, whether it came from publicly accessible sources;
> (g) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

Neighbour `GDPR:art:14:4`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 4: Where the controller intends to further process the personal data for a purpose other than that for which the personal data were obtained, the controller shall provide the data subject prior to that further processing with information on that other purpose and with any relevant further information as referred to in paragraph 2.

**Answer**

```json
{"id": "dev-n019", "question": "How long do I have to tell a person I have their data if I did not get it from them directly?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n020

**Draft question:** If the medical device coordination group cannot agree on a view, how do they reach a decision and what can disagreeing members request?

- model's answer: If it cannot agree, the group votes by majority, while dissenting members can ask to have their differing views and reasons recorded.
- intended type: `who_must_do_what`
- act: MDR; title: Medical Device Coordination Group
- draw: 20

**Sampled passage** `MDR:art:103:4`

> MDR Article 103 Medical Device Coordination Group, paragraph 4: The MDCG shall use its best endeavours to reach consensus. If such consensus cannot be reached, the MDCG shall decide by a majority of its members. Members with diverging positions may request that their positions and the grounds on which they are based be recorded in the MDCG's position.

Neighbour `MDR:art:103:3`

> MDR Article 103 Medical Device Coordination Group, paragraph 3: The MDCG shall meet at regular intervals and, where the situation requires, upon request by the Commission or a Member State. The meetings shall be attended either by the members appointed for their role and expertise in the field of medical devices, or by the members appointed for their expertise in the field of in vitro diagnostic medical devices, or by the members appointed for their expertise in both fields, or their alternates, as appropriate.

Neighbour `MDR:art:103:5`

> MDR Article 103 Medical Device Coordination Group, paragraph 5: The MDCG shall be chaired by a representative of the Commission. The chair shall not take part in votes of the MDCG.

**Answer**

```json
{"id": "dev-n020", "question": "If the medical device coordination group cannot agree on a view, how do they reach a decision and what can disagreeing members request?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n021

**Draft question:** If a supervisor from another country harms someone while working here, who must pay the costs my state covered in the damages?

- model's answer: If another country's supervisory staff causes harm within your state, the staff's home country must fully reimburse the damages your state has already paid to the victims.
- intended type: `condition_or_exception`
- act: GDPR; title: Joint operations of supervisory authorities
- draw: 21

**Sampled passage** `GDPR:art:62:5`

> GDPR Article 62 Joint operations of supervisory authorities, paragraph 5: The Member State in whose territory the damage was caused shall make good such damage under the conditions applicable to damage caused by its own staff. The Member State of the seconding supervisory authority whose staff has caused damage to any person in the territory of another Member State shall reimburse that other Member State in full any sums it has paid to the persons entitled on their behalf.

Neighbour `GDPR:art:62:4`

> GDPR Article 62 Joint operations of supervisory authorities, paragraph 4: Where, in accordance with paragraph 1, staff of a seconding supervisory authority operate in another Member State, the Member State of the host supervisory authority shall assume responsibility for their actions, including liability, for any damage caused by them during their operations, in accordance with the law of the Member State in whose territory they are operating.

Neighbour `GDPR:art:62:6`

> GDPR Article 62 Joint operations of supervisory authorities, paragraph 6: Without prejudice to the exercise of its rights vis-à-vis third parties and with the exception of paragraph 5, each Member State shall refrain, in the case provided for in paragraph 1, from requesting reimbursement from another Member State in relation to damage referred to in paragraph 4.

**Answer**

```json
{"id": "dev-n021", "question": "If a supervisor from another country harms someone while working here, who must pay the costs my state covered in the damages?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n022

**Draft question:** How long does the authority have to give its opinion on a device using human tissue derivatives after getting all documents?

- model's answer: Within 120 days of receiving all required documents, the competent authority must provide its scientific opinion to the notified body.
- intended type: `number_deadline_amount`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION
- draw: 22

**Sampled passage** `MDR:anx:IX:s8:p1`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 5.3. Procedure in the case of devices manufactured utilising, or incorporating, tissues or cells of human or animal origin, or their derivatives, that are non-viable or rendered non-viable 5.3.1. Tissues or cells of human origin or their derivatives: (a) For devices manufactured utilising derivatives of tissues or cells of human origin that are covered by this Regulation in accordance with point (g) of Article 1(6) and for devices that incorporate, as an integral part, tissues or cells of human origin, or their derivatives, covered by Directive 2004/23/EC, that have an action ancillary to that of the device, the notified body shall, prior to issuing an EU technical documentation assessment certificate, seek a scientific opinion from one of the competent authorities designated by the Member States in accordance with Directive 2004/23/EC (‘human tissues and cells competent authority’) on the aspects relating to the donation, procurement and testing of tissues or cells of human origin or their derivatives. The notified body shall submit a summary of the preliminary conformity assessment which provides, among other things, information about the non-viability of the human tissues or cells in question, their donation, procurement and testing and the risk or benefit of the incorporation of the tissues or cells of human origin or their derivatives into the device.
> (b) Within 120 days of receipt of all the necessary documentation, the human tissues and cells competent authority shall provide to the notified body its opinion.
> (c) The scientific opinion of the human tissues and cells competent authority, and any possible update, shall be included in the documentation of the notified body concerning the device. The notified body shall give due consideration to the views expressed in the scientific opinion of the human tissues and cells competent authority when making its decision. The notified body shall not deliver the certificate if that scientific opinion is unfavourable. It shall convey its final decision to the human tissues and cells competent authority concerned.

Neighbour `MDR:anx:IX:s7:p2`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 5.2. Procedure in the case of devices incorporating a medicinal substance: (f) Before any change is made with respect to an ancillary substance incorporated in a device, in particular related to its manufacturing process, the manufacturer shall inform the notified body of the changes. That notified body shall seek the opinion of the medicinal products authority consulted, in order to confirm that the quality and safety of the ancillary substance remain unchanged. The medicinal products authority consulted shall take into account the data relating to the usefulness of incorporation of the substance into the device as determined by the notified body, in order to ensure that the changes have no negative impact on the risk or benefit previously established concerning the incorporation of the substance into the device. The medicinal products authority consulted shall provide its opinion within 60 days after receipt of all the necessary documentation regarding the changes. The notified body shall not deliver the supplement to the EU technical documentation assessment certificate if the scientific opinion provided by the medicinal products authority consulted is unfavourable. The notified body shall convey its final decision to the medicinal products authority consulted.
> (g) Where the medicinal products authority consulted obtains information on the ancillary substance, which could have an impact on the risk or benefit previously established concerning the incorporation of the substance into the device, it shall advise the notified body as to whether this information has an impact on the risk or benefit previously established concerning the incorporation of the substance into the device. The notified body shall take that advice into account in reconsidering its assessment of the conformity assessment procedure.

Neighbour `MDR:anx:IX:s8:p2`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 5.3. Procedure in the case of devices manufactured utilising, or incorporating, tissues or cells of human or animal origin, or their derivatives, that are non-viable or rendered non-viable 5.3.1. Tissues or cells of human origin or their derivatives: (d) Before any change is made with respect to non-viable tissues or cells of human origin or their derivatives incorporated in a device, in particular relating to their donation, testing or procurement, the manufacturer shall inform the notified body of the intended changes. The notified body shall consult the authority that was involved in the initial consultation, in order to confirm that the quality and safety of the tissues or cells of human origin or their derivatives incorporated in the device are maintained. The human tissues and cells competent authority concerned shall take into account the data relating to the usefulness of incorporation of the tissues or cells of human origin or their derivatives into the device as determined by the notified body, in order to ensure that the changes have no negative impact on the established benefit-risk ratio of the addition of the tissues or cells of human origin or their derivatives in the device. It shall provide its opinion within 60 days of receipt of all the necessary documentation regarding the intended changes. The notified body shall not deliver a supplement to the EU technical documentation assessment certificate if the scientific opinion is unfavourable and shall convey its final decision to the human tissues and cells competent authority concerned.

**Answer**

```json
{"id": "dev-n022", "question": "How long does the authority have to give its opinion on a device using human tissue derivatives after getting all documents?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n024

**Draft question:** When the EU Commission publishes yearly summaries on law-enforcement biometric scanning, does that report contain sensitive operational details of the activities?

- model's answer: Commission's yearly summaries on real-time remote biometric identification use by law enforcement exclude sensitive operational details.
- intended type: `condition_or_exception`
- act: AIA; title: Prohibited AI practices
- draw: 24

**Sampled passage** `AIA:art:5:7`

> AIA Article 5 Prohibited AI practices, paragraph 7: The Commission shall publish annual reports on the use of real-time remote biometric identification systems in publicly accessible spaces for law enforcement purposes, based on aggregated data in Member States on the basis of the annual reports referred to in paragraph 6. Those annual reports shall not include sensitive operational data of the related law enforcement activities.

Neighbour `AIA:art:5:6`

> AIA Article 5 Prohibited AI practices, paragraph 6: National market surveillance authorities and the national data protection authorities of Member States that have been notified of the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for law enforcement purposes pursuant to paragraph 4 shall submit to the Commission annual reports on such use. For that purpose, the Commission shall provide Member States and national market surveillance and data protection authorities with a template, including information on the number of the decisions taken by competent judicial authorities or an independent administrative authority whose decision is binding upon requests for authorisations in accordance with paragraph 3 and their result.

Neighbour `AIA:art:5:8`

> AIA Article 5 Prohibited AI practices, paragraph 8: This Article shall not affect the prohibitions that apply where an AI practice infringes other Union law.

**Answer**

```json
{"id": "dev-n024", "question": "When the EU Commission publishes yearly summaries on law-enforcement biometric scanning, does that report contain sensitive operational details of the activities?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n025

**Draft question:** Within what period after receiving the notification can a Member State raise objections or the Commission consider a measure contrary to Union law in the MDR evaluation procedure?

- model's answer: Within 2 months of receiving the notification, Member States or the Commission must raise objections or consider the measure contrary to Union law to trigger evaluation.
- intended type: `number_deadline_amount`
- act: MDR; title: Procedure for evaluating national measures at Union level
- draw: 25

**Sampled passage** `MDR:art:96:1`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 1: Where, within two months of receipt of the notification referred to in Article 95(4), objections are raised by a Member State against a measure taken by another Member State, or where the Commission considers the measure to be contrary to Union law, the Commission shall, after consulting the competent authorities concerned and, where necessary, the economic operators concerned, evaluate that national measure. On the basis of the results of that evaluation, the Commission may decide, by means of implementing acts, whether or not the national measure is justified. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

Neighbour `MDR:art:96:2`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 2: Where the Commission considers the national measure to be justified as referred to in paragraph 1 of this Article, the second subparagraph of Article 95(7) shall apply. If the Commission considers the national measure to be unjustified, the Member State concerned shall withdraw the measure.
> Where the Commission does not adopt a decision pursuant to paragraph 1 of this Article within eight months of receipt of the notification referred to in Article 95(4), the national measure shall be considered to be justified.

**Answer**

```json
{"id": "dev-n025", "question": "Within what period after receiving the notification can a Member State raise objections or the Commission consider a measure contrary to Union law in the MDR evaluation procedure?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n026

**Draft question:** How can following an approved code or certification help show you follow GDPR security rules?

- model's answer: Joining an approved code of conduct or certification mechanism can show you follow data security rules.
- intended type: `direct_fact`
- act: GDPR; title: Security of processing
- draw: 26

**Sampled passage** `GDPR:art:32:3`

> GDPR Article 32 Security of processing, paragraph 3: Adherence to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate compliance with the requirements set out in paragraph 1 of this Article.

Neighbour `GDPR:art:32:2`

> GDPR Article 32 Security of processing, paragraph 2: In assessing the appropriate level of security account shall be taken in particular of the risks that are presented by processing, in particular from accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data transmitted, stored or otherwise processed.

Neighbour `GDPR:art:32:4`

> GDPR Article 32 Security of processing, paragraph 4: The controller and processor shall take steps to ensure that any natural person acting under the authority of the controller or the processor who has access to personal data does not process them except on instructions from the controller, unless he or she is required to do so by Union or Member State law.

**Answer**

```json
{"id": "dev-n026", "question": "How can following an approved code or certification help show you follow GDPR security rules?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n027

**Draft question:** What checks must the notified body authority perform on the staff auditing a maker's quality system at its site?

- model's answer: The relevant authority must carry out observed audits of the staff from notified bodies while they are evaluating a manufacturer's quality management system at its site.
- intended type: `who_must_do_what`
- act: MDR; title: Monitoring and re-assessment of notified bodies
- draw: 27

**Sampled passage** `MDR:art:44:5`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 5: The monitoring of notified bodies by the authority responsible for notified bodies shall include observed audits of notified body personnel, including where necessary any personnel from subsidiaries and subcontractors, as that personnel is in the process of conducting quality management system assessments at a manufacturer's facility.

Neighbour `MDR:art:44:4`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 4: At least once a year, the authorities responsible for notified bodies shall re-assess whether the notified bodies established on their respective territory and, where appropriate, the subsidiaries and subcontractors under the responsibility of those notified bodies still satisfy the requirements and fulfil their obligations set out in Annex VII. That review shall include an on-site audit of each notified body and, where necessary, of its subsidiaries and subcontractors.
> The authority responsible for notified bodies shall conduct its monitoring and assessment activities according to an annual assessment plan to ensure that it can effectively monitor the continued compliance of the notified body with the requirements of this Regulation. That plan shall provide a reasoned schedule for the frequency of assessment of the notified body and, in particular, associated subsidiaries and subcontractors. The authority shall submit its annual plan for monitoring or assessment for each notified body for which it is responsible to the MDCG and to the Commission.

Neighbour `MDR:art:44:6`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 6: The monitoring of notified bodies conducted by the authority responsible for notified bodies shall consider data arising from market surveillance, vigilance and post-market surveillance to help guide its activities.
> The authority responsible for notified bodies shall provide for a systematic follow-up of complaints and other information, including from other Member States, which may indicate non-fulfilment of the obligations by a notified body or its deviation from common or best practice.

**Answer**

```json
{"id": "dev-n027", "question": "What checks must the notified body authority perform on the staff auditing a maker's quality system at its site?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n029

**Draft question:** Can a data processing agreement be built partly on the official standard contract terms provided by the regulator?

- model's answer: A documented agreement between a data controller and a data processor may rely fully or partly on approved standard contract terms.
- intended type: `direct_fact`
- act: GDPR; title: Processor
- draw: 29

**Sampled passage** `GDPR:art:28:6`

> GDPR Article 28 Processor, paragraph 6: Without prejudice to an individual contract between the controller and the processor, the contract or the other legal act referred to in paragraphs 3 and 4 of this Article may be based, in whole or in part, on standard contractual clauses referred to in paragraphs 7 and 8 of this Article, including when they are part of a certification granted to the controller or processor pursuant to Articles 42 and 43.

Neighbour `GDPR:art:28:5`

> GDPR Article 28 Processor, paragraph 5: Adherence of a processor to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate sufficient guarantees as referred to in paragraphs 1 and 4 of this Article.

Neighbour `GDPR:art:28:7`

> GDPR Article 28 Processor, paragraph 7: The Commission may lay down standard contractual clauses for the matters referred to in paragraph 3 and 4 of this Article and in accordance with the examination procedure referred to in Article 93(2).

**Answer**

```json
{"id": "dev-n029", "question": "Can a data processing agreement be built partly on the official standard contract terms provided by the regulator?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
