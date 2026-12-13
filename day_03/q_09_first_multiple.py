# +---------------------------------------------------------------------+
# Tests                       |       Expected Output
# 1. [12, 5, 9, 21, 14, 30]   - First multiple of 7: 21
# 2. [7]                      - First multiple of 7: 7
# 3. []                       - First multiple of 7: none found
# 4. [1, 2, 3]                - First multiple of 7: none found
# 5. [14, 21]                 - First multiple of 7: 14
# 6. [-14, 3]                 - First multiple of 7: -14
# 7. [0, 5]                   - First multiple of 7: 0
# 8. [8, 15, 22]              - First multiple of 7: none found
# 9. [1, 2, 3, 4, 5, 6, 7, 8] - First multiple of 7: 7
# +---------------------------------------------------------------------+
while True:
    raw = input("Enter the numbers [Press q to quit]: ")
    if raw.strip().lower() == "q":
        print("Goodbye!")
        break
    numbers = []
    for digits in raw.split():
        try:
            numbers.append(int(digits))
        except ValueError:
            print("Invalid input! Try again.")
            break
    else:
        for i in numbers:
            rem = i % 7
            if rem == 0:
                print(f"First multiple of 7: {i}")
                break
            else:
                print("First multiple of 7: none found")
        break
# +---------------------------------------------------------------------+
# Question 1: When does a 'for' loop's `else` run, and when is it skipped?
# -> A for loop's else only runs when the loop finished and there is no
#    `break` statement. If there is a `break`, the else part is skipped.

# Question 2: What would go wrong if the `break` were missing? Which numbers
#             would still print, and would the `else` behave correctly?
# -> If `break` would have been missing, in that case the loop would run till
#    the end of the list. The numbers '21', '14', and `none found` would
#    print. No, the `else` would also be printed.

# Question 3: Does `0` count as multiple of 7? Say what your code runs for
#             `[0, 5]` and why.
# -> Yes, `0` prints as multiple of 7. The code prints as 'First multiple of
#    7: 0' because it is divisble by 7 and the reason is that in this particular
#    code, the core task is to check whether the remainder is 0 or not. Here, the
#    condition is 'True', hence the loop will break instantly.

# Question 4: (Extension 1) What does an empty input line mean, and why did you
#             choose that?
# -> An empty input line suggests that there is nothing of value and is treated as
#    an empty list and the user will be prompted to enter valid value.
