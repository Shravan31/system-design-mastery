# Current Learning State

> Purpose: A compact handover document for continuing the course across chat windows. GitHub is the course record; individual chats are temporary working sessions.
>
> **Maintenance rule:** Update this file at the end of each lesson or assessment. Keep it concise and link to detailed lesson notes rather than duplicating them.

## Course

- **Repository:** [system-design-mastery](https://github.com/Shravan31/system-design-mastery)
- **Goal:** Build practical system-design skills for product-company interviews and long-term engineering growth.
- **Baseline:** 24-week roadmap. The roadmap is a guide, not a rigid sequence; adapt depth, order, exercises, and time based on demonstrated understanding while preserving core outcomes.
- **Learning style:** Balanced, conversation-first, practical, selected free references, diagrams where useful, honest feedback, active recall and revision.
- **Available time:** Approximately 8–10 hours/week; avoid overloading the learner with parallel tracks.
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
- **Current position:** Lesson 01 DNS discussion and formal assessment complete; Lesson 02 reverse proxy/load-balancing/health-check discussion complete, formal assessment pending.
- **Next session plan:** Begin with a 5–10 minute targeted DNS recall (A vs AAAA, resolver referral chain, stale DNS versus existing connections), using no more than 2–3 prompts. Then proceed directly to the Lesson 02 formal assessment. Do not repeat the DNS lesson or create a separate revision session.
- **Running case study:** URL shortener
- **Week 02 README:** [Lesson and assessment tracker](weeks/week-02/README.md)
- **Lesson 01 notes:** [DNS](weeks/week-02/lessons/01-dns.md)
- **Lesson 01 assessment:** [DNS assessment — complete](weeks/week-02/assessments/lesson-01-assessment.md)
- **Lesson 02 notes:** [Reverse Proxy, Load Balancing & Health Checks](weeks/week-02/lessons/02-reverse-proxy-load-balancing-health-checks.md)
- **Lesson 02 assessment:** [Reverse Proxy / Load Balancing assessment — pending](weeks/week-02/assessments/lesson-02-assessment.md)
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

Detailed lesson notes: [Lesson 02](weeks/week-02/lessons/02-reverse-proxy-load-balancing-health-checks.md). Discussion completed; formal assessment pending.

The learner understands:
- The application server owns application business logic and produces the response.
- A reverse proxy forwards client requests to backend servers and may route based on configuration.
- A reverse proxy can forward all traffic to one backend; it only distributes across backends when configured to do so.
- A reverse proxy can also provide load-balancing functionality.
- When a backend is unhealthy, a configured load balancer should stop selecting it and route to healthy backends.
- CPU utilisation is a useful overload signal but should not be the only health signal.
- A server can be process-alive yet unable to serve requests; an application readiness check is more meaningful for determining whether it should receive traffic.

Latest learner answer: If a server's database connection pool is exhausted and DB-dependent API calls fail, the server is unhealthy for serving that workload even if CPU and memory are low and the process is running. Readiness checks can detect this more effectively than process-alive checks, but must avoid overly aggressive dependency checks that remove all instances during transient failures.

## Open Items / Next Steps

1. In the next session, do a 5–10 minute DNS recall checkpoint (maximum 2–3 targeted prompts), then continue with the Lesson 02 formal assessment.
2. After Lesson 02 assessment, resume Lesson 03 API Gateway; its introductory discussion was paused before the learner's response.
3. Schedule later revision only for gaps that remain after the checkpoint; do not repeatedly revisit concepts already recalled and applied.
4. Use a focused, directly relevant reference for each substantial **Learn now** topic: exact section, what to read/skip, objective, and estimated time.
5. At each lesson end, record original answers, corrections, unresolved gaps, and a next-session recall prompt.
6. When URL Shortener implementation begins, start with a small FastAPI vertical slice after relevant design decisions are understood; use existing `projects/` structure.
7. Before Week 03, review performance and retention, compare against the 24-week roadmap, propose justified adjustments, and agree on the plan.

## Continuity Checklist for a New Chat

1. Read this file first.
2. Read [LEARNING-PROTOCOL.md](LEARNING-PROTOCOL.md).
3. Read the current week's README and relevant detailed lesson notes/assessment.
4. Read [projects/README.md](projects/README.md) before assigning project work.
5. Resume from **Current Position**; do not make the learner repeat information already recorded.
6. Ask one question at a time and do not advance until the current foundation is clear.
7. Be candid about uncertainty; do not invent progress, scores, references, or repository updates.
