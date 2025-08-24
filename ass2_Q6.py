# The marks obtained by a student in 3 different subjects are input by the user. Your program should calc
# ulate the average of subjects and display the grade. The student gets a grade as per the following rules:
# AverageGrade
# 90-100A
# 80-89B
# 70-79C
# 60-69D
# 0-59F



eng  = int(input("Enter marks 1- 100 in English :"))
math = int(input("Enter marks 1- 100  in Maths :"))
sci  = int(input("Enter marks 1- 100 in Science :")) 

if eng < 0 or eng >100 or math < 0 or math > 100 or sci < 0 or sci > 100: 
    print("Invalid Entry !")

avg = (eng + math + sci)/3

if avg >= 90 and avg <=100: 
    print("GRADE A")
elif avg >= 80 and avg <=89: 
    print("GRADE B")
elif avg >= 70 and avg <=79: 
    print("GRADE C")    
elif avg >= 60 and avg <=69: 
    print("GRADE D")
elif avg >= 0 and avg <=59: 
    print("GRADE F")
else :
    print("ERROR")
    

