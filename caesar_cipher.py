# Caesar Cipher Program
# This program encrypts and decrypts messages using Caesar Cipher.

def encrypt_message(message, shift):
    encrypted_text = ""

    for char in message:
        if char.isalpha():
            # Check if the letter is uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')
            encrypted_text += chr((ord(char) - base + shift) % 26 + base)
        else:
            # Preserve spaces and other characters
            encrypted_text += char

    return encrypted_text


def decrypt_message(message, shift):
    decrypted_text = ""

    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decrypted_text += chr((ord(char) - base - shift) % 26 + base)
        else:
            decrypted_text += char

    return decrypted_text


print("=== Caesar Cipher Program ===")
print("1. Encrypt Message")
print("2. Decrypt Message")

choice = input("Choose an option (1/2): ")

message = input("Enter message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    result = encrypt_message(message, shift)
    print("Encrypted message:", result)
elif choice == "2":
    result = decrypt_message(message, shift)
    print("Decrypted message:", result)
else:
    print("Invalid option selected.")
