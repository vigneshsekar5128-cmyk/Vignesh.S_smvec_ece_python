a = input("Enter the colour of it:  ")
match a:
    case "RED":
        print("Vehicles must stop")
    case "YELLOW":
        print("Vehicles must get ready")
    case "GREEN":
        print("Vehicles must stop")
    case _:
        print("Invalid signal")
        
