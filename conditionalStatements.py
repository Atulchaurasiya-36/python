
# Number Checker
num=int(input("enter a number:"))
if num>0:
   print("number is positive")
elif num<0:
   print("number is negative")
else:
   print("number is zero")



#Login System
username=input("enter username")
password=input("enetr the password")
if username=="admin" and password=="admin123":
   print("login successfully")
else:
   print("incorrect username or password")


#  ATM Simulation
totalBalance=2000
amount=int(input("enetr the amount that you want to withdraw"))
choice=input("enetr the your choices like withdraw , check or deposit ")
if choice=="check":
  print("your total balance is ",totalBalance)
elif choice=="withdraw":
  if amount<=totalBalance:
       totalBalance=totalBalance-amount
       print("withdraw successfully: Now your new balance is ",totalBalance)
  else:
         print("Insufficient balance!")
elif choice=="deposit":
          totalBalance+=amount
          print("your amount has deposited successfully",totalBalance)
else:
   print("Invalid choice")
    

    