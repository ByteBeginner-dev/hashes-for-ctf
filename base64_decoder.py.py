import base64

def decode_base64(encoded_str):
    decoded_bytes = base64.b64decode(encoded_str)
    return decoded_bytes.decode('utf-8')

# Example
encoded_text = "SGVsbG8gV29ybGQh"  # "Hello World!"
print(decode_base64(encoded_text))
