# Second annotation, validation: 33 disagreements

Written by `python eval/gold/second_annotation.py disagreements`. Primary: claude. Second: cohere/command-a-03-2025. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `validation_adjudication.answers.jsonl`, one JSON object per line.

## q04: units

**Question:** Do people have to be told that they are chatting with an AI and not a human?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Providers must design AI systems intended to interact directly with natural persons so that those persons are informed they are interacting with an AI system, unless this is obvious to a reasonably well-informed, observant and circumspect person given the circumstances and context. (`AIA:art:50:1`)
  - This does not apply to AI systems authorised by law to detect, prevent, investigate or prosecute criminal offences, unless they are available for the public to report a criminal offence. (`AIA:art:50:1`)
- reference answer: Yes. Providers must design AI systems that interact directly with people so that they are informed they are dealing with an AI system, unless this is obvious to a reasonably well-informed, observant and circumspect person in the context. The duty does not apply to systems authorised by law for detecting, preventing, investigating or prosecuting crime, unless the public can use them to report a crime.
- second annotator's reason: P9 and P11 state that people must be told when they interact with an AI, unless this is obvious. P13 requires disclosure of AI-generated content, with exceptions for criminal justice and creative works.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:14:1` | none | no |
| P2 | `AIA:rct:134` | none | no |
| P3 | `AIA:rct:53:p1` | none | no |
| P4 | `AIA:rct:31` | none | no |
| P5 | `AIA:art:5:1:p2` | none | no |
| P6 | `AIA:rct:63` | none | no |
| P7 | `AIA:art:14:4` | none | no |
| P8 | `AIA:rct:29:p1` | none | no |
| P9 | `AIA:art:50:1` | gold | yes |
| P10 | `AIA:rct:73` | none | no |
| P11 | `AIA:rct:132` | none | yes |
| P12 | `AIA:rct:44` | none | no |
| P13 | `AIA:art:50:4` | none | yes |
| P14 | `AIA:art:6:3` | none | no |

P9 `AIA:art:50:1`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 1: Providers shall ensure that AI systems intended to interact directly with natural persons are designed and developed in such a way that the natural persons concerned are informed that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and the context of use. This obligation shall not apply to AI systems authorised by law to detect, prevent, investigate or prosecute criminal offences, subject to appropriate safeguards for the rights and freedoms of third parties, unless those systems are available for the public to report a criminal offence.

P11 `AIA:rct:132`

> AIA Recital 132: Certain AI systems intended to interact with natural persons or to generate content may pose specific risks of impersonation or deception irrespective of whether they qualify as high-risk or not. In certain circumstances, the use of these systems should therefore be subject to specific transparency obligations without prejudice to the requirements and obligations for high-risk AI systems and subject to targeted exceptions to take into account the special need of law enforcement. In particular, natural persons should be notified that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect taking into account the circumstances and the context of use. When implementing that obligation, the characteristics of natural persons belonging to vulnerable groups due to their age or disability should be taken into account to the extent the AI system is intended to interact with those groups as well. Moreover, natural persons should be notified when they are exposed to AI systems that, by processing their biometric data, can identify or infer the emotions or intentions of those persons or assign them to specific categories. Such specific categories can relate to aspects such as sex, age, hair colour, eye colour, tattoos, personal traits, ethnic origin, personal preferences and interests. Such information and notifications should be provided in accessible formats for persons with disabilities.

P13 `AIA:art:50:4`

> AIA Article 50 Transparency obligations for providers and deployers of certain AI systems, paragraph 4: Deployers of an AI system that generates or manipulates image, audio or video content constituting a deep fake, shall disclose that the content has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offence. Where the content forms part of an evidently artistic, creative, satirical, fictional or analogous work or programme, the transparency obligations set out in this paragraph are limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work.
> Deployers of an AI system that generates or manipulates text which is published with the purpose of informing the public on matters of public interest shall disclose that the text has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offences or where the AI-generated content has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility for the publication of the content.

## q10: units

**Question:** When does an organisation have to appoint a DPO?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - A data protection officer must be designated where the processing is carried out by a public authority or body, except courts acting in their judicial capacity. (`GDPR:art:37:1`)
  - A data protection officer must be designated where the core activities of the controller or processor consist of processing operations that require regular and systematic monitoring of data subjects on a large scale. (`GDPR:art:37:1`)
  - A data protection officer must be designated where the core activities consist of processing special categories of data or data on criminal convictions and offences on a large scale. (`GDPR:art:37:1`)
  - In other cases designation is voluntary unless Union or Member State law requires it. (`GDPR:art:37:4`)
- reference answer: A data protection officer must be appointed when the processing is carried out by a public authority or body (except courts acting judicially), when the core activities require regular and systematic monitoring of data subjects on a large scale, or when they consist of large-scale processing of special categories of data or criminal conviction data. In other cases it is voluntary unless Union or Member State law requires it.
- second annotator's reason: Passage P10 states the conditions under which a data protection officer (DPO) must be appointed, including when processing is carried out by a public authority, when core activities involve regular and systematic monitoring of data subjects on a large scale, or when core activities involve processing special categories of data on a large scale. Passage P8 provides additional context on the role of a DPO and the criteria for their expertise, but it does not directly answer the question. Passage P13 mentions optional or legally required DPO designation in other cases, but it does not specify the conditions for mandatory appointment.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:60:5` | none | no |
| P2 | `GDPR:art:53:1` | none | no |
| P3 | `MDR:anx:VII:s1:p1` | none | no |
| P4 | `MDR:art:35:1` | none | no |
| P5 | `GDPR:art:54:1` | none | no |
| P6 | `GDPR:art:68:4` | none | no |
| P7 | `GDPR:art:37:2` | none | no |
| P8 | `GDPR:rct:97` | acceptable instead of GDPR:art:37:1 | yes |
| P9 | `AIA:rct:153` | none | no |
| P10 | `GDPR:art:37:1` | gold | yes |
| P11 | `MDR:art:42:9` | none | no |
| P12 | `MDR:art:42:6` | none | no |
| P13 | `GDPR:art:37:4` | gold | no |
| P14 | `MDR:anx:VII:s2:p2` | none | no |

P8 `GDPR:rct:97`

> GDPR Recital 97: Where the processing is carried out by a public authority, except for courts or independent judicial authorities when acting in their judicial capacity, where, in the private sector, processing is carried out by a controller whose core activities consist of processing operations that require regular and systematic monitoring of the data subjects on a large scale, or where the core activities of the controller or the processor consist of processing on a large scale of special categories of personal data and data relating to criminal convictions and offences, a person with expert knowledge of data protection law and practices should assist the controller or processor to monitor internal compliance with this Regulation. In the private sector, the core activities of a controller relate to its primary activities and do not relate to the processing of personal data as ancillary activities. The necessary level of expert knowledge should be determined in particular according to the data processing operations carried out and the protection required for the personal data processed by the controller or the processor. Such data protection officers, whether or not they are an employee of the controller, should be in a position to perform their duties and tasks in an independent manner.

P10 `GDPR:art:37:1`

> GDPR Article 37 Designation of the data protection officer, paragraph 1: The controller and the processor shall designate a data protection officer in any case where:
> (a) the processing is carried out by a public authority or body, except for courts acting in their judicial capacity;
> (b) the core activities of the controller or the processor consist of processing operations which, by virtue of their nature, their scope and/or their purposes, require regular and systematic monitoring of data subjects on a large scale; or
> (c) the core activities of the controller or the processor consist of processing on a large scale of special categories of data pursuant to Article 9 and personal data relating to criminal convictions and offences referred to in Article 10.

P13 `GDPR:art:37:4`

> GDPR Article 37 Designation of the data protection officer, paragraph 4: In cases other than those referred to in paragraph 1, the controller or processor or associations and other bodies representing categories of controllers or processors may or, where required by Union or Member State law shall, designate a data protection officer. The data protection officer may act for such associations and other bodies representing controllers or processors.

## q12: units

**Question:** Who has to give a medical device its UDI, and when?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Before placing a device other than a custom-made device on the market, the manufacturer must assign a UDI to the device and to all higher levels of packaging, created according to the rules of an issuing entity designated by the Commission. (`MDR:art:27:3`)
- reference answer: The manufacturer, before placing the device on the market: it assigns a UDI, created according to the rules of a Commission-designated issuing entity, to the device and all higher levels of packaging (custom-made devices excepted).
- second annotator's reason: P5 states that the manufacturer must assign a UDI to a device before placing it on the market, and P3 adds that the UDI should be assigned to the device itself or its packaging, with higher levels of packaging having their own UDI. P7 specifies that the manufacturer must assign a Basic UDI-DI to the device before placing it on the market and provide it to the UDI database.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:27:1` | none | no |
| P2 | `MDR:art:18:1` | none | no |
| P3 | `MDR:anx:VI:s19:p1` | none | yes |
| P4 | `MDR:anx:VI:s7` | none | no |
| P5 | `MDR:art:27:3` | gold | yes |
| P6 | `MDR:art:27:12` | none | no |
| P7 | `MDR:art:29:1` | none | yes |
| P8 | `MDR:anx:VI:s4:p1` | none | no |
| P9 | `MDR:art:27:8` | none | no |
| P10 | `MDR:art:27:5` | none | no |
| P11 | `MDR:art:1:7` | none | no |
| P12 | `MDR:rct:97` | none | no |
| P13 | `MDR:art:27:9` | none | no |
| P14 | `MDR:anx:VI:s20:p2` | none | no |

P3 `MDR:anx:VI:s19:p1`

> MDR Annex VI INFORMATION TO BE SUBMITTED UPON THE REGISTRATION OF DEVICES AND ECONOMIC OPERATORS IN ACCORDANCE WITH ARTICLES 29(4) AND 31, CORE DATA ELEMENTS TO BE PROVIDED TO THE UDI DATABASE TOGETHER WITH THE UDI-DI IN ACCORDANCE WITH ARTICLES 28 AND 29, AND THE UDI SYSTEM, 3. The UDI: 3.1. A UDI shall be assigned to the device itself or its packaging. Higher levels of packaging shall have their own UDI.
> 3.2. Shipping containers shall be exempted from the requirement in Section 3.1. By way of example, a UDI shall not be required on a logistics unit; where a healthcare provider orders multiple devices using the UDI or model number of individual devices and the manufacturer places those devices in a container for shipping or to protect the individually packaged devices, the container (logistics unit) shall not be subject to UDI requirements.
> 3.3. The UDI shall contain two parts: a UDI-DI and a UDI-PI.
> 3.4. The UDI-DI shall be unique at each level of device packaging.
> 3.5. If a lot number, serial number, software identification or expiry date appears on the label, it shall be part of the UDI-PI. If there is also a manufacturing date on the label, it does not need to be included in the UDI-PI. If there is only a manufacturing date on the label, this shall be used as the UDI-PI.
> 3.6. Each component that is considered to be a device and is commercially available on its own shall be assigned a separate UDI unless the components are part of a configurable device that is marked with its own UDI.
> 3.7. Systems and procedure packs as referred to in Article 22 shall be assigned and bear their own UDI.
> 3.8. The manufacturer shall assign the UDI to a device following the relevant coding standard.
> 3.9. A new UDI-DI shall be required whenever there is a change that could lead to misidentification of the device and/or ambiguity in its traceability; in particular, any change of one of the following UDI database data elements shall require a new UDI-DI:
> (a) name or trade name,
> (b) device version or model,
> (c) labelled as single use,
> (d) packaged sterile,
> (e) need for sterilization before use,

P5 `MDR:art:27:3`

> MDR Article 27 Unique Device Identification system, paragraph 3: Before placing a device, other than a custom-made device, on the market, the manufacturer shall assign to the device and, if applicable, to all higher levels of packaging, a UDI created in compliance with the rules of the issuing entity designated by the Commission in accordance with paragraph 2.
> Before a device, other than a custom-made or investigational device, is placed on the market the manufacturer shall ensure that the information referred to in Part B of Annex VI of the device in question are correctly submitted and transferred to the UDI database referred to in Article 28.

P7 `MDR:art:29:1`

> MDR Article 29 Registration of devices, paragraph 1: Before placing a device, other than a custom-made device, on the market, the manufacturer shall, in accordance with the rules of the issuing entity referred to in Article 27(2), assign a Basic UDI-DI as defined in Part C of Annex VI to the device and shall provide it to the UDI database together with the other core data elements referred to in Part B of Annex VI related to that device.

## q14: units

**Question:** How long is a notified body's certificate for a medical device valid?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - A certificate is valid for the period it indicates, which may not exceed five years. (`MDR:art:56:2`)
  - On the manufacturer's application, its validity may be extended for further periods of at most five years each, based on a re-assessment under the applicable conformity assessment procedures. (`MDR:art:56:2`)
- reference answer: For the period stated on it, at most five years. On the manufacturer's application it can be extended for further periods of at most five years each, after a re-assessment.
- second annotator's reason: P3 states that certificates are valid for the period they indicate, which shall not exceed five years. P14 states that the notified body shall issue a certificate for a period of validity not exceeding five years. P1 states that certificates issued by notified bodies in accordance with Directives 90/385/EEC and 93/42/EEC from 25 May 2017 shall remain valid until the end of the period indicated on the certificate, which shall not exceed five years from its issuance.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:120:2` | none | yes |
| P2 | `MDR:anx:XII:s1` | none | no |
| P3 | `MDR:art:56:2` | gold | yes |
| P4 | `MDR:anx:VII:s9:p1` | none | no |
| P5 | `MDR:art:46:8` | none | no |
| P6 | `MDR:art:46:3` | none | no |
| P7 | `MDR:art:95:2` | none | no |
| P8 | `AIA:art:36:3` | none | no |
| P9 | `MDR:anx:XII:s2` | none | no |
| P10 | `AIA:art:36:8` | none | no |
| P11 | `MDR:art:46:9` | none | no |
| P12 | `MDR:anx:VII:s8:p1` | none | no |
| P13 | `AIA:art:36:9` | none | no |
| P14 | `MDR:anx:VII:s27` | none | yes |

P1 `MDR:art:120:2`

> MDR Article 120 Transitional provisions, paragraph 2: Certificates issued by notified bodies in accordance with Directives 90/385/EEC and 93/42/EEC prior to 25 May 2017 shall remain valid until the end of the period indicated on the certificate, except for certificates issued in accordance with Annex 4 to Directive 90/385/EEC or Annex IV to Directive 93/42/EEC which shall become void at the latest on 27 May 2022.
> Certificates issued by notified bodies in accordance with Directives 90/385/EEC and 93/42/EEC from 25 May 2017 shall remain valid until the end of the period indicated on the certificate, which shall not exceed five years from its issuance. They shall however become void at the latest on 27 May 2024.

P3 `MDR:art:56:2`

> MDR Article 56 Certificates of conformity, paragraph 2: The certificates shall be valid for the period they indicate, which shall not exceed five years. On application by the manufacturer, the validity of the certificate may be extended for further periods, each not exceeding five years, based on a re-assessment in accordance with the applicable conformity assessment procedures. Any supplement to a certificate shall remain valid as long as the certificate which it supplements is valid.

P14 `MDR:anx:VII:s27`

> MDR Annex VII REQUIREMENTS TO BE MET BY NOTIFIED BODIES, 4.8. Decisions and Certifications: The notified body shall have documented procedures for decision-making including as regards the allocation of responsibilities for the issuance, suspension, restriction and withdrawal of certificates. Those procedures shall include the notification requirements laid down in Chapter V of this Regulation. The procedures shall allow the notified body in question to:
> — decide, based on the assessment documentation and additional information available, whether the requirements of this Regulation are fulfilled,
> — decide, based on the results of its assessment of the clinical evaluation and risk management, whether the post-market surveillance plan, including the PMCF plan, is adequate,
> — decide on specific milestones for further review by the notified body of the up to date clinical evaluation,
> — decide whether specific conditions or provisions need to be defined for the certification,
> — decide, based on the novelty, risk classification, clinical evaluation and conclusions from the risk analysis of the device, on a period of certification not exceeding five years,
> — clearly document decision making and approval steps including approval by signature of the members of personnel responsible,
> — clearly document responsibilities and mechanisms for communication of decisions, in particular, where the final signatory of a certificate differs from the decision maker or decision makers or does not fulfil the requirements laid down in Section 3.2.7,
> — issue a certificate or certificates in accordance with the minimum requirements laid down in Annex XII for a period of validity not exceeding five years and shall indicate whether there are specific conditions or limitations associated with the certification,
> — issue a certificate or certificates for the applicant alone and shall not issue certificates covering multiple entities, and
> — ensure that the manufacturer is notified of the outcome of the assessment and the resultant decision and that they are entered into the electronic system referred to in Article 57.

## q16: units

**Question:** How do I find out whether my AI system counts as high-risk, and which use cases are on the list?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - An AI system is high-risk if it is a product, or a safety component of a product, covered by the Union harmonisation legislation of Annex I and that product must undergo a third-party conformity assessment. (`AIA:art:6:1`)
  - AI systems listed in Annex III are also high-risk. (`AIA:art:6:2`)
  - An Annex III system is not high-risk if it poses no significant risk of harm, because it only performs a narrow procedural task, improves the result of a completed human activity, detects decision patterns without replacing or influencing human assessment without proper review, or performs a preparatory task; it is always high-risk if it profiles natural persons. (`AIA:art:6:3`)
  - A provider who considers an Annex III system not high-risk must document that assessment before placing it on the market and register the system. (`AIA:art:6:4`)
  - Annex III covers biometrics (remote biometric identification, biometric categorisation by sensitive attributes, emotion recognition), safety components of critical infrastructure, education and vocational training (admission, evaluating learning outcomes, assessing education level, monitoring tests), and employment (recruitment and selection, decisions on work relationships, task allocation and monitoring). (`AIA:anx:III:p1`)
  - Annex III also covers access to essential public and private services (eligibility for public benefits, creditworthiness and credit scoring, life and health insurance pricing, emergency call triage) and law enforcement uses such as victim risk assessment, polygraphs, evidence reliability and re-offending risk. (`AIA:anx:III:p2`)
  - Annex III also covers law enforcement profiling, migration, asylum and border control (polygraphs, risk assessment, examining applications, identifying persons) and the administration of justice and democratic processes (assisting judicial authorities, influencing elections or voting). (`AIA:anx:III:p3`)
- reference answer: Your AI system is high-risk if it is a product or safety component covered by the Annex I legislation that needs third-party conformity assessment, or if it falls under Annex III, unless it poses no significant risk because it only performs a narrow procedural task, improves a completed human activity, detects decision patterns without replacing human review, or performs a preparatory task (profiling systems are always high-risk); a provider relying on this exception must document its assessment and register the system. Annex III lists biometrics, critical infrastructure, education and vocational training, employment and workers' management, access to essential public and private services (benefits, credit scoring, life and health insurance, emergency triage), law enforcement, migration, asylum and border control, and the administration of justice and democratic processes.
- second annotator's reason: P1, P5, P7, P11, P12 and P13 state the classification rules and list the use cases. P2, P3, P4, P6, P8, P9, P10 and P14 give background or refer to other provisions.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:6:2` | gold | yes |
| P2 | `AIA:rct:53:p2` | acceptable instead of AIA:art:6:4 | no |
| P3 | `AIA:rct:50` | acceptable instead of AIA:art:6:1 | no |
| P4 | `AIA:art:6:4` | gold | no |
| P5 | `AIA:anx:III:p2` | gold | yes |
| P6 | `AIA:rct:93` | none | no |
| P7 | `AIA:art:6:1` | gold | yes |
| P8 | `AIA:rct:131:p1` | none | no |
| P9 | `AIA:rct:65` | none | no |
| P10 | `AIA:rct:52` | acceptable instead of AIA:art:6:2 | no |
| P11 | `AIA:art:6:3` | gold | yes |
| P12 | `AIA:anx:III:p1` | gold | yes |
| P13 | `AIA:anx:III:p3` | gold | yes |
| P14 | `AIA:art:80:1` | none | no |

P1 `AIA:art:6:2`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 2: In addition to the high-risk AI systems referred to in paragraph 1, AI systems referred to in Annex III shall be considered to be high-risk.

P2 `AIA:rct:53:p2`

> AIA Recital 53: The fourth condition should be that the AI system is intended to perform a task that is only preparatory to an assessment relevant for the purposes of the AI systems listed in an annex to this Regulation, thus making the possible impact of the output of the system very low in terms of representing a risk for the assessment to follow. That condition covers, inter alia, smart solutions for file handling, which include various functions from indexing, searching, text and speech processing or linking data to other data sources, or AI systems used for translation of initial documents. In any case, AI systems used in high-risk use-cases listed in an annex to this Regulation should be considered to pose significant risks of harm to the health, safety or fundamental rights if the AI system implies profiling within the meaning of Article 4, point (4) of Regulation (EU) 2016/679 or Article 3, point (4) of Directive (EU) 2016/680 or Article 3, point (5) of Regulation (EU) 2018/1725. To ensure traceability and transparency, a provider who considers that an AI system is not high-risk on the basis of the conditions referred to above should draw up documentation of the assessment before that system is placed on the market or put into service and should provide that documentation to national competent authorities upon request. Such a provider should be obliged to register the AI system in the EU database established under this Regulation. With a view to providing further guidance for the practical implementation of the conditions under which the AI systems listed in an annex to this Regulation are, on an exceptional basis, non-high-risk, the Commission should, after consulting the Board, provide guidelines specifying that practical implementation, completed by a comprehensive list of practical examples of use cases of AI systems that are high-risk and use cases that are not.

P3 `AIA:rct:50`

> AIA Recital 50: As regards AI systems that are safety components of products, or which are themselves products, falling within the scope of certain Union harmonisation legislation listed in an annex to this Regulation, it is appropriate to classify them as high-risk under this Regulation if the product concerned undergoes the conformity assessment procedure with a third-party conformity assessment body pursuant to that relevant Union harmonisation legislation. In particular, such products are machinery, toys, lifts, equipment and protective systems intended for use in potentially explosive atmospheres, radio equipment, pressure equipment, recreational craft equipment, cableway installations, appliances burning gaseous fuels, medical devices, in vitro diagnostic medical devices, automotive and aviation.

P4 `AIA:art:6:4`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 4: A provider who considers that an AI system referred to in Annex III is not high-risk shall document its assessment before that system is placed on the market or put into service. Such provider shall be subject to the registration obligation set out in Article 49(2). Upon request of national competent authorities, the provider shall provide the documentation of the assessment.

P5 `AIA:anx:III:p2`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (a) AI systems intended to be used by public authorities or on behalf of public authorities to evaluate the eligibility of natural persons for essential public assistance benefits and services, including healthcare services, as well as to grant, reduce, revoke, or reclaim such benefits and services;
> (b) AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score, with the exception of AI systems used for the purpose of detecting financial fraud;
> (c) AI systems intended to be used for risk assessment and pricing in relation to natural persons in the case of life and health insurance;
> (d) AI systems intended to evaluate and classify emergency calls by natural persons or to be used to dispatch, or to establish priority in the dispatching of, emergency first response services, including by police, firefighters and medical aid, as well as of emergency healthcare patient triage systems.
> 6. Law enforcement, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies in support of law enforcement authorities or on their behalf to assess the risk of a natural person becoming the victim of criminal offences;
> (b) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities as polygraphs or similar tools;
> (c) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies, in support of law enforcement authorities to evaluate the reliability of evidence in the course of the investigation or prosecution of criminal offences;
> (d) AI systems intended to be used by law enforcement authorities or on their behalf or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for assessing the risk of a natural person offending or re-offending not solely on the basis of the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680, or to assess personality traits and characteristics or past criminal behaviour of natural persons or groups;

P7 `AIA:art:6:1`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 1: Irrespective of whether an AI system is placed on the market or put into service independently of the products referred to in points (a) and (b), that AI system shall be considered to be high-risk where both of the following conditions are fulfilled:
> (a) the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I;
> (b) the product whose safety component pursuant to point (a) is the AI system, or the AI system itself as a product, is required to undergo a third-party conformity assessment, with a view to the placing on the market or the putting into service of that product pursuant to the Union harmonisation legislation listed in Annex I.

P10 `AIA:rct:52`

> AIA Recital 52: As regards stand-alone AI systems, namely high-risk AI systems other than those that are safety components of products, or that are themselves products, it is appropriate to classify them as high-risk if, in light of their intended purpose, they pose a high risk of harm to the health and safety or the fundamental rights of persons, taking into account both the severity of the possible harm and its probability of occurrence and they are used in a number of specifically pre-defined areas specified in this Regulation. The identification of those systems is based on the same methodology and criteria envisaged also for any future amendments of the list of high-risk AI systems that the Commission should be empowered to adopt, via delegated acts, to take into account the rapid pace of technological development, as well as the potential changes in the use of AI systems.

P11 `AIA:art:6:3`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 3: By derogation from paragraph 2, an AI system referred to in Annex III shall not be considered to be high-risk where it does not pose a significant risk of harm to the health, safety or fundamental rights of natural persons, including by not materially influencing the outcome of decision making.
> The first subparagraph shall apply where any of the following conditions is fulfilled:
> (a) the AI system is intended to perform a narrow procedural task;
> (b) the AI system is intended to improve the result of a previously completed human activity;
> (c) the AI system is intended to detect decision-making patterns or deviations from prior decision-making patterns and is not meant to replace or influence the previously completed human assessment, without proper human review; or
> (d) the AI system is intended to perform a preparatory task to an assessment relevant for the purposes of the use cases listed in Annex III.
> Notwithstanding the first subparagraph, an AI system referred to in Annex III shall always be considered to be high-risk where the AI system performs profiling of natural persons.

P12 `AIA:anx:III:p1`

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

P13 `AIA:anx:III:p3`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (e) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680 in the course of the detection, investigation or prosecution of criminal offences.
> 7. Migration, asylum and border control management, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies as polygraphs or similar tools;
> (b) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies to assess a risk, including a security risk, a risk of irregular migration, or a health risk, posed by a natural person who intends to enter or who has entered into the territory of a Member State;
> (c) AI systems intended to be used by or on behalf of competent public authorities or by Union institutions, bodies, offices or agencies to assist competent public authorities for the examination of applications for asylum, visa or residence permits and for associated complaints with regard to the eligibility of the natural persons applying for a status, including related assessments of the reliability of evidence;
> (d) AI systems intended to be used by or on behalf of competent public authorities, or by Union institutions, bodies, offices or agencies, in the context of migration, asylum or border control management, for the purpose of detecting, recognising or identifying natural persons, with the exception of the verification of travel documents.
> 8. Administration of justice and democratic processes:
> (a) AI systems intended to be used by a judicial authority or on their behalf to assist a judicial authority in researching and interpreting facts and the law and in applying the law to a concrete set of facts, or to be used in a similar way in alternative dispute resolution;
> (b) AI systems intended to be used for influencing the outcome of an election or referendum or the voting behaviour of natural persons in the exercise of their vote in elections or referenda. This does not include AI systems to the output of which natural persons are not directly exposed, such as tools used to organise, optimise or structure political campaigns from an administrative or logistical point of view.

## q18: units

**Question:** What must a company tell me about how it uses my data, both when it collects the data from me and when it gets it from someone else?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - When collecting data from you, the controller must give its identity and contact details (and its representative's), the DPO's contact details, the purposes and legal basis of the processing, the legitimate interests where relied on, the recipients, and any intended transfer to a third country with the adequacy decision or safeguards. (`GDPR:art:13:1`)
  - It must also give the storage period or its criteria, your rights of access, rectification, erasure, restriction, objection and portability, the right to withdraw consent, the right to complain to a supervisory authority, whether providing the data is required and the consequences of not doing so, and any automated decision-making with meaningful information about its logic and consequences. (`GDPR:art:13:2`)
  - When the data come from someone else, the controller must give the same identity, DPO, purposes and legal basis, recipients and transfer information, plus the categories of personal data concerned. (`GDPR:art:14:1`)
  - It must also give the storage period, the legitimate interests where relied on, your rights, the right to withdraw consent, the right to complain, the source of the data and whether it came from publicly accessible sources, and any automated decision-making. (`GDPR:art:14:2`)
- reference answer: When it collects data from you, the company must tell you who it is and how to contact it and its DPO, the purposes and legal basis (including any legitimate interests), the recipients and any transfers outside the EU with their safeguards, how long the data are kept, your rights (access, rectification, erasure, restriction, objection, portability, withdrawing consent, complaining to a supervisory authority), whether you must provide the data and the consequences if you do not, and any automated decision-making with its logic. When it gets the data from someone else it must give you the same information, except whether providing the data is required, plus the categories of data concerned and the source of the data, including whether it came from publicly accessible sources.
- second annotator's reason: P3, P7, P13, and P14 together provide a complete answer to the question. P3 and P7 detail the information a company must provide when collecting data directly from the data subject and when obtaining it from another source, respectively. P13 and P14 specify additional information required for fair and transparent processing, including the timing of when this information should be provided.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:15:1` | none | no |
| P2 | `GDPR:art:13:2` | gold | no |
| P3 | `GDPR:art:13:1` | gold | yes |
| P4 | `GDPR:art:15:2` | none | no |
| P5 | `GDPR:art:13:3` | none | no |
| P6 | `GDPR:rct:61` | none | no |
| P7 | `GDPR:art:14:1` | gold | yes |
| P8 | `GDPR:art:15:3` | none | no |
| P9 | `GDPR:art:14:4` | none | no |
| P10 | `GDPR:art:14:5` | none | no |
| P11 | `GDPR:art:13:4` | none | no |
| P12 | `GDPR:art:46:1` | none | no |
| P13 | `GDPR:art:14:2` | gold | yes |
| P14 | `GDPR:art:14:3` | none | yes |

P2 `GDPR:art:13:2`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 2: In addition to the information referred to in paragraph 1, the controller shall, at the time when personal data are obtained, provide the data subject with the following further information necessary to ensure fair and transparent processing:
> (a) the period for which the personal data will be stored, or if that is not possible, the criteria used to determine that period;
> (b) the existence of the right to request from the controller access to and rectification or erasure of personal data or restriction of processing concerning the data subject or to object to processing as well as the right to data portability;
> (c) where the processing is based on point (a) of Article 6(1) or point (a) of Article 9(2), the existence of the right to withdraw consent at any time, without affecting the lawfulness of processing based on consent before its withdrawal;
> (d) the right to lodge a complaint with a supervisory authority;
> (e) whether the provision of personal data is a statutory or contractual requirement, or a requirement necessary to enter into a contract, as well as whether the data subject is obliged to provide the personal data and of the possible consequences of failure to provide such data;
> (f) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

P3 `GDPR:art:13:1`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 1: Where personal data relating to a data subject are collected from the data subject, the controller shall, at the time when personal data are obtained, provide the data subject with all of the following information:
> (a) the identity and the contact details of the controller and, where applicable, of the controller's representative;
> (b) the contact details of the data protection officer, where applicable;
> (c) the purposes of the processing for which the personal data are intended as well as the legal basis for the processing;
> (d) where the processing is based on point (f) of Article 6(1), the legitimate interests pursued by the controller or by a third party;
> (e) the recipients or categories of recipients of the personal data, if any;
> (f) where applicable, the fact that the controller intends to transfer personal data to a third country or international organisation and the existence or absence of an adequacy decision by the Commission, or in the case of transfers referred to in Article 46 or 47, or the second subparagraph of Article 49(1), reference to the appropriate or suitable safeguards and the means by which to obtain a copy of them or where they have been made available.

P7 `GDPR:art:14:1`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 1: Where personal data have not been obtained from the data subject, the controller shall provide the data subject with the following information:
> (a) the identity and the contact details of the controller and, where applicable, of the controller's representative;
> (b) the contact details of the data protection officer, where applicable;
> (c) the purposes of the processing for which the personal data are intended as well as the legal basis for the processing;
> (d) the categories of personal data concerned;
> (e) the recipients or categories of recipients of the personal data, if any;
> (f) where applicable, that the controller intends to transfer personal data to a recipient in a third country or international organisation and the existence or absence of an adequacy decision by the Commission, or in the case of transfers referred to in Article 46 or 47, or the second subparagraph of Article 49(1), reference to the appropriate or suitable safeguards and the means to obtain a copy of them or where they have been made available.

P13 `GDPR:art:14:2`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 2: In addition to the information referred to in paragraph 1, the controller shall provide the data subject with the following information necessary to ensure fair and transparent processing in respect of the data subject:
> (a) the period for which the personal data will be stored, or if that is not possible, the criteria used to determine that period;
> (b) where the processing is based on point (f) of Article 6(1), the legitimate interests pursued by the controller or by a third party;
> (c) the existence of the right to request from the controller access to and rectification or erasure of personal data or restriction of processing concerning the data subject and to object to processing as well as the right to data portability;
> (d) where processing is based on point (a) of Article 6(1) or point (a) of Article 9(2), the existence of the right to withdraw consent at any time, without affecting the lawfulness of processing based on consent before its withdrawal;
> (e) the right to lodge a complaint with a supervisory authority;
> (f) from which source the personal data originate, and if applicable, whether it came from publicly accessible sources;
> (g) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

P14 `GDPR:art:14:3`

> GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 3: The controller shall provide the information referred to in paragraphs 1 and 2:
> (a) within a reasonable period after obtaining the personal data, but at the latest within one month, having regard to the specific circumstances in which the personal data are processed;
> (b) if the personal data are to be used for communication with the data subject, at the latest at the time of the first communication to that data subject; or
> (c) if a disclosure to another recipient is envisaged, at the latest when the personal data are first disclosed.

## q20: units

**Question:** When do I have to assess the risks of a processing operation before starting it, and when do I have to ask the regulator first?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Before processing, the controller must carry out a data protection impact assessment where a type of processing, in particular using new technologies, is likely to result in a high risk to the rights and freedoms of natural persons. (`GDPR:art:35:1`)
  - An impact assessment is required in particular for systematic and extensive automated evaluation of personal aspects, including profiling, on which decisions with legal or similarly significant effects are based; large-scale processing of special categories of data or criminal conviction data; and systematic monitoring of a publicly accessible area on a large scale. (`GDPR:art:35:3`)
  - The controller must consult the supervisory authority before processing where the impact assessment indicates that the processing would result in a high risk in the absence of measures taken by the controller to mitigate it. (`GDPR:art:36:1`)
- reference answer: You must carry out a data protection impact assessment before processing that is likely to result in a high risk to people's rights and freedoms, in particular systematic and extensive automated evaluation (including profiling) with legal or similarly significant effects, large-scale processing of special categories or criminal data, and large-scale systematic monitoring of publicly accessible areas. You must consult the supervisory authority before processing where the assessment shows that the processing would result in a high risk in the absence of measures you take to mitigate it.
- second annotator's reason: P7 and P12 state that a data protection impact assessment must be carried out before processing if the processing is likely to result in a high risk to the rights and freedoms of natural persons. P12 adds that the regulator must be consulted before processing if the assessment indicates that the processing would result in a high risk in the absence of measures taken by the controller to mitigate the risk.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:91` | acceptable instead of GDPR:art:35:3 | no |
| P2 | `GDPR:art:18:3` | none | no |
| P3 | `GDPR:rct:83` | none | no |
| P4 | `GDPR:art:35:10` | none | no |
| P5 | `GDPR:rct:84` | none | no |
| P6 | `GDPR:art:24:1` | none | no |
| P7 | `GDPR:art:35:1` | gold | yes |
| P8 | `MDR:art:99:2` | none | no |
| P9 | `GDPR:art:35:11` | none | no |
| P10 | `GDPR:art:32:2` | none | no |
| P11 | `GDPR:rct:90` | acceptable instead of GDPR:art:35:1 | no |
| P12 | `GDPR:art:36:1` | gold | yes |
| P13 | `GDPR:art:35:3` | gold | no |
| P14 | `GDPR:rct:94` | acceptable instead of GDPR:art:36:1 | no |

P1 `GDPR:rct:91`

> GDPR Recital 91: This should in particular apply to large-scale processing operations which aim to process a considerable amount of personal data at regional, national or supranational level and which could affect a large number of data subjects and which are likely to result in a high risk, for example, on account of their sensitivity, where in accordance with the achieved state of technological knowledge a new technology is used on a large scale as well as to other processing operations which result in a high risk to the rights and freedoms of data subjects, in particular where those operations render it more difficult for data subjects to exercise their rights. A data protection impact assessment should also be made where personal data are processed for taking decisions regarding specific natural persons following any systematic and extensive evaluation of personal aspects relating to natural persons based on profiling those data or following the processing of special categories of personal data, biometric data, or data on criminal convictions and offences or related security measures. A data protection impact assessment is equally required for monitoring publicly accessible areas on a large scale, especially when using optic-electronic devices or for any other operations where the competent supervisory authority considers that the processing is likely to result in a high risk to the rights and freedoms of data subjects, in particular because they prevent data subjects from exercising a right or using a service or a contract, or because they are carried out systematically on a large scale. The processing of personal data should not be considered to be on a large scale if the processing concerns personal data from patients or clients by an individual physician, other health care professional or lawyer. In such cases, a data protection impact assessment should not be mandatory.

P7 `GDPR:art:35:1`

> GDPR Article 35 Data protection impact assessment, paragraph 1: Where a type of processing in particular using new technologies, and taking into account the nature, scope, context and purposes of the processing, is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall, prior to the processing, carry out an assessment of the impact of the envisaged processing operations on the protection of personal data. A single assessment may address a set of similar processing operations that present similar high risks.

P11 `GDPR:rct:90`

> GDPR Recital 90: In such cases, a data protection impact assessment should be carried out by the controller prior to the processing in order to assess the particular likelihood and severity of the high risk, taking into account the nature, scope, context and purposes of the processing and the sources of the risk. That impact assessment should include, in particular, the measures, safeguards and mechanisms envisaged for mitigating that risk, ensuring the protection of personal data and demonstrating compliance with this Regulation.

P12 `GDPR:art:36:1`

> GDPR Article 36 Prior consultation, paragraph 1: The controller shall consult the supervisory authority prior to processing where a data protection impact assessment under Article 35 indicates that the processing would result in a high risk in the absence of measures taken by the controller to mitigate the risk.

P13 `GDPR:art:35:3`

> GDPR Article 35 Data protection impact assessment, paragraph 3: A data protection impact assessment referred to in paragraph 1 shall in particular be required in the case of:
> (a) a systematic and extensive evaluation of personal aspects relating to natural persons which is based on automated processing, including profiling, and on which decisions are based that produce legal effects concerning the natural person or similarly significantly affect the natural person;
> (b) processing on a large scale of special categories of data referred to in Article 9(1), or of personal data relating to criminal convictions and offences referred to in Article 10; or
> (c) a systematic monitoring of a publicly accessible area on a large scale.

P14 `GDPR:rct:94`

> GDPR Recital 94: Where a data protection impact assessment indicates that the processing would, in the absence of safeguards, security measures and mechanisms to mitigate the risk, result in a high risk to the rights and freedoms of natural persons and the controller is of the opinion that the risk cannot be mitigated by reasonable means in terms of available technologies and costs of implementation, the supervisory authority should be consulted prior to the start of processing activities. Such high risk is likely to result from certain types of processing and the extent and frequency of processing, which may result also in a realisation of damage or interference with the rights and freedoms of the natural person. The supervisory authority should respond to the request for consultation within a specified period. However, the absence of a reaction of the supervisory authority within that period should be without prejudice to any intervention of the supervisory authority in accordance with its tasks and powers laid down in this Regulation, including the power to prohibit processing operations. As part of that consultation process, the outcome of a data protection impact assessment carried out with regard to the processing at issue may be submitted to the supervisory authority, in particular the measures envisaged to mitigate the risk to the rights and freedoms of natural persons.

## q22: units

**Question:** What do importers and distributors of medical devices need to check before selling a device?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Before placing a device on the market, importers must verify that it is CE marked and has an EU declaration of conformity, that a manufacturer is identified and has designated an authorised representative, that it is labelled and accompanied by the instructions for use, and that a UDI has been assigned where applicable. (`MDR:art:13:2`)
  - An importer that believes a device does not conform must not place it on the market until it conforms and must inform the manufacturer and authorised representative, and also the competent authority if the device presents a serious risk or is falsified. (`MDR:art:13:2`)
  - Importers must verify that the device is registered in the electronic system and add their own details to the registration. (`MDR:art:13:4`)
  - Before making a device available, distributors must verify that it is CE marked with an EU declaration of conformity, accompanied by the manufacturer's information, that for imported devices the importer has indicated its details, and that a UDI has been assigned where applicable; they may use a representative sampling method for some of these checks. (`MDR:art:14:2`)
  - A distributor that believes a device does not conform must not make it available until it conforms and must inform the manufacturer, authorised representative and importer, and also the competent authority if the device presents a serious risk or is falsified. (`MDR:art:14:2`)
- reference answer: Importers must check that the device is CE marked with an EU declaration of conformity, that the manufacturer is identified and has an authorised representative, that labelling and instructions for use are present, that a UDI is assigned where applicable, and that the device is registered in the electronic system (adding their own details). Distributors must check the CE marking and declaration of conformity, the manufacturer's information, the importer's details for imported devices and the UDI where applicable, and may use representative sampling. Both must hold back a device they believe does not conform, inform the manufacturer, authorised representative (and, for distributors, the importer), and also the competent authority if it presents a serious risk or is falsified.
- second annotator's reason: P1 and P14 state the checks that importers and distributors must perform before selling a device. P1 lists the checks for importers, while P14 lists the checks for distributors. Together, they provide a complete answer to the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:13:2` | gold | yes |
| P2 | `MDR:art:13:7` | none | no |
| P3 | `MDR:art:14:1` | none | no |
| P4 | `MDR:art:14:4` | none | no |
| P5 | `MDR:art:13:4` | gold | no |
| P6 | `MDR:art:25:1` | none | no |
| P7 | `MDR:art:14:3` | none | no |
| P8 | `MDR:art:13:6` | none | no |
| P9 | `MDR:art:14:6` | none | no |
| P10 | `MDR:art:16:3` | none | no |
| P11 | `MDR:art:13:8` | none | no |
| P12 | `MDR:art:16:4` | none | no |
| P13 | `MDR:art:14:5` | none | no |
| P14 | `MDR:art:14:2` | gold | yes |

P1 `MDR:art:13:2`

> MDR Article 13 General obligations of importers, paragraph 2: In order to place a device on the market, importers shall verify that:
> (a) the device has been CE marked and that the EU declaration of conformity of the device has been drawn up;
> (b) a manufacturer is identified and that an authorised representative in accordance with Article 11 has been designated by the manufacturer;
> (c) the device is labelled in accordance with this Regulation and accompanied by the required instructions for use;
> (d) where applicable, a UDI has been assigned by the manufacturer in accordance with Article 27.
> Where an importer considers or has reason to believe that a device is not in conformity with the requirements of this Regulation, it shall not place the device on the market until it has been brought into conformity and shall inform the manufacturer and the manufacturer's authorised representative. Where the importer considers or has reason to believe that the device presents a serious risk or is a falsified device, it shall also inform the competent authority of the Member State in which the importer is established.

P5 `MDR:art:13:4`

> MDR Article 13 General obligations of importers, paragraph 4: Importers shall verify that the device is registered in the electronic system in accordance with Article 29. Importers shall add their details to the registration in accordance with Article 31.

P14 `MDR:art:14:2`

> MDR Article 14 General obligations of distributors, paragraph 2: Before making a device available on the market, distributors shall verify that all of the following requirements are met:
> (a) the device has been CE marked and that the EU declaration of conformity of the device has been drawn up;
> (b) the device is accompanied by the information to be supplied by the manufacturer in accordance with Article 10(11);
> (c) for imported devices, the importer has complied with the requirements set out in Article 13(3);
> (d) that, where applicable, a UDI has been assigned by the manufacturer.
> In order to meet the requirements referred to in points (a), (b) and (d) of the first subparagraph the distributor may apply a sampling method that is representative of the devices supplied by that distributor.
> Where a distributor considers or has reason to believe that a device is not in conformity with the requirements of this Regulation, it shall not make the device available on the market until it has been brought into conformity, and shall inform the manufacturer and, where applicable, the manufacturer's authorised representative, and the importer. Where the distributor considers or has reason to believe that the device presents a serious risk or is a falsified device, it shall also inform the competent authority of the Member State in which it is established.

## q24: units

**Question:** Can a provider use sensitive personal data such as ethnic origin to check its AI system for bias, given that the GDPR restricts such data?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the GDPR, processing personal data revealing racial or ethnic origin and the other special categories is prohibited. (`GDPR:art:9:1`)
  - The prohibition does not apply where an exception of Article 9(2) applies, such as explicit consent or processing necessary for reasons of substantial public interest on the basis of Union or Member State law with suitable safeguards. (`GDPR:art:9:2:p1`)
  - Under the AI Act, providers of high-risk AI systems may exceptionally process special categories of personal data to the extent strictly necessary for bias detection and correction, subject to appropriate safeguards and in addition to the GDPR. (`AIA:art:10:5`)
  - All of these conditions must be met: the bias cannot be detected and corrected with other data, including synthetic or anonymised data; re-use is technically limited and state-of-the-art security and privacy measures such as pseudonymisation apply; access is strictly controlled and documented; the data are not transmitted to or accessed by other parties; they are deleted once the bias is corrected or the retention period ends; and the records of processing explain why the processing was strictly necessary. (`AIA:art:10:5`)
- reference answer: Yes, but only exceptionally. The GDPR prohibits processing data revealing ethnic origin unless an Article 9(2) exception applies, and Article 10(5) of the AI Act allows providers of high-risk AI systems to process such data to the extent strictly necessary for bias detection and correction, with appropriate safeguards and in addition to the GDPR. The conditions are that other data, including synthetic or anonymised data, would not work; re-use is limited and state-of-the-art security such as pseudonymisation applies; access is strictly controlled; the data are not shared with other parties; they are deleted once the bias is corrected or the retention period ends; and the records of processing explain why the processing was strictly necessary.
- second annotator's reason: P8 states that providers of high-risk AI systems may process special categories of personal data, including ethnic origin, for bias detection and correction under specific conditions. P12 supports this by stating that providers can process such data for bias detection as a matter of substantial public interest. P4 prohibits processing of special categories of personal data, but P10 provides exceptions, including when necessary for reasons of substantial public interest. P2 defines ethnic origin as a special category of personal data.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:54` | none | no |
| P2 | `GDPR:rct:51` | acceptable instead of GDPR:art:9:1 | yes |
| P3 | `AIA:rct:159` | none | no |
| P4 | `GDPR:art:9:1` | gold | yes |
| P5 | `AIA:rct:63` | none | no |
| P6 | `AIA:rct:67` | none | no |
| P7 | `GDPR:rct:71:p1` | none | no |
| P8 | `AIA:art:10:5` | gold | yes |
| P9 | `GDPR:rct:75` | none | no |
| P10 | `GDPR:art:9:2:p1` | gold | yes |
| P11 | `AIA:rct:132` | none | no |
| P12 | `AIA:rct:70` | none | yes |
| P13 | `GDPR:rct:71:p2` | none | no |
| P14 | `AIA:rct:69` | none | no |

P2 `GDPR:rct:51`

> GDPR Recital 51: Personal data which are, by their nature, particularly sensitive in relation to fundamental rights and freedoms merit specific protection as the context of their processing could create significant risks to the fundamental rights and freedoms. Those personal data should include personal data revealing racial or ethnic origin, whereby the use of the term ‘racial origin’ in this Regulation does not imply an acceptance by the Union of theories which attempt to determine the existence of separate human races. The processing of photographs should not systematically be considered to be processing of special categories of personal data as they are covered by the definition of biometric data only when processed through a specific technical means allowing the unique identification or authentication of a natural person. Such personal data should not be processed, unless processing is allowed in specific cases set out in this Regulation, taking into account that Member States law may lay down specific provisions on data protection in order to adapt the application of the rules of this Regulation for compliance with a legal obligation or for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller. In addition to the specific requirements for such processing, the general principles and other rules of this Regulation should apply, in particular as regards the conditions for lawful processing. Derogations from the general prohibition for processing such special categories of personal data should be explicitly provided, inter alia, where the data subject gives his or her explicit consent or in respect of specific needs in particular where the processing is carried out in the course of legitimate activities by certain associations or foundations the purpose of which is to permit the exercise of fundamental freedoms.

P4 `GDPR:art:9:1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 1: Processing of personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, or trade union membership, and the processing of genetic data, biometric data for the purpose of uniquely identifying a natural person, data concerning health or data concerning a natural person's sex life or sexual orientation shall be prohibited.

P8 `AIA:art:10:5`

> AIA Article 10 Data and data governance, paragraph 5: To the extent that it is strictly necessary for the purpose of ensuring bias detection and correction in relation to the high-risk AI systems in accordance with paragraph (2), points (f) and (g) of this Article, the providers of such systems may exceptionally process special categories of personal data, subject to appropriate safeguards for the fundamental rights and freedoms of natural persons. In addition to the provisions set out in Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680, all the following conditions must be met in order for such processing to occur:
> (a) the bias detection and correction cannot be effectively fulfilled by processing other data, including synthetic or anonymised data;
> (b) the special categories of personal data are subject to technical limitations on the re-use of the personal data, and state-of-the-art security and privacy-preserving measures, including pseudonymisation;
> (c) the special categories of personal data are subject to measures to ensure that the personal data processed are secured, protected, subject to suitable safeguards, including strict controls and documentation of the access, to avoid misuse and ensure that only authorised persons have access to those personal data with appropriate confidentiality obligations;
> (d) the special categories of personal data are not to be transmitted, transferred or otherwise accessed by other parties;
> (e) the special categories of personal data are deleted once the bias has been corrected or the personal data has reached the end of its retention period, whichever comes first;
> (f) the records of processing activities pursuant to Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680 include the reasons why the processing of special categories of personal data was strictly necessary to detect and correct biases, and why that objective could not be achieved by processing other data.

P10 `GDPR:art:9:2:p1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 2: Paragraph 1 shall not apply if one of the following applies:
> (a) the data subject has given explicit consent to the processing of those personal data for one or more specified purposes, except where Union or Member State law provide that the prohibition referred to in paragraph 1 may not be lifted by the data subject;
> (b) processing is necessary for the purposes of carrying out the obligations and exercising specific rights of the controller or of the data subject in the field of employment and social security and social protection law in so far as it is authorised by Union or Member State law or a collective agreement pursuant to Member State law providing for appropriate safeguards for the fundamental rights and the interests of the data subject;
> (c) processing is necessary to protect the vital interests of the data subject or of another natural person where the data subject is physically or legally incapable of giving consent;
> (d) processing is carried out in the course of its legitimate activities with appropriate safeguards by a foundation, association or any other not-for-profit body with a political, philosophical, religious or trade union aim and on condition that the processing relates solely to the members or to former members of the body or to persons who have regular contact with it in connection with its purposes and that the personal data are not disclosed outside that body without the consent of the data subjects;
> (e) processing relates to personal data which are manifestly made public by the data subject;
> (f) processing is necessary for the establishment, exercise or defence of legal claims or whenever courts are acting in their judicial capacity;
> (g) processing is necessary for reasons of substantial public interest, on the basis of Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject;
> (h) processing is necessary for the purposes of preventive or occupational medicine, for the assessment of the working capacity of the employee, medical diagnosis, the provision of health or social care or treatment or the management of health or social care systems and services on the basis of Union or Member State law or pursuant to contract with a health professional and subject to the conditions and safeguards referred to in paragraph 3;

P12 `AIA:rct:70`

> AIA Recital 70: In order to protect the right of others from the discrimination that might result from the bias in AI systems, the providers should, exceptionally, to the extent that it is strictly necessary for the purpose of ensuring bias detection and correction in relation to the high-risk AI systems, subject to appropriate safeguards for the fundamental rights and freedoms of natural persons and following the application of all applicable conditions laid down under this Regulation in addition to the conditions laid down in Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680, be able to process also special categories of personal data, as a matter of substantial public interest within the meaning of Article 9(2), point (g) of Regulation (EU) 2016/679 and Article 10(2), point (g) of Regulation (EU) 2018/1725.

## q26: units

**Question:** We deploy a high-risk AI system that processes personal data. How does the AI Act tie in with the DPIA we have to do under the GDPR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Where applicable, deployers of high-risk AI systems must use the information the provider gives under Article 13 (the instructions for use) to carry out their data protection impact assessment under Article 35 GDPR. (`AIA:art:26:9`)
  - Under the GDPR, the controller must carry out a data protection impact assessment before processing that is likely to result in a high risk to the rights and freedoms of natural persons. (`GDPR:art:35:1`)
  - Where a fundamental rights impact assessment is also required and some of its obligations are already met by the data protection impact assessment, the fundamental rights impact assessment complements the DPIA. (`AIA:art:27:4`)
- reference answer: The GDPR requires a data protection impact assessment before processing likely to result in a high risk, and Article 26(9) of the AI Act requires you, where applicable, to use the provider's Article 13 information (the instructions for use) to carry it out. If you also have to do a fundamental rights impact assessment, it complements the DPIA where the DPIA already covers some of its obligations.
- second annotator's reason: P5 and P14 state that the fundamental rights impact assessment under the AI Act complements the DPIA under the GDPR, and that deployers must use information from the AI Act to comply with the GDPR's DPIA requirement.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:20:2` | none | no |
| P2 | `GDPR:art:35:1` | gold | no |
| P3 | `AIA:art:26:8` | none | no |
| P4 | `AIA:rct:122` | none | no |
| P5 | `AIA:art:27:4` | gold | yes |
| P6 | `AIA:rct:159` | none | no |
| P7 | `AIA:rct:141` | none | no |
| P8 | `AIA:rct:63` | none | no |
| P9 | `AIA:rct:131:p1` | none | no |
| P10 | `AIA:art:10:5` | none | no |
| P11 | `AIA:art:71:5` | none | no |
| P12 | `AIA:rct:10` | none | no |
| P13 | `GDPR:rct:90` | acceptable instead of GDPR:art:35:1 | no |
| P14 | `AIA:art:26:9` | gold | yes |

P2 `GDPR:art:35:1`

> GDPR Article 35 Data protection impact assessment, paragraph 1: Where a type of processing in particular using new technologies, and taking into account the nature, scope, context and purposes of the processing, is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall, prior to the processing, carry out an assessment of the impact of the envisaged processing operations on the protection of personal data. A single assessment may address a set of similar processing operations that present similar high risks.

P5 `AIA:art:27:4`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 4: If any of the obligations laid down in this Article is already met through the data protection impact assessment conducted pursuant to Article 35 of Regulation (EU) 2016/679 or Article 27 of Directive (EU) 2016/680, the fundamental rights impact assessment referred to in paragraph 1 of this Article shall complement that data protection impact assessment.

P13 `GDPR:rct:90`

> GDPR Recital 90: In such cases, a data protection impact assessment should be carried out by the controller prior to the processing in order to assess the particular likelihood and severity of the high risk, taking into account the nature, scope, context and purposes of the processing and the sources of the risk. That impact assessment should include, in particular, the measures, safeguards and mechanisms envisaged for mitigating that risk, ensuring the protection of personal data and demonstrating compliance with this Regulation.

P14 `AIA:art:26:9`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 9: Where applicable, deployers of high-risk AI systems shall use the information provided under Article 13 of this Regulation to comply with their obligation to carry out a data protection impact assessment under Article 35 of Regulation (EU) 2016/679 or Article 27 of Directive (EU) 2016/680.

## q28: invalid

**Question:** Can a supermarket use cameras that recognise shoppers' faces? What do the AI Act and the GDPR say?

- type: `cross_regulation`
- answerable: primary True, second None (invalid)
- key facts:
  - Under the AI Act, remote biometric identification systems are high-risk AI systems (Annex III point 1(a)), in so far as their use is permitted under Union or national law. (`AIA:anx:III:p1`)
  - The AI Act ban on real-time remote biometric identification in publicly accessible spaces covers only use for law enforcement, so it does not apply to a supermarket. (`AIA:art:5:1:p2`)
  - Under the GDPR, facial images processed in a way that allows the unique identification of a person are biometric data. (`GDPR:art:4:p2`)
  - Processing biometric data for the purpose of uniquely identifying a natural person is prohibited. (`GDPR:art:9:1`)
  - The prohibition lifts only if an exception of Article 9(2) applies, such as the shopper's explicit consent or substantial public interest on the basis of Union or Member State law. (`GDPR:art:9:2:p1`)
- reference answer: Under the AI Act the ban on real-time remote biometric identification applies only to law enforcement, so a supermarket's face recognition is not prohibited but is a high-risk AI system under Annex III point 1(a), in so far as its use is permitted by Union or national law. Under the GDPR the facial images are biometric data, and processing them to uniquely identify shoppers is prohibited unless an Article 9(2) exception applies, such as explicit consent or substantial public interest under Union or Member State law.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:5:1:p2` | gold | - |
| P2 | `GDPR:art:9:1` | gold | - |
| P3 | `AIA:rct:17` | none | - |
| P4 | `AIA:rct:38` | none | - |
| P5 | `GDPR:art:4:p2` | gold | - |
| P6 | `GDPR:rct:51` | acceptable instead of GDPR:art:4:p2, GDPR:art:9:1 | - |
| P7 | `AIA:art:74:12` | none | - |
| P8 | `GDPR:art:9:2:p1` | gold | - |
| P9 | `AIA:art:50:3` | none | - |
| P10 | `AIA:art:5:6` | none | - |
| P11 | `AIA:rct:54` | acceptable instead of AIA:anx:III:p1 | - |
| P12 | `AIA:rct:159` | none | - |
| P13 | `AIA:rct:43` | none | - |
| P14 | `AIA:anx:III:p1` | gold | - |

P1 `AIA:art:5:1:p2`

> AIA Article 5 Prohibited AI practices, paragraph 1: (e) the placing on the market, the putting into service for this specific purpose, or the use of AI systems that create or expand facial recognition databases through the untargeted scraping of facial images from the internet or CCTV footage;
> (f) the placing on the market, the putting into service for this specific purpose, or the use of AI systems to infer emotions of a natural person in the areas of workplace and education institutions, except where the use of the AI system is intended to be put in place or into the market for medical or safety reasons;
> (g) the placing on the market, the putting into service for this specific purpose, or the use of biometric categorisation systems that categorise individually natural persons based on their biometric data to deduce or infer their race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation; this prohibition does not cover any labelling or filtering of lawfully acquired biometric datasets, such as images, based on biometric data or categorizing of biometric data in the area of law enforcement;
> (h) the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement, unless and in so far as such use is strictly necessary for one of the following objectives:
> (i) the targeted search for specific victims of abduction, trafficking in human beings or sexual exploitation of human beings, as well as the search for missing persons;
> (ii) the prevention of a specific, substantial and imminent threat to the life or physical safety of natural persons or a genuine and present or genuine and foreseeable threat of a terrorist attack;
> (iii) the localisation or identification of a person suspected of having committed a criminal offence, for the purpose of conducting a criminal investigation or prosecution or executing a criminal penalty for offences referred to in Annex II and punishable in the Member State concerned by a custodial sentence or a detention order for a maximum period of at least four years.
> Point (h) of the first subparagraph is without prejudice to Article 9 of Regulation (EU) 2016/679 for the processing of biometric data for purposes other than law enforcement.

P2 `GDPR:art:9:1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 1: Processing of personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, or trade union membership, and the processing of genetic data, biometric data for the purpose of uniquely identifying a natural person, data concerning health or data concerning a natural person's sex life or sexual orientation shall be prohibited.

P5 `GDPR:art:4:p2`

> GDPR Article 4 Definitions: (9) ‘recipient’ means a natural or legal person, public authority, agency or another body, to which the personal data are disclosed, whether a third party or not. However, public authorities which may receive personal data in the framework of a particular inquiry in accordance with Union or Member State law shall not be regarded as recipients; the processing of those data by those public authorities shall be in compliance with the applicable data protection rules according to the purposes of the processing;
> (10) ‘third party’ means a natural or legal person, public authority, agency or body other than the data subject, controller, processor and persons who, under the direct authority of the controller or processor, are authorised to process personal data;
> (11) ‘consent’ of the data subject means any freely given, specific, informed and unambiguous indication of the data subject's wishes by which he or she, by a statement or by a clear affirmative action, signifies agreement to the processing of personal data relating to him or her;
> (12) ‘personal data breach’ means a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data transmitted, stored or otherwise processed;
> (13) ‘genetic data’ means personal data relating to the inherited or acquired genetic characteristics of a natural person which give unique information about the physiology or the health of that natural person and which result, in particular, from an analysis of a biological sample from the natural person in question;
> (14) ‘biometric data’ means personal data resulting from specific technical processing relating to the physical, physiological or behavioural characteristics of a natural person, which allow or confirm the unique identification of that natural person, such as facial images or dactyloscopic data;
> (15) ‘data concerning health’ means personal data related to the physical or mental health of a natural person, including the provision of health care services, which reveal information about his or her health status;
> (16) ‘main establishment’ means:
> (a) as regards a controller with establishments in more than one Member State, the place of its central administration in the Union, unless the decisions on the purposes and means of the processing of personal data are taken in another establishment of the controller in the Union and the latter establishment has the power to have such decisions implemented, in which case the establishment having taken such decisions is to be considered to be the main establishment;

P6 `GDPR:rct:51`

> GDPR Recital 51: Personal data which are, by their nature, particularly sensitive in relation to fundamental rights and freedoms merit specific protection as the context of their processing could create significant risks to the fundamental rights and freedoms. Those personal data should include personal data revealing racial or ethnic origin, whereby the use of the term ‘racial origin’ in this Regulation does not imply an acceptance by the Union of theories which attempt to determine the existence of separate human races. The processing of photographs should not systematically be considered to be processing of special categories of personal data as they are covered by the definition of biometric data only when processed through a specific technical means allowing the unique identification or authentication of a natural person. Such personal data should not be processed, unless processing is allowed in specific cases set out in this Regulation, taking into account that Member States law may lay down specific provisions on data protection in order to adapt the application of the rules of this Regulation for compliance with a legal obligation or for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller. In addition to the specific requirements for such processing, the general principles and other rules of this Regulation should apply, in particular as regards the conditions for lawful processing. Derogations from the general prohibition for processing such special categories of personal data should be explicitly provided, inter alia, where the data subject gives his or her explicit consent or in respect of specific needs in particular where the processing is carried out in the course of legitimate activities by certain associations or foundations the purpose of which is to permit the exercise of fundamental freedoms.

P8 `GDPR:art:9:2:p1`

> GDPR Article 9 Processing of special categories of personal data, paragraph 2: Paragraph 1 shall not apply if one of the following applies:
> (a) the data subject has given explicit consent to the processing of those personal data for one or more specified purposes, except where Union or Member State law provide that the prohibition referred to in paragraph 1 may not be lifted by the data subject;
> (b) processing is necessary for the purposes of carrying out the obligations and exercising specific rights of the controller or of the data subject in the field of employment and social security and social protection law in so far as it is authorised by Union or Member State law or a collective agreement pursuant to Member State law providing for appropriate safeguards for the fundamental rights and the interests of the data subject;
> (c) processing is necessary to protect the vital interests of the data subject or of another natural person where the data subject is physically or legally incapable of giving consent;
> (d) processing is carried out in the course of its legitimate activities with appropriate safeguards by a foundation, association or any other not-for-profit body with a political, philosophical, religious or trade union aim and on condition that the processing relates solely to the members or to former members of the body or to persons who have regular contact with it in connection with its purposes and that the personal data are not disclosed outside that body without the consent of the data subjects;
> (e) processing relates to personal data which are manifestly made public by the data subject;
> (f) processing is necessary for the establishment, exercise or defence of legal claims or whenever courts are acting in their judicial capacity;
> (g) processing is necessary for reasons of substantial public interest, on the basis of Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject;
> (h) processing is necessary for the purposes of preventive or occupational medicine, for the assessment of the working capacity of the employee, medical diagnosis, the provision of health or social care or treatment or the management of health or social care systems and services on the basis of Union or Member State law or pursuant to contract with a health professional and subject to the conditions and safeguards referred to in paragraph 3;

P11 `AIA:rct:54`

> AIA Recital 54: As biometric data constitutes a special category of personal data, it is appropriate to classify as high-risk several critical-use cases of biometric systems, insofar as their use is permitted under relevant Union and national law. Technical inaccuracies of AI systems intended for the remote biometric identification of natural persons can lead to biased results and entail discriminatory effects. The risk of such biased results and discriminatory effects is particularly relevant with regard to age, ethnicity, race, sex or disabilities. Remote biometric identification systems should therefore be classified as high-risk in view of the risks that they pose. Such a classification excludes AI systems intended to be used for biometric verification, including authentication, the sole purpose of which is to confirm that a specific natural person is who that person claims to be and to confirm the identity of a natural person for the sole purpose of having access to a service, unlocking a device or having secure access to premises. In addition, AI systems intended to be used for biometric categorisation according to sensitive attributes or characteristics protected under Article 9(1) of Regulation (EU) 2016/679 on the basis of biometric data, in so far as these are not prohibited under this Regulation, and emotion recognition systems that are not prohibited under this Regulation, should be classified as high-risk. Biometric systems which are intended to be used solely for the purpose of enabling cybersecurity and personal data protection measures should not be considered to be high-risk AI systems.

P14 `AIA:anx:III:p1`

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

## q30: units

**Question:** If an AI-based medical device is involved in a serious incident, does it have to be reported under the AI Act as well as under the MDR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - For high-risk AI systems that are devices, or safety components of devices, under the MDR or IVDR, the AI Act notification is limited to serious incidents that infringe obligations under Union law intended to protect fundamental rights (Article 3(49)(c)), made to the national competent authority designated by the Member State where the incident occurred. (`AIA:art:73:10`)
  - Under the MDR, the manufacturer must report any serious incident involving the device to the relevant competent authorities through the electronic system. (`MDR:art:87:1`)
- reference answer: Only in part. Serious incidents are reported under the MDR, which requires the manufacturer to report any serious incident to the competent authorities through the electronic system. Under the AI Act, for AI systems that are MDR devices or their safety components, only incidents infringing Union law obligations that protect fundamental rights are notified, to the national authority designated by the Member State where the incident occurred.
- second annotator's reason: P12 states that for high-risk AI systems which are safety components of devices, or are themselves devices, covered by the MDR, the notification of serious incidents shall be limited to those referred to in Article 3, point (49)(c) of the AI Act, and shall be made to the national competent authority chosen for that purpose by the Member States where the incident occurred. This indicates that reporting under the MDR is required, but the AI Act also mandates reporting for certain types of serious incidents involving high-risk AI systems that are part of medical devices.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:87:11` | none | no |
| P2 | `AIA:art:73:2` | none | no |
| P3 | `AIA:art:73:6` | none | no |
| P4 | `AIA:art:60:7` | none | no |
| P5 | `MDR:art:89:6` | none | no |
| P6 | `MDR:rct:79` | none | no |
| P7 | `AIA:art:73:1` | none | no |
| P8 | `MDR:art:87:3` | none | no |
| P9 | `MDR:art:87:1` | gold | no |
| P10 | `MDR:art:1:7` | none | no |
| P11 | `MDR:art:89:1` | none | no |
| P12 | `AIA:art:73:10` | gold | yes |
| P13 | `AIA:art:73:4` | none | no |
| P14 | `MDR:art:87:9` | none | no |

P9 `MDR:art:87:1`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 1: Manufacturers of devices made available on the Union market, other than investigational devices, shall report, to the relevant competent authorities, in accordance with Articles 92(5) and (7), the following:
> (a) any serious incident involving devices made available on the Union market, except expected side-effects which are clearly documented in the product information and quantified in the technical documentation and are subject to trend reporting pursuant to Article 88;
> (b) any field safety corrective action in respect of devices made available on the Union market, including any field safety corrective action undertaken in a third country in relation to a device which is also legally made available on the Union market, if the reason for the field safety corrective action is not limited to the device made available in the third country.
> The reports referred to in the first subparagraph shall be submitted through the electronic system referred to in Article 92.

P12 `AIA:art:73:10`

> AIA Article 73 Reporting of serious incidents, paragraph 10: For high-risk AI systems which are safety components of devices, or are themselves devices, covered by Regulations (EU) 2017/745 and (EU) 2017/746, the notification of serious incidents shall be limited to those referred to in Article 3, point (49)(c) of this Regulation, and shall be made to the national competent authority chosen for that purpose by the Member States where the incident occurred.

## q46: invalid

**Question:** How many people must confirm a match from a high-risk face recognition system before anyone acts on it?

- type: `number_deadline_amount`
- answerable: primary True, second None (invalid)
- key facts:
  - For remote biometric identification systems (Annex III point 1(a)), no action or decision may be taken on an identification unless it has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority. (`AIA:art:14:5`)
  - This two-person verification does not apply to uses for law enforcement, migration, border control or asylum where Union or national law considers it disproportionate. (`AIA:art:14:5`)
- reference answer: At least two: the deployer may not act on an identification by a remote biometric identification system unless it has been separately verified and confirmed by at least two competent, trained natural persons with the necessary authority. The requirement does not apply to law enforcement, migration, border control or asylum uses where Union or national law considers it disproportionate.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:54` | none | - |
| P2 | `AIA:rct:132` | none | - |
| P3 | `AIA:art:14:5` | gold | - |
| P4 | `AIA:rct:34` | none | - |
| P5 | `AIA:rct:131:p1` | none | - |
| P6 | `AIA:rct:125` | none | - |
| P7 | `AIA:rct:33:p1` | none | - |
| P8 | `AIA:rct:73` | acceptable instead of AIA:art:14:5 | - |
| P9 | `AIA:art:6:4` | none | - |
| P10 | `AIA:rct:63` | none | - |
| P11 | `AIA:art:50:3` | none | - |
| P12 | `AIA:rct:35` | none | - |
| P13 | `AIA:anx:III:p1` | none | - |
| P14 | `AIA:rct:17` | none | - |

P3 `AIA:art:14:5`

> AIA Article 14 Human oversight, paragraph 5: For high-risk AI systems referred to in point 1(a) of Annex III, the measures referred to in paragraph 3 of this Article shall be such as to ensure that, in addition, no action or decision is taken by the deployer on the basis of the identification resulting from the system unless that identification has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority.
> The requirement for a separate verification by at least two natural persons shall not apply to high-risk AI systems used for the purposes of law enforcement, migration, border control or asylum, where Union or national law considers the application of this requirement to be disproportionate.

P8 `AIA:rct:73`

> AIA Recital 73: High-risk AI systems should be designed and developed in such a way that natural persons can oversee their functioning, ensure that they are used as intended and that their impacts are addressed over the system’s lifecycle. To that end, appropriate human oversight measures should be identified by the provider of the system before its placing on the market or putting into service. In particular, where appropriate, such measures should guarantee that the system is subject to in-built operational constraints that cannot be overridden by the system itself and is responsive to the human operator, and that the natural persons to whom human oversight has been assigned have the necessary competence, training and authority to carry out that role. It is also essential, as appropriate, to ensure that high-risk AI systems include mechanisms to guide and inform a natural person to whom human oversight has been assigned to make informed decisions if, when and how to intervene in order to avoid negative consequences or risks, or stop the system if it does not perform as intended. Considering the significant consequences for persons in the case of an incorrect match by certain biometric identification systems, it is appropriate to provide for an enhanced human oversight requirement for those systems so that no action or decision may be taken by the deployer on the basis of the identification resulting from the system unless this has been separately verified and confirmed by at least two natural persons. Those persons could be from one or more entities and include the person operating or using the system. This requirement should not pose unnecessary burden or delays and it could be sufficient that the separate verifications by the different persons are automatically recorded in the logs generated by the system. Given the specificities of the areas of law enforcement, migration, border control and asylum, this requirement should not apply where Union or national law considers the application of that requirement to be disproportionate.

## q48: units

**Question:** Does a company with 100 employees have to keep a written list of what it does with personal data?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Controllers must in principle maintain a record of processing activities under their responsibility. (`GDPR:art:30:1`)
  - The obligation does not apply to an enterprise or organisation employing fewer than 250 persons, unless its processing is likely to result in a risk to the rights and freedoms of data subjects, is not occasional, or includes special categories of data or data on criminal convictions and offences. (`GDPR:art:30:5`)
- reference answer: Usually not, but it depends. Organisations with fewer than 250 employees are exempt from keeping a record of processing activities, unless their processing is likely to result in a risk to people's rights and freedoms, is not occasional, or includes special categories of data or criminal conviction data, in which case the general obligation applies.
- second annotator's reason: P12 states that the obligation to maintain records of processing activities does not apply to enterprises employing fewer than 250 persons, unless specific conditions are met. Since the company in question has 100 employees, it is below the 250-person threshold, and the passage provides the necessary conditions for exemption.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:9:3` | none | no |
| P2 | `GDPR:art:35:5` | none | no |
| P3 | `GDPR:art:88:1` | none | no |
| P4 | `GDPR:rct:82` | acceptable instead of GDPR:art:30:1 | no |
| P5 | `GDPR:art:25:2` | none | no |
| P6 | `GDPR:rct:155` | none | no |
| P7 | `GDPR:rct:48` | none | no |
| P8 | `GDPR:art:30:1` | gold | no |
| P9 | `GDPR:art:13:2` | none | no |
| P10 | `GDPR:art:30:3` | none | no |
| P11 | `GDPR:art:30:2` | none | no |
| P12 | `GDPR:art:30:5` | gold | yes |
| P13 | `GDPR:art:33:5` | none | no |
| P14 | `GDPR:art:17:2` | none | no |

P4 `GDPR:rct:82`

> GDPR Recital 82: In order to demonstrate compliance with this Regulation, the controller or processor should maintain records of processing activities under its responsibility. Each controller and processor should be obliged to cooperate with the supervisory authority and make those records, on request, available to it, so that it might serve for monitoring those processing operations.

P8 `GDPR:art:30:1`

> GDPR Article 30 Records of processing activities, paragraph 1: Each controller and, where applicable, the controller's representative, shall maintain a record of processing activities under its responsibility. That record shall contain all of the following information:
> (a) the name and contact details of the controller and, where applicable, the joint controller, the controller's representative and the data protection officer;
> (b) the purposes of the processing;
> (c) a description of the categories of data subjects and of the categories of personal data;
> (d) the categories of recipients to whom the personal data have been or will be disclosed including recipients in third countries or international organisations;
> (e) where applicable, transfers of personal data to a third country or an international organisation, including the identification of that third country or international organisation and, in the case of transfers referred to in the second subparagraph of Article 49(1), the documentation of suitable safeguards;
> (f) where possible, the envisaged time limits for erasure of the different categories of data;
> (g) where possible, a general description of the technical and organisational security measures referred to in Article 32(1).

P12 `GDPR:art:30:5`

> GDPR Article 30 Records of processing activities, paragraph 5: The obligations referred to in paragraphs 1 and 2 shall not apply to an enterprise or an organisation employing fewer than 250 persons unless the processing it carries out is likely to result in a risk to the rights and freedoms of data subjects, the processing is not occasional, or the processing includes special categories of data as referred to in Article 9(1) or personal data relating to criminal convictions and offences referred to in Article 10.

## q50: units

**Question:** Can I get money from a company whose GDPR violation caused me harm?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Any person who has suffered material or non-material damage as a result of an infringement of the GDPR has the right to receive compensation from the controller or processor. (`GDPR:art:82:1`)
  - A controller or processor is exempt from liability if it proves that it is not in any way responsible for the event giving rise to the damage. (`GDPR:art:82:3`)
- reference answer: Yes. Anyone who suffered material or non-material damage because of an infringement of the GDPR can claim compensation from the controller or processor, unless it proves that it is not in any way responsible for the event that caused the damage.
- second annotator's reason: P2 states that any person who has suffered material or non-material damage as a result of a GDPR infringement has the right to receive compensation from the controller or processor. P7 clarifies that a controller is liable for damage caused by processing that infringes the GDPR, and a processor is liable only under specific conditions. P4 and P13 mention exemptions from liability, but the question does not ask about these. Together, these passages fully answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:46:1` | none | no |
| P2 | `GDPR:art:82:1` | gold | yes |
| P3 | `GDPR:rct:148` | none | no |
| P4 | `GDPR:art:82:3` | gold | no |
| P5 | `GDPR:art:33:4` | none | no |
| P6 | `GDPR:art:49:1:p1` | none | no |
| P7 | `GDPR:art:82:2` | none | yes |
| P8 | `GDPR:art:49:2` | none | no |
| P9 | `GDPR:art:62:5` | none | no |
| P10 | `GDPR:art:34:4` | none | no |
| P11 | `GDPR:art:83:5` | none | no |
| P12 | `GDPR:art:49:1:p2` | none | no |
| P13 | `GDPR:rct:146` | acceptable instead of GDPR:art:82:1, GDPR:art:82:3 | no |
| P14 | `GDPR:rct:85` | none | no |

P2 `GDPR:art:82:1`

> GDPR Article 82 Right to compensation and liability, paragraph 1: Any person who has suffered material or non-material damage as a result of an infringement of this Regulation shall have the right to receive compensation from the controller or processor for the damage suffered.

P4 `GDPR:art:82:3`

> GDPR Article 82 Right to compensation and liability, paragraph 3: A controller or processor shall be exempt from liability under paragraph 2 if it proves that it is not in any way responsible for the event giving rise to the damage.

P7 `GDPR:art:82:2`

> GDPR Article 82 Right to compensation and liability, paragraph 2: Any controller involved in processing shall be liable for the damage caused by processing which infringes this Regulation. A processor shall be liable for the damage caused by processing only where it has not complied with obligations of this Regulation specifically directed to processors or where it has acted outside or contrary to lawful instructions of the controller.

P13 `GDPR:rct:146`

> GDPR Recital 146: The controller or processor should compensate any damage which a person may suffer as a result of processing that infringes this Regulation. The controller or processor should be exempt from liability if it proves that it is not in any way responsible for the damage. The concept of damage should be broadly interpreted in the light of the case-law of the Court of Justice in a manner which fully reflects the objectives of this Regulation. This is without prejudice to any claims for damage deriving from the violation of other rules in Union or Member State law. Processing that infringes this Regulation also includes processing that infringes delegated and implementing acts adopted in accordance with this Regulation and Member State law specifying rules of this Regulation. Data subjects should receive full and effective compensation for the damage they have suffered. Where controllers or processors are involved in the same processing, each controller or processor should be held liable for the entire damage. However, where they are joined to the same judicial proceedings, in accordance with Member State law, compensation may be apportioned according to the responsibility of each controller or processor for the damage caused by the processing, provided that full and effective compensation of the data subject who suffered the damage is ensured. Any controller or processor which has paid full compensation may subsequently institute recourse proceedings against other controllers or processors involved in the same processing.

## q58: units

**Question:** What must importers and distributors verify before they offer a high-risk AI system in the EU?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Importers must verify that the provider has carried out the relevant conformity assessment procedure of Article 43. (`AIA:art:23:1`)
  - Importers must verify that the provider has drawn up the technical documentation in accordance with Article 11 and Annex IV. (`AIA:art:23:1`)
  - Importers must verify that the system bears the CE marking and is accompanied by the EU declaration of conformity and instructions for use. (`AIA:art:23:1`)
  - Importers must verify that the provider has appointed an authorised representative in accordance with Article 22(1). (`AIA:art:23:1`)
  - Distributors must verify that the system bears the CE marking and is accompanied by a copy of the EU declaration of conformity and the instructions for use. (`AIA:art:24:1`)
  - Distributors must verify that the provider and the importer have complied with their obligations under Article 16, points (b) and (c), and Article 23(3). (`AIA:art:24:1`)
- reference answer: Importers must verify that the provider carried out the conformity assessment, drew up the technical documentation, affixed the CE marking with the EU declaration of conformity and instructions for use, and appointed an authorised representative. Distributors must verify the CE marking, the copy of the EU declaration of conformity and the instructions for use, and that the provider and importer complied with Article 16(b) and (c) and Article 23(3).
- second annotator's reason: P8 states the answer: importers must verify that the system is in conformity with the AI Act by checking that the conformity assessment procedure has been carried out, the technical documentation has been drawn up, the system bears the CE marking and is accompanied by the EU declaration of conformity and instructions for use, and the provider has appointed an authorised representative.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:24:3` | none | no |
| P2 | `AIA:art:26:8` | none | no |
| P3 | `AIA:art:22:3` | none | no |
| P4 | `AIA:art:60:2` | none | no |
| P5 | `AIA:art:24:4` | none | no |
| P6 | `AIA:art:23:2` | none | no |
| P7 | `AIA:art:24:5` | none | no |
| P8 | `AIA:art:23:1` | gold | yes |
| P9 | `AIA:art:49:1` | none | no |
| P10 | `AIA:art:16` | none | no |
| P11 | `AIA:rct:84` | none | no |
| P12 | `AIA:art:24:1` | gold | no |
| P13 | `AIA:rct:131:p1` | none | no |
| P14 | `AIA:art:24:2` | none | no |

P8 `AIA:art:23:1`

> AIA Article 23 Obligations of importers, paragraph 1: Before placing a high-risk AI system on the market, importers shall ensure that the system is in conformity with this Regulation by verifying that:
> (a) the relevant conformity assessment procedure referred to in Article 43 has been carried out by the provider of the high-risk AI system;
> (b) the provider has drawn up the technical documentation in accordance with Article 11 and Annex IV;
> (c) the system bears the required CE marking and is accompanied by the EU declaration of conformity referred to in Article 47 and instructions for use;
> (d) the provider has appointed an authorised representative in accordance with Article 22(1).

P12 `AIA:art:24:1`

> AIA Article 24 Obligations of distributors, paragraph 1: Before making a high-risk AI system available on the market, distributors shall verify that it bears the required CE marking, that it is accompanied by a copy of the EU declaration of conformity referred to in Article 47 and instructions for use, and that the provider and the importer of that system, as applicable, have complied with their respective obligations as laid down in Article 16, points (b) and (c) and Article 23(3).

## q60: answerability

**Question:** How long can we try out a high-risk AI system on real people before launch, and what must we tell them when asking for their agreement?

- type: `number_deadline_amount`
- answerable: primary True, second False (inconsistent)
- key facts:
  - Testing in real world conditions may last no longer than necessary and in any case no longer than six months, extendable by a further six months after prior notification to the market surveillance authority with an explanation of the need. (`AIA:art:60:4:p2`)
  - Freely given informed consent must be obtained before participation, after the subjects are informed concisely and clearly of the nature and objectives of the testing, its possible inconvenience, and the conditions of the testing including the expected duration of their participation. (`AIA:art:61:1`)
  - Subjects must also be told of their rights, in particular to refuse to participate and to withdraw at any time without detriment or justification, of the arrangements for requesting reversal or disregarding of the system's outputs, and of the testing's Union-wide unique identification number and the provider's contact details. (`AIA:art:61:1`)
- reference answer: No longer than necessary and at most six months, extendable once by six months after notifying the market surveillance authority with reasons. Before participation you must obtain freely given informed consent, after informing subjects clearly of the nature, objectives and possible inconvenience of the testing, its conditions and expected duration, their right to refuse or withdraw at any time without detriment or justification, how to request reversal or disregarding of the system's outputs, and the testing's unique identification number and your contact details.
- second annotator's reason: P6 states the maximum duration of testing and P14 lists what subjects must be told. No passage states what providers must tell subjects when asking for agreement.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:6:4` | none | no |
| P2 | `AIA:art:60:2` | none | no |
| P3 | `AIA:art:14:1` | none | no |
| P4 | `AIA:art:60:7` | none | no |
| P5 | `AIA:art:9:8` | none | no |
| P6 | `AIA:art:60:4:p2` | gold | yes |
| P7 | `AIA:art:26:7` | none | no |
| P8 | `AIA:art:60:5` | none | no |
| P9 | `AIA:rct:72` | none | no |
| P10 | `AIA:art:60:4:p1` | none | no |
| P11 | `AIA:rct:73` | none | no |
| P12 | `AIA:art:60:3` | none | no |
| P13 | `AIA:art:60:1` | none | no |
| P14 | `AIA:art:61:1` | gold | yes |

P6 `AIA:art:60:4:p2`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 4: (f) the testing in real world conditions does not last longer than necessary to achieve its objectives and in any case not longer than six months, which may be extended for an additional period of six months, subject to prior notification by the provider or prospective provider to the market surveillance authority, accompanied by an explanation of the need for such an extension;
> (g) the subjects of the testing in real world conditions who are persons belonging to vulnerable groups due to their age or disability, are appropriately protected;
> (h) where a provider or prospective provider organises the testing in real world conditions in cooperation with one or more deployers or prospective deployers, the latter have been informed of all aspects of the testing that are relevant to their decision to participate, and given the relevant instructions for use of the AI system referred to in Article 13; the provider or prospective provider and the deployer or prospective deployer shall conclude an agreement specifying their roles and responsibilities with a view to ensuring compliance with the provisions for testing in real world conditions under this Regulation and under other applicable Union and national law;
> (i) the subjects of the testing in real world conditions have given informed consent in accordance with Article 61, or in the case of law enforcement, where the seeking of informed consent would prevent the AI system from being tested, the testing itself and the outcome of the testing in the real world conditions shall not have any negative effect on the subjects, and their personal data shall be deleted after the test is performed;
> (j) the testing in real world conditions is effectively overseen by the provider or prospective provider, as well as by deployers or prospective deployers through persons who are suitably qualified in the relevant field and have the necessary capacity, training and authority to perform their tasks;
> (k) the predictions, recommendations or decisions of the AI system can be effectively reversed and disregarded.

P14 `AIA:art:61:1`

> AIA Article 61 Informed consent to participate in testing in real world conditions outside AI regulatory sandboxes, paragraph 1: For the purpose of testing in real world conditions under Article 60, freely-given informed consent shall be obtained from the subjects of testing prior to their participation in such testing and after their having been duly informed with concise, clear, relevant, and understandable information regarding:
> (a) the nature and objectives of the testing in real world conditions and the possible inconvenience that may be linked to their participation;
> (b) the conditions under which the testing in real world conditions is to be conducted, including the expected duration of the subject or subjects’ participation;
> (c) their rights, and the guarantees regarding their participation, in particular their right to refuse to participate in, and the right to withdraw from, testing in real world conditions at any time without any resulting detriment and without having to provide any justification;
> (d) the arrangements for requesting the reversal or the disregarding of the predictions, recommendations or decisions of the AI system;
> (e) the Union-wide unique single identification number of the testing in real world conditions in accordance with Article 60(4) point (c), and the contact details of the provider or its legal representative from whom further information can be obtained.

## q62: units

**Question:** What does a DPO have to do, and can the company fire them for doing it?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - The DPO must inform and advise the controller or processor and the employees who process data of their data protection obligations. (`GDPR:art:39:1`)
  - The DPO must monitor compliance with the GDPR, other data protection provisions and the controller's or processor's policies, including assignment of responsibilities, awareness-raising, staff training and related audits. (`GDPR:art:39:1`)
  - The DPO must advise, where requested, on the data protection impact assessment and monitor its performance. (`GDPR:art:39:1`)
  - The DPO must cooperate with the supervisory authority and act as its contact point on processing issues, including prior consultation. (`GDPR:art:39:1`)
  - The DPO must not receive instructions on the exercise of these tasks and must not be dismissed or penalised for performing them, and reports directly to the highest management level. (`GDPR:art:38:3`)
- reference answer: The DPO must inform and advise the organisation and its staff on their data protection obligations, monitor compliance with the GDPR and internal policies (including responsibilities, awareness-raising, training and audits), advise on and monitor data protection impact assessments, and cooperate with and be the contact point for the supervisory authority. The company cannot dismiss or penalise the DPO for performing these tasks, must not instruct the DPO on how to perform them, and the DPO reports directly to the highest management level.
- second annotator's reason: P3, P5, and P14 state the DPO's tasks and that the company cannot fire them for doing them. P2 and P12 are irrelevant as they concern supervisory authorities, not DPOs. P4 allows other tasks but requires no conflict of interest. P1, P6, P7, P8, P9, P10, P11, and P13 are unrelated to the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:60:8` | none | no |
| P2 | `GDPR:art:53:4` | none | no |
| P3 | `GDPR:art:39:2` | none | yes |
| P4 | `GDPR:art:38:6` | none | no |
| P5 | `GDPR:art:39:1` | gold | yes |
| P6 | `GDPR:art:41:4` | none | no |
| P7 | `MDR:art:89:1` | none | no |
| P8 | `GDPR:art:27:4` | none | no |
| P9 | `GDPR:art:22:2` | none | no |
| P10 | `MDR:art:35:4` | none | no |
| P11 | `GDPR:art:38:1` | none | no |
| P12 | `GDPR:art:58:2` | none | no |
| P13 | `GDPR:art:37:4` | none | no |
| P14 | `GDPR:art:38:3` | gold | yes |

P3 `GDPR:art:39:2`

> GDPR Article 39 Tasks of the data protection officer, paragraph 2: The data protection officer shall in the performance of his or her tasks have due regard to the risk associated with processing operations, taking into account the nature, scope, context and purposes of processing.

P5 `GDPR:art:39:1`

> GDPR Article 39 Tasks of the data protection officer, paragraph 1: The data protection officer shall have at least the following tasks:
> (a) to inform and advise the controller or the processor and the employees who carry out processing of their obligations pursuant to this Regulation and to other Union or Member State data protection provisions;
> (b) to monitor compliance with this Regulation, with other Union or Member State data protection provisions and with the policies of the controller or processor in relation to the protection of personal data, including the assignment of responsibilities, awareness-raising and training of staff involved in processing operations, and the related audits;
> (c) to provide advice where requested as regards the data protection impact assessment and monitor its performance pursuant to Article 35;
> (d) to cooperate with the supervisory authority;
> (e) to act as the contact point for the supervisory authority on issues relating to processing, including the prior consultation referred to in Article 36, and to consult, where appropriate, with regard to any other matter.

P14 `GDPR:art:38:3`

> GDPR Article 38 Position of the data protection officer, paragraph 3: The controller and processor shall ensure that the data protection officer does not receive any instructions regarding the exercise of those tasks. He or she shall not be dismissed or penalised by the controller or the processor for performing his tasks. The data protection officer shall directly report to the highest management level of the controller or the processor.

## q64: units

**Question:** Someone is misusing my data. Where can I complain, and in which country can I take them to court?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - You can lodge a complaint with a supervisory authority, in particular in the Member State of your habitual residence, your place of work or the place of the alleged infringement. (`GDPR:art:77:1`)
  - You can sue before the courts of the Member State where the controller or processor has an establishment, or alternatively where you have your habitual residence, unless the controller or processor is a public authority acting in the exercise of its public powers. (`GDPR:art:79:2`)
- reference answer: You can complain to a supervisory authority, in particular in the Member State where you live, work or where the infringement took place. You can take the controller or processor to court in the Member State where it has an establishment or, alternatively, where you habitually reside, unless it is a public authority exercising its public powers.
- second annotator's reason: P1, P5, P8 and P12 state where to complain and where to take the controller or processor to court. P14 states the same as P5. The other passages do not answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:141` | none | yes |
| P2 | `GDPR:art:15:2` | none | no |
| P3 | `GDPR:art:89:3` | none | no |
| P4 | `GDPR:art:89:2` | none | no |
| P5 | `GDPR:art:79:2` | gold | yes |
| P6 | `GDPR:rct:116` | none | no |
| P7 | `GDPR:rct:114` | none | no |
| P8 | `GDPR:art:77:1` | gold | yes |
| P9 | `GDPR:rct:144` | none | no |
| P10 | `GDPR:art:45:1` | none | no |
| P11 | `GDPR:rct:107` | none | no |
| P12 | `GDPR:art:79:1` | none | yes |
| P13 | `GDPR:rct:101` | none | no |
| P14 | `GDPR:rct:145` | acceptable instead of GDPR:art:79:2 | yes |

P1 `GDPR:rct:141`

> GDPR Recital 141: Every data subject should have the right to lodge a complaint with a single supervisory authority, in particular in the Member State of his or her habitual residence, and the right to an effective judicial remedy in accordance with Article 47 of the Charter if the data subject considers that his or her rights under this Regulation are infringed or where the supervisory authority does not act on a complaint, partially or wholly rejects or dismisses a complaint or does not act where such action is necessary to protect the rights of the data subject. The investigation following a complaint should be carried out, subject to judicial review, to the extent that is appropriate in the specific case. The supervisory authority should inform the data subject of the progress and the outcome of the complaint within a reasonable period. If the case requires further investigation or coordination with another supervisory authority, intermediate information should be given to the data subject. In order to facilitate the submission of complaints, each supervisory authority should take measures such as providing a complaint submission form which can also be completed electronically, without excluding other means of communication.

P5 `GDPR:art:79:2`

> GDPR Article 79 Right to an effective judicial remedy against a controller or processor, paragraph 2: Proceedings against a controller or a processor shall be brought before the courts of the Member State where the controller or processor has an establishment. Alternatively, such proceedings may be brought before the courts of the Member State where the data subject has his or her habitual residence, unless the controller or processor is a public authority of a Member State acting in the exercise of its public powers.

P8 `GDPR:art:77:1`

> GDPR Article 77 Right to lodge a complaint with a supervisory authority, paragraph 1: Without prejudice to any other administrative or judicial remedy, every data subject shall have the right to lodge a complaint with a supervisory authority, in particular in the Member State of his or her habitual residence, place of work or place of the alleged infringement if the data subject considers that the processing of personal data relating to him or her infringes this Regulation.

P12 `GDPR:art:79:1`

> GDPR Article 79 Right to an effective judicial remedy against a controller or processor, paragraph 1: Without prejudice to any available administrative or non-judicial remedy, including the right to lodge a complaint with a supervisory authority pursuant to Article 77, each data subject shall have the right to an effective judicial remedy where he or she considers that his or her rights under this Regulation have been infringed as a result of the processing of his or her personal data in non-compliance with this Regulation.

P14 `GDPR:rct:145`

> GDPR Recital 145: For proceedings against a controller or processor, the plaintiff should have the choice to bring the action before the courts of the Member States where the controller or processor has an establishment or where the data subject resides, unless the controller is a public authority of a Member State acting in the exercise of its public powers.

## q66: units

**Question:** What kind of post-market surveillance system does a device manufacturer need, and what is the plan behind it?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - For each device, the manufacturer must plan, establish, document, implement, maintain and update a post-market surveillance system proportionate to the risk class and appropriate for the type of device, as an integral part of its quality management system. (`MDR:art:83:1`)
  - The system must be suited to actively and systematically gathering, recording and analysing data on the quality, performance and safety of the device throughout its lifetime, drawing conclusions and determining, implementing and monitoring preventive and corrective actions. (`MDR:art:83:2`)
  - The system is based on a post-market surveillance plan whose requirements are set out in Section 1.1 of Annex III, and the plan is part of the technical documentation (except for custom-made devices). (`MDR:art:84`)
- reference answer: For each device the manufacturer needs a post-market surveillance system proportionate to the risk class and suited to the device type, integrated in its quality management system, that actively and systematically gathers, records and analyses data on quality, performance and safety throughout the device's lifetime and drives preventive and corrective actions. The system is based on a post-market surveillance plan meeting Section 1.1 of Annex III, which is part of the technical documentation for devices other than custom-made ones.
- second annotator's reason: P5, P6, P8, P10, P11, and P12 together describe the post-market surveillance system and plan for medical devices under the MDR. P5 and P6 detail the requirements and content of the post-market surveillance plan, P8 outlines the use of data gathered, P10 and P11 emphasize the integration with the quality management system and proportionality to risk class, and P12 describes the system's purpose and activities. These passages provide a comprehensive answer to the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:IX:s4:p1` | none | no |
| P2 | `MDR:art:85` | none | no |
| P3 | `AIA:art:72:1` | none | no |
| P4 | `MDR:anx:VII:s29:p2` | none | no |
| P5 | `MDR:anx:III:p1` | none | yes |
| P6 | `MDR:art:84` | gold | yes |
| P7 | `MDR:rct:32` | none | no |
| P8 | `MDR:art:83:3` | none | yes |
| P9 | `AIA:art:72:3` | none | no |
| P10 | `MDR:rct:74` | acceptable instead of MDR:art:83:1, MDR:art:83:2 | yes |
| P11 | `MDR:art:83:1` | gold | yes |
| P12 | `MDR:art:83:2` | gold | yes |
| P13 | `AIA:art:72:2` | none | no |
| P14 | `MDR:art:83:4` | none | no |

P5 `MDR:anx:III:p1`

> MDR Annex III TECHNICAL DOCUMENTATION ON POST-MARKET SURVEILLANCE: The technical documentation on post-market surveillance to be drawn up by the manufacturer in accordance with Articles 83 to 86 shall be presented in a clear, organised, readily searchable and unambiguous manner and shall include in particular the elements described in this Annex.
> 1.1. The post-market surveillance plan drawn up in accordance with Article 84.
> The manufacturer shall prove in a post-market surveillance plan that it complies with the obligation referred to in Article 83.
> (a) The post-market surveillance plan shall address the collection and utilization of available information, in particular:
> — information concerning serious incidents, including information from PSURs, and field safety corrective actions;
> — records referring to non-serious incidents and data on any undesirable side-effects;
> — information from trend reporting;
> — relevant specialist or technical literature, databases and/or registers;
> — information, including feedbacks and complaints, provided by users, distributors and importers; and
> — publicly available information about similar medical devices.
> (b) The post-market surveillance plan shall cover at least:
> — a proactive and systematic process to collect any information referred to in point (a). The process shall allow a correct characterisation of the performance of the devices and shall also allow a comparison to be made between the device and similar products available on the market;
> — effective and appropriate methods and processes to assess the collected data;
> — suitable indicators and threshold values that shall be used in the continuous reassessment of the benefit-risk analysis and of the risk management as referred to in Section 3 of Annex I;
> — effective and appropriate methods and tools to investigate complaints and analyse market-related experience collected in the field;
> — methods and protocols to manage the events subject to the trend report as provided for in Article 88, including the methods and protocols to be used to establish any statistically significant increase in the frequency or severity of incidents as well as the observation period;
> — methods and protocols to communicate effectively with competent authorities, notified bodies, economic operators and users;
> — reference to procedures to fulfil the manufacturers obligations laid down in Articles 83, 84 and 86;
> — systematic procedures to identify and initiate appropriate measures including corrective actions;
> — effective tools to trace and identify devices for which corrective actions might be necessary; and
> — a PMCF plan as referred to in Part B of Annex XIV, or a justification as to why a PMCF is not applicable.

P6 `MDR:art:84`

> MDR Article 84 Post-market surveillance plan: The post-market surveillance system referred to in Article 83 shall be based on a post-market surveillance plan, the requirements for which are set out in Section 1.1 of Annex III. For devices other than custom-made devices, the post-market surveillance plan shall be part of the technical documentation specified in Annex II.

P8 `MDR:art:83:3`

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

P10 `MDR:rct:74`

> MDR Recital 74: Manufacturers should play an active role during the post-market phase by systematically and actively gathering information from post-market experience with their devices in order to update their technical documentation and cooperate with the national competent authorities in charge of vigilance and market surveillance activities. To this end, manufacturers should establish a comprehensive post-market surveillance system, set up under their quality management system and based on a post-market surveillance plan. Relevant data and information gathered through post-market surveillance, as well as lessons learned from any implemented preventive and/or corrective actions, should be used to update any relevant part of technical documentation, such as those relating to risk assessment and clinical evaluation, and should also serve the purpose of transparency.

P11 `MDR:art:83:1`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 1: For each device, manufacturers shall plan, establish, document, implement, maintain and update a post-market surveillance system in a manner that is proportionate to the risk class and appropriate for the type of device. That system shall be an integral part of the manufacturer's quality management system referred to in Article 10(9).

P12 `MDR:art:83:2`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 2: The post-market surveillance system shall be suited to actively and systematically gathering, recording and analysing relevant data on the quality, performance and safety of a device throughout its entire lifetime, and to drawing the necessary conclusions and to determining, implementing and monitoring any preventive and corrective actions.

## q68: units

**Question:** What does a manufacturer have to register in Eudamed about itself and about its device before selling it?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Before placing a device other than a custom-made device on the market, the manufacturer must register itself by submitting the information of Section 1 of Part A of Annex VI to the electronic system for economic operators, and before applying to the notified body where one is involved. (`MDR:art:31:1`)
  - Before placing the device on the market, the manufacturer must assign a Basic UDI-DI and provide it, with the other core data elements of Part B of Annex VI, to the UDI database. (`MDR:art:29:1`)
  - The manufacturer must also enter, or verify if already provided, the device information of Section 2 of Part A of Annex VI (except Section 2.2) in Eudamed and keep it updated. (`MDR:art:29:4`)
- reference answer: About itself, the manufacturer must submit the information of Annex VI Part A Section 1 to the economic operator registration system before placing a device on the market (and before applying to a notified body where one is involved). About the device, it must assign a Basic UDI-DI and provide it with the core data elements of Annex VI Part B to the UDI database, and enter or verify the device information of Annex VI Part A Section 2 (except 2.2) in Eudamed and keep it updated.
- second annotator's reason: P6 and P10 state what a manufacturer must register in Eudamed about a device and about itself, respectively, before placing the device on the market. P2, P7 and P14 state other information that a manufacturer must provide to Eudamed, but not all of it must be registered before placing the device on the market.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:33:6` | none | no |
| P2 | `MDR:art:27:3` | none | no |
| P3 | `MDR:art:31:3` | none | no |
| P4 | `MDR:art:33:1` | none | no |
| P5 | `MDR:rct:45` | none | no |
| P6 | `MDR:art:29:4` | gold | yes |
| P7 | `MDR:art:29:1` | gold | no |
| P8 | `MDR:rct:62` | none | no |
| P9 | `MDR:art:33:2` | none | no |
| P10 | `MDR:art:31:1` | gold | yes |
| P11 | `MDR:art:33:4` | none | no |
| P12 | `MDR:rct:46` | none | no |
| P13 | `MDR:art:14:2` | none | no |
| P14 | `MDR:art:29:3` | none | no |

P6 `MDR:art:29:4`

> MDR Article 29 Registration of devices, paragraph 4: Before placing a device on the market, other than a custom-made device, the manufacturer shall enter or if, already provided, verify in Eudamed the information referred to in Section 2 of Part A of Annex VI, with the exception of Section 2.2 thereof, and shall thereafter keep the information updated.

P7 `MDR:art:29:1`

> MDR Article 29 Registration of devices, paragraph 1: Before placing a device, other than a custom-made device, on the market, the manufacturer shall, in accordance with the rules of the issuing entity referred to in Article 27(2), assign a Basic UDI-DI as defined in Part C of Annex VI to the device and shall provide it to the UDI database together with the other core data elements referred to in Part B of Annex VI related to that device.

P10 `MDR:art:31:1`

> MDR Article 31 Registration of manufacturers, authorised representatives and importers, paragraph 1: Before placing a device, other than a custom-made device, on the market, manufacturers, authorised representatives and importers shall, in order to register, submit to the electronic system referred to in Article 30 the information referred to in Section 1 of Part A of Annex VI, provided that they have not already registered in accordance with this Article. In cases where the conformity assessment procedure requires the involvement of a notified body pursuant to Article 52, the information referred to in Section 1 of Part A of Annex VI shall be provided to that electronic system before applying to the notified body.

## q70: units

**Question:** Our AI diagnostic device already has a post-market surveillance system under the MDR. Can we use it for the AI Act's post-market monitoring too?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - For high-risk AI systems covered by the Section A Annex I legislation, such as the MDR, where a post-market monitoring system and plan already exist under that legislation, providers may integrate the AI Act post-market monitoring elements into them, using the Commission template, provided this achieves an equivalent level of protection. (`AIA:art:72:4`)
  - Under the MDR, manufacturers must have for each device a post-market surveillance system, proportionate to the risk class and appropriate for the type of device, as an integral part of the quality management system. (`MDR:art:83:1`)
- reference answer: Yes. The MDR already requires a post-market surveillance system for each device as part of the quality management system, and Article 72(4) of the AI Act lets providers integrate the AI Act post-market monitoring elements, using the Commission template, into that existing system and plan, provided this achieves an equivalent level of protection.
- second annotator's reason: P8 states that for high-risk AI systems covered by the MDR, providers can integrate the necessary elements of the AI Act's post-market monitoring system into their existing MDR post-market surveillance system, provided it achieves an equivalent level of protection. This directly answers the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:III:p1` | none | no |
| P2 | `AIA:rct:155` | none | no |
| P3 | `MDR:rct:74` | acceptable instead of MDR:art:83:1 | no |
| P4 | `AIA:art:72:2` | none | no |
| P5 | `AIA:art:72:3` | none | no |
| P6 | `AIA:art:75:1` | none | no |
| P7 | `MDR:art:85` | none | no |
| P8 | `AIA:art:72:4` | gold | yes |
| P9 | `MDR:art:83:3` | none | no |
| P10 | `MDR:art:83:4` | none | no |
| P11 | `MDR:art:83:1` | gold | no |
| P12 | `MDR:art:84` | none | no |
| P13 | `MDR:art:83:2` | none | no |
| P14 | `AIA:art:72:1` | none | no |

P3 `MDR:rct:74`

> MDR Recital 74: Manufacturers should play an active role during the post-market phase by systematically and actively gathering information from post-market experience with their devices in order to update their technical documentation and cooperate with the national competent authorities in charge of vigilance and market surveillance activities. To this end, manufacturers should establish a comprehensive post-market surveillance system, set up under their quality management system and based on a post-market surveillance plan. Relevant data and information gathered through post-market surveillance, as well as lessons learned from any implemented preventive and/or corrective actions, should be used to update any relevant part of technical documentation, such as those relating to risk assessment and clinical evaluation, and should also serve the purpose of transparency.

P8 `AIA:art:72:4`

> AIA Article 72 Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems, paragraph 4: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, where a post-market monitoring system and plan are already established under that legislation, in order to ensure consistency, avoid duplications and minimise additional burdens, providers shall have a choice of integrating, as appropriate, the necessary elements described in paragraphs 1, 2 and 3 using the template referred in paragraph 3 into systems and plans already existing under that legislation, provided that it achieves an equivalent level of protection.
> The first subparagraph of this paragraph shall also apply to high-risk AI systems referred to in point 5 of Annex III placed on the market or put into service by financial institutions that are subject to requirements under Union financial services law regarding their internal governance, arrangements or processes.

P11 `MDR:art:83:1`

> MDR Article 83 Post-market surveillance system of the manufacturer, paragraph 1: For each device, manufacturers shall plan, establish, document, implement, maintain and update a post-market surveillance system in a manner that is proportionate to the risk class and appropriate for the type of device. That system shall be an integral part of the manufacturer's quality management system referred to in Article 10(9).

## q72: units

**Question:** Can we train an AI system in a sandbox on personal data collected for something else, despite the GDPR's purpose limitation?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the GDPR's purpose limitation principle, personal data collected for specified, explicit and legitimate purposes may not be further processed in a manner incompatible with those purposes, except for archiving in the public interest, research or statistics under Article 89(1). (`GDPR:art:5:1`)
  - In an AI regulatory sandbox, personal data lawfully collected for other purposes may be processed solely to develop, train and test AI systems that safeguard a substantial public interest in public safety and health, the environment, energy sustainability, transport and critical infrastructure, or public administration and services. (`AIA:art:59:1:p1`)
  - All conditions must be met, including that the data are necessary for the Chapter III Section 2 requirements and anonymised, synthetic or other non-personal data would not do, that high risks to data subjects are monitored and can be stopped, that the data sit in a separate, isolated and protected environment accessible only to authorised persons, are not shared outside the sandbox, and lead to no measures or decisions affecting the data subjects. (`AIA:art:59:1:p1`)
  - The data must also be protected by appropriate measures and deleted when participation ends or the retention period expires, processing logs kept, the training and testing process documented in the technical documentation, and a short summary of the project published by the competent authorities. (`AIA:art:59:1:p2`)
- reference answer: Only within the limits of Article 59 of the AI Act. The GDPR normally forbids further processing incompatible with the original purpose, but in a sandbox personal data lawfully collected for other purposes may be used solely to develop, train and test AI systems that safeguard a substantial public interest (such as public health, the environment, energy, transport and critical infrastructure, or public administration). All conditions must be met, including that non-personal or synthetic data would not do, risks are monitored and processing can be stopped, the data stay isolated, protected and inside the sandbox with no decisions affecting the data subjects, are deleted at the end, logs and documentation are kept, and a project summary is published.
- second annotator's reason: P10 states that personal data lawfully collected for other purposes may be processed for developing, training, and testing AI systems in a sandbox under specific conditions, which aligns with the question. P5 provides additional context on the legal basis for using personal data in AI regulatory sandboxes, further supporting the answer. P6 outlines the GDPR's purpose limitation principle, which is relevant to understanding the exception provided in the AI Act.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:59:2` | none | no |
| P2 | `AIA:rct:139:p1` | none | no |
| P3 | `AIA:art:59:3` | none | no |
| P4 | `AIA:art:57:3` | none | no |
| P5 | `AIA:rct:140` | none | yes |
| P6 | `GDPR:art:5:1` | gold | yes |
| P7 | `AIA:art:3:p6` | none | no |
| P8 | `AIA:art:59:1:p2` | gold | no |
| P9 | `AIA:art:57:10` | none | no |
| P10 | `AIA:art:59:1:p1` | gold | yes |
| P11 | `AIA:rct:141` | none | no |
| P12 | `AIA:art:58:2:p2` | none | no |
| P13 | `AIA:rct:139:p2` | none | no |
| P14 | `GDPR:rct:50` | acceptable instead of GDPR:art:5:1 | no |

P5 `AIA:rct:140`

> AIA Recital 140: This Regulation should provide the legal basis for the providers and prospective providers in the AI regulatory sandbox to use personal data collected for other purposes for developing certain AI systems in the public interest within the AI regulatory sandbox, only under specified conditions, in accordance with Article 6(4) and Article 9(2), point (g), of Regulation (EU) 2016/679, and Articles 5, 6 and 10 of Regulation (EU) 2018/1725, and without prejudice to Article 4(2) and Article 10 of Directive (EU) 2016/680. All other obligations of data controllers and rights of data subjects under Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680 remain applicable. In particular, this Regulation should not provide a legal basis in the meaning of Article 22(2), point (b) of Regulation (EU) 2016/679 and Article 24(2), point (b) of Regulation (EU) 2018/1725. Providers and prospective providers in the AI regulatory sandbox should ensure appropriate safeguards and cooperate with the competent authorities, including by following their guidance and acting expeditiously and in good faith to adequately mitigate any identified significant risks to safety, health, and fundamental rights that may arise during the development, testing and experimentation in that sandbox.

P6 `GDPR:art:5:1`

> GDPR Article 5 Principles relating to processing of personal data, paragraph 1: Personal data shall be:
> (a) processed lawfully, fairly and in a transparent manner in relation to the data subject (‘lawfulness, fairness and transparency’);
> (b) collected for specified, explicit and legitimate purposes and not further processed in a manner that is incompatible with those purposes; further processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes shall, in accordance with Article 89(1), not be considered to be incompatible with the initial purposes (‘purpose limitation’);
> (c) adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed (‘data minimisation’);
> (d) accurate and, where necessary, kept up to date; every reasonable step must be taken to ensure that personal data that are inaccurate, having regard to the purposes for which they are processed, are erased or rectified without delay (‘accuracy’);
> (e) kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which the personal data are processed; personal data may be stored for longer periods insofar as the personal data will be processed solely for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) subject to implementation of the appropriate technical and organisational measures required by this Regulation in order to safeguard the rights and freedoms of the data subject (‘storage limitation’);
> (f) processed in a manner that ensures appropriate security of the personal data, including protection against unauthorised or unlawful processing and against accidental loss, destruction or damage, using appropriate technical or organisational measures (‘integrity and confidentiality’).

P8 `AIA:art:59:1:p2`

> AIA Article 59 Further processing of personal data for developing certain AI systems in the public interest in the AI regulatory sandbox, paragraph 1: (g) any personal data processed in the context of the sandbox are protected by means of appropriate technical and organisational measures and deleted once the participation in the sandbox has terminated or the personal data has reached the end of its retention period;
> (h) the logs of the processing of personal data in the context of the sandbox are kept for the duration of the participation in the sandbox, unless provided otherwise by Union or national law;
> (i) a complete and detailed description of the process and rationale behind the training, testing and validation of the AI system is kept together with the testing results as part of the technical documentation referred to in Annex IV;
> (j) a short summary of the AI project developed in the sandbox, its objectives and expected results is published on the website of the competent authorities; this obligation shall not cover sensitive operational data in relation to the activities of law enforcement, border control, immigration or asylum authorities.

P10 `AIA:art:59:1:p1`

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

P14 `GDPR:rct:50`

> GDPR Recital 50: The processing of personal data for purposes other than those for which the personal data were initially collected should be allowed only where the processing is compatible with the purposes for which the personal data were initially collected. In such a case, no legal basis separate from that which allowed the collection of the personal data is required. If the processing is necessary for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller, Union or Member State law may determine and specify the tasks and purposes for which the further processing should be regarded as compatible and lawful. Further processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes should be considered to be compatible lawful processing operations. The legal basis provided by Union or Member State law for the processing of personal data may also provide a legal basis for further processing. In order to ascertain whether a purpose of further processing is compatible with the purpose for which the personal data are initially collected, the controller, after having met all the requirements for the lawfulness of the original processing, should take into account, inter alia: any link between those purposes and the purposes of the intended further processing; the context in which the personal data have been collected, in particular the reasonable expectations of data subjects based on their relationship with the controller as to their further use; the nature of the personal data; the consequences of the intended further processing for data subjects; and the existence of appropriate safeguards in both the original and intended further processing operations.
> Where the data subject has given consent or the processing is based on Union or Member State law which constitutes a necessary and proportionate measure in a democratic society to safeguard, in particular, important objectives of general public interest, the controller should be allowed to further process the personal data irrespective of the compatibility of the purposes. In any case, the application of the principles set out in this Regulation and in particular the information of the data subject on those other purposes and on his or her rights including the right to object, should be ensured. Indicating possible criminal acts or threats to public security by the controller and transmitting the relevant personal data in individual cases or in several cases relating to the same criminal act or threats to public security to a competent authority should be regarded as being in the legitimate interest pursued by the controller. However, such transmission in the legitimate interest of the controller or further processing of personal data should be prohibited if the processing is not compatible with a legal, professional or other binding obligation of secrecy.

## q74: units

**Question:** A Canadian company offers a general-purpose AI model in the EU and tracks its European users. Which EU representatives must it name?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, before placing a general-purpose AI model on the Union market, a provider established in a third country must appoint, by written mandate, an authorised representative established in the Union. (`AIA:art:54:1`)
  - The GDPR applies to a controller not established in the Union that offers goods or services to, or monitors the behaviour of, data subjects in the Union. (`GDPR:art:3:2`)
  - Such a controller must designate in writing a representative in the Union. (`GDPR:art:27:1`)
- reference answer: Two. Under the AI Act it must appoint, by written mandate and before placing the model on the EU market, an authorised representative established in the Union. Because it offers services to and monitors the behaviour of people in the EU, the GDPR applies to it, so it must also designate in writing a GDPR representative in the Union.
- second annotator's reason: P14 states that providers of general-purpose AI models established in third countries must appoint an authorised representative in the Union before placing the model on the Union market. This directly answers the question about which EU representatives the Canadian company must name.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:97` | none | no |
| P2 | `AIA:art:53:1` | none | no |
| P3 | `AIA:art:54:3` | none | no |
| P4 | `GDPR:art:27:1` | gold | no |
| P5 | `AIA:rct:101` | none | no |
| P6 | `AIA:rct:106` | none | no |
| P7 | `AIA:art:2:1` | none | no |
| P8 | `GDPR:rct:80` | acceptable instead of GDPR:art:27:1 | no |
| P9 | `AIA:art:75:1` | none | no |
| P10 | `AIA:anx:V` | none | no |
| P11 | `GDPR:art:3:2` | gold | no |
| P12 | `AIA:rct:161` | none | no |
| P13 | `AIA:art:94` | none | no |
| P14 | `AIA:art:54:1` | gold | yes |

P4 `GDPR:art:27:1`

> GDPR Article 27 Representatives of controllers or processors not established in the Union, paragraph 1: Where Article 3(2) applies, the controller or the processor shall designate in writing a representative in the Union.

P8 `GDPR:rct:80`

> GDPR Recital 80: Where a controller or a processor not established in the Union is processing personal data of data subjects who are in the Union whose processing activities are related to the offering of goods or services, irrespective of whether a payment of the data subject is required, to such data subjects in the Union, or to the monitoring of their behaviour as far as their behaviour takes place within the Union, the controller or the processor should designate a representative, unless the processing is occasional, does not include processing, on a large scale, of special categories of personal data or the processing of personal data relating to criminal convictions and offences, and is unlikely to result in a risk to the rights and freedoms of natural persons, taking into account the nature, context, scope and purposes of the processing or if the controller is a public authority or body. The representative should act on behalf of the controller or the processor and may be addressed by any supervisory authority. The representative should be explicitly designated by a written mandate of the controller or of the processor to act on its behalf with regard to its obligations under this Regulation. The designation of such a representative does not affect the responsibility or liability of the controller or of the processor under this Regulation. Such a representative should perform its tasks according to the mandate received from the controller or processor, including cooperating with the competent supervisory authorities with regard to any action taken to ensure compliance with this Regulation. The designated representative should be subject to enforcement proceedings in the event of non-compliance by the controller or processor.

P11 `GDPR:art:3:2`

> GDPR Article 3 Territorial scope, paragraph 2: This Regulation applies to the processing of personal data of data subjects who are in the Union by a controller or processor not established in the Union, where the processing activities are related to:
> (a) the offering of goods or services, irrespective of whether a payment of the data subject is required, to such data subjects in the Union; or
> (b) the monitoring of their behaviour as far as their behaviour takes place within the Union.

P14 `AIA:art:54:1`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 1: Prior to placing a general-purpose AI model on the Union market, providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union.

## q76: invalid

**Question:** An employer uses AI to pick job applicants without human involvement. What must applicants be told under the AI Act and the GDPR?

- type: `cross_regulation`
- answerable: primary True, second None (invalid)
- key facts:
  - AI systems intended for the recruitment or selection of natural persons, including filtering applications and evaluating candidates, are high-risk systems under Annex III point 4(a). (`AIA:anx:III:p1`)
  - Deployers of Annex III high-risk AI systems that make or assist in making decisions about natural persons must inform those persons that they are subject to the use of the high-risk AI system. (`AIA:art:26:11`)
  - Under the GDPR, when collecting the applicants' data the controller must tell them of the existence of automated decision-making, including profiling, and give meaningful information about the logic involved and the significance and envisaged consequences of the processing. (`GDPR:art:13:2`)
- reference answer: Recruitment AI is high-risk under Annex III point 4(a), so under Article 26(11) of the AI Act the employer must inform applicants that they are subject to the use of a high-risk AI system. Under Article 13(2)(f) GDPR it must tell them, when collecting their data, that automated decision-making takes place and give meaningful information about the logic involved and its significance and envisaged consequences for them.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:5:1:p2` | none | - |
| P2 | `AIA:anx:III:p1` | gold | - |
| P3 | `GDPR:art:22:2` | none | - |
| P4 | `GDPR:art:13:2` | gold | - |
| P5 | `AIA:art:50:1` | none | - |
| P6 | `AIA:rct:119` | none | - |
| P7 | `AIA:rct:53:p1` | none | - |
| P8 | `AIA:art:26:11` | gold | - |
| P9 | `AIA:art:58:2:p1` | none | - |
| P10 | `AIA:rct:92` | none | - |
| P11 | `GDPR:rct:71:p1` | none | - |
| P12 | `AIA:rct:57` | acceptable instead of AIA:anx:III:p1 | - |
| P13 | `AIA:art:5:1:p1` | none | - |
| P14 | `AIA:rct:93` | acceptable instead of AIA:art:26:11 | - |

P2 `AIA:anx:III:p1`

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

P4 `GDPR:art:13:2`

> GDPR Article 13 Information to be provided where personal data are collected from the data subject, paragraph 2: In addition to the information referred to in paragraph 1, the controller shall, at the time when personal data are obtained, provide the data subject with the following further information necessary to ensure fair and transparent processing:
> (a) the period for which the personal data will be stored, or if that is not possible, the criteria used to determine that period;
> (b) the existence of the right to request from the controller access to and rectification or erasure of personal data or restriction of processing concerning the data subject or to object to processing as well as the right to data portability;
> (c) where the processing is based on point (a) of Article 6(1) or point (a) of Article 9(2), the existence of the right to withdraw consent at any time, without affecting the lawfulness of processing based on consent before its withdrawal;
> (d) the right to lodge a complaint with a supervisory authority;
> (e) whether the provision of personal data is a statutory or contractual requirement, or a requirement necessary to enter into a contract, as well as whether the data subject is obliged to provide the personal data and of the possible consequences of failure to provide such data;
> (f) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

P8 `AIA:art:26:11`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 11: Without prejudice to Article 50 of this Regulation, deployers of high-risk AI systems referred to in Annex III that make decisions or assist in making decisions related to natural persons shall inform the natural persons that they are subject to the use of the high-risk AI system. For high-risk AI systems used for law enforcement purposes Article 13 of Directive (EU) 2016/680 shall apply.

P12 `AIA:rct:57`

> AIA Recital 57: AI systems used in employment, workers management and access to self-employment, in particular for the recruitment and selection of persons, for making decisions affecting terms of the work-related relationship, promotion and termination of work-related contractual relationships, for allocating tasks on the basis of individual behaviour, personal traits or characteristics and for monitoring or evaluation of persons in work-related contractual relationships, should also be classified as high-risk, since those systems may have an appreciable impact on future career prospects, livelihoods of those persons and workers’ rights. Relevant work-related contractual relationships should, in a meaningful manner, involve employees and persons providing services through platforms as referred to in the Commission Work Programme 2021. Throughout the recruitment process and in the evaluation, promotion, or retention of persons in work-related contractual relationships, such systems may perpetuate historical patterns of discrimination, for example against women, certain age groups, persons with disabilities, or persons of certain racial or ethnic origins or sexual orientation. AI systems used to monitor the performance and behaviour of such persons may also undermine their fundamental rights to data protection and privacy.

P14 `AIA:rct:93`

> AIA Recital 93: Whilst risks related to AI systems can result from the way such systems are designed, risks can as well stem from how such AI systems are used. Deployers of high-risk AI system therefore play a critical role in ensuring that fundamental rights are protected, complementing the obligations of the provider when developing the AI system. Deployers are best placed to understand how the high-risk AI system will be used concretely and can therefore identify potential significant risks that were not foreseen in the development phase, due to a more precise knowledge of the context of use, the persons or groups of persons likely to be affected, including vulnerable groups. Deployers of high-risk AI systems listed in an annex to this Regulation also play a critical role in informing natural persons and should, when they make decisions or assist in making decisions related to natural persons, where applicable, inform the natural persons that they are subject to the use of the high-risk AI system. This information should include the intended purpose and the type of decisions it makes. The deployer should also inform the natural persons about their right to an explanation provided under this Regulation. With regard to high-risk AI systems used for law enforcement purposes, that obligation should be implemented in accordance with Article 13 of Directive (EU) 2016/680.

## q90: answerability

**Question:** What is the minimum AES key length the GDPR requires for stored personal data?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The GDPR sets no algorithm or key length: the controller and processor must implement appropriate technical and organisational measures ensuring a level of security appropriate to the risk, taking into account the state of the art, costs and the nature, scope, context and purposes of processing, including as appropriate pseudonymisation and encryption. (`GDPR:art:32:1`)
- reference answer: The GDPR sets no key length or algorithm. It requires appropriate technical and organisational measures giving a level of security appropriate to the risk, taking into account the state of the art and implementation costs, including as appropriate pseudonymisation and encryption of personal data.
- second annotator's reason: None of the passages mention a minimum AES key length required by the GDPR for stored personal data. The GDPR emphasizes the use of encryption as a security measure but does not specify key lengths.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:86` | none | no |
| P2 | `GDPR:rct:49` | none | no |
| P3 | `GDPR:art:34:3` | none | no |
| P4 | `GDPR:rct:83` | acceptable instead of GDPR:art:32:1 | no |
| P5 | `GDPR:art:34:1` | none | no |
| P6 | `GDPR:art:33:3` | none | no |
| P7 | `GDPR:art:5:1` | none | no |
| P8 | `GDPR:art:4:p1` | none | no |
| P9 | `GDPR:art:13:2` | none | no |
| P10 | `GDPR:art:34:2` | none | no |
| P11 | `GDPR:rct:39` | none | no |
| P12 | `GDPR:art:32:1` | gold | no |
| P13 | `GDPR:rct:85` | none | no |
| P14 | `GDPR:art:33:1` | none | no |

P4 `GDPR:rct:83`

> GDPR Recital 83: In order to maintain security and to prevent processing in infringement of this Regulation, the controller or processor should evaluate the risks inherent in the processing and implement measures to mitigate those risks, such as encryption. Those measures should ensure an appropriate level of security, including confidentiality, taking into account the state of the art and the costs of implementation in relation to the risks and the nature of the personal data to be protected. In assessing data security risk, consideration should be given to the risks that are presented by personal data processing, such as accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data transmitted, stored or otherwise processed which may in particular lead to physical, material or non-material damage.

P12 `GDPR:art:32:1`

> GDPR Article 32 Security of processing, paragraph 1: Taking into account the state of the art, the costs of implementation and the nature, scope, context and purposes of processing as well as the risk of varying likelihood and severity for the rights and freedoms of natural persons, the controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, including inter alia as appropriate:
> (a) the pseudonymisation and encryption of personal data;
> (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services;
> (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident;
> (d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing.

## v04: units

**Question:** Can someone participating in real-world testing of a high-risk AI system stop their participation and request their data be deleted without providing a reason?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Subjects of testing in real world conditions, or their legally designated representative, may withdraw from the testing at any time, without any resulting detriment and without having to give any justification, by revoking their informed consent. (`AIA:art:60:5`)
  - They may request the immediate and permanent deletion of their personal data. (`AIA:art:60:5`)
- reference answer: Yes. A subject, or their legally designated representative, may withdraw at any time without detriment and without giving any reason by revoking their informed consent, and may ask for the immediate and permanent deletion of their personal data.
- second annotator's reason: P13 states that subjects of real-world testing can withdraw from the testing at any time without justification and request the immediate and permanent deletion of their personal data. P8 supports this by mentioning that personal data should be deleted when subjects withdraw their consent. P14 also mentions the right to withdraw from testing without justification.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:10:6` | none | no |
| P2 | `AIA:art:60:1` | none | no |
| P3 | `AIA:art:60:2` | none | no |
| P4 | `AIA:art:60:7` | none | no |
| P5 | `AIA:art:80:1` | none | no |
| P6 | `AIA:art:60:3` | none | no |
| P7 | `AIA:art:60:4:p2` | none | no |
| P8 | `AIA:rct:141` | none | yes |
| P9 | `AIA:art:59:1:p2` | none | no |
| P10 | `AIA:art:20:1` | none | no |
| P11 | `AIA:art:60:4:p1` | none | no |
| P12 | `AIA:art:60:8` | none | no |
| P13 | `AIA:art:60:5` | gold | yes |
| P14 | `AIA:art:61:1` | none | yes |

P8 `AIA:rct:141`

> AIA Recital 141: In order to accelerate the process of development and the placing on the market of the high-risk AI systems listed in an annex to this Regulation, it is important that providers or prospective providers of such systems may also benefit from a specific regime for testing those systems in real world conditions, without participating in an AI regulatory sandbox. However, in such cases, taking into account the possible consequences of such testing on individuals, it should be ensured that appropriate and sufficient guarantees and conditions are introduced by this Regulation for providers or prospective providers. Such guarantees should include, inter alia, requesting informed consent of natural persons to participate in testing in real world conditions, with the exception of law enforcement where the seeking of informed consent would prevent the AI system from being tested. Consent of subjects to participate in such testing under this Regulation is distinct from, and without prejudice to, consent of data subjects for the processing of their personal data under the relevant data protection law. It is also important to minimise the risks and enable oversight by competent authorities and therefore require prospective providers to have a real-world testing plan submitted to competent market surveillance authority, register the testing in dedicated sections in the EU database subject to some limited exceptions, set limitations on the period for which the testing can be done and require additional safeguards for persons belonging to certain vulnerable groups, as well as a written agreement defining the roles and responsibilities of prospective providers and deployers and effective oversight by competent personnel involved in the real world testing. Furthermore, it is appropriate to envisage additional safeguards to ensure that the predictions, recommendations or decisions of the AI system can be effectively reversed and disregarded and that personal data is protected and is deleted when the subjects have withdrawn their consent to participate in the testing without prejudice to their rights as data subjects under the Union data protection law. As regards transfer of data, it is also appropriate to envisage that data collected and processed for the purpose of testing in real-world conditions should be transferred to third countries only where appropriate and applicable safeguards under Union law are implemented, in particular in accordance with bases for transfer of personal data under Union law on data protection, while for non-personal data appropriate safeguards are put in place in accordance with Union law, such as Regulations (EU) 2022/868 and (EU) 2023/2854 of the European Parliament and of the Council.

P13 `AIA:art:60:5`

> AIA Article 60 Testing of high-risk AI systems in real world conditions outside AI regulatory sandboxes, paragraph 5: Any subjects of the testing in real world conditions, or their legally designated representative, as appropriate, may, without any resulting detriment and without having to provide any justification, withdraw from the testing at any time by revoking their informed consent and may request the immediate and permanent deletion of their personal data. The withdrawal of the informed consent shall not affect the activities already carried out.

P14 `AIA:art:61:1`

> AIA Article 61 Informed consent to participate in testing in real world conditions outside AI regulatory sandboxes, paragraph 1: For the purpose of testing in real world conditions under Article 60, freely-given informed consent shall be obtained from the subjects of testing prior to their participation in such testing and after their having been duly informed with concise, clear, relevant, and understandable information regarding:
> (a) the nature and objectives of the testing in real world conditions and the possible inconvenience that may be linked to their participation;
> (b) the conditions under which the testing in real world conditions is to be conducted, including the expected duration of the subject or subjects’ participation;
> (c) their rights, and the guarantees regarding their participation, in particular their right to refuse to participate in, and the right to withdraw from, testing in real world conditions at any time without any resulting detriment and without having to provide any justification;
> (d) the arrangements for requesting the reversal or the disregarding of the predictions, recommendations or decisions of the AI system;
> (e) the Union-wide unique single identification number of the testing in real world conditions in accordance with Article 60(4) point (c), and the contact details of the provider or its legal representative from whom further information can be obtained.

## v07: units

**Question:** When the Commission carries out evaluations and reviews, what inputs from other bodies must it take into account?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - In its evaluations and reviews of the AI Act, the Commission must take into account the positions and findings of the Board. (`AIA:art:112:9`)
  - It must take into account the positions and findings of the European Parliament. (`AIA:art:112:9`)
  - It must take into account the positions and findings of the Council. (`AIA:art:112:9`)
  - It must take into account the positions and findings of other relevant bodies or sources. (`AIA:art:112:9`)
- reference answer: It must take into account the positions and findings of the Board, the European Parliament, the Council and other relevant bodies or sources.
- second annotator's reason: P7 and P11 explicitly state that the Commission must take into account the positions and findings of the European Parliament, the Council, and other relevant bodies or sources when carrying out evaluations and reviews. P1 also supports this by mentioning that the Commission should consider the views and findings of the European Parliament, the Council, and other relevant bodies and sources in its periodic reviews.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:106` | none | yes |
| P2 | `MDR:art:78:13` | none | no |
| P3 | `AIA:art:92:3` | none | no |
| P4 | `MDR:art:48:3` | none | no |
| P5 | `MDR:art:48:5` | none | no |
| P6 | `MDR:art:48:2` | none | no |
| P7 | `AIA:art:112:9` | gold | yes |
| P8 | `AIA:art:92:2` | none | no |
| P9 | `AIA:art:92:6` | none | no |
| P10 | `AIA:art:112:8` | none | no |
| P11 | `GDPR:art:97:4` | none | yes |
| P12 | `MDR:art:106:11` | none | no |
| P13 | `GDPR:art:97:2` | none | no |
| P14 | `MDR:art:48:1` | none | no |

P1 `GDPR:rct:106`

> GDPR Recital 106: The Commission should monitor the functioning of decisions on the level of protection in a third country, a territory or specified sector within a third country, or an international organisation, and monitor the functioning of decisions adopted on the basis of Article 25(6) or Article 26(4) of Directive 95/46/EC. In its adequacy decisions, the Commission should provide for a periodic review mechanism of their functioning. That periodic review should be conducted in consultation with the third country or international organisation in question and take into account all relevant developments in the third country or international organisation. For the purposes of monitoring and of carrying out the periodic reviews, the Commission should take into consideration the views and findings of the European Parliament and of the Council as well as of other relevant bodies and sources. The Commission should evaluate, within a reasonable time, the functioning of the latter decisions and report any relevant findings to the Committee within the meaning of Regulation (EU) No 182/2011 of the European Parliament and of the Council as established under this Regulation, to the European Parliament and to the Council.

P7 `AIA:art:112:9`

> AIA Article 112 Evaluation and review, paragraph 9: In carrying out the evaluations and reviews referred to in paragraphs 1 to 7, the Commission shall take into account the positions and findings of the Board, of the European Parliament, of the Council, and of other relevant bodies or sources.

P11 `GDPR:art:97:4`

> GDPR Article 97 Commission reports, paragraph 4: In carrying out the evaluations and reviews referred to in paragraphs 1 and 2, the Commission shall take into account the positions and findings of the European Parliament, of the Council, and of other relevant bodies or sources.

## v08: units

**Question:** Can EU member states charge fees for Medical Device Regulation activities, and if so, what rules apply to setting those amounts?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - The MDR does not prevent Member States from levying fees for the activities it sets out, provided that the level of the fees is set in a transparent manner and on the basis of cost-recovery principles. (`MDR:art:111:1`)
- reference answer: Yes. Member States may levy fees for the activities set out in the MDR, provided the level of the fees is set transparently and on the basis of cost-recovery principles.
- second annotator's reason: Passages P2, P4, and P11 state the rules for EU member states charging fees for Medical Device Regulation activities. P2 and P11 mention the right of member states to levy fees and the need for transparency, while P4 specifies the procedure for informing the Commission and other member states before setting the fees.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:95:6` | none | no |
| P2 | `MDR:rct:88` | none | yes |
| P3 | `MDR:rct:98` | none | no |
| P4 | `MDR:art:111:2` | none | yes |
| P5 | `MDR:art:6:2` | none | no |
| P6 | `MDR:rct:45` | none | no |
| P7 | `MDR:rct:86` | none | no |
| P8 | `AIA:art:69:2` | none | no |
| P9 | `MDR:art:1:7` | none | no |
| P10 | `MDR:rct:6` | none | no |
| P11 | `MDR:art:111:1` | gold | yes |
| P12 | `MDR:art:102:2` | none | no |
| P13 | `MDR:rct:10` | none | no |
| P14 | `MDR:art:26` | none | no |

P2 `MDR:rct:88`

> MDR Recital 88: Whilst this Regulation should not affect the right of Member States to levy fees for activities at national level, Member States should, in order to ensure transparency, inform the Commission and the other Member States before they decide on the level and structure of such fees. In order to further ensure transparency, the structure and level of the fees should be publicly available on request.

P4 `MDR:art:111:2`

> MDR Article 111 Levying of fees, paragraph 2: Member States shall inform the Commission and the other Member States at least three months before the structure and level of fees is to be adopted. The structure and level of fees shall be made publicly available on request.

P11 `MDR:art:111:1`

> MDR Article 111 Levying of fees, paragraph 1: This Regulation shall be without prejudice to the possibility for Member States to levy fees for the activities set out in this Regulation, provided that the level of the fees is set in a transparent manner and on the basis of cost-recovery principles.

## v13: units

**Question:** Who sets the penalties for breaking the MDR, and who imposes the administrative fines for breaking the GDPR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the MDR, the Member States lay down the rules on penalties for infringements and take the measures needed to implement them; the penalties must be effective, proportionate and dissuasive. (`MDR:art:113`)
  - Under the GDPR, each supervisory authority ensures that administrative fines for infringements are, in each individual case, effective, proportionate and dissuasive. (`GDPR:art:83:1`)
- reference answer: Under the MDR, each Member State lays down the rules on penalties for infringements and ensures they are implemented, and the penalties must be effective, proportionate and dissuasive. Under the GDPR, administrative fines are imposed by the supervisory authorities, each of which must ensure that the fines are effective, proportionate and dissuasive in each individual case.
- second annotator's reason: P2 states that Member States set penalties for breaking the MDR. P1, P4, P9, and P12 state that supervisory authorities impose GDPR fines, with Member States' role limited to deciding whether public authorities can be fined. P1 also mentions that in legal systems without administrative fines, courts may impose them, but this does not contradict the supervisory authorities' primary role.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:83:9` | none | yes |
| P2 | `MDR:art:113` | gold | yes |
| P3 | `GDPR:art:83:4` | none | no |
| P4 | `GDPR:rct:150` | none | yes |
| P5 | `GDPR:rct:151` | none | no |
| P6 | `GDPR:art:83:2` | none | no |
| P7 | `GDPR:art:84:1` | none | no |
| P8 | `MDR:rct:87` | acceptable instead of MDR:art:113 | no |
| P9 | `GDPR:art:83:7` | none | yes |
| P10 | `GDPR:rct:152` | none | no |
| P11 | `GDPR:art:83:6` | none | no |
| P12 | `GDPR:art:83:1` | gold | yes |
| P13 | `GDPR:art:83:5` | none | no |
| P14 | `GDPR:art:83:3` | none | no |

P1 `GDPR:art:83:9`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 9: Where the legal system of the Member State does not provide for administrative fines, this Article may be applied in such a manner that the fine is initiated by the competent supervisory authority and imposed by competent national courts, while ensuring that those legal remedies are effective and have an equivalent effect to the administrative fines imposed by supervisory authorities. In any event, the fines imposed shall be effective, proportionate and dissuasive. Those Member States shall notify to the Commission the provisions of their laws which they adopt pursuant to this paragraph by 25 May 2018 and, without delay, any subsequent amendment law or amendment affecting them.

P2 `MDR:art:113`

> MDR Article 113 Penalties: The Member States shall lay down the rules on penalties applicable for infringement of the provisions of this Regulation and shall take all measures necessary to ensure that they are implemented. The penalties provided for shall be effective, proportionate, and dissuasive. The Member States shall notify the Commission of those rules and of those measures by 25 February 2020 and shall notify it, without delay, of any subsequent amendment affecting them.

P4 `GDPR:rct:150`

> GDPR Recital 150: In order to strengthen and harmonise administrative penalties for infringements of this Regulation, each supervisory authority should have the power to impose administrative fines. This Regulation should indicate infringements and the upper limit and criteria for setting the related administrative fines, which should be determined by the competent supervisory authority in each individual case, taking into account all relevant circumstances of the specific situation, with due regard in particular to the nature, gravity and duration of the infringement and of its consequences and the measures taken to ensure compliance with the obligations under this Regulation and to prevent or mitigate the consequences of the infringement. Where administrative fines are imposed on an undertaking, an undertaking should be understood to be an undertaking in accordance with Articles 101 and 102 TFEU for those purposes. Where administrative fines are imposed on persons that are not an undertaking, the supervisory authority should take account of the general level of income in the Member State as well as the economic situation of the person in considering the appropriate amount of the fine. The consistency mechanism may also be used to promote a consistent application of administrative fines. It should be for the Member States to determine whether and to which extent public authorities should be subject to administrative fines. Imposing an administrative fine or giving a warning does not affect the application of other powers of the supervisory authorities or of other penalties under this Regulation.

P8 `MDR:rct:87`

> MDR Recital 87: Member States should take all necessary measures to ensure that the provisions of this Regulation are implemented, including by laying down effective, proportionate and dissuasive penalties for their infringement.

P9 `GDPR:art:83:7`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 7: Without prejudice to the corrective powers of supervisory authorities pursuant to Article 58(2), each Member State may lay down the rules on whether and to what extent administrative fines may be imposed on public authorities and bodies established in that Member State.

P12 `GDPR:art:83:1`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 1: Each supervisory authority shall ensure that the imposition of administrative fines pursuant to this Article in respect of infringements of this Regulation referred to in paragraphs 4, 5 and 6 shall in each individual case be effective, proportionate and dissuasive.

## v14: answerability

**Question:** How many people must a provider of high-risk AI systems have working on its quality management system?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no number: the implementation of the quality management system must be proportionate to the size of the provider's organisation, while respecting the degree of rigour and the level of protection required for the compliance of its high-risk AI systems. (`AIA:art:17:2`)
- reference answer: The AI Act sets no number of staff. The quality management system must be proportionate to the size of the provider's organisation, but the provider must still respect the degree of rigour and level of protection needed to make its high-risk AI systems compliant.
- second annotator's reason: None of the passages specify the number of people required to work on the quality management system for providers of high-risk AI systems. The passages focus on the requirements and responsibilities related to the quality management system but do not mention staffing numbers.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:66` | none | no |
| P2 | `AIA:art:25:1` | none | no |
| P3 | `AIA:art:14:1` | none | no |
| P4 | `AIA:rct:65` | none | no |
| P5 | `AIA:art:9:10` | none | no |
| P6 | `AIA:art:16` | none | no |
| P7 | `AIA:art:17:1` | none | no |
| P8 | `AIA:rct:81` | none | no |
| P9 | `AIA:art:9:6` | none | no |
| P10 | `AIA:art:17:3` | none | no |
| P11 | `AIA:art:9:1` | none | no |
| P12 | `AIA:art:17:2` | gold | no |
| P13 | `AIA:art:25:4` | none | no |
| P14 | `AIA:art:9:8` | none | no |

P12 `AIA:art:17:2`

> AIA Article 17 Quality management system, paragraph 2: The implementation of the aspects referred to in paragraph 1 shall be proportionate to the size of the provider’s organisation. Providers shall, in any event, respect the degree of rigour and the level of protection required to ensure the compliance of their high-risk AI systems with this Regulation.

## v15: answerability

**Question:** What is the maximum length of a privacy notice under the GDPR?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The GDPR sets no length: information to data subjects must be provided in a concise, transparent, intelligible and easily accessible form, using clear and plain language, in particular for information addressed specifically to a child. (`GDPR:art:12:1`)
- reference answer: The GDPR sets no maximum length. The information must be concise, transparent, intelligible and easily accessible, in clear and plain language, in particular when it is addressed to a child.
- second annotator's reason: None of the provided passages mention a maximum length for a privacy notice under the GDPR. The passages focus on data breach notifications, certification, and general principles of transparency and communication, but do not address the specific length of privacy notices.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:86` | none | no |
| P2 | `GDPR:art:33:3` | none | no |
| P3 | `GDPR:art:33:1` | none | no |
| P4 | `GDPR:art:19` | none | no |
| P5 | `GDPR:rct:85` | none | no |
| P6 | `GDPR:art:34:2` | none | no |
| P7 | `GDPR:rct:58` | acceptable instead of GDPR:art:12:1 | no |
| P8 | `GDPR:art:33:2` | none | no |
| P9 | `GDPR:art:43:4` | none | no |
| P10 | `GDPR:art:12:3` | none | no |
| P11 | `GDPR:art:33:4` | none | no |
| P12 | `GDPR:art:14:3` | none | no |
| P13 | `GDPR:art:42:7` | none | no |
| P14 | `GDPR:art:12:1` | gold | no |

P7 `GDPR:rct:58`

> GDPR Recital 58: The principle of transparency requires that any information addressed to the public or to the data subject be concise, easily accessible and easy to understand, and that clear and plain language and, additionally, where appropriate, visualisation be used. Such information could be provided in electronic form, for example, when addressed to the public, through a website. This is of particular relevance in situations where the proliferation of actors and the technological complexity of practice make it difficult for the data subject to know and understand whether, by whom and for what purpose personal data relating to him or her are being collected, such as in the case of online advertising. Given that children merit specific protection, any information and communication, where processing is addressed to a child, should be in such a clear and plain language that the child can easily understand.

P14 `GDPR:art:12:1`

> GDPR Article 12 Transparent information, communication and modalities for the exercise of the rights of the data subject, paragraph 1: The controller shall take appropriate measures to provide any information referred to in Articles 13 and 14 and any communication under Articles 15 to 22 and 34 relating to processing to the data subject in a concise, transparent, intelligible and easily accessible form, using clear and plain language, in particular for any information addressed specifically to a child. The information shall be provided in writing, or by other means, including, where appropriate, by electronic means. When requested by the data subject, the information may be provided orally, provided that the identity of the data subject is proven by other means.

## v16: answerability

**Question:** For how many years must a hospital keep the UDIs of the class III implants it receives?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The MDR sets no period: health institutions must store and keep, preferably by electronic means, the UDI of the class III implantable devices they have supplied or have been supplied with. (`MDR:art:27:9`)
- reference answer: The MDR sets no number of years. Health institutions must store and keep, preferably electronically, the UDI of the class III implantable devices they have supplied or received.
- second annotator's reason: None of the passages provide a specific retention period for hospitals to keep the UDIs of class III implants. P7 mentions that health institutions must store and keep the UDI of class III implantable devices, but it does not specify the duration. Other passages (P1, P2, P4, P11) mention retention periods for manufacturers or authorized representatives, but not for hospitals.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:IX:s12` | none | no |
| P2 | `MDR:anx:X:s7` | none | no |
| P3 | `MDR:art:27:8` | none | no |
| P4 | `MDR:anx:XI:s9` | none | no |
| P5 | `MDR:art:123:3:p2` | none | no |
| P6 | `MDR:anx:VIII:s11` | none | no |
| P7 | `MDR:art:27:9` | gold | no |
| P8 | `AIA:art:18:1` | none | no |
| P9 | `AIA:art:23:5` | none | no |
| P10 | `MDR:art:27:2` | none | no |
| P11 | `MDR:art:10:8` | none | no |
| P12 | `MDR:art:18:3` | none | no |
| P13 | `MDR:rct:97` | none | no |
| P14 | `MDR:art:27:7` | none | no |

P7 `MDR:art:27:9`

> MDR Article 27 Unique Device Identification system, paragraph 9: Health institutions shall store and keep preferably by electronic means the UDI of the devices which they have supplied or with which they have been supplied, if those devices belong to class III implantable devices.
> For devices other than class III implantable devices, Member States shall encourage, and may require, health institutions to store and keep, preferably by electronic means, the UDI of the devices with which they have been supplied.
> Member States shall encourage, and may require, healthcare professionals to store and keep preferably by electronic means, the UDI of the devices with which they have been supplied with.
