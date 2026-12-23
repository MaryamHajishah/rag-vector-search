# ChatGPT check of the dev questions corrected after the Gemini check

The 22 dev questions whose gold was corrected after the Gemini check (record 0025) were checked again on 22 December 2026 by a model of another family: ChatGPT (GPT-6.2, thinking effort High), in unpersonalized temporary chats with the training setting off. The 68 questions of all splits went in 15 parts, one new chat per part, with the same instruction as in `dev_gemini_check_notes.md`. Each item showed the question, the full text of its gold units, the key facts and the reference answer. The primary annotator checked each flag against the unit text; corrections are in `dev_adjudication.answers.jsonl`.

## Summary

- Questions checked: 22
- OK: 15
- PROBLEM: 7 (accepted 5, partly accepted 2, rejected 0)

## Flags

### q01

- ChatGPT: PROBLEM. The answer omits the informed-decision impairment and consequent decision conditions for manipulative AI and the present or foreseeable nature of the terrorist threat exception.
- Decision: flag accepted, gold corrected.
- Note: the condition on impairing an informed decision in point (a) and the 'present or foreseeable' qualifier of the terrorist threat were missing.

### q07

- ChatGPT: PROBLEM. The answer overgeneralises the exceptions by omitting the public-interest qualification for archiving and public health, the scientific or historical qualification for research, and the likelihood threshold for impairment of processing objectives.
- Decision: flag accepted, gold corrected.
- Note: the exceptions for public health, archiving and research lost their qualifiers, and 'likely to' was dropped. Acceptable units re-tested against the corrected facts: GDPR recital 65 does not limit the archiving and research exception to cases where erasure is likely to impair those purposes. No longer acceptable.

### q15

- ChatGPT: PROBLEM. The answer omits subsequent serious-incident reporting obligations to the importer or distributor and market surveillance authorities, as well as the specific exceptions applicable to financial institutions and law enforcement authorities.
- Decision: flag partly accepted, gold corrected.
- Note: the order of serious-incident reports stopped at the provider. The special rules for financial institutions and law enforcement authorities were rejected: the question is asked by an organisation in general.

### q19

- ChatGPT: PROBLEM. The reference answer omits the pre-contractual measures derogation, the requirement to explain risks arising specifically from the absence of adequacy and safeguards, and the obligation to inform the data subject of the compelling legitimate interests pursued.
- Decision: flag accepted, gold corrected.
- Note: pre-contractual measures, the cause of the risks the person is told about, and informing the person of the interests pursued were missing.

### q25

- ChatGPT: PROBLEM. The reference answer omits the right to obtain information about the existence of automated decision-making and the Article 15(1)(h) qualification concerning the decisions covered.
- Decision: flag partly accepted, gold corrected.
- Note: the right to learn that automated decision-making exists was in the key fact but not in the reference answer. The qualifier 'at least in those cases' was rejected: a loan refusal is one of those cases. Acceptable units re-tested against the corrected facts: AI Act recital 171 does not state the exception for point 2 of Annex III or what the explanation covers. No longer acceptable.

### q75

- ChatGPT: PROBLEM. The answer omits the prohibition on representing parties involved in prohibited activities, fails to specify that operational use of assessed products must be necessary, and omits the condition that permitted general training must concern device regulation or related standards.
- Decision: flag accepted, gold corrected.
- Note: representing the parties involved, 'necessary' for the use of assessed systems and devices, and the subject of the allowed training were missing.

### d28

- ChatGPT: PROBLEM. The reference answer omits the restriction to automatically generated logs, overgeneralises the financial institution provision, and omits the GDPR requirement that longer storage comply with Article 89(1).
- Decision: flag accepted, gold corrected.
- Note: 'automatically generated', the scope of the financial-institution rule and Article 89(1) were missing.

## Items ChatGPT marked OK

q23, q29, q61, q69, q73, q79, d05, d09, d10, d13, d14, d15, d21, d24, d27

## Acceptable units removed without a flag

- q21: Acceptable units re-tested against the corrected facts: MDR recital 81 does not state the weighing against the intended benefits or the electronic system. No longer acceptable.
- q69: Acceptable units re-tested against the corrected facts: MDR recital 32 does not state the exception for investigational devices. No longer acceptable.

# Second check: all 75 answerable dev questions

On 22 December 2026, after the corrections above, all answerable questions were checked again with a stronger model: ChatGPT (GPT-6.3 Astra, thinking effort High). It is not offered in temporary chats, so normal chats were used, with the training setting off; the chats and files were deleted afterwards. The 250 questions of all splits went in 42 parts, one new chat per part, with the same instruction and item format. In some parts the model also searched the web. The primary annotator checked each flag against the unit text; corrections are in `dev_adjudication.answers.jsonl`.

## Summary of the second check

- Questions checked: 75
- OK: 48
- PROBLEM: 27 (accepted 17, partly accepted 5, rejected 5)

## Flags of the second check

### q01 (second check)

- ChatGPT: PROBLEM. The reference answer omits the requirement that supporting evidence be directly linked to criminal activity and leaves out the permitted purposes and detention-order alternative for identifying suspects.
- Decision: flag accepted, gold corrected.
- Note: The facts must be 'directly linked to a criminal activity', and point (h)(iii) covers identification for an investigation, prosecution or penalty and also detention orders.

### q07 (second check)

- ChatGPT: PROBLEM. The reference answer omits the conditions under Articles 9(2) and 9(3) for public health and Article 89(1) for archiving, research and statistics.
- Decision: flag rejected, gold unchanged.
- Note: Points (c) and (d) only refer to Articles 9(2), 9(3) and 89(1). Cross-references may be left out.

### q15 (second check)

- ChatGPT: PROBLEM. The answer incorrectly makes suspension conditional on an actual risk rather than reasonable grounds to suspect one and omits the financial institution and law enforcement exceptions.
- Decision: flag partly accepted, gold corrected.
- Note: The trigger is 'reason to consider' that the system presents a risk. The special rules for financial institutions and law enforcement were rejected: the question asks about organisations in general.

### q17 (second check)

- ChatGPT: PROBLEM. The answer omits documentation updates, the required detail and AI Office template for the training summary, standardised evaluation protocols, documented adversarial testing, and serious incident tracking and documentation.
- Decision: flag accepted, gold corrected.
- Note: The reference answer had dropped details that the key facts or the unit state.

### q19 (second check)

- ChatGPT: PROBLEM. The contractual derogations omit the required contracting parties and the specific purposes of contractual necessity under Article 49(1)(b)–(c).
- Decision: flag accepted, gold corrected.
- Note: Points (b) and (c) name the parties and what the contract necessity covers.

### q21 (second check)

- ChatGPT: PROBLEM. The answer omits the immediate reporting requirement for serious public health threats and the requirement to report upon suspicion of causality in cases of death or unanticipated serious deterioration.
- Decision: flag accepted, gold corrected.
- Note: Article 87(5) requires the report as soon as the manufacturer suspects a causal relationship, and all three deadlines start with 'immediately'.

### q23 (second check)

- ChatGPT: PROBLEM. The answer omits MDR Annex VIII, Section 3.5, which requires the highest applicable classification when multiple rules or sub-rules apply.
- Decision: flag rejected, gold unchanged.
- Note: Section 3.5 is a general rule for all devices with several applicable rules. The question asks how software is classified, and the answer gives the software rules.

### q51 (second check)

- ChatGPT: PROBLEM. The opening “Usually not” makes an unsupported generalisation about the effectiveness of encryption.
- Decision: flag accepted, gold corrected.
- Note: 'Usually not' is not in the act. The answer now gives the condition.

### q55 (second check)

- ChatGPT: PROBLEM. The answer narrows the prohibition from claims that may mislead to claims that actually mislead.
- Decision: flag accepted, gold corrected.
- Note: The act prohibits signs that 'may mislead'.

### q57 (second check)

- ChatGPT: PROBLEM. The answer omits the alternative CE marking placement permitted when direct marking is unwarranted because of the system’s nature.
- Decision: flag accepted, gold corrected.
- Note: Article 48(3) also allows the packaging where marking the system is not warranted.

### q59 (second check)

- ChatGPT: PROBLEM. The passages establish a presumption of high-impact capabilities but omit Article 51(1)(a), which links those capabilities to systemic-risk classification.
- Decision: flag partly accepted, gold corrected.
- Note: The answer now names the high impact capabilities, as the key fact does. Article 51(1)(a) was not added: the heading of Article 51 and Article 52(1) already make the link to systemic risk.

### q65 (second check)

- ChatGPT: PROBLEM. The reference answer omits mandatory contractual details, the legal exception to documented instructions, the controller’s choice between deletion and return, the statutory retention exception and the duty to report unlawful instructions.
- Decision: flag partly accepted, gold corrected.
- Note: The exceptions for legal requirements, the controller's choice and the content of the contract were missing. The duty to report unlawful instructions was rejected: it is a duty of the processor, not something the parties must agree.

### q67 (second check)

- ChatGPT: PROBLEM. The answer omits the limits on compensation, the capacity requirement for respecting refusal or withdrawal, and the requirement for express informed consent before a minor who reaches legal competence can continue participating.
- Decision: flag accepted, gold corrected.
- Note: The limit on compensation, the capacity condition for a refusal and the express consent of a minor were missing.

### q71 (second check)

- ChatGPT: PROBLEM. The answer correctly compares the maximum fines but omits that both turnover percentages refer to the preceding financial year.
- Decision: flag accepted, gold corrected.
- Note: The turnover is that of the preceding financial year and applies to undertakings.

### q75 (second check)

- ChatGPT: PROBLEM. The answer omits the MDR prohibition on acting as an installer and incorrectly extends the personal-use exception to purchasing devices for personal purposes.
- Decision: flag accepted, gold corrected.
- Note: Installing and buying were missing, and the exception for personal purposes covers only the use of devices, not buying them.

### q77 (second check)

- ChatGPT: PROBLEM. Article 6(1) establishes when an AI medical device qualifies as high-risk under that provision, but does not establish that this is the only possible basis for high-risk classification.
- Decision: flag accepted, gold corrected.
- Note: 'Only' was wrong: an AI medical device can also be high-risk under Annex III.

### q91 (second check)

- ChatGPT: PROBLEM. The cited paragraphs require appropriate accuracy but do not establish that the entire AI Act sets no minimum percentage.
- Decision: flag rejected, gold unchanged.
- Note: A no-fixed-value answer has to say that the act sets no figure (docs/ANNOTATION.md). The annotator checked this in the whole act; one passage cannot show it.

### q97 (second check)

- ChatGPT: PROBLEM. Annex XI does not establish an Act-wide energy limit’s absence, and the reference presents an optional estimation method as mandatory.
- Decision: flag partly accepted, gold corrected.
- Note: Where the consumption is unknown it 'may be based on' the computational resources; this is an option. That the act sets no limit was kept: a no-fixed-value answer has to say so.

### d04 (second check)

- ChatGPT: PROBLEM. The reference overlooks obligations arising from another legal act between the controller and processor and omits the requirement that the downstream instrument be governed by Union or Member State law.
- Decision: flag partly accepted, gold corrected.
- Note: The first instrument can also be another legal act. The mention of Union or Member State law was not added: it does not change the obligation.

### d12 (second check)

- ChatGPT: PROBLEM. The answer broadens the reporting provisions beyond serious incidents and omits that the minimum data set specifically concerns suspected serious incidents.
- Decision: flag accepted, gold corrected.
- Note: Point (b) covers serious incidents, the minimum data set is for suspected serious incidents and the typology is for specific devices.

### d24 (second check)

- ChatGPT: PROBLEM. The reference makes consideration of exit reports discretionary, whereas the passage requires the Commission and the Board to consider them as appropriate.
- Decision: flag accepted, gold corrected.
- Note: The act says 'shall take them into account, as appropriate'.

### d26 (second check)

- ChatGPT: PROBLEM. The reference broadens the scope to all requirements for high-risk AI systems, whereas the passage specifically limits it to requirements in the relevant Section.
- Decision: flag accepted, gold corrected.
- Note: The provision covers the requirements of Chapter III, Section 2.

### d29 (second check)

- ChatGPT: PROBLEM. The answer omits the qualification that Union and national information procedures apply where applicable.
- Decision: flag accepted, gold corrected.
- Note: The information rules apply 'where applicable'.

### d30 (second check)

- ChatGPT: PROBLEM. The answer omits that the obligation to investigate without delay arises following the reporting of the serious incident.
- Decision: flag accepted, gold corrected.
- Note: The duty follows the reporting of the serious incident.

### d31 (second check)

- ChatGPT: PROBLEM. The answer omits the MDR requirements concerning processing and handling of information and protection against unauthorised dissemination.
- Decision: flag accepted, gold corrected.
- Note: Processing, handling and dissemination were missing.

### d33 (second check)

- ChatGPT: PROBLEM. The passage establishes qualitative requirements but does not establish that the entire AI Act sets no numerical minimum.
- Decision: flag rejected, gold unchanged.
- Note: A no-fixed-value answer has to say that the act sets no figure (docs/ANNOTATION.md). The annotator checked this in the whole act; one passage cannot show it.

### d35 (second check)

- ChatGPT: PROBLEM. The passages explain how sample size is justified and assessed but do not establish that the MDR sets no minimum number of patients.
- Decision: flag rejected, gold unchanged.
- Note: A no-fixed-value answer has to say that the act sets no figure (docs/ANNOTATION.md). The annotator checked this in the whole act; one passage cannot show it.

## Items marked OK in the second check

q03, q05, q09, q11, q13, q25, q27, q29, q31, q41, q43, q45, q47, q49, q53, q61, q63, q69, q73, q79, q81, q83, d01, d02, d03, d05, d06, d07, d08, d09, d10, d11, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d25, d27, d28, d32, d34
