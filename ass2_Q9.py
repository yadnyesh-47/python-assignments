def simple_interest(p, t, r):
     si = (p * t * r)
     return si
    
p = float(input("Enter Principal Amount :"))
t = float(input("Enter  Time Period in Years  :"))
r = float(input("Enter Rate Of Interest :"))

si = simple_interest(p,t,r)

print(f"Simple Interest = {si}")