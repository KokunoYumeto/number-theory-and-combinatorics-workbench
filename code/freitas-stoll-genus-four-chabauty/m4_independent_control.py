#!/usr/bin/env python3
"""Independent controls of the M4 analytic and Kummer implications.

The Newton sums are explicit supplied inputs from the separate exact
Cantor certificate. This program does not claim to reimplement Cantor
arithmetic or the published rank upper bound.
"""
import hashlib
import json
import sys
from pathlib import Path

import sympy as sp

x, t = sp.symbols("x t")
f = (30*x**9+75*x**8-360*x**7-300*x**6+756*x**5+330*x**4
     -360*x**3-60*x**2+30*x+3)
u = x**4-2*x**2+sp.Rational(1, 5)
h = x**5+sp.Rational(5, 2)*x**4-10*x**3-5*x**2+5*x+sp.Rational(1, 2)
assert sp.expand(f-30*u*h) == 0
assert sp.Poly(u, x).is_irreducible and sp.Poly(h, x).is_irreducible


def modq(q, modulus):
    a, b = sp.Rational(q).as_numer_denom()
    return int(a) % modulus * pow(int(b) % modulus, -1, modulus) % modulus


S = [0, 77, 55, 88, 0, 0, 0, 0]
normalized = sp.expand(f.subs(x, 1+t)/144-1)
inverse = 0
power = sp.Integer(1)
for k in range(7):
    inverse += sp.binomial(sp.Rational(-1, 2), k) * power
    power = sp.Poly(sp.expand(power*normalized), t)
    power = sum(power.nth(n)*t**n for n in range(7))
inverse = sp.Poly(sp.expand(inverse), t)
inverse = sum(inverse.nth(n)*t**n for n in range(7))
correct, incorrect, primitive_coefficients = [], [], []
for j in range(4):
    differential = sp.Poly(sp.expand(-(1+t)**j * inverse/24), t)
    primitive = [sp.Rational(differential.nth(n-1), n) for n in range(1, 8)]
    primitive_coefficients.append([str(c) for c in primitive])
    correct.append(sum(modq(primitive[n-1], 121)*S[n]
                       for n in range(1, 8)) % 121)
    bad = sum(sp.Rational(inverse.coeff(t, n-1), 24*n)*t**n
              for n in range(1, 8)) * t**j
    incorrect.append(sum(modq(sp.expand(bad).coeff(t, n), 121)*S[n]
                         for n in range(1, 8)) % 121)
assert correct == [77, 44, 77, 55], correct
assert incorrect == [44, 11, 44, 0], incorrect
primitive_log = [(v//11) % 11 for v in correct]
old_forms = [[-3, 1, 0, 0], [-1, 0, 1, 0], [0, 0, 0, 1]]
new_forms = [[1, 1, 0, 0], [-1, 0, 1, 0], [4, 0, 0, 1]]
pair = lambda rows: [sum(a*b for a, b in zip(row, primitive_log)) % 11
                     for row in rows]
assert pair(old_forms) == [5, 0, 5]
assert pair(new_forms) == [0, 0, 0]

factors = [x+5, x*x+4, x*x+5, x*x+5*x+2, x*x-2*x+5]
factorization = sp.Poly(sp.expand(f-30*sp.prod(factors)), x)
assert all(int(c) % 11 == 0 for c in factorization.all_coeffs())
assert all(sp.Poly(q, x, modulus=11).is_irreducible for q in factors)
assert sp.gcd(sp.Poly(f, x, modulus=11),
              sp.Poly(sp.diff(f, x), x, modulus=11)).degree() == 0


def character(q):
    value = pow(modq(q, 11), 5, 11)
    assert value in [1, 10]
    return 1 if value == 1 else -1


def element_characters(poly):
    answer = []
    for q in factors:
        degree = sp.degree(q, x)
        columns = [
            sp.Poly(sp.rem(poly*x**j, q, x), x)
            for j in range(degree)
        ]
        matrix = sp.Matrix([
            [column.nth(i) for column in columns] for i in range(degree)
        ])
        answer.append(character(matrix.det()))
    return answer


T = element_characters(u-30*h)
P = element_characters(30*(1-x))
assert T == [1, 1, 1, -1, -1]
assert P == [1, 1, -1, -1, 1]
classes = {
    tuple([1]*5), tuple(T), tuple(P),
    tuple(a*b for a, b in zip(T, P)),
}
assert len(classes) == 4
table = []
allowed = []
for a in range(11):
    value = int(f.subs(x, a)) % 11
    ys = [b for b in range(11) if b*b % 11 == value]
    if not ys:
        continue
    if value:
        chars = [
            character(30**sp.degree(q, x)*q.subs(x, a))
            for q in factors
        ]
    else:
        chars = []
        for q in factors:
            if int(q.subs(x, a)) % 11:
                chars.append(character(30**sp.degree(q, x)*q.subs(x, a)))
            else:
                assert sp.degree(q, x) == 1
                chars.append(character(30*sp.diff(f, x).subs(x, a)))
    accepted = tuple(chars) in classes
    if accepted:
        allowed.extend([[a, b] for b in ys])
    table.append({"x": a, "ys": ys, "characters": chars,
                  "in_four_class_span": accepted})
assert allowed == [[1, 1], [1, 10]], allowed

output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("M4_proof_controls.json")
result = {
    "event": "fresh independent computation of analytic and finite-field implications",
    "scope": "Newton sums supplied by separate exact Cantor certificate; no rank replay",
    "primitive_coefficients_degrees_1_to_7": primitive_coefficients,
    "correct_log_mod121": correct,
    "wrong_source_functional_mod121": incorrect,
    "primitive_log_mod11": primitive_log,
    "source_form_pairings_mod11": pair(old_forms),
    "correct_form_pairings_mod11": pair(new_forms),
    "torsion_characters": T,
    "point_characters": P,
    "four_classes": [list(q) for q in sorted(classes)],
    "finite_point_table": table,
    "allowed_finite_points": allowed,
    "infinity_allowed": True,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"result": "PASS", "output": str(output),
                  "sha256": hashlib.sha256(output.read_bytes()).hexdigest()}))
