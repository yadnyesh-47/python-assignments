

num1 = int(input("Enter a four digit no  : "))


if num1 < 10000 and num1 > 999 :
            num2 = num1 // 1000
            num3 = (num1 % 1000) // 100 
            num4 = (num1  % 100) // 10 
            num5 =  num1 % 10
            print(f"a.Face value = ",num2, num3, num4, num5)

            print("b.Place Value=",num1 ,"=" ,num2 * 1000 ,"+",num3 * 100, "+",num4 * 10,"+",num5 )

            print("Reverse number =",num5,num4,num3,num2,sep='')
            
            
else :
            print("Invalid entry !")







