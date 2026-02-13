#Question 1: Movie Ticket Price
#Take age as input from the user.
#If age is less than 5 → print "Ticket is free"
#If age is between 5 and 60 → print "Ticket price is 200"
#If age is greater than 60 → print "Ticket price is 120"


age = int(input("what is you age ? : "))

if age < 5:
    print("Ticket is free")
elif (age<=60):
    print("Ticket price is 200")
else:

    print("Ticket price is 120")        