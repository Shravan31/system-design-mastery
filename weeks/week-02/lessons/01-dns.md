# Lesson 01 — DNS (Domain Name System)

## Learning objectives
- Explain why DNS is needed and how a domain resolves to an IP address.
- Distinguish browser/OS caching from recursive DNS resolution.
- Explain the roles of root, TLD, and authoritative DNS servers at a high level.
- Explain TTL and why lowering it before a planned migration can reduce stale-cache duration.
- Place DNS resolution in the broader request journey.

## 1. Why DNS exists
Computers route network traffic using IP addresses, while people prefer memorable domain names. DNS translates a domain name (for example, `short.ly`) into address records that clients can use to connect to the destination.

DNS is a distributed, hierarchical naming system—not one central server containing every domain.

## 2. High-level resolution flow
A simplified lookup may follow this sequence:

```mermaid
flowchart TD
    B[Browser requests short.ly] --> C{Cached answer available?}
    C -->|Yes| IP[Use cached IP]
    C -->|No| R[Recursive DNS resolver]
    R --> ROOT[Root DNS]
    ROOT --> TLD[TLD DNS, e.g. .ly]
    TLD --> AUTH[Authoritative DNS for short.ly]
    AUTH --> R
    R --> B
    B --> IP
```

The browser or operating system may already have a cached answer. If not, the configured recursive resolver obtains the answer, typically using cached information where possible and querying the DNS hierarchy as needed.

Roles:
- **Recursive resolver:** performs resolution on behalf of the client and can cache answers.
- **Root servers:** direct the resolver toward the relevant top-level domain (TLD) servers.
- **TLD servers:** direct the resolver toward the domain's authoritative DNS servers.
- **Authoritative DNS:** provides the DNS records for the domain.

This is a conceptual flow. Real lookups may be answered from caches at several levels and do not necessarily contact every layer each time.

## 3. DNS records and the result
For this lesson, the key idea is that DNS returns records such as an IPv4 address (A) or IPv6 address (AAAA). The client then uses the resulting address to establish a connection.

DNS does not normally return the web page or execute application logic. It helps the client discover where to send network traffic.

## 4. TTL and caching
A DNS record's TTL (time to live) tells caching resolvers how long they may retain that answer before it should be refreshed.

Example:
- A domain currently points to IP A.
- Its TTL is 1 hour.
- The owner changes the record to IP B.
- Resolvers that cached IP A may continue using it until their cached TTL expires.
- Lowering the TTL ahead of a planned migration can reduce how long old answers remain cached after the change.

Important: lowering the TTL shortly before changing a record does not instantly invalidate answers that were already cached under the previous, longer TTL. Plan ahead for the old TTL to expire.

## 5. DNS in the request journey
A simplified HTTPS request journey:
1. The client resolves the domain to an IP address (unless a usable cached answer exists).
2. The client establishes a transport connection to the destination (for example, TCP for HTTP/1.1 or HTTP/2; QUIC over UDP for HTTP/3).
3. For HTTPS, TLS security is established as appropriate for the protocol.
4. The client sends the HTTP request.
5. The edge/reverse proxy/load balancer routes it toward the application.

DNS resolution happens before the client can connect to the selected destination, but DNS itself does not perform the HTTP request.

## 6. What DNS does not guarantee
- DNS does not guarantee that the destination application is healthy.
- A valid DNS answer does not mean the server will accept connections.
- DNS caching means a record change may not be visible everywhere immediately.
- DNS is not the same as a load balancer, although DNS can be used as one layer of traffic steering.

## 7. Key takeaways
1. DNS maps domain names to records such as IP addresses.
2. DNS is hierarchical and distributed.
3. Cached answers can avoid a full lookup.
4. TTL controls how long cached answers may be reused.
5. Lowering TTL before a migration can reduce stale-answer duration, but it must be done sufficiently early.
6. DNS resolution is distinct from connecting to the server and sending an HTTP request.

## 8. My understanding
Explain in your own words:
- How a browser gets an IP for a domain.
- What happens when the answer is cached.
- Why TTL matters during an IP migration.
- What DNS does not tell us about application health.

## 9. Resources
- [Cloudflare Learning — What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/)
- [Cloudflare Learning — What is DNS TTL?](https://www.cloudflare.com/learning/dns/dns-ttl/)
- Read the sections explaining recursive resolvers, authoritative nameservers, and TTL. Skip DNSSEC and advanced record types for now.
