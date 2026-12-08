a = input("Enter username:  ")
b = input("Enter the password:  ")
if (a == "Student"):
    if(b == "Student@123"):
        print("Login Successful")
    else:
        print("Wrong Password. Try Again")
else:
    print("Wrong Username and Password")
    
