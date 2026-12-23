# Gemini check of the answerable dev questions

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

Each flag was checked by the primary annotator against the unit text. A flag was accepted when the reference answer or a key fact left out a condition, exception, qualifier or scope limit stated in the units, said something the units do not say, or did not answer the question as asked; corrections are in `dev_adjudication.answers.jsonl` (source `gemini_check` for questions without an earlier block).

## Summary

- Answerable questions checked: 75
- OK: 52
- PROBLEM: 23 (accepted 22, partly accepted 0, rejected 1)

## Flags

### q01 (part s01)

- Gemini: PROBLEM. The reference answer omits several statutory conditions and limits from Article 5(1), including "purposefully" for manipulative or deceptive techniques, "or disproportionate" for social scoring, "from the internet or CCTV footage" for facial scraping, the specific crimes restricting the "specific victims" exception, and the Annex II and four-year sentence threshold for locating suspects.
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped 'purposefully', 'or disproportionate', 'from the internet or CCTV footage', the victim types and 'physical safety'; the key fact on real-time biometric identification lacked the Annex II and four-year threshold of Article 5(1)(h)(iii). Key fact and reference answer corrected.

### q07 (part s01)

- Gemini: PROBLEM. The reference answer introduces details not present in the provided passages by expanding Articles 21(2) and 8(1) into "direct marketing" and "offered to a child," and also omits the "exercise of official authority" exception from Article 17(3)(b).
- Decision: flag accepted, gold corrected.
- Note: 'direct marketing' and 'offered to a child' interpret cross-references (Articles 21(2) and 8(1)) that the units do not contain, and the reference answer dropped 'official authority'. Key fact and reference answer corrected.

### q15 (part s02)

- Gemini: PROBLEM. The reference answer adds descriptions not present in the passages (identifying Annex III points 5(b) and (c) as credit-scoring and life or health insurance systems and point 2 as critical-infrastructure systems) and omits key conditions from the passages, including that log retention applies only to logs under the deployer's control unless Union or national law provides otherwise and that informing natural persons applies to Annex III systems making or assisting decisions.
- Decision: flag accepted, gold corrected.
- Note: 'credit-scoring', 'life and health insurance' and 'critical-infrastructure' named Annex III points the units cite only by number, log retention lost 'under their control' and 'unless Union or national law provides otherwise', and the duty to inform people was not limited to Annex III systems that make or assist decisions. Key fact and reference answer corrected.

### q19 (part s02)

- Gemini: PROBLEM. For the last-resort derogation under Article 49(1), the reference answer omits the essential condition that the controller's compelling legitimate interests must not be overridden by the interests or rights and freedoms of the data subject (as well as the requirement to assess all surrounding circumstances), and it omits the statutory consultation conditions required for transfers from a public register under Article 49(1)(g).
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped the conditions of the last-resort derogation that the controller's interests are not overridden by the data subject's interests or rights and that it has assessed all the circumstances, and the public-register derogation lacked its condition on the legal rules for consultation. Key fact and reference answer corrected.

### q23 (part s03)

- Gemini: PROBLEM. The reference answer goes beyond the passages by claiming medical-device AI is high-risk under the AI Act only if it requires a third-party conformity assessment (Article 6(1) does not state that it is the sole high-risk route in the Act) and leaves out the MDR Rule 11 condition that class IIa monitoring software must specifically monitor physiological processes.
- Decision: flag accepted, gold corrected.
- Note: Article 6(1) is one route to high-risk status ('only if' overstated it, since Annex III is another), and the reference answer dropped 'physiological processes' from Rule 11. Key fact and reference answer corrected.

### q25 (part s03)

- Gemini: PROBLEM. The reference answer omits the AI Act Article 86(1) condition that the decision must produce legal effects or similarly significantly affect the person (and applies to decisions based on the output of an AI system evaluating a natural person's creditworthiness), and cites Annex III "point 5(b)" even though the point 5 heading is missing from the provided passage.
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped Article 86(1)'s condition that the decision produces legal effects or similarly significantly affects the person, and cited 'point 5(b)', which the unit text does not show. Key fact and reference answer corrected.

### q29 (part s04)

- Gemini: PROBLEM. The reference answer states that a safety component of a medical device is high-risk "only where" the device must undergo a third-party conformity assessment under the MDR, which goes beyond the text of AIA Article 6(1) and overlooks other high-risk grounds such as Article 6(2) and Annex III.
- Decision: flag accepted, gold corrected.
- Note: 'only where' overstated Article 6(1), which is one route to high-risk status. Key fact and reference answer corrected.

### q49 (part s04)

- Gemini: PROBLEM. The reference answer applies the GDPR Article 12(3) timeline to a request for a copy of personal data, but the provided passage only refers to "a request under Articles 15 to 22" and omits Article 15(3), so the passage alone does not establish that this deadline covers asking for a copy of one's data.
- Decision: flag rejected, gold unchanged.
- Note: flag rejected. Article 12(3) states its scope as 'a request under Articles 15 to 22', which covers a request for access including a copy; the reference answer adds nothing beyond the unit.

### q61 (part s05)

- Gemini: PROBLEM. The reference answer introduces labels absent from the passages ("critical-infrastructure systems" for Annex III point 2 and "testing in real world conditions" for Article 60) and omits from Article 71(4) that Article 60 entries are accessible only to market surveillance authorities and the Commission unless the prospective provider or provider consents to public access.
- Decision: flag accepted, gold corrected.
- Note: 'critical-infrastructure' and 'testing in real world conditions' named points the unit text only cites by number, and the Article 71(4) access rule for Article 60 registrations was missing. Key facts and reference answer corrected. Acceptable units re-tested against the corrected fact: AIA recital 131 does not state the Article 60 exception, so it is no longer acceptable for AIA:art:71:4.

### q69 (part s06)

- Gemini: PROBLEM. The reference answer omits the condition in AI Act Article 17(1) and Article 17(3) that the quality management system obligation and integration option apply specifically to providers of high-risk AI systems, treating them as applying to all AI-based medical devices.
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped that Article 17(3) is for providers of high-risk AI systems. Reference answer corrected.

### q73 (part s07)

- Gemini: PROBLEM. The reference answer gives an unqualified "Yes, under both" even though the AI Act passage applies only to high-risk AI systems made available on the Union market (which the passages do not establish all AI-based medical devices are) and the MDR passage does not state that the sole authorised representative must be established inside the EU.
- Decision: flag accepted, gold corrected.
- Note: the AI Act duty applies only to high-risk AI systems, and MDR Article 11(1) does not itself say the representative is established in the Union; the definition in MDR Article 2(32) (MDR:art:2:p5) does. Key fact added and reference answer corrected.

### q75 (part s07)

- Gemini: PROBLEM. The reference answer omits explicit exceptions from both passages—including using assessed AI systems or devices for the body's own operations or personal purposes, assessing competing manufacturers, offering non-client-specific general training, and exchanging technical information and regulatory guidance—and narrows the MDR rules by leaving out companies in the same group, subcontractors, and the notified body itself.
- Decision: flag accepted, gold corrected.
- Note: the exceptions in the same provisions were missing (use of assessed systems or devices for the body's operations or personal purposes, assessing competing manufacturers, general non-client-specific training) and the MDR rules on group companies and subcontractors' pay were narrowed. Key facts and reference answer corrected.

### q79 (part s08)

- Gemini: PROBLEM. The reference answer introduces descriptions not present in the passages ("secure non-public section" and "registrations of testing in real world conditions"), extends the Article 60 consent-based access rule to both exceptions while omitting prospective providers, and leaves out that the Article 71 database applies to Annex III high-risk AI systems under Article 6(2).
- Decision: flag accepted, gold corrected.
- Note: 'secure non-public section' and 'testing in real world conditions' named sections the unit cites by number, the Article 60 consent rule was attached to both exceptions and omitted prospective providers, and the Annex III scope of the database was missing from the reference answer. Key fact and reference answer corrected. Acceptable units re-tested against the corrected fact: AIA recital 131 does not state the Article 60 exception, so it is no longer acceptable for AIA:art:71:4.

### d05 (part s09)

- Gemini: PROBLEM. The reference answer leaves out the triggering condition in AI Act Article 81(1) that the Commission evaluates and decides on the national measure within 60 days only where another Member State's market surveillance authority raises objections within 30 days of receiving the notification or where the Commission considers the measure contrary to Union law.
- Decision: flag accepted, gold corrected.
- Note: the 60-day decision follows only where another Member State's authority objects within 30 days of the notification or the Commission considers the measure contrary to Union law. Key fact and reference answer corrected.

### d09 (part s09)

- Gemini: PROBLEM. The reference answer omits the condition in GDPR Article 6(4) restricting the statutory exception, referring broadly to "a Union or Member State law" without specifying that it must constitute a necessary and proportionate measure in a democratic society to safeguard the objectives referred to in Article 23(1).
- Decision: flag accepted, gold corrected.
- Note: the law exception of Article 6(4) applies only to a law that is a necessary and proportionate measure in a democratic society to safeguard the objectives of Article 23(1). Key fact and reference answer corrected.

### d10 (part s09)

- Gemini: PROBLEM. The reference answer replies "Yes" to whether each responsible party must pay the full compensation when GDPR Article 82(4) only states that each "shall be held liable" for the entire damage, and it also weakens "shall be held liable" to "can be held liable" and narrows "more than one" (including both a controller and a processor) to "several".
- Decision: flag accepted, gold corrected.
- Note: Article 82(4) makes each responsible party liable for the entire damage; a bare 'Yes' to 'must each pay the full compensation', 'can be held' and 'several' did not match it. Reference answer corrected.

### d13 (part s10)

- Gemini: PROBLEM. The reference answer omits competent authorities providing or supporting access to data, which AIA Article 57(10) explicitly requires to be associated with the sandbox and involved in supervision alongside national data protection authorities and other national authorities.
- Decision: flag accepted, gold corrected.
- Note: Article 57(10) also covers competent authorities providing or supporting access to data. Key fact and reference answer corrected.

### d14 (part s10)

- Gemini: PROBLEM. The reference answer introduces details not present in the provided passage—namely that it is the competent supervisory authority failing to respond to a request to take part in a joint operation—and omits the passage's condition that adopting a provisional measure requires an opinion or urgent binding decision from the Board under Article 66(2).
- Decision: flag accepted, gold corrected.
- Note: the unit refers to the obligation in the second sentence of Article 62(2) without stating it, and the reference answer dropped that the urgent need to act is presumed and requires an opinion or urgent binding decision of the Board under Article 66(2). Key fact and reference answer corrected.

### d15 (part s10)

- Gemini: PROBLEM. The reference answer leaves out the condition in AIA Article 5(5) that the 30-day notification rule applies specifically to national rules authorising real-time remote biometric identification in publicly accessible spaces.
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped that the rules concern real-time remote biometric identification in publicly accessible spaces. Reference answer corrected.

### d21 (part s11)

- Gemini: PROBLEM. The reference answer adds that adherence "is not proof on its own," which GDPR Article 32(3) does not state.
- Decision: flag accepted, gold corrected.
- Note: 'it is not proof on its own' is not in Article 32(3). Reference answer corrected.

### d24 (part s11)

- Gemini: PROBLEM. The reference answer omits "or prospective provider" from both the access and public-availability conditions stated in AIA Article 57(8).
- Decision: flag accepted, gold corrected.
- Note: the reference answer dropped 'or prospective provider' from both conditions. Reference answer corrected.

### d27 (part s11)

- Gemini: PROBLEM. The reference answer adds details not present in the passage—that it is the Commission acting and that Regulation (EU) 2019/2144 is the vehicle type-approval regulation—and omits the limitation to implementing acts under Article 11(2).
- Decision: flag accepted, gold corrected.
- Note: the unit does not name the Commission or describe Regulation (EU) 2019/2144 as the vehicle type-approval regulation, and the reference answer dropped that the rule concerns implementing acts under Article 11(2) of that Regulation. Key fact and reference answer corrected.

### d28 (part s12)

- Gemini: PROBLEM. The reference answer leaves out the GDPR conditions that longer storage is permitted solely for archiving in the public interest and scientific or historical research—not archiving or research generally—and omits the AI Act's separate log-maintenance rule for financial institutions.
- Decision: flag accepted, gold corrected.
- Note: longer storage is allowed solely for archiving in the public interest, scientific or historical research or statistical purposes, and the rule for deployers that are financial institutions was missing. Key facts and reference answer corrected.

## Items Gemini marked OK

q03, q05, q09, q11, q13, q17, q21, q27, q31, q41, q43, q45, q47, q51, q53, q55, q57, q59, q63, q65, q67, q71, q77, q81, q83, q91, q97, d01, d02, d03, d04, d06, d07, d08, d11, d12, d16, d17, d18, d19, d20, d22, d23, d25, d26, d29, d30, d31, d32, d33, d34, d35
