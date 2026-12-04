
# Vars
orderNum = 100000
# Variables x y and z are placeholders for the information
# stored in the records file until we decide on a theme, then
# they will be renamed appropriately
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
            print("Please enter a email price.\n")
    while True:
        try:
            quantity = int(input("Please enter quantity for record:\n"))
            break
        except ValueError:
            print("Please enter a quantity price.\n")

    records = open("records.txt", "w")
    records.write(f"{orderNum:5}{name:20}{email:25}{quantity:10}")
    records.close()
    records = open("records.txt", "r")
    records.readline()
    records.close()



# View Records --------------------------------------------------------------------
def viewRecords():
    # Code
    print("2")


# Search Record by ID --------------------------------------------------------------------
def searchRecords():
    # Code
    print("3")


# Update Records --------------------------------------------------------------------
def updateRecords():
    # Code
    print("4")


# Delete Records --------------------------------------------------------------------
def deleteRecords():
    # Code
    print("5")


# **************************************************************************************
#                                       Main Menu
# **************************************************************************************
while True:
    print("=== MENU ===")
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
            break
    orderNum += 1


