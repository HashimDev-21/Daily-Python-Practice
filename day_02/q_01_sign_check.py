while True:
    num=input("Enter a number (or type 'q' to quit): ")
    if num.lower()=="q":
        print("Session Ended!")
        break
    try:
        value=int(num)
        if value>0:
            print(f"{value} is a positive number.")
            break
        elif value==0:
            print(f"{value} is ZERO.")
            break
        else:
            print(f"{value} is a negative number.")
            break
    except ValueError:
        print("Invalid Input. Try Again.")
        continue
if num=="":
    print("Try Something!")
    