# Week 01 Deliverable — URL Shortener Design

## 1. Problem statement
Build a service that accepts a long URL, creates a compact shareable URL, and redirects visitors to the original destination. This is an initial MVP with explicit assumptions.

## 2. Requirements and scope

### Functional requirements
1. Create a short URL from a valid original URL.
2. Generate a unique short code on the server.
3. Persist the short-code-to-original-URL mapping.
4. Redirect visitors to the mapped destination.
5. Return appropriate errors for invalid input, unknown codes, conflicts, and dependency failures.
6. Support idempotent retries of create operations.

### Non-functional requirements
- High availability for redirects.
- Low redirect latency.
- Correct and durable mappings.
- Horizontal scalability for application servers.
- Observability through metrics, logs, traces, and alerts.
- Graceful degradation when optional infrastructure such as Redis is unavailable.

### MVP exclusions
Custom aliases/branding, user accounts, click analytics, QR codes, expiry, and password-protected links.

### Product rules
- One short code maps to exactly one destination.
- The same original URL may have multiple short codes.
- Same idempotency key + same request returns the original result.
- Same key + different request returns 409 Conflict.

## 3. Capacity estimates

Assumptions:
| Input | Assumption |
|---|---:|
| Daily active users | 10 million |
| Creates per active user/day | 2 |
| Redirects per active user/day | 20 |
| Peak multiplier | 5× |
| Approximate mapping size | 500 bytes |

Daily traffic:
- Creates: 10M × 2 = **20M/day**
- Redirects: 10M × 20 = **200M/day**
- Redirects are approximately 10× creation traffic.

QPS = daily requests / 86,400 seconds.

| Operation | Daily requests | Average QPS | Peak QPS (5×) |
|---|---:|---:|---:|
| Create | 20M | ~231 | ~1,155 |
| Redirect | 200M | ~2,315 | ~11,575 |

Storage:
- Daily raw storage = 20M × 500 bytes = **10 GB/day** (decimal).
- Annual raw storage = **3.65 TB/year**.
- Excludes indexes, replicas, backups, logs, free-space requirements, and headroom.

These are planning estimates, not guarantees.

## 4. API design

### Create
POST /api/v1/urls

Request headers:
- Idempotency-Key: client-generated key
- Content-Type: application/json

Request body:
~~~json
{
  "original_url": "https://www.example.com/products/mobile"
}
~~~

Success: 201 Created

~~~json
{
  "short_code": "aB72xK9pQwZ",
  "short_url": "https://short.ly/aB72xK9pQwZ",
  "original_url": "https://www.example.com/products/mobile"
}
~~~

Validate URL syntax and allow only http/https. Do not require the destination website to be reachable during creation.

Suggested errors:
- 400 Bad Request — malformed or unsupported URL.
- 409 Conflict — idempotency key reused with different request.
- 503 Service Unavailable — primary DB unavailable or operation cannot complete temporarily.

Return 201 only after the primary DB durably commits the mapping. Redis population is best-effort and must not determine create success.

### Redirect
GET /{short_code}

Success:
- 302 Found
- Location: original destination URL

Suggested errors:
- 404 Not Found — code confirmed absent from the source-of-truth DB.
- 503 Service Unavailable — DB cannot be queried and absence cannot be confirmed.

The browser follows the redirect and contacts the destination website directly; the shortener does not proxy the destination page.

## 5. Data model

### URL mapping

~~~sql
CREATE TABLE urls (
    id BIGINT PRIMARY KEY,
    short_code VARCHAR(16) UNIQUE NOT NULL,
    original_url TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
~~~

- id: internal row identity.
- short_code: externally visible unique code.
- original_url: destination.
- created_at: creation timestamp.

The unique constraint on short_code is essential for concurrent correctness. PostgreSQL creates a unique index for a unique constraint.

Add a created_at index only if date-range queries are an actual workload:

~~~sql
CREATE INDEX idx_urls_created_at ON urls(created_at);
~~~

### Idempotency record
Store the client/user scope, idempotency key, request fingerprint, operation status, resulting mapping/response, and retention metadata. Enforce uniqueness on the appropriate scope + key. Handle concurrent requests atomically. Redis may cache results but must not be the only durable store.

## 6. Short-code generation

- Alphabet: Base62 (0–9, a–z, A–Z).
- Candidate generation: cryptographically secure random Base62.
- DB unique constraint protects against collisions.
- On a short_code unique violation, generate another candidate and retry.
- Initial retry limit: 3 attempts as a tunable assumption; monitor collision rate and retry exhaustion.
- Do not retry arbitrary DB failures as code collisions.

### Recalculate code length
The earlier 11-character decision was based on 100M lifetime URLs and must be recalculated.

Current estimate: 20M creates/day = 7.3B/year. Previously selected target: less than 0.1% probability of at least one collision over the planning horizon.

Birthday approximation:

~~~text
P ≈ 1 - exp(-n(n-1)/(2N))
~~~

n is total generated codes; N = 62^L.

At 7.3B codes in one year, approximate probabilities before adding headroom:
- 11 characters: ~40%.
- 12 characters: ~0.82%.
- 13 characters: ~0.013%.

Thus, 13 characters is a provisional one-year starting point under current assumptions. Final length must include explicit growth headroom and intended lifetime horizon.

## 7. High-level architecture

~~~mermaid
flowchart TD
    C[Clients] --> LB[Highly Available Load Balancer]
    LB --> A1[Application Server 1]
    LB --> A2[Application Server 2]
    LB --> A3[Application Server N]

    A1 --> R[(Redis Cache)]
    A2 --> R
    A3 --> R

    A1 --> P[(Primary Database)]
    A2 --> P
    A3 --> P

    A1 -. read on cache miss .-> RR[(Read Replica)]
    A2 -. read on cache miss .-> RR
    A3 -. read on cache miss .-> RR

    P -->|Database replication| RR
~~~

### Component responsibilities
| Component | Responsibility |
|---|---|
| Highly available load balancer | Routes requests to healthy app servers; LB layer must not be a single point of failure |
| Application servers | Stateless validation, idempotency, code generation, DB access, cache logic, redirects |
| Redis | Cache frequent mappings; optional optimization |
| Primary DB | Durable source of truth; writes and authoritative reads; uniqueness enforcement |
| Read replica | Eligible reads and failover candidate; may lag |

### Create flow
1. Client sends POST with original URL and idempotency key.
2. Load balancer routes to a healthy application server.
3. Application validates URL syntax and scheme.
4. Application checks/claims idempotency operation atomically.
5. Generate random Base62 short code.
6. Insert mapping into primary DB.
7. If short_code unique constraint rejects candidate, retry with a new code (bounded attempts).
8. Persist idempotency result durably.
9. Populate Redis best-effort after successful primary commit.
10. Return 201 Created with short URL, code, and original URL.

The transaction boundary between mapping and idempotency result must ensure a committed mapping can be recovered on retry without creating a second mapping.

### Redirect flow
1. Client requests the short code.
2. Load balancer routes to a healthy application server.
3. Application checks Redis.
4. Cache hit: return 302 with destination in Location.
5. Cache miss: query an eligible DB read path, populate Redis, return 302.
6. If code is confirmed absent in DB, return 404. A Redis miss alone is not proof of absence.
7. If DB is unavailable, return a temporary server error, not 404.

For immediate read-after-write consistency, route the read to primary rather than a potentially lagging replica.

## 8. Caching and resilience

### Cache-aside
- Read Redis first.
- On miss, read DB and populate Redis with a TTL.
- On destination update, update DB first, then invalidate/update Redis.
- TTL bounds stale duration if invalidation fails; expiry does not itself query DB.

### Cache stampede
Use request coalescing / Singleflight for many concurrent misses on the same key:
- One request performs the DB lookup.
- Other same-key requests wait and share its result.
- Local singleflight is per application server; multiple servers may each perform one lookup.
- Distributed coordination can reduce cross-server duplicates but adds complexity.

### Redis unavailable
- Bypass Redis and use DB.
- Core operations continue where DB capacity permits.
- Use timeouts, bounded concurrency, connection pooling, rate limiting/load shedding, and circuit breakers to protect DB.
- A Redis write failure after DB commit must not turn a successful create into a 500 response.

### Database failover
- Promote a healthy, sufficiently up-to-date replica if primary fails.
- Route writes to the new primary.
- Account for replication lag and possible loss of recent writes with asynchronous replication.
- Prevent split-brain and ensure applications discover the new primary.
- Replication is handled by the database replication mechanism, not by application servers manually duplicating writes.

## 9. Failure scenarios

| Failure | Expected behaviour |
|---|---|
| Application server crashes | LB routes new requests to healthy servers; create retries use idempotency |
| Redis unavailable | Fall back to DB; expect higher DB load and protect it |
| Hot-key cache miss | Singleflight/request coalescing limits duplicate DB lookups |
| Primary DB unavailable | Fail over to suitable replica; account for lag and route to new primary |
| Unknown short code | Return 404 only after authoritative DB confirmation; optional short-lived negative cache |
| DB unavailable during redirect | Return temporary server error, not 404 |
| Create committed but response lost | Same idempotency key returns stored result |
| Concurrent code collision | Unique constraint rejects duplicate; regenerate and retry |
| Replica lag after create | Use primary for read-after-write requests |

## 10. Open decisions
1. Final code length after explicit headroom and lifetime horizon.
2. Idempotency key scope, retention, and atomic transaction design.
3. Cache TTL and invalidation policy.
4. Read-after-write routing policy.
5. Availability, latency, error-rate, and failover data-loss targets.

## 11. Summary
The design keeps creation durable through a primary DB and optimizes the read-heavy redirect path with Redis and read replicas. Unique constraints and idempotency protect correctness under concurrency and retries. Cache failures degrade performance rather than correctness. Decisions that depend on unspecified product and operational targets remain open.
