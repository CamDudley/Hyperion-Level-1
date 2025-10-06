#Create tuple with random jokes
import random

jokes = [("Why Did the Scarecrow win an award?", "Because he was outstanding in his field"),
         ("Why did the tomato turn red?", "Because he saw the sald dressing"),
         ("What do you call a fake noodle?", "An Impasta!"),
         ("Why dont scientists trust atoms?", "Because they make up everything!"),
         ("What do you call a sleeping bull?", "A bulldozer!"),]


#Create a loop so the generator keeps asking
while True:
    print()
    print()
    request=input("Type Joke for a random joke:......").lower()
    joke, punchline = random.choice(jokes)

#Ensuring the user types joke!

    if request == "joke":
        print(f"\n  {joke}")
        input("\n  Press enter for the punch!........")
        print(f"\n  {punchline}")

    else:
        print()
        print()
        print("You didnt type joke!!!")



