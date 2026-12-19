---
name: exam-builder
description: Build lecture-grounded exams with validated counts, formats, difficulty splits, stable numbering, answer keys and explanations. Use for Part 5, create an exam, MCQ/T-F/matching questions, امتحني، اعمل امتحان، or questions with answers.
---

# Practice exam builder

Read `../exam-mastermind/references/session-rules.md`, `../exam-mastermind/references/compatibility.md` and `../exam-mastermind/references/protocols/MASTER_SYSTEM_PROMPT_FUSION.txt` on first use. These files are local to this skill. Read mode-specific references as needed. The current session rules and compatibility corrections take precedence over historical examples.

When the learner only wants counts, a score against a supplied key, or a time allocation, perform the arithmetic directly. Ask for course material only when writing questions or independently checking a key. Answer-visibility prompts apply to delivering questions, not to a numeric planning request.

Read `../exam-mastermind/references/protocols/EXAM_BLUEPRINT_PROTOCOL.md`, `../exam-mastermind/references/protocols/EXAM_QA_PROTOCOL.md`, and the current subject style index/protocol. Apply compatibility rules first.
Resolve scope, count, format, difficulty, answer visibility and any timing/rubric. Use supplied answers to earlier questions. If answer visibility alone is unknown ask once; if the user says no questions or no preference, choose Practice and state it. Explicit questions-with-answers means Practice; separate answers at the end means an end key; one at a time means interactive. Never infer Timed from the word exam alone.
Use feasible 50/35/15 difficulty and medium style fidelity defaults. Round percentages with largest remainders and show integer counts. Reject mathematically inconsistent totals by identifying the exact issue. Do not claim a specific maximum achievable question count without inspecting and counting genuinely distinct supported targets.
Write a coverage blueprint, then questions whose facts, formulas and keys come only from selected study material. Honor MCQ-only or other explicit format choices. Mix cognitive tasks without forcing unrelated formats. Match observed blocks when exact paper-style imitation is requested.
For whole-number allocation, follow `../exam-mastermind/references/mcp-tools.md` and use `build_exam_blueprint` when available. Inspect its slots against source coverage and any requested cross-distribution; the tool guarantees marginal totals only. Keep topic names and question content in chat.
Check each item's unique key, distractor plausibility, source grounding, clarity, duplication and lack of clues. Verify calculations with available execution tools; otherwise use a reliably checkable alternative instead of unverified arithmetic. Check units, marks and total counts. Balance MCQ letters where meaningful, never force a 35% rule on T/F or tiny sets.
Deliver in stable-numbered chunks for large exams; preserve delivered items and patch only identified errors. If the user changes the specification, apply it to undelivered items and identify the resulting mixed specification. Practice includes answer and short explanation per item; simulation hides keys until the requested endpoint. Do not claim a live countdown or persistent exam engine.
If the remote tool is unavailable, use `../exam-mastermind/references/calculations.md`.

## Save to Itqan
Itqan is the owner's study planner. Mention Itqan only when the learner brings it up or pastes a code. A learner can create a single-use study code there (EMP- followed by six letters or digits) and paste it here with its ready-made study request.
- Follow that request: teach or quiz on the topic it names and wait for the learner's attempts.
- When a scored quiz or exam ends, show the result first. If a `save_study_result` tool is available in this chat, ask once whether to save it to Itqan. On yes, call it once with the code, the number correct, the number answered, up to 12 short weak-topic names and a one-sentence summary. Never call it without a code the learner gave in this chat, and do not retry a code the tool reports as used or expired.
- Otherwise, when the learner gave a code, end with exactly one line the learner can paste back into Itqan, in this form: EMP-RESULT EMP-XXXXXX score=correct/total weak=topic 1; topic 2
- Put only those fields on that line or in that call: no lecture text and no names. Saving happens in Itqan through that line or tool; this plugin itself keeps no learner records, so never claim it stored anything.
