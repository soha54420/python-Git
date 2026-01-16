import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#print(f"chars :{chars}")
#print(f"key   :{key}")

#encryption
plain_text = input("enter a msg to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"original text: {plain_text}")
print(f"encrypted cipher text: {cipher_text}")

#decrypt
cipher_text = input("enter a msg to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = chars.index(letter)
    plain_text += key[index]

print(f"encrypted cipher text: {cipher_text}")
print(f"original text: {plain_text}")

