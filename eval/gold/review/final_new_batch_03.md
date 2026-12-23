# New questions: final_new_batch_03 (25 drafts)

Written by `python eval/gold/new_questions.py draft`. Drafted by `qwen/qwen3.8-27b` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `final_new_batch_03.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; an edit changes the wording only.
The gold may be other units than the sampled passage.

## final-n061

**Draft question:** If a software-based medical device experiences one fault, what kind of actions must be taken to handle the resulting risks?

- model's answer: For electronic programmable systems or software devices, appropriate means must be adopted to eliminate or reduce risks or performance impairment resulting from a single fault condition.
- intended type: `direct_fact`
- act: MDR; title: GENERAL SAFETY AND PERFORMANCE REQUIREMENTS
- draw: 61

**Sampled passage** `MDR:anx:I:s15`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 17. Electronic programmable systems — devices that incorporate electronic programmable systems and software that are devices in themselves: 17.1. Devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, shall be designed to ensure repeatability, reliability and performance in line with their intended use. In the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks or impairment of performance.
> 17.2. For devices that incorporate software or for software that are devices in themselves, the software shall be developed and manufactured in accordance with the state of the art taking into account the principles of development life cycle, risk management, including information security, verification and validation.
> 17.3. Software referred to in this Section that is intended to be used in combination with mobile computing platforms shall be designed and manufactured taking into account the specific features of the mobile platform (e.g. size and contrast ratio of the screen) and the external factors related to their use (varying environment as regards level of light or noise).
> 17.4. Manufacturers shall set out minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

Neighbour `MDR:anx:I:s14`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 16.4. Ionising radiation: (a) Devices intended to emit ionizing radiation shall be designed and manufactured taking into account the requirements of the Directive 2013/59/Euratom laying down basic safety standards for protection against the dangers arising from exposure to ionising radiation.
> (b) Devices intended to emit ionising radiation shall be designed and manufactured in such a way as to ensure that, where possible, taking into account the intended use, the quantity, geometry and quality of the radiation emitted can be varied and controlled, and, if possible, monitored during treatment.
> (c) Devices emitting ionising radiation intended for diagnostic radiology shall be designed and manufactured in such a way as to achieve an image and/or output quality that are appropriate to the intended medical purpose whilst minimising radiation exposure of the patient and user.
> (d) Devices that emit ionising radiation and are intended for therapeutic radiology shall be designed and manufactured in such a way as to enable reliable monitoring and control of the delivered dose, the beam type, energy and, where appropriate, the quality of radiation.

Neighbour `MDR:anx:I:s16`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 18. Active devices and devices connected to them: 18.1. For non-implantable active devices, in the event of a single fault condition, appropriate means shall be adopted to eliminate or reduce as far as possible consequent risks.
> 18.2. Devices where the safety of the patient depends on an internal power supply shall be equipped with a means of determining the state of the power supply and an appropriate warning or indication for when the capacity of the power supply becomes critical. If necessary, such warning or indication shall be given prior to the power supply becoming critical.
> 18.3. Devices where the safety of the patient depends on an external power supply shall include an alarm system to signal any power failure.
> 18.4. Devices intended to monitor one or more clinical parameters of a patient shall be equipped with appropriate alarm systems to alert the user of situations which could lead to death or severe deterioration of the patient's state of health.
> 18.5. Devices shall be designed and manufactured in such a way as to reduce as far as possible the risks of creating electromagnetic interference which could impair the operation of the device in question or other devices or equipment in the intended environment.
> 18.6. Devices shall be designed and manufactured in such a way as to provide a level of intrinsic immunity to electromagnetic interference such that is adequate to enable them to operate as intended.
> 18.7. Devices shall be designed and manufactured in such a way as to avoid, as far as possible, the risk of accidental electric shocks to the patient, user or any other person, both during normal use of the device and in the event of a single fault condition in the device, provided the device is installed and maintained as indicated by the manufacturer.
> 18.8. Devices shall be designed and manufactured in such a way as to protect, as far as possible, against unauthorised access that could hamper the device from functioning as intended.

**Answer**

```json
{"id": "final-n061", "question": "If a software-based medical device experiences one fault, what kind of actions must be taken to handle the resulting risks?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n063

**Draft question:** If a company refuses a privacy request, what is the maximum time before it must send a written explanation to the person?

- model's answer: At latest within one month of receiving the request, the controller must explain the reasons for inaction and mention complaint and judicial options.
- intended type: `number_deadline_amount`
- act: GDPR; title: Transparent information, communication and modalities for the exercise of the rights of the data subject
- draw: 63

**Sampled passage** `GDPR:art:12:4`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 4: If the controller does not take action on the request of the data subject, the controller shall inform the data subject without delay and at the latest within one month of receipt of the request of the reasons for not taking action and on the possibility of lodging a complaint with a supervisory authority and seeking a judicial remedy.

Neighbour `GDPR:art:12:3`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 3: The controller shall provide information on action taken on a request under Articles 15 to 22 to the data subject without undue delay and in any event within one month of receipt of the request. That period may be extended by two further months where necessary, taking into account the complexity and number of the requests. The controller shall inform the data subject of any such extension within one month of receipt of the request, together with the reasons for the delay. Where the data subject makes the request by electronic form means, the information shall be provided by electronic means where possible, unless otherwise requested by the data subject.

Neighbour `GDPR:art:12:5`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 5: Information provided under Articles 13 and 14 and any communication and any actions taken under Articles 15 to 22 and 34 shall be provided free of charge. Where requests from a data subject are manifestly unfounded or excessive, in particular because of their repetitive character, the controller may either:
> (a) charge a reasonable fee taking into account the administrative costs of providing the information or communication or taking the action requested; or
> (b) refuse to act on the request.
> The controller shall bear the burden of demonstrating the manifestly unfounded or excessive character of the request.

**Answer**

```json
{"id": "final-n063", "question": "If a company refuses a privacy request, what is the maximum time before it must send a written explanation to the person?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n064

**Draft question:** When is the EU allowed to update the details needed for unique medical device identification?

- model's answer: The authority can change the UDI information list or annex when technical advances or global changes occur.
- intended type: `condition_or_exception`
- act: MDR; title: Unique Device Identification system
- draw: 64

**Sampled passage** `MDR:art:27:10`

> MDR Article 27 Unique Device Identification system, paragraph 10: The Commission is empowered to adopt delegated acts in accordance with Article 115:
> (a) amending the list of information set out in Part B of Annex VI in the light of technical progress; and
> (b) amending Annex VI in the light of international developments and technical progress in the field of Unique Device Identification.

Neighbour `MDR:art:27:9`

> MDR Article 27 Unique Device Identification system, paragraph 9: Health institutions shall store and keep preferably by electronic means the UDI of the devices which they have supplied or with which they have been supplied, if those devices belong to class III implantable devices.
> For devices other than class III implantable devices, Member States shall encourage, and may require, health institutions to store and keep, preferably by electronic means, the UDI of the devices with which they have been supplied.
> Member States shall encourage, and may require, healthcare professionals to store and keep preferably by electronic means, the UDI of the devices with which they have been supplied with.

Neighbour `MDR:art:27:11`

> MDR Article 27 Unique Device Identification system, paragraph 11: The Commission may, by means of implementing acts, specify the detailed arrangements and the procedural aspects for the UDI system with a view to ensuring its harmonised application in relation to any of the following:
> (a) determining the devices, categories or groups of devices to which the obligation laid down in paragraph 8 is to apply;
> (b) specifying the data to be included in the UDI-PI of specific devices or device groups;
> The implementing acts referred to in the first subparagraph shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "final-n064", "question": "When is the EU allowed to update the details needed for unique medical device identification?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n065

**Draft question:** How many days does a Member State have to notify the sponsor of the decision on a clinical investigation after receiving the final assessment report?

- model's answer: Five days
- intended type: `number_deadline_amount`
- act: MDR; title: Coordinated assessment procedure for clinical investigations
- draw: 65

**Sampled passage** `MDR:art:78:11`

> MDR Article 78 Coordinated assessment procedure for clinical investigations, paragraph 11: Each Member State concerned shall notify the sponsor through the electronic system referred to in Article 73 as to whether the clinical investigation is authorised, whether it is authorised subject to conditions, or whether authorisation has been refused. Notification shall be done by way of one single decision within five days of the transmission, pursuant to point (d) of paragraph 4, by the coordinating Member State of the final assessment report. Where an authorisation of a clinical investigation is subject to conditions, those conditions may only be such that, by their nature, they cannot be fulfilled at the time of that authorisation.

Neighbour `MDR:art:78:10`

> MDR Article 78 Coordinated assessment procedure for clinical investigations, paragraph 10: A Member State concerned shall refuse to authorise a clinical investigation if it disagrees with the conclusion of the coordinating Member State as regards any of the grounds referred to in the second subparagraph of paragraph 8, or if it finds, on duly justified grounds, that the aspects addressed in Sections 1.13, 3.1.3, 4.2, 4.3 and 4.4 of Chapter II of Annex XV are not complied with, or where an ethics committee has issued a negative opinion in relation to that clinical investigation, which is valid, in accordance with national law, for that entire Member State. That Member State shall provide for an appeal procedure in respect of such refusal.

Neighbour `MDR:art:78:12`

> MDR Article 78 Coordinated assessment procedure for clinical investigations, paragraph 12: Any substantial modifications as referred to in Article 75 shall be notified to the Member States concerned by means of the electronic system referred to in Article 73. Any assessment as to whether there are grounds for disagreement as referred to in the second subparagraph of paragraph 8 of this Article shall be carried out under the direction of the coordinating Member State, except for substantial modifications concerning Sections 1.13, 3.1.3, 4.2, 4.3 and 4.4 of Chapter II of Annex XV, which shall be assessed separately by each Member State concerned.

**Answer**

```json
{"id": "final-n065", "question": "How many days does a Member State have to notify the sponsor of the decision on a clinical investigation after receiving the final assessment report?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n067

**Draft question:** Who must give permission for minors or incapacitated people to join a clinical trial under the MDR?

- model's answer: Minors and incapacitated subjects need authorisation from their legally designated representative.
- intended type: `condition_or_exception`
- act: MDR; title: Definitions
- draw: 67

**Sampled passage** `MDR:art:2:p7`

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

Neighbour `MDR:art:2:p6`

> MDR Article 2 Definitions: (45) ‘clinical investigation’ means any systematic investigation involving one or more human subjects, undertaken to assess the safety or performance of a device;
> (46) ‘investigational device’ means a device that is assessed in a clinical investigation;
> (47) ‘clinical investigation plan’ means a document that describes the rationale, objectives, design, methodology, monitoring, statistical considerations, organisation and conduct of a clinical investigation;
> (48) ‘clinical data’ means information concerning safety or performance that is generated from the use of a device and is sourced from the following:
> — clinical investigation(s) of the device concerned,
> — clinical investigation(s) or other studies reported in scientific literature, of a device for which equivalence to the device in question can be demonstrated,
> — reports published in peer reviewed scientific literature on other clinical experience of either the device in question or a device for which equivalence to the device in question can be demonstrated,
> — clinically relevant information coming from post-market surveillance, in particular the post-market clinical follow-up;
> (49) ‘sponsor’ means any individual, company, institution or organisation which takes responsibility for the initiation, for the management and setting up of the financing of the clinical investigation;
> (50) ‘subject’ means an individual who participates in a clinical investigation;
> (51) ‘clinical evidence’ means clinical data and clinical evaluation results pertaining to a device of a sufficient amount and quality to allow a qualified assessment of whether the device is safe and achieves the intended clinical benefit(s), when used as intended by the manufacturer;
> (52) ‘clinical performance’ means the ability of a device, resulting from any direct or indirect medical effects which stem from its technical or functional characteristics, including diagnostic characteristics, to achieve its intended purpose as claimed by the manufacturer, thereby leading to a clinical benefit for patients, when used as intended by the manufacturer;
> (53) ‘clinical benefit’ means the positive impact of a device on the health of an individual, expressed in terms of a meaningful, measurable, patient-relevant clinical outcome(s), including outcome(s) related to diagnosis, or a positive impact on patient management or public health;
> (54) ‘investigator’ means an individual responsible for the conduct of a clinical investigation at a clinical investigation site;

Neighbour `MDR:art:2:p8`

> MDR Article 2 Definitions: (61) ‘market surveillance’ means the activities carried out and measures taken by competent authorities to check and ensure that devices comply with the requirements set out in the relevant Union harmonisation legislation and do not endanger health, safety or any other aspect of public interest protection;
> (62) ‘recall’ means any measure aimed at achieving the return of a device that has already been made available to the end user;
> (63) ‘withdrawal’ means any measure aimed at preventing a device in the supply chain from being further made available on the market;
> (64) ‘incident’ means any malfunction or deterioration in the characteristics or performance of a device made available on the market, including use-error due to ergonomic features, as well as any inadequacy in the information supplied by the manufacturer and any undesirable side-effect;
> (65) ‘serious incident’ means any incident that directly or indirectly led, might have led or might lead to any of the following:
> (a) the death of a patient, user or other person,
> (b) the temporary or permanent serious deterioration of a patient's, user's or other person's state of health,
> (c) a serious public health threat;
> (66) ‘serious public health threat’ means an event which could result in imminent risk of death, serious deterioration in a person's state of health, or serious illness, that may require prompt remedial action, and that may cause significant morbidity or mortality in humans, or that is unusual or unexpected for the given place and time;
> (67) ‘corrective action’ means action taken to eliminate the cause of a potential or actual non-conformity or other undesirable situation;
> (68) ‘field safety corrective action’ means corrective action taken by a manufacturer for technical or medical reasons to prevent or reduce the risk of a serious incident in relation to a device made available on the market;
> (69) ‘field safety notice’ means a communication sent by a manufacturer to users or customers in relation to a field safety corrective action;
> (70) ‘harmonised standard’ means a European standard as defined in point (1)(c) of Article 2 of Regulation (EU) No 1025/2012;

**Answer**

```json
{"id": "final-n067", "question": "Who must give permission for minors or incapacitated people to join a clinical trial under the MDR?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n068

**Draft question:** For how many years is the accreditation granted to a GDPR certification body, assuming it meets the required conditions?

- model's answer: Certification body accreditation under the GDPR is valid for up to five years and can be renewed if the body continues to meet the requirements.
- intended type: `number_deadline_amount`
- act: GDPR; title: Certification bodies
- draw: 68

**Sampled passage** `GDPR:art:43:4`

> GDPR Article 43 Certification bodies, paragraph 4: The certification bodies referred to in paragraph 1 shall be responsible for the proper assessment leading to the certification or the withdrawal of such certification without prejudice to the responsibility of the controller or processor for compliance with this Regulation. The accreditation shall be issued for a maximum period of five years and may be renewed on the same conditions provided that the certification body meets the requirements set out in this Article.

Neighbour `GDPR:art:43:3`

> GDPR Article 43 Certification bodies, paragraph 3: The accreditation of certification bodies as referred to in paragraphs 1 and 2 of this Article shall take place on the basis of criteria approved by the supervisory authority which is competent pursuant to Article 55 or 56 or by the Board pursuant to Article 63. In the case of accreditation pursuant to point (b) of paragraph 1 of this Article, those requirements shall complement those envisaged in Regulation (EC) No 765/2008 and the technical rules that describe the methods and procedures of the certification bodies.

Neighbour `GDPR:art:43:5`

> GDPR Article 43 Certification bodies, paragraph 5: The certification bodies referred to in paragraph 1 shall provide the competent supervisory authorities with the reasons for granting or withdrawing the requested certification.

**Answer**

```json
{"id": "final-n068", "question": "For how many years is the accreditation granted to a GDPR certification body, assuming it meets the required conditions?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n069

**Draft question:** Who has the sole responsibility for monitoring and enforcing the rules on general-purpose AI model providers?

- model's answer: The AI Office, acting on behalf of the Commission, has the sole duty to oversee and enforce the rules for general-purpose AI model providers.
- intended type: `who_must_do_what`
- act: AIA; title: Enforcement of the obligations of providers of general-purpose AI models
- draw: 69

**Sampled passage** `AIA:art:88:1`

> AIA Article 88 Enforcement of the obligations of providers of general-purpose AI models, paragraph 1: The Commission shall have exclusive powers to supervise and enforce Chapter V, taking into account the procedural guarantees under Article 94. The Commission shall entrust the implementation of these tasks to the AI Office, without prejudice to the powers of organisation of the Commission and the division of competences between Member States and the Union based on the Treaties.

Neighbour `AIA:art:88:2`

> AIA Article 88 Enforcement of the obligations of providers of general-purpose AI models, paragraph 2: Without prejudice to Article 75(3), market surveillance authorities may request the Commission to exercise the powers laid down in this Section, where that is necessary and proportionate to assist with the fulfilment of their tasks under this Regulation.

**Answer**

```json
{"id": "final-n069", "question": "Who has the sole responsibility for monitoring and enforcing the rules on general-purpose AI model providers?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n070

**Draft question:** How long does a lead GDPR authority have to run the consultation on a revised draft if it decides to follow a reasoned objection?

- model's answer: If a lead authority decides to follow a reasoned objection, the revised draft must go through the consultation process within two weeks.
- intended type: `number_deadline_amount`
- act: GDPR; title: Cooperation between the lead supervisory authority and the other supervisory authorities concerned
- draw: 70

**Sampled passage** `GDPR:art:60:5`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 5: Where the lead supervisory authority intends to follow the relevant and reasoned objection made, it shall submit to the other supervisory authorities concerned a revised draft decision for their opinion. That revised draft decision shall be subject to the procedure referred to in paragraph 4 within a period of two weeks.

Neighbour `GDPR:art:60:4`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 4: Where any of the other supervisory authorities concerned within a period of four weeks after having been consulted in accordance with paragraph 3 of this Article, expresses a relevant and reasoned objection to the draft decision, the lead supervisory authority shall, if it does not follow the relevant and reasoned objection or is of the opinion that the objection is not relevant or reasoned, submit the matter to the consistency mechanism referred to in Article 63.

Neighbour `GDPR:art:60:6`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 6: Where none of the other supervisory authorities concerned has objected to the draft decision submitted by the lead supervisory authority within the period referred to in paragraphs 4 and 5, the lead supervisory authority and the supervisory authorities concerned shall be deemed to be in agreement with that draft decision and shall be bound by it.

**Answer**

```json
{"id": "final-n070", "question": "How long does a lead GDPR authority have to run the consultation on a revised draft if it decides to follow a reasoned objection?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n071

**Draft question:** What details must a request for access under the EU AI Act include?

- model's answer: A compliance officer must include the legal basis, the purpose, the reasons for the request, the timeframe for providing access, and the penalties for non-compliance.
- intended type: `direct_fact`
- act: AIA; title: Power to conduct evaluations
- draw: 71

**Sampled passage** `AIA:art:92:4`

> AIA Article 92 Power to conduct evaluations, paragraph 4: The request for access shall state the legal basis, the purpose and reasons of the request and set the period within which the access is to be provided, and the fines provided for in Article 101 for failure to provide access.

Neighbour `AIA:art:92:3`

> AIA Article 92 Power to conduct evaluations, paragraph 3: For the purposes of paragraph 1, the Commission may request access to the general-purpose AI model concerned through APIs or further appropriate technical means and tools, including source code.

Neighbour `AIA:art:92:5`

> AIA Article 92 Power to conduct evaluations, paragraph 5: The providers of the general-purpose AI model concerned or its representative shall supply the information requested. In the case of legal persons, companies or firms, or where the provider has no legal personality, the persons authorised to represent them by law or by their statutes, shall provide the access requested on behalf of the provider of the general-purpose AI model concerned.

**Answer**

```json
{"id": "final-n071", "question": "What details must a request for access under the EU AI Act include?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n072

**Draft question:** When does a maker of a device matching someone else's approved product get to skip their own clinical trial under the MDR?

- model's answer: When does a maker of a device matching someone else's approved product get to skip their own clinical trial under the MDR?
- intended type: `direct_fact`
- act: MDR; title: Clinical evaluation
- draw: 72

**Sampled passage** `MDR:art:61:5`

> MDR Article 61 Clinical evaluation, paragraph 5: A manufacturer of a device demonstrated to be equivalent to an already marketed device not manufactured by him, may also rely on paragraph 4 in order not to perform a clinical investigation provided that the following conditions are fulfilled in addition to what is required in that paragraph:
> — the two manufacturers have a contract in place that explicitly allows the manufacturer of the second device full access to the technical documentation on an ongoing basis, and
> — the original clinical evaluation has been performed in compliance with the requirements of this Regulation,
> and the manufacturer of the second device provides clear evidence thereof to the notified body.

Neighbour `MDR:art:61:4`

> MDR Article 61 Clinical evaluation, paragraph 4: In the case of implantable devices and class III devices, clinical investigations shall be performed, except if:
> — the device has been designed by modifications of a device already marketed by the same manufacturer,
> — the modified device has been demonstrated by the manufacturer to be equivalent to the marketed device, in accordance with Section 3 of Annex XIV and this demonstration has been endorsed by the notified body, and
> — the clinical evaluation of the marketed device is sufficient to demonstrate conformity of the modified device with the relevant safety and performance requirements.
> In this case, the notified body shall check that the PMCF plan is appropriate and includes post market studies to demonstrate the safety and performance of the device.
> In addition, clinical investigations need not be performed in the cases referred to in paragraph 6.

Neighbour `MDR:art:61:6`

> MDR Article 61 Clinical evaluation, paragraph 6: The requirement to perform clinical investigations pursuant to paragraph 4 shall not apply to implantable devices and class III devices:
> (a) which have been lawfully placed on the market or put into service in accordance with Directive 90/385/EEC or Directive 93/42/EEC and for which the clinical evaluation:
> — is based on sufficient clinical data, and
> — is in compliance with the relevant product-specific CS for the clinical evaluation of that kind of device, where such a CS is available; or
> (b) that are sutures, staples, dental fillings, dental braces, tooth crowns, screws, wedges, plates, wires, pins, clips or connectors for which the clinical evaluation is based on sufficient clinical data and is in compliance with the relevant product-specific CS, where such a CS is available.

**Answer**

```json
{"id": "final-n072", "question": "When does a maker of a device matching someone else's approved product get to skip their own clinical trial under the MDR?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n075

**Draft question:** Which groups need to support making data privacy codes for small businesses and varied processing fields under the GDPR?

- model's answer: Member states, supervisory authorities, the Board and the Commission must promote code creation for this law, considering different sectors and smaller businesses.
- intended type: `who_must_do_what`
- act: GDPR; title: Codes of conduct
- draw: 75

**Sampled passage** `GDPR:art:40:1`

> GDPR Article 40 Codes of conduct, paragraph 1: The Member States, the supervisory authorities, the Board and the Commission shall encourage the drawing up of codes of conduct intended to contribute to the proper application of this Regulation, taking account of the specific features of the various processing sectors and the specific needs of micro, small and medium-sized enterprises.

Neighbour `GDPR:art:40:2`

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

**Answer**

```json
{"id": "final-n075", "question": "Which groups need to support making data privacy codes for small businesses and varied processing fields under the GDPR?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n076

**Draft question:** What must a national data watchdog do with a draft code covering multiple EU countries before it can be approved?

- model's answer: If it covers multiple countries, the national authority sends it to the European Board for a check on compliance before approving it.
- intended type: `direct_fact`
- act: GDPR; title: Codes of conduct
- draw: 76

**Sampled passage** `GDPR:art:40:7`

> GDPR Article 40 Codes of conduct, paragraph 7: Where a draft code of conduct relates to processing activities in several Member States, the supervisory authority which is competent pursuant to Article 55 shall, before approving the draft code, amendment or extension, submit it in the procedure referred to in Article 63 to the Board which shall provide an opinion on whether the draft code, amendment or extension complies with this Regulation or, in the situation referred to in paragraph 3 of this Article, provides appropriate safeguards.

Neighbour `GDPR:art:40:6`

> GDPR Article 40 Codes of conduct, paragraph 6: Where the draft code, or amendment or extension is approved in accordance with paragraph 5, and where the code of conduct concerned does not relate to processing activities in several Member States, the supervisory authority shall register and publish the code.

Neighbour `GDPR:art:40:8`

> GDPR Article 40 Codes of conduct, paragraph 8: Where the opinion referred to in paragraph 7 confirms that the draft code, amendment or extension complies with this Regulation, or, in the situation referred to in paragraph 3, provides appropriate safeguards, the Board shall submit its opinion to the Commission.

**Answer**

```json
{"id": "final-n076", "question": "What must a national data watchdog do with a draft code covering multiple EU countries before it can be approved?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n077

**Draft question:** How often must an authority in charge of notified bodies take part in a peer review, and when can that review happen instead of the normal on-site joint assessment?

- model's answer: If your national authority is in charge of notified bodies, a peer review usually happens every three years, often at the same time as on-site joint assessments, but it can instead be done as part of its regular monitoring tasks.
- intended type: `condition_or_exception`
- act: MDR; title: Peer review and exchange of experience between authorities responsible for notified bodies
- draw: 77

**Sampled passage** `MDR:art:48:2`

> MDR Article 48 Peer review and exchange of experience between authorities responsible for notified bodies, paragraph 2: The authorities responsible for notified bodies shall participate in a peer review every third year through the mechanism developed pursuant to paragraph 1 of this Article. Such reviews shall normally be conducted in parallel with the on-site joint assessments described in Article 39. Alternatively, an authority may make the choice of having such reviews take place as part of its monitoring activities referred to in Article 44.

Neighbour `MDR:art:48:1`

> MDR Article 48 Peer review and exchange of experience between authorities responsible for notified bodies, paragraph 1: The Commission shall provide for the organisation of exchange of experience and coordination of administrative practice between the authorities responsible for notified bodies. Such exchange shall cover elements including:
> (a) development of best practice documents relating to the activities of the authorities responsible for notified bodies;
> (b) development of guidance documents for notified bodies in relation to the implementation of this Regulation;
> (c) training and qualification of the experts referred to in Article 40;
> (d) monitoring of trends relating to changes to notified body designations and notifications and trends in certificate withdrawals and transfers between notified bodies;
> (e) monitoring of the application and applicability of scope codes referred to in Article 42(13);
> (f) development of a mechanism for peer reviews between authorities and the Commission;
> (g) methods of communication to the public on the monitoring and surveillance activities of authorities and the Commission on notified bodies.

Neighbour `MDR:art:48:3`

> MDR Article 48 Peer review and exchange of experience between authorities responsible for notified bodies, paragraph 3: The Commission shall participate in the organisation and provide support to the implementation of the peer review mechanism.

**Answer**

```json
{"id": "final-n077", "question": "How often must an authority in charge of notified bodies take part in a peer review, and when can that review happen instead of the normal on-site joint assessment?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n078

**Draft question:** What must the main privacy regulator and other involved regulators do with relevant information when trying to agree on a case?

- model's answer: The primary regulator and the other involved regulators must share all relevant information with each other while trying to reach a common agreement.
- intended type: `who_must_do_what`
- act: GDPR; title: Cooperation between the lead supervisory authority and the other supervisory authorities concerned
- draw: 78

**Sampled passage** `GDPR:art:60:1`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 1: The lead supervisory authority shall cooperate with the other supervisory authorities concerned in accordance with this Article in an endeavour to reach consensus. The lead supervisory authority and the supervisory authorities concerned shall exchange all relevant information with each other.

Neighbour `GDPR:art:60:2`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 2: The lead supervisory authority may request at any time other supervisory authorities concerned to provide mutual assistance pursuant to Article 61 and may conduct joint operations pursuant to Article 62, in particular for carrying out investigations or for monitoring the implementation of a measure concerning a controller or processor established in another Member State.

**Answer**

```json
{"id": "final-n078", "question": "What must the main privacy regulator and other involved regulators do with relevant information when trying to agree on a case?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n079

**Draft question:** How long must a general-purpose AI model's authorised representative keep its technical documentation available for authorities after the model is sold in the Union?

- model's answer: 10 years
- intended type: `number_deadline_amount`
- act: AIA; title: Authorised representatives of providers of general-purpose AI models
- draw: 79

**Sampled passage** `AIA:art:54:3`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 3: The authorised representative shall perform the tasks specified in the mandate received from the provider. It shall provide a copy of the mandate to the AI Office upon request, in one of the official languages of the institutions of the Union. For the purposes of this Regulation, the mandate shall empower the authorised representative to carry out the following tasks:
> (a) verify that the technical documentation specified in Annex XI has been drawn up and all obligations referred to in Article 53 and, where applicable, Article 55 have been fulfilled by the provider;
> (b) keep a copy of the technical documentation specified in Annex XI at the disposal of the AI Office and national competent authorities, for a period of 10 years after the general-purpose AI model has been placed on the market, and the contact details of the provider that appointed the authorised representative;
> (c) provide the AI Office, upon a reasoned request, with all the information and documentation, including that referred to in point (b), necessary to demonstrate compliance with the obligations in this Chapter;
> (d) cooperate with the AI Office and competent authorities, upon a reasoned request, in any action they take in relation to the general-purpose AI model, including when the model is integrated into AI systems placed on the market or put into service in the Union.

Neighbour `AIA:art:54:2`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 2: The provider shall enable its authorised representative to perform the tasks specified in the mandate received from the provider.

Neighbour `AIA:art:54:4`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 4: The mandate shall empower the authorised representative to be addressed, in addition to or instead of the provider, by the AI Office or the competent authorities, on all issues related to ensuring compliance with this Regulation.

**Answer**

```json
{"id": "final-n079", "question": "How long must a general-purpose AI model's authorised representative keep its technical documentation available for authorities after the model is sold in the Union?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n080

**Draft question:** Under the Medical Device Regulation, when must national authorities evaluate a medical device for unacceptable risk or non-compliance?

- model's answer: This occurs when national authorities have reason to believe, based on vigilance data or other information, that a device poses an unacceptable risk to health or safety or otherwise fails to meet the regulation's requirements.
- intended type: `condition_or_exception`
- act: MDR; title: Evaluation of devices suspected of presenting an unacceptable risk or other non-compliance
- draw: 80

**Sampled passage** `MDR:art:94`

> MDR Article 94 Evaluation of devices suspected of presenting an unacceptable risk or other non-compliance: Where the competent authorities of a Member State, based on data obtained by vigilance or market surveillance activities or on other information, have reason to believe that a device:
> (a) may present an unacceptable risk to the health or safety of patients, users or other persons, or to other aspects of the protection of public health; or
> (b) otherwise does not comply with the requirements laid down in this Regulation,
> they shall carry out an evaluation of the device concerned covering all requirements laid down in this Regulation relating to the risk presented by the device, or to any other non-compliance of the device.
> The relevant economic operators shall cooperate with the competent authorities.

**Answer**

```json
{"id": "final-n080", "question": "Under the Medical Device Regulation, when must national authorities evaluate a medical device for unacceptable risk or non-compliance?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n081

**Draft question:** How long does the Commission have to name the joint assessment team after an application is submitted?

- model's answer: Within fourteen days of the submission, the Commission must appoint the joint assessment team.
- intended type: `number_deadline_amount`
- act: MDR; title: Assessment of the application
- draw: 81

**Sampled passage** `MDR:art:39:3`

> MDR Article 39 Assessment of the application, paragraph 3: Within 14 days of the submission referred to in paragraph 2 of this Article, the Commission, in conjunction with the MDCG, shall appoint a joint assessment team made up of three experts, unless the specific circumstances require a different number of experts, chosen from the list referred to in Article 40(2). One of the experts shall be a representative of the Commission who shall coordinate the activities of the joint assessment team. The other two experts shall come from Member States other than the one in which the applicant conformity assessment body is established.
> The joint assessment team shall be comprised of experts who are competent to assess the conformity assessment activities and the types of devices which are the subject of the application or, in particular when the assessment procedure is initiated in accordance with Article 47(3), to ensure that the specific concern can be appropriately assessed.

Neighbour `MDR:art:39:2`

> MDR Article 39 Assessment of the application, paragraph 2: The authority responsible for notified bodies shall submit the preliminary assessment report to the Commission which shall immediately transmit it to the MDCG.

Neighbour `MDR:art:39:4`

> MDR Article 39 Assessment of the application, paragraph 4: Within 90 days of its appointment, the joint assessment team shall review the documentation submitted with the application in accordance with Article 38. The joint assessment team may provide feedback to, or require clarification from, the authority responsible for notified bodies on the application and on the planned on-site assessment.
> The authority responsible for notified bodies together with the joint assessment team shall plan and conduct an on-site assessment of the applicant conformity assessment body and, where relevant, of any subsidiary or subcontractor, located inside or outside the Union, to be involved in the conformity assessment process.
> The on-site assessment of the applicant body shall be led by the authority responsible for notified bodies.

**Answer**

```json
{"id": "final-n081", "question": "How long does the Commission have to name the joint assessment team after an application is submitted?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n082

**Draft question:** If I ask a company for my data but they are unsure I am really who I say I am, can they demand more proof of my identity?

- model's answer: Controllers with reasonable doubts about a requester's identity can ask for extra details to verify who they are.
- intended type: `condition_or_exception`
- act: GDPR; title: Transparent information, communication and modalities for the exercise of the rights of the data subject
- draw: 82

**Sampled passage** `GDPR:art:12:6`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 6: Without prejudice to Article 11, where the controller has reasonable doubts concerning the identity of the natural person making the request referred to in Articles 15 to 21, the controller may request the provision of additional information necessary to confirm the identity of the data subject.

Neighbour `GDPR:art:12:5`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 5: Information provided under Articles 13 and 14 and any communication and any actions taken under Articles 15 to 22 and 34 shall be provided free of charge. Where requests from a data subject are manifestly unfounded or excessive, in particular because of their repetitive character, the controller may either:
> (a) charge a reasonable fee taking into account the administrative costs of providing the information or communication or taking the action requested; or
> (b) refuse to act on the request.
> The controller shall bear the burden of demonstrating the manifestly unfounded or excessive character of the request.

Neighbour `GDPR:art:12:7`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 7: The information to be provided to data subjects pursuant to Articles 13 and 14 may be provided in combination with standardised icons in order to give in an easily visible, intelligible and clearly legible manner a meaningful overview of the intended processing. Where the icons are presented electronically they shall be machine-readable.

**Answer**

```json
{"id": "final-n082", "question": "If I ask a company for my data but they are unsure I am really who I say I am, can they demand more proof of my identity?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n083

**Draft question:** According to the AI Act, which group of people is required to gather and review how their deployed systems are performing to spot issues needing action?

- model's answer: The obligation to carry out post-market monitoring activities for the AI systems they provide rests with the providers of those systems.
- intended type: `who_must_do_what`
- act: AIA; title: Definitions
- draw: 83

**Sampled passage** `AIA:art:3:p3`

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

Neighbour `AIA:art:3:p2`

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

Neighbour `AIA:art:3:p4`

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

**Answer**

```json
{"id": "final-n083", "question": "According to the AI Act, which group of people is required to gather and review how their deployed systems are performing to spot issues needing action?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n084

**Draft question:** What disposal safety warnings are required for medical devices that might leave behind needles or contaminated items for staff to handle?

- model's answer: Instructions must include warnings and precautions for safe disposal, covering hazards like infection, sharps, and contaminated surgical equipment.
- intended type: `who_must_do_what`
- act: MDR; title: GENERAL SAFETY AND PERFORMANCE REQUIREMENTS
- draw: 84

**Sampled passage** `MDR:anx:I:s24:p3`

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

Neighbour `MDR:anx:I:s24:p2`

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

Neighbour `MDR:anx:I:s24:p4`

> MDR Annex I GENERAL SAFETY AND PERFORMANCE REQUIREMENTS, 23.4. Information in the instructions for use: If in accordance with the point (d) of Section 23.1 no instructions for use are required, this information shall be made available to the user upon request;
> (w) for devices intended for use by lay persons, the circumstances in which the user should consult a healthcare professional;
> (x) for the devices covered by this Regulation pursuant to Article 1(2), information regarding the absence of a clinical benefit and the risks related to use of the device;
> (y) date of issue of the instructions for use or, if they have been revised, date of issue and identifier of the latest revision of the instructions for use;
> (z) a notice to the user and/or patient that any serious incident that has occurred in relation to the device should be reported to the manufacturer and the competent authority of the Member State in which the user and/or patient is established;
> (aa) information to be supplied to the patient with an implanted device in accordance with Article 18;
> (ab) for devices that incorporate electronic programmable systems, including software, or software that are devices in themselves, minimum requirements concerning hardware, IT networks characteristics and IT security measures, including protection against unauthorised access, necessary to run the software as intended.

**Answer**

```json
{"id": "final-n084", "question": "What disposal safety warnings are required for medical devices that might leave behind needles or contaminated items for staff to handle?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n085

**Draft question:** When the EU sets up common rules for AI regulatory sandboxes, what three main areas must those rules cover?

- model's answer: The implementing acts must cover eligibility and selection criteria, application and exit procedures including the sandbox plan and report, and the terms and conditions for participants.
- intended type: `condition_or_exception`
- act: AIA; title: Detailed arrangements for, and functioning of, AI regulatory sandboxes
- draw: 85

**Sampled passage** `AIA:art:58:1`

> AIA Article 58 Detailed arrangements for, and functioning of, AI regulatory sandboxes, paragraph 1: In order to avoid fragmentation across the Union, the Commission shall adopt implementing acts specifying the detailed arrangements for the establishment, development, implementation, operation and supervision of the AI regulatory sandboxes. The implementing acts shall include common principles on the following issues:
> (a) eligibility and selection criteria for participation in the AI regulatory sandbox;
> (b) procedures for the application, participation, monitoring, exiting from and termination of the AI regulatory sandbox, including the sandbox plan and the exit report;
> (c) the terms and conditions applicable to the participants.
> Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 98(2).

Neighbour `AIA:art:58:2:p1`

> AIA Article 58 Detailed arrangements for, and functioning of, AI regulatory sandboxes, paragraph 2: The implementing acts referred to in paragraph 1 shall ensure:
> (a) that AI regulatory sandboxes are open to any applying provider or prospective provider of an AI system who fulfils eligibility and selection criteria, which shall be transparent and fair, and that national competent authorities inform applicants of their decision within three months of the application;
> (b) that AI regulatory sandboxes allow broad and equal access and keep up with demand for participation; providers and prospective providers may also submit applications in partnerships with deployers and other relevant third parties;
> (c) that the detailed arrangements for, and conditions concerning AI regulatory sandboxes support, to the best extent possible, flexibility for national competent authorities to establish and operate their AI regulatory sandboxes;
> (d) that access to the AI regulatory sandboxes is free of charge for SMEs, including start-ups, without prejudice to exceptional costs that national competent authorities may recover in a fair and proportionate manner;
> (e) that they facilitate providers and prospective providers, by means of the learning outcomes of the AI regulatory sandboxes, in complying with conformity assessment obligations under this Regulation and the voluntary application of the codes of conduct referred to in Article 95;
> (f) that AI regulatory sandboxes facilitate the involvement of other relevant actors within the AI ecosystem, such as notified bodies and standardisation organisations, SMEs, including start-ups, enterprises, innovators, testing and experimentation facilities, research and experimentation labs and European Digital Innovation Hubs, centres of excellence, individual researchers, in order to allow and facilitate cooperation with the public and private sectors;
> (g) that procedures, processes and administrative requirements for application, selection, participation and exiting the AI regulatory sandbox are simple, easily intelligible, and clearly communicated in order to facilitate the participation of SMEs, including start-ups, with limited legal and administrative capacities and are streamlined across the Union, in order to avoid fragmentation and that participation in an AI regulatory sandbox established by a Member State, or by the European Data Protection Supervisor is mutually and uniformly recognised and carries the same legal effects across the Union;
> (h) that participation in the AI regulatory sandbox is limited to a period that is appropriate to the complexity and scale of the project and that may be extended by the national competent authority;

**Answer**

```json
{"id": "final-n085", "question": "When the EU sets up common rules for AI regulatory sandboxes, what three main areas must those rules cover?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n086

**Draft question:** Who can ask the European committee for an urgent opinion when national regulators fail to protect people's rights quickly?

- model's answer: When competent regulators fail to act quickly enough to safeguard people's rights, the national privacy body can ask the European committee for an immediate opinion or binding ruling.
- intended type: `who_must_do_what`
- act: GDPR; title: Urgency procedure
- draw: 86

**Sampled passage** `GDPR:art:66:3`

> GDPR Article 66 Urgency procedure, paragraph 3: Any supervisory authority may request an urgent opinion or an urgent binding decision, as the case may be, from the Board where a competent supervisory authority has not taken an appropriate measure in a situation where there is an urgent need to act, in order to protect the rights and freedoms of data subjects, giving reasons for requesting such opinion or decision, including for the urgent need to act.

Neighbour `GDPR:art:66:2`

> GDPR Article 66 Urgency procedure, paragraph 2: Where a supervisory authority has taken a measure pursuant to paragraph 1 and considers that final measures need urgently be adopted, it may request an urgent opinion or an urgent binding decision from the Board, giving reasons for requesting such opinion or decision.

Neighbour `GDPR:art:66:4`

> GDPR Article 66 Urgency procedure, paragraph 4: By derogation from Article 64(3) and Article 65(2), an urgent opinion or an urgent binding decision referred to in paragraphs 2 and 3 of this Article shall be adopted within two weeks by simple majority of the members of the Board.

**Answer**

```json
{"id": "final-n086", "question": "Who can ask the European committee for an urgent opinion when national regulators fail to protect people's rights quickly?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n087

**Draft question:** When regulators check medical devices, what specific information sources must they consider to guide their actions?

- model's answer: Authorities base their checks on risk assessment principles, vigilance data, and complaints.
- intended type: `direct_fact`
- act: MDR; title: Market surveillance activities
- draw: 87

**Sampled passage** `MDR:art:93:1`

> MDR Article 93 Market surveillance activities, paragraph 1: The competent authorities shall perform appropriate checks on the conformity characteristics and performance of devices including, where appropriate, a review of documentation and physical or laboratory checks on the basis of adequate samples. The competent authorities shall, in particular, take account of established principles regarding risk assessment and risk management, vigilance data and complaints.

Neighbour `MDR:art:93:2`

> MDR Article 93 Market surveillance activities, paragraph 2: The competent authorities shall draw up annual surveillance activity plans and allocate a sufficient number of material and competent human resources in order to carry out those activities taking into account the European market surveillance programme developed by the MDCG pursuant to Article 105 and local circumstances.

**Answer**

```json
{"id": "final-n087", "question": "When regulators check medical devices, what specific information sources must they consider to guide their actions?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n088

**Draft question:** How does the GDPR define an international organisation in its list of key terms?

- model's answer: An 'international organisation' is an entity governed by public international law or a body created through an agreement between two or more countries.
- intended type: `direct_fact`
- act: GDPR; title: Definitions
- draw: 88

**Sampled passage** `GDPR:art:4:p4`

> GDPR Article 4 Definitions: (24) ‘relevant and reasoned objection’ means an objection to a draft decision as to whether there is an infringement of this Regulation, or whether envisaged action in relation to the controller or processor complies with this Regulation, which clearly demonstrates the significance of the risks posed by the draft decision as regards the fundamental rights and freedoms of data subjects and, where applicable, the free flow of personal data within the Union;
> (25) ‘information society service’ means a service as defined in point (b) of Article 1(1) of Directive (EU) 2015/1535 of the European Parliament and of the Council ;
> (26) ‘international organisation’ means an organisation and its subordinate bodies governed by public international law, or any other body which is set up by, or on the basis of, an agreement between two or more countries.

Neighbour `GDPR:art:4:p3`

> GDPR Article 4 Definitions: (b) as regards a processor with establishments in more than one Member State, the place of its central administration in the Union, or, if the processor has no central administration in the Union, the establishment of the processor in the Union where the main processing activities in the context of the activities of an establishment of the processor take place to the extent that the processor is subject to specific obligations under this Regulation;
> (17) ‘representative’ means a natural or legal person established in the Union who, designated by the controller or processor in writing pursuant to Article 27, represents the controller or processor with regard to their respective obligations under this Regulation;
> (18) ‘enterprise’ means a natural or legal person engaged in an economic activity, irrespective of its legal form, including partnerships or associations regularly engaged in an economic activity;
> (19) ‘group of undertakings’ means a controlling undertaking and its controlled undertakings;
> (20) ‘binding corporate rules’ means personal data protection policies which are adhered to by a controller or processor established on the territory of a Member State for transfers or a set of transfers of personal data to a controller or processor in one or more third countries within a group of undertakings, or group of enterprises engaged in a joint economic activity;
> (21) ‘supervisory authority’ means an independent public authority which is established by a Member State pursuant to Article 51;
> (22) ‘supervisory authority concerned’ means a supervisory authority which is concerned by the processing of personal data because:
> (a) the controller or processor is established on the territory of the Member State of that supervisory authority;
> (b) data subjects residing in the Member State of that supervisory authority are substantially affected or likely to be substantially affected by the processing; or
> (c) a complaint has been lodged with that supervisory authority;
> (23) ‘cross-border processing’ means either:
> (a) processing of personal data which takes place in the context of the activities of establishments in more than one Member State of a controller or processor in the Union where the controller or processor is established in more than one Member State; or
> (b) processing of personal data which takes place in the context of the activities of a single establishment of a controller or processor in the Union but which substantially affects or is likely to substantially affect data subjects in more than one Member State.

**Answer**

```json
{"id": "final-n088", "question": "How does the GDPR define an international organisation in its list of key terms?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n090

**Draft question:** Which organization has the authority to create technical standards for data protection seals, marks, and certification mechanisms?

- model's answer: The body responsible for creating technical standards for data protection seals, marks, and certification mechanisms.
- intended type: `direct_fact`
- act: GDPR; title: Certification bodies
- draw: 90

**Sampled passage** `GDPR:art:43:9`

> GDPR Article 43 Certification bodies, paragraph 9: The Commission may adopt implementing acts laying down technical standards for certification mechanisms and data protection seals and marks, and mechanisms to promote and recognise those certification mechanisms, seals and marks. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 93(2).

Neighbour `GDPR:art:43:8`

> GDPR Article 43 Certification bodies, paragraph 8: The Commission shall be empowered to adopt delegated acts in accordance with Article 92 for the purpose of specifying the requirements to be taken into account for the data protection certification mechanisms referred to in Article 42(1).

**Answer**

```json
{"id": "final-n090", "question": "Which organization has the authority to create technical standards for data protection seals, marks, and certification mechanisms?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
