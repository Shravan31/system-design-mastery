# Assessment — Lesson 01: DNS

**Status:** Complete  
**Result:** 8/10 — READY WITH REVISION  
**Format:** Six conversational scenario questions, one at a time.

> Answers below preserve the learner's original wording. Feedback is recorded separately so the learner's work remains distinguishable from corrections.

## Questions and learner answers

### Q1. DNS resolution flow

**Question:** A user enters `https://short.ly/abc123` in a browser. Explain step by step how the browser obtains the IP address for `short.ly`. Include what happens when the DNS answer is already cached and what happens when it isn't.

**Original answer:**

> the browser will look for the address of the server for this url, DNS will help finding that IP address for the short.ly domain. DNS contains mappings of domain and their IP address.
>
> 1. browser will ask DNS for the IP address of short.ly --> DNS will check in it's cache for that domain if cache hit returns the IP address else --> it redirects to recursive DNS servers who handles .ly TLD. --> then the recursive DNS will ask authorative DNS which contains actual official mapping. --> it searches for the short.ly's IP and returns it after caching it.

**Feedback:** Mostly correct. The browser/OS typically asks a recursive resolver. The resolver checks its cache; if it needs to resolve the name, it follows the hierarchy: root nameserver → `.ly` TLD nameserver → authoritative nameserver for `short.ly`. The authoritative server returns the relevant record; the recursive resolver caches it according to TTL and responds. Browser/OS caches may also exist. The TLD server does not itself perform the authoritative lookup; it refers the resolver to the authoritative nameserver. DNS can return multiple records/addresses.

### Q2. TTL and planned IP migration

**Question:** Suppose `short.ly` currently resolves to `192.168.1.10`. Its DNS TTL is 3600 seconds (1 hour). The domain owner changes the IP to `192.168.1.20`, but some users continue reaching the old IP. Why does this happen, and how could the domain owner reduce this problem before a planned IP migration?

**Original answer:**

> this happened because for those users the stale cache provided the older IP which was still having active TTL. To avoid this kind of situations, first reduce the TTL to some shorter time like 5 mins or lesser before doing migration, after that migration can be done by making sure the caches are outdated based on the smaller TTL.

**Feedback:** Correct. Existing cached records retain the TTL value they received when cached. Lowering the authoritative TTL does not retroactively shorten already-cached records. Reduce TTL sufficiently in advance, wait for the previous longer TTL to expire, then change the record. The shorter TTL reduces stale-answer duration but does not guarantee instantaneous global convergence.

### Q3. A versus AAAA records

**Question:** A domain has an A record pointing to an IPv4 address and an AAAA record pointing to an IPv6 address. What is the difference, and why might a domain have both?

**Original answer:**

> a domain may have multiple records for different roles and permissions. ex, Say A is the app server where usual traffic is diverted but the AAAA is the DB port where administrators/maintainers/with special permissions can do their work.

**Feedback:** Partially correct. A domain can have multiple DNS records, but A and AAAA do not distinguish server roles, ports, or permissions. An A record maps a hostname to an IPv4 address; an AAAA record maps it to an IPv6 address. A domain may publish both to support clients/networks using either IP protocol. Separate roles can use different hostnames, and access control is enforced by network/application security—not by A versus AAAA.

### Q4. DNS versus application health

**Question:** If DNS successfully resolves `short.ly` to an IP address but the application server behind that IP is down, will DNS automatically detect the application failure and return a different healthy server IP?

**Original answer:**

> DNS done not, it gives us the public IP address of the reverse proxy(load balancer), It doesn't know whether the app server is healthy or not. it is the job of LB not DNS

**Feedback:** Correct for the architecture discussed. DNS resolution does not inherently prove application health. Here DNS returns the public load-balancer/reverse-proxy IP, and the load balancer uses health checks to decide which backend application instances are eligible. Qualification: specialized DNS failover services can perform health-based DNS responses, but that is an additional capability, not ordinary DNS resolution.

### Q5. Backend health-check lifecycle

**Question:** A load balancer has three application servers A, B and C. B becomes unhealthy and the load balancer detects this through health checks. What should happen to incoming requests? When B becomes healthy again, how should the load balancer handle it?

**Original answer:**

> first the load balancer detects that server B is unhealthy via health checks(suppose 3 consecutive health check failed), then LB will remove B from server pool and it will redirect the requests to the healthy servers(A & C). When server recovers(consecutive 2 health check success), LB will add that to the server pool and it will share the traffic to B as well.

**Feedback:** Correct. After the configured unhealthy threshold, B is marked unhealthy and excluded from new backend selections; traffic goes to A and C. After the configured healthy threshold, B becomes eligible again. The thresholds are configuration choices, not universal defaults. Traffic need not be split equally after recovery; distribution depends on the configured algorithm and weights.

### Q6. DNS migration edge cases

**Question:** During a migration from Load Balancer A (`192.0.2.10`) to Load Balancer B (`192.0.2.20`), the TTL is reduced from one hour to five minutes, the old TTL is allowed to expire, and DNS is updated. A small number of users still reach A. Is this necessarily a DNS failure? What could explain it, and how would you make the migration safer?

**Original answer:**

> some systems behave unexpectedly, cache might not removed. Hence they still go to old LB.
> in such situations, we plan this process well in advance to minimise such scenarios from happening. However these precautions not 100% guarentees 100% expected behaviour all requests migrates new LB.

**Feedback:** Mostly correct. Some resolvers/clients may retain stale DNS answers or cache differently. Also, already-established connections to the old load balancer can remain open: DNS changes affect future name resolutions, not existing TCP connections. A safer migration reduces TTL in advance, waits out the previous TTL, updates DNS, keeps the old load balancer operational during a transition/drain period, monitors traffic to both, and retires the old one only after traffic has sufficiently drained. Design for overlap rather than assuming all clients switch simultaneously.

## Overall feedback

**Directional score: 8/10**  
**Readiness: READY WITH REVISION**

Strengths:
- Understands the high-level DNS resolution and caching model.
- Applies TTL reduction correctly to planned migrations and understands why it must happen in advance.
- Clearly separates DNS resolution from backend health checking.
- Correctly explains the load-balancer unhealthy/healthy threshold lifecycle.
- Reasons pragmatically about imperfect production behaviour and migration safety.

Revision priorities:
1. A versus AAAA: IPv4 versus IPv6, not application roles or permissions.
2. DNS hierarchy: root → TLD → authoritative nameserver; recursive resolver performs the lookup process and caching.
3. Migration edge cases: distinguish stale DNS caches from already-established connections to the old endpoint.
4. Use precise terms: a resolver returns a cached record; it does not necessarily "redirect" the query to a TLD server.

## Reflection and next recall

- **Can explain confidently:** TTL-based migration preparation; DNS versus load-balancer responsibility; backend health-check removal and re-entry.
- **Needs reinforcement:** DNS record families and exact resolver hierarchy.
- **Scenario to revisit in 2–3 days:** Explain why some users may still reach an old load balancer after a DNS change, distinguishing stale DNS answers from existing connections.
- **Next formal assessment:** Week 02 Lesson 02 — Reverse Proxy, Load Balancing & Health Checks.
