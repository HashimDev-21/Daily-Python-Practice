attempts = 3

while attempts > 0:
    passcode = input("Enter the password: ")
    if passcode == "secret":
        print("Access granted.")
        break
    elif passcode == "":
        print("Password cannot be empty.")
    else:
        print("Password is wrong.")
        attempts -= 1
        print(f"{attempts} attempts left.")
        if attempts == 1:
            print("1 attempt left.")
else:
    print("Locked out.")

# +--------------------------------------------------------------------+
# Test 1- 3 attempts only: Only 3 attempts will be allowed to enter the
#                          correct password. After 3rd attempt, the
#                          program ends after printing the statement,
#                          "Locked out."
# Test 2- 1st try success: "Access granted" message displayed after
#                          entering the correct password and ending
#                          the program instantly.
# Test 3- 3rd try access:  After first two incorrect attempts, the
#                          correct attempt grants access and ends
#                          program.
# Test 4- Case-sensitive:  Entering the same password but different
#                          case immediately rejects the password.
# Extension- Empty Input:  An empty input will prompt as "empty", but
#                          it will not be considered as an attempt.
# +--------------------------------------------------------------------+
# ELSE is the last condition that runs when the conditions above
# `else` block has not been met. An `else` in loop runs when the loop has
# finished its execution or the loop has failed.
