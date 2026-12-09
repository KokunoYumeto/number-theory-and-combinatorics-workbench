#!/usr/bin/env python3
"""Independent exact arithmetic for the Freitas--Stoll M4 correction.

Run: python m4_exact_control.py --output m4_exact_results.json
Dependency: python-flint 0.9.0. All arithmetic is rational or finite-field;
no p-adic floating point, Magma, Sage, or source-paper routine is called.

The Cantor composition below is explicitly implemented. FLINT supplies
polynomial arithmetic, exact division, extended gcd and factorization.
Every composed/reduced Mumford pair is checked against y^2=f(x).
"""

import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path
from fractions import Fraction

import flint
from flint import fmpq, fmpq_poly, nmod_poly

sys.set_int_max_str_digits(0)


F_COEFFS = [3, 30, -60, -360, 330, 756, -300, -360, 75, 30]
QUARTIC = [1, 0, -10, 0, 5]
QUINTIC = [1, 10, -10, -20, 5, 2]


def exact_div(a, b):
    q, r = divmod(a, b)
    assert not r, ("inexact division", a, b, r)
    return q


def monic(a):
    assert a
    return a / a.leading_coefficient()


class Jacobian:
    def __init__(self, coeffs, p=None):
        self.p = p
        self.poly = fmpq_poly if p is None else lambda xs: nmod_poly(xs, p)
        self.f = self.poly(coeffs)
        self.g = (self.f.degree() - 1) // 2
        self.zero = (self.poly([1]), self.poly([]))
        self.operations = 0
        assert self.f.gcd(self.f.derivative()).degree() == 0

    def validate(self, D):
        u, v = D
        assert u.leading_coefficient() == 1
        assert v.degree() < u.degree()
        assert not (self.f - v * v) % u
        assert u.degree() <= self.g
        return D

    def point(self, x, y):
        return self.validate((self.poly([-x, 1]), self.poly([y])))

    def neg(self, D):
        u, v = D
        return self.validate((u, (-v) % u))

    def reduce(self, u, v):
        u = monic(u)
        v %= u
        assert not (self.f - v * v) % u
        while u.degree() > self.g:
            u = monic(exact_div(self.f - v * v, u))
            v = (-v) % u
            assert not (self.f - v * v) % u
        return self.validate((u, v))

    def add(self, D1, D2):
        self.operations += 1
        if D1 == self.zero:
            return self.validate(D2)
        if D2 == self.zero:
            return self.validate(D1)
        u1, v1 = D1
        u2, v2 = D2
        d0, a0, b0 = u1.xgcd(u2)
        assert a0 * u1 + b0 * u2 == d0
        d, a, b = d0.xgcd(v1 + v2)
        assert a * d0 + b * (v1 + v2) == d
        u = exact_div(u1 * u2, d * d)
        numerator = a * a0 * u1 * v2 + a * b0 * u2 * v1 + b * (v1 * v2 + self.f)
        v = exact_div(numerator, d) % u
        return self.reduce(u, v)

    def mul(self, n, D):
        if n < 0:
            return self.mul(-n, self.neg(D))
        out = self.zero
        while n:
            if n & 1:
                out = self.add(out, D)
            n >>= 1
            if n:
                D = self.add(D, D)
        return out


def to_fraction(a):
    return Fraction(int(a.numerator), int(a.denominator))


def coeffs(p):
    return [to_fraction(p[i]) for i in range(p.degree() + 1)]


def vp(x, p):
    x = Fraction(x)
    if not x:
        return None
    a, b, v = abs(x.numerator), x.denominator, 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def residue(x, modulus):
    x = Fraction(x)
    assert math.gcd(x.denominator, modulus) == 1
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def shift_one(a):
    return [sum(a[k] * math.comb(k, j) for k in range(j, len(a))) for j in range(len(a))]


def series_mul(a, b, length):
    out = [Fraction(0)] * length
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i + j < length:
                out[i + j] += ai * bj
    return out


def inverse_square_root_series(a, length):
    assert a[0] == 1
    z = [Fraction(0)] * length
    b = [Fraction(1)] + [Fraction(0)] * (length - 1)
    h = list(a[:length]) + [Fraction(0)] * max(0, length - len(a))
    h[0] -= 1
    binom = Fraction(1)
    for k in range(length):
        z = [zi + binom * bi for zi, bi in zip(z, b)]
        b = series_mul(b, h, length)
        binom *= Fraction(-1, 2) - k
        binom /= k + 1
    assert series_mul(series_mul(z, z, length), a, length) == [Fraction(1)] + [Fraction(0)] * (length - 1)
    return z


def power_sums(a, count):
    d = len(a) - 1
    assert a[d] == 1
    S = [Fraction(d)]
    for n in range(1, count + 1):
        if n <= d:
            s = sum(a[d - j] * S[n - j] for j in range(1, n)) + n * a[d - n]
        else:
            s = sum(a[d - j] * S[n - j] for j in range(1, d + 1))
        S.append(-s)
    return S


def poly_pow_mod(a, k, m):
    p = m.modulus()
    out = nmod_poly([1], p)
    while k:
        if k & 1:
            out = (out * a) % m
        a = (a * a) % m
        k >>= 1
    return out


def character(a, factor):
    p = factor.modulus()
    result = poly_pow_mod(a, (p ** factor.degree() - 1) // 2, factor)
    if not result:
        return 0
    if result == nmod_poly([1], p):
        return 1
    assert result == nmod_poly([-1], p), result
    return -1


def finite_kummer():
    p = 11
    poly = lambda cs: nmod_poly(cs, p)
    f = poly(F_COEFFS)
    u, h = monic(poly(QUARTIC)), monic(poly(QUINTIC))
    assert 30 * u * h == f
    factors = [poly([5, 1]), poly([4, 0, 1]), poly([5, 0, 1]), poly([2, 5, 1]), poly([5, -2, 1])]
    product = poly([30])
    for g in factors:
        product *= g
        factorization = g.factor()[1]
        assert len(factorization) == 1 and factorization[0][1] == 1
        assert factorization[0][0].degree() == g.degree()
    assert product == f
    assert f.gcd(f.derivative()).degree() == 0
    torsion = [character((-30 * h if not u % g else u) % g, g) for g in factors]
    P = [character(poly([30, -30]), g) for g in factors]
    identity = [1] * 5
    PT = [a * b for a, b in zip(P, torsion)]
    span = [identity, torsion, P, PT]
    assert len({tuple(a) for a in span}) == 4
    rows = []
    for x in range(p):
        ys = [y for y in range(p) if y * y % p == int(f(x))]
        if not ys:
            continue
        cs = []
        for g in factors:
            if g.degree() == 1 and int(g(x)) == 0:
                a = poly([30 * int(f.derivative()(x))])
            else:
                a = poly([30 * x, -30])
            cs.append(character(a, g))
        rows.append({"x": x, "ys": ys, "characters": cs, "in_rational_span": cs in span})
    assert [row["x"] for row in rows if row["in_rational_span"]] == [1]
    assert torsion == [1, 1, 1, -1, -1]
    return {"ordered_factors": [str(g) for g in factors], "P_characters": P,
            "T_characters": torsion, "rational_span": span, "finite_point_rows": rows,
            "allowed_discs": ["infinity", [1, 1], [1, 10]],
            "dependency": "rank at most 1; rational 2-torsion dimension 1; no product fake descent"}


def serialize(x):
    if isinstance(x, Fraction):
        return {"numerator": str(x.numerator), "denominator": str(x.denominator)}
    raise TypeError(type(x))


def run():
    started = time.monotonic()
    J = Jacobian(F_COEFFS)
    P = J.point(1, 12)
    q4, q5 = fmpq_poly(QUARTIC), fmpq_poly(QUINTIC)
    assert J.f == 3 * q4 * q5
    assert len(q4.factor()[1]) == len(q5.factor()[1]) == 1
    assert q4.factor()[1][0][0].degree() == 4
    assert q5.factor()[1][0][0].degree() == 5
    T = J.validate((monic(q4), fmpq_poly([])))
    assert T != J.zero and J.mul(2, T) == J.zero
    assert J.add(P, J.neg(P)) == J.zero
    # Distinct exact composition routes are a control on the Cantor routine.
    P66 = J.mul(66, P)
    P65 = J.mul(65, P)
    assert P66 == J.add(P65, P)
    assert P66 == J.add(J.mul(33, P), J.mul(33, P))
    u, v = P66
    A, B = shift_one(coeffs(u)), shift_one(coeffs(v))
    valuations = [vp(a, 11) for a in A]
    assert valuations == [2, 1, 1, 1, 0], valuations
    assert all(vp(b, 11) is None or vp(b, 11) >= 0 for b in B)
    Bmod = [residue(b, 11) for b in B]
    assert Bmod == [10, 2, 0, 8], Bmod
    S = power_sums(A, 7)
    Smod = [residue(s, 121) for s in S[1:]]
    assert Smod == [77, 55, 88, 0, 0, 0, 0], Smod
    local_f = [a / 144 for a in shift_one([Fraction(c) for c in F_COEFFS])]
    inv_sqrt = inverse_square_root_series(local_f, 7)
    differential_series = []
    lambdas = []
    for j in range(4):
        xpower = [Fraction(math.comb(j, k)) for k in range(j + 1)]
        omega = [-a / 24 for a in series_mul(xpower, inv_sqrt, 7)]
        differential_series.append(omega)
        lambdas.append(sum(omega[n - 1] * S[n] / n for n in range(1, 8)))
    lambda_mod = [residue(a, 121) for a in lambdas]
    assert lambda_mod == [77, 44, 77, 55], lambda_mod
    primitive = [a // 11 for a in lambda_mod]
    corrected = [[1, 1, 0, 0], [-1, 0, 1, 0], [4, 0, 0, 1]]
    printed = [[-3, 1, 0, 0], [-1, 0, 1, 0], [0, 0, 0, 1]]
    pairing = lambda rows: [sum(a * b for a, b in zip(row, primitive)) % 11 for row in rows]
    assert pairing(corrected) == [0, 0, 0]
    assert pairing(printed) == [5, 0, 5]
    wrong = []
    for m in range(4):
        wrong.append(sum(inv_sqrt[k] * S[k + 1 + m] / (24 * (k + 1)) for k in range(7 - m)))
    wrong_mod = [residue(a, 121) for a in wrong]
    assert wrong_mod == [44, 11, 44, 0], wrong_mod
    # Finite checks are controls; the uniform infinite-tail proof is in the review.
    for n in range(8, 100000):
        assert (n + 3) // 4 - vp(n, 11) >= 2
    reduction_orders = {}
    for p, order in [(7, 1240), (11, 70)]:
        Jp = Jacobian(F_COEFFS, p)
        Pp = Jp.point(1, 12 % p)
        assert Jp.mul(order, Pp) == Jp.zero
        factors = [r for r in range(2, order + 1) if order % r == 0 and all(r % a for a in range(2, math.isqrt(r) + 1))]
        assert all(Jp.mul(order // r, Pp) != Jp.zero for r in factors)
        reduction_orders[str(p)] = order
    return {"software": {"python_flint": flint.__version__}, "curve_coefficients_ascending": F_COEFFS,
            "rational_factorization": {"constant": 3, "quartic": QUARTIC, "quintic": QUINTIC,
                                       "irreducible_degrees": [4, 5], "rational_2_torsion_dimension": 1},
            "P66": {"u": coeffs(u), "v": coeffs(v), "shifted_u": A, "shifted_v": B,
                    "shifted_u_11_valuations": valuations, "shifted_v_mod_11": Bmod},
            "power_sums": S[1:], "power_sums_mod_121": Smod,
            "negative_branch_differential_coefficients": differential_series,
            "truncated_log_exact": lambdas, "log_70P_mod_121": lambda_mod,
            "primitive_log_mod_11": primitive, "corrected_annihilator_pairings": pairing(corrected),
            "printed_annihilator_pairings": pairing(printed), "misintegrated_source_mod_121": wrong_mod,
            "P_reduction_orders": reduction_orders, "finite_kummer": finite_kummer(),
            "cantor_operations_over_Q": J.operations, "elapsed_seconds": round(time.monotonic() - started, 3),
            "scope": "Exact arithmetic certificate. The rank upper bound and the analytic uniform-tail argument are separate proof inputs."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("m4_exact_results.json"))
    args = parser.parse_args()
    result = run()
    elapsed = result.pop("elapsed_seconds")
    result["control_source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, indent=2, default=serialize) + "\n")
    print(json.dumps({"status": "PASS", "output": str(args.output), "elapsed_seconds": elapsed,
                      "log_70P_mod_121": result["log_70P_mod_121"],
                      "printed_annihilator_pairings": result["printed_annihilator_pairings"],
                      "allowed_discs": result["finite_kummer"]["allowed_discs"]}, indent=2))
