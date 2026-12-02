import os
 
def protect_file():
    file_name = input("Enter file name: ")
 
    if not os.path.exists(file_name):
        print("File not found!")
        return
 
    password = input("Set a password to protect the file: ")
 
    lock_file = file_name + ".lock"
 
    with open(lock_file, "w") as file:
        file.write(password)
 
    print(f"\n✅ '{file_name}' is now protected.")
    print("Password information saved successfully.")
 
def access_file():
    file_name = input("Enter file name: ")
    password = input("Enter password: ")
 
    lock_file = file_name + ".lock"
 
    if not os.path.exists(lock_file):
        print("File is not protected.")
        return
 
    with open(lock_file, "r") as file:
        saved_password = file.read()
 
    if password == saved_password:
        print("✅ Access Granted")
    else:
        print("❌ Incorrect Password")
 
while True:
    print("\n===== File Protection Utility =====")
    print("1. Protect File")
    print("2. Access File")
    print("3. Exit")
 
    choice = input("Enter your choice: ")
 
    if choice == "1":
        protect_file()
    elif choice == "2":
        access_file()
    elif choice == "3":
        print("Thank you for using File Protection Utility!")
        break
    else:
        print("Invalid choice. Try again.")
