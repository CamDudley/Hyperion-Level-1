# Requests input from users
# Defines hotel cost function
def hotel_cost(num_nights):
    '''Calculate the total cost of hotel stay
        
        Parameters:
         Number of nights (Integer) multiplied by R500 (Cost per Night) 
    
        Return:
        float: total cost'''
    
    return num_nights * 500

# Defines total plane cost
def plane_cost(city_flight):
    '''Calculate the total flight cost
        
        Parameters:
        Which City was Chosen
        
        Return:
        Total cost'''
    
    if city_flight == 1:
        return 1500
    elif city_flight == 2:
        return 4500
    elif city_flight == 3:
        return 2000
    elif city_flight == 4:
        return 7000
    else:
        return 0

# Defines the total cost of the car rental
def car_rental(rental_days):
    '''Calculate the total cost of renting a car
    
        Parameters: 
        Amount of days renting 

        Return:
        Rental days times rental cost'''
    
    return rental_days * 300

def holiday_cost(num_nights, city_flight, rental_days):
    '''Calculate total cost of holiday
        
        Parameters:
        int(num_nights)
        int(city_flight)
        int(rental_days)
        
        Return:
        Total holiday cost'''
    
    cost = plane_cost(city_flight) + car_rental(rental_days) + hotel_cost(num_nights)
    return cost

# Asks for input on number of nights and rental days
num_nights = int(input("How many nights will you be staying?: "))
rental_days = int(input("How many days would you like to rent a car?: "))

# Asks for input on destination city
while True:
    city_flight = int(input("Type a number for what city you will be flying to:\n"
                           "1. Johannesburg\n"
                           "2. Cape Town\n"
                           "3. Durban\n"
                           "4. Maputo\n"
                           "Please Select a Number: "))
    
    if city_flight in [1, 2, 3, 4]:
        break
    else:
        print("Please Select a Valid Number")

# Calculates total holiday cost
total = holiday_cost(num_nights, city_flight, rental_days)

# Maps city number to name for output
city_names = {1: "Johannesburg", 2: "Cape Town", 3: "Durban", 4: "Maputo"}
city_name = city_names[city_flight]

# Prints detailed holiday cost breakdown
print("\nHoliday Cost Breakdown:")
print(f"Destination: {city_name}")
print(f"Hotel Cost ({num_nights} nights at R500/night): R{hotel_cost(num_nights):.2f}")
print(f"Plane Cost: R{plane_cost(city_flight):.2f}")
print(f"Car Rental Cost ({rental_days} days at R300/day): R{car_rental(rental_days):.2f}")
print(f"Total Holiday Cost: R{total:.2f}")