# Week 02 — Lesson 05: TLS Termination

## Goal

Understand what TLS protects, where TLS termination happens in a URL Shortener architecture, why a load balancer may terminate the public TLS connection, and when a second TLS connection is needed for backend traffic.

Keep this lesson at the request-flow and operational level. TLS cryptographic internals are intentionally deferred.

## 1. What TLS provides

HTTPS is HTTP carried over TLS. TLS provides three important protections:

- **Confidentiality:** encrypts traffic so an observer cannot readily read its contents.
- **Integrity:** detects unauthorized modification of traffic in transit.
- **Authentication:** allows the client to verify the server's identity through certificate validation.

In our URL Shortener, the request may contain a short code and an authorization token. Sending it over HTTPS protects the request while it travels across the network.

## 2. TLS termination at the load balancer

A common deployment terminates the browser's TLS connection at the load balancer (LB):

```mermaid
flowchart TD
    B[Browser] -->|HTTPS| LB[Load Balancer<br/>TLS termination and decryption]
    LB -->|HTTP in this example| AS[Application Server]
```

The browser establishes a TLS connection with the LB. The LB presents the public-facing certificate, validates/handles the TLS session, and decrypts the HTTP request. The original TLS connection ends at the LB. The application server receives the decrypted HTTP request in this example because no backend TLS has been configured.

### Why centralize public-facing TLS at the LB?

The public certificate and its private key can be managed at the LB layer rather than independently on every application server. With five application servers, certificate renewal or replacement for the public-facing connection can be performed at the LB rather than repeating the configuration on all five app servers.

In a highly available deployment with multiple LB instances, the updated certificate still needs to be distributed to all relevant LB instances. Centralized management does not mean there is necessarily only one physical LB.

**Trade-off:** TLS termination at the LB simplifies public certificate operations and keeps application servers focused on application work, but it does not by itself encrypt traffic from the LB to the application servers.

## 3. The risk of internal HTTP

A private network is not automatically a fully trusted network. If an attacker compromises a machine inside it, that machine may provide a foothold to observe or interfere with internal traffic, depending on network access and controls.

HTTP traffic between the LB and app server can expose:

- **Confidentiality:** an attacker able to observe traffic may read sensitive request/response data.
- **Credentials:** authorization tokens or other secrets in requests may be exposed.
- **Integrity:** an attacker able to interfere with traffic may attempt to modify requests or responses.

Network segmentation and access controls reduce exposure, but they do not provide the same in-transit protection as TLS.

## 4. TLS re-encryption: two independent connections

If backend traffic also needs encryption, the LB can terminate the browser-facing TLS connection and establish a separate TLS connection to the application server. This is commonly called TLS re-encryption.

```mermaid
flowchart TD
    B[Browser] -->|HTTPS — TLS connection 1| LB[Load Balancer]
    LB -->|Decrypts request| P[LB processes HTTP request]
    P -->|New HTTPS — TLS connection 2| AS[Application Server]
    AS -->|Decrypts request| APP[Application logic]
```

There are **two independent TLS connections**, not one continuous browser-to-application-server TLS connection:

1. Browser → LB: connection 1 terminates at the LB.
2. LB → application server: connection 2 starts at the LB and terminates at the application server.

The LB acts as a TLS server toward the browser and as a TLS client toward the application server. The LB can see the decrypted request while processing it between the two connections.

### Operational trade-off

Backend TLS adds configuration, certificate lifecycle management, validation, and some processing overhead. The application servers (or their TLS endpoint) need certificates or another supported endpoint-authentication arrangement. Internal certificates can be managed through automation, so renewal does not have to mean manually replacing every server.

TLS should be selected according to the threat model, sensitivity of traffic, network boundaries, and security requirements. Do not assume private-network placement alone makes HTTP safe.

## 5. Certificate validation and backend availability

When the LB connects to an application server over TLS, it should validate the server certificate. If the certificate is expired or otherwise invalid, normal validation fails and the LB should reject that TLS connection rather than silently accept it or downgrade to HTTP.

If one of five application servers has an expired certificate while the other four are healthy and valid, the LB should stop sending traffic to the failing backend and continue using the four healthy servers. The whole application does not need to become unavailable because one backend failed. Health checks and backend TLS validation both matter; a basic process health check alone may not detect every TLS validation problem.

## 6. Certificate lifecycle operations

Manual, server-by-server renewal can lead to missed servers, inconsistent configuration, human error, and reduced capacity if servers are taken out of rotation during maintenance.

Useful operational practices include:

- Monitor certificate expiry and alert well before expiration.
- Automate certificate renewal and secure distribution where possible.
- Validate the renewed certificate and reload the service safely.
- Use rolling renewal or replacement: add/renew and validate capacity before removing old capacity.
- Keep invalid or expired backend certificates out of service; do not bypass validation to restore traffic.

Replacing a server with a new one is a possible rolling-replacement strategy, but it is usually unnecessary for every renewal if certificate renewal and deployment can be automated.

## Key distinctions

| Topic | Meaning |
|---|---|
| TLS termination | The TLS connection ends at an endpoint that decrypts the traffic. |
| Public-facing certificate | Used for the browser-to-LB TLS connection; managed at the LB in this design. |
| Backend TLS | A separate TLS connection between LB and application server. |
| TLS re-encryption | LB decrypts the first connection and encrypts traffic into a second TLS connection. |
| Certificate validation failure | Reject that TLS connection; do not silently downgrade to HTTP. |
| Private network | A network boundary, not a guarantee that every internal machine or connection is trustworthy. |

## Learn now / Know for now / Coming later

- **Learn now:** TLS protections, termination point, public certificate management at the LB, internal HTTP risks, two-connection re-encryption, certificate validation, and backend availability.
- **Know for now:** Internal certificates can be renewed and distributed automatically; rolling renewal/replacement helps preserve capacity.
- **Coming later:** TLS handshake internals, cipher suites, mutual TLS design in depth, service meshes, and detailed certificate-authority infrastructure.

## Focused reference

[Cloudflare — What is TLS?](https://www.cloudflare.com/learning/ssl/what-is-tls/)

Focus on the purpose of encryption, authentication, and integrity. Objective: explain what TLS protects without studying cryptographic algorithms. Estimated time: 5–10 minutes.

## Lesson checkpoint

The learner correctly explained that:
- the LB decrypts the browser's HTTPS request and ends that first TLS connection;
- public certificate renewal is centralized at the LB rather than repeated on all app servers;
- internal HTTP can expose traffic to a compromised machine on the private network;
- TLS re-encryption creates two independent TLS connections;
- an expired backend certificate should fail validation, and traffic should continue through other healthy backends;
- certificate renewal should be monitored and preferably automated, with rolling renewal/replacement as an option.

Lesson discussion complete. Formal assessment is recorded separately.
