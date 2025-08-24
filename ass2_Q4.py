# Write a program that prompts the user to input a year and determine whether the year is a leap year or
# not.
# Leap Years are any year that can be evenly divided by 4. A year that is evenly divisible by 100 is a
# leap year only

year = int(input("Enter Year :"))

if year < 1000 and year > 9999:
    print("Invalid Entry")

if year % 400 == 0 or year % 4 == 0 and year % 100 !=0:
    print("Entered year is a Leap Year")

else:
    print("Entered year is not a Leap Year")