print("WELCOME TO PERSONAL USERNAME GENERATOR")

first_name = input("What is your first name?\n").title()
last_name = input("What is your last name?\n").title()

while True:
    try:
        year = int(input("What is your age?\n"))
        if year <= 0:
            continue
        break
    except ValueError:
        print("Please enter a valid integer")

print(f"Username is {first_name}_{last_name}_{year}")