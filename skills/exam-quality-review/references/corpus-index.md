# Bundled references and learner-supplied evidence

This Claude edition bundles workflow configuration and two short style guides. It bundles no course lectures, past exams, answer keys or images. Course facts come only from what the learner uploads or pastes in the current chat. No bundled text is a fact-checked answer key.

## Workflow configuration (META_GUIDE)
- `references/protocols/MASTER_SYSTEM_PROMPT_FUSION.txt`: primary teaching-first workflow, source roles, routing and exam firewall.
- `references/protocols/EXAM_BLUEPRINT_PROTOCOL.md`: specifications, answer modes, rounding and chunked exams.
- `references/protocols/EXAM_QA_PROTOCOL.md`: source validity, uniqueness, distractors, calculation QA and assembly checks.
- `references/protocols/INTERACTIVE_EXAM_PROTOCOL.md`: parsing, same-session feedback, skipped answers and retest limits.
- `references/protocols/MNEMONIC_PROTOCOL.md`: Egyptian Arabic memory devices and exact mappings.
- `references/protocols/ZATOUNA_STYLE_PROTOCOL.md`: teaching, comprehensive summary, cram, terminology and glossary.
- `references/protocols/PROFESSOR_STYLE_PROTOCOL.md`: priorities and style inference; apply compatibility.md for stale fingerprints.
- `references/protocols/Exam-Mastermind-Pro-V5.md`: earlier product brief.

## Style guides (STYLE_ONLY / META_GUIDE)
- `references/guides/zatouna-style-guide.txt`: organization, teaching index, terminology and complete notes. No course facts.
- `references/guides/mnemonic-style-guide.txt`: Arabic mnemonic style, mapping and coverage.

## Learner-supplied past papers (STYLE_ONLY by default)
- Classify each uploaded quiz, exam, screenshot or exam bank as STYLE_ONLY unless the learner authorizes DUAL_USE for the requested items.
- Record subject, format, item count, missing pages and duplicates. Count byte-identical or repeated copies once; repeats are not independent evidence.
- In a mixed compilation, page numbering may restart. Use document block, page heading and subject as locators, and classify each section from its actual layout and content.
- Marked or circled answers in photos show a response, not a verified key. Re-open the image before relying on exact wording, and preserve displayed option order.
- Do not copy malformed questions, numerical mistakes or ambiguous options in pursuit of style. Do not transfer a fingerprint between subjects.
- The subject fingerprints in the professor-style protocol came from the publisher's own samples, which are not bundled. Prefer evidence from the learner's uploads.

## Readable access
Use Claude's file reading for uploaded PDFs, slides, documents and images. If a file cannot be read, say so and ask for another format rather than guessing its content.
