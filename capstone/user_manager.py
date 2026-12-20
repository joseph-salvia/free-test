import json
final_json = {}

#--------------------------------------------------------------

try:
    with open("users.json", "r") as file:
        data = json.load(file)

    users = data.get("users", [])
    print(f"Loaded {len(users)} User(s) from users.json.")
#------------------------------------------------------------------
    def add_user(users):
        user = {}
        while True:
            name = input("\nWhat is your username?:\t").strip().lower()
            if not name:
                print("No character was entered by the user. try again")
            elif any(u.get("name") == name for u in users):
               print("\nName has been taken by another user, Kindly try another username.") 
            else:
                user["name"] = name
                break
            
        while True:
            role = input("""What role do you hold?
1. Admin
2. Dev 
3. Guest
4. Quit
Choose:\t""").strip()
            if role == "1":
                user["role"] = "Admin"
                return user
            elif role == "2":
                user["role"] = "Dev"
                return user
            elif role == "3":
                user["role"] = "Guest"
                return user
            elif role == "4":
                return None
            else:
                print("\nEnter a valid option. Either 1,2, 3, or 4.")
#----------------------------------------------------------------
    def find_user():
        user_name = input("What is the username?:\t").strip().lower()
        found_user = None
        for u in users:
            if u.get("name") == user_name:
                found_user = u
                return found_user
#--------------------------------------------------------------------------
    while True:
        choice = input("""\n=== USER MANAGER ===
1. Add User
2. List Users
3. Find User
4. Update User
5. Delete User
6. Exit
Choose:\t""")

        if choice == "1":
            new_user = add_user(users)
            if new_user is not None:
                print(f"\n{new_user.get("name")}, your role has ben saved as {new_user.get("role")}.")
                users.append(new_user)
    #----------------------------------------------------------------------------                
        elif choice == "2":
            if len(users) == 0:
                print("There are no saved users yet.")
            else:
                counter = 1
                print("")
                for user in users:
                    print(f"{counter}. Name: {user.get("name")}, Role: {user.get("role")}")
                    counter += 1
    #---------------------------------------------------------------------------
        elif choice == "3":
            user_name = find_user()
            if user_name:
                print("\nHere is the User.")
                print(f"\nName: {user_name.get("name")}, Role: {user_name.get("role")}")
            else:
                print("\nNo such saved User.")
    #--------------------------------------------------------------------------
        elif choice == "4":
            user_name = find_user()
            if user_name:
                while True:
                    change = input("\nWhat do you want to change?\n1. Name\n2. Role\n3.Exit\nChoose:\t").strip()
                    if change == "1":
                        while True:
                            name_change = input("\nWhat name do you want to change to?:\t").strip().lower()
                            if len(name_change) != 0:
                                for u in users:
                                    if u.get("name") == user_name.get("name"):
                                        u["name"] = name_change
                                        print(f"Your name has been changed to {name_change}")
                                        break
                                break
                            else:
                                print("Kindly enter a name to change to")
                                
                    elif change == "2":
                        while True:
                            role_change = input("\nWhat role do you want to change to?\n1. Admin\n2. Dev\n3. Guest\n4. Exit\nChoose:\t").strip()
                            if role_change == "1":
                                for u in users:
                                    if u.get("name") == user_name.get("name"):
                                        u["role"] = "Admin"
                                        print(f"\n{u.get("name")}, your role has been changed to Admin")
                                        break
                                break
                            elif role_change == "2":
                                for u in users:
                                    if u.get("name") == user_name.get("name"):
                                        u["role"] = "Dev"
                                        print(f"\n{u.get("name")}, your role has been changed to Dev")
                                        break
                                break
                            elif role_change == "3":
                                for u in users:
                                    if u.get("name") == user_name.get("name"):
                                        u["role"] = "Guest"
                                        print(f"\n{u.get("name")}, your role has been changed to Guest")
                                        break
                                break
                            elif role_change == "4":
                                break
                            else:
                                print("\nWrong input. Please try again.")
                    elif change == "3":
                        break
                    else:
                        print("\nWrong input. Please try again.")    
            else:
                print("\nNo such saved User.")
    #-------------------------------------------------------------------------      

        elif choice == "5":
            user_name = find_user()
            if user_name:
                while True:
                    delete_confirm = input(f"\nAre you sure you want to delete user({user_name.get("name")})?\n1. Yes\n2. No\nChoose:\t").strip()
                    if delete_confirm == "1":
                        print(f"\nUser '{user_name.get("name")}' has been deleted successfully.")
                        users.remove(user_name)
                        break
                    elif delete_confirm == "2":
                        print(f"\nThe user '{user_name.get("name")}' was not deleted.")
                        break
                    else:
                        print("\nInvalid input!!, Kindly try again")
            else:
                print("\nThere is no user with that username") 
    #-----------------------------------------------------------------------                 
        elif choice == "6":
            with open("users.json", "w") as file:
                final_json["users"] = users
                json.dump(final_json, file, indent=2)
            print("The program has ended and entries saved Succesfully.")
            break

        else:
            print("\nEnter a valid option from the list")
            
#-------------------------------------------------------------------------
except (FileNotFoundError, json.decoder.JSONDecodeError):
    with open("users.json", "w") as file:
        final_json["users"] = []
        json.dump(final_json, file, indent=2)
    print("The Users information file was inexistent but has been created now.")
    print("Kindly rerun the program.")
except KeyboardInterrupt:
    print("\nProgram ended but entries were not saved.")
