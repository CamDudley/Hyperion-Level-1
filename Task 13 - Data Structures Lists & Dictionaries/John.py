#Make names a list
names=["john",]


while True:
    #Prompt User to enter a name
    entered=input("Please Enter a Name:").lower()

    #Checking if user is entering a possible name
    if entered.isdigit():
        print("This is not a valid entry")
        continue

    #Adding entered names to list
    names.append(entered)

    if entered == "john":
        print(f"Incorrect Names:{names[1:-1]}")
        break
    
    

        