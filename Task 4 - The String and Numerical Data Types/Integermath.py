#I couldnt understand why my sum didnt work until i realized that my variables were storing as strings
#I also had to google to find out that sum only works with a list[]
int1=int(input("Enter a Integer"))
int2=int(input("Enter a 2nd Integer"))
int3=int(input("Enter a 3rd Integer"))
print(int1,int2,int3)
print(sum([int1,int2,int3]))
print(int2-int1)
print(int3*int1)
print(sum([int1,int2,int3])/int3)