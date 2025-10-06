#User Inputs
 
print("Please provide these details!")
name = input("\nNAME:")
age = int(input("\nAGE:"))
hair_colour = input("\nHAIR COLOUR:")
eye_colour = input("\nEYE COLOUR:")

class Adult:

    def __init__(self, name, age, hair_colour, eye_colour):
        self.name = name
        self.age = age
        self.hair_colour = hair_colour
        self.eye_colour = eye_colour
        
    def can_drive(self):
        print(f"\n{self.name} is old enough to drive!")


class Child(Adult):

    def __init__(self, name, age, hair_colour, eye_colour):
        super().__init__(name, age, hair_colour, eye_colour)

    def can_drive(self):
        print(f"\n{self.name} is too young to drive!")


if age >= 18:
    person = Adult(name, age, hair_colour, eye_colour)

else:
    person = Child(name, age, hair_colour, eye_colour)

person.can_drive()