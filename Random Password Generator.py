import random
print("Welcome to the Random Password Generator")
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
length = int(input("Enter the desired length of your password: "))
password = ''.join(random.choice(characters) for i in range(length))
print("Your generated password is:", password)