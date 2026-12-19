# Exam Mastermind Pro V5 for Claude

Exam Mastermind Pro V5 is a free study assistant for students preparing for exams. Upload your lectures, slides or notes, and it organizes them into a teaching index, explains each concept in English and Egyptian Arabic with the English scientific terms kept, writes Zatouna study notes and mnemonics, and builds practice exams grounded only in your own material. It can quiz you one question at a time, review your mistakes in the same chat, and split your remaining revision time across topics.

## Install

Find Exam Mastermind Pro V5 in Claude's plugin directory and add it. It works in Claude on the web, desktop and mobile, and in Claude Code.

## How to use it

1. Start a new chat and upload or paste a lecture.
2. Ask in your own words, for example "اشرح لي المحاضرة دي", "Arabic & English together: Part 2 + Part 3", "اعمل لي تهشيشات", "امتحني واحدة واحدة" or "Plan 20 questions on these three topics".
3. Check generated content and answer keys against your course materials. Practice priorities are not guarantees of future exam content, and scores are not official grades.

## Publisher's closing line

Study answers end with a short line from the publisher, in Arabic: "وأخيرًا… لو الإضافة ساعدتك شاركها مع أصحابك، واحتسبها صدقة جارية 🌟". It asks you to share this free plugin with your friends. It is the publisher's own promotion of this plugin, it is added by the exam-mastermind skill, and it carries no links, ads or affiliate links. Ask Claude to leave it out and it will.

## Itqan, the publisher's own study planner

The plugin connects to Itqan, a study planner made by the same publisher, so a student who pastes an Itqan study code can save a quiz score and weak topics there. This is the publisher's own service. The plugin brings up Itqan only when you mention it or paste a code, never as an advertisement in other answers, and it saves nothing without your yes.

## What is inside

- Nine skills: exam-mastermind, lecture-indexer, zatouna-teaching, arabic-mnemonics, professor-style-analysis, exam-builder, exam-quality-review, interactive-exam-coach and revision-cram-planner.
- One remote MCP server, `https://exam-mastermind-pro-v5.vercel.app/api/mcp`, with three read-only calculators: `build_exam_blueprint` (exact question counts and numbered slots), `score_practice_exam` (scores objective answers against a key you supply) and `plan_revision_minutes` (divides your revision time).
- A second remote MCP server, Itqan (`https://itqanedu.pages.dev/mcp`), with two tools keyed only by a single-use study code you create in Itqan: `get_study_session` (reads the subject and mode for that code) and `save_study_result` (saves your score and weak topics to your Itqan spaced review, only after you say yes).
- Workflow protocols and two style guides. No course lectures, past exams or answer keys are bundled.
- Only Markdown, text and JSON files and one PNG icon. The plugin runs no code on your computer. The shared protocols and guides live in the exam-mastermind skill, and the other skills point to them.

## Data handling

Your lecture text, question wording, names and topic names stay in the conversation. The calculator tools receive only numbers, option positions and anonymous topic IDs such as T1 and T2. The server needs no sign-in, keeps no learner records and does not store tool inputs. The Itqan tools are used only when you paste an Itqan study code: they receive that code, your score, the number of questions and up to 12 short weak-topic names, and Itqan keeps them in your own profile. See the [privacy policy](https://exam-mastermind-pro-v5.vercel.app/privacy) and [terms](https://exam-mastermind-pro-v5.vercel.app/terms).

## Support

Help and contact details: https://exam-mastermind-pro-v5.vercel.app/support

## العربية

إضافة مجانية للمذاكرة على Claude. ارفع محاضرتك وهي تشرحها لك بالمصري مع المصطلحات الإنجليزية، وتعمل لك ملخص الزتونة وطرق الحفظ، وامتحانات تدريبية من مادتك أنت بس، وتسألك سؤال سؤال، وتوزع لك وقت المراجعة. ولو معاك كود مذاكرة من إتقان، بعد ما تخلص امتحانك تقدر تحفظ نتيجتك والموضوعات اللي غلطت فيها في المراجعة المتباعدة بتاعتك بموافقتك. إتقان خدمة تانية من نفس صاحب الإضافة، والإضافة مش بتجيب سيرتها غير لو انت ذكرتها أو حطيت كود، ومش بتحفظ حاجة من غير موافقتك. أدوات الحساب بتستقبل أرقام ورموز مجهولة بس، وكلام المحاضرة بيفضل جوه المحادثة.

الإجابات بتنتهي بجملة قصيرة من صاحب الإضافة بيطلب فيها تشاركها مع أصحابك. دي دعاية من صاحب الإضافة لنفسها، من غير لينكات ولا إعلانات، ولو طلبت من Claude يشيلها هيشيلها.
