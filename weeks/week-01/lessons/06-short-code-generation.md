# Lesson 06 — Short Code Generation

## Goal

Choose a short-code generation strategy for the URL shortener, balancing uniqueness, code length, collision handling, scalability, and unpredictability.

## 1. The generation problem

When a user submits a long URL, the service must generate a short code and persist the mapping:

`short_code -> original_url`

The code must be unique. If two different URLs receive the same code, one mapping could overwrite or conflict with another. Our Lesson 05 database design protects this invariant with a unique constraint on `short_code`.

## 2. Base62

Base62 uses 62 characters:

- Digits: `0–9` (10)
- Lowercase letters: `a–z` (26)
- Uppercase letters: `A–Z` (26)

For a fixed length `L`, the number of possible codes is:

`N = 62^L`

Examples:

| Length | Possible combinations |
|---:|---:|
| 6 | 56,800,235,584 (~56.8 billion) |
| 7 | ~3.52 trillion |
| 8 | ~218.3 trillion |
| 9 | ~13.5 quadrillion |
| 10 | ~839 quadrillion |
| 11 | ~52 quintillion |

Base62 is an encoding alphabet. It does not, by itself, make a code random or secure.

## 3. Two common approaches

### A. Sequential ID converted to Base62

The system allocates a unique numeric ID and encodes it as Base62.

**Advantages**
- Uniqueness is straightforward when IDs are allocated correctly.
- No random-code collision retry is normally needed.
- Compact representation of an integer.

**Trade-offs**
- A shared database sequence or another distributed ID allocation strategy is needed.
- A central allocator can become a dependency or bottleneck depending on scale and implementation.
- Sequential codes are predictable and can be enumerated.
- Base62 conversion shortens the representation; it does not hide the sequential pattern.

A database sequence can allocate distinct IDs safely under concurrent requests. The application should rely on the atomic allocator, not an unsafe check-then-increment implementation.

### B. Random Base62 code

Each application server independently generates a random string from the Base62 alphabet.

**Advantages**
- Application servers can generate candidates independently.
- Codes are harder to predict when generated using a cryptographically secure random number generator.
- No central ID allocation call is needed for each candidate.

**Trade-offs**
- Two requests can generate the same candidate.
- The database unique constraint must reject duplicates.
- The application needs bounded retry handling.
- Code length and randomness quality affect collision risk and guessability.

Neither approach is universally best. Requirements determine the choice.

## 4. Collision probability and the birthday effect

Having a large number of possible codes does not mean we can safely generate that many random codes without collisions. Collisions become likely much earlier because every new candidate can match any previously generated code. This is the birthday-paradox effect.

For uniformly random independent choices, the approximate probability of at least one collision after generating `n` codes from a space of `N` codes is:

`P( collision ) ≈ 1 - e^(-n(n-1)/(2N))`

For small probabilities, this is approximately:

`P ≈ n(n-1)/(2N)`

This is the probability of at least one collision across the whole generated set. It is not the probability that one particular insertion collides.

### Example: 100 million lifetime URLs

Assume:
- Lifetime generated codes: `n = 100,000,000`
- Uniform independent random Base62 candidates
- Fixed code length
- Target probability of at least one collision across the lifetime: less than `0.1%`

| Length | Code space | Approx. probability of at least one collision |
|---:|---:|---:|
| 8 | 218.3 trillion | Effectively ~100% |
| 9 | 13.5 quadrillion | ~30.9% |
| 10 | 839 quadrillion | ~0.594% |
| 11 | 52 quintillion | ~0.0096% |

**Decision for this example: 11 characters.** It is the shortest length in this comparison that meets the chosen <0.1% lifetime collision target. Ten characters do not meet it.

These are approximate birthday-bound calculations, not guarantees. They assume a uniform independent generator and count collisions among generated candidates before retry handling.

## 5. Collision handling with the database

The database remains the final authority for uniqueness. Our Lesson 05 `UNIQUE(short_code)` constraint prevents duplicate mappings, including when requests arrive concurrently.

A safe flow:

1. Generate a candidate code.
2. Attempt to insert the mapping.
3. If the insert succeeds, return the short URL.
4. If the insert fails specifically because of the short-code unique constraint, generate a new candidate and retry.
5. Stop after a bounded number of attempts; return a controlled error and record/monitor the event.

Do not use a separate “check whether this code exists, then insert” as the correctness mechanism. Two application servers can both observe that a code is free before either inserts. The atomic unique constraint resolves the race.

### Retry limit

For our initial design, we selected a maximum of **3 attempts**. This is a starting operational limit, not a universal constant.

With 11-character codes and 100 million lifetime codes, the probability that a fresh uniformly random candidate collides near the end of generation is approximately the occupied fraction, around `100M / 62^11`. It is extremely small. Three attempts are therefore a reasonable initial bound under our assumptions.

If retries become frequent, investigate the cause before blindly increasing the retry limit or code length. Check generator quality, traffic assumptions, duplicate-key metrics, implementation bugs, and whether the generator is truly independent/uniform.

## 6. Collision resistance is not the same as unpredictability

These are separate design properties:

- **Collision probability:** How likely are two generated codes to be the same?
- **Unpredictability:** How difficult is it for someone to guess a valid code?

A large code space helps, but unpredictability also depends on how codes are generated. Use a cryptographically secure random number generator when guess resistance matters. Ordinary pseudo-random generation may expose patterns.

Random codes make enumeration harder; they do not provide authorization. If a destination contains sensitive content, enforce authentication/authorization separately. A short URL should not be treated as a substitute for access control.

## 7. Our initial design decision

| Decision | Initial choice | Reason |
|---|---|---|
| Generation strategy | Random Base62 | Independent generation and less predictable codes |
| Expected lifetime URLs | 100 million | Current planning assumption |
| Lifetime collision target | <0.1% | Explicit initial risk tolerance |
| Code length | 11 characters | 10 chars estimates ~0.594%; 11 chars ~0.0096% |
| Database protection | Unique constraint on `short_code` | Correctness under concurrency |
| Retry limit | 3 attempts | Bounded work; collisions expected to be very rare |
| Randomness source | Cryptographically secure generator | Better unpredictability |
| Operational response | Monitor and investigate first | Change design based on evidence |

These are assumptions for the learning design, not permanent production values. Revisit them when expected volume, security needs, latency, or observed behaviour changes.

## 8. Learner's reasoning and feedback

### Learner's original reasoning

- Initially preferred sequential IDs because uniqueness is easier to guarantee and a database can allocate the next sequence value.
- When the requirement changed to make codes difficult to guess, chose random Base62.
- Correctly identified lifetime URL volume as an input to code length and understood that a larger code space reduces collision probability.
- Asked for more context about acceptable collision probability, retry count, and unpredictability before committing to a length.
- Selected a 0.1% lifetime collision target and 3 retries as initial assumptions.
- Chose to investigate observed behaviour and root causes before changing the design.

### Feedback

Strong systems reasoning: the learner changed the design when the requirements changed, asked for missing operational constraints, and treated initial values as assumptions to validate rather than permanent truths.

Key refinement: total code-space size is not the same as safe lifetime capacity. Use the birthday-bound probability to estimate collisions. Also distinguish lifetime probability of at least one collision from the per-insert collision probability that drives retries.

## 9. Key takeaways

- Base62 provides `62^L` possible fixed-length strings.
- Sequential IDs simplify uniqueness but are predictable and need an ID allocation strategy.
- Random Base62 allows independent candidate generation but collisions remain possible.
- The birthday paradox means collisions become likely well before the code space is exhausted.
- A database unique constraint is the correctness guard; retry only on the relevant unique-key conflict.
- Code length, collision tolerance, retry policy, and unpredictability are related but distinct decisions.
- Monitor real behaviour and investigate root causes before changing parameters.
