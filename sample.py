# Attempt decoding using Bacon's Cipher (A/B encoding scheme)
bacon_cipher_map = {
    "AAAAA": "A", "AAAAB": "B", "AAABA": "C", "AAABB": "D", "AABAA": "E",
    "AABAB": "F", "AABBA": "G", "AABBB": "H", "ABAAA": "I", "ABAAB": "J",
    "ABABA": "K", "ABABB": "L", "ABBAA": "M", "ABBAB": "N", "ABBBA": "O",
    "ABBBB": "P", "BAAAA": "Q", "BAAAB": "R", "BAABA": "S", "BAABB": "T",
    "BABAA": "U", "BABAB": "V", "BABBA": "W", "BABBB": "X", "BBAAA": "Y", "BBAAB": "Z"
}

# Split the text into chunks of 5 characters
file_text = "e5.txt"
bacon_decoded_text = "".join(bacon_cipher_map.get(file_text[i:i+5], "?") for i in range(0, len(file_text), 5))

bacon_decoded_text
