def encode(text):
    result = ""
    for char in text:
        result += chr(ord(char) + 3)
    return result

def decode(text):
    result = ""
    for char in text:
        result += chr(ord(char) - 3)
    return result

# Main section
sentence = input("Enter a sentence: ")

encoded = encode(sentence)
print("Encoded:", encoded)

decoded = decode(encoded)
print("Decoded:", decoded)
