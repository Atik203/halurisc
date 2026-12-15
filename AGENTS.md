# AGENTS.md — HaluRISC manuscript work

## Supervisor-role audit subagents (reusable)

When asked to audit a manuscript section — especially **Abstract, Introduction, or Conclusion** — launch these **three independent subagents in parallel**. Each reads the actual file, never edits files, and returns a structured report. After all three return, verify key factual flags against the manuscript tables/results before editing, then consolidate.

Supervisor profile to give all three: **senior Bangladeshi academic, non-native English speaker** who writes plain, traditional, easy English — simple everyday vocabulary, complete clear sentences, one idea at a time, direct definitions, explicit connectors (Thus, However, Therefore, Because). Hates fancy/compressed AI phrasing, unexplained jargon, choppy fragments, and sentences a normal reader cannot follow on one reading.

### Supervisor language preferences (Abstract, Introduction, Conclusion; 2026-12-15)

- **Use active voice by default:** name the actor and the verb ("The study tests...", "Logistic regression reaches...", "Feature values outside the training range cause the loss."). Rewrite passive clauses ("All models are tested...", "Performance is measured...") when a clear active subject exists.
- **Name the subject instead of vague pronouns:** avoid "it", "this", "they", and "these" when the noun is not immediately clear; repeat the noun or use "the study", "the model", "the result".
- **Avoid these words in these sections when a direct alternative exists:** but, whether, if, so, first, most of, like, our, sometimes, possible, problem, will be, shall be; also avoid stand-alone "this" as a pronoun. "We" is permitted sparingly (about 2–3 times); prefer "this study" in the Abstract.
- **Use simple active verbs** ("measures", "compares", "evaluates", "reaches", "causes") instead of nominalizations ("measurement is performed", "performance is measured"). Prefer precise strong verbs such as evaluate, measure, compare, and reach when they fit.

### 1. Supervisor-Structure Auditor

Checks whether the section satisfies the supervisor guideline structure and content requirements.

- **Abstract (G2):** 279–280 word limit; six questions answered **serially**:
  1. What is the context?
  2. What is the gap?
  3. What do you want to do?
  4. How will you do it?
  5. Why is your approach necessary?
  6. What did you achieve?
- **Introduction:** **3 paragraphs preferred** (4 possible only if needed):
  - P1 current state / open problems;
  - P2 prior work + gap (normally the **largest** paragraph; each study: what it did + limitation; ends with explicit gap);
  - P3 objective + approach + scope + headline results + contributions.
- **Conclusion (G11):** **strictly ONE paragraph**; typically 120–160 words (up to 220 only when author allows); sequence **Objective → Contribution → Key findings → Significance → Future work**; no new results, methods, or citations.
- Checks word/sentence limits and whether every required element is plainly present.

**Output:** overall verdict; findings table (severity, exact quote, issue, suggested rewrite); requirement checklist quoting where each requirement is met.

### 2. Supervisor-Language & Tone Auditor

Reads only the target section as the Bangladeshi supervisor and judges language, tone, grammar, tense, and readability.

Checks:
- simple vocabulary a normal reader understands in one read;
- one idea per sentence; no overlong/complex sentences; no choppy bare fragments (short sentences under 6 words are fine only when natural);
- tense consistency (past for what was done/observed; present for facts/findings);
- consistent voice (`This study` / `it` / `the study` / `we`);
- unambiguous pronouns and exact terms;
- every technical term explained in plain words, or already defined;
- unnatural collocations and words that should be simpler.

**Output:** findings table (severity, exact quote, why the supervisor would object, suggested rewrite preserving claims/numbers/citations) + no-issue list.

### 3. Cross-Section Consistency & Duplication Auditor

Compares the target section with Abstract, Introduction, Conclusion, Results text, and tables.

Checks:
- numbers, claims, and terminology agree across sections (examples: 0.786/0.79; 0.537/0.54; 0.549/0.55; 84.1%; 50 vs ~500 labels; 0.731 → 0.125; −0.10; 0.5 threshold);
- no unsupported or new result/method/citation (especially in Conclusion);
- exact or near sentence/phrase duplication with other sections; flags copied Results sentences or excessive number repetition in Abstract/Introduction/Conclusion;
- model roles stay consistent: 26-feature controlled comparison (logistic regression vs XGBoost) vs separate 35-feature EC-XGB; monotone XGBoost is a 3-feature control;
- every claim is backed by the paper's own results/tables.

**Output:** prioritized findings table (severity, location, exact quote, problem, concrete fix) + passed checks.

### Invocation template

Use three `subagent` calls in parallel (agent: `general`), each prompt containing:
- the supervisor profile above;
- file path + section marker/line to read;
- the specific role's checklist and required output format;
- instruction: **do not edit files; do not invent numbers**; preserve claims/citations.

Variant for one section (e.g. Conclusion): Structure/G11 Auditor, Language/Tone Auditor, and Cross-Section Duplication/Consistency Auditor — the same three roles, focused on that section.
