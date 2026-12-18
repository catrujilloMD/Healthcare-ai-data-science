ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def caesar(text, shift, mode):
    if mode not in ("encode", "decode"):
        raise ValueError("Use 'encode' or 'decode'.")
    if mode == "decode":
        shift = -shift

    result = ""
    for char in text:
        if char in ALPHABET:
            position = ALPHABET.index(char)
            result += ALPHABET[(position + shift) % len(ALPHABET)]
        else:
            result += char
    return result


if __name__ == "__main__":
    assert caesar("z", 1, "encode") == "a"
    assert caesar("z a", 1, "encode") == "a b"
    assert caesar("a b", 1, "decode") == "z a"
    assert caesar("hello, 123!", 3, "encode") == "khoor, 123!"
    print("All 4 tests passed.")