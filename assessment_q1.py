def shift_letter(ch, amount, base):
    # base is ord('a') for lowercase, ord('A') for uppercase
    return chr((ord(ch) - base + amount) % 26 + base)


def encrypt_file(shift1, shift2):
    with open("raw_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    out = []
    for ch in text:
        if 'a' <= ch <= 'z':
            if 'a' <= ch <= 'm':
                enc = shift_letter(ch, shift1 * shift2, ord('a'))  # forward
                out.append(enc + "~0")
            else:
                enc = shift_letter(ch, -(shift1 + shift2), ord('a'))  # backward
                out.append(enc + "~1")

        elif 'A' <= ch <= 'Z':
            if 'A' <= ch <= 'M':
                enc = shift_letter(ch, -shift1, ord('A'))  # backward
                out.append(enc + "~2")
            else:
                enc = shift_letter(ch, shift2 ** 2, ord('A'))  # forward
                out.append(enc + "~3")

        else:
            out.append(ch)

    with open("encrypted_text.txt", "w", encoding="utf-8") as f:
        f.write("".join(out))


def decrypt_file(shift1, shift2):
    with open("encrypted_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    out = []
    i = 0
    while i < len(text):
        ch = text[i]

        # Only decrypt if pattern is: letter + "~" + digit
        if i + 2 < len(text) and text[i + 1] == "~" and text[i + 2] in "0123":
            tag = text[i + 2]

            if ch.islower():
                base = ord('a')
                if tag == "0":      # originally lowercase a-m, forward shift1*shift2
                    out.append(shift_letter(ch, -(shift1 * shift2), base))
                elif tag == "1":    # originally lowercase n-z, backward shift1+shift2
                    out.append(shift_letter(ch, (shift1 + shift2), base))
                else:
                    # wrong tag for lowercase, keep as-is
                    out.append(ch)

            elif ch.isupper():
                base = ord('A')
                if tag == "2":      # originally uppercase A-M, backward shift1
                    out.append(shift_letter(ch, shift1, base))
                elif tag == "3":    # originally uppercase N-Z, forward shift2^2
                    out.append(shift_letter(ch, -(shift2 ** 2), base))
                else:
                    out.append(ch)
            else:
                out.append(ch)

            i += 3  # skip the marker
        else:
            out.append(ch)
            i += 1

    with open("decrypted_text.txt", "w", encoding="utf-8") as f:
        f.write("".join(out))


def verify_decryption():
    with open("raw_text.txt", "r", encoding="utf-8") as f:
        raw = f.read()
    with open("decrypted_text.txt", "r", encoding="utf-8") as f:
        dec = f.read()

    if raw == dec:
        print("✅ Decryption successful: files match exactly.")
    else:
        print("❌ Decryption failed: files do not match.")


def main():
    shift1 = int(input("Enter shift1: "))
    shift2 = int(input("Enter shift2: "))

    encrypt_file(shift1, shift2)
    decrypt_file(shift1, shift2)
    verify_decryption()


if __name__ == "__main__":
    main()
