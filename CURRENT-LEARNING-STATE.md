# Current Learning State

> Purpose: A compact handover document for continuing the course across chat windows. GitHub is the course record; individual chats are temporary working sessions.
>
> **Maintenance rule:** Update this file at the end of each lesson or assessment. Keep it concise and link to detailed lesson notes rather than duplicating them.

## Course

- **Repository:** [system-design-mastery](https://github.com/Shravan31/system-design-mastery)
- **Goal:** Build practical system-design skills for product-company interviews and long-term engineering growth.
- **Baseline:** 24-week roadmap. The roadmap is a guide, not a rigid sequence; adapt depth, order, exercises, and time based on demonstrated understanding while preserving core outcomes.
- **Learning style:** Practical, AI-assisted engineering with System Design as the foundation. Build while learning; use AI to accelerate routine coding, while focusing learner effort on architecture, trade-offs, code understanding, verification, testing, debugging, and reliability. Prefer tangible weekly outcomes over lesson-count progress.
- **Available time:** Approximately 8–10 hours/week as a working budget when available; do not overload or assume every hour must be filled.
- **Starting allocation:** Roughly 40% System Design, 30% hands-on engineering, 20% AI-assisted engineering practice, and 10% revision/assessment. Flexible and integrated—not additional parallel tracks.
- **Drawing archive convention:** Preserve learner-created drawings in `weeks/week-XX/diagrams/` using `week-XX-lesson-YY-short-description` filenames, and link them from the matching lesson notes and weekly README when relevant. See the [drawing archive rules](LEARNING-PROTOCOL.md#learner-created-drawing-and-diagram-archive).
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
- **Project workflow:** requirements → design → AI-assisted or learner-led implementation → verify/test → review/document. The learner owns key decisions and understanding, not necessarily every keystroke. Generated code must be inspected, run, tested, and explained before acceptance.
- **Time guardrail:** Use the flexible 40/30/20/10 allocation above. Do not overload or start all projects at once.
- **Detailed plan:** [projects/README.md](projects/README.md).

## Learning model update — 2027-01-01

The learner explicitly agreed to shift away from a theory-first/lesson-count approach. Keep the 24-week roadmap and completed work, but deliver it through practical, AI-assisted engineering. System Design remains the foundation; hands-on project outcomes become central. AI should accelerate boilerplate and routine implementation, while coaching emphasises requirements, architecture, trade-offs, code review, debugging, testing, failure analysis, and understanding generated code. Do not blindly follow legacy lesson sequencing if a practical project milestone can teach the same objectives more effectively. Do not abandon important roadmap coverage; integrate it into project work and targeted lessons.

Primary motivation to address: the learner feels they are not building enough real-world work, has limited time across System Design and AI, and worries about progressing too slowly. Make weekly progress visible and sustainable; avoid unnecessary micro-lessons and manual boilerplate exercises.

## Current Position

- **Week:** 03 — Data Stores and Database Scaling
- **Current position:** Week 02 is complete. Lessons 01–06, formal assessments, Lesson 07 scenario review, practical component explanation, and weekly review are documented. Week 03 has started with the relational-versus-NoSQL opening question.
- **Next session plan:** Continue Week 03 through the URL Shortener's first working vertical slice. The local environment is set up: Python 3.12.7, FastAPI and Uvicorn installed, `/health` endpoint working, and `/docs` verified. Project work has begun in `projects/url-shortener/`; next, implement and verify request validation, then move to persistence. Use AI to accelerate routine scaffolding while explaining and testing the result. The Week 02 drawing binary archive is deferred optional cleanup and does not block completion.
- **Running case study:** URL shortener
- **Week 02 README:** [Lesson and assessment tracker](weeks/week-02/README.md)
- **Lesson 01 notes:** [DNS](weeks/week-02/lessons/01-dns.md)
- **Lesson 01 assessment:** [DNS assessment — complete](weeks/week-02/assessments/lesson-01-assessment.md)
- **Lesson 02 notes:** [Reverse Proxy, Load Balancing & Health Checks](weeks/week-02/lessons/02-reverse-proxy-load-balancing-health-checks.md)
- **Lesson 02 assessment:** [Reverse Proxy / Load Balancing assessment — complete (9/10, READY WITH REVISION)](weeks/week-02/assessments/lesson-02-assessment.md)
- **Lesson 03 notes:** [API Gateway](weeks/week-02/lessons/03-api-gateway.md)
- **Lesson 03 assessment:** [API Gateway assessment — complete (8.5/10, READY WITH REVISION)](weeks/week-02/assessments/lesson-03-assessment.md)
- **Lesson 04 notes:** [CDN](weeks/week-02/lessons/04-cdn.md)
- **Lesson 04 assessment:** [CDN assessment — complete (8.5/10, READY WITH REVISION)](weeks/week-02/assessments/lesson-04-assessment.md)
- **Lesson 05 notes:** [TLS Termination](weeks/week-02/lessons/05-tls-termination.md)
- **Lesson 05 assessment:** [TLS Termination assessment — complete (9.2/10, READY WITH REVISION)](weeks/week-02/assessments/lesson-05-assessment.md)
- **Lesson 06 notes:** [End-to-End Request Journey](weeks/week-02/lessons/06-end-to-end-request-journey.md)
- **Lesson 06 assessment:** [End-to-End Request Journey assessment — complete (9.34/10, READY WITH MINOR REVISION)](weeks/week-02/assessments/lesson-06-assessment.md)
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

### Week 02 — Completion

Week 02 is complete. Evidence: [Week 02 tracker](weeks/week-02/README.md), [Lesson 07 scenario review](weeks/week-02/assessments/lesson-07-scenario-review.md), [Practical Component Review](weeks/week-02/assessments/practical-component-review.md), and [weekly learning review](weeks/week-02/weekly-review.md). The original drawing was reviewed but its binary archive is deferred optional cleanup; it is not a learning blocker.

## Week 02 — Completion

Week 02 is complete. Evidence: [Week 02 tracker](weeks/week-02/README.md), [Lesson 07 scenario review](weeks/week-02/assessments/lesson-07-scenario-review.md), [Practical Component Review](weeks/week-02/assessments/practical-component-review.md), and [weekly learning review](weeks/week-02/weekly-review.md). The original drawing was reviewed but its binary archive is deferred optional cleanup; it is not a learning blocker.

## Week 02 — Practical component review

The learner completed a component-by-component explanation after the Lesson 07 scenario review. Evidence and feedback: [Practical Component Review](weeks/week-02/assessments/practical-component-review.md). Demonstrated sound reasoning about PostgreSQL as source of truth, Redis cache-aside and negative caching, behaviour during PostgreSQL/Redis outages, admission control to protect the database, and Load Balancer health-check removal/recovery. Full end-to-end tracing was not repeated again because it had already been practised several times.

Remaining Week 02 items: archive and link the original hand-drawn diagram, then save the weekly reflection. Week 02 remains in progress.

## Week 02 — DNS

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

Discussion, notes, and formal assessment complete: [Lesson 03 — API Gateway](weeks/week-02/lessons/03-api-gateway.md). Assessment: **8.5/10 — READY WITH REVISION**. Original answers and detailed feedback: [Lesson 03 assessment](weeks/week-02/assessments/lesson-03-assessment.md).

Demonstrated:
- Correctly assigned short-code generation and persistence to the URL Service, not the gateway.
- Identified a single gateway instance as a potential SPOF and proposed multiple instances behind a load-balancing layer; also noticed that the load-balancing layer itself must be highly available.
- Understood that an overloaded service should not continue receiving unrestricted traffic.
- Recognised that separate services can still be coupled through shared database connection pools and other shared resources.
- Proposed scaling an overloaded service, while feedback clarified that scaling must follow bottleneck diagnosis; scaling app instances can worsen a database bottleneck.
- Applied idempotency keys to ambiguous request outcomes and retries; refinement: durable/shared state, request fingerprinting, and atomic enforcement.
- Identified direct backend access and untrusted service-to-service calls as security risks.
- Recognised that Gateway authentication does not eliminate backend security checks.
- Correctly rejected scaling the Gateway when its own latency is low but the URL Service is slow.

Refinements:
- Distinguish health/readiness checks, timeouts, circuit breakers, and overload rejection.
- Verify the bottleneck with distributed traces and per-hop latency metrics before scaling.
- Separate authentication, authorization, and service identity; enforce authorization at service/resource boundaries.
- A service can pass a health check and still fail or slow down during a particular request.

## Week 02 — CDN

Detailed notes: [Lesson 04 — CDN](weeks/week-02/lessons/04-cdn.md). Formal assessment complete: **8.5/10 — READY WITH REVISION**. Original answers and feedback: [Lesson 04 assessment](weeks/week-02/assessments/lesson-04-assessment.md).

Demonstrated:
- An edge can serve a cached object while the origin is unavailable, provided the object is still available and considered fresh (or stale serving is allowed).
- Versioned asset URLs such as logo-v1.png and logo-v2.png use different cache keys. The CDN can fetch/cache v2 while older app versions continue requesting v1.
- CDN is appropriate for reusable public static assets; Redis is appropriate for hot application data such as short-code mappings; the primary DB remains the source of truth.
- Private user data must not be placed in a shared CDN cache. Refinement: Redis can still store user-specific data with proper key isolation and access controls.
- CDN caching of popular redirects can reduce origin/app load and latency, but a changed destination may remain stale until TTL expiry or invalidation.
- A short TTL reduces the stale-data window but does not guarantee immediate freshness.

Revision priorities:
- Be precise about freshness/availability conditions during origin failure.
- Remember that versioned URLs create a new cache key; they do not purge old cached objects.
- Distinguish shared CDN caching from private application-level caching.
- Do not equate a short TTL with immediate consistency.

## Week 02 — TLS Termination

Detailed notes: [Lesson 05 — TLS Termination](weeks/week-02/lessons/05-tls-termination.md). Formal assessment complete: **9.2/10 — READY WITH REVISION**. Original answers and feedback: [Lesson 05 assessment](weeks/week-02/assessments/lesson-05-assessment.md).

Demonstrated:
- Understands TLS confidentiality, integrity, and authentication at a practical level.
- Correctly explained public-facing TLS termination at the load balancer and centralized public certificate renewal.
- Identified risks of internal HTTP on a private network, including traffic observation, token exposure, tampering, and lateral movement.
- Understands that TLS re-encryption creates two independent TLS connections.
- Correctly chose to reject an expired backend certificate and continue serving through other healthy backends.
- Proposed a rolling replacement approach and recognized the need to monitor certificate expiry.

Revision priorities:
- Certificate validation checks the TLS endpoint/server identity; it does not establish whether an application request is genuine.
- Distinguish backend health checks from TLS certificate validation.
- Prefer automated certificate renewal, distribution, and expiry alerts where practical.

## Week 02 — End-to-End Request Journey

Detailed notes: [Lesson 06](weeks/week-02/lessons/06-end-to-end-request-journey.md). Formal assessment: **9.34/10 — READY WITH MINOR REVISION**. Original answers and feedback: [Lesson 06 assessment](weeks/week-02/assessments/lesson-06-assessment.md).

Demonstrated:
- Traced browser → DNS → CDN → Load Balancer → healthy application → Redis → PostgreSQL → 302 response.
- Explained three independent TLS connections and the roles of CDN, LB and application endpoints.
- Applied health checks, stateless servers and idempotency to application failure.
- Identified replica lag and the need for primary reads or correctly populated Redis for read-after-write consistency.
- Explained why read replicas do not guarantee linear throughput scaling (connection pools, query/index effort, routing).
- Identified stale CDN redirect responses even after Redis invalidation.
- Chose selective redirect caching and recommended diagnosing bottlenecks before adding infrastructure.

Revision priorities: precise TLS client/server roles; 404 vs 503 on DB outage; independent CDN invalidation; later explore cache-fill/update races.

### Latest formative scenario — concurrent URL updates

The learner challenged whether simultaneous updates to one short code are a realistic requirement and correctly asked whether we were introducing unnecessary complexity. Repository review confirmed that concurrency is explicitly planned for Week 15 (race conditions, thread safety, optimistic/pessimistic locking), with related foundations in Weeks 05, 07, 08 and 17.

Decision: keep the current URL Shortener design simple. PostgreSQL remains the source of truth; update/invalidate Redis only after a successful DB commit. If PostgreSQL commits but Redis is unavailable, report the DB update as successful, then monitor/retry cache repair or invalidation. Concurrent cache update/fill races are documented as a known limitation and deferred to Week 15. No distributed lock or optimistic-locking implementation is added now. See [URL Shortener design boundary](projects/url-shortener/README.md) and [Week 15 carry-forward exercise](weeks/week-15/README.md).

The learner also applied the CDN freshness scenario: a 5-second TTL bounds ordinary cache freshness under the configured policy, but TTL expiry is distinct from explicit invalidation; Redis and CDN caches require independent handling.

## Open Items / Next Steps

1. Re-upload the learner's previously reviewed hand-drawn architecture image; save the original in `weeks/week-02/diagrams/week-02-lesson-06-url-shortener-architecture.png`, link it from Lesson 06 notes and the Week 02 README, and complete the practical explanation. The image file itself has not yet been committed.
2. Complete the Week 02 end-to-end URL Shortener request-path deliverable using the learner's hand-drawn architecture diagram; refine request/response arrows and TLS boundaries.
2. Complete Lesson 07/week assessment and save the Week 02 weekly review; do not mark Week 02 complete until both are saved.
3. Schedule later revision only for gaps that remain after a checkpoint; do not repeatedly revisit concepts already recalled and applied.
4. Use a focused, directly relevant reference for each substantial Learn now topic: exact section, what to read/skip, objective, and estimated time.
5. At each lesson end, record original answers, corrections, unresolved gaps, and a next-session recall prompt.
6. When URL Shortener implementation begins, start with a small FastAPI vertical slice after relevant design decisions are understood; use existing projects/ structure.
7. Before Week 03, review performance and retention, compare against the 24-week roadmap, propose justified adjustments, and agree on the plan.

## Latest session record

- Lesson 04 CDN formal assessment completed: **8.5/10 — READY WITH REVISION**.
- Strongest areas: versioned URLs, CDN vs Redis responsibilities, origin outage/cache reasoning, and redirect-cache trade-offs.
- Carry-forward refinements: freshness conditions, Redis use for properly isolated user data, and the distinction between short TTL and immediate consistency.
- Lesson 05 TLS termination formal assessment completed: **9.2/10 — READY WITH REVISION**; notes and original answers/feedback are documented.
- Carry-forward refinements: certificate validation is about backend server identity; health checks and TLS validation are distinct; automate certificate lifecycle operations.
- Lesson 06 end-to-end request journey completed with **9.34/10 — READY WITH MINOR REVISION**. Notes and assessment are saved.
- Follow-up formative scenarios (not a new formal assessment): applied a 5-second CDN TTL and identified stale-serving risk if purge is delayed; correctly reasoned that a committed PostgreSQL update remains successful if Redis is unavailable; chose to defer concurrent cache-update protection until Week 15 rather than over-engineer the current design.
- Next: finish the practical diagram/explanation and Week 02 review. Week 02 remains in progress.

## Continuity Checklist for a New Chat

1. Read this file first.
2. Read [LEARNING-PROTOCOL.md](LEARNING-PROTOCOL.md).
3. Read the current week's README and relevant detailed lesson notes/assessment.
4. Read [projects/README.md](projects/README.md) before assigning project work.
5. Resume from **Current Position**; do not make the learner repeat information already recorded.
6. Ask one question at a time and do not advance until the current foundation is clear.
7. Be candid about uncertainty; do not invent progress, scores, references, or repository updates.

## Parallel DSA interview track — 2027

- **Goal:** Prepare for SDE / AI-engineering interviews at top product companies (MAANG-level) in 2027.
- **Learner baseline:** 4 years' experience; 250+ LeetCode / GeeksforGeeks problems solved (self-reported); intermediate; C++20 primary, Java core and Python basics; approximately 1 hour/day. Interview date not yet set.
- **Plan:** [05-DSA/README.md](05-DSA/README.md) — adaptive topic roadmap, coaching sequence, daily cadence, weekend mock format and revision rules.
- **Tracker:** [05-DSA/DSA-TRACKER.md](05-DSA/DSA-TRACKER.md) — diagnostic status, problem log, mistake log and mock history.
- **Environment:** [05-DSA/CODEX-SETUP.md](05-DSA/CODEX-SETUP.md), [05-DSA/AGENTS.md](05-DSA/AGENTS.md), [C++ starter template](05-DSA/templates/problem.cpp), and [VS Code build task](.vscode/tasks.json).
- **Coaching rules:** Three diagnostics, sequentially and increasing in difficulty; brute force first, then optimisation, then code. Progressive hints only. Review correctness, edge cases, complexity, readability and tests. Do not reveal the pattern before the attempt. Adapt difficulty and maintain spaced-revision mistakes.
- **Weekend:** 45-minute mock with two problems and follow-ups; learner reports actual time. Score problem solving, coding, communication and testing; provide a candid Hire / No Hire coaching verdict.
- **Current DSA position:** Diagnostic 1 — “The longest stable segment” has been presented in the active chat. Awaiting the learner's brute-force approach; no diagnosis or score recorded yet. Diagnostics 2 and 3 are not assigned.
- **Topic coverage baseline:** arrays, strings, hashing, two pointers, sliding window, binary search, stacks, queues, linked lists, trees, heaps, tries, graphs, union-find, greedy, backtracking, dynamic programming and bit manipulation. Tune sequence/depth based on diagnostic evidence without silently dropping coverage.
- **Continuity:** In a new DSA chat, read the DSA README and tracker first, then resume the pending diagnostic or revision item. Keep these records updated after meaningful milestones.

