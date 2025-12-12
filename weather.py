
weather= int(input("enter your surrounding weather : "))
if weather >=30:
    print("you can hang your clothes outside at your own risk")
elif weather<30 and weather>=25 :
    print("you can hang your clothes outside")
elif weather<25 and weather>=15 :
    print("you have to think about should you hang or not")
elif weather<15 and weather>=5 :
    print("you can't hang your clothes outside")
elif weather<5:
    print("danger situation outside")
    