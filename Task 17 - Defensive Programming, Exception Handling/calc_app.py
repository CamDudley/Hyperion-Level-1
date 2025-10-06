import os
import math


##############################################################################
#Create a function to perform the calculations

def calculations():
    try:
        num1 = float(input("\nPlease Provide a number:     "))
        num2 = float(input("\nPlease Provide a 2nd number:     "))
        operation = input("\nPlease Provide an operation (+ , - , * , /):      ")

        if operation == "+":
            answer = (num1 + num2)
            print(answer)
    
        elif operation == "-":
            answer = (num1 - num2)
            print(answer)
    
        elif operation == "/":
            if num2 == 0:
                print()
                print("\nYou can not divide by 0!\n")
                return
            answer = (num1/num2)
            print(answer)

        elif operation == "*":
            answer = (num1 * num2)
            print(answer)
        
        else:
            print("Please Select a valid operation.")
            return
        

        #Append to the txt file
        equation = (f"{num1}  {operation}  {num2} = {answer}")
        


        with open("equations.txt",'a+') as maths:

            maths.write(f"{equation}\n")
    
    except Exception as error:
        print("\nPlease enter a valid value\n")
        print(error)



############################################################################
#Easier to access display previous equations

def prev_equations():
    try:
        if not os.path.exists("equations.txt"):
            print("\nCould not find any previous equations!\n")


        with open("equations.txt", "r") as maths:
            print("CALCULATIONS:\n")

            for line in maths:
                print(line)


            
    except Exception as error:
        print("\nThe File was not found\n")
        print(error)


#############################################################################
#Main loop for the calculator

while True:
    print("\nPlease select an option (1-3)\n")
    print("1. Would you like to perform a calculation?")
    print("2. Would you like to see previous calculations?")
    print("3. Exit")
    select = input("\nYour Choice:     ")

    if select == "1":
        calculations()
    
    elif select == "2":
        prev_equations()

    elif select == "3":
        print("\n******* THANK YOU! *******\n")
    
    else:
        print("\nPlease select a valid option (1-3)\n")






    