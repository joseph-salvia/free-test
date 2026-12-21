# User Manager CLI
Menu-driven user manager with JSON persistence. Built from memory as a placement project.

# Run
python user_manager.py

# Features
- Add / list / find / update / delete users
- Loads users.json on start, saves after every change
- Handles duplicate emails, invalid input, missing/corrupt data file

# Sample Session

```
$ python user_manager.py
The Users information file was inexistent but has been created now.
Kindly rerun the program

=== USER MANAGER ===
1. Add user
2. List users
3. Find user
4. Update user
5. Delete user
6. Exit
Choose: 1

Name: Darasimi Adeleke

Email:todajudara@gmail.com

Dear 'DARASIMI ADELEKE', your details have been saved successfully.

Choose: 2
#1  DARASIMI ADELEKE  todajudara@gmail.com
1 user(s)

Choose: 6

The program has ended and entries saved Succesfully.
```

## v1.1 ideas
The newest version will contain more information fields more than just the Name and Email.
