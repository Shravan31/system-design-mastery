# Progress dashboard

Update this file once a week. Use [x] when a deliverable is genuinely complete.

## Overall

- [ ] Weeks 01–04: Foundations
- [ ] Weeks 05–08: Distributed systems
- [ ] Weeks 09–12: Classic HLD
- [ ] Weeks 13–16: LLD
- [ ] Weeks 17–20: Advanced HLD
- [ ] Weeks 21–24: Interview simulation

## Weekly status

| Week | Topic | Status | Evidence / commit |
|---:|---|---|---|
| 01 | Requirements and capacity estimation | Complete | [Week 01 materials](weeks/week-01/README.md) — Lessons 01–08, assessment, design deliverable, and weekly review completed |
| 02 | Request path and edge components | In progress | [Week 02 tracker](weeks/week-02/README.md) — Lessons 01–05 documented and formally assessed (8/10, 9/10, 8.5/10, 8.5/10, 9.2/10; all READY WITH REVISION). End-to-end request-path deliverable and weekly review remain pending. |
| 03 | Data stores and database scaling | Not started | |
| 04 | Caching and rate limiting | Not started | |
| 05 | Consistency, CAP, availability | Not started | |
| 06 | Queues, Kafka, pub/sub | Not started | |
| 07 | Replication, partitioning, hashing | Not started | |
| 08 | Resilience and idempotency | Not started | |
| 09 | Chat application | Not started | |
| 10 | News feed | Not started | |
| 11 | Video platform | Not started | |
| 12 | Ride-hailing | Not started | |
| 13 | OOP and SOLID | Not started | |
| 14 | Design patterns | Not started | |
| 15 | UML, concurrency, thread safety | Not started | |
| 16 | LLD machine coding | Not started | |
| 17 | Transactions, Saga, CQRS | Not started | |
| 18 | Data architecture and consistency | Not started | |
| 19 | Reliability, SLOs, observability | Not started | |
| 20 | Capacity and cost trade-offs | Not started | |
| 21 | HLD mock interviews | Not started | |
| 22 | LLD and timed coding | Not started | |
| 23 | Mixed mock interviews | Not started | |
| 24 | Final revision and portfolio | Not started | |

## Latest weekly review

- Week: 01
- Assessment: Completed; [Lesson 08 assessment](weeks/week-01/assessments/lesson-08-assessment.md)
- Design deliverable: [URL Shortener Design](weeks/week-01/url-shortener-design.md)
- Review: [Week 01 Learning Review](weeks/week-01/weekly-review.md)
- Readiness: READY WITH REVISION
- Main revision priorities: code-length recalculation with headroom; atomic idempotency; replica lag/read-after-write; failure semantics and DB overload protection.

## Latest lesson assessment

- Week: 02 — Lesson 05 TLS Termination
- Result: 9.2/10 — READY WITH REVISION
- Evidence: [TLS termination assessment and feedback](weeks/week-02/assessments/lesson-05-assessment.md)
- Strengths: TLS termination and certificate management; internal HTTP security risks; two independent TLS connections; backend certificate validation and availability; rolling renewal strategy.
- Refinement: certificate validation verifies the TLS endpoint's identity, not application-request legitimacy; distinguish health checks from TLS validation; automate certificate lifecycle operations.

## Week 02 documentation and assessment status

- [x] Lesson 01 DNS notes documented.
- [x] Lesson 02 Reverse Proxy, Load Balancing & Health Checks notes documented.
- [x] Lesson 03 API Gateway notes documented.
- [x] Week 02 assessments directory and lesson assessment files created.
- [x] Lesson 01 formal assessment completed and feedback recorded.
- [x] Lesson 02 assessment completed and feedback recorded (9/10, READY WITH REVISION).
- [x] Lesson 03 formal assessment completed and feedback recorded (8.5/10, READY WITH REVISION).
- [x] Lesson 04 CDN notes documented and formal assessment completed (8.5/10, READY WITH REVISION).
- [x] Lesson 05 TLS termination notes documented and formal assessment completed (9.2/10, READY WITH REVISION).
- [ ] Week 02 end-to-end URL Shortener request-path deliverable completed.
- [ ] Week 02 weekly review saved and readiness recorded.

**Next step:** Lesson 06 — trace the end-to-end URL Shortener request journey. Week 02 remains in progress until the practical deliverable and weekly review are saved.

## Weekly review log

Copy this block for each week:

- Week:
- Hours spent:
- Concepts I can explain without notes:
- Concepts still unclear:
- Design / code completed:
- Assessment score:
- Biggest mistake:
- Next week's adjustment:
