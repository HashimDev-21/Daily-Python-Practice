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
