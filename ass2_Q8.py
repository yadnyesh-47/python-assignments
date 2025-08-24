# Write a program that prompts the user to input a character and determine the character is vowel or
# consonant.

char = input("Enter a character to know if its a Vovel or Consonent :")

# if char == ("a","e","i","o","u"):
#     print("You entered a Vovel")
# else:
#     print("You have entered a Consonant")


if  len(char) != 1:
    print("Enter Single Character")
elif char.lower() in 'a,e,i,o,u': 
    print("Vovel")
elif char.lower() != 'a,e,i,o,u':
    print("Consonant")