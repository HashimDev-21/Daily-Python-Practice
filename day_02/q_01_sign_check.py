while True:
    try:
        value=int(input("Enter input: "))
    
        if value == 0:
            print(f"{value} is ZERO.")
            continue
        elif value > 0:
            print(f"{value} is a POSITIVE INTEGER.")
            continue
        elif value < 0:
            print(f"{value} is a NEGATIVE INTEGER.")
            continue
        else:
            print("Try Something!")
            continue
   
    except ValueError:
        print("Invalid Input. Try Again.")
        break
print("End Of Program!")

