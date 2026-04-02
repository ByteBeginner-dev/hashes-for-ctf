def binary_to_text(binary_str):
    # Split the string into 8-bit chunks
    binary_values = [binary_str[i:i+8] for i in range(0, len(binary_str), 8)]
    
    # Convert each binary chunk to a character
    decoded_chars = [chr(int(b, 2)) for b in binary_values]
    
    return ''.join(decoded_chars)

# Example (Without spaces)
binary_text = "01000011010101000100011001111011010000100110100101110100010111110100011001101100011010010111000001110000011010010110111001111101"

decoded_text = binary_to_text(binary_text)
print(decoded_text)  
