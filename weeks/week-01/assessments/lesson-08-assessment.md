# Lesson 08 — Week 01 End-to-End Assessment

## Format
Conversational, interview-style assessment. The learner answered one question at a time. This record summarizes the learner's reasoning and the feedback given.

## 1. Requirements and product behaviour

The learner identified the core flow: submit a long URL, validate it, generate a unique short code, persist the mapping, return the short URL, and redirect visitors using the code. They also identified availability, correct redirects, performance, and monitoring.

Refinements:
- Validate URL syntax and allow only http/https; do not require the destination to be reachable at creation time.
- Invalid create input is 400. A confirmed unknown short code is 404. A DB outage is not 404.
- MVP exclusions: custom aliases/branding, accounts, analytics, QR codes, expiry, and password-protected links.
- One short code maps to one destination; the same destination may have multiple short codes.
- Same idempotency key + same request returns the stored result. Same key + different request returns 409 Conflict. Different keys may intentionally create different links for the same URL.

## 2. Capacity estimation

Given 10M DAU, 2 creates/user/day, and 20 redirects/user/day, the learner correctly calculated:
- 20M creates/day.
- 200M redirects/day.
- Redirects are approximately 10× creates.

Average QPS:
- Create: 20M / 86,400 ≈ 231 QPS.
- Redirect: 200M / 86,400 ≈ 2,315 QPS.

With a 5× peak multiplier:
- Create peak: approximately 1,155 QPS.
- Redirect peak: approximately 11,575 QPS.

The formulas, arithmetic, and interpretation were correct.

## 3. Storage estimation

With an assumed 500 bytes per mapping:
- 20M × 500 bytes = approximately 10 GB/day.
- Approximately 3.65 TB/year before indexes, replicas, backups, logs, and headroom.

The learner correctly treated this as a rough estimate rather than an exact physical-storage forecast.

## 4. Short-code length and collisions

The learner noticed that the earlier 11-character Base62 choice was based on 100M lifetime URLs and should be reconsidered for the new 7.3B/year estimate.

Correct reasoning:
- Base62 code space is 62^L.
- Increasing from 11 to 12 characters multiplies the code space by 62.
- More generated codes increase the chance of at least one collision.
- More available combinations reduce collision probability.
- Capacity planning should include headroom because 7.3B/year is an estimate.

The learner chose a one-year planning horizon and agreed to include growth headroom.

Important follow-up:
- With 7.3B codes in one year, 11 characters is no longer acceptable under the previously selected 0.1% lifetime collision target.
- Birthday approximation: P ≈ 1 - exp(-n(n-1)/(2N)), where n is total generated codes and N = 62^L.
- Before adding headroom, approximate one-year collision probabilities are 40% for 11 characters, 0.82% for 12, and 0.013% for 13.
- 13 characters is a provisional one-year starting point only. Final length must be recalculated with explicit headroom and lifetime horizon.

## 5. Concurrent code generation

Scenario: two application servers generate the same code and both initially observe that it is unused.

Learner's answer: the DB unique constraint allows one insert and rejects the other; the losing server generates a new code and retries, initially up to three attempts.

Evaluation: Correct. The unique constraint is the correctness boundary; application-side check-then-insert is insufficient. Retry only on the short_code unique violation, not arbitrary DB errors. Three attempts is a tunable assumption to monitor, not a universal rule.

## 6. Idempotency after an ambiguous create result

Scenario: DB commits the mapping, then the application crashes before the client receives the response.

Learner proposed storing an idempotency key and comparing key + URL:
- Same key + same URL: return stored result.
- Same key + different URL: reject with an idempotency-key-reuse error.

Evaluation: Correct. Further requirements: scope the key appropriately, store a request fingerprint and result durably, enforce uniqueness, and handle concurrent requests atomically. Redis may cache results but cannot be the only durable record.

## 7. Redis and cache-aside

The learner chose Redis because redirects greatly outnumber creates. They described checking Redis first, querying the DB on a miss, populating Redis with a TTL, and invalidating cache after a destination update.

Evaluation: Correct cache-aside understanding.
- DB remains the source of truth.
- Update DB first, then invalidate/update cache.
- TTL bounds stale duration if invalidation is missed; expiry does not itself query the DB.
- Redis failure should degrade performance, not correctness.

## 8. Cache stampede and Singleflight

For 10,000 requests to the same uncached short code, the learner proposed one DB lookup, populating Redis, and sharing the result with waiting requests.

Evaluation: Correct. This is request coalescing / Singleflight.
- Local singleflight can still allow one DB query per application server.
- Distributed coordination can reduce cross-server duplicates but adds complexity.
- Singleflight combines same-key requests, not a large number of distinct cache misses.
- Additional DB protections include connection pooling, bounded concurrency, rate limiting/load shedding, timeouts, and circuit breakers.

The learner correctly chose to continue using the DB if Redis is unavailable.

## 9. Primary/replica, failover, and read/write splitting

The learner correctly explained:
- Promote a healthy replica if the primary fails.
- The promoted replica becomes the new read/write primary.
- Additional replicas can serve reads.
- Create POST requests go to primary.
- Redirect reads can use Redis and then a read replica on cache miss.

Refinements:
- Replication lag can make a replica miss a recent write.
- Route immediate read-after-write requests to primary when necessary.
- Failover must consider lag/data-loss risk, avoid split-brain, and update application routing.
- Database replication is normally performed by the DB replication mechanism, not by the application independently writing the same row to both DBs.

## 10. End-to-end architecture explanation

The learner described a highly available load balancer, multiple application servers, URL validation, random code generation, primary DB insertion, unique-constraint retries, Redis population, and the Redis-hit/DB-miss redirect flow. They correctly stated that a 404 should be based on the DB as source of truth, not merely a Redis miss.

Refinements:
- Include durable idempotency handling in create.
- Redis population failure must not fail an already committed create.
- Distinguish confirmed 404 from DB unavailability (503/appropriate server error).
- Use primary for reads requiring immediate read-after-write consistency.
- Do not require destination reachability during URL validation.
- Recalculate the code length for the new traffic estimate.

## 11. Optional dependency failure

Scenario: primary DB commits the mapping, but Redis is unavailable.

The learner selected 201 Created because the DB is the source of truth and Redis only optimizes reads.

Evaluation: Correct. Log/monitor cache-write failure and let redirect requests fall back to DB. A failed optional cache write should not turn a successful durable create into a 500 response.

## Outcome

**READY WITH REVISION.**

Strengths: capacity arithmetic, failure-oriented reasoning, database uniqueness under concurrency, idempotency concepts, cache-aside, independently identifying request coalescing, and understanding the DB as source of truth.

Revision points:
1. Recalculate code length with 7.3B/year, explicit headroom, and the 0.1% collision target.
2. Atomic idempotency under concurrent retries.
3. Read-after-write routing and replica lag.
4. Distinguish confirmed 404 from cache/DB dependency failures.
5. Protect DB during many distinct cache misses.
6. Understand which replication responsibilities belong to the DB.

This is a guided design assessment, not evidence of production implementation or operational mastery.
