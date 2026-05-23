with open('resource/secret.txt', 'r') as file:
    original_text = file.read()

print("Исходный текст:", original_text)

encrypted_text = ""
i = 0
while i < len(original_text):
    char = original_text[i]
    if 'A' <= char <= 'Z' or 'a' <= char <= 'z':
        if 'A' <= char <= 'Z':
            new_code = ord(char) + 3
            if new_code > ord('Z'):
                new_code = new_code - 26
            encrypted_text += chr(new_code)
        else:
            new_code = ord(char) + 3
            if new_code > ord('z'):
                new_code = new_code - 26
            encrypted_text += chr(new_code)
    else:
        encrypted_text += char
    i += 1

print("Зашифрованный текст:", encrypted_text)

with open('resource/encrypted.txt', 'w') as file:
    file.write(encrypted_text)

print("Зашифрованный текст сохранён в resource/encrypted.txt")

with open('resource/encrypted.txt', 'r') as file:
    encrypted_from_file = file.read()

decrypted_text = ""
i = 0
while i < len(encrypted_from_file):
    char = encrypted_from_file[i]
    if 'A' <= char <= 'Z' or 'a' <= char <= 'z':
        if 'A' <= char <= 'Z':
            new_code = ord(char) - 3
            if new_code < ord('A'):
                new_code = new_code + 26
            decrypted_text += chr(new_code)
        else:
            new_code = ord(char) - 3
            if new_code < ord('a'):
                new_code = new_code + 26
            decrypted_text += chr(new_code)
    else:
        decrypted_text += char
    i += 1

with open('resource/decrypted.txt', 'w') as file:
    file.write(decrypted_text)

print("Расшифрованный текст:", decrypted_text)
print("Расшифрованный текст сохранён в resource/decrypted.txt")