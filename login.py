username  =  "Student"
password = "python123"
entered_username = input("Enter username:  ")
entered_password = input("Entered password:  ")
username_correct = entered_username == username
password_correct = entered_password == password
login success = username_correct and password_correct
print("Username correct: ",username_correct)
print("Password correct:" ,password_correct)
print("Login successful: ",login_success)

