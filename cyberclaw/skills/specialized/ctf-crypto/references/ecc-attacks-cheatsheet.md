# ECC Attack Quick Reference Guide

## Fundamentals of Elliptic Curves

```python
# Elliptic curve: y² = x³ + ax + b (mod p)
# Point operations: P + Q, k*P
# ECDLP: Given P and Q = k·P, find k.
```

## Attack Options

| Condition | Attack Method | Applicable Scenario |
|------|---------|---------|
| The exponent n is a smooth number | Pohlig–Hellman | All factors of n are small |
| Curve anomaly (p=n) | Smart attack | Anomalous curve |
| Small subgroup order | Small subgroup attack | Order has a large prime factor |
| Suspicious curve parameters | Invalid Curve attack | Non-standard curve |
| ECDSA nonce reuse | Deterministic attack | Two signatures using the same k |
| Very small step size | Brute force/Baby-step giant-step | n <2^40 |

## Pohlig–Hellman Attack

```python
# Sagerealize
# When all the divisors of the group order n are relatively small

P = EllipticCurve(GF(p), [a, b])
G = P(P_x, P_y)  # basic point
Q = P(Q_x, Q_y)  # object point

n = P.order()  # Group order
factors = factor(n)

# Pohlig-Hellman
k = discrete_log(Q, G, operation='+')
# or the designated method
k = Q.discrete_log(G)
```

## Smart Attack (Anomaly Curve)

```python
# When the order of the curve equals the characteristic p (an exceptional curve)
# E. lift_x() may fail, but it can utilize p-adic lifting.

# Sagerealize
def smart_attack(P, Q, p, a, b):
    """Smart attack, applicable to # The anomalous curve of E = p"""
    E = EllipticCurve(Qp(p), [a, b])
    P_lift = E.lift_x(ZZ(P.xy()[0]))
    Q_lift = E.lift_x(ZZ(Q.xy()[0]))
    
    pP = p * P_lift
    pQ = p * Q_lift
    
    x1 = pP.xy()[0] / pP.xy()[1]
    x2 = pQ.xy()[0] / pQ.xy()[1]
    
    k = ZZ(x2) / ZZ(x1) % p
    return k
```

## Invalid Curve Attack

```python
# When the server does not verify whether a point lies on the curve
# Points that do not lie on the curve can be sent; such a point may lie on another curve.
# If the order of that curve is smooth, the Pohlig–Hellman algorithm can be used.

# Construction: Choose $a '$ such that the curve y² = x³ + a'*x + b has a smooth order.
```

## ECDSA Nonce Reuse Attack

```python
"""
If the same nonce k is used in two signatures in ECDSA:
s1 = k^(-1) * (h1 + r*d) mod n
s2 = k^(-1) * (h2 + r*d) mod n

s1 - s2 = k^(-1) * (h1 - h2) mod n
k = (h1 - h2) * (s1 - s2)^(-1) mod n
d = (s1 * k - h1) * r^(-1) mod n  (private key)
"""

def ecdsa_nonce_reuse(r1, s1, h1, r2, s2, h2, n):
    """Recovering the private key via ECDSA nonce reuse"""
    from gmpy2 import invert
    # Confirm that r is the same.
    assert r1 == r2
    k = ((h1 - h2) * invert(s1 - s2, n)) % n
    d = ((s1 * k - h1) * invert(r1, n)) % n
    return int(d)
```

## Common ECC CTF Problem Types

| Question Type | Characteristics | Attack |
|------|------|------|
| Standard curve + small exponent | n <2^40 | Brute force |
| Standard curve + smoothing step | n has small factors | Pohlig–Hellman |
| Anomalous curve | #E = p | Smart attack |
| Custom Curve | a, b suspicious | Invalid Curve / Decomposition Order |
| ECDSA signatures | Multiple signatures | Nonce reuse |
| Twisted Edwards | x² + a*y² = 1 + d*x²*y² | Convert to Weierstrass form |
