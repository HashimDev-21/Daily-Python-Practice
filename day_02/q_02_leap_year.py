while True:
    year=input("Enter the Year ['q' to quit]: ")
    if year.lower()=='q':
        break
    try:
        real_year = int(year)
    except ValueError:
        print("Invalid Year! Try again.")
        continue
    if real_year < 1:
        print("Enter valid year.")
        continue
    
    if (real_year % 4 == 0 and real_year % 100 != 0) or real_year % 400 == 0:
        print(f"{real_year} is a LEAP YEAR.")
    else:
        print(f"{real_year} is NOT a LEAP YEAR.")
    break
