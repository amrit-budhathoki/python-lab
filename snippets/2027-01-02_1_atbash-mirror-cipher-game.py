# Title: Atbash Mirror Cipher Game

# A playful cipher that reveals hidden words by mirroring the alphabet (A↔Z, B↔Y, etc).
# The program creates a secret message, encrypts it, then challenges you to spot the
# pattern—it's interesting because the same function both encrypts AND decrypts!

import random

def atbash(text):
    """Mirror cipher: A becomes Z, B becomes Y, etc. Works both ways!"""
    result = []
    for char in text.upper():
        if char.isalpha():
            mirrored = chr(ord('Z') - (ord(char) - ord('A')))
            result.append(mirrored)
        else:
            result.append(char)
    return ''.join(result)

def create_puzzle():
    """Generate a secret message and its encrypted form"""
    secrets = [
        "PYTHON IS AWESOME",
        "CIPHERS ARE FUN",
        "CODE BREAKS REALITY",
        "MIRRORS REFLECT TRUTH",
        "PUZZLES TRAIN BRAINS"
    ]
    
    secret = random.choice(secrets)
    encrypted = atbash(secret)
    return secret, encrypted

def analyze_encrypted(encrypted):
    """Show character mappings in the encrypted text"""
    print("Character mappings found:")
    unique_pairs = {}
    for char in encrypted:
        if char.isalpha() and char not in unique_pairs:
            original = atbash(char)
            unique_pairs[char] = original
    
    for enc, orig in sorted(unique_pairs.items()):
        print(f"  {enc} ← → {orig}")

def main():
    print("=" * 50)
    print("ATBASH MIRROR CIPHER GAME")
    print("=" * 50)
    print()
    
    secret, encrypted = create_puzzle()
    
    print("A secret message has been locked with the Atbash cipher!")
    print("Each letter maps to its mirror in the alphabet (A↔Z, B↔Y, C↔X...)")
    print()
    print(f"🔒 ENCRYPTED: {encrypted}")
    print()
    
    analyze_encrypted(encrypted)
    print()
    
    print("Attempting to crack it with the Atbash pattern...")
    print()
    
    decrypted = atbash(encrypted)
    print(f"🔓 DECRYPTED: {decrypted}")
    print()
    
    if decrypted == secret:
        print("✓ SUCCESS! The mirror cipher revealed its secret!")
        print(f"  Original: {secret}")
        print(f"  Mirrored: {encrypted}")
        print(f"  Mirrored again: {decrypted} (back to original!)")
    print()
    
    print("WHY THIS IS COOL:")
    print("• The same algorithm encrypts AND decrypts (involutory cipher)")
    print("• Pattern analysis of any encrypted Atbash message reveals the whole key")
    print("• Ancient cipher, used by Hebrew scholars for hidden meanings")
    print()

if __name__ == "__main__":
    main()
