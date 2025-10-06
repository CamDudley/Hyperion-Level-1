class Course:
    # Class attribute for the course name
    name = "Fundamentals of Computer Science"

    # Class attribute for the contact website
    contact_website = "www.hyperiondev.com"

    # Method to display contact details
    def contact_details(self):
        print("\nPlease contact us by visiting", self.contact_website)

    #Method to display head office location
    def office_location(self):
        print("The Head Office is located in Cape Town")

class OOPCourse(Course):

    def __init__(self):
        super().__init__()
        self.description = "OOP Fundamentals"
        self.trainer = "Mr Anon A. Mouse"

    def trainer_details(self):
        print(f"This course is about {self.description} and your trainer is {self.trainer}")

    def show_course_id(self):
        print("COURSE ID: 12345\n")

#Creating object of the OOPCourse
course_1 = OOPCourse()

#Calling methods
course_1.contact_details()
course_1.trainer_details()
course_1.show_course_id()
