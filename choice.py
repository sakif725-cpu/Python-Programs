
choice = input("Do you want to install the program? (y/n): ")
if choice == "":
    print("No entry recorded!")
elif choice == 'y':
    print("Installing <program_name>")
elif choice == 'n':
    print("Installation aborted!")
else:
    print("Invalid entry")