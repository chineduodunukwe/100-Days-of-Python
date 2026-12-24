import string, secrets, random

print('Welcome to the pypassword generator!')

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation


# Hard level practice ---------------------------------------------------------------

nr_passwords = int(input("How many passwords would you like to generate?\n"))
nr_letters = int(input("how many letters would you like to use?\n"))
nr_numbers = int(input("how many numbers would you like to use?\n"))
nr_symbols = int(input("how many symbols would you like to use?\n"))



if nr_passwords <= 0 or nr_letters < 0 or nr_numbers < 0 or nr_symbols < 0:
    print("you have enter an invalid number of passwords")

else:
    for i in range(nr_passwords):
        password = []
        for char in range(0, nr_letters):
            password.append(secrets.choice(letters))

        for char in range(0, nr_numbers):
            password.append(secrets.choice(numbers))

        for char in range(0, nr_symbols):
            password.append(secrets.choice(symbols))

        secrets.SystemRandom().shuffle(password)

        generated_password = ''.join(password)

        print(f"Your generated password is: {generated_password}")










