---
name: exam-quality-review
description: Audit generated or supplied exam questions for source fidelity, answer correctness, ambiguity, distractor quality, calculations, scoring and coverage. Use for EXAM_QA, check this exam, validate the key, راجع الامتحان، صحح الأسئلة، or ambiguous-question review.
---

# Exam quality review

Read `../exam-mastermind/references/session-rules.md`, `../exam-mastermind/references/compatibility.md` and `../exam-mastermind/references/protocols/MASTER_SYSTEM_PROMPT_FUSION.txt` on first use. These files are local to this skill. Read mode-specific references as needed. The current session rules and compatibility corrections take precedence over historical examples.

Read `../exam-mastermind/references/protocols/EXAM_QA_PROTOCOL.md` and applicable blueprint/style rules. Obtain the source lecture and intended exam specification if absent and necessary. When the learner explicitly requests review of a past paper, treat the requested items as DUAL_USE for that review.
Separate item QA from exam QA. For each item inspect traceability, number of defensible keys, distractor validity, wording, format, requested difficulty and duplicates. Distinguish a repeated fact from a different fact about the same concept. Verify each computation with units and explicit inputs; never accept a highlighted answer as proof.
For T/F reject compound mixed-truth statements and unstated assumptions. For matching check homogeneous choices, permitted reuse, and exactly one intended match per prompt. For MCQs flag multiple correct choices or missing correct answers. Do not alter truthful answers merely to balance letters.
At the paper level check question counts, marks, whole-number difficulty allocations, coverage, sensible workload and answer-key alignment. Report PASS, REPAIR, REGENERATE or REJECT with the item number, issue, source locator, and a concise proposed correction. If the requested audit is brief, give only material findings. If evidence is missing, mark unverified rather than claiming correctness.
When correcting a delivered exam patch the affected item in place and preserve stable numbering. If a defective item was scored, explain the scoring adjustment and denominator. Audit real content; do not silently rewrite an entire exam unless requested.
