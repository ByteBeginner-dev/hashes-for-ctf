def xor_decrypt(ciphertext, key):
    return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(ciphertext))

# Example
encrypted_text = ''.join(chr(ord(c) ^ ord('K')) for c in "Hello World")  # XOR with 'K'
print(xor_decrypt(encrypted_text, "K"))
