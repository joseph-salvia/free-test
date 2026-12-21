import json
final_json = {}

#--------------------------------------------------------------

try:
    with open("users.json", "r") as file:
        data = json.load(file)

        users = data.get("users", [])
        print(f"Loaded {len(users)} User(s) from users.json.")
#------------------------------------------------------------------
    def add_user():
        user = {}
        while True:
            name = input("\nName:\t").strip().lower()
            if not name:
                print("No character was entered by the user. try again")
            else:
                while True:
                    email = input("\nEmail:\t").strip().lower()
                    if not email:
                        print("No character was entered by the user. try again")
                    elif any(u.get("email") == email for u in users):
                        print("\nError: a user with that email already exists.") 
                    else:
                        user["name"] = name
                        user["email"] = email
                        return user

#------------------------------------------------------------------------
    def find_user(users):
        search = input("\nEnter first name, surname, or full name to search:\t").strip().lower()
        if not search:
            return []

        matches = []
        for u in users:
            full_name = u.get("name", "").lower()
            name_parts = full_name.split()  
            if search == full_name or search in name_parts:
                matches.append(u)

        return matches
#-----------------------------------------------------------------------
    def view_user():
        if len(users) == 0:
            print("There are no saved users yet.")
            return False
        else:
            counter = 1
            print("")
            for user in users:
                print(f"{counter}. {user.get("name").upper()},  {user.get("email")}")
                counter += 1
            print(f"{len(users)} user(s)")
            return True
                                                                        
#-------------------------------------------------------------------------
    while True:
        choice = input("""\n=== USER MANAGER ===
1. Add User
2. List Users
3. Find User
4. Update User
5. Delete User
6. Exit
Choose:\t""")

    #----------------------------------------------------------------
        if choice == "1":
            new_user = add_user()
            if new_user is not None:
                print(f"\nDear '{new_user.get("name").upper()}', your details have been saved successfully.")
                users.append(new_user)

    #--------------------------------------------------------------
        elif choice == "2":
            view = view_user()
    #----------------------------------------------------------------
        elif choice == "3":
            matches = find_user(users)

            if not matches:
                print("No such saved user.")
            elif len(matches) == 1:
                selected_user = matches[0]
                print(f"\nFound: {selected_user["name"].upper()} ({selected_user["email"]})")
            else:
                print("\nMultiple users found:")
                for i, u in enumerate(matches, start=1):
                    print(f"{i}. {u["name"]} ({u["email"]})")
    #---------------------------------------------------------------
        elif choice == "4":
            show_users = view_user()
            if show_users == True:
                while True:
                    user_id = input("\nEnter the ID of the user you want to update, or enter 'c' to cancel:\t").strip().lower()
                    if len(user_id) != 0:
                        if user_id == "c":
                            break
                        elif not user_id.isdigit() or not 1 <= int(user_id) <= len(users):
                            print("Invalid ID")
                            continue
                        else:
                            user = users[int(user_id) - 1]

                            while True:
                                new_name = input("\nNew name (Enter to keep):\t").strip().lower()
                                if not new_name:
                                    break
                                else:
                                    user["name"] = new_name
                                    break

                            while True:
                                new_email = input("\nNew email (Enter to keep):\t").strip().lower()
                                if len(new_email) == 0:
                                    print(f"Updated user #{user_id} successfuly")
                                    break
                                else:
                                    if any(u.get("email") == new_email for u in users):
                                        print("\nError: a user with that email already exists.")
                                        continue
                                    else:
                                        user["email"] = new_email
                                        print(f"Updated user #{user_id} successfuly")
                                        break
                    else:
                        print("\nEnter the ID number of the user.")

    #-------------------------------------------------------------------------
        elif choice == "5":
            show_users = view_user()
            if show_users == True:
                while True:
                    user_id = input("\nEnter the ID of the user you want to delete, or enter 'c' to cancel:\t").strip().lower()
                    if len(user_id) != 0:
                        if user_id == "c":
                            break
                        elif not user_id.isdigit() or not 1 <= int(user_id) <= len(users):
                            print("Invalid ID")
                            continue
                        else:
                            user = users[int(user_id) - 1]
                            break
                    else:
                        print("\nEnter the ID number of the user.")

                while True:
                    delete_confirm = input(f"Delete '{user.get("name").upper()}'? (y/n):\t").strip().lower()
                    if delete_confirm == "y":
                        print(f"\nUser '{user.get("name").upper()}' has been deleted successfully.")
                        users.remove(user)
                        break
                    elif delete_confirm == "n":
                        print(f"\nThe user '{user.get("name").upper()}' was not deleted.")
                        break
                    else:
                        print("\nWrong input,please enter either 'y' or 'n'")
    #----------------------------------------------------------------
        elif choice == "6":
            with open("users.json", "w") as file:
                final_json["users"] = users
                json.dump(final_json, file, indent=2)
                print("\nThe program has ended and entries saved Succesfully.")
                break
    #-------------------------------------------------------------------
        else:
            print("\nKindly enter a valid option from the list")
#-------------------------------------------------------------------------
except (FileNotFoundError, json.decoder.JSONDecodeError):
    with open("users.json", "w") as file:
        final_json["users"] = []
        json.dump(final_json, file, indent=2)
        print("The Users information file was inexistent or corrupted but has been created now.")
        print("Kindly rerun the program.")
        
except KeyboardInterrupt:
    print("\nProgram ended but entries were not saved.")

#I had to look up the any() function in used because I have not used it before now.
#I also stalled when it came to the option 4 which is update user but the moment I figured out how easy it is, I just kept going.
