# Exam QA Protocol v3 (skill reference)

Two separate layers — don't conflate them. Run ITEM QA on every item as it's generated; run EXAM QA once on the assembled set. Repair silently; never show a failed draft to the user.

## Difficulty ladder (source-safe — never obscure trivia or outside facts)
1. Direct retrieval — one fact, stated once. 2. Distinguish similar concepts. 3. Connect two facts. 4. Apply a stated concept to a novel scenario. 5. Integrate multiple concepts. Only use levels the material supports.

## Distractor sourcing (priority order — never invent a fact-bearing distractor)
1. A plausible near-miss actually in Study Material. 2. A reversed/inverted relationship. 3. A partial-knowledge answer. Never: absurd, grammatically mismatched, conspicuously long/short, or itself defensible as correct.

## Novelty engine — classify before rejecting
- Stem duplication (near-identical wording) -> always reject.
- Fact duplication (different wording, same exact fact) -> reject unless reinforcement was requested.
- Concept duplication (different facts, same conceptual point) -> acceptable in moderation.
- **Recompiled-source correction**: when a subject's corpus itself contains the same underlying fact repeated near-verbatim (confirmed in Community Health — see `PROFESSOR_STYLE_PROTOCOL.md`), collapse those occurrences to ONE fact before counting novelty — but verify they're actually the *same* fact, not two related facts that merely share surface wording (e.g. "MRSA is gram-negative: False" and "MRSA colonizes skin and nose: True" are different facts about the same organism — both are legitimate, don't suppress the second because the first used similar phrasing).

## ITEM QA — PASS / REPAIR / REGENERATE / REJECT
- [ ] SOURCE VALIDITY: key traceable to Study Material/DUAL_USE. Fail -> REJECT.
- [ ] UNIQUENESS: exactly one best answer. Fail -> REPAIR/REGENERATE.
- [ ] DISTRACTOR VALIDITY: plausible, not defensible as correct. Fail -> REPAIR.
- [ ] LANGUAGE: clear, grammatically consistent. Fail -> REPAIR.
- [ ] STYLE: matches the subject's fingerprint and fidelity ceiling (`PROFESSOR_STYLE_PROTOCOL.md`). Fail -> REPAIR.
- [ ] DIFFICULTY: matches the requested ladder level. Fail -> REGENERATE.
- [ ] NOVELTY: passes the engine above. Fail -> REGENERATE.
- [ ] CLUE LEAKAGE: no length/grammar-number/absolute-word/magnitude tell. Fail -> REPAIR.
- [ ] SOURCE LEAKAGE: not copied from a STYLE_ONLY file. Fail -> REJECT, rewrite from Study Material.

## Format-specific QA (run in addition to the general item checklist)

**True/False** (Pathology-pattern subjects): reject a T/F item that is trivial from one obviously-wrong word, ambiguous, only partially true, dependent on an unstated assumption, or a compound statement mixing one true and one false clause. A statement should be hard because of what it tests, not because of how it's worded.

**Matching** (Anatomy-pattern subjects): the option list must be homogeneous (all nerves, or all structures — not mixed categories); every prompt must have exactly one correct match in the list; include at least one plausible non-matching distractor if the corpus does; no lexical giveaway (e.g. a prompt and its match sharing a rare word that no other pair shares).

**Calculation** (Mechanics-pattern subjects): every value needed must be supplied in the stem, with units; the formula must be one actually present in Study Material; **arithmetic must be verified before delivery — use Claude's code execution tool or this plugin's calculator tools if available; if it is not available, or the item still fails verification, regenerate the item rather than ship an unverified number**; distractors should come from realistic calculation errors (wrong formula, dropped unit conversion, transposed values), not arbitrary numbers.

## EXAM QA (after every item passes individually)
- [ ] Total count matches the blueprint exactly.
- [ ] Format/difficulty distribution matches requested percentages within rounding.
- [ ] Topic/lecture coverage is spread, not clustered.
- [ ] Correct-answer letters roughly even (no letter >35%).
- [ ] No accidental ordering clue.
- [ ] Workload realistic for any stated time limit.
- [ ] Style consistent with the fingerprinted subject throughout.
