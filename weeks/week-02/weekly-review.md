# Week 02 — Weekly Learning Review

## Outcome

**Status: COMPLETE**

Week 02's learning objectives have been covered. Lessons 01–06 were discussed, documented and formally assessed. The Lesson 07 scenario review and the component-by-component practical explanation are also documented.

The original hand-drawn architecture was reviewed during the learning sessions. Committing the image binary to the repository is deferred as an archival task; it is not a blocker for learning completion. The architecture reasoning and component responsibilities are preserved in the lesson notes and practical review.

## Evidence

- Lessons and assessments: [Week 02 tracker](README.md)
- End-to-end request journey: [Lesson 06](lessons/06-end-to-end-request-journey.md)
- Scenario review: [Lesson 07](assessments/lesson-07-scenario-review.md)
- Component explanation: [Practical Component Review](assessments/practical-component-review.md)

Lesson assessment results:

| Lesson | Score | Readiness |
|---|---:|---|
| 01 — DNS | 8/10 | Ready with revision |
| 02 — Reverse proxy, load balancing and health checks | 9/10 | Ready with revision |
| 03 — API Gateway | 8.5/10 | Ready with revision |
| 04 — CDN | 8.5/10 | Ready with revision |
| 05 — TLS termination | 9.2/10 | Ready with revision |
| 06 — End-to-end request journey | 9.34/10 | Ready with minor revision |

Lesson 07 was formative scenario practice, not a separately scored formal assessment.

## Concepts demonstrated with confidence

- DNS resolution and the distinction between DNS caching and existing connections.
- Reverse proxy and load-balancer responsibilities, backend health/readiness and traffic distribution.
- When an API Gateway may be useful, without treating it as mandatory infrastructure.
- CDN cache hits/misses, freshness, selective redirect caching and the independence of CDN and Redis invalidation.
- TLS termination and the three independent TLS connections in the discussed architecture.
- PostgreSQL as the source of truth and Redis as an optimization.
- Cache-aside behaviour, cache misses, negative caching and degraded operation during Redis/PostgreSQL outages.
- Protecting the database with admission control and distinguishing client rate limits (429) from system overload (503).
- Diagnosing bottlenecks before adding infrastructure.

## Areas to keep revisiting

- DNS resolver hierarchy and A/AAAA records.
- Readiness-check sensitivity and avoiding backend flapping.
- CDN freshness and invalidation after mutable redirect updates.
- Read-after-write behaviour when replicas lag.
- Cache-miss behaviour when the database is unavailable (503, not 404).
- Idempotency and concurrency, which will receive deeper treatment in later weeks.

These are targeted revision items, not reasons to repeat Week 02.

## Learning-process adjustment

The full end-to-end request journey had already been traced multiple times. Further repetition was no longer providing enough value, so the course moved forward to Week 03. Future revision should be short, targeted and embedded in later lessons.

Hours spent were not tracked reliably and are intentionally not estimated.

## Next step

Continue with **Week 03 — Data Stores and Database Scaling**, starting with relational versus NoSQL database trade-offs and using the URL Shortener as the running example.
