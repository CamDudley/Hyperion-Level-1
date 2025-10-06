
#========The beginning of the class==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        
        #Initialzing
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        #Returns the cost of the shoe when called
        return self.cost
      
    
    def get_quantity(self):
       #Returns the amount of stock
       return self.quantity

    def __str__(self):
       return f'''The shoe named {self.product} is from the country {self.country}, 
       its code is {self.code} it costs {self.cost} and there is {self.quantity} in
       stock.'''


#=============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoe_list = []


#==========Functions outside the class==============
def read_shoes_data():
    try:
        with open("inventory.txt", "r") as file:
            next(file) #Skip the first line

            for line in file:
                if line:
                    try:
                        country, code, product, cost, quantity = line.split(',') 

                        #Create Shoe Object and add it to the shoe_list
                        shoe = Shoe(country, code, product, cost, quantity)

                        shoe_list.append(shoe)

                    except ValueError:
                        print(f"There is an error on line {line}. It will be skipped")
    #Defensive Programming                 
    except FileNotFoundError:
        print("The file inventory.txt can not be found")
        

#========================================================================================
def capture_shoes():
    try:
        print("\nPlease enter the details of the shoe:")
        country = input("COUNTRY: ")
        code = input("CODE:")
        product = input("NAME OF SHOE:")

        #Defensive Programming loop
        while True:
            try:
                quantity = int(input("QUANTITY:"))
                cost = float(input("COST:"))
                break

            except ValueError:
                print("Please Enter a Valid number")
        
        #Add to list
        shoe = Shoe(country, code, product, cost, quantity)

        shoe_list.append(shoe)
        print("Shoe has been added to the stock list")

    except Exception as Error:
        print(f"Error: {Error}")

#========================================================================================

def view_all():
    for shoe in shoe_list:
        print(shoe)

#========================================================================================

def re_stock():
    #Find the shoe with the lowest quantity and let the user update it
    
    if not shoe_list:
        print("No shoes in the inventory.")
        return

    # Find the shoe with the lowest quantity
    least_shoe = min(shoe_list, key=lambda shoe: shoe.quantity)

    #Allow user to restock the shoe
    while True:
        add_stock = int(input(f"How many {least_shoe.product} would you like to restock?"))

    #Add the stock to the inventory list       
        if add_stock > 0:
            least_shoe.quantity += add_stock
            print(f"There is {least_shoe.quantity} units of {least_shoe.product}.")

            try:
                with open("inventory.txt", "w") as file:
                    #Rewrite the Header
                    file.write("Country,Code,Product,Cost,Quantity\n")

                for shoe in shoe_list:
                 file.write(f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n")
                print("Inventory file has been updated.")   
                break

            except Exception as error:
                print(f"Error updating file: {error}")
        else:
            print("No changes made to stock.")

#========================================================================================

def search_shoe():
    #Search for a shoe by its code.
    if not shoe_list:
        print("No shoes in the inventory.")
        return

    shoe_code = input("Enter the shoe code: ")

    for shoe in shoe_list:
        if shoe.code == shoe_code:
            return shoe

    print("Shoe not found in the inventory.")
    return None

#========================================================================================
#Calculate the total value for each item
def value_per_item():

    if not shoe_list:
        print("No shoes in the inventory.")
        return

    for shoe in shoe_list:
        value = shoe.cost * shoe.quantity
        print(f"{shoe.product} - Total Value: {value}")

#========================================================================================
def highest_qty():

    if not shoe_list:
        print("No shoes in the inventory.")
        return

    try:
        highest_shoe = max(shoe_list, key=lambda shoe: shoe.quantity)
        print(f"The shoe with the highest quantity is {highest_shoe.product}")

    except Exception as error:
        print(f"An error occurred: {error}")


#==========Main Menu=============
def main_menu():
    
    read_shoes_data()
    
    while True:
        print("\n--- Shoe Inventory System ---")
        print("1. View All Shoes")
        print("2. Capture Shoe Data")
        print("3. Restock Shoes")
        print("4. Search for a Shoe")
        print("5. Calculate Value per Item")
        print("6. Show Highest Quantity Shoe")
        print("7. Exit")

        choice = input("Please select an option (1-7): ")

        if choice == '1':
            view_all()
        elif choice == '2':
            capture_shoes()
        elif choice == '3':
            re_stock()
        elif choice == '4':
            search_shoe()
        elif choice == '5':
            value_per_item()
        elif choice == '6':
            highest_qty()
        elif choice == '7':
            print("Exiting")
            break
        else:
            print("Invalid choice")

#========================================================================================

print("\nWELCOME!\n")
main_menu()