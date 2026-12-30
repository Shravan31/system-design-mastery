# Week 02 — Lesson 07: Scenario Review

## Purpose

Apply the Week 02 request-path and edge-component concepts to new failure and caching scenarios. This is a formative scenario review, not a replacement for the formal lesson assessments.

## Scenario 1 — CDN caching boundaries

**Prompt:** A URL Shortener dashboard serves shared logo/CSS/JavaScript, private user data, and mutable redirect destinations to users in multiple countries. Decide what belongs at the CDN, at the application layer, and what must not be shared-cacheable.

**Learner response:** Shared logo, CSS and JS can be cached at the CDN because they are not frequently changed. Private information should not be shared and should remain at the application level.

**Feedback:** Correct separation of public static assets and private data. Important refinement: application-level caching is not automatically safe; user-specific Redis entries need user-isolated keys and authorization checks before serving.

## Scenario 2 — Mutable redirect caching

**Prompt:** Choose whether to cache every redirect, selected redirects, or none; explain freshness protection.

**Learner response:** Selectively cache frequently accessed redirects because caching every redirect consumes storage and many entries may not be frequently accessed. Use shorter TTLs when destinations change, while recognising that this does not guarantee a correct redirect immediately.

**Feedback:** Correct choice. Popularity is not the only criterion: frequently changing redirects may be poor CDN candidates. A short TTL bounds normal staleness under the configured policy; explicit purge can reduce the window but purge propagation/failure still matter. Redis invalidation and CDN invalidation are independent.

## Scenario 3 — CDN outage

**Prompt:** CDN normally handles most redirect requests but becomes unavailable while the origin is healthy. Explain fallback and origin protection.

**Learner response:** CDN can become a single point of failure if DNS directs clients to its IP. Provide a path that bypasses CDN and reaches the origin Load Balancer, accepting higher latency but continuing to serve users.

**Feedback:** Correct high-level fallback. DNS does not automatically route clients around an unavailable CDN; configure DNS failover, a secondary CDN/traffic manager, or another explicit origin route. DNS caching means failover may not be instantaneous.

The learner then reasoned that the origin path is Load Balancer → application → Redis/PostgreSQL; monitor the load increase and constrain traffic to known safe capacity, rejecting excess requests. Refinement: an ordinary Load Balancer does not automatically cache responses; Redis is the cache in this design. Admission control/rate limiting should protect the origin. Use 429 for client-specific rate-limit violations and 503 for system overload/unavailability.

## Scenario 4 — Redis outage

**Prompt:** Redis is unavailable while PostgreSQL and app servers remain healthy. Decide whether to send all traffic to PostgreSQL or reject some requests.

**Learner response:** Every request would miss cache and reach DB, risking DB overload and a new single point of failure. Monitor Redis contribution, DB request capacity and connection-pool availability; limit DB-bound requests and reject excess with 503 or 429.

**Feedback:** Strong dependency-protection reasoning. Apply admission control before PostgreSQL is saturated, reserve capacity for critical work, and avoid immediate client retries that amplify the outage. 503 is generally appropriate for system-wide DB overload; 429 is appropriate when an individual client exceeds its quota.

## Scenario 5 — Slow application server

**Prompt:** One application server responds slowly but its health endpoint still returns 200. Should the Load Balancer continue sending traffic?

**Learner response:** Health checks need to consider availability, readiness, CPU utilisation and other conditions. Slow response may indicate high CPU, expensive computation or an exhausted DB connection pool. Stop sending traffic to it and monitor.

**Feedback:** Correctly distinguished process availability from readiness/performance. Do not eject a server because of one slow request or CPU alone. Use sustained latency/error/resource signals and configured thresholds; restore traffic gradually after recovery to avoid flapping.

## Demonstrated understanding

The learner applied:
- Public static vs private/personalized cache boundaries.
- CDN cache capacity vs redirect freshness.
- CDN outage fallback and the DNS failover limitation.
- Redis as an optimization and PostgreSQL as source of truth.
- Admission control to protect downstream dependencies.
- Health/readiness distinction and sustained performance-based signals.

## Carry-forward refinements

1. DNS failover is configured, not automatic, and resolver/client caching delays convergence.
2. Distinguish CDN cache, Redis cache and any optional reverse-proxy cache.
3. Use 429 for client rate-limit violations; use 503 for temporary system-wide overload.
4. Use sustained health/performance thresholds; avoid flapping from one-off spikes.
5. Protect downstream dependencies from retry storms with backoff and jitter (deeper resilience patterns are covered later).

## Review status

The five formative scenarios have been discussed and reviewed. This completes the Lesson 07 scenario discussion. The practical architecture deliverable still needs its original image archived and its component explanation completed before Week 02 can be marked complete.
