# Current Learning State

> Purpose: A compact handover document for continuing the course across chat windows. GitHub is the course record; individual chats are temporary working sessions.
>
> **Maintenance rule:** Update this file at the end of each lesson or assessment. Keep it concise and link to detailed lesson notes rather than duplicating them.

## Course

- **Repository:** [system-design-mastery](https://github.com/Shravan31/system-design-mastery)
- **Goal:** Build practical system-design skills for product-company interviews and long-term engineering growth.
- **Baseline:** 24-week roadmap. The roadmap is a guide, not a rigid sequence; adapt depth, order, exercises, and time based on demonstrated understanding while preserving core outcomes.
- **Learning style:** Balanced, conversation-first, practical, selected free references, diagrams where useful, honest feedback, active recall and revision.
- **Available time:** Plan around approximately 5–7 hours/week unless the learner updates this; avoid overloading the learner with parallel tracks.
- **Source of truth:** [LEARNING-PROTOCOL.md](LEARNING-PROTOCOL.md), roadmap, weekly README files, and lesson/assessment documents.
- **Revision guardrail:** Keep recall checkpoints short and embedded in the next planned session. Revisit only demonstrated gaps; don't repeat whole lessons or delay progression when the learner can explain/apply the concept.

## Practical Project Plan

- **Project directory:** [projects/](projects/README.md). Extend the existing project briefs and Markdown files; do not create duplicate project structures.
- **Implementation stack:** Python + FastAPI is the agreed default for course projects, with PostgreSQL, Redis, Docker, pytest, and load-testing tools introduced when relevant.
- **Why this stack:** It builds on the learner's existing Python/FastAPI exposure and supports continuity with the planned AI-Mastery and StoryForge AI work after this System Design course.
- **Learning boundary:** Architecture and system-design reasoning remain language/framework independent. FastAPI is the implementation vehicle, not the subject of the course.
- **Active flagship:** URL Shortener, progressively implemented alongside the lessons.
- **Later projects:** Notification Service (async systems), Chat Application (real-time communication), News Feed (feed/scaling), Video Platform (media delivery), Ride Booking (location/coordination), plus the existing LLD and Payment System milestones. Start each only when its concepts are taught.
- **Project workflow:** requirements → design → implement → test → review. The learner makes key decisions and writes the core code; coaching focuses on explanation, review, and troubleshooting.
- **Time guardrail:** Roughly 60% concepts/design, 30% implementation, 10% revision as a flexible starting point. Do not overload or start all projects at once.
- **Detailed plan:** [projects/README.md](projects/README.md).

## Current Position

- **Week:** 02 — Request Path & Edge Components
- **Current position:** Lessons 01 DNS, 02 Reverse Proxy / Load Balancing / Health Checks, and 03 API Gateway discussions are complete. Lesson 03 notes are documented; its formal assessment is pending.
- **Next session plan:** Start Lesson 04 — CDN with a brief transition from the request-path architecture. Do not repeat DNS, Lesson 02, or the API Gateway discussion. Complete the Lesson 03 formal assessment at an appropriate checkpoint if the week plan requires it.
- **Running case study:** URL shortener
- **Week 02 README:** [Lesson and assessment tracker](weeks/week-02/README.md)
- **Lesson 01 notes:** [DNS](weeks/week-02/lessons/01-dns.md)
- **Lesson 01 assessment:** [DNS assessment — complete](weeks/week-02/assessments/lesson-01-assessment.md)
- **Lesson 02 notes:** [Reverse Proxy, Load Balancing & Health Checks](weeks/week-02/lessons/02-reverse-proxy-load-balancing-health-checks.md)
- **Lesson 02 assessment:** [Reverse Proxy / Load Balancing assessment — complete (9/10, READY WITH REVISION)](weeks/week-02/assessments/lesson-02-assessment.md)
- **Lesson 03 notes:** [API Gateway](weeks/week-02/lessons/03-api-gateway.md)
- **Assessment distinction:** Formative discussion checks do not count as formal lesson assessments. Formal assessment status is updated only after answers are reviewed.

## Demonstrated Understanding

### Week 01 — URL Shortener

The learner has worked through functional/non-functional requirements, traffic and storage estimation, Base62 short-code sizing, collision handling, database uniqueness, Redis caching, cache stampede mitigation, primary/replica roles, and idempotency.

Key design decisions/reasoning:
- Database is the source of truth; Redis is an optimization.
- Use a unique database constraint to protect short-code uniqueness and retry on collision.
- Writes go to the primary; replica reads require awareness of replication lag/read-after-write behaviour.
- Idempotency must distinguish same key/same request from same key/different request, and concurrency requires atomic enforcement.

An earlier assessment was approximately 7.4/10. Treat this as a directional assessment, not a precise measurement. Continue gathering evidence through independent reasoning and practical application.

### Week 02 — DNS

Formal assessment completed: **8/10 — READY WITH REVISION**. Detailed answers and feedback: [Lesson 01 assessment](weeks/week-02/assessments/lesson-01-assessment.md).

Demonstrated:
- Understands cached DNS answers and the broad recursive resolution process.
- Correctly explains TTL reduction before migration and why the previous TTL must expire first.
- Understands that ordinary DNS resolution does not establish backend application health.
- Correctly explains health-check thresholds removing and reintroducing a backend.
- Recognises that migration cannot assume every client switches simultaneously.

Revision priorities:
- A records map hostnames to IPv4; AAAA records map hostnames to IPv6. They do not represent application roles or access permissions.
- Resolver hierarchy: root → TLD → authoritative nameserver; recursive resolver performs the lookup process and caches the answer.
- Distinguish stale DNS answers from existing connections that remain open to the old load balancer.

### Week 02 — Reverse Proxy / Load Balancing / Health Checks

Detailed lesson notes: [Lesson 02](weeks/week-02/lessons/02-reverse-proxy-load-balancing-health-checks.md). Discussion and assessment complete: **9/10 — READY WITH REVISION**. Full original answers and feedback: [Lesson 02 assessment](weeks/week-02/assessments/lesson-02-assessment.md).

The learner understands:
- The application server owns application business logic and produces the response.
- A reverse proxy forwards client requests to backend servers and may route based on configuration.
- A reverse proxy can forward all traffic to one backend; it only distributes across backends when configured to do so.
- A reverse proxy can also provide load-balancing functionality.
- When a backend is unhealthy, a configured load balancer should stop selecting it and route to healthy backends.
- CPU utilisation is a useful overload signal but should not be the only health signal.
- A server can be process-alive yet unable to serve requests; an application readiness check is more meaningful for determining whether it should receive traffic.

Assessment evidence: The learner correctly distinguished reverse proxy from load balancing; applied readiness checks to DB-pool exhaustion; reasoned that shared DB failure should produce controlled unavailability during failover; distinguished monitoring from health checks; selected Weighted Round Robin for unequal capacities; identified NAT-induced IP Hash skew; and combined health, capacity, and monitoring in a final scenario.

Refinements to carry forward: autoscaling/orchestration usually creates and removes instances while the load balancer manages eligible backends; Least Connections counts active connections (not CPU or total historical traffic); overly sensitive readiness checks can cause flapping or cascading removal. These last two points were reinforced through short recall before Lesson 03.

### Week 02 — API Gateway

Discussion and notes complete: [Lesson 03 — API Gateway](weeks/week-02/lessons/03-api-gateway.md). Formal assessment is pending.

Demonstrated:
- Correctly assigned short-code generation and persistence to the URL Service, not the gateway.
- Identified a single gateway instance as a potential SPOF and proposed multiple instances.
- Recognised that an overloaded gateway should shed/divert traffic before it crashes, provided another instance has capacity.
- Understood that load balancers can operate at different layers and that an API Gateway can distribute requests across backend service instances; a separate internal LB is not automatically required.
- Correctly judged that a small monolith with one backend service may not need an API Gateway.
- Chose fail-closed behaviour for protected endpoints when the authentication service is unavailable, with 503 as an appropriate response.
- Identified direct client-to-service coupling, client complexity, service endpoint/migration concerns, and duplicated cross-cutting concerns as disadvantages of exposing many services directly.

Refinements:
- Service discovery/DNS can hide changing instance IPs, so client coupling is not always literal IP management; clients can still be coupled to service APIs and endpoints.
- Gateway authentication does not eliminate backend authorization or service-to-service security needs.
- An API Gateway is commonly an API-aware reverse proxy; its actual load-balancing capabilities depend on implementation.
- More traffic alone does not justify microservices or an API Gateway; a monolith can scale horizontally.

## Open Items / Next Steps

1. Start Lesson 04 — CDN; avoid repeating completed discussions.
2. Complete the Lesson 03 formal assessment at the planned checkpoint.
3. The Week 02 end-to-end URL Shortener request-path deliverable and weekly review are still pending; do not mark Week 02 complete until both are saved.
4. Schedule later revision only for gaps that remain after a checkpoint; do not repeatedly revisit concepts already recalled and applied.
5. Use a focused, directly relevant reference for each substantial **Learn now** topic: exact section, what to read/skip, objective, and estimated time.
6. At each lesson end, record original answers, corrections, unresolved gaps, and a next-session recall prompt.
7. When URL Shortener implementation begins, start with a small FastAPI vertical slice after relevant design decisions are understood; use existing `projects/` structure.
8. Before Week 03, review performance and retention, compare against the 24-week roadmap, propose justified adjustments, and agree on the plan.

## Latest session record

- Lesson 03 API Gateway discussion completed. The learner reasoned through gateway purpose, separation of business logic, gateway high availability, layered load balancing, fail-closed authentication behaviour, and direct client-to-service trade-offs.
- Lesson 03 notes added. Formal assessment remains pending.
- Week 02 practical request-path deliverable and weekly review remain pending.

## Continuity Checklist for a New Chat

1. Read this file first.
2. Read [LEARNING-PROTOCOL.md](LEARNING-PROTOCOL.md).
3. Read the current week's README and relevant detailed lesson notes/assessment.
4. Read [projects/README.md](projects/README.md) before assigning project work.
5. Resume from **Current Position**; do not make the learner repeat information already recorded.
6. Ask one question at a time and do not advance until the current foundation is clear.
7. Be candid about uncertainty; do not invent progress, scores, references, or repository updates.
