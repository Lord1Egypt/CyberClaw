# PRNGs and Stream Cipher Attacks

## MT19937 (Mersenne Twister) Attack

```python
# MT19937 state recovery (given 624 outputs)
from ctypes import *

def untemper(y):
    y ^= y >> 18
    y ^= (y << 15) & 0xefc60000
    y ^= (y << 7) & 0x9d2c5680
    y ^= (y << 14) & 0x9d2c5680
    y ^= (y << 13) & 0x9d2c5680
    y ^= (y << 11) & 0x9d2c5680
    y ^= y >> 18
    return y

def recover_mt(outputs):
    """Recovering the internal state from 624 consecutive MT19937 outputs"""
    state = [untemper(y) for y in outputs[:624]]
    MT = c_ulong * 624
    mt = MT(*state)
    index = 624
    def twist():
        global index, mt
        for i in range(227):
            y = (mt[i] & 0x80000000) + (mt[(i+1)%624] & 0x7fffffff)
            mt[i] = mt[(i+397) % 624] ^ (y >> 1)
            if y & 1:
                mt[i] ^= 0x9908b0df
        index = 0
    return mt, twist, index
```

## LCG (Linear Congruential Generator) Attack

```python
"""
LCG: s_{n+1} = a * s_n + c (mod m)
When the parameters are known: use direct recursive computation.
When unknown parameters: known3 The pair (s, s_next) can be used to determine a, c, and m.
"""

def lcg_attack(states):
    """Recover the LCG parameters (a, c, m) from three consecutive states."""
    s0, s1, s2 = states[0], states[1], states[2]
    # s1 = a*s0 + c (mod m)
    # s2 = a*s1 + c (mod m)
    # s2 - s1 = a*(s1 - s0) (mod m)
    # Use the Extended Euclidean Algorithm to find a and m.
```

## LFSR (Linear Feedback Shift Register) Attack

```python
"""
The Berlekamp–Massey algorithm: recovering the LFSR feedback polynomial from the output sequence
"""

def berlekamp_massey(s):
    """Recovering the shortest feedback polynomial of an LFSR from a binary sequence"""
    # Sagerealize
    # F.<x> = GF(2)[]
    # s_seq = sequence(s)
    # return list(lfsr_sequence(f, [1]+[0]*15, len(s)))
```

## Known-plaintext attack (XOR stream cipher)

```python
"""
stream cipher: C = P XOR keystream
If some of the plaintext is knownP, It can be restored.keystream = C XOR P
The keystream can be used to decrypt other ciphertexts.
"""

def xor_attack(ciphertext, known_plaintext):
    """Known-plaintext attack on XOR stream ciphers"""
    key = bytes(a ^ b for a, b in zip(ciphertext, known_plaintext))
    return key

def xor_decrypt(key, ciphertext):
    """Decrypt using the recovered key stream."""
    return bytes(a ^ b for a, b in zip(key, ciphertext))
```

## RC4 Attack

```python
"""
Known vulnerabilities of RC4:
1. RC4 Drop (Before disposalN After several bytes have been processed, the key stream becomes nearly random.
2. There is bias in the initialization of certain keys.
"""

def rc4_drop(ciphertext, drop=3072):
    """RC4 decryption after dropping N bytes"""
```

## Predictions using the Python `random` module

```python
import random

# If access to the state of the Python `random` module were possible, future random numbers could be predicted.
# The known state is 624 × 4 = 2496 bytes.
state = random.getstate()
# Advance the generation of random numbers
random.setstate(state)
next_val = random.randint(0, 2**31)
```
