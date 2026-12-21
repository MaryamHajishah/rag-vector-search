# Second annotation, dev: 42 disagreements

Written by `python eval/gold/second_annotation.py disagreements`. Primary: claude. Second: cohere/command-a-03-2025. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `dev_adjudication.answers.jsonl`, one JSON object per line.

## q07: units

**Question:** Can I make a company delete all the personal data it has about me?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - You can have your personal data erased without undue delay only where one of the grounds applies: the data are no longer necessary for their purpose, you withdraw consent and there is no other legal ground, you object under Article 21 and there are no overriding legitimate grounds (or you object to direct marketing), the data were processed unlawfully, erasure is required by a legal obligation, or the data were collected for information society services offered to a child. (`GDPR:art:17:1`)
  - The right does not apply to the extent that processing is necessary for freedom of expression and information, for a legal obligation or a task in the public interest or official authority, for public health, for archiving, research or statistics, or for legal claims. (`GDPR:art:17:3`)
- reference answer: Only on one of the grounds of Article 17(1): the data are no longer necessary, you withdraw consent and there is no other legal ground, you object and there are no overriding legitimate grounds (or you object to direct marketing), the processing is unlawful, a legal obligation requires erasure, or the data were collected for information society services offered to a child. The company need not erase data to the extent that processing is necessary for freedom of expression, a legal obligation or public-interest task, public health, archiving, research or statistics, or legal claims.
- second annotator's reason: P2 lists the conditions under which a data subject has the right to erasure of personal data. P5 lists exceptions to this right. Together, they state the answer.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:66` | none | no |
| P2 | `GDPR:art:17:1` | gold | yes |
| P3 | `GDPR:rct:85` | none | no |
| P4 | `GDPR:rct:33` | none | no |
| P5 | `GDPR:art:17:3` | gold | yes |
| P6 | `GDPR:art:17:2` | none | no |
| P7 | `GDPR:art:13:2` | none | no |
| P8 | `GDPR:rct:65` | acceptable instead of GDPR:art:17:3 | no |
| P9 | `GDPR:art:19` | none | no |
| P10 | `GDPR:rct:70` | none | no |
| P11 | `GDPR:rct:18` | none | no |
| P12 | `GDPR:rct:28` | none | no |
| P13 | `GDPR:rct:29` | none | no |
| P14 | `GDPR:rct:155` | none | no |

P2 `GDPR:art:17:1`

> GDPR Article 17 Right to erasure (‘right to be forgotten’), paragraph 1: The data subject shall have the right to obtain from the controller the erasure of personal data concerning him or her without undue delay and the controller shall have the obligation to erase personal data without undue delay where one of the following grounds applies:
> (a) the personal data are no longer necessary in relation to the purposes for which they were collected or otherwise processed;
> (b) the data subject withdraws consent on which the processing is based according to point (a) of Article 6(1), or point (a) of Article 9(2), and where there is no other legal ground for the processing;
> (c) the data subject objects to the processing pursuant to Article 21(1) and there are no overriding legitimate grounds for the processing, or the data subject objects to the processing pursuant to Article 21(2);
> (d) the personal data have been unlawfully processed;
> (e) the personal data have to be erased for compliance with a legal obligation in Union or Member State law to which the controller is subject;
> (f) the personal data have been collected in relation to the offer of information society services referred to in Article 8(1).

P5 `GDPR:art:17:3`

> GDPR Article 17 Right to erasure (‘right to be forgotten’), paragraph 3: Paragraphs 1 and 2 shall not apply to the extent that processing is necessary:
> (a) for exercising the right of freedom of expression and information;
> (b) for compliance with a legal obligation which requires processing by Union or Member State law to which the controller is subject or for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller;
> (c) for reasons of public interest in the area of public health in accordance with points (h) and (i) of Article 9(2) as well as Article 9(3);
> (d) for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) in so far as the right referred to in paragraph 1 is likely to render impossible or seriously impair the achievement of the objectives of that processing; or
> (e) for the establishment, exercise or defence of legal claims.

P8 `GDPR:rct:65`

> GDPR Recital 65: A data subject should have the right to have personal data concerning him or her rectified and a ‘right to be forgotten’ where the retention of such data infringes this Regulation or Union or Member State law to which the controller is subject. In particular, a data subject should have the right to have his or her personal data erased and no longer processed where the personal data are no longer necessary in relation to the purposes for which they are collected or otherwise processed, where a data subject has withdrawn his or her consent or objects to the processing of personal data concerning him or her, or where the processing of his or her personal data does not otherwise comply with this Regulation. That right is relevant in particular where the data subject has given his or her consent as a child and is not fully aware of the risks involved by the processing, and later wants to remove such personal data, especially on the internet. The data subject should be able to exercise that right notwithstanding the fact that he or she is no longer a child. However, the further retention of the personal data should be lawful where it is necessary, for exercising the right of freedom of expression and information, for compliance with a legal obligation, for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller, on the grounds of public interest in the area of public health, for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes, or for the establishment, exercise or defence of legal claims.

## q09: units

**Question:** What is the maximum GDPR fine for a company?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - The highest GDPR fines are up to EUR 20 000 000 or, for an undertaking, up to 4 % of its total worldwide annual turnover of the preceding financial year, whichever is higher. (`GDPR:art:83:5`)
- reference answer: Up to EUR 20 000 000 or, for an undertaking, up to 4 % of its total worldwide annual turnover of the preceding financial year, whichever is higher.
- second annotator's reason: Passages P4, P9, and P10 state the maximum GDPR fines for different types of infringements. P4 and P9 mention fines up to 20,000,000 EUR or 4% of total worldwide annual turnover, whichever is higher, for specific infringements. P10 mentions fines up to 10,000,000 EUR or 2% of total worldwide annual turnover, whichever is higher, for other infringements. These passages provide the necessary information to answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:42:7` | none | no |
| P2 | `GDPR:art:83:9` | none | no |
| P3 | `GDPR:rct:151` | none | no |
| P4 | `GDPR:art:83:5` | gold | yes |
| P5 | `AIA:art:100:1` | none | no |
| P6 | `GDPR:art:84:1` | none | no |
| P7 | `GDPR:art:47:2:p1` | none | no |
| P8 | `GDPR:art:83:2` | none | no |
| P9 | `GDPR:art:83:6` | acceptable instead of GDPR:art:83:5 | yes |
| P10 | `GDPR:art:83:4` | none | yes |
| P11 | `GDPR:art:83:3` | none | no |
| P12 | `AIA:art:101:1` | none | no |
| P13 | `GDPR:rct:148` | none | no |
| P14 | `GDPR:rct:150` | none | no |

P4 `GDPR:art:83:5`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 5: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the basic principles for processing, including conditions for consent, pursuant to Articles 5, 6, 7 and 9;
> (b) the data subjects' rights pursuant to Articles 12 to 22;
> (c) the transfers of personal data to a recipient in a third country or an international organisation pursuant to Articles 44 to 49;
> (d) any obligations pursuant to Member State law adopted under Chapter IX;
> (e) non-compliance with an order or a temporary or definitive limitation on processing or the suspension of data flows by the supervisory authority pursuant to Article 58(2) or failure to provide access in violation of Article 58(1).

P9 `GDPR:art:83:6`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 6: Non-compliance with an order by the supervisory authority as referred to in Article 58(2) shall, in accordance with paragraph 2 of this Article, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher.

P10 `GDPR:art:83:4`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 4: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 10 000 000 EUR, or in the case of an undertaking, up to 2 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the obligations of the controller and the processor pursuant to Articles 8, 11, 25 to 39 and 42 and 43;
> (b) the obligations of the certification body pursuant to Articles 42 and 43;
> (c) the obligations of the monitoring body pursuant to Article 41(4).

## q11: units

**Question:** What risk classes are there for medical devices?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - Medical devices are divided into classes I, IIa, IIb and III, taking into account their intended purpose and inherent risks. (`MDR:art:51:1`)
- reference answer: Medical devices are divided into classes I, IIa, IIb and III, according to their intended purpose and inherent risks.
- second annotator's reason: The passages P3, P4, P5, P6, P8, P9, P13, and P14 provide information on the risk classes for medical devices, specifically mentioning classes I, IIa, IIb, and III. These passages outline the classification rules based on the intended purpose and inherent risks of the devices.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:I:s16` | none | no |
| P2 | `MDR:anx:VIII:s23` | none | yes |
| P3 | `MDR:art:51:1` | gold | yes |
| P4 | `MDR:anx:VIII:s13` | none | yes |
| P5 | `MDR:anx:VIII:s18` | none | yes |
| P6 | `MDR:anx:VIII:s10` | none | yes |
| P7 | `MDR:rct:6` | none | no |
| P8 | `MDR:anx:VIII:s19` | none | yes |
| P9 | `MDR:anx:VIII:s9` | none | yes |
| P10 | `MDR:rct:58` | none | no |
| P11 | `MDR:anx:I:s17` | none | no |
| P12 | `MDR:anx:I:s20` | none | no |
| P13 | `MDR:anx:VIII:s25` | none | yes |
| P14 | `MDR:anx:VIII:s11` | none | yes |

P2 `MDR:anx:VIII:s23`

> MDR Annex VIII CLASSIFICATION RULES, 7.7. Rule 20: All invasive devices with respect to body orifices, other than surgically invasive devices, which are intended to administer medicinal products by inhalation are classified as class IIa, unless their mode of action has an essential impact on the efficacy and safety of the administered medicinal product or they are intended to treat life-threatening conditions, in which case they are classified as class IIb.

P3 `MDR:art:51:1`

> MDR Article 51 Classification of devices, paragraph 1: Devices shall be divided into classes I, IIa, IIb and III, taking into account the intended purpose of the devices and their inherent risks. Classification shall be carried out in accordance with Annex VIII.

P4 `MDR:anx:VIII:s13`

> MDR Annex VIII CLASSIFICATION RULES, 6.2. Rule 10: Active devices intended for diagnosis and monitoring are classified as class IIa:
> — if they are intended to supply energy which will be absorbed by the human body, except for devices intended to illuminate the patient's body, in the visible spectrum, in which case they are classified as class I;
> — if they are intended to image in vivo distribution of radiopharmaceuticals; or
> — if they are intended to allow direct diagnosis or monitoring of vital physiological processes, unless they are specifically intended for monitoring of vital physiological parameters and the nature of variations of those parameters is such that it could result in immediate danger to the patient, for instance variations in cardiac performance, respiration, activity of the central nervous system, or they are intended for diagnosis in clinical situations where the patient is in immediate danger, in which cases they are classified as class IIb.
> Active devices intended to emit ionizing radiation and intended for diagnostic or therapeutic radiology, including interventional radiology devices and devices which control or monitor such devices, or which directly influence their performance, are classified as class IIb.

P5 `MDR:anx:VIII:s18`

> MDR Annex VIII CLASSIFICATION RULES, 7.2. Rule 15: All devices used for contraception or prevention of the transmission of sexually transmitted diseases are classified as class IIb, unless they are implantable or long term invasive devices, in which case they are classified as class III.

P6 `MDR:anx:VIII:s10`

> MDR Annex VIII CLASSIFICATION RULES, 5.3. Rule 7: All surgically invasive devices intended for short-term use are classified as class IIa unless they:
> — are intended specifically to control, diagnose, monitor or correct a defect of the heart or of the central circulatory system through direct contact with those parts of the body, in which case they are classified as class III;
> — are intended specifically for use in direct contact with the heart or central circulatory system or the central nervous system, in which case they are classified as class III;
> — are intended to supply energy in the form of ionizing radiation in which case they are classified as class IIb;
> — have a biological effect or are wholly or mainly absorbed in which case they are classified as class III;
> — are intended to undergo chemical change in the body in which case they are classified as class IIb, except if the devices are placed in the teeth; or
> — are intended to administer medicines, in which case they are classified as class IIb.

P8 `MDR:anx:VIII:s19`

> MDR Annex VIII CLASSIFICATION RULES, 7.3. Rule 16: All devices intended specifically to be used for disinfecting, cleaning, rinsing or, where appropriate, hydrating contact lenses are classified as class IIb.
> All devices intended specifically to be used for disinfecting or sterilising medical devices are classified as class IIa, unless they are disinfecting solutions or washer-disinfectors intended specifically to be used for disinfecting invasive devices, as the end point of processing, in which case they are classified as class IIb.
> This rule does not apply to devices that are intended to clean devices other than contact lenses by means of physical action only.

P9 `MDR:anx:VIII:s9`

> MDR Annex VIII CLASSIFICATION RULES, 5.2. Rule 6: All surgically invasive devices intended for transient use are classified as class IIa unless they:
> — are intended specifically to control, diagnose, monitor or correct a defect of the heart or of the central circulatory system through direct contact with those parts of the body, in which case they are classified as class III;
> — are reusable surgical instruments, in which case they are classified as class I;
> — are intended specifically for use in direct contact with the heart or central circulatory system or the central nervous system, in which case they are classified as class III;
> — are intended to supply energy in the form of ionising radiation in which case they are classified as class IIb;
> — have a biological effect or are wholly or mainly absorbed in which case they are classified as class IIb; or
> — are intended to administer medicinal products by means of a delivery system, if such administration of a medicinal product is done in a manner that is potentially hazardous taking account of the mode of application, in which case they are classified as class IIb.

P13 `MDR:anx:VIII:s25`

> MDR Annex VIII CLASSIFICATION RULES, 7.9. Rule 22: Active therapeutic devices with an integrated or incorporated diagnostic function which significantly determines the patient management by the device, such as closed loop systems or automated external defibrillators, are classified as class III.

P14 `MDR:anx:VIII:s11`

> MDR Annex VIII CLASSIFICATION RULES, 5.4. Rule 8: All implantable devices and long-term surgically invasive devices are classified as class IIb unless they:
> — are intended to be placed in the teeth, in which case they are classified as class IIa;
> — are intended to be used in direct contact with the heart, the central circulatory system or the central nervous system, in which case they are classified as class III;
> — have a biological effect or are wholly or mainly absorbed, in which case they are classified as class III;
> — are intended to undergo chemical change in the body in which case they are classified as class III, except if the devices are placed in the teeth;
> — are intended to administer medicinal products, in which case they are classified as class III;
> — are active implantable devices or their accessories, in which cases they are classified as class III;
> — are breast implants or surgical meshes, in which cases they are classified as class III;
> — are total or partial joint replacements, in which case they are classified as class III, with the exception of ancillary components such as screws, wedges, plates and instruments; or
> — are spinal disc replacement implants or are implantable devices that come into contact with the spinal column, in which case they are classified as class III with the exception of components such as screws, wedges, plates and instruments.

## q13: units

**Question:** Does a medical device manufacturer need someone on staff whose job is to make sure the company follows the rules?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Manufacturers must have within their organisation at least one person responsible for regulatory compliance who has the requisite expertise in medical devices. (`MDR:art:15:1`)
  - Micro and small enterprises need not have that person within their organisation but must have one permanently and continuously at their disposal. (`MDR:art:15:2`)
- reference answer: Yes. Manufacturers must have within their organisation at least one person responsible for regulatory compliance with the requisite expertise in medical devices. Micro and small enterprises need not employ that person but must have one permanently and continuously at their disposal.
- second annotator's reason: P1, P3, P6, P7 and P13 state the answer: a manufacturer must have a person responsible for regulatory compliance, with the qualifications and duties set out in the MDR. P2, P5, P8, P10, P11, P12 and P14 do not mention this.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:15:1` | gold | yes |
| P2 | `MDR:art:15:6` | none | no |
| P3 | `MDR:rct:34` | acceptable instead of MDR:art:15:1 | yes |
| P4 | `MDR:art:61:5` | none | no |
| P5 | `MDR:anx:VII:s9:p3` | none | no |
| P6 | `MDR:art:15:2` | gold | yes |
| P7 | `MDR:art:15:3` | none | yes |
| P8 | `MDR:art:10:9` | none | no |
| P9 | `MDR:anx:I:s20` | none | no |
| P10 | `MDR:anx:VII:s9:p2` | none | no |
| P11 | `MDR:rct:32` | none | no |
| P12 | `MDR:art:5:5` | none | no |
| P13 | `MDR:art:15:5` | none | yes |
| P14 | `MDR:art:10:14` | none | no |

P1 `MDR:art:15:1`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 1: Manufacturers shall have available within their organisation at least one person responsible for regulatory compliance who possesses the requisite expertise in the field of medical devices. The requisite expertise shall be demonstrated by either of the following qualifications:
> (a) a diploma, certificate or other evidence of formal qualification, awarded on completion of a university degree or of a course of study recognised as equivalent by the Member State concerned, in law, medicine, pharmacy, engineering or another relevant scientific discipline, and at least one year of professional experience in regulatory affairs or in quality management systems relating to medical devices;
> (b) four years of professional experience in regulatory affairs or in quality management systems relating to medical devices.
> Without prejudice to national provisions regarding professional qualifications, manufacturers of custom-made devices may demonstrate the requisite expertise referred to in the first subparagraph by having at least two years of professional experience within a relevant field of manufacturing.

P3 `MDR:rct:34`

> MDR Recital 34: It should be ensured that supervision and control of the manufacture of devices, and the post-market surveillance and vigilance activities concerning them, are carried out within the manufacturer's organisation by a person responsible for regulatory compliance who fulfils minimum conditions of qualification.

P6 `MDR:art:15:2`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 2: Micro and small enterprises within the meaning of Commission Recommendation 2003/361/EC shall not be required to have the person responsible for regulatory compliance within their organisation but shall have such person permanently and continuously at their disposal.

P7 `MDR:art:15:3`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 3: The person responsible for regulatory compliance shall at least be responsible for ensuring that:
> (a) the conformity of the devices is appropriately checked, in accordance with the quality management system under which the devices are manufactured, before a device is released;
> (b) the technical documentation and the EU declaration of conformity are drawn up and kept up-to-date;
> (c) the post-market surveillance obligations are complied with in accordance with Article 10(10);
> (d) the reporting obligations referred to in Articles 87 to 91 are fulfilled;
> (e) in the case of investigational devices, the statement referred to in Section 4.1 of Chapter II of Annex XV is issued.

P13 `MDR:art:15:5`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 5: The person responsible for regulatory compliance shall suffer no disadvantage within the manufacturer's organisation in relation to the proper fulfilment of his or her duties, regardless of whether or not they are employees of the organisation.

## q15: units

**Question:** As an organisation using a high-risk AI system, what are my duties, and do I have to check how it could affect people's basic rights before I start using it?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Deployers must take appropriate technical and organisational measures to use the system in accordance with its instructions for use. (`AIA:art:26:1`)
  - Deployers must assign human oversight to natural persons with the necessary competence, training and authority, and support. (`AIA:art:26:2`)
  - To the extent they control the input data, deployers must ensure it is relevant and sufficiently representative for the intended purpose. (`AIA:art:26:4`)
  - Deployers must monitor the system's operation; if they consider it presents a risk they must inform the provider or distributor and the market surveillance authority and suspend its use, and they must report serious incidents. (`AIA:art:26:5`)
  - Deployers must keep the automatically generated logs under their control for at least six months, unless other Union or national law provides otherwise. (`AIA:art:26:6`)
  - Employers must inform workers' representatives and the affected workers before using a high-risk AI system at the workplace. (`AIA:art:26:7`)
  - Deployers of Annex III systems that make or assist decisions about natural persons must inform those persons that they are subject to the system. (`AIA:art:26:11`)
  - Deployers must cooperate with the competent authorities. (`AIA:art:26:12`)
  - A fundamental rights impact assessment before first deployment is required only for deployers that are bodies governed by public law or private entities providing public services, and for deployers of the creditworthiness and life or health insurance systems of Annex III points 5(b) and (c); systems for critical infrastructure (Annex III point 2) are excluded. (`AIA:art:27:1`)
- reference answer: As a deployer you must use the system according to its instructions, assign human oversight to competent, trained persons with authority, keep input data you control relevant and representative, monitor the system (suspending it and informing the provider and authority if it presents a risk, and reporting serious incidents), keep its logs for at least six months, inform workers and their representatives before workplace use, inform people subject to its decisions, and cooperate with authorities. A fundamental rights impact assessment before first use is required only if you are a body governed by public law or a private entity providing public services, or if you deploy the credit-scoring or life and health insurance systems of Annex III points 5(b) and (c), excluding critical-infrastructure systems.
- second annotator's reason: P9 and P12 state that deployers of high-risk AI systems that are bodies governed by public law, or private entities providing public services, and deployers of certain high-risk AI systems listed in an annex to this Regulation, must carry out a fundamental rights impact assessment prior to putting it into use. P1, P2, P3, P5, P6, P7, P8, P10, P11, P13 and P14 describe other duties of deployers of high-risk AI systems.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:93` | acceptable instead of AIA:art:26:11 | yes |
| P2 | `AIA:art:26:12` | gold | yes |
| P3 | `AIA:art:26:7` | gold | yes |
| P4 | `AIA:rct:92` | acceptable instead of AIA:art:26:7 | no |
| P5 | `AIA:art:26:4` | gold | yes |
| P6 | `AIA:art:26:1` | gold | yes |
| P7 | `AIA:art:26:11` | gold | yes |
| P8 | `AIA:rct:91` | acceptable instead of AIA:art:26:1, AIA:art:26:2 | yes |
| P9 | `AIA:rct:96:p1` | none | yes |
| P10 | `AIA:art:26:6` | gold | yes |
| P11 | `AIA:art:26:2` | gold | yes |
| P12 | `AIA:art:27:1` | gold | yes |
| P13 | `AIA:rct:73` | none | yes |
| P14 | `AIA:art:26:5` | gold | yes |

P1 `AIA:rct:93`

> AIA Recital 93: Whilst risks related to AI systems can result from the way such systems are designed, risks can as well stem from how such AI systems are used. Deployers of high-risk AI system therefore play a critical role in ensuring that fundamental rights are protected, complementing the obligations of the provider when developing the AI system. Deployers are best placed to understand how the high-risk AI system will be used concretely and can therefore identify potential significant risks that were not foreseen in the development phase, due to a more precise knowledge of the context of use, the persons or groups of persons likely to be affected, including vulnerable groups. Deployers of high-risk AI systems listed in an annex to this Regulation also play a critical role in informing natural persons and should, when they make decisions or assist in making decisions related to natural persons, where applicable, inform the natural persons that they are subject to the use of the high-risk AI system. This information should include the intended purpose and the type of decisions it makes. The deployer should also inform the natural persons about their right to an explanation provided under this Regulation. With regard to high-risk AI systems used for law enforcement purposes, that obligation should be implemented in accordance with Article 13 of Directive (EU) 2016/680.

P2 `AIA:art:26:12`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 12: Deployers shall cooperate with the relevant competent authorities in any action those authorities take in relation to the high-risk AI system in order to implement this Regulation.

P3 `AIA:art:26:7`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 7: Before putting into service or using a high-risk AI system at the workplace, deployers who are employers shall inform workers’ representatives and the affected workers that they will be subject to the use of the high-risk AI system. This information shall be provided, where applicable, in accordance with the rules and procedures laid down in Union and national law and practice on information of workers and their representatives.

P4 `AIA:rct:92`

> AIA Recital 92: This Regulation is without prejudice to obligations for employers to inform or to inform and consult workers or their representatives under Union or national law and practice, including Directive 2002/14/EC of the European Parliament and of the Council , on decisions to put into service or use AI systems. It remains necessary to ensure information of workers and their representatives on the planned deployment of high-risk AI systems at the workplace where the conditions for those information or information and consultation obligations in other legal instruments are not fulfilled. Moreover, such information right is ancillary and necessary to the objective of protecting fundamental rights that underlies this Regulation. Therefore, an information requirement to that effect should be laid down in this Regulation, without affecting any existing rights of workers.

P5 `AIA:art:26:4`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 4: Without prejudice to paragraphs 1 and 2, to the extent the deployer exercises control over the input data, that deployer shall ensure that input data is relevant and sufficiently representative in view of the intended purpose of the high-risk AI system.

P6 `AIA:art:26:1`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 1: Deployers of high-risk AI systems shall take appropriate technical and organisational measures to ensure they use such systems in accordance with the instructions for use accompanying the systems, pursuant to paragraphs 3 and 6.

P7 `AIA:art:26:11`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 11: Without prejudice to Article 50 of this Regulation, deployers of high-risk AI systems referred to in Annex III that make decisions or assist in making decisions related to natural persons shall inform the natural persons that they are subject to the use of the high-risk AI system. For high-risk AI systems used for law enforcement purposes Article 13 of Directive (EU) 2016/680 shall apply.

P8 `AIA:rct:91`

> AIA Recital 91: Given the nature of AI systems and the risks to safety and fundamental rights possibly associated with their use, including as regards the need to ensure proper monitoring of the performance of an AI system in a real-life setting, it is appropriate to set specific responsibilities for deployers. Deployers should in particular take appropriate technical and organisational measures to ensure they use high-risk AI systems in accordance with the instructions of use and certain other obligations should be provided for with regard to monitoring of the functioning of the AI systems and with regard to record-keeping, as appropriate. Furthermore, deployers should ensure that the persons assigned to implement the instructions for use and human oversight as set out in this Regulation have the necessary competence, in particular an adequate level of AI literacy, training and authority to properly fulfil those tasks. Those obligations should be without prejudice to other deployer obligations in relation to high-risk AI systems under Union or national law.

P9 `AIA:rct:96:p1`

> AIA Recital 96: In order to efficiently ensure that fundamental rights are protected, deployers of high-risk AI systems that are bodies governed by public law, or private entities providing public services and deployers of certain high-risk AI systems listed in an annex to this Regulation, such as banking or insurance entities, should carry out a fundamental rights impact assessment prior to putting it into use. Services important for individuals that are of public nature may also be provided by private entities. Private entities providing such public services are linked to tasks in the public interest such as in the areas of education, healthcare, social services, housing, administration of justice. The aim of the fundamental rights impact assessment is for the deployer to identify the specific risks to the rights of individuals or groups of individuals likely to be affected, identify measures to be taken in the case of a materialisation of those risks. The impact assessment should be performed prior to deploying the high-risk AI system, and should be updated when the deployer considers that any of the relevant factors have changed. The impact assessment should identify the deployer’s relevant processes in which the high-risk AI system will be used in line with its intended purpose, and should include a description of the period of time and frequency in which the system is intended to be used as well as of specific categories of natural persons and groups who are likely to be affected in the specific context of use. The assessment should also include the identification of specific risks of harm likely to have an impact on the fundamental rights of those persons or groups. While performing this assessment, the deployer should take into account information relevant to a proper assessment of the impact, including but not limited to the information given by the provider of the high-risk AI system in the instructions for use. In light of the risks identified, deployers should determine measures to be taken in the case of a materialisation of those risks, including for example governance arrangements in that specific context of use, such as arrangements for human oversight according to the instructions of use or, complaint handling and redress procedures, as they could be instrumental in mitigating risks to fundamental rights in concrete use-cases. After performing that impact assessment, the deployer should notify the relevant market surveillance authority.

P10 `AIA:art:26:6`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 6: Deployers of high-risk AI systems shall keep the logs automatically generated by that high-risk AI system to the extent such logs are under their control, for a period appropriate to the intended purpose of the high-risk AI system, of at least six months, unless provided otherwise in applicable Union or national law, in particular in Union law on the protection of personal data.
> Deployers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law shall maintain the logs as part of the documentation kept pursuant to the relevant Union financial service law.

P11 `AIA:art:26:2`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 2: Deployers shall assign human oversight to natural persons who have the necessary competence, training and authority, as well as the necessary support.

P12 `AIA:art:27:1`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 1: Prior to deploying a high-risk AI system referred to in Article 6(2), with the exception of high-risk AI systems intended to be used in the area listed in point 2 of Annex III, deployers that are bodies governed by public law, or are private entities providing public services, and deployers of high-risk AI systems referred to in points 5 (b) and (c) of Annex III, shall perform an assessment of the impact on fundamental rights that the use of such system may produce. For that purpose, deployers shall perform an assessment consisting of:
> (a) a description of the deployer’s processes in which the high-risk AI system will be used in line with its intended purpose;
> (b) a description of the period of time within which, and the frequency with which, each high-risk AI system is intended to be used;
> (c) the categories of natural persons and groups likely to be affected by its use in the specific context;
> (d) the specific risks of harm likely to have an impact on the categories of natural persons or groups of persons identified pursuant to point (c) of this paragraph, taking into account the information given by the provider pursuant to Article 13;
> (e) a description of the implementation of human oversight measures, according to the instructions for use;
> (f) the measures to be taken in the case of the materialisation of those risks, including the arrangements for internal governance and complaint mechanisms.

P13 `AIA:rct:73`

> AIA Recital 73: High-risk AI systems should be designed and developed in such a way that natural persons can oversee their functioning, ensure that they are used as intended and that their impacts are addressed over the system’s lifecycle. To that end, appropriate human oversight measures should be identified by the provider of the system before its placing on the market or putting into service. In particular, where appropriate, such measures should guarantee that the system is subject to in-built operational constraints that cannot be overridden by the system itself and is responsive to the human operator, and that the natural persons to whom human oversight has been assigned have the necessary competence, training and authority to carry out that role. It is also essential, as appropriate, to ensure that high-risk AI systems include mechanisms to guide and inform a natural person to whom human oversight has been assigned to make informed decisions if, when and how to intervene in order to avoid negative consequences or risks, or stop the system if it does not perform as intended. Considering the significant consequences for persons in the case of an incorrect match by certain biometric identification systems, it is appropriate to provide for an enhanced human oversight requirement for those systems so that no action or decision may be taken by the deployer on the basis of the identification resulting from the system unless this has been separately verified and confirmed by at least two natural persons. Those persons could be from one or more entities and include the person operating or using the system. This requirement should not pose unnecessary burden or delays and it could be sufficient that the separate verifications by the different persons are automatically recorded in the logs generated by the system. Given the specificities of the areas of law enforcement, migration, border control and asylum, this requirement should not apply where Union or national law considers the application of that requirement to be disproportionate.

P14 `AIA:art:26:5`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 5: Deployers shall monitor the operation of the high-risk AI system on the basis of the instructions for use and, where relevant, inform providers in accordance with Article 72. Where deployers have reason to consider that the use of the high-risk AI system in accordance with the instructions may result in that AI system presenting a risk within the meaning of Article 79(1), they shall, without undue delay, inform the provider or distributor and the relevant market surveillance authority, and shall suspend the use of that system. Where deployers have identified a serious incident, they shall also immediately inform first the provider, and then the importer or distributor and the relevant market surveillance authorities of that incident. If the deployer is not able to reach the provider, Article 73 shall apply mutatis mutandis. This obligation shall not cover sensitive operational data of deployers of AI systems which are law enforcement authorities.
> For deployers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law, the monitoring obligation set out in the first subparagraph shall be deemed to be fulfilled by complying with the rules on internal governance arrangements, processes and mechanisms pursuant to the relevant financial service law.

## q17: units

**Question:** What do companies that offer general-purpose AI, like large language models, have to do, and what more is required for the most powerful ones?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Providers of general-purpose AI models must draw up and keep up to date technical documentation of the model, including training, testing and evaluation results, for the AI Office and national authorities. (`AIA:art:53:1`)
  - They must draw up, keep up to date and make available information and documentation to providers who integrate the model into their AI systems. (`AIA:art:53:1`)
  - They must put in place a policy to comply with Union copyright law, including identifying and respecting reservations of rights under Article 4(3) of Directive (EU) 2019/790. (`AIA:art:53:1`)
  - They must publish a sufficiently detailed summary of the content used for training, using the AI Office template. (`AIA:art:53:1`)
  - Providers of models with systemic risk must also evaluate the model with state-of-the-art protocols and tools, including adversarial testing. (`AIA:art:55:1`)
  - They must assess and mitigate possible systemic risks at Union level. (`AIA:art:55:1`)
  - They must track, document and report serious incidents and possible corrective measures to the AI Office without undue delay. (`AIA:art:55:1`)
  - They must ensure an adequate level of cybersecurity for the model and its physical infrastructure. (`AIA:art:55:1`)
- reference answer: Providers of general-purpose AI models must keep technical documentation for the AI Office and authorities, give information and documentation to providers who integrate the model, have a policy to comply with EU copyright law including text-and-data-mining opt-outs, and publish a summary of the training content. Providers of models with systemic risk must also evaluate the model including adversarial testing, assess and mitigate systemic risks at Union level, report serious incidents to the AI Office without undue delay, and ensure adequate cybersecurity for the model and its infrastructure.
- second annotator's reason: P5 lists the obligations for providers of general-purpose AI models, and P9 adds obligations for the most powerful ones, which P3 and P11 define. P2 and P8 give background on the criteria for systemic risk, but P3 and P11 state the rules.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:99` | none | no |
| P2 | `AIA:anx:XIII` | none | no |
| P3 | `AIA:art:51:1` | none | yes |
| P4 | `AIA:art:53:3` | none | no |
| P5 | `AIA:art:53:1` | gold | yes |
| P6 | `AIA:rct:101` | none | no |
| P7 | `AIA:art:92:5` | none | no |
| P8 | `AIA:rct:111:p1` | none | no |
| P9 | `AIA:art:55:1` | gold | yes |
| P10 | `AIA:rct:114` | none | no |
| P11 | `AIA:art:51:2` | none | yes |
| P12 | `AIA:art:54:1` | none | no |
| P13 | `AIA:rct:97` | none | no |
| P14 | `AIA:rct:112` | none | no |

P3 `AIA:art:51:1`

> AIA Article 51 Classification of general-purpose AI models as general-purpose AI models with systemic risk, paragraph 1: A general-purpose AI model shall be classified as a general-purpose AI model with systemic risk if it meets any of the following conditions:
> (a) it has high impact capabilities evaluated on the basis of appropriate technical tools and methodologies, including indicators and benchmarks;
> (b) based on a decision of the Commission, ex officio or following a qualified alert from the scientific panel, it has capabilities or an impact equivalent to those set out in point (a) having regard to the criteria set out in Annex XIII.

P5 `AIA:art:53:1`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 1: Providers of general-purpose AI models shall:
> (a) draw up and keep up-to-date the technical documentation of the model, including its training and testing process and the results of its evaluation, which shall contain, at a minimum, the information set out in Annex XI for the purpose of providing it, upon request, to the AI Office and the national competent authorities;
> (b) draw up, keep up-to-date and make available information and documentation to providers of AI systems who intend to integrate the general-purpose AI model into their AI systems. Without prejudice to the need to observe and protect intellectual property rights and confidential business information or trade secrets in accordance with Union and national law, the information and documentation shall:
> (i) enable providers of AI systems to have a good understanding of the capabilities and limitations of the general-purpose AI model and to comply with their obligations pursuant to this Regulation; and
> (ii) contain, at a minimum, the elements set out in Annex XII;
> (c) put in place a policy to comply with Union law on copyright and related rights, and in particular to identify and comply with, including through state-of-the-art technologies, a reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790;
> (d) draw up and make publicly available a sufficiently detailed summary about the content used for training of the general-purpose AI model, according to a template provided by the AI Office.

P9 `AIA:art:55:1`

> AIA Article 55 Obligations of providers of general-purpose AI models with systemic risk, paragraph 1: In addition to the obligations listed in Articles 53 and 54, providers of general-purpose AI models with systemic risk shall:
> (a) perform model evaluation in accordance with standardised protocols and tools reflecting the state of the art, including conducting and documenting adversarial testing of the model with a view to identifying and mitigating systemic risks;
> (b) assess and mitigate possible systemic risks at Union level, including their sources, that may stem from the development, the placing on the market, or the use of general-purpose AI models with systemic risk;
> (c) keep track of, document, and report, without undue delay, to the AI Office and, as appropriate, to national competent authorities, relevant information about serious incidents and possible corrective measures to address them;
> (d) ensure an adequate level of cybersecurity protection for the general-purpose AI model with systemic risk and the physical infrastructure of the model.

P11 `AIA:art:51:2`

> AIA Article 51 Classification of general-purpose AI models as general-purpose AI models with systemic risk, paragraph 2: A general-purpose AI model shall be presumed to have high impact capabilities pursuant to paragraph 1, point (a), when the cumulative amount of computation used for its training measured in floating point operations is greater than 10^25.

## q19: units

**Question:** When is a company allowed to send personal data to a country outside the EU?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - A transfer may take place without specific authorisation where the Commission has decided that the third country, territory, sector or international organisation ensures an adequate level of protection. (`GDPR:art:45:1`)
  - Without an adequacy decision, a transfer is allowed only if the controller or processor provides appropriate safeguards and enforceable data subject rights and effective legal remedies are available. (`GDPR:art:46:1`)
  - Appropriate safeguards include, without authorisation from a supervisory authority, binding corporate rules, standard data protection clauses adopted or approved by the Commission, legally binding instruments between public authorities, and approved codes of conduct or certification mechanisms with binding commitments of the recipient. (`GDPR:art:46:2`)
  - Without adequacy or safeguards, a transfer is allowed only under a derogation: explicit informed consent, necessity for a contract with or in the interest of the data subject, important reasons of public interest, legal claims, vital interests where the data subject cannot consent, or transfer from a public register. (`GDPR:art:49:1:p1`)
- reference answer: A transfer is allowed where the Commission has adopted an adequacy decision for that country, territory, sector or organisation. Otherwise the company must provide appropriate safeguards, such as binding corporate rules or standard data protection clauses, with enforceable rights and effective remedies for data subjects. Failing both, only a derogation applies: explicit informed consent, necessity for a contract, important public interest, legal claims, vital interests, or a public register.
- second annotator's reason: P7 and P9 together state the conditions under which a company can send personal data to a country outside the EU. P7 allows transfers if the Commission has decided the third country ensures an adequate level of protection. P9 lists derogations for specific situations when no adequacy decision exists, such as explicit consent from the data subject or necessity for contract performance.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:115` | none | no |
| P2 | `GDPR:art:49:5` | none | no |
| P3 | `GDPR:art:46:2` | gold | no |
| P4 | `GDPR:rct:101` | none | no |
| P5 | `GDPR:art:15:2` | none | no |
| P6 | `GDPR:rct:108` | acceptable instead of GDPR:art:46:1 | no |
| P7 | `GDPR:art:45:1` | gold | yes |
| P8 | `GDPR:art:45:7` | none | no |
| P9 | `GDPR:art:49:1:p1` | gold | yes |
| P10 | `GDPR:art:46:1` | gold | no |
| P11 | `GDPR:rct:103` | acceptable instead of GDPR:art:45:1 | no |
| P12 | `GDPR:rct:107` | none | no |
| P13 | `GDPR:art:44` | none | no |
| P14 | `GDPR:rct:116` | none | no |

P3 `GDPR:art:46:2`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 2: The appropriate safeguards referred to in paragraph 1 may be provided for, without requiring any specific authorisation from a supervisory authority, by:
> (a) a legally binding and enforceable instrument between public authorities or bodies;
> (b) binding corporate rules in accordance with Article 47;
> (c) standard data protection clauses adopted by the Commission in accordance with the examination procedure referred to in Article 93(2);
> (d) standard data protection clauses adopted by a supervisory authority and approved by the Commission pursuant to the examination procedure referred to in Article 93(2);
> (e) an approved code of conduct pursuant to Article 40 together with binding and enforceable commitments of the controller or processor in the third country to apply the appropriate safeguards, including as regards data subjects' rights; or
> (f) an approved certification mechanism pursuant to Article 42 together with binding and enforceable commitments of the controller or processor in the third country to apply the appropriate safeguards, including as regards data subjects' rights.

P6 `GDPR:rct:108`

> GDPR Recital 108: In the absence of an adequacy decision, the controller or processor should take measures to compensate for the lack of data protection in a third country by way of appropriate safeguards for the data subject. Such appropriate safeguards may consist of making use of binding corporate rules, standard data protection clauses adopted by the Commission, standard data protection clauses adopted by a supervisory authority or contractual clauses authorised by a supervisory authority. Those safeguards should ensure compliance with data protection requirements and the rights of the data subjects appropriate to processing within the Union, including the availability of enforceable data subject rights and of effective legal remedies, including to obtain effective administrative or judicial redress and to claim compensation, in the Union or in a third country. They should relate in particular to compliance with the general principles relating to personal data processing, the principles of data protection by design and by default. Transfers may also be carried out by public authorities or bodies with public authorities or bodies in third countries or with international organisations with corresponding duties or functions, including on the basis of provisions to be inserted into administrative arrangements, such as a memorandum of understanding, providing for enforceable and effective rights for data subjects. Authorisation by the competent supervisory authority should be obtained when the safeguards are provided for in administrative arrangements that are not legally binding.

P7 `GDPR:art:45:1`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 1: A transfer of personal data to a third country or an international organisation may take place where the Commission has decided that the third country, a territory or one or more specified sectors within that third country, or the international organisation in question ensures an adequate level of protection. Such a transfer shall not require any specific authorisation.

P9 `GDPR:art:49:1:p1`

> GDPR Article 49 Derogations for specific situations, paragraph 1: In the absence of an adequacy decision pursuant to Article 45(3), or of appropriate safeguards pursuant to Article 46, including binding corporate rules, a transfer or a set of transfers of personal data to a third country or an international organisation shall take place only on one of the following conditions:
> (a) the data subject has explicitly consented to the proposed transfer, after having been informed of the possible risks of such transfers for the data subject due to the absence of an adequacy decision and appropriate safeguards;
> (b) the transfer is necessary for the performance of a contract between the data subject and the controller or the implementation of pre-contractual measures taken at the data subject's request;
> (c) the transfer is necessary for the conclusion or performance of a contract concluded in the interest of the data subject between the controller and another natural or legal person;
> (d) the transfer is necessary for important reasons of public interest;
> (e) the transfer is necessary for the establishment, exercise or defence of legal claims;
> (f) the transfer is necessary in order to protect the vital interests of the data subject or of other persons, where the data subject is physically or legally incapable of giving consent;
> (g) the transfer is made from a register which according to Union or Member State law is intended to provide information to the public and which is open to consultation either by the public in general or by any person who can demonstrate a legitimate interest, but only to the extent that the conditions laid down by Union or Member State law for consultation are fulfilled in the particular case.

P10 `GDPR:art:46:1`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 1: In the absence of a decision pursuant to Article 45(3), a controller or processor may transfer personal data to a third country or an international organisation only if the controller or processor has provided appropriate safeguards, and on condition that enforceable data subject rights and effective legal remedies for data subjects are available.

P11 `GDPR:rct:103`

> GDPR Recital 103: The Commission may decide with effect for the entire Union that a third country, a territory or specified sector within a third country, or an international organisation, offers an adequate level of data protection, thus providing legal certainty and uniformity throughout the Union as regards the third country or international organisation which is considered to provide such level of protection. In such cases, transfers of personal data to that third country or international organisation may take place without the need to obtain any further authorisation. The Commission may also decide, having given notice and a full statement setting out the reasons to the third country or international organisation, to revoke such a decision.

## q21: units

**Question:** How does a device manufacturer report a serious incident, and what about a rise in less serious problems?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Manufacturers must report any serious incident involving their devices on the Union market to the relevant competent authorities through the electronic system of Article 92, except expected side-effects that are documented and subject to trend reporting. (`MDR:art:87:1`)
  - A serious incident must be reported immediately after the causal relationship with the device is established or found reasonably possible, and not later than 15 days after the manufacturer becomes aware of it. (`MDR:art:87:3`)
  - In the event of a serious public health threat, the report is due immediately and not later than 2 days after the manufacturer becomes aware of the threat. (`MDR:art:87:4`)
  - In the event of death or an unanticipated serious deterioration in a person's state of health, the report is due immediately and not later than 10 days after the manufacturer becomes aware of the incident. (`MDR:art:87:5`)
  - Manufacturers must report through the electronic system any statistically significant increase in the frequency or severity of non-serious incidents or expected undesirable side-effects that could significantly affect the benefit-risk analysis and have led or may lead to risks to health or safety (trend reporting). (`MDR:art:88:1`)
- reference answer: The manufacturer reports serious incidents to the competent authorities through the electronic system of Article 92, immediately once a causal relationship is established or reasonably possible and at the latest 15 days after becoming aware, or 2 days for a serious public health threat and 10 days for a death or unanticipated serious deterioration of health. A statistically significant increase in the frequency or severity of non-serious incidents or expected side-effects that could significantly affect the benefit-risk analysis and lead to health or safety risks must be reported through the same system as a trend report.
- second annotator's reason: P4, P10, and P12 state how to report serious incidents and rises in less serious problems. P4 and P10 require manufacturers to report serious incidents to competent authorities within 15 days of becoming aware, using an electronic system. P12 mandates reporting any statistically significant increase in non-serious incidents or side-effects that impact the benefit-risk analysis, also via the electronic system.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:89:1` | none | no |
| P2 | `MDR:art:87:4` | gold | no |
| P3 | `MDR:rct:79` | none | no |
| P4 | `MDR:art:87:1` | gold | yes |
| P5 | `MDR:art:87:5` | gold | no |
| P6 | `MDR:art:87:7` | none | no |
| P7 | `AIA:art:73:1` | none | no |
| P8 | `MDR:art:87:9` | none | no |
| P9 | `MDR:rct:81` | acceptable instead of MDR:art:88:1 | no |
| P10 | `MDR:art:87:3` | gold | yes |
| P11 | `AIA:art:73:10` | none | no |
| P12 | `MDR:art:88:1` | gold | yes |
| P13 | `MDR:art:87:11` | none | no |
| P14 | `MDR:rct:76` | none | no |

P2 `MDR:art:87:4`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 4: Notwithstanding paragraph 3, in the event of a serious public health threat the report referred to in paragraph 1 shall be provided immediately, and not later than 2 days after the manufacturer becomes aware of that threat.

P4 `MDR:art:87:1`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 1: Manufacturers of devices made available on the Union market, other than investigational devices, shall report, to the relevant competent authorities, in accordance with Articles 92(5) and (7), the following:
> (a) any serious incident involving devices made available on the Union market, except expected side-effects which are clearly documented in the product information and quantified in the technical documentation and are subject to trend reporting pursuant to Article 88;
> (b) any field safety corrective action in respect of devices made available on the Union market, including any field safety corrective action undertaken in a third country in relation to a device which is also legally made available on the Union market, if the reason for the field safety corrective action is not limited to the device made available in the third country.
> The reports referred to in the first subparagraph shall be submitted through the electronic system referred to in Article 92.

P5 `MDR:art:87:5`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 5: Notwithstanding paragraph 3, in the event of death or an unanticipated serious deterioration in a person's state of health the report shall be provided immediately after the manufacturer has established or as soon as it suspects a causal relationship between the device and the serious incident but not later than 10 days after the date on which the manufacturer becomes aware of the serious incident.

P9 `MDR:rct:81`

> MDR Recital 81: Any statistically significant increase in the number or severity of incidents that are not serious or in expected side-effects that could have a significant impact on the benefit-risk analysis and which could lead to unacceptable risks should be reported to the competent authorities in order to permit their assessment and the adoption of appropriate measures.

P10 `MDR:art:87:3`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 3: Manufacturers shall report any serious incident as referred to in point (a) of paragraph 1 immediately after they have established the causal relationship between that incident and their device or that such causal relationship is reasonably possible and not later than 15 days after they become aware of the incident.

P12 `MDR:art:88:1`

> MDR Article 88 Trend reporting, paragraph 1: Manufacturers shall report, by means of the electronic system referred to in Article 92, any statistically significant increase in the frequency or severity of incidents that are not serious incidents or that are expected undesirable side-effects that could have a significant impact on the benefit-risk analysis referred to in Sections 1 and 5 of Annex I and which have led or may lead to risks to the health or safety of patients, users or other persons that are unacceptable when weighed against the intended benefits. The significant increase shall be established in comparison to the foreseeable frequency or severity of such incidents in respect of the device, or category or group of devices, in question during a specific period as specified in the technical documentation and product information.
> The manufacturer shall specify how to manage the incidents referred to in the first subparagraph and the methodology used for determining any statistically significant increase in the frequency or severity of such incidents, as well as the observation period, in the post-market surveillance plan referred to in Article 84.

## q23: units

**Question:** Is AI software that counts as a medical device automatically high-risk under the AI Act, and how is such software classified under the MDR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Not automatically: an AI system that is itself a product, or a safety component of a product, covered by the Union harmonisation legislation of Annex I is high-risk only if that product is required to undergo a third-party conformity assessment under that legislation. (`AIA:art:6:1`)
  - The MDR (Regulation (EU) 2017/745) is Union harmonisation legislation listed in Annex I, Section A, of the AI Act. (`AIA:anx:I:s1:p2`)
  - Under MDR Rule 11, software that provides information used for diagnostic or therapeutic decisions is class IIa, class IIb if those decisions may cause a serious deterioration of health or a surgical intervention, and class III if they may cause death or an irreversible deterioration; software monitoring physiological processes is class IIa, or IIb for vital parameters whose variations could mean immediate danger; all other software is class I. (`MDR:anx:VIII:s14`)
  - Software that drives or influences the use of a device falls within the same class as the device; software independent of any other device is classified in its own right. (`MDR:anx:VIII:s3`)
- reference answer: No: AI software that is a medical device is high-risk under the AI Act only if, under the MDR (listed in Annex I, Section A), it must undergo a third-party conformity assessment. Under MDR Rule 11, software informing diagnostic or therapeutic decisions is class IIa, IIb where the decisions may cause serious deterioration or surgery, and III where they may cause death or irreversible deterioration; monitoring software is IIa (IIb for vital parameters with immediate danger), and all other software is class I. Software that drives or influences a device takes the device's class, while standalone software is classified in its own right.
- second annotator's reason: P9 states that AI systems intended to be used as a safety component of a product covered by the Union harmonisation legislation listed in Annex I, including medical devices, are high-risk if they undergo a third-party conformity assessment. P2 confirms that the MDR is listed in Annex I. P3 and P4 provide classification rules for software under the MDR, but do not address the AI Act's high-risk classification. P6 clarifies that high-risk classification under the AI Act does not necessarily mean the product is high-risk under the MDR.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:54` | none | no |
| P2 | `AIA:anx:I:s1:p2` | gold | yes |
| P3 | `MDR:anx:VIII:s14` | gold | yes |
| P4 | `MDR:anx:VIII:s3` | gold | yes |
| P5 | `AIA:art:80:5` | none | no |
| P6 | `AIA:rct:51` | none | yes |
| P7 | `AIA:art:2:2` | none | no |
| P8 | `MDR:rct:19` | none | no |
| P9 | `AIA:art:6:1` | gold | yes |
| P10 | `AIA:rct:84` | none | no |
| P11 | `AIA:art:80:2` | none | no |
| P12 | `AIA:rct:50` | acceptable instead of AIA:art:6:1 | no |
| P13 | `AIA:art:80:7` | none | no |
| P14 | `AIA:art:80:1` | none | no |

P2 `AIA:anx:I:s1:p2`

> AIA Annex I List of Union harmonisation legislation, Section A. List of Union harmonisation legislation based on the New Legislative Framework: 9. Regulation (EU) 2016/425 of the European Parliament and of the Council of 9 March 2016 on personal protective equipment and repealing Council Directive 89/686/EEC (OJ L 81, 31.3.2016, p. 51);
> 10. Regulation (EU) 2016/426 of the European Parliament and of the Council of 9 March 2016 on appliances burning gaseous fuels and repealing Directive 2009/142/EC (OJ L 81, 31.3.2016, p. 99);
> 11. Regulation (EU) 2017/745 of the European Parliament and of the Council of 5 April 2017 on medical devices, amending Directive 2001/83/EC, Regulation (EC) No 178/2002 and Regulation (EC) No 1223/2009 and repealing Council Directives 90/385/EEC and 93/42/EEC (OJ L 117, 5.5.2017, p. 1);
> 12. Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU (OJ L 117, 5.5.2017, p. 176).

P3 `MDR:anx:VIII:s14`

> MDR Annex VIII CLASSIFICATION RULES, 6.3. Rule 11: Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes is classified as class IIa, except if such decisions have an impact that may cause:
> — death or an irreversible deterioration of a person's state of health, in which case it is in class III; or
> — a serious deterioration of a person's state of health or a surgical intervention, in which case it is classified as class IIb.
> Software intended to monitor physiological processes is classified as class IIa, except if it is intended for monitoring of vital physiological parameters, where the nature of variations of those parameters is such that it could result in immediate danger to the patient, in which case it is classified as class IIb.
> All other software is classified as class I.

P4 `MDR:anx:VIII:s3`

> MDR Annex VIII CLASSIFICATION RULES, CHAPTER II IMPLEMENTING RULES: 3.1. Application of the classification rules shall be governed by the intended purpose of the devices.
> 3.2. If the device in question is intended to be used in combination with another device, the classification rules shall apply separately to each of the devices. Accessories for a medical device and for a product listed in Annex XVI shall be classified in their own right separately from the device with which they are used.
> 3.3. Software, which drives a device or influences the use of a device, shall fall within the same class as the device.
> If the software is independent of any other device, it shall be classified in its own right.
> 3.4. If the device is not intended to be used solely or principally in a specific part of the body, it shall be considered and classified on the basis of the most critical specified use.
> 3.5. If several rules, or if, within the same rule, several sub-rules, apply to the same device based on the device's intended purpose, the strictest rule and sub-rule resulting in the higher classification shall apply.
> 3.6. In calculating the duration referred to in Section 1, continuous use shall mean:
> (a) the entire duration of use of the same device without regard to temporary interruption of use during a procedure or temporary removal for purposes such as cleaning or disinfection of the device. Whether the interruption of use or the removal is temporary shall be established in relation to the duration of the use prior to and after the period when the use is interrupted or the device removed; and
> (b) the accumulated use of a device that is intended by the manufacturer to be replaced immediately with another of the same type.
> 3.7. A device is considered to allow direct diagnosis when it provides the diagnosis of the disease or condition in question by itself or when it provides decisive information for the diagnosis.

P6 `AIA:rct:51`

> AIA Recital 51: The classification of an AI system as high-risk pursuant to this Regulation should not necessarily mean that the product whose safety component is the AI system, or the AI system itself as a product, is considered to be high-risk under the criteria established in the relevant Union harmonisation legislation that applies to the product. This is, in particular, the case for Regulations (EU) 2017/745 and (EU) 2017/746, where a third-party conformity assessment is provided for medium-risk and high-risk products.

P9 `AIA:art:6:1`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 1: Irrespective of whether an AI system is placed on the market or put into service independently of the products referred to in points (a) and (b), that AI system shall be considered to be high-risk where both of the following conditions are fulfilled:
> (a) the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I;
> (b) the product whose safety component pursuant to point (a) is the AI system, or the AI system itself as a product, is required to undergo a third-party conformity assessment, with a view to the placing on the market or the putting into service of that product pursuant to the Union harmonisation legislation listed in Annex I.

P12 `AIA:rct:50`

> AIA Recital 50: As regards AI systems that are safety components of products, or which are themselves products, falling within the scope of certain Union harmonisation legislation listed in an annex to this Regulation, it is appropriate to classify them as high-risk under this Regulation if the product concerned undergoes the conformity assessment procedure with a third-party conformity assessment body pursuant to that relevant Union harmonisation legislation. In particular, such products are machinery, toys, lifts, equipment and protective systems intended for use in potentially explosive atmospheres, radio equipment, pressure equipment, recreational craft equipment, cableway installations, appliances burning gaseous fuels, medical devices, in vitro diagnostic medical devices, automotive and aviation.

## q25: units

**Question:** An algorithm turned down my loan application. What rights do I have under the GDPR and the AI Act?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the GDPR you have the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects or similarly significantly affects you. (`GDPR:art:22:1`)
  - That right does not apply where the decision is necessary for entering into or performing a contract with the controller, is authorised by law with suitable safeguards, or is based on your explicit consent. (`GDPR:art:22:2`)
  - Where the decision is based on a contract or on explicit consent, the controller must at least give you the right to obtain human intervention, to express your point of view and to contest the decision. (`GDPR:art:22:3`)
  - Through the right of access you can obtain the existence of automated decision-making and meaningful information about the logic involved and its significance and envisaged consequences for you. (`GDPR:art:15:1`)
  - AI systems used to evaluate the creditworthiness of natural persons or establish their credit score are high-risk AI systems listed in Annex III (point 5(b)). (`AIA:anx:III:p2`)
  - Under the AI Act, a person affected by a decision based on the output of an Annex III high-risk AI system that produces legal effects or similarly significantly affects them has the right to obtain from the deployer clear and meaningful explanations of the role of the AI system and the main elements of the decision. (`AIA:art:86:1`)
- reference answer: Under the GDPR you have the right not to be subject to a solely automated decision with legal or similarly significant effects, unless it is necessary for a contract, authorised by law or based on your explicit consent; in the contract and consent cases you can at least obtain human intervention, express your view and contest the decision, and your right of access covers meaningful information about the logic involved and its consequences. Credit scoring is a high-risk AI system under Annex III point 5(b), so under Article 86 of the AI Act you can ask the lender for clear and meaningful explanations of the AI system's role and the main elements of the decision.
- second annotator's reason: P1 and P10 state that AI systems used to evaluate creditworthiness are high-risk. P13 grants a right to explanation for decisions based on high-risk AI. P3 and P7 state that solely automated decisions that significantly affect a person are not allowed, unless one of the exceptions in P5 applies. P11 requires human intervention, expression of view, and contestation of the decision in cases of exceptions under P5. P9 grants a right to access personal data and information about its processing, including automated decision-making.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:58:p1` | acceptable instead of AIA:anx:III:p2 | yes |
| P2 | `GDPR:rct:63` | acceptable instead of GDPR:art:15:1 | no |
| P3 | `GDPR:art:22:1` | gold | yes |
| P4 | `AIA:rct:171` | acceptable instead of AIA:art:86:1 | no |
| P5 | `GDPR:art:22:2` | gold | yes |
| P6 | `GDPR:art:18:2` | none | no |
| P7 | `GDPR:rct:71:p1` | acceptable instead of GDPR:art:22:1, GDPR:art:22:2, GDPR:art:22:3 | yes |
| P8 | `AIA:art:27:4` | none | no |
| P9 | `GDPR:art:15:1` | gold | yes |
| P10 | `AIA:anx:III:p2` | gold | yes |
| P11 | `GDPR:art:22:3` | gold | yes |
| P12 | `GDPR:rct:141` | none | no |
| P13 | `AIA:art:86:1` | gold | yes |
| P14 | `AIA:rct:10` | none | no |

P1 `AIA:rct:58:p1`

> AIA Recital 58: Another area in which the use of AI systems deserves special consideration is the access to and enjoyment of certain essential private and public services and benefits necessary for people to fully participate in society or to improve one’s standard of living. In particular, natural persons applying for or receiving essential public assistance benefits and services from public authorities namely healthcare services, social security benefits, social services providing protection in cases such as maternity, illness, industrial accidents, dependency or old age and loss of employment and social and housing assistance, are typically dependent on those benefits and services and in a vulnerable position in relation to the responsible authorities. If AI systems are used for determining whether such benefits and services should be granted, denied, reduced, revoked or reclaimed by authorities, including whether beneficiaries are legitimately entitled to such benefits or services, those systems may have a significant impact on persons’ livelihood and may infringe their fundamental rights, such as the right to social protection, non-discrimination, human dignity or an effective remedy and should therefore be classified as high-risk. Nonetheless, this Regulation should not hamper the development and use of innovative approaches in the public administration, which would stand to benefit from a wider use of compliant and safe AI systems, provided that those systems do not entail a high risk to legal and natural persons. In addition, AI systems used to evaluate the credit score or creditworthiness of natural persons should be classified as high-risk AI systems, since they determine those persons’ access to financial resources or essential services such as housing, electricity, and telecommunication services. AI systems used for those purposes may lead to discrimination between persons or groups and may perpetuate historical patterns of discrimination, such as that based on racial or ethnic origins, gender, disabilities, age or sexual orientation, or may create new forms of discriminatory impacts. However, AI systems provided for by Union law for the purpose of detecting fraud in the offering of financial services and for prudential purposes to calculate credit institutions’ and insurance undertakings’ capital requirements should not be considered to be high-risk under this Regulation. Moreover, AI systems intended to be used for risk assessment and pricing in relation to natural persons for health and life insurance can also have a significant impact on persons’ livelihood and if not duly designed, developed and used, can infringe their fundamental rights and can lead to serious consequences for people’s life and health, including financial exclusion and discrimination.

P2 `GDPR:rct:63`

> GDPR Recital 63: A data subject should have the right of access to personal data which have been collected concerning him or her, and to exercise that right easily and at reasonable intervals, in order to be aware of, and verify, the lawfulness of the processing. This includes the right for data subjects to have access to data concerning their health, for example the data in their medical records containing information such as diagnoses, examination results, assessments by treating physicians and any treatment or interventions provided. Every data subject should therefore have the right to know and obtain communication in particular with regard to the purposes for which the personal data are processed, where possible the period for which the personal data are processed, the recipients of the personal data, the logic involved in any automatic personal data processing and, at least when based on profiling, the consequences of such processing. Where possible, the controller should be able to provide remote access to a secure system which would provide the data subject with direct access to his or her personal data. That right should not adversely affect the rights or freedoms of others, including trade secrets or intellectual property and in particular the copyright protecting the software. However, the result of those considerations should not be a refusal to provide all information to the data subject. Where the controller processes a large quantity of information concerning the data subject, the controller should be able to request that, before the information is delivered, the data subject specify the information or processing activities to which the request relates.

P3 `GDPR:art:22:1`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 1: The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her.

P4 `AIA:rct:171`

> AIA Recital 171: Affected persons should have the right to obtain an explanation where a deployer’s decision is based mainly upon the output from certain high-risk AI systems that fall within the scope of this Regulation and where that decision produces legal effects or similarly significantly affects those persons in a way that they consider to have an adverse impact on their health, safety or fundamental rights. That explanation should be clear and meaningful and should provide a basis on which the affected persons are able to exercise their rights. The right to obtain an explanation should not apply to the use of AI systems for which exceptions or restrictions follow from Union or national law and should apply only to the extent this right is not already provided for under Union law.

P5 `GDPR:art:22:2`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 2: Paragraph 1 shall not apply if the decision:
> (a) is necessary for entering into, or performance of, a contract between the data subject and a data controller;
> (b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or
> (c) is based on the data subject's explicit consent.

P7 `GDPR:rct:71:p1`

> GDPR Recital 71: The data subject should have the right not to be subject to a decision, which may include a measure, evaluating personal aspects relating to him or her which is based solely on automated processing and which produces legal effects concerning him or her or similarly significantly affects him or her, such as automatic refusal of an online credit application or e-recruiting practices without any human intervention. Such processing includes ‘profiling’ that consists of any form of automated processing of personal data evaluating the personal aspects relating to a natural person, in particular to analyse or predict aspects concerning the data subject's performance at work, economic situation, health, personal preferences or interests, reliability or behaviour, location or movements, where it produces legal effects concerning him or her or similarly significantly affects him or her. However, decision-making based on such processing, including profiling, should be allowed where expressly authorised by Union or Member State law to which the controller is subject, including for fraud and tax-evasion monitoring and prevention purposes conducted in accordance with the regulations, standards and recommendations of Union institutions or national oversight bodies and to ensure the security and reliability of a service provided by the controller, or necessary for the entering or performance of a contract between the data subject and a controller, or when the data subject has given his or her explicit consent. In any case, such processing should be subject to suitable safeguards, which should include specific information to the data subject and the right to obtain human intervention, to express his or her point of view, to obtain an explanation of the decision reached after such assessment and to challenge the decision. Such measure should not concern a child.

P9 `GDPR:art:15:1`

> GDPR Article 15 Right of access by the data subject, paragraph 1: The data subject shall have the right to obtain from the controller confirmation as to whether or not personal data concerning him or her are being processed, and, where that is the case, access to the personal data and the following information:
> (a) the purposes of the processing;
> (b) the categories of personal data concerned;
> (c) the recipients or categories of recipient to whom the personal data have been or will be disclosed, in particular recipients in third countries or international organisations;
> (d) where possible, the envisaged period for which the personal data will be stored, or, if not possible, the criteria used to determine that period;
> (e) the existence of the right to request from the controller rectification or erasure of personal data or restriction of processing of personal data concerning the data subject or to object to such processing;
> (f) the right to lodge a complaint with a supervisory authority;
> (g) where the personal data are not collected from the data subject, any available information as to their source;
> (h) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

P10 `AIA:anx:III:p2`

> AIA Annex III High-risk AI systems referred to in Article 6(2): (a) AI systems intended to be used by public authorities or on behalf of public authorities to evaluate the eligibility of natural persons for essential public assistance benefits and services, including healthcare services, as well as to grant, reduce, revoke, or reclaim such benefits and services;
> (b) AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score, with the exception of AI systems used for the purpose of detecting financial fraud;
> (c) AI systems intended to be used for risk assessment and pricing in relation to natural persons in the case of life and health insurance;
> (d) AI systems intended to evaluate and classify emergency calls by natural persons or to be used to dispatch, or to establish priority in the dispatching of, emergency first response services, including by police, firefighters and medical aid, as well as of emergency healthcare patient triage systems.
> 6. Law enforcement, in so far as their use is permitted under relevant Union or national law:
> (a) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies in support of law enforcement authorities or on their behalf to assess the risk of a natural person becoming the victim of criminal offences;
> (b) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities as polygraphs or similar tools;
> (c) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies, in support of law enforcement authorities to evaluate the reliability of evidence in the course of the investigation or prosecution of criminal offences;
> (d) AI systems intended to be used by law enforcement authorities or on their behalf or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for assessing the risk of a natural person offending or re-offending not solely on the basis of the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680, or to assess personality traits and characteristics or past criminal behaviour of natural persons or groups;

P11 `GDPR:art:22:3`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 3: In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision.

P13 `AIA:art:86:1`

> AIA Article 86 Right to explanation of individual decision-making, paragraph 1: Any affected person subject to a decision which is taken by the deployer on the basis of the output from a high-risk AI system listed in Annex III, with the exception of systems listed under point 2 thereof, and which produces legal effects or similarly significantly affects that person in a way that they consider to have an adverse impact on their health, safety or fundamental rights shall have the right to obtain from the deployer clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken.

## q27: units

**Question:** The MDR says data protection follows Directive 95/46/EC. Is that still the law that applies?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - MDR Article 110(1) requires Member States to apply Directive 95/46/EC to the processing of personal data under the MDR. (`MDR:art:110:1`)
  - Directive 95/46/EC was repealed with effect from 25 May 2018. (`GDPR:art:94:1`)
  - References to the repealed Directive are construed as references to the GDPR. (`GDPR:art:94:2`)
- reference answer: No. Directive 95/46/EC, to which MDR Article 110(1) refers, was repealed with effect from 25 May 2018, and references to it are construed as references to the GDPR, so the GDPR applies.
- second annotator's reason: The GDPR repealed Directive 95/46/EC with effect from 25 May 2018 (P2). The MDR refers to Directive 95/46/EC (P3, P5, P7), but the GDPR states that references to the repealed Directive shall be construed as references to the GDPR (P12). Therefore, the GDPR, not Directive 95/46/EC, is the applicable law.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:46:5` | none | no |
| P2 | `GDPR:art:94:1` | gold | yes |
| P3 | `MDR:art:110:1` | gold | no |
| P4 | `GDPR:rct:173` | none | no |
| P5 | `MDR:art:33:7` | none | no |
| P6 | `GDPR:rct:17` | none | no |
| P7 | `MDR:rct:47` | none | no |
| P8 | `MDR:art:110:2` | none | no |
| P9 | `MDR:art:109:1` | none | no |
| P10 | `GDPR:rct:10` | none | no |
| P11 | `GDPR:rct:171` | none | no |
| P12 | `GDPR:art:94:2` | gold | yes |
| P13 | `GDPR:rct:3` | none | no |
| P14 | `GDPR:rct:9` | none | no |

P2 `GDPR:art:94:1`

> GDPR Article 94 Repeal of Directive 95/46/EC, paragraph 1: Directive 95/46/EC is repealed with effect from 25 May 2018.

P3 `MDR:art:110:1`

> MDR Article 110 Data protection, paragraph 1: Member States shall apply Directive 95/46/EC to the processing of personal data carried out in the Member States pursuant to this Regulation.

P12 `GDPR:art:94:2`

> GDPR Article 94 Repeal of Directive 95/46/EC, paragraph 2: References to the repealed Directive shall be construed as references to this Regulation. References to the Working Party on the Protection of Individuals with regard to the Processing of Personal Data established by Article 29 of Directive 95/46/EC shall be construed as references to the European Data Protection Board established by this Regulation.

## q29: invalid

**Question:** Our AI system is a safety component of a medical device. Do we have to prepare two separate technical files, one for the AI Act and one for the MDR?

- type: `cross_regulation`
- answerable: primary True, second None (invalid)
- key facts:
  - No: where a high-risk AI system relates to a product covered by the legislation in Section A of Annex I, a single set of technical documentation is drawn up containing the AI Act information and the information required under that legislation. (`AIA:art:11:2`)
  - The MDR is listed in Section A of Annex I of the AI Act. (`AIA:anx:I:s1:p2`)
  - Under the MDR, the manufacturer's technical documentation must include in particular the elements listed in Annex II. (`MDR:anx:II:s1`)
- reference answer: No. The MDR is listed in Section A of Annex I of the AI Act, so a single set of technical documentation is drawn up that contains both the AI Act information and the information the MDR requires, including the elements of MDR Annex II.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:II:s10:p1` | none | - |
| P2 | `MDR:anx:II:s1` | gold | - |
| P3 | `MDR:anx:I:s1:p1` | none | - |
| P4 | `AIA:rct:87` | none | - |
| P5 | `AIA:art:11:1` | none | - |
| P6 | `AIA:art:11:2` | gold | - |
| P7 | `MDR:rct:6` | none | - |
| P8 | `AIA:anx:I:s1:p2` | gold | - |
| P9 | `AIA:anx:IV:p1` | none | - |
| P10 | `AIA:rct:71` | none | - |
| P11 | `MDR:art:1:7` | none | - |
| P12 | `MDR:anx:II:s9` | none | - |
| P13 | `AIA:anx:IV:p2` | none | - |
| P14 | `AIA:rct:64` | none | - |

P2 `MDR:anx:II:s1`

> MDR Annex II TECHNICAL DOCUMENTATION: The technical documentation and, if applicable, the summary thereof to be drawn up by the manufacturer shall be presented in a clear, organised, readily searchable and unambiguous manner and shall include in particular the elements listed in this Annex.

P6 `AIA:art:11:2`

> AIA Article 11 Technical documentation, paragraph 2: Where a high-risk AI system related to a product covered by the Union harmonisation legislation listed in Section A of Annex I is placed on the market or put into service, a single set of technical documentation shall be drawn up containing all the information set out in paragraph 1, as well as the information required under those legal acts.

P8 `AIA:anx:I:s1:p2`

> AIA Annex I List of Union harmonisation legislation, Section A. List of Union harmonisation legislation based on the New Legislative Framework: 9. Regulation (EU) 2016/425 of the European Parliament and of the Council of 9 March 2016 on personal protective equipment and repealing Council Directive 89/686/EEC (OJ L 81, 31.3.2016, p. 51);
> 10. Regulation (EU) 2016/426 of the European Parliament and of the Council of 9 March 2016 on appliances burning gaseous fuels and repealing Directive 2009/142/EC (OJ L 81, 31.3.2016, p. 99);
> 11. Regulation (EU) 2017/745 of the European Parliament and of the Council of 5 April 2017 on medical devices, amending Directive 2001/83/EC, Regulation (EC) No 178/2002 and Regulation (EC) No 1223/2009 and repealing Council Directives 90/385/EEC and 93/42/EEC (OJ L 117, 5.5.2017, p. 1);
> 12. Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU (OJ L 117, 5.5.2017, p. 176).

## q41: units

**Question:** Do staff who work with AI tools have to be trained or know enough about AI?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Providers and deployers of AI systems must take measures to ensure, to their best extent, a sufficient level of AI literacy of their staff and other persons operating or using AI systems on their behalf, taking into account their knowledge, experience, education and training and the context of use. (`AIA:art:4`)
- reference answer: Yes. Providers and deployers of AI systems must take measures to ensure, to their best extent, a sufficient level of AI literacy of their staff and others operating or using AI systems on their behalf, taking into account their knowledge, experience, education and training and the context of use.
- second annotator's reason: P2 states that providers and deployers of AI systems must ensure a sufficient level of AI literacy for their staff, which directly answers the question. P5 and P11 further support this by requiring deployers to assign human oversight to individuals with the necessary competence, training, and authority, including AI literacy.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:59:p2` | none | no |
| P2 | `AIA:art:4` | gold | yes |
| P3 | `AIA:art:14:1` | none | no |
| P4 | `AIA:art:66:p2` | none | no |
| P5 | `AIA:art:26:2` | none | yes |
| P6 | `AIA:rct:20` | none | no |
| P7 | `AIA:art:58:2:p2` | none | no |
| P8 | `AIA:art:64:1` | none | no |
| P9 | `AIA:art:27:5` | none | no |
| P10 | `AIA:rct:162` | none | no |
| P11 | `AIA:rct:91` | none | yes |
| P12 | `AIA:rct:56` | none | no |
| P13 | `AIA:rct:12` | none | no |
| P14 | `AIA:art:14:4` | none | no |

P2 `AIA:art:4`

> AIA Article 4 AI literacy: Providers and deployers of AI systems shall take measures to ensure, to their best extent, a sufficient level of AI literacy of their staff and other persons dealing with the operation and use of AI systems on their behalf, taking into account their technical knowledge, experience, education and training and the context the AI systems are to be used in, and considering the persons or groups of persons on whom the AI systems are to be used.

P5 `AIA:art:26:2`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 2: Deployers shall assign human oversight to natural persons who have the necessary competence, training and authority, as well as the necessary support.

P11 `AIA:rct:91`

> AIA Recital 91: Given the nature of AI systems and the risks to safety and fundamental rights possibly associated with their use, including as regards the need to ensure proper monitoring of the performance of an AI system in a real-life setting, it is appropriate to set specific responsibilities for deployers. Deployers should in particular take appropriate technical and organisational measures to ensure they use high-risk AI systems in accordance with the instructions of use and certain other obligations should be provided for with regard to monitoring of the functioning of the AI systems and with regard to record-keeping, as appropriate. Furthermore, deployers should ensure that the persons assigned to implement the instructions for use and human oversight as set out in this Regulation have the necessary competence, in particular an adequate level of AI literacy, training and authority to properly fulfil those tasks. Those obligations should be without prejudice to other deployer obligations in relation to high-risk AI systems under Union or national law.

## q45: units

**Question:** We resell another company's high-risk AI system under our own brand. Are we now treated as its provider?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Whoever puts its name or trademark on a high-risk AI system already placed on the market or put into service is considered its provider and is subject to the provider obligations of Article 16. (`AIA:art:25:1`)
  - A contract may allocate the provider's obligations differently. (`AIA:art:25:1`)
- reference answer: Yes. Whoever puts its name or trademark on a high-risk AI system already placed on the market or put into service is considered its provider and takes on the provider obligations of Article 16. A contract may allocate those obligations differently.
- second annotator's reason: P2 states that any distributor, importer, deployer or other third party is considered a provider of a high-risk AI system if they put their name or trademark on it, which directly answers the question. P3 and P13 support this by reiterating the same condition in different contexts.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:88` | none | no |
| P2 | `AIA:art:25:1` | gold | yes |
| P3 | `AIA:rct:84` | acceptable instead of AIA:art:25:1 | yes |
| P4 | `AIA:rct:85` | none | no |
| P5 | `AIA:art:6:4` | none | no |
| P6 | `AIA:art:80:2` | none | no |
| P7 | `AIA:art:80:1` | none | no |
| P8 | `AIA:rct:86` | none | no |
| P9 | `AIA:rct:52` | none | no |
| P10 | `AIA:art:25:2` | none | no |
| P11 | `AIA:art:25:4` | none | no |
| P12 | `AIA:art:24:2` | none | no |
| P13 | `AIA:art:25:3` | none | yes |
| P14 | `AIA:art:60:2` | none | no |

P2 `AIA:art:25:1`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 1: Any distributor, importer, deployer or other third-party shall be considered to be a provider of a high-risk AI system for the purposes of this Regulation and shall be subject to the obligations of the provider under Article 16, in any of the following circumstances:
> (a) they put their name or trademark on a high-risk AI system already placed on the market or put into service, without prejudice to contractual arrangements stipulating that the obligations are otherwise allocated;
> (b) they make a substantial modification to a high-risk AI system that has already been placed on the market or has already been put into service in such a way that it remains a high-risk AI system pursuant to Article 6;
> (c) they modify the intended purpose of an AI system, including a general-purpose AI system, which has not been classified as high-risk and has already been placed on the market or put into service in such a way that the AI system concerned becomes a high-risk AI system in accordance with Article 6.

P3 `AIA:rct:84`

> AIA Recital 84: To ensure legal certainty, it is necessary to clarify that, under certain specific conditions, any distributor, importer, deployer or other third-party should be considered to be a provider of a high-risk AI system and therefore assume all the relevant obligations. This would be the case if that party puts its name or trademark on a high-risk AI system already placed on the market or put into service, without prejudice to contractual arrangements stipulating that the obligations are allocated otherwise. This would also be the case if that party makes a substantial modification to a high-risk AI system that has already been placed on the market or has already been put into service in a way that it remains a high-risk AI system in accordance with this Regulation, or if it modifies the intended purpose of an AI system, including a general-purpose AI system, which has not been classified as high-risk and has already been placed on the market or put into service, in a way that the AI system becomes a high-risk AI system in accordance with this Regulation. Those provisions should apply without prejudice to more specific provisions established in certain Union harmonisation legislation based on the New Legislative Framework, together with which this Regulation should apply. For example, Article 16(2) of Regulation (EU) 2017/745, establishing that certain changes should not be considered to be modifications of a device that could affect its compliance with the applicable requirements, should continue to apply to high-risk AI systems that are medical devices within the meaning of that Regulation.

P13 `AIA:art:25:3`

> AIA Article 25 Responsibilities along the AI value chain, paragraph 3: In the case of high-risk AI systems that are safety components of products covered by the Union harmonisation legislation listed in Section A of Annex I, the product manufacturer shall be considered to be the provider of the high-risk AI system, and shall be subject to the obligations under Article 16 under either of the following circumstances:
> (a) the high-risk AI system is placed on the market together with the product under the name or trademark of the product manufacturer;
> (b) the high-risk AI system is put into service under the name or trademark of the product manufacturer after the product has been placed on the market.

## q47: units

**Question:** Can I get my data out of one service in a usable file and move it to a competitor?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - You have the right to receive the personal data you provided to a controller in a structured, commonly used and machine-readable format and to transmit it to another controller without hindrance, where the processing is based on consent or on a contract and is carried out by automated means. (`GDPR:art:20:1`)
  - You can have the data transmitted directly from one controller to another where technically feasible. (`GDPR:art:20:2`)
- reference answer: Yes, where the processing is based on your consent or a contract and is carried out by automated means: you can receive the personal data you provided in a structured, commonly used and machine-readable format and transmit it to another controller without hindrance. Where technically feasible, you can have it sent directly from one controller to the other.
- second annotator's reason: P12 and P5 together state the answer: the GDPR grants the right to data portability, allowing individuals to receive their personal data in a structured, commonly used, and machine-readable format and transmit it to another controller without hindrance, provided the processing is based on consent or contract and carried out by automated means. P5 adds that this transmission can be directly from one controller to another where technically feasible.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:2:p4` | none | no |
| P2 | `MDR:art:17:4` | none | no |
| P3 | `GDPR:rct:107` | none | no |
| P4 | `GDPR:art:44` | none | no |
| P5 | `GDPR:art:20:2` | gold | yes |
| P6 | `GDPR:rct:68` | acceptable instead of GDPR:art:20:1, GDPR:art:20:2 | no |
| P7 | `GDPR:rct:111` | none | no |
| P8 | `GDPR:rct:48` | none | no |
| P9 | `GDPR:art:45:1` | none | no |
| P10 | `GDPR:art:46:1` | none | no |
| P11 | `GDPR:rct:113` | none | no |
| P12 | `GDPR:art:20:1` | gold | yes |
| P13 | `MDR:rct:38` | none | no |
| P14 | `GDPR:rct:101` | none | no |

P5 `GDPR:art:20:2`

> GDPR Article 20 Right to data portability, paragraph 2: In exercising his or her right to data portability pursuant to paragraph 1, the data subject shall have the right to have the personal data transmitted directly from one controller to another, where technically feasible.

P6 `GDPR:rct:68`

> GDPR Recital 68: To further strengthen the control over his or her own data, where the processing of personal data is carried out by automated means, the data subject should also be allowed to receive personal data concerning him or her which he or she has provided to a controller in a structured, commonly used, machine-readable and interoperable format, and to transmit it to another controller. Data controllers should be encouraged to develop interoperable formats that enable data portability. That right should apply where the data subject provided the personal data on the basis of his or her consent or the processing is necessary for the performance of a contract. It should not apply where processing is based on a legal ground other than consent or contract. By its very nature, that right should not be exercised against controllers processing personal data in the exercise of their public duties. It should therefore not apply where the processing of the personal data is necessary for compliance with a legal obligation to which the controller is subject or for the performance of a task carried out in the public interest or in the exercise of an official authority vested in the controller. The data subject's right to transmit or receive personal data concerning him or her should not create an obligation for the controllers to adopt or maintain processing systems which are technically compatible. Where, in a certain set of personal data, more than one data subject is concerned, the right to receive the personal data should be without prejudice to the rights and freedoms of other data subjects in accordance with this Regulation. Furthermore, that right should not prejudice the right of the data subject to obtain the erasure of personal data and the limitations of that right as set out in this Regulation and should, in particular, not imply the erasure of personal data concerning the data subject which have been provided by him or her for the performance of a contract to the extent that and for as long as the personal data are necessary for the performance of that contract. Where technically feasible, the data subject should have the right to have the personal data transmitted directly from one controller to another.

P12 `GDPR:art:20:1`

> GDPR Article 20 Right to data portability, paragraph 1: The data subject shall have the right to receive the personal data concerning him or her, which he or she has provided to a controller, in a structured, commonly used and machine-readable format and have the right to transmit those data to another controller without hindrance from the controller to which the personal data have been provided, where:
> (a) the processing is based on consent pursuant to point (a) of Article 6(1) or point (a) of Article 9(2) or on a contract pursuant to point (b) of Article 6(1); and
> (b) the processing is carried out by automated means.

## q51: units

**Question:** Must a company tell its customers that hackers stole their data if the data was encrypted?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - When a personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller must communicate it to the data subjects without undue delay. (`GDPR:art:34:1`)
  - That communication is not required if the controller applied appropriate protection measures to the affected data that render them unintelligible to unauthorised persons, such as encryption. (`GDPR:art:34:3`)
- reference answer: Usually not. A breach likely to result in a high risk must be communicated to the people affected without undue delay, but this is not required if protection measures such as encryption made the stolen data unintelligible to anyone not authorised to access them.
- second annotator's reason: P8 states that communication to the data subject is not required if the controller has implemented appropriate technical and organisational protection measures, such as encryption, and those measures were applied to the personal data affected by the breach. This directly addresses the question, providing a condition under which a company does not need to inform customers about a data breach involving encrypted data.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:34:4` | none | no |
| P2 | `GDPR:art:33:3` | none | no |
| P3 | `GDPR:art:33:4` | none | no |
| P4 | `GDPR:rct:61` | none | no |
| P5 | `GDPR:rct:87` | none | no |
| P6 | `GDPR:art:33:2` | none | no |
| P7 | `GDPR:art:14:5` | none | no |
| P8 | `GDPR:art:34:3` | gold | yes |
| P9 | `GDPR:rct:57` | none | no |
| P10 | `GDPR:art:33:5` | none | no |
| P11 | `GDPR:art:15:1` | none | no |
| P12 | `GDPR:rct:63` | none | no |
| P13 | `GDPR:art:34:1` | gold | no |
| P14 | `GDPR:rct:86` | acceptable instead of GDPR:art:34:1 | no |

P8 `GDPR:art:34:3`

> GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 3: The communication to the data subject referred to in paragraph 1 shall not be required if any of the following conditions are met:
> (a) the controller has implemented appropriate technical and organisational protection measures, and those measures were applied to the personal data affected by the personal data breach, in particular those that render the personal data unintelligible to any person who is not authorised to access it, such as encryption;
> (b) the controller has taken subsequent measures which ensure that the high risk to the rights and freedoms of data subjects referred to in paragraph 1 is no longer likely to materialise;
> (c) it would involve disproportionate effort. In such a case, there shall instead be a public communication or similar measure whereby the data subjects are informed in an equally effective manner.

P13 `GDPR:art:34:1`

> GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 1: When the personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall communicate the personal data breach to the data subject without undue delay.

P14 `GDPR:rct:86`

> GDPR Recital 86: The controller should communicate to the data subject a personal data breach, without undue delay, where that personal data breach is likely to result in a high risk to the rights and freedoms of the natural person in order to allow him or her to take the necessary precautions. The communication should describe the nature of the personal data breach as well as recommendations for the natural person concerned to mitigate potential adverse effects. Such communications to data subjects should be made as soon as reasonably feasible and in close cooperation with the supervisory authority, respecting guidance provided by it or by other relevant authorities such as law-enforcement authorities. For example, the need to mitigate an immediate risk of damage would call for prompt communication with data subjects whereas the need to implement appropriate measures against continuing or similar personal data breaches may justify more time for communication.

## q57: units

**Question:** What check, declaration and marking does a high-risk AI system used for recruiting need before it can be sold?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - AI systems intended for the recruitment or selection of natural persons are high-risk systems listed in Annex III point 4(a). (`AIA:anx:III:p1`)
  - For high-risk AI systems in points 2 to 8 of Annex III, the provider follows the conformity assessment procedure based on internal control (Annex VI), without a notified body. (`AIA:art:43:2`)
  - The provider must draw up a written machine-readable, physical or electronically signed EU declaration of conformity for the system and keep it for the national competent authorities for 10 years after placing on the market. (`AIA:art:47:1`)
  - The CE marking must be affixed visibly, legibly and indelibly to the system or, where that is not possible, to its packaging or accompanying documentation. (`AIA:art:48:3`)
- reference answer: Recruitment AI is high-risk under Annex III point 4(a), so the provider runs the internal-control conformity assessment of Annex VI, without a notified body. It then draws up a written machine-readable, physical or electronically signed EU declaration of conformity, kept for 10 years, and affixes the CE marking visibly, legibly and indelibly (or on the packaging or documentation where that is not possible).
- second annotator's reason: P2, P9, and P10 state the checks, declaration, and marking required for high-risk AI systems before they can be sold. P2 mentions the need for the CE marking and the EU declaration of conformity, P9 details the EU declaration of conformity, and P10 outlines the importer's obligations, including verifying the conformity assessment and the presence of the CE marking.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:6:4` | none | no |
| P2 | `AIA:art:24:1` | none | yes |
| P3 | `AIA:art:48:3` | gold | no |
| P4 | `AIA:art:49:3` | none | no |
| P5 | `AIA:rct:129` | none | no |
| P6 | `AIA:art:17:1` | none | no |
| P7 | `AIA:rct:125` | acceptable instead of AIA:art:43:2 | no |
| P8 | `AIA:rct:57` | acceptable instead of AIA:anx:III:p1 | no |
| P9 | `AIA:art:47:1` | gold | yes |
| P10 | `AIA:art:23:1` | none | yes |
| P11 | `AIA:art:49:1` | none | no |
| P12 | `AIA:art:26:7` | none | no |
| P13 | `AIA:anx:III:p1` | gold | no |
| P14 | `AIA:art:43:2` | gold | no |

P2 `AIA:art:24:1`

> AIA Article 24 Obligations of distributors, paragraph 1: Before making a high-risk AI system available on the market, distributors shall verify that it bears the required CE marking, that it is accompanied by a copy of the EU declaration of conformity referred to in Article 47 and instructions for use, and that the provider and the importer of that system, as applicable, have complied with their respective obligations as laid down in Article 16, points (b) and (c) and Article 23(3).

P3 `AIA:art:48:3`

> AIA Article 48 CE marking, paragraph 3: The CE marking shall be affixed visibly, legibly and indelibly for high-risk AI systems. Where that is not possible or not warranted on account of the nature of the high-risk AI system, it shall be affixed to the packaging or to the accompanying documentation, as appropriate.

P7 `AIA:rct:125`

> AIA Recital 125: Given the complexity of high-risk AI systems and the risks that are associated with them, it is important to develop an adequate conformity assessment procedure for high-risk AI systems involving notified bodies, so-called third party conformity assessment. However, given the current experience of professional pre-market certifiers in the field of product safety and the different nature of risks involved, it is appropriate to limit, at least in an initial phase of application of this Regulation, the scope of application of third-party conformity assessment for high-risk AI systems other than those related to products. Therefore, the conformity assessment of such systems should be carried out as a general rule by the provider under its own responsibility, with the only exception of AI systems intended to be used for biometrics.

P8 `AIA:rct:57`

> AIA Recital 57: AI systems used in employment, workers management and access to self-employment, in particular for the recruitment and selection of persons, for making decisions affecting terms of the work-related relationship, promotion and termination of work-related contractual relationships, for allocating tasks on the basis of individual behaviour, personal traits or characteristics and for monitoring or evaluation of persons in work-related contractual relationships, should also be classified as high-risk, since those systems may have an appreciable impact on future career prospects, livelihoods of those persons and workers’ rights. Relevant work-related contractual relationships should, in a meaningful manner, involve employees and persons providing services through platforms as referred to in the Commission Work Programme 2021. Throughout the recruitment process and in the evaluation, promotion, or retention of persons in work-related contractual relationships, such systems may perpetuate historical patterns of discrimination, for example against women, certain age groups, persons with disabilities, or persons of certain racial or ethnic origins or sexual orientation. AI systems used to monitor the performance and behaviour of such persons may also undermine their fundamental rights to data protection and privacy.

P9 `AIA:art:47:1`

> AIA Article 47 EU declaration of conformity, paragraph 1: The provider shall draw up a written machine readable, physical or electronically signed EU declaration of conformity for each high-risk AI system, and keep it at the disposal of the national competent authorities for 10 years after the high-risk AI system has been placed on the market or put into service. The EU declaration of conformity shall identify the high-risk AI system for which it has been drawn up. A copy of the EU declaration of conformity shall be submitted to the relevant national competent authorities upon request.

P10 `AIA:art:23:1`

> AIA Article 23 Obligations of importers, paragraph 1: Before placing a high-risk AI system on the market, importers shall ensure that the system is in conformity with this Regulation by verifying that:
> (a) the relevant conformity assessment procedure referred to in Article 43 has been carried out by the provider of the high-risk AI system;
> (b) the provider has drawn up the technical documentation in accordance with Article 11 and Annex IV;
> (c) the system bears the required CE marking and is accompanied by the EU declaration of conformity referred to in Article 47 and instructions for use;
> (d) the provider has appointed an authorised representative in accordance with Article 22(1).

P13 `AIA:anx:III:p1`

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

P14 `AIA:art:43:2`

> AIA Article 43 Conformity assessment, paragraph 2: For high-risk AI systems referred to in points 2 to 8 of Annex III, providers shall follow the conformity assessment procedure based on internal control as referred to in Annex VI, which does not provide for the involvement of a notified body.

## q59: units

**Question:** How much training compute makes a GPAI model count as one with systemic risk, and how soon must its provider notify the Commission?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - A general-purpose AI model is presumed to have high impact capabilities, and so systemic risk, when the cumulative computation used for its training is greater than 10^25 floating point operations. (`AIA:art:51:2`)
  - The provider must notify the Commission without delay and in any event within two weeks after the threshold is met or it becomes known that it will be met. (`AIA:art:52:1`)
- reference answer: A model is presumed to have systemic risk when its cumulative training compute exceeds 10^25 floating point operations. The provider must notify the Commission without delay and in any event within two weeks after the threshold is met or it becomes known that it will be met.
- second annotator's reason: P1 states the training compute threshold for a GPAI model to be presumed as having systemic risk, and P14 states the notification deadline for the provider. Together, they fully answer the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:51:2` | gold | yes |
| P2 | `AIA:rct:111:p1` | none | no |
| P3 | `AIA:anx:XIII` | none | no |
| P4 | `AIA:art:55:1` | none | no |
| P5 | `AIA:art:52:5` | none | no |
| P6 | `AIA:rct:112` | acceptable instead of AIA:art:52:1 | no |
| P7 | `AIA:rct:114` | none | no |
| P8 | `AIA:art:52:3` | none | no |
| P9 | `AIA:art:52:2` | none | no |
| P10 | `AIA:art:51:1` | none | no |
| P11 | `AIA:rct:115` | none | no |
| P12 | `AIA:rct:111:p2` | none | no |
| P13 | `AIA:rct:113` | none | no |
| P14 | `AIA:art:52:1` | gold | yes |

P1 `AIA:art:51:2`

> AIA Article 51 Classification of general-purpose AI models as general-purpose AI models with systemic risk, paragraph 2: A general-purpose AI model shall be presumed to have high impact capabilities pursuant to paragraph 1, point (a), when the cumulative amount of computation used for its training measured in floating point operations is greater than 10^25.

P6 `AIA:rct:112`

> AIA Recital 112: It is also necessary to clarify a procedure for the classification of a general-purpose AI model with systemic risks. A general-purpose AI model that meets the applicable threshold for high-impact capabilities should be presumed to be a general-purpose AI models with systemic risk. The provider should notify the AI Office at the latest two weeks after the requirements are met or it becomes known that a general-purpose AI model will meet the requirements that lead to the presumption. This is especially relevant in relation to the threshold of floating point operations because training of general-purpose AI models takes considerable planning which includes the upfront allocation of compute resources and, therefore, providers of general-purpose AI models are able to know if their model would meet the threshold before the training is completed. In the context of that notification, the provider should be able to demonstrate that, because of its specific characteristics, a general-purpose AI model exceptionally does not present systemic risks, and that it thus should not be classified as a general-purpose AI model with systemic risks. That information is valuable for the AI Office to anticipate the placing on the market of general-purpose AI models with systemic risks and the providers can start to engage with the AI Office early on. That information is especially important with regard to general-purpose AI models that are planned to be released as open-source, given that, after the open-source model release, necessary measures to ensure compliance with the obligations under this Regulation may be more difficult to implement.

P14 `AIA:art:52:1`

> AIA Article 52 Procedure, paragraph 1: Where a general-purpose AI model meets the condition referred to in Article 51(1), point (a), the relevant provider shall notify the Commission without delay and in any event within two weeks after that requirement is met or it becomes known that it will be met. That notification shall include the information necessary to demonstrate that the relevant requirement has been met. If the Commission becomes aware of a general-purpose AI model presenting systemic risks of which it has not been notified, it may decide to designate it as a model with systemic risk.

## q61: units

**Question:** Who has to enter a high-risk AI system in the EU register, and who can look at the entries?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Before placing on the market or putting into service a high-risk AI system listed in Annex III (except point 2), the provider or its authorised representative must register itself and the system in the EU database. (`AIA:art:49:1`)
  - Deployers that are public authorities, Union institutions, bodies, offices or agencies, or act on their behalf, must register themselves and the use of the system before using it. (`AIA:art:49:3`)
  - High-risk AI systems for critical infrastructure (Annex III point 2) are registered at national level. (`AIA:art:49:5`)
  - The information registered under Article 49 is publicly accessible in a user-friendly, easily navigable and machine-readable way. (`AIA:art:71:4`)
  - Registrations of systems for law enforcement, migration, asylum and border control (Annex III points 1, 6 and 7) go into a secure non-public section that only the Commission and the competent national authorities can access. (`AIA:art:49:4`)
- reference answer: Providers (or their authorised representatives) must register themselves and each Annex III high-risk system before placing it on the market, and deployers that are public authorities or EU bodies, or act on their behalf, must register their use before using it; critical-infrastructure systems are registered nationally instead. The entries are publicly available in a user-friendly, machine-readable way, except registrations for law enforcement, migration, asylum and border control, which sit in a secure non-public section open only to the Commission and the competent national authorities.
- second annotator's reason: P1 states that the provider or authorised representative must register high-risk AI systems. P7 and P9 state that public authorities must register their use of high-risk AI systems. P8 states that most entries are publicly available, but P12 states that entries for law enforcement, migration, asylum and border control management are restricted to the Commission and national authorities. P11 states that the public can access the database for free.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:49:1` | gold | yes |
| P2 | `AIA:art:22:3` | none | no |
| P3 | `AIA:art:16` | none | no |
| P4 | `AIA:anx:VIII:s1` | none | no |
| P5 | `AIA:art:49:2` | none | no |
| P6 | `AIA:art:71:3` | none | no |
| P7 | `AIA:art:49:3` | gold | yes |
| P8 | `AIA:art:71:4` | gold | yes |
| P9 | `AIA:art:26:8` | none | yes |
| P10 | `AIA:art:49:5` | gold | no |
| P11 | `AIA:rct:131:p1` | acceptable instead of AIA:art:49:1, AIA:art:49:3, AIA:art:49:5, AIA:art:71:4, AIA:art:49:4 | yes |
| P12 | `AIA:art:49:4` | gold | yes |
| P13 | `AIA:anx:VIII:s3` | none | no |
| P14 | `AIA:art:71:1` | none | no |

P1 `AIA:art:49:1`

> AIA Article 49 Registration, paragraph 1: Before placing on the market or putting into service a high-risk AI system listed in Annex III, with the exception of high-risk AI systems referred to in point 2 of Annex III, the provider or, where applicable, the authorised representative shall register themselves and their system in the EU database referred to in Article 71.

P7 `AIA:art:49:3`

> AIA Article 49 Registration, paragraph 3: Before putting into service or using a high-risk AI system listed in Annex III, with the exception of high-risk AI systems listed in point 2 of Annex III, deployers that are public authorities, Union institutions, bodies, offices or agencies or persons acting on their behalf shall register themselves, select the system and register its use in the EU database referred to in Article 71.

P8 `AIA:art:71:4`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 4: With the exception of the section referred to in Article 49(4) and Article 60(4), point (c), the information contained in the EU database registered in accordance with Article 49 shall be accessible and publicly available in a user-friendly manner. The information should be easily navigable and machine-readable. The information registered in accordance with Article 60 shall be accessible only to market surveillance authorities and the Commission, unless the prospective provider or provider has given consent for also making the information accessible the public.

P9 `AIA:art:26:8`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 8: Deployers of high-risk AI systems that are public authorities, or Union institutions, bodies, offices or agencies shall comply with the registration obligations referred to in Article 49. When such deployers find that the high-risk AI system that they envisage using has not been registered in the EU database referred to in Article 71, they shall not use that system and shall inform the provider or the distributor.

P10 `AIA:art:49:5`

> AIA Article 49 Registration, paragraph 5: High-risk AI systems referred to in point 2 of Annex III shall be registered at national level.

P11 `AIA:rct:131:p1`

> AIA Recital 131: In order to facilitate the work of the Commission and the Member States in the AI field as well as to increase the transparency towards the public, providers of high-risk AI systems other than those related to products falling within the scope of relevant existing Union harmonisation legislation, as well as providers who consider that an AI system listed in the high-risk use cases in an annex to this Regulation is not high-risk on the basis of a derogation, should be required to register themselves and information about their AI system in an EU database, to be established and managed by the Commission. Before using an AI system listed in the high-risk use cases in an annex to this Regulation, deployers of high-risk AI systems that are public authorities, agencies or bodies, should register themselves in such database and select the system that they envisage to use. Other deployers should be entitled to do so voluntarily. This section of the EU database should be publicly accessible, free of charge, the information should be easily navigable, understandable and machine-readable. The EU database should also be user-friendly, for example by providing search functionalities, including through keywords, allowing the general public to find relevant information to be submitted upon the registration of high-risk AI systems and on the use case of high-risk AI systems, set out in an annex to this Regulation, to which the high-risk AI systems correspond. Any substantial modification of high-risk AI systems should also be registered in the EU database. For high-risk AI systems in the area of law enforcement, migration, asylum and border control management, the registration obligations should be fulfilled in a secure non-public section of the EU database. Access to the secure non-public section should be strictly limited to the Commission as well as to market surveillance authorities with regard to their national section of that database. High-risk AI systems in the area of critical infrastructure should only be registered at national level. The Commission should be the controller of the EU database, in accordance with Regulation (EU) 2018/1725. In order to ensure the full functionality of the EU database, when deployed, the procedure for setting the database should include the development of functional specifications by the Commission and an independent audit report. The Commission should take into account cybersecurity risks when carrying out its tasks as data controller on the EU database.

P12 `AIA:art:49:4`

> AIA Article 49 Registration, paragraph 4: For high-risk AI systems referred to in points 1, 6 and 7 of Annex III, in the areas of law enforcement, migration, asylum and border control management, the registration referred to in paragraphs 1, 2 and 3 of this Article shall be in a secure non-public section of the EU database referred to in Article 71 and shall include only the following information, as applicable, referred to in:
> (a) Section A, points 1 to 10, of Annex VIII, with the exception of points 6, 8 and 9;
> (b) Section B, points 1 to 5, and points 8 and 9 of Annex VIII;
> (c) Section C, points 1 to 3, of Annex VIII;
> (d) points 1, 2, 3 and 5, of Annex IX.
> Only the Commission and national authorities referred to in Article 74(8) shall have access to the respective restricted sections of the EU database listed in the first subparagraph of this paragraph.

## q65: units

**Question:** When are two companies joint controllers rather than controller and processor, and what must be agreed in each case?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Two or more controllers that jointly determine the purposes and means of processing are joint controllers. (`GDPR:art:26:1`)
  - A processor is a body that processes personal data on behalf of the controller, while the controller determines the purposes and means of the processing. (`GDPR:art:4:p1`)
  - Joint controllers must determine their respective responsibilities for compliance in a transparent arrangement between them, in particular for the exercise of data subject rights and the information duties of Articles 13 and 14, unless those responsibilities are set by Union or Member State law. (`GDPR:art:26:1`)
  - Processing by a processor must be governed by a contract or other legal act binding on the processor that sets out the subject-matter, duration, nature and purpose of the processing, the type of personal data, the categories of data subjects and the controller's obligations and rights. (`GDPR:art:28:3`)
  - The contract must stipulate that the processor processes only on the controller's documented instructions, ensures confidentiality of authorised persons and takes the security measures of Article 32. (`GDPR:art:28:3`)
  - The contract must stipulate that the processor respects the conditions for engaging another processor and assists the controller with data subject requests and with the obligations of Articles 32 to 36. (`GDPR:art:28:3`)
  - The contract must stipulate that the processor deletes or returns the data at the end of the service and makes available the information needed to demonstrate compliance, allowing audits and inspections. (`GDPR:art:28:3`)
- reference answer: Companies are joint controllers when they jointly determine the purposes and means of the processing; a processor only processes personal data on behalf of a controller that decides them. Joint controllers must set out their respective responsibilities, in particular for data subject rights and information duties, in a transparent arrangement, unless the law already sets them. A controller and processor need a binding contract or legal act describing the processing and requiring the processor to act only on documented instructions, ensure confidentiality and Article 32 security, respect the rules on sub-processors, assist with data subject requests and Articles 32 to 36, delete or return the data at the end, and allow audits.
- second annotator's reason: P13 states when two companies are joint controllers, and P13 and P10 state what must be agreed. P1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12 and 14 do not mention this.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:82:4` | none | no |
| P2 | `GDPR:art:28:2` | none | no |
| P3 | `GDPR:art:28:4` | none | no |
| P4 | `GDPR:rct:126` | none | no |
| P5 | `GDPR:art:28:6` | none | no |
| P6 | `GDPR:art:28:3` | gold | no |
| P7 | `GDPR:art:26:3` | none | no |
| P8 | `GDPR:art:4:p1` | gold | no |
| P9 | `GDPR:art:62:2` | none | no |
| P10 | `GDPR:art:26:2` | none | yes |
| P11 | `GDPR:rct:82` | none | no |
| P12 | `GDPR:art:27:4` | none | no |
| P13 | `GDPR:art:26:1` | gold | yes |
| P14 | `GDPR:rct:81` | none | no |

P6 `GDPR:art:28:3`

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

P8 `GDPR:art:4:p1`

> GDPR Article 4 Definitions: For the purposes of this Regulation:
> (1) ‘personal data’ means any information relating to an identified or identifiable natural person (‘data subject’); an identifiable natural person is one who can be identified, directly or indirectly, in particular by reference to an identifier such as a name, an identification number, location data, an online identifier or to one or more factors specific to the physical, physiological, genetic, mental, economic, cultural or social identity of that natural person;
> (2) ‘processing’ means any operation or set of operations which is performed on personal data or on sets of personal data, whether or not by automated means, such as collection, recording, organisation, structuring, storage, adaptation or alteration, retrieval, consultation, use, disclosure by transmission, dissemination or otherwise making available, alignment or combination, restriction, erasure or destruction;
> (3) ‘restriction of processing’ means the marking of stored personal data with the aim of limiting their processing in the future;
> (4) ‘profiling’ means any form of automated processing of personal data consisting of the use of personal data to evaluate certain personal aspects relating to a natural person, in particular to analyse or predict aspects concerning that natural person's performance at work, economic situation, health, personal preferences, interests, reliability, behaviour, location or movements;
> (5) ‘pseudonymisation’ means the processing of personal data in such a manner that the personal data can no longer be attributed to a specific data subject without the use of additional information, provided that such additional information is kept separately and is subject to technical and organisational measures to ensure that the personal data are not attributed to an identified or identifiable natural person;
> (6) ‘filing system’ means any structured set of personal data which are accessible according to specific criteria, whether centralised, decentralised or dispersed on a functional or geographical basis;
> (7) ‘controller’ means the natural or legal person, public authority, agency or other body which, alone or jointly with others, determines the purposes and means of the processing of personal data; where the purposes and means of such processing are determined by Union or Member State law, the controller or the specific criteria for its nomination may be provided for by Union or Member State law;
> (8) ‘processor’ means a natural or legal person, public authority, agency or other body which processes personal data on behalf of the controller;

P10 `GDPR:art:26:2`

> GDPR Article 26 Joint controllers, paragraph 2: The arrangement referred to in paragraph 1 shall duly reflect the respective roles and relationships of the joint controllers vis-à-vis the data subjects. The essence of the arrangement shall be made available to the data subject.

P13 `GDPR:art:26:1`

> GDPR Article 26 Joint controllers, paragraph 1: Where two or more controllers jointly determine the purposes and means of processing, they shall be joint controllers. They shall in a transparent manner determine their respective responsibilities for compliance with the obligations under this Regulation, in particular as regards the exercising of the rights of the data subject and their respective duties to provide the information referred to in Articles 13 and 14, by means of an arrangement between them unless, and in so far as, the respective responsibilities of the controllers are determined by Union or Member State law to which the controllers are subject. The arrangement may designate a contact point for data subjects.

## q67: units

**Question:** Can children, or adults who cannot consent themselves, take part in a study that tests a medical device?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Incapacitated subjects may take part only if, besides the conditions of Article 62(4), their legally designated representative has given informed consent, they received adequate information, and any explicit wish to refuse or withdraw is respected. (`MDR:art:64:1`)
  - For incapacitated subjects, no incentives beyond compensation for expenses and lost earnings are allowed, the investigation must be essential for such subjects with no comparable data obtainable otherwise, relate directly to their medical condition, and be expected on scientific grounds to bring them a direct benefit outweighing the risks and burdens. (`MDR:art:64:1`)
  - Minors may take part only if, besides the conditions of Article 62(4), their legally designated representative has given informed consent, they received information adapted to their age and maturity from investigators experienced with children, take part in the consent procedure, their explicit wish to refuse or withdraw is respected, and their own consent is obtained if they reach legal competence during the investigation. (`MDR:art:65`)
  - For minors, no incentives beyond compensation are allowed, the investigation must concern a condition occurring only in minors or be essential to validate data for minors, relate directly to the minor's condition or be possible only on minors, and be expected on scientific grounds to bring a direct benefit outweighing the risks and burdens. (`MDR:art:65`)
- reference answer: Yes, but only under strict conditions in addition to those of Article 62(4). For both groups the legally designated representative must give informed consent, the subject must receive adequate information and any refusal or wish to withdraw must be respected, no incentives beyond compensation are allowed, the investigation must be essential for that group and relate to their condition, and there must be scientific grounds to expect a direct benefit outweighing the risks and burdens. Minors must also be informed in an age-appropriate way by investigators experienced with children, take part in the consent procedure, and give their own consent if they reach legal competence during the investigation.
- second annotator's reason: P7 and P11 state the conditions for clinical investigations on incapacitated subjects and minors, respectively. P5 states the general conditions for clinical investigations, including the requirement for informed consent from the subject or their legally designated representative. P9 defines informed consent, including for minors and incapacitated subjects. P10 clarifies that national law may require assent from minors capable of forming an opinion. P12 states the right to withdraw from a clinical investigation. P14 describes the process for seeking informed consent in emergency situations.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:62:1` | none | no |
| P2 | `MDR:art:71:4` | none | no |
| P3 | `MDR:art:68:1` | none | no |
| P4 | `MDR:art:64:2` | none | no |
| P5 | `MDR:art:62:4:p1` | none | yes |
| P6 | `MDR:art:68:3` | none | no |
| P7 | `MDR:art:64:1` | gold | yes |
| P8 | `MDR:anx:XV:s7:p2` | none | no |
| P9 | `MDR:art:2:p7` | none | yes |
| P10 | `MDR:art:63:7` | none | yes |
| P11 | `MDR:art:65` | gold | yes |
| P12 | `MDR:art:62:5` | none | yes |
| P13 | `MDR:art:62:3` | none | no |
| P14 | `MDR:art:68:2` | none | yes |

P5 `MDR:art:62:4:p1`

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

P7 `MDR:art:64:1`

> MDR Article 64 Clinical investigations on incapacitated subjects, paragraph 1: In the case of incapacitated subjects who have not given, or have not refused to give, informed consent before the onset of their incapacity, a clinical investigation may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
> (a) the informed consent of their legally designated representative has been obtained;
> (b) the incapacitated subjects have received the information referred to in Article 63(2) in a way that is adequate in view of their capacity to understand it;
> (c) the explicit wish of an incapacitated subject who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
> (d) no incentives or financial inducements are given to subjects or their legally designated representatives, except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
> (e) the clinical investigation is essential with respect to incapacitated subjects and data of comparable validity cannot be obtained in clinical investigations on persons able to give informed consent, or by other research methods;
> (f) the clinical investigation relates directly to a medical condition from which the subject suffers;
> (g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the incapacitated subject outweighing the risks and burdens involved.

P9 `MDR:art:2:p7`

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

P10 `MDR:art:63:7`

> MDR Article 63 Informed consent, paragraph 7: This Regulation is without prejudice to national law requiring that, in addition to the informed consent given by the legally designated representative, a minor who is capable of forming an opinion and assessing the information given to him or her, shall also assent in order to participate in a clinical investigation.

P11 `MDR:art:65`

> MDR Article 65 Clinical investigations on minors: A clinical investigation on minors may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
> (a) the informed consent of their legally designated representative has been obtained;
> (b) the minors have received the information referred to in Article 63(2) in a way adapted to their age and mental maturity and from investigators or members of the investigating team who are trained or experienced in working with children;
> (c) the explicit wish of a minor who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
> (d) no incentives or financial inducements are given to the subject or his or her legally designated representative except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
> (e) the clinical investigation is intended to investigate treatments for a medical condition that only occurs in minors or the clinical investigation is essential with respect to minors to validate data obtained in clinical investigations on persons able to give informed consent or by other research methods;
> (f) the clinical investigation either relates directly to a medical condition from which the minor concerned suffers or is of such a nature that it can only be carried out on minors;
> (g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the minor subject outweighing the risks and burdens involved;
> (h) the minor shall take part in the informed consent procedure in a way adapted to his or her age and mental maturity;
> (i) if during a clinical investigation the minor reaches the age of legal competence to give informed consent as defined in national law, his or her express informed consent shall be obtained before that subject can continue to participate in the clinical investigation.

P12 `MDR:art:62:5`

> MDR Article 62 General requirements regarding clinical investigations conducted to demonstrate conformity of devices, paragraph 5: Any subject, or, where the subject is not able to give informed consent, his or her legally designated representative, may, without any resulting detriment and without having to provide any justification, withdraw from the clinical investigation at any time by revoking his or her informed consent. Without prejudice to Directive 95/46/EC, the withdrawal of the informed consent shall not affect the activities already carried out and the use of data obtained based on informed consent before its withdrawal.

P14 `MDR:art:68:2`

> MDR Article 68 Clinical investigations in emergency situations, paragraph 2: Following an intervention pursuant to paragraph 1 of this Article, informed consent in accordance with Article 63 shall be sought to continue the participation of the subject in the clinical investigation, and information on the clinical investigation shall be given, in accordance with the following requirements:
> (a) regarding incapacitated subjects and minors, the informed consent shall be sought by the investigator from his or her legally designated representative without undue delay and the information referred to in Article 63(2) shall be given as soon as possible to the subject and to his or her legally designated representative;
> (b) regarding other subjects, the informed consent shall be sought by the investigator without undue delay from the subject or his or her legally designated representative, whichever can be done sooner, and the information referred to in Article 63(2) shall be given as soon as possible to the subject or his or her legally designated representative, as applicable.
> For the purposes of point (b) where informed consent has been obtained from the legally designated representative, informed consent to continue the participation in the clinical investigation shall be obtained from the subject as soon as he or she is capable of giving informed consent.

## q69: units

**Question:** We make AI-based medical devices and already run the quality management system the MDR asks for. Do we need a second one for the AI Act?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Providers of high-risk AI systems that are subject to quality management system obligations under sectoral Union law may include the AI Act aspects as part of the quality management system under that law. (`AIA:art:17:3`)
  - The integrated system must still cover at least the AI Act aspects of Article 17(1), such as the regulatory compliance strategy, design and development controls, testing and validation, data management, risk management, post-market monitoring, serious incident reporting, record-keeping and an accountability framework. (`AIA:art:17:1`)
  - Under the MDR, manufacturers must establish, document, implement, maintain, keep up to date and continually improve a quality management system covering the aspects listed in Article 10(9). (`MDR:art:10:9`)
- reference answer: No. The MDR already requires a quality management system (Article 10(9)), and Article 17(3) of the AI Act lets providers subject to such sectoral obligations include the AI Act aspects in that system. The integrated system must still cover the AI-specific aspects of Article 17(1), such as data management, testing and validation, risk management, post-market monitoring, incident reporting and accountability.
- second annotator's reason: P12 and P14 state that providers of high-risk AI systems that are subject to obligations regarding quality management systems under relevant sectoral Union law may include the aspects listed in AIA Article 17 as part of the quality management systems pursuant to that law. The MDR is relevant sectoral Union law and requires a quality management system. Therefore, the AI Act does not require a second quality management system.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:1:7` | none | no |
| P2 | `MDR:art:2:p1` | none | no |
| P3 | `MDR:art:1:3` | none | no |
| P4 | `AIA:art:17:1` | gold | no |
| P5 | `MDR:anx:IX:s2:p1` | none | no |
| P6 | `AIA:art:8:2` | none | no |
| P7 | `AIA:rct:146` | none | no |
| P8 | `AIA:rct:64` | none | no |
| P9 | `MDR:rct:32` | acceptable instead of MDR:art:10:9 | no |
| P10 | `MDR:art:10:9` | gold | no |
| P11 | `MDR:rct:6` | none | no |
| P12 | `AIA:art:17:3` | gold | yes |
| P13 | `MDR:anx:IX:s2:p2` | none | no |
| P14 | `AIA:rct:81` | acceptable instead of AIA:art:17:3 | yes |

P4 `AIA:art:17:1`

> AIA Article 17 Quality management system, paragraph 1: Providers of high-risk AI systems shall put a quality management system in place that ensures compliance with this Regulation. That system shall be documented in a systematic and orderly manner in the form of written policies, procedures and instructions, and shall include at least the following aspects:
> (a) a strategy for regulatory compliance, including compliance with conformity assessment procedures and procedures for the management of modifications to the high-risk AI system;
> (b) techniques, procedures and systematic actions to be used for the design, design control and design verification of the high-risk AI system;
> (c) techniques, procedures and systematic actions to be used for the development, quality control and quality assurance of the high-risk AI system;
> (d) examination, test and validation procedures to be carried out before, during and after the development of the high-risk AI system, and the frequency with which they have to be carried out;
> (e) technical specifications, including standards, to be applied and, where the relevant harmonised standards are not applied in full or do not cover all of the relevant requirements set out in Section 2, the means to be used to ensure that the high-risk AI system complies with those requirements;
> (f) systems and procedures for data management, including data acquisition, data collection, data analysis, data labelling, data storage, data filtration, data mining, data aggregation, data retention and any other operation regarding the data that is performed before and for the purpose of the placing on the market or the putting into service of high-risk AI systems;
> (g) the risk management system referred to in Article 9;
> (h) the setting-up, implementation and maintenance of a post-market monitoring system, in accordance with Article 72;
> (i) procedures related to the reporting of a serious incident in accordance with Article 73;
> (j) the handling of communication with national competent authorities, other relevant authorities, including those providing or supporting the access to data, notified bodies, other operators, customers or other interested parties;
> (k) systems and procedures for record-keeping of all relevant documentation and information;
> (l) resource management, including security-of-supply related measures;
> (m) an accountability framework setting out the responsibilities of the management and other staff with regard to all the aspects listed in this paragraph.

P9 `MDR:rct:32`

> MDR Recital 32: To ensure that devices manufactured in series production continue to be in conformity with the requirements of this Regulation and that experience from the use of the devices they manufacture is taken into account for the production process, all manufacturers should have a quality management system and a post-market surveillance system in place which should be proportionate to the risk class and the type of the device in question. In addition, in order to minimize risks or prevent incidents related to devices, manufacturers should establish a system for risk management and a system for reporting of incidents and field safety corrective actions.

P10 `MDR:art:10:9`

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

P12 `AIA:art:17:3`

> AIA Article 17 Quality management system, paragraph 3: Providers of high-risk AI systems that are subject to obligations regarding quality management systems or an equivalent function under relevant sectoral Union law may include the aspects listed in paragraph 1 as part of the quality management systems pursuant to that law.

P14 `AIA:rct:81`

> AIA Recital 81: The provider should establish a sound quality management system, ensure the accomplishment of the required conformity assessment procedure, draw up the relevant documentation and establish a robust post-market monitoring system. Providers of high-risk AI systems that are subject to obligations regarding quality management systems under relevant sectoral Union law should have the possibility to include the elements of the quality management system provided for in this Regulation as part of the existing quality management system provided for in that other sectoral Union law. The complementarity between this Regulation and existing sectoral Union law should also be taken into account in future standardisation activities or guidance adopted by the Commission. Public authorities which put into service high-risk AI systems for their own use may adopt and implement the rules for the quality management system as part of the quality management system adopted at a national or regional level, as appropriate, taking into account the specificities of the sector and the competences and organisation of the public authority concerned.

## q73: units

**Question:** We are a US firm that makes AI-based medical devices. Do we need a representative inside the EU under the AI Act and the MDR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Under the AI Act, providers established in third countries must, before making their high-risk AI systems available on the Union market, appoint by written mandate an authorised representative established in the Union. (`AIA:art:22:1`)
  - Under the MDR, a manufacturer not established in a Member State may place a device on the Union market only if it designates a sole authorised representative. (`MDR:art:11:1`)
- reference answer: Yes, under both. The AI Act requires a provider established outside the EU to appoint, by written mandate, an authorised representative established in the Union before making a high-risk AI system available there, and the MDR allows a manufacturer not established in a Member State to place a device on the market only if it designates a sole authorised representative.
- second annotator's reason: P1, P3, P4, P6, P10, P11 and P13 state that a firm outside the EU that makes medical devices or AI systems needs an authorised representative inside the EU. P9 lists the representative's tasks. P14 states the same rule for clinical investigations of medical devices, but the question is about devices, not investigations.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:11:5` | none | yes |
| P2 | `MDR:rct:6` | none | no |
| P3 | `MDR:rct:35` | none | yes |
| P4 | `AIA:rct:82` | acceptable instead of AIA:art:22:1 | yes |
| P5 | `AIA:rct:84` | none | no |
| P6 | `AIA:art:22:1` | gold | yes |
| P7 | `MDR:art:11:7` | none | no |
| P8 | `AIA:rct:1` | none | no |
| P9 | `MDR:art:11:3` | none | yes |
| P10 | `MDR:art:2:p5` | none | yes |
| P11 | `MDR:art:11:1` | gold | yes |
| P12 | `MDR:art:1:7` | none | no |
| P13 | `AIA:art:54:1` | none | yes |
| P14 | `MDR:art:62:2` | none | no |

P1 `MDR:art:11:5`

> MDR Article 11 Authorised representative, paragraph 5: Without prejudice to paragraph 4 of this Article, where the manufacturer is not established in a Member State and has not complied with the obligations laid down in Article 10, the authorised representative shall be legally liable for defective devices on the same basis as, and jointly and severally with, the manufacturer.

P3 `MDR:rct:35`

> MDR Recital 35: For manufacturers who are not established in the Union, the authorised representative plays a pivotal role in ensuring the compliance of the devices produced by those manufacturers and in serving as their contact person established in the Union. Given that pivotal role, for the purposes of enforcement it is appropriate to make the authorised representative legally liable for defective devices in the event that a manufacturer established outside the Union has not complied with its general obligations. The liability of the authorised representative provided for in this Regulation is without prejudice to the provisions of Directive 85/374/EEC, and accordingly the authorised representative should be jointly and severally liable with the importer and the manufacturer. The tasks of an authorised representative should be defined in a written mandate. Considering the role of authorised representatives, the minimum requirements they should meet should be clearly defined, including the requirement of having available a person who fulfils minimum conditions of qualification which should be similar to those for a manufacturer's person responsible for regulatory compliance.

P4 `AIA:rct:82`

> AIA Recital 82: To enable enforcement of this Regulation and create a level playing field for operators, and, taking into account the different forms of making available of digital products, it is important to ensure that, under all circumstances, a person established in the Union can provide authorities with all the necessary information on the compliance of an AI system. Therefore, prior to making their AI systems available in the Union, providers established in third countries should, by written mandate, appoint an authorised representative established in the Union. This authorised representative plays a pivotal role in ensuring the compliance of the high-risk AI systems placed on the market or put into service in the Union by those providers who are not established in the Union and in serving as their contact person established in the Union.

P6 `AIA:art:22:1`

> AIA Article 22 Authorised representatives of providers of high-risk AI systems, paragraph 1: Prior to making their high-risk AI systems available on the Union market, providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union.

P9 `MDR:art:11:3`

> MDR Article 11 Authorised representative, paragraph 3: The authorised representative shall perform the tasks specified in the mandate agreed between it and the manufacturer. The authorised representative shall provide a copy of the mandate to the competent authority, upon request.
> The mandate shall require, and the manufacturer shall enable, the authorised representative to perform at least the following tasks in relation to the devices that it covers:
> (a) verify that the EU declaration of conformity and technical documentation have been drawn up and, where applicable, that an appropriate conformity assessment procedure has been carried out by the manufacturer;
> (b) keep available a copy of the technical documentation, the EU declaration of conformity and, if applicable, a copy of the relevant certificate, including any amendments and supplements, issued in accordance with Article 56, at the disposal of competent authorities for the period referred to in Article 10(8);
> (c) comply with the registration obligations laid down in Article 31 and verify that the manufacturer has complied with the registration obligations laid down in Articles 27 and 29;
> (d) in response to a request from a competent authority, provide that competent authority with all the information and documentation necessary to demonstrate the conformity of a device, in an official Union language determined by the Member State concerned;
> (e) forward to the manufacturer any request by a competent authority of the Member State in which the authorised representative has its registered place of business for samples, or access to a device and verify that the competent authority receives the samples or is given access to the device;
> (f) cooperate with the competent authorities on any preventive or corrective action taken to eliminate or, if that is not possible, mitigate the risks posed by devices;
> (g) immediately inform the manufacturer about complaints and reports from healthcare professionals, patients and users about suspected incidents related to a device for which they have been designated;
> (h) terminate the mandate if the manufacturer acts contrary to its obligations under this Regulation.

P10 `MDR:art:2:p5`

> MDR Article 2 Definitions: (32) ‘authorised representative’ means any natural or legal person established within the Union who has received and accepted a written mandate from a manufacturer, located outside the Union, to act on the manufacturer's behalf in relation to specified tasks with regard to the latter's obligations under this Regulation;
> (33) ‘importer’ means any natural or legal person established within the Union that places a device from a third country on the Union market;
> (34) ‘distributor’ means any natural or legal person in the supply chain, other than the manufacturer or the importer, that makes a device available on the market, up until the point of putting into service;
> (35) ‘economic operator’ means a manufacturer, an authorised representative, an importer, a distributor or the person referred to in Article 22(1) and 22(3);
> (36) ‘health institution’ means an organisation the primary purpose of which is the care or treatment of patients or the promotion of public health;
> (37) ‘user’ means any healthcare professional or lay person who uses a device;
> (38) ‘lay person’ means an individual who does not have formal education in a relevant field of healthcare or medical discipline;
> (39) ‘reprocessing’ means a process carried out on a used device in order to allow its safe reuse including cleaning, disinfection, sterilisation and related procedures, as well as testing and restoring the technical and functional safety of the used device;
> (40) ‘conformity assessment’ means the process demonstrating whether the requirements of this Regulation relating to a device have been fulfilled;
> (41) ‘conformity assessment body’ means a body that performs third-party conformity assessment activities including calibration, testing, certification and inspection;
> (42) ‘notified body’ means a conformity assessment body designated in accordance with this Regulation;
> (43) ‘CE marking of conformity’ or ‘CE marking’ means a marking by which a manufacturer indicates that a device is in conformity with the applicable requirements set out in this Regulation and other applicable Union harmonisation legislation providing for its affixing;
> (44) ‘clinical evaluation’ means a systematic and planned process to continuously generate, collect, analyse and assess the clinical data pertaining to a device in order to verify the safety and performance, including clinical benefits, of the device when used as intended by the manufacturer;

P11 `MDR:art:11:1`

> MDR Article 11 Authorised representative, paragraph 1: Where the manufacturer of a device is not established in a Member State, the device may only be placed on the Union market if the manufacturer designates a sole authorised representative.

P13 `AIA:art:54:1`

> AIA Article 54 Authorised representatives of providers of general-purpose AI models, paragraph 1: Prior to placing a general-purpose AI model on the Union market, providers established in third countries shall, by written mandate, appoint an authorised representative which is established in the Union.

## q77: answerability

**Question:** Does an AI system that is a medical device go through one conformity assessment or two?

- type: `cross_regulation`
- answerable: primary True, second False (valid)
- key facts:
  - For high-risk AI systems covered by the legislation in Section A of Annex I, such as the MDR, the provider follows the conformity assessment procedure required under that legislation, and the AI Act requirements of Chapter III Section 2 are part of that assessment. (`AIA:art:43:3`)
  - Notified bodies notified under that legislation may check the AI Act requirements, provided their compliance with Article 31(4), (5), (10) and (11) was assessed in their notification. (`AIA:art:43:3`)
  - Under the MDR, the manufacturer must carry out a conformity assessment according to the procedures of Annexes IX to XI before placing the device on the market. (`MDR:art:52:1`)
- reference answer: One. Under Article 43(3) of the AI Act the provider follows the MDR conformity assessment procedure (Annexes IX to XI, required before placing the device on the market), and the AI Act requirements are assessed as part of it. The MDR notified body may check the AI requirements if its compliance with Article 31(4), (5), (10) and (11) of the AI Act was assessed in its notification.
- second annotator's reason: The passages provided do not explicitly state whether an AI system that is a medical device undergoes one or two conformity assessments. The AI Act (AIA) and the Medical Device Regulation (MDR) describe conformity assessment procedures separately, but none of the passages directly address the combined scenario of an AI system that is also a medical device. Therefore, the question is not answerable based on the provided passages.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:52:4` | none | no |
| P2 | `AIA:rct:128` | none | no |
| P3 | `AIA:rct:50` | none | no |
| P4 | `MDR:art:52:6` | none | no |
| P5 | `MDR:art:52:1` | gold | no |
| P6 | `AIA:art:43:4` | none | no |
| P7 | `AIA:anx:VI` | none | no |
| P8 | `AIA:art:43:2` | none | no |
| P9 | `AIA:rct:123` | none | no |
| P10 | `AIA:anx:VII:s2` | none | no |
| P11 | `AIA:art:43:1` | none | no |
| P12 | `AIA:rct:125` | none | no |
| P13 | `AIA:art:43:3` | gold | no |
| P14 | `AIA:anx:VII:s4:p2` | none | no |

P5 `MDR:art:52:1`

> MDR Article 52 Conformity assessment procedures, paragraph 1: Prior to placing a device on the market, manufacturers shall undertake an assessment of the conformity of that device, in accordance with the applicable conformity assessment procedures set out in Annexes IX to XI.

P13 `AIA:art:43:3`

> AIA Article 43 Conformity assessment, paragraph 3: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, the provider shall follow the relevant conformity assessment procedure as required under those legal acts. The requirements set out in Section 2 of this Chapter shall apply to those high-risk AI systems and shall be part of that assessment. Points 4.3., 4.4., 4.5. and the fifth paragraph of point 4.6 of Annex VII shall also apply.
> For the purposes of that assessment, notified bodies which have been notified under those legal acts shall be entitled to control the conformity of the high-risk AI systems with the requirements set out in Section 2, provided that the compliance of those notified bodies with requirements laid down in Article 31(4), (5), (10) and (11) has been assessed in the context of the notification procedure under those legal acts.
> Where a legal act listed in Section A of Annex I enables the product manufacturer to opt out from a third-party conformity assessment, provided that that manufacturer has applied all harmonised standards covering all the relevant requirements, that manufacturer may use that option only if it has also applied harmonised standards or, where applicable, common specifications referred to in Article 41, covering all requirements set out in Section 2 of this Chapter.

## q79: units

**Question:** Which public EU databases exist for high-risk AI systems and for medical devices, and who runs them?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - The Commission, in collaboration with the Member States, sets up and maintains the EU database for the high-risk AI systems of Annex III registered under the AI Act. (`AIA:art:71:1`)
  - The information registered in the AI Act database is publicly accessible in a user-friendly, machine-readable way, except the secure non-public sections. (`AIA:art:71:4`)
  - For medical devices, the Commission, after consulting the MDCG, sets up, maintains and manages the European database on medical devices (Eudamed), which among other things informs the public about devices on the market, certificates, economic operators and clinical investigations. (`MDR:art:33:1`)
- reference answer: For high-risk AI systems there is the EU database of Article 71 of the AI Act, set up and maintained by the Commission with the Member States and publicly accessible except for its secure non-public sections. For medical devices there is Eudamed, set up, maintained and managed by the Commission after consulting the MDCG, which informs the public about devices, certificates, economic operators and clinical investigations.
- second annotator's reason: P3, P5, P9, P10, and P12 state the answers for the medical devices database and the high-risk AI systems database, respectively. P3 and P5 state that the European database on medical devices (Eudamed) is set up, maintained, and managed by the Commission. P9, P10, and P12 state that the EU database for high-risk AI systems is established, managed, and controlled by the Commission.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:49` | none | no |
| P2 | `AIA:rct:68` | none | no |
| P3 | `MDR:art:33:1` | gold | yes |
| P4 | `AIA:rct:46` | none | no |
| P5 | `MDR:rct:44` | acceptable instead of MDR:art:33:1 | yes |
| P6 | `AIA:art:71:2` | none | no |
| P7 | `AIA:art:71:5` | none | no |
| P8 | `AIA:art:71:3` | none | no |
| P9 | `AIA:art:71:1` | gold | yes |
| P10 | `AIA:art:71:6` | none | yes |
| P11 | `AIA:art:71:4` | gold | no |
| P12 | `AIA:rct:131:p1` | acceptable instead of AIA:art:71:1, AIA:art:71:4 | yes |
| P13 | `AIA:art:26:8` | none | no |
| P14 | `AIA:art:49:3` | none | no |

P3 `MDR:art:33:1`

> MDR Article 33 European database on medical devices, paragraph 1: The Commission, after consulting the MDCG, shall set up, maintain and manage the European database on medical devices (‘Eudamed’) for the following purposes:
> (a) to enable the public to be adequately informed about devices placed on the market, the corresponding certificates issued by notified bodies and about the relevant economic operators;
> (b) to enable unique identification of devices within the internal market and to facilitate their traceability;
> (c) to enable the public to be adequately informed about clinical investigations and to enable sponsors of clinical investigations to comply with obligations under Articles 62 to 80, Article 82, and any acts adopted pursuant to Article 81;
> (d) to enable manufacturers to comply with the information obligations laid down in Articles 87 to 90 or in any acts adopted pursuant to Article 91;
> (e) to enable the competent authorities of the Member States and the Commission to carry out their tasks relating to this Regulation on a well-informed basis and to enhance the cooperation between them.

P5 `MDR:rct:44`

> MDR Recital 44: One key aspect in fulfilling the objectives of this Regulation is the creation of a European database on medical devices (Eudamed) that should integrate different electronic systems to collate and process information regarding devices on the market and the relevant economic operators, certain aspects of conformity assessment, notified bodies, certificates, clinical investigations, vigilance and market surveillance. The objectives of the database are to enhance overall transparency, including through better access to information for the public and healthcare professionals, to avoid multiple reporting requirements, to enhance coordination between Member States and to streamline and facilitate the flow of information between economic operators, notified bodies or sponsors and Member States as well as between Member States among themselves and with the Commission. Within the internal market, this can be ensured effectively only at Union level and the Commission should therefore further develop and manage the European databank on medical devices set up by Commission Decision 2010/227/EU .

P9 `AIA:art:71:1`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 1: The Commission shall, in collaboration with the Member States, set up and maintain an EU database containing information referred to in paragraphs 2 and 3 of this Article concerning high-risk AI systems referred to in Article 6(2) which are registered in accordance with Articles 49 and 60 and AI systems that are not considered as high-risk pursuant to Article 6(3) and which are registered in accordance with Article 6(4) and Article 49. When setting the functional specifications of such database, the Commission shall consult the relevant experts, and when updating the functional specifications of such database, the Commission shall consult the Board.

P10 `AIA:art:71:6`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 6: The Commission shall be the controller of the EU database. It shall make available to providers, prospective providers and deployers adequate technical and administrative support. The EU database shall comply with the applicable accessibility requirements.

P11 `AIA:art:71:4`

> AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 4: With the exception of the section referred to in Article 49(4) and Article 60(4), point (c), the information contained in the EU database registered in accordance with Article 49 shall be accessible and publicly available in a user-friendly manner. The information should be easily navigable and machine-readable. The information registered in accordance with Article 60 shall be accessible only to market surveillance authorities and the Commission, unless the prospective provider or provider has given consent for also making the information accessible the public.

P12 `AIA:rct:131:p1`

> AIA Recital 131: In order to facilitate the work of the Commission and the Member States in the AI field as well as to increase the transparency towards the public, providers of high-risk AI systems other than those related to products falling within the scope of relevant existing Union harmonisation legislation, as well as providers who consider that an AI system listed in the high-risk use cases in an annex to this Regulation is not high-risk on the basis of a derogation, should be required to register themselves and information about their AI system in an EU database, to be established and managed by the Commission. Before using an AI system listed in the high-risk use cases in an annex to this Regulation, deployers of high-risk AI systems that are public authorities, agencies or bodies, should register themselves in such database and select the system that they envisage to use. Other deployers should be entitled to do so voluntarily. This section of the EU database should be publicly accessible, free of charge, the information should be easily navigable, understandable and machine-readable. The EU database should also be user-friendly, for example by providing search functionalities, including through keywords, allowing the general public to find relevant information to be submitted upon the registration of high-risk AI systems and on the use case of high-risk AI systems, set out in an annex to this Regulation, to which the high-risk AI systems correspond. Any substantial modification of high-risk AI systems should also be registered in the EU database. For high-risk AI systems in the area of law enforcement, migration, asylum and border control management, the registration obligations should be fulfilled in a secure non-public section of the EU database. Access to the secure non-public section should be strictly limited to the Commission as well as to market surveillance authorities with regard to their national section of that database. High-risk AI systems in the area of critical infrastructure should only be registered at national level. The Commission should be the controller of the EU database, in accordance with Regulation (EU) 2018/1725. In order to ensure the full functionality of the EU database, when deployed, the procedure for setting the database should include the development of functional specifications by the Commission and an independent audit report. The Commission should take into account cybersecurity risks when carrying out its tasks as data controller on the EU database.

## q81: units

**Question:** Is a wellness or lifestyle app a medical device?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Software intended for life-style and well-being purposes is not a medical device. (`MDR:rct:19`)
  - Software qualifies as a medical device only when specifically intended by the manufacturer for one or more of the medical purposes in the definition of a medical device. (`MDR:rct:19`)
- reference answer: No. Software intended for lifestyle and well-being purposes is not a medical device; software qualifies as one only when the manufacturer specifically intends it for one of the medical purposes in the definition of a medical device.
- second annotator's reason: P8 states that software intended for lifestyle and well-being purposes is not a medical device. P7 defines a medical device as any instrument, apparatus, appliance, software, implant, reagent, material or other article intended by the manufacturer to be used for human beings for specific medical purposes. P3 and P9 mention devices with both medical and non-medical purposes, but do not apply to wellness or lifestyle apps, which have only non-medical purposes.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:VIII:s3` | none | no |
| P2 | `MDR:anx:VIII:s25` | none | no |
| P3 | `MDR:rct:12` | none | no |
| P4 | `MDR:rct:30` | none | no |
| P5 | `MDR:art:6:2` | none | no |
| P6 | `MDR:anx:I:s22:p2` | none | no |
| P7 | `MDR:art:2:p1` | none | yes |
| P8 | `MDR:rct:19` | gold | yes |
| P9 | `MDR:art:1:3` | none | no |
| P10 | `MDR:art:1:7` | none | no |
| P11 | `GDPR:rct:35` | none | no |
| P12 | `MDR:art:2:p2` | none | no |
| P13 | `MDR:rct:6` | none | no |
| P14 | `MDR:rct:10` | none | no |

P7 `MDR:art:2:p1`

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

P8 `MDR:rct:19`

> MDR Recital 19: It is necessary to clarify that software in its own right, when specifically intended by the manufacturer to be used for one or more of the medical purposes set out in the definition of a medical device, qualifies as a medical device, while software for general purposes, even when used in a healthcare setting, or software intended for life-style and well-being purposes is not a medical device. The qualification of software, either as a device or an accessory, is independent of the software's location or the type of interconnection between the software and a device.

## q83: units

**Question:** Is a program that just follows if-then rules written by people an AI system under the AI Act?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - The AI system definition does not cover systems based on rules defined solely by natural persons to automatically execute operations. (`AIA:rct:12`)
  - An AI system is a machine-based system that, for explicit or implicit objectives, infers from the input it receives how to generate outputs such as predictions, content, recommendations or decisions. (`AIA:art:3:p1`)
- reference answer: No. An AI system must infer from its input how to generate outputs such as predictions, content, recommendations or decisions, and the definition does not cover systems based on rules defined solely by natural persons to execute operations automatically.
- second annotator's reason: P12 states that the definition of an AI system does not cover systems based solely on rules defined by people, which directly answers the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:3:p1` | gold | no |
| P2 | `AIA:art:50:1` | none | no |
| P3 | `AIA:rct:138` | none | no |
| P4 | `AIA:art:6:3` | none | no |
| P5 | `AIA:rct:59:p1` | none | no |
| P6 | `AIA:art:50:7` | none | no |
| P7 | `AIA:rct:53:p1` | none | no |
| P8 | `AIA:art:75:1` | none | no |
| P9 | `AIA:art:50:2` | none | no |
| P10 | `AIA:rct:128` | none | no |
| P11 | `AIA:art:2:12` | none | no |
| P12 | `AIA:rct:12` | gold | yes |
| P13 | `AIA:art:57:7` | none | no |
| P14 | `AIA:art:74:4` | none | no |

P1 `AIA:art:3:p1`

> AIA Article 3 Definitions: For the purposes of this Regulation, the following definitions apply:
> (1) ‘AI system’ means a machine-based system that is designed to operate with varying levels of autonomy and that may exhibit adaptiveness after deployment, and that, for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments;
> (2) ‘risk’ means the combination of the probability of an occurrence of harm and the severity of that harm;
> (3) ‘provider’ means a natural or legal person, public authority, agency or other body that develops an AI system or a general-purpose AI model or that has an AI system or a general-purpose AI model developed and places it on the market or puts the AI system into service under its own name or trademark, whether for payment or free of charge;
> (4) ‘deployer’ means a natural or legal person, public authority, agency or other body using an AI system under its authority except where the AI system is used in the course of a personal non-professional activity;
> (5) ‘authorised representative’ means a natural or legal person located or established in the Union who has received and accepted a written mandate from a provider of an AI system or a general-purpose AI model to, respectively, perform and carry out on its behalf the obligations and procedures established by this Regulation;
> (6) ‘importer’ means a natural or legal person located or established in the Union that places on the market an AI system that bears the name or trademark of a natural or legal person established in a third country;
> (7) ‘distributor’ means a natural or legal person in the supply chain, other than the provider or the importer, that makes an AI system available on the Union market;
> (8) ‘operator’ means a provider, product manufacturer, deployer, authorised representative, importer or distributor;
> (9) ‘placing on the market’ means the first making available of an AI system or a general-purpose AI model on the Union market;
> (10) ‘making available on the market’ means the supply of an AI system or a general-purpose AI model for distribution or use on the Union market in the course of a commercial activity, whether in return for payment or free of charge;

P12 `AIA:rct:12`

> AIA Recital 12: The notion of ‘AI system’ in this Regulation should be clearly defined and should be closely aligned with the work of international organisations working on AI to ensure legal certainty, facilitate international convergence and wide acceptance, while providing the flexibility to accommodate the rapid technological developments in this field. Moreover, the definition should be based on key characteristics of AI systems that distinguish it from simpler traditional software systems or programming approaches and should not cover systems that are based on the rules defined solely by natural persons to automatically execute operations. A key characteristic of AI systems is their capability to infer. This capability to infer refers to the process of obtaining the outputs, such as predictions, content, recommendations, or decisions, which can influence physical and virtual environments, and to a capability of AI systems to derive models or algorithms, or both, from inputs or data. The techniques that enable inference while building an AI system include machine learning approaches that learn from data how to achieve certain objectives, and logic- and knowledge-based approaches that infer from encoded knowledge or symbolic representation of the task to be solved. The capacity of an AI system to infer transcends basic data processing by enabling learning, reasoning or modelling. The term ‘machine-based’ refers to the fact that AI systems run on machines. The reference to explicit or implicit objectives underscores that AI systems can operate according to explicit defined objectives or to implicit objectives. The objectives of the AI system may be different from the intended purpose of the AI system in a specific context. For the purposes of this Regulation, environments should be understood to be the contexts in which the AI systems operate, whereas outputs generated by the AI system reflect different functions performed by AI systems and include predictions, content, recommendations or decisions. AI systems are designed to operate with varying levels of autonomy, meaning that they have some degree of independence of actions from human involvement and of capabilities to operate without human intervention. The adaptiveness that an AI system could exhibit after deployment, refers to self-learning capabilities, allowing the system to change while in use. AI systems can be used on a stand-alone basis or as a component of a product, irrespective of whether the system is physically integrated into the product (embedded) or serves the functionality of the product without being integrated therein (non-embedded).

## q97: answerability

**Question:** How much electricity may be used to train a large AI model?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no limit on the energy used to train a model; providers of general-purpose AI models must include the known or estimated energy consumption of the model in their technical documentation, which may be estimated from the computational resources used. (`AIA:anx:XI:s1`)
- reference answer: The AI Act sets no limit. Providers of general-purpose AI models must only document the known or estimated energy consumption of the model in their technical documentation, estimated from the computational resources used where it is unknown.
- second annotator's reason: The AI Act does not set a specific limit on the electricity that may be used to train a large AI model. Instead, it focuses on the cumulative amount of computation used for training, measured in floating point operations (P1, P2, P4, P7). While energy consumption is mentioned as a factor to consider (P1, P2), it is not quantified in terms of electricity usage.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:anx:XIII` | none | no |
| P2 | `AIA:anx:XI:s1` | gold | no |
| P3 | `AIA:rct:112` | none | no |
| P4 | `AIA:art:51:2` | none | no |
| P5 | `AIA:rct:99` | none | no |
| P6 | `AIA:rct:98` | none | no |
| P7 | `AIA:rct:111:p1` | none | no |
| P8 | `AIA:rct:107` | none | no |
| P9 | `AIA:art:75:1` | none | no |
| P10 | `AIA:art:53:2` | none | no |
| P11 | `AIA:rct:97` | none | no |
| P12 | `AIA:art:53:1` | none | no |
| P13 | `AIA:rct:105` | none | no |
| P14 | `AIA:rct:118` | none | no |

P2 `AIA:anx:XI:s1`

> AIA Annex XI Technical documentation referred to in Article 53(1), point (a) — technical documentation for providers of general-purpose AI models, Section 1 Information to be provided by all providers of general-purpose AI models: The technical documentation referred to in Article 53(1), point (a) shall contain at least the following information as appropriate to the size and risk profile of the model:
> 1. A general description of the general-purpose AI model including:
> (a) the tasks that the model is intended to perform and the type and nature of AI systems in which it can be integrated;
> (b) the acceptable use policies applicable;
> (c) the date of release and methods of distribution;
> (d) the architecture and number of parameters;
> (e) the modality (e.g. text, image) and format of inputs and outputs;
> (f) the licence.
> 2. A detailed description of the elements of the model referred to in point 1, and relevant information of the process for the development, including the following elements:
> (a) the technical means (e.g. instructions of use, infrastructure, tools) required for the general-purpose AI model to be integrated in AI systems;
> (b) the design specifications of the model and training process, including training methodologies and techniques, the key design choices including the rationale and assumptions made; what the model is designed to optimise for and the relevance of the different parameters, as applicable;
> (c) information on the data used for training, testing and validation, where applicable, including the type and provenance of data and curation methodologies (e.g. cleaning, filtering, etc.), the number of data points, their scope and main characteristics; how the data was obtained and selected as well as all other measures to detect the unsuitability of data sources and methods to detect identifiable biases, where applicable;
> (d) the computational resources used to train the model (e.g. number of floating point operations), training time, and other relevant details related to the training;
> (e) known or estimated energy consumption of the model.
> With regard to point (e), where the energy consumption of the model is unknown, the energy consumption may be based on information about computational resources used.

## d02: units

**Question:** Who must re-assess the notified bodies that certify medical devices, how often, and what must that review include?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - At least once a year, the authorities responsible for notified bodies must re-assess whether the notified bodies on their territory, and where appropriate their subsidiaries and subcontractors, still satisfy the requirements and fulfil the obligations of Annex VII. (`MDR:art:44:4`)
  - The review must include an on-site audit of each notified body and, where necessary, of its subsidiaries and subcontractors. (`MDR:art:44:4`)
- reference answer: The authority responsible for notified bodies in each Member State must re-assess at least once a year whether the notified bodies on its territory, and where appropriate their subsidiaries and subcontractors, still meet the requirements and obligations of Annex VII. The review must include an on-site audit of each notified body and, where necessary, of its subsidiaries and subcontractors.
- second annotator's reason: P4 and P6 state who must re-assess notified bodies, how often, and what the review must include. P4 states that every four years, the authority responsible for notified bodies and a joint assessment team must re-assess whether the notified body still satisfies the requirements set out in Annex VII. P6 states that at least once a year, the authority responsible for notified bodies must re-assess whether the notified body still satisfies the requirements and fulfils its obligations set out in Annex VII, including an on-site audit.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:44:5` | none | no |
| P2 | `MDR:anx:VII:s8:p1` | none | no |
| P3 | `MDR:art:45:5` | none | no |
| P4 | `MDR:art:44:10` | none | yes |
| P5 | `MDR:art:45:1` | none | no |
| P6 | `MDR:art:44:4` | gold | yes |
| P7 | `MDR:anx:VII:s30` | none | no |
| P8 | `MDR:art:44:8` | none | no |
| P9 | `MDR:art:44:1` | none | no |
| P10 | `MDR:art:45:4` | none | no |
| P11 | `MDR:art:45:3` | none | no |
| P12 | `MDR:art:44:9` | none | no |
| P13 | `MDR:art:35:6` | none | no |
| P14 | `MDR:rct:56` | none | no |

P4 `MDR:art:44:10`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 10: Three years after notification of a notified body, and again every fourth year thereafter, a complete re-assessment to determine whether the notified body still satisfies the requirements set out in Annex VII shall be conducted by the authority responsible for notified bodies of the Member State in which the body is established and by a joint assessment team appointed for the purpose of the procedure described in Articles 38 and 39.

P6 `MDR:art:44:4`

> MDR Article 44 Monitoring and re-assessment of notified bodies, paragraph 4: At least once a year, the authorities responsible for notified bodies shall re-assess whether the notified bodies established on their respective territory and, where appropriate, the subsidiaries and subcontractors under the responsibility of those notified bodies still satisfy the requirements and fulfil their obligations set out in Annex VII. That review shall include an on-site audit of each notified body and, where necessary, of its subsidiaries and subcontractors.
> The authority responsible for notified bodies shall conduct its monitoring and assessment activities according to an annual assessment plan to ensure that it can effectively monitor the continued compliance of the notified body with the requirements of this Regulation. That plan shall provide a reasoned schedule for the frequency of assessment of the notified body and, in particular, associated subsidiaries and subcontractors. The authority shall submit its annual plan for monitoring or assessment for each notified body for which it is responsible to the MDCG and to the Commission.

## d03: units

**Question:** Who is responsible for making sure medical device trial monitoring protects patient safety and guarantees trustworthy data?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - The sponsor must ensure adequate monitoring of the conduct of a clinical investigation, to verify that the subjects' rights, safety and well-being are protected, that the reported data are reliable and robust, and that the investigation complies with the MDR. (`MDR:art:72:2`)
- reference answer: The sponsor. It must ensure adequate monitoring of the clinical investigation to verify that the subjects' rights, safety and well-being are protected, that the reported data are reliable and robust, and that the investigation complies with the MDR.
- second annotator's reason: P2 states that the sponsor must ensure adequate monitoring of the clinical investigation to verify that the rights, safety, and well-being of subjects are protected and that the reported data are reliable and robust. P8 adds that the sponsor and investigator must ensure the clinical investigation is conducted according to the approved plan. P9 defines the sponsor as the entity responsible for initiating, managing, and financing the clinical investigation, and the investigator as the individual responsible for conducting it at the site. Together, these passages identify the sponsor and investigator as responsible for ensuring patient safety and data trustworthiness during trial monitoring.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:XV:s8` | none | no |
| P2 | `MDR:art:72:2` | gold | yes |
| P3 | `MDR:art:15:3` | none | no |
| P4 | `MDR:anx:VII:s29:p2` | none | no |
| P5 | `MDR:art:72:3` | none | no |
| P6 | `MDR:art:72:4` | none | no |
| P7 | `MDR:rct:63` | none | no |
| P8 | `MDR:art:72:1` | none | yes |
| P9 | `MDR:art:2:p6` | none | yes |
| P10 | `MDR:art:105` | none | no |
| P11 | `MDR:anx:XV:s9:p2` | none | no |
| P12 | `MDR:rct:2` | none | no |
| P13 | `MDR:art:62:3` | none | no |
| P14 | `MDR:rct:34` | none | no |

P2 `MDR:art:72:2`

> MDR Article 72 Conduct of a clinical investigation, paragraph 2: In order to verify that the rights, safety and well-being of subjects are protected, that the reported data are reliable and robust, and that the conduct of the clinical investigation is in compliance with the requirements of this Regulation, the sponsor shall ensure adequate monitoring of the conduct of a clinical investigation. The extent and nature of the monitoring shall be determined by the sponsor on the basis of an assessment that takes into consideration all characteristics of the clinical investigation including the following:
> (a) the objective and methodology of the clinical investigation; and
> (b) the degree of deviation of the intervention from normal clinical practice.

P8 `MDR:art:72:1`

> MDR Article 72 Conduct of a clinical investigation, paragraph 1: The sponsor and the investigator shall ensure that the clinical investigation is conducted in accordance with the approved clinical investigation plan.

P9 `MDR:art:2:p6`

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

## d04: units

**Question:** As a data processor, if I hire a sub-processor, what obligations must I pass on to them, and who is liable to the controller if they fail?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - A processor that engages another processor must impose on it, by contract or other legal act, the same data protection obligations as in the contract or legal act between the controller and the processor, in particular sufficient guarantees of appropriate technical and organisational measures. (`GDPR:art:28:4`)
  - If the other processor fails to fulfil its data protection obligations, the initial processor remains fully liable to the controller for the performance of that processor's obligations. (`GDPR:art:28:4`)
- reference answer: You must impose on the sub-processor, by contract or other legal act, the same data protection obligations as in your own contract with the controller, in particular sufficient guarantees of appropriate technical and organisational measures. If the sub-processor fails to meet its obligations, you remain fully liable to the controller for its performance.
- second annotator's reason: P5 states that when a processor hires a sub-processor, the same data protection obligations as set out in the contract between the controller and the processor must be imposed on the sub-processor. P6 and P9 clarify liability, stating that the initial processor remains fully liable to the controller for the sub-processor's obligations, and each processor is liable for the entire damage caused by processing that infringes the GDPR.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:rct:80` | none | no |
| P2 | `GDPR:art:28:3` | none | no |
| P3 | `GDPR:rct:81` | none | no |
| P4 | `GDPR:art:32:4` | none | no |
| P5 | `GDPR:art:28:4` | gold | yes |
| P6 | `GDPR:art:82:2` | none | yes |
| P7 | `GDPR:rct:146` | none | no |
| P8 | `GDPR:art:28:1` | none | no |
| P9 | `GDPR:art:82:4` | none | yes |
| P10 | `GDPR:art:29` | none | no |
| P11 | `GDPR:rct:95` | none | no |
| P12 | `GDPR:rct:82` | none | no |
| P13 | `GDPR:art:28:2` | none | no |
| P14 | `GDPR:art:27:4` | none | no |

P5 `GDPR:art:28:4`

> GDPR Article 28 Processor, paragraph 4: Where a processor engages another processor for carrying out specific processing activities on behalf of the controller, the same data protection obligations as set out in the contract or other legal act between the controller and the processor as referred to in paragraph 3 shall be imposed on that other processor by way of a contract or other legal act under Union or Member State law, in particular providing sufficient guarantees to implement appropriate technical and organisational measures in such a manner that the processing will meet the requirements of this Regulation. Where that other processor fails to fulfil its data protection obligations, the initial processor shall remain fully liable to the controller for the performance of that other processor's obligations.

P6 `GDPR:art:82:2`

> GDPR Article 82 Right to compensation and liability, paragraph 2: Any controller involved in processing shall be liable for the damage caused by processing which infringes this Regulation. A processor shall be liable for the damage caused by processing only where it has not complied with obligations of this Regulation specifically directed to processors or where it has acted outside or contrary to lawful instructions of the controller.

P9 `GDPR:art:82:4`

> GDPR Article 82 Right to compensation and liability, paragraph 4: Where more than one controller or processor, or both a controller and a processor, are involved in the same processing and where they are, under paragraphs 2 and 3, responsible for any damage caused by processing, each controller or processor shall be held liable for the entire damage in order to ensure effective compensation of the data subject.

## d07: units

**Question:** What three qualities must national penalties have when applying to GDPR breaches that are not fined administratively?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - The penalties that Member States lay down for GDPR infringements, in particular those not subject to administrative fines, must be effective. (`GDPR:art:84:1`)
  - Those penalties must be proportionate. (`GDPR:art:84:1`)
  - Those penalties must be dissuasive. (`GDPR:art:84:1`)
- reference answer: They must be effective, proportionate and dissuasive. Member States lay down these other penalties in particular for infringements that are not subject to administrative fines.
- second annotator's reason: P1 states that penalties for GDPR breaches not subject to administrative fines must be effective, proportionate, and dissuasive. No other passage provides additional qualities or contradicts this.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:84:1` | gold | yes |
| P2 | `GDPR:art:83:6` | none | no |
| P3 | `AIA:rct:168` | none | no |
| P4 | `GDPR:rct:152` | acceptable instead of GDPR:art:84:1 | no |
| P5 | `GDPR:art:83:2` | none | no |
| P6 | `GDPR:rct:148` | none | no |
| P7 | `GDPR:art:83:9` | none | no |
| P8 | `GDPR:art:83:3` | none | no |
| P9 | `GDPR:rct:149` | none | no |
| P10 | `GDPR:rct:169` | none | no |
| P11 | `GDPR:art:83:4` | none | no |
| P12 | `GDPR:art:83:5` | none | no |
| P13 | `AIA:art:99:3` | none | no |
| P14 | `AIA:art:99:5` | none | no |

P1 `GDPR:art:84:1`

> GDPR Article 84 Penalties, paragraph 1: Member States shall lay down the rules on other penalties applicable to infringements of this Regulation in particular for infringements which are not subject to administrative fines pursuant to Article 83, and shall take all measures necessary to ensure that they are implemented. Such penalties shall be effective, proportionate and dissuasive.

P4 `GDPR:rct:152`

> GDPR Recital 152: Where this Regulation does not harmonise administrative penalties or where necessary in other cases, for example in cases of serious infringements of this Regulation, Member States should implement a system which provides for effective, proportionate and dissuasive penalties. The nature of such penalties, criminal or administrative, should be determined by Member State law.

## d08: units

**Question:** If national actions fail to control a device's health risk, what can the EU Commission do about selling that equipment?

- type: `who_must_do_what`
- answerable: primary True, second True (valid)
- key facts:
  - Where a Member State or the Commission considers that the risk to health and safety from a device cannot be mitigated satisfactorily by measures of the Member States concerned, the Commission, at the request of a Member State or on its own initiative, may take by implementing acts the necessary and duly justified measures, including restricting or prohibiting the placing on the market and putting into service of the device. (`MDR:art:96:3`)
- reference answer: If national measures cannot satisfactorily mitigate the device's risk to health and safety, the Commission may, at a Member State's request or on its own initiative, adopt implementing acts with the necessary and duly justified measures. These can include restricting or prohibiting the placing on the market and putting into service of the device.
- second annotator's reason: P4 and P7 state the answer. P4 explains that if an assessment shows a device should be prohibited, restricted, or subject to particular requirements, or should be withdrawn or recalled in all Member States to protect health and safety, the Commission can adopt implementing acts to take necessary and justified measures. P7 adds that if a Member State or the Commission believes the risk cannot be mitigated by national measures, the Commission can take implementing acts to restrict or prohibit the device's placing on the market and putting into service.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:art:98:1` | none | no |
| P2 | `MDR:art:5:5` | none | no |
| P3 | `MDR:rct:31` | none | no |
| P4 | `MDR:art:98:4` | none | yes |
| P5 | `MDR:art:94` | none | no |
| P6 | `MDR:art:95:4` | none | no |
| P7 | `MDR:art:96:3` | gold | yes |
| P8 | `MDR:art:95:7` | none | no |
| P9 | `AIA:art:79:3` | none | no |
| P10 | `MDR:art:95:1` | none | no |
| P11 | `MDR:art:93:5` | none | no |
| P12 | `MDR:art:95:5` | none | no |
| P13 | `MDR:art:95:6` | none | no |
| P14 | `MDR:art:95:2` | none | no |

P4 `MDR:art:98:4`

> MDR Article 98 Preventive health protection measures, paragraph 4: Where the assessment referred to in paragraph 3 of this Article demonstrates that the making available on the market or putting into service of a device, specific category or group of devices should be prohibited, restricted or made subject to particular requirements or that such device or category or group of devices should be withdrawn from the market or recalled in all Member States in order to protect the health and safety of patients, users or other persons or other aspects of public health, the Commission may adopt implementing acts to take the necessary and duly justified measures. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

P7 `MDR:art:96:3`

> MDR Article 96 Procedure for evaluating national measures at Union level, paragraph 3: Where a Member State or the Commission considers that the risk to health and safety emanating from a device cannot be mitigated satisfactorily by means of measures taken by the Member State or Member States concerned, the Commission, at the request of a Member State or on its own initiative, may take, by means of implementing acts, the necessary and duly justified measures to ensure the protection of health and safety, including measures restricting or prohibiting the placing on the market and putting into service of the device concerned. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 114(3).

## d10: units

**Question:** If multiple parties are involved in data processing that causes harm, must each responsible party pay the full compensation?

- type: `condition_or_exception`
- answerable: primary True, second True (valid)
- key facts:
  - Where more than one controller or processor, or both a controller and a processor, are involved in the same processing and are responsible for damage caused by it, each is held liable for the entire damage, to ensure effective compensation of the data subject. (`GDPR:art:82:4`)
- reference answer: Yes. Where several controllers or processors are involved in the same processing and are responsible for the damage, each can be held liable for the entire damage so that the data subject is effectively compensated.
- second annotator's reason: P8 and P10 state that each controller or processor is liable for the entire damage, ensuring effective compensation. P3 allows a party that paid full compensation to claim back parts corresponding to others' responsibility, but does not negate the initial full liability.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:83:3` | none | no |
| P2 | `GDPR:art:28:4` | none | no |
| P3 | `GDPR:art:82:5` | none | yes |
| P4 | `MDR:art:69:1` | none | no |
| P5 | `GDPR:rct:69` | none | no |
| P6 | `GDPR:art:82:3` | none | no |
| P7 | `GDPR:art:6:1` | none | no |
| P8 | `GDPR:art:82:4` | gold | yes |
| P9 | `GDPR:art:82:2` | none | no |
| P10 | `GDPR:rct:146` | acceptable instead of GDPR:art:82:4 | yes |
| P11 | `AIA:art:10:5` | none | no |
| P12 | `GDPR:rct:84` | none | no |
| P13 | `GDPR:rct:124` | none | no |
| P14 | `GDPR:art:82:1` | none | no |

P3 `GDPR:art:82:5`

> GDPR Article 82 Right to compensation and liability, paragraph 5: Where a controller or processor has, in accordance with paragraph 4, paid full compensation for the damage suffered, that controller or processor shall be entitled to claim back from the other controllers or processors involved in the same processing that part of the compensation corresponding to their part of responsibility for the damage, in accordance with the conditions set out in paragraph 2.

P8 `GDPR:art:82:4`

> GDPR Article 82 Right to compensation and liability, paragraph 4: Where more than one controller or processor, or both a controller and a processor, are involved in the same processing and where they are, under paragraphs 2 and 3, responsible for any damage caused by processing, each controller or processor shall be held liable for the entire damage in order to ensure effective compensation of the data subject.

P10 `GDPR:rct:146`

> GDPR Recital 146: The controller or processor should compensate any damage which a person may suffer as a result of processing that infringes this Regulation. The controller or processor should be exempt from liability if it proves that it is not in any way responsible for the damage. The concept of damage should be broadly interpreted in the light of the case-law of the Court of Justice in a manner which fully reflects the objectives of this Regulation. This is without prejudice to any claims for damage deriving from the violation of other rules in Union or Member State law. Processing that infringes this Regulation also includes processing that infringes delegated and implementing acts adopted in accordance with this Regulation and Member State law specifying rules of this Regulation. Data subjects should receive full and effective compensation for the damage they have suffered. Where controllers or processors are involved in the same processing, each controller or processor should be held liable for the entire damage. However, where they are joined to the same judicial proceedings, in accordance with Member State law, compensation may be apportioned according to the responsibility of each controller or processor for the damage caused by the processing, provided that full and effective compensation of the data subject who suffered the damage is ensured. Any controller or processor which has paid full compensation may subsequently institute recourse proceedings against other controllers or processors involved in the same processing.

## d21: units

**Question:** How can following an approved code or certification help show you follow GDPR security rules?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - Adherence to an approved code of conduct or an approved certification mechanism may be used as an element to demonstrate compliance with the security requirements of Article 32(1). (`GDPR:art:32:3`)
- reference answer: Adherence to an approved code of conduct or an approved certification mechanism can be used as one element to demonstrate that you meet the GDPR's requirements on security of processing; it is not proof on its own.
- second annotator's reason: Passages P6, P7, and P9 explicitly state that adherence to an approved code of conduct or certification mechanism can be used as an element to demonstrate compliance with GDPR requirements, including those related to security of processing. These passages directly answer the question by linking approved codes or certifications to demonstrating compliance with GDPR security rules.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:42:3` | none | no |
| P2 | `GDPR:art:42:5` | none | no |
| P3 | `GDPR:art:41:4` | none | no |
| P4 | `GDPR:art:42:2` | none | no |
| P5 | `GDPR:art:25:3` | none | no |
| P6 | `GDPR:art:28:5` | none | yes |
| P7 | `GDPR:art:24:3` | none | yes |
| P8 | `GDPR:art:43:3` | none | no |
| P9 | `GDPR:art:32:3` | gold | yes |
| P10 | `GDPR:art:41:1` | none | no |
| P11 | `GDPR:art:43:2` | none | no |
| P12 | `GDPR:art:43:9` | none | no |
| P13 | `GDPR:rct:81` | none | no |
| P14 | `GDPR:art:41:2` | none | no |

P6 `GDPR:art:28:5`

> GDPR Article 28 Processor, paragraph 5: Adherence of a processor to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate sufficient guarantees as referred to in paragraphs 1 and 4 of this Article.

P7 `GDPR:art:24:3`

> GDPR Article 24 Responsibility of the controller, paragraph 3: Adherence to approved codes of conduct as referred to in Article 40 or approved certification mechanisms as referred to in Article 42 may be used as an element by which to demonstrate compliance with the obligations of the controller.

P9 `GDPR:art:32:3`

> GDPR Article 32 Security of processing, paragraph 3: Adherence to an approved code of conduct as referred to in Article 40 or an approved certification mechanism as referred to in Article 42 may be used as an element by which to demonstrate compliance with the requirements set out in paragraph 1 of this Article.

## d22: units

**Question:** How often must the EU Commission re-check if a third country still meets the needed data protection standards?

- type: `number_deadline_amount`
- answerable: primary True, second True (valid)
- key facts:
  - An adequacy decision must provide for a mechanism for a periodic review, at least every four years, which takes into account all relevant developments in the third country or international organisation. (`GDPR:art:45:3`)
  - The Commission must also monitor, on an ongoing basis, developments in third countries and international organisations that could affect the functioning of adequacy decisions. (`GDPR:art:45:4`)
- reference answer: At least every four years: each adequacy decision must provide for a periodic review that takes into account all relevant developments in the third country. In addition, the Commission must monitor developments that could affect adequacy decisions on an ongoing basis.
- second annotator's reason: P9 states that the Commission must re-check if a third country still meets the needed data protection standards at least every four years. This is the only passage that provides a specific time frame for the re-check, and it directly answers the question.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `GDPR:art:45:8` | none | no |
| P2 | `GDPR:rct:107` | none | no |
| P3 | `GDPR:rct:106` | acceptable instead of GDPR:art:45:4 | no |
| P4 | `GDPR:art:45:4` | gold | no |
| P5 | `GDPR:rct:169` | none | no |
| P6 | `GDPR:rct:108` | none | no |
| P7 | `GDPR:rct:105` | none | no |
| P8 | `GDPR:art:70:1:p2` | none | no |
| P9 | `GDPR:art:45:3` | gold | yes |
| P10 | `GDPR:art:45:2` | none | no |
| P11 | `GDPR:rct:104` | none | no |
| P12 | `GDPR:art:45:1` | none | no |
| P13 | `GDPR:rct:114` | none | no |
| P14 | `GDPR:rct:103` | none | no |

P3 `GDPR:rct:106`

> GDPR Recital 106: The Commission should monitor the functioning of decisions on the level of protection in a third country, a territory or specified sector within a third country, or an international organisation, and monitor the functioning of decisions adopted on the basis of Article 25(6) or Article 26(4) of Directive 95/46/EC. In its adequacy decisions, the Commission should provide for a periodic review mechanism of their functioning. That periodic review should be conducted in consultation with the third country or international organisation in question and take into account all relevant developments in the third country or international organisation. For the purposes of monitoring and of carrying out the periodic reviews, the Commission should take into consideration the views and findings of the European Parliament and of the Council as well as of other relevant bodies and sources. The Commission should evaluate, within a reasonable time, the functioning of the latter decisions and report any relevant findings to the Committee within the meaning of Regulation (EU) No 182/2011 of the European Parliament and of the Council as established under this Regulation, to the European Parliament and to the Council.

P4 `GDPR:art:45:4`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 4: The Commission shall, on an ongoing basis, monitor developments in third countries and international organisations that could affect the functioning of decisions adopted pursuant to paragraph 3 of this Article and decisions adopted on the basis of Article 25(6) of Directive 95/46/EC.

P9 `GDPR:art:45:3`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 3: The Commission, after assessing the adequacy of the level of protection, may decide, by means of implementing act, that a third country, a territory or one or more specified sectors within a third country, or an international organisation ensures an adequate level of protection within the meaning of paragraph 2 of this Article. The implementing act shall provide for a mechanism for a periodic review, at least every four years, which shall take into account all relevant developments in the third country or international organisation. The implementing act shall specify its territorial and sectoral application and, where applicable, identify the supervisory authority or authorities referred to in point (b) of paragraph 2 of this Article. The implementing act shall be adopted in accordance with the examination procedure referred to in Article 93(2).

## d23: invalid

**Question:** Under the MDR procedure based on a quality management system and assessment of technical documentation, what certificate does the notified body issue when the manufacturer's quality system meets the requirements?

- type: `direct_fact`
- answerable: primary True, second None (invalid)
- key facts:
  - If the quality management system conforms to the relevant provisions of the MDR, the notified body issues an EU quality management system certificate. (`MDR:anx:IX:s3:p1`)
- reference answer: An EU quality management system certificate, which the notified body issues when the audit shows that the quality management system conforms to the relevant provisions of the MDR.
- second annotator's reason: (invalid reply)

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:VII:s18:p1` | none | - |
| P2 | `MDR:anx:IX:s2:p2` | none | - |
| P3 | `MDR:anx:IX:s2:p1` | none | - |
| P4 | `MDR:anx:VII:s25` | none | - |
| P5 | `MDR:anx:XI:s3` | none | - |
| P6 | `MDR:anx:VII:s18:p2` | none | - |
| P7 | `MDR:anx:VII:s7` | none | - |
| P8 | `MDR:anx:IX:s2:p3` | none | - |
| P9 | `MDR:anx:IX:s3:p2` | none | - |
| P10 | `MDR:anx:IX:s5:p1` | none | - |
| P11 | `MDR:anx:VII:s29:p2` | none | - |
| P12 | `MDR:anx:IX:s5:p2` | none | - |
| P13 | `MDR:anx:IX:s3:p1` | gold | - |
| P14 | `MDR:anx:VII:s27` | none | - |

P13 `MDR:anx:IX:s3:p1`

> MDR Annex IX CONFORMITY ASSESSMENT BASED ON A QUALITY MANAGEMENT SYSTEM AND ON ASSESSMENT OF TECHNICAL DOCUMENTATION, 2.3. Audit: The notified body shall audit the quality management system to determine whether it meets the requirements referred to in Section 2.2. Where the manufacturer uses a harmonised standard or CS related to a quality management system, the notified body shall assess conformity with those standards or CS. The notified body shall assume that a quality management system which satisfies the relevant harmonised standards or CS conforms to the requirements covered by those standards or CS, unless it duly substantiates not doing so.
> The audit team of the notified body shall include at least one member with past experience of assessments of the technology concerned in accordance with Sections 4.3. to 4.5. of Annex VII. In circumstances where such experience is not immediately obvious or applicable, the notified body shall provide a documented rationale for the composition of that team. The assessment procedure shall include an audit on the manufacturer's premises and, if appropriate, on the premises of the manufacturer's suppliers and/or subcontractors to verify the manufacturing and other relevant processes.
> Moreover, in the case of class IIa and class IIb devices, the quality management system assessment shall be accompanied by the assessment of technical documentation for devices selected on a representative basis in accordance with Sections 4.4 to 4.8. In choosing representative samples, the notified body shall take into account the published guidance developed by the MDCG pursuant to Article 105 and in particular the novelty of the technology, similarities in design, technology, manufacturing and sterilisation methods, the intended purpose and the results of any previous relevant assessments such as with regard to physical, chemical, biological or clinical properties, that have been carried out in accordance with this Regulation. The notified body in question shall document its rationale for the samples taken.
> If the quality management system conforms to the relevant provisions of this Regulation, the notified body shall issue an EU quality management system certificate. The notified body shall notify the manufacturer of its decision to issue the certificate. The decision shall contain the conclusions of the audit and a reasoned report.

## d27: units

**Question:** What specific AI Act requirements apply when adopting vehicle safety rules for AI systems?

- type: `direct_fact`
- answerable: primary True, second True (valid)
- key facts:
  - When the Commission adopts implementing acts under the vehicle type-approval Regulation (EU) 2019/2144 concerning AI systems that are safety components, the requirements for high-risk AI systems in Chapter III, Section 2 of the AI Act must be taken into account. (`AIA:art:109`)
- reference answer: The requirements for high-risk AI systems in Chapter III, Section 2 of the AI Act. They must be taken into account when the Commission adopts implementing acts under the vehicle type-approval Regulation (EU) 2019/2144 on AI systems that are safety components.
- second annotator's reason: P3, P5, P6, P8, P11, and P13 state that when adopting vehicle safety rules for AI systems, the requirements set out in Chapter III, Section 2 of the AI Act must be taken into account. P12 lists these requirements, which include risk management, data quality, technical documentation, transparency, human oversight, and robustness.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:64` | none | no |
| P2 | `AIA:rct:166` | none | no |
| P3 | `AIA:rct:49` | acceptable instead of AIA:art:109 | yes |
| P4 | `AIA:art:95:2` | none | no |
| P5 | `AIA:art:107` | none | yes |
| P6 | `AIA:art:106` | none | yes |
| P7 | `AIA:art:111:2` | none | no |
| P8 | `AIA:art:105` | none | yes |
| P9 | `AIA:art:8:1` | none | no |
| P10 | `AIA:art:95:1` | none | no |
| P11 | `AIA:art:108` | none | yes |
| P12 | `AIA:rct:66` | none | yes |
| P13 | `AIA:art:109` | gold | yes |
| P14 | `AIA:art:2:2` | none | no |

P3 `AIA:rct:49`

> AIA Recital 49: As regards high-risk AI systems that are safety components of products or systems, or which are themselves products or systems falling within the scope of Regulation (EC) No 300/2008 of the European Parliament and of the Council , Regulation (EU) No 167/2013 of the European Parliament and of the Council , Regulation (EU) No 168/2013 of the European Parliament and of the Council , Directive 2014/90/EU of the European Parliament and of the Council , Directive (EU) 2016/797 of the European Parliament and of the Council , Regulation (EU) 2018/858 of the European Parliament and of the Council , Regulation (EU) 2018/1139 of the European Parliament and of the Council , and Regulation (EU) 2019/2144 of the European Parliament and of the Council , it is appropriate to amend those acts to ensure that the Commission takes into account, on the basis of the technical and regulatory specificities of each sector, and without interfering with existing governance, conformity assessment and enforcement mechanisms and authorities established therein, the mandatory requirements for high-risk AI systems laid down in this Regulation when adopting any relevant delegated or implementing acts on the basis of those acts.

P5 `AIA:art:107`

> AIA Article 107 Amendment to Regulation (EU) 2018/858: In Article 5 of Regulation (EU) 2018/858 the following paragraph is added:
> ‘4. When adopting delegated acts pursuant to paragraph 3 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.

P6 `AIA:art:106`

> AIA Article 106 Amendment to Directive (EU) 2016/797: In Article 5 of Directive (EU) 2016/797, the following paragraph is added:
> ‘12. When adopting delegated acts pursuant to paragraph 1 and implementing acts pursuant to paragraph 11 concerning Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.

P8 `AIA:art:105`

> AIA Article 105 Amendment to Directive 2014/90/EU: In Article 8 of Directive 2014/90/EU, the following paragraph is added:
> ‘5. For Artificial Intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, when carrying out its activities pursuant to paragraph 1 and when adopting technical specifications and testing standards in accordance with paragraphs 2 and 3, the Commission shall take into account the requirements set out in Chapter III, Section 2, of that Regulation.

P11 `AIA:art:108`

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

P12 `AIA:rct:66`

> AIA Recital 66: Requirements should apply to high-risk AI systems as regards risk management, the quality and relevance of data sets used, technical documentation and record-keeping, transparency and the provision of information to deployers, human oversight, and robustness, accuracy and cybersecurity. Those requirements are necessary to effectively mitigate the risks for health, safety and fundamental rights. As no other less trade restrictive measures are reasonably available those requirements are not unjustified restrictions to trade.

P13 `AIA:art:109`

> AIA Article 109 Amendment to Regulation (EU) 2019/2144: In Article 11 of Regulation (EU) 2019/2144, the following paragraph is added:
> ‘3. When adopting the implementing acts pursuant to paragraph 2, concerning artificial intelligence systems which are safety components within the meaning of Regulation (EU) 2024/1689 of the European Parliament and of the Council, the requirements set out in Chapter III, Section 2, of that Regulation shall be taken into account.

## d28: units

**Question:** We deploy a high-risk AI system. How long must we keep its logs under the AI Act, and what does the GDPR say about how long the personal data in those logs may be kept?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Deployers must keep the logs automatically generated by the high-risk AI system, to the extent they are under their control, for a period appropriate to the intended purpose of the system and of at least six months, unless applicable Union or national law, in particular on the protection of personal data, provides otherwise. (`AIA:art:26:6`)
  - Under the GDPR's storage limitation principle, personal data may be kept in a form that permits identification of data subjects for no longer than is necessary for the purposes of the processing; longer storage is allowed only for archiving in the public interest, scientific or historical research or statistical purposes, with appropriate safeguards. (`GDPR:art:5:1`)
- reference answer: Under the AI Act you must keep the logs under your control for a period appropriate to the system's intended purpose and of at least six months, unless Union or national law, in particular data protection law, provides otherwise. Under the GDPR, personal data in the logs may be kept in identifiable form only as long as necessary for the purposes of the processing (storage limitation), with longer storage only for archiving, research or statistical purposes under appropriate safeguards.
- second annotator's reason: P4 and P8 state that logs must be kept for at least six months, unless Union or national law provides otherwise. P10 states that personal data may only be kept as long as necessary for the purpose, unless an exception applies. The AI Act does not set a longer period, so the GDPR rule applies to the personal data in the logs.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:art:12:3` | none | no |
| P2 | `AIA:art:13:3` | none | no |
| P3 | `AIA:art:18:1` | none | no |
| P4 | `AIA:art:19:1` | none | yes |
| P5 | `AIA:art:59:1:p2` | none | no |
| P6 | `AIA:art:26:9` | none | no |
| P7 | `AIA:rct:93` | none | no |
| P8 | `AIA:art:26:6` | gold | yes |
| P9 | `AIA:rct:131:p1` | none | no |
| P10 | `GDPR:art:5:1` | gold | yes |
| P11 | `AIA:rct:72` | none | no |
| P12 | `AIA:rct:71` | none | no |
| P13 | `AIA:anx:VIII:s3` | none | no |
| P14 | `AIA:art:12:1` | none | no |

P4 `AIA:art:19:1`

> AIA Article 19 Automatically generated logs, paragraph 1: Providers of high-risk AI systems shall keep the logs referred to in Article 12(1), automatically generated by their high-risk AI systems, to the extent such logs are under their control. Without prejudice to applicable Union or national law, the logs shall be kept for a period appropriate to the intended purpose of the high-risk AI system, of at least six months, unless provided otherwise in the applicable Union or national law, in particular in Union law on the protection of personal data.

P8 `AIA:art:26:6`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 6: Deployers of high-risk AI systems shall keep the logs automatically generated by that high-risk AI system to the extent such logs are under their control, for a period appropriate to the intended purpose of the high-risk AI system, of at least six months, unless provided otherwise in applicable Union or national law, in particular in Union law on the protection of personal data.
> Deployers that are financial institutions subject to requirements regarding their internal governance, arrangements or processes under Union financial services law shall maintain the logs as part of the documentation kept pursuant to the relevant Union financial service law.

P10 `GDPR:art:5:1`

> GDPR Article 5 Principles relating to processing of personal data, paragraph 1: Personal data shall be:
> (a) processed lawfully, fairly and in a transparent manner in relation to the data subject (‘lawfulness, fairness and transparency’);
> (b) collected for specified, explicit and legitimate purposes and not further processed in a manner that is incompatible with those purposes; further processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes shall, in accordance with Article 89(1), not be considered to be incompatible with the initial purposes (‘purpose limitation’);
> (c) adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed (‘data minimisation’);
> (d) accurate and, where necessary, kept up to date; every reasonable step must be taken to ensure that personal data that are inaccurate, having regard to the purposes for which they are processed, are erased or rectified without delay (‘accuracy’);
> (e) kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which the personal data are processed; personal data may be stored for longer periods insofar as the personal data will be processed solely for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) subject to implementation of the appropriate technical and organisational measures required by this Regulation in order to safeguard the rights and freedoms of the data subject (‘storage limitation’);
> (f) processed in a manner that ensures appropriate security of the personal data, including protection against unauthorised or unlawful processing and against accidental loss, destruction or damage, using appropriate technical or organisational measures (‘integrity and confidentiality’).

## d29: units

**Question:** We want to use a high-risk AI system to monitor our employees' performance. Whom must we inform first under the AI Act, and what can national rules on employee data add under the GDPR?

- type: `cross_regulation`
- answerable: primary True, second True (valid)
- key facts:
  - Before putting into service or using a high-risk AI system at the workplace, deployers who are employers must inform the workers' representatives and the affected workers that they will be subject to the use of the system, in line with Union and national law and practice on informing workers. (`AIA:art:26:7`)
  - Member States may, by law or by collective agreements, provide for more specific rules to protect employees' rights and freedoms when their personal data are processed in the employment context, including for the management, planning and organisation of work. (`GDPR:art:88:1`)
  - Those rules must include suitable and specific measures to safeguard the employees' human dignity, legitimate interests and fundamental rights, with particular regard to the transparency of processing and to monitoring systems at the workplace. (`GDPR:art:88:2`)
- reference answer: Under the AI Act, as an employer you must inform the workers' representatives and the affected workers before you put the system into service or use it, following Union and national rules on informing workers. Under the GDPR, Member States may set more specific rules, by law or collective agreement, for processing employees' personal data, and these must include suitable and specific measures to protect the employees' dignity, legitimate interests and fundamental rights, in particular on transparency and on monitoring systems at the workplace.
- second annotator's reason: P3 states that deployers who are employers must inform workers' representatives and affected workers before using a high-risk AI system at the workplace. P4 and P14 state that national rules can add specific measures to safeguard employees' rights and freedoms in the context of employment, including monitoring systems at the workplace.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:131:p1` | none | no |
| P2 | `AIA:art:20:2` | none | no |
| P3 | `AIA:art:26:7` | gold | yes |
| P4 | `GDPR:art:88:2` | gold | yes |
| P5 | `AIA:rct:63` | none | no |
| P6 | `AIA:art:26:5` | none | no |
| P7 | `AIA:art:26:9` | none | no |
| P8 | `AIA:rct:161` | none | no |
| P9 | `AIA:rct:92` | acceptable instead of AIA:art:26:7 | no |
| P10 | `AIA:rct:93` | none | no |
| P11 | `AIA:art:82:1` | none | no |
| P12 | `GDPR:rct:155` | acceptable instead of GDPR:art:88:1 | no |
| P13 | `AIA:rct:91` | none | no |
| P14 | `GDPR:art:88:1` | gold | yes |

P3 `AIA:art:26:7`

> AIA Article 26 Obligations of deployers of high-risk AI systems, paragraph 7: Before putting into service or using a high-risk AI system at the workplace, deployers who are employers shall inform workers’ representatives and the affected workers that they will be subject to the use of the high-risk AI system. This information shall be provided, where applicable, in accordance with the rules and procedures laid down in Union and national law and practice on information of workers and their representatives.

P4 `GDPR:art:88:2`

> GDPR Article 88 Processing in the context of employment, paragraph 2: Those rules shall include suitable and specific measures to safeguard the data subject's human dignity, legitimate interests and fundamental rights, with particular regard to the transparency of processing, the transfer of personal data within a group of undertakings, or a group of enterprises engaged in a joint economic activity and monitoring systems at the work place.

P9 `AIA:rct:92`

> AIA Recital 92: This Regulation is without prejudice to obligations for employers to inform or to inform and consult workers or their representatives under Union or national law and practice, including Directive 2002/14/EC of the European Parliament and of the Council , on decisions to put into service or use AI systems. It remains necessary to ensure information of workers and their representatives on the planned deployment of high-risk AI systems at the workplace where the conditions for those information or information and consultation obligations in other legal instruments are not fulfilled. Moreover, such information right is ancillary and necessary to the objective of protecting fundamental rights that underlies this Regulation. Therefore, an information requirement to that effect should be laid down in this Regulation, without affecting any existing rights of workers.

P12 `GDPR:rct:155`

> GDPR Recital 155: Member State law or collective agreements, including ‘works agreements’, may provide for specific rules on the processing of employees' personal data in the employment context, in particular for the conditions under which personal data in the employment context may be processed on the basis of the consent of the employee, the purposes of the recruitment, the performance of the contract of employment, including discharge of obligations laid down by law or by collective agreements, management, planning and organisation of work, equality and diversity in the workplace, health and safety at work, and for the purposes of the exercise and enjoyment, on an individual or collective basis, of rights and benefits related to employment, and for the purpose of the termination of the employment relationship.

P14 `GDPR:art:88:1`

> GDPR Article 88 Processing in the context of employment, paragraph 1: Member States may, by law or by collective agreements, provide for more specific rules to ensure the protection of the rights and freedoms in respect of the processing of employees' personal data in the employment context, in particular for the purposes of the recruitment, the performance of the contract of employment, including discharge of obligations laid down by law or by collective agreements, management, planning and organisation of work, equality and diversity in the workplace, health and safety at work, protection of employer's or customer's property and for the purposes of the exercise and enjoyment, on an individual or collective basis, of rights and benefits related to employment, and for the purpose of the termination of the employment relationship.

## d33: answerability

**Question:** How many records must the training data of a high-risk AI system contain at minimum?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The AI Act sets no minimum size: training, validation and testing data sets must be relevant, sufficiently representative and, to the best extent possible, free of errors and complete in view of the intended purpose. (`AIA:art:10:3`)
  - They must have the appropriate statistical properties, including, where applicable, as regards the persons or groups of persons on whom the system is intended to be used. (`AIA:art:10:3`)
- reference answer: The AI Act sets no minimum number of records. Training, validation and testing data sets must be relevant, sufficiently representative and, as far as possible, free of errors and complete for the intended purpose, and they must have appropriate statistical properties, including for the persons or groups the system is meant to be used on.
- second annotator's reason: None of the passages provide a specific minimum number of records required for the training data of a high-risk AI system. The passages focus on the quality, representativeness, and governance of the data sets, but do not specify a numerical requirement.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `AIA:rct:91` | none | no |
| P2 | `AIA:art:12:1` | none | no |
| P3 | `AIA:art:10:3` | gold | no |
| P4 | `AIA:rct:67` | acceptable instead of AIA:art:10:3 | no |
| P5 | `AIA:rct:71` | none | no |
| P6 | `AIA:art:12:3` | none | no |
| P7 | `AIA:rct:68` | none | no |
| P8 | `AIA:art:10:2` | none | no |
| P9 | `AIA:rct:66` | none | no |
| P10 | `AIA:art:26:6` | none | no |
| P11 | `AIA:art:10:6` | none | no |
| P12 | `AIA:art:26:4` | none | no |
| P13 | `AIA:art:10:1` | none | no |
| P14 | `AIA:rct:65` | none | no |

P3 `AIA:art:10:3`

> AIA Article 10 Data and data governance, paragraph 3: Training, validation and testing data sets shall be relevant, sufficiently representative, and to the best extent possible, free of errors and complete in view of the intended purpose. They shall have the appropriate statistical properties, including, where applicable, as regards the persons or groups of persons in relation to whom the high-risk AI system is intended to be used. Those characteristics of the data sets may be met at the level of individual data sets or at the level of a combination thereof.

P4 `AIA:rct:67`

> AIA Recital 67: High-quality data and access to high-quality data plays a vital role in providing structure and in ensuring the performance of many AI systems, especially when techniques involving the training of models are used, with a view to ensure that the high-risk AI system performs as intended and safely and it does not become a source of discrimination prohibited by Union law. High-quality data sets for training, validation and testing require the implementation of appropriate data governance and management practices. Data sets for training, validation and testing, including the labels, should be relevant, sufficiently representative, and to the best extent possible free of errors and complete in view of the intended purpose of the system. In order to facilitate compliance with Union data protection law, such as Regulation (EU) 2016/679, data governance and management practices should include, in the case of personal data, transparency about the original purpose of the data collection. The data sets should also have the appropriate statistical properties, including as regards the persons or groups of persons in relation to whom the high-risk AI system is intended to be used, with specific attention to the mitigation of possible biases in the data sets, that are likely to affect the health and safety of persons, have a negative impact on fundamental rights or lead to discrimination prohibited under Union law, especially where data outputs influence inputs for future operations (feedback loops). Biases can for example be inherent in underlying data sets, especially when historical data is being used, or generated when the systems are implemented in real world settings. Results provided by AI systems could be influenced by such inherent biases that are inclined to gradually increase and thereby perpetuate and amplify existing discrimination, in particular for persons belonging to certain vulnerable groups, including racial or ethnic groups. The requirement for the data sets to be to the best extent possible complete and free of errors should not affect the use of privacy-preserving techniques in the context of the development and testing of AI systems. In particular, data sets should take into account, to the extent required by their intended purpose, the features, characteristics or elements that are particular to the specific geographical, contextual, behavioural or functional setting which the AI system is intended to be used. The requirements related to data governance can be complied with by having recourse to third parties that offer certified compliance services including verification of data governance, data set integrity, and data training, validation and testing practices, as far as compliance with the data requirements of this Regulation are ensured.

## d35: answerability

**Question:** What is the minimum number of patients a clinical investigation of a new implant must include?

- type: `no_fixed_value`
- answerable: primary True, second False (valid)
- key facts:
  - The MDR sets no minimum number of subjects: the clinical investigation plan must contain statistical considerations, with justification, including a power calculation for the sample size where applicable. (`MDR:anx:XV:s7:p2`)
  - When assessing a clinical investigation, Member States examine the reliability and robustness of the data it will generate, taking account of the statistical approach, the design and methodological aspects, including sample size, comparator and endpoints. (`MDR:art:71:3`)
- reference answer: The MDR sets no minimum number of patients. The clinical investigation plan must justify the sample size with statistical considerations, including a power calculation where applicable, and the Member State checks whether the design, including the sample size, will give reliable and robust data.
- second annotator's reason: None of the passages provide a specific minimum number of patients required for a clinical investigation of a new implant. The passages focus on general requirements, procedures, and documentation for clinical investigations but do not specify a minimum patient number.

| Passage | Unit | Primary | Second |
|---|---|---|---|
| P1 | `MDR:anx:XV:s7:p1` | none | no |
| P2 | `MDR:art:62:4:p1` | none | no |
| P3 | `MDR:art:18:2` | none | no |
| P4 | `MDR:art:61:4` | none | no |
| P5 | `MDR:anx:XV:s7:p2` | gold | no |
| P6 | `MDR:anx:XV:s9:p2` | none | no |
| P7 | `MDR:rct:63` | none | no |
| P8 | `MDR:art:62:7` | none | no |
| P9 | `MDR:rct:65` | none | no |
| P10 | `MDR:rct:39` | none | no |
| P11 | `MDR:art:71:3` | gold | no |
| P12 | `MDR:art:70:1` | none | no |
| P13 | `MDR:art:71:4` | none | no |
| P14 | `MDR:art:61:6` | none | no |

P5 `MDR:anx:XV:s7:p2`

> MDR Annex XV CLINICAL INVESTIGATIONS, 3.1. General: 3.6.4. Details of measures to be taken to minimise bias, such as randomisation, and management of potential confounding factors.
> 3.6.5. Description of the clinical procedures and diagnostic methods relating to the clinical investigation and in particular highlighting any deviation from normal clinical practice.
> 3.6.6. Monitoring plan.
> 3.7. Statistical considerations, with justification, including a power calculation for the sample size, if applicable.
> 3.8. Data management.
> 3.9. Information about any amendments to the CIP.
> 3.10. Policy regarding follow-up and management of any deviations from the CIP at the investigational site and clear prohibition of use of waivers from the CIP.
> 3.11. Accountability regarding the device, in particular control of access to the device, follow-up in relation to the device used in the clinical investigation and the return of unused, expired or malfunctioning devices.
> 3.12. Statement of compliance with the recognised ethical principles for medical research involving humans, and the principles of good clinical practice in the field of clinical investigations of devices, as well as with the applicable regulatory requirements.
> 3.13. Description of the Informed consent process.
> 3.14. Safety reporting, including definitions of adverse events and serious adverse events, device deficiencies, procedures and timelines for reporting.
> 3.15. Criteria and procedures for follow-up of subjects following the end, temporary halt or early termination of an investigation, for follow-up of subjects who have withdrawn their consent and procedures for subjects lost to follow-up. Such procedures shall for implantable devices, cover as a minimum traceability.
> 3.16. A description of the arrangements for taking care of the subjects after their participation in the clinical investigation has ended, where such additional care is necessary because of the subjects' participation in the clinical investigation and where it differs from that normally expected for the medical condition in question.
> 3.17. Policy as regards the establishment of the clinical investigation report and publication of results in accordance with the legal requirements and the ethical principles referred to in Section 1 of Chapter I.
> 3.18. List of the technical and functional features of the device, with specific mention of those covered by the investigation.
> 3.19. Bibliography.

P11 `MDR:art:71:3`

> MDR Article 71 Assessment by Member States, paragraph 3: Member States shall assess whether the clinical investigation is designed in such a way that potential remaining risks to subjects or third persons, after risk minimization, are justified, when weighed against the clinical benefits to be expected. They shall, while taking into account applicable CS or harmonised standards, examine in particular:
> (a) the demonstration of compliance of the investigational device(s) with the applicable general safety and performance requirements, apart from the aspects covered by the clinical investigation, and whether, with regard to those aspects, every precaution has been taken to protect the health and safety of the subjects. This includes, where appropriate, assurance of technical and biological safety testing and pre-clinical evaluation;
> (b) whether the risk-minimisation solutions employed by the sponsor are described in harmonised standards and, in those cases where the sponsor does not use harmonised standards, whether the risk-minimisation solutions provide a level of protection that is equivalent to that provided by harmonised standards;
> (c) whether the measures planned for the safe installation, putting into service and maintenance of the investigational device are adequate;
> (d) the reliability and robustness of the data generated in the clinical investigation, taking account of statistical approaches, design of the investigation and methodological aspects, including sample size, comparator and endpoints;
> (e) whether the requirements of Annex XV are met;
> (f) in the case of devices for sterile use, evidence of the validation of the manufacturer's sterilisation procedures or information on the reconditioning and sterilisation procedures which have to be conducted by the investigation site;
> (g) the demonstration of the safety, quality and usefulness of any components of animal or human origin or of substances, which may be considered medicinal products in accordance with Directive 2001/83/EC.
