# Divisor Sum Sprint: sigma(n) for up to 64-bit inputs, make.fun entry.
import glob
import os
import sys
from math import gcd
from random import Random

# Bases that make Miller-Rabin deterministic below 2**64.
WITNESSES = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]
TINY_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
dice = Random(20261219)


def prime_check(value):
    if value < 2:
        return False
    for small in TINY_PRIMES:
        if value % small == 0:
            return value == small
    odd_part = value - 1
    halvings = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        halvings += 1
    for witness in WITNESSES:
        base = witness % value
        if base == 0:
            continue
        probe = pow(base, odd_part, value)
        if probe in (1, value - 1):
            continue
        for _ in range(halvings - 1):
            probe = probe * probe % value
            if probe == value - 1:
                break
        else:
            return False
    return True


def split_composite(value):
    if value % 2 == 0:
        return 2
    if value % 3 == 0:
        return 3
    while True:
        shift = dice.randrange(1, value)
        tortoise = dice.randrange(value)
        hare = tortoise
        span = 1
        batch_product = 1
        divisor = 1
        while divisor == 1:
            tortoise = hare
            for _ in range(span):
                hare = (hare * hare + shift) % value
            consumed = 0
            while consumed < span and divisor == 1:
                checkpoint = hare
                for _ in range(min(96, span - consumed)):
                    hare = (hare * hare + shift) % value
                    batch_product = batch_product * abs(tortoise - hare) % value
                divisor = gcd(batch_product, value)
                consumed += 96
            span *= 2
        if divisor == value:
            divisor = 1
            while divisor == 1:
                checkpoint = (checkpoint * checkpoint + shift) % value
                divisor = gcd(abs(tortoise - checkpoint), value)
        if divisor != value:
            return divisor


def collect_prime_factors(value, bucket):
    if value == 1:
        return
    if prime_check(value):
        bucket.append(value)
        return
    piece = split_composite(value)
    collect_prime_factors(piece, bucket)
    collect_prime_factors(value // piece, bucket)


def sigma(value):
    if value == 1:
        return 1
    factors = []
    rest = value
    for small in TINY_PRIMES:
        if small * small > rest:
            break
        while rest % small == 0:
            factors.append(small)
            rest //= small
    if rest > 1:
        collect_prime_factors(rest, factors)
    factors.sort()
    total = 1
    index = 0
    while index < len(factors):
        prime = factors[index]
        geometric = 1
        power = 1
        while index < len(factors) and factors[index] == prime:
            power *= prime
            geometric += power
            index += 1
        total *= geometric
    return total


def solve(numbers):
    memo = {}
    answers = []
    for number in numbers:
        if number not in memo:
            memo[number] = sigma(number)
        answers.append(str(memo[number]))
    return "\n".join(answers) + "\n"


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        tokens = list(map(int, open(inputs[0], "rb").read().split()))
        numbers = tokens[1:1 + tokens[0]] if tokens else []
        os.makedirs("/output", exist_ok=True)
        out_name = os.path.basename(inputs[0])[:-3] + ".out"
        with open(os.path.join("/output", out_name), "w") as handle:
            handle.write(solve(numbers))
    else:
        tokens = list(map(int, sys.stdin.buffer.read().split()))
        if tokens:
            sys.stdout.write(solve(tokens[1:1 + tokens[0]]))


if __name__ == "__main__":
    main()
