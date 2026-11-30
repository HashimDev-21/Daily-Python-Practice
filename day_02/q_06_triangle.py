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
    print("Right-angled Triangle [LEFT]: ")
    for i in range(1, n + 1):  # Solution for a triangle consisting of N rows.
        for j in range(i):
            print("*", end="")
        print()
        # Extension 1: Right-angled Triangle using the same N rows.
    print("Right-angled triangle [RIGHT]: ")
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for k in range(i):
            print("*", end="")
        print()
    print("Pyramid Triangle: ")
    for i in range(1, n + 1):  # Extension 2: Pyramid Triangle using the same N.
        for j in range(n - i):
            print(" ", end="")
        for k in range(2 * i - 1):
            print("*", end="")
        print()
    print("Session successfully executed. Goodbye!")
    break
