# Calculate practice totals

Use this workflow when only numeric planning, scoring, or study time is requested. Such a request can be completed before a lecture is uploaded. Written exam items and teaching still require the learner's selected material. A supplied practice key can be scored as given. Flag any request to validate its content separately.

If the host supports Python 3, run the skill-local file `scripts/study_math.py` from this skill directory. Supply the JSON object on standard input and read the result from standard output. The script uses only Python's standard library. Only send numbers, option positions and anonymous topic IDs. Keep topic labels, question text and personal data in the conversation. These examples describe the local calculator; a connected tool supplies its own schema.

- Blueprint example: `{"operation":"blueprint","total_questions":7,"topics":[{"id":"T1","weight":1},{"id":"T2","weight":1},{"id":"T3","weight":1}],"format_weights":{"mcq":100,"true_false":0,"matching":0},"difficulty_weights":{"easy":1,"medium":1,"hard":1}}`
- Scoring example: `{"operation":"score","items":[{"question_number":1,"expected_choice":2,"selected_choice":2,"points":2}],"wrong_answer_penalty":0}`
- Revision example: `{"operation":"revision","available_minutes_by_day":[30,0,60],"topics":[{"id":"T1","weight":2},{"id":"T2","weight":1}]}`

If execution is unavailable, calculate directly with the following rules. For a large calculation, use available arithmetic support and check the totals before returning a score or plan.

1. Allocate whole questions or minutes by the largest-remainder method. For each weight take the floor of total × weight / sum of weights. Assign the remaining units to the largest remainders, resolving ties in input order. An all-zero weight group is invalid. For questions, apply separately to topics, formats and difficulty, then interleave and number the slots. Count each margin again. Per-topic combinations require a separate check. Zero weights receive zero items.
2. For objective scoring, compare each submitted position against the supplied key. A skip earns zero without penalty. Subtract the agreed penalty once per wrong response, then floor the final mark at zero. Percentage = 100 × final mark / maximum points, rounded to two decimals. Attempted accuracy = 100 × correct / (correct + wrong), or N/A when no items were attempted. List skipped and wrong item numbers for review. Keep hidden keys private until the permitted release point.
3. For revision, allocate integer minutes across all days first. Fill each day's net budget in the learner's topic order. Keep a zero-minute day empty. Verify both the daily and topic totals.
4. Ask for missing weights or apply an agreed default. Never round fractional marks or change a learner's specified rubric merely to fit the calculator. For more than 200 questions, allocate the whole blueprint first, then split it for delivery and verify its totals.
