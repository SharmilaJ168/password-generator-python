import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    if length < 4:
        return "Password length should be at least 4"

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits if use_digits else ""
    symbols = string.punctuation if use_symbols else ""

    all_chars = lowercase + uppercase + digits + symbols

    password = []

    # Ensure at least one from each selected category
    password.append(random.choice(lowercase))
    password.append(random.choice(uppercase))

    if use_digits:
        password.append(random.choice(digits))
    if use_symbols:
        password.append(random.choice(symbols))

    remaining_length = length - len(password)
    password += random.choices(all_chars, k=remaining_length)

    random.shuffle(password)

    return ''.join(password)


# 🔽 USER INPUT SECTION (THIS IS WHERE STEP 2 GOES)

try:
    length = int(input("Enter password length: "))
    num = int(input("How many passwords to generate? "))

    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    print("\nGenerated Passwords:")

    for i in range(num):
        pwd = generate_password(length, use_digits, use_symbols)
        print(f"Password {i+1}: {pwd}")

    # 🔽 Save to file
    with open("passwords.txt", "w") as f:
        for i in range(num):
            f.write(generate_password(length, use_digits, use_symbols) + "\n")

    print("\nPasswords saved to passwords.txt")

except ValueError:
    print("Please enter valid numbers.")