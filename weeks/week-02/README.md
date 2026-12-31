# Week 02: Understanding the request path and edge components

## Goal

Understand how a client request reaches the correct application server, how traffic is distributed and protected at the edge, and how the response returns to the client.

We will use the Week 01 URL shortener as the running case study. The emphasis is on understanding component responsibilities, their trade-offs, and how they fit together—not memorising a single mandatory architecture.

## Learning approach

- Follow one request from the browser to the URL shortener and back.
- Introduce each component in the context of the problem it solves.
- Compare components that have overlapping responsibilities.
- Extend the existing URL shortener architecture as we learn.
- Use short active-recall checks rather than rereading entire lessons.

## Lessons

| Lesson | Topic | Discussion / notes | Assessment |
|---|---|---|---|
| 01 | [DNS](lessons/01-dns.md) | Discussed; notes documented | [Assessment](assessments/lesson-01-assessment.md) — Complete (8/10, READY WITH REVISION) |
| 02 | [Reverse Proxy, Load Balancing & Health Checks](lessons/02-reverse-proxy-load-balancing-health-checks.md) | Discussed; notes documented | [Assessment](assessments/lesson-02-assessment.md) — Complete (9/10, READY WITH REVISION) |
| 03 | [API Gateway](lessons/03-api-gateway.md) | Discussed; notes documented | [Assessment](assessments/lesson-03-assessment.md) — Complete (8.5/10, READY WITH REVISION) |
| 04 | [CDN](lessons/04-cdn.md) | Discussed; notes documented | [Assessment](assessments/lesson-04-assessment.md) — Complete (8.5/10, READY WITH REVISION) |
| 05 | [TLS termination](lessons/05-tls-termination.md) | Discussed; notes documented | [Assessment](assessments/lesson-05-assessment.md) — Complete (9.2/10, READY WITH REVISION) |
| 06 | [End-to-end request journey](lessons/06-end-to-end-request-journey.md) | Discussed; notes documented | [Assessment](assessments/lesson-06-assessment.md) — Complete (9.34/10, READY WITH MINOR REVISION) |
| 07 | [Week 02 scenario review](assessments/lesson-07-scenario-review.md) | Five novel failure/caching scenarios discussed | Formative review complete; [practical component review](assessments/practical-component-review.md) also documented |

## Session checkpoint — completed

The targeted DNS recall was completed. The learner correctly identified stale DNS caching across resolver/client layers and, after feedback, reinforced the distinction between future DNS resolutions and already-established TCP connections.

The Lesson 02 conversational assessment is complete (9/10, READY WITH REVISION). The brief recall gaps—Least Connections and readiness-check sensitivity—were revisited before Lesson 03.

Lesson 03 API Gateway discussion and formal assessment are complete. The learner scored 8.5/10 — READY WITH REVISION. The assessment records original answers, feedback, strengths, and refinements.\n\nLesson 04 CDN discussion, notes, and formal assessment are complete. The learner scored 8.5/10 — READY WITH REVISION. The assessment records original answers and feedback on edge cache freshness, versioned URLs, CDN vs Redis, and redirect caching trade-offs. The lesson was deliberately kept grounded in the URL Shortener; advanced cache-recovery patterns were not introduced.

Lesson 05 TLS termination discussion, notes, and formal assessment are complete. The learner scored 9.2/10 — READY WITH REVISION. The assessment records original answers and feedback on public TLS termination, internal HTTP risks, TLS re-encryption, backend certificate validation, availability, and certificate lifecycle operations.

Lesson 06 end-to-end request journey discussion, notes, and formal assessment are complete. The learner scored 9.34/10 — READY WITH MINOR REVISION. The assessment records original answers and feedback on the complete request/response path, independent TLS connections, application failure/idempotency, replica lag, cache consistency, CDN staleness, and bottleneck diagnosis.

## Lesson 06 assessment checkpoint

The learner independently explained the complete browser-to-origin-to-browser flow, application server failure handling, read-after-write consistency, read-replica limitations, and freshness/performance trade-offs. The learner's hand-drawn architecture diagram was reviewed and discussed. The diagram still needs to be saved as the Week 02 practical deliverable with a short component-responsibility explanation and clear request/response/TLS boundaries.

Week 02 Lesson 07 scenario discussion, component-by-component practical explanation, and weekly reflection are complete. The original hand-drawn architecture was reviewed during the sessions; committing its image binary is deferred as optional archival work and does not block learning completion. See the [Week 02 Learning Review](weekly-review.md).

## Assessment directory

The assessment files live in [assessments/](assessments/). A discussion check is formative learning evidence; it is not marked as a formal lesson assessment. Each lesson assessment is recorded only after the learner answers its questions and receives feedback.

## Week 01 retention checks

We will use a short 15–20 minute recall session during this week to revisit selected Week 01 gaps. It will be focused, not a repeat of the entire week.

Priority topics:
- Correct response semantics: confirmed missing URL vs database unavailable (404 vs 503).
- Cache stampede for one hot key vs a large number of distinct cache misses.
- Primary/replica lag and read-after-write behaviour.
- Atomic idempotency: why checking first and inserting later is not enough under concurrency.

Some topics may be revisited in more depth in later weeks. The purpose here is to check recall and carry unresolved gaps forward—not to force every topic into Week 02.

## Practical deliverable

Extend the Week 01 URL shortener architecture diagram.

### Learner drawing archive

- Save the reviewed original hand-drawn architecture image at `diagrams/week-02-lesson-06-url-shortener-architecture.png`.
- Link the image from [Lesson 06 notes](lessons/06-end-to-end-request-journey.md) and retain the original drawing as learner work; any later polished redraw should be stored separately.
- **Archive note:** The original hand-drawn architecture was reviewed during the sessions. Its image binary was not committed; archiving it is deferred and is not a Week 02 completion blocker. The component-responsibility explanation is documented in [Practical Component Review](assessments/practical-component-review.md). The corrected model places DNS lookup before Browser ↔ CDN TLS 1. The agreed reference architecture also includes CDN ↔ origin Load Balancer TLS 2 (when origin HTTPS is enabled) and Load Balancer ↔ application TLS 3 (backend re-encryption).

The deliverable should show:
- Client and DNS resolution.
- CDN/edge where appropriate.
- TLS termination point and the encrypted/un-encrypted boundaries.
- Reverse proxy/load balancer and application instances.
- API gateway responsibilities, if represented separately.
- Redis and the primary database from Week 01.
- Request and response directions.

Also include a short explanation of:
1. What each component is responsible for.
2. Why it is placed at that point in the request path.
3. Which components could be combined or omitted in a simpler deployment.
4. What happens when one application instance becomes unhealthy.
5. One caching trade-off relevant to URL redirects.

The diagram is a reasoned example, not a claim that every production system must use this exact sequence.

## Scope boundaries

Keep these topics at an introductory level for now; revisit them only if needed to answer a design question:
- Advanced DNS record types and DNSSEC internals.
- Complex load-balancing algorithms and global traffic management.
- Service meshes and deep microservice networking.
- TLS cryptographic internals.
- CDN provider-specific internals and multi-region architecture.

## Target effort

Aim for approximately 5–7 hours across the week, adjusted to the learner's pace:
- Lessons and discussion: about 3.5–4.5 hours.
- Practical architecture work: about 1–1.5 hours.
- Week 01 recall and final assessment: about 30–60 minutes.

Do not rush through a lesson to meet the time estimate. Understanding and independent explanation matter more than lesson count.

## Ordered references

Use only the relevant sections; do not complete entire courses:
- System Design Primer — networking: https://github.com/donnemartin/system-design-primer
- ByteByteGo System Design 101: https://github.com/ByteByteGoHq/system-design-101

The lesson discussion will identify a specific section or visual when external reinforcement is useful. Keep any reading targeted (usually 10–15 minutes).

## Assessment prompts

The Week 02 end-of-week assessment will include questions such as:
- How does a browser discover where to send a request for a domain?
- What is the difference between a reverse proxy and a load balancer? Can one component perform both roles?
- How does a load balancer know an application instance is unhealthy?
- What responsibilities justify introducing an API gateway?
- How does a CDN reduce origin load, and what can go wrong when content is cached?
- Where would you terminate TLS in this design, and why?
- What happens if one backend's TLS certificate expires while other backends remain healthy?
- Trace a URL-shortener redirect from browser to database/cache and back.

These are prompts, not prepared answers. The assessment may include unfamiliar scenarios.

## Reflection

- What can I explain confidently without notes?
- What is still unclear?
- Which component trade-off can I now reason about?
- Which Week 01 concept did I recall independently, and which still needs revision?
- What should carry forward into Week 03?

## Completion criteria

Week 02 is complete:
- [x] Lessons 01–06 discussed, documented and formally assessed.
- [x] Lesson 07 scenario review documented.
- [x] Component-responsibility explanation documented.
- [x] Weekly learning review saved and `PROGRESS.md` updated.

The original hand-drawn image was reviewed but its binary archive is deferred as optional documentation cleanup; it does not block the learning outcome.

---
