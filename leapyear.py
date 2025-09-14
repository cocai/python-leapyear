year = int(input("Which year do u want to check if it is a leap year?: "))

leap_year = year % 4 == 0
if leap_year:
    print(f"{year} is a leap year")
else:
    print(f"{year} Is not a leap year!")