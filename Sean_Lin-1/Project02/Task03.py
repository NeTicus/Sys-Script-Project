import os
import shelve   # Shelve module from lecture 14
import sys

# The Zoo Management System is a Python-based application that manages user 
# authentication, zoo creation, and animal records using the shelve module for data 
# persistence. The system allows admin users to create and manage a zoo, including 
# adding, viewing, and deleting animals. Non-admin users can only view animals. User 
# authentication is based on usernames and passwords, and the system 
# ensures that only authorized users can manage the zoo or user accounts. Data is loaded 
# and saved from a shelve file, ensuring persistence between program runs.
# FYI ONLY ADMIN PART WORKS (ADMIN USER IS Sean, PASSWORD IS Abcdefg4)

# Dictionary from lecture 16 used to store data
data = {
    "users" : {},
    "zoo" : {},
    "animals" : {}
}

# Load data from shelve
def load_data(file_name):
    # Checks if file exists then opens the shelve file and updates data dictionary with the saved data
    if os.path.exists(file_name):   # os.path.exists from lecture 14
        with shelve.open(file_name) as db:
            data.update(db.get("data", {})) # Dictionary update method from https://www.w3schools.com/python/ref_dictionary_update.asp
    else:
        print(f"File {file_name} does not exist. Starting with empty data.")

# Save data to shelve
def save_data(file_name):
    # Opens the shelve file and saves the data dictionary into the file
    with shelve.open(file_name) as db:  # shelve.open from lecture 14is
        db["data"] = data
    print("Data saved.")

def validate_usernames(username):
    return username.isalpha # is.alpha method from lecture 16

def validate_password(password):
    # Check if the password is alphanumeric and has at least 6 characters
    if len(password) < 6:
        print('Password length should be at least 6 characters.')
        return False
    if len(password) > 20:
        print('Password length should not exceed 20 characters.')
        return False
    
    # Check if password is alphanumeric (only letters and numbers, no special characters)
    if not password.isalnum():  # isalnum method from lecture 16, if not from https://www.geeksforgeeks.org/python-if-with-not-operator/
        print('Password should contain only letters and numbers.')
        return False
    
    # Ensure password has at least one uppercase and one lowercase letter
    if not any(char.isupper() for char in password):    # isupper and islower from lecture 16
        print('Password should have at least one uppercase letter.')
        return False
    if not any(char.islower() for char in password):
        print('Password should have at least one lowercase letter.')
        return False
    
    return True
    

def authenticate_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    user = data["users"].get(username)  # Retrieves user data from "users" dictionary
    if user and user["password"] == password:   # Checks if user exists and the passwords both match
        return username, user["role"]
    print("Authentication failed.")

def create_admin_user():
    while True: # while loop from lecture 11
        username = input("Enter admin username: ")
        if not validate_usernames(username): continue
        password = input("Enter admin password: ")
        if not validate_password(password): continue
        data["users"][username] = {"password": password, "role": "admin"}   # Adds user into the dictionary
        print(f"Admin user '{username}' created.")
        break

# Manage user accounts (add, view, delete users)
def manage_users():
    username, role = authenticate_user()
    if not username:
        return  # Authentication failed, exit function
    if role != "admin":
        print("Only admin users can manage user accounts.")
        return
    
    while True: 
        print("\n1. Add User")
        print("-----------------------------------------------------")
        print("\n2. View Users")
        print("-----------------------------------------------------")
        print("\n3. Delete User")
        print("-----------------------------------------------------")
        print("\n4. Return")
        print("-----------------------------------------------------")
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_user()
        elif choice == "2":
            view_users()
        elif choice == "3":
            delete_user()
        elif choice == "4":
            break  # Return to the main menu
        else:
            print("Invalid choice. Please select again.")

# Add a new user 
def add_user():
    while True:
        username = input("Enter username: ")
        if not validate_usernames(username):
            print("Invalid username. Only letters are allowed.")
            continue
        
        password = input("Enter password: ")
        if not validate_password(password):
            continue  # Continue if password validation fails
        
        role = input("Enter role (admin/standard): ").lower()
        if role not in ["admin", "standard"]:
            print("Invalid role. Please enter 'admin' or 'standard'.")
            continue
        
        data["users"][username] = {"password": password, "role": role}
        print(f"User '{username}' with role '{role}' created.")
        break

# View all users in the system
def view_users():
    if not data["users"]:
        print("No users available.")
        return
    print("\nCurrent Users:")
    for username, user_info in data["users"].items():   # Iterates through users and displays their data, for loop from lecture 11
        print(f"Username: {username}, Role: {user_info['role']}")

# Delete a user
def delete_user():
    username = input("Enter username to delete: ")
    if username in data["users"]:
        del data["users"][username]
        print(f"User '{username}' has been deleted.")
    else:
        print("User not found.")

def add_animal():
    name = input("Enter animal name: ")
    if not name.isalpha():
        print("Animal name must contain only letters.")
        return
    tag = input("Enter animal tag: ")
    if not tag.isalnum():
        print("Tag must contain letters and numbers.")
        return
    data["zoo"]["animals"][tag] = name  # Adds the animal to the dictionary
    print(f"Animal '{name}' with tag '{tag}' added.")

def manage_zoo():
    username, role = authenticate_user()
    if not username: return
    if role != "admin":
        print("Only admin users can manage the zoo.")
        return
    if not data["zoo"]:
        name = input("Enter zoo name: ")
        data["zoo"] = {"name": name, "animals": {}}
        print(f"Zoo '{name}' created.")
    while True:
        print("\n1. Add Animal")
        print("-----------------------------------------------------")
        print("\n2. View Animal")
        print("-----------------------------------------------------")
        print("\n3. Delete Animal")
        print("-----------------------------------------------------")
        print("\n4. Exit")
        print("-----------------------------------------------------")
        choice = input("Choose an option: ")
        if choice == "1": add_animal()
        elif choice == "2": view_animal()
        elif choice == "3": delete_animal()
        elif choice == "4": break

# View animal by tag
def view_animal():
    tag = input("Enter animal tag to view: ")
    animal = data["zoo"]["animals"].get(tag)
    if animal:
        print(f"Animal: {animal}")
    else:
        print("Animal not found.")

# Delete animal from the zoo
def delete_animal():
    tag = input("Enter animal tag to delete: ")
    if tag in data["zoo"]["animals"]:
        del data["zoo"]["animals"][tag]
        print(f"Animal with tag '{tag}' deleted.")
    else:
        print("Animal not found.")

def main():
    if len(sys.argv) != 2:
        print("Usage: python Task03.py <data_file>")
        sys.exit(1)
    
    file_name = sys.argv[1]
    load_data(file_name)

    # Check if users exist, if not, prompt to create an admin
    if not data["users"]:
        print("No users found. An admin user needs to be created first.")
        create_admin_user()
    
    while True:
        print("\nZoo Management System")
        print("-----------------------------------------------------")
        print("\n1. Manage Zoo")
        print("-----------------------------------------------------")
        print("\n2. Manage Users")
        print("-----------------------------------------------------")
        print("\n3. Exit")
        print("-----------------------------------------------------")
        choice = input("Choose an option: ")
        if choice == "1":
            manage_zoo()
        elif choice == "2":
            manage_users()
        elif choice == "3":
            save_data(file_name)
            print("Exiting.")
            break
    
if __name__ == "__main__":
    main()
