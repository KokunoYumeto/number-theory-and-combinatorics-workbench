"""Independent numerical audit of the printed integration bounds (binary64). CC0.

Extracts rounded inputs from the typeset source; no prime census or author
calculation module is loaded. This checks the integration stage only.
"""
import math
import re
from collections import defaultdict
from pathlib import Path

tex = (Path(__file__).resolve().parents[1] / 'SER_PROBLEMS_oddperfect.tex').read_text()
families = defaultdict(list)
poly, ap = {}, {}
for line in tex.splitlines():
    bits = [part.strip() for part in line.split(r'\\')[0].split('&')]
    if len(bits) == 6 and bits[0].isdigit() and bits[1].isdigit():
        poly[int(bits[0])] = list(map(float, bits[2:]))
    elif len(bits) == 5 and bits[0] in ['14', '17']:
        ap[int(bits[0]), bits[1]] = [float(x) if x != '--' else 0 for x in bits[2:]]
    elif len(bits) == 9 and (bits[0].startswith('$\\{') or bits[0] == '') and bits[2].isdigit():
        if bits[1]:
            g = float(bits[1])
        families[g].append((int(bits[2]), list(map(float, bits[3:]))))

assert len(poly) == 5 and len(ap) == 9 and len(families) == 6
def ein(x):
    return math.fsum(x**k / (k*math.factorial(k)) for k in range(1, 28))

def check(g, rows):
    power = 14 if len(rows) == 2 and rows[1][0] == 5 else 17
    log_y = power*math.log(10)
    phi = math.prod(l-1 for l,_ in rows)
    a0, d0, _ = ap[power,'all']
    values, denoms = [], []
    for l, (u,v,c,w,h,S) in rows:
        A,D,K = ap[power,str(l)]
        aa, bb, cc, ee = poly[l]
        logp = math.log(l)
        def z(c):
            return ((a0+d0+(l-1)*(A+D))*math.expm1(c)
                    -(a0+(l-1)*A)*c + log_y/l*math.expm1(c*logp/log_y))
        grid = []
        for j in range(1000):
            a = g/u+(g-g/u)*j/1000
            b = g/u+(g-g/u)*(j+1)/1000
            int_exp = math.exp((2-u)*a)*math.expm1((2-u)*(b-a))/(2/u-1)
            grid.append((u*(b-a)+int_exp)/(aa*a*a+bb*a+cc-ee*math.exp(-a/4)))
        Z = z(c)
        Q = c*v/u-2*ein(c)
        d = -v*Z
        low = v*v/d*(math.log(math.expm1(Q+d/(u*g)))-math.log(math.expm1(Q+d/(v*g))))
        kappa = (l-1)/phi
        high = []
        for m, vv, c, nodes in [(300,v,c,1),(1000,w,h,2)]:
            if nodes == 1:
                points = [vv/S+(1-vv/S)*j/m for j in range(m+1)]
            else:
                points = [(vv/S)*(j/m)**2 for j in range(m+1)]
            def moment(x):
                # Original EHP error terms here are below 1e-15 in every case.
                return (1+kappa)*ein(c)+(1-kappa)*ein(c*x)+x*z(c)/g
            moments = [moment(x) for x in points]
            for i in range(m):
                denominator = -math.expm1(-c*vv/u+max(moments[i:i+2]))
                high.append(vv/(g*kappa)*(points[i+1]**kappa-points[i]**kappa)/denominator)
                denoms.append(denominator)
        rest = ((1+math.exp((2-u)*g))*math.exp(-0.5772156649015329)*(l-2)/(l-1)*K
                *((1+v*v/(2*(g*u)**2))*low+(1+1/(2*g*g))*math.fsum(high)))
        values.append(math.fsum(grid)+rest+math.exp((1/u-1)*g)/(1-1/u))
    return math.fsum(values), min(denoms)

for g, rows in families.items():
    value, smallest = check(g, rows)
    print(f'{g:.2f} {value:.12f} {smallest:.12f}')
    assert value < math.log(2) and smallest > .619
control = check(123.,next(iter(families.values())))[0]
assert control > math.log(2)
print(f'123.00 negative {control:.12f}')
