import random
import string

# -------- PASSWORD GENERATOR FUNCTION --------
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password

# -------- MAIN PROGRAM --------
if __name__ == "__main__":
    print("🔐 Random Password Generator")

    length = int(input("Enter the desired password length: "))

    if length < 4:
        print("Password length should be at least 4 characters.")
    else:
        password = generate_password(length)
        print("Generated Password:", password)
