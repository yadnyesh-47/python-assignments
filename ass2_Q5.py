# Write a program that prompts the user to input number of calls and calculate the monthly telephone
# bills as per the following rule:
# Minimum Rs. 200 for up to 100 calls.
# Plus Rs. 0.60 per call for next 50 calls.
# Plus Rs. 0.50 per call for next 50 calls.
# Plus Rs. 0.40 per call for any call beyond 200 calls.

no_of_calls = float(input("Enter number of calls :"))

if no_of_calls <= 0 :
 print("Invalid entry !")

if no_of_calls <= 100:
 print("Monthly bill for your calls is : Rs.200")
if no_of_calls >100 and no_of_calls <=150:
 print("Monthly bill for your calls is :",no_of_calls * 200.60)
elif no_of_calls > 150 and no_of_calls <=200:
 print("Monthly bill for your calls is :",no_of_calls * 200.50)
elif no_of_calls > 200:
 print("Monthly bill for your calls is :",no_of_calls * 200.40)


