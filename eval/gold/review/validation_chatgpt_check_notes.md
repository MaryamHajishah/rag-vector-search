# ChatGPT check of the validation questions corrected after the Gemini check

The 18 validation questions whose gold was corrected after the Gemini check (record 0025) were checked again on 22 December 2026 by a model of another family: ChatGPT (GPT-6.2, thinking effort High), in unpersonalized temporary chats with the training setting off. The 68 questions of all splits went in 15 parts, one new chat per part, with the same instruction as in `validation_gemini_check_notes.md`. Each item showed the question, the full text of its gold units, the key facts and the reference answer. The primary annotator checked each flag against the unit text; corrections are in `validation_adjudication.answers.jsonl`.

## Summary

- Questions checked: 18
- OK: 10
- PROBLEM: 8 (accepted 5, partly accepted 1, rejected 2)

## Flags

### q16

- ChatGPT: PROBLEM. The reference answer omits emergency healthcare patient triage, insurance risk assessment, the lawful-use qualifications for certain Annex III categories and several limitations on listed use cases, while overgeneralising the profiling rule beyond Annex III systems.
- Decision: flag partly accepted, gold corrected.
- Note: the profiling rule applies only to Annex III systems, and patient triage, insurance risk assessment and the condition that the use is permitted by law (biometrics, law enforcement, migration) were missing. Further detail of single use cases was rejected: the question asks which use cases are listed.

### q18

- ChatGPT: PROBLEM. The answer omits the requirement to specify whether providing data is statutory, contractual or necessary to enter into a contract, and that withdrawing consent does not affect the lawfulness of prior processing.
- Decision: flag accepted, gold corrected.
- Note: whether the data are a statutory, contractual or pre-contractual requirement, and that withdrawal does not affect earlier processing, were missing.

### q22

- ChatGPT: PROBLEM. The answer omits the "where applicable" qualification for distributors notifying the authorised representative and fails to include having reason to believe that a device is non-compliant as a trigger for withholding it.
- Decision: flag accepted, gold corrected.
- Note: distributors inform the authorised representative only where applicable, and 'has reason to believe' is a trigger of its own.

### q28

- ChatGPT: PROBLEM. The reference answer omits that processing must be necessary for reasons of substantial public interest and that the applicable law must respect the essence of the right to data protection.
- Decision: flag accepted, gold corrected.
- Note: the public-interest exception requires necessity, and the law must respect the essence of the right to data protection.

### q30

- ChatGPT: PROBLEM. The reference answer omits that exempt expected side-effects must be documented specifically in the product information and quantified in the technical documentation.
- Decision: flag accepted, gold corrected.
- Note: where the side-effects must be documented and quantified was in the key fact but not in the reference answer.

### q72

- ChatGPT: PROBLEM. The answer omits several mandatory conditions and exceptions under Article 59(1), including prompt risk mitigation, prospective provider control, restrictions on sharing originally collected data, preservation of data subjects' rights, retention deadlines, documentation requirements and publication exceptions.
- Decision: flag rejected, gold unchanged.
- Note: flag rejected. The question asks whether the reuse is possible. The answer says that all conditions of Article 59 must be met and introduces its list with 'include', so it does not claim to be complete.

### q80

- ChatGPT: PROBLEM. The MDR portion fails to specify that the continued use of previously obtained data applies to data obtained on the basis of informed consent before its withdrawal.
- Decision: flag accepted, gold corrected.
- Note: the data are those obtained on the basis of informed consent.

### v10

- ChatGPT: PROBLEM. The answer omits the requirement under Article 16(2)(a) that the manufacturer's information be provided in accordance with Section 23 of Annex I.
- Decision: flag rejected, gold unchanged.
- Note: flag rejected. 'In accordance with Section 23 of Annex I' only says which manufacturer's information is meant; the annotation rules let a cross-reference be left out.

## Items ChatGPT marked OK

q08, q26, q46, q48, q58, q60, q62, q68, q70, v04

## Acceptable units removed without a flag

- q20: Acceptable units re-tested against the corrected facts: GDPR recital 90 says 'in such cases' without stating the trigger. No longer acceptable.
- q26: Acceptable units re-tested against the corrected facts: GDPR recital 90 says 'in such cases' without stating the trigger. No longer acceptable.

# Second check: all 55 answerable validation questions

On 22 December 2026, after the corrections above, all answerable questions were checked again with a stronger model: ChatGPT (GPT-6.3 Astra, thinking effort High). It is not offered in temporary chats, so normal chats were used, with the training setting off; the chats and files were deleted afterwards. The 250 questions of all splits went in 42 parts, one new chat per part, with the same instruction and item format. In some parts the model also searched the web. The primary annotator checked each flag against the unit text; corrections are in `validation_adjudication.answers.jsonl`.

## Summary of the second check

- Questions checked: 55
- OK: 37
- PROBLEM: 18 (accepted 10, partly accepted 2, rejected 6)

## Flags of the second check

### q06 (second check)

- ChatGPT: PROBLEM. The answer omits that the notification obligation applies specifically to the controller, which matters because the question refers generally to a company.
- Decision: flag accepted, gold corrected.
- Note: The duty is on the controller.

### q16 (second check)

- ChatGPT: PROBLEM. The reference answer omits alternative dispute resolution and referendums under Annex III(8) and fails to specify that task allocation under Annex III(4)(b) must be based on individual behaviour, personal traits or characteristics.
- Decision: flag accepted, gold corrected.
- Note: Alternative dispute resolution, referendums and the basis of the task allocation were missing.

### q18 (second check)

- ChatGPT: PROBLEM. The answer extends the disclosure requirement to all automated decision-making, whereas the passages specify decisions covered by Article 22(1) and (4).
- Decision: flag accepted, gold corrected.
- Note: The unit covers the automated decision-making of Article 22(1) and (4).

### q22 (second check)

- ChatGPT: PROBLEM. The answer omits that importers must verify that labelling complies with the MDR and that only the required instructions for use must accompany the device.
- Decision: flag accepted, gold corrected.
- Note: The labelling must follow the MDR, and the instructions are the 'required' ones.

### q24 (second check)

- ChatGPT: PROBLEM. The answer omits documented access, confidentiality obligations, deletion at whichever event occurs first, and recording why other data could not achieve the objective.
- Decision: flag accepted, gold corrected.
- Note: Conditions of points (c), (e) and (f) were missing.

### q28 (second check)

- ChatGPT: PROBLEM. The answer omits the requirement for specific technical processing enabling unique identification and the exclusion of biometric verification used solely to confirm a claimed identity.
- Decision: flag partly accepted, gold corrected.
- Note: Facial images are biometric data only after specific technical processing that allows or confirms identification. The exclusion of mere verification was rejected: recognising shoppers is identification.

### q48 (second check)

- ChatGPT: PROBLEM. The answer explains the exemption but fails to address the written format required by Article 30(3), which is missing from the passages.
- Decision: flag rejected, gold unchanged.
- Note: The question asks whether the record must be kept, not in what form.

### q58 (second check)

- ChatGPT: PROBLEM. The answer omits that importers must verify that the technical documentation complies with Article 11 and Annex IV.
- Decision: flag rejected, gold unchanged.
- Note: Article 11 and Annex IV are cross-references and may be left out.

### q64 (second check)

- ChatGPT: PROBLEM. The answer broadens the jurisdictional exception by omitting that the public authority must be one of a Member State.
- Decision: flag accepted, gold corrected.
- Note: The exception covers a public authority of a Member State.

### q66 (second check)

- ChatGPT: PROBLEM. The answer omits the explicit requirements to maintain and update the system and to implement and monitor preventive and corrective actions.
- Decision: flag accepted, gold corrected.
- Note: The reference answer had dropped parts of both key facts.

### q72 (second check)

- ChatGPT: PROBLEM. The answer omits safeguards concerning provider control, data subjects’ rights, sharing of original data, retention deadlines and exceptions to logging and publication requirements.
- Decision: flag partly accepted, gold corrected.
- Note: The deletion rule was too vague. The other points were rejected: the list is introduced with 'include'.

### q74 (second check)

- ChatGPT: PROBLEM. The passages establish two representative roles without requiring two distinct representatives, and the answer assumes the company has no EU establishment.
- Decision: flag accepted, gold corrected.
- Note: The acts require two designations, not two different persons, and Article 27 applies only without an establishment in the Union.

### q78 (second check)

- ChatGPT: PROBLEM. The answer omits the “where appropriate” qualification for AI-specific safeguards and the GDPR requirements to consider the scope and context of processing.
- Decision: flag accepted, gold corrected.
- Note: 'Where appropriate', 'as appropriate', scope and context were missing.

### v10 (second check)

- ChatGPT: PROBLEM. The answer omits the requirement that the manufacturer’s information comply with Section 23 of Annex I.
- Decision: flag rejected, gold unchanged.
- Note: Section 23 of Annex I is a cross-reference, as decided in the first ChatGPT check.

### v13 (second check)

- ChatGPT: PROBLEM. The answer presents the alternative judicial procedure as mandatory, whereas GDPR Article 83(9) makes it optional.
- Decision: flag accepted, gold corrected.
- Note: Article 83(9) says 'may be applied'.

### v14 (second check)

- ChatGPT: PROBLEM. The passage specifies proportionality but does not establish that the entire AI Act sets no staffing requirement.
- Decision: flag rejected, gold unchanged.
- Note: A no-fixed-value answer has to say that the act sets no figure (docs/ANNOTATION.md). The annotator checked this in the whole act; one passage cannot show it.

### v15 (second check)

- ChatGPT: PROBLEM. The passage requires conciseness but does not establish that the entire GDPR sets no maximum length.
- Decision: flag rejected, gold unchanged.
- Note: A no-fixed-value answer has to say that the act sets no figure (docs/ANNOTATION.md). The annotator checked this in the whole act; one passage cannot show it.

### v16 (second check)

- ChatGPT: PROBLEM. The passage specifies the storage obligation but does not establish that the entire MDR sets no retention period.
- Decision: flag rejected, gold unchanged.
- Note: A no-fixed-value answer has to say that the act sets no figure (docs/ANNOTATION.md). The annotator checked this in the whole act; one passage cannot show it.

## Items marked OK in the second check

q02, q04, q08, q10, q12, q14, q20, q26, q30, q32, q42, q44, q46, q50, q52, q54, q56, q60, q62, q68, q70, q76, q80, q82, q90, v01, v02, v03, v04, v05, v06, v07, v08, v09, v11, v12, v17
