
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
    while True:
        try:
            name = input("Please enter name for record:\n")
            break
        except ValueError:
            print("Please enter a valid name.\n")
    while True:
        try:
            email = input("Please enter your email for record:\n")
            break
        except ValueError:
            print("Please enter a valid email.\n")
    while True:
        try:
            quantity = int(input("Please enter quantity for record:\n"))
            break
        except ValueError:
            print("Please enter a valid quantity.\n")
    records = open("records.txt", "a")
    records.write(f"{orderNum:5}{name:20}{email:25}{quantity:10}\n")
    records.close()



# View Records --------------------------------------------------------------------
def viewRecords():
    records = open("records.txt", "r")
    print("\n\n\n\n")
    print(records.read())
    records.close()
    print("\n\n\n\n")


# Search Record by ID --------------------------------------------------------------------
def searchRecords():
    while True:
        try:
            search = input("Please enter the ID Number of your order:\n")
            break
        except ValueError:
            print("Please enter a valid ID.\n")

    records = open("records.txt", "r")
    for line_num, line in enumerate(records.readlines()):
        if search in line:
            print(f"\n\n{line}")
    records.close()



# Update Records --------------------------------------------------------------------
def updateRecords():
        try:
            search = input("Please enter the ID Number of the order you'd like to update:\n")
        except ValueError:
            print("Please enter a valid ID.\n")

        #save file as list
        with open("Records.txt", "r") as file:
            lst = file.readlines()
        records = open("records.txt", "r")
        #search for id given
        for line_num, line in enumerate(records.readlines()):
            if search in line:
                records.close()
                #let user confirm
                print(f"\n\n{line}")
                confirm = input("Do you wish to update this record? (Y/N):\n")
                if confirm.lower() == "y":
                    #take new values
                    while True:
                        try:
                            name = input("Please enter name for record:\n")
                            break
                        except ValueError:
                            print("Please enter a valid name.\n")
                    while True:
                        try:
                            email = input("Please enter your email for record:\n")
                            break
                        except ValueError:
                            print("Please enter a valid email.\n")
                    while True:
                        try:
                            quantity = int(input("Please enter quantity for record:\n"))
                            break
                        except ValueError:
                            print("Please enter a valid quantity.\n")

                    #update new line in the list
                    lst[line_num] = f"{search:5}{name:20}{email:25}{quantity:10}\n"
                    #write new file using our updated list
                    records = open("records.txt", "w")
                    records.writelines(lst)
                    records.close()

                    #bugtesting code

                    # records = open("records.txt", "r")
                    # print("\n\n\n\n")
                    # print(records.read())
                    # records.close()
                    # print("\n\n\n\n")








# Delete Records --------------------------------------------------------------------
def deleteRecords():
    # Code
    print("5")


# **************************************************************************************
#                                       Main Menu
# **************************************************************************************
while True:
    print("\n\n=== MENU ===")
    print("1. Add Record")
    print("2. View Records")
    print("3. Search Record by ID")
    print("4. Update Record")
    print("5. Delete Record")
    print("6. Exit")
    # Check input
    try:
        choice = int(input("What would you like to do?:\n "))
    except ValueError:
        print("Please enter a valid menu option.")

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


