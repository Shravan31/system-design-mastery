# Assessment — Lesson 02: Reverse Proxy, Load Balancing & Health Checks

**Status:** Complete  
**Result:** 9/10 — READY WITH REVISION

> The conversational assessment used scenario-based questions adapted to the learner's discussion and recall. The original planned assessment prompts remain useful as follow-up coverage; see the coverage note below.

## Questions and learner answers

### 1. Can a reverse proxy forward every request to one backend? Explain how that differs from load balancing.

**Learner answer**

> Yes it can, and we distinguish LB from reverse Proxy because, LB may have request distribution algorithm configured to it like Round Robin, Weighted Round Robin, Hashed IP, etc. and Load balancer can help us to add and remove the servers based on the traffic, keeps health checks, only sends requests to healthy servers.

**Feedback**

Correct. A reverse proxy can forward to one backend; load balancing adds traffic distribution across backends. One refinement: autoscaling/orchestration generally creates or removes instances. The load balancer updates its backend pool; it does not necessarily perform autoscaling itself. A component can perform both reverse-proxy and load-balancing roles.

### 2. A server has 20% CPU usage but an exhausted database connection pool. Should it receive traffic?

**Learner answer**

> If the LB uses only cpu based monitoring it will send the traffic to all three even if the server A's DB connection pool is exhausted this is a problem. Better we consider readiness check as well to ensure the server will be able to serve the traffic.

**Feedback**

Correct. CPU alone does not establish whether an instance can serve requests. A readiness check should reflect the ability to handle the relevant traffic; the process may be live while not ready for DB-dependent requests.

### 3. All application servers lose access to their shared primary database. What should happen?

**Learner answer**

> we can't just keep sending the requests just because the app servers are healthy, we also need to check other components are up and healthy to serve. In this case if the primary DB is unavailable, Option B seems correct until the replica DB becomes primary.

**Feedback**

Correct. Stop routing normal DB-dependent traffic to unready instances and fail requests in a controlled way (for example, 503 Service Unavailable). The database failover mechanism promotes and verifies the standby; application readiness and traffic should recover when the dependency is usable. The load balancer does not itself promote the replica.

### 4. Should a server automatically be removed because CPU is at 90%, even if health checks pass?

**Learner answer**

> there are some requests which may need higher computational space ie higher CPU, that doesn't mean the server is not capable of handling the requests. The health check decides whether that server is healthy or not. Health checks determines whether that component is able to do the job or not. But monitoring is used to analyse the traffic, how the system is responding in peak time or weak time. And it gives us the performance reports of the system

**Feedback**

Correct. Monitoring reveals trends and potential bottlenecks; health/readiness checks inform eligibility for traffic. High CPU is a warning signal, not automatic proof of unhealthiness. Correlate it with latency, errors, saturation and ability to serve requests.

### 5. Three servers have capacities of 100, 200 and 300 requests/sec. What is wrong with equal Round Robin at 600 requests/sec?

**Learner answer**

> the servers have different capacities, so if we distribute the requests equally that would  
> 1. not be efficient use of the resources  
> 2. total capacity would be 600req/sec. If the incoming traffic is 600 req/sec even if we have enough capacity we won't be able to serve then with Round Robin.  
> We should use weighted Round Robin algorithm in this case.

**Feedback**

Correct. Equal distribution sends 200 requests/sec to each server, overloading the 100 requests/sec server while leaving capacity unused on the 300 requests/sec server. A 1:2:3 weighted split is a sensible starting point, assuming similar request costs and weights reflect sustainable capacity.

### 6. One thousand corporate users share a public IP while the load balancer uses IP Hash. What can happen?

**Learner answer**

> With the IP hash as the 1000 people comes with same IP address, hash function which is getting used in LB IP hash algo will result in same value, so all those traffic will be redirected to the same app server even if we have other servers idle.  
> In this case along with the IP hash we also consider the availability of the servers and the incoming traffic. We don't want to chock the one server.

**Feedback**

Correct. NAT can cause many users to share one source IP and therefore map to the same backend. Alternatives include least connections, weighted distribution, or a more granular affinity key when session stickiness is required. Simply considering availability does not necessarily fix the skew if the hash mapping remains unchanged.

### 7. One server is unhealthy, one has high CPU but passes checks, and two healthy servers have different capacities. How should traffic be handled?

**Learner answer**

> Server:
> 1. A-> will be removed from the pool
> 2. B-> will not be removed just because it is experiencing high CPU usage.
> 3. As D is twice as capacity of C we can use the weighted RR here to distribute the traffic
> 4. Monitoring will play an important role to find out the reasons why B is experiencing high CPU utilisation. And gives us report based on which we can decide whether we need to optimise it or do other naccessary things

**Feedback**

Correct. Exclude the unhealthy server, don't eject a server solely for high CPU if it can still serve acceptably, distribute between the remaining servers according to sustainable capacity, and use monitoring to investigate the CPU trend.

## Feedback and outcome

**Score: 9/10 — READY WITH REVISION**

### Strengths
- Consistently distinguishes process/server health from actual ability to serve traffic.
- Understands that shared dependency failures can make every application instance unready.
- Correctly reasons about capacity-aware distribution and NAT-induced IP Hash skew.
- Separates monitoring/observability from health-check decisions.
- Applies the concepts coherently in a combined scenario rather than relying only on definitions.

### Refinements to carry forward
- Autoscaling creates/removes instances; load balancing generally manages and routes to the eligible backend pool.
- Health checks should not be so sensitive that a brief dependency slowdown ejects many instances and causes cascading failure. Use sensible timeouts, thresholds, consecutive failures/successes, and recovery hysteresis.
- Know what Least Connections measures: the number of active connections, not CPU utilization or total historical requests. It is a useful signal, but not a perfect proxy for work when request costs differ.

## Coverage note

The live assessment was adapted to the learner's progress. Two originally planned details were not directly tested as standalone questions: the definition/trade-offs of Least Connections, and how overly sensitive readiness checks can cause flapping or cascading removal. Carry these forward as brief recall prompts; do not repeat the whole lesson.

## Reflection

The learner independently applied the central lesson: routing decisions should consider whether an instance can serve traffic, not merely whether its process is running or its CPU is low. Capacity-aware distribution and the limits of IP Hash were also explained accurately.

**Next step:** Continue to Lesson 03 — API Gateway. Begin with a short, targeted recall of Least Connections and readiness-check sensitivity, then move forward.