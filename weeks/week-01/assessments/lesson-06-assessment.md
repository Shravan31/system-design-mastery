# Lesson 06 — Short Code Generation Assessment

## Scenario

Design short-code generation for a URL shortener expected to create 100 million URLs over its lifetime.

## Learner's decisions

| Question | Learner's answer |
|---|---|
| Initial generation approach with multiple application servers | Sequential IDs converted to Base62, because uniqueness is easier to guarantee through a database sequence |
| Choice when unpredictability becomes a requirement | Random Base62, because sequential codes are easier to guess |
| What determines code length? | Number of URLs expected over the lifetime; larger volume requires a larger code space to reduce duplicate probability |
| Acceptable lifetime collision probability | 0.1% as an initial target |
| Maximum retries | 3 attempts initially |
| What to do if collision/retry behaviour increases | Investigate behaviour and root cause before taking action |

## Evaluation and feedback

**Overall: Strong conceptual reasoning.**

The learner:
- Compared two valid generation strategies and changed the choice when the requirements changed.
- Recognized that random generation can collide.
- Understood that lifetime volume and code-space size influence collision probability.
- Asked for the operational requirements needed to make a defensible choice.
- Selected initial collision and retry targets and proposed monitoring before changing them.

### Important refinements

1. A code space with 56.8 billion possibilities does not mean 56.8 billion random codes can be generated without collisions. The birthday effect makes collisions likely much earlier.
2. The 0.1% target refers to the probability of at least one collision across the full lifetime generated set. It is different from the probability that an individual insertion collides.
3. A unique database constraint guarantees that duplicate short codes are not stored, while retries let the application recover from a collision.
4. Three retries are an initial policy, not a universal rule. Monitor duplicate-key conflicts and retry counts.
5. Randomness and unpredictability are not interchangeable. Use a cryptographically secure random generator if guess resistance matters.
6. Random codes are not authorization; sensitive destinations need independent access controls.

## Calculation for the chosen assumptions

Using the birthday approximation:

`P ≈ 1 - e^(-n(n-1)/(2N))`

For `n = 100,000,000` and `N = 62^L`:

- 10 characters: approximately 0.594% probability of at least one collision.
- 11 characters: approximately 0.0096% probability of at least one collision.

Therefore, 11 characters is the shortest option among these that meets the selected <0.1% target.

## Assessment outcome

**Lesson 06 concepts understood.** Continue to Lesson 07 after the learner is comfortable with the distinction between lifetime collision probability, per-insert collision probability, retries, and unpredictability.
