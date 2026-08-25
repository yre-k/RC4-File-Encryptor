def rc4(data, key):
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]
    i = 0
    j = 0
    result = bytearray()
    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        keystream = S[(S[i] + S[j]) % 256]
        result.append(byte ^ keystream)
    return bytes(result)
key = b"TeamAlpha"
with open("file.txt", "rb") as file:
    data = file.read()
encrypted_data = rc4(data, key)
with open("file.txt.enc", "wb") as file:
    file.write(encrypted_data)
print("Encryption complete.")
print("Encrypted file: file.txt.enc")