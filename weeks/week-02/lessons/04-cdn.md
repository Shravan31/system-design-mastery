# Lesson 04 — Content Delivery Network (CDN)

## Learning objectives

By the end of this lesson, be able to:
- Explain what a CDN is and why geographically distributed edge locations help.
- Distinguish an origin server, CDN edge server, cache hit, and cache miss.
- Identify content that is a good CDN caching candidate.
- Explain TTL, cache invalidation, and versioned URLs at an introductory level.
- Distinguish CDN caching from application-level caching with Redis.
- Reason about the freshness trade-off when caching URL-shortener redirects.

## 1. Why do we need a CDN?

A CDN (Content Delivery Network) is a geographically distributed network of servers that delivers content from locations closer to users.

Without a CDN, users in distant regions may need to fetch every asset from one origin location. This can increase network latency and concentrate traffic on the origin.

A CDN can keep copies of eligible content at edge locations around the world. A nearby edge can serve a cached copy without contacting the origin for every request.

## 2. Origin, edge, cache hit, and cache miss

- **Origin server:** The source that stores or generates the original content (for example, our application or object storage).
- **Edge server / Point of Presence (PoP):** A CDN location that receives user requests and can serve cached content.
- **Cache hit:** The requested object is available and fresh in the edge cache, so the edge serves it.
- **Cache miss:** The object is not available or is no longer fresh, so the CDN fetches it from the origin (subject to its configuration), then may cache it for later requests.

A simplified flow:

```mermaid
flowchart TD
    U[User] --> E[Nearby CDN edge]
    E -->|Cache hit| U
    E -->|Cache miss| O[Origin server]
    O --> E
    E --> U
```

On a cache miss, the origin is contacted. On later requests, a cache hit can reduce origin traffic and delivery latency. A cached object can still expire or be evicted; CDN availability is not a guarantee that every object is always present.

## 3. What should we cache at a CDN?

Good common candidates include:
- Images and logos.
- CSS and JavaScript bundles.
- Fonts.
- Public videos and other static media.

These assets are often identical for many users and can be reused across requests. However, being static or changing infrequently is not the only test: the content must also be safe to share among users.

Personalized responses (for example, a user's private list of recently created short URLs) should not be placed in a shared CDN cache unless a carefully designed private caching mechanism explicitly makes that safe. For ordinary personalized API responses, use suitable response cache headers such as `private` or `no-store`.

## 4. TTL, invalidation, and versioned URLs

A cached object needs a freshness policy.

- **TTL (Time To Live):** How long a cached response can be treated as fresh. When it expires, the CDN may need to revalidate or fetch a fresh copy from the origin.
- **Cache invalidation / purge:** An application or operator asks the CDN to remove a cached object before its TTL expires. Propagation and completion behaviour depend on the CDN provider.
- **Versioned URL:** When content changes, publish it under a new URL (for example, `logo-v1.png` becomes `logo-v2.png`). The new URL is a different cache key, so clients requesting the new version do not reuse the old URL's cached object.

Example strategy for a logo that changes rarely:
1. Cache the current version for a relatively long TTL (for example, 30 days).
2. When the logo changes, publish a new versioned URL.
3. Update the page/application to reference the new URL.
4. Keep the old version available for a transition period if older pages may still reference it.

A short TTL on an asset that almost never changes can create unnecessary revalidation/origin traffic. A longer TTL plus versioned URLs can provide efficient caching while allowing updated content to use a new URL.

## 5. CDN versus Redis in our URL Shortener

Both are caches, but they sit in different places and solve different problems.

| Aspect | CDN | Redis |
|---|---|---|
| Typical location | Geographically distributed edge locations | Near the application/service infrastructure |
| Main purpose | Deliver reusable content close to users | Avoid repeated application/database work for hot data |
| Common examples | Logo, images, CSS, JavaScript, fonts, public media | Short-code-to-destination mappings, sessions, frequently read records |
| Main consumers | Users/clients through the CDN | Application servers |

For our URL Shortener:
- CDN: public logo, images, CSS, and JavaScript assets.
- Redis: frequently requested short-code-to-destination mappings.
- Primary database: permanent URL mappings and source of truth.

Redis does not replace the primary database. It is an optimization; if a mapping is missing from Redis, the application can retrieve it from the database and populate the cache.

## 6. Should we cache URL-shortener redirects at the CDN?

A redirect response is small, so saving response bytes is not the main benefit. CDN caching could still reduce latency and origin request volume for very popular short URLs.

However, caching a redirect introduces a freshness trade-off:
- If the owner changes the destination, an edge may still have the old redirect cached.
- A short TTL limits how long an old response can remain fresh, but does not guarantee immediate consistency.
- Invalidation can remove cached redirects sooner, but it introduces provider-specific operational work and propagation behaviour.
- Browser or intermediary caching must also be considered; CDN policy alone does not control every cache.

For our learning project, the initial recommendation is **do not cache redirect responses at the CDN** because we want destination changes to take effect without adding another shared cache layer. Keep Redis as the application-level cache and invalidate its entry after a successful primary-database update. We can revisit CDN redirect caching if measured traffic and latency justify its complexity and the product accepts the freshness trade-off.

## 7. Cache-Control response headers

An origin can communicate caching policy through HTTP response headers.

Example for a public asset:

```http
Cache-Control: public, max-age=2592000
```

- `public` indicates the response may be stored by shared caches.
- `max-age=2592000` says it can be considered fresh for 2,592,000 seconds (30 days).

Example for personalized sensitive content:

```http
Cache-Control: private, no-store
```

- `private` says shared caches should not store the response.
- `no-store` tells caches not to store it.

The correct directives depend on the data and product requirements. Do not assume every API response should be cached.

## Key takeaways

1. A CDN serves eligible content from geographically distributed edge locations closer to users.
2. A cache hit can avoid an origin request; a miss generally requires fetching from the origin.
3. Shared, reusable static assets are common CDN candidates; personalized data needs careful private-cache handling.
4. TTL controls freshness duration; invalidation requests earlier removal; versioned URLs let clients request a new cache key.
5. CDN and Redis are both caches, but they operate at different layers and commonly cache different kinds of data.
6. CDN caching of redirects can reduce origin load but can serve stale destinations. For our initial URL Shortener design, keep redirect caching out of the CDN.

## Reference

- Cloudflare Learning Center — [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/). Focus: the role of edge locations and origin servers; approximately 10 minutes.
- MDN Web Docs — [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching). Focus: freshness, cache-control directives, and shared versus private caches; approximately 10–15 minutes.
