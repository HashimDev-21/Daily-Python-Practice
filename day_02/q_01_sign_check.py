try:
    value=int(input("Enter input: "))
    
    if value == 0:
        print(f"{value} is ZERO.")
    elif value > 0:
        print(f"{value} is a POSITIVE INTEGER.")
    elif value < 0:
        print(f"{value} is a NEGATIVE INTEGER.")
    else:
        print("Try Something!")
   
except ValueError:
    print("Invalid Input. Try Again.")
pass
