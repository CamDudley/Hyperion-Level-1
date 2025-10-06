# ===== Importing external modules ===========
from datetime import datetime
import os
# ==== Login Section ====
def Login():
	#Dictionary to store the usr/pass pairs
	details = {} 
	#Access the file where the pairs will be stored
	#Split the username and password and store them as pairs
	try:
		with open("user.txt", "r") as file:
			for line in file:
				#Ignore empty lines or lines with "\n" for example
				if line.strip() == "" or ", " not in line:
					continue
				username, password = line.strip().split(", ")
				details[username] = password
		return details
	#Defensive Programming
	except FileNotFoundError as error:
		print(f"Error:{error}")
#=============================== Define Check Details ========================================
def check_details(details):
	#Ask user for username and password with While loop
	while True:
		username = input("Username: ").lower()

		if username not in details:
			print("\nThis Username can not be found. Please Try Again\n")
			continue

		while True:
			#If username is correct, user is prompted for password   
			password = input("Password: ")

			if details[username] == password:
				print("\n Login Succesful! \n")
				#Break the loop
				return username
		
			#If password is not correct return an error message
			else:
				print("\nInvalid Password. Please Try Again\n")
#=============================== Define Registration =========================================
def register_user(): 
	#This is for Admin only
	#load the details
		details = Login()

		#Process of registraion
		while True:
			username = input("\nNew Username: ").lower()

			# Check if username already exists in user details
			if username in details:
				print("\nThis username already exists. Please try a different one.")
				continue  # Allow the user to try again

			#Ensure new password is the correct selected password
			while True:
				password = input("\nNew Password: ")
				check_password = input("\nRe-Enter New Password:")

				if password == check_password:
					try:
						#If password is succesful append to user.txt file
						with open("user.txt", 'a') as file:

							#Make sure the new user and pass are stored in a new line
							if file.tell() > 0:
								file.write("\n")

							file.write(f"{username}, {password}")
						print("\nSuccesful Registration!")
						break

					#Defensive Programming
					except FileNotFoundError as error:
						print(f"Error: {error}")
					
				
				else:
					print("\nPasswords Do Not Match, Please Try Again")
				#Exit the loop
			break
#=============================== Add Task ====================================================
def add_task():
	#Does the Addition of a new task
	print("\nYou Have Requested to Add a Task")
	#Gather Details of new task
	username = input("Enter the Username of the Person the Task is Assigned to\n Username: ").lower()
	title = input("\nTitle of Task: ")
	description = input("\nDescription: ")
	# Prompt for the due date in YYYY-MM-DD format
	due_date = input("\nDue Date (YYYY-MM-DD): ")
	current_date = input("\nCurrent Date (YYYY-MM-DD): ")
	#Append the tasks.txt with the new task
	try:
		with open("tasks.txt", "a") as file:
			
			#Make sure its stored on a new line
			if file.tell() > 0:
				file.write("\n")
			   
			file.write(f"{username}, {title}, {description}, {due_date}, {current_date}, No")
			print("Task has been succesfully added!")

	#Defensive Programming
	except FileNotFoundError as error:
		print(f"Error: {error}")
#=============================== Viewing all Tasks ===========================================
def view_all_tasks():
	try:
		with open("tasks.txt", "r") as file:
			tasks = file.readlines()
			
			#Check if there is available tasks
			if not tasks:
					print("\n There is no Loaded Tasks\n")
			

			for line in tasks:
				#Split the lines so we can format it correctly
				task_details = line.strip().split(", ")


				if len(task_details) == 6:
					print("\n------------------------------------------------\n")
					print(f"Username: {task_details[0]}")
					print(f"Title: {task_details[1]}")
					print(f"Description: {task_details[2]}")
					print(f"Start Date: {task_details[3]}")
					print(f"Due Date: {task_details[4]}")
					print(f"Completed: {task_details[5]}")
					print("\n------------------------------------------------\n")
				#Defensive Programming
				else:
					print("The File is Incorrectly Formatted")

	#Defensive Programming
	except FileNotFoundError as error:
		print(f"Error: {error}")
#=============================== Mark task as complete =======================================
def mark_as_complete(task_edit, tasks):
	#Marks a selected task as complete and updates the file.
	#Will get a value when called in view my tasks
	task_edit[5] = "Yes" #Completion is in the 6th position
	print("\nTask has been marked as complete.")

	updated_tasks = []
	with open("tasks.txt", "r") as file:
		tasks = file.readlines()

	# Update the task if it matches the task_edit details
	for task in tasks:
		task_details = task.strip().split(", ")
		#Check the first 5 elements are the same
		if task_details[:5] == task_edit[:5]:  
			updated_tasks.append(", ".join(task_edit) + "\n")  #Add the updated task
		else:
			updated_tasks.append(task)  # Keep the original task
	
	# Save the updated tasks back to the file
	with open("tasks.txt", "w") as file:
		file.writelines(updated_tasks)    
#=============================== Editing Tasks ===============================================
def edit_task(task_edit, tasks):
	#User can edit username and due date
	if task_edit[5] == "Yes":
		print("\nThis task has already been completed and cannot be edited.")
		return

	print("\nEdit the following:")
	print("1.Username")
	print("2.Due Date")
	edit_choice = input("Enter 1 to edit Username, 2 to edit Due Date: ")

	if edit_choice == '1':
		new_username = input("Enter new username: ")
		task_edit[0] = new_username
		print("\nThe Username Has been Changed")

	elif edit_choice == '2':
		new_due_date = input("Enter new due date (YYYY-MM-DD): ")
		task_edit[4] = new_due_date
		print("\nDue date updated.")

	# Save the updated tasks back to the file
	with open("tasks.txt", "w") as file:
		for task in tasks:
			task_details = task.strip().split(", ")
			#Ensure the first 5 elements are the same
			if task_details[:5] == task_edit[:5]:  
				file.write(", ".join(task_edit) + "\n")
			else:
				file.write(task)
#=============================== Viewing My Tasks ============================================
def view_my_tasks(user):
	
	print("\n You have selected to see user specific tasks!\n")

	#List to store tasks for the user
	my_tasks = []

	try:
		with open("tasks.txt", "r") as file:
			lines = file.readlines()

			#Check if the file is empty
			if not lines:
				print("\n There is no Loaded Tasks\n")
				return
			
			#Split the lines so we can format it correctly
			for line in lines:
				task_details = line.strip().split(", ")

				#Make sure the task in the file are formatted correctly
				if len(task_details) == 6:
					task_username = task_details[0]

					#Check if task is for correct user
					if user == task_username:
						#Add users tasks to the list
						my_tasks.append(task_details)
				#Defensive Programming
				else:
					print("The File is Incorrectly Formatted")

		#If no tasks for the user
		if not my_tasks:
			print("\nYou have no tasks assigned.\n")
			return 
					  
		#Assigning each task a number
		for index, task in enumerate(my_tasks, 1):
			print(f"Task #{index}")
			print("------------------------------------------------")
			print(f"Username: {task[0]}")
			print(f"Title: {task[1]}")
			print(f"Description: {task[2]}")
			print(f"Start Date: {task[3]}")
			print(f"Due Date: {task[4]}")
			print(f"Completed: {task[5]}")
			print("------------------------------------------------\n")

		while True:
			try:
				# Ask user to choose a task number
				task_num = int(input("Enter the task number you want to select, or -1 to return to the main menu: "))
				
				if task_num == -1:
					return  # Return to the main menu
		
				if 1 <= task_num <= len(my_tasks):
					break  # Valid task number, exit loop

				print("Invalid task number. Please try again.")
			except ValueError:
				print("Invalid input. Please enter a number.")
						
		# Select the task associcated with the number
		selected_task = my_tasks[task_num - 1]  
		
		while True:
			# Ask the user whether they want to mark the task complete or edit it
			action = input("Mark this task as complete (1) or edit it (2)? Enter 1 or 2: ")
			
			if action == '1':
				mark_as_complete(selected_task, my_tasks)  # Mark the task as complete
				break
			elif action == '2':
				edit_task(selected_task, my_tasks)  # Edit the task
				break
			else:
				print("Invalid choice. Returning to menu.")
				return
	#Defensive Programming
	except FileNotFoundError as error:
		print(f"Error: {error}")
#=============================== Viewing Completed Tasks =====================================
def view_complete_tasks():
	#For admins only
	print('''\nAdmin Priviledge\n
		  Viewing Completed Tasks\n
		  ''')
	
	try:
		with open("tasks.txt", "r") as file:
			for line in file:
				task_details = line.strip().split(", ")
				#Checking Task is Complete
				if len(task_details) == 6 and task_details[5].lower() == "yes":
					print("\n===============================================\n")
					print(f"Username: {task_details[0]}")
					print(f"Title: {task_details[1]}")
					print(f"Description: {task_details[2]}")
					print(f"Due Date: {task_details[3]}")
					print(f"End Date: {task_details[4]}")
					print("\n===============================================\n")

	except FileNotFoundError as error:
		print(f"Error: {error}")
#=============================== Deleting Tasks ==============================================
def delete_tasks():
	#Admin Priviledge
	print("\nAdmin has selected to delete a task\n")
	try:
		with open("tasks.txt", "r") as file:
			tasks = file.readlines()

			#Give each line a value so the admin can choose
			for value, line in enumerate(tasks, 1):
				task_details = line.strip().split(", ")
				#Check it is formatted in the txt file correctly
				if len(task_details) == 6:
					print("\n===============================================\n")
					print(f"{value}")
					print(f"Username: {task_details[0]}")
					print(f"Title: {task_details[1]}")
					print(f"Description: {task_details[2]}")
					print(f"Start Date: {task_details[3]}")
					print(f"End Date: {task_details[4]}")
					print(f"Completed: {task_details[5]}")
					print("\n===============================================\n")
			
			task_value_select = int(input("\nWhat Task Would You Like To Delete?: "))
			if 1 <= task_value_select <= len(tasks):
				del tasks[task_value_select - 1]
				with open("tasks.txt", "w") as file:
					file.writelines(tasks)
				print("\nTask Deleted Successfully!\n")
			else:
				print("\nInvalid Task Number\n")
	except FileNotFoundError as error:
		print(f"Error: {error}")
#=============================== Define Display Statistics ===================================
def display_statistics():
	# Check if the report files exist
	if not os.path.exists("task_overview.txt") or not os.path.exists("user_overview.txt"):
		print("\nMake sure you have generated the reports first for accurate statistics.")
		generate_reports() #Call the function to generate the reports
		print("Go to the 'generate reports' option to create the reports.")
		return  #Exit the function if reports don't exist
	
	try:
		#Display task overview report
		with open("task_overview.txt", "r") as task_report:
			print("\nTask Overview Report:")
			print(task_report.read())  # Print the content of the task file
		
		#Display user overview report
		with open("user_overview.txt", "r") as user_report:
			print("\nUser Overview Report:")
			print(user_report.read())  # Print the content of the user file

	except FileNotFoundError:
		print("Error: One or both of the report files were not found.")
#=============================== Define Report Generation ===================================
def generate_reports():

	try:
		with open("tasks.txt", "r") as file:
			tasks = file.readlines()

		total_tasks = len(tasks)
		completed_tasks = sum(1 for task in tasks if task.strip().split(", ")[5].lower() == "yes")
		incomplete_tasks = total_tasks - completed_tasks
		overdue_tasks = 0

		#Get today's date for comparison
		today = datetime.today().date()

		for task in tasks:
			task_details = task.strip().split(", ")
			if len(task_details) == 6:
				#Convert the due date from string to a datetime object so we can compare dates
				due_date = datetime.strptime(task_details[4], "%Y-%m-%d").date()
				#Check if task is completed
				completed = task_details[5].lower() == "yes"
				if not completed and due_date < today:
					overdue_tasks += 1

		#Calculate percentages
		if total_tasks > 0:
			incomplete_percentage = (incomplete_tasks / total_tasks) * 100 
			overdue_percentage = (overdue_tasks / total_tasks) * 100 
		else:
			incomplete_percentage = 0.0
			overdue_percentage = 0.0

		#Write task_overview.txt
		with open("task_overview.txt", "w") as file:
			file.write(f"Total Tasks: {total_tasks}\n")
			file.write(f"Completed Tasks: {completed_tasks}\n")
			file.write(f"Incomplete Tasks: {incomplete_tasks}\n")
			file.write(f"Overdue Tasks: {overdue_tasks}\n")
			file.write(f"Percentage of Incomplete Tasks: {incomplete_percentage:.2f}%\n")
			file.write(f"Percentage of Overdue Tasks: {overdue_percentage:.2f}%\n")

		print("\nTask Overview Report Succesfully Stored")

		#Getting User counts for the user overview report.
		try:
			with open("user.txt", "r") as file:
				users = [line.strip().split(", ")[0] for line in file.readlines()]

		except FileNotFoundError:
			print("User file not found.")
			return
		
		#All the counts for the users
		user_task_count = {user: 0 for user in users}
		user_completed_count = {user: 0 for user in users}
		user_overdue_count = {user: 0 for user in users}

		for task in tasks:
			task_details = task.strip().split(", ")
			if len(task_details) == 6:
				user = task_details[0]
				completed = task_details[5].lower() == "yes"
				due_date = datetime.strptime(task_details[4], "%Y-%m-%d").date()

				 # Add the total task count for this user
				user_task_count[user] += 1
		
				# If the task is completed, Add to the user's completed task count
				if completed:
					user_completed_count[user] += 1
				# If the task is not completed and is overdue, Add to the user's overdue task count
				elif due_date < today:
					user_overdue_count[user] += 1

		# Write user_overview.txt
		with open("user_overview.txt", "w") as user_details:
			user_details.write(f"Total Users: {len(users)}\n")
			user_details.write(f"Total Tasks: {total_tasks}\n\n")

			for user in users:
			# Get the total number of tasks assigned to the user
				user_tasks = user_task_count[user]

				# Calculate the percentage of total tasks assigned to this user
				if total_tasks > 0:
					task_percentage = (user_tasks / total_tasks) * 100
				else:
					task_percentage = 0

				# Calculate the percentage of completed tasks for this user
				if user_tasks > 0:
					completed_percentage = (user_completed_count[user] / user_tasks) * 100
				else:
					completed_percentage = 0

				# Calculate the percentage of incomplete tasks for this user
				incomplete_percentage = 100 - completed_percentage

				# Calculate the percentage of overdue tasks for this user
				if user_tasks > 0:
					overdue_percentage = (user_overdue_count[user] / user_tasks) * 100
				else:
					overdue_percentage = 0

				#Appending to user_overview text file
				user_details.write(f"User: {user}\n")
				user_details.write(f"Total Tasks Assigned: {user_tasks}\n")
				user_details.write(f"Percentage of Total Tasks: {task_percentage:.2f}%\n")
				user_details.write(f"Percentage Completed: {completed_percentage:.2f}%\n")
				user_details.write(f"Percentage Incomplete: {incomplete_percentage:.2f}%\n")
				user_details.write(f"Percentage Overdue: {overdue_percentage:.2f}%\n\n")

			print("The Overview report has been stored succesfully!")

	except FileNotFoundError as error:
		print(f"Error: {error}")               
#=============================== Define Menu =================================================
def menu(user):
	#Create a method for the menu so it can be called after login, and easier to read.
	while True:
		# Present the menu to the user and
		# make sure that the user input is converted to lower case.
		#Check if user is admin for privilages
		if user == "admin":
			menu_choice = (
				'''Select one of the following options:
			r - register a user
			a - add task
			va - view all tasks
			vm - view my tasks
			vc - view completed tasks
			del - delete task
			ds - Display Statistics
			gr - Generate Reports
			e - exit
			: '''
			)
		
		else:
			menu_choice = ('''
			Select one of the following options:
			a - add task
			va - view all tasks
			vm - view my tasks
			e - exit
			: ''')
#------------------------------------------------------------------------------
		
		choice = input(menu_choice).lower()

		if choice == "r" and user == "admin":
			register_user()

		elif choice == "a":
			add_task()
		
		elif choice == "va":
			view_all_tasks()
		
		elif choice == "vm":
			view_my_tasks(user)
		
		elif choice == "vc" and user == "admin":
			view_complete_tasks()

		elif choice == "del" and user == "admin":
			delete_tasks()
		
		elif choice == "ds" and user == "admin":
			display_statistics()

		elif choice == "gr" and user == "admin":
			generate_reports()

		elif choice == 'e':
			print('Goodbye!!!')
			exit()

		else:
			print("You have entered an invalid input. Please try again")



details = Login()
user = check_details(details)
menu(user)