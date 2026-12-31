# Week 02 — Practical Component-Responsibility Review

This formative review records the learner's component-by-component explanation of the URL Shortener architecture after the Lesson 07 scenario review. It is not a new formal lesson assessment.

## PostgreSQL and Redis responsibilities

**Learner's explanation:** Redis is an optimization layer introduced to reduce database read traffic. PostgreSQL maintains the authoritative data, uniqueness and reliability.

**Feedback:** Correct. PostgreSQL is the durable source of truth and enforces data integrity (including the unique short-code constraint) and transactional writes. Redis is a cache; although Redis can be configured with persistence, this design does not rely on it as the authoritative store.

## Cache-aside read behaviour

The learner explained:

- **Cache hit:** Application reads the mapping from Redis and avoids a PostgreSQL query.
- **Cache miss:** Application queries PostgreSQL; if found, it populates Redis and returns the redirect.
- **Confirmed missing mapping:** The application may briefly negative-cache the miss, then returns 404.
- **Redis unavailable:** Bypass Redis and query PostgreSQL directly, provided the database has capacity.

**Feedback:** Correct. Negative-cache entries need a short TTL because a mapping may be created later. A Redis outage can shift the full read load to PostgreSQL, so the application may need admission control and load shedding.

## PostgreSQL unavailable

Scenario reviewed:

- **Redis hit:** Serve the cached mapping. A database outage alone does not make the cached value stale, although freshness cannot be guaranteed if an update was not propagated before the outage.
- **Redis miss:** The application cannot verify whether the mapping exists; return 503 Service Unavailable, not 404.

**Feedback:** Correct distinction between a known cached value and an unverified miss.

## Redis unavailable — protecting PostgreSQL

**Learner's explanation:** Since Redis handled most traffic, its outage would overload PostgreSQL. Limit incoming requests and reject excess requests with 503 to protect the system.

**Feedback:** Strong reasoning. Use admission control before the database is saturated, informed by connection-pool utilization, query latency, CPU and queue depth. Use 429 for a client-specific quota/rate limit and 503 for system-wide temporary overload. Retry policies should use exponential backoff with jitter.

## Load Balancer health checks

**Learner's explanation:** The Load Balancer tracks server health, removes a server after consecutive failed checks, routes new requests to healthy servers, and restores the server after it passes the configured recovery threshold.

**Feedback:** Correct. Distinguish liveness (process is running) from readiness (instance can accept traffic). A process may be alive but not ready, for example when its DB connection pool is exhausted. Thresholds reduce reactions to transient failures; if no healthy instances remain, return 503 rather than routing to an unhealthy server.

## Agreed architecture boundaries

- DNS resolution happens before the browser establishes TLS 1 with the CDN.
- TLS 1: Browser ↔ CDN.
- TLS 2: CDN ↔ origin Load Balancer when origin HTTPS is enabled.
- TLS 3: Load Balancer ↔ application server when backend re-encryption is enabled.
- Application server owns routing and business logic; PostgreSQL is authoritative and Redis is an optimization.
- CDN caching and Redis caching are independent; invalidating Redis does not invalidate a cached CDN redirect.

## Outcome

The learner demonstrated sound component-level reasoning for storage responsibilities, cache hit/miss behaviour, degraded operation during dependency outages, overload protection, and backend health-check lifecycle. The repeated full end-to-end request trace was intentionally stopped because it had already been practised several times and was no longer adding meaningful learning value.

**Practical status:** Component-responsibility explanation completed. The original hand-drawn architecture image still needs to be committed and linked. Weekly reflection remains pending; Week 02 is therefore still in progress.
