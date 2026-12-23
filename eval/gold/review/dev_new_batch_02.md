# New questions: dev_new_batch_02 (12 drafts)

Written by `python eval/gold/new_questions.py draft`. Drafted by `qwen/qwen3.8-27b` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `dev_new_batch_02.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; an edit changes the wording only.
The gold may be other units than the sampled passage.

## dev-n030

**Draft question:** What is the EU Commission required to create to set up the detailed rules for handling decisions under this law?

- model's answer: The EU Commission must create detailed rules and procedural safeguards for its decision-making processes through implementing acts.
- intended type: `who_must_do_what`
- act: AIA; title: Fines for providers of general-purpose AI models
- draw: 30

**Sampled passage** `AIA:art:101:6`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 6: The Commission shall adopt implementing acts containing detailed arrangements and procedural safeguards for proceedings in view of the possible adoption of decisions pursuant to paragraph 1 of this Article. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 98(2).

Neighbour `AIA:art:101:5`

> AIA Article 101 Fines for providers of general-purpose AI models, paragraph 5: The Court of Justice of the European Union shall have unlimited jurisdiction to review decisions of the Commission fixing a fine under this Article. It may cancel, reduce or increase the fine imposed.

**Answer**

```json
{"id": "dev-n030", "question": "What is the EU Commission required to create to set up the detailed rules for handling decisions under this law?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n031

**Draft question:** How often must the EU Commission re-check if a third country still meets the needed data protection standards?

- model's answer: Adequacy decisions must be reviewed at least every four years.
- intended type: `number_deadline_amount`
- act: GDPR; title: Transfers on the basis of an adequacy decision
- draw: 31

**Sampled passage** `GDPR:art:45:3`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 3: The Commission, after assessing the adequacy of the level of protection, may decide, by means of implementing act, that a third country, a territory or one or more specified sectors within a third country, or an international organisation ensures an adequate level of protection within the meaning of paragraph 2 of this Article. The implementing act shall provide for a mechanism for a periodic review, at least every four years, which shall take into account all relevant developments in the third country or international organisation. The implementing act shall specify its territorial and sectoral application and, where applicable, identify the supervisory authority or authorities referred to in point (b) of paragraph 2 of this Article. The implementing act shall be adopted in accordance with the examination procedure referred to in Article 93(2).

Neighbour `GDPR:art:45:2`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 2: When assessing the adequacy of the level of protection, the Commission shall, in particular, take account of the following elements:
> (a) the rule of law, respect for human rights and fundamental freedoms, relevant legislation, both general and sectoral, including concerning public security, defence, national security and criminal law and the access of public authorities to personal data, as well as the implementation of such legislation, data protection rules, professional rules and security measures, including rules for the onward transfer of personal data to another third country or international organisation which are complied with in that country or international organisation, case-law, as well as effective and enforceable data subject rights and effective administrative and judicial redress for the data subjects whose personal data are being transferred;
> (b) the existence and effective functioning of one or more independent supervisory authorities in the third country or to which an international organisation is subject, with responsibility for ensuring and enforcing compliance with the data protection rules, including adequate enforcement powers, for assisting and advising the data subjects in exercising their rights and for cooperation with the supervisory authorities of the Member States; and
> (c) the international commitments the third country or international organisation concerned has entered into, or other obligations arising from legally binding conventions or instruments as well as from its participation in multilateral or regional systems, in particular in relation to the protection of personal data.

Neighbour `GDPR:art:45:4`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 4: The Commission shall, on an ongoing basis, monitor developments in third countries and international organisations that could affect the functioning of decisions adopted pursuant to paragraph 3 of this Article and decisions adopted on the basis of Article 25(6) of Directive 95/46/EC.

**Answer**

```json
{"id": "dev-n031", "question": "How often must the EU Commission re-check if a third country still meets the needed data protection standards?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n032

**Draft question:** If regulators find a device poses a serious risk, who must they order to take action like withdrawing it from the market?

- model's answer: Competent authorities must order manufacturers, authorised representatives and other operators to take corrective action, restrict, withdraw or recall the device.
- intended type: `who_must_do_what`
- act: MDR; title: Procedure for dealing with devices presenting an unacceptable risk to health and safety
- draw: 32

**Sampled passage** `MDR:art:95:1`

> MDR Article 95 Procedure for dealing with devices presenting an unacceptable risk to health and safety, paragraph 1: Where, having performed an evaluation pursuant to Article 94, the competent authorities find that the device presents an unacceptable risk to the health or safety of patients, users or other persons, or to other aspects of the protection of public health, they shall without delay require the manufacturer of the devices concerned, its authorised representative and all other relevant economic operators to take all appropriate and duly justified corrective action to bring the device into compliance with the requirements of this Regulation relating to the risk presented by the device and, in a manner that is proportionate to the nature of the risk, to restrict the making available of the device on the market, to subject the making available of the device to specific requirements, to withdraw the device from the market, or to recall it, within a reasonable period that is clearly defined and communicated to the relevant economic operator.

Neighbour `MDR:art:95:2`

> MDR Article 95 Procedure for dealing with devices presenting an unacceptable risk to health and safety, paragraph 2: The competent authorities shall, without delay, notify the Commission, the other Member States and, where a certificate has been issued in accordance with Article 56 for the device concerned, the notified body that issued that certificate, of the results of the evaluation and of the actions which they have required the economic operators to take, by means of the electronic system referred to in Article 100.

**Answer**

```json
{"id": "dev-n032", "question": "If regulators find a device poses a serious risk, who must they order to take action like withdrawing it from the market?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n033

**Draft question:** What specific certification document does the notified body provide when a manufacturer's quality system meets the MDR requirements?

- model's answer: A specific EU quality management system certificate.
- intended type: `direct_fact`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION
- draw: 33

**Sampled passage** `MDR:anx:IX:s3:p1`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 2.3. Audit: The notified body shall audit the quality management system to determine whether it meets the requirements referred to in Section 2.2. Where the manufacturer uses a harmonised standard or CS related to a quality management system, the notified body shall assess conformity with those standards or CS. The notified body shall assume that a quality management system which satisfies the relevant harmonised standards or CS conforms to the requirements covered by those standards or CS, unless it duly substantiates not doing so.
> The audit team of the notified body shall include at least one member with past experience of assessments of the technology concerned in accordance with Sections 4.3. to 4.5. of Annex VII. In circumstances where such experience is not immediately obvious or applicable, the notified body shall provide a documented rationale for the composition of that team. The assessment procedure shall include an audit on the manufacturer's premises and, if appropriate, on the premises of the manufacturer's suppliers and/or subcontractors to verify the manufacturing and other relevant processes.
> Moreover, in the case of class IIa and class IIb devices, the quality management system assessment shall be accompanied by the assessment of technical documentation for devices selected on a representative basis in accordance with Sections 4.4 to 4.8. In choosing representative samples, the notified body shall take into account the published guidance developed by the MDCG pursuant to Article 105 and in particular the novelty of the technology, similarities in design, technology, manufacturing and sterilisation methods, the intended purpose and the results of any previous relevant assessments such as with regard to physical, chemical, biological or clinical properties, that have been carried out in accordance with this Regulation. The notified body in question shall document its rationale for the samples taken.
> If the quality management system conforms to the relevant provisions of this Regulation, the notified body shall issue an EU quality management system certificate. The notified body shall notify the manufacturer of its decision to issue the certificate. The decision shall contain the conclusions of the audit and a reasoned report.

Neighbour `MDR:anx:IX:s2:p3`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 2. Quality management system assessment: (d) the verification and quality assurance techniques at the manufacturing stage and in particular the processes and procedures which are to be used, particularly as regards sterilisation and the relevant documents; and
> (e) the appropriate tests and trials which are to be carried out before, during and after manufacture, the frequency with which they are to take place, and the test equipment to be used; it shall be possible to trace back adequately the calibration of that test equipment.
> In addition, the manufacturer shall grant the notified body access to the technical documentation referred to in Annexes II and III.

Neighbour `MDR:anx:IX:s3:p2`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 2.3. Audit: 2.4. The manufacturer in question shall inform the notified body which approved the quality management system of any plan for substantial changes to the quality management system, or the device-range covered. The notified body shall assess the changes proposed, determine the need for additional audits and verify whether after those changes the quality management system still meets the requirements referred to in Section 2.2. It shall notify the manufacturer of its decision which shall contain the conclusions of the assessment, and where applicable, conclusions of additional audits. The approval of any substantial change to the quality management system or the device-range covered shall take the form of a supplement to the EU quality management system certificate.

**Answer**

```json
{"id": "dev-n033", "question": "What specific certification document does the notified body provide when a manufacturer's quality system meets the MDR requirements?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n034

**Draft question:** Who can view the final report from an AI sandbox, and under what specific conditions can it be shared publicly?

- model's answer: If all parties agree, the exit report can be shared via the single information platform.
- intended type: `direct_fact`
- act: AIA; title: AI regulatory sandboxes
- draw: 34

**Sampled passage** `AIA:art:57:8`

> AIA Article 57 AI regulatory sandboxes, paragraph 8: Subject to the confidentiality provisions in Article 78, and with the agreement of the provider or prospective provider, the Commission and the Board shall be authorised to access the exit reports and shall take them into account, as appropriate, when exercising their tasks under this Regulation. If both the provider or prospective provider and the national competent authority explicitly agree, the exit report may be made publicly available through the single information platform referred to in this Article.

Neighbour `AIA:art:57:7`

> AIA Article 57 AI regulatory sandboxes, paragraph 7: Competent authorities shall provide providers and prospective providers participating in the AI regulatory sandbox with guidance on regulatory expectations and how to fulfil the requirements and obligations set out in this Regulation.
> Upon request of the provider or prospective provider of the AI system, the competent authority shall provide a written proof of the activities successfully carried out in the sandbox. The competent authority shall also provide an exit report detailing the activities carried out in the sandbox and the related results and learning outcomes. Providers may use such documentation to demonstrate their compliance with this Regulation through the conformity assessment process or relevant market surveillance activities. In this regard, the exit reports and the written proof provided by the national competent authority shall be taken positively into account by market surveillance authorities and notified bodies, with a view to accelerating conformity assessment procedures to a reasonable extent.

Neighbour `AIA:art:57:9`

> AIA Article 57 AI regulatory sandboxes, paragraph 9: The establishment of AI regulatory sandboxes shall aim to contribute to the following objectives:
> (a) improving legal certainty to achieve regulatory compliance with this Regulation or, where relevant, other applicable Union and national law;
> (b) supporting the sharing of best practices through cooperation with the authorities involved in the AI regulatory sandbox;
> (c) fostering innovation and competitiveness and facilitating the development of an AI ecosystem;
> (d) contributing to evidence-based regulatory learning;
> (e) facilitating and accelerating access to the Union market for AI systems, in particular when provided by SMEs, including start-ups.

**Answer**

```json
{"id": "dev-n034", "question": "Who can view the final report from an AI sandbox, and under what specific conditions can it be shared publicly?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n035

**Draft question:** What does the risk management system for high-risk AI systems refer to, according to the EU AI Act?

- model's answer: A defined, ongoing, and iterative procedure that covers the entire lifespan of high-risk AI systems, involving regular checks and updates to manage risks.
- intended type: `direct_fact`
- act: AIA; title: Risk management system
- draw: 35

**Sampled passage** `AIA:art:9:2`

> AIA Article 9 Risk management system, paragraph 2: The risk management system shall be understood as a continuous iterative process planned and run throughout the entire lifecycle of a high-risk AI system, requiring regular systematic review and updating. It shall comprise the following steps:
> (a) the identification and analysis of the known and the reasonably foreseeable risks that the high-risk AI system can pose to health, safety or fundamental rights when the high-risk AI system is used in accordance with its intended purpose;
> (b) the estimation and evaluation of the risks that may emerge when the high-risk AI system is used in accordance with its intended purpose, and under conditions of reasonably foreseeable misuse;
> (c) the evaluation of other risks possibly arising, based on the analysis of data gathered from the post-market monitoring system referred to in Article 72;
> (d) the adoption of appropriate and targeted risk management measures designed to address the risks identified pursuant to point (a).

Neighbour `AIA:art:9:1`

> AIA Article 9 Risk management system, paragraph 1: A risk management system shall be established, implemented, documented and maintained in relation to high-risk AI systems.

Neighbour `AIA:art:9:3`

> AIA Article 9 Risk management system, paragraph 3: The risks referred to in this Article shall concern only those which may be reasonably mitigated or eliminated through the development or design of the high-risk AI system, or the provision of adequate technical information.

**Answer**

```json
{"id": "dev-n035", "question": "What does the risk management system for high-risk AI systems refer to, according to the EU AI Act?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n036

**Draft question:** How often must national authorities send yearly reports about an AI regulatory sandbox once it has been up and running for a year?

- model's answer: They need to submit one annual report every year until the sandbox ends.
- intended type: `number_deadline_amount`
- act: AIA; title: AI regulatory sandboxes
- draw: 36

**Sampled passage** `AIA:art:57:16`

> AIA Article 57 AI regulatory sandboxes, paragraph 16: National competent authorities shall submit annual reports to the AI Office and to the Board, from one year after the establishment of the AI regulatory sandbox and every year thereafter until its termination, and a final report. Those reports shall provide information on the progress and results of the implementation of those sandboxes, including best practices, incidents, lessons learnt and recommendations on their setup and, where relevant, on the application and possible revision of this Regulation, including its delegated and implementing acts, and on the application of other Union law supervised by the competent authorities within the sandbox. The national competent authorities shall make those annual reports or abstracts thereof available to the public, online. The Commission shall, where appropriate, take the annual reports into account when exercising its tasks under this Regulation.

Neighbour `AIA:art:57:15`

> AIA Article 57 AI regulatory sandboxes, paragraph 15: National competent authorities shall inform the AI Office and the Board of the establishment of a sandbox, and may ask them for support and guidance. The AI Office shall make publicly available a list of planned and existing sandboxes and keep it up to date in order to encourage more interaction in the AI regulatory sandboxes and cross-border cooperation.

Neighbour `AIA:art:57:17`

> AIA Article 57 AI regulatory sandboxes, paragraph 17: The Commission shall develop a single and dedicated interface containing all relevant information related to AI regulatory sandboxes to allow stakeholders to interact with AI regulatory sandboxes and to raise enquiries with competent authorities, and to seek non-binding guidance on the conformity of innovative products, services, business models embedding AI technologies, in accordance with Article 62(1), point (c). The Commission shall proactively coordinate with national competent authorities, where relevant.

**Answer**

```json
{"id": "dev-n036", "question": "How often must national authorities send yearly reports about an AI regulatory sandbox once it has been up and running for a year?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n037

**Draft question:** When handling risk management measures for AI, what extra factor must providers consider to balance requirements effectively?

- model's answer: Measures must consider the effects and interactions of applying the requirements together to better reduce risks and balance their implementation.
- intended type: `direct_fact`
- act: AIA; title: Risk management system
- draw: 37

**Sampled passage** `AIA:art:9:4`

> AIA Article 9 Risk management system, paragraph 4: The risk management measures referred to in paragraph 2, point (d), shall give due consideration to the effects and possible interaction resulting from the combined application of the requirements set out in this Section, with a view to minimising risks more effectively while achieving an appropriate balance in implementing the measures to fulfil those requirements.

Neighbour `AIA:art:9:3`

> AIA Article 9 Risk management system, paragraph 3: The risks referred to in this Article shall concern only those which may be reasonably mitigated or eliminated through the development or design of the high-risk AI system, or the provision of adequate technical information.

Neighbour `AIA:art:9:5`

> AIA Article 9 Risk management system, paragraph 5: The risk management measures referred to in paragraph 2, point (d), shall be such that the relevant residual risk associated with each hazard, as well as the overall residual risk of the high-risk AI systems is judged to be acceptable.
> In identifying the most appropriate risk management measures, the following shall be ensured:
> (a) elimination or reduction of risks identified and evaluated pursuant to paragraph 2 in as far as technically feasible through adequate design and development of the high-risk AI system;
> (b) where appropriate, implementation of adequate mitigation and control measures addressing risks that cannot be eliminated;
> (c) provision of information required pursuant to Article 13 and, where appropriate, training to deployers.
> With a view to eliminating or reducing risks related to the use of the high-risk AI system, due consideration shall be given to the technical knowledge, experience, education, the training to be expected by the deployer, and the presumable context in which the system is intended to be used.

**Answer**

```json
{"id": "dev-n037", "question": "When handling risk management measures for AI, what extra factor must providers consider to balance requirements effectively?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n038

**Draft question:** How many days does a medicines regulator have to send its scientific view on a drug-like ingredient in a medical device after getting all the paperwork?

- model's answer: Within 210 days of receiving all required documentation.
- intended type: `number_deadline_amount`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION
- draw: 38

**Sampled passage** `MDR:anx:IX:s7:p1`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 5.2. Procedure in the case of devices incorporating a medicinal substance: (a) Where a device incorporates, as an integral part, a substance which, if used separately, may be considered to be a medicinal product within the meaning of point 2 of Article 1 of Directive 2001/83/EC, including a medicinal product derived from human blood or human plasma and that has an action ancillary to that of the device, the quality, safety and usefulness of the substance shall be verified by analogy with the methods specified in Annex I to Directive 2001/83/EC.
> (b) Before issuing an EU technical documentation assessment certificate, the notified body shall, having verified the usefulness of the substance as part of the device and taking account of the intended purpose of the device, seek a scientific opinion from one of the competent authorities designated by the Member States in accordance with Directive 2001/83/EC or from the EMA, either of which to be referred to in this Section as ‘the medicinal products authority consulted’ depending on which has been consulted under this point, on the quality and safety of the substance including the benefit or risk of the incorporation of the substance into the device. Where the device incorporates a human blood or plasma derivative or a substance that, if used separately, may be considered to be a medicinal product falling exclusively within the scope of the Annex to Regulation (EC) No 726/2004, the notified body shall seek the opinion of the EMA.
> (c) When issuing its opinion, the medicinal products authority consulted shall take into account the manufacturing process and the data relating to the usefulness of incorporation of the substance into the device as determined by the notified body.
> (d) The medicinal products authority consulted shall provide its opinion to the notified body within 210 days of receipt of all the necessary documentation.
> (e) The scientific opinion of the medicinal products authority consulted, and any possible update of that opinion, shall be included in the documentation of the notified body concerning the device. The notified body shall give due consideration to the views expressed in the scientific opinion when making its decision. The notified body shall not deliver the certificate if the scientific opinion is unfavourable and shall convey its final decision to the medicinal products authority consulted.

Neighbour `MDR:anx:IX:s6:p3`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 5. Specific additional procedures 5.1. Assessment procedure for certain class III and class IIb devices: (g) The notified body shall give due consideration to the views expressed in the scientific opinion of the expert panel. Where the expert panel finds that the level of clinical evidence is not sufficient or otherwise gives rise to serious concerns about the benefit-risk determination, the consistency of that evidence with the intended purpose, including the medical indication(s), and with the PMCF plan, the notified body shall, if necessary, advise the manufacturer to restrict the intended purpose of the device to certain groups of patients or certain medical indications and/or to impose a limit on the duration of validity of the certificate, to undertake specific PMCF studies, to adapt the instructions for use or the summary of safety and performance, or to impose other restrictions in its conformity assessment report, as appropriate. The notified body shall provide a full justification where it has not followed the advice of the expert panel in its conformity assessment report and the Commission shall without prejudice to Article 109 make both the scientific opinion of the expert panel and the written justification provided by the notified body publicly available via Eudamed.
> (h) The Commission, after consultation with the Member States and relevant scientific experts shall provide guidance for expert panels for consistent interpretation of the criteria in point (c) before 26 May 2020.

Neighbour `MDR:anx:IX:s7:p2`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 5.2. Procedure in the case of devices incorporating a medicinal substance: (f) Before any change is made with respect to an ancillary substance incorporated in a device, in particular related to its manufacturing process, the manufacturer shall inform the notified body of the changes. That notified body shall seek the opinion of the medicinal products authority consulted, in order to confirm that the quality and safety of the ancillary substance remain unchanged. The medicinal products authority consulted shall take into account the data relating to the usefulness of incorporation of the substance into the device as determined by the notified body, in order to ensure that the changes have no negative impact on the risk or benefit previously established concerning the incorporation of the substance into the device. The medicinal products authority consulted shall provide its opinion within 60 days after receipt of all the necessary documentation regarding the changes. The notified body shall not deliver the supplement to the EU technical documentation assessment certificate if the scientific opinion provided by the medicinal products authority consulted is unfavourable. The notified body shall convey its final decision to the medicinal products authority consulted.
> (g) Where the medicinal products authority consulted obtains information on the ancillary substance, which could have an impact on the risk or benefit previously established concerning the incorporation of the substance into the device, it shall advise the notified body as to whether this information has an impact on the risk or benefit previously established concerning the incorporation of the substance into the device. The notified body shall take that advice into account in reconsidering its assessment of the conformity assessment procedure.

**Answer**

```json
{"id": "dev-n038", "question": "How many days does a medicines regulator have to send its scientific view on a drug-like ingredient in a medical device after getting all the paperwork?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n039

**Draft question:** What specific AI Act requirements apply when adopting vehicle safety rules for AI systems?

- model's answer: Implementing acts for AI safety components in vehicles must consider requirements from Chapter III, Section 2 of the AI Act.
- intended type: `direct_fact`
- act: AIA; title: Amendment to Regulation (EU) 2019/2144
- draw: 39

**Sampled passage** `AIA:art:109`

> AIA Article 109 Amendment to Regulation (EU) 2019/2144: In Article 11 of Regulation (EU) 2019/2144, the following paragraph is added:
> ‘3. When adopting the implementing acts pursuant to paragraph 2, concerning artificial intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.

**Answer**

```json
{"id": "dev-n039", "question": "What specific AI Act requirements apply when adopting vehicle safety rules for AI systems?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n040

**Draft question:** How long is the initial term for an official representing a country in the medical device coordination group?

- model's answer: Members appointed to the Medical Device Coordination Group serve for a three-year period that can be renewed.
- intended type: `number_deadline_amount`
- act: MDR; title: Medical Device Coordination Group
- draw: 40

**Sampled passage** `MDR:art:103:2`

> MDR Article 103 Medical Device Coordination Group, paragraph 2: Each Member State shall appoint to the MDCG, for a three-year term which may be renewed, one member and one alternate each with expertise in the field of medical devices, and one member and one alternate with expertise in the field of in vitro diagnostic medical devices. A Member State may choose to appoint only one member and one alternate, each with expertise in both fields.
> The members of the MDCG shall be chosen for their competence and experience in the field of medical devices and in vitro diagnostic medical devices. They shall represent the competent authorities of the Member States. The names and affiliation of members shall be made public by the Commission.
> The alternates shall represent and vote for the members in their absence.

Neighbour `MDR:art:103:1`

> MDR Article 103 Medical Device Coordination Group, paragraph 1: A Medical Device Coordination Group (‘MDCG’) is hereby established.

Neighbour `MDR:art:103:3`

> MDR Article 103 Medical Device Coordination Group, paragraph 3: The MDCG shall meet at regular intervals and, where the situation requires, upon request by the Commission or a Member State. The meetings shall be attended either by the members appointed for their role and expertise in the field of medical devices, or by the members appointed for their expertise in the field of in vitro diagnostic medical devices, or by the members appointed for their expertise in both fields, or their alternates, as appropriate.

**Answer**

```json
{"id": "dev-n040", "question": "How long is the initial term for an official representing a country in the medical device coordination group?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## dev-n041

**Draft question:** Can the European Data Protection Board accept directions from external parties while doing its work?

- model's answer: When exercising its powers or performing its tasks, the Board cannot seek or take instructions from any person or entity.
- intended type: `direct_fact`
- act: GDPR; title: Independence
- draw: 41

**Sampled passage** `GDPR:art:69:2`

> GDPR Article 69 Independence, paragraph 2: Without prejudice to requests by the Commission referred to in point (b) of Article 70(1) and in Article 70(2), the Board shall, in the performance of its tasks or the exercise of its powers, neither seek nor take instructions from anybody.

Neighbour `GDPR:art:69:1`

> GDPR Article 69 Independence, paragraph 1: The Board shall act independently when performing its tasks or exercising its powers pursuant to Articles 70 and 71.

**Answer**

```json
{"id": "dev-n041", "question": "Can the European Data Protection Board accept directions from external parties while doing its work?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
