# Gemini check of the answerable validation questions

Every answerable question of the merged gold (after the second annotation, its adjudication, the spot check and the condition sweep) was sent to Gemini in the Gemini app (model "Neon", thinking level "High", the project owner's Pro plan) on 21 and 22 December 2026. The 250 answerable questions of all splits went in 38 parts of at most 8 items, one new chat per part. Each item showed the question, the full text of its gold units, the key facts and the reference answer. Gemini's raw replies are kept outside the repository with the parts.

Instruction given at the top of every part:

```
You are checking a test set for a question-answering system about three EU acts: the AI Act (Regulation (EU)
2024/1689), the GDPR (Regulation (EU) 2016/679) and the Medical Device Regulation (Regulation (EU) 2017/745). Below
are 7 items. An answerable item has a question, the passages the answer is based on, the key facts and a reference
answer. An item marked NOT COVERED has a question and the reason why the three acts do not answer it.
For each item write one line: the item id, then OK or PROBLEM, then one sentence.
- Answerable item: PROBLEM if the reference answer says something the passages do not say, leaves out a condition
  or exception from the passages that the question needs, or does not answer the question as asked.
- NOT COVERED item: PROBLEM if you know a provision of one of the three acts that answers the question; name it.
Do not rewrite the answers.
```

Each flag was checked by the primary annotator against the unit text. A flag was accepted when the reference answer or a key fact left out a condition, exception, qualifier or scope limit stated in the units, said something the units do not say, or did not answer the question as asked; corrections are in `validation_adjudication.answers.jsonl` (source `gemini_check` for questions without an earlier block).

## Summary

- Answerable questions checked: 55
- OK: 36
- PROBLEM: 19 (accepted 16, partly accepted 2, rejected 1)

## Flags

### q08 (part s13)

- Gemini: PROBLEM. The reference answer states that below age 16 "a parent" must give or authorise consent, whereas GDPR Article 8(1) specifies "the holder of parental responsibility over the child," which is legally distinct from a parent.
- Decision: flag accepted, gold corrected.
- Note: Article 8(1) requires consent from the holder of parental responsibility, not 'a parent'. Reference answer corrected.

### q16 (part s14)

- Gemini: PROBLEM. The reference answer misstates Article 6(3)(c) as "without replacing human review" instead of not replacing or influencing a previously completed human assessment without proper human review, lists only broad area headings rather than the specific Annex III use cases for most categories, and omits key Annex III conditions and exceptions including the safety-component limit for critical infrastructure, the travel-document verification exception in point 7(d), and the exclusion of indirect or administrative political campaign tools in point 8(b).
- Decision: flag accepted, gold corrected.
- Note: the Article 6(3)(c) condition was misstated, and the reference answer listed only area headings although the key facts list the use cases with their limits (safety components of critical infrastructure, no travel-document verification, no administrative campaign tools). Key facts and reference answer corrected.

### q18 (part s14)

- Gemini: PROBLEM. The reference answer omits required conditions and disclosures from Articles 13 and 14, including the controller's representative and the "where applicable" qualifier for the DPO, transfers to international organisations and the existence or absence of an adequacy decision (and how to obtain safeguards), the fallback criteria for determining the storage period, and the Article 22(1) and (4) scope, profiling, and significance and envisaged consequences of automated decision-making.
- Decision: flag accepted, gold corrected.
- Note: qualifiers were dropped (the representative and the DPO 'where applicable', transfers to international organisations, the existence or absence of an adequacy decision and how to obtain a copy of the safeguards, the criteria for the storage period, profiling and the significance and consequences of automated decisions). Key facts and reference answer corrected.

### q22 (part s15)

- Gemini: PROBLEM. The reference answer states that distributors must check "the importer's details" even though MDR Article 13(3) is not in the passages, and it omits the Article 14(2) limitation that representative sampling may be used only for points (a), (b), and (d) and not for point (c).
- Decision: flag accepted, gold corrected.
- Note: the distributor check refers to Article 13(3), which the units do not state ('the importer's details' was a gloss), and representative sampling is allowed only for points (a), (b) and (d). Key fact and reference answer corrected.

### q26 (part s15)

- Gemini: PROBLEM. The reference answer describes AI Act Article 13 as "the provider's" information and "(the instructions for use)", neither of which is stated in the provided passages.
- Decision: flag accepted, gold corrected.
- Note: 'the provider's' and 'the instructions for use' are not in Article 26(9). Key fact and reference answer corrected.

### q28 (part s16)

- Gemini: PROBLEM. The reference answer states that a supermarket's face recognition is not prohibited under the AI Act while omitting the Article 5(1)(e) prohibition in the passages on creating or expanding facial recognition databases through untargeted scraping of facial images from the internet or CCTV footage, as well as the Annex III point 1(a) exclusion for biometric verification and the GDPR Article 9(2) conditions on consent and substantial public interest.
- Decision: flag accepted, gold corrected.
- Note: 'not prohibited' ignored the Article 5(1)(e) ban in the same unit on building facial recognition databases by untargeted scraping from the internet or CCTV footage, and the Article 9(2) exceptions lost their conditions (consent unless law rules it out; substantial public interest on the basis of proportionate law with suitable measures). The Annex III verification carve-out does not apply to identifying shoppers and was not added. Key facts and reference answer corrected.

### q30 (part s16)

- Gemini: PROBLEM. The reference answer states that AI Act notifications cover incidents infringing Union law obligations that protect fundamental rights even though the provided passages never state what Article 3(49)(c) covers, and it also drops the "high-risk" qualifier in AI Act Article 73(10) and the "made available on the Union market" scope in MDR Article 87(1).
- Decision: flag accepted, gold corrected.
- Note: Article 73(10) cites Article 3(49)(c) without stating it, so the definition unit (AIA:art:3:p5) is added; the reference answer also dropped 'high-risk' and the MDR scope 'made available on the Union market'. Key fact added and reference answer corrected.

### q46 (part s17)

- Gemini: PROBLEM. The reference answer refers to a "remote biometric identification system," which the cited passage does not state because it only cross-references point 1(a) of Annex III without including Annex III.
- Decision: flag accepted, gold corrected.
- Note: Article 14(5) cites point 1(a) of Annex III without naming remote biometric identification. Key fact and reference answer corrected.

### q48 (part s17)

- Gemini: PROBLEM. The reference answer claims "Usually not," which is unsupported by the passages, drops "and offences" from the criminal-data exception, and does not address whether the record must be in writing as the question asks.
- Decision: flag partly accepted, gold corrected.
- Note: 'Usually not' is a judgement the unit does not make, and 'and offences' was dropped. The point that the answer must say whether the record is written was rejected: the question asks whether a record must be kept. Reference answer corrected.

### q58 (part s17)

- Gemini: PROBLEM. The reference answer leaves the distributor verification obligations in Article 16(b), Article 16(c), and Article 23(3) unexplained as bare cross-references, omits the "as applicable" and "their respective obligations" qualifiers from Article 24(1), and states that the provider affixed the CE marking even though Article 23(1)(c) only states that the system bears it.
- Decision: flag partly accepted, gold corrected.
- Note: the unit says the system bears the CE marking (not that the provider affixed it), and 'as applicable' and 'respective' were dropped. The point about bare cross-references was rejected: the unit itself gives them. Key fact and reference answer corrected.

### q60 (part s18)

- Gemini: PROBLEM. The reference answer omits that Articles 60 and 61 apply specifically to testing outside AI regulatory sandboxes, leaves out the law enforcement exception to informed consent in Article 60(4)(i), and omits Article 61(1) details including other rights and guarantees regarding participation, the expected duration of the subject's participation, and the provider's legal representative as a contact option.
- Decision: flag accepted, gold corrected.
- Note: the rules apply to testing outside AI regulatory sandboxes, the law-enforcement exception to consent in Article 60(4)(i) (same unit) was missing, and Article 61(1) items were narrowed (rights and guarantees, the provider or its legal representative). Key facts added and corrected, reference answer corrected.

### q62 (part s18)

- Gemini: PROBLEM. The reference answer leaves out the condition in GDPR Article 39(1)(c) that the DPO provides advice on data protection impact assessments "where requested", and also omits monitoring compliance with other Union or Member State data protection provisions under Article 39(1)(b) and consulting where appropriate on other matters under Article 39(1)(e).
- Decision: flag accepted, gold corrected.
- Note: DPIA advice is given 'where requested', monitoring also covers other Union or Member State data protection provisions, and Article 39(1)(e) adds consulting where appropriate on any other matter. Key fact and reference answer corrected.

### q68 (part s18)

- Gemini: PROBLEM. The reference answer omits the custom-made device exception stated in all three MDR passages and the "provided that they have not already registered" condition in Article 31(1), and names the "economic operator registration system" even though Article 31(1) only cites "the electronic system referred to in Article 30".
- Decision: flag accepted, gold corrected.
- Note: the custom-made exception applies to all three provisions, Article 31(1) applies unless the manufacturer has already registered, and 'economic operator registration system' is not the unit's wording. Key facts and reference answer corrected.

### q70 (part s18)

- Gemini: PROBLEM. The reference answer states facts not in the passages—that the MDR is covered by Section A of Annex I of the AI Act and that the paragraph 3 template is a "Commission" template—and omits the Article 72(4) condition that the option applies specifically to high-risk AI systems where both a post-market monitoring system and plan are already established.
- Decision: flag accepted, gold corrected.
- Note: Article 72(4) neither names the MDR nor calls the template the Commission's, and the 'Yes' needed the high-risk condition and the existing system and plan. The Annex I unit that lists the MDR (AIA:anx:I:s1:p2) is added. Key facts and reference answer corrected.

### q72 (part s19)

- Gemini: PROBLEM. The reference answer states that reuse is allowed "only" within Article 59 of the AI Act, omitting GDPR Article 5(1)(b)'s exception for archiving, research, or statistical purposes under Article 89(1), omitting the Article 59(1)(b) condition that the data be necessary to comply with Chapter III, Section 2 requirements, and presenting Article 59(1)(a)'s closed list of five public-interest areas as non-exhaustive examples.
- Decision: flag accepted, gold corrected.
- Note: the GDPR exception for archiving, research and statistics under Article 89(1) was dropped, the necessity condition of Article 59(1)(b) was missing, and the closed list of five areas was written as examples. Key fact and reference answer corrected.

### q80 (part s19)

- Gemini: PROBLEM. The reference answer gives an unqualified "Yes" that pre-withdrawal data can still be used while omitting the MDR Article 62(5) caveat that this is "without prejudice to Directive 95/46/EC" (EU data protection law) and omitting the GDPR Article 7(3) requirement to inform the data subject of the right to withdraw before giving consent.
- Decision: flag accepted, gold corrected.
- Note: the MDR rule applies without prejudice to Directive 95/46/EC, and Article 7(3) also requires informing the data subject of the right to withdraw before consent is given. Key facts and reference answer corrected.

### v04 (part s20)

- Gemini: PROBLEM. The reference answer omits two qualifications from the passage, namely that Article 60 applies to real-world testing outside AI regulatory sandboxes and that withdrawing informed consent does not affect activities already carried out.
- Decision: flag accepted, gold corrected.
- Note: the rule applies to testing outside AI regulatory sandboxes, and the unit adds that withdrawal does not affect activities already carried out. Key fact added and reference answer corrected.

### v10 (part s21)

- Gemini: PROBLEM. The reference answer leaves out the condition in Article 16(2)(a) and (b) that the device must already be placed on the market and changes "changes to the outer packaging ... including a change of pack size" into "changing the outer packaging or pack size".
- Decision: flag accepted, gold corrected.
- Note: both cases apply to a device already placed on the market, point (a) also covers further information needed to market the device, and point (b) covers changes to the outer packaging including a change of pack size. Reference answer corrected.

### v14 (part s21)

- Gemini: PROBLEM. The reference answer asserts that the AI Act sets no number of staff, which the cited passage (Article 17(2)) does not state because it never mentions staffing numbers and only requires implementation of the unquoted paragraph 1 aspects to be proportionate to the provider's organisation size.
- Decision: flag rejected, gold unchanged.
- Note: flag rejected. v14 is a no-fixed-value question; stating that the AI Act sets no number and giving the proportionality rule of Article 17(2) is the intended answer for that question type.

## Items Gemini marked OK

q02, q04, q06, q10, q12, q14, q20, q24, q32, q42, q44, q50, q52, q54, q56, q64, q66, q74, q76, q78, q82, q90, v01, v02, v03, v05, v06, v07, v08, v09, v11, v12, v13, v15, v16, v17
