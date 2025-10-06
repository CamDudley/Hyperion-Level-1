swim_time = int(input("What was your swim time in minutes?"))
cycle_time = int(input("What was your cycle time in minutes? "))
run_time = int(input("What was your run time in minutes?"))
total_time = sum([swim_time,cycle_time,run_time])
print(f"Your Total Time was {total_time} minutes!")
colours = 100
half_colours = 105
scroll = 110
if total_time<=colours:
    print("Award:Pronvincial Colours")
elif total_time<=half_colours:
    print("Award:Provincial Half Colours")
elif total_time<=scroll:
    print("Award:Provincial Scroll")
else:
    print("No Award")
