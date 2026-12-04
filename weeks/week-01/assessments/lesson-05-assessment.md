# Lesson 05 Assessment — Database Basics & Schema

## Learner answers and feedback

### 1. Why must the short code be unique?
**Learner's answer:** The short code is the only thing used to map to the correct destination. If it is not unique, multiple URLs could map to the same token, creating ambiguity.

**Feedback:** Correct. Each short code must identify exactly one mapping. A database unique constraint enforces this invariant.

### 2. What happens if two servers insert the same generated code concurrently?
**Learner's answer:** The database checks whether the key already exists and throws an exception if two records have the same key, causing an integrity problem.

**Feedback:** Correct core idea. More precisely, the unique constraint enforces uniqueness atomically during insertion; a separate application-side check-then-insert is not sufficient under concurrency. One insert succeeds and the other receives a unique-constraint violation.

### 3. How should the application handle collisions?
**Learner's answer:** Set a maximum number of attempts, for example three. If a generator bug keeps producing existing codes, unlimited retries could loop forever; a limit helps reveal the actual problem.

**Feedback:** Strong answer. Use bounded retries, log/monitor repeated collisions, return a controlled failure after the limit, and never overwrite an existing mapping. Three is an illustrative initial limit, not universal.

### 4. What additional field records when a short URL was created?
**Learner's answer:** A created_at column containing the timestamp when the short code was created.

**Feedback:** Correct. Prefer consistent UTC-aware timestamp handling; in PostgreSQL, TIMESTAMPTZ is generally appropriate for an actual point in time.

### 5. Should the system retain every URL forever?
**Learner's answer:** No. Track something like last_used and remove records unused beyond a threshold to free storage.

**Feedback:** Good retention idea. Deleting inactive links can break previously shared URLs, and updating last_used on every redirect adds write load. Expiration is a product policy; activity tracking can be batched, sampled, asynchronous, or approximate.

### 6. Should SQL be replaced by NoSQL simply because the table reaches 100 million records?
**Learner's answer:** No. Data size is similar in principle; first evaluate whether another database provides benefits that improve performance and availability.

**Feedback:** Correct reasoning. Record count alone is not a migration criterion. Evaluate query patterns, performance, availability, scaling, data model, operations, and cost.

### 7. What should be done when redirects become slow?
**Learner's answer:** Investigate the root cause first. If the database is not the bottleneck, focus on the actual bottleneck rather than switching databases directly.

**Feedback:** Correct. Diagnose before changing technology.

### 8. Which columns should be indexed?
**Learner's answer:** Index short_code because redirects search by it; index created_at for date-range retrieval. The learner also explained that indexing unused columns wastes storage and adds write work.

**Feedback:** Correct. PostgreSQL's UNIQUE constraint on short_code already creates a unique index. A created_at index is reasonable if date-range queries are frequent and selective, but should be validated against actual query plans and write/storage costs.

### 9. How does the database store rows, and does it sort by creation time automatically?
**Learner's question:** The learner asked whether records are physically stored sorted by created_at. We clarified that PostgreSQL does not promise table rows will be physically stored or returned in that order. Without ORDER BY, result order is not guaranteed. Without a suitable index, a sequential scan may inspect the table; a B-tree index can help locate a selective date range.

**Feedback:** Good foundational question. Physical row order and query result order are separate concepts. Use ORDER BY when result order matters.

### 10. Why is an index useful when only 1% of 100 million rows match?
**Learner's answer:** An index is better because only 1% match, so there is no need to scan the complete table.

**Feedback:** Correct intuition. A selective index can avoid examining most rows, although the database still traverses the index and fetches matching rows. The planner may choose a different plan depending on statistics and row-fetch costs.

## Assessment summary
The learner demonstrated sound conceptual reasoning across schema constraints, concurrent writes, retries, retention trade-offs, database selection, bottleneck diagnosis, and indexing.

**Status:** Lesson concepts covered. No numeric score assigned; this was a guided conversational assessment rather than a standardized scored test.

## Revision points
- The database unique constraint—not a separate pre-insert check—is the final concurrency-safe uniqueness guard.
- Distinguish a product expiration policy from the implementation cost of activity tracking.
- Indexes have read benefits and write/storage costs.
- Use EXPLAIN ANALYZE later to validate index decisions rather than assuming an index is always used.
