while True:
    raw = input("Enter the number ['q' for quit]: ")
    if raw.lower() == "q":
        print("Session concluded. GoodBye!")
        break
    try:
        n = int(raw)
    except ValueError:
        print("Invalid number. Try again!")
        continue
    if n < 1:
        print(f"{n} is not a valid input. Try again!")
        continue
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print("*", end="")
        print()
    break
# Extensions to be completed later with proper understanding.
