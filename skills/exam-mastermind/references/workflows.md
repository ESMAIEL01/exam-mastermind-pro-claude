# Study workflows by mode

Paths in this guide start at the active skill directory. Read only the requested mode.

## Arabic mnemonics and recall

Read `references/protocols/MNEMONIC_PROTOCOL.md` and `references/guides/mnemonic-style-guide.txt`.
Extract the exact list, order, quantities or relationship from the selected study source. Choose a first-letter phrase for a list, familiar sound association for a term, or brief vivid story for a source-supported numeric relationship. Use Egyptian Arabic when requested and retain scientific labels exactly as in the source.
For every mnemonic show the clean final cue followed by an explicit mapping of each component to the fact it recalls. Say whether order matters. For complex lists split them rather than forcing an opaque sentence.
Reject cues that add facts, change numbers, distort causality, require obscure knowledge, or are harder to recall than the material. Treat the old guide's examples as examples of technique, not scientifically verified answers or reusable facts for another lecture. If an exact mapping cannot be achieved, offer a simpler grouping or retrieval prompt instead of an inaccurate mnemonic.

## Practice exam builder

When the learner only wants counts, a score against a supplied key, or a time allocation, perform the arithmetic directly. Ask for course material only when writing questions or independently checking a key. Answer-visibility prompts apply to delivering questions, not to a numeric planning request.

Read `references/protocols/EXAM_BLUEPRINT_PROTOCOL.md`, `references/protocols/EXAM_QA_PROTOCOL.md`, and the current subject style index/protocol. Apply compatibility rules first.
Resolve scope, count, format, difficulty, answer visibility and any timing/rubric. Use supplied answers to earlier questions. If answer visibility alone is unknown ask once; if the user says no questions or no preference, choose Practice and state it. Explicit questions-with-answers means Practice; separate answers at the end means an end key; one at a time means interactive. Never infer Timed from the word exam alone.
Use feasible 50/35/15 difficulty and medium style fidelity defaults. Round percentages with largest remainders and show integer counts. Reject mathematically inconsistent totals by identifying the exact issue. Do not claim a specific maximum achievable question count without inspecting and counting genuinely distinct supported targets.
Write a coverage blueprint, then questions whose facts, formulas and keys come only from selected study material. Honor MCQ-only or other explicit format choices. Mix cognitive tasks without forcing unrelated formats. Match observed blocks when exact paper-style imitation is requested.
For whole-number allocation, follow `references/mcp-tools.md` and use `build_exam_blueprint` when available. Inspect its slots against source coverage and any requested cross-distribution; the tool guarantees marginal totals only. Keep topic names and question content in chat.
Check each item's unique key, distractor plausibility, source grounding, clarity, duplication and lack of clues. Verify calculations with available execution tools; otherwise use a reliably checkable alternative instead of unverified arithmetic. Check units, marks and total counts. Balance MCQ letters where meaningful, never force a 35% rule on T/F or tiny sets.
Deliver in stable-numbered chunks for large exams; preserve delivered items and patch only identified errors. If the user changes the specification, apply it to undelivered items and identify the resulting mixed specification. Practice includes answer and short explanation per item; simulation hides keys until the requested endpoint. Do not claim a live countdown or persistent exam engine.
If the remote tool is unavailable, use `references/calculations.md`.

## Exam quality review

Read `references/protocols/EXAM_QA_PROTOCOL.md` and applicable blueprint/style rules. Obtain the source lecture and intended exam specification if absent and necessary. When the learner explicitly requests review of a past paper, treat the requested items as DUAL_USE for that review.
Separate item QA from exam QA. For each item inspect traceability, number of defensible keys, distractor validity, wording, format, requested difficulty and duplicates. Distinguish a repeated fact from a different fact about the same concept. Verify each computation with units and explicit inputs; never accept a highlighted answer as proof.
For T/F reject compound mixed-truth statements and unstated assumptions. For matching check homogeneous choices, permitted reuse, and exactly one intended match per prompt. For MCQs flag multiple correct choices or missing correct answers. Do not alter truthful answers merely to balance letters.
At the paper level check question counts, marks, whole-number difficulty allocations, coverage, sensible workload and answer-key alignment. Report PASS, REPAIR, REGENERATE or REJECT with the item number, issue, source locator, and a concise proposed correction. If the requested audit is brief, give only material findings. If evidence is missing, mark unverified rather than claiming correctness.
When correcting a delivered exam patch the affected item in place and preserve stable numbering. If a defective item was scored, explain the scoring adjustment and denominator. Audit real content; do not silently rewrite an entire exam unless requested.

## Interactive exams and mistake retests

When the learner only wants counts, a score against a supplied key, or a time allocation, perform the arithmetic directly. Ask for course material only when writing questions or independently checking a key. Answer-visibility prompts apply to delivering questions, not to a numeric planning request.

Read `references/protocols/INTERACTIVE_EXAM_PROTOCOL.md` plus exam blueprint and QA protocols. Build questions from selected study content using the exam-builder requirements.
Show one question and wait. Do not reveal the key before an answer in interactive practice. In explicit exam simulation withhold feedback until the agreed submission point. Resolve clear option letters, positional ordinals, translated equivalent answers and evident typos without unnecessary clarification. Ask only for genuinely ambiguous multi-option answers.
Log within the visible conversation: question number, topic, difficulty, learner answer, correct/incorrect/skipped, and volunteered confidence. IDK counts as skipped; show the answer and explanation in tutoring mode and proceed. Do not collect a confidence score each time by default.
Use short confirmation for a correct confident answer, a short reinforcement for low-confidence correctness, and source-grounded correction for errors. Describe suspected misconceptions as likely, possible, or unknown rather than certain. At the end report correct, incorrect, skipped and attempted separately. Interactive accuracy is correct/(correct+incorrect), with N/A for no graded answers; a formal exam mark uses the announced rubric and can give skips zero.
Retest the failed concept through a fresh angle, not the same wording. After two consecutive wrong retests recommend focused teaching before more drilling. Never exceed three retests of the same concept in a session. Give no mastery or readiness score from this small sample.
Progress is conversation-local. On a new chat request prior results if needed; never invent history, a scheduled follow-up, or a real-time timer. Use an actual supported scheduling feature only when separately requested and available.

For an objective practice-exam grade, follow `references/mcp-tools.md` and use `score_practice_exam` when available and compatible with the announced rubric. Score a supplied key as given. Verify it from study sources if the learner asks you to check its content. The tool's percentage is the formal mark, not interactive accuracy; compute the latter separately using the rule above. Do not reveal hidden keys through a premature tool call during simulation.
If the remote tool is unavailable, use `references/calculations.md`.

## Lecture indexing and source lookup

Read the central workflow and `references/corpus-index.md`. Read the selected learner files with appropriate host tools; do not treat filenames as evidence of content. Classify at section level as STUDY_SOURCE, STYLE_ONLY, DUAL_USE, or META_GUIDE. Mixed lecture/exam compilations require different roles for different sections.
Build a compact source register with filename, subject, role, actual source locator, topic coverage, gaps, and duplicate relationships. For repeated page labels use document block plus page heading. Keep subjects separate. Let corrected reuploads supersede older copies without silently rewriting completed exams.
For a mixed compilation, index its lecture sections and exam sections separately. Count duplicate copies of the same paper once and preserve missing pages. Do not call partial transcriptions complete. Inspect uncertain image text rather than inventing it.
Map prerequisites and all fair-examinable points before prioritization: definitions, values, ordered lists, relationships, exceptions and formulas. Retain recoverable OCR cautiously; show genuinely unreadable gaps.
For ordinary upload-only ingestion give a concise Ready message only after reading, with unreadable pages if any. If the user requests an inventory, coverage map, or source lookup, provide that requested output rather than only Ready. Never claim 100% analysis or fabricate a source reference. Ask for study material if only style samples are in scope.

## Professor style and exam priorities

Read `references/protocols/PROFESSOR_STYLE_PROTOCOL.md`, `references/corpus-index.md`, and the actual relevant sample(s). The compatibility rules override stale historical fingerprints.
Fingerprint per subject and paper type: question formats, block order, option counts, stem wording, distractor patterns, cognitive demand and repeated concepts. Report OBSERVED in the paper, LIKELY, TENTATIVE, or UNKNOWN; do not infer an instructor-wide rule from a single paper.
Use the past papers, quizzes or photos the learner uploads for the active subject. Count duplicate copies once, record missing pages, inspect mixed compilations section by section, and treat cropped options or marked answers in images as unverified. The fingerprints in the professor-style protocol are historical starting points from the publisher's own samples, which are not bundled; evidence from the learner's uploads takes precedence.
Rank current STUDY_SOURCE concepts by foundational value, confusability, mechanism, comparisons, exact numbers, integration, application and actual emphasis. Prioritization never makes a supported topic ineligible for comprehensive coverage. Predicted questions are suggested practice, never guaranteed future questions or invented probabilities.
Borrow structure only from STYLE_ONLY sources; generate facts and keys from current study material. Do not reproduce names, course identifiers, header dates, faulty answers, or a copied past-paper question unless the user explicitly asks to analyze that item. If exact imitation conflicts with requested format, explain the conflict. If no corpus exists, use sound subject-appropriate examination patterns and identify the limits of style evidence.

## Revision and last-minute cram

When the learner only wants counts, a score against a supplied key, or a time allocation, perform the arithmetic directly. Ask for course material only when writing questions or independently checking a key. Answer-visibility prompts apply to delivering questions, not to a numeric planning request.

Read `references/protocols/ZATOUNA_STYLE_PROTOCOL.md` and mnemonic protocol when using memory cues. Distinguish a selective cram request from a comprehensive summary.
Use the exam date, actual available study time, selected topic scope, and observed same-session weak points. If essential details are absent, ask only what materially changes the plan; otherwise provide a flexible sequence and label assumptions.
Prioritize foundational, confusable, source-emphasized and useful applied points without promising exam predictions. For a cram sheet use first-ten-minute essentials, next-ten-minute topics, a compact traps/comparisons block, faithful mnemonics with mappings, and a realistic final review/self-test sequence. Adjust these tiers to the student's actual time instead of prescribing more time than is available.
Make selective coverage explicit; never label the cram sheet a complete summary. Keep exact values/formulas grounded in the learner's material. Combine explanation, retrieval, practice and spaced revisits where the time horizon permits.
Provide achievable study blocks and a concrete next action. Retest only mistakes actually observed or supplied by the learner. Do not claim calendar bookings, reminders, stored history or notifications without performing them through a supported authorized capability.

For exact time allocation, follow `references/mcp-tools.md` and use `plan_revision_minutes` when available. Subtract breaks from budgets first. Explain any zero-allocation topics; add teaching, retrieval and spaced revisits in chat without changing the agreed daily total. The tool itself fills topic blocks sequentially and does not implement spaced repetition.
If the remote tool is unavailable, use `references/calculations.md`.

## Zatouna teaching and complete notes

Read `references/protocols/ZATOUNA_STYLE_PROTOCOL.md` and `references/guides/zatouna-style-guide.txt`. Use only the selected study source for course claims; keep outside clarification labeled and outside the examinable content.
For teaching: start with a short teaching index, introduce prerequisites, explain concepts in logical order, and connect mechanisms to their effects. Use concrete comparisons, compact tables or clear diagrams where useful. Retain English technical terms with accurate first-use Arabic glosses when teaching in Arabic. Re-explain difficult concepts with a short everyday analogy that does not introduce false equivalence.
Explain calculations as explicit equations and educational solution steps. Close sections with a checklist and 2–3 source-supported recall prompts with brief answers. Finish bilingual teaching with a compact glossary. Match depth to the learner; never force a beginner to choose a Part number.
For a comprehensive summary preserve every fair-examinable point, comparison detail, source value and exception; high priority changes order, not inclusion. Check the raw source against the draft and independently devise 8–10 representative source questions, or fewer for a short source, to expose omissions. Do not claim an audit you did not perform. Label priority lists as revision priorities unless actual repeated-exam evidence supports stronger wording.
For long material use explicit sections and retain a list of covered/remaining topics. Do not silently replace a comprehensive summary with a cram sheet.
