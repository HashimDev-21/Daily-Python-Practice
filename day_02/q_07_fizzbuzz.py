while True:
    raw = input("Press 'q' to quit: ")
    if raw.lower() == "q":
        print("Session concluded. Goodbye!")
        break
    try:
        n = int(raw)
    except TypeError:
        print("Invalid input. Try again!")
        continue
    except ValueError:
        print("Invalid Value. Try again!")
        continue
    if n < 1:
        print("Value is unacceptable. Retry!")
        continue
    # Base version of FizzBuzz from 1 - 50.
    print("-" * 25)
    print("FizzBuzz Test for numbers 1 to 50 (base):")
    for i in range(1, 51, 1):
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
    for i in range(1, n + 1, 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
    print("-" * 25)
    # Extension 2: Configurable Divisors.
    print("FizzBuzz test for custom divisors: ")
    divsr_a = input("Enter Divisor A: ")
    divsr_b = input("Enter Divisor B: ")
    if divsr_a.lower() or divsr_b.lower() == "q":
        print("Session concluded. Please re-run program if you wish to!")
        break
    try:
        a = int(divsr_a)
        b = int(divsr_b)
    except ValueError:
        print("Invalid value of Divisor. Try again with correct value!")
        continue
    except TypeError:
        print("Invalid type of Divisor. Try again!")
        continue
    if a and b < 1:
        print("Divisors incorrect. Retry!")
        continue
    elif a == b:
        print(
            "Try unique divisors for better results!"
        )  # There is no possibility that similar divisors will fucntion smoothly. To avoid unexpected crashes or bugs, it is best to stop it altogether.
        continue
    for i in range(1, n + 1, 1):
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
