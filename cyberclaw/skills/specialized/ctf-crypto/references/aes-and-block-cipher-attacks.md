# AES and Block Cipher Attacks

## Quick Reference for Encryption Modes

| Mode | Characteristics | Exploitable vulnerabilities |
|------|------|-----------|
| ECB | Same plaintext → same ciphertext | Pattern recognition, rearrangement attacks |
| CBC | The previous ciphertext block participates in the current encryption | IV flipping, Padding Oracle |
| CTR | Stream encryption | nonce reuse → XOR leakage |
| CFB | Similar stream cipher | IV inversion |
| OFB | Similar to stream ciphers | nonce reuse |
| GCM | Authenticated encryption | nonce reuse → keystream recovery |

## ECB Byte Swapping

```python
from Crypto.Cipher import AES

# Under the ECB mode, identical plaintext blocks produce identical ciphertext blocks.
# Attack: Identify repeated ciphertext blocks → Infer the plaintext structure
# The rearranged ciphertext blocks can alter the structure of the plaintext.

def ecb_detect(ciphertext, block_size=16):
    """Detect ECB mode (search for duplicate blocks)"""
    blocks = [ciphertext[i:i+block_size] for i in range(0, len(ciphertext), block_size)]
    return len(blocks) != len(set(blocks))
```

## CBC IV Flip Attack

```python
"""
Principle: InCBC where P[i] = Decrypt(C[i]) XOR C[i-1]
reviseC[i-1] The corresponding byte → the byte corresponding to P[i] is also flipped.

Purpose: ModificationIV The first plaintext block can be modified; changing C[i-1] will alter the i-th plaintext block.
cost:C[i-1] The corresponding plaintext P[i-1] will be corrupted.
"""

def cbc_iv_flip(ciphertext, known_plain, target_plain, block_size=16):
    """Flip the first block of plaintext in CBC mode (modify the IV)"""
    iv = bytearray(ciphertext[:block_size])
    for i in range(block_size):
        iv[i] = iv[i] ^ known_plain[i] ^ target_plain[i]
    return bytes(iv) + ciphertext[block_size:]
```

## Padding Oracle Attack

```python
"""
Principle: During CBC decryption, if the padding is invalid, the server returns a different error message.
Recover the plaintext by performing byte-by-byte brute-force attacks and leveraging the error/correct difference.

condition:
1. Use CBC mode
2. The server returns different responses to padding errors and ciphertext errors.
3. The modified ciphertext may be submitted repeatedly.
"""

def padding_oracle_attack(oracle, ciphertext, block_size=16):
Padding Oracle Attack Plaintext Recovery
    
    oracle: A function that takes ciphertext as input and returns True (padding is correct) / False (padding is incorrect).
    """
    blocks = [ciphertext[i:i+block_size] for i in range(0, len(ciphertext), block_size)]
    plaintext = b''
    
    for block_idx in range(1, len(blocks)):
        prev_block = bytearray(blocks[block_idx - 1])
        curr_block = blocks[block_idx]
        intermediate = bytearray(block_size)
        
        for byte_pos in range(block_size - 1, -1, -1):
            padding_val = block_size - byte_pos
            
            # Constructing ciphertexts for testing
            test_block = bytearray(block_size)
            for k in range(byte_pos + 1, block_size):
                test_block[k] = intermediate[k] ^ padding_val
            
            found = False
            for guess in range(256):
                test_block[byte_pos] = guess
                test_cipher = bytes(test_block) + curr_block
                
                if oracle(test_cipher):
                    intermediate[byte_pos] = guess ^ padding_val
                    found = True
                    break
            
            if not found:
                raise Exception(f"Padding oracle attack failed at byte {byte_pos}")
        
        # Restore the plaintext
        for i in range(block_size):
            plaintext += bytes([intermediate[i] ^ prev_block[i]])
    
    return plaintext
```

## GCM Nonce Reuse Attack

```python
"""
When the same nonce is used in two separate encryption operations:
- The same keystream is used for both encryptions.
- C1 = P1 XOR keystream
- C2 = P2 XOR keystream
- C1 XOR C2 = P1 XOR P2

If P1 is known, P2 can be recovered.
"""

def gcm_nonce_reuse(c1, c2, p1):
    """Recovering the plaintext by exploiting GCM nonce reuse"""
    return bytes(a ^ b ^ c for a, b, c in zip(c1, c2, p1))
```

## CTR Nonce Reuse

```python
"""
In CTR mode, nonce reuse is equivalent to stream cipher key reuse.
C1 = P1 XOR keystream
C2 = P2 XOR keystream
C1 XOR C2 = P1 XOR P2
"""

def ctr_nonce_reuse(c1, c2, known_p1):
    """Recovering the plaintext by exploiting CTR nonce reuse"""
    return bytes(a ^ b ^ c for a, b, c in zip(c1, c2, known_p1))
```

