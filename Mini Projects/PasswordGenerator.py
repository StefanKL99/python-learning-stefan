# Random Password Generator, based on user preferences.
# collect user preferences:
# - length
# - must contain uppercase
# - must contain special character
# - must contain digits

# create ALL available characters
# randomly pick characters up to the length
# ensure we have at least one of each character type
# ensure length is valid

import random
import string # this will give us access to all of the characters 

def generate_password():
    length = int (input("Enter desired password length: ").strip()) # converts string to an integer
    include_uppercase = input("Include uppercase letters? (yes/no): ").strip().lower()
    include_special = input("Include special characters? (yes/no): ").strip().lower()
    include_digits = input("Include digits? (yes/no): ").strip().lower()

    if length < 4: # giving it a minimum length of 4 characters.
        print("Password length must be at least 4 characters.")
        return # exits the function and takes you back to the line they called it. So wont run after this line.
    
    lower = string.ascii_lowercase # gives you all the lowercase letters
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else "" # this means it'll be an empty string or all the uppercase characters.
    special = string.punctuation if include_special == "yes" else "" # this means it'll be an empty string or all the special characters.
    digits = string.digits if include_digits == "yes" else "" # this means it'll be an empty string or all the digits.
    all_characters = lower + uppercase + digits

    # this is to make sure we have at least 1 uppercase, special and digit, which will be added within the password length
    required_characters = []
    if include_uppercase == "yes":
        required_characters.append(random.choice(uppercase))
    if include_special == "yes":
        required_characters.append(random.choice(special))
    if include_digits == "yes":
        required_characters.append(random.choice(digits))

    remaining_length = length - len(required_characters) # remaining no of characters we need to generate
    password = required_characters # this is the current password

    for _ in range(remaining_length): # this will have the loop running however many characters are left to pick. _ = undefined.
        character = random.choice(all_characters)
        password.append(character)

    random.shuffle(password) # this will shuffle the order of the password characters.
    str_password = "".join(password) # to convert to a string. .join will take a list and combine the elements.
    return str_password # returns password back to the user


password = generate_password() 
print(password)
