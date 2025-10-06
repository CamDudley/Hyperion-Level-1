born=input("Please provide the year you were born in")
born=int(born)
years_ww2=born-1945

while True:
    #born=input("Please provide the year you were born in:")
    #born=int(born)
    #years_ww2=born-1945

    if born<=2025:
        print(f"WW2 ended {years_ww2} years before your birth")
        break
    else:
        print("Please enter a valid Birth Year")


#Creates an infinite loop because it has nothing stopping the loop.
#The loop is supposed to take the user back to the intitial question
#The Correct logic is shown in the comment.

