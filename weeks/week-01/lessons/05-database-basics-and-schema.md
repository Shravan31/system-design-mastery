# Lesson 05 — Database Basics & Schema

## Learning objectives
- Understand tables, rows, columns, primary keys, and unique constraints.
- Design a simple URL mapping table.
- Explain concurrent insert collisions and bounded retries.
- Understand timestamps, retention, SQL vs NoSQL, and index trade-offs.

## 1. Database fundamentals
A database provides persistent, organized storage. Our URL shortener needs a mapping from each short code to exactly one destination.

| short_code | original_url |
|---|---|
| abc123 | https://google.com |
| xyz789 | https://youtube.com |

A table contains rows (records) and columns (attributes). A primary key uniquely identifies a row. A unique constraint prevents duplicate values in a column or column combination.

An internal id and a public short_code have different purposes: id identifies the database row; short_code is the lookup key exposed in the short URL.

## 2. Initial schema

```sql
CREATE TABLE urls (
    id BIGINT PRIMARY KEY,
    short_code VARCHAR(10) UNIQUE NOT NULL,
    original_url TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The short_code must be unique because it identifies exactly one destination. If two destinations shared one code, a redirect request would be ambiguous.

## 3. Concurrent inserts and retries
Suppose two application servers independently generate abc123:
- Server A attempts abc123 → google.com.
- Server B attempts abc123 → youtube.com.
- The unique constraint allows one insert and rejects the other with a uniqueness violation.

The database is the final authority on uniqueness. A separate application-side check-then-insert is unsafe under concurrency: both servers could check before either insert commits.

The losing request must not overwrite the existing mapping. It can generate another candidate and retry. Use a bounded retry policy rather than retrying forever. Three attempts was our illustrative initial proposal. After the limit, stop, return a controlled error, log diagnostic details, and monitor collision rates. Never overwrite an existing mapping.

**Key principle:** The application generates a candidate key; the database enforces uniqueness.

## 4. Timestamps
created_at records when a mapping was created. A database default can populate it automatically. Store timestamps consistently, normally using UTC-aware handling. In PostgreSQL, TIMESTAMPTZ is generally appropriate for an actual point in time.

## 5. Retention and last-used tracking
The learner proposed tracking last_used and deleting URLs inactive beyond a threshold. This can reduce retained data, but it is a product policy: deleting a mapping can break a link someone previously shared. Expiration rules should be explicit and communicated.

Updating last_used on every redirect creates extra writes, especially for popular links. Alternatives to investigate later include sampled activity, batching, asynchronous event tracking, or approximate activity tracking. These may make activity data delayed or approximate.

Distinguish persistent database storage (disk) from RAM. Deleting rows does not necessarily return allocated physical disk space immediately.

## 6. SQL vs NoSQL
Relational databases such as PostgreSQL and MySQL store structured data in tables and support constraints and relationships. Document databases such as MongoDB store document-shaped records. NoSQL is not “structure-free”; systems differ in data models and consistency characteristics.

The learner correctly reasoned that 100 million records alone is not a reason to migrate away from SQL. Data model, query patterns, performance, availability, scaling needs, operational complexity, and cost should drive the decision.

For our simple URL mapping, PostgreSQL is a reasonable initial choice. A slow system does not automatically mean the database engine is wrong: investigate the actual bottleneck first.

## 7. Indexes and query patterns
An index is a separate data structure that helps locate rows without necessarily scanning the entire table. PostgreSQL commonly uses B-tree indexes. Think of a textbook index: it helps locate relevant pages rather than reading every page.

Redirect lookup:

```sql
SELECT original_url
FROM urls
WHERE short_code = 'abc123';
```

The UNIQUE constraint on short_code automatically creates a unique index in PostgreSQL. Do not create a duplicate index manually.

If administrators frequently query URLs created in a date range:

```sql
SELECT *
FROM urls
WHERE created_at >= CURRENT_TIMESTAMP - INTERVAL '7 days';
```

an index on created_at may help, especially when only a small fraction of rows match:

```sql
CREATE INDEX idx_urls_created_at
ON urls(created_at);
```

**Index benefits:** faster lookups/filtering for suitable query patterns; can help with ordering when the query aligns with the index.

**Index costs:** additional disk space, extra work on inserts/updates/deletes, and maintenance overhead.

Do not index every column automatically. Indexes should be justified by real query patterns and measured performance. An index is not guaranteed to make every query faster: if most rows match, a sequential scan may be cheaper. The query planner chooses a plan based on statistics and estimated costs.

A useful later investigation tool is PostgreSQL's EXPLAIN ANALYZE, which shows how a query actually executes.

## 8. Current schema proposal

```sql
CREATE TABLE urls (
    id BIGINT PRIMARY KEY,
    short_code VARCHAR(10) UNIQUE NOT NULL,
    original_url TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- UNIQUE already creates the short_code index.
-- Add this only if date-range queries justify it.
CREATE INDEX idx_urls_created_at
ON urls(created_at);
```

This is a starting design, not a claim that every workload needs both indexes. Validate against actual queries and workload.

## Learner's key reasoning captured
- Short-code uniqueness prevents ambiguous destination mappings.
- A database unique constraint protects against concurrent duplicate inserts.
- Retry attempts should be bounded to avoid infinite loops and expose systemic generator problems.
- created_at records creation time; UTC-consistent timestamp handling avoids timezone ambiguity.
- Expiration can control retention, but may break old shared links and should be a product decision.
- Updating last_used on every redirect may add unnecessary write load.
- Database choice should be driven by requirements and measured bottlenecks, not record count alone.
- Index only columns used by important query patterns; indexes consume storage and add write/maintenance cost.
- A selective date-range query (e.g. 1% of rows match) is a candidate for an index, subject to query-plan validation.

## Terminology
- **Learn now:** table, row, column, primary key, unique constraint, index, sequential scan, retry, data integrity.
- **Know for now:** race condition, query planner, B-tree, retention policy.
- **Coming later:** transaction isolation, locking, partitioning, sharding, detailed index internals, asynchronous event pipelines.

## Next lesson
Lesson 06 — Short Code Generation: generating compact codes, reasoning about collisions, and choosing an approach that works as the system grows.
