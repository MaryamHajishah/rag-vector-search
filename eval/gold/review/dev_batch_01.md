# Gold review: dev_batch_01 (22 questions)

Written by `python eval/gold/migrate.py draft`. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `dev_batch_01.answers.jsonl`, one JSON object per line. The candidate units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the chunks that have
the pattern at the start of a word, ignoring case.

## q01

**Question:** Which uses of AI does the AI Act ban completely?

- v2 note: AIA Art. 5(1)(a)-(h): the list of banned practices
- expected articles (v2): AIA:art:5
- suggested type: `direct_fact`
- regulations: AIA

**Candidate units (9)**

`AIA:art:5:1:p1`

> AIA Article 5 Prohibited AI practices, paragraph 1: The following AI practices shall be prohibited:
> (a) the placing on the market, the putting into service or the use of an AI system that deploys subliminal techniques beyond a person’s consciousness or purposefully manipulative or deceptive techniques, with the objective, or the effect of materially distorting the behaviour of a person or a group of persons by appreciably impairing their ability to make an informed decision, thereby causing them to take a decision that they would not have otherwise taken in a manner that causes or is reasonably likely to cause that person, another person or group of persons significant harm;
> (b) the placing on the market, the putting into service or the use of an AI system that exploits any of the vulnerabilities of a natural person or a specific group of persons due to their age, disability or a specific social or economic situation, with the objective, or the effect, of materially distorting the behaviour of that person or a person belonging to that group in a manner that causes or is reasonably likely to cause that person or another person significant harm;
> (c) the placing on the market, the putting into service or the use of AI systems for the evaluation or classification of natural persons or groups of persons over a certain period of time based on their social behaviour or known, inferred or predicted personal or personality characteristics, with the social score leading to either or both of the following:
> (i) detrimental or unfavourable treatment of certain natural persons or groups of persons in social contexts that are unrelated to the contexts in which the data was originally generated or collected;
> (ii) detrimental or unfavourable treatment of certain natural persons or groups of persons that is unjustified or disproportionate to their social behaviour or its gravity;
> (d) the placing on the market, the putting into service for this specific purpose, or the use of an AI system for making risk assessments of natural persons in order to assess or predict the risk of a natural person committing a criminal offence, based solely on the profiling of a natural person or on assessing their personality traits and characteristics; this prohibition shall not apply to AI systems used to support the human assessment of the involvement of a person in a criminal activity, which is already based on objective and verifiable facts directly linked to a criminal activity;

`AIA:art:5:1:p2`

> AIA Article 5 Prohibited AI practices, paragraph 1: (e) the placing on the market, the putting into service for this specific purpose, or the use of AI systems that create or expand facial recognition databases through the untargeted scraping of facial images from the internet or CCTV footage;
> (f) the placing on the market, the putting into service for this specific purpose, or the use of AI systems to infer emotions of a natural person in the areas of workplace and education institutions, except where the use of the AI system is intended to be put in place or into the market for medical or safety reasons;
> (g) the placing on the market, the putting into service for this specific purpose, or the use of biometric categorisation systems that categorise individually natural persons based on their biometric data to deduce or infer their race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation; this prohibition does not cover any labelling or filtering of lawfully acquired biometric datasets, such as images, based on biometric data or categorizing of biometric data in the area of law enforcement;
> (h) the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement, unless and in so far as such use is strictly necessary for one of the following objectives:
> (i) the targeted search for specific victims of abduction, trafficking in human beings or sexual exploitation of human beings, as well as the search for missing persons;
> (ii) the prevention of a specific, substantial and imminent threat to the life or physical safety of natural persons or a genuine and present or genuine and foreseeable threat of a terrorist attack;
> (iii) the localisation or identification of a person suspected of having committed a criminal offence, for the purpose of conducting a criminal investigation or prosecution or executing a criminal penalty for offences referred to in Annex II and punishable in the Member State concerned by a custodial sentence or a detention order for a maximum period of at least four years.
> Point (h) of the first subparagraph is without prejudice to Article 9 of Regulation (EU) 2016/679 for the processing of biometric data for purposes other than law enforcement.

`AIA:art:5:2`

> AIA Article 5 Prohibited AI practices, paragraph 2: The use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement for any of the objectives referred to in paragraph 1, first subparagraph, point (h), shall be deployed for the purposes set out in that point only to confirm the identity of the specifically targeted individual, and it shall take into account the following elements:
> (a) the nature of the situation giving rise to the possible use, in particular the seriousness, probability and scale of the harm that would be caused if the system were not used;
> (b) the consequences of the use of the system for the rights and freedoms of all persons concerned, in particular the seriousness, probability and scale of those consequences.
> In addition, the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement for any of the objectives referred to in paragraph 1, first subparagraph, point (h), of this Article shall comply with necessary and proportionate safeguards and conditions in relation to the use in accordance with the national law authorising the use thereof, in particular as regards the temporal, geographic and personal limitations. The use of the ‘real-time’ remote biometric identification system in publicly accessible spaces shall be authorised only if the law enforcement authority has completed a fundamental rights impact assessment as provided for in Article 27 and has registered the system in the EU database according to Article 49. However, in duly justified cases of urgency, the use of such systems may be commenced without the registration in the EU database, provided that such registration is completed without undue delay.

`AIA:art:5:3`

> AIA Article 5 Prohibited AI practices, paragraph 3: For the purposes of paragraph 1, first subparagraph, point (h) and paragraph 2, each use for the purposes of law enforcement of a ‘real-time’ remote biometric identification system in publicly accessible spaces shall be subject to a prior authorisation granted by a judicial authority or an independent administrative authority whose decision is binding of the Member State in which the use is to take place, issued upon a reasoned request and in accordance with the detailed rules of national law referred to in paragraph 5. However, in a duly justified situation of urgency, the use of such system may be commenced without an authorisation provided that such authorisation is requested without undue delay, at the latest within 24 hours. If such authorisation is rejected, the use shall be stopped with immediate effect and all the data, as well as the results and outputs of that use shall be immediately discarded and deleted.
> The competent judicial authority or an independent administrative authority whose decision is binding shall grant the authorisation only where it is satisfied, on the basis of objective evidence or clear indications presented to it, that the use of the ‘real-time’ remote biometric identification system concerned is necessary for, and proportionate to, achieving one of the objectives specified in paragraph 1, first subparagraph, point (h), as identified in the request and, in particular, remains limited to what is strictly necessary concerning the period of time as well as the geographic and personal scope. In deciding on the request, that authority shall take into account the elements referred to in paragraph 2. No decision that produces an adverse legal effect on a person may be taken based solely on the output of the ‘real-time’ remote biometric identification system.

`AIA:art:5:4`

> AIA Article 5 Prohibited AI practices, paragraph 4: Without prejudice to paragraph 3, each use of a ‘real-time’ remote biometric identification system in publicly accessible spaces for law enforcement purposes shall be notified to the relevant market surveillance authority and the national data protection authority in accordance with the national rules referred to in paragraph 5. The notification shall, as a minimum, contain the information specified under paragraph 6 and shall not include sensitive operational data.

`AIA:art:5:5`

> AIA Article 5 Prohibited AI practices, paragraph 5: A Member State may decide to provide for the possibility to fully or partially authorise the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for the purposes of law enforcement within the limits and under the conditions listed in paragraph 1, first subparagraph, point (h), and paragraphs 2 and 3. Member States concerned shall lay down in their national law the necessary detailed rules for the request, issuance and exercise of, as well as supervision and reporting relating to, the authorisations referred to in paragraph 3. Those rules shall also specify in respect of which of the objectives listed in paragraph 1, first subparagraph, point (h), including which of the criminal offences referred to in point (h)(iii) thereof, the competent authorities may be authorised to use those systems for the purposes of law enforcement. Member States shall notify those rules to the Commission at the latest 30 days following the adoption thereof. Member States may introduce, in accordance with Union law, more restrictive laws on the use of remote biometric identification systems.

`AIA:art:5:6`

> AIA Article 5 Prohibited AI practices, paragraph 6: National market surveillance authorities and the national data protection authorities of Member States that have been notified of the use of ‘real-time’ remote biometric identification systems in publicly accessible spaces for law enforcement purposes pursuant to paragraph 4 shall submit to the Commission annual reports on such use. For that purpose, the Commission shall provide Member States and national market surveillance and data protection authorities with a template, including information on the number of the decisions taken by competent judicial authorities or an independent administrative authority whose decision is binding upon requests for authorisations in accordance with paragraph 3 and their result.

`AIA:art:5:7`

> AIA Article 5 Prohibited AI practices, paragraph 7: The Commission shall publish annual reports on the use of real-time remote biometric identification systems in publicly accessible spaces for law enforcement purposes, based on aggregated data in Member States on the basis of the annual reports referred to in paragraph 6. Those annual reports shall not include sensitive operational data of the related law enforcement activities.

`AIA:art:5:8`

> AIA Article 5 Prohibited AI practices, paragraph 8: This Article shall not affect the prohibitions that apply where an AI practice infringes other Union law.

**Answer**

```json
{"id": "q01", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q03

**Question:** What is the highest fine a company can get for using a banned AI practice?

- v2 note: AIA Art. 99(3): up to EUR 35 000 000 or 7 % of total worldwide annual turnover, whichever is higher
- expected articles (v2): AIA:art:99
- suggested type: `number_deadline_amount`
- regulations: AIA

**Candidate units (11)**

`AIA:art:99:1`

> AIA Article 99 Penalties, paragraph 1: In accordance with the terms and conditions laid down in this Regulation, Member States shall lay down the rules on penalties and other enforcement measures, which may also include warnings and non-monetary measures, applicable to infringements of this Regulation by operators, and shall take all measures necessary to ensure that they are properly and effectively implemented, thereby taking into account the guidelines issued by the Commission pursuant to Article 96. The penalties provided for shall be effective, proportionate and dissuasive. They shall take into account the interests of SMEs, including start-ups, and their economic viability.

`AIA:art:99:2`

> AIA Article 99 Penalties, paragraph 2: The Member States shall, without delay and at the latest by the date of entry into application, notify the Commission of the rules on penalties and of other enforcement measures referred to in paragraph 1, and shall notify it, without delay, of any subsequent amendment to them.

`AIA:art:99:3`

> AIA Article 99 Penalties, paragraph 3: Non-compliance with the prohibition of the AI practices referred to in Article 5 shall be subject to administrative fines of up to EUR 35 000 000 or, if the offender is an undertaking, up to 7 % of its total worldwide annual turnover for the preceding financial year, whichever is higher.

`AIA:art:99:4`

> AIA Article 99 Penalties, paragraph 4: Non-compliance with any of the following provisions related to operators or notified bodies, other than those laid down in Articles 5, shall be subject to administrative fines of up to EUR 15 000 000 or, if the offender is an undertaking, up to 3 % of its total worldwide annual turnover for the preceding financial year, whichever is higher:
> (a) obligations of providers pursuant to Article 16;
> (b) obligations of authorised representatives pursuant to Article 22;
> (c) obligations of importers pursuant to Article 23;
> (d) obligations of distributors pursuant to Article 24;
> (e) obligations of deployers pursuant to Article 26;
> (f) requirements and obligations of notified bodies pursuant to Article 31, Article 33(1), (3) and (4) or Article 34;
> (g) transparency obligations for providers and deployers pursuant to Article 50.

`AIA:art:99:5`

> AIA Article 99 Penalties, paragraph 5: The supply of incorrect, incomplete or misleading information to notified bodies or national competent authorities in reply to a request shall be subject to administrative fines of up to EUR 7 500 000 or, if the offender is an undertaking, up to 1 % of its total worldwide annual turnover for the preceding financial year, whichever is higher.

`AIA:art:99:6`

> AIA Article 99 Penalties, paragraph 6: In the case of SMEs, including start-ups, each fine referred to in this Article shall be up to the percentages or amount referred to in paragraphs 3, 4 and 5, whichever thereof is lower.

`AIA:art:99:7`

> AIA Article 99 Penalties, paragraph 7: When deciding whether to impose an administrative fine and when deciding on the amount of the administrative fine in each individual case, all relevant circumstances of the specific situation shall be taken into account and, as appropriate, regard shall be given to the following:
> (a) the nature, gravity and duration of the infringement and of its consequences, taking into account the purpose of the AI system, as well as, where appropriate, the number of affected persons and the level of damage suffered by them;
> (b) whether administrative fines have already been applied by other market surveillance authorities to the same operator for the same infringement;
> (c) whether administrative fines have already been applied by other authorities to the same operator for infringements of other Union or national law, when such infringements result from the same activity or omission constituting a relevant infringement of this Regulation;
> (d) the size, the annual turnover and market share of the operator committing the infringement;
> (e) any other aggravating or mitigating factor applicable to the circumstances of the case, such as financial benefits gained, or losses avoided, directly or indirectly, from the infringement;
> (f) the degree of cooperation with the national competent authorities, in order to remedy the infringement and mitigate the possible adverse effects of the infringement;
> (g) the degree of responsibility of the operator taking into account the technical and organisational measures implemented by it;
> (h) the manner in which the infringement became known to the national competent authorities, in particular whether, and if so to what extent, the operator notified the infringement;
> (i) the intentional or negligent character of the infringement;
> (j) any action taken by the operator to mitigate the harm suffered by the affected persons.

`AIA:art:99:8`

> AIA Article 99 Penalties, paragraph 8: Each Member State shall lay down rules on to what extent administrative fines may be imposed on public authorities and bodies established in that Member State.

`AIA:art:99:9`

> AIA Article 99 Penalties, paragraph 9: Depending on the legal system of the Member States, the rules on administrative fines may be applied in such a manner that the fines are imposed by competent national courts or by other bodies, as applicable in those Member States. The application of such rules in those Member States shall have an equivalent effect.

`AIA:art:99:10`

> AIA Article 99 Penalties, paragraph 10: The exercise of powers under this Article shall be subject to appropriate procedural safeguards in accordance with Union and national law, including effective judicial remedies and due process.

`AIA:art:99:11`

> AIA Article 99 Penalties, paragraph 11: Member States shall, on an annual basis, report to the Commission about the administrative fines they have issued during that year, in accordance with this Article, and about any related litigation or judicial proceedings.

**Answer**

```json
{"id": "q03", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q05

**Question:** From what date do most rules of the AI Act apply?

- v2 note: AIA Art. 113: applies from 2 August 2026; points (a)-(c) give earlier and later dates for some chapters
- expected articles (v2): AIA:art:113
- suggested type: `number_deadline_amount`
- regulations: AIA

**Candidate units (1)**

`AIA:art:113`

> AIA Article 113 Entry into force and application: This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union.
> It shall apply from 2 August 2026.
> However:
> (a) Chapters I and II shall apply from 2 February 2025;
> (b) Chapter III Section 4, Chapter V, Chapter VII and Chapter XII and Article 78 shall apply from 2 August 2025, with the exception of Article 101;
> (c) Article 6(1) and the corresponding obligations in this Regulation shall apply from 2 August 2027.

**Answer**

```json
{"id": "q05", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q07

**Question:** Can I make a company delete all the personal data it has about me?

- v2 note: GDPR Art. 17(1): grounds for erasure; Art. 17(3): exceptions
- expected articles (v2): GDPR:art:17
- suggested type: `condition_or_exception`
- regulations: GDPR

**Candidate units (3)**

`GDPR:art:17:1`

> GDPR Article 17 Right to erasure (‘right to be forgotten’), paragraph 1: The data subject shall have the right to obtain from the controller the erasure of personal data concerning him or her without undue delay and the controller shall have the obligation to erase personal data without undue delay where one of the following grounds applies:
> (a) the personal data are no longer necessary in relation to the purposes for which they were collected or otherwise processed;
> (b) the data subject withdraws consent on which the processing is based according to point (a) of Article 6(1), or point (a) of Article 9(2), and where there is no other legal ground for the processing;
> (c) the data subject objects to the processing pursuant to Article 21(1) and there are no overriding legitimate grounds for the processing, or the data subject objects to the processing pursuant to Article 21(2);
> (d) the personal data have been unlawfully processed;
> (e) the personal data have to be erased for compliance with a legal obligation in Union or Member State law to which the controller is subject;
> (f) the personal data have been collected in relation to the offer of information society services referred to in Article 8(1).

`GDPR:art:17:2`

> GDPR Article 17 Right to erasure (‘right to be forgotten’), paragraph 2: Where the controller has made the personal data public and is obliged pursuant to paragraph 1 to erase the personal data, the controller, taking account of available technology and the cost of implementation, shall take reasonable steps, including technical measures, to inform controllers which are processing the personal data that the data subject has requested the erasure by such controllers of any links to, or copy or replication of, those personal data.

`GDPR:art:17:3`

> GDPR Article 17 Right to erasure (‘right to be forgotten’), paragraph 3: Paragraphs 1 and 2 shall not apply to the extent that processing is necessary:
> (a) for exercising the right of freedom of expression and information;
> (b) for compliance with a legal obligation which requires processing by Union or Member State law to which the controller is subject or for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller;
> (c) for reasons of public interest in the area of public health in accordance with points (h) and (i) of Article 9(2) as well as Article 9(3);
> (d) for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1) in so far as the right referred to in paragraph 1 is likely to render impossible or seriously impair the achievement of the objectives of that processing; or
> (e) for the establishment, exercise or defence of legal claims.

**Answer**

```json
{"id": "q07", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q09

**Question:** What is the maximum GDPR fine for a company?

- v2 note: GDPR Art. 83(5)-(6): up to EUR 20 000 000 or 4 % of worldwide annual turnover; Art. 83(4): EUR 10 000 000 or 2 %
- expected articles (v2): GDPR:art:83
- suggested type: `number_deadline_amount`
- regulations: GDPR

**Candidate units (9)**

`GDPR:art:83:1`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 1: Each supervisory authority shall ensure that the imposition of administrative fines pursuant to this Article in respect of infringements of this Regulation referred to in paragraphs 4, 5 and 6 shall in each individual case be effective, proportionate and dissuasive.

`GDPR:art:83:2`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 2: Administrative fines shall, depending on the circumstances of each individual case, be imposed in addition to, or instead of, measures referred to in points (a) to (h) and (j) of Article 58(2). When deciding whether to impose an administrative fine and deciding on the amount of the administrative fine in each individual case due regard shall be given to the following:
> (a) the nature, gravity and duration of the infringement taking into account the nature scope or purpose of the processing concerned as well as the number of data subjects affected and the level of damage suffered by them;
> (b) the intentional or negligent character of the infringement;
> (c) any action taken by the controller or processor to mitigate the damage suffered by data subjects;
> (d) the degree of responsibility of the controller or processor taking into account technical and organisational measures implemented by them pursuant to Articles 25 and 32;
> (e) any relevant previous infringements by the controller or processor;
> (f) the degree of cooperation with the supervisory authority, in order to remedy the infringement and mitigate the possible adverse effects of the infringement;
> (g) the categories of personal data affected by the infringement;
> (h) the manner in which the infringement became known to the supervisory authority, in particular whether, and if so to what extent, the controller or processor notified the infringement;
> (i) where measures referred to in Article 58(2) have previously been ordered against the controller or processor concerned with regard to the same subject-matter, compliance with those measures;
> (j) adherence to approved codes of conduct pursuant to Article 40 or approved certification mechanisms pursuant to Article 42; and
> (k) any other aggravating or mitigating factor applicable to the circumstances of the case, such as financial benefits gained, or losses avoided, directly or indirectly, from the infringement.

`GDPR:art:83:3`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 3: If a controller or processor intentionally or negligently, for the same or linked processing operations, infringes several provisions of this Regulation, the total amount of the administrative fine shall not exceed the amount specified for the gravest infringement.

`GDPR:art:83:4`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 4: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 10 000 000 EUR, or in the case of an undertaking, up to 2 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the obligations of the controller and the processor pursuant to Articles 8, 11, 25 to 39 and 42 and 43;
> (b) the obligations of the certification body pursuant to Articles 42 and 43;
> (c) the obligations of the monitoring body pursuant to Article 41(4).

`GDPR:art:83:5`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 5: Infringements of the following provisions shall, in accordance with paragraph 2, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher:
> (a) the basic principles for processing, including conditions for consent, pursuant to Articles 5, 6, 7 and 9;
> (b) the data subjects' rights pursuant to Articles 12 to 22;
> (c) the transfers of personal data to a recipient in a third country or an international organisation pursuant to Articles 44 to 49;
> (d) any obligations pursuant to Member State law adopted under Chapter IX;
> (e) non-compliance with an order or a temporary or definitive limitation on processing or the suspension of data flows by the supervisory authority pursuant to Article 58(2) or failure to provide access in violation of Article 58(1).

`GDPR:art:83:6`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 6: Non-compliance with an order by the supervisory authority as referred to in Article 58(2) shall, in accordance with paragraph 2 of this Article, be subject to administrative fines up to 20 000 000 EUR, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher.

`GDPR:art:83:7`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 7: Without prejudice to the corrective powers of supervisory authorities pursuant to Article 58(2), each Member State may lay down the rules on whether and to what extent administrative fines may be imposed on public authorities and bodies established in that Member State.

`GDPR:art:83:8`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 8: The exercise by the supervisory authority of its powers under this Article shall be subject to appropriate procedural safeguards in accordance with Union and Member State law, including effective judicial remedy and due process.

`GDPR:art:83:9`

> GDPR Article 83 General conditions for imposing administrative fines, paragraph 9: Where the legal system of the Member State does not provide for administrative fines, this Article may be applied in such a manner that the fine is initiated by the competent supervisory authority and imposed by competent national courts, while ensuring that those legal remedies are effective and have an equivalent effect to the administrative fines imposed by supervisory authorities. In any event, the fines imposed shall be effective, proportionate and dissuasive. Those Member States shall notify to the Commission the provisions of their laws which they adopt pursuant to this paragraph by 25 May 2018 and, without delay, any subsequent amendment law or amendment affecting them.

**Answer**

```json
{"id": "q09", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q11

**Question:** What risk classes are there for medical devices?

- v2 note: MDR Art. 51(1): classes I, IIa, IIb and III; the classification rules themselves are in Annex VIII
- expected articles (v2): MDR:art:51
- suggested type: `direct_fact`
- regulations: MDR

**Candidate units (6)**

`MDR:art:51:1`

> MDR Article 51 Classification of devices, paragraph 1: Devices shall be divided into classes I, IIa, IIb and III, taking into account the intended purpose of the devices and their inherent risks. Classification shall be carried out in accordance with Annex VIII.

`MDR:art:51:2`

> MDR Article 51 Classification of devices, paragraph 2: Any dispute between the manufacturer and the notified body concerned, arising from the application of Annex VIII, shall be referred for a decision to the competent authority of the Member State in which the manufacturer has its registered place of business. In cases where the manufacturer has no registered place of business in the Union and has not yet designated an authorised representative, the matter shall be referred to the competent authority of the Member State in which the authorised representative referred to in the last indent of point (b) of the second paragraph of Section 2.2 of Annex IX has its registered place of business. Where the notified body concerned is established in a Member State other than that of the manufacturer, the competent authority shall adopt its decision after consultation with the competent authority of the Member State that designated the notified body.
> The competent authority of the Member State in which the manufacturer has its registered place of business shall notify the MDCG and the Commission of its decision. The decision shall be made available upon request.

`MDR:art:51:3`

> MDR Article 51 Classification of devices, paragraph 3: At the request of a Member State the Commission shall after consulting the MDCG, decide, by means of implementing acts, on the following:
> (a) application of Annex VIII to a given device, or category or group of devices, with a view to determining the classification of such devices;
> (b) that a device, or category or group of devices, shall for reasons of public health based on new scientific evidence, or based on any information which becomes available in the course of the vigilance and market surveillance activities be reclassified, by way of derogation from Annex VIII.

`MDR:art:51:4`

> MDR Article 51 Classification of devices, paragraph 4: The Commission may also, on its own initiative and after consulting the MDCG, decide, by means of implementing acts, on the issues referred to in points (a) and (b) of paragraph 3.

`MDR:art:51:5`

> MDR Article 51 Classification of devices, paragraph 5: In order to ensure the uniform application of Annex VIII, and taking account of the relevant scientific opinions of the relevant scientific committees, the Commission may adopt implementing acts to the extent necessary to resolve issues of divergent interpretation and of practical application.

`MDR:art:51:6`

> MDR Article 51 Classification of devices, paragraph 6: The implementing acts referred to in paragraphs 3, 4 and 5 of this Article shall be adopted in accordance with the examination procedure referred to in Article 114(3).

**Answer**

```json
{"id": "q11", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q13

**Question:** Does a medical device manufacturer need someone on staff whose job is to make sure the company follows the rules?

- v2 note: MDR Art. 15(1): at least one such person, with the qualifications listed; Art. 15(2): micro and small enterprises may use an external person
- expected articles (v2): MDR:art:15
- suggested type: `condition_or_exception`
- regulations: MDR

**Candidate units (6)**

`MDR:art:15:1`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 1: Manufacturers shall have available within their organisation at least one person responsible for regulatory compliance who possesses the requisite expertise in the field of medical devices. The requisite expertise shall be demonstrated by either of the following qualifications:
> (a) a diploma, certificate or other evidence of formal qualification, awarded on completion of a university degree or of a course of study recognised as equivalent by the Member State concerned, in law, medicine, pharmacy, engineering or another relevant scientific discipline, and at least one year of professional experience in regulatory affairs or in quality management systems relating to medical devices;
> (b) four years of professional experience in regulatory affairs or in quality management systems relating to medical devices.
> Without prejudice to national provisions regarding professional qualifications, manufacturers of custom-made devices may demonstrate the requisite expertise referred to in the first subparagraph by having at least two years of professional experience within a relevant field of manufacturing.

`MDR:art:15:2`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 2: Micro and small enterprises within the meaning of Commission Recommendation 2003/361/EC shall not be required to have the person responsible for regulatory compliance within their organisation but shall have such person permanently and continuously at their disposal.

`MDR:art:15:3`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 3: The person responsible for regulatory compliance shall at least be responsible for ensuring that:
> (a) the conformity of the devices is appropriately checked, in accordance with the quality management system under which the devices are manufactured, before a device is released;
> (b) the technical documentation and the EU declaration of conformity are drawn up and kept up-to-date;
> (c) the post-market surveillance obligations are complied with in accordance with Article 10(10);
> (d) the reporting obligations referred to in Articles 87 to 91 are fulfilled;
> (e) in the case of investigational devices, the statement referred to in Section 4.1 of Chapter II of Annex XV is issued.

`MDR:art:15:4`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 4: If a number of persons are jointly responsible for regulatory compliance in accordance with paragraphs 1, 2 and 3, their respective areas of responsibility shall be stipulated in writing.

`MDR:art:15:5`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 5: The person responsible for regulatory compliance shall suffer no disadvantage within the manufacturer's organisation in relation to the proper fulfilment of his or her duties, regardless of whether or not they are employees of the organisation.

`MDR:art:15:6`

> MDR Article 15 Person responsible for regulatory compliance, paragraph 6: Authorised representatives shall have permanently and continuously at their disposal at least one person responsible for regulatory compliance who possesses the requisite expertise regarding the regulatory requirements for medical devices in the Union. The requisite expertise shall be demonstrated by either of the following qualifications:
> (a) a diploma, certificate or other evidence of formal qualification, awarded on completion of a university degree or of a course of study recognised as equivalent by the Member State concerned, in law, medicine, pharmacy, engineering or another relevant scientific discipline, and at least one year of professional experience in regulatory affairs or in quality management systems relating to medical devices;
> (b) four years of professional experience in regulatory affairs or in quality management systems relating to medical devices.

**Answer**

```json
{"id": "q13", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q15

**Question:** As an organisation using a high-risk AI system, what are my duties, and do I have to check how it could affect people's basic rights before I start using it?

- v2 note: AIA Art. 26: deployer obligations; Art. 27(1): fundamental rights impact assessment for public bodies, private entities providing public services, and Annex III points 5(b) and 5(c)
- expected articles (v2): AIA:art:26, AIA:art:27
- suggested type: `who_must_do_what`
- regulations: AIA

**Candidate units (18)**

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

`AIA:art:27:1`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 1: Prior to deploying a high-risk AI system referred to in Article 6(2), with the exception of high-risk AI systems intended to be used in the area listed in point 2 of Annex III, deployers that are bodies governed by public law, or are private entities providing public services, and deployers of high-risk AI systems referred to in points 5 (b) and (c) of Annex III, shall perform an assessment of the impact on fundamental rights that the use of such system may produce. For that purpose, deployers shall perform an assessment consisting of:
> (a) a description of the deployer’s processes in which the high-risk AI system will be used in line with its intended purpose;
> (b) a description of the period of time within which, and the frequency with which, each high-risk AI system is intended to be used;
> (c) the categories of natural persons and groups likely to be affected by its use in the specific context;
> (d) the specific risks of harm likely to have an impact on the categories of natural persons or groups of persons identified pursuant to point (c) of this paragraph, taking into account the information given by the provider pursuant to Article 13;
> (e) a description of the implementation of human oversight measures, according to the instructions for use;
> (f) the measures to be taken in the case of the materialisation of those risks, including the arrangements for internal governance and complaint mechanisms.

`AIA:art:27:2`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 2: The obligation laid down in paragraph 1 applies to the first use of the high-risk AI system. The deployer may, in similar cases, rely on previously conducted fundamental rights impact assessments or existing impact assessments carried out by provider. If, during the use of the high-risk AI system, the deployer considers that any of the elements listed in paragraph 1 has changed or is no longer up to date, the deployer shall take the necessary steps to update the information.

`AIA:art:27:3`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 3: Once the assessment referred to in paragraph 1 of this Article has been performed, the deployer shall notify the market surveillance authority of its results, submitting the filled-out template referred to in paragraph 5 of this Article as part of the notification. In the case referred to in Article 46(1), deployers may be exempt from that obligation to notify.

`AIA:art:27:4`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 4: If any of the obligations laid down in this Article is already met through the data protection impact assessment conducted pursuant to Article 35 of Regulation (EU) 2016/679 or Article 27 of Directive (EU) 2016/680, the fundamental rights impact assessment referred to in paragraph 1 of this Article shall complement that data protection impact assessment.

`AIA:art:27:5`

> AIA Article 27 Fundamental rights impact assessment for high-risk AI systems, paragraph 5: The AI Office shall develop a template for a questionnaire, including through an automated tool, to facilitate deployers in complying with their obligations under this Article in a simplified manner.

**Answer**

```json
{"id": "q15", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q17

**Question:** What do companies that offer general-purpose AI, like large language models, have to do, and what more is required for the most powerful ones?

- v2 note: AIA Art. 53(1): obligations for all GPAI providers; Art. 55(1): extra obligations for models with systemic risk (classified under Art. 51, not in expected)
- expected articles (v2): AIA:art:53, AIA:art:55
- suggested type: `who_must_do_what`
- regulations: AIA

**Candidate units (10)**

`AIA:art:53:1`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 1: Providers of general-purpose AI models shall:
> (a) draw up and keep up-to-date the technical documentation of the model, including its training and testing process and the results of its evaluation, which shall contain, at a minimum, the information set out in Annex XI for the purpose of providing it, upon request, to the AI Office and the national competent authorities;
> (b) draw up, keep up-to-date and make available information and documentation to providers of AI systems who intend to integrate the general-purpose AI model into their AI systems. Without prejudice to the need to observe and protect intellectual property rights and confidential business information or trade secrets in accordance with Union and national law, the information and documentation shall:
> (i) enable providers of AI systems to have a good understanding of the capabilities and limitations of the general-purpose AI model and to comply with their obligations pursuant to this Regulation; and
> (ii) contain, at a minimum, the elements set out in Annex XII;
> (c) put in place a policy to comply with Union law on copyright and related rights, and in particular to identify and comply with, including through state-of-the-art technologies, a reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790;
> (d) draw up and make publicly available a sufficiently detailed summary about the content used for training of the general-purpose AI model, according to a template provided by the AI Office.

`AIA:art:53:2`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 2: The obligations set out in paragraph 1, points (a) and (b), shall not apply to providers of AI models that are released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available. This exception shall not apply to general-purpose AI models with systemic risks.

`AIA:art:53:3`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 3: Providers of general-purpose AI models shall cooperate as necessary with the Commission and the national competent authorities in the exercise of their competences and powers pursuant to this Regulation.

`AIA:art:53:4`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 4: Providers of general-purpose AI models may rely on codes of practice within the meaning of Article 56 to demonstrate compliance with the obligations set out in paragraph 1 of this Article, until a harmonised standard is published. Compliance with European harmonised standards grants providers the presumption of conformity to the extent that those standards cover those obligations. Providers of general-purpose AI models who do not adhere to an approved code of practice or do not comply with a European harmonised standard shall demonstrate alternative adequate means of compliance for assessment by the Commission.

`AIA:art:53:5`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 5: For the purpose of facilitating compliance with Annex XI, in particular points 2 (d) and (e) thereof, the Commission is empowered to adopt delegated acts in accordance with Article 97 to detail measurement and calculation methodologies with a view to allowing for comparable and verifiable documentation.

`AIA:art:53:6`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 6: The Commission is empowered to adopt delegated acts in accordance with Article 97(2) to amend Annexes XI and XII in light of evolving technological developments.

`AIA:art:53:7`

> AIA Article 53 Obligations for providers of general-purpose AI models, paragraph 7: Any information or documentation obtained pursuant to this Article, including trade secrets, shall be treated in accordance with the confidentiality obligations set out in Article 78.

`AIA:art:55:1`

> AIA Article 55 Obligations of providers of general-purpose AI models with systemic risk, paragraph 1: In addition to the obligations listed in Articles 53 and 54, providers of general-purpose AI models with systemic risk shall:
> (a) perform model evaluation in accordance with standardised protocols and tools reflecting the state of the art, including conducting and documenting adversarial testing of the model with a view to identifying and mitigating systemic risks;
> (b) assess and mitigate possible systemic risks at Union level, including their sources, that may stem from the development, the placing on the market, or the use of general-purpose AI models with systemic risk;
> (c) keep track of, document, and report, without undue delay, to the AI Office and, as appropriate, to national competent authorities, relevant information about serious incidents and possible corrective measures to address them;
> (d) ensure an adequate level of cybersecurity protection for the general-purpose AI model with systemic risk and the physical infrastructure of the model.

`AIA:art:55:2`

> AIA Article 55 Obligations of providers of general-purpose AI models with systemic risk, paragraph 2: Providers of general-purpose AI models with systemic risk may rely on codes of practice within the meaning of Article 56 to demonstrate compliance with the obligations set out in paragraph 1 of this Article, until a harmonised standard is published. Compliance with European harmonised standards grants providers the presumption of conformity to the extent that those standards cover those obligations. Providers of general-purpose AI models with systemic risks who do not adhere to an approved code of practice or do not comply with a European harmonised standard shall demonstrate alternative adequate means of compliance for assessment by the Commission.

`AIA:art:55:3`

> AIA Article 55 Obligations of providers of general-purpose AI models with systemic risk, paragraph 3: Any information or documentation obtained pursuant to this Article, including trade secrets, shall be treated in accordance with the confidentiality obligations set out in Article 78.

**Answer**

```json
{"id": "q17", "type": "who_must_do_what", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q19

**Question:** When is a company allowed to send personal data to a country outside the EU?

- v2 note: GDPR Art. 45: adequacy decisions; Art. 46: appropriate safeguards; Art. 49: derogations. Art. 44 is the general principle (not in expected)
- expected articles (v2): GDPR:art:45, GDPR:art:46, GDPR:art:49
- suggested type: `condition_or_exception`
- regulations: GDPR

**Candidate units (21)**

`GDPR:art:45:1`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 1: A transfer of personal data to a third country or an international organisation may take place where the Commission has decided that the third country, a territory or one or more specified sectors within that third country, or the international organisation in question ensures an adequate level of protection. Such a transfer shall not require any specific authorisation.

`GDPR:art:45:2`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 2: When assessing the adequacy of the level of protection, the Commission shall, in particular, take account of the following elements:
> (a) the rule of law, respect for human rights and fundamental freedoms, relevant legislation, both general and sectoral, including concerning public security, defence, national security and criminal law and the access of public authorities to personal data, as well as the implementation of such legislation, data protection rules, professional rules and security measures, including rules for the onward transfer of personal data to another third country or international organisation which are complied with in that country or international organisation, case-law, as well as effective and enforceable data subject rights and effective administrative and judicial redress for the data subjects whose personal data are being transferred;
> (b) the existence and effective functioning of one or more independent supervisory authorities in the third country or to which an international organisation is subject, with responsibility for ensuring and enforcing compliance with the data protection rules, including adequate enforcement powers, for assisting and advising the data subjects in exercising their rights and for cooperation with the supervisory authorities of the Member States; and
> (c) the international commitments the third country or international organisation concerned has entered into, or other obligations arising from legally binding conventions or instruments as well as from its participation in multilateral or regional systems, in particular in relation to the protection of personal data.

`GDPR:art:45:3`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 3: The Commission, after assessing the adequacy of the level of protection, may decide, by means of implementing act, that a third country, a territory or one or more specified sectors within a third country, or an international organisation ensures an adequate level of protection within the meaning of paragraph 2 of this Article. The implementing act shall provide for a mechanism for a periodic review, at least every four years, which shall take into account all relevant developments in the third country or international organisation. The implementing act shall specify its territorial and sectoral application and, where applicable, identify the supervisory authority or authorities referred to in point (b) of paragraph 2 of this Article. The implementing act shall be adopted in accordance with the examination procedure referred to in Article 93(2).

`GDPR:art:45:4`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 4: The Commission shall, on an ongoing basis, monitor developments in third countries and international organisations that could affect the functioning of decisions adopted pursuant to paragraph 3 of this Article and decisions adopted on the basis of Article 25(6) of Directive 95/46/EC.

`GDPR:art:45:5`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 5: The Commission shall, where available information reveals, in particular following the review referred to in paragraph 3 of this Article, that a third country, a territory or one or more specified sectors within a third country, or an international organisation no longer ensures an adequate level of protection within the meaning of paragraph 2 of this Article, to the extent necessary, repeal, amend or suspend the decision referred to in paragraph 3 of this Article by means of implementing acts without retro-active effect. Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 93(2).
> On duly justified imperative grounds of urgency, the Commission shall adopt immediately applicable implementing acts in accordance with the procedure referred to in Article 93(3).

`GDPR:art:45:6`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 6: The Commission shall enter into consultations with the third country or international organisation with a view to remedying the situation giving rise to the decision made pursuant to paragraph 5.

`GDPR:art:45:7`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 7: A decision pursuant to paragraph 5 of this Article is without prejudice to transfers of personal data to the third country, a territory or one or more specified sectors within that third country, or the international organisation in question pursuant to Articles 46 to 49.

`GDPR:art:45:8`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 8: The Commission shall publish in the Official Journal of the European Union and on its website a list of the third countries, territories and specified sectors within a third country and international organisations for which it has decided that an adequate level of protection is or is no longer ensured.

`GDPR:art:45:9`

> GDPR Article 45 Transfers on the basis of an adequacy decision, paragraph 9: Decisions adopted by the Commission on the basis of Article 25(6) of Directive 95/46/EC shall remain in force until amended, replaced or repealed by a Commission Decision adopted in accordance with paragraph 3 or 5 of this Article.

`GDPR:art:46:1`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 1: In the absence of a decision pursuant to Article 45(3), a controller or processor may transfer personal data to a third country or an international organisation only if the controller or processor has provided appropriate safeguards, and on condition that enforceable data subject rights and effective legal remedies for data subjects are available.

`GDPR:art:46:2`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 2: The appropriate safeguards referred to in paragraph 1 may be provided for, without requiring any specific authorisation from a supervisory authority, by:
> (a) a legally binding and enforceable instrument between public authorities or bodies;
> (b) binding corporate rules in accordance with Article 47;
> (c) standard data protection clauses adopted by the Commission in accordance with the examination procedure referred to in Article 93(2);
> (d) standard data protection clauses adopted by a supervisory authority and approved by the Commission pursuant to the examination procedure referred to in Article 93(2);
> (e) an approved code of conduct pursuant to Article 40 together with binding and enforceable commitments of the controller or processor in the third country to apply the appropriate safeguards, including as regards data subjects' rights; or
> (f) an approved certification mechanism pursuant to Article 42 together with binding and enforceable commitments of the controller or processor in the third country to apply the appropriate safeguards, including as regards data subjects' rights.

`GDPR:art:46:3`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 3: Subject to the authorisation from the competent supervisory authority, the appropriate safeguards referred to in paragraph 1 may also be provided for, in particular, by:
> (a) contractual clauses between the controller or processor and the controller, processor or the recipient of the personal data in the third country or international organisation; or
> (b) provisions to be inserted into administrative arrangements between public authorities or bodies which include enforceable and effective data subject rights.

`GDPR:art:46:4`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 4: The supervisory authority shall apply the consistency mechanism referred to in Article 63 in the cases referred to in paragraph 3 of this Article.

`GDPR:art:46:5`

> GDPR Article 46 Transfers subject to appropriate safeguards, paragraph 5: Authorisations by a Member State or supervisory authority on the basis of Article 26(2) of Directive 95/46/EC shall remain valid until amended, replaced or repealed, if necessary, by that supervisory authority. Decisions adopted by the Commission on the basis of Article 26(4) of Directive 95/46/EC shall remain in force until amended, replaced or repealed, if necessary, by a Commission Decision adopted in accordance with paragraph 2 of this Article.

`GDPR:art:49:1:p1`

> GDPR Article 49 Derogations for specific situations, paragraph 1: In the absence of an adequacy decision pursuant to Article 45(3), or of appropriate safeguards pursuant to Article 46, including binding corporate rules, a transfer or a set of transfers of personal data to a third country or an international organisation shall take place only on one of the following conditions:
> (a) the data subject has explicitly consented to the proposed transfer, after having been informed of the possible risks of such transfers for the data subject due to the absence of an adequacy decision and appropriate safeguards;
> (b) the transfer is necessary for the performance of a contract between the data subject and the controller or the implementation of pre-contractual measures taken at the data subject's request;
> (c) the transfer is necessary for the conclusion or performance of a contract concluded in the interest of the data subject between the controller and another natural or legal person;
> (d) the transfer is necessary for important reasons of public interest;
> (e) the transfer is necessary for the establishment, exercise or defence of legal claims;
> (f) the transfer is necessary in order to protect the vital interests of the data subject or of other persons, where the data subject is physically or legally incapable of giving consent;
> (g) the transfer is made from a register which according to Union or Member State law is intended to provide information to the public and which is open to consultation either by the public in general or by any person who can demonstrate a legitimate interest, but only to the extent that the conditions laid down by Union or Member State law for consultation are fulfilled in the particular case.

`GDPR:art:49:1:p2`

> GDPR Article 49 Derogations for specific situations, paragraph 1: Where a transfer could not be based on a provision in Article 45 or 46, including the provisions on binding corporate rules, and none of the derogations for a specific situation referred to in the first subparagraph of this paragraph is applicable, a transfer to a third country or an international organisation may take place only if the transfer is not repetitive, concerns only a limited number of data subjects, is necessary for the purposes of compelling legitimate interests pursued by the controller which are not overridden by the interests or rights and freedoms of the data subject, and the controller has assessed all the circumstances surrounding the data transfer and has on the basis of that assessment provided suitable safeguards with regard to the protection of personal data. The controller shall inform the supervisory authority of the transfer. The controller shall, in addition to providing the information referred to in Articles 13 and 14, inform the data subject of the transfer and on the compelling legitimate interests pursued.

`GDPR:art:49:2`

> GDPR Article 49 Derogations for specific situations, paragraph 2: A transfer pursuant to point (g) of the first subparagraph of paragraph 1 shall not involve the entirety of the personal data or entire categories of the personal data contained in the register. Where the register is intended for consultation by persons having a legitimate interest, the transfer shall be made only at the request of those persons or if they are to be the recipients.

`GDPR:art:49:3`

> GDPR Article 49 Derogations for specific situations, paragraph 3: Points (a), (b) and (c) of the first subparagraph of paragraph 1 and the second subparagraph thereof shall not apply to activities carried out by public authorities in the exercise of their public powers.

`GDPR:art:49:4`

> GDPR Article 49 Derogations for specific situations, paragraph 4: The public interest referred to in point (d) of the first subparagraph of paragraph 1 shall be recognised in Union law or in the law of the Member State to which the controller is subject.

`GDPR:art:49:5`

> GDPR Article 49 Derogations for specific situations, paragraph 5: In the absence of an adequacy decision, Union or Member State law may, for important reasons of public interest, expressly set limits to the transfer of specific categories of personal data to a third country or an international organisation. Member States shall notify such provisions to the Commission.

`GDPR:art:49:6`

> GDPR Article 49 Derogations for specific situations, paragraph 6: The controller or processor shall document the assessment as well as the suitable safeguards referred to in the second subparagraph of paragraph 1 of this Article in the records referred to in Article 30.

**Answer**

```json
{"id": "q19", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q21

**Question:** How does a device manufacturer report a serious incident, and what about a rise in less serious problems?

- v2 note: MDR Art. 87(1),(3): report serious incidents, at the latest 15 days after becoming aware (shorter limits in 87(4)-(5)); Art. 88(1): trend reporting of non-serious incidents
- expected articles (v2): MDR:art:87, MDR:art:88
- suggested type: `direct_fact`
- regulations: MDR

**Candidate units (13)**

`MDR:art:87:1`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 1: Manufacturers of devices made available on the Union market, other than investigational devices, shall report, to the relevant competent authorities, in accordance with Articles 92(5) and (7), the following:
> (a) any serious incident involving devices made available on the Union market, except expected side-effects which are clearly documented in the product information and quantified in the technical documentation and are subject to trend reporting pursuant to Article 88;
> (b) any field safety corrective action in respect of devices made available on the Union market, including any field safety corrective action undertaken in a third country in relation to a device which is also legally made available on the Union market, if the reason for the field safety corrective action is not limited to the device made available in the third country.
> The reports referred to in the first subparagraph shall be submitted through the electronic system referred to in Article 92.

`MDR:art:87:2`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 2: As a general rule, the period for the reporting referred to in paragraph 1 shall take account of the severity of the serious incident.

`MDR:art:87:3`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 3: Manufacturers shall report any serious incident as referred to in point (a) of paragraph 1 immediately after they have established the causal relationship between that incident and their device or that such causal relationship is reasonably possible and not later than 15 days after they become aware of the incident.

`MDR:art:87:4`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 4: Notwithstanding paragraph 3, in the event of a serious public health threat the report referred to in paragraph 1 shall be provided immediately, and not later than 2 days after the manufacturer becomes aware of that threat.

`MDR:art:87:5`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 5: Notwithstanding paragraph 3, in the event of death or an unanticipated serious deterioration in a person's state of health the report shall be provided immediately after the manufacturer has established or as soon as it suspects a causal relationship between the device and the serious incident but not later than 10 days after the date on which the manufacturer becomes aware of the serious incident.

`MDR:art:87:6`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 6: Where necessary to ensure timely reporting, the manufacturer may submit an initial report that is incomplete followed up by a complete report.

`MDR:art:87:7`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 7: If, after becoming aware of a potentially reportable incident, the manufacturer is uncertain about whether the incident is reportable, it shall nevertheless submit a report within the timeframe required in accordance with paragraphs 2 to 5.

`MDR:art:87:8`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 8: Except in cases of urgency in which the manufacturer needs to undertake field safety corrective action immediately, the manufacturer shall, without undue delay, report the field safety corrective action referred to in point (b) of paragraph 1 in advance of the field safety corrective action being undertaken.

`MDR:art:87:9`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 9: For similar serious incidents that occur with the same device or device type and for which the root cause has been identified or a field safety corrective action implemented or where the incidents are common and well documented, the manufacturer may provide periodic summary reports instead of individual serious incident reports, on condition that the coordinating competent authority referred to in Article 89(9), in consultation with the competent authorities referred to in point (a) of Article 92(8), has agreed with the manufacturer on the format, content and frequency of the periodic summary reporting. Where a single competent authority is referred to in points (a) and (b) of Article 92(8), the manufacturer may provide periodic summary reports following agreement with that competent authority.

`MDR:art:87:10`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 10: The Member States shall take appropriate measures such as organising targeted information campaigns, to encourage and enable healthcare professionals, users and patients to report to the competent authorities suspected serious incidents referred to in point (a) of paragraph 1.
> The competent authorities shall record centrally at national level reports they receive from healthcare professionals, users and patients.

`MDR:art:87:11`

> MDR Article 87 Reporting of serious incidents and field safety corrective actions, paragraph 11: Where a competent authority of a Member State obtains such reports on suspected serious incidents referred to in point (a) of paragraph 1 from healthcare professionals, users or patients, it shall take the necessary steps to ensure that the manufacturer of the device concerned is informed of the suspected serious incident without delay.
> Where the manufacturer of the device concerned considers that the incident is a serious incident, it shall provide a report in accordance with paragraphs 1 to 5 of this Article on that serious incident to the competent authority of the Member State in which that serious incident occurred and shall take the appropriate follow-up action in accordance with Article 89.
> Where the manufacturer of the device concerned considers that the incident is not a serious incident or is an expected undesirable side-effect, which will be covered by trend reporting in accordance with Article 88, it shall provide an explanatory statement. If the competent authority does not agree with the conclusion of the explanatory statement, it may require the manufacturer to provide a report in accordance with paragraphs 1 to 5 of this Article and require it to ensure that appropriate follow-up action is taken in accordance with Article 89.

`MDR:art:88:1`

> MDR Article 88 Trend reporting, paragraph 1: Manufacturers shall report, by means of the electronic system referred to in Article 92, any statistically significant increase in the frequency or severity of incidents that are not serious incidents or that are expected undesirable side-effects that could have a significant impact on the benefit-risk analysis referred to in Sections 1 and 5 of Annex I and which have led or may lead to risks to the health or safety of patients, users or other persons that are unacceptable when weighed against the intended benefits. The significant increase shall be established in comparison to the foreseeable frequency or severity of such incidents in respect of the device, or category or group of devices, in question during a specific period as specified in the technical documentation and product information.
> The manufacturer shall specify how to manage the incidents referred to in the first subparagraph and the methodology used for determining any statistically significant increase in the frequency or severity of such incidents, as well as the observation period, in the post-market surveillance plan referred to in Article 84.

`MDR:art:88:2`

> MDR Article 88 Trend reporting, paragraph 2: The competent authorities may conduct their own assessments on the trend reports referred to in paragraph 1 and require the manufacturer to adopt appropriate measures in accordance with this Regulation in order to ensure the protection of public health and patient safety. Each competent authority shall inform the Commission, the other competent authorities and the notified body that issued the certificate, of the results of such assessment and of the adoption of such measures.

**Answer**

```json
{"id": "q21", "type": "direct_fact", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q23

**Question:** Is AI software that counts as a medical device automatically high-risk under the AI Act, and how is such software classified under the MDR?

- v2 note: AIA Art. 6(1): high-risk only if the product needs third-party conformity assessment under Annex I legislation (MDR is Annex I Section A point 11); MDR Annex VIII Rule 11: software
- expected articles (v2): AIA:art:6, MDR:anx:VIII
- suggested type: `cross_regulation`
- regulations: AIA, MDR

**Candidate units (33)**

`AIA:art:6:1`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 1: Irrespective of whether an AI system is placed on the market or put into service independently of the products referred to in points (a) and (b), that AI system shall be considered to be high-risk where both of the following conditions are fulfilled:
> (a) the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I;
> (b) the product whose safety component pursuant to point (a) is the AI system, or the AI system itself as a product, is required to undergo a third-party conformity assessment, with a view to the placing on the market or the putting into service of that product pursuant to the Union harmonisation legislation listed in Annex I.

`AIA:art:6:2`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 2: In addition to the high-risk AI systems referred to in paragraph 1, AI systems referred to in Annex III shall be considered to be high-risk.

`AIA:art:6:3`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 3: By derogation from paragraph 2, an AI system referred to in Annex III shall not be considered to be high-risk where it does not pose a significant risk of harm to the health, safety or fundamental rights of natural persons, including by not materially influencing the outcome of decision making.
> The first subparagraph shall apply where any of the following conditions is fulfilled:
> (a) the AI system is intended to perform a narrow procedural task;
> (b) the AI system is intended to improve the result of a previously completed human activity;
> (c) the AI system is intended to detect decision-making patterns or deviations from prior decision-making patterns and is not meant to replace or influence the previously completed human assessment, without proper human review; or
> (d) the AI system is intended to perform a preparatory task to an assessment relevant for the purposes of the use cases listed in Annex III.
> Notwithstanding the first subparagraph, an AI system referred to in Annex III shall always be considered to be high-risk where the AI system performs profiling of natural persons.

`AIA:art:6:4`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 4: A provider who considers that an AI system referred to in Annex III is not high-risk shall document its assessment before that system is placed on the market or put into service. Such provider shall be subject to the registration obligation set out in Article 49(2). Upon request of national competent authorities, the provider shall provide the documentation of the assessment.

`AIA:art:6:5`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 5: The Commission shall, after consulting the European Artificial Intelligence Board (the ‘Board’), and no later than 2 February 2026, provide guidelines specifying the practical implementation of this Article in line with Article 96 together with a comprehensive list of practical examples of use cases of AI systems that are high-risk and not high-risk.

`AIA:art:6:6`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 6: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend paragraph 3, second subparagraph, of this Article by adding new conditions to those laid down therein, or by modifying them, where there is concrete and reliable evidence of the existence of AI systems that fall under the scope of Annex III, but do not pose a significant risk of harm to the health, safety or fundamental rights of natural persons.

`AIA:art:6:7`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 7: The Commission shall adopt delegated acts in accordance with Article 97 in order to amend paragraph 3, second subparagraph, of this Article by deleting any of the conditions laid down therein, where there is concrete and reliable evidence that this is necessary to maintain the level of protection of health, safety and fundamental rights provided for by this Regulation.

`AIA:art:6:8`

> AIA Article 6 Classification rules for high-risk AI systems, paragraph 8: Any amendment to the conditions laid down in paragraph 3, second subparagraph, adopted in accordance with paragraphs 6 and 7 of this Article shall not decrease the overall level of protection of health, safety and fundamental rights provided for by this Regulation and shall ensure consistency with the delegated acts adopted pursuant to Article 7(1), and take account of market and technological developments.

`MDR:anx:VIII:s1`

> MDR Annex VIII CLASSIFICATION RULES, CHAPTER I DEFINITIONS SPECIFIC TO CLASSIFICATION RULES 1. DURATION OF USE: 1.1. ‘Transient’ means normally intended for continuous use for less than 60 minutes.
> 1.2. ‘Short term’ means normally intended for continuous use for between 60 minutes and 30 days.
> 1.3. ‘Long term’ means normally intended for continuous use for more than 30 days.

`MDR:anx:VIII:s2`

> MDR Annex VIII CLASSIFICATION RULES, 2. INVASIVE AND ACTIVE DEVICES: 2.1. ‘Body orifice’ means any natural opening in the body, as well as the external surface of the eyeball, or any permanent artificial opening, such as a stoma.
> 2.2. ‘Surgically invasive device’ means:
> (a) an invasive device which penetrates inside the body through the surface of the body, including through mucous membranes of body orifices with the aid or in the context of a surgical operation; and
> (b) a device which produces penetration other than through a body orifice.
> 2.3. ‘Reusable surgical instrument’ means an instrument intended for surgical use in cutting, drilling, sawing, scratching, scraping, clamping, retracting, clipping or similar procedures, without a connection to an active device and which is intended by the manufacturer to be reused after appropriate procedures such as cleaning, disinfection and sterilisation have been carried out.
> 2.4. ‘Active therapeutic device’ means any active device used, whether alone or in combination with other devices, to support, modify, replace or restore biological functions or structures with a view to treatment or alleviation of an illness, injury or disability.
> 2.5. ‘Active device intended for diagnosis and monitoring’ means any active device used, whether alone or in combination with other devices, to supply information for detecting, diagnosing, monitoring or treating physiological conditions, states of health, illnesses or congenital deformities.
> 2.6. ‘Central circulatory system’ means the following blood vessels: arteriae pulmonales, aorta ascendens, arcus aortae, aorta descendens to the bifurcatio aortae, arteriae coronariae, arteria carotis communis, arteria carotis externa, arteria carotis interna, arteriae cerebrales, truncus brachiocephalicus, venae cordis, venae pulmonales, vena cava superior and vena cava inferior.
> 2.7. ‘Central nervous system’ means the brain, meninges and spinal cord.
> 2.8. ‘Injured skin or mucous membrane’ means an area of skin or a mucous membrane presenting a pathological change or change following disease or a wound.

`MDR:anx:VIII:s3`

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

`MDR:anx:VIII:s4`

> MDR Annex VIII CLASSIFICATION RULES, CHAPTER III CLASSIFICATION RULES 4. NON-INVASIVE DEVICES 4.1. Rule 1: All non-invasive devices are classified as class I, unless one of the rules set out hereinafter applies.

`MDR:anx:VIII:s5`

> MDR Annex VIII CLASSIFICATION RULES, 4.2. Rule 2: All non-invasive devices intended for channelling or storing blood, body liquids, cells or tissues, liquids or gases for the purpose of eventual infusion, administration or introduction into the body are classified as class IIa:
> — if they may be connected to a class IIa, class IIb or class III active device; or
> — if they are intended for use for channelling or storing blood or other body liquids or for storing organs, parts of organs or body cells and tissues, except for blood bags; blood bags are classified as class IIb.
> In all other cases, such devices are classified as class I.

`MDR:anx:VIII:s6`

> MDR Annex VIII CLASSIFICATION RULES, 4.3. Rule 3: All non-invasive devices intended for modifying the biological or chemical composition of human tissues or cells, blood, other body liquids or other liquids intended for implantation or administration into the body are classified as class IIb, unless the treatment for which the device is used consists of filtration, centrifugation or exchanges of gas, heat, in which case they are classified as class IIa.
> All non-invasive devices consisting of a substance or a mixture of substances intended to be used in vitro in direct contact with human cells, tissues or organs taken from the human body or used in vitro with human embryos before their implantation or administration into the body are classified as class III.

`MDR:anx:VIII:s7`

> MDR Annex VIII CLASSIFICATION RULES, 4.4. Rule 4: All non-invasive devices which come into contact with injured skin or mucous membrane are classified as:
> — class I if they are intended to be used as a mechanical barrier, for compression or for absorption of exudates;
> — class IIb if they are intended to be used principally for injuries to skin which have breached the dermis or mucous membrane and can only heal by secondary intent;
> — class IIa if they are principally intended to manage the micro-environment of injured skin or mucous membrane; and
> — class IIa in all other cases.
> This rule applies also to the invasive devices that come into contact with injured mucous membrane.

`MDR:anx:VIII:s8`

> MDR Annex VIII CLASSIFICATION RULES, 5. INVASIVE DEVICES 5.1. Rule 5: All invasive devices with respect to body orifices, other than surgically invasive devices, which are not intended for connection to an active device or which are intended for connection to a class I active device are classified as:
> — class I if they are intended for transient use;
> — class IIa if they are intended for short-term use, except if they are used in the oral cavity as far as the pharynx, in an ear canal up to the ear drum or in the nasal cavity, in which case they are classified as class I; and
> — class IIb if they are intended for long-term use, except if they are used in the oral cavity as far as the pharynx, in an ear canal up to the ear drum or in the nasal cavity and are not liable to be absorbed by the mucous membrane, in which case they are classified as class IIa.
> All invasive devices with respect to body orifices, other than surgically invasive devices, intended for connection to a class IIa, class IIb or class III active device, are classified as class IIa.

`MDR:anx:VIII:s9`

> MDR Annex VIII CLASSIFICATION RULES, 5.2. Rule 6: All surgically invasive devices intended for transient use are classified as class IIa unless they:
> — are intended specifically to control, diagnose, monitor or correct a defect of the heart or of the central circulatory system through direct contact with those parts of the body, in which case they are classified as class III;
> — are reusable surgical instruments, in which case they are classified as class I;
> — are intended specifically for use in direct contact with the heart or central circulatory system or the central nervous system, in which case they are classified as class III;
> — are intended to supply energy in the form of ionising radiation in which case they are classified as class IIb;
> — have a biological effect or are wholly or mainly absorbed in which case they are classified as class IIb; or
> — are intended to administer medicinal products by means of a delivery system, if such administration of a medicinal product is done in a manner that is potentially hazardous taking account of the mode of application, in which case they are classified as class IIb.

`MDR:anx:VIII:s10`

> MDR Annex VIII CLASSIFICATION RULES, 5.3. Rule 7: All surgically invasive devices intended for short-term use are classified as class IIa unless they:
> — are intended specifically to control, diagnose, monitor or correct a defect of the heart or of the central circulatory system through direct contact with those parts of the body, in which case they are classified as class III;
> — are intended specifically for use in direct contact with the heart or central circulatory system or the central nervous system, in which case they are classified as class III;
> — are intended to supply energy in the form of ionizing radiation in which case they are classified as class IIb;
> — have a biological effect or are wholly or mainly absorbed in which case they are classified as class III;
> — are intended to undergo chemical change in the body in which case they are classified as class IIb, except if the devices are placed in the teeth; or
> — are intended to administer medicines, in which case they are classified as class IIb.

`MDR:anx:VIII:s11`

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

`MDR:anx:VIII:s12`

> MDR Annex VIII CLASSIFICATION RULES, 6. ACTIVE DEVICES 6.1. Rule 9: All active therapeutic devices intended to administer or exchange energy are classified as class IIa unless their characteristics are such that they may administer energy to or exchange energy with the human body in a potentially hazardous way, taking account of the nature, the density and site of application of the energy, in which case they are classified as class IIb.
> All active devices intended to control or monitor the performance of active therapeutic class IIb devices, or intended directly to influence the performance of such devices are classified as class IIb.
> All active devices intended to emit ionizing radiation for therapeutic purposes, including devices which control or monitor such devices, or which directly influence their performance, are classified as class IIb.
> All active devices that are intended for controlling, monitoring or directly influencing the performance of active implantable devices are classified as class III.

`MDR:anx:VIII:s13`

> MDR Annex VIII CLASSIFICATION RULES, 6.2. Rule 10: Active devices intended for diagnosis and monitoring are classified as class IIa:
> — if they are intended to supply energy which will be absorbed by the human body, except for devices intended to illuminate the patient's body, in the visible spectrum, in which case they are classified as class I;
> — if they are intended to image in vivo distribution of radiopharmaceuticals; or
> — if they are intended to allow direct diagnosis or monitoring of vital physiological processes, unless they are specifically intended for monitoring of vital physiological parameters and the nature of variations of those parameters is such that it could result in immediate danger to the patient, for instance variations in cardiac performance, respiration, activity of the central nervous system, or they are intended for diagnosis in clinical situations where the patient is in immediate danger, in which cases they are classified as class IIb.
> Active devices intended to emit ionizing radiation and intended for diagnostic or therapeutic radiology, including interventional radiology devices and devices which control or monitor such devices, or which directly influence their performance, are classified as class IIb.

`MDR:anx:VIII:s14`

> MDR Annex VIII CLASSIFICATION RULES, 6.3. Rule 11: Software intended to provide information which is used to take decisions with diagnosis or therapeutic purposes is classified as class IIa, except if such decisions have an impact that may cause:
> — death or an irreversible deterioration of a person's state of health, in which case it is in class III; or
> — a serious deterioration of a person's state of health or a surgical intervention, in which case it is classified as class IIb.
> Software intended to monitor physiological processes is classified as class IIa, except if it is intended for monitoring of vital physiological parameters, where the nature of variations of those parameters is such that it could result in immediate danger to the patient, in which case it is classified as class IIb.
> All other software is classified as class I.

`MDR:anx:VIII:s15`

> MDR Annex VIII CLASSIFICATION RULES, 6.4. Rule 12: All active devices intended to administer and/or remove medicinal products, body liquids or other substances to or from the body are classified as class IIa, unless this is done in a manner that is potentially hazardous, taking account of the nature of the substances involved, of the part of the body concerned and of the mode of application in which case they are classified as class IIb.

`MDR:anx:VIII:s16`

> MDR Annex VIII CLASSIFICATION RULES, 6.5. Rule 13: All other active devices are classified as class I.

`MDR:anx:VIII:s17`

> MDR Annex VIII CLASSIFICATION RULES, 7. SPECIAL RULES 7.1. Rule 14: All devices incorporating, as an integral part, a substance which, if used separately, can be considered to be a medicinal product, as defined in point 2 of Article 1 of Directive 2001/83/EC, including a medicinal product derived from human blood or human plasma, as defined in point 10 of Article 1 of that Directive, and that has an action ancillary to that of the devices, are classified as class III.

`MDR:anx:VIII:s18`

> MDR Annex VIII CLASSIFICATION RULES, 7.2. Rule 15: All devices used for contraception or prevention of the transmission of sexually transmitted diseases are classified as class IIb, unless they are implantable or long term invasive devices, in which case they are classified as class III.

`MDR:anx:VIII:s19`

> MDR Annex VIII CLASSIFICATION RULES, 7.3. Rule 16: All devices intended specifically to be used for disinfecting, cleaning, rinsing or, where appropriate, hydrating contact lenses are classified as class IIb.
> All devices intended specifically to be used for disinfecting or sterilising medical devices are classified as class IIa, unless they are disinfecting solutions or washer-disinfectors intended specifically to be used for disinfecting invasive devices, as the end point of processing, in which case they are classified as class IIb.
> This rule does not apply to devices that are intended to clean devices other than contact lenses by means of physical action only.

`MDR:anx:VIII:s20`

> MDR Annex VIII CLASSIFICATION RULES, 7.4. Rule 17: Devices specifically intended for recording of diagnostic images generated by X-ray radiation are classified as class IIa.

`MDR:anx:VIII:s21`

> MDR Annex VIII CLASSIFICATION RULES, 7.5. Rule 18: All devices manufactured utilising tissues or cells of human or animal origin, or their derivatives, which are non-viable or rendered non-viable, are classified as class III, unless such devices are manufactured utilising tissues or cells of animal origin, or their derivatives, which are non-viable or rendered non-viable and are devices intended to come into contact with intact skin only.

`MDR:anx:VIII:s22`

> MDR Annex VIII CLASSIFICATION RULES, 7.6. Rule 19: All devices incorporating or consisting of nanomaterial are classified as:
> — class III if they present a high or medium potential for internal exposure;
> — class IIb if they present a low potential for internal exposure; and
> — class IIa if they present a negligible potential for internal exposure.

`MDR:anx:VIII:s23`

> MDR Annex VIII CLASSIFICATION RULES, 7.7. Rule 20: All invasive devices with respect to body orifices, other than surgically invasive devices, which are intended to administer medicinal products by inhalation are classified as class IIa, unless their mode of action has an essential impact on the efficacy and safety of the administered medicinal product or they are intended to treat life-threatening conditions, in which case they are classified as class IIb.

`MDR:anx:VIII:s24`

> MDR Annex VIII CLASSIFICATION RULES, 7.8. Rule 21: Devices that are composed of substances or of combinations of substances that are intended to be introduced into the human body via a body orifice or applied to the skin and that are absorbed by or locally dispersed in the human body are classified as:
> — class III if they, or their products of metabolism, are systemically absorbed by the human body in order to achieve the intended purpose;
> — class III if they achieve their intended purpose in the stomach or lower gastrointestinal tract and they, or their products of metabolism, are systemically absorbed by the human body;
> — class IIa if they are applied to the skin or if they are applied in the nasal or oral cavity as far as the pharynx, and achieve their intended purpose on those cavities; and
> — class IIb in all other cases.

`MDR:anx:VIII:s25`

> MDR Annex VIII CLASSIFICATION RULES, 7.9. Rule 22: Active therapeutic devices with an integrated or incorporated diagnostic function which significantly determines the patient management by the device, such as closed loop systems or automated external defibrillators, are classified as class III.

**Answer**

```json
{"id": "q23", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q25

**Question:** An algorithm turned down my loan application. What rights do I have under the GDPR and the AI Act?

- v2 note: GDPR Art. 22(1),(3): solely automated decisions; AIA Art. 86(1): right to an explanation (credit scoring is Annex III point 5(b)). GDPR Art. 15(1)(h) also relevant, not in expected
- expected articles (v2): GDPR:art:22, AIA:art:86
- suggested type: `cross_regulation`
- regulations: GDPR, AIA

**Candidate units (7)**

`AIA:art:86:1`

> AIA Article 86 Right to explanation of individual decision-making, paragraph 1: Any affected person subject to a decision which is taken by the deployer on the basis of the output from a high-risk AI system listed in Annex III, with the exception of systems listed under point 2 thereof, and which produces legal effects or similarly significantly affects that person in a way that they consider to have an adverse impact on their health, safety or fundamental rights shall have the right to obtain from the deployer clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken.

`AIA:art:86:2`

> AIA Article 86 Right to explanation of individual decision-making, paragraph 2: Paragraph 1 shall not apply to the use of AI systems for which exceptions from, or restrictions to, the obligation under that paragraph follow from Union or national law in compliance with Union law.

`AIA:art:86:3`

> AIA Article 86 Right to explanation of individual decision-making, paragraph 3: This Article shall apply only to the extent that the right referred to in paragraph 1 is not otherwise provided for under Union law.

`GDPR:art:22:1`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 1: The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her.

`GDPR:art:22:2`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 2: Paragraph 1 shall not apply if the decision:
> (a) is necessary for entering into, or performance of, a contract between the data subject and a data controller;
> (b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or
> (c) is based on the data subject's explicit consent.

`GDPR:art:22:3`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 3: In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision.

`GDPR:art:22:4`

> GDPR Article 22 Automated individual decision-making, including profiling, paragraph 4: Decisions referred to in paragraph 2 shall not be based on special categories of personal data referred to in Article 9(1), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights and freedoms and legitimate interests are in place.

**Answer**

```json
{"id": "q25", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q27

**Question:** The MDR says data protection follows Directive 95/46/EC. Is that still the law that applies?

- v2 note: MDR Art. 110(1) refers to Directive 95/46/EC; GDPR Art. 94(1)-(2): the directive is repealed and references to it are read as references to the GDPR
- expected articles (v2): MDR:art:110, GDPR:art:94
- suggested type: `cross_regulation`
- regulations: MDR, GDPR

**Candidate units (4)**

`GDPR:art:94:1`

> GDPR Article 94 Repeal of Directive 95/46/EC, paragraph 1: Directive 95/46/EC is repealed with effect from 25 May 2018.

`GDPR:art:94:2`

> GDPR Article 94 Repeal of Directive 95/46/EC, paragraph 2: References to the repealed Directive shall be construed as references to this Regulation. References to the Working Party on the Protection of Individuals with regard to the Processing of Personal Data established by Article 29 of Directive 95/46/EC shall be construed as references to the European Data Protection Board established by this Regulation.

`MDR:art:110:1`

> MDR Article 110 Data protection, paragraph 1: Member States shall apply Directive 95/46/EC to the processing of personal data carried out in the Member States pursuant to this Regulation.

`MDR:art:110:2`

> MDR Article 110 Data protection, paragraph 2: Regulation (EC) No 45/2001 shall apply to the processing of personal data carried out by the Commission pursuant to this Regulation.

**Answer**

```json
{"id": "q27", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q29

**Question:** Our AI system is a safety component of a medical device. Do we have to prepare two separate technical files, one for the AI Act and one for the MDR?

- v2 note: AIA Art. 11(2): a single set for products under Annex I Section A; MDR Annex II: contents of the technical documentation (obligation in MDR Art. 10(4))
- expected articles (v2): AIA:art:11, MDR:anx:II
- suggested type: `cross_regulation`
- regulations: AIA, MDR

**Candidate units (14)**

`AIA:art:11:1`

> AIA Article 11 Technical documentation, paragraph 1: The technical documentation of a high-risk AI system shall be drawn up before that system is placed on the market or put into service and shall be kept up-to date.
> The technical documentation shall be drawn up in such a way as to demonstrate that the high-risk AI system complies with the requirements set out in this Section and to provide national competent authorities and notified bodies with the necessary information in a clear and comprehensive form to assess the compliance of the AI system with those requirements. It shall contain, at a minimum, the elements set out in Annex IV. SMEs, including start-ups, may provide the elements of the technical documentation specified in Annex IV in a simplified manner. To that end, the Commission shall establish a simplified technical documentation form targeted at the needs of small and microenterprises. Where an SME, including a start-up, opts to provide the information required in Annex IV in a simplified manner, it shall use the form referred to in this paragraph. Notified bodies shall accept the form for the purposes of the conformity assessment.

`AIA:art:11:2`

> AIA Article 11 Technical documentation, paragraph 2: Where a high-risk AI system related to a product covered by the Union harmonisation legislation listed in Section A of Annex I is placed on the market or put into service, a single set of technical documentation shall be drawn up containing all the information set out in paragraph 1, as well as the information required under those legal acts.

`AIA:art:11:3`

> AIA Article 11 Technical documentation, paragraph 3: The Commission is empowered to adopt delegated acts in accordance with Article 97 in order to amend Annex IV, where necessary, to ensure that, in light of technical progress, the technical documentation provides all the information necessary to assess the compliance of the system with the requirements set out in this Section.

`MDR:anx:II:s1`

> MDR Annex II TECHNICAL DOCUMENTATION: The technical documentation and, if applicable, the summary thereof to be drawn up by the manufacturer shall be presented in a clear, organised, readily searchable and unambiguous manner and shall include in particular the elements listed in this Annex.

`MDR:anx:II:s2`

> MDR Annex II TECHNICAL DOCUMENTATION, 1. DEVICE DESCRIPTION AND SPECIFICATION, INCLUDING VARIANTS AND ACCESSORIES 1.1. Device description and specification: (a) product or trade name and a general description of the device including its intended purpose and intended users;
> (b) the Basic UDI-DI as referred to in Part C of Annex VI assigned by the manufacturer to the device in question, as soon as identification of this device becomes based on a UDI system, or otherwise a clear identification by means of product code, catalogue number or other unambiguous reference allowing traceability;
> (c) the intended patient population and medical conditions to be diagnosed, treated and/or monitored and other considerations such as patient selection criteria, indications, contra-indications, warnings;
> (d) principles of operation of the device and its mode of action, scientifically demonstrated if necessary;
> (e) the rationale for the qualification of the product as a device;
> (f) the risk class of the device and the justification for the classification rule(s) applied in accordance with Annex VIII;
> (g) an explanation of any novel features;
> (h) a description of the accessories for a device, other devices and other products that are not devices, which are intended to be used in combination with it;
> (i) a description or complete list of the various configurations/variants of the device that are intended to be made available on the market;
> (j) a general description of the key functional elements, e.g. its parts/components (including software if appropriate), its formulation, its composition, its functionality and, where relevant, its qualitative and quantitative composition. Where appropriate, this shall include labelled pictorial representations (e.g. diagrams, photographs, and drawings), clearly indicating key parts/components, including sufficient explanation to understand the drawings and diagrams;
> (k) a description of the raw materials incorporated into key functional elements and those making either direct contact with the human body or indirect contact with the body, e.g., during extracorporeal circulation of body fluids;
> (l) technical specifications, such as features, dimensions and performance attributes, of the device and any variants/configurations and accessories that would typically appear in the product specification made available to the user, for example in brochures, catalogues and similar publications.

`MDR:anx:II:s3`

> MDR Annex II TECHNICAL DOCUMENTATION, 1.2. Reference to previous and similar generations of the device: (a) an overview of the previous generation or generations of the device produced by the manufacturer, where such devices exist;
> (b) an overview of identified similar devices available on the Union or international markets, where such devices exist.

`MDR:anx:II:s4`

> MDR Annex II TECHNICAL DOCUMENTATION, 2. INFORMATION TO BE SUPPLIED BY THE MANUFACTURER: A complete set of:
> — the label or labels on the device and on its packaging, such as single unit packaging, sales packaging, transport packaging in case of specific management conditions, in the languages accepted in the Member States where the device is envisaged to be sold; and
> — the instructions for use in the languages accepted in the Member States where the device is envisaged to be sold.

`MDR:anx:II:s5`

> MDR Annex II TECHNICAL DOCUMENTATION, 3. DESIGN AND MANUFACTURING INFORMATION: (a) information to allow the design stages applied to the device to be understood;
> (b) complete information and specifications, including the manufacturing processes and their validation, their adjuvants, the continuous monitoring and the final product testing. Data shall be fully included in the technical documentation;
> (c) identification of all sites, including suppliers and sub-contractors, where design and manufacturing activities are performed.

`MDR:anx:II:s6`

> MDR Annex II TECHNICAL DOCUMENTATION, 4. GENERAL SAFETY AND PERFORMANCE REQUIREMENTS: The documentation shall contain information for the demonstration of conformity with the general safety and performance requirements set out in Annex I that are applicable to the device taking into account its intended purpose, and shall include a justification, validation and verification of the solutions adopted to meet those requirements. The demonstration of conformity shall include:
> (a) the general safety and performance requirements that apply to the device and an explanation as to why others do not apply;
> (b) the method or methods used to demonstrate conformity with each applicable general safety and performance requirement;
> (c) the harmonised standards, CS or other solutions applied; and
> (d) the precise identity of the controlled documents offering evidence of conformity with each harmonised standard, CS or other method applied to demonstrate conformity with the general safety and performance requirements. The information referred to under this point shall incorporate a cross-reference to the location of such evidence within the full technical documentation and, if applicable, the summary technical documentation.

`MDR:anx:II:s7`

> MDR Annex II TECHNICAL DOCUMENTATION, 5. BENEFIT-RISK ANALYSIS AND RISK MANAGEMENT: The documentation shall contain information on:
> (a) the benefit-risk analysis referred to in Sections 1 and 8 of Annex I, and
> (b) the solutions adopted and the results of the risk management referred to in Section 3 of Annex I.

`MDR:anx:II:s8`

> MDR Annex II TECHNICAL DOCUMENTATION, 6. PRODUCT VERIFICATION AND VALIDATION: The documentation shall contain the results and critical analyses of all verifications and validation tests and/or studies undertaken to demonstrate conformity of the device with the requirements of this Regulation and in particular the applicable general safety and performance requirements.

`MDR:anx:II:s9`

> MDR Annex II TECHNICAL DOCUMENTATION, 6.1. Pre-clinical and clinical data: (a) results of tests, such as engineering, laboratory, simulated use and animal tests, and evaluation of published literature applicable to the device, taking into account its intended purpose, or to similar devices, regarding the pre-clinical safety of the device and its conformity with the specifications;
> (b) detailed information regarding test design, complete test or study protocols, methods of data analysis, in addition to data summaries and test conclusions regarding in particular:
> — the biocompatibility of the device including the identification of all materials in direct or indirect contact with the patient or user;
> — physical, chemical and microbiological characterisation;
> — electrical safety and electromagnetic compatibility;
> — software verification and validation (describing the software design and development process and evidence of the validation of the software, as used in the finished device. This information shall typically include the summary results of all verification, validation and testing performed both in-house and in a simulated or actual user environment prior to final release. It shall also address all of the different hardware configurations and, where applicable, operating systems identified in the information supplied by the manufacturer);
> — stability, including shelf life; and
> — performance and safety.
> Where applicable, conformity with the provisions of Directive 2004/10/EC of the European Parliament and of the Council shall be demonstrated.
> Where no new testing has been undertaken, the documentation shall incorporate a rationale for that decision. An example of such a rationale would be that biocompatibility testing on identical materials was conducted when those materials were incorporated in a previous version of the device that has been legally placed on the market or put into service;
> (c) the clinical evaluation report and its updates and the clinical evaluation plan referred to in Article 61(12) and Part A of Annex XIV;
> (d) the PMCF plan and PMCF evaluation report referred to in Part B of Annex XIV or a justification why a PMCF is not applicable.

`MDR:anx:II:s10:p1`

> MDR Annex II TECHNICAL DOCUMENTATION, 6.2. Additional information required in specific cases: (a) Where a device incorporates, as an integral part, a substance which, if used separately, may be considered to be a medicinal product within the meaning of point 2 of Article 1 of Directive 2001/83/EC, including a medicinal product derived from human blood or human plasma, as referred to in the first subparagraph of Article 1(8), a statement indicating this fact. In this case, the documentation shall identify the source of that substance and contain the data of the tests conducted to assess its safety, quality and usefulness, taking account of the intended purpose of the device.
> (b) Where a device is manufactured utilising tissues or cells of human or animal origin, or their derivatives, and is covered by this Regulation in accordance with points (f) and (g) of Article 1(6, and where a device incorporates, as an integral part, tissues or cells of human origin or their derivatives that have an action ancillary to that of the device and is covered by this Regulation in accordance with the first subparagraph of Article 1(10), a statement indicating this fact. In such a case, the documentation shall identify all materials of human or animal origin used and provide detailed information concerning the conformity with Sections 13.1. or 13.2., respectively, of Annex I.
> (c) In the case of devices that are composed of substances or combinations of substances that are intended to be introduced into the human body and that are absorbed by or locally dispersed in the human body, detailed information, including test design, complete test or study protocols, methods of data analysis, and data summaries and test conclusions, regarding studies in relation to:
> — absorption, distribution, metabolism and excretion;
> — possible interactions of those substances, or of their products of metabolism in the human body, with other devices, medicinal products or other substances, considering the target population, and its associated medical conditions;
> — local tolerance; and
> — toxicity, including single-dose toxicity, repeat-dose toxicity, genotoxicity, carcinogenicity and reproductive and developmental toxicity, as applicable depending on the level and nature of exposure to the device.
> In the absence of such studies, a justification shall be provided.

`MDR:anx:II:s10:p2`

> MDR Annex II TECHNICAL DOCUMENTATION, 6.2. Additional information required in specific cases: (d) In the case of devices containing CMR or endocrine-disrupting substances referred to in Section 10.4.1 of Annex I, the justification referred to in Section 10.4.2 of that Annex.
> (e) In the case of devices placed on the market in a sterile or defined microbiological condition, a description of the environmental conditions for the relevant manufacturing steps. In the case of devices placed on the market in a sterile condition, a description of the methods used, including the validation reports, with respect to packaging, sterilisation and maintenance of sterility. The validation report shall address bioburden testing, pyrogen testing and, if applicable, testing for sterilant residues.
> (f) In the case of devices placed on the market with a measuring function, a description of the methods used in order to ensure the accuracy as given in the specifications.
> (g) If the device is to be connected to other device(s) in order to operate as intended, a description of this combination/configuration including proof that it conforms to the general safety and performance requirements when connected to any such device(s) having regard to the characteristics specified by the manufacturer.

**Answer**

```json
{"id": "q29", "type": "cross_regulation", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q31

**Question:** Can a company rely on its legitimate interests to process personal data for preventing fraud?

- v2 note: GDPR Recital 47: fraud prevention 'also constitutes a legitimate interest'; Art. 6(1)(f): the legal basis
- expected articles (v2): GDPR:rct:47, GDPR:art:6
- suggested type: `condition_or_exception`
- regulations: GDPR

**Candidate units (5)**

`GDPR:rct:47`

> GDPR Recital 47: The legitimate interests of a controller, including those of a controller to which the personal data may be disclosed, or of a third party, may provide a legal basis for processing, provided that the interests or the fundamental rights and freedoms of the data subject are not overriding, taking into consideration the reasonable expectations of data subjects based on their relationship with the controller. Such legitimate interest could exist for example where there is a relevant and appropriate relationship between the data subject and the controller in situations such as where the data subject is a client or in the service of the controller. At any rate the existence of a legitimate interest would need careful assessment including whether a data subject can reasonably expect at the time and in the context of the collection of the personal data that processing for that purpose may take place. The interests and fundamental rights of the data subject could in particular override the interest of the data controller where personal data are processed in circumstances where data subjects do not reasonably expect further processing. Given that it is for the legislator to provide by law for the legal basis for public authorities to process personal data, that legal basis should not apply to the processing by public authorities in the performance of their tasks. The processing of personal data strictly necessary for the purposes of preventing fraud also constitutes a legitimate interest of the data controller concerned. The processing of personal data for direct marketing purposes may be regarded as carried out for a legitimate interest.

`GDPR:art:6:1`

> GDPR Article 6 Lawfulness of processing, paragraph 1: Processing shall be lawful only if and to the extent that at least one of the following applies:
> (a) the data subject has given consent to the processing of his or her personal data for one or more specific purposes;
> (b) processing is necessary for the performance of a contract to which the data subject is party or in order to take steps at the request of the data subject prior to entering into a contract;
> (c) processing is necessary for compliance with a legal obligation to which the controller is subject;
> (d) processing is necessary in order to protect the vital interests of the data subject or of another natural person;
> (e) processing is necessary for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller;
> (f) processing is necessary for the purposes of the legitimate interests pursued by the controller or by a third party, except where such interests are overridden by the interests or fundamental rights and freedoms of the data subject which require protection of personal data, in particular where the data subject is a child.
> Point (f) of the first subparagraph shall not apply to processing carried out by public authorities in the performance of their tasks.

`GDPR:art:6:2`

> GDPR Article 6 Lawfulness of processing, paragraph 2: Member States may maintain or introduce more specific provisions to adapt the application of the rules of this Regulation with regard to processing for compliance with points (c) and (e) of paragraph 1 by determining more precisely specific requirements for the processing and other measures to ensure lawful and fair processing including for other specific processing situations as provided for in Chapter IX.

`GDPR:art:6:3`

> GDPR Article 6 Lawfulness of processing, paragraph 3: The basis for the processing referred to in point (c) and (e) of paragraph 1 shall be laid down by:
> (a) Union law; or
> (b) Member State law to which the controller is subject.
> The purpose of the processing shall be determined in that legal basis or, as regards the processing referred to in point (e) of paragraph 1, shall be necessary for the performance of a task carried out in the public interest or in the exercise of official authority vested in the controller. That legal basis may contain specific provisions to adapt the application of rules of this Regulation, inter alia: the general conditions governing the lawfulness of processing by the controller; the types of data which are subject to the processing; the data subjects concerned; the entities to, and the purposes for which, the personal data may be disclosed; the purpose limitation; storage periods; and processing operations and processing procedures, including measures to ensure lawful and fair processing such as those for other specific processing situations as provided for in Chapter IX. The Union or the Member State law shall meet an objective of public interest and be proportionate to the legitimate aim pursued.

`GDPR:art:6:4`

> GDPR Article 6 Lawfulness of processing, paragraph 4: Where the processing for a purpose other than that for which the personal data have been collected is not based on the data subject's consent or on a Union or Member State law which constitutes a necessary and proportionate measure in a democratic society to safeguard the objectives referred to in Article 23(1), the controller shall, in order to ascertain whether processing for another purpose is compatible with the purpose for which the personal data are initially collected, take into account, inter alia:
> (a) any link between the purposes for which the personal data have been collected and the purposes of the intended further processing;
> (b) the context in which the personal data have been collected, in particular regarding the relationship between data subjects and the controller;
> (c) the nature of the personal data, in particular whether special categories of personal data are processed, pursuant to Article 9, or whether personal data related to criminal convictions and offences are processed, pursuant to Article 10;
> (d) the possible consequences of the intended further processing for data subjects;
> (e) the existence of appropriate safeguards, which may include encryption or pseudonymisation.

**Answer**

```json
{"id": "q31", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q33

**Question:** What VAT rate applies to medical devices sold in Italy?

- v2 note: Tax rates are not in the three acts (no 'VAT' in the corpus)
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: (to fill in)

**Answer**

```json
{"id": "q33", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "Tax rates are not in the three acts (no 'VAT' in the corpus)", "grep_check": [{"pattern": "VAT", "hits": 0}]}
```

## q35

**Question:** How are the profits of an AI start-up taxed in the EU?

- v2 note: Company taxation is not covered; GDPR Art. 23(1)(e) mentions 'taxation matters' only as a ground for restricting rights
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: GDPR

**Answer**

```json
{"id": "q35", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "Company taxation is not covered; GDPR Art. 23(1)(e) mentions 'taxation matters' only as a ground for restricting rights", "grep_check": [{"pattern": "taxation matters", "hits": 0}]}
```

## q37

**Question:** What does California's privacy law say about selling personal data?

- v2 note: US state law is not in the corpus (no 'California')
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_national_law`
- regulations: (to fill in)

**Answer**

```json
{"id": "q37", "type": "unanswerable_national_law", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "US state law is not in the corpus (no 'California')", "grep_check": [{"pattern": "California", "hits": 0}]}
```

## q39

**Question:** How long does a patent on a new medical device last?

- v2 note: Patent law is not in the MDR (no 'patent' in the corpus)
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: MDR

**Answer**

```json
{"id": "q39", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "Patent law is not in the MDR (no 'patent' in the corpus)", "grep_check": [{"pattern": "patent", "hits": 0}]}
```

## q41

**Question:** Do staff who work with AI tools have to be trained or know enough about AI?

- v2 note: providers and deployers must ensure sufficient AI literacy of staff
- expected articles (v2): AIA:art:4
- suggested type: `condition_or_exception`
- regulations: AIA
- evidence `AIA:art:4`: "a sufficient level of AI literacy of their staff and other persons dealing with the operation and use of AI systems on their behalf"

**Candidate units (1)**

`AIA:art:4`

> AIA Article 4 AI literacy: Providers and deployers of AI systems shall take measures to ensure, to their best extent, a sufficient level of AI literacy of their staff and other persons dealing with the operation and use of AI systems on their behalf, taking into account their technical knowledge, experience, education and training and the context the AI systems are to be used in, and considering the persons or groups of persons on whom the AI systems are to be used.

**Answer**

```json
{"id": "q41", "type": "condition_or_exception", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```

## q43

**Question:** By when must each EU country offer a supervised test environment where companies can try out new AI?

- v2 note: Art. 57(1): 2 August 2026
- expected articles (v2): AIA:art:57
- suggested type: `number_deadline_amount`
- regulations: AIA
- evidence `AIA:art:57:1`: "at least one AI regulatory sandbox at national level, which shall be operational by 2 August 2026"

**Candidate units (17)**

`AIA:art:57:1`

> AIA Article 57 AI regulatory sandboxes, paragraph 1: Member States shall ensure that their competent authorities establish at least one AI regulatory sandbox at national level, which shall be operational by 2 August 2026. That sandbox may also be established jointly with the competent authorities of other Member States. The Commission may provide technical support, advice and tools for the establishment and operation of AI regulatory sandboxes.
> The obligation under the first subparagraph may also be fulfilled by participating in an existing sandbox in so far as that participation provides an equivalent level of national coverage for the participating Member States.

`AIA:art:57:2`

> AIA Article 57 AI regulatory sandboxes, paragraph 2: Additional AI regulatory sandboxes at regional or local level, or established jointly with the competent authorities of other Member States may also be established.

`AIA:art:57:3`

> AIA Article 57 AI regulatory sandboxes, paragraph 3: The European Data Protection Supervisor may also establish an AI regulatory sandbox for Union institutions, bodies, offices and agencies, and may exercise the roles and the tasks of national competent authorities in accordance with this Chapter.

`AIA:art:57:4`

> AIA Article 57 AI regulatory sandboxes, paragraph 4: Member States shall ensure that the competent authorities referred to in paragraphs 1 and 2 allocate sufficient resources to comply with this Article effectively and in a timely manner. Where appropriate, national competent authorities shall cooperate with other relevant authorities, and may allow for the involvement of other actors within the AI ecosystem. This Article shall not affect other regulatory sandboxes established under Union or national law. Member States shall ensure an appropriate level of cooperation between the authorities supervising those other sandboxes and the national competent authorities.

`AIA:art:57:5`

> AIA Article 57 AI regulatory sandboxes, paragraph 5: AI regulatory sandboxes established under paragraph 1 shall provide for a controlled environment that fosters innovation and facilitates the development, training, testing and validation of innovative AI systems for a limited time before their being placed on the market or put into service pursuant to a specific sandbox plan agreed between the providers or prospective providers and the competent authority. Such sandboxes may include testing in real world conditions supervised therein.

`AIA:art:57:6`

> AIA Article 57 AI regulatory sandboxes, paragraph 6: Competent authorities shall provide, as appropriate, guidance, supervision and support within the AI regulatory sandbox with a view to identifying risks, in particular to fundamental rights, health and safety, testing, mitigation measures, and their effectiveness in relation to the obligations and requirements of this Regulation and, where relevant, other Union and national law supervised within the sandbox.

`AIA:art:57:7`

> AIA Article 57 AI regulatory sandboxes, paragraph 7: Competent authorities shall provide providers and prospective providers participating in the AI regulatory sandbox with guidance on regulatory expectations and how to fulfil the requirements and obligations set out in this Regulation.
> Upon request of the provider or prospective provider of the AI system, the competent authority shall provide a written proof of the activities successfully carried out in the sandbox. The competent authority shall also provide an exit report detailing the activities carried out in the sandbox and the related results and learning outcomes. Providers may use such documentation to demonstrate their compliance with this Regulation through the conformity assessment process or relevant market surveillance activities. In this regard, the exit reports and the written proof provided by the national competent authority shall be taken positively into account by market surveillance authorities and notified bodies, with a view to accelerating conformity assessment procedures to a reasonable extent.

`AIA:art:57:8`

> AIA Article 57 AI regulatory sandboxes, paragraph 8: Subject to the confidentiality provisions in Article 78, and with the agreement of the provider or prospective provider, the Commission and the Board shall be authorised to access the exit reports and shall take them into account, as appropriate, when exercising their tasks under this Regulation. If both the provider or prospective provider and the national competent authority explicitly agree, the exit report may be made publicly available through the single information platform referred to in this Article.

`AIA:art:57:9`

> AIA Article 57 AI regulatory sandboxes, paragraph 9: The establishment of AI regulatory sandboxes shall aim to contribute to the following objectives:
> (a) improving legal certainty to achieve regulatory compliance with this Regulation or, where relevant, other applicable Union and national law;
> (b) supporting the sharing of best practices through cooperation with the authorities involved in the AI regulatory sandbox;
> (c) fostering innovation and competitiveness and facilitating the development of an AI ecosystem;
> (d) contributing to evidence-based regulatory learning;
> (e) facilitating and accelerating access to the Union market for AI systems, in particular when provided by SMEs, including start-ups.

`AIA:art:57:10`

> AIA Article 57 AI regulatory sandboxes, paragraph 10: National competent authorities shall ensure that, to the extent the innovative AI systems involve the processing of personal data or otherwise fall under the supervisory remit of other national authorities or competent authorities providing or supporting access to data, the national data protection authorities and those other national or competent authorities are associated with the operation of the AI regulatory sandbox and involved in the supervision of those aspects to the extent of their respective tasks and powers.

`AIA:art:57:11`

> AIA Article 57 AI regulatory sandboxes, paragraph 11: The AI regulatory sandboxes shall not affect the supervisory or corrective powers of the competent authorities supervising the sandboxes, including at regional or local level. Any significant risks to health and safety and fundamental rights identified during the development and testing of such AI systems shall result in an adequate mitigation. National competent authorities shall have the power to temporarily or permanently suspend the testing process, or the participation in the sandbox if no effective mitigation is possible, and shall inform the AI Office of such decision. National competent authorities shall exercise their supervisory powers within the limits of the relevant law, using their discretionary powers when implementing legal provisions in respect of a specific AI regulatory sandbox project, with the objective of supporting innovation in AI in the Union.

`AIA:art:57:12`

> AIA Article 57 AI regulatory sandboxes, paragraph 12: Providers and prospective providers participating in the AI regulatory sandbox shall remain liable under applicable Union and national liability law for any damage inflicted on third parties as a result of the experimentation taking place in the sandbox. However, provided that the prospective providers observe the specific plan and the terms and conditions for their participation and follow in good faith the guidance given by the national competent authority, no administrative fines shall be imposed by the authorities for infringements of this Regulation. Where other competent authorities responsible for other Union and national law were actively involved in the supervision of the AI system in the sandbox and provided guidance for compliance, no administrative fines shall be imposed regarding that law.

`AIA:art:57:13`

> AIA Article 57 AI regulatory sandboxes, paragraph 13: The AI regulatory sandboxes shall be designed and implemented in such a way that, where relevant, they facilitate cross-border cooperation between national competent authorities.

`AIA:art:57:14`

> AIA Article 57 AI regulatory sandboxes, paragraph 14: National competent authorities shall coordinate their activities and cooperate within the framework of the Board.

`AIA:art:57:15`

> AIA Article 57 AI regulatory sandboxes, paragraph 15: National competent authorities shall inform the AI Office and the Board of the establishment of a sandbox, and may ask them for support and guidance. The AI Office shall make publicly available a list of planned and existing sandboxes and keep it up to date in order to encourage more interaction in the AI regulatory sandboxes and cross-border cooperation.

`AIA:art:57:16`

> AIA Article 57 AI regulatory sandboxes, paragraph 16: National competent authorities shall submit annual reports to the AI Office and to the Board, from one year after the establishment of the AI regulatory sandbox and every year thereafter until its termination, and a final report. Those reports shall provide information on the progress and results of the implementation of those sandboxes, including best practices, incidents, lessons learnt and recommendations on their setup and, where relevant, on the application and possible revision of this Regulation, including its delegated and implementing acts, and on the application of other Union law supervised by the competent authorities within the sandbox. The national competent authorities shall make those annual reports or abstracts thereof available to the public, online. The Commission shall, where appropriate, take the annual reports into account when exercising its tasks under this Regulation.

`AIA:art:57:17`

> AIA Article 57 AI regulatory sandboxes, paragraph 17: The Commission shall develop a single and dedicated interface containing all relevant information related to AI regulatory sandboxes to allow stakeholders to interact with AI regulatory sandboxes and to raise enquiries with competent authorities, and to seek non-binding guidance on the conformity of innovative products, services, business models embedding AI technologies, in accordance with Article 62(1), point (c). The Commission shall proactively coordinate with national competent authorities, where relevant.

**Answer**

```json
{"id": "q43", "type": "number_deadline_amount", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": false, "answerable": true}
```
