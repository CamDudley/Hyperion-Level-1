# This example program is meant to demonstrate errors.
 
# There are some errors in this program. Run the program, look at the error messages, and find and fix the errors.

animal ="Lion" #Lion has to be stored as a string (be given a value), otherwise python would not recognize it.
#Runtime Error as animal was not defined
animal_type = "cub"
number_of_teeth = 16

full_spec = f"This is a {animal}. It is a {animal_type} and it has {number_of_teeth} teeth" #need to format so that python knows the variables are within the string.
#Cub and number of teeth should be switched around for it to make sense. #Logical Error as the code would run but not make sense
print(full_spec) #Syntax error no parenthasis

