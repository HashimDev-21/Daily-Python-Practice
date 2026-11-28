while True:
    raw = input("Enter the number for total sum ['q' to quit]: ")
    if raw.lower() == "q":
        print("Session stopped. Goodbye!")
        break
    try:
        n = int(raw)
    except ValueError:
        print("Invalid input!")
        continue
    if n <= 0:
        print(
            "Value must be greater than 0. Try Again!"
        )  # Reject n<1 : no positive numbers to sum
        continue
    result = 0
    odd_result = 0
    for i in range(
        2, n + 1, 2
    ):  # Part 1 and 2 (combined): Sum of even numbers from 1 to N.
        result += i
    print(f"Sum of even numbers from 1 to {n}: {result}")
    for j in range(1, n + 1, 2):  # Part 3 : Sum of odd numbers from 1 to N.
        odd_result += j
    print(f"Sum of odd numbers from 1 to {n}: {odd_result}")
    print("Session concluded successfully. Goodbye!")
    break
