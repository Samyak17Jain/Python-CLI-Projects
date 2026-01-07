# Password Manager

A command-line password manager built in Python that securely stores and retrieves
credentials using encryption.

This project introduces basic security concepts and safe handling of sensitive
information.

## Features
- Secure storage of passwords using encryption
- Automatic generation and management of an encryption key
- Ability to view decrypted credentials when required

## Security Details
Passwords are encrypted using the Fernet symmetric encryption scheme from the
`cryptography` library. Sensitive files are excluded from version control.

## Concepts Covered
- Encryption and decryption
- Secure key management
- File handling
- CLI application design

## Requirements
```bash
pip install cryptography
