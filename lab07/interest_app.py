import locale

locale.setlocale(locale.LC_ALL, "en_US.UTF-8")
print("Welcome to the interest app!")

while True:
    print()
    print("1. Compute final balance")
    print("2. Compute years to reach a goal")
    print("3. Exit")

    choice = input("What would you like to do? ").strip()

    if choice == "1":
        principal = float(input("How much money are you starting with? "))
        rate = float(input("What is the annual interest rate (in %)? "))
        years = int(input("How many years will the money earn interest? "))

        balance = principal * (1 + rate / 100) ** years

        print("Your final balance will be:", locale.currency(balance))

    elif choice == "2":
        principal = float(input("How much money are you starting with? "))
        goal = float(input("What is your savings goal? "))
        rate = float(input("What is the annual interest rate (in %)? "))

        if goal <= principal:
            print("You have already reached your goal!")
        elif rate <= 0:
            print("The interest rate must be greater than zero.")
        else:
            years = 0
            balance = principal

            while balance < goal:
                balance = balance * (1 + rate / 100)
                years += 1

            print("It will take", years, "years to reach your goal.")
            print("Your final balance will be:", locale.currency(balance))

    elif choice == "3":
        print("Thank you for using the interest app!")
        break

    else:
        print("Invalid choice. Please try again.")
