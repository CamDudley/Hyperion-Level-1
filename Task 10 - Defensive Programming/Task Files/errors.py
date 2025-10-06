# This example program is meant to demonstrate errors.
 
# There are some errors in this program. Run the program, look at the error messages, and find and fix the errors.

print("Welcome to the error program")#SYNTAX ERROR no parenthasis
print("\n")

# Variables declaring the user's age, casting the str to an int, and printing the result
age_Str = "24" #SYNTAX ERROR cant use == 

age = int(age_Str) #RUNTIME ERROR because you cant cast a sentance into an integer
print(f"I'm {age_Str} years old.") #RUNTIME ERROR because you cant add an integer to a string, so we must use variable age_Str, and make it one long string

 #SYNTAX ERROR because there is no need for the indentation

 # Variables declaring additional years and printing the total years of age
years_from_now = 3.5         #must store as a integer in order to do maths #RUNTIME ERROR #LOGICAL ERROR as its 3 years and 6 months
total_years = (age + years_from_now)

print (total_years) #SYNTAX ERROR for parenthasis and #LOGICAL ERROR as answer was not deifined

# Variable to calculate the total number of months from the given number of years and printing the result
total_months = (total_years * 12) #RUNTUME ERROR AS TOTAL IS NOT DEFINED
print (f"In 3 years and 6 months, I'll be {total_months} months old") #RUNTIME ERROR AS WE CANT ADD INTEGER TO STRINGS

#HINT, 330 months is the correct answer

