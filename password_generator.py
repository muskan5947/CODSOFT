import random
import string

# Ask user for password length
length=int(input("Enter the length of your password: "))

# Define characters and combine all of them
all_chars=string.ascii_letters+string.digits+string.punctuation

#Generate password
password=" "
for i in range(length):
    password=password+random.choice(all_chars)
print("Generated password: ",password)