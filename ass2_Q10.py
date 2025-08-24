# write a function to return compound interest.
# CI = P (1 + r/n) ^ nt
# P - Principal Amount
# r - Rate of interest
# n - Number of times interest compounds in a year
# t - Number of years

def compound_interest(p,t,r,n):
 amount = p *(1 + r/(100*n))**(n * t)
 ci = amount - p
 return ci
p = float(input("Enter Principal Amount :"))
t = float(input("Enter  Time Period in Years  :"))
r = float(input("Enter Rate Of Interest :"))
n = float(input("Enter Number of times interest compounds in a year:"))

ci = compound_interest(p,t,r,n)
print(f"Compound Interest = {ci}")