pin = (int(input("Enter your pin :")))
amount = 0
acc_bal = 0
if pin == 1234:
    print("Welcome to The Noob Bank")
else:
    print("Enter a Valid pin")

while pin == True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
choice = (int(input("Enter your Choice :")))
print('\n')
if choice == 1:
    amount = (int(input("Enter your Deposit Amount :")))
    acc_bal = amount + acc_bal
    print(f"The amount {amount} was Successfully Deposited to your account")
elif choice == 2:
    if amount <= acc_bal:
        amount = (int(input("Enter Your amount to Withdraw:")))
        print(f"The {amount} was Successfully Withdrawed from your account") 
    else:
        print("Insufficient funds {amount}")
elif choice == 3:
    print(f"The Balance in your Account is {acc_bal}")
elif choice == 4:
    print("Bye Bye")
else:
    print("You Dont No How to use ATM")  