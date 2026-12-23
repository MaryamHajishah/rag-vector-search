# Gemini check of the answerable final questions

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

Each flag was checked by the primary annotator against the unit text. A flag was accepted when the reference answer or a key fact left out a condition, exception, qualifier or scope limit stated in the units, said something the units do not say, or did not answer the question as asked; corrections are in `final_adjudication.answers.jsonl` (source `gemini_check` for questions without an earlier block).

## Summary

- Answerable questions checked: 120
- OK: 92
- PROBLEM: 28 (accepted 27, partly accepted 1, rejected 0)

## Flags

### f12 (part s24)

- Gemini: PROBLEM. The reference answer omits the condition in MDR Article 46(9)(b) that another notified body must confirm its takeover and twelve-month assessment timeline in writing (instead phrasing it as actual completion), and by dropping "further" makes the twelve-month cap on three-month extensions sound like a cap on total validity.
- Decision: flag accepted, gold corrected.
- Note: Article 46(9)(b) requires another notified body to confirm in writing that it will take over and complete its assessment within twelve months, and the competent authority extends validity by further three-month periods that together may not exceed twelve months. Key fact and reference answer corrected.

### f16 (part s24)

- Gemini: PROBLEM. The reference answer omits that AI Act Article 13(3) applies specifically to high-risk AI systems and leaves out performance disclosures in the passages, namely pre-determined changes to performance (AI Act Article 13(3)(c)), links to the summary of safety and clinical performance (MDR Annex I, 23.4(d)), and claimed accuracy for devices with a measuring function (MDR Annex I, 23.4(h)).
- Decision: flag accepted, gold corrected.
- Note: the AI Act rule is for high-risk AI systems, and performance items in the same units were missing (pre-determined changes to the system and its performance, the link to the summary of safety and clinical performance, the claimed accuracy of a device with a measuring function). Key facts added and reference answer corrected.

### f32 (part s25)

- Gemini: PROBLEM. The reference answer adds facts not stated in the passage—that Chapter III, Section 2 covers high-risk AI systems, that the Commission adopts the acts, and that Regulation (EU) 2018/1139 is an aviation safety regulation—and omits that Article 108 only amends six specific articles.
- Decision: flag accepted, gold corrected.
- Note: the unit does not call Chapter III, Section 2 the requirements for high-risk AI systems, does not name the Commission or describe Regulation (EU) 2018/1139 as the aviation safety regulation, and limits the rule to acts under six named articles of that Regulation. Key fact and reference answer corrected.

### f33 (part s25)

- Gemini: PROBLEM. The reference answer omits the passage's exception allowing market surveillance authorities to permit real-world testing in derogation from Article 60(4), points (f) and (g), and adds a description of Article 60 not stated in the passage.
- Decision: flag accepted, gold corrected.
- Note: the unit adds that the authorities may allow testing in derogation from Article 60(4), points (f) and (g), and does not describe what Article 60 sets. Key fact added and corrected, reference answer corrected.

### f36 (part s26)

- Gemini: PROBLEM. The reference answer omits two conditions on Union or Member State law derogations in GDPR Article 89(2), namely that they are subject to the conditions and safeguards of Article 89(1) and that they must be necessary for the fulfilment of the research or statistical purposes.
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped that derogations under Article 89(2) are subject to the conditions and safeguards of Article 89(1) and must be necessary for the fulfilment of those purposes. Reference answer corrected.

### f38 (part s26)

- Gemini: PROBLEM. The reference answer changes "purposes of the processing or categories of processing" to "purposes and categories of processing", drops the requirement in GDPR Article 23(2)(f) that storage periods and safeguards take into account the nature, scope, and purposes of the processing, and narrows the Article 23(2)(h) exception from "may be prejudicial to" to "would defeat" the restriction's purpose.
- Decision: flag accepted, gold corrected.
- Note: the reference answer changed 'purposes of the processing or categories of processing', dropped that storage periods and safeguards take into account the nature, scope and purposes of the processing, and changed 'may be prejudicial to' into 'would defeat'. Reference answer corrected.

### f39 (part s26)

- Gemini: PROBLEM. The reference answer leaves out the GDPR Article 30(2)(c) requirement to identify the specific third country or international organisation for transfers, as well as the Article 30(2)(d) specification that the security measures are the technical and organisational ones referred to in Article 32(1).
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped the identification of the third country or international organisation and that the security measures are the technical and organisational ones of Article 32(1). Reference answer corrected.

### f41 (part s26)

- Gemini: PROBLEM. The reference answer omits "prospective provider" and "prospective deployer" from the actors a market surveillance authority may require to modify real-world testing under AI Act Article 76(3)(b).
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped the prospective provider and prospective deployer. Reference answer corrected.

### f45 (part s27)

- Gemini: PROBLEM. Because the question asks broadly about any device using human blood or plasma, the reference answer leaves out the condition in MDR Annex XI section 16 that this rule applies specifically to devices incorporating, as an integral part, a medicinal substance that would separately be considered a medicinal product derived from human blood or human plasma under the first subparagraph of Article 1(8).
- Decision: flag accepted, gold corrected.
- Note: the rule applies only to devices incorporating, as an integral part, a medicinal substance that, if used separately, would be a medicinal product derived from human blood or plasma, and the reference answer dropped that condition. Key fact and reference answer corrected.

### f49 (part s27)

- Gemini: PROBLEM. The reference answer leaves out "putting into service" for product manufacturers under AI Act Article 2(1)(e) and omits the qualifier "of AI systems" for importers and distributors under Article 2(1)(d).
- Decision: flag accepted, gold corrected.
- Note: product manufacturers are covered when placing on the market or putting into service, and importers and distributors are those of AI systems. Reference answer corrected.

### f56 (part s28)

- Gemini: PROBLEM. The reference answer leaves out conditions and exceptions from AI Act Article 111(2), namely that the Regulation applies earlier from 2 August 2026 if the system undergoes significant changes in its design, that Article 5 still applies without prejudice, and that systems referred to in paragraph 1 are excluded.
- Decision: flag accepted, gold corrected.
- Note: the same unit says that, without prejudice to Article 5, the AI Act applies to operators of high-risk AI systems (other than those in Article 111(1)) placed on the market before 2 August 2026 only if their design changes significantly from that date. Key fact added and reference answer corrected. Acceptable units re-tested against the corrected facts: AIA recital 177 does not state the limits for Article 5 and Article 111(1), so it is no longer acceptable.

### f59 (part s28)

- Gemini: PROBLEM. The reference answer claims the authorised representative is "named in its application," which the passage does not say (it only cross-references Annex IX, Section 2.2(b)), and omits the condition that the competent authority must consult the Member State authority that designated the notified body when the notified body is established in another Member State.
- Decision: flag accepted, gold corrected.
- Note: 'named in its application' is a gloss on the cross-reference to Annex IX, Section 2.2, and the competent authority must consult the authority that designated the notified body when that body is established in another Member State. Key fact added and corrected, reference answer corrected.

### f72 (part s30)

- Gemini: PROBLEM. In summarizing point (c) of AIA Article 89(2), the reference answer weakens the mandatory requirement to "should" and omits the qualifiers that the additional information is what the downstream provider considers relevant and that self-gathered information is included "where appropriate."
- Decision: flag accepted, gold corrected.
- Note: point (c) is part of what the complaint must indicate, covers information the downstream provider considers relevant, and includes self-gathered information 'where appropriate'. Key fact and reference answer corrected.

### f73 (part s30)

- Gemini: PROBLEM. The question asks only about expert panels, and the reference answer attributes the full list of clinical and technical testing areas to "the advice" without stating that MDR Article 106(11) refers jointly to advice provided by expert panels and expert laboratories.
- Decision: flag accepted, gold corrected.
- Note: Article 106(11) concerns advice from expert panels and expert laboratories, to which the Commission facilitates access for Member States, notified bodies and manufacturers; the reference answer named neither. Reference answer corrected.

### f80 (part s31)

- Gemini: PROBLEM. The reference answer omits key conditions and exceptions in MDR Articles 64(1) and 65, specifically that representative consent for incapacitated subjects applies when they have not given or refused consent before incapacity, that a capable minor's or incapacitated subject's explicit refusal must be respected, and that a minor participates in the consent procedure and must give express consent upon reaching legal competence during the investigation.
- Decision: flag accepted, gold corrected.
- Note: Article 64 covers incapacitated subjects who did not give or refuse consent before their incapacity, and both provisions require respecting the subject's or minor's explicit refusal; for minors, participation in the consent procedure and express consent on reaching legal competence were missing. Key facts added and corrected, reference answer corrected.

### f83 (part s31)

- Gemini: PROBLEM. The reference answer states that the other supervisory authorities concerned have two weeks to object under the same procedure, which the provided passage does not say because GDPR Article 60(5) only refers to the procedure in paragraph 4 without including the text of paragraph 4.
- Decision: flag accepted, gold corrected.
- Note: Article 60(5) subjects the revised draft to 'the procedure referred to in paragraph 4' within two weeks without stating that procedure. Key fact and reference answer corrected.

### f85 (part s32)

- Gemini: PROBLEM. The reference answer says "Only if" without stating the substantive conditions or implantable/class III scope of Article 61(4) (which is missing from the passages), and it also omits the passage's requirement that the device be demonstrated to be equivalent to an already marketed device.
- Decision: flag partly accepted, gold corrected.
- Note: the reference answer dropped that the rule is for a device demonstrated to be equivalent to an already marketed device of another manufacturer. The point that the Article 61(4) conditions are not stated was rejected: the unit refers to them without stating them. Reference answer corrected.

### f91 (part s32)

- Gemini: PROBLEM. The reference answer treats the 14-day period as running from the submission of the application as asked, whereas MDR Article 39(3) sets it from "the submission referred to in paragraph 2" (which under Article 39(2) is the national authority's preliminary assessment report, not the application).
- Decision: flag accepted, gold corrected.
- Note: the 14 days run from 'the submission referred to in paragraph 2', which is the submission of the preliminary assessment report (MDR:art:39:2), not of the application. Key fact added and corrected, reference answer corrected.

### f101 (part s34)

- Gemini: PROBLEM. The reference answer states that the certification body must be "accredited" and names the "European Data Protection Board," neither of which appears in the cited passage (GDPR Article 42(5) only refers to "the certification bodies referred to in Article 43" and "the Board").
- Decision: flag accepted, gold corrected.
- Note: Article 42(5) refers to the certification bodies of Article 43 and to the Board, not to 'accredited' bodies or the 'European Data Protection Board'. Key fact and reference answer corrected.

### f104 (part s34)

- Gemini: PROBLEM. The reference answer leaves out the explicit exceptions in AIA Article 50(2) for AI systems performing an assistive function for standard editing, not substantially altering deployer-provided input data or its semantics, or authorised by law for criminal law enforcement.
- Decision: flag accepted, gold corrected.
- Note: the same unit exempts AI systems that perform an assistive function for standard editing, do not substantially alter the deployer's input data or its semantics, or are authorised by law for criminal law enforcement. Key fact added and reference answer corrected.

### f105 (part s34)

- Gemini: PROBLEM. The reference answer turns "Once the assessment ... has been performed" into "As soon as" (adding an immediacy requirement not stated in AIA Article 27(3)) and describes Article 46(1) as an "emergency derogation," which the cited passage does not say.
- Decision: flag accepted, gold corrected.
- Note: Article 27(3) says 'once' the assessment has been performed (not 'as soon as'), and it refers to 'the case referred to in Article 46(1)' without calling it an emergency derogation. Key fact and reference answer corrected.

### f108 (part s35)

- Gemini: PROBLEM. The reference answer states that medical devices are covered by Section A of Annex I, which the passages do not say, and omits the "high-risk" scope limitation and the "in appropriate circumstances" condition from AIA Article 74(3).
- Decision: flag accepted, gold corrected.
- Note: the rule is for high-risk AI systems, the derogation applies 'in appropriate circumstances', and Article 74(3) does not name medical devices; the Annex I unit that lists the MDR (AIA:anx:I:s1:p2) is added. Key fact added and reference answer corrected.

### f109 (part s35)

- Gemini: PROBLEM. The reference answer omits the AIA Article 43(4) condition that the rule applies to high-risk AI systems that have already undergone a conformity assessment, and the passages do not establish that a class III medical device's AI model is a high-risk AI system.
- Decision: flag accepted, gold corrected.
- Note: Article 43(4) applies to high-risk AI systems that have already undergone a conformity assessment, and the units do not establish that the device's AI is high-risk, so the AI Act part must be conditional. Reference answer corrected.

### f110 (part s35)

- Gemini: PROBLEM. The reference answer omits the mandatory consultation of the Article 67 advisory forum under AIA Article 41(1) as well as the specific subject-matter scope limitations for common specifications under both AIA Article 41(1) and MDR Article 9(1).
- Decision: flag accepted, gold corrected.
- Note: under the AI Act the Commission must consult the advisory forum of Article 67 when drafting common specifications, and the subject matter of common specifications under both acts was missing; 'high-risk requirements' named Section 2 of Chapter III by a heading the unit does not show. Key facts and reference answer corrected.

### f111 (part s35)

- Gemini: PROBLEM. The reference answer states that AIA Article 74(8) covers high-risk biometric AI systems, whereas the passage only refers to point 1 of Annex III without stating that it covers biometrics.
- Decision: flag accepted, gold corrected.
- Note: Article 74(8) cites point 1 of Annex III without naming biometrics. Key fact and reference answer corrected.

### f113 (part s35)

- Gemini: PROBLEM. The reference answer states that Directive (EU) 2020/1828 covers representative actions for consumers' collective interests and that GDPR Articles 77 to 79 are rights to remedies, neither of which the passages say, and omits the GDPR Article 80(1) requirement that the not-for-profit body have statutory objectives in the public interest.
- Decision: flag accepted, gold corrected.
- Note: Article 110 does not describe Directive (EU) 2020/1828, Article 80(1) refers to the rights of Articles 77, 78 and 79 rather than 'rights to remedies', and the body must have statutory objectives in the public interest. Key facts and reference answer corrected.

### f121 (part s37)

- Gemini: PROBLEM. The reference answer omits the MDR Article 68(1) conditions that the inclusion decision must follow the clinical investigation plan and rest on scientific grounds to expect a direct clinically relevant benefit, and it replaces the requirement that the investigator certify unawareness of prior objections with the statement that the subject has not objected before.
- Decision: flag accepted, gold corrected.
- Note: the decision must be taken in accordance with the clinical investigation plan, there must be scientific grounds to expect a direct clinically relevant benefit, and the investigator must certify not being aware of prior objections. Reference answer corrected.

### f128 (part s38)

- Gemini: PROBLEM. The reference answer adds that a 72-hour deadline applies to the controller's notification to the supervisory authority, which is not stated in the provided passage.
- Decision: flag accepted, gold corrected.
- Note: the 72-hour rule for the controller's notification is in Article 33(1), not in the unit. Reference answer corrected.

## Items Gemini marked OK

f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f13, f14, f15, f17, f18, f19, f20, f31, f34, f35, f37, f40, f42, f43, f44, f46, f47, f48, f50, f51, f52, f53, f54, f55, f57, f58, f60, f61, f62, f63, f64, f65, f66, f67, f68, f69, f70, f71, f74, f75, f76, f77, f78, f79, f81, f82, f84, f86, f87, f88, f89, f90, f92, f93, f94, f95, f96, f97, f98, f99, f100, f102, f103, f106, f107, f112, f114, f115, f116, f117, f118, f119, f120, f122, f123, f124, f125, f126, f127, f129, f130
