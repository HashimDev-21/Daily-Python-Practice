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
# Example 1: Input -> abc, xyz, secret
#           Output -> wrong (2 attempts left), wrong (1 attempts left),
#                     Access granted.
# Example 2: Input -> Secret
#            Output -> wrong (2 attempts left)
# +--------------------------------------------------------------------+
# ELSE runs when loop ends normally (the condition that was stated
# before ELSE was false) and it ends after break.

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
        if attempts == 1:
            print("1 attempt left.")
        else:
            print(f"{attempts} attempts left.")
else:
    print("Locked out.")
