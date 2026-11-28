while True:
    raw = input("Enter the number for total sum ['q' to quit]: ")
    if raw.lower() == "q":
        break
    try:
        n = int(raw)
    except ValueError:
        print("Invalid input!")
        continue
    if n <= 0:
        print(
            "Value must be greater than 0. Try Again!"
        )  # Another try to get a positive value. Neither skip nor 0 passed as answer.
        continue
    result = 0
    odd_result = 0
    for i in range(2, n + 1, 2):
        result += i
    print(f"Sum of even numbers from 1 to {n}: {result}")
    for j in range(1, n + 1, 2):
        odd_result += j
    print(f"Sum of odd numbers from 1 to {n}: {odd_result}")
    print("Session concluded successfully. Goodbye!")
    break
