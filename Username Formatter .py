# Question 2: Username Formatter (mixed: lower, replace, len)
# Take a username as input.
# Rules:
# Convert it to lowercase.
# Replace all spaces with _
# If length of final username < 5 → print "Username too short"
# Else print the formatted username.

username = input("username = ")
username = username.lower()
username = username.replace(" ","_")
n = len(username)

if n < 5 :
    print("username to short")
else:
    print("username = ", username)    


