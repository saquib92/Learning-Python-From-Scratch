a = int(input("Enter a number between 1 to 10: "))

match a:
    case 1: 
        print("You won a charger")
    case 3:
        print("You won a pen")
    case 5: 
        print("You won a notebook")
    case 7:
        print("You won a pencil")
    case _:
        print("Sorry, you did not win any prize. Better luck next time!")