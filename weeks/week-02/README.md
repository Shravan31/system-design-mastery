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

## Lesson sequence

- [ ] **Lesson 01 — DNS**
  - How a domain name is resolved to an IP address.
  - Browser, operating-system and resolver caching; DNS TTL.
  - Understand the role of recursive and authoritative DNS servers at a high level.
- [ ] **Lesson 02 — Reverse proxy**
  - Why clients communicate with an intermediary rather than individual application servers.
  - Forward proxy vs reverse proxy at a basic level.
  - Common responsibilities and how a reverse proxy relates to a load balancer.
- [ ] **Lesson 03 — Load balancing**
  - Why multiple application instances are useful.
  - Round robin and least-connections as introductory distribution strategies.
  - Health checks, unhealthy instances and capacity.
  - Why stateless application servers make distribution easier.
- [ ] **Lesson 04 — API gateway**
  - Routing and cross-cutting responsibilities such as authentication and rate limiting.
  - How an API gateway differs from, and can overlap with, a reverse proxy.
- [ ] **Lesson 05 — CDN**
  - Edge locations, caching and origin load reduction.
  - Cache hit/miss and TTL at a conceptual level.
  - What content is suitable for caching and the trade-offs of caching redirects.
- [ ] **Lesson 06 — TLS termination**
  - What HTTPS protects.
  - Where TLS can terminate: CDN/edge, load balancer or gateway.
  - What protection is needed on the internal network after termination.
- [ ] **Lesson 07 — End-to-end architecture exercise**
  - Trace a URL-shortener redirect request and its response through the architecture.
  - Explain which components are required, optional or combined in the proposed design.
  - Identify at least two failure scenarios and explain the expected behaviour.
- [ ] **Lesson 08 — Assessment**
  - Explain the design without looking at prepared notes.
  - Defend component placement and trade-offs.
  - Identify any remaining gaps and set the next revision priorities.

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

The final assessment will include questions such as:
- How does a browser discover where to send a request for a domain?
- What is the difference between a reverse proxy and a load balancer? Can one component perform both roles?
- How does a load balancer know an application instance is unhealthy?
- What responsibilities justify introducing an API gateway?
- How does a CDN reduce origin load, and what can go wrong when content is cached?
- Where would you terminate TLS in this design, and why?
- Trace a URL-shortener redirect from browser to database/cache and back.

These are prompts, not prepared answers. The assessment may include unfamiliar scenarios.

## Reflection

- What can I explain confidently without notes?
- What is still unclear?
- Which component trade-off can I now reason about?
- Which Week 01 concept did I recall independently, and which still needs revision?
- What should carry forward into Week 03?

## Completion criteria

Do not mark this week complete until:
- The lessons have been discussed and documented.
- The end-to-end URL shortener architecture deliverable is saved.
- The assessment is completed without a prepared solution.
- A candid weekly review is saved and `PROGRESS.md` is updated.
