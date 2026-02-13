# Question 2: Student Grade System
# Take marks (0–100) as input.
# If marks >= 90 → print "Grade A"
# If marks >= 75 and < 90 → print "Grade B"
# If marks >= 50 and < 75 → print "Grade C"
# Else → print "Fail"

x = "***student Grade System***"
print(x.center(50))

marks = int(input("enter the marks form 0 to 100 = "))

if marks>=90:
    print("Grade A")

elif (marks>=75 ):
    print("Grade B") 

elif (marks>=50 and marks < 75 ):
    print("Grade C")

else:
     print("Fail")           