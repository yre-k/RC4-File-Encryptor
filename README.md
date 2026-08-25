# RC4 File Encryptor and Decryptor

## Overview

This project is a simple Python implementation of the **RC4 stream cipher**.

The project contains two separate programs:

- `rc4_encryptor.py` - Encrypts the contents of `file.txt`
- `rc4_decryptor.py` - Decrypts the encrypted file and verifies the result

This project was created as part of a malware development/security lab to understand how file encryption works using a stream cipher.

> **Note:** RC4 is an old and insecure cipher and should not be used to protect real or sensitive data.

---

## Project Objective

The objective of this project is to:

1. Open `file.txt` in binary mode.
2. Read the file contents into memory.
3. Encrypt the bytes using RC4.
4. Save the encrypted bytes as an encrypted file.
5. Use a separate decryptor with the same RC4 key.
6. Restore the original file contents.
7. Verify that the decrypted data matches the original data.

---

## Project Structure

```text
RC4-File-Encryptor/
│
├── rc4_encryptor.py
├── rc4_decryptor.py
├── file.txt
└── README.md
