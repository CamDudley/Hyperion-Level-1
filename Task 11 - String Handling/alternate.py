#Request input
task_string=input("Please Enter a Word or Sentance!:").lower()

new_string="".join(
    task_string[i].upper() if i % 2 == 0

    else
        task_string[i] for i in range(len(task_string))
)

print(new_string)

big=task_string.split()

new_string2=" ".join(
    big[i].upper() if i % 2 == 1

    else
        big[i] for i in range(len(big))
)

print(new_string2)
#I just copied and pasted changing i % 2 ==
#I had to use Chat gpt because i didnt understand the else statement, we need it because i wouldnt exist without it.