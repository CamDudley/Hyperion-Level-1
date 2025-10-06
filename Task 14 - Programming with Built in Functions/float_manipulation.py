#Create Loop so It will ask for 10 inputs
#Create list for the floats
import statistics
numbers = []

for i in range(10):
    flo=float(input("Please enter a valid float or integer:"))

    numbers.append(flo)

#Total Sum
total = (sum(numbers))

#Finding the Index
maxi = (max(numbers))
mini = (min(numbers))
i_max = numbers.index(maxi)
i_mini = numbers.index(mini)

#Calculating Average
average = ((sum(numbers)) / 10)

#Calculating Median
med = statistics.median(numbers)

#Printing it all
print(f"The total sum is: {total}")
print(f"The maximum is {maxi} and its index is {i_max}")
print(f"The minimum is {mini} and its index is {i_mini}")
print(f"The average is {average:.2f}")
print(f"The median is {med}")

    

        