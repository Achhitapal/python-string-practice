# Question 5: Simple Login System
# Take username and password as input.
# If
# username is "admin"
# and password is "1234"
# Print "Login successful"
# Else print "Invalid credentials"

x = "*** Simple Login System ***"
print(x.center(50))

username = input("username = ")
password = input("password = ")

admin = "Achhita"

if username == admin and password == "1234":
    print("Login successful")

else:
    print("Invalid credentials")  
     