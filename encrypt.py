from cryptography.fernet import Fernet
import getpass
from colorama import init, Fore

init(autoreset=True)

key = Fernet.generate_key()
cipher = Fernet(key)

print(Fore.CYAN + "Enter text to encrypt: ")
text = getpass.getpass("> ")

encoded_text = text.encode()
encrypted = cipher.encrypt(encoded_text)
decrypted = cipher.decrypt(encrypted)

print(Fore.LIGHTCYAN_EX + "Key")
print(Fore.BLUE + key.decode())

print(Fore.RED + "Encrypted")
print(Fore.LIGHTMAGENTA_EX + encrypted.decode())

print(Fore.LIGHTMAGENTA_EX + "Decrypted")
print(Fore.MAGENTA + decrypted.decode())