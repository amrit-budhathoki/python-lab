# Title: Vigenère Cipher Cracker

# This program cracks a Vigenère cipher using frequency analysis and brute force.
# It's interesting because it demonstrates how polyalphabetic ciphers can still be
# broken by analyzing letter frequency patterns and testing key lengths.

import string
from collections import Counter

def score_text(text):
    """Score text based on how close letter frequencies are to English."""
    text = text.upper()
    freq = Counter(c for c in text if c in string.ascii_uppercase)
    if not freq:
        return 0
    english_freq = {'E': 11, 'T': 9, 'A': 8, 'O': 7, 'I': 7, 'N': 7, 'S': 6, 'H': 6, 'R': 6}
    score = 0
    for letter, expected in english_freq.items():
        actual = freq.get(letter, 0)
        score += min(actual, expected)
    return score

def decrypt_char(char, key_char):
    """Decrypt a single character with a key character."""
    if char.upper() not in string.ascii_uppercase:
        return char
    shift = ord(key_char.upper()) - ord('A')
    if char.isupper():
        return chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
    return chr((ord(char) - ord('a') - shift) % 26 + ord('a'))

def decrypt_vigenere(ciphertext, key):
    """Decrypt text using Vigenère cipher with given key."""
    result = []
    key_index = 0
    for char in ciphertext:
        if char.upper() in string.ascii_uppercase:
            result.append(decrypt_char(char, key[key_index % len(key)]))
            key_index += 1
        else:
            result.append(char)
    return ''.join(result)

def crack_vigenere(ciphertext, max_key_length=6):
    """Attempt to crack Vigenère cipher by trying different key lengths."""
    best_score = 0
    best_plaintext = ciphertext
    best_key = "?"
    
    for key_length in range(1, max_key_length + 1):
        for key_space in range(26 ** key_length):
            key = ''.join(chr(ord('A') + (key_space // (26 ** i)) % 26) for i in range(key_length))
            plaintext = decrypt_vigenere(ciphertext, key)
            score = score_text(plaintext)
            if score > best_score:
                best_score = score
                best_plaintext = plaintext
                best_key = key
    
    return best_key, best_plaintext, best_score

# Example: encrypt a message, then crack it
message = "The quick brown fox jumps over the lazy dog"
key = "SECRET"

# Simple encryption
def encrypt_vigenere(plaintext, key):
    result = []
    key_index = 0
    for char in plaintext:
        if char.upper() in string.ascii_uppercase:
            shift = ord(key[key_index % len(key)].upper()) - ord('A')
            if char.isupper():
                result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
            else:
                result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
            key_index += 1
        else:
            result.append(char)
    return ''.join(result)

ciphertext = encrypt_vigenere(message, key)
print(f"Original: {message}")
print(f"Key used: {key}")
print(f"Encrypted: {ciphertext}")

cracked_key, cracked_text, score = crack_vigenere(ciphertext, max_key_length=6)
print(f"Cracked key: {cracked_key}")
print(f"Decrypted: {cracked_text}")
print(f"Score: {score}")
