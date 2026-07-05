# Text Encryption
print("===== Secure Text Encryption Tool =====")
text = input("Enter Text to Encrypt: ")
shift = 3
encrypted = ""

for ch in text:
    if ch.isalpha():
        if ch.islower():
            encrypted += chr((ord(ch) - 97 + shift) % 26 + 97)
        else:
            encrypted += chr((ord(ch) - 65 + shift) % 26 + 65)
    else:
        encrypted += ch

print("\nEncrypted Text :", encrypted)

# Text Decryption
decrypted = ""

for ch in encrypted:
    if ch.isalpha():
        if ch.islower():
            decrypted += chr((ord(ch) - 97 - shift) % 26 + 97)
        else:
            decrypted += chr((ord(ch) - 65 - shift) % 26 + 65)
    else:
        decrypted += ch

print("Decrypted Text :", decrypted)

# Password Strength Checker
print("\n==========================")
print(" Password Strength Checker ")
print("==========================")
password = input("Enter Password: ")

length = len(password)
upper = False
lower = False
digit = False
special = False

# Check password strength criteria
for ch in password:
    if ch.isupper():
        upper = True
    elif ch.islower():
        lower = True
    elif ch.isdigit():
        digit = True
    else:
        special = True

# Determine strength
if length >= 8 and upper and lower and digit and special:
    print("Password Strength : STRONG")
elif length >= 6:
    print("Password Strength : MEDIUM")
else:
    print("Password Strength : WEAK")

# Thank You Message
print("\nThank You For Using")
print("Secure Text Encryption Tool")
