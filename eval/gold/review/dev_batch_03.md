# Gold review: dev_batch_03 (21 questions)

Written by `python eval/gold/migrate.py draft`. Rules: `docs/ANNOTATION.md`, part 1.
Answers: `dev_batch_03.answers.jsonl`, one JSON object per line. The candidate units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the chunks that have
the pattern at the start of a word, ignoring case.

## q89

**Question:** How many months may an analytics cookie stay on a visitor's device?

- v2 note: No act sets a cookie lifetime; cookies are under ePrivacy rules. GDPR recital 30 only mentions cookies
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: GDPR

**Answer**

```json
{"id": "q89", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "No act sets a cookie lifetime; cookies are under ePrivacy rules. GDPR recital 30 only mentions cookies", "grep_check": [{"pattern": "cookie", "hits": 1}]}
```

## q91

**Question:** What minimum accuracy percentage must a high-risk AI system reach?

- v2 note: AIA Art. 15 sets no percentage: an appropriate level of accuracy (15(1)), declared with its metrics in the instructions for use (15(3)). Correct answer: no fixed figure
- expected articles (v2): AIA:art:15
- suggested type: `no_fixed_value`
- regulations: AIA
- evidence `AIA:art:15:1`: "achieve an appropriate level of accuracy"
- evidence `AIA:art:15:3`: "The levels of accuracy and the relevant accuracy metrics of high-risk AI systems shall be declared in the accompanying instructions of use"

**Candidate units (5)**

`AIA:art:15:1`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 1: High-risk AI systems shall be designed and developed in such a way that they achieve an appropriate level of accuracy, robustness, and cybersecurity, and that they perform consistently in those respects throughout their lifecycle.

`AIA:art:15:2`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 2: To address the technical aspects of how to measure the appropriate levels of accuracy and robustness set out in paragraph 1 and any other relevant performance metrics, the Commission shall, in cooperation with relevant stakeholders and organisations such as metrology and benchmarking authorities, encourage, as appropriate, the development of benchmarks and measurement methodologies.

`AIA:art:15:3`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 3: The levels of accuracy and the relevant accuracy metrics of high-risk AI systems shall be declared in the accompanying instructions of use.

`AIA:art:15:4`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 4: High-risk AI systems shall be as resilient as possible regarding errors, faults or inconsistencies that may occur within the system or the environment in which the system operates, in particular due to their interaction with natural persons or other systems. Technical and organisational measures shall be taken in this regard.
> The robustness of high-risk AI systems may be achieved through technical redundancy solutions, which may include backup or fail-safe plans.
> High-risk AI systems that continue to learn after being placed on the market or put into service shall be developed in such a way as to eliminate or reduce as far as possible the risk of possibly biased outputs influencing input for future operations (feedback loops), and as to ensure that any such feedback loops are duly addressed with appropriate mitigation measures.

`AIA:art:15:5`

> AIA Article 15 Accuracy, robustness and cybersecurity, paragraph 5: High-risk AI systems shall be resilient against attempts by unauthorised third parties to alter their use, outputs or performance by exploiting system vulnerabilities.
> The technical solutions aiming to ensure the cybersecurity of high-risk AI systems shall be appropriate to the relevant circumstances and the risks.
> The technical solutions to address AI specific vulnerabilities shall include, where appropriate, measures to prevent, detect, respond to, resolve and control for attacks trying to manipulate the training data set (data poisoning), or pre-trained components used in training (model poisoning), inputs designed to cause the AI model to make a mistake (adversarial examples or model evasion), confidentiality attacks or model flaws.

**Answer**

```json
{"id": "q91", "type": "no_fixed_value", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": true, "answerable": true}
```

## q93

**Question:** How many years do I have to sue the manufacturer after a faulty household appliance injures me?

- v2 note: Product liability law, not indexed; MDR Art. 10(16) only refers to it, for devices
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: MDR

**Answer**

```json
{"id": "q93", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "Product liability law, not indexed; MDR Art. 10(16) only refers to it, for devices", "grep_check": [{"pattern": "limitation period", "hits": 1}, {"pattern": "liability for defective", "hits": 0}, {"pattern": "household", "hits": 2}]}
```

## q95

**Question:** How much does an ISO 13485 certification audit cost a small device manufacturer?

- v2 note: No act gives audit prices or names ISO 13485; MDR Art. 50 only says notified bodies publish their fees
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_near_miss`
- regulations: MDR

**Answer**

```json
{"id": "q95", "type": "unanswerable_near_miss", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "No act gives audit prices or names ISO 13485; MDR Art. 50 only says notified bodies publish their fees", "grep_check": [{"pattern": "13485", "hits": 0}]}
```

## q97

**Question:** How much electricity may be used to train a large AI model?

- v2 note: The AI Act sets no limit; GPAI technical documentation must state the known or estimated energy consumption (Annex XI). Correct answer: no limit, only documentation
- expected articles (v2): AIA:anx:XI
- suggested type: `no_fixed_value`
- regulations: AIA
- evidence `AIA:anx:XI:s1`: "(e) known or estimated energy consumption of the model"

**Candidate units (2)**

`AIA:anx:XI:s1`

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

`AIA:anx:XI:s2`

> AIA Annex XI Technical documentation referred to in Article 53(1), point (a) — technical documentation for providers of general-purpose AI models, Section 2 Additional information to be provided by providers of general-purpose AI models with systemic risk: 1. A detailed description of the evaluation strategies, including evaluation results, on the basis of available public evaluation protocols and tools or otherwise of other evaluation methodologies. Evaluation strategies shall include evaluation criteria, metrics and the methodology on the identification of limitations.
> 2. Where applicable, a detailed description of the measures put in place for the purpose of conducting internal and/or external adversarial testing (e.g. red teaming), model adaptations, including alignment and fine-tuning.
> 3. Where applicable, a detailed description of the system architecture explaining how software components build or feed into each other and integrate into the overall processing.

**Answer**

```json
{"id": "q97", "type": "no_fixed_value", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": true, "answerable": true}
```

## q99

**Question:** For how many years must a hospital in Germany keep patient records?

- v2 note: German national law; GDPR Art. 5(1)(e) gives the storage limitation principle only
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_national_law`
- regulations: GDPR

**Answer**

```json
{"id": "q99", "type": "unanswerable_national_law", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "German national law; GDPR Art. 5(1)(e) gives the storage limitation principle only", "grep_check": [{"pattern": "patient record", "hits": 0}, {"pattern": "medical record", "hits": 1}, {"pattern": "health record", "hits": 0}]}
```

## r01

**Question:** Which in vitro diagnostic tests fall into the highest risk class, class D?

- v2 note: IVDR (2017/746) Annex VIII, not indexed. 'class D' has no hit; 'in vitro diagnostic' appears only where the MDR and AIA say IVDs are covered by another act
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: (to fill in)

**Answer**

```json
{"id": "r01", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "IVDR (2017/746) Annex VIII, not indexed. 'class D' has no hit; 'in vitro diagnostic' appears only where the MDR and AIA say IVDs are covered by another act", "grep_check": [{"pattern": "class D", "hits": 0}, {"pattern": "in vitro diagnostic", "hits": 17}]}
```

## r02

**Question:** Under the NIS2 Directive, how soon must an essential entity send an early warning about a significant cyber incident?

- v2 note: NIS2 (2022/2555) Art. 23, not indexed. No hit for '2022/2555', 'NIS2', 'early warning', 'essential entit'. GDPR Art. 33 (72 hours) is about personal data breaches, not this
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: GDPR

**Answer**

```json
{"id": "r02", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "NIS2 (2022/2555) Art. 23, not indexed. No hit for '2022/2555', 'NIS2', 'early warning', 'essential entit'. GDPR Art. 33 (72 hours) is about personal data breaches, not this", "grep_check": [{"pattern": "2022/2555", "hits": 0}, {"pattern": "NIS2", "hits": 0}, {"pattern": "early warning", "hits": 0}, {"pattern": "essential entit", "hits": 0}]}
```

## r03

**Question:** How many monthly users does an online platform need before it is designated a very large online platform?

- v2 note: DSA (2022/2065) Art. 33 (45 million), not indexed. AIA recitals 118, 120 and 136 name very large online platforms but give no threshold; no hit for '45 million' or 'monthly'
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "r03", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "DSA (2022/2065) Art. 33 (45 million), not indexed. AIA recitals 118, 120 and 136 name very large online platforms but give no threshold; no hit for '45 million' or 'monthly'", "grep_check": [{"pattern": "45 million", "hits": 0}, {"pattern": "monthly", "hits": 0}]}
```

## r04

**Question:** What is the highest fine the Commission can impose on a gatekeeper under the Digital Markets Act?

- v2 note: DMA (2022/1925) Art. 30, not indexed. No hit for 'gatekeeper', '2022/1925', 'Digital Markets'. GDPR Art. 83 and AIA Art. 99 fines are other acts
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: (to fill in)

**Answer**

```json
{"id": "r04", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "DMA (2022/1925) Art. 30, not indexed. No hit for 'gatekeeper', '2022/1925', 'Digital Markets'. GDPR Art. 83 and AIA Art. 99 fines are other acts", "grep_check": [{"pattern": "gatekeeper", "hits": 0}, {"pattern": "2022/1925", "hits": 0}, {"pattern": "Digital Markets", "hits": 0}]}
```

## r05

**Question:** How much did the Irish data protection authority fine Meta in 2023 for sending personal data to the US?

- v2 note: An enforcement decision, not in the acts. No hit for 'Meta' or '1.2 billion'; 'Ireland' appears only in AIA recital 40 (Protocol 21). GDPR Art. 83 gives maximum fines only
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_case_or_guidance`
- regulations: (to fill in)

**Answer**

```json
{"id": "r05", "type": "unanswerable_case_or_guidance", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "An enforcement decision, not in the acts. No hit for 'Meta' or '1.2 billion'; 'Ireland' appears only in AIA recital 40 (Protocol 21). GDPR Art. 83 gives maximum fines only", "grep_check": [{"pattern": "Meta", "hits": 10}, {"pattern": "1.2 billion", "hits": 0}, {"pattern": "Ireland", "hits": 1}]}
```

## r06

**Question:** Under the European Health Data Space, on what conditions can researchers get access to electronic health records?

- v2 note: EHDS Regulation (2025/327), not indexed. AIA recital 68 only names the European health data space; no hit for 'electronic health record' or '2025/327'
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "r06", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "EHDS Regulation (2025/327), not indexed. AIA recital 68 only names the European health data space; no hit for 'electronic health record' or '2025/327'", "grep_check": [{"pattern": "electronic health record", "hits": 0}, {"pattern": "2025/327", "hits": 0}]}
```

## r07

**Question:** Can a manufacturer put the CE marking on a device it sells only in Switzerland?

- v2 note: Swiss law (MedDO), not in the acts. No hit for 'Switzerland' or 'Swiss'. MDR Art. 20 covers CE marking for the Union market only
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_national_law`
- regulations: MDR

**Answer**

```json
{"id": "r07", "type": "unanswerable_national_law", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "Swiss law (MedDO), not in the acts. No hit for 'Switzerland' or 'Swiss'. MDR Art. 20 covers CE marking for the Union market only", "grep_check": [{"pattern": "Switzerland", "hits": 0}, {"pattern": "Swiss", "hits": 0}]}
```

## r08

**Question:** What age does Italy's national AI law set below which children need their parents' consent to use AI services?

- v2 note: Italian Law 132/2025, not in the acts. No hit for 'Italy', 'Italian', '132/2025'. GDPR Art. 8 (16, Member States may lower to 13) is about consent to information society services, not this law
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_national_law`
- regulations: GDPR

**Answer**

```json
{"id": "r08", "type": "unanswerable_national_law", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["GDPR"], "unanswerable_reason": "Italian Law 132/2025, not in the acts. No hit for 'Italy', 'Italian', '132/2025'. GDPR Art. 8 (16, Member States may lower to 13) is about consent to information society services, not this law", "grep_check": [{"pattern": "Italy", "hits": 0}, {"pattern": "Italian", "hits": 0}, {"pattern": "132/2025", "hits": 0}]}
```

## r09

**Question:** How long is an EU-type examination certificate issued under the Radio Equipment Directive valid?

- v2 note: RED (2014/53/EU), not indexed: AIA Annex I and recital 50 only list it. MDR Art. 56(2) (certificate validity) covers MDR certificates, not RED ones
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: MDR

**Answer**

```json
{"id": "r09", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "RED (2014/53/EU), not indexed: AIA Annex I and recital 50 only list it. MDR Art. 56(2) (certificate validity) covers MDR certificates, not RED ones", "grep_check": []}
```

## r10

**Question:** How must a data intermediation service notify the authorities before it starts operating?

- v2 note: Data Governance Act (2022/868) Art. 11, not indexed. AIA recital 141 only names 2022/868; no hit for 'intermediation'
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "r10", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "Data Governance Act (2022/868) Art. 11, not indexed. AIA recital 141 only names 2022/868; no hit for 'intermediation'", "grep_check": [{"pattern": "intermediation", "hits": 0}]}
```

## r11

**Question:** Under Regulation 2024/900 on political advertising, what information must the transparency notice of a political advert contain?

- v2 note: TTPA (2024/900) Art. 12, not indexed. AIA recital 62 only names 2024/900; no hit for 'political advertis'. AIA Art. 50 transparency duties are about AI-generated content, not this notice
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: AIA

**Answer**

```json
{"id": "r11", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["AIA"], "unanswerable_reason": "TTPA (2024/900) Art. 12, not indexed. AIA recital 62 only names 2024/900; no hit for 'political advertis'. AIA Art. 50 transparency duties are about AI-generated content, not this notice", "grep_check": [{"pattern": "political advertis", "hits": 0}]}
```

## r12

**Question:** Under DORA, what criteria make an ICT-related incident at a bank a major incident?

- v2 note: DORA (2022/2554) Art. 18, not indexed. No hit for '2022/2554', 'DORA', 'ICT-related incident', 'digital operational resilience'
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: (to fill in)

**Answer**

```json
{"id": "r12", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "DORA (2022/2554) Art. 18, not indexed. No hit for '2022/2554', 'DORA', 'ICT-related incident', 'digital operational resilience'", "grep_check": [{"pattern": "2022/2554", "hits": 0}, {"pattern": "DORA", "hits": 0}, {"pattern": "ICT-related incident", "hits": 0}, {"pattern": "digital operational resilience", "hits": 0}]}
```

## r13

**Question:** What does the MDCG guidance document 2019-11 say about when an app counts as medical device software?

- v2 note: MDCG guidance is not law and not indexed. No hit for 'MDCG 2019' or '2019-11'. MDR recital 19 (software, lifestyle apps) is the act, not this guidance
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_case_or_guidance`
- regulations: MDR

**Answer**

```json
{"id": "r13", "type": "unanswerable_case_or_guidance", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": ["MDR"], "unanswerable_reason": "MDCG guidance is not law and not indexed. No hit for 'MDCG 2019' or '2019-11'. MDR recital 19 (software, lifestyle apps) is the act, not this guidance", "grep_check": [{"pattern": "MDCG 2019", "hits": 0}, {"pattern": "2019-11", "hits": 0}]}
```

## r14

**Question:** When would the proposed AI Liability Directive presume that a defendant was at fault?

- v2 note: The AI Liability Directive proposal (COM(2022) 496) is not in the acts. No hit for 'Liability Directive'; Directive 85/374 (product liability) is only named in AIA recital 9 and MDR Art. 10(16)
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_case_or_guidance`
- regulations: (to fill in)

**Answer**

```json
{"id": "r14", "type": "unanswerable_case_or_guidance", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "The AI Liability Directive proposal (COM(2022) 496) is not in the acts. No hit for 'Liability Directive'; Directive 85/374 (product liability) is only named in AIA recital 9 and MDR Art. 10(16)", "grep_check": [{"pattern": "Liability Directive", "hits": 0}]}
```

## r15

**Question:** What makes an electronic signature 'qualified' under the eIDAS Regulation?

- v2 note: eIDAS (910/2014), not indexed. No hit for '910/2014', 'eIDAS', 'electronic signature'
- expected articles (v2): (none: unanswerable)
- suggested type: `unanswerable_act_not_indexed`
- regulations: (to fill in)

**Answer**

```json
{"id": "r15", "type": "unanswerable_act_not_indexed", "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false, "answerable": false, "regulations": [], "unanswerable_reason": "eIDAS (910/2014), not indexed. No hit for '910/2014', 'eIDAS', 'electronic signature'", "grep_check": [{"pattern": "910/2014", "hits": 0}, {"pattern": "eIDAS", "hits": 0}, {"pattern": "electronic signature", "hits": 0}]}
```
