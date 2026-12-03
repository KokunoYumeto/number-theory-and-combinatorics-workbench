"""Check the dense-divisor proof from its definitions on the small signed examples.
Each sign specifies the integer test sum(1/p) + sign/n. Run with Python 3.10+.
"""
from math import isqrt

def least_factors(limit):
    factor = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factor[p] == p:
            for n in range(p*p, limit + 1, p):
                if factor[n] == n:
                    factor[n] = p
    return factor

def squarefree_primes(n, table):
    primes = []
    while n > 1:
        p = table[n]
        n //= p
        if n % p == 0:
            return []
        primes.append(p)
    return primes

def divisors(primes):
    values = [1]
    for p in primes:
        values += [p*d for d in values]
    return sorted(values)

def is_dense(primes, ratio):
    values = divisors(primes)
    return all(b <= ratio*a for a,b in zip(values, values[1:]))

def check(limit=300000):
    table = least_factors(limit)
    found = {-1: [], 1: []}
    checked = 0
    for n in range(4, limit+1):
        primes = squarefree_primes(n, table)
        if len(primes) < 2:
            continue
        reciprocal_numerator = sum(n//p for p in primes)
        for sign in (-1,1):
            exact = (reciprocal_numerator + sign) % n == 0
            crt = all((n//p + sign) % p == 0 for p in primes)
            assert exact == crt
            if exact:
                found[sign].append(n)
                for j in range(1,len(primes)+1):
                    assert is_dense(primes[:j],len(primes)+(sign==1))
                    checked+=1
    assert found[-1] == [30,858,1722,66198]
    assert found[1] == [6,42,1806,47058]
    assert not is_dense([5,11,107],3)
    assert sum(30//p for p in (2,3,5))-1 == 30
    assert 29%4 != 0  # 15|30 but lambda(15)=4 does not divide 30-1.
    print("limit",limit,"weak Giuga composites",found[-1])
    print("positive sign composites",found[1])
    print("prime prefixes with verified dense divisors",checked)
    print("false controls: arbitrary 3-prime sets need not be 3-dense; lambda(15) does not divide 29")
if __name__ == "__main__":
    check()
