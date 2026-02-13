# Question 4: Shopping Discount
# Take total bill amount as input.
# If bill > 5000 → give 20% discount
# If bill > 2000 → give 10% discount
# Else → no discount
# Print the final amount to pay.

x = "*** Shopping Discount ***"
print(x.center(50))

bill = int(input("total bill amount = "))


if bill > 5000 :
    discount = 20
    print("give 20% discount")
    final_bill = bill * ((1 - discount / 100) )
    print("final amount to pay : " , final_bill)

elif bill > 2000 :
    discount = 10
    print("give 10% discount")
    final_bill = bill * ((1 - discount / 100) )
    print("the final amount to pay : " , final_bill)

else:
    print("No Discount")
    discount = 0
    final_bill = bill * ((1 - discount / 100) )
    print("final amount to pay : " , final_bill)



    