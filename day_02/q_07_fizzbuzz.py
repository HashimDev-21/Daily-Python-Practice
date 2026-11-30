while True:
    raw = input("Enter value of N ['q' to quit]: ")
    if raw.lower() == "q":
        print("Session concluded. Goodbye!")
        break
    try:
        n = int(raw)
    except ValueError:
        print("Invalid Value. Try again!")
        continue
    if n < 1:
        print("Value is unacceptable. Retry!")
        continue
    # Base version of FizzBuzz from 1 - 50.
    print("-" * 25)
    print("FizzBuzz Test for numbers 1 to 50 (base):")
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
    print("-" * 25)
    # Extension 1: Configurable upper limit.
    print(f"FizzBuzz Test from 1 to {n}:")
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
    print("-" * 25)
    print("FizzBuzz test for custom divisors: ")
    while True:
        # Extension 2: Configurable Divisors.
        try:
            divsr_a = input("Enter Divisor A: ")
            divsr_b = input("Enter Divisor B: ")
            if divsr_a == "":
                a = 3
            else:
                a = int(divsr_a)
            if divsr_b == "":
                b = 5
            else:
                b = int(divsr_b)
            if a < 1 and b < 1:
                print("Value of Divisor A & B are low. Try again!")
                continue
            elif a < 1:
                print("Value of Divisor A is low. Try again!")
                continue
            elif b < 1:
                print("Value of Divisor B is low. Try again!")
                continue
        except ValueError:
            print("Invalid value of Divisor. Try again with correct value!")
            continue
        # To understand FizzBuzz program better, it is better to have two separate divisors.
        if a == b:
            print("Try unique divisors for better results!")
            continue
        for i in range(1, n + 1):
            if i % a == 0 and i % b == 0:
                print("FizzBuzz")
            elif i % a == 0:
                print("Fizz")
            elif i % b == 0:
                print("Buzz")
            else:
                print(i)
        print("-" * 25)
        print("Session successfully executed. Goodbye!")
        break
    break
