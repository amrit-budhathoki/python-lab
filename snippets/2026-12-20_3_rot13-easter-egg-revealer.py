# Title: ROT13 Easter Egg Revealer

# Decodes hidden ROT13 messages and reveals a fun surprise by rotating
# the alphabet. It's interesting because ROT13 is a simple but effective
# cipher that appears in internet culture, and we'll decode multiple layers!

import textwrap

def rot_n(text, n):
    """Rotate text by n positions in alphabet"""
    result = []
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            rotated = chr((ord(char) - start + n) % 26 + start)
            result.append(rotated)
        else:
            result.append(char)
    return ''.join(result)

# Layer 1: ROT13 encoded message
encoded_messages = [
    "Uryyb! V'z n uvqqra zrffntr va EBG13!",
    "Guvf vf sha - gur EBG13 p9a er zvyql grfg lbhe oenvaf!",
    "Qvq lbh xabj? Gur nafjre gb rirelguvat vf 42!"
]

print("=" * 60)
print("🔐 MYSTERIOUS ENCODED MESSAGES DETECTED 🔐".center(60))
print("=" * 60)
print()

for i, encoded in enumerate(encoded_messages, 1):
    decoded = rot_n(encoded, 13)
    print(f"Message {i}:")
    print(f"  Encoded:  {encoded}")
    print(f"  Decoded:  {decoded}")
    print()

# Layer 2: Show all rotations (ROT-gun style)
print("=" * 60)
print("ROTATING WHEEL - ALL ROT VARIATIONS".center(60))
print("=" * 60)
print()

test_phrase = "PYTHON IS FUN"
print(f"Original: {test_phrase}\n")

for rotation in range(0, 26, 5):
    rotated = rot_n(test_phrase, rotation)
    print(f"ROT-{rotation:2d}: {rotated}")

print()

# Layer 3: The ultimate hidden message
print("=" * 60)
print("🎉 FINAL SURPRISE MESSAGE 🎉".center(60))
print("=" * 60)
print()

final_encoded = "Pbantngf! Lbh'ir qrpbqrq nyy gur zrffntrf. Lbh'er n phcure zvmneq!"
final_decoded = rot_n(final_encoded, 13)
print(final_decoded)
print()

# Bonus: Create a cipher wheel visualization
print("=" * 60)
print("CIPHER WHEEL (ROT-13)".center(60))
print("=" * 60)
print()

plain = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher = rot_n(plain, 13)

print("Plain: ", ' '.join(plain))
print("Cipher:", ' '.join(cipher))
