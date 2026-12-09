# Project portfolio

The purpose of these projects is to prove that you can apply design concepts, not to build production-scale clones. We will evolve the existing project briefs and Markdown files as the course progresses rather than create duplicate project structures.

## Implementation stack

**Default project stack: Python + FastAPI.**

- **Python:** primary implementation language.
- **FastAPI:** HTTP APIs and application layer.
- **PostgreSQL:** relational source of truth where appropriate.
- **Redis:** caching and later coordination/rate-limiting use cases.
- **Docker:** reproducible local services and deployment packaging.
- **pytest:** automated tests.
- **Load-testing tools:** measure throughput, latency, and bottlenecks.

Introduce each technology only when the design requires it. We are learning system design, not trying to master every framework feature. Keep architectural reasoning language-independent; FastAPI is the implementation vehicle. This stack also creates useful continuity with the later AI-Mastery and StoryForge AI work.

## Project execution strategy

### 1. URL Shortener — flagship, developed throughout the course

Start with the design already discussed in Week 01 and progressively implement it as Week 02 and later concepts are learned.

Expected evolution (introduced only when relevant):
- Requirements, API contracts, data model, and capacity assumptions.
- FastAPI endpoints, validation, persistence, and database uniqueness.
- Indexes and query behaviour.
- Redis caching, TTL, invalidation, and cache-stampede protection.
- Reverse proxy, load balancing concepts, health/readiness endpoints, and failure handling.
- Replication and scaling concepts, with practical experiments where feasible.
- Logging, metrics, load tests, bottleneck analysis, and deployment.

Do not build all advanced infrastructure at the beginning. Keep each milestone aligned with the current course topic.

### 2. Notification Service — introduced with asynchronous systems

Use this project when we study queues, asynchronous processing, retries, idempotency, delivery guarantees, backpressure, and failure recovery.

### 3. Chat Application — introduced with real-time communication

Use it to practise persistent connections, message delivery, ordering, presence, and scaling where covered by the roadmap.

### 4. News Feed — introduced with feed and data-scaling concepts

Use it to explore fan-out strategies, read/write patterns, caching, partitioning, and sharding when those topics are taught.

### 5. Video Platform — introduced with media delivery concepts

Use it to explore uploads, processing pipelines, object storage, CDN delivery, and metadata workflows.

### 6. Ride Booking — introduced with location and coordination concepts

Use it to explore location updates, matching, geospatial queries, and coordination where relevant.

### 7. LLD exercises and Payment System

Keep these aligned with the existing roadmap milestones. Payment work should emphasize correctness, idempotency, state transitions, and failure handling; do not simulate real payment processing or use live credentials.

## Project workflow

For each meaningful milestone:

1. **Requirements:** define functional/non-functional requirements and assumptions.
2. **Design:** produce APIs, data model, architecture diagrams, critical flows, and trade-offs.
3. **Implement:** learner writes the core code; use small, reviewable increments.
4. **Test:** unit/integration tests and failure or load experiments appropriate to the milestone.
5. **Review:** inspect code and design, identify bottlenecks/gaps, and record what changed and why.

The learner should make the important design decisions and implement the work. Guidance should focus on explaining, asking questions, reviewing, and troubleshooting—not handing over a copy-paste solution.

## Time and scope guardrails

- Keep System Design learning as the primary objective.
- Use a flexible balance of roughly **60% concepts/design, 30% implementation, and 10% revision**, adjusted to the week's difficulty and available time.
- Avoid starting all projects at once. The URL Shortener is the active flagship; other projects begin only when their concepts appear in the course.
- Prefer a small working slice and a clear experiment over premature production-scale complexity.

## Deliverables for each project

Include, as appropriate:
- Problem statement and assumptions.
- Functional and non-functional requirements.
- Capacity estimates.
- API contracts and data model.
- Architecture diagram.
- Critical request / event flows.
- Failure scenarios and mitigations.
- Trade-offs and alternatives.
- Implementation notes and tests.
- What you would change at 10x scale.
