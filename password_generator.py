import random
import string

def generate_password(length):
    # Characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Ask user for desired password length
try:
    length = int(input("Enter the desired password length: "))
    
    if length <= 0:
        print("Length must be a positive number.")
    else:
        # Generate and display the password
        password = generate_password(length)
        print("Generated Password:", password)

except ValueError:
    print("Please enter a valid number.")
