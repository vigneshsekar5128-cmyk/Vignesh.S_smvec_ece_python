a = input("do you have id card (yes/no):  ")
b = input("do you have hall ticket (yen/no):  ")
c = input("do you have reommened attendance (yes/no):  ")
if (a == "yes"):
    if(b == "yes"):
        if(c == "yes"):
            print("You are permitted to write the exam")
        else:
            print("insufficeint attendance")
    else:
        print("you have no hall ticket so get that first.")
else:
    print("You don't need to write the exam so write it in the next semester")
