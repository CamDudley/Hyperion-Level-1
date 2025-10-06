number=int(input("How many students will be registering?"))

with open("reg_form.txt","w+") as f:  
    for i in range(0,number):
        student=input("Student ID:")
        f.write(student + "........" + "\n")

with open("reg_form.txt","r") as f:
    for line in f:
        print(line)  

#There must be an easier way to print, I know it is because it is at the end of the file i cant do it when I first open the file, so I had to open it again.