#Read Data from DOB.txt
#Print out names, and then Birthdate, with titles.
import os
print(os.path.exists("DOB.txt"))
print(os.getcwd())

Names=[]
Birthdays=[]

with open("DOB.txt","r+") as f:
    for line in f:
        indices=line.split()
        name=" ".join(indices[:2])
        birthday=" ".join(indices[2:])

        Names.append(name)
        Birthdays.append(birthday)

print("NAME")
print("\n".join(Names))
print()
print("BIRTHDAYS")
print("\n".join(Birthdays))