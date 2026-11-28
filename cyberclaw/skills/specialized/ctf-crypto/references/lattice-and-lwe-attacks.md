# Lattice Attacks and LWE

## Basic Concepts

```
Grid(Lattice): Z^n Discrete additive subgroups in
Geki(Basis): A set of linearly independent vectors spanning the generated lattice
LLL Algorithm: Approximate Shortest Vector Problem (SVP approximation) for lattice bases
CVP (Closest Vector Problem): Find the nearest vector.
SVP (Shortest Vector Problem): Find the shortest vector.
```

##LLL algorithm

```python
# SageMath Implementation
"""
A = matrix(ZZ, [[...], [...], ...])  # GEM matrix
B = A.LLL()  # LLL protocol base
# The column vectors of B are approximately the shortest lattice vectors.
```

## Hidden Number Problem (HNP)

```python
"""
known number: (d_i, (t_i * a + k_i * d_i) mod p) Partial bit positions
recover: a (private key)
Use Coppersmith's method to compute k_i.
"""
# SageMath
def hnp_attack(d, t, bits, p):
    F.<x> = PolynomialRing(Zmod(p))
    # Construct a polynomial...
```

## Related to Coppersmith

```python
"""
Coppersmith's method for finding small roots of polynomials:
f(x) = 0 mod n, |x| < n^(1/d)
where d is the degree of the polynomial.
"""

# SageMath
def coppersmith_small_root(f, n, d, m):
    """Given f(x) ≡ 0 mod n, find the smallest root x such that |x| <n^(1/(d·ω))."""
    # Constructing lattices and LLL reduction
```

## LWE (Learning With Errors)

```python
"""
LWEquestion:
known number: (A, b = As + e) mod q
recover: s (private key)
Here, e is the small error vector.

Common attacks:
1. Enumeration of small errors (when e is very small)
2.BKW algorithm
3. Regulated to SVP/CVP
"""
```

## HNP Attack Template

```python
# SageMath: Recovering an RSA private key from partial private key information
"""
DCP (Diffie-Hellman Claw Problem) varietas
Solving using lattice reduction
"""

# Basic Template
"""
F = GF(p)
P.<x> = PolynomialRing(F)

# Construct a lattice basis matrix
# applyLLL
# Extract the private key from the protocol base.
"""
```

## Generic Ge Attack Template

```python
# Consider lattice attacks in the following scenarios:
# 1. Multiple equations contain unknowns and "small errors."
# 2. Partial private-key/partial plaintext recovery
# 3. The norm-to-grid nearest vector problem

# step:
# 1. Model the problem as a CVP/SVP in a lattice.
# 2. Construct the basis matrix
# 3. Use the LLL/BKZ protocol
# 4. Extract the solution from the normative basis
```
