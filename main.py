import re

#Clear the Files

records = open("records.txt", "w")
records.write("")

# Vars
orderNum = 100000
name = ''
email = ''
quantity = ''

# **************************************************************************************
#                                Menu Outputs
# **************************************************************************************

# Add Records --------------------------------------------------------------------
def addRecords():
    if orderNum > 999999:
        print("No more six-digit registration IDs are available.")
        return
    while True:
        try:
            name = input("Please enter the attendee name:\n").strip()
            if len(name) > 20 or not re.fullmatch(r"[A-Za-z][A-Za-z '-]*", name):
                raise ValueError
            break
        except ValueError:
            print("Enter a name using 1-20 letters, spaces, hyphens or apostrophes.\n")
    while True:
        try:
            email = input("Please enter the attendee email:\n").strip()
            if len(email) > 25 or not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9]+([.-][A-Za-z0-9]+)*\.[A-Za-z]{2,}", email):
                raise ValueError
            if email.startswith(".") or ".@" in email or ".." in email:
                raise ValueError
            break
        except ValueError:
            print("Enter a valid email address of 25 characters or fewer.\n")
    while True:
        try:
            quantity = int(input("Please enter the number of gaming-event tickets (1-10):\n"))
            if quantity < 1 or quantity > 10:
                raise ValueError
            break
        except ValueError:
            print("Enter a whole number of tickets from 1 to 10.\n")
    records = open("records.txt", "a")
    records.write(f"{orderNum:5}{name:20}{email:25}{quantity:10}\n")
    records.close()
    print(f"Gaming-event sign-up added. Registration ID: {orderNum}")



# View Records --------------------------------------------------------------------
def viewRecords():
    records = open("records.txt", "r")
    print("\n\n\n\n")
    print("Gaming-event sign-ups")
    print(f"{'ID':6}{'Attendee':20}{'Email':25}{'Tickets':>10}")
    print(records.read())
    records.close()
    print("\n\n\n\n")


# Search Record by ID --------------------------------------------------------------------
def searchRecords():
    while True:
        try:
            search = input("Please enter the registration ID for your gaming-event sign-up:\n").strip()
            if not re.fullmatch(r"[1-9][0-9]{5}", search):
                raise ValueError
            break
        except ValueError:
            print("Enter a six-digit registration ID, such as 100000.\n")

    records = open("records.txt", "r")
    found = False
    for line_num, line in enumerate(records.readlines()):
        if search == line[0:6]:
            found = True
            print(f"\n\n{line}")
    records.close()
    if not found:
        print("No gaming-event sign-up was found with that registration ID.")



# Update Records --------------------------------------------------------------------
def updateRecords():
        while True:
            try:
                search = input("Please enter the registration ID of the gaming-event sign-up to update:\n").strip()
                if not re.fullmatch(r"[1-9][0-9]{5}", search):
                    raise ValueError
                break
            except ValueError:
                print("Enter a six-digit registration ID, such as 100000.\n")

        #save file as list
        with open("Records.txt", "r") as file:
            lst = file.readlines()
        records = open("records.txt", "r")
        #search for id given
        found = False
        for line_num, line in enumerate(records.readlines()):
            if search == line[0:6]:
                found = True
                records.close()
                #let user confirm
                print(f"\n\n{line}")
                confirm = input("Do you wish to update this gaming-event sign-up? (Y/N):\n").strip()
                while confirm.lower() != "y" and confirm.lower() != "n":
                    print("Please enter Y or N.")
                    confirm = input("Do you wish to update this gaming-event sign-up? (Y/N):\n").strip()
                if confirm.lower() == "y":
                    #take new values
                    while True:
                        try:
                            name = input("Please enter the attendee name:\n").strip()
                            if len(name) > 20 or not re.fullmatch(r"[A-Za-z][A-Za-z '-]*", name):
                                raise ValueError
                            break
                        except ValueError:
                            print("Enter a name using 1-20 letters, spaces, hyphens or apostrophes.\n")
                    while True:
                        try:
                            email = input("Please enter the attendee email:\n").strip()
                            if len(email) > 25 or not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9]+([.-][A-Za-z0-9]+)*\.[A-Za-z]{2,}", email):
                                raise ValueError
                            if email.startswith(".") or ".@" in email or ".." in email:
                                raise ValueError
                            break
                        except ValueError:
                            print("Enter a valid email address of 25 characters or fewer.\n")
                    while True:
                        try:
                            quantity = int(input("Please enter the number of gaming-event tickets (1-10):\n"))
                            if quantity < 1 or quantity > 10:
                                raise ValueError
                            break
                        except ValueError:
                            print("Enter a whole number of tickets from 1 to 10.\n")

                    #update new line in the list
                    lst[line_num] = f"{search:5}{name:20}{email:25}{quantity:10}\n"
                    #write new file using our updated list
                    records = open("records.txt", "w")
                    records.writelines(lst)
                    records.close()
                    print("Gaming-event sign-up updated.")

                    #bugtesting code

                    # records = open("records.txt", "r")
                    # print("\n\n\n\n")
                    # print(records.read())
                    # records.close()
                    # print("\n\n\n\n")

                else:
                    print("Update cancelled.")
        if not found:
            records.close()
            print("No gaming-event sign-up was found with that registration ID.")






# Delete Records --------------------------------------------------------------------
def deleteRecords():
    while True:
        try:
            search = input("Please enter the registration ID of the gaming-event sign-up to delete:\n").strip()
            if not re.fullmatch(r"[1-9][0-9]{5}", search):
                raise ValueError
            break
        except ValueError:
            print("Enter a six-digit registration ID, such as 100000.\n")

    #save file as list
    with open("Records.txt", "r") as file:
        lst = file.readlines()

    found = False
    for line_num, line in enumerate(lst):
        if search == line[0:6]:
            found = True
            print(f"\n\n{line}")
            confirm = input("Do you wish to delete this gaming-event sign-up? (Y/N):\n").strip()
            while confirm.lower() != "y" and confirm.lower() != "n":
                print("Please enter Y or N.")
                confirm = input("Do you wish to delete this gaming-event sign-up? (Y/N):\n").strip()
            if confirm.lower() == "y":
                #remove the matching line and save the remaining list
                lst.pop(line_num)
                records = open("records.txt", "w")
                records.writelines(lst)
                records.close()
                print("Gaming-event sign-up deleted.")
            else:
                print("Deletion cancelled.")
            break
    if not found:
        print("No gaming-event sign-up was found with that registration ID.")


# **************************************************************************************
#                                       Main Menu
# **************************************************************************************
while True:
    print("\n\n=== GAMING EVENT SIGN-UPS ===")
    print("1. Add Sign-up")
    print("2. View Sign-ups")
    print("3. Search Sign-up by Registration ID")
    print("4. Update Sign-up")
    print("5. Delete Sign-up")
    print("6. Exit")
    # Check input
    try:
        choice = int(input("What would you like to do? Choose 1-6:\n "))
        if choice < 1 or choice > 6:
            raise ValueError
    except ValueError:
        print("Please enter a valid menu option from 1 to 6.")
        continue

        # Run function for choice
    if choice == 1:

        addRecords()
    elif choice == 2:
        viewRecords()
    elif choice == 3:
        searchRecords()
    elif choice == 4:
        updateRecords()
    elif choice == 5:
        deleteRecords()
    elif choice == 6:
        records = open("records.txt", "w")
        records.write("")
        break
    orderNum += 1


