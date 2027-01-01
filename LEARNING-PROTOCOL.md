# System Design Learning Protocol

This document preserves the learning workflow across chat windows. Treat it as the source of truth for how System Design lessons are taught, assessed, reviewed, and tracked.

## Teaching approach
- **Practical, AI-assisted engineering is the delivery model; System Design remains the foundation.** The goal is to design, build, explain, test, and improve real systems—not merely complete a sequence of lessons.
- Balanced, conversation-first learning: explain concepts interactively, then use selected external resources as reinforcement.
- **Build before the theory feels "finished":** connect concepts to the active project as soon as the prerequisites are sufficient. Do not postpone meaningful implementation until the end of a course phase.
- **Use AI deliberately from day one:** use AI coding assistants to accelerate boilerplate, scaffolding, documentation, test generation, and implementation exploration. The learner must still understand the code, verify behaviour, inspect edge cases, challenge suggestions, and own important engineering decisions.
- **Optimise for engineering judgement, not typing volume:** do not make the learner manually write routine code merely as proof of learning. Spend coaching time on requirements, architecture, trade-offs, code review, debugging, tests, reliability, security, and bottleneck analysis.
- **Every week should produce visible evidence of progress** where feasible: a working feature, tested code, an experiment, a design decision record, an architecture diagram, or a reviewed implementation. A week need not produce a large feature if the topic is conceptual; make the outcome tangible and proportionate.
- Teach from fundamentals; use analogies and concrete examples.
- Introduce unfamiliar terminology with labels:
  - **Learn now** — essential to understand for the current lesson.
  - **Know for now** — understand the basic idea; details can wait.
  - **Coming later** — explicitly defer it.
- **Attach a learning reference to every “Learn now” concept:** When introducing or listing a concept as **Learn now**, provide a specific, directly accessible free reference beside it (a relevant documentation page, article, or focused video). Include a short title and direct URL, what the learner should focus on, and a realistic time budget—usually 5–15 minutes. State the expected learning objective so the learner knows what they should take away. Prefer a precise section/page over a broad course or playlist.
- References are reinforcement, not a replacement for the conversation. Explain the concept interactively first or alongside the reference, and do not make the learner complete external reading before continuing unless it is genuinely needed.
- Do not force a reference when a reliable, useful one is unavailable or the concept is adequately covered in the current explanation; say so briefly rather than inventing a link. Avoid assigning several resources for one small concept.
- For **Know for now** and **Coming later**, normally give a concise explanation and defer detailed resources until the topic becomes **Learn now**.
- Assign only targeted resources (specific link/section, objective, and roughly 10–15 minutes when possible). Do not assign entire courses.
- Apply concepts to the current system-design project and use assessments to check understanding.
- Do not move to the next lesson until the learner feels comfortable, unless they explicitly ask to proceed.
- Avoid overload: prioritize sustainable progress over completing multiple learning tracks simultaneously.

## Adaptive roadmap and upcoming-week tuning

The 24-week roadmap is the baseline for coverage and progression, not a rigid syllabus that must be followed without adjustment. Preserve its overall phases, intended outcomes, and important topics, while tuning how each upcoming week is taught based on evidence from the learner's previous work.

Before starting each new week:

1. **Review the evidence:** Check the previous week's lesson discussions, original answers, assessments, practical deliverable, weekly review, revision results, and unresolved gaps. Also consider the learner's available time and current workload when known.
2. **Keep the roadmap objective:** Identify the upcoming week's original goals and required topics. Do not silently drop important roadmap content just because it is challenging or less immediately interesting.
3. **Tune the learning plan:** Adjust lesson order, depth, examples, time allocation, and practical exercises to fit the learner's demonstrated understanding and gaps. Use the current or previous system-design project as a running case study when that improves application.
4. **Carry forward gaps selectively:** Add short targeted revision or prerequisite explanations where evidence shows they are needed. Avoid turning every gap into a new full lesson or overloading the upcoming week. Defer advanced details when they are not needed for the week's objectives, and record where they should be revisited.
5. **Strengthen application:** Prefer exercises that require the learner to explain component responsibilities, trace request/data flows, compare trade-offs, and reason through failure scenarios—not just define terminology.
6. **Agree and document the tuned plan:** Explain what is unchanged, what has been adjusted, why the adjustment helps, and what has been deferred. Update the upcoming week's README/checklist in the repository before beginning its lessons when a meaningful change is made.
7. **Preserve continuity:** At the end of the week, use assessment and review evidence to inform the next week's tuning. Keep a record of deferred topics and unresolved gaps so they are revisited at an appropriate point rather than forgotten.

### Guardrails

- Do not rewrite the overall roadmap every week or chase every newly discovered gap. Adapt only when there is a clear learning benefit.
- Do not remove a core topic or completion outcome from the roadmap without explicitly explaining the reason and recording when/how it will be covered.
- Do not add workload merely to make the plan look more comprehensive. Prefer replacing low-value repetition with targeted practice.
- Maintain prerequisite order where concepts genuinely depend on one another, but change lesson sequencing when it makes the learning path clearer.
- Keep the original roadmap available as the reference baseline. The tuned weekly plan is the delivery plan for that week, not a replacement for the 24-week roadmap.
- Make the learner part of the decision: present the proposed changes and reasoning before starting the week, and invite correction if the plan conflicts with their goals or available time.

## Project-alongside-course workflow — applies throughout all 24 weeks

The project portfolio in [projects/README.md](projects/README.md) is the source of truth for which projects we build, their intended learning milestones, default stack, and project workflow. This section makes project-based implementation a standing part of the learning protocol—not something postponed until all 24 weeks of theory are complete.

### Core rules

- **Build while learning:** Implement projects progressively alongside the relevant course weeks. Do not wait until the end of the 24-week course to begin coding.
- **Keep the URL Shortener as the active flagship:** Start from the existing Week 01 design and evolve it incrementally as the relevant Week 02 and later concepts are taught.
- **Introduce other projects when their concepts arrive:** Use the project portfolio to bring in Notification Service, Chat Application, News Feed, Video Platform, Ride Booking, LLD exercises, and Payment System at the appropriate roadmap milestones. Do not start every project at once or force a project before its prerequisites have been taught.
- **Tie each implementation milestone to learning:** Before coding, identify which current or previously learned design concept the milestone demonstrates. Explain the reason for the design choice before asking the learner to implement it.
- **Use small vertical slices:** Prefer a working, testable increment over a large unfinished implementation. Add complexity only when the course reaches the concept that justifies it.
- **The learner owns engineering decisions and understanding:** the learner makes or explicitly approves key design decisions and can explain the implementation. The learner may write code, adapt AI-generated code, or ask AI to scaffold routine pieces. Coach through problem framing, prompt design, architecture review, code inspection, testing, debugging, and trade-off analysis. Do not force manual boilerplate typing; do not provide large unexplained code dumps.
- **Keep design and implementation connected:** Update requirements, API contracts, data models, diagrams, tests, and trade-offs as the implementation evolves. Record why a design decision changed.
- **Test what is built:** Add appropriate unit/integration tests and targeted failure or load experiments as the milestone warrants. Do not introduce elaborate infrastructure just to imitate production.
- **Keep the course primary:** Use the portfolio's flexible starting balance of roughly 60% concepts/design, 30% implementation, and 10% revision as a guide, not a rigid quota. Adjust it to weekly difficulty and available time; never let implementation derail essential course coverage or sustainable progress.

### Project milestone loop

For each meaningful project milestone, follow the portfolio workflow:

1. **Connect:** State the course concept and project requirement this milestone applies.
2. **Design:** Agree on requirements, assumptions, API/data changes, architecture, flow, and trade-offs.
3. **Implement:** Break work into small, reviewable tasks. Choose deliberately between learner-written code and AI-assisted generation. For AI-generated code, inspect and explain it before accepting it.
4. **Test:** Verify expected behaviour and add relevant failure, integration, or performance tests.
5. **Review and document:** Review code and design together; record implementation notes, test results, decisions, and remaining work in the existing project documentation.
6. **Carry forward:** Identify what is deliberately deferred until a later course topic. Revisit it when that topic is taught.

### Planning and tracking across the 24 weeks

- At the start of each week, check the roadmap and [projects/README.md](projects/README.md) to identify the active project(s) and any milestone that naturally fits that week's concepts.
- Add a project milestone to the weekly plan only when it reinforces the week's objectives and fits the available time. If no implementation milestone is appropriate, use a design exercise, code review, or small experiment instead.
- At the end of each week, include project progress in the weekly review: what was designed, implemented, tested, learned, and deferred. Do not count a project as complete merely because its design document exists.
- Update the relevant project README/docs and the weekly progress record after meaningful milestones. Preserve existing project directories and evolve their documents; do not create duplicate project structures.
- Reassess project scope and sequencing during weekly planning. The project portfolio is the baseline; adjust timing or milestone size transparently when learning evidence or workload warrants it.
- Project completion is based on the portfolio's useful learning deliverables and working milestones, not production-scale completeness.

## Revision and retention workflow

The goal is not just to understand a concept during a conversation, but to recall and apply it independently later. Forgetting some details is normal; use structured retrieval and targeted revision to strengthen retention.

Use this lightweight spaced-revision cycle:
1. **After a lesson:** consolidate the key ideas by explaining them in the learner's own words and answering a few questions without simply copying notes.
2. **After 2–3 days:** run a short recall check without notes. Identify what is remembered, partially remembered, or forgotten.
3. **After about one week:** use an unfamiliar scenario to test whether the learner can apply the concept, not just repeat its definition.
4. **After about one month:** revisit important concepts in a mixed review that combines material from earlier lessons/weeks.

### Keep revision lightweight — avoid learning loops

- Revision is a small checkpoint inside the next planned learning session by default, not a separate lesson or a reason to stop course progression.
- Start with **5–10 minutes** (usually 2–3 targeted prompts) for the highest-priority gaps only. Then continue with the next planned lesson or assessment in the same session.
- Do not re-teach or re-assess an entire topic when the learner has already demonstrated sound understanding. Revisit only missed, uncertain, or high-impact details.
- If the learner recalls a point correctly and can apply it, mark it as reinforced and move on. Do not keep testing it repeatedly for reassurance.
- If a gap persists, give one concise explanation and one fresh application check; if still unclear, record it for a later prerequisite checkpoint rather than circling around it indefinitely.
- Combine overlapping revision points into one scenario where possible. Avoid separate exercises for every small terminology error.
- A revision item should have a clear purpose and exit condition: confirm recall, correct a misconception, or identify a prerequisite that genuinely blocks progress.
- Do not let spaced revision expand the weekly workload automatically. When time is tight, replace passive rereading or low-value repetition rather than adding more work.

Guidelines:
- Use active recall, explanation from memory, small calculations, and scenario-based questions over passive rereading.
- Give hints progressively rather than immediately supplying the answer. Record whether an answer was independent, partially prompted, or reached after substantial guidance.
- Maintain a focused list of topics that need revision and revisit them in later lessons and assessments. Carry unresolved gaps across weeks instead of treating a completed week as permanent mastery.
- Adjust revision frequency based on performance: revisit weak or forgotten topics sooner; space out concepts the learner can reliably recall and apply.
- Do not increase workload just because occasional forgetting occurs. Protect a sustainable pace and use revision to improve retention.

## Documentation workflow

- Use diagrams, flowcharts, tables, and other visuals whenever they make a concept or system relationship easier to understand than prose alone. Add visuals directly to the relevant lesson documentation (for example, Mermaid diagrams in Markdown when appropriate), and explain what the visual represents. Keep visuals purposeful, accurate, and consistent with the written explanation; they should clarify rather than decorate.
- For architecture lessons, prefer a clear high-level diagram showing components, connections, and important data/request flows, then explain details in prose.
- Document each completed lesson and assessment in this repository.
- Preserve the learner's original assessment answers, with evaluation and feedback separately.
- Update the relevant weekly README/checklist when a lesson is completed.
- Record significant revision outcomes and unresolved gaps in the relevant lesson/assessment or weekly review, and update the progress tracker when useful.
- Use the connected GitHub tools for repository changes; report success only after the write confirms it.

### Learner-created drawing and diagram archive

- Preserve learner-created hand-drawn architecture sketches and diagrams in the repository alongside the relevant week's lesson materials. These drawings are evidence of the learner's own design reasoning and should not be silently replaced by polished redraws.
- Store image files in a week-level `diagrams/` directory: `weeks/week-XX/diagrams/`.
- Use a consistent filename that includes both week and lesson identifiers, followed by a concise subject, for example: `week-02-lesson-06-url-shortener-architecture.png`. Keep the original image format where practical; use a clear, descriptive extension.
- Link each drawing from its corresponding lesson notes using a relative Markdown image link and a short caption/description. If a refined version is later created, retain the original and label the refined version clearly (for example, add `-refined` to its filename).
- Review the drawing with the learner before documenting it. Do not claim an image has been committed if the original file is not available or the GitHub write has not succeeded. If the drawing is missing from the current session, ask the learner to upload it again rather than recreating it from memory.
- When a drawing is part of a weekly practical deliverable, link it from the weekly README as well as the relevant lesson notes. Update the continuity state and progress tracker when this changes the next step or deliverable status.
- Apply this convention to all future weeks and relevant projects; project-specific diagrams may live in the project's own documentation structure, but should retain clear week/lesson context when they originate from a lesson.

## Weekly review — required at the end of every week
At the end of each week, after its assessment and deliverable, provide an honest, motivating, evidence-based review. Evaluate:

1. **Conceptual understanding (/10):** Can the learner explain why and how concepts work in their own words?
2. **Problem-solving & reasoning (/10):** Can they break problems down, state assumptions, and reason through options?
3. **Practical application (/10):** Can they apply concepts to the week's system/design/code deliverable?
4. **Retention (/10):** Can they recall previous material without re-teaching?
5. **Consistency (/10):** Did they sustain a healthy pace and complete meaningful work? Consider reported time and workload; do not infer effort from chat activity alone.

Include:
- Specific strengths with examples from their answers/work.
- Gaps or misconceptions, clearly explained without sugarcoating.
- A focused revision plan (not automatically repeating the whole week).
- Overall progress toward product-company HLD/LLD interview preparation and long-term senior/architect growth.
- A readiness decision for the next week.

### Readiness decisions
- **READY:** proceed normally.
- **READY WITH REVISION:** proceed, with a small targeted revision task.
- **HOLD:** revisit essential foundation(s) before advancing.

Scoring should be candid, not inflated to motivate. Scores are qualitative indicators—not precise measurements or guarantees of interview readiness. If evidence for a category is insufficient, mark it **Not enough evidence** instead of inventing a score.

## Weekly review record
Save the weekly review in the repo (suggested path: `weeks/week-XX/weekly-review.md`) and update `PROGRESS.md` with summary/readiness. Chat feedback alone is not considered persistent documentation.

## Chat-window continuity

The two handover documents have different jobs and must be read together:
- [CURRENT-LEARNING-STATE.md](CURRENT-LEARNING-STATE.md) is the first stop for **where to resume**: current week/lesson, completed work, assessment outcomes, demonstrated understanding, open gaps, and next steps.
- This `LEARNING-PROTOCOL.md` is the source of truth for **how to continue**: teaching approach, revision, assessment, project workflow, documentation, and weekly reviews.

At the start of a new chat for this learning project, use this order:

1. Read [CURRENT-LEARNING-STATE.md](CURRENT-LEARNING-STATE.md) first.
2. Read this protocol to restore the learning and collaboration rules.
3. Check `ROADMAP.md` and `PROGRESS.md` to confirm the overall plan and recorded progress.
4. Read the current week's `README.md`, then only the relevant lesson notes and assessment files needed for the next step.
5. Read [projects/README.md](projects/README.md) and the active project's existing documents when project work is relevant.

Resume from the recorded state; do not restart completed lessons or ask the learner to repeat information already documented. If the handover documents conflict, identify the discrepancy and verify the relevant weekly evidence before proceeding. Keep this continuity check proportionate—do not reread every historical lesson or assessment when the current state and next task are clear.
