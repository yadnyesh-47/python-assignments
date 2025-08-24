# Write a program that will calculate the price for a quantity entered from the keyboard, given that the
# unit price is Rs 5 and there is a discount of 10 percent for quantities over 30 and a 15 percent discount
# for qu antities over 50.

unit_price = 5

quantity = int(input("Enter quantities :"))

res = unit_price * quantity

if quantity > 50 :
    print("Price after Discount of 15% =",res + (res * 15)/100)

elif quantity > 30 :
    print("Price after Discount of 10% =",res + (res * 10)/100)
