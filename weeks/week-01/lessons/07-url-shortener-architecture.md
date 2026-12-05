# Lesson 07 — URL Shortener Architecture

## Goal

Combine the requirements, capacity assumptions, APIs, database schema, and short-code generation strategy into a first end-to-end architecture. Review component responsibilities, request flows, failure handling, caching, and scaling trade-offs.

## 1. High-level architecture

The initial architecture contains:

- **Clients:** create short URLs and follow short links.
- **Highly available load balancer:** distributes incoming requests across healthy application servers.
- **Multiple application servers:** stateless request handlers that validate input, generate codes, coordinate database operations, access cache, and return HTTP responses.
- **Redis:** cache for frequently requested short-code mappings; an optimization, not the source of truth.
- **Primary database:** durable source of truth for URL mappings and idempotency records.
- **Read replica:** receives replication from the primary and can serve suitable read traffic; may be promoted during failover.

Each application server can access Redis and the database. The database should not be accessible only through Redis: a cache miss must be able to reach the source of truth directly.

A load balancer improves availability by routing new requests away from unhealthy application servers. The load balancer itself also needs a highly available deployment; it is not automatically free of single points of failure.

### Architecture diagram

The diagram below shows the main components and their relationships. Each application server has an independent path to both shared services: Redis and the primary database. The primary database replicates data to the read replica.

```mermaid
flowchart TB
    C[Clients] --> LB[Highly Available Load Balancer]
    LB --> A1[Application Server 1]
    LB --> A2[Application Server 2]
    LB --> A3[Application Server 3]

    A1 --> R[(Redis Cache)]
    A2 --> R
    A3 --> R

    A1 --> P[(Primary Database)]
    A2 --> P
    A3 --> P

    P -->|Replication| RR[(Read Replica)]

    classDef entry fill:#172554,stroke:#60a5fa,color:#fff
    classDef app fill:#27272a,stroke:#a1a1aa,color:#fff
    classDef cache fill:#3b0764,stroke:#c084fc,color:#fff
    classDef database fill:#052e16,stroke:#4ade80,color:#fff
    class C,LB entry
    class A1,A2,A3 app
    class R cache
    class P,RR database
```

*Conceptual diagram: the application servers independently access Redis and the primary database. Redis accelerates lookups; the primary database remains the durable source of truth.*

## 2. Create URL flow

1. Client sends `POST /api/v1/urls` with the original URL and an idempotency key.
2. Application validates the URL's syntax and allowed scheme (for example, HTTP or HTTPS). It does not need to prove that the destination is currently reachable; that site may be temporarily unavailable.
3. Application checks the durable idempotency record for the scoped key.
4. If the key was already completed for the same request, return the previously stored result. If the key is reused with a different request, reject it with `409 Conflict`.
5. For a new operation, generate a random Base62 short code.
6. Insert the URL mapping. The database's unique constraint on `short_code` is the final protection against concurrent collisions.
7. If the insert fails specifically due to a short-code uniqueness conflict, generate another candidate and retry within a bounded limit. Do not retry unrelated database errors as if they were collisions.
8. Persist the idempotency outcome reliably with the created result, using an atomic/concurrency-safe design.
9. After the durable write succeeds, return `201 Created`.

If the database is unavailable, do not return a false success. A temporary dependency outage is commonly represented by `503 Service Unavailable`.

### Idempotency and ambiguous outcomes

A database write may commit even though the application crashes before the client receives the response. The client cannot know whether the operation succeeded, so it may retry.

Without idempotency, the retry can create a second short code for the same destination. The same logical creation request should instead return the original result.

The idempotency key should be supplied by the client and scoped appropriately (for example, to an account/client). Store at least:

- Idempotency key (with a uniqueness constraint in its scope)
- Request fingerprint, so reuse with different input can be detected
- Processing/completion state as needed
- Result, such as the generated short code and response information

The database is the durable source of truth for this record. Redis may accelerate lookups, but should not be the only persistence location. Concurrent requests using the same key must be handled atomically so they cannot both create separate results.

The original URL itself is not a suitable idempotency key: a user may intentionally create multiple short links pointing to the same destination. Same URL with different idempotency keys can represent distinct operations.

## 3. Redirect flow

1. Visitor requests `GET /{short_code}`.
2. Application checks Redis for the mapping.
3. On a cache hit, use the cached original URL.
4. On a cache miss, query the database, populate Redis after a successful lookup, and use the result.
5. If the mapping exists, return `302 Found` with a `Location` header containing the original URL. The browser then requests the destination directly; the shortener does not proxy the destination page.
6. If the database confirms that the code does not exist, return `404 Not Found`.
7. If the database cannot be reached, return an appropriate dependency/server error (commonly `503`), not `404`.

## 4. Cache design

### Cache-aside

The application checks Redis first. On a miss, it reads the database and populates the cache. Subsequent requests can be served from Redis.

The database remains the source of truth. Redis is disposable and can be rebuilt from the database.

### Updates and invalidation

For a destination update (if the product supports it), a simple strategy is:

1. Update the database.
2. Invalidate the corresponding Redis entry.
3. The next request misses the cache and loads the updated mapping.

If the application crashes after the database update but before invalidating Redis, stale data may remain until its TTL expires. TTL bounds how long an entry remains cached; it does not guarantee that stale data is never served during that interval.

For example, if an entry has a 10-minute TTL, it can remain stale for up to that remaining TTL. After expiration, the next request causes a cache miss and reloads the database.

If Redis is unavailable, the service can fall back to the database, but latency and database load can increase. Use bounded timeouts and controlled retries; avoid allowing cache failure to create an uncontrolled flood of database traffic.

## 5. Negative caching

If a cache miss is followed by a successful database lookup that confirms the short code does not exist, the application can cache a negative result. This is called **negative caching**.

Benefits:
- Repeated requests for the same invalid code can be answered without repeatedly querying the database.
- Can protect the database from repeated invalid or malicious requests.

Trade-off:
- A code might be created after a negative result was cached. Until that negative entry expires or is invalidated, visitors could temporarily receive a false 404.

Use a short TTL for negative entries and invalidate the negative entry when a code is successfully created. Only cache a confirmed absence. Do not turn a database timeout/outage into a cached not-found result.

## 6. Cache stampede and request coalescing

A popular short code may receive thousands of simultaneous requests while its cache entry is absent or has just expired. If every request independently queries the database, the burst can overload it. This is called a **cache stampede** or **thundering herd**.

**Request coalescing** (also called singleflight) allows one request to load a particular key while other requests for that same key wait for and share the result. The result is then cached.

If coalescing exists only inside each application server, a three-server deployment may still issue up to three database queries for the same key—one per server—instead of 10,000. Distributed coordination can reduce that further, but adds complexity. A few duplicate reads may be a better trade-off than introducing a distributed lock for every cache miss.

## 7. Horizontal scaling and state

Multiple application servers allow the service to handle more traffic and continue accepting new requests when one server becomes unhealthy, provided the load balancer detects and avoids that server.

Application servers should be stateless with respect to durable business state. Shared URL mappings and idempotency records belong in the database; cache data belongs in Redis. Avoid depending on one server's local memory for state that another server must access.

A load balancer routes new requests; it cannot safely retry every failed request blindly. A redirect GET is generally safe to retry. A create POST can have an ambiguous outcome if the first attempt committed, so the client should retry with the same idempotency key.

## 8. Primary, replica, and failover

- The **primary** accepts writes and is the source of truth for committed URL mappings.
- A **replica** receives changes from the primary and can serve appropriate read traffic.
- If the primary fails, a failover mechanism can promote a healthy, sufficiently up-to-date replica and redirect application writes to the new primary.

Replication may be asynchronous. A replica can lag behind the primary, so it may not yet contain the latest committed writes. Promotion can therefore risk losing writes that had not replicated. The failover process needs health detection, replica selection, promotion, and application/database routing to the new primary.

These are introductory concepts for this lesson. Replication modes, consistency, failover guarantees, and partitioning will be studied in more depth later.

## 9. Failure scenario summary

| Failure | Expected behaviour |
|---|---|
| One application server crashes | Load balancer stops sending new traffic to it; other healthy servers continue |
| Redis unavailable | Fall back to database with controlled timeouts; expect increased DB load and latency |
| Primary database unavailable | Fail over to an appropriate replica if configured; otherwise return a dependency error and do not claim success |
| Short code confirmed absent | Return 404; optionally negative-cache briefly |
| Database lookup fails | Return an error such as 503; do not misreport as 404 or negative-cache the failure |
| App crashes after create commit but before response | Client retries with same idempotency key; return the stored result |
| Many requests for one uncached code | Coalesce same-key loads to reduce duplicate DB queries |
| Stale cache after update | Invalidate after DB write; TTL bounds stale lifetime if invalidation is missed |

## 10. HTTP response reminders

- `201 Created`: short URL successfully created and durably stored.
- `302 Found`: redirect response with `Location` header.
- `400 Bad Request`: invalid request, such as malformed or disallowed URL input.
- `404 Not Found`: database confirms the requested short code has no mapping.
- `409 Conflict`: idempotency key reused with a different request.
- `503 Service Unavailable`: temporary dependency/service outage where the request cannot be completed.

## 11. Learner's architecture reasoning and feedback

### Original reasoning captured during the discussion

- Proposed placing a queue between the application and database to retry writes later. We discussed that this would make creation asynchronous: the API would typically return `202 Accepted` with a job identifier, and the client would check status or receive a callback. For the initial URL shortener, direct synchronous persistence is simpler; queues are a later distributed-systems topic.
- Correctly explained that a successful database insert must not be reported as successful if the database write failed. A temporary database outage should not produce a false `201`.
- Correctly described the redirect path: look up the short code, redirect if it exists, otherwise return 404.
- Independently proposed caching frequent short-code lookups to reduce repeated database reads.
- Correctly reasoned through TTL: stale data may be served while the old entry remains cached; after expiry, the next request reloads from the database.
- Correctly identified that Redis is an optimization and the service can fall back to the database if Redis is unavailable, with the caveat that database load rises.
- Identified the cache stampede scenario where 10,000 simultaneous requests for one uncached code could all hit the database; proposed allowing one request to query and making the others wait and share its result.
- Proposed multiple application servers behind a load balancer. Understood that unhealthy servers should stop receiving new traffic.
- Correctly identified the primary database as the source of truth and the replica as a potential failover target.
- Correctly explained that after primary failure, a healthy and sufficiently up-to-date replica can be promoted to handle reads and writes.
- Identified that a missing short code should return 404 and proposed caching that negative result to avoid repeated database lookups.
- Correctly identified that retrying a create request after the server crashes could create duplicate short links for the same destination, and explained how an idempotency key can return the previous result instead.

### Feedback and refinements

Strong architecture reasoning: the learner consistently considered failure cases, identified bottlenecks, and proposed solutions based on the role of each component rather than adding infrastructure automatically.

Important refinements discussed:
1. A queue changes the API's interaction model to asynchronous processing; it is not simply a transparent retry layer.
2. Idempotency records need durable, concurrency-safe storage. Redis alone is insufficient as the only record.
3. A cache is not the source of truth. Redis failure should cause a controlled fallback, not data loss.
4. Negative-cache only a confirmed database absence, never a database outage; use short TTLs or invalidation to limit false 404s after creation.
5. Request coalescing local to each application server may still allow one DB query per server. Global coordination is possible but has a complexity cost.
6. A load balancer improves availability but also needs high availability itself.
7. Replication lag means a promoted replica may not contain every latest write.
8. A load balancer should not blindly retry non-idempotent POST operations; use idempotency keys for safe retries.

## 12. Key takeaways

- The application layer coordinates API validation, short-code generation, persistence, caching, and redirects.
- The database is the source of truth; Redis is a performance optimization.
- Unique constraints protect correctness under concurrent code generation.
- Idempotency makes retries of a logical create operation safe.
- Cache-aside, TTL, invalidation, negative caching, and request coalescing address different cache concerns.
- Multiple stateless application servers behind a highly available load balancer improve scale and resilience.
- Replicas can improve read capacity and support failover, but replication lag creates consistency and recovery trade-offs.
- Good architecture is not about adding the most components; it is about matching complexity to requirements and failure risks.
