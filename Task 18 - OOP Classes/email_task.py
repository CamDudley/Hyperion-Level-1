# --- OOP Email Simulator --- #

# --- Email Class --- #
class Email():
    def __init__(self, email_address,subject_line,email_content):
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False

    def mark_as_read(self):
        self.has_been_read = True

#################################################################################################
# --- Functions --- #
# Build out the required functions for your program.

def populate_inbox():
    inbox.append(Email("Legolas@gmail.com" , "Helms Deep" , "I killed 36 orcs"))
    inbox.append(Email("Gimli@gmail.com" , "Orcs" , "I killed 37 Orcs"))
    inbox.append(Email("Frodo@gmail.com" , "The Ring" , "The Journey is going well"))
    

###################################################################################################
def list_emails():
    for index, email in enumerate(inbox):
        print(f"{index}   {email.subject_line}")
    
#################################################################################################


def read_email(index):
    email = inbox[index]
    if index >= 0:
        print(("\n EMAILS: \n"
                f"{email.email_address}\n" 
                f"{email.subject_line}\n"
                f"{email.email_content}"
                ))
        
        print(f"\nEmail from {email.email_address} has been marked as read!")
                                        
        email.mark_as_read()
    else:
        print("Incorrect Index")

#################################################################################################

def view_unread_emails():

    unread_emails = [(index, email) for index, email in enumerate(inbox) 
                     if not email.has_been_read
                     ]
    
    if unread_emails:
        print()
        print("Unread Emails:\n")
        for index, email in unread_emails:
            print(f"{index}.  {email.subject_line}\n")

    else:
        print("You are up to date!\n")

#################################################################################################
    
# --- Lists --- #
inbox = []

# --- Email Program --- #
# Calling the function to populate the inbox
populate_inbox()


while True:
    try:
        user_choice = int(
        input(
            """\nWould you like to:
        1. Read an email
        2. View unread emails
        3. Quit application

        Enter selection: """
            )
        )
    
        if user_choice == 1:
            list_emails()
            try:

                choice = int(input("\nPlease elect an email you would like to read:    "))
                read_email(choice)
            
            except IndexError:
                print("\nPlease Choose a valid number!")

        elif user_choice == 2:
            view_unread_emails()

        elif user_choice == 3:
            print("\nThank you!")
            break

        else:
            print("Oops - incorrect input.\n")

    except ValueError:
        print("Please choose a correct option (1-3)\n")

#################################################################################################
