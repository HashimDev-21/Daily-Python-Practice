while True:
    raw = input("Enter the number ['q' to quit]: ")
    if raw.lower() == "q":
        break
    try:
        n = int(raw)
    except ValueError:
        print("Enter a valid number!")
        continue
    print(f"Multiplication Table for {n}")
    for i in range(1, 11, 1):
        product = n * i
        print(f"{n} * {i} = {product}")
    new = input("Would you like to try again with different number? [Y / N]: ")
    if new.lower() == "y":
        continue
    else:
        print("Have a nice day!")
        break
