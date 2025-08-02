# Simple Encryption CLI Tool

This is a simple command-line tool for encrypting and decrypting text using symmetric encryption from the cryptography library (Fernet)

## Features

- Encrypts user input text securely with a randomly generated symmetric key
- Decrypts the encrypted text immediately to demonstrate the process
- Uses getpass for secure input (input is hidden while typing)
- Colored console output for better readability (using colorama)

## How it works

- The program generates a new random encryption key
- It asks the user to enter a text string to encrypt
- The text is encrypted with the generated key
- The encrypted text and key are displayed
- The encrypted text is decrypted back to the original plaintext for demonstration

## Usage
Run the script in a terminal. The text you enter will not be visible as you type for added privacy
