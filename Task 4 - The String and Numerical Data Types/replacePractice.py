sentance = "The!quick!brown!fox!jumps!over!the!lazy!dog."

sentance = sentance.replace("!", " ")

print(sentance)

sentance = sentance.upper()

print(sentance)

print(sentance[::-1])

str_manip = input("Please Enter A Sentance: ")

print(len(str_manip))

print(str_manip.replace(str_manip[-1::],"@"))

print(str_manip[-1:-4:-1])

print(str_manip[-2::1] + str_manip[:3:1])

while True:
    try:
        int1 = int(input("Pick a Number: "))
        int2 = int(input("Pick a 2nd Number: "))
        int3 = int(input("Pick a 3rd Number: "))
        
        numbers_list = [int1,int2,int3]

        print(sum(numbers_list))
            
        print(int1-int2)

        print(f"Multiplicaton {int3*int1}")

        print(sum(numbers_list)/int3)
        break
    
    except ValueError:
        print("Pick a valid number")

    

