import math

# Displays options for calculating investment interest or bond repayment
print("Investment - To Calculate the amount of interest you will earn on your loan.")
print("Bond - To Calculate the amount you will have to pay on a home loan.")
print()

while True:
    # Prompts user to select calculation type
    request = input('Enter Either "Investment" or "Bond" from the menu above to proceed: ').lower()
    if request == "investment":
        # Prompts for investment calculation inputs
        print("ENTER FOLLOWING NUMBERS WITHOUT SYMBOLS")
        print()

        principal = float(input("DEPOSIT AMOUNT: "))
        percent = float(input("INTEREST RATE: "))
        years = int(input("NUMBER OF YEARS: "))
        # Loops until valid interest type is selected
        while True:
            interest = input("Simple or Compound: ").lower()
            if interest == "simple":
                answer = principal * (1 + ((percent / 100) * years))
                print(f"You will earn R{answer:.2f} on your loan!")
                break
            elif interest == "compound":
                answer = principal * math.pow(1 + (percent / 100), years)
                print(f"You will earn R{answer:.2f} on your loan!")
                break
            else:
                print("Please Enter Either Simple or Compound")
                print()
        break
    # Handles bond repayment calculation
    elif request == "bond":
        # Prompts for bond calculation inputs
        print("ENTER THE FOLLOWING NUMBERS WITHOUT SYMBOLS")
        print()

        present_value = float(input("Present Value: "))
        percent = float(input("INTEREST RATE: "))
        months = int(input("NUMBER OF MONTHS: "))
        # Converts annual interest rate to monthly
        percent = ((percent / 100) / 12)
        # Calculates monthly bond repayment
        answer = (percent * present_value) / (1 - (1 + percent) ** (-months))
        print(f"Your Amount Payable is R{answer:.2f}")
        print()
        break
    # Re-prompts if invalid selection
    else:
        print("Please Enter Either Bond or Investment")
    # Formats output to two decimal places for readability