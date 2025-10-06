#Creating List of menu items
menu = ["Cake","Sandwich","Coke","Coffee"]

#Creating Dictionary
stock = {"Cake":24,"Sandwich":30,"Coke":40,"Coffee":89}

#Creating Price Dictionary
price = {"Cake":5.99,"Sandwich":10,"Coke":8,"Coffee":5}

item_value=0

#Looping through the menu
for items in menu:
   value = (stock[items]*price[items])
   item_value += value

print(f"Total Stock Value is: R{item_value}")
    