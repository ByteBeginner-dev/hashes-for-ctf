import urllib.parse

def decode_url(encoded_url):
    return urllib.parse.unquote(encoded_url)

# Example
encoded_url = "Hello%20World%21"
print(decode_url(encoded_url))  # Output: "Hello World!"
