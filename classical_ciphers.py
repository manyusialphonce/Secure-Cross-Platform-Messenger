"""Educational Caesar substitution cipher.

This module is for demonstrating a classical substitution cipher in coursework.
It is NOT secure and is NOT used by the AES-GCM network messenger.
"""


def caesar_encrypt(text: str, shift: int) -> str:
    """Shift English letters by shift positions; preserve case and punctuation."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    shift %= 26
    output = []
    for char in text:
        if "a" <= char <= "z":
            output.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            output.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            output.append(char)
    return "".join(output)


def caesar_decrypt(ciphertext: str, shift: int) -> str:
    """Reverse a Caesar substitution using the original shift."""
    return caesar_encrypt(ciphertext, -shift)
