# Week 02 — Lesson 03: API Gateway Assessment

**Result:** 8.5/10  
**Readiness:** READY WITH REVISION  
**Assessment type:** Conversational, scenario-based  
**Status:** Complete

## Assessment summary

The learner demonstrated strong architectural reasoning across gateway high availability, service isolation, idempotency, backend security, and latency diagnosis. The strongest answers considered failure propagation and avoided treating the API Gateway as the solution to every problem.

The main refinement is to move from identifying plausible causes to verifying them with metrics and traces before choosing a mitigation.

## Questions, original answers, and feedback

### Question 1 — Gateway high availability

**Scenario:** The single API Gateway instance crashes while backend services and databases remain healthy. How should the architecture prevent this single point of failure?

**Learner's original answer:**

> currently API gateway is a SPOF, we turn it into highly available API gateway which can redirect the requests to perticular currosponding service. To make it highly available we can add Load-balancer with its back-up. We don't want to add another SPOF to remove one.

**Feedback:**

- Correctly identified the Gateway as a single point of failure.
- Proposed multiple Gateway instances behind a load-balancing layer.
- Strong second-order reasoning: the load-balancing layer must also be highly available. A backup alone is not sufficient unless failover and traffic switching are reliable. A managed HA service or redundant load-balancer instances can address this.
- The request path should distribute traffic across healthy Gateway instances, which then route to the appropriate backend service.

**Assessment:** Strong.

### Question 2 — Isolated service overload

**Scenario:** Analytics is slow due to database overload, while URL and Redirect services remain healthy. What should the Gateway do, and what should be investigated?

**Learner's original answer:**

> 1. No, if it is facing overload, passing more requests will make it worse.
> 2. No, being separate services, it should not affect unless they share the DB connection pool and there are no available connections.
> 3. We can scale up the analytics server so the incoming traffic can be shared and the overload can be reduced.

**Feedback:**

- Correctly reasoned that continuously forwarding traffic to an overloaded service can worsen the problem.
- Correctly noted that separate services provide some isolation, but shared resources such as database connections, CPU, memory, brokers, and network capacity can still create coupling.
- Scaling Analytics application instances may help if application capacity is the bottleneck. If its database is overloaded, more application instances may increase database pressure.
- Other options include timeouts, circuit breakers, controlled rejection/deferment, and asynchronous queues where appropriate.
- The Gateway needs meaningful signals and policies to distinguish an overloaded service from a healthy one; a simple health check alone may not capture every overload condition.

**Assessment:** Strong, with a scaling-diagnosis refinement.

### Question 3 — Retries and idempotency

**Scenario:** A create request may have succeeded even though its response was lost. The client retries several times. How can the system prevent duplicate creation?

**Learner's original answer:**

> API gateway should be able to perform health checks of the services. If any of the service is unreachable we should reject the request with 503 service unavailable status even if the client is authenticated. If the first request is succeeded, it should be cached with idempotency key which is sent by the user with request, so if he send same request multiple times we can respond with cached response.

**Feedback:**

- Correctly chose 503 Service Unavailable when the required URL Service is unavailable; authentication does not make an unavailable dependency usable.
- Correctly identified the idempotency key as the way to recognize retries of the same logical operation.
- Important refinement: don't rely only on a Gateway's local cache. Store idempotency state durably and share it across instances, commonly using a database or suitably configured Redis.
- Scope the key to the caller/client and operation as appropriate. Store or verify a request fingerprint so the same key with a different payload is rejected rather than returning an unrelated result.
- Enforce idempotency atomically to handle concurrent retries. Timeouts and circuit breakers complement health checks because a dependency can pass a health check and fail during an actual request.

**Assessment:** Strong.

### Question 4 — Backend security boundaries

**Scenario:** A developer suggests that backend services can trust all requests because the Gateway authenticates users. Is that safe?

**Learner's original answer:**

> this will create data security problems. The services which requires authentication or the service is access by only autherized personel it should have security check within.
>
> 1. Without service security, they could access the service data. they can manipulate the data via service.
> 2. In micro-service architecture, this is the core thing. So they can get access to the other services as well to manipulate the data.
> 3. bigger data security issue.

**Feedback:**

- Correctly identified the risk of direct backend access bypassing the Gateway.
- Correctly recognised that internal service calls also need security boundaries; being inside a private network does not automatically make a caller trustworthy.
- Important distinction: authentication establishes who the caller is; authorization establishes what that caller may do. An authenticated user must not automatically be allowed to access another user's resources.
- Use network restrictions/private networking as defence in depth, service identities and service-to-service authentication (for example mTLS) where appropriate, and authorization checks at the service/resource boundary.
- Gateway authentication can centralize external identity handling, but it does not eliminate backend authorization or service-to-service security.

**Assessment:** Strong, with terminology and enforcement-boundary refinements.

### Question 5 — Latency diagnosis and scaling

**Scenario:** Gateway and services are healthy, CPU/memory and database metrics look normal, but users report high latency. A developer proposes adding Gateway instances. What should be investigated?

**Learner's original answer:**

> No, First we will check if any service is performing complex tasks so taking longer latency. ThenCheck

**Follow-up prompt:** If the Gateway spends 20 ms processing a request but the URL Service takes 800 ms to respond, would adding Gateway instances solve the problem?

**Learner's original answer:**

> No, It won't solve the problem because the problem is in URL service or DB connection pool down the line.

**Feedback:**

- Correctly rejected scaling the Gateway without evidence that it is the bottleneck.
- Correctly began by investigating service-level latency and, in the follow-up, identified the URL Service or a downstream dependency such as its database connection pool as likely places to investigate.
- The 20 ms Gateway / 800 ms URL Service example makes the bottleneck distinction clear: more Gateway instances do not reduce time spent inside the URL Service or waiting on its dependencies.
- Further investigation should use distributed tracing and per-hop latency metrics to inspect service processing, network time, external dependencies, queueing, worker/connection-pool waits, and Gateway policy overhead.
- Do not assume the database is responsible just because the URL Service is slow; measure the individual spans and resource wait times first.

**Assessment:** Correct core reasoning; initial answer was incomplete but the follow-up demonstrated the key principle.

## Overall evaluation

### Strengths

- Thinks about high availability beyond the first component being fixed; explicitly noticed the risk of introducing another SPOF.
- Understands that separate services can still be coupled through shared infrastructure.
- Applied idempotency to a realistic ambiguous-outcome retry scenario.
- Recognises that Gateway authentication does not make backend services inherently safe.
- Avoids scaling a component that is not demonstrated to be the bottleneck.

### Refinements to carry forward

1. **Resilience controls:** Distinguish health/readiness checks, timeouts, circuit breakers, and overload rejection. They solve related but different problems.
2. **Scaling diagnosis:** Establish whether the bottleneck is application compute, database capacity, connection pools, queues, or an external dependency before scaling.
3. **Security vocabulary:** Explicitly separate authentication, authorization, and service identity; enforce authorization at the resource/service boundary.
4. **Observability:** Use distributed tracing and per-service/per-dependency latency metrics to locate the slow span instead of guessing.

## Readiness decision

**READY WITH REVISION**

The learner can reason about the main responsibilities and trade-offs of an API Gateway and apply them to unfamiliar scenarios. The remaining gaps are refinements, not blockers to moving to the next lesson. Revisit them briefly when resilience, observability, and security topics appear later; do not repeat the API Gateway lesson.

## Next step

Proceed to **Week 02 — Lesson 04: CDN**. Keep the Week 02 end-to-end request-path deliverable and weekly review pending until they are completed.
