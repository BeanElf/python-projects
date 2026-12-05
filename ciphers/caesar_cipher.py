"""Caesar cipher: shift each letter along the alphabet by a key.

Decoding is just encoding with the opposite shift (26 - key), because
shifting by 26 brings every letter back to itself (arithmetic mod 26).
"""


def shift_text(text: str, key: int) -> str:
    """Shift letters by `key` places, keeping case. Other characters are unchanged."""
    out = []
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord("A") if ch.isupper() else ord("a")
            out.append(chr(base + (ord(ch) - base + key) % 26))
        else:
            out.append(ch)
    return "".join(out)


def encode(text: str, key: int) -> str:
    return shift_text(text, key)


def decode(text: str, key: int) -> str:
    return shift_text(text, -key)


if __name__ == "__main__":
    mode = input("Encode or decode? (E/D): ").strip().upper()
    message = input("Message: ")
    key_letter = input("Key letter (A-Z): ").strip().upper()
    key = ord(key_letter) - ord("A")
    print(decode(message, key) if mode == "D" else encode(message, key))
