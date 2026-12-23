# ChatGPT check of the final questions corrected after the Gemini check

The 28 final questions whose gold was corrected after the Gemini check (record 0025) were checked again on 22 December 2026 by a model of another family: ChatGPT (GPT-6.2, thinking effort High), in unpersonalized temporary chats with the training setting off. The 68 questions of all splits went in 15 parts, one new chat per part, with the same instruction as in `final_gemini_check_notes.md`. Each item showed the question, the full text of its gold units, the key facts and the reference answer. The primary annotator checked each flag against the unit text; corrections are in `final_adjudication.answers.jsonl`.

## Summary

- Questions checked: 28
- OK: 23
- PROBLEM: 5 (accepted 4, partly accepted 1, rejected 0)

## Flags

### f16

- ChatGPT: PROBLEM. The answer omits the known or foreseeable nature of risk circumstances, reasonably foreseeable misuse and, where appropriate, input-data or dataset specifications relevant to performance.
- Decision: flag partly accepted, gold corrected.
- Note: 'known or foreseeable' and foreseeable misuse were missing. Input-data specifications were rejected: they describe the data, not how well the device performs.

### f36

- ChatGPT: PROBLEM. The answer omits the qualification that the right to object under Article 21(6) concerns research or statistical processing pursuant to Article 89(1).
- Decision: flag accepted, gold corrected.
- Note: the right concerns research or statistical processing pursuant to Article 89(1).

### f80

- ChatGPT: PROBLEM. The reference answer omits the requirement that subjects must also be capable of assessing the relevant information for the explicit refusal or withdrawal provision to apply.
- Decision: flag accepted, gold corrected.
- Note: the subject must also be capable of assessing the information.

### f113

- ChatGPT: PROBLEM. The answer identifies the amendment to Directive (EU) 2020/1828 but does not explicitly answer whether consumer organisations can bring representative actions for AI Act infringements.
- Decision: flag accepted, gold corrected.
- Note: after the Gemini check the answer no longer said whether consumer organisations can bring such actions, and no unit in the corpus does: Article 110 only adds the AI Act to the Directive's annex. Question reworded to what the unit states.

### f121

- ChatGPT: PROBLEM. The answer omits the requirement that the subject cannot receive prior information and the requirement that the anticipated direct clinical benefit involve a measurable health-related improvement or improvement in diagnosis.
- Decision: flag accepted, gold corrected.
- Note: the subject must also be unable to receive prior information, and the expected benefit must be a measurable health-related improvement or lie in the diagnosis.

## Items ChatGPT marked OK

f12, f32, f33, f38, f39, f41, f45, f49, f56, f59, f72, f73, f83, f85, f91, f101, f104, f105, f108, f109, f110, f111, f128

# Second check: all 120 answerable final questions

On 22 December 2026, after the corrections above, all answerable questions were checked again with a stronger model: ChatGPT (GPT-6.3 Astra, thinking effort High). It is not offered in temporary chats, so normal chats were used, with the training setting off; the chats and files were deleted afterwards. The 250 questions of all splits went in 42 parts, one new chat per part, with the same instruction and item format. In some parts the model also searched the web. The primary annotator checked each flag against the unit text; corrections are in `final_adjudication.answers.jsonl`.

## Summary of the second check

- Questions checked: 120
- OK: 96
- PROBLEM: 24 (accepted 24, partly accepted 0, rejected 0)

## Flags of the second check

### f02 (second check)

- ChatGPT: PROBLEM. The answer omits the territorial limitation, the requirement to complete assessment without undue delay and the immediate cessation and disposal requirements following refusal.
- Decision: flag accepted, gold corrected.
- Note: The territory, the completion of the assessment and the immediate stop were missing.

### f06 (second check)

- ChatGPT: PROBLEM. The answer omits the alternative involving inadequate performance of an equivalent device and the requirement to justify any Annex I requirements not fully met in the public declaration.
- Decision: flag accepted, gold corrected.
- Note: The performance condition, the justification for unmet requirements and the information duty were shortened too far.

### f08 (second check)

- ChatGPT: PROBLEM. The answer omits the scope and context of processing as mandatory considerations and fails to specify that the design obligation applies to the controller.
- Decision: flag accepted, gold corrected.
- Note: Scope, context and the role of the controller were missing.

### f09 (second check)

- ChatGPT: PROBLEM. The answer omits that referral to the consistency mechanism is also mandatory if the lead authority considers an objection irrelevant or insufficiently reasoned.
- Decision: flag accepted, gold corrected.
- Note: The matter also goes to the consistency mechanism if the lead authority finds the objection not relevant or reasoned.

### f10 (second check)

- ChatGPT: PROBLEM. The answer omits that mitigation measures require an evaluation raising serious and substantiated concern about a systemic risk at Union level.
- Decision: flag accepted, gold corrected.
- Note: Mitigation measures need an evaluation that raised serious and substantiated concern of a systemic risk at Union level. AI Act recital 164 does not state the condition for mitigation measures and is no longer acceptable for Article 93(1).

### f11 (second check)

- ChatGPT: PROBLEM. The answer overlooks potentially shorter deadlines under Union harmonisation legislation and makes notification of the notified body unconditional.
- Decision: flag accepted, gold corrected.
- Note: The deadline is the shorter of 15 working days or the period in the harmonisation legislation, and the notified body is informed where applicable.

### f13 (second check)

- ChatGPT: PROBLEM. The answer omits that MDR confidentiality applies unless otherwise provided by the Regulation and without prejudice to existing national confidentiality provisions and practices.
- Decision: flag accepted, gold corrected.
- Note: Article 109(1) starts with 'unless otherwise provided for' and keeps national confidentiality rules.

### f15 (second check)

- ChatGPT: PROBLEM. The answer incorrectly describes the standards themselves as published in the Official Journal and omits the precise limits of the AI Act provisions covered by the presumption.
- Decision: flag accepted, gold corrected.
- Note: The references of the standards are published, not the standards, and the presumption covers named parts of the AI Act.

### f42 (second check)

- ChatGPT: PROBLEM. The answer omits that both institutions must inform the Commission of their decision not to object for early entry into force.
- Decision: flag accepted, gold corrected.
- Note: Both institutions must inform the Commission.

### f51 (second check)

- ChatGPT: PROBLEM. The answer omits that the objection period begins upon receipt of the notification, which matters for calculating the deadline.
- Decision: flag accepted, gold corrected.
- Note: The period runs from the receipt of the notification.

### f57 (second check)

- ChatGPT: PROBLEM. The answer omits the Section 2 conformity limitation and the Article 79(1) qualification governing reportable risks.
- Decision: flag accepted, gold corrected.
- Note: The requirements are those of Section 2, and the risk is defined in Article 79(1).

### f58 (second check)

- ChatGPT: PROBLEM. The answer implies a mandatory sequence of report sections, whereas the passage specifies minimum contents without prescribing their order.
- Decision: flag accepted, gold corrected.
- Note: The act sets minimum contents, not an order.

### f71 (second check)

- ChatGPT: PROBLEM. The answer omits the condition that the mitigation commitments must address a systemic risk at Union level.
- Decision: flag accepted, gold corrected.
- Note: The measures must address a systemic risk at Union level.

### f96 (second check)

- ChatGPT: PROBLEM. The answer omits the condition that urgent action must be needed to protect data subjects’ rights and freedoms.
- Decision: flag accepted, gold corrected.
- Note: The urgent need is to protect data subjects' rights and freedoms.

### f100 (second check)

- ChatGPT: PROBLEM. The answer mentions detecting anomalies, dysfunctions and unexpected performance but omits the requirement to address them.
- Decision: flag accepted, gold corrected.
- Note: The key fact has 'detect and address'.

### f106 (second check)

- ChatGPT: PROBLEM. The answer omits the MDR Article 20(1) exclusion for custom-made and investigational devices.
- Decision: flag accepted, gold corrected.
- Note: Custom-made and investigational devices are excluded.

### f107 (second check)

- ChatGPT: PROBLEM. The answer omits the high-risk qualification, the requirement that other applicable legislation also mandates a declaration and the MDR qualification concerning aspects it does not cover.
- Decision: flag accepted, gold corrected.
- Note: The conditions of both provisions were missing.

### f109 (second check)

- ChatGPT: PROBLEM. The wording “it must approve the change” implies mandatory approval, whereas the notified body assesses the change and decides whether a supplement or a new conformity assessment is required.
- Decision: flag accepted, gold corrected.
- Note: 'It must approve' could be read as a duty to approve.

### f115 (second check)

- ChatGPT: PROBLEM. The passage requires the AI Office to develop a questionnaire template but does not establish that one already exists.
- Decision: flag accepted, gold corrected.
- Note: The act requires a template to be developed. It does not show that one exists.

### f119 (second check)

- ChatGPT: PROBLEM. The answer omits that alternative compensation arrangements must be equivalent in purpose and that the obligation concerns investigations conducted within the Member State’s territory.
- Decision: flag accepted, gold corrected.
- Note: Other arrangements must be equivalent in purpose, and the duty covers investigations on the Member State's territory.

### f120 (second check)

- ChatGPT: PROBLEM. The answer describes the required outcomes but omits the controller’s obligation to implement appropriate technical and organisational measures.
- Decision: flag accepted, gold corrected.
- Note: Article 25(2) requires appropriate technical and organisational measures.

### f121 (second check)

- ChatGPT: PROBLEM. The wording “other serious condition” does not clearly preserve the MDR requirement that this condition must also be sudden.
- Decision: flag accepted, gold corrected.
- Note: The other condition must also be sudden.

### f122 (second check)

- ChatGPT: PROBLEM. The MDR definition allows either authorisation or agreement from the legally designated representative, but the answer omits agreement.
- Decision: flag accepted, gold corrected.
- Note: The definition says 'authorisation or agreement'.

### f126 (second check)

- ChatGPT: PROBLEM. The answer broadens the bias examination requirement by replacing “likely to affect” with “could affect.”
- Decision: flag accepted, gold corrected.
- Note: The act says 'likely to affect'.

## Items marked OK in the second check

f01, f03, f04, f05, f07, f12, f14, f16, f17, f18, f19, f20, f31, f32, f33, f34, f35, f36, f37, f38, f39, f40, f41, f43, f44, f45, f46, f47, f48, f49, f50, f52, f53, f54, f55, f56, f59, f60, f61, f62, f63, f64, f65, f66, f67, f68, f69, f70, f72, f73, f74, f75, f76, f77, f78, f79, f80, f81, f82, f83, f84, f85, f86, f87, f88, f89, f90, f91, f92, f93, f94, f95, f97, f98, f99, f101, f102, f103, f104, f105, f108, f110, f111, f112, f113, f114, f116, f117, f118, f123, f124, f125, f127, f128, f129, f130
