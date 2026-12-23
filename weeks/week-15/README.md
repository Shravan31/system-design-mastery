# Week 15: UML and concurrency

## Goal
Class/sequence diagrams; locks; race conditions; thread safety; optimistic/pessimistic locking.

## Tasks
- [ ] Study the topics and take notes in your own words.
- [ ] Follow the ordered references below; focus only on relevant sections.
- [ ] Complete this week's practical task: Design seat booking with temporary holds and concurrent requests.
- [ ] Complete the assessment without looking at a prepared solution.
- [ ] Commit your notes, diagrams, code, or design document.

## Ordered references
Awesome Low Level Design; language official concurrency docs.

## Carry-forward exercise from the URL Shortener

Revisit the intentionally deferred concurrent-update limitation documented in [the URL Shortener project](../../projects/url-shortener/README.md).

Scenario: two authorized update requests target the same short code close together. PostgreSQL commits both updates, while Redis cache writes/invalidations may complete in a different order or race with a cache fill.

Use this as a practical case study to:
- Identify the possible race conditions and stale-cache outcomes.
- Distinguish database transaction correctness from cache consistency.
- Compare a simple last-write-wins policy, optimistic locking/version checks, and pessimistic locking.
- Decide which protection belongs in PostgreSQL and which is needed around cache updates.
- Explain the complexity and operational cost of each option.

Do not implement or introduce distributed locking in the URL Shortener before this week.

## Assessment
What is a race condition? How do you prevent double booking? Compare optimistic and pessimistic locking.

## Deliverable
Create BookMyShow-style seat booking sequence and concurrency notes.

## Reflection
- What can I explain confidently?
- What is still unclear?
- What trade-off did I learn to reason about?
- What should I revise next week?

## Completion criteria
Do not mark this week complete until the assessment and deliverable are saved in the repository.
