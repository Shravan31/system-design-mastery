# URL Shortener

## Problem
Create short links and redirect reliably.

## Functional scope
- [ ] Create short URL
- [ ] Redirect to original URL
- [ ] Optional expiry and custom alias
- [ ] Basic analytics

## Design concerns
- [ ] Unique ID strategy
- [ ] SQL vs NoSQL
- [ ] Redis cache
- [ ] Hot-key handling
- [ ] Abuse and rate limiting

## Deliverables
- [ ] API spec
- [ ] Schema and indexes
- [ ] Architecture diagram
- [ ] Capacity estimate
- [ ] Cache strategy
- [ ] Failure analysis

## Current design boundaries and deferred work

- PostgreSQL remains the source of truth. Update the database first; update or invalidate Redis only after the database transaction commits successfully.
- If PostgreSQL commits successfully but Redis is temporarily unavailable, report the update as successful. Monitor and retry cache repair/invalidation; do not misreport a committed database write as failed.
- The current learning design does not add explicit concurrency control for simultaneous updates to the same short code. Concurrent cache-update/fill races are a known limitation; this is intentionally deferred rather than solved with premature distributed locking.
- Revisit this exact URL Shortener scenario in **Week 15 — UML and concurrency**, covering race conditions, thread safety, and optimistic/pessimistic locking. Until then, keep the design simple and document the limitation.
- CDN cache freshness is independent of Redis. Use an appropriate TTL and/or CDN invalidation according to the freshness requirement.

## Design review questions
- What assumptions did I make?
- What is the critical request or event path?
- What fails first as traffic grows 10x?
- What data can be stale, and for how long?
- How does the system recover from partial failure?
- Which parts are intentionally simple for this learning project?
