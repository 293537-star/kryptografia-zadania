from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import os

haslo = "123456"
key = haslo.ljust(32).encode()[:32]
iv = os.urandom(16)

with open("sekret.txt", "rb") as f:
    dane = f.read()

cipher = AES.new(key, AES.MODE_CBC, iv)
zaszyfrowane = cipher.encrypt(pad(dane, AES.block_size))

with open("sekret.enc", "wb") as f:
    f.write(iv + zaszyfrowane)

print("Файл sekret.txt зашифрован -> sekret.enc")
