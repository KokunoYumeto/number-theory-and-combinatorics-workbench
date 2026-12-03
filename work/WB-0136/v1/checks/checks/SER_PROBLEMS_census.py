"""Enumerate and check all canonical union-closed families on at most six points."""
import hashlib
import json
import math
import subprocess
import tempfile
import urllib.request
from pathlib import Path

URL = 'https://cs.uwaterloo.ca/journals/JIS/VOL21/Brinkmann/ucs.c'
DIGEST = '3dc7d20a123a55a817ecf20c9a89371ae4a0bfb709d073a0ea1e606de568a4e3'

def divide(p, q):
    r = list(p)
    for i in range(len(p)-len(q), -1, -1):
        lead = r[i+len(q)-1]
        for j in range(len(q)-1):
            r[i+j] -= lead*q[j]
    if any(r[:len(q)-1]):
        return None
    return tuple(r[len(q)-1:])

# Products of cyclotomic factors of degree at most six exhaust the monic
# integer polynomials of degree at most six with roots on the circle.
def unit_polynomials():
    factors = {}
    for d in range(1, 73):
        poly = (-1,) + (0,)*(d-1) + (1,)
        for k in range(1, d):
            if d % k == 0:
                poly = divide(poly, factors[k])
                assert poly is not None
        factors[d] = poly
    products = {(1,)}
    for q in list(factors.values())[1:]:
        if len(q) > 7:
            continue
        queue = list(products)
        while queue:
            p = queue.pop()
            if len(p)+len(q)-2 > 6:
                continue
            r = [0]*(len(p)+len(q)-1)
            for i,a in enumerate(p):
                for j,b in enumerate(q):
                    r[i+j] += a*b
            if tuple(r) not in products:
                products.add(tuple(r))
                queue.append(tuple(r))
    return products

def main():
    from sympy import Poly, ZZ, symbols
    z = symbols("z")
    all_factors = set()
    circles = unit_polynomials()
    assert (1,1,1) in circles and (1,2,1,2,1) not in circles
    adapter = Path(__file__).resolve().with_name('SER_PROBLEMS_census.c')
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        with urllib.request.urlopen(URL,timeout=90) as response:
            source = response.read()
        assert hashlib.sha256(source).hexdigest() == DIGEST
        source = source.decode()
        for old,new in [('for (i=0; i<256; i++)','for (i=0; i<(1U<<n); i++)'),
                        ('int minimal(level)','int minimal(int level)')]:
            assert source.count(old) == 1
            source = source.replace(old,new)
        (tmp/'generator.c').write_text(source)
        for code,executable in [(tmp/'generator.c','generator'),(adapter,'check')]:
            subprocess.run(['cc','-std=gnu11','-O3','-mpopcnt',str(code),'-o',str(tmp/executable)],check=True)
        rows=[]
        for n in range(1,7):
            with subprocess.Popen([tmp/'generator',str(n),'wb'],stdout=subprocess.PIPE) as producer:
                output = subprocess.check_output([tmp/'check',str(n)],stdin=producer.stdout,text=True)
                producer.stdout.close()
                assert producer.wait() == 0
            histogram = {}
            for line in output.splitlines():
                key, total = map(int,line.split())
                coeff = []
                for k in range(1,n):
                    key, value = divmod(key, math.comb(n,k)+1)
                    coeff.append(value)
                assert key == 0
                for empty in (0,1):
                    p = (empty,*coeff,1)
                    if sum(p) >= 2: histogram[p] = total
            count = sum(histogram.values())
            signs = [0,0,0]
            disc=unit=0
            for p,mult in histogram.items():
                poly = Poly.from_list(list(reversed(p)), z, domain=ZZ)
                _, factors = poly.factor_list()
                for factor, exponent in factors:
                    assert exponent >= 1
                    all_factors.add(tuple(factor.all_coeffs()))
                balanced = sum((2*k-n)*j for k,j in enumerate(p))
                signs[1+(balanced>0)-(balanced<0)] += mult
                first = next(i for i,c in enumerate(p) if c)
                if p[first:] in circles:
                    disc += mult
                    unit += mult*(first==0)
            row = dict(n=n, families=count, profiles=len(histogram), in_disc=disc, on_circle=unit, balance=signs)
            rows.append(row)
            print(json.dumps(row),flush=True)
        assert [r['families'] for r in rows] == [1,5,27,329,28959,216562363]
        assert sum(r['families'] for r in rows)==216591684
        print('Distinct monic irreducible factors:', len(all_factors))
        assert len(all_factors)==21234
        assert rows[-1]['in_disc']==36897 and rows[-1]['balance']==[14589,14160,216533614]

if __name__ == '__main__':
    main()
