# Week 02 — Lesson 06 Assessment: End-to-End Request Journey

## Result

**Score: 46.7/50 (9.34/10) — READY WITH MINOR REVISION**

The learner answered five scenario-based questions independently. The assessment focused on explaining the system as a connected architecture and reasoning about failures, consistency, and trade-offs.

## Question 1 — Complete request journey

**Score: 9.2/10**

### Learner's answer (summary)

The browser resolves `sho.rt` through DNS and receives the CDN IP. It establishes TLS connection 1 with the CDN and sends the HTTPS request. On a CDN miss, the CDN establishes TLS connection 2 to the configured Load Balancer/origin. The Load Balancer terminates TLS and routes to a healthy application server. The application checks Redis; on a miss it queries PostgreSQL, populates the cache when found, and returns 302 with the original URL in the Location header. A confirmed missing mapping returns 404. If configured, LB-to-application TLS is a third connection.

### Feedback

Strong end-to-end explanation. Correctly identified separate TLS connections, CDN hit/miss, health-based routing, Redis cache-aside lookup, PostgreSQL source of truth and redirect response.

Refinements:
- CDN initiates the origin TLS handshake as the TLS client; LB is the TLS server.
- With backend re-encryption, LB initiates another independent handshake to the application and validates its certificate.
- A DB outage on a cache miss is not a 404; use a temporary service failure such as 503 because absence cannot be confirmed.

## Question 2 — Application server failure

**Score: 9.5/10**

### Learner's answer (summary)

Health checks remove a server after a configured threshold (example: three consecutive failures). New requests go to healthy instances. For a create request that may have committed before a crash, an idempotency key prevents duplicate creation on retry. Because servers are stateless and share PostgreSQL, another instance can retrieve the committed mapping.

### Feedback

Correctly covered health checks, configurable thresholds, healthy routing, idempotency and shared state.

Refinements:
- In-flight requests are not automatically migrated and may fail.
- Idempotency needs durable/shared state and atomic enforcement; a DB commit may succeed even if the response is lost.
- A healthy server can also use shared Redis, provided its cache state is valid.

## Question 3 — Replica lag and consistency

**Score: 9/10**

### Learner's answer (summary)

A 404 is incorrect because the mapping exists in the primary, which is the source of truth. The replica has not received the write yet. The learner asked whether the application should cross-check the primary, while recognizing that doing so on every replica miss could recreate primary load. They concluded that replica lag must be managed.

### Feedback

Correctly identified asynchronous replication lag and the false-404 risk. Correctly questioned indiscriminate primary fallback.

Useful strategies:
- Route immediate post-write reads to the primary.
- Populate Redis after a successful write and serve the verified value.
- Monitor replica lag and avoid lagging replicas for consistency-sensitive reads.
- Use primary fallback selectively, not for every ordinary replica miss.

Replication lag can occur during healthy asynchronous replication; it is not necessarily a replication failure.

## Question 4 — Diagnose before adding components

**Score: 10/10**

### Learner's answer (summary)

Do not approve adding an API Gateway, CDN or application servers immediately. First identify the root cause. If the DB connection pool is the bottleneck, unrelated components will not help. Monitor the system and choose components only after understanding the actual bottleneck.

### Feedback

Excellent engineering judgment. Diagnose before scaling; choose a solution matched to the bottleneck; avoid complexity that does not solve the problem.

Examples:
- Pool exhaustion → inspect pool sizing, connection use and concurrency.
- Slow queries → inspect query plans and indexes.
- Primary read pressure → optimize reads, cache or distribute reads.
- App CPU pressure → optimize application code or add app instances.
- Geographic latency → evaluate CDN coverage for suitable content.

## Question 5 — Freshness versus read performance

**Score: 9/10**

### Learner's answer (summary)

After a successful DB update, invalidate Redis and populate it with the updated mapping so subsequent reads can use the cache. The learner was concerned that CDN caching could serve stale responses until TTL expiry and that read replicas can lag. They preferred updating Redis with the new value.

### Feedback

Good decision for a mutable redirect when freshness is important.

Refinements:
- Commit the DB update first; only then replace/invalidate the cache.
- Replacing the cache value with the new mapping can be sufficient; separate delete-then-set is not always necessary.
- If Redis is unavailable or loses the new value, route consistency-sensitive reads to the primary rather than a lagging replica.
- Avoid shared CDN caching by default for mutable redirects, or use short TTLs and explicit invalidation.
- Concurrent updates and cache fills can race; versioned cache entries or coordinated invalidation can address this at a more advanced level.

## Overall evaluation

### Strengths demonstrated

- Complete request/response journey.
- DNS and independent TLS connection boundaries.
- CDN hit/miss and stale redirect behaviour.
- Load Balancer health checks and stateless application instances.
- Idempotent retry after ambiguous request outcomes.
- Redis cache-aside and PostgreSQL source-of-truth roles.
- Read replicas, replication lag and read-after-write consistency.
- Database scaling constraints: connection pools, query cost/indexing and traffic distribution.
- Evidence-based bottleneck diagnosis and selective caching decisions.

### Revision priorities

1. TLS client/server roles and the distinction between forwarded-protocol headers and actual encryption.
2. 404 versus 503 when PostgreSQL is unavailable.
3. CDN cache invalidation is independent of Redis invalidation.
4. Cache update concurrency/races (defer deeper study until the relevant lesson).

### Readiness

**READY WITH MINOR REVISION.** The learner can explain the end-to-end architecture and make sound trade-off decisions. Continue to Week 02 practical deliverable and Lesson 07/week review; do not mark Week 02 complete yet.
