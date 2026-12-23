# Part 1 of 3

You are checking a test set for a question-answering system about three EU acts: the AI Act (Regulation (EU)
2024/1689), the GDPR (Regulation (EU) 2016/679) and the Medical Device Regulation (Regulation (EU) 2017/745). Below
are 10 items. An answerable item has a question, the passages the answer is based on, the key facts and a reference
answer. An item marked NOT COVERED has a question and the reason why the three acts do not answer it.
For each item write one line: the item id, then OK or PROBLEM, then one sentence.
- Answerable item: PROBLEM if the reference answer says something the passages do not say, leaves out a condition
  or exception from the passages that the question needs, or does not answer the question as asked.
- NOT COVERED item: PROBLEM if you know a provision of one of the three acts that answers the question; name it.
Do not rewrite the answers.

## d05

Question: How many days does the Commission have to decide if a national measure against banned AI is justified?

Passages:

AIA Article 81 Union safeguard procedure, paragraph 1: Where, within three months of receipt of the notification referred to in Article 79(5), or within 30 days in the case of non-compliance with the prohibition of the AI practices referred to in Article 5, objections are raised by the market surveillance authority of a Member State to a measure taken by another market surveillance authority, or where the Commission considers the measure to be contrary to Union law, the Commission shall without undue delay enter into consultation with the market surveillance authority of the relevant Member State and the operator or operators, and shall evaluate the national measure. On the basis of the results of that evaluation, the Commission shall, within six months, or within 60 days in the case of non-compliance with the prohibition of the AI practices referred to in Article 5, starting from the notification referred to in Article 79(5), decide whether the national measure is justified and shall notify its decision to the market surveillance authority of the Member State concerned. The Commission shall also inform all other market surveillance authorities of its decision.

Key facts:

- Where the national measure concerns non-compliance with the prohibition of the AI practices of Article 5, the Commission must decide within 60 days from the notification whether the measure is justified.

Reference answer: 60 days. For a national measure concerning a prohibited AI practice, the Commission must decide within 60 days from the notification whether the measure is justified.

## q29

Question: Our AI system is a safety component of a medical device. Do we have to prepare two separate technical files, one for the AI Act and one for the MDR?

Passages:

AIA Article 11 Technical documentation, paragraph 2: Where a high-risk AI system related to a product covered by the Union harmonisation legislation listed in Section A of Annex I is placed on the market or put into service, a single set of technical documentation shall be drawn up containing all the information set out in paragraph 1, as well as the information required under those legal acts.

AIA Annex I List of Union harmonisation legislation, Section A. List of Union harmonisation legislation based on the New Legislative Framework: 9. Regulation (EU) 2016/425 of the European Parliament and of the Council of 9 March 2016 on personal protective equipment and repealing Council Directive 89/686/EEC (OJ L 81, 31.3.2016, p. 51);
10. Regulation (EU) 2016/426 of the European Parliament and of the Council of 9 March 2016 on appliances burning gaseous fuels and repealing Directive 2009/142/EC (OJ L 81, 31.3.2016, p. 99);
11. Regulation (EU) 2017/745 of the European Parliament and of the Council of 5 April 2017 on medical devices, amending Directive 2001/83/EC, Regulation (EC) No 178/2002 and Regulation (EC) No 1223/2009 and repealing Council Directives 90/385/EEC and 93/42/EEC (OJ L 117, 5.5.2017, p. 1);
12. Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU (OJ L 117, 5.5.2017, p. 176).

MDR Annex II TECHNICAL DOCUMENTATION: The technical documentation and, if applicable, the summary thereof to be drawn up by the manufacturer shall be presented in a clear, organised, readily searchable and unambiguous manner and shall include in particular the elements listed in this Annex.

Key facts:

- No: where a high-risk AI system relates to a product covered by the legislation in Section A of Annex I, a single set of technical documentation is drawn up containing the AI Act information and the information required under that legislation.
- The MDR is listed in Section A of Annex I of the AI Act.
- Under the MDR, the manufacturer's technical documentation must include in particular the elements listed in Annex II.

Reference answer: No. The MDR is listed in Section A of Annex I of the AI Act, so a single set of technical documentation is drawn up that contains both the AI Act information and the information the MDR requires, including the elements of MDR Annex II.

## q61

Question: Who has to enter a high-risk AI system in the EU register, and who can look at the entries?

Passages:

AIA Article 49 Registration, paragraph 1: Before placing on the market or putting into service a high-risk AI system listed in Annex III, with the exception of high-risk AI systems referred to in point 2 of Annex III, the provider or, where applicable, the authorised representative shall register themselves and their system in the EU database referred to in Article 71.

AIA Article 49 Registration, paragraph 3: Before putting into service or using a high-risk AI system listed in Annex III, with the exception of high-risk AI systems listed in point 2 of Annex III, deployers that are public authorities, Union institutions, bodies, offices or agencies or persons acting on their behalf shall register themselves, select the system and register its use in the EU database referred to in Article 71.

AIA Article 49 Registration, paragraph 5: High-risk AI systems referred to in point 2 of Annex III shall be registered at national level.

AIA Article 71 EU database for high-risk AI systems listed in Annex III, paragraph 4: With the exception of the section referred to in Article 49(4) and Article 60(4), point (c), the information contained in the EU database registered in accordance with Article 49 shall be accessible and publicly available in a user-friendly manner. The information should be easily navigable and machine-readable. The information registered in accordance with Article 60 shall be accessible only to market surveillance authorities and the Commission, unless the prospective provider or provider has given consent for also making the information accessible the public.

AIA Article 49 Registration, paragraph 4: For high-risk AI systems referred to in points 1, 6 and 7 of Annex III, in the areas of law enforcement, migration, asylum and border control management, the registration referred to in paragraphs 1, 2 and 3 of this Article shall be in a secure non-public section of the EU database referred to in Article 71 and shall include only the following information, as applicable, referred to in:
(a) Section A, points 1 to 10, of Annex VIII, with the exception of points 6, 8 and 9;
(b) Section B, points 1 to 5, and points 8 and 9 of Annex VIII;
(c) Section C, points 1 to 3, of Annex VIII;
(d) points 1, 2, 3 and 5, of Annex IX.
Only the Commission and national authorities referred to in Article 74(8) shall have access to the respective restricted sections of the EU database listed in the first subparagraph of this paragraph.

Key facts:

- Before placing on the market or putting into service a high-risk AI system listed in Annex III (except point 2), the provider or its authorised representative must register itself and the system in the EU database.
- Deployers that are public authorities, Union institutions, bodies, offices or agencies, or act on their behalf, must register themselves and the use of the system before using it.
- High-risk AI systems for critical infrastructure (Annex III point 2) are registered at national level.
- The information registered under Article 49 is publicly accessible in a user-friendly, easily navigable and machine-readable way.
- Registrations of systems for law enforcement, migration, asylum and border control (Annex III points 1, 6 and 7) go into a secure non-public section that only the Commission and the competent national authorities can access.

Reference answer: Providers (or their authorised representatives) must register themselves and each Annex III high-risk system before placing it on the market, and deployers that are public authorities or EU bodies, or act on their behalf, must register their use before using it; critical-infrastructure systems are registered nationally instead. The entries are publicly available in a user-friendly, machine-readable way, except registrations for law enforcement, migration, asylum and border control, which sit in a secure non-public section open only to the Commission and the competent national authorities.

## q99

Question: For how many years must a hospital in Germany keep patient records?

NOT COVERED

Reason: Retention periods for patient records in Germany are set by German law (for example the Civil Code on patient files), which is not indexed. The GDPR, the nearest act, only sets the storage limitation principle in Article 5(1)(e) (data kept no longer than necessary) and mentions medical records in recital 63 on the right of access, without any period.

## q21

Question: How does a device manufacturer report a serious incident, and what about a rise in less serious problems?

Passages:

MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 1: Manufacturers of devices made available on the Union market, other than investigational devices, shall report, to the relevant competent authorities, in accordance with Articles 92(5) and (7), the following:
(a) any serious incident involving devices made available on the Union market, except expected side-effects which are clearly documented in the product information and quantified in the technical documentation and are subject to trend reporting pursuant to Article 88;
(b) any field safety corrective action in respect of devices made available on the Union market, including any field safety corrective action undertaken in a third country in relation to a device which is also legally made available on the Union market, if the reason for the field safety corrective action is not limited to the device made available in the third country.
The reports referred to in the first subparagraph shall be submitted through the electronic system referred to in Article 92.

MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 3: Manufacturers shall report any serious incident as referred to in point (a) of paragraph 1 immediately after they have established the causal relationship between that incident and their device or that such causal relationship is reasonably possible and not later than 15 days after they become aware of the incident.

MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 4: Notwithstanding paragraph 3, in the event of a serious public health threat the report referred to in paragraph 1 shall be provided immediately, and not later than 2 days after the manufacturer becomes aware of that threat.

MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 5: Notwithstanding paragraph 3, in the event of death or an unanticipated serious deterioration in a person's state of health the report shall be provided immediately after the manufacturer has established or as soon as it suspects a causal relationship between the device and the serious incident but not later than 10 days after the date on which the manufacturer becomes aware of the serious incident.

MDR Article 88 Trend reporting, paragraph 1: Manufacturers shall report, by means of the electronic system referred to in Article 92, any statistically significant increase in the frequency or severity of incidents that are not serious incidents or that are expected undesirable side-effects that could have a significant impact on the benefit-risk analysis referred to in Sections 1 and 5 of Annex I and which have led or may lead to risks to the health or safety of patients, users or other persons that are unacceptable when weighed against the intended benefits. The significant increase shall be established in comparison to the foreseeable frequency or severity of such incidents in respect of the device, or category or group of devices, in question during a specific period as specified in the technical documentation and product information.
The manufacturer shall specify how to manage the incidents referred to in the first subparagraph and the methodology used for determining any statistically significant increase in the frequency or severity of such incidents, as well as the observation period, in the post-market surveillance plan referred to in Article 84.

Key facts:

- Manufacturers must report any serious incident involving their devices on the Union market to the relevant competent authorities through the electronic system of Article 92, except expected side-effects that are documented and subject to trend reporting.
- A serious incident must be reported immediately after the causal relationship with the device is established or found reasonably possible, and not later than 15 days after the manufacturer becomes aware of it.
- In the event of a serious public health threat, the report is due immediately and not later than 2 days after the manufacturer becomes aware of the threat.
- In the event of death or an unanticipated serious deterioration in a person's state of health, the report is due immediately and not later than 10 days after the manufacturer becomes aware of the incident.
- Manufacturers must report through the electronic system any statistically significant increase in the frequency or severity of non-serious incidents or expected undesirable side-effects that could significantly affect the benefit-risk analysis and have led or may lead to risks to health or safety (trend reporting).

Reference answer: The manufacturer reports serious incidents to the competent authorities through the electronic system of Article 92, immediately once a causal relationship is established or reasonably possible and at the latest 15 days after becoming aware, or 2 days for a serious public health threat and 10 days for a death or unanticipated serious deterioration of health. A statistically significant increase in the frequency or severity of non-serious incidents or expected side-effects that could significantly affect the benefit-risk analysis and lead to health or safety risks must be reported through the same system as a trend report.

## q55

Question: What may an advert for a medical device not say?

Passages:

MDR Article 7 Claims: In the labelling, instructions for use, making available, putting into service and advertising of devices, it shall be prohibited to use text, names, trademarks, pictures and figurative or other signs that may mislead the user or the patient with regard to the device's intended purpose, safety and performance by:
(a) ascribing functions and properties to the device which the device does not have;
(b) creating a false impression regarding treatment or diagnosis, functions or properties which the device does not have;
(c) failing to inform the user or the patient of a likely risk associated with the use of the device in line with its intended purpose;
(d) suggesting uses for the device other than those stated to form part of the intended purpose for which the conformity assessment was carried out.

Key facts:

- Advertising may not ascribe to the device functions and properties it does not have.
- Advertising may not create a false impression regarding treatment or diagnosis, functions or properties the device does not have.
- Advertising may not fail to inform the user or patient of a likely risk of using the device in line with its intended purpose.
- Advertising may not suggest uses other than those in the intended purpose for which the conformity assessment was carried out.

Reference answer: Advertising may not use text, names, trademarks, pictures or other signs that mislead about the device's intended purpose, safety and performance by ascribing functions or properties it does not have, creating a false impression about treatment, diagnosis, functions or properties, failing to inform of a likely risk of intended use, or suggesting uses outside the intended purpose covered by the conformity assessment.

## r04

Question: What is the highest fine the Commission can impose on a gatekeeper under the Digital Markets Act?

NOT COVERED

Reason: The Digital Markets Act (Regulation (EU) 2022/1925), Article 30, which is not indexed. AI Act Article 99 and GDPR Article 83, the nearest provisions, set fines for infringements of those acts, not for gatekeepers.

## d33

Question: How many records must the training data of a high-risk AI system contain at minimum?

Passages:

AIA Article 10 Data and data governance, paragraph 3: Training, validation and testing data sets shall be relevant, sufficiently representative, and to the best extent possible, free of errors and complete in view of the intended purpose. They shall have the appropriate statistical properties, including, where applicable, as regards the persons or groups of persons in relation to whom the high-risk AI system is intended to be used. Those characteristics of the data sets may be met at the level of individual data sets or at the level of a combination thereof.

Key facts:

- The AI Act sets no minimum size: training, validation and testing data sets must be relevant, sufficiently representative and, to the best extent possible, free of errors and complete in view of the intended purpose.
- They must have the appropriate statistical properties, including, where applicable, as regards the persons or groups of persons on whom the system is intended to be used.

Reference answer: The AI Act sets no minimum number of records. Training, validation and testing data sets must be relevant, sufficiently representative and, as far as possible, free of errors and complete for the intended purpose, and they must have appropriate statistical properties, including for the persons or groups the system is meant to be used on.

## d38

Question: How many high-risk AI systems are currently registered in the EU database?

NOT COVERED

Reason: No act gives the number of registered systems; it is a fact about the content of the database. AI Act Article 71, the nearest provision, sets up the EU database and what it contains, and Articles 49 and 26(8) set the registration duties, without any figure.

## q51

Question: Must a company tell its customers that hackers stole their data if the data was encrypted?

Passages:

GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 1: When the personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall communicate the personal data breach to the data subject without undue delay.

GDPR Article 34 Communication of a personal data breach to the data subject, paragraph 3: The communication to the data subject referred to in paragraph 1 shall not be required if any of the following conditions are met:
(a) the controller has implemented appropriate technical and organisational protection measures, and those measures were applied to the personal data affected by the personal data breach, in particular those that render the personal data unintelligible to any person who is not authorised to access it, such as encryption;
(b) the controller has taken subsequent measures which ensure that the high risk to the rights and freedoms of data subjects referred to in paragraph 1 is no longer likely to materialise;
(c) it would involve disproportionate effort. In such a case, there shall instead be a public communication or similar measure whereby the data subjects are informed in an equally effective manner.

Key facts:

- When a personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller must communicate it to the data subjects without undue delay.
- That communication is not required if the controller applied appropriate protection measures to the affected data that render them unintelligible to unauthorised persons, such as encryption.

Reference answer: Usually not. A breach likely to result in a high risk must be communicated to the people affected without undue delay, but this is not required if protection measures such as encryption made the stolen data unintelligible to anyone not authorised to access them.

# Part 2 of 3

You are checking a test set for a question-answering system about three EU acts: the AI Act (Regulation (EU)
2024/1689), the GDPR (Regulation (EU) 2016/679) and the Medical Device Regulation (Regulation (EU) 2017/745). Below
are 10 items. An answerable item has a question, the passages the answer is based on, the key facts and a reference
answer. An item marked NOT COVERED has a question and the reason why the three acts do not answer it.
For each item write one line: the item id, then OK or PROBLEM, then one sentence.
- Answerable item: PROBLEM if the reference answer says something the passages do not say, leaves out a condition
  or exception from the passages that the question needs, or does not answer the question as asked.
- NOT COVERED item: PROBLEM if you know a provision of one of the three acts that answers the question; name it.
Do not rewrite the answers.

## d22

Question: How often must the EU Commission re-check if a third country still meets the needed data protection standards?

Passages:

GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 3: The Commission, after assessing the adequacy of the level of protection, may decide, by means of implementing act, that a third country, a territory or one or more specified sectors within a third country, or an international organisation ensures an adequate level of protection within the meaning of paragraph 2 of this Article. The implementing act shall provide for a mechanism for a periodic review, at least every four years, which shall take into account all relevant developments in the third country or international organisation. The implementing act shall specify its territorial and sectoral application and, where applicable, identify the supervisory authority or authorities referred to in point (b) of paragraph 2 of this Article. The implementing act shall be adopted in accordance with the examination procedure referred to in Article 93(2).

GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 4: The Commission shall, on an ongoing basis, monitor developments in third countries and international organisations that could affect the functioning of decisions adopted pursuant to paragraph 3 of this Article and decisions adopted on the basis of Article 25(6) of Directive 95/46/EC.

Key facts:

- An adequacy decision must provide for a mechanism for a periodic review, at least every four years, which takes into account all relevant developments in the third country or international organisation.
- The Commission must also monitor, on an ongoing basis, developments in third countries and international organisations that could affect the functioning of adequacy decisions.

Reference answer: At least every four years: each adequacy decision must provide for a periodic review that takes into account all relevant developments in the third country. In addition, the Commission must monitor developments that could affect adequacy decisions on an ongoing basis.

## q85

Question: Must the maker of an industrial machine share its sensor data with a repair shop that the owner chooses?

NOT COVERED

Reason: The Data Act (Regulation (EU) 2023/2854), which gives users of connected products rights to access product data and share it with third parties, is not indexed; the AI Act cites it only in recital 141 on safeguards for transfers of non-personal data. GDPR Article 20, the nearest provision, gives a data subject portability of personal data they provided, not machine or sensor data.

## q67

Question: Can children, or adults who cannot consent themselves, take part in a study that tests a medical device?

Passages:

MDR Article 64 Clinical investigations on incapacitated subjects, paragraph 1: In the case of incapacitated subjects who have not given, or have not refused to give, informed consent before the onset of their incapacity, a clinical investigation may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
(a) the informed consent of their legally designated representative has been obtained;
(b) the incapacitated subjects have received the information referred to in Article 63(2) in a way that is adequate in view of their capacity to understand it;
(c) the explicit wish of an incapacitated subject who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
(d) no incentives or financial inducements are given to subjects or their legally designated representatives, except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
(e) the clinical investigation is essential with respect to incapacitated subjects and data of comparable validity cannot be obtained in clinical investigations on persons able to give informed consent, or by other research methods;
(f) the clinical investigation relates directly to a medical condition from which the subject suffers;
(g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the incapacitated subject outweighing the risks and burdens involved.

MDR Article 65 Clinical investigations on minors: A clinical investigation on minors may be conducted only where, in addition to the conditions set out in Article 62(4), all of the following conditions are met:
(a) the informed consent of their legally designated representative has been obtained;
(b) the minors have received the information referred to in Article 63(2) in a way adapted to their age and mental maturity and from investigators or members of the investigating team who are trained or experienced in working with children;
(c) the explicit wish of a minor who is capable of forming an opinion and assessing the information referred to in Article 63(2) to refuse participation in, or to withdraw from, the clinical investigation at any time, is respected by the investigator;
(d) no incentives or financial inducements are given to the subject or his or her legally designated representative except for compensation for expenses and loss of earnings directly related to the participation in the clinical investigation;
(e) the clinical investigation is intended to investigate treatments for a medical condition that only occurs in minors or the clinical investigation is essential with respect to minors to validate data obtained in clinical investigations on persons able to give informed consent or by other research methods;
(f) the clinical investigation either relates directly to a medical condition from which the minor concerned suffers or is of such a nature that it can only be carried out on minors;
(g) there are scientific grounds for expecting that participation in the clinical investigation will produce a direct benefit to the minor subject outweighing the risks and burdens involved;
(h) the minor shall take part in the informed consent procedure in a way adapted to his or her age and mental maturity;
(i) if during a clinical investigation the minor reaches the age of legal competence to give informed consent as defined in national law, his or her express informed consent shall be obtained before that subject can continue to participate in the clinical investigation.

Key facts:

- Incapacitated subjects may take part only if, besides the conditions of Article 62(4), their legally designated representative has given informed consent, they received adequate information, and any explicit wish to refuse or withdraw is respected.
- For incapacitated subjects, no incentives beyond compensation for expenses and lost earnings are allowed, the investigation must be essential for such subjects with no comparable data obtainable otherwise, relate directly to their medical condition, and be expected on scientific grounds to bring them a direct benefit outweighing the risks and burdens.
- Minors may take part only if, besides the conditions of Article 62(4), their legally designated representative has given informed consent, they received information adapted to their age and maturity from investigators experienced with children, take part in the consent procedure, their explicit wish to refuse or withdraw is respected, and their own consent is obtained if they reach legal competence during the investigation.
- For minors, no incentives beyond compensation are allowed, the investigation must concern a condition occurring only in minors or be essential to validate data for minors, relate directly to the minor's condition or be possible only on minors, and be expected on scientific grounds to bring a direct benefit outweighing the risks and burdens.

Reference answer: Yes, but only under strict conditions in addition to those of Article 62(4). For both groups the legally designated representative must give informed consent, the subject must receive adequate information and any refusal or wish to withdraw must be respected, no incentives beyond compensation are allowed, the investigation must be essential for that group and relate to their condition, and there must be scientific grounds to expect a direct benefit outweighing the risks and burdens. Minors must also be informed in an age-appropriate way by investigators experienced with children, take part in the consent procedure, and give their own consent if they reach legal competence during the investigation.

## q57

Question: What check, declaration and marking does a high-risk AI system used for recruiting need before it can be sold?

Passages:

AIA Annex III High-risk AI systems referred to in Article 6(2): High-risk AI systems pursuant to Article 6(2) are the AI systems listed in any of the following areas:
1. Biometrics, in so far as their use is permitted under relevant Union or national law:
(a) remote biometric identification systems.
This shall not include AI systems intended to be used for biometric verification the sole purpose of which is to confirm that a specific natural person is the person he or she claims to be;
(b) AI systems intended to be used for biometric categorisation, according to sensitive or protected attributes or characteristics based on the inference of those attributes or characteristics;
(c) AI systems intended to be used for emotion recognition.
2. Critical infrastructure: AI systems intended to be used as safety components in the management and operation of critical digital infrastructure, road traffic, or in the supply of water, gas, heating or electricity.
3. Education and vocational training:
(a) AI systems intended to be used to determine access or admission or to assign natural persons to educational and vocational training institutions at all levels;
(b) AI systems intended to be used to evaluate learning outcomes, including when those outcomes are used to steer the learning process of natural persons in educational and vocational training institutions at all levels;
(c) AI systems intended to be used for the purpose of assessing the appropriate level of education that an individual will receive or will be able to access, in the context of or within educational and vocational training institutions at all levels;
(d) AI systems intended to be used for monitoring and detecting prohibited behaviour of students during tests in the context of or within educational and vocational training institutions at all levels.
4. Employment, workers’ management and access to self-employment:
(a) AI systems intended to be used for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates;
(b) AI systems intended to be used to make decisions affecting terms of work-related relationships, the promotion or termination of work-related contractual relationships, to allocate tasks based on individual behaviour or personal traits or characteristics or to monitor and evaluate the performance and behaviour of persons in such relationships.
5. Access to and enjoyment of essential private services and essential public services and benefits:

AIA Article 43 Conformity assessment, paragraph 2: For high-risk AI systems referred to in points 2 to 8 of Annex III, providers shall follow the conformity assessment procedure based on internal control as referred to in Annex VI, which does not provide for the involvement of a notified body.

AIA Article 47 EU declaration of conformity, paragraph 1: The provider shall draw up a written machine readable, physical or electronically signed EU declaration of conformity for each high-risk AI system, and keep it at the disposal of the national competent authorities for 10 years after the high-risk AI system has been placed on the market or put into service. The EU declaration of conformity shall identify the high-risk AI system for which it has been drawn up. A copy of the EU declaration of conformity shall be submitted to the relevant national competent authorities upon request.

AIA Article 48 CE marking, paragraph 3: The CE marking shall be affixed visibly, legibly and indelibly for high-risk AI systems. Where that is not possible or not warranted on account of the nature of the high-risk AI system, it shall be affixed to the packaging or to the accompanying documentation, as appropriate.

Key facts:

- AI systems intended for the recruitment or selection of natural persons are high-risk systems listed in Annex III point 4(a).
- For high-risk AI systems in points 2 to 8 of Annex III, the provider follows the conformity assessment procedure based on internal control (Annex VI), without a notified body.
- The provider must draw up a written machine-readable, physical or electronically signed EU declaration of conformity for the system and keep it for the national competent authorities for 10 years after placing on the market.
- The CE marking must be affixed visibly, legibly and indelibly to the system or, where that is not possible, to its packaging or accompanying documentation.

Reference answer: Recruitment AI is high-risk under Annex III point 4(a), so the provider runs the internal-control conformity assessment of Annex VI, without a notified body. It then draws up a written machine-readable, physical or electronically signed EU declaration of conformity, kept for 10 years, and affixes the CE marking visibly, legibly and indelibly (or on the packaging or documentation where that is not possible).

## q01

Question: Which uses of AI does the AI Act ban completely?

Passages:

AIA Article 5 Prohibited AI practices, paragraph 1: The following AI practices shall be prohibited:
(a) the placing on the market, the putting into service or the use of an AI system that deploys subliminal techniques beyond a person’s consciousness or purposefully manipulative or deceptive techniques, with the objective, or the effect of materially distorting the behaviour of a person or a group of persons by appreciably impairing their ability to make an informed decision, thereby causing them to take a decision that they would not have otherwise taken in a manner that causes or is reasonably likely to cause that person, another person or group of persons significant harm;
(b) the placing on the market, the putting into service or the use of an AI system that exploits any of the vulnerabilities of a natural person or a specific group of persons due to their age, disability or a specific social or economic situation, with the objective, or the effect, of materially distorting the behaviour of that person or a person belonging to that group in a manner that causes or is reasonably likely to cause that person or another person significant harm;
(c) the placing on the market, the putting into service or the use of AI systems for the evaluation or classification of natural persons or groups of persons over a certain period of time based on their social behaviour or known, inferred or predicted personal or personality characteristics, with the social score leading to either or both of the following:
(i) detrimental or unfavourable treatment of certain natural persons or groups of persons in social contexts that are unrelated to the contexts in which the data was originally generated or collected;
(ii) detrimental or unfavourable treatment of certain natural persons or groups of persons that is unjustified or disproportionate to their social behaviour or its gravity;
(d) the placing on the market, the putting into service for this specific purpose, or the use of an AI system for making risk assessments of natural persons in order to assess or predict the risk of a natural person committing a criminal offence, based solely on the profiling of a natural person or on assessing their personality traits and characteristics; this prohibition shall not apply to AI systems used to support the human assessment of the involvement of a person in a criminal activity, which is already based on objective and verifiable facts directly linked to a criminal activity;

AIA Article 5 Prohibited AI practices, paragraph 1: (e) the placing on the market, the putting into service for this specific purpose, or the use of AI systems that create or expand facial recognition databases through the untargeted scraping of facial images from the internet or CCTV footage;
(f) the placing on the market, the putting into service for this specific purpose, or the use of AI systems to infer emotions of a natural person in the areas of workplace and education institutions, except where the use of the AI system is intended to be put in place or into the market for medical or safety reasons;
(g) the placing on the market, the putting into service for this specific purpose, or the use of biometric categorisation systems that categorise individually natural persons based on their biometric data to deduce or infer their race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation; this prohibition does not cover any labelling or filtering of lawfully acquired biometric datasets, such as images, based on biometric data or categorizing of biometric data in the area of law enforcement;
(h) the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement, unless and in so far as such use is strictly necessary for one of the following objectives:
(i) the targeted search for specific victims of abduction, trafficking in human beings or sexual exploitation of human beings, as well as the search for missing persons;
(ii) the prevention of a specific, substantial and imminent threat to the life or physical safety of natural persons or a genuine and present or genuine and foreseeable threat of a terrorist attack;
(iii) the localisation or identification of a person suspected of having committed a criminal offence, for the purpose of conducting a criminal investigation or prosecution or executing a criminal penalty for offences referred to in Annex II and punishable in the Member State concerned by a custodial sentence or a detention order for a maximum period of at least four years.
Point (h) of the first subparagraph is without prejudice to Article 9 of Regulation (EU) 2016/679 for the processing of biometric data for purposes other than law enforcement.

Key facts:

- AI systems that deploy subliminal, purposefully manipulative or deceptive techniques that materially distort a person's behaviour in a way that causes or is reasonably likely to cause significant harm are banned.
- AI systems that exploit vulnerabilities due to age, disability or a specific social or economic situation to materially distort behaviour in a way that causes or is reasonably likely to cause significant harm are banned.
- Social scoring of natural persons based on their social behaviour or personal characteristics is banned where the score leads to detrimental or unfavourable treatment in unrelated contexts or treatment that is unjustified or disproportionate.
- AI systems that assess or predict the risk of a person committing a criminal offence based solely on profiling or on personality traits are banned, except when they support a human assessment based on objective and verifiable facts.
- AI systems that create or expand facial recognition databases through untargeted scraping of facial images from the internet or CCTV footage are banned.
- AI systems that infer emotions of natural persons in the workplace and in education institutions are banned, except for medical or safety reasons.
- Biometric categorisation systems that deduce or infer race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation are banned, except for labelling or filtering lawfully acquired biometric datasets and categorisation in law enforcement.
- 'Real-time' remote biometric identification in publicly accessible spaces for law enforcement is banned unless strictly necessary for one of the listed objectives: the targeted search for victims of abduction, trafficking or sexual exploitation or for missing persons, preventing a specific, substantial and imminent threat to life or a terrorist attack, or locating or identifying a suspect of a serious criminal offence.

Reference answer: Article 5(1) bans AI systems that use subliminal, manipulative or deceptive techniques or exploit vulnerabilities due to age, disability or social or economic situation to materially distort behaviour causing significant harm; social scoring leading to unjustified or out-of-context detrimental treatment; and predicting criminal offences solely from profiling or personality traits (unless supporting a human assessment based on objective facts). It also bans untargeted scraping of facial images to build facial recognition databases, emotion recognition in the workplace and education (except for medical or safety reasons), and biometric categorisation to infer race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation. Real-time remote biometric identification in public spaces for law enforcement is banned unless strictly necessary to search for specific victims or missing persons, prevent a specific imminent threat to life or a terrorist attack, or locate or identify a suspect of a serious offence.

## d25

Question: What does the risk management system for high-risk AI systems refer to, according to the EU AI Act?

Passages:

AIA Article 9 Risk management system, paragraph 2: The risk management system shall be understood as a continuous iterative process planned and run throughout the entire lifecycle of a high-risk AI system, requiring regular systematic review and updating. It shall comprise the following steps:
(a) the identification and analysis of the known and the reasonably foreseeable risks that the high-risk AI system can pose to health, safety or fundamental rights when the high-risk AI system is used in accordance with its intended purpose;
(b) the estimation and evaluation of the risks that may emerge when the high-risk AI system is used in accordance with its intended purpose, and under conditions of reasonably foreseeable misuse;
(c) the evaluation of other risks possibly arising, based on the analysis of data gathered from the post-market monitoring system referred to in Article 72;
(d) the adoption of appropriate and targeted risk management measures designed to address the risks identified pursuant to point (a).

Key facts:

- The risk management system of a high-risk AI system is a continuous iterative process planned and run throughout the entire lifecycle of the system, requiring regular systematic review and updating.

Reference answer: It is a continuous iterative process, planned and run throughout the entire lifecycle of the high-risk AI system, that requires regular systematic review and updating.

## q19

Question: When is a company allowed to send personal data to a country outside the EU?

Passages:

GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 1: A transfer of personal data to a third country or an international organisation may take place where the Commission has decided that the third country, a territory or one or more specified sectors within that third country, or the international organisation in question ensures an adequate level of protection. Such a transfer shall not require any specific authorisation.

GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 1: In the absence of a decision pursuant to Article 45(3), a controller or processor may transfer personal data to a third country or an international organisation only if the controller or processor has provided appropriate safeguards, and on condition that enforceable data subject rights and effective legal remedies for data subjects are available.

GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 2: The appropriate safeguards referred to in paragraph 1 may be provided for, without requiring any specific authorisation from a supervisory authority, by:
(a) a legally binding and enforceable instrument between public authorities or bodies;
(b) binding corporate rules in accordance with Article 47;
(c) standard data protection clauses adopted by the Commission in accordance with the examination procedure referred to in Article 93(2);
(d) standard data protection clauses adopted by a supervisory authority and approved by the Commission pursuant to the examination procedure referred to in Article 93(2);
(e) an approved code of conduct pursuant to Article 40 together with binding and enforceable commitments of the controller or processor in the third country to apply the appropriate safeguards, including as regards data subjects' rights; or
(f) an approved certification mechanism pursuant to Article 42 together with binding and enforceable commitments of the controller or processor in the third country to apply the appropriate safeguards, including as regards data subjects' rights.

GDPR Article 49 Derogations for specific situations, paragraph 1: In the absence of an adequacy decision pursuant to Article 45(3), or of appropriate safeguards pursuant to Article 46, including binding corporate rules, a transfer or a set of transfers of personal data to a third country or an international organisation shall take place only on one of the following conditions:
(a) the data subject has explicitly consented to the proposed transfer, after having been informed of the possible risks of such transfers for the data subject due to the absence of an adequacy decision and appropriate safeguards;
(b) the transfer is necessary for the performance of a contract between the data subject and the controller or the implementation of pre-contractual measures taken at the data subject's request;
(c) the transfer is necessary for the conclusion or performance of a contract concluded in the interest of the data subject between the controller and another natural or legal person;
(d) the transfer is necessary for important reasons of public interest;
(e) the transfer is necessary for the establishment, exercise or defence of legal claims;
(f) the transfer is necessary in order to protect the vital interests of the data subject or of other persons, where the data subject is physically or legally incapable of giving consent;
(g) the transfer is made from a register which according to Union or Member State law is intended to provide information to the public and which is open to consultation either by the public in general or by any person who can demonstrate a legitimate interest, but only to the extent that the conditions laid down by Union or Member State law for consultation are fulfilled in the particular case.

Key facts:

- A transfer may take place without specific authorisation where the Commission has decided that the third country, territory, sector or international organisation ensures an adequate level of protection.
- Without an adequacy decision, a transfer is allowed only if the controller or processor provides appropriate safeguards and enforceable data subject rights and effective legal remedies are available.
- Appropriate safeguards include, without authorisation from a supervisory authority, binding corporate rules, standard data protection clauses adopted or approved by the Commission, legally binding instruments between public authorities, and approved codes of conduct or certification mechanisms with binding commitments of the recipient.
- Without adequacy or safeguards, a transfer is allowed only under a derogation: explicit informed consent, necessity for a contract with or in the interest of the data subject, important reasons of public interest, legal claims, vital interests where the data subject cannot consent, or transfer from a public register.

Reference answer: A transfer is allowed where the Commission has adopted an adequacy decision for that country, territory, sector or organisation. Otherwise the company must provide appropriate safeguards, such as binding corporate rules or standard data protection clauses, with enforceable rights and effective remedies for data subjects. Failing both, only a derogation applies: explicit informed consent, necessity for a contract, important public interest, legal claims, vital interests, or a public register.

## q13

Question: Does a medical device manufacturer need someone on staff whose job is to make sure the company follows the rules?

Passages:

MDR Article 15 Person responsible for regulatory compliance, paragraph 1: Manufacturers shall have available within their organisation at least one person responsible for regulatory compliance who possesses the requisite expertise in the field of medical devices. The requisite expertise shall be demonstrated by either of the following qualifications:
(a) a diploma, certificate or other evidence of formal qualification, awarded on completion of a university degree or of a course of study recognised as equivalent by the Member State concerned, in law, medicine, pharmacy, engineering or another relevant scientific discipline, and at least one year of professional experience in regulatory affairs or in quality management systems relating to medical devices;
(b) four years of professional experience in regulatory affairs or in quality management systems relating to medical devices.
Without prejudice to national provisions regarding professional qualifications, manufacturers of custom-made devices may demonstrate the requisite expertise referred to in the first subparagraph by having at least two years of professional experience within a relevant field of manufacturing.

MDR Article 15 Person responsible for regulatory compliance, paragraph 2: Micro and small enterprises within the meaning of Commission Recommendation 2003/361/EC shall not be required to have the person responsible for regulatory compliance within their organisation but shall have such person permanently and continuously at their disposal.

Key facts:

- Manufacturers must have within their organisation at least one person responsible for regulatory compliance who has the requisite expertise in medical devices.
- Micro and small enterprises need not have that person within their organisation but must have one permanently and continuously at their disposal.

Reference answer: Yes. Manufacturers must have within their organisation at least one person responsible for regulatory compliance with the requisite expertise in medical devices. Micro and small enterprises need not employ that person but must have one permanently and continuously at their disposal.

## d36

Question: Under the General Product Safety Regulation, how quickly must an online marketplace act on an authority's order to remove a dangerous product?

NOT COVERED

Reason: Regulation (EU) 2023/988 (General Product Safety Regulation), which is not indexed, sets the time within which providers of online marketplaces must act on such orders. It is named only in AI Act recital 166, as a safety net for AI products; the one 'online marketplace' hit (AI Act recital 16) concerns filters used on marketplaces, not removal orders.

## q37

Question: What does California's privacy law say about selling personal data?

NOT COVERED

Reason: The California Consumer Privacy Act (California Civil Code section 1798.100 and following), a US state law, which is not indexed. The GDPR, the nearest act, covers transfers to third countries (Chapter V) and its own territorial scope (Article 3) but says nothing about the content of foreign law.

# Part 3 of 3

You are checking a test set for a question-answering system about three EU acts: the AI Act (Regulation (EU)
2024/1689), the GDPR (Regulation (EU) 2016/679) and the Medical Device Regulation (Regulation (EU) 2017/745). Below
are 10 items. An answerable item has a question, the passages the answer is based on, the key facts and a reference
answer. An item marked NOT COVERED has a question and the reason why the three acts do not answer it.
For each item write one line: the item id, then OK or PROBLEM, then one sentence.
- Answerable item: PROBLEM if the reference answer says something the passages do not say, leaves out a condition
  or exception from the passages that the question needs, or does not answer the question as asked.
- NOT COVERED item: PROBLEM if you know a provision of one of the three acts that answers the question; name it.
Do not rewrite the answers.

## d30

Question: After a serious incident with an implant, the manufacturer investigates it using patients' health data. What must it do under the MDR, and which GDPR exception allows processing health data for device safety?

Passages:

MDR Article 89 Analysis of serious incidents and field safety corrective actions, paragraph 1: Following the reporting of a serious incident pursuant to Article 87(1), the manufacturer shall, without delay, perform the necessary investigations in relation to the serious incident and the devices concerned. This shall include a risk assessment of the incident and field safety corrective action taking into account criteria as referred to in paragraph 3 of this Article as appropriate.
The manufacturer shall co-operate with the competent authorities and where relevant with the notified body concerned during the investigations referred to in the first subparagraph and shall not perform any investigation which involves altering the device or a sample of the batch concerned in a way which may affect any subsequent evaluation of the causes of the incident, prior to informing the competent authorities of such action.

GDPR Article 9 Processing of special categories of personal data, paragraph 2: (i) processing is necessary for reasons of public interest in the area of public health, such as protecting against serious cross-border threats to health or ensuring high standards of quality and safety of health care and of medicinal products or medical devices, on the basis of Union or Member State law which provides for suitable and specific measures to safeguard the rights and freedoms of the data subject, in particular professional secrecy;
(j) processing is necessary for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) based on Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject.

Key facts:

- Following the reporting of a serious incident, the manufacturer must without delay perform the necessary investigations into the incident and the devices concerned, including a risk assessment of the incident and of the field safety corrective action.
- The manufacturer must cooperate with the competent authorities and, where relevant, the notified body, and must not perform any investigation that alters the device or a sample of the batch in a way that may affect the evaluation of the causes before informing the competent authorities.
- The prohibition on processing health data does not apply where processing is necessary for reasons of public interest in the area of public health, such as ensuring high standards of quality and safety of medical devices, on the basis of Union or Member State law that provides suitable and specific measures to safeguard the data subjects' rights, in particular professional secrecy.

Reference answer: Under the MDR, the manufacturer must investigate the serious incident and the devices concerned without delay, including a risk assessment of the incident and of any field safety corrective action, and must cooperate with the competent authorities and, where relevant, the notified body. It must not alter the device or a sample of the batch in a way that could affect the evaluation of the causes before informing the authorities. Under the GDPR, health data may be processed where this is necessary for reasons of public interest in public health, such as ensuring high standards of quality and safety of medical devices, on the basis of Union or Member State law with suitable and specific safeguards, in particular professional secrecy.

## r14

Question: When would the proposed AI Liability Directive presume that a defendant was at fault?

NOT COVERED

Reason: The proposed AI Liability Directive (COM(2022) 496) is a Commission proposal, not adopted law, and is not in the corpus. The Product Liability Directive 85/374/EEC is only named in AI Act recital 9 and MDR Article 10(16).

## q77

Question: Does an AI system that is a medical device go through one conformity assessment or two?

Passages:

AIA Article 43 Conformity assessment, paragraph 3: For high-risk AI systems covered by the Union harmonisation legislation listed in Section A of Annex I, the provider shall follow the relevant conformity assessment procedure as required under those legal acts. The requirements set out in Section 2 of this Chapter shall apply to those high-risk AI systems and shall be part of that assessment. Points 4.3., 4.4., 4.5. and the fifth paragraph of point 4.6 of Annex VII shall also apply.
For the purposes of that assessment, notified bodies which have been notified under those legal acts shall be entitled to control the conformity of the high-risk AI systems with the requirements set out in Section 2, provided that the compliance of those notified bodies with requirements laid down in Article 31(4), (5), (10) and (11) has been assessed in the context of the notification procedure under those legal acts.
Where a legal act listed in Section A of Annex I enables the product manufacturer to opt out from a third-party conformity assessment, provided that that manufacturer has applied all harmonised standards covering all the relevant requirements, that manufacturer may use that option only if it has also applied harmonised standards or, where applicable, common specifications referred to in Article 41, covering all requirements set out in Section 2 of this Chapter.

MDR Article 52 Conformity assessment procedures, paragraph 1: Prior to placing a device on the market, manufacturers shall undertake an assessment of the conformity of that device, in accordance with the applicable conformity assessment procedures set out in Annexes IX to XI.

Key facts:

- For high-risk AI systems covered by the legislation in Section A of Annex I, such as the MDR, the provider follows the conformity assessment procedure required under that legislation, and the AI Act requirements of Chapter III Section 2 are part of that assessment.
- Notified bodies notified under that legislation may check the AI Act requirements, provided their compliance with Article 31(4), (5), (10) and (11) was assessed in their notification.
- Under the MDR, the manufacturer must carry out a conformity assessment according to the procedures of Annexes IX to XI before placing the device on the market.

Reference answer: One. Under Article 43(3) of the AI Act the provider follows the MDR conformity assessment procedure (Annexes IX to XI, required before placing the device on the market), and the AI Act requirements are assessed as part of it. The MDR notified body may check the AI requirements if its compliance with Article 31(4), (5), (10) and (11) of the AI Act was assessed in its notification.

## d39

Question: What is the minimum number of people needed to test a high-risk AI system in real-world conditions?

NOT COVERED

Reason: The AI Act sets conditions for testing in real-world conditions (Articles 60 and 61: testing plan, registration, duration, informed consent) but no number of test subjects, and no other source sets one. The 'participants' hits concern sandboxes, standardisation and codes of practice.

## d17

Question: How long do I have to tell a person I have their data if I did not get it from them directly?

Passages:

GDPR Article 14 Information to be provided where personal data have not been obtained from the data subject, paragraph 3: The controller shall provide the information referred to in paragraphs 1 and 2:
(a) within a reasonable period after obtaining the personal data, but at the latest within one month, having regard to the specific circumstances in which the personal data are processed;
(b) if the personal data are to be used for communication with the data subject, at the latest at the time of the first communication to that data subject; or
(c) if a disclosure to another recipient is envisaged, at the latest when the personal data are first disclosed.

Key facts:

- The controller must provide the information within a reasonable period after obtaining the personal data, at the latest within one month, having regard to the specific circumstances of the processing.
- If the data are to be used to communicate with the data subject, the information must be given at the latest at the first communication.
- If a disclosure to another recipient is envisaged, the information must be given at the latest when the data are first disclosed.

Reference answer: Within a reasonable period after obtaining the data, and at the latest within one month, depending on the circumstances. If you use the data to communicate with the person, you must inform them at the latest at the first communication, and if you plan to disclose the data to another recipient, at the latest when they are first disclosed.

## d44

Question: Which notified body has issued the most certificates under the MDR?

NOT COVERED

Reason: The MDR regulates notified bodies and the certificates they issue (Articles 35 to 59 and Annexes VII and XII), but no act names notified bodies or gives certificate counts; that information is in Eudamed and in Commission figures. The 'market share' hit is AI Act Article 99(7) on fines.

## q17

Question: What do companies that offer general-purpose AI, like large language models, have to do, and what more is required for the most powerful ones?

Passages:

AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 1: Providers of general-purpose AI models shall:
(a) draw up and keep up-to-date the technical documentation of the model, including its training and testing process and the results of its evaluation, which shall contain, at a minimum, the information set out in Annex XI for the purpose of providing it, upon request, to the AI Office and the national competent authorities;
(b) draw up, keep up-to-date and make available information and documentation to providers of AI systems who intend to integrate the general-purpose AI model into their AI systems. Without prejudice to the need to observe and protect intellectual property rights and confidential business information or trade secrets in accordance with Union and national law, the information and documentation shall:
(i) enable providers of AI systems to have a good understanding of the capabilities and limitations of the general-purpose AI model and to comply with their obligations pursuant to this Regulation; and
(ii) contain, at a minimum, the elements set out in Annex XII;
(c) put in place a policy to comply with Union law on copyright and related rights, and in particular to identify and comply with, including through state-of-the-art technologies, a reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790;
(d) draw up and make publicly available a sufficiently detailed summary about the content used for training of the general-purpose AI model, according to a template provided by the AI Office.

AIA Article 55 Obligations of providers of general-purpose AI models with systemic risk, paragraph 1: In addition to the obligations listed in Articles 53 and 54, providers of general-purpose AI models with systemic risk shall:
(a) perform model evaluation in accordance with standardised protocols and tools reflecting the state of the art, including conducting and documenting adversarial testing of the model with a view to identifying and mitigating systemic risks;
(b) assess and mitigate possible systemic risks at Union level, including their sources, that may stem from the development, the placing on the market, or the use of general-purpose AI models with systemic risk;
(c) keep track of, document, and report, without undue delay, to the AI Office and, as appropriate, to national competent authorities, relevant information about serious incidents and possible corrective measures to address them;
(d) ensure an adequate level of cybersecurity protection for the general-purpose AI model with systemic risk and the physical infrastructure of the model.

Key facts:

- Providers of general-purpose AI models must draw up and keep up to date technical documentation of the model, including training, testing and evaluation results, for the AI Office and national authorities.
- They must draw up, keep up to date and make available information and documentation to providers who integrate the model into their AI systems.
- They must put in place a policy to comply with Union copyright law, including identifying and respecting reservations of rights under Article 4(3) of Directive (EU) 2019/790.
- They must publish a sufficiently detailed summary of the content used for training, using the AI Office template.
- Providers of models with systemic risk must also evaluate the model with state-of-the-art protocols and tools, including adversarial testing.
- They must assess and mitigate possible systemic risks at Union level.
- They must track, document and report serious incidents and possible corrective measures to the AI Office without undue delay.
- They must ensure an adequate level of cybersecurity for the model and its physical infrastructure.

Reference answer: Providers of general-purpose AI models must keep technical documentation for the AI Office and authorities, give information and documentation to providers who integrate the model, have a policy to comply with EU copyright law including text-and-data-mining opt-outs, and publish a summary of the training content. Providers of models with systemic risk must also evaluate the model including adversarial testing, assess and mitigate systemic risks at Union level, report serious incidents to the AI Office without undue delay, and ensure adequate cybersecurity for the model and its infrastructure.

## r09

Question: How long is an EU-type examination certificate issued under the Radio Equipment Directive valid?

NOT COVERED

Reason: The Radio Equipment Directive 2014/53/EU, which governs its EU-type examination certificates, is not indexed; AI Act Annex I and recital 50 only list it. MDR Article 56(2) and the 'type-examination' hits (MDR Annexes VII, X and XI) concern certificates under the MDR, not under the Radio Equipment Directive.

## q25

Question: An algorithm turned down my loan application. What rights do I have under the GDPR and the AI Act?

Passages:

GDPR Article 22 Automated individual decision-making, including profiling, paragraph 1: The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her.

GDPR Article 22 Automated individual decision-making, including profiling, paragraph 2: Paragraph 1 shall not apply if the decision:
(a) is necessary for entering into, or performance of, a contract between the data subject and a data controller;
(b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or
(c) is based on the data subject's explicit consent.

GDPR Article 22 Automated individual decision-making, including profiling, paragraph 3: In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision.

GDPR Article 15 Right of access by the data subject, paragraph 1: The data subject shall have the right to obtain from the controller confirmation as to whether or not personal data concerning him or her are being processed, and, where that is the case, access to the personal data and the following information:
(a) the purposes of the processing;
(b) the categories of personal data concerned;
(c) the recipients or categories of recipient to whom the personal data have been or will be disclosed, in particular recipients in third countries or international organisations;
(d) where possible, the envisaged period for which the personal data will be stored, or, if not possible, the criteria used to determine that period;
(e) the existence of the right to request from the controller rectification or erasure of personal data or restriction of processing of personal data concerning the data subject or to object to such processing;
(f) the right to lodge a complaint with a supervisory authority;
(g) where the personal data are not collected from the data subject, any available information as to their source;
(h) the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.

AIA Article 86 Right to explanation of individual decision-making, paragraph 1: Any affected person subject to a decision which is taken by the deployer on the basis of the output from a high-risk AI system listed in Annex III, with the exception of systems listed under point 2 thereof, and which produces legal effects or similarly significantly affects that person in a way that they consider to have an adverse impact on their health, safety or fundamental rights shall have the right to obtain from the deployer clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken.

AIA Annex III High-risk AI systems referred to in Article 6(2): (a) AI systems intended to be used by public authorities or on behalf of public authorities to evaluate the eligibility of natural persons for essential public assistance benefits and services, including healthcare services, as well as to grant, reduce, revoke, or reclaim such benefits and services;
(b) AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score, with the exception of AI systems used for the purpose of detecting financial fraud;
(c) AI systems intended to be used for risk assessment and pricing in relation to natural persons in the case of life and health insurance;
(d) AI systems intended to evaluate and classify emergency calls by natural persons or to be used to dispatch, or to establish priority in the dispatching of, emergency first response services, including by police, firefighters and medical aid, as well as of emergency healthcare patient triage systems.
6. Law enforcement, in so far as their use is permitted under relevant Union or national law:
(a) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies in support of law enforcement authorities or on their behalf to assess the risk of a natural person becoming the victim of criminal offences;
(b) AI systems intended to be used by or on behalf of law enforcement authorities or by Union institutions, bodies, offices or agencies in support of law enforcement authorities as polygraphs or similar tools;
(c) AI systems intended to be used by or on behalf of law enforcement authorities, or by Union institutions, bodies, offices or agencies, in support of law enforcement authorities to evaluate the reliability of evidence in the course of the investigation or prosecution of criminal offences;
(d) AI systems intended to be used by law enforcement authorities or on their behalf or by Union institutions, bodies, offices or agencies in support of law enforcement authorities for assessing the risk of a natural person offending or re-offending not solely on the basis of the profiling of natural persons as referred to in Article 3(4) of Directive (EU) 2016/680, or to assess personality traits and characteristics or past criminal behaviour of natural persons or groups;

Key facts:

- Under the GDPR you have the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects or similarly significantly affects you.
- That right does not apply where the decision is necessary for entering into or performing a contract with the controller, is authorised by law with suitable safeguards, or is based on your explicit consent.
- Where the decision is based on a contract or on explicit consent, the controller must at least give you the right to obtain human intervention, to express your point of view and to contest the decision.
- Through the right of access you can obtain the existence of automated decision-making and meaningful information about the logic involved and its significance and envisaged consequences for you.
- AI systems used to evaluate the creditworthiness of natural persons or establish their credit score are high-risk AI systems listed in Annex III (point 5(b)).
- Under the AI Act, a person affected by a decision based on the output of an Annex III high-risk AI system that produces legal effects or similarly significantly affects them has the right to obtain from the deployer clear and meaningful explanations of the role of the AI system and the main elements of the decision.

Reference answer: Under the GDPR you have the right not to be subject to a solely automated decision with legal or similarly significant effects, unless it is necessary for a contract, authorised by law or based on your explicit consent; in the contract and consent cases you can at least obtain human intervention, express your view and contest the decision, and your right of access covers meaningful information about the logic involved and its consequences. Credit scoring is a high-risk AI system under Annex III point 5(b), so under Article 86 of the AI Act you can ask the lender for clear and meaningful explanations of the AI system's role and the main elements of the decision.

## d15

Question: How many days after approving rules for law-enforcement facial recognition does a country have to inform the EU Commission?

Passages:

AIA Article 5 Prohibited AI practices, paragraph 5: A Member State may decide to provide for the possibility to fully or partially authorise the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement within the limits and under the conditions listed in paragraph 1, first subparagraph, point (h), and paragraphs 2 and 3. Member States concerned shall lay down in their national law the necessary detailed rules for the request, issuance and exercise of, as well as supervision and reporting relating to, the authorisations referred to in paragraph 3. Those rules shall also specify in respect of which of the objectives listed in paragraph 1, first subparagraph, point (h), including which of the criminal offences referred to in point (h)(iii) thereof, the competent authorities may be authorised to use those systems for the purposes of law enforcement. Member States shall notify those rules to the Commission at the latest 30 days following the adoption thereof. Member States may introduce, in accordance with Union law, more restrictive laws on the use of remote biometric identification systems.

Key facts:

- A Member State that allows the use of real-time remote biometric identification in publicly accessible spaces for law enforcement must notify its detailed national rules to the Commission at the latest 30 days after adopting them.

Reference answer: At the latest 30 days after adopting its national rules on real-time remote biometric identification for law enforcement, the Member State must notify them to the Commission.
