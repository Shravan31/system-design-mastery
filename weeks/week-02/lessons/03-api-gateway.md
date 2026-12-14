# Lesson 03 — API Gateway

## Learning objectives

By the end of this lesson, be able to:
- Explain why an API Gateway is useful in a multi-service architecture.
- Distinguish API Gateway responsibilities from backend business logic.
- Explain how an API Gateway relates to reverse proxies and load balancers.
- Reason about gateway high availability, overload, and dependency failures.
- Decide when a gateway adds value and when it adds unnecessary complexity.

## 1. Why an API Gateway?

When an application has multiple backend services, clients could communicate with each service directly. This makes clients responsible for knowing service endpoints, handling multiple API contracts, and potentially repeating cross-cutting concerns.

An API Gateway provides a common API entry point. It can route requests to the appropriate backend and centralize selected API-level concerns, such as:
- Authentication at the external API boundary.
- Rate limiting and request validation.
- Routing and API version handling.
- Logging and observability.
- Response aggregation where appropriate.
- TLS termination at the edge, depending on deployment.

The gateway is not automatically responsible for every concern, and the exact feature set depends on its implementation.

## 2. Gateway versus business logic

Running example: `POST /v1/url/create`.

1. The client sends the request to the API Gateway.
2. The gateway can authenticate the caller, apply rate limits, and route the request.
3. The URL Service validates the destination URL, generates a unique short code, and persists the mapping.
4. The URL Service returns its response through the gateway.

**Ownership rule:** the URL Service owns short-code generation and persistence. The gateway handles API-level concerns and request routing; it should not absorb the URL Service's domain logic.

## 3. Relationship to reverse proxies and load balancers

These concepts overlap; they are not necessarily separate physical appliances.

- A reverse proxy receives requests and forwards them to backend systems. It may route to one backend or distribute traffic, depending on its configuration.
- A load balancer distributes traffic across a set of eligible backend instances.
- An API Gateway is an API-aware entry point, commonly implemented using reverse-proxy capabilities and often including API-management features.

A gateway can distribute requests across instances of a backend service. If it already provides the required routing and load-balancing behaviour, a separate internal load balancer is not automatically needed.

A dedicated internal load balancer or service-discovery layer may still be useful when backend balancing is managed independently, shared by multiple callers, or requires capabilities the gateway does not provide.

## 4. High availability and avoiding a gateway SPOF

A single gateway instance can become a single point of failure: clients may lose access to otherwise healthy backend services if that instance fails.

A common design uses multiple gateway instances behind a highly available entry point/load-balancing layer. Health checks remove unhealthy gateway instances from rotation. The entry point itself must also be highly available; otherwise, the SPOF has merely moved one layer outward.

Monitor load and capacity. If Gateway A is becoming overloaded while Gateway B has spare capacity, shift some traffic before A fails. This assumes B can handle the additional traffic and both instances can serve the same request types.

## 5. Failure handling and security

If the authentication service is unavailable, the gateway cannot verify identities for protected endpoints. It should fail closed: reject requests that require authentication rather than silently allowing them.

A `503 Service Unavailable` is generally suitable when the authentication dependency is unavailable. A `401 Unauthorized` would normally imply that authentication was attempted and the caller's credentials were invalid or absent.

Do not unnecessarily block public endpoints that do not require authentication.

Centralizing authentication at the gateway can reduce duplicated external authentication work, but it does not mean backend services should blindly trust all traffic. Services may still need authorization checks and service-to-service authentication, especially in zero-trust or defence-in-depth designs.

## 6. When is a gateway justified?

A small monolithic application with one backend service and a few endpoints may not benefit from an API Gateway. It can add another network hop, operational overhead, configuration, monitoring needs, and a potential bottleneck without solving a meaningful problem.

A gateway may become useful when multiple services, clients, API policies, or independently managed backend endpoints create a real need for a common API entry point.

Do not introduce microservices or a gateway solely because traffic has increased. A monolith can scale horizontally. Choose service boundaries and gateway infrastructure when independent deployment, scaling, ownership, security, or API-management needs justify the added complexity.

## 7. Direct client-to-service communication: trade-offs

If clients communicate directly with many services:
- Clients become coupled to multiple service APIs and endpoint conventions.
- Client code must manage more network interactions, errors, and service changes.
- Backend endpoint changes can affect clients unless hidden by stable DNS/service discovery or another abstraction.
- Cross-cutting concerns may be implemented repeatedly across services and clients.

A gateway can shield clients from backend location and implementation changes and centralize selected policies. It does not eliminate all backend security responsibilities or remove the need for service discovery internally.

## Key takeaways

1. The gateway is an API-aware entry point, not the owner of domain business logic.
2. API Gateway, reverse proxy, and load balancer are overlapping logical roles; they need not be separate boxes.
3. Multiple gateway instances and a highly available entry point reduce the risk of a gateway SPOF.
4. Fail closed for protected endpoints when authentication cannot be verified.
5. A small monolith may not need a gateway. Add one when it solves a real architectural problem.

## Reference

- Microsoft Azure Architecture Center — [Gateway pattern](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway). Read for the gateway's role in a microservices architecture; focus on the pattern and trade-offs rather than provider-specific implementation details.
