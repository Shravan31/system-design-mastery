# Week 01 — Weekly Learning Review

## Overall result
**Readiness: READY WITH REVISION**

The learner completed the Week 01 lessons and a conversational end-to-end URL shortener assessment. They can explain the core architecture and connect requirements, traffic estimates, database constraints, code generation, caching, and failure handling.

This is a guided design assessment. It does not establish production implementation or operational mastery.

## Scorecard

| Dimension | Score | Evidence |
|---|---:|---|
| Conceptual understanding | 8/10 | Correctly explained core URL-shortener concepts, DB uniqueness, cache-aside, idempotency, read replicas, and failover |
| Problem-solving and reasoning | 8/10 | Independently identified request coalescing, challenged the old code-length assumption when traffic changed, and chose graceful degradation when Redis fails |
| Practical application | 6/10 | Produced a coherent high-level design and API/data-flow decisions; no implementation or measured system behaviour was part of this week's evidence |
| Retention | 7/10 | Recalled and connected earlier lessons; briefly forgot the exact collision formula but reconstructed its purpose and relationship |
| Consistency | 8/10 | Progressed through seven lessons and completed a multi-stage assessment across sessions; exact study hours were not tracked |

**Average: 7.4/10**

Scores reflect observed evidence, not a standardized external benchmark.

## Strengths
1. Failure-oriented thinking: regularly asked what happens when Redis, an application server, or the primary DB fails.
2. Correctness boundaries: understands that the DB unique constraint, not an application-side pre-check, prevents duplicate short codes under concurrency.
3. Idempotency: connected ambiguous POST retries to durable idempotency records and distinguished same-key/same-request from same-key/different-request.
4. Caching: understands Redis as an optimization and the DB as source of truth.
5. Independent insight: proposed one DB lookup shared by many concurrent same-key cache misses, identifying request coalescing / Singleflight before being given the term.
6. Capacity reasoning: correctly estimated create and redirect QPS and recognized the read-heavy workload.
7. Trade-off awareness: understands that replicas improve read scaling but can lag, and availability mechanisms have limitations.

## Gaps to address
1. Code-space planning: the earlier 11-character choice was based on 100M lifetime URLs. Recalculate for 7.3B/year with explicit headroom, lifetime horizon, and 0.1% collision target.
2. Atomic idempotency: deepen transaction boundaries, unique constraints, in-progress requests, and concurrent duplicate handling.
3. Consistency: be precise about replica lag and read-after-write routing.
4. Failure semantics: distinguish confirmed 404 from cache miss, DB outage, or inability to verify absence.
5. Overload protection: Singleflight helps same-key misses, not many distinct misses. Learn bounded concurrency, connection pools, rate limiting/load shedding, and circuit breakers.
6. Implementation evidence: the design is conceptual. Later, implement a small version and test collision retries, idempotency, cache failure, and redirects.

## Targeted revision plan
- 15 min: birthday paradox and code-length calculation for 7.3B/year plus headroom.
- 15 min: atomic idempotency and concurrent duplicate requests.
- 15 min: primary/replica lag and read-after-write consistency.
- 15 min: cache stampede versus many distinct misses; DB protection mechanisms.

## Progress and readiness
- Lessons 01–07: studied.
- Week 01 end-to-end assessment: completed.
- URL shortener design deliverable: drafted with explicit open decisions.
- Next: carry revision points into Week 02, especially database consistency, replication, and resilience.

**Readiness: READY WITH REVISION.** The learner is ready to move forward, provided the code-length assumption and listed consistency/reliability gaps remain visible and are revisited.
