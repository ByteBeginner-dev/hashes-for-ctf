def decrypt_caesar_cipher(ciphertext, shift):
    decrypted_text = ""
    for char in ciphertext:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            decrypted_text += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            decrypted_text += char
    return decrypted_text

# Example
encrypted_text = "CEEDOEUVJPUARAGI"  # "Hello World!" with shift 3
print(decrypt_caesar_cipher(encrypted_text, 2))
