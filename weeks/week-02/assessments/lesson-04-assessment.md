# Week 02 — Lesson 04: CDN Assessment

**Status:** Complete  
**Result:** 8.5/10 — READY WITH REVISION  
**Lesson notes:** [CDN](../lessons/04-cdn.md)

This assessment was completed conversationally, one question at a time. Original answers and feedback are preserved below.

## Question 1 — Origin unavailable, cached copy available

**Question:** Mumbai origin is unavailable, but the London CDN edge already has a cached copy of the company logo. Can a user still receive it? Why, and under what condition?

**Learner's answer:**

> yes, the user will receive the logo, as the logo changes rarely(in general case), the CDN has a valid logo so it can be served

**Feedback:** Correct. The edge can serve its cached copy without contacting the origin, provided the copy is still available and considered fresh (or the CDN is configured to serve stale content). The important condition is cache validity/freshness, not merely that logos usually change infrequently.

## Question 2 — Logo update and versioned URLs

**Question:** A company updates its logo on the Mumbai origin server. The London CDN edge still has the old logo cached, with 20 days of TTL remaining. What are two ways to ensure users receive the updated logo without waiting for those 20 days?

**Learner's answer:**

> it should use Versioned logos. like logo-v1, logo-v2. likewise if the CDN has v1 cached, after updating the logo, it will request for logo-v2 which is not yet cached by CDN, it will contact origin for v2 logo and later it cache it, without removing logo-v1 because other users might still be using older versions of app.

**Feedback:** Correct explanation of versioned URLs. The new version has a different cache key, so the CDN fetches it from the origin and caches it independently. The old version can remain available for older app versions. The other valid approach is explicit CDN invalidation/purge. Versioned URLs do not delete the old cached object; they make new content available under a new URL.

## Question 3 — CDN vs Redis

**Question:** For a URL Shortener, where would you cache (1) company logos/static images, (2) frequently accessed short-code-to-original-URL mappings, and (3) a user's private profile information?

**Learner's answer:**

> CDN will store 1 because these are static data and can be be shared among shared cache.  
> Redis will store 2 with TTL, because the mappings should be handled at app side.  
> Application will store 3 as it is personal info, we can't risk personal data to stored somewhere else.

**Feedback:** Correct classification. CDN is appropriate for reusable public static assets; Redis can cache hot short-code mappings while the primary database remains the source of truth; private profile data must not be placed in a shared CDN cache. Refinement: personal data is not inherently forbidden from Redis. Redis can be used safely with user-specific keys, access controls, and appropriate cache policies. The key issue is preventing private data from leaking across users or being publicly cached.

## Question 4 — CDN caching for redirects

**Question:** If millions of users request the same short URL, would you introduce CDN caching for the redirect response or continue using Redis? Explain the benefits and the problem if the owner changes the destination.

**Learner's answer:**

> I think CDN can be introduced with shorter TTL(say 5-10 sec), so that if millions of users are asking for same url it can be served immediately.  
> CDN could provide benefits like, shorter network travel time(shorter latency), faster responses. but it also has drawbacks like if the server updates data, it will wait till TTL expires to get fresh data, during this time it will serve stale data. If the owner changes the destination url till the CDN gets this updated destination url, it will continue to serve older destination.

**Feedback:** Correct trade-off analysis. CDN caching may reduce requests reaching the application and reduce latency for popular redirects. If the destination changes, a cached redirect can continue sending users to the old destination until expiry or invalidation. A short TTL reduces the stale-data window but does not guarantee immediate freshness. CDN caching should be introduced based on measured bottlenecks and an acceptable consistency trade-off, not merely because traffic is high.

## Assessment summary

**Score: 8.5/10 — READY WITH REVISION**

**Strengths**
- Understands origin, edge cache, and the condition under which cached content can be served during origin failure.
- Correctly explains versioned URLs and why old versions can coexist with new ones.
- Distinguishes CDN's role for shared static assets from Redis's role for application-level hot data.
- Identifies the latency/origin-load benefit and stale-data risk of caching redirects.

**Refinements to retain**
1. Cache validity/freshness is the condition for serving cached content during origin failure; content type alone does not guarantee it.
2. Versioned URLs create a new cache key; they do not purge the old version.
3. Redis can store private/user-specific data when correctly isolated and protected; avoid shared/public CDN caching for private data.
4. A short TTL limits stale duration but is not an immediate-consistency guarantee.
5. Add CDN caching for redirects only after measuring need and accepting the freshness trade-off.

**Next recall prompt:** Explain in your own words why a versioned asset URL avoids waiting for the old object's TTL, and why a 5-second redirect TTL still cannot promise that every user immediately sees an updated destination.
