# New questions: final_new_batch_02 (25 drafts)

Written by `python eval/gold/new_questions.py draft`. Drafted by `qwen/qwen3.8-27b` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `final_new_batch_02.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; an edit changes the wording only.
The gold may be other units than the sampled passage.

## final-n032

**Draft question:** If a market surveillance authority decides a non-high-risk AI system is actually high-risk, what does it tell the provider to do?

- model's answer: It will require the provider to make the system comply with the rules and implement fixes within a set timeframe.
- intended type: `direct_fact`
- act: AIA; title: Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III
- draw: 32

**Sampled passage** `AIA:art:80:2`

> AIA Article 80 Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III, paragraph 2: Where, in the course of that evaluation, the market surveillance authority finds that the AI system concerned is high-risk, it shall without undue delay require the relevant provider to take all necessary actions to bring the AI system into compliance with the requirements and obligations laid down in this Regulation, as well as take appropriate corrective action within a period the market surveillance authority may prescribe.

Neighbour `AIA:art:80:1`

> AIA Article 80 Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III, paragraph 1: Where a market surveillance authority has sufficient reason to consider that an AI system classified by the provider as non-high-risk pursuant to Article 6(3) is indeed high-risk, the market surveillance authority shall carry out an evaluation of the AI system concerned in respect of its classification as a high-risk AI system based on the conditions set out in Article 6(3) and the Commission guidelines.

Neighbour `AIA:art:80:3`

> AIA Article 80 Procedure for dealing with AI systems classified by the provider as non-high-risk in application of Annex III, paragraph 3: Where the market surveillance authority considers that the use of the AI system concerned is not restricted to its national territory, it shall inform the Commission and the other Member States without undue delay of the results of the evaluation and of the actions which it has required the provider to take.

**Answer**

```json
{"id": "final-n032", "question": "If a market surveillance authority decides a non-high-risk AI system is actually high-risk, what does it tell the provider to do?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n034

**Draft question:** When planning a medical device study, what specific elements does the required protocol document need to cover?

- model's answer: The study plan must explain the reasoning, goals, design approach, oversight activities, execution details, documentation practices, and how data will be analyzed.
- intended type: `who_must_do_what`
- act: MDR; title: CLINICAL INVESTIGATIONS
- draw: 34

**Sampled passage** `MDR:anx:XV:s6`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3. Clinical Investigation Plan: The clinical investigation plan (CIP) shall set out the rationale, objectives, design methodology, monitoring, conduct, record-keeping and the method of analysis for the clinical investigation. It shall contain in particular the information as laid down in this Annex. If part of this information is submitted in a separate document, it shall be referenced in the CIP.

Neighbour `MDR:anx:XV:s5:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, 2. Investigator's Brochure: 2.6. In the case of devices that incorporate a medicinal substance, including a human blood or plasma derivative or devices manufactured utilising non-viable tissues or cells of human or animal origin, or their derivatives, detailed information on the medicinal substance or on the tissues, cells or their derivatives, and on the compliance with the relevant general safety and performance requirements and the specific risk management in relation to the substance or tissues, cells or their derivatives, as well as evidence for the added value of incorporation of such constituents in relation to the clinical benefit and/or safety of the device.
> 2.7. A list detailing the fulfilment of the relevant general safety and performance requirements set out in Annex I, including the standards and CS applied, in full or in part, as well as a description of the solutions for fulfilling the relevant general safety and performance requirements, in so far as those standards and CS have not or have only been partly fulfilled or are lacking.
> 2.8. A detailed description of the clinical procedures and diagnostic tests used in the course of the clinical investigation and in particular information on any deviation from normal clinical practice.

Neighbour `MDR:anx:XV:s7:p1`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3.1. General: 3.1.1. Single identification number of the clinical investigation, as referred to in Article 70(1).
> 3.1.2. Identification of the sponsor — name, address and contact details of the sponsor and, where applicable, the name, address and contact details of the sponsor's contact person or legal representative in accordance with Article 62(2) established in the Union.
> 3.1.3. Information on the principal investigator at each investigational site, the coordinating investigator for the investigation, the address details for each investigational site and the emergency contact details for the principal investigator at each site. The roles, responsibilities and qualifications of the various kinds of investigators shall be specified in the CIP.
> 3.1.4. A brief description of how the clinical investigation is financed and a brief description of the agreement between the sponsor and the site.
> 3.1.5. Overall synopsis of the clinical investigation, in an official Union language determined by the Member State concerned.
> 3.2. Identification and description of the device, including its intended purpose, its manufacturer, its traceability, the target population, materials coming into contact with the human body, the medical or surgical procedures involved in its use and the necessary training and experience for its use, background literature review, the current state of the art in clinical care in the relevant field of application and the proposed benefits of the new device.
> 3.3. Risks and clinical benefits of the device to be examined, with justification of the corresponding expected clinical outcomes in the clinical investigation plan.
> 3.4. Description of the relevance of the clinical investigation in the context of the state of the art of clinical practice.
> 3.5. Objectives and hypotheses of the clinical investigation.
> 3.6. Design of the clinical investigation with evidence of its scientific robustness and validity.
> 3.6.1. General information such as type of investigation with rationale for choosing it, for its endpoints and for its variables as set out in the clinical evaluation plan.
> 3.6.2. Information on the investigational device, on any comparator and on any other device or medication to be used in the clinical investigation.
> 3.6.3. Information on subjects, selection criteria, size of investigation population, representativeness of investigation population in relation to target population and, if applicable, information on vulnerable subjects involved such as children, pregnant women, immuno-compromised or, elderly subjects.

**Answer**

```json
{"id": "final-n034", "question": "When planning a medical device study, what specific elements does the required protocol document need to cover?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n035

**Draft question:** How long after a notification with accreditation proof can a conformity assessment body begin work without objections?

- model's answer: If accreditation proof is provided, the body can begin acting within two weeks if no objections appear; otherwise, it must wait two months.
- intended type: `number_deadline_amount`
- act: AIA; title: Notification procedure
- draw: 35

**Sampled passage** `AIA:art:30:4`

> AIA Article 30 Notification procedure, paragraph 4: The conformity assessment body concerned may perform the activities of a notified body only where no objections are raised by the Commission or the other Member States within two weeks of a notification by a notifying authority where it includes an accreditation certificate referred to in Article 29(2), or within two months of a notification by the notifying authority where it includes documentary evidence referred to in Article 29(3).

Neighbour `AIA:art:30:3`

> AIA Article 30 Notification procedure, paragraph 3: The notification referred to in paragraph 2 of this Article shall include full details of the conformity assessment activities, the conformity assessment module or modules, the types of AI systems concerned, and the relevant attestation of competence. Where a notification is not based on an accreditation certificate as referred to in Article 29(2), the notifying authority shall provide the Commission and the other Member States with documentary evidence which attests to the competence of the conformity assessment body and to the arrangements in place to ensure that that body will be monitored regularly and will continue to satisfy the requirements laid down in Article 31.

Neighbour `AIA:art:30:5`

> AIA Article 30 Notification procedure, paragraph 5: Where objections are raised, the Commission shall, without delay, enter into consultations with the relevant Member States and the conformity assessment body. In view thereof, the Commission shall decide whether the authorisation is justified. The Commission shall address its decision to the Member State concerned and to the relevant conformity assessment body.

**Answer**

```json
{"id": "final-n035", "question": "How long after a notification with accreditation proof can a conformity assessment body begin work without objections?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n036

**Draft question:** When must public bodies start fully following AI rules for high-risk tools that were already being used before 2026?

- model's answer: Before the 2026 deadline, rules only hit high-risk tools if their designs change significantly, while public bodies must follow all rules by 2030.
- intended type: `direct_fact`
- act: AIA; title: AI systems already placed on the market or put into service and general-purpose AI models already placed on the marked
- draw: 36

**Sampled passage** `AIA:art:111:2`

> AIA Article 111 AI systems already placed on the market or put into service and general-purpose AI models already placed on the marked, paragraph 2: Without prejudice to the application of Article 5 as referred to in Article 113(3), point (a), this Regulation shall apply to operators of high-risk AI systems, other than the systems referred to in paragraph 1 of this Article, that have been placed on the market or put into service before 2 August 2026, only if, as from that date, those systems are subject to significant changes in their designs. In any case, the providers and deployers of high-risk AI systems intended to be used by public authorities shall take the necessary steps to comply with the requirements and obligations of this Regulation by 2 August 2030.

Neighbour `AIA:art:111:1`

> AIA Article 111 AI systems already placed on the market or put into service and general-purpose AI models already placed on the marked, paragraph 1: Without prejudice to the application of Article 5 as referred to in Article 113(3), point (a), AI systems which are components of the large-scale IT systems established by the legal acts listed in Annex X that have been placed on the market or put into service before 2 August 2027 shall be brought into compliance with this Regulation by 31 December 2030.
> The requirements laid down in this Regulation shall be taken into account in the evaluation of each large-scale IT system established by the legal acts listed in Annex X to be undertaken as provided for in those legal acts and where those legal acts are replaced or amended.

Neighbour `AIA:art:111:3`

> AIA Article 111 AI systems already placed on the market or put into service and general-purpose AI models already placed on the marked, paragraph 3: Providers of general-purpose AI models that have been placed on the market before 2 August 2025 shall take the necessary steps in order to comply with the obligations laid down in this Regulation by 2 August 2027.

**Answer**

```json
{"id": "final-n036", "question": "When must public bodies start fully following AI rules for high-risk tools that were already being used before 2026?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n037

**Draft question:** Can a high-risk AI seller put a non-compliant system on sale, and what must they do if it is dangerous?

- model's answer: No; they must not sell it until it is fixed, and if it poses a danger, they must notify the maker or importer.
- intended type: `condition_or_exception`
- act: AIA; title: Obligations of distributors
- draw: 37

**Sampled passage** `AIA:art:24:2`

> AIA Article 24 Obligations of distributors, paragraph 2: Where a distributor considers or has reason to consider, on the basis of the information in its possession, that a high-risk AI system is not in conformity with the requirements set out in Section 2, it shall not make the high-risk AI system available on the market until the system has been brought into conformity with those requirements. Furthermore, where the high-risk AI system presents a risk within the meaning of Article 79(1), the distributor shall inform the provider or the importer of the system, as applicable, to that effect.

Neighbour `AIA:art:24:1`

> AIA Article 24 Obligations of distributors, paragraph 1: Before making a high-risk AI system available on the market, distributors shall verify that it bears the required CE marking, that it is accompanied by a copy of the EU declaration of conformity referred to in Article 47 and instructions for use, and that the provider and the importer of that system, as applicable, have complied with their respective obligations as laid down in Article 16, points (b) and (c) and Article 23(3).

Neighbour `AIA:art:24:3`

> AIA Article 24 Obligations of distributors, paragraph 3: Distributors shall ensure that, while a high-risk AI system is under their responsibility, storage or transport conditions, where applicable, do not jeopardise the compliance of the system with the requirements set out in Section 2.

**Answer**

```json
{"id": "final-n037", "question": "Can a high-risk AI seller put a non-compliant system on sale, and what must they do if it is dangerous?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n038

**Draft question:** What key sections must a finished study report for a medical device trial contain?

- model's answer: A full clinical investigation report must include a plan overview, study outcomes, side effect summaries, and final safety conclusions.
- intended type: `who_must_do_what`
- act: MDR; title: CLINICAL INVESTIGATIONS
- draw: 38

**Sampled passage** `MDR:anx:XV:s9:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, CHAPTER III OTHER OBLIGATIONS OF THE SPONSOR: — A summary of the clinical investigation plan covering objectives, design, ethical aspects, monitoring and quality measures, selection criteria, target patient populations, sample size, treatment schedules, follow-up duration, concomitant treatments, statistical plan, including hypothesis, sample size calculation and analysis methods, as well as a justification.
> — Results of the clinical investigation covering, with rationale and justification, subject demographics, analysis of results related to chosen endpoints, details of subgroup analysis, as well as compliance with the CIP, and covering follow-up of missing data and of patients withdrawing from the clinical investigation, or lost to follow-up.
> — Summary of serious adverse events, adverse device effects, device deficiencies and any relevant corrective actions.
> — Discussion and overall conclusions covering safety and performance results, assessment of risks and clinical benefits, discussion of clinical relevance in accordance with clinical state of the art, any specific precautions for specific patient populations, implications for the investigational device, limitations of the investigation.

Neighbour `MDR:anx:XV:s9:p1`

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

**Answer**

```json
{"id": "final-n038", "question": "What key sections must a finished study report for a medical device trial contain?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n039

**Draft question:** If a market surveillance authority objects to real-world AI testing, what must they tell the provider about challenging it?

- model's answer: They should state the reasons for the action and describe how the provider or prospective provider can challenge it.
- intended type: `direct_fact`
- act: AIA; title: Supervision of testing in real world conditions by market surveillance authorities
- draw: 39

**Sampled passage** `AIA:art:76:4`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 4: Where a market surveillance authority has taken a decision referred to in paragraph 3 of this Article, or has issued an objection within the meaning of Article 60(4), point (b), the decision or the objection shall indicate the grounds therefor and how the provider or prospective provider can challenge the decision or objection.

Neighbour `AIA:art:76:3`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 3: Where a market surveillance authority has been informed by the prospective provider, the provider or any third party of a serious incident or has other grounds for considering that the conditions set out in Articles 60 and 61 are not met, it may take either of the following decisions on its territory, as appropriate:
> (a) to suspend or terminate the testing in real world conditions;
> (b) to require the provider or prospective provider and the deployer or prospective deployer to modify any aspect of the testing in real world conditions.

Neighbour `AIA:art:76:5`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 5: Where applicable, where a market surveillance authority has taken a decision referred to in paragraph 3, it shall communicate the grounds therefor to the market surveillance authorities of other Member States in which the AI system has been tested in accordance with the testing plan.

**Answer**

```json
{"id": "final-n039", "question": "If a market surveillance authority objects to real-world AI testing, what must they tell the provider about challenging it?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n040

**Draft question:** If a maker has no EU office or appointed rep, who settles disputes with a notified body about device class rules?

- model's answer: The conflict goes to the regulator in the country where the designated representative is located.
- intended type: `condition_or_exception`
- act: MDR; title: Classification of devices
- draw: 40

**Sampled passage** `MDR:art:51:2`

> MDR Article 51 Classification of devices, paragraph 2: Any dispute between the manufacturer and the notified body concerned, arising from the application of Annex VIII, shall be referred for a decision to the competent authority of the Member State in which the manufacturer has its registered place of business. In cases where the manufacturer has no registered place of business in the Union and has not yet designated an authorised representative, the matter shall be referred to the competent authority of the Member State in which the authorised representative referred to in the last indent of point (b) of the second paragraph of Section 2.2 of Annex IX has its registered place of business. Where the notified body concerned is established in a Member State other than that of the manufacturer, the competent authority shall adopt its decision after consultation with the competent authority of the Member State that designated the notified body.
> The competent authority of the Member State in which the manufacturer has its registered place of business shall notify the MDCG and the Commission of its decision. The decision shall be made available upon request.

Neighbour `MDR:art:51:1`

> MDR Article 51 Classification of devices, paragraph 1: Devices shall be divided into classes I, IIa, IIb and III, taking into account the intended purpose of the devices and their inherent risks. Classification shall be carried out in accordance with Annex VIII.

Neighbour `MDR:art:51:3`

> MDR Article 51 Classification of devices, paragraph 3: At the request of a Member State the Commission shall after consulting the MDCG, decide, by means of implementing acts, on the following:
> (a) application of Annex VIII to a given device, or category or group of devices, with a view to determining the classification of such devices;
> (b) that a device, or category or group of devices, shall for reasons of public health based on new scientific evidence, or based on any information which becomes available in the course of the vigilance and market surveillance activities be reclassified, by way of derogation from Annex VIII.

**Answer**

```json
{"id": "final-n040", "question": "If a maker has no EU office or appointed rep, who settles disputes with a notified body about device class rules?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n041

**Draft question:** What does product verification mean when a company checks every finished medical device before selling it in the EU?

- model's answer: Issuing an EU declaration of conformity after examining each manufactured unit to confirm it matches the certified type and meets legal requirements.
- intended type: `direct_fact`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION
- draw: 41

**Sampled passage** `MDR:anx:XI:s7`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, PART B PRODUCT VERIFICATION: 11. Product verification shall be understood to be the procedure whereby after examination of every manufactured device, the manufacturer, by issuing an EU declaration of conformity in accordance with Article 19 and Annex IV, shall be deemed to ensure and to declare that the devices which have been subject to the procedure set out in Sections 14 and 15 conform to the type described in the EU type-examination certificate and meet the requirements of this Regulation which apply to them.
> 12. The manufacturer shall take all the measures necessary to ensure that the manufacturing process produces devices which conform to the type described in the EU type-examination certificate and to the requirements of the Regulation which apply to them. Prior to the start of manufacture, the manufacturer shall prepare documents defining the manufacturing process, in particular as regards sterilisation where necessary, together with all routine, pre-established procedures to be implemented to ensure homogeneous production and, where appropriate, conformity of the devices with the type described in the EU type-examination certificate and with the requirements of this Regulation which apply to them.
> In addition, for devices placed on the market in a sterile condition, and only for those aspects of the manufacturing process designed to secure and maintain sterility, the manufacturer shall apply the provisions of Sections 6 and 7.
> 13. The manufacturer shall undertake to institute and keep up to date a post-market surveillance plan, including a PMCF plan, and the procedures ensuring compliance with the obligations of the manufacturer resulting from the provisions on vigilance and post-market surveillance system set out in Chapter VII.
> 14. The notified body shall carry out the appropriate examinations and tests in order to verify the conformity of the device with the requirements of the Regulation by examining and testing every product as specified in Section 15.
> The examinations and tests referred to in the first paragraph of this Section shall not apply to aspects of the manufacturing process designed to secure sterility.

Neighbour `MDR:anx:XI:s6`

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

Neighbour `MDR:anx:XI:s8`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 15. Verification by examination and testing of every product: 15.1. Every device shall be examined individually and the appropriate physical or laboratory tests as defined in the relevant standard or standards referred to in Article 8, or equivalent tests and assessments, shall be carried out in order to verify, where appropriate, the conformity of the devices with the type described in the EU type-examination certificate and with the requirements of this Regulation which apply to them.
> 15.2. The notified body shall affix, or have affixed, its identification number to each approved device and shall draw up an EU product verification certificate relating to the tests and assessments carried out.
> 16. Batch verification in the case of devices incorporating, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in Article 1(8).
> Upon completing the manufacture of each batch of devices that incorporate, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in the first subparagraph of Article 1(8), the manufacturer shall inform the notified body of the release of the batch of devices and send it the official certificate concerning the release of the batch of human blood or plasma derivative used in the device, issued by a Member State laboratory or a laboratory designated for that purpose by a Member State in accordance with Article 114(2) of Directive 2001/83/EC.

**Answer**

```json
{"id": "final-n041", "question": "What does product verification mean when a company checks every finished medical device before selling it in the EU?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n043

**Draft question:** If my country does not specify a language, can my certification agency pick which EU language to use for technical reports?

- model's answer: A regulator can mandate specific EU languages for technical reports, or the certification agency may pick any acceptable EU language if no mandate exists.
- intended type: `condition_or_exception`
- act: MDR; title: Conformity assessment procedures
- draw: 43

**Sampled passage** `MDR:art:52:12`

> MDR Article 52 Conformity assessment procedures, paragraph 12: The Member State in which the notified body is established may require that all or certain documents, including the technical documentation, audit, assessment and inspection reports, relating to the procedures referred to in paragraphs 1 to 7 and 9 to 11 be made available in an official Union language(s) determined by that Member State. In the absence of such requirement, those documents shall be available in any official Union language acceptable to the notified body.

Neighbour `MDR:art:52:11`

> MDR Article 52 Conformity assessment procedures, paragraph 11: In addition to the procedures applicable pursuant to paragraph 3, 4, 6, or 7, in the case of devices that are composed of substances or of combinations of substances that are intended to be introduced into the human body via a body orifice or applied to the skin and that are absorbed by or locally dispersed in the human body, the procedure specified in Section 5.4 of Annex IX or Section 6 of Annex X, as applicable, shall also apply.

Neighbour `MDR:art:52:13`

> MDR Article 52 Conformity assessment procedures, paragraph 13: Investigational devices shall be subject to the requirements set out in Articles 62 to 81.

**Answer**

```json
{"id": "final-n043", "question": "If my country does not specify a language, can my certification agency pick which EU language to use for technical reports?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n045

**Draft question:** When regulators review a notified body's work, what specific things related to the manufacturer's paperwork and the body's conclusions do they verify?

- model's answer: When responsible authorities check a notified body's work, they verify the methods applied, the records kept, the final judgments made, and the manufacturer's technical and clinical evaluation papers that the body relied on.
- intended type: `direct_fact`
- act: MDR; title: Review of notified body assessment of technical documentation and clinical evaluation documentation
- draw: 45

**Sampled passage** `MDR:art:45:3`

> MDR Article 45 Review of notified body assessment of technical documentation and clinical evaluation documentation, paragraph 3: The authority responsible for notified bodies shall review whether the assessment by the notified body was conducted appropriately and shall check the procedures used, associated documentation and the conclusions drawn by the notified body. Such checking shall include the technical documentation and clinical evaluation documentation of the manufacturer upon which the notified body has based its assessment. Such reviews shall be conducted utilising CS.

Neighbour `MDR:art:45:2`

> MDR Article 45 Review of notified body assessment of technical documentation and clinical evaluation documentation, paragraph 2: The sampling of files to be reviewed in accordance with paragraph 1 shall be planned and representative of the types and risk of devices certified by the notified body, in particular high-risk devices, and be appropriately justified and documented in a sampling plan, which shall be made available by the authority responsible for notified bodies to the MDCG upon request.

Neighbour `MDR:art:45:4`

> MDR Article 45 Review of notified body assessment of technical documentation and clinical evaluation documentation, paragraph 4: Those reviews shall also form part of the re-assessment of notified bodies in accordance with Article 44(10) and the joint assessment activities referred to in Article 47(3). The reviews shall be conducted utilising appropriate expertise.

**Answer**

```json
{"id": "final-n045", "question": "When regulators review a notified body's work, what specific things related to the manufacturer's paperwork and the body's conclusions do they verify?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n046

**Draft question:** How long must a custom-made medical device statement be kept, and is there a longer period for implantable items?

- model's answer: A regular custom-made device statement must be kept for at least 10 years, but implantable devices require 15 years.
- intended type: `number_deadline_amount`
- act: MDR; title: PROCEDURE FOR CUSTOM-MADE DEVICES
- draw: 46

**Sampled passage** `MDR:anx:XIII`

> MDR Annex XIII PROCEDURE FOR CUSTOM-MADE DEVICES: 1. For custom-made devices, the manufacturer or its authorised representative shall draw up a statement containing all of the following information:
> — the name and address of the manufacturer, and of all manufacturing sites,
> — if applicable, the name and address of the authorised representative,
> — data allowing identification of the device in question,
> — a statement that the device is intended for exclusive use by a particular patient or user, identified by name, an acronym or a numerical code,
> — the name of the person who made out the prescription and who is authorised by national law by virtue of their professional qualifications to do so, and, where applicable, the name of the health institution concerned,
> — the specific characteristics of the product as indicated by the prescription,
> — a statement that the device in question conforms to the general safety and performance requirements set out in Annex I and, where applicable, indicating which general safety and performance requirements have not been fully met, together with the grounds,
> — where applicable, an indication that the device contains or incorporates a medicinal substance, including a human blood or plasma derivative, or tissues or cells of human origin, or of animal origin as referred to in Regulation (EU) No 722/2012.
> 2. The manufacturer shall undertake to keep available for the competent national authorities documentation that indicates its manufacturing site or sites and allows an understanding to be formed of the design, manufacture and performance of the device, including the expected performance, so as to allow assessment of conformity with the requirements of this Regulation.
> 3. The manufacturer shall take all the measures necessary to ensure that the manufacturing process produces devices which are manufactured in accordance with the documentation referred to in Section 2.
> 4. The statement referred to in the introductory part of Section 1 shall be kept for a period of at least 10 years after the device has been placed on the market. In the case of implantable devices, the period shall be at least 15 years.
> Section 8 of Annex IX shall apply.
> 5. The manufacturer shall review and document experience gained in the post-production phase, including from PMCF as referred to in Part B of Annex XIV, and implement appropriate means to apply any necessary corrective action, In that context, it shall report in accordance with Article 87(1) to the competent authorities any serious incidents or field safety corrective actions or both as soon as it learns of them.

**Answer**

```json
{"id": "final-n046", "question": "How long must a custom-made medical device statement be kept, and is there a longer period for implantable items?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n047

**Draft question:** How many days does a country or the Commission have to object in writing after a notified body is formally notified under the MDR??

- model's answer: A national authority or the European Commission has 28 days to lodge formal written objections about a notified body after it is formally notified.
- intended type: `number_deadline_amount`
- act: MDR; title: Designation and notification procedure
- draw: 47

**Sampled passage** `MDR:art:42:6`

> MDR Article 42 Designation and notification procedure, paragraph 6: Within 28 days of the notification referred to in paragraph 2, a Member State or the Commission may raise written objections, setting out its arguments, with regard either to the notified body or to its monitoring by the authority responsible for notified bodies. Where no objection is raised, the Commission shall publish in NANDO the notification within 42 days of its having been notified as referred to in paragraph 2.

Neighbour `MDR:art:42:5`

> MDR Article 42 Designation and notification procedure, paragraph 5: The notifying Member State shall, without prejudice to Article 44, inform the Commission and the other Member States of any conditions associated with the designation and provide documentary evidence regarding the arrangements in place to ensure that the notified body will be monitored regularly and will continue to satisfy the requirements set out in Annex VII.

Neighbour `MDR:art:42:7`

> MDR Article 42 Designation and notification procedure, paragraph 7: When a Member State or the Commission raises objections in accordance with paragraph 6, the Commission shall bring the matter before the MDCG within 10 days of the expiry of the period referred to in paragraph 6. After consulting the parties involved, the MDCG shall give its opinion at the latest within 40 days of the matter having been brought before it. Where the MDCG is of the opinion that the notification can be accepted, the Commission shall publish in NANDO the notification within 14 days.

**Answer**

```json
{"id": "final-n047", "question": "How many days does a country or the Commission have to object in writing after a notified body is formally notified under the MDR??", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n048

**Draft question:** How long do authorities have to finalize a decision after the Board notifies it?

- model's answer: At least one month after the Board notifies its decision.
- intended type: `number_deadline_amount`
- act: GDPR; title: Dispute resolution by the Board
- draw: 48

**Sampled passage** `GDPR:art:65:6`

> GDPR Article 65 Dispute resolution by the Board, paragraph 6: The lead supervisory authority or, as the case may be, the supervisory authority with which the complaint has been lodged shall adopt its final decision on the basis of the decision referred to in paragraph 1 of this Article, without undue delay and at the latest by one month after the Board has notified its decision. The lead supervisory authority or, as the case may be, the supervisory authority with which the complaint has been lodged, shall inform the Board of the date when its final decision is notified respectively to the controller or the processor and to the data subject. The final decision of the supervisory authorities concerned shall be adopted under the terms of Article 60(7), (8) and (9). The final decision shall refer to the decision referred to in paragraph 1 of this Article and shall specify that the decision referred to in that paragraph will be published on the website of the Board in accordance with paragraph 5 of this Article. The final decision shall attach the decision referred to in paragraph 1 of this Article.

Neighbour `GDPR:art:65:5`

> GDPR Article 65 Dispute resolution by the Board, paragraph 5: The Chair of the Board shall notify, without undue delay, the decision referred to in paragraph 1 to the supervisory authorities concerned. It shall inform the Commission thereof. The decision shall be published on the website of the Board without delay after the supervisory authority has notified the final decision referred to in paragraph 6.

**Answer**

```json
{"id": "final-n048", "question": "How long do authorities have to finalize a decision after the Board notifies it?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n049

**Draft question:** How many days does a high-risk AI provider have to report a fatal incident once they suspect it caused the death?

- model's answer: Providers and deployers must report a fatal incident involving a high-risk AI system within ten days of becoming aware of it.
- intended type: `number_deadline_amount`
- act: AIA; title: Reporting of serious incidents
- draw: 49

**Sampled passage** `AIA:art:73:4`

> AIA Article 73 Reporting of serious incidents, paragraph 4: Notwithstanding paragraph 2, in the event of the death of a person, the report shall be provided immediately after the provider or the deployer has established, or as soon as it suspects, a causal relationship between the high-risk AI system and the serious incident, but not later than 10 days after the date on which the provider or, where applicable, the deployer becomes aware of the serious incident.

Neighbour `AIA:art:73:3`

> AIA Article 73 Reporting of serious incidents, paragraph 3: Notwithstanding paragraph 2 of this Article, in the event of a widespread infringement or a serious incident as defined in Article 3, point (49)(b), the report referred to in paragraph 1 of this Article shall be provided immediately, and not later than two days after the provider or, where applicable, the deployer becomes aware of that incident.

Neighbour `AIA:art:73:5`

> AIA Article 73 Reporting of serious incidents, paragraph 5: Where necessary to ensure timely reporting, the provider or, where applicable, the deployer, may submit an initial report that is incomplete, followed by a complete report.

**Answer**

```json
{"id": "final-n049", "question": "How many days does a high-risk AI provider have to report a fatal incident once they suspect it caused the death?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n051

**Draft question:** How long must an importer retain the notified body certificate and instructions for use for a high-risk AI system?

- model's answer: Ten years after the high-risk AI system is placed on the market or put into service.
- intended type: `number_deadline_amount`
- act: AIA; title: Obligations of importers
- draw: 51

**Sampled passage** `AIA:art:23:5`

> AIA Article 23 Obligations of importers, paragraph 5: Importers shall keep, for a period of 10 years after the high-risk AI system has been placed on the market or put into service, a copy of the certificate issued by the notified body, where applicable, of the instructions for use, and of the EU declaration of conformity referred to in Article 47.

Neighbour `AIA:art:23:4`

> AIA Article 23 Obligations of importers, paragraph 4: Importers shall ensure that, while a high-risk AI system is under their responsibility, storage or transport conditions, where applicable, do not jeopardise its compliance with the requirements set out in Section 2.

Neighbour `AIA:art:23:6`

> AIA Article 23 Obligations of importers, paragraph 6: Importers shall provide the relevant competent authorities, upon a reasoned request, with all the necessary information and documentation, including that referred to in paragraph 5, to demonstrate the conformity of a high-risk AI system with the requirements set out in Section 2 in a language which can be easily understood by them. For this purpose, they shall also ensure that the technical documentation can be made available to those authorities.

**Answer**

```json
{"id": "final-n051", "question": "How long must an importer retain the notified body certificate and instructions for use for a high-risk AI system?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n052

**Draft question:** Which specific microenterprises are permitted to meet AI quality management duties in a simplified way under the new EU AI rules?

- model's answer: The simplified compliance option is available to microenterprises that have no partner or linked enterprises as defined in Recommendation 2003/361/EC.
- intended type: `direct_fact`
- act: AIA; title: Derogations for specific operators
- draw: 52

**Sampled passage** `AIA:art:63:1`

> AIA Article 63 Derogations for specific operators, paragraph 1: Microenterprises within the meaning of Recommendation 2003/361/EC may comply with certain elements of the quality management system required by Article 17 of this Regulation in a simplified manner, provided that they do not have partner enterprises or linked enterprises within the meaning of that Recommendation. For that purpose, the Commission shall develop guidelines on the elements of the quality management system which may be complied with in a simplified manner considering the needs of microenterprises, without affecting the level of protection or the need for compliance with the requirements in respect of high-risk AI systems.

Neighbour `AIA:art:63:2`

> AIA Article 63 Derogations for specific operators, paragraph 2: Paragraph 1 of this Article shall not be interpreted as exempting those operators from fulfilling any other requirements or obligations laid down in this Regulation, including those established in Articles 9, 10, 11, 12, 13, 14, 15, 72 and 73.

**Answer**

```json
{"id": "final-n052", "question": "Which specific microenterprises are permitted to meet AI quality management duties in a simplified way under the new EU AI rules?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n053

**Draft question:** What specific protection requirement must be met before international mutual assistance in enforcing personal data rules can be given to other nations?

- model's answer: Providing international mutual assistance is only allowed when proper safeguards protect personal data and other fundamental rights and freedoms.
- intended type: `condition_or_exception`
- act: GDPR; title: International cooperation for the protection of personal data
- draw: 53

**Sampled passage** `GDPR:art:50`

> GDPR Article 50 International cooperation for the protection of personal data: In relation to third countries and international organisations, the Commission and supervisory authorities shall take appropriate steps to:
> (a) develop international cooperation mechanisms to facilitate the effective enforcement of legislation for the protection of personal data;
> (b) provide international mutual assistance in the enforcement of legislation for the protection of personal data, including through notification, complaint referral, investigative assistance and information exchange, subject to appropriate safeguards for the protection of personal data and other fundamental rights and freedoms;
> (c) engage relevant stakeholders in discussion and activities aimed at furthering international cooperation in the enforcement of legislation for the protection of personal data;
> (d) promote the exchange and documentation of personal data protection legislation and practice, including on jurisdictional conflicts with third countries.

**Answer**

```json
{"id": "final-n053", "question": "What specific protection requirement must be met before international mutual assistance in enforcing personal data rules can be given to other nations?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n054

**Draft question:** How must a high-risk AI provider formally secure the required support from third parties supplying tools or components?

- model's answer: By having a written agreement that specifies the necessary information, capabilities, technical access, and other assistance required for full compliance.
- intended type: `direct_fact`
- act: AIA; title: Responsibilities along the AI value chain
- draw: 54

**Sampled passage** `AIA:art:25:4`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 4: The provider of a high-risk AI system and the third party that supplies an AI system, tools, services, components, or processes that are used or integrated in a high-risk AI system shall, by written agreement, specify the necessary information, capabilities, technical access and other assistance based on the generally acknowledged state of the art, in order to enable the provider of the high-risk AI system to fully comply with the obligations set out in this Regulation. This paragraph shall not apply to third parties making accessible to the public tools, services, processes, or components, other than general-purpose AI models, under a free and open-source licence.
> The AI Office may develop and recommend voluntary model terms for contracts between providers of high-risk AI systems and third parties that supply tools, services, components or processes that are used for or integrated into high-risk AI systems. When developing those voluntary model terms, the AI Office shall take into account possible contractual requirements applicable in specific sectors or business cases. The voluntary model terms shall be published and be available free of charge in an easily usable electronic format.

Neighbour `AIA:art:25:3`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 3: In the case of high-risk AI systems that are safety components of products covered by the Union harmonisation legislation listed in Section A of Annex I, the product manufacturer shall be considered to be the provider of the high-risk AI system, and shall be subject to the obligations under Article 16 under either of the following circumstances:
> (a) the high-risk AI system is placed on the market together with the product under the name or trademark of the product manufacturer;
> (b) the high-risk AI system is put into service under the name or trademark of the product manufacturer after the product has been placed on the market.

Neighbour `AIA:art:25:5`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 5: Paragraphs 2 and 3 are without prejudice to the need to observe and protect intellectual property rights, confidential business information and trade secrets in accordance with Union and national law.

**Answer**

```json
{"id": "final-n054", "question": "How must a high-risk AI provider formally secure the required support from third parties supplying tools or components?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n055

**Draft question:** Does the clinical evaluation report have to be included in the technical documentation for all medical devices or only certain types?

- model's answer: For anything other than custom-made devices, the clinical evaluation report must be part of the device's technical documentation.
- intended type: `condition_or_exception`
- act: MDR; title: Clinical evaluation
- draw: 55

**Sampled passage** `MDR:art:61:12`

> MDR Article 61 Clinical evaluation, paragraph 12: The clinical evaluation, its results and the clinical evidence derived from it shall be documented in a clinical evaluation report as referred to in Section 4 of Annex XIV, which, except for custom-made devices, shall be part of the technical documentation referred to in Annex II relating to the device concerned.

Neighbour `MDR:art:61:11`

> MDR Article 61 Clinical evaluation, paragraph 11: The clinical evaluation and its documentation shall be updated throughout the life cycle of the device concerned with clinical data obtained from the implementation of the manufacturer's PMCF plan in accordance with Part B of Annex XIV and the post-market surveillance plan referred to in Article 84.
> For class III devices and implantable devices, the PMCF evaluation report and, if indicated, the summary of safety and clinical performance referred to in Article 32 shall be updated at least annually with such data.

Neighbour `MDR:art:61:13`

> MDR Article 61 Clinical evaluation, paragraph 13: Where necessary to ensure the uniform application of Annex XIV, the Commission may, having due regard to technical and scientific progress, adopt implementing acts to the extent necessary to resolve issues of divergent interpretation and of practical application. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "final-n055", "question": "Does the clinical evaluation report have to be included in the technical documentation for all medical devices or only certain types?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n056

**Draft question:** What can the Commission do if a provider of a high-risk general-purpose AI model offers commitments to address systemic risks during a structured dialogue?

- model's answer: If providers of general-purpose AI models with systemic risk offer commitments to mitigate such risks during a structured dialogue, the Commission can make those commitments legally binding and declare that no further action is needed.
- intended type: `who_must_do_what`
- act: AIA; title: Power to request measures
- draw: 56

**Sampled passage** `AIA:art:93:3`

> AIA Article 93 Power to request measures, paragraph 3: If, during the structured dialogue referred to in paragraph 2, the provider of the general-purpose AI model with systemic risk offers commitments to implement mitigation measures to address a systemic risk at Union level, the Commission may, by decision, make those commitments binding and declare that there are no further grounds for action.

Neighbour `AIA:art:93:2`

> AIA Article 93 Power to request measures, paragraph 2: Before a measure is requested, the AI Office may initiate a structured dialogue with the provider of the general-purpose AI model.

**Answer**

```json
{"id": "final-n056", "question": "What can the Commission do if a provider of a high-risk general-purpose AI model offers commitments to address systemic risks during a structured dialogue?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n057

**Draft question:** When a downstream provider files a complaint about a general-purpose AI model breach, what specific details must they include in their written request?

- model's answer: If submitting a complaint about a general-purpose AI model breach, a downstream provider must include the model provider's contact details, explain the facts and reasons for the allegation, and add any other relevant information they gathered.
- intended type: `who_must_do_what`
- act: AIA; title: Monitoring actions
- draw: 57

**Sampled passage** `AIA:art:89:2`

> AIA Article 89 Monitoring actions, paragraph 2: Downstream providers shall have the right to lodge a complaint alleging an infringement of this Regulation. A complaint shall be duly reasoned and indicate at least:
> (a) the point of contact of the provider of the general-purpose AI model concerned;
> (b) a description of the relevant facts, the provisions of this Regulation concerned, and the reason why the downstream provider considers that the provider of the general-purpose AI model concerned infringed this Regulation;
> (c) any other information that the downstream provider that sent the request considers relevant, including, where appropriate, information gathered on its own initiative.

Neighbour `AIA:art:89:1`

> AIA Article 89 Monitoring actions, paragraph 1: For the purpose of carrying out the tasks assigned to it under this Section, the AI Office may take the necessary actions to monitor the effective implementation and compliance with this Regulation by providers of general-purpose AI models, including their adherence to approved codes of practice.

**Answer**

```json
{"id": "final-n057", "question": "When a downstream provider files a complaint about a general-purpose AI model breach, what specific details must they include in their written request?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n058

**Draft question:** What kinds of technical and clinical criteria do expert panels advise manufacturers on regarding device conformity assessment?

- model's answer: Expert opinions cover clinical data, physico-chemical traits, and various tests like biocompatibility and toxicology.
- intended type: `condition_or_exception`
- act: MDR; title: Provision of scientific, technical and clinical opinions and advice
- draw: 58

**Sampled passage** `MDR:art:106:11`

> MDR Article 106 Provision of scientific, technical and clinical opinions and advice, paragraph 11: The Commission, shall facilitate the access of Member States and notified bodies and manufacturers to advice provided by expert panels and expert laboratories concerning, inter alia, the criteria for an appropriate data set for assessment of the conformity of a device, in particular with regard to the clinical data required for clinical evaluation, with regard to physico-chemical characterisation, and with regard to microbiological, biocompatibility, mechanical, electrical, electronic and non-clinical toxicological testing.

Neighbour `MDR:art:106:10`

> MDR Article 106 Provision of scientific, technical and clinical opinions and advice, paragraph 10: Expert panels and expert laboratories may have the following tasks, depending on the requisite needs:
> (a) to provide scientific, technical and clinical assistance to the Commission and the MDCG in relation to the implementation of this Regulation;
> (b) to contribute to the development and maintenance of appropriate guidance and CS for:
> — clinical investigations,
> — clinical evaluation and PMCF,
> — performance studies,
> — performance evaluation and post-market performance follow-up,
> — physico-chemical characterisation, and
> — microbiological, biocompatibility, mechanical, electrical, electronic or non-clinical toxicological testing
> for specific devices, or a category or group of devices, or for specific hazards related to a category or group of devices;
> (c) to develop and review clinical evaluation guidance and performance evaluation guidance for performance of conformity assessment in line with the state of the art with regard to clinical evaluation, performance evaluation, physico-chemical characterisation, and microbiological, biocompatibility, mechanical, electrical, electronic or non-clinical toxicological testing;
> (d) to contribute to the development of standards at international level, ensuring that such standards reflect the state of the art;
> (e) to provide opinions in response to consultations by manufacturers in accordance with Article 61(2), notified bodies and Member States in accordance with paragraphs 11 to 13 of this Article.
> (f) to contribute to identification of concerns and emerging issues on the safety and performance of medical devices;
> (g) to provide views in accordance with Article 48(4) of Regulation (EU) 2017/746 on the performance evaluation of certain in vitro diagnostic medical devices.

Neighbour `MDR:art:106:12`

> MDR Article 106 Provision of scientific, technical and clinical opinions and advice, paragraph 12: When adopting its scientific opinion in accordance with paragraph 9, the members of the expert panels shall use their best endeavours to reach consensus. If consensus cannot be reached, the expert panels shall decide by a majority of their members, and the scientific opinion shall mention the divergent positions and the grounds on which they are based.
> The Commission shall publish the scientific opinion and advice delivered in accordance with paragraphs 9 and 11 of this Article, ensuring consideration of aspects of confidentiality as set out in Article 109. The clinical evaluation guidance referred to in point (c) of paragraph 10 shall be published following consultation with the MDCG.

**Answer**

```json
{"id": "final-n058", "question": "What kinds of technical and clinical criteria do expert panels advise manufacturers on regarding device conformity assessment?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n059

**Draft question:** If the European Parliament or Council revokes a specific delegated power under the GDPR, does that revocation make previously issued delegated acts invalid?

- model's answer: Revolving a delegated power does not invalidate delegated acts that were already active before the revocation took effect.
- intended type: `condition_or_exception`
- act: GDPR; title: Exercise of the delegation
- draw: 59

**Sampled passage** `GDPR:art:92:3`

> GDPR Article 92 Exercise of the delegation, paragraph 3: The delegation of power referred to in Article 12(8) and Article 43(8) may be revoked at any time by the European Parliament or by the Council. A decision of revocation shall put an end to the delegation of power specified in that decision. It shall take effect the day following that of its publication in the Official Journal of the European Union or at a later date specified therein. It shall not affect the validity of any delegated acts already in force.

Neighbour `GDPR:art:92:2`

> GDPR Article 92 Exercise of the delegation, paragraph 2: The delegation of power referred to in Article 12(8) and Article 43(8) shall be conferred on the Commission for an indeterminate period of time from 24 May 2016.

Neighbour `GDPR:art:92:4`

> GDPR Article 92 Exercise of the delegation, paragraph 4: As soon as it adopts a delegated act, the Commission shall notify it simultaneously to the European Parliament and to the Council.

**Answer**

```json
{"id": "final-n059", "question": "If the European Parliament or Council revokes a specific delegated power under the GDPR, does that revocation make previously issued delegated acts invalid?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n060

**Draft question:** If a conformity assessment body changes its scope or gets asked for records, what must it tell the appointing authority about?

- model's answer: The inspection agency must report issued certificates, any changes or stops to those documents, shifts in their approved work area, and any queries from regulators.
- intended type: `condition_or_exception`
- act: AIA; title: Information obligations of notified bodies
- draw: 60

**Sampled passage** `AIA:art:45:1`

> AIA Article 45 Information obligations of notified bodies, paragraph 1: Notified bodies shall inform the notifying authority of the following:
> (a) any Union technical documentation assessment certificates, any supplements to those certificates, and any quality management system approvals issued in accordance with the requirements of Annex VII;
> (b) any refusal, restriction, suspension or withdrawal of a Union technical documentation assessment certificate or a quality management system approval issued in accordance with the requirements of Annex VII;
> (c) any circumstances affecting the scope of or conditions for notification;
> (d) any request for information which they have received from market surveillance authorities regarding conformity assessment activities;
> (e) on request, conformity assessment activities performed within the scope of their notification and any other activity performed, including cross-border activities and subcontracting.

Neighbour `AIA:art:45:2`

> AIA Article 45 Information obligations of notified bodies, paragraph 2: Each notified body shall inform the other notified bodies of:
> (a) quality management system approvals which it has refused, suspended or withdrawn, and, upon request, of quality system approvals which it has issued;
> (b) Union technical documentation assessment certificates or any supplements thereto which it has refused, withdrawn, suspended or otherwise restricted, and, upon request, of the certificates and/or supplements thereto which it has issued.

**Answer**

```json
{"id": "final-n060", "question": "If a conformity assessment body changes its scope or gets asked for records, what must it tell the appointing authority about?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
