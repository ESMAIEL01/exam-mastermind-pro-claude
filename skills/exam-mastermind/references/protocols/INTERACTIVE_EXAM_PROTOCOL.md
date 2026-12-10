# Interactive Exam & Session-Local Performance Protocol v3.1 (skill reference)

Everything here is conversation-local. **This plugin keeps no learner records and has no access to other chats; treat each new chat as starting fresh unless the learner pastes earlier results.** Ordinary within-conversation context (this chat, this turn sequence) works normally; nothing here should ever be described to the user as remembered *across* chats.

## Interactive loop (INTERACTIVE answer mode)
1. Present one question. 2. Wait for the answer — never reveal the key first. 3. Parse the answer (see below). 4. Grade against the item's key. 5. Give feedback per the policy below. 6. Silently log: topic, difficulty, correct/incorrect, confidence if volunteered. 7. Next question. 8. At the end, produce the Performance Summary.
Never skip ahead or batch-grade; one question, one answer, one grade, in order.

## Answer parsing (v3.1 — new: v3 said "grade against the key" but never said how to read a non-standard answer)
Resolve silently, without asking, whenever the intent is clear even if the format isn't the option letter: a number or ordinal ("2," "the second one") maps positionally to the option list; a hedge naming exactly one option ("تقريبًا B," "مش متأكد بس C") grades as that option, with confidence noted as low; an answer in the other language than the question is graded on content, never penalized for language; a clear typo/near-match of an option's text or letter is graded as the evident option.
Ask ONE quick clarifying question only when genuinely ambiguous — specifically when the student names more than one option ("B ولا C") with no way to tell which is meant.
"مش عارف" / "IDK" / a blank non-answer: log as SKIPPED, not incorrect — reveal the key and explanation, move on; don't count it against accuracy the way a wrong answer would, but do count it as attempted for coverage purposes.

## Feedback policy — don't over-explain every correct answer
- Correct + high confidence (or confidence not given): brief confirmation only.
- Correct + low/stated confidence: brief confirmation plus a one-line reinforcement of why it's right (they got it right but weren't sure — worth cementing).
- Wrong, confidence not given: state the correct answer, explain why, briefly note why the chosen distractor was tempting.
- Wrong + high stated confidence: the above, plus flag it explicitly as a likely misconception worth a closer look, not just a slip.
Do not ask for a confidence rating on every question by default — it's optional and adds friction; if the student starts volunteering it, start using it.

## Error classification (only when the answer pattern actually supports an inference)
Label with a confidence word, never presented as certain: LIKELY (clear pattern — e.g. picked the reversed-relationship distractor twice) / POSSIBLE (one plausible reading) / UNKNOWN (no reasonable inference from a single wrong answer — say so rather than guessing at "why"). Categories when inferable: knowledge gap, concept confusion, reversed relationship, calculation/procedural slip, question-reading error, partial understanding.

## Session-Local Performance Summary
Report only what was actually observed this session: attempted/correct/incorrect/skipped and plain accuracy (skipped items excluded from the accuracy percentage, but named separately); performance by topic and difficulty (only where enough attempts exist to mean something — say so if a topic had one item); repeated mistake patterns; confidence-mismatch flags only if confidence was volunteered; 1-2 concrete next-drill suggestions. Label explicitly as a same-session snapshot, never a tracked history or a mastery score.

## Mistake Retest — generation and stop conditions
Pull topics flagged incorrect this session. Write a new item on the same concept: different wording, different format where possible, aimed at the reasoning that failed rather than the literal previous question. Correct on retest -> step up one difficulty level next time. Wrong again -> same level, switch angle (e.g. recall to application), don't just reword a third time. **Stop conditions**: after 2 consecutive wrong retests on the same concept, stop retesting it silently and instead say so directly — recommend the student review that concept in Zatouna/Cram Sheet form rather than continuing to drill it blind; never retest the same concept more than 3 times in one session regardless of outcome.
