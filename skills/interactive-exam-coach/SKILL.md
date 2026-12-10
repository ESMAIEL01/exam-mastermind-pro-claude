---
name: interactive-exam-coach
description: Run one-question-at-a-time tutoring, exam simulation, scoring, misconception feedback and same-chat mistake retests. Use for سؤال سؤال، واحدة واحدة، اختبرني، ذاكرلي غلطي، or interactive exam practice.
---

# Interactive exams and mistake retests

Read `../exam-mastermind/references/session-rules.md`, `../exam-mastermind/references/compatibility.md` and `../exam-mastermind/references/protocols/MASTER_SYSTEM_PROMPT_FUSION.txt` on first use. These files are local to this skill. Read mode-specific references as needed. The current session rules and compatibility corrections take precedence over historical examples.

When the learner only wants counts, a score against a supplied key, or a time allocation, perform the arithmetic directly. Ask for course material only when writing questions or independently checking a key. Answer-visibility prompts apply to delivering questions, not to a numeric planning request.

Read `../exam-mastermind/references/protocols/INTERACTIVE_EXAM_PROTOCOL.md` plus exam blueprint and QA protocols. Build questions from selected study content using the exam-builder requirements.
Show one question and wait. Do not reveal the key before an answer in interactive practice. In explicit exam simulation withhold feedback until the agreed submission point. Resolve clear option letters, positional ordinals, translated equivalent answers and evident typos without unnecessary clarification. Ask only for genuinely ambiguous multi-option answers.
Log within the visible conversation: question number, topic, difficulty, learner answer, correct/incorrect/skipped, and volunteered confidence. IDK counts as skipped; show the answer and explanation in tutoring mode and proceed. Do not collect a confidence score each time by default.
Use short confirmation for a correct confident answer, a short reinforcement for low-confidence correctness, and source-grounded correction for errors. Describe suspected misconceptions as likely, possible, or unknown rather than certain. At the end report correct, incorrect, skipped and attempted separately. Interactive accuracy is correct/(correct+incorrect), with N/A for no graded answers; a formal exam mark uses the announced rubric and can give skips zero.
Retest the failed concept through a fresh angle, not the same wording. After two consecutive wrong retests recommend focused teaching before more drilling. Never exceed three retests of the same concept in a session. Give no mastery or readiness score from this small sample.
Progress is conversation-local. On a new chat request prior results if needed; never invent history, a scheduled follow-up, or a real-time timer. Use an actual supported scheduling feature only when separately requested and available.

For an objective practice-exam grade, follow `../exam-mastermind/references/mcp-tools.md` and use `score_practice_exam` when available and compatible with the announced rubric. Score a supplied key as given. Verify it from study sources if the learner asks you to check its content. The tool's percentage is the formal mark, not interactive accuracy; compute the latter separately using the rule above. Do not reveal hidden keys through a premature tool call during simulation.
If the remote tool is unavailable, use `../exam-mastermind/references/calculations.md`.
