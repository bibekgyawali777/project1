
unit= float(input("enter you electric unit : "))
if unit<=100:
    bill_amount= unit*1.5
    print("your monthly electricity bill is ",bill_amount)
elif unit>100 and unit<=200:
    bill_amount= unit*2.5
    print("your monthly electricity bill is ",bill_amount)
elif unit>200 and unit<=300:
    bill_amount= unit*3.5
    print("your monthly electricity bill is ",bill_amount)
elif unit>300:
    bill_amount= unit*6
    print("your monthly electricity bill is ",bill_amount)