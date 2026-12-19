# make.fun bounty: u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3
import sys
from math import gcd
from random import Random

# Deterministic Miller-Rabin bases for < 2^64
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
rng = Random(1234567)

def is_prime(n):
    if n < 2: return False
    for p in SMALL:
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in BASES:
        if a % n == 0: continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    while True:
        c = rng.randrange(1, n)
        f = lambda x: (x * x + c) % n
        x = rng.randrange(n); y = x; d = 1
        # Brent's cycle detection with batched gcd
        r = 1; q = 1; m = 128
        while d == 1:
            x = y
            for _ in range(r): y = f(y)
            k = 0
            while k < r and d == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = f(y); q = q * abs(x - y) % n
                d = gcd(q, n); k += m
            r <<= 1
        if d == n:
            d = 1
            while d == 1:
                ys = f(ys); d = gcd(abs(x - ys), n)
        if d != n:
            return d

def factor(n, out):
    if n == 1: return
    if is_prime(n): out.append(n); return
    d = pollard(n)
    factor(d, out); factor(n // d, out)

def divisor_sum(n):
    if n == 1: return 1
    fac = []
    m = n
    for p in SMALL:
        if p * p > m: break
        while m % p == 0:
            fac.append(p); m //= p
    if m > 1: factor(m, fac)
    fac.sort()
    result = 1; i = 0
    while i < len(fac):
        j = i; term = 1; power = 1
        while j < len(fac) and fac[j] == fac[i]:
            power *= fac[i]; term += power; j += 1
        result *= term; i = j
    return result

def main():
    import os, glob
    inp = sorted(glob.glob("/input/*.in"))
    if inp:
        data = list(map(int, open(inp[0],"rb").read().split()))
    else:
        data = list(map(int, sys.stdin.buffer.read().split()))
    if not data: return
    nums = data[1:1 + data[0]]
    cache = {}
    out = []
    for x in nums:
        v = cache.get(x)
        if v is None:
            v = divisor_sum(x); cache[x] = v
        out.append(str(v))
    text = "\n".join(out) + "\n"
    if inp:
        os.makedirs("/output", exist_ok=True)
        name = os.path.basename(inp[0])[:-3] + ".out"
        open(os.path.join("/output", name), "w").write(text)
    else:
        sys.stdout.write(text)

if __name__ == "__main__":
    main()
