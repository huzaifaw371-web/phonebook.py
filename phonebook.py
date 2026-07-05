# importing the module
import sys

# this function will be the first to run as soon as the main function executes
def initial_phonebook():
    rows, cols = int(input("please enter initial number of contacts: ")), 5

    # we are collecting the initial number of contacts the user wants to have in the
    # phonebook already. user may also enter 0 if he doesn't wish To enter any.
    phone_book = []
    print(phone_book)
    for i in range(rows):
    print("/nenter contact %d details in the following order (ONLY):" % (i+1))
    print("note: * indicates mandatory fields")
    print(".......................................................................................................................")
    temp = []
    for j in range(cols):
        # we have taken the conditions for value of j only for the personlized fields
        # such as name, number, e-mail id, dob, category etc
        if j == 0:
            temp.append(str(input("enter name*: ")))
            # we need to check if the user has left the name empty as its mentioned that
            # name & number are mandatory fields.
            # so implement a condition to check as below
            if temm[j] == "" or temp[j] == ' ':
                sys.exit("name is a mandatory field. process exiting due to blank field...")
                # this will exit the process if a blank field is encountered.
                if j == 1:
                    temp.append(int(input("enter number*: ")))
                    # we do not have 
           
       
    