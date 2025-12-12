
correct_name= 'bibekgyawali'
correct_password= 'bibek123'

username= input("enter your username : ")

password= str(input("enter your password : "))

if username == correct_name:
    if password == correct_password :
        
        print("you have successfully login")
    else:
        print("invalid password")
else:
    print("invalid username")
