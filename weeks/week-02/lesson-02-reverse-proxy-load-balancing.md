# Week 02 — Lesson 02: Reverse Proxy, Load Balancing & Health Checks

## Learning objectives

By the end of this lesson, be able to:
- Explain the role of a reverse proxy and distinguish it from load balancing.
- Describe common load-balancing strategies and their trade-offs.
- Explain liveness and readiness, and why process health is not the same as ability to serve traffic.
- Describe health-check intervals, failure/success thresholds, and the role of monitoring.
- Reason about failure handling using the URL Shortener as the running example.

## 1. Reverse proxy

A reverse proxy is an intermediary that receives requests from clients and forwards them to one or more backend servers. The application server remains responsible for application business logic and generating the application response.

A reverse proxy does not have to distribute traffic. It can forward every request to a single backend. It becomes a load balancer when configured to select among multiple backend instances.

Typical reverse-proxy responsibilities can include:
- Hiding backend topology from clients.
- Forwarding requests to backend services.
- TLS termination (depending on architecture).
- Request/response handling, buffering, compression, or access logging (depending on product/configuration).

### Reverse proxy vs load balancer

- **Reverse proxy** describes the intermediary's position and role between clients and backend servers.
- **Load balancing** describes the function of distributing work across multiple backend instances.
- A reverse proxy can perform load balancing, but the concepts are not identical. A Layer 4 load balancer can distribute TCP/UDP connections without acting as an HTTP reverse proxy.

### Request path

```mermaid
flowchart TD
    C[Client] --> RP[Reverse Proxy]
    RP --> A1[Application Server 1]
    A1 --> RP
    RP --> C
```

The diagram shows a reverse proxy forwarding to one backend; distribution is not implied.

## 2. Load balancing

A load balancer distributes incoming requests or connections across a pool of backend instances. This can improve capacity and availability, provided the application and its dependencies can handle the resulting load.

When a backend is known to be unhealthy, a health-aware load balancer should stop selecting it and use eligible healthy backends.

### Common algorithms

#### Round Robin
Selects backends in a repeating order, usually among eligible/healthy instances.

Example: `S1 → S2 → S3 → S1 → ...`

It is simple, but equal request counts do not guarantee equal work. Requests can take different amounts of time or consume different resources.

#### Weighted Round Robin
Assigns each backend a weight and distributes requests proportionally over time.

Example: weights S1=5, S2=3, S3=2 give approximate shares of 50%, 30%, and 20%. Weights can represent relative capacity, but need sensible configuration and adjustment as capacity changes.

#### Least Connections
Prefers the backend with the fewest active connections. This can help when connection/request durations vary, but active connection count is only a proxy for actual workload. Long-lived idle connections or unequal request costs can still make the choice imperfect.

#### IP Hash
Hashes a client IP address to select a backend. Repeated requests from the same source IP will generally map to the same backend while the backend pool and hash configuration remain stable.

This can provide a form of session affinity, but has important limitations:
- Many users behind one corporate NAT or mobile-carrier NAT may share one public IP and therefore concentrate on one backend.
- Uneven client populations can cause load imbalance.
- Backend membership or failure can change mappings and affect affinity.
- IP Hash is not a substitute for designing stateless application servers or using shared session storage.

For NGINX's `ip_hash` directive, the documented key uses the first three octets of an IPv4 address and the full IPv6 address. Other products and algorithms may differ.

### IP Hash illustration

```mermaid
flowchart TD
    U[Many users behind one corporate public IP] --> LB[Load Balancer using IP Hash]
    LB --> S1[Server 1]
    S1 -. Other servers may be underused .-> S2[Server 2]
    S1 -. Other servers may be underused .-> S3[Server 3]
```

If the 1,000 users all appear to originate from the same public IPv4 address, they will generally hash to the same backend in a stable three-server pool. This can overload one server while others are underused. Round Robin or Least Connections may distribute the requests more evenly, depending on workload characteristics.

**Consistent hashing** is a related but different technique. It aims to minimize remapping when members of a distributed pool change. It is not the same as the basic IP Hash behaviour discussed here; revisit it with distributed caching/partitioning.

## 3. Health checks: liveness and readiness

A process can be running while the service is unable to handle its intended workload.

- **Liveness:** Is the application process alive and functioning, or should it be restarted?
- **Readiness:** Is this instance currently able to receive normal application traffic?
- **Monitoring/observability:** What is happening, and why? Metrics, logs, and traces help diagnose issues and trends.

For our URL Shortener, an exhausted database connection pool can make database-dependent operations fail even if CPU usage is only 20% and the process is alive. The instance may be alive but not ready to serve create/read operations that depend on PostgreSQL.

CPU is only one signal. Other examples of resource saturation include:
- Database connection pool exhaustion.
- Worker/thread pool exhaustion.
- A full work queue.
- File-descriptor exhaustion.
- Memory pressure.

A readiness check should represent the instance's ability to serve its intended workload. Avoid making it so aggressive that a brief dependency slowdown removes every application instance unnecessarily. The right dependency checks depend on the architecture and failure policy.

### Liveness, readiness, and monitoring are not interchangeable

| Signal | Main question | Example |
|---|---|---|
| Liveness | Should this process continue running? | Event loop is irrecoverably stuck |
| Readiness | Should this instance receive normal traffic? | Required DB connection capacity is unavailable |
| Monitoring | What is failing or trending? | DB pool usage, latency, 5xx rate, CPU, memory |

A health endpoint should be designed intentionally. A process-only endpoint can be useful for liveness but insufficient for readiness.

## 4. Health-check thresholds

A load balancer or orchestrator may check a backend periodically and use consecutive success/failure thresholds to avoid reacting to one transient failure.

Illustrative configuration:
- Interval: 5 seconds.
- Unhealthy threshold: 3 consecutive failures.
- Healthy threshold: 2 consecutive successes.

Illustrative sequence:
- Failure → failure counter 1.
- Success → consecutive failure counter resets to 0.
- Failure → counter 1 again.
- The instance is not removed because it has not reached 3 consecutive failures.

After an instance is marked unhealthy, some systems require multiple consecutive successful checks before returning it to rotation. This avoids rapid removal/re-entry, often called flapping.

These values and exact counter semantics are implementation-specific; always check the chosen load balancer's documentation.

### Thresholds do not diagnose root cause

Thresholds help make a traffic-eligibility decision. They do not explain why the server is failing.

Monitoring should help investigate patterns such as:
- DB connection pool utilization and acquisition timeouts.
- Request latency and error rates.
- CPU and memory saturation.
- Worker/queue saturation.
- Health-check failure frequency and logs.

**Key distinction:** health checks decide whether an instance should receive traffic; observability helps explain why it is or is not healthy.

## 5. Shared database failure and controlled unavailability

Scenario: three application servers share one PostgreSQL primary. The primary fails, and a standby replica is available but takes 15 seconds to be promoted.

During the failover window, all three application servers may be unable to serve DB-dependent operations.

A reasonable behaviour for this scenario:
1. Readiness checks fail for instances that cannot serve their required workload.
2. The load balancer removes those instances from normal traffic rotation after the configured policy is met.
3. Clients may receive a temporary `503 Service Unavailable` response from the edge.
4. Once database failover completes and instances can serve requests again, successful readiness checks allow them back into rotation.

This is controlled failure, not full availability. It is preferable to knowingly sending requests to instances that will fail, but it does not make the overall service highly available.

Important nuance: do not confuse application readiness with database failover itself. A separate database HA mechanism handles replica promotion and primary election/fencing. The application must reconnect safely to the new primary. Replication lag, lost recent writes, split-brain prevention, and recovery of the old primary are separate database-HA concerns.

Also, if the load balancer removes every backend, clients need a clear temporary error rather than hanging or receiving arbitrary failures.

## 6. URL Shortener request-path application

```mermaid
flowchart TD
    C[Client] --> RP[Reverse Proxy / Load Balancer]
    RP --> HC{Backend readiness}
    HC -->|Eligible| A1[App Server 1]
    HC -->|Eligible| A2[App Server 2]
    HC -->|Not eligible| X[Do not send normal traffic]
    A1 --> R[(Redis)]
    A1 --> DB[(PostgreSQL Primary)]
    A2 --> R
    A2 --> DB
```

This is a conceptual view, not a requirement that every deployment use separate reverse-proxy and load-balancer products. They may be combined.

## 7. Learner responses and feedback

Preserve the learner's original reasoning, followed by the refinement.

### Reverse proxy and load balancing
**Learner:** "the application server having the business login defined and implemented, so it's application server's job to get an response to the request. And reverse proxy's job is to forward the request to the"

**Feedback:** Correct core distinction: business logic belongs to the application server; the reverse proxy forwards requests. The reverse proxy does not inherently have to distribute traffic.

**Learner:** "Its not nacessary for a reverse proxy to distribute the traffic, it can pass all the traffic to one application server, unless a LB algorithm is configured to it."

**Feedback:** Correct. A reverse proxy can route to one backend; load balancing is an additional configured function.

### Database pool exhaustion and readiness
**Learner:** "B. no db connection available so no DB ops can be done so no create short link/get can be performed"

**Feedback:** Correct. The process may be alive, but it cannot perform DB-dependent work and should not be considered ready for that workload.

**Learner:** "B. this is more suitable"

This was in response to whether to keep sending traffic during a database outage or return a temporary error while failover occurs.

**Feedback:** Correct for the stated scenario. Remove unready instances from normal traffic and return a controlled temporary error (commonly 503). This is controlled unavailability, not proof that the system is highly available.

### Monitoring vs health checks
**Learner:** "I think we should look for the failure patterns along with our threshold checks. This will also ensure why the server is behaving like that, intermittently on and off."

**Feedback:** Good distinction. Thresholds make eligibility decisions; monitoring/observability helps find root causes and intermittent patterns.

**Learner:** "No, even if the CPU usage is only 20%, but the connection pool is exhausted which will not able to do any DB ops so it will fail at this point. SO this server is unhealthy"

**Feedback:** Correct. CPU alone is not a reliable health indicator. Critical dependency/resource saturation can make a service unable to handle its intended workload.

### Load-balancing algorithms
**Learner's original answers:**
1. "Round robin: LB will send requests to each healthy server periodically."
2. "Weighted RR: LB will assign weight to each server by their capacity to process requests, it will send the requests based on the weights."
3. "Least connections: LB will simply send the request to the server with least traffic."
4. "Ip Hash I'm not very sure about this one"

**Refinement:**
- Round Robin: distributes requests/connections in a repeating order among eligible servers; equal request counts do not imply equal work.
- Weighted Round Robin: distributes proportionally to configured server weights.
- Least Connections: selects the backend with the fewest active connections, not necessarily the least traffic.
- IP Hash: hashes the source IP to select a backend, which can preserve affinity but can cause skew when many clients share one public IP.

**Learner's IP Hash scenario answer:** "1000 people using one public IP via corporate n/w, the LB will use first 3 octets of IPv4, or entire IPv6 as the hash key and will forward all 1000 people to one perticular server. Problems- 1. unable to use the resources efficiently as all the traffic goes to one server."

**Feedback:** Correct for NGINX's documented `ip_hash` behaviour and the shared-public-IP scenario. The key issue is load imbalance and underutilization of other servers.

**Learner:** "I think it would be option B" (users previously mapped to a failed server are remapped to another healthy server).

**Feedback:** Correct in the simplified scenario: unavailable backends are excluded and requests can be sent to remaining healthy backends. Exact remapping and session-affinity behaviour depends on the algorithm/product and backend membership; don't assume mappings remain stable after a pool change.

## 8. Key takeaways

1. Reverse proxy and load balancing are related but distinct concepts.
2. Load-balancing algorithms distribute requests/connections differently; no algorithm is universally best.
3. Least Connections means active connections, not generic traffic volume.
4. IP Hash can provide affinity but shared NAT addresses can create severe skew.
5. Liveness is not readiness; a running process may be unable to serve its workload.
6. CPU is only one health signal. Critical dependency/resource saturation matters.
7. Thresholds reduce reactions to transient failures; monitoring diagnoses patterns.
8. If every backend is unready during DB failover, returning a controlled 503 is reasonable—but the service is temporarily unavailable.

## 9. Revision prompts

Try these without looking at the notes:
1. Can a reverse proxy forward every request to one backend? Explain the difference between reverse proxy and load balancing.
2. What is the difference between least connections and least traffic?
3. Why can IP Hash overload one backend when many users are behind a corporate NAT?
4. A process is alive, CPU is 20%, but the DB pool is exhausted. Is it live? Is it ready for DB-dependent traffic?
5. What is the difference between a health-check threshold and monitoring?
6. All app instances lose DB access during primary failover. What should the load balancer do, and what does a 503 communicate?
7. What are the risks of making readiness checks too sensitive to a transient dependency problem?

## References used

- NGINX documentation — [HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html), especially the `ip_hash` section. Focus: backend selection and source-IP hashing.
- Google SRE Book — [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/). Focus: the four golden signals (latency, traffic, errors, saturation); about 10 minutes.
- General health-check concepts were taught and discussed interactively. Avoid substituting Kubernetes-specific probe documentation when the objective is vendor-neutral system-design understanding.
