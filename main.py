import os
import sys
from math import gcd, isqrt


def _small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


_SMALL = _small_primes()

# Deterministic Miller-Rabin bases, valid for all n < 2**64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    """Pollard rho with Brent cycle search and batched gcd.

    Polynomial constants and starting values are tried in a fixed
    deterministic order, so a failure (gcd == n) simply moves on to
    the next polynomial instead of depending on randomness.
    """
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    batch = 128
    c = 1
    while True:
        y = c + 1
        r = 1
        g = 1
        ys = y
        x = y
        while g == 1 and r <= 262144:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                take = batch if batch < r - k else r - k
                for _ in range(take):
                    y = (y * y + c) % n
                    # A zero diff must stay in the product: it makes
                    # gcd(q, n) == n, which is the signal to backtrack
                    # and retry with the next polynomial. Skipping it
                    # would spin forever on a fixed point mod n.
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k += batch
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n and g != 1:
            return g
        c += 1


def _factor_into(n, counts):
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if _is_prime(m):
            counts[m] = counts.get(m, 0) + 1
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append(root)
            stack.append(root)
            continue
        d = _rho(m)
        stack.append(d)
        stack.append(m // d)


def sigma(x):
    counts = {}
    m = x
    for p in _SMALL:
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            counts[p] = e
            if m == 1:
                break
    if m > 1:
        if _is_prime(m):
            counts[m] = counts.get(m, 0) + 1
        else:
            _factor_into(m, counts)
    result = 1
    for p, e in counts.items():
        # (p**(e+1) - 1) // (p - 1), computed as a geometric sum.
        term = 1
        power = 1
        for _ in range(e):
            power *= p
            term += power
        result *= term
    return result


# The cache is the quiet workhorse here: repeated values in one batch skip factoring entirely, so the sprint cost tracks distinct inputs, not line count.
def solve(data):
    nums = data.split()
    if not nums:
        return b""
    n = int(nums[0])
    cache = {}
    out = []
    for tok in nums[1:1 + n]:
        x = int(tok)
        value = cache.get(x)
        if value is None:
            value = sigma(x)
            cache[x] = value
        out.append(str(value))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = "/input"
    name = None
    if os.path.isdir(in_dir):
        for entry in sorted(os.listdir(in_dir)):
            if os.path.isfile(os.path.join(in_dir, entry)):
                name = entry
                break
    if name is not None:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "wb") as fh:
            fh.write(solve(data))
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
