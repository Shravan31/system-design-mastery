# Lesson 06 — End-to-End Request Journey

## Goal

Trace a URL Shortener request from the browser through DNS, TLS, CDN, Load Balancer, application servers, Redis and PostgreSQL, then trace the redirect response back. Understand the responsibilities and boundaries between components rather than treating the architecture as a mandatory stack.

## Learner-created architecture drawing

The learner re-uploaded the original hand-drawn URL Shortener architecture during the Week 02 review. It was reviewed together; the learner noted that TLS connection 1 was incorrectly drawn between Browser and DNS. The corrected model is DNS lookup first, then Browser ↔ CDN TLS 1. The reference architecture also keeps TLS 2 from CDN to origin Load Balancer (when origin HTTPS is enabled) and TLS 3 from Load Balancer to application servers (backend re-encryption).

**Archive status:** The original drawing was reviewed during the Week 02 sessions. Its binary image was not committed to the repository; archiving the image is deferred as optional documentation cleanup. The architecture reasoning and component responsibilities are preserved in these notes and the [Practical Component Review](../assessments/practical-component-review.md).

## 1. Request journey

For `https://sho.rt/abc123`:

```mermaid
flowchart TD
    B[Browser] -->|DNS lookup for sho.rt| DNS[DNS resolver]
    DNS -->|Returns CDN edge address| B
    B -->|TLS 1: HTTPS request| CDN[CDN edge]
    CDN --> HIT{Fresh CDN cache hit?}
    HIT -->|Yes| CACHED[Cached redirect response]
    HIT -->|No: cache miss| ORIGIN[TLS 2: HTTPS to configured origin]
    ORIGIN --> LB[Load Balancer]
    LB -->|TLS 3: backend re-encryption| APP[Healthy application server]
    APP --> R[Redis lookup]
    R --> RHIT{Mapping cached?}
    RHIT -->|Yes| MAP[Use cached mapping]
    RHIT -->|No| DB[Query PostgreSQL primary]
    DB --> FOUND{Mapping exists?}
    FOUND -->|Yes| POP[Populate Redis]
    POP --> MAP
    FOUND -->|No| E404[404 Not Found]
    DB -.->|DB unavailable| E503[503 Service Unavailable]
    MAP --> RESP[Generate 302 + Location]
    CACHED --> BROWSER[Browser receives response]
    RESP --> BACK[App → LB → CDN]
    E404 --> BACK
    E503 --> BACK
    BACK --> BROWSER
    BROWSER -->|New request to Location| DEST[Destination website]
```

**TLS boundaries:** DNS resolution happens before the browser connects to the CDN; it is not TLS connection 1 in this HTTPS path. The three independent TLS connections are:

1. Browser ↔ CDN (TLS 1).
2. CDN ↔ Load Balancer/origin (TLS 2, when origin HTTPS is enabled).
3. Load Balancer ↔ Application Server (TLS 3, with backend re-encryption enabled).

The CDN terminates TLS 1 and, when configured, acts as a TLS client for TLS 2. The Load Balancer terminates TLS 2 and acts as a TLS client for TLS 3. The application server presents a certificate that the Load Balancer validates. Each connection has its own handshake and encryption boundary.

1. The browser asks its configured DNS resolver to resolve the hostname `sho.rt`. DNS resolves the hostname, not the URL path `/abc123`.
2. DNS returns the configured CDN edge address (in this architecture).
3. The browser establishes the transport connection and performs TLS with the CDN. The browser then sends the HTTP request inside that encrypted connection.
4. The CDN checks its cache:
   - **Hit:** it may return a fresh cached response directly.
   - **Miss:** it forwards the request to its configured origin, here the Load Balancer. The CDN-to-origin connection is separate; if HTTPS is configured, it has its own TLS handshake.
5. The Load Balancer routes the request to a healthy application instance using its configured distribution algorithm.
6. The application checks Redis:
   - **Hit:** use the cached short-code mapping.
   - **Miss:** query PostgreSQL.
7. If PostgreSQL contains the mapping, the application may populate Redis and generate a redirect response.
8. If PostgreSQL confirms the short code does not exist, return `404 Not Found`. If PostgreSQL is unavailable and absence cannot be verified, return a temporary service error such as `503 Service Unavailable`, not a false 404.

## 2. TLS boundaries

TLS connections are independent:

- Browser ↔ CDN: connection 1.
- CDN ↔ Load Balancer: connection 2, when origin HTTPS is configured.
- Load Balancer ↔ Application: connection 3, when backend re-encryption is enabled.

The CDN and Load Balancer terminate TLS only for the connections configured to terminate there. With backend re-encryption, the Load Balancer acts as a TLS client to the application server and should validate its certificate. `X-Forwarded-Proto: https` communicates the original client-facing scheme; it does not itself enable encryption.

## 3. Load Balancer and stateless application servers

- Health/readiness checks determine whether an application instance should receive new traffic. Thresholds (for example, three failed checks) are configuration choices, not universal constants.
- Unhealthy instances are removed from new-request routing; healthy instances continue serving traffic.
- In-flight requests on a crashed instance may fail; they are not automatically migrated. Clients may retry, so operations that can be repeated need appropriate idempotency.
- Application instances should not keep essential shared application state only in local memory. A different healthy instance can retrieve a committed mapping from shared PostgreSQL (and potentially shared Redis).

## 4. Cache and database responsibilities

- PostgreSQL primary is the source of truth for committed mappings.
- Redis is an application-level cache, not the source of truth.
- Cache-aside read: Redis lookup → on miss, query PostgreSQL → populate Redis when a record is found.
- A confirmed missing record is 404; a database outage on a cache miss is not proof of absence and should produce a temporary failure.
- Read replicas distribute reads but may lag behind the primary. For read-after-write consistency, use a correctly populated cache or route consistency-sensitive reads to the primary. Ordinary reads may use replicas where eventual consistency is acceptable.
- Three replicas do not guarantee 3× throughput. Connection limits, query/index efficiency, replica capacity, routing balance and replication overhead affect actual capacity.

## 5. Redirect response and return path

The application generates a response such as:

```http
HTTP/1.1 302 Found
Location: https://example.com/article-A
Cache-Control: no-store
```

The response travels Application → Load Balancer → CDN → Browser. TLS is handled according to each connection's configuration. Redis and PostgreSQL are application dependencies, not part of the response return path.

The CDN may cache a redirect only if its caching policy permits it. If it has cached `abc123 → article-A` and the owner updates the mapping to article-B, invalidating Redis does not invalidate the CDN entry. A still-fresh CDN response can therefore be stale until TTL expiry or explicit CDN invalidation.

The browser receives the 302 response, reads the `Location` header and makes a separate request to the destination website. The CDN forwards the redirect response; it does not normally follow the redirect on the user's behalf.

## 6. Redirect caching decision

Prefer selective caching rather than caching every redirect automatically:

- Popular, relatively stable redirects can be candidates.
- Frequently updated redirects need short TTLs or explicit invalidation, or should not be shared-cacheable.
- Rarely accessed redirects often do not justify CDN caching.
- Personalized/sensitive responses should not be placed in a shared CDN cache.

Popularity is not the only factor; freshness requirements matter too.

## 7. Add components only for a demonstrated need

Start with the simplest architecture that satisfies requirements. Diagnose bottlenecks using evidence before adding components:
- DB read pressure may justify better queries/indexes, cache improvements or read replicas.
- Application CPU pressure may justify application optimization or more instances.
- Geographic latency for cacheable content may justify CDN coverage.
- An API Gateway or another CDN is not a universal solution to a database bottleneck.

## Learner's demonstrated understanding

The learner independently:
- Traced DNS → browser/CDN TLS → CDN cache hit/miss → origin Load Balancer → healthy application → Redis → PostgreSQL → 302 response.
- Distinguished three independent TLS connections and clarified that forwarded-protocol headers do not turn encryption on.
- Explained health-check removal, stateless application instances and idempotent retry after ambiguous outcomes.
- Identified replication lag and proposed Redis population or primary reads for read-after-write consistency.
- Explained why read replicas do not guarantee linear throughput scaling (connection pools, query effort/indexing, and routing).
- Identified stale CDN redirects after a DB update even when Redis is invalidated.
- Chose selective redirect caching based on popularity and freshness.
- Recommended diagnosing the actual bottleneck before adding infrastructure.

## Revision priorities

1. Keep TLS connection roles precise: the client initiates each handshake; TLS settings, not `X-Forwarded-Proto`, control encryption.
2. Distinguish 404 (confirmed absence) from 503 (cannot verify because DB is unavailable).
3. Remember CDN invalidation is independent of Redis invalidation.
4. Concurrent cache-fill/update races are deliberately deferred. For the current URL Shortener, keep PostgreSQL as the source of truth, update/invalidate Redis only after a successful DB commit, and treat Redis repair as best-effort with monitoring/retry if Redis is unavailable. Do not add distributed locks now. Revisit concurrent updates, race conditions, and optimistic/pessimistic locking in [Week 15 — UML and concurrency](../../week-15/README.md).

## Status

Discussion and formal assessment completed. Assessment: **9.34/10 — READY WITH MINOR REVISION**. The Week 02 practical architecture deliverable and weekly review are still pending; Week 02 is not complete.
