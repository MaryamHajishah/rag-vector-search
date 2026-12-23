# New questions: final_new_batch_01 (25 drafts)

Written by `python eval/gold/new_questions.py draft`. Drafted by `qwen/qwen3.8-27b` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `final_new_batch_01.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; an edit changes the wording only.
The gold may be other units than the sampled passage.

## final-n001

**Draft question:** What were the two EU regulations adopted in July 2021 to change rules for the Visa Information System and other systems?

- model's answer: The texts are Regulation (EU) 2021/1133 and Regulation (EU) 2021/1134, both adopted on 7 July 2021 to modify various EU information systems.
- intended type: `direct_fact`
- act: AIA; title: Union legislative acts on large-scale IT systems in the area of Freedom, Security and Justice
- draw: 1

**Sampled passage** `AIA:anx:X:s2`

> AIA Annex X Union legislative acts on large-scale IT systems in the area of Freedom, Security and Justice, 2. Visa Information System: (a) Regulation (EU) 2021/1133 of the European Parliament and of the Council of 7 July 2021 amending Regulations (EU) No 603/2013, (EU) 2016/794, (EU) 2018/1862, (EU) 2019/816 and (EU) 2019/818 as regards the establishment of the conditions for accessing other EU information systems for the purposes of the Visa Information System (OJ L 248, 13.7.2021, p. 1).
> (b) Regulation (EU) 2021/1134 of the European Parliament and of the Council of 7 July 2021 amending Regulations (EC) No 767/2008, (EC) No 810/2009, (EU) 2016/399, (EU) 2017/2226, (EU) 2018/1240, (EU) 2018/1860, (EU) 2018/1861, (EU) 2019/817 and (EU) 2019/1896 of the European Parliament and of the Council and repealing Council Decisions 2004/512/EC and 2008/633/JHA, for the purpose of reforming the Visa Information System (OJ L 248, 13.7.2021, p. 11).

Neighbour `AIA:anx:X:s1`

> AIA Annex X Union legislative acts on large-scale IT systems in the area of Freedom, Security and Justice, 1. Schengen Information System: (a) Regulation (EU) 2018/1860 of the European Parliament and of the Council of 28 November 2018 on the use of the Schengen Information System for the return of illegally staying third-country nationals (OJ L 312, 7.12.2018, p. 1).
> (b) Regulation (EU) 2018/1861 of the European Parliament and of the Council of 28 November 2018 on the establishment, operation and use of the Schengen Information System (SIS) in the field of border checks, and amending the Convention implementing the Schengen Agreement, and amending and repealing Regulation (EC) No 1987/2006 (OJ L 312, 7.12.2018, p. 14).
> (c) Regulation (EU) 2018/1862 of the European Parliament and of the Council of 28 November 2018 on the establishment, operation and use of the Schengen Information System (SIS) in the field of police cooperation and judicial cooperation in criminal matters, amending and repealing Council Decision 2007/533/JHA, and repealing Regulation (EC) No 1986/2006 of the European Parliament and of the Council and Commission Decision 2010/261/EU (OJ L 312, 7.12.2018, p. 56).

Neighbour `AIA:anx:X:s3`

> AIA Annex X Union legislative acts on large-scale IT systems in the area of Freedom, Security and Justice, 3. Eurodac: Regulation (EU) 2024/1358 of the European Parliament and of the Council of 14 May 2024 on the establishment of ‘Eurodac’ for the comparison of biometric data in order to effectively apply Regulations (EU) 2024/1315 and (EU) 2024/1350 of the European Parliament and of the Council and Council Directive 2001/55/EC and to identify illegally staying third-country nationals and stateless persons and on requests for the comparison with Eurodac data by Member States’ law enforcement authorities and Europol for law enforcement purposes, amending Regulations (EU) 2018/1240 and (EU) 2019/818 of the European Parliament and of the Council and repealing Regulation (EU) No 603/2013 of the European Parliament and of the Council (OJ L, 2024/1358, 22.5.2024, ELI: http://data.europa.eu/eli/reg/2024/1358/oj).

**Answer**

```json
{"id": "final-n001", "question": "What were the two EU regulations adopted in July 2021 to change rules for the Visa Information System and other systems?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n002

**Draft question:** For how long must a class IIa medical device maker retain its conformity paperwork after the final unit is sold?

- model's answer: Manufacturers must keep the EU declaration of conformity, technical documentation, and the certificate available to authorities for at least ten years after the final device is sold.
- intended type: `number_deadline_amount`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION
- draw: 2

**Sampled passage** `MDR:anx:XI:s10`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 18. Application to class IIa devices: 18.1. By way of derogation from Section 11, by virtue of the EU declaration of conformity the manufacturer shall be deemed to ensure and to declare that the class IIa devices in question are manufactured in conformity with the technical documentation referred to in Annexes II and III and meet the requirements of this Regulation which apply to them.
> 18.2. The verification conducted by the notified body in accordance with Section 14 is intended to confirm the conformity of the class IIa devices in question with the technical documentation referred to in Annexes II and III and with the requirements of this Regulation which apply to them.
> 18.3. If the verification referred to in Section 18.2 confirms that the class IIa devices in question conform to the technical documentation referred to in Annexes II and III and meet the requirements of this Regulation which apply to them, the notified body shall issue a certificate pursuant to this Part of this Annex.
> 18.4. By way of derogation from Section 17, the manufacturer or its authorised representative shall, for a period ending no sooner than 10 years after the last device has been placed on the market, keep at the disposal of the competent authorities:
> — the EU declaration of conformity,
> — the technical documentation referred to in Annexes II and III, and
> — the certificate referred to in Section 18.3.
> Section 8 of Annex IX shall apply.

Neighbour `MDR:anx:XI:s9`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 17. Administrative provisions: The manufacturer or its authorised representative shall, for a period ending no sooner than 10 years, and in the case of implantable devices no sooner than 15 years, after the last device has been placed on the market, keep at the disposal of the competent authorities:
> — the EU declaration of conformity,
> — the documentation referred to in Section 12,
> — the certificate referred to in Section 15.2, and
> — the EU type-examination certificate referred to in Annex X.
> Section 8 of Annex IX shall apply.

**Answer**

```json
{"id": "final-n002", "question": "For how long must a class IIa medical device maker retain its conformity paperwork after the final unit is sold?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n003

**Draft question:** What specific AI Act rules apply when drafting aviation rules for AI systems that are safety components?

- model's answer: Regulations concerning AI safety components in aviation must align with Chapter III, Section 2 of the AI Act.
- intended type: `direct_fact`
- act: AIA; title: Amendments to Regulation (EU) 2018/1139
- draw: 3

**Sampled passage** `AIA:art:108`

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

**Answer**

```json
{"id": "final-n003", "question": "What specific AI Act rules apply when drafting aviation rules for AI systems that are safety components?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n005

**Draft question:** When an AI system is being supervised in an AI regulatory sandbox, what specific compliance check do market surveillance authorities perform during real-world testing?

- model's answer: When performing real-world testing for AI systems supervised inside an AI regulatory sandbox, market surveillance authorities must check that Article 60 is followed as part of their oversight duties.
- intended type: `direct_fact`
- act: AIA; title: Supervision of testing in real world conditions by market surveillance authorities
- draw: 5

**Sampled passage** `AIA:art:76:2`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 2: Where testing in real world conditions is conducted for AI systems that are supervised within an AI regulatory sandbox under Article 58, the market surveillance authorities shall verify the compliance with Article 60 as part of their supervisory role for the AI regulatory sandbox. Those authorities may, as appropriate, allow the testing in real world conditions to be conducted by the provider or prospective provider, in derogation from the conditions set out in Article 60(4), points (f) and (g).

Neighbour `AIA:art:76:1`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 1: Market surveillance authorities shall have competences and powers to ensure that testing in real world conditions is in accordance with this Regulation.

Neighbour `AIA:art:76:3`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 3: Where a market surveillance authority has been informed by the prospective provider, the provider or any third party of a serious incident or has other grounds for considering that the conditions set out in Articles 60 and 61 are not met, it may take either of the following decisions on its territory, as appropriate:
> (a) to suspend or terminate the testing in real world conditions;
> (b) to require the provider or prospective provider and the deployer or prospective deployer to modify any aspect of the testing in real world conditions.

**Answer**

```json
{"id": "final-n005", "question": "When an AI system is being supervised in an AI regulatory sandbox, what specific compliance check do market surveillance authorities perform during real-world testing?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n006

**Draft question:** What specific details about medicinal parts must be included in the safety summary for a medical device containing them?

- model's answer: A written summary of safety and clinical performance must describe the specific medicinal substance, tissue, or cell used in the device, explain how safety requirements are met, and provide proof that including these components offers a real clinical benefit or improves safety.
- intended type: `who_must_do_what`
- act: MDR; title: CLINICAL INVESTIGATIONS
- draw: 6

**Sampled passage** `MDR:anx:XV:s5:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, 2. Investigator's Brochure: 2.6. In the case of devices that incorporate a medicinal substance, including a human blood or plasma derivative or devices manufactured utilising non-viable tissues or cells of human or animal origin, or their derivatives, detailed information on the medicinal substance or on the tissues, cells or their derivatives, and on the compliance with the relevant general safety and performance requirements and the specific risk management in relation to the substance or tissues, cells or their derivatives, as well as evidence for the added value of incorporation of such constituents in relation to the clinical benefit and/or safety of the device.
> 2.7. A list detailing the fulfilment of the relevant general safety and performance requirements set out in Annex I, including the standards and CS applied, in full or in part, as well as a description of the solutions for fulfilling the relevant general safety and performance requirements, in so far as those standards and CS have not or have only been partly fulfilled or are lacking.
> 2.8. A detailed description of the clinical procedures and diagnostic tests used in the course of the clinical investigation and in particular information on any deviation from normal clinical practice.

Neighbour `MDR:anx:XV:s5:p1`

> MDR Annex XV CLINICAL INVESTIGATIONS, 2. Investigator's Brochure: The investigator's brochure (IB) shall contain the clinical and non-clinical information on the investigational device that is relevant for the investigation and available at the time of application. Any updates to the IB or other relevant information that is newly available shall be brought to the attention of the investigators in a timely manner. The IB shall be clearly identified and contain in particular the following information:
> 2.1. Identification and description of the device, including information on the intended purpose, the risk classification and applicable classification rule pursuant to Annex VIII, design and manufacturing of the device and reference to previous and similar generations of the device.
> 2.2. Manufacturer's instructions for installation, maintenance, maintaining hygiene standards and for use, including storage and handling requirements, as well as, to the extent that such information is available, information to be placed on the label, and instructions for use to be provided with the device when placed on the market. In addition, information relating to any relevant training required.
> 2.3. Pre-clinical evaluation based on relevant pre-clinical testing and experimental data, in particular regarding in-design calculations, in vitro tests, ex vivo tests, animal tests, mechanical or electrical tests, reliability tests, sterilisation validation, software verification and validation, performance tests, evaluation of biocompatibility and biological safety, as applicable.
> 2.4. Existing clinical data, in particular:
> — from relevant scientific literature available relating to the safety, performance, clinical benefits to patients, design characteristics and intended purpose of the device and/or of equivalent or similar devices;
> — other relevant clinical data available relating to the safety, performance, clinical benefits to patients, design characteristics and intended purpose of equivalent or similar devices of the same manufacturer, including length of time on the market and a review of performance, clinical benefit and safety-related issues and any corrective actions taken.
> 2.5. Summary of the benefit-risk analysis and the risk management, including information regarding known or foreseeable risks, any undesirable effects, contraindications and warnings.

Neighbour `MDR:anx:XV:s6`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3. Clinical Investigation Plan: The clinical investigation plan (CIP) shall set out the rationale, objectives, design methodology, monitoring, conduct, record-keeping and the method of analysis for the clinical investigation. It shall contain in particular the information as laid down in this Annex. If part of this information is submitted in a separate document, it shall be referenced in the CIP.

**Answer**

```json
{"id": "final-n006", "question": "What specific details about medicinal parts must be included in the safety summary for a medical device containing them?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n007

**Draft question:** If a business breaks the rules of an approved GDPR conduct code, can the overseeing body suspend or remove that business while the main regulator keeps its own powers?

- model's answer: When approved code members breach the rules, the overseeing body may suspend or kick them out while notifying the official watchdog, provided the main regulator's powers remain unaffected.
- intended type: `condition_or_exception`
- act: GDPR; title: Monitoring of approved codes of conduct
- draw: 7

**Sampled passage** `GDPR:art:41:4`

> GDPR Article 41 Monitoring of approved codes of conduct, paragraph 4: Without prejudice to the tasks and powers of the competent supervisory authority and the provisions of Chapter VIII, a body as referred to in paragraph 1 of this Article shall, subject to appropriate safeguards, take appropriate action in cases of infringement of the code by a controller or processor, including suspension or exclusion of the controller or processor concerned from the code. It shall inform the competent supervisory authority of such actions and the reasons for taking them.

Neighbour `GDPR:art:41:3`

> GDPR Article 41 Monitoring of approved codes of conduct, paragraph 3: The competent supervisory authority shall submit the draft criteria for accreditation of a body as referred to in paragraph 1 of this Article to the Board pursuant to the consistency mechanism referred to in Article 63.

Neighbour `GDPR:art:41:5`

> GDPR Article 41 Monitoring of approved codes of conduct, paragraph 5: The competent supervisory authority shall revoke the accreditation of a body as referred to in paragraph 1 if the conditions for accreditation are not, or are no longer, met or where actions taken by the body infringe this Regulation.

**Answer**

```json
{"id": "final-n007", "question": "If a business breaks the rules of an approved GDPR conduct code, can the overseeing body suspend or remove that business while the main regulator keeps its own powers?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n008

**Draft question:** How long must a medical item stay inside the body after surgery before the rules count it as an implantable device?

- model's answer: Any item placed inside the body during a medical operation and left there for 30 days or more counts as an implantable device.
- intended type: `number_deadline_amount`
- act: MDR; title: Definitions
- draw: 8

**Sampled passage** `MDR:art:2:p2`

> MDR Article 2 Definitions: (4) ‘active device’ means any device, the operation of which depends on a source of energy other than that generated by the human body for that purpose, or by gravity, and which acts by changing the density of or converting that energy. Devices intended to transmit energy, substances or other elements between an active device and the patient, without any significant change, shall not be deemed to be active devices.
> Software shall also be deemed to be an active device;
> (5) ‘implantable device’ means any device, including those that are partially or wholly absorbed, which is intended:
> — to be totally introduced into the human body, or
> — to replace an epithelial surface or the surface of the eye,
> by clinical intervention and which is intended to remain in place after the procedure.
> Any device intended to be partially introduced into the human body by clinical intervention and intended to remain in place after the procedure for at least 30 days shall also be deemed to be an implantable device;
> (6) ‘invasive device’ means any device which, in whole or in part, penetrates inside the body, either through a body orifice or through the surface of the body;
> (7) ‘generic device group’ means a set of devices having the same or similar intended purposes or a commonality of technology allowing them to be classified in a generic manner not reflecting specific characteristics;
> (8) ‘single-use device’ means a device that is intended to be used on one individual during a single procedure;
> (9) ‘falsified device’ means any device with a false presentation of its identity and/or of its source and/or its CE marking certificates or documents relating to CE marking procedures. This definition does not include unintentional non-compliance and is without prejudice to infringements of intellectual property rights;
> (10) ‘procedure pack’ means a combination of products packaged together and placed on the market with the purpose of being used for a specific medical purpose;
> (11) ‘system’ means a combination of products, either packaged together or not, which are intended to be inter-connected or combined to achieve a specific medical purpose;
> (12) ‘intended purpose’ means the use for which a device is intended according to the data supplied by the manufacturer on the label, in the instructions for use or in promotional or sales materials or statements and as specified by the manufacturer in the clinical evaluation;

Neighbour `MDR:art:2:p1`

> MDR Article 2 Definitions: For the purposes of this Regulation, the following definitions apply:
> (1) ‘medical device’ means any instrument, apparatus, appliance, software, implant, reagent, material or other article intended by the manufacturer to be used, alone or in combination, for human beings for one or more of the following specific medical purposes:
> — diagnosis, prevention, monitoring, prediction, prognosis, treatment or alleviation of disease,
> — diagnosis, monitoring, treatment, alleviation of, or compensation for, an injury or disability,
> — investigation, replacement or modification of the anatomy or of a physiological or pathological process or state,
> — providing information by means of in vitro examination of specimens derived from the human body, including organ, blood and tissue donations,
> and which does not achieve its principal intended action by pharmacological, immunological or metabolic means, in or on the human body, but which may be assisted in its function by such means.
> The following products shall also be deemed to be medical devices:
> — devices for the control or support of conception;
> — products specifically intended for the cleaning, disinfection or sterilisation of devices as referred to in Article 1(4) and of those referred to in the first paragraph of this point.
> (2) ‘accessory for a medical device’ means an article which, whilst not being itself a medical device, is intended by its manufacturer to be used together with one or several particular medical device(s) to specifically enable the medical device(s) to be used in accordance with its/their intended purpose(s) or to specifically and directly assist the medical functionality of the medical device(s) in terms of its/their intended purpose(s);
> (3) ‘custom-made device’ means any device specifically made in accordance with a written prescription of any person authorised by national law by virtue of that person's professional qualifications which gives, under that person's responsibility, specific design characteristics, and is intended for the sole use of a particular patient exclusively to meet their individual conditions and needs.
> However, mass-produced devices which need to be adapted to meet the specific requirements of any professional user and devices which are mass-produced by means of industrial manufacturing processes in accordance with the written prescriptions of any authorised person shall not be considered to be custom-made devices;

Neighbour `MDR:art:2:p3`

> MDR Article 2 Definitions: (13) ‘label’ means the written, printed or graphic information appearing either on the device itself, or on the packaging of each unit or on the packaging of multiple devices;
> (14) ‘instructions for use’ means the information provided by the manufacturer to inform the user of a device's intended purpose and proper use and of any precautions to be taken;
> (15) ‘Unique Device Identifier’ (‘UDI’) means a series of numeric or alphanumeric characters that is created through internationally accepted device identification and coding standards and that allows unambiguous identification of specific devices on the market;
> (16) ‘non-viable’ means having no potential for metabolism or multiplication;
> (17) ‘derivative’ means a ‘non-cellular substance’ extracted from human or animal tissue or cells through a manufacturing process. The final substance used for manufacturing of the device in this case does not contain any cells or tissues;
> (18) ‘nanomaterial’ means a natural, incidental or manufactured material containing particles in an unbound state or as an aggregate or as an agglomerate and where, for 50 % or more of the particles in the number size distribution, one or more external dimensions is in the size range 1-100 nm;
> Fullerenes, graphene flakes and single-wall carbon nanotubes with one or more external dimensions below 1 nm shall also be deemed to be nanomaterials;
> (19) ‘particle’, for the purposes of the definition of nanomaterial in point (18), means a minute piece of matter with defined physical boundaries;
> (20) ‘agglomerate’, for the purposes of the definition of nanomaterial in point (18), means a collection of weakly bound particles or aggregates where the resulting external surface area is similar to the sum of the surface areas of the individual components;
> (21) ‘aggregate’, for the purposes of the definition of nanomaterial in point (18), means a particle comprising of strongly bound or fused particles;
> (22) ‘performance’ means the ability of a device to achieve its intended purpose as stated by the manufacturer;
> (23) ‘risk’ means the combination of the probability of occurrence of harm and the severity of that harm;

**Answer**

```json
{"id": "final-n008", "question": "How long must a medical item stay inside the body after surgery before the rules count it as an implantable device?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n009

**Draft question:** Can a person block the use of their personal data for scientific, historical, or statistical research, and are there any limits?

- model's answer: People researching science, history, or statistics can object to their data being used, except when that use is required for a public interest task.
- intended type: `condition_or_exception`
- act: GDPR; title: Right to object
- draw: 9

**Sampled passage** `GDPR:art:21:6`

> GDPR Article 21 Right to object, paragraph 6: Where personal data are processed for scientific or historical research purposes or statistical purposes pursuant to Article 89(1), the data subject, on grounds relating to his or her particular situation, shall have the right to object to processing of personal data concerning him or her, unless the processing is necessary for the performance of a task carried out for reasons of public interest.

Neighbour `GDPR:art:21:5`

> GDPR Article 21 Right to object, paragraph 5: In the context of the use of information society services, and notwithstanding Directive 2002/58/EC, the data subject may exercise his or her right to object by automated means using technical specifications.

**Answer**

```json
{"id": "final-n009", "question": "Can a person block the use of their personal data for scientific, historical, or statistical research, and are there any limits?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n010

**Draft question:** If a maker selects EU standards, what must the Notified Body do regarding tests and the final report?

- model's answer: The Notified Body must conduct or arrange for testing to check if the device meets the standards, agree on the test location with the applicant, and create a type-examination report.
- intended type: `who_must_do_what`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON TYPE-EXAMINATION
- draw: 10

**Sampled passage** `MDR:anx:X:s3:p2`

> MDR Annex X CONFORMITY ASSESSMENT BASED ON TYPE-EXAMINATION, 3. Assessment: (g) carry out or arrange for the appropriate assessments and the physical or laboratory tests necessary to verify whether, in the event that the manufacturer has chosen to apply the relevant harmonised standards, those standards have actually been applied;
> (h) agree with the applicant on the place where the necessary assessments and tests are to be carried out; and
> (i) draw up an EU type-examination report on the results of the assessments and tests carried out under points (a) to (g).

Neighbour `MDR:anx:X:s3:p1`

> MDR Annex X CONFORMITY ASSESSMENT BASED ON TYPE-EXAMINATION, 3. Assessment: The notified body shall:
> (a) examine the application by using staff with proven knowledge and experience regarding the technology concerned and its clinical application. The notified body may require the application to be completed by having further tests carried out or requesting further evidence to be provided to allow assessment of conformity with the relevant requirements of this Regulation. The notified body shall carry out adequate physical or laboratory tests in relation to the device or request the manufacturer to carry out such tests;
> (b) examine and assess the technical documentation for conformity with the requirements of this Regulation that are applicable to the device and verify that the type has been manufactured in conformity with that documentation; it shall also record the items designed in conformity with the applicable standards referred to in Article 8 or with applicable CS, and record the items not designed on the basis of the relevant standards referred to in Article 8 or of the relevant CS;
> (c) review the clinical evidence presented by the manufacturer in the clinical evaluation report in accordance with Section 4 of Annex XIV. The notified body shall employ device reviewers with sufficient clinical expertise and, if necessary, use external clinical experts with direct and current experience relating to the device in question or to the clinical condition in which it is utilised, for the purposes of that review;
> (d) in circumstances in which the clinical evidence is based partly or totally on data from devices which are claimed to be similar or equivalent to the device under assessment, assess the suitability of using such data, taking into account factors such as new indications and innovation. The notified body shall clearly document its conclusions on the claimed equivalence, and on the relevance and adequacy of the data for demonstrating conformity;
> (e) clearly document the outcome of its assessment in a pre-clinical and clinical evaluation assessment report as part of the EU type examination report referred to in point (i);
> (f) carry out or arrange for the appropriate assessments and the physical or laboratory tests necessary to verify whether the solutions adopted by the manufacturer meet the general safety and performance requirements laid down in this Regulation, in the event that the standards referred to in Article 8 or the CS have not been applied. Where the device has to be connected to another device or devices in order to operate as intended, proof shall be provided that it conforms to the general safety and performance requirements when connected to any such device or devices having the characteristics specified by the manufacturer;

Neighbour `MDR:anx:X:s4`

> MDR Annex X CONFORMITY ASSESSMENT BASED ON TYPE-EXAMINATION, 4. Certificate: If the type conforms to this Regulation, the notified body shall issue an EU type-examination certificate. The certificate shall contain the name and address of the manufacturer, the conclusions of the type examination assessment, the conditions of the certificate's validity and the data needed for identification of the type approved. The certificate shall be drawn up in accordance with Annex XII. The relevant parts of the documentation shall be annexed to the certificate and a copy kept by the notified body.

**Answer**

```json
{"id": "final-n010", "question": "If a maker selects EU standards, what must the Notified Body do regarding tests and the final report?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n011

**Draft question:** What key items must a law limiting privacy rights spell out regarding data goals and protection?

- model's answer: The passing body must set out the goals, data types, limits, protective steps, who manages the information, how long it is kept, risks to people, and how to notify them.
- intended type: `who_must_do_what`
- act: GDPR; title: Restrictions
- draw: 11

**Sampled passage** `GDPR:art:23:2`

> GDPR Article 23 Restrictions, paragraph 2: In particular, any legislative measure referred to in paragraph 1 shall contain specific provisions at least, where relevant, as to:
> (a) the purposes of the processing or categories of processing;
> (b) the categories of personal data;
> (c) the scope of the restrictions introduced;
> (d) the safeguards to prevent abuse or unlawful access or transfer;
> (e) the specification of the controller or categories of controllers;
> (f) the storage periods and the applicable safeguards taking into account the nature, scope and purposes of the processing or categories of processing;
> (g) the risks to the rights and freedoms of data subjects; and
> (h) the right of data subjects to be informed about the restriction, unless that may be prejudicial to the purpose of the restriction.

Neighbour `GDPR:art:23:1`

> GDPR Article 23 Restrictions, paragraph 1: Union or Member State law to which the data controller or processor is subject may restrict by way of a legislative measure the scope of the obligations and rights provided for in Articles 12 to 22 and Article 34, as well as Article 5 in so far as its provisions correspond to the rights and obligations provided for in Articles 12 to 22, when such a restriction respects the essence of the fundamental rights and freedoms and is a necessary and proportionate measure in a democratic society to safeguard:
> (a) national security;
> (b) defence;
> (c) public security;
> (d) the prevention, investigation, detection or prosecution of criminal offences or the execution of criminal penalties, including the safeguarding against and the prevention of threats to public security;
> (e) other important objectives of general public interest of the Union or of a Member State, in particular an important economic or financial interest of the Union or of a Member State, including monetary, budgetary and taxation a matters, public health and social security;
> (f) the protection of judicial independence and judicial proceedings;
> (g) the prevention, investigation, detection and prosecution of breaches of ethics for regulated professions;
> (h) a monitoring, inspection or regulatory function connected, even occasionally, to the exercise of official authority in the cases referred to in points (a) to (e) and (g);
> (i) the protection of the data subject or the rights and freedoms of others;
> (j) the enforcement of civil law claims.

**Answer**

```json
{"id": "final-n011", "question": "What key items must a law limiting privacy rights spell out regarding data goals and protection?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n012

**Draft question:** What details must a data handler's log cover for the businesses they work for under the GDPR?

- model's answer: Such files must list the processor's and controller's contact details, the data types handled, any cross-border data moves, and an overview of security steps.
- intended type: `direct_fact`
- act: GDPR; title: Records of processing activities
- draw: 12

**Sampled passage** `GDPR:art:30:2`

> GDPR Article 30 Records of processing activities, paragraph 2: Each processor and, where applicable, the processor's representative shall maintain a record of all categories of processing activities carried out on behalf of a controller, containing:
> (a) the name and contact details of the processor or processors and of each controller on behalf of which the processor is acting, and, where applicable, of the controller's or the processor's representative, and the data protection officer;
> (b) the categories of processing carried out on behalf of each controller;
> (c) where applicable, transfers of personal data to a third country or an international organisation, including the identification of that third country or international organisation and, in the case of transfers referred to in the second subparagraph of Article 49(1), the documentation of suitable safeguards;
> (d) where possible, a general description of the technical and organisational security measures referred to in Article 32(1).

Neighbour `GDPR:art:30:1`

> GDPR Article 30 Records of processing activities, paragraph 1: Each controller and, where applicable, the controller's representative, shall maintain a record of processing activities under its responsibility. That record shall contain all of the following information:
> (a) the name and contact details of the controller and, where applicable, the joint controller, the controller's representative and the data protection officer;
> (b) the purposes of the processing;
> (c) a description of the categories of data subjects and of the categories of personal data;
> (d) the categories of recipients to whom the personal data have been or will be disclosed including recipients in third countries or international organisations;
> (e) where applicable, transfers of personal data to a third country or an international organisation, including the identification of that third country or international organisation and, in the case of transfers referred to in the second subparagraph of Article 49(1), the documentation of suitable safeguards;
> (f) where possible, the envisaged time limits for erasure of the different categories of data;
> (g) where possible, a general description of the technical and organisational security measures referred to in Article 32(1).

Neighbour `GDPR:art:30:3`

> GDPR Article 30 Records of processing activities, paragraph 3: The records referred to in paragraphs 1 and 2 shall be in writing, including in electronic form.

**Answer**

```json
{"id": "final-n012", "question": "What details must a data handler's log cover for the businesses they work for under the GDPR?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n013

**Draft question:** What is the maximum fine a processor can pay under GDPR for breaking certain rules, expressed as a sum of money or a share of yearly revenue?

- model's answer: A processor can be fined up to 10 million euros or 2% of total worldwide annual turnover, whichever is higher, for breaching specific obligations.
- intended type: `number_deadline_amount`
- act: GDPR; title: General conditions for imposing administrative fines
- draw: 13

**Sampled passage** `GDPR:art:83:4`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 4: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 10 000 000 EUR, or in the case of an undertaking, up to 2 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the obligations of the controller and the processor pursuant to Articles 8, 11, 25 to 39 and 42 and 43;
> (b) the obligations of the certification body pursuant to Articles 42 and 43;
> (c) the obligations of the monitoring body pursuant to Article 41(4).

Neighbour `GDPR:art:83:3`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 3: If a controller or processor intentionally or negligently, for the same or linked processing operations, infringes several provisions of this Regulation, the total amount of the administrative fine shall not exceed the amount specified for the gravest infringement.

Neighbour `GDPR:art:83:5`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 5: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the basic principles for processing, including conditions for consent, pursuant to Articles 5, 6, 7 and 9;
> (b) the data subjects' rights pursuant to Articles 12 to 22;
> (c) the transfers of personal data to a recipient in a third country or an international organisation pursuant to Articles 44 to 49;
> (d) any obligations pursuant to Member State law adopted under Chapter IX;
> (e) non-compliance with an order or a temporary or definitive limitation on processing or the suspension of data flows by the supervisory authority pursuant to Article 58(2) or failure to provide access in violation of Article 58(1).

**Answer**

```json
{"id": "final-n013", "question": "What is the maximum fine a processor can pay under GDPR for breaking certain rules, expressed as a sum of money or a share of yearly revenue?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n016

**Draft question:** What action can a market surveillance authority take if it is aware of a serious incident during real-world testing of an AI system?

- model's answer: When it learns of a serious incident or believes the conditions for real-world testing are not met, a market surveillance authority can suspend or end the testing, or force the relevant parties to change aspects of it.
- intended type: `who_must_do_what`
- act: AIA; title: Supervision of testing in real world conditions by market surveillance authorities
- draw: 16

**Sampled passage** `AIA:art:76:3`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 3: Where a market surveillance authority has been informed by the prospective provider, the provider or any third party of a serious incident or has other grounds for considering that the conditions set out in Articles 60 and 61 are not met, it may take either of the following decisions on its territory, as appropriate:
> (a) to suspend or terminate the testing in real world conditions;
> (b) to require the provider or prospective provider and the deployer or prospective deployer to modify any aspect of the testing in real world conditions.

Neighbour `AIA:art:76:2`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 2: Where testing in real world conditions is conducted for AI systems that are supervised within an AI regulatory sandbox under Article 58, the market surveillance authorities shall verify the compliance with Article 60 as part of their supervisory role for the AI regulatory sandbox. Those authorities may, as appropriate, allow the testing in real world conditions to be conducted by the provider or prospective provider, in derogation from the conditions set out in Article 60(4), points (f) and (g).

Neighbour `AIA:art:76:4`

> AIA Article 76 Supervision of testing in real world conditions by market surveillance authorities, paragraph 4: Where a market surveillance authority has taken a decision referred to in paragraph 3 of this Article, or has issued an objection within the meaning of Article 60(4), point (b), the decision or the objection shall indicate the grounds therefor and how the provider or prospective provider can challenge the decision or objection.

**Answer**

```json
{"id": "final-n016", "question": "What action can a market surveillance authority take if it is aware of a serious incident during real-world testing of an AI system?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n018

**Draft question:** How long do the Parliament and Council have to object before a delegated act takes effect, and can that time be extended?

- model's answer: A three-month period applies, extendable by three more months.
- intended type: `number_deadline_amount`
- act: MDR; title: Exercise of the delegation
- draw: 18

**Sampled passage** `MDR:art:115:6`

> MDR Article 115 Exercise of the delegation, paragraph 6: A delegated act adopted pursuant to Articles 1(5), 3, 10(4), 18(3), 19(4), 27(10), 44(11), 52(5), 56(6), 61(8), 70(8) and 106(15) shall enter into force only if no objection has been expressed either by the European Parliament or by the Council within a period of three months of notification of that act to the European Parliament and the Council or if, before the expiry of that period, the European Parliament and the Council have both informed the Commission that they will not object. That period shall be extended by three months at the initiative of the European Parliament or of the Council.

Neighbour `MDR:art:115:5`

> MDR Article 115 Exercise of the delegation, paragraph 5: As soon as it adopts a delegated act, the Commission shall notify it simultaneously to the European Parliament and to the Council.

**Answer**

```json
{"id": "final-n018", "question": "How long do the Parliament and Council have to object before a delegated act takes effect, and can that time be extended?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n019

**Draft question:** Who has to pull a certifier's license if standards are unmet or the GDPR is violated?

- model's answer: If standards are unmet or rules are broken, the local privacy regulator or national accreditation agency must cancel the certification body's accreditation.
- intended type: `who_must_do_what`
- act: GDPR; title: Certification bodies
- draw: 19

**Sampled passage** `GDPR:art:43:7`

> GDPR Article 43 Certification bodies, paragraph 7: Without prejudice to Chapter VIII, the competent supervisory authority or the national accreditation body shall revoke an accreditation of a certification body pursuant to paragraph 1 of this Article where the conditions for the accreditation are not, or are no longer, met or where actions taken by a certification body infringe this Regulation.

Neighbour `GDPR:art:43:6`

> GDPR Article 43 Certification bodies, paragraph 6: The requirements referred to in paragraph 3 of this Article and the criteria referred to in Article 42(5) shall be made public by the supervisory authority in an easily accessible form. The supervisory authorities shall also transmit those requirements and criteria to the Board. The Board shall collate all certification mechanisms and data protection seals in a register and shall make them publicly available by any appropriate means.

Neighbour `GDPR:art:43:8`

> GDPR Article 43 Certification bodies, paragraph 8: The Commission shall be empowered to adopt delegated acts in accordance with Article 92 for the purpose of specifying the requirements to be taken into account for the data protection certification mechanisms referred to in Article 42(1).

**Answer**

```json
{"id": "final-n019", "question": "Who has to pull a certifier's license if standards are unmet or the GDPR is violated?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n020

**Draft question:** If other privacy regulators do not object to a draft decision in the required time, what happens to their position regarding the lead authority's proposal?

- model's answer: They will be considered to have agreed to the proposed decision and will be bound by it if no other supervisory authority objects within the set time limit.
- intended type: `condition_or_exception`
- act: GDPR; title: Cooperation between the lead supervisory authority and the other supervisory authorities concerned
- draw: 20

**Sampled passage** `GDPR:art:60:6`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 6: Where none of the other supervisory authorities concerned has objected to the draft decision submitted by the lead supervisory authority within the period referred to in paragraphs 4 and 5, the lead supervisory authority and the supervisory authorities concerned shall be deemed to be in agreement with that draft decision and shall be bound by it.

Neighbour `GDPR:art:60:5`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 5: Where the lead supervisory authority intends to follow the relevant and reasoned objection made, it shall submit to the other supervisory authorities concerned a revised draft decision for their opinion. That revised draft decision shall be subject to the procedure referred to in paragraph 4 within a period of two weeks.

Neighbour `GDPR:art:60:7`

> GDPR Article 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned, paragraph 7: The lead supervisory authority shall adopt and notify the decision to the main establishment or single establishment of the controller or processor, as the case may be and inform the other supervisory authorities concerned and the Board of the decision in question, including a summary of the relevant facts and grounds. The supervisory authority with which a complaint has been lodged shall inform the complainant on the decision.

**Answer**

```json
{"id": "final-n020", "question": "If other privacy regulators do not object to a draft decision in the required time, what happens to their position regarding the lead authority's proposal?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n021

**Draft question:** What must a maker send to the notified body when releasing a batch of device that uses human blood or plasma?

- model's answer: They should send the official certificate for the blood or plasma derivative used to the notified body after informing it of the batch release.
- intended type: `direct_fact`
- act: MDR; title: CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION
- draw: 21

**Sampled passage** `MDR:anx:XI:s8`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 15. Verification by examination and testing of every product: 15.1. Every device shall be examined individually and the appropriate physical or laboratory tests as defined in the relevant standard or standards referred to in Article 8, or equivalent tests and assessments, shall be carried out in order to verify, where appropriate, the conformity of the devices with the type described in the EU type-examination certificate and with the requirements of this Regulation which apply to them.
> 15.2. The notified body shall affix, or have affixed, its identification number to each approved device and shall draw up an EU product verification certificate relating to the tests and assessments carried out.
> 16. Batch verification in the case of devices incorporating, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in Article 1(8).
> Upon completing the manufacture of each batch of devices that incorporate, as an integral part, a medicinal substance which, if used separately, would be considered to be a medicinal product derived from human blood or human plasma referred to in the first subparagraph of Article 1(8), the manufacturer shall inform the notified body of the release of the batch of devices and send it the official certificate concerning the release of the batch of human blood or plasma derivative used in the device, issued by a Member State laboratory or a laboratory designated for that purpose by a Member State in accordance with Article 114(2) of Directive 2001/83/EC.

Neighbour `MDR:anx:XI:s7`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, PART B PRODUCT VERIFICATION: 11. Product verification shall be understood to be the procedure whereby after examination of every manufactured device, the manufacturer, by issuing an EU declaration of conformity in accordance with Article 19 and Annex IV, shall be deemed to ensure and to declare that the devices which have been subject to the procedure set out in Sections 14 and 15 conform to the type described in the EU type-examination certificate and meet the requirements of this Regulation which apply to them.
> 12. The manufacturer shall take all the measures necessary to ensure that the manufacturing process produces devices which conform to the type described in the EU type-examination certificate and to the requirements of the Regulation which apply to them. Prior to the start of manufacture, the manufacturer shall prepare documents defining the manufacturing process, in particular as regards sterilisation where necessary, together with all routine, pre-established procedures to be implemented to ensure homogeneous production and, where appropriate, conformity of the devices with the type described in the EU type-examination certificate and with the requirements of this Regulation which apply to them.
> In addition, for devices placed on the market in a sterile condition, and only for those aspects of the manufacturing process designed to secure and maintain sterility, the manufacturer shall apply the provisions of Sections 6 and 7.
> 13. The manufacturer shall undertake to institute and keep up to date a post-market surveillance plan, including a PMCF plan, and the procedures ensuring compliance with the obligations of the manufacturer resulting from the provisions on vigilance and post-market surveillance system set out in Chapter VII.
> 14. The notified body shall carry out the appropriate examinations and tests in order to verify the conformity of the device with the requirements of the Regulation by examining and testing every product as specified in Section 15.
> The examinations and tests referred to in the first paragraph of this Section shall not apply to aspects of the manufacturing process designed to secure sterility.

Neighbour `MDR:anx:XI:s9`

> MDR Annex XI CONFORMITY ASSESSMENT BASED ON PRODUCT CONFORMITY VERIFICATION, 17. Administrative provisions: The manufacturer or its authorised representative shall, for a period ending no sooner than 10 years, and in the case of implantable devices no sooner than 15 years, after the last device has been placed on the market, keep at the disposal of the competent authorities:
> — the EU declaration of conformity,
> — the documentation referred to in Section 12,
> — the certificate referred to in Section 15.2, and
> — the EU type-examination certificate referred to in Annex X.
> Section 8 of Annex IX shall apply.

**Answer**

```json
{"id": "final-n021", "question": "What must a maker send to the notified body when releasing a batch of device that uses human blood or plasma?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n022

**Draft question:** How does the AI Act define a publicly accessible space, even when it has entry rules or capacity limits?

- model's answer: Any location, whether privately or publicly owned, where an unknown number of individuals can enter, even if specific entry rules or capacity limits exist.
- intended type: `direct_fact`
- act: AIA; title: Definitions
- draw: 22

**Sampled passage** `AIA:art:3:p5`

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

Neighbour `AIA:art:3:p6`

> AIA Article 3 Definitions: (52) ‘profiling’ means profiling as defined in Article 4, point (4), of Regulation (EU) 2016/679;
> (53) ‘real-world testing plan’ means a document that describes the objectives, methodology, geographical, population and temporal scope, monitoring, organisation and conduct of testing in real-world conditions;
> (54) ‘sandbox plan’ means a document agreed between the participating provider and the competent authority describing the objectives, conditions, timeframe, methodology and requirements for the activities carried out within the sandbox;
> (55) ‘AI regulatory sandbox’ means a controlled framework set up by a competent authority which offers providers or prospective providers of AI systems the possibility to develop, train, validate and test, where appropriate in real-world conditions, an innovative AI system, pursuant to a sandbox plan for a limited time under regulatory supervision;
> (56) ‘AI literacy’ means skills, knowledge and understanding that allow providers, deployers and affected persons, taking into account their respective rights and obligations in the context of this Regulation, to make an informed deployment of AI systems, as well as to gain awareness about the opportunities and risks of AI and possible harm it can cause;
> (57) ‘testing in real-world conditions’ means the temporary testing of an AI system for its intended purpose in real-world conditions outside a laboratory or otherwise simulated environment, with a view to gathering reliable and robust data and to assessing and verifying the conformity of the AI system with the requirements of this Regulation and it does not qualify as placing the AI system on the market or putting it into service within the meaning of this Regulation, provided that all the conditions laid down in Article 57 or 60 are fulfilled;
> (58) ‘subject’, for the purpose of real-world testing, means a natural person who participates in testing in real-world conditions;
> (59) ‘informed consent’ means a subject’s freely given, specific, unambiguous and voluntary expression of his or her willingness to participate in a particular testing in real-world conditions, after having been informed of all aspects of the testing that are relevant to the subject’s decision to participate;
> (60) ‘deep fake’ means AI-generated or manipulated image, audio or video content that resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful;

**Answer**

```json
{"id": "final-n022", "question": "How does the AI Act define a publicly accessible space, even when it has entry rules or capacity limits?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n023

**Draft question:** Do data protection office staff have to keep secrets about reports of privacy violations even after leaving their job?

- model's answer: Staff are bound by professional secrecy during and after their term regarding confidential information from their duties, including reports of infringements.
- intended type: `condition_or_exception`
- act: GDPR; title: Rules on the establishment of the supervisory authority
- draw: 23

**Sampled passage** `GDPR:art:54:2`

> GDPR Article 54 Rules on the establishment of the supervisory authority, paragraph 2: The member or members and the staff of each supervisory authority shall, in accordance with Union or Member State law, be subject to a duty of professional secrecy both during and after their term of office, with regard to any confidential information which has come to their knowledge in the course of the performance of their tasks or exercise of their powers. During their term of office, that duty of professional secrecy shall in particular apply to reporting by natural persons of infringements of this Regulation.

Neighbour `GDPR:art:54:1`

> GDPR Article 54 Rules on the establishment of the supervisory authority, paragraph 1: Each Member State shall provide by law for all of the following:
> (a) the establishment of each supervisory authority;
> (b) the qualifications and eligibility conditions required to be appointed as member of each supervisory authority;
> (c) the rules and procedures for the appointment of the member or members of each supervisory authority;
> (d) the duration of the term of the member or members of each supervisory authority of no less than four years, except for the first appointment after 24 May 2016, part of which may take place for a shorter period where that is necessary to protect the independence of the supervisory authority by means of a staggered appointment procedure;
> (e) whether and, if so, for how many terms the member or members of each supervisory authority is eligible for reappointment;
> (f) the conditions governing the obligations of the member or members and staff of each supervisory authority, prohibitions on actions, occupations and benefits incompatible therewith during and after the term of office and rules governing the cessation of employment.

**Answer**

```json
{"id": "final-n023", "question": "Do data protection office staff have to keep secrets about reports of privacy violations even after leaving their job?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n024

**Draft question:** How long must the term of office for a supervisory authority member be, except for the initial batch after May 2016?

- model's answer: Except for the first appointment after 24 May 2016, the term of a member of a supervisory authority must be at least four years.
- intended type: `number_deadline_amount`
- act: GDPR; title: Rules on the establishment of the supervisory authority
- draw: 24

**Sampled passage** `GDPR:art:54:1`

> GDPR Article 54 Rules on the establishment of the supervisory authority, paragraph 1: Each Member State shall provide by law for all of the following:
> (a) the establishment of each supervisory authority;
> (b) the qualifications and eligibility conditions required to be appointed as member of each supervisory authority;
> (c) the rules and procedures for the appointment of the member or members of each supervisory authority;
> (d) the duration of the term of the member or members of each supervisory authority of no less than four years, except for the first appointment after 24 May 2016, part of which may take place for a shorter period where that is necessary to protect the independence of the supervisory authority by means of a staggered appointment procedure;
> (e) whether and, if so, for how many terms the member or members of each supervisory authority is eligible for reappointment;
> (f) the conditions governing the obligations of the member or members and staff of each supervisory authority, prohibitions on actions, occupations and benefits incompatible therewith during and after the term of office and rules governing the cessation of employment.

Neighbour `GDPR:art:54:2`

> GDPR Article 54 Rules on the establishment of the supervisory authority, paragraph 2: The member or members and the staff of each supervisory authority shall, in accordance with Union or Member State law, be subject to a duty of professional secrecy both during and after their term of office, with regard to any confidential information which has come to their knowledge in the course of the performance of their tasks or exercise of their powers. During their term of office, that duty of professional secrecy shall in particular apply to reporting by natural persons of infringements of this Regulation.

**Answer**

```json
{"id": "final-n024", "question": "How long must the term of office for a supervisory authority member be, except for the initial batch after May 2016?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n027

**Draft question:** Who must follow the rules of the EU Artificial Intelligence Act according to its scope provisions?

- model's answer: It binds providers, deployers, importers, distributors, product manufacturers, authorised representatives, and affected persons within the Union.
- intended type: `direct_fact`
- act: AIA; title: Scope
- draw: 27

**Sampled passage** `AIA:art:2:1`

> AIA Article 2 Scope, paragraph 1: This Regulation applies to:
> (a) providers placing on the market or putting into service AI systems or placing on the market general-purpose AI models in the Union, irrespective of whether those providers are established or located within the Union or in a third country;
> (b) deployers of AI systems that have their place of establishment or are located within the Union;
> (c) providers and deployers of AI systems that have their place of establishment or are located in a third country, where the output produced by the AI system is used in the Union;
> (d) importers and distributors of AI systems;
> (e) product manufacturers placing on the market or putting into service an AI system together with their product and under their own name or trademark;
> (f) authorised representatives of providers, which are not established in the Union;
> (g) affected persons that are located in the Union.

Neighbour `AIA:art:2:2`

> AIA Article 2 Scope, paragraph 2: For AI systems classified as high-risk AI systems in accordance with Article 6(1) related to products covered by the Union harmonisation legislation listed in Section B of Annex I, only Article 6(1), Articles 102 to 109 and Article 112 apply. Article 57 applies only in so far as the requirements for high-risk AI systems under this Regulation have been integrated in that Union harmonisation legislation.

**Answer**

```json
{"id": "final-n027", "question": "Who must follow the rules of the EU Artificial Intelligence Act according to its scope provisions?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n028

**Draft question:** How often must a notified body re-certify an approved quality management system or EU type-examination certificate?

- model's answer: Every 5 years
- intended type: `number_deadline_amount`
- act: MDR; title: REQUIREMENTS TO BE MET BY NOTIFIED BODIES
- draw: 28

**Sampled passage** `MDR:anx:VII:s30`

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

Neighbour `MDR:anx:VII:s29:p2`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.10. Surveillance activities and post-certification monitoring: — ensure that the manufacturer complies with the documentation and information obligations laid down in the relevant Annexes and that its procedures take into account best practices in the implementation of quality management systems,
> — ensure that the manufacturer does not use quality management system or device approvals in a misleading manner,
> — gather sufficient information to determine if the quality management system continues to comply with the requirements of this Regulation,
> — ask the manufacturer, if non-conformities are detected, for corrections, corrective actions and, where applicable, preventive actions, and
> — where necessary, impose specific restrictions on the relevant certificate, or suspend or withdraw it.
> The notified body shall, if listed as part of the conditions for certification:
> — conduct an in-depth review of the clinical evaluation as most recently updated by the manufacturer based on the manufacturer's post-market surveillance, on its PMCF and on clinical literature relevant to the condition being treated with the device or on clinical literature relevant to similar devices,
> — clearly document the outcome of the in-depth review and address any specific concerns to the manufacturer or impose any specific conditions on it, and
> — ensure that the clinical evaluation as most recently updated, is appropriately reflected in the instructions for use and, where applicable, the summary of safety and performance.

**Answer**

```json
{"id": "final-n028", "question": "How often must a notified body re-certify an approved quality management system or EU type-examination certificate?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n029

**Draft question:** When local privacy regulators disagree, does the European data protection board have the power to issue a final binding ruling on the matter?

- model's answer: The authority must issue opinions on draft decisions from local regulators and make binding calls when national agencies disagree.
- intended type: `condition_or_exception`
- act: GDPR; title: Tasks of the Board
- draw: 29

**Sampled passage** `GDPR:art:70:1:p2`

> GDPR Article 70 Tasks of the Board, paragraph 1: (j) issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph for the purpose of further specifying the criteria and requirements for the personal data transfers on the basis of Article 49(1);
> (k) draw up guidelines for supervisory authorities concerning the application of measures referred to in Article 58(1), (2) and (3) and the setting of administrative fines pursuant to Article 83;
> (l) review the practical application of the guidelines, recommendations and best practices referred to in points (e) and (f);
> (m) issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph for establishing common procedures for reporting by natural persons of infringements of this Regulation pursuant to Article 54(2);
> (n) encourage the drawing-up of codes of conduct and the establishment of data protection certification mechanisms and data protection seals and marks pursuant to Articles 40 and 42;
> (o) carry out the accreditation of certification bodies and its periodic review pursuant to Article 43 and maintain a public register of accredited bodies pursuant to Article 43(6) and of the accredited controllers or processors established in third countries pursuant to Article 42(7);
> (p) specify the requirements referred to in Article 43(3) with a view to the accreditation of certification bodies under Article 42;
> (q) provide the Commission with an opinion on the certification requirements referred to in Article 43(8);
> (r) provide the Commission with an opinion on the icons referred to in Article 12(7);
> (s) provide the Commission with an opinion for the assessment of the adequacy of the level of protection in a third country or international organisation, including for the assessment whether a third country, a territory or one or more specified sectors within that third country, or an international organisation no longer ensures an adequate level of protection. To that end, the Commission shall provide the Board with all necessary documentation, including correspondence with the government of the third country, with regard to that third country, territory or specified sector, or with the international organisation.
> (t) issue opinions on draft decisions of supervisory authorities pursuant to the consistency mechanism referred to in Article 64(1), on matters submitted pursuant to Article 64(2) and to issue binding decisions pursuant to Article 65, including in cases referred to in Article 66;

Neighbour `GDPR:art:70:1:p1`

> GDPR Article 70 Tasks of the Board, paragraph 1: The Board shall ensure the consistent application of this Regulation. To that end, the Board shall, on its own initiative or, where relevant, at the request of the Commission, in particular:
> (a) monitor and ensure the correct application of this Regulation in the cases provided for in Articles 64 and 65 without prejudice to the tasks of national supervisory authorities;
> (b) advise the Commission on any issue related to the protection of personal data in the Union, including on any proposed amendment of this Regulation;
> (c) advise the Commission on the format and procedures for the exchange of information between controllers, processors and supervisory authorities for binding corporate rules;
> (d) issue guidelines, recommendations, and best practices on procedures for erasing links, copies or replications of personal data from publicly available communication services as referred to in Article 17(2);
> (e) examine, on its own initiative, on request of one of its members or on request of the Commission, any question covering the application of this Regulation and issue guidelines, recommendations and best practices in order to encourage consistent application of this Regulation;
> (f) issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph for further specifying the criteria and conditions for decisions based on profiling pursuant to Article 22(2);
> (g) issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph for establishing the personal data breaches and determining the undue delay referred to in Article 33(1) and (2) and for the particular circumstances in which a controller or a processor is required to notify the personal data breach;
> (h) issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph as to the circumstances in which a personal data breach is likely to result in a high risk to the rights and freedoms of the natural persons referred to in Article 34(1).
> (i) issue guidelines, recommendations and best practices in accordance with point (e) of this paragraph for the purpose of further specifying the criteria and requirements for personal data transfers based on binding corporate rules adhered to by controllers and binding corporate rules adhered to by processors and on further necessary requirements to ensure the protection of personal data of the data subjects concerned referred to in Article 47;

Neighbour `GDPR:art:70:1:p3`

> GDPR Article 70 Tasks of the Board, paragraph 1: (u) promote the cooperation and the effective bilateral and multilateral exchange of information and best practices between the supervisory authorities;
> (v) promote common training programmes and facilitate personnel exchanges between the supervisory authorities and, where appropriate, with the supervisory authorities of third countries or with international organisations;
> (w) promote the exchange of knowledge and documentation on data protection legislation and practice with data protection supervisory authorities worldwide.
> (x) issue opinions on codes of conduct drawn up at Union level pursuant to Article 40(9); and
> (y) maintain a publicly accessible electronic register of decisions taken by supervisory authorities and courts on issues handled in the consistency mechanism.

**Answer**

```json
{"id": "final-n029", "question": "When local privacy regulators disagree, does the European data protection board have the power to issue a final binding ruling on the matter?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n030

**Draft question:** How long does another EU country have to object to a temporary AI enforcement measure by a different country before it is considered valid?

- model's answer: If you do not object to a temporary AI enforcement action by another country within three months, it becomes officially approved, but this period drops to 30 days for illegal AI practices.
- intended type: `number_deadline_amount`
- act: AIA; title: Procedure at national level for dealing with AI systems presenting a risk
- draw: 30

**Sampled passage** `AIA:art:79:8`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 8: Where, within three months of receipt of the notification referred to in paragraph 5 of this Article, no objection has been raised by either a market surveillance authority of a Member State or by the Commission in respect of a provisional measure taken by a market surveillance authority of another Member State, that measure shall be deemed justified. This shall be without prejudice to the procedural rights of the concerned operator in accordance with Article 18 of Regulation (EU) 2019/1020. The three-month period referred to in this paragraph shall be reduced to 30 days in the event of non-compliance with the prohibition of the AI practices referred to in Article 5 of this Regulation.

Neighbour `AIA:art:79:7`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 7: The market surveillance authorities other than the market surveillance authority of the Member State initiating the procedure shall, without undue delay, inform the Commission and the other Member States of any measures adopted and of any additional information at their disposal relating to the non-compliance of the AI system concerned, and, in the event of disagreement with the notified national measure, of their objections.

Neighbour `AIA:art:79:9`

> AIA Article 79 Procedure at national level for dealing with AI systems presenting a risk, paragraph 9: The market surveillance authorities shall ensure that appropriate restrictive measures are taken in respect of the product or the AI system concerned, such as withdrawal of the product or the AI system from their market, without undue delay.

**Answer**

```json
{"id": "final-n030", "question": "How long does another EU country have to object to a temporary AI enforcement measure by a different country before it is considered valid?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## final-n031

**Draft question:** For how many months can a national privacy regulator impose urgent, temporary measures to protect people's data before they must be formally reviewed?

- model's answer: When the EU data protection regulator acts urgently to safeguard personal data rights, it can impose temporary rules that remain valid for a maximum of three months.
- intended type: `number_deadline_amount`
- act: GDPR; title: Urgency procedure
- draw: 31

**Sampled passage** `GDPR:art:66:1`

> GDPR Article 66 Urgency procedure, paragraph 1: In exceptional circumstances, where a supervisory authority concerned considers that there is an urgent need to act in order to protect the rights and freedoms of data subjects, it may, by way of derogation from the consistency mechanism referred to in Articles 63, 64 and 65 or the procedure referred to in Article 60, immediately adopt provisional measures intended to produce legal effects on its own territory with a specified period of validity which shall not exceed three months. The supervisory authority shall, without delay, communicate those measures and the reasons for adopting them to the other supervisory authorities concerned, to the Board and to the Commission.

Neighbour `GDPR:art:66:2`

> GDPR Article 66 Urgency procedure, paragraph 2: Where a supervisory authority has taken a measure pursuant to paragraph 1 and considers that final measures need urgently be adopted, it may request an urgent opinion or an urgent binding decision from the Board, giving reasons for requesting such opinion or decision.

**Answer**

```json
{"id": "final-n031", "question": "For how many months can a national privacy regulator impose urgent, temporary measures to protect people's data before they must be formally reviewed?", "drafted_by": "qwen/qwen3.8-27b", "review": {"action": "", "reason": ""}, "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
