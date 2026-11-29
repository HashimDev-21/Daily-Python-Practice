while True:
    raw_input = input("Enter the number ['q' for quit]: ")
    if raw_input.lower() == "q":
        print("Session concluded. GoodBye!")
        break
    else:
        try:
            n = int(raw_input)
            if n < 1:
                print(f"{n} is not a valid input. Try again!")
                continue
        except ValueError:
            print("Invalid number. Try again!")
            continue
        for i in range(1, n + 1):
            star = i * "*"
            print(star)
        break
