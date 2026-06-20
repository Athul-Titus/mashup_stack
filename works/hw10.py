#Student name tracker(hw10)
import os

filename = "students.txt"


if os.path.exists(filename):
    print("Existing student names in the file:")
    with open(filename, "r") as file:
        existing_names = file.readlines()
        for name in existing_names:
            print(name.strip())
else:
    print("No existing file found. A new one will be created.")


try:
    count = int(input("\nHow many student names do you want to add? "))
    new_names = []
    for i in range(count):
        name = input(f"Enter name {i+1}: ")
        new_names.append(name.strip())

    
    with open(filename, "a") as file:
        for name in new_names:
            file.write(name + "\n")

    
    print("\nUpdated list of all student names:")
    with open(filename, "r") as file:
        all_names = file.readlines()
        for name in all_names:
            print(name.strip())

except ValueError:
    print("Please enter a valid number.")
