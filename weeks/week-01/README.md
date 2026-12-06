# Week 01 — System Design Foundations

**Focus:** Requirements gathering, capacity estimation, and core URL shortener design fundamentals.

## Learning objectives
- [ ] Distinguish functional and non-functional requirements.
- [ ] Define MVP scope and prioritize features.
- [ ] Explain latency vs throughput.
- [ ] Estimate daily requests, average QPS, and peak QPS.
- [ ] Estimate storage growth.
- [ ] Define basic APIs and data model.
- [ ] Combine decisions into a first URL shortener design.

## Lessons
| Lesson | Topic | Status | Notes |
|---|---|---|---|
| 01 | [Requirements Gathering](lessons/01-requirements-gathering.md) | Studied | MVP, FR/NFR, prioritization |
| 02 | [Capacity Estimation — QPS](lessons/02-capacity-estimation-qps.md) | Studied | DAU, requests/day, average & peak QPS |
| 03 | [Storage Estimation](lessons/03-storage-estimation.md) | Studied | Record size assumptions, daily and annual growth |
| 04 | [API Design](lessons/04-api-design.md) | Studied | Endpoints, contracts, status codes, redirect behavior, destination integrity |
| 05 | [Database Basics & Schema](lessons/05-database-basics-and-schema.md) | Studied | Schema, constraints, concurrency, retention, SQL vs NoSQL, indexes |
| 06 | [Short Code Generation](lessons/06-short-code-generation.md) | Studied | Base62, sequential vs random, birthday paradox, collision handling |
| 07 | [URL Shortener Architecture](lessons/07-url-shortener-architecture.md) | Studied | End-to-end flows, caching, idempotency, scaling, failure scenarios |
| 08 | [Week 01 Assessment & Review](assessments/lesson-08-assessment.md) | Complete | End-to-end interview-style assessment |

## Assessments
- [Lesson 01 assessment](assessments/lesson-01-assessment.md)
- [Lesson 02 assessment](assessments/lesson-02-assessment.md)
- [Lesson 03 assessment](assessments/lesson-03-assessment.md)
- [Lesson 04 assessment](assessments/lesson-04-assessment.md)
- [Lesson 05 assessment](assessments/lesson-05-assessment.md)
- [Lesson 06 assessment](assessments/lesson-06-assessment.md)
- [Lesson 07 assessment](assessments/lesson-07-assessment.md)
- [Lesson 08 assessment](assessments/lesson-08-assessment.md)

## Weekly deliverable
A URL shortener design document containing:
- Requirements and scope
- Capacity estimates
- API definitions
- Database schema
- Short-code generation approach
- Architecture diagram
- Failure scenarios and trade-offs

## Deliverables and review

- [URL Shortener Design](url-shortener-design.md)
- [Week 01 Learning Review](weekly-review.md) — READY WITH REVISION

## Weekly review
- What can I explain without notes?
- What remains unclear?
- Which assumption should I revisit?
- What did I commit as evidence of learning?
