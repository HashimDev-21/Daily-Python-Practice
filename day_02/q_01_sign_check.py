while True:
    num = input("Enter a number (or type 'q' to quit): ")
    if num.lower() == "q":
        print("Session Ended!")
        break
    try:
        value = int(num)
    except ValueError:
        print("Invalid Input. Try Again.")
        continue

    if value > 0:
        print(f"{value} is a positive number.")
    elif value == 0:
        print(f"{value} is ZERO.")
    else:
        print(f"{value} is a negative number.")
    break
