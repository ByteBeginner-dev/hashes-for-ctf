import codecs

def decode_rot13(encoded_str):
    return codecs.decode(encoded_str, 'rot_13')

# Example
encoded_text = "CEEDOEUVJPUARAGI"  # "Hello World!"
print(decode_rot13(encoded_text))
