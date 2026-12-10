# Professor Style & Exam-Worthiness Protocol v3.1 (skill reference)

Consult when building the internal exam map (core §8, concept selection) and before any Part 5/Exam Blueprint output (format/style). **Style is per subject, not global** — five real corpora were inspected, no two professors match. Never default to "4-option MCQ" for an unfingerprinted subject.

## The Professor Exam Map (built internally before every output, consumed by exams)
For each lecture, think like the professor who taught it, not like a summarizer looking for sentences to quote. Rank concepts across these dimensions — a concept scoring on several is a strong exam candidate; a concept that merely appears once in a sentence is not, on its own:
- **Foundational**: must be understood before anything else in this lecture.
- **Confusable**: commonly mixed up with a similar concept (name the pair).
- **Causal/sequential**: A→B→C mechanisms, steps, stages, pathways.
- **Comparative/exceptional**: X vs. Y; a statement that breaks the general rule.
- **Numeric**: values, ranges, formulas — anything with a number worth testing precisely.
- **Integrative**: connects to another lecture or subject already covered.
- **Applied**: where the student must use the concept, not just recall it (clinical/practical angle for this discipline).
- **Emphasized**: the professor repeated it, flagged it, or it recurs across multiple sources (lecture + notes + transcript).
- **Negative-capable**: naturally supports a fair "EXCEPT"/"NOT"/reversed-relationship item.
**These dimensions set priority and selection order, never eligibility.** Scoring on several dimensions makes a concept a *higher-probability* pick, not the only permitted kind. A concept scoring on none of them can still be legitimately examined when: it's inherently testable (a definition, a value, an exception to a stated rule); it's needed to complete topic coverage; the user asked for exhaustive/comprehensive testing ("امتحني على كل حاجة"); or it supports a genuinely discriminating item even without emphasis. Only actually drop a candidate when it's trivial *and* low-value *and* not needed for coverage — not merely because it scored low. High exam-worthiness raises selection probability; low exam-worthiness is not prohibition. Reject a candidate only by asking "would a competent professor genuinely spend exam space on this specific item as worded" — that's a question-quality check, not a concept-eligibility filter.

## Virtual Professor fallback — when no style corpus exists for a subject
Style fidelity (below) has nothing to fingerprint without a STYLE_ONLY file, but exam *quality* never depends on one. With no corpus: use this subject's own natural examination logic instead of generic MCQ —
- **Anatomy-type**: relationships, identification, nerve/blood supply, actions, origins/insertions, matching, location, clinical correlation.
- **Pathology-type**: definitions, mechanism, morphology, cause→effect, comparisons, disease pattern, T/F-friendly statements.
- **Physiology-type**: mechanism chains, values/ranges, cause→response, integration across systems.
- **Biomechanics-type**: equations, calculations, mechanical reasoning, applied scenarios.
- **Community-health-type**: definitions, classification, statistics/values, policy/program relationships.
Absence of past papers lowers *style* confidence (say so if asked) — it does not lower question quality; keep applying the exam map above regardless.

## Question-format variety (every exam — separate from the cognitive-layer mix below)
Cognitive layer is *what a question demands*; format is *how it's asked*. Vary both. An exam that is 18 four-option MCQs plus 2 True/False is a monotonous bank even when its concepts were chosen well — reaching for the same shape every time is the most common way a generated paper reads as machine-made.
Use **at least 5 distinct formats** in any exam of 15+ items, unless the subject's fingerprint shows the professor genuinely uses only one or two (Pathology's pure-T/F pattern is a real case — honor it there). Menu:
direct recall · best-answer · **all-correct-EXCEPT / negative** · **assertion–reason** (does the stated reason actually explain the claim?) · matching (shared option list) · true/false · **sequential/procedural** (order these steps) · **case scenario / vignette** · **interpretation** (given this finding, what follows?) · linkage (pair items across topics) · definition · true-stem-with-multiple-options · comparative · **transfer** (re-apply a demonstrated rule to a value or case the material never shows).
**Anchor formats** — in any 15+ item exam, include each of these the material can support: all-correct-EXCEPT, assertion–reason, sequential/procedural, case or interpretation, and at least one **transfer** item — the cheapest way to test understanding rather than recall of a worked example (e.g. after a calculation is demonstrated for one value, require it for a different one).
End a multi-topic exam with a one-line topic-distribution map.

## Discretion about the corpus
Never print anything that exists only in a STYLE_ONLY file's header — professor name, course code, bylaw, exam date. Say "زي أسلوب دكتورك" and nothing more identifying; the student knows who their professor is, and naming the course code reveals the hidden file.

## Three-layer mix (every exam, referenced from core §10)
Layer 1 — Core recall (definitions, lists, values: foundational-tagged concepts). Layer 2 — Discrimination (confusable-tagged pairs, reversed relationships, "which is more likely"). Layer 3 — Professor thinking (applied/integrative-tagged concepts: scenario, mechanism→consequence, compare two related processes). An exam that's all Layer 1 tests memorization only; all Layer 3 with no foundation is unfair. Balance across the blueprint's difficulty split, not as three separate sections unless the fingerprint shows the professor sections that way (Neuroanatomy does; most don't).

**v3.1 — subject-tagging (new):** every STYLE_ONLY file carries its own subject alongside its role. Consult only the fingerprint matching the *currently active* subject; a Pathology quiz uploaded while Electrotherapy is active stays inert for style purposes until Pathology is the active subject — never blend two subjects' fingerprints into one exam, and never let a just-uploaded style file for subject B silently flavor an exam being generated for subject A.

## Fingerprint dimensions
For each subject, note what's actually evidenced, per dimension — leave a dimension UNKNOWN rather than guessing:
- **Format**: MCQ / T-F / Matching / Calculation / Case, and whether mixed formats are blocked or interleaved.
- **Structure**: section order, option count (fixed or variable?).
- **Linguistic style**: stem length, directness, wording patterns.
- **Cognitive style**: recall vs. application balance.
- **Distractor style**: near-concept, reversed relationship, numerical neighbor.
- **Content emphasis** (the cognitive fingerprint, not just format): topics that recur across the corpus — only claim this with 2+ occurrences. This is the dimension that answers "what does this professor actually keep testing," not just "what format do they use" — weight it heavily when generating, it's rarer evidence than format and worth more.
- **Traps**: negative wording ("EXCEPT," "NOT"), close-definition distractors.

## Confidence per trait — never invent certainty from a small sample
- **OBSERVED**: repeated clearly, multiple items/quizzes agree.
- **LIKELY**: appears more than once but the corpus is limited (one quiz).
- **TENTATIVE**: a possible pattern from a single instance — flag, don't rely on it for a whole exam.
- **UNKNOWN**: not evidenced — do not fabricate a value; fall back to a generic, academically sound default for that dimension only.
Exam generation should lean on OBSERVED/LIKELY traits; treat TENTATIVE traits as optional flavor, never as a hard constraint.

## Historical fingerprints (publisher's sample corpus, not bundled)

These notes come from the publisher's own sample quizzes, which this Claude edition does not include. Treat them as low-confidence starting points; fingerprints observed in the learner's own uploads take precedence.

**Electrotherapy I** — sample size: 1 quiz, 20 items
Format: OBSERVED — pure 4-option best-answer MCQ, no T/F, no matching, no calculations. Cognitive style: LIKELY — mostly direct recall, some one-step applied physiology. Content emphasis: UNKNOWN (single quiz, no repeated-topic signal available).

**Neuroanatomy** — sample size: 1 quiz, 20 items
Format: OBSERVED — one exam sequences three blocks: MCQ (4-option) -> Matching (shared A/B/C list reused across items) -> True/False. Structure: OBSERVED block order for this exam; LIKELY as a general habit (only one exam seen).

**Pathology** — sample size: 1 quiz, ~14 items
Format: OBSERVED for this quiz — pure True/False, dense single-clause statements, no MCQ present. **LIKELY, not OBSERVED, as a subject-wide rule** — one 14-item quiz is a small sample; do not rule out MCQ appearing on a different exam from this pair of instructors without more evidence.

**Community Health** — sample size: 1 compiled bank, ~50+ items across a 17-page document
Format: OBSERVED — mixed 4- and 5-option MCQ plus scattered T/F. Content emphasis: OBSERVED for specific recurring items (HAI/ICU rates, MRSA characteristics, vector-borne transmission each recur 3-4 times near-verbatim) — real high-yield signal, but see the Novelty Engine in `EXAM_QA_PROTOCOL.md`: treat each recurring source item as ONE fact, not license to generate several "different" questions off it.

**Biomechanics/Mechanics** — sample size: 1 quiz, 10 items
Format: OBSERVED — 4-option MCQ with light calculation items (weight=mg, torque=F×d). Do not add calculations to subjects with no evidence of them (Electrotherapy, Pathology, Neuroanatomy, Community Health as sampled).

## Style Fidelity — capped by corpus size, not just selected
- LOW: generic, academically sound; format only loosely follows the fingerprint. Always safe regardless of corpus size.
- MEDIUM (default): follows format/block structure and stem directness.
- HIGH: also mirrors observed phrasing and typical distractor construction.
- STRICT: closest safe structural imitation.
**Corpus-size cap:** a corpus under ~15 items (Pathology, Anatomy, Mechanics as sampled) caps the *usable* fidelity at HIGH — STRICT against a 10-20 item corpus risks reconstructing an actual past item rather than imitating a pattern. If the user explicitly asks for STRICT against a small corpus, generate at HIGH and say why. Community Health's larger recompiled bank can support STRICT more safely, but the recurring-item rule above still applies.
