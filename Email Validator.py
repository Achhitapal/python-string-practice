# Question 1: Email Validator (mixed: find, endswith, strip)
# Take an email as input.
# Rules:
# Remove extra spaces from start and end.
# Check:
# It must contain "@"
# It must end with ".com"
# If both true → print "Valid email"
# Else → print "Invalid email"

email = input("Email = ")
print(email.strip )

if  email.endswith(".com") and email.find("@"):
    print("Valid email")

else:
    print("Invalid email")    

    