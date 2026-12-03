"""Integer certificate for the two size bounds. Python 3, no dependencies.
The arc augmentation order and tie-breaking have no bearing on validity.
All public functions below also accept small inputs for independent controls.
"""
from collections import deque
from math import gcd, isqrt, prod
import json


def primes_below(cut):
    sieve = bytearray([1]) * cut
    sieve[:2] = b'\0\0'
    for p in range(2, isqrt(cut) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((cut - 1 - p*p)//p + 1)
    return [p for p in range(cut) if sieve[p]]


def conflict_data(primes, prefix, lower, cut, reference_cut):
    vertices = [p for p in primes if lower <= p < cut
                and all((p-1) % q for q in prefix)]
    index = {p: i for i, p in enumerate(vertices)}
    blocked, reference, edges = set(), set(), []
    for i, p in enumerate(vertices):
        take = p < reference_cut and p not in blocked
        if take:
            reference.add(p)
        for q in range(2*p + 1, cut, 2*p):
            if q in index:
                edges.append((i, index[q]))
                if take:
                    blocked.add(q)
    return vertices, edges, reference


def twice_upper(weights, edges):
    """Bound twice the maximum independent weight by any feasible flow."""
    weights = [max(0, w) for w in weights]
    n = len(weights)
    source, sink = 2*n, 2*n+1
    adj = [[] for _ in range(2*n+2)]
    target, capacity = [], []

    def add(i, j, cap):
        k = len(target)
        target.extend((j, i))
        capacity.extend((cap, 0))
        adj[i].append(k)
        adj[j].append(k+1)

    for i, w in enumerate(weights):
        add(source, i, w)
        add(n+i, sink, w)
    mass = sum(weights)
    for i, j in edges:
        add(i, n+j, mass)
        add(j, n+i, mass)
    total = 0
    while True:
        level = [-1] * len(adj)
        level[source] = 0
        queue = deque([source])
        while queue:
            i = queue.popleft()
            if i == sink:
                break
            for arc in adj[i]:
                j = target[arc]
                if capacity[arc] > 0 and level[j] < 0:
                    level[j] = level[i] + 1
                    queue.append(j)
        if level[sink] < 0:
            break
        cursor = [0] * len(adj)

        def push(i, available):
            if i == sink:
                return available
            while cursor[i] < len(adj[i]):
                arc = adj[i][cursor[i]]
                j = target[arc]
                if capacity[arc] and level[j] == level[i] + 1:
                    amt = push(j, min(available, capacity[arc]))
                    if amt:
                        capacity[arc] -= amt
                        capacity[arc ^ 1] += amt
                        return amt
                cursor[i] += 1
            return 0

        while (amt := push(source, mass)) > 0:
            total += amt
    # Recompute row and column sums from the transported masses, independently
    # of the log of augmentations. These inequalities alone certify the answer.
    rows, cols = [0]*n, [0]*n
    for k, (i, j) in enumerate(edges):
        f = capacity[4*n + 4*k + 1]
        g = capacity[4*n + 4*k + 3]
        assert min(f, g) >= 0
        rows[i] += f
        cols[j] += f
        rows[j] += g
        cols[i] += g
    assert sum(rows) == sum(cols) == total
    assert all(r <= w and c <= w for r, c, w in zip(rows, cols, weights))
    return 2*mass-total


def product_derivative(primes):
    pairs = [(p, 1) for p in primes]
    while len(pairs) > 1:
        new = []
        for (a, u), (b, v) in zip(pairs[::2], pairs[1::2]):
            new.append((a*b, a*v+b*u))
        if len(pairs) % 2:
            new.append(pairs[-1])
        pairs = new
    return pairs[0]


def exclude_rectangle(modulus, residue, xmax, ymax):
    # Consecutive basis vectors (a,h),(b,k), where first = residue*second mod M.
    a, b, h, k = modulus, residue, 0, 1
    while b > xmax:
        q, rem = divmod(a, b)
        a, b, h, k = b, rem, k, h-q*k
    assert a > xmax and 0 <= b <= xmax
    assert (a-residue*h) % modulus == (b-residue*k) % modulus == 0
    assert abs(a*k-b*h) == modulus and h*k <= 0
    return abs(k) > ymax, [v.bit_length() for v in (a,b,abs(h),abs(k))]


CASES = [([3],5), ([],7), ([5],13), ([5,7],17), ([5,7,13],17)]


def verify(kind, cut, reference_cut, numer, denom, decimal_exponent=0, removed=None):
    Q = 10**15
    E = 256
    primes = primes_below(cut)
    ceiling = lambda p: (Q+p-1)//p
    logweight = lambda p: (p**E).bit_length()-1
    if kind == 'size':
        h = (10**decimal_exponent).bit_length()
        m = 1 + ceiling(cut)//logweight(cut)
        assert ceiling(cut) <= m*logweight(cut)
    else:
        h, m = 0, 0
    def ordinary(p):
        return ceiling(p)-m*logweight(p) if m else ceiling(p)
    results = []
    for prefix, low in CASES:
        v, edges, base = conflict_data(primes, prefix, low, cut, reference_cut)
        constant = sum(map(ordinary,prefix))-Q + E*m*h
        w = list(map(ordinary,v))
        original = twice_upper(w,edges)+2*constant
        entry = dict(prefix=prefix, tail_vertices=len(v), twice_slack=original)
        if original > 0:
            assert prefix == [5,7,13]
            G, g = product_derivative(sorted(set(prefix)|base))
            u = pow(g,-1,G)
            def bound(alpha, beta, charge_additions):
                z = Q*alpha//(cut*beta)
                weights = [wp-z if p in base else wp+charge_additions*z for p,wp in zip(v,w)]
                residual = twice_upper(weights,edges)+2*(constant+z*len(base))
                return (residual-1)//(2*z)
            d = bound(numer,denom,kind=='prime')
            if kind == 'prime':
                rem = bound(*removed,False) if removed else d
                xmax = cut**d
            else:
                rem = d
            # B divides a product of at most rem elements from the baseline tail.
            max_b = prod(sorted(base,reverse=True)[:rem])
            ymax = max_b**2
            if kind == 'size':
                xmax = (10**decimal_exponent)*ymax//G
            passed, basis = exclude_rectangle(G,u,xmax,ymax)
            assert passed
            entry.update(reference_size=len(base)+len(prefix), modulus_bits=G.bit_length(),
                         distance=d, omitted_max=rem, x_bits=xmax.bit_length(),
                         y_bits=ymax.bit_length(), basis_bits=basis, excluded=passed)
        results.append(entry)
    return results


def controls():
    import itertools
    for n in range(1,9):
        edges = [(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%3==1]
        weight = [i%5-1 for i in range(n)]
        true = max(sum(weight[i] for i in range(n) if mask>>i&1)
                   for mask in range(1<<n)
                   if all((mask>>i&1)*(mask>>j&1)==0 for i,j in edges))
        assert 2*true<=twice_upper(weight,edges)
    for M in range(3,48):
        for r in range(1,M):
            for x in range(1,min(6,M)):
                for y in range(1,6):
                    found = any((a-r*b)%M==0 for a,b in itertools.product(range(-x,x+1),range(1,y+1)))
                    passed,_ = exclude_rectangle(M,r,x,y)
                    assert not(passed and found)
    G,g = product_derivative([2,5,7])
    # 30 is a weak Giuga number. Recover its ratio to the reference 70.
    A,B = 3,7
    assert (g*A*B-B**2)%G == 0 and (g*A-B)%G != 0
    assert not exclude_rectangle(G,pow(g,-1,G),A*B,B**2)[0]
    print('controls passed; omitting the extra B fails at n=30, G=70')


if __name__ == '__main__':
    controls()
    for args in [('prime',475000,475000,28,20,0,(30,20)),
                 ('size',420000,315000,4,5,43750)]:
        print(json.dumps(dict(parameters=args, rows=verify(*args)),indent=2))
