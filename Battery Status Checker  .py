# Question 3: Battery Status
# Take battery percentage as input.
# If battery <= 5 → print "Phone will shut down"
# If battery <= 20 → print "Low battery"
# If battery <= 80 → print "Battery is okay"
# Else → print "Battery is full"

x = "***Battery Status***"
print(x.center(50))

battery = int(input("battery percentage = "))

if battery <= 5:
    print("Phone will shut down")

elif (battery <= 20):
    print("Low battery")

elif (battery <= 80):
    print("Battery is okay")

else:
    print("Battery is full")


