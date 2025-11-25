Name: Harsh Bagwan
Enrollment: 0157CY231044
Batch: 5
Batch Time:10:30 AM

student = {}
logged_user = ''
logged = False
check = True

def register():
    print("Student registration: ")
    username = input("Enter username: ")
    if username in student:
        print("You are already registered. Login in please")
        print("Press 1 for Login page and 0 for new Registration: ")
        while True:
            a = input("Press 1/0: ")
            if a == '1':
                login()
                break
            elif a == '0':
                register()
                return
            else:
                print("Enter valid input")
    password = input("Enter your password: ")
    name = input("Enter your name: ")
    enroll_no = input("Enter your Enrollment number: ")
    email = input("Enter email: ")
    mobile = input("Enter your mobile no. : ")
    dob = input("Enter your Date of Birth (DD-MM-YYYY): ")
    address = input("Enter your permanent address: ")
    father_name = input("Enter father's name: ")
    mother_name = input("Enter mother's name: ")
    student[username] = {
        'username': username, 'password': password, 'name': name,
        'enroll_no': enroll_no, 'email': email, 'mobile': mobile,
        'dob': dob, 'address': address, 'father_name': father_name,
        'mother_name': mother_name
    }
    print("Registration successful")
    print("Go for Login")
    login()

def login():
    global logged_user, logged
    print("Student Login")
    username = input("Enter username: ")
    if username not in student:
        print("You are not registered. Do registration first")
        register()
        return
    password = input("Enter password: ")
    if student[username]["password"] == password:
        logged_user = username
        logged = True
        print(f"Welcome {student[username]['name']}! you are now logged in.")
        while True:
            work = input('''Enter your choice: 
                1. profile
                2. update profile
                3. Logout
                4. Main Menu
                5. Exit
                
                        select option 1/2/3/4/5: ''')
            if work == '1':
                show_profile()
                break
            elif work == '2':
                update_profile()
                break
            elif work == '3':
                logout()
                break
            elif work == '4':
                main()
                break
            elif work == '5':
                terminate()
                break
            else:
                print("Enter Valid input")
    else:
        print("Invalid password")
        login()

def show_profile():
    global logged, logged_user
    if logged != True:
        print("Please Login first")
        login()
    profile = student[logged_user]
    print("Student profile")
    for key, value in profile.items():
        if key != "password":
            print(f"{key.capitalize()} : {value}")
    while True:
        work = input('''Select options: 
            
            1. Update profile 
            2. Logout
            3. Main Menu
            4. Exit
                        
                Select option: 1/2/3/4: ''')
        if work == '1':
            update_profile()
            break
        elif work == '2':
            logout()
            break
        elif work == '3':
            main()
            break
        elif work == '4':
            terminate()
            break
        else:
            print("Enter valid choice")

def update_profile():
    global logged_user, logged
    if not logged:
        print("Please login first")
        login()
    profile = student[logged_user]
    print("Update Profile")
    print("Leave blank if you don't want to change a field.")
    for field in profile:
        if field in ["username", "password"]:
            continue
        new_value = input(f"Enter new {field} (current : {profile[field]}): ")
        if new_value.strip() != "":
            profile[field] = new_value
    student[logged_user] = profile
    print("Profile updated successfully!")
    while True:
        work = input('''Select options: 
                1. Profile
                2. Logout
                3. Exit
            
                        Select option 1/2/3: ''')
        if work == '1':
            show_profile()
            break
        elif work == '2':
            logout()
            break
        elif work == '3':
            terminate()
            break
        else:
            print("Enter Valid Input")

def logout():
    global logged, logged_user
    if logged:
        print(f"{student[logged_user]['name']} logged out successfully")
        logged_user = ''
        logged = False
        main()
    else:
        print("No user is currently logged in.")
        main()

def terminate():
    print("Exit")
    exit()

def main():
    print("Welcome in LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

        select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice, Please select correct option")
        main()

main()
