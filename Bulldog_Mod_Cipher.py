from math import gcd


def char_to_num(c):
    return ord(c) - ord("a")


def num_to_char(n):
    return chr(n + ord("a"))


def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError(f"No modular inverse for {a} mod {m}")


def get_round_keys(round_num):
    valid_multipliers = [3, 5, 7, 11, 15, 17, 19, 21, 23, 25]
    multiplier = valid_multipliers[(round_num - 1) % len(valid_multipliers)]
    shift = round_num + 2
    return multiplier, shift


def substitution(text, round_num):
    result = []
    multiplier, shift = get_round_keys(round_num)

    for c in text:
        PlainCharNum = char_to_num(c)
        cipherCharNum = (multiplier * PlainCharNum + shift) % 26
        result.append(num_to_char(cipherCharNum))

    return "".join(result)


def inverse_substitution(text, round_num):
    result = []
    multiplier, shift = get_round_keys(round_num)
    multiplier_inv = mod_inverse(multiplier, 26)

    for c in text:
        cipherCharNum = char_to_num(c)
        PlainCharNum = (multiplier_inv * (cipherCharNum - shift)) % 26
        result.append(num_to_char(PlainCharNum))

    return "".join(result)


def permutation(text):
    if len(text) < 3:
        if len(text) <= 1:
            return text
        return text[-1] + text[:-1]
    return text[-3:] + text[:-3]


def inverse_permutation(text):
    if len(text) < 3:
        if len(text) <= 1:
            return text
        return text[1:] + text[0]
    return text[3:] + text[:3]


def encrypt(plaintext, rounds):
    current = plaintext
    for r in range(1, rounds + 1):
        current = substitution(current, r)
        current = permutation(current)
    return current


def decrypt(ciphertext, rounds):
    current = ciphertext
    for r in range(rounds, 0, -1):
        current = inverse_permutation(current)
        current = inverse_substitution(current, r)
    return current


if __name__ == "__main__":
    choice = input("Do you want to encrypt or decrypt? (E / D): ").upper().strip()

    if choice == "E":
        plaintext = input("Enter Plain Text: ").lower()
        rounds = int(input("Enter key [3, 5, 7, 11, 15, 17, 19, 21, 23, 25]: "))
        encrypted = encrypt(plaintext, rounds)
        print(f"Plaintext:  {plaintext}")
        print(f"Encrypted:  {encrypted}")

    elif choice == "D":
        ciphertext = input("Enter Cipher Text: ").lower()
        rounds = int(input("Enter key: "))
        decrypted = decrypt(ciphertext, rounds)
        print(f"Ciphertext: {ciphertext}")
        print(f"Decrypted:  {decrypted}")

    else:
        print("Invalid choice. Please enter 'E' or 'D'.")
