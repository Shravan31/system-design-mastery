# Current Learning State

> Purpose: A compact handover document for continuing the course across ChatGPT conversations. GitHub is the course record; individual chats are temporary working sessions.
>
> **Maintenance rule:** Update this file at the end of each lesson or assessment. Keep it concise and link to detailed lesson notes rather than duplicating them.

## Course

- **Repository:** [system-design-mastery](https://github.com/Shravan31/system-design-mastery)
- **Goal:** Build practical system-design skills for product-company interviews and long-term engineering growth.
- **Baseline:** 24-week roadmap. The roadmap is a guide, not a rigid sequence; adapt depth, order, exercises, and time based on demonstrated understanding while preserving core outcomes.
- **Learning style:** Balanced, conversation-first, practical, selected free references, diagrams where useful, honest feedback, active recall and revision.
- **Available time:** Approximately 8–10 hours/week; avoid overloading the learner with parallel tracks.
- **Source of truth:** [LEARNING-PROTOCOL.md](LEARNING-PROTOCOL.md), roadmap, weekly README files, and detailed lesson notes.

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
- **Current lesson:** Lesson 02 — Reverse Proxy, Load Balancing & Health Checks (documented; lesson consolidation complete)
- **Next lesson:** Lesson 03 — API Gateway (started in conversation but paused at learner's request; resume only after confirming Lesson 02 is complete and answering any remaining revision prompts)
- **Running case study:** URL shortener
- **Lesson 02 notes:** [Reverse Proxy, Load Balancing & Health Checks](weeks/week-02/lesson-02-reverse-proxy-load-balancing.md)
- **Week 02 README:** [Lesson sequence and deliverables](weeks/week-02/README.md)
- **Demonstrated topics:** reverse proxy vs load balancer; Round Robin, Weighted Round Robin, Least Connections, IP Hash; liveness vs readiness; DB connection-pool saturation; health-check thresholds; monitoring vs health checks; backend removal during DB failover.
- **Remaining in Lesson 02:** A short independent revision/recall check and clarify any questions. Do not claim Week 02 or Lesson 02 is fully assessed until the learner completes the planned recall/assessment.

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

The learner understands:
- DNS resolves a domain name to an IP address using cached results or recursive resolution.
- DNS is hierarchical/distributed (root, TLD, authoritative DNS).
- TTL controls how long DNS answers may be cached; lowering TTL ahead of a planned migration can reduce stale-cache duration.
- After DNS resolution, a typical HTTPS connection proceeds through transport setup and TLS before the HTTP request (with protocol-specific differences such as HTTP/3 over QUIC).
- HTTPS/TLS protects application data in transit; destination IP remains visible for network routing.

### Week 02 — Reverse Proxy / Load Balancing / Health Checks

Detailed lesson notes: [Lesson 02](weeks/week-02/lesson-02-reverse-proxy-load-balancing.md).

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

1. Finish a short independent recall check for Week 02 Lesson 02; use the lesson's revision prompts and record which answers are independent vs prompted.
2. Resume Week 02 Lesson 03 — API Gateway only after the learner is ready; the first discussion was paused before the learner answered the request-aggregation question.
3. Use a focused, directly relevant reference for each substantial **Learn now** topic: link to the exact section where possible, name the heading, specify what to read/skip, objective, and estimated time. Avoid broad pages or implementation-specific references unless they match the learning objective.
4. Continue the tuned Week 02 sequence: DNS → reverse proxy/load balancing/health checks → API gateway → CDN → TLS termination → end-to-end URL shortener request journey → assessment.
5. At each lesson end, record learner's original answers, corrections, unresolved gaps, and a short next-session recall prompt.
6. When URL Shortener implementation begins, start with a small FastAPI vertical slice only after the relevant design decisions are understood; keep code and project notes in the existing `projects/` structure.
7. Before Week 03, review performance and retention, compare against the 24-week roadmap, propose justified adjustments, and agree on the plan before proceeding.

## Continuity Checklist for a New Chat

1. Read this file first.
2. Read [LEARNING-PROTOCOL.md](LEARNING-PROTOCOL.md).
3. Read the current week's README and relevant detailed lesson notes/assessment.
4. Read [projects/README.md](projects/README.md) before assigning project work.
5. Resume from **Current Position**; do not make the learner repeat information already recorded.
6. Ask one question at a time and do not advance until the current foundation is clear.
7. Be candid about uncertainty; do not invent progress, scores, references, or repository updates.
