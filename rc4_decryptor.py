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
with open("file.txt.enc", "rb") as file:
    encrypted_data = file.read()
decrypted_data = rc4(encrypted_data, key)
with open("file_decrypted.txt", "wb") as file:
    file.write(decrypted_data)
with open("file.txt", "rb") as original_file:
    original_data = original_file.read()
if decrypted_data == original_data:
    print("Verification successful!")
    print("The decrypted file matches the original file.")
else:
    print("Verification failed!")
    print("The files are different.")