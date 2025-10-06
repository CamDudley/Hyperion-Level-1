import math
#Creating a list 
num_list = []

while True:
    num=float(input("Please enter a number"))

    if num == -1:
        print("You have selected the stop number!")
        print(num_list)
        print(f"Your Average is:{Average:.2f}! ")
        continue                                    #I used break at first to end the loop after -1, but it wouldnt go back to asking for inputs, so i used continue so it would continue to the next iteration.
        
    elif num == 0:
        print("0 is an Invalid Number")

    else:
        num_list.append(num)

    Answer_sum=(sum(num_list))
    amount=(len(num_list))
    Average = (Answer_sum/amount)
    
        

