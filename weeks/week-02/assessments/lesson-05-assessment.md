# Week 02 — Lesson 05 Assessment: TLS Termination

**Result: 9.2/10 — READY WITH REVISION**

The learner completed five scenario-based questions. The scores below are qualitative coaching scores, not a precise measurement.

## Question 1 — Public certificate renewal

**Scenario:** One load balancer terminates browser HTTPS for five application servers. The public-facing certificate is expiring. What needs to happen, and why is this easier than configuring TLS independently on all five app servers?

**Learner's answer:**

> As this architecture consists of centralised managing of the TSL termination at the load-balancer, we can make the renew changes at just Load balancer, we don't need to make any other changes.

**Evaluation: 10/10 — Correct.**

The public-facing certificate is managed at the LB, so renewal/replacement is done there rather than independently on all five application servers. In an HA deployment, the renewed certificate must also reach every relevant LB instance.

## Question 2 — Compromised machine inside the private network

**Scenario:** Browser-to-LB uses HTTPS, but LB-to-app-server uses HTTP. An attacker compromises another machine inside the private network. What risks arise, and what would you recommend?

**Learner's answer:**

> the only private network doesn't give us 100% security. If attacker manages to compromise any system that is just a entry for him in our system, using that system attacker can compromise more systems. this introduces data security problems. 
> He can also monitor the requests, can read the auth tokens and can tamper the data, even can read the sensitive data.

**Evaluation: 9/10 — Strong.**

Correctly identified that a private network is not automatically trusted, and described lateral movement, traffic observation, token exposure, sensitive-data disclosure, and tampering.

Recommended controls: backend TLS with certificate validation where required, network segmentation, access controls, and continued application-level authentication/authorization. TLS protects traffic in transit; it does not make a compromised endpoint safe.

## Question 3 — Expired backend certificate

**Scenario:** Four backend certificates are valid and one has expired. What should the LB do when connecting to the server with the expired certificate?

**Learner's answer:**

> It will reject the request as the certificate is expired. It no longer can verify whether the incoming request is geniune request or not.

**Evaluation: 9/10 — Correct choice, minor terminology refinement.**

The LB should reject the TLS connection because it cannot validate the server's identity under normal certificate-validation rules. More precisely, certificate validation here checks the **server's identity**, not whether the incoming client request is genuine.

Do not bypass validation or silently fall back to HTTP.

## Question 4 — Availability with one failed backend

**Scenario:** Four of five application servers have valid certificates. Should the entire service become unavailable?

**Learner's answer:**

> We have 4 servers with valid certificates so LB should redirect the requests to healthy(health checks) servers with valid certificates. We don't have to stop our app just because one of servers cetificate got expired, we can still serve with other 4.

**Evaluation: 10/10 — Correct.**

The LB should stop routing to the backend whose TLS validation fails and continue using the four healthy backends. Note that health checks alone may not detect TLS validation failures; backend TLS validation also needs to influence backend eligibility.

## Question 5 — Manual certificate renewal

**Scenario:** Five application servers have internal TLS certificates renewed manually, server by server. What problems can this cause, and how could the process improve?

**Learner's answer:**

> As we are having more than one server and the renewed process is manual, there is a chance of missing any server. This process will reduce the capacity of the system as server under renewal process won't serve anymore. Reduced availability. 
> So, we can introduce new server which is having the renewed certificate configured and then we remove the server with expired one. we need to keep track of the certification expiration which we probably have.

**Evaluation: 9/10 — Strong operational reasoning.**

Correctly identified missed renewals, reduced serving capacity during maintenance, availability risk, and the need to track expiry. Adding a replacement before removing the old server is a valid rolling-replacement approach.

Further improvement: automate renewal and secure distribution, alert before expiry, validate the new certificate, and reload services safely. Replacing the server for every renewal is not normally necessary.

## Overall feedback

**Overall: 9.2/10 — READY WITH REVISION**

### Strengths
- Strong understanding of TLS termination and independent TLS connections.
- Correct reasoning about confidentiality and integrity risks on internal HTTP.
- Good connection between certificate validation and backend availability.
- Practical operational thinking about rolling replacement and certificate expiry.

### Revision priorities
1. Be precise about what certificate validation proves: in this scenario the LB validates the backend server's identity.
2. Remember that backend health checks and TLS certificate validation are related but distinct signals.
3. Prefer automated certificate renewal/distribution over routinely replacing servers.

### Readiness

Ready to proceed to Lesson 06. No need to study cryptographic internals before progressing.
