# Lesson 07 — URL Shortener Architecture Assessment

## Assessment format

This assessment records the learner's answers and the feedback from the guided architecture review. The discussion was conversational rather than a timed written test.

## Learner's original reasoning and answers

### 1. Architecture diagram

The learner produced an architecture diagram containing:
- Clients
- Load balancer
- Multiple application servers
- Redis
- Primary database
- Replica database

The diagram was reviewed as a sound first architecture. Refinements discussed:
- Each application server should be able to access both Redis and the database.
- The primary replicates changes to the replica.
- The load balancer also needs a highly available deployment.

### 2. Component responsibilities

| Component | Learner's understanding | Feedback |
|---|---|---|
| Load balancer | Distributes incoming traffic and contributes to application availability | Correct direction. It health-checks servers and routes new requests away from unhealthy instances; it does not guarantee availability alone |
| Application server | Validates requests, generates codes, and inserts mappings into DB | Correct core responsibilities. Also handles idempotency, cache reads/invalidation, collision retries, and redirect responses |
| Redis | Caches frequently used data to reduce DB reads | Correct. It is an optimization, not the source of truth |
| Primary DB | Source of truth, handles reads/writes, replicates updates, enforces unique short codes and indexes | Correct |
| Replica DB | Can be promoted when primary crashes and then handle operations | Correct at a high level; promotion must account for health and replication lag |

One correction during the discussion: invalid URL input should return 400 Bad Request, not 404. A 404 is appropriate when a requested short code is confirmed absent.

### 3. Failure scenarios

#### Scenario A — Application server crashes

Learner initially reasoned that the load balancer would send requests to healthy servers and considered whether it would retry in-flight requests.

Feedback:
- The load balancer can route new requests to healthy instances.
- Blindly retrying every in-flight request is unsafe.
- A redirect GET is generally safe to retry.
- A create POST may already have committed even if the response was lost; use an idempotency key and durable result record.

#### Scenario B — Redis unavailable

Learner's answer: the system can remain functional because Redis is an optimization; the application can use the database instead.

Evaluation: Correct. Important caveat: database load and latency may rise, so use controlled timeouts/retries and monitor load.

#### Scenario C — Primary database crashes

Learner's answer: a failover mechanism promotes a healthy replica with the latest available updates, and the promoted replica handles reads and writes.

Evaluation: Correct at the introductory level. Refinement: asynchronous replication may lag, so the replica may miss some recent writes. Applications must discover and route to the new primary.

#### Scenario D — Requested short code does not exist

Learner's answer: return 404 Not Found and cache the missing result to avoid repeated requests for unavailable codes.

Evaluation: Correct. This is negative caching. Use a short TTL or invalidate the negative entry when a new code is created. Cache only a confirmed absence; a DB outage is not a 404.

#### Scenario E — Create request is retried after application crash

Scenario: the database commits the mapping, but the application crashes before the client receives the response. The client retries.

Learner's answer: without idempotency, the same request could create multiple short codes mapped to the same destination. Store an idempotency key with the short code and original URL; on retry, look up the key and return the previous successful result instead of generating another code.

Evaluation: Correct. Refinements:
- Keep the idempotency record durably in the database; Redis may be a cache but not the only persistence.
- Store a request fingerprint so reuse of the same key with different input can be rejected with 409 Conflict.
- Enforce uniqueness and handle concurrent requests with the same key atomically.
- The same destination URL can intentionally have multiple short codes, so the URL itself is not the idempotency key.

#### Scenario F — 10,000 simultaneous requests for one uncached short code

Learner's answer: allow one request to query the database and make the others wait; share the result and cache it in Redis.

Evaluation: Correct. This is request coalescing/singleflight and prevents a cache stampede. If implemented only within each app server, there may still be one DB query per server. Distributed coordination can reduce that further but adds complexity.

## Additional design discussion

- A queue between the application and database would change creation into an asynchronous workflow, typically returning 202 Accepted and a job ID. For the initial design, synchronous database persistence is simpler.
- Cache-aside: check Redis, query DB on miss, populate cache.
- Updating a destination: update DB first, then invalidate cache. TTL bounds stale duration if invalidation is missed.
- A load balancer improves availability but can itself be a single point of failure unless deployed redundantly.
- Application servers should be stateless so requests can be handled by any healthy instance.

## Assessment outcome

**Outcome: Core architecture concepts understood, with useful refinements to retain.**

Strengths demonstrated:
- Correctly assigns source-of-truth responsibility to the primary database.
- Understands Redis as a replaceable optimization.
- Thinks through component failure and degraded operation.
- Identifies cache stampede and independently proposes request coalescing.
- Understands why retries can create duplicate operations and how idempotency addresses them.
- Recognizes that replicas and failover improve resilience but involve replication-lag trade-offs.

Revision points before the Week 01 assessment:
1. Durable and atomic idempotency handling under concurrent requests.
2. Difference between a confirmed 404 and a dependency failure.
3. Negative-cache TTL/invalidation trade-off.
4. Local versus distributed request coalescing.
5. Replica lag and failover data-loss risk.
6. Why asynchronous queues change the API contract.

This assessment is a guided review, not a claim of production-level mastery. The Week 01 assessment will test whether the learner can combine these decisions into a coherent end-to-end design.
