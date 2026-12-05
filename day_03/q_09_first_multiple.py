#+---------------------------------------------------------------------+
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
#+---------------------------------------------------------------------+

numbers = [12, 5, 9, 21, 14, 30]
for number in numbers:
    rem = number % 7
    if rem == 0:
        print(f"First multiple of 7: {number}")
        break
else:
    print("First multiple of 7: none found")

#+---------------------------------------------------------------------+
# Question 1: When does a 'for' loop's `else` run, and when is it skipped?
# -> While the `for` loop remains 'True' or is in range, the `for` loop runs.
#    If the loop contains `break` or any condition within the loop becomes 
#    'False', the `else` outside the loop runs. It is skipped when the loop
#    was executed successfully. The `else` part is then skipped.

# Question 2: What would go wrong if the `break` were missing? Which numbers
#             would still print, and would the `else` behave correctly?
# -> If `break` would have been missing, in that case the loop would run till
#    the end of the list. The numbers '21', '14', and `none found` would 
#    print because they are multiples of 7 and are 'True' here. No, the `else`
#    would also be printed.

# Question 3: Does `0` count as multiple of 7? Say what your code runs for 
#             `[0, 5]` and why.
# -> Yes, `0` prints as multiple of 7. The code prints as 'First multiple of 
#    7: 0' because it is divisble by 7 and the reason is that in this particular
#    code, the core task is to check whether the remainder is 0 or not. Here, the 
#    condition is 'True', hence the loop will break instantly.

# Question 4: (Extension 1) What does an empty input line mean, and why did you
#             choose that?
# -> An empty input line suggests that there is nothing of value and is treated as
#    a mis-type or invalid input.