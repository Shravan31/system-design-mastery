# DSA — 2027 product-company interview track

This is a focused parallel track for 2027 SDE / AI-engineering interviews at top product companies. DSA reasoning is language-independent; **C++ is the primary interview and practice language**.

## Learner baseline and target
- Experience: 4 years; current level: intermediate, with 250+ LeetCode / GeeksforGeeks problems solved (self-reported).
- Target: SDE roles with an AI focus at MAANG-level product companies.
- Primary language: C++20. Java core and Python basics are secondary.
- Available time: approximately 1 hour/day. Interview timing is not yet scheduled.
- Priority: independent pattern recognition, rigorous reasoning, clean implementation, testing, and interview communication—not raw problem count.

## How the track works
1. **Diagnose before prescribing.** Complete three unseen problems of increasing difficulty, one at a time. Do not reveal the topic/pattern before solving.
2. **Build the roadmap from evidence.** Use diagnostic and ongoing performance to decide depth, order, and revision. The topic coverage below is a baseline, not a rigid syllabus.
3. **One problem at a time.** Supply an original problem or fresh variation, constraints, and checked examples without naming the pattern.
4. **Interview sequence:** brute force → bottleneck analysis → optimisation → correctness reasoning → C++ implementation → tests.
5. **Progressive hints only:** nudge → key idea → outline. Show a complete solution only when explicitly requested.
6. **Strict code review:** correctness, edge cases, complexity, readability, and a concrete counterexample whenever code has a bug.
7. **Close the loop:** record the pattern, recognition clues, a harder follow-up, and any mistake/revision item.
8. **Adapt difficulty:** increase challenge after independent, efficient solutions; give a related prerequisite problem after substantial struggle.
9. **Mix learned topics:** once introduced, revisit topics in unlabeled mixed problems.
10. **Retain knowledge:** bring back weak patterns after a few days and in later mixed practice.

## Weekly time budget
Target approximately 6 hours/week, within the stated 1-hour/day limit.

| Session | Activity | Time |
|---|---|---:|
| Mon–Fri | One focused problem or continuation, including reasoning and tests | 60 min/day |
| Weekend | Mock interview: two problems plus follow-ups | 45 min |
| Weekend | Score review and mistake-log update | 15 min |
| One remaining day | Rest or optional light recall | — |

Do not force a new problem into every session. A difficult problem may span multiple days. The weekend mock is part of the weekly hour budget, not extra mandatory work.

Suggested 60-minute practice: 5 min recall; 10 min brute force; 15 min optimisation and correctness; 20 min implementation; 10 min tests and complexity. Adjust when a problem needs more time. During diagnostics, follow the staged questioning rather than timing rigidly.

## Baseline topic roadmap
The order below provides a dependency path. Tune it after diagnostics; topics can be combined or revisited, but none of the requested core areas should silently disappear.

| Phase | Indicative weeks | Coverage and outcomes |
|---|---:|---|
| 1. Foundations | 1–2 | Arrays, strings, hashing; frequency maps, prefix/suffix reasoning, counting, grouping |
| 2. Linear scans | 3 | Two pointers and sliding window; invariants, fixed and variable windows |
| 3. Search | 4 | Binary search; boundary correctness and search over an answer space |
| 4. Linear structures | 5–6 | Stacks, queues, linked lists; monotonic structures and pointer manipulation |
| 5. Trees and priority | 7–9 | Trees/BSTs, heaps; DFS/BFS, recursion, top-K and merge patterns |
| 6. Graph foundations | 10–12 | Graphs, traversal, topological ordering, shortest paths, union-find / disjoint sets |
| 7. Prefix structures | 13 | Tries; prefix lookup and appropriate use cases |
| 8. Choice and exploration | 14–15 | Greedy and backtracking; proof of choices, pruning and state-space search |
| 9. Dynamic programming | 16–18 | DP state design, transitions, memoisation/tabulation, 1D/2D and subsequence problems |
| 10. Low-level reasoning | 19 | Bit manipulation; masks, shifts, parity and bitwise properties |
| 11. Interview integration | 20+ | Mixed unseen problems, timed rounds, weak-area repair and company-style mocks |

These are indicative phases, not a promise that each topic takes exactly one week. A topic can take longer or be combined with another based on demonstrated skill. Diagnostics determine the actual first weeks.

## Diagnostic checkpoint
Three problems are delivered sequentially, increasing in difficulty. Each must be validated for solvability and example correctness before presentation.
- [ ] Diagnostic 1 — pending learner's brute-force approach
- [ ] Diagnostic 2 — not yet assigned
- [ ] Diagnostic 3 — not yet assigned
- [ ] Initial weak-area map — pending all three diagnostics

Do not reveal a diagnostic's intended pattern before the learner attempts it.

## Problem coaching and review rubric
For each problem, capture:
- Problem identifier and date.
- Learner's brute-force approach and complexity.
- Optimised approach and why it is correct.
- Implementation link or code excerpt.
- Review: correctness, edge cases, time/space complexity, readability.
- Hint level required: independent / nudge / key idea / outline / full solution requested.
- Time taken (learner-reported).
- Pattern and recognition signals, recorded after the attempt.
- Harder follow-up.
- Mistake-log entry and revisit date, if applicable.

Never mark a problem independently solved if a decisive hint or solution was supplied. Distinguish a correct idea from a correct implementation.

## Weekend mock interview
Every weekend, run a 45-minute mock with two problems and follow-ups. Use a mix of learned topics; do not reveal patterns. Ask the learner to report actual time taken.

Score each dimension from 1–10 with concrete evidence:
1. Problem solving and approach selection.
2. Coding correctness and implementation quality.
3. Communication and explanation.
4. Testing and edge-case coverage.

Give a candid **Hire / No Hire** verdict for that mock, with reasons and the highest-priority improvement. A mock verdict is a coaching signal, not a prediction or guarantee of a real hiring outcome. Do not inflate scores.

## Mistake log and spaced revision
Maintain the mistake log in [DSA-TRACKER.md](DSA-TRACKER.md). Record concrete failure modes, not just topic names: missed negative values, invalid window invariant, off-by-one binary-search boundary, incorrect DP state, incomplete graph visitation, or untested overflow.
- Revisit a weak pattern after 2–3 days with a short recall prompt or fresh variant.
- Re-test it after about a week in mixed practice.
- Retest persistent gaps later; retire an item only after independent recall and application.
- Do not repeatedly drill a pattern that the learner can recognise and apply.

## C++ environment
Use C++20 and a local compiler (clang++ on macOS is a good default; g++ is also supported). See [CODEX-SETUP.md](CODEX-SETUP.md) for repository workflow, compiler checks, VS Code tasks, and Codex usage.
- Starter template: [templates/problem.cpp](templates/problem.cpp)
- VS Code build task: repository-root .vscode/tasks.json
- Compile with warnings enabled and test using standard input/output.
- Keep one problem per source file under 05-DSA/problems/ when saving solutions. Use descriptive names; do not commit compiled binaries.

## Free reference shelf
Use references selectively after a concept has been introduced in coaching.
1. [NeetCode Roadmap](https://neetcode.io/roadmap) — cross-check topic coverage and curated practice.
2. [LeetCode](https://leetcode.com/) — timed practice and problem statements.
3. [GeeksforGeeks](https://www.geeksforgeeks.org/) — alternate explanations and topic drills.
4. [VisuAlgo](https://visualgo.net/en) — visualise selected data structures and algorithms.
5. [C++ reference](https://en.cppreference.com/w/cpp) — verify language/library behaviour.

## Continuity
At the start of a new DSA chat, read this file, then [DSA-TRACKER.md](DSA-TRACKER.md), and the DSA section in [CURRENT-LEARNING-STATE.md](../CURRENT-LEARNING-STATE.md). Resume the exact pending problem or revision item. Do not restart completed diagnostics or ask the learner to repeat documented information.
