def decode_hex(hex_str):
    return bytes.fromhex(hex_str).decode('utf-8')

# Example
encoded_text = "48656c6c6f20576f726c64"  # "Hello World"
print(decode_hex(encoded_text))
