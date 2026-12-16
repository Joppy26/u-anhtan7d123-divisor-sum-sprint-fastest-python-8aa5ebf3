# Divisor Sum Sprint: Fastest Python

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Joppy26/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Joppy26/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Entry for the make.fun competition
[Divisor Sum Sprint: Fastest Python](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3).

Given up to 128 integers X (2 <= X <= 2^62 - 1), print sigma(X), the sum of
all positive divisors of X, one exact integer per line. The fastest fully
correct Python entry wins.

## Algorithm

- Trial division by all primes below 1000 strips small factors first.
- A deterministic Miller-Rabin test with the known 7-base set (valid for
  every n < 2^64) recognises large primes, including strong pseudoprimes
  and Carmichael numbers that fool weaker tests.
- Remaining composites are split with Pollard rho using Brent cycle
  search and batched gcd. Polynomials are tried in a fixed deterministic
  order, so a failed run (gcd == n) retries with the next constant instead
  of depending on randomness; perfect squares are split via `isqrt`.
- With the prime factorisation X = prod p^e, sigma(X) is the product of
  the geometric sums (p^(e+1) - 1) / (p - 1), in exact Python integers.
- Results are cached per distinct X within a run.

Standard library only, no network.

## How to run

Grading mode reads the only file in `/input` (`<id>.in`) and writes
`/output/<id>.out`:

```sh
python3 -P -s main.py
```

For local testing, when `/input` does not exist or is empty, the program
reads stdin and writes stdout instead. Input is N on the first line,
followed by N integers, one per line:

```sh
printf '3\n2\n12\n999999937\n' | python3 -P -s main.py
# 3
# 28
# 999999938
```

## Competition

https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3
