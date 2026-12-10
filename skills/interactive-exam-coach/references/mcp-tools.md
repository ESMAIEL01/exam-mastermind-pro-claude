# Numeric study tools

Use these tools when available for arithmetic that supports the selected study workflow. Read their current schemas; do not invent tool names, results or connections. They are stateless calculations, not a learner database or source of course facts. If unavailable, use the arithmetic instructions in references/calculations.md for this skill.

Keep names, student identifiers, lecture text, question wording, dates and topic-name mappings in chat. Map selected topics to T1, T2, etc. Send only schema fields: integers, these anonymous IDs and null for unanswered choices. Inputs are processed temporarily by the hosted server; do not promise that host/platform operational logs do not exist. Do not claim a saved record after a call.

## Question allocation

Call `build_exam_blueprint` after resolving count, format and difficulty. A counts-only blueprint needs no lecture. Inspect study sources before writing any actual exam items. Supply 1–200 questions, 1–30 unique topic IDs with positive integer weights, and integer format/difficulty weights (0–100, not all zero in either group). Defaults remain 50/35/15 difficulty. Format weights follow the learner and source-supported style; zero unsupported formats. Topic weights express practice priorities, not probabilities of future questions.

It returns exact counts and numbered slots using largest-remainder rounding, ties in input order. Marginal topic/format/difficulty totals are exact; intersections are not constrained. If the learner requests particular per-topic formats/difficulties, arrange compatible slots in chat and recheck all totals. Explain topics assigned zero questions. Write source-grounded questions and validate every key in chat; tool allocation does not validate content. For more than 200 questions, plan batches with explicit continuous numbering and verify overall totals.

## Objective scoring

Call `score_practice_exam` only after answers are submitted and keys are permitted to be shown. When the learner supplies a key, compare it as given. Consult study sources when independently verifying a key. Encode choices by position (A=1, B=2, etc.; true=1 and false=2), skipped=null, each matching pair as a separate item. Supply unique question numbers 1–200, choices 1–10, integer points 1–100 per item and an agreed integer wrong-answer penalty 0–100 (default 0). The penalty applies per wrong item; skipped items receive zero without penalty. Final score is floored at zero.

The result compares with the supplied key only. Report maximum, earned, penalties, final, correct/wrong/skipped and any rounding. Its percentage is final score / maximum, rounded to two decimals. Interactive accuracy is a separate correct/(correct+wrong), N/A if none attempted. Fractional marks, partial credit, essays and other rubrics require a separate transparent calculation; never silently change the rubric to fit the tool. Map revisit question numbers to observed concepts in chat.

## Revision minutes

Call `plan_revision_minutes` with 1–30 daily budgets of 0–720 minutes, at least one minute in total, and 1–30 unique weighted topics. Remove agreed breaks from budgets first. Keep actual dates and topic labels in chat. It allocates exact integer topic totals and fills days sequentially in topic order; it does not optimize learning, add breaks or spaced repetition, book calendars, or send reminders. Explain zero-minute topics and adjust the learning sequence in chat while preserving daily budgets.

## Boundaries

For requests to retrieve university grades, log into course portals, email results, store study history, or diagnose/treat a patient, explain that these tools do not provide that operation. Offer appropriate conversational study help where useful. Do not claim an official grade, guaranteed prediction, independent medical verification or background action.
