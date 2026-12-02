##7. Banking Management System Using Procedural Programming
##Question: Develop a simple banking application using a procedural programming approach. The 
##application should perform the following operations:
##• Display account holder details.
##• Deposit money.
##• Withdraw money.
##• Check account balance.
##• Display transaction details.
##Concepts to Use:
##• Variables
##• Data types
##• User-defined functions
##• Function arguments
##• Return statements
##• Arithmetic operators
##• Procedural programming
##• Modular code organization




print("Banking management system")
acc_num = 1234567
acc_holder = "Teja Kalluri"
acc_type = "Savings"
balance = 10000.0
transactions = []

def display_details():
    print("Account Details")
    print("Account number:",acc_num)
    print("Account holder:",acc_holder)
    print("Account type:",acc_type)
    print("Balance: Rs.",balance)


def deposit(amount):
    global balance

    if amount>0:
        balance = balance + amount
        transactions.append("Deposited: Rs."+str(amount))
        print("Successfully Deposited Rs.", amount)
    else:
        print("Invalid amount deposite!")



def withdraw(amount):
    global balance

    if amount > 0 and amount <= balance:
        balance = balance - amount
        transactions.append("Withdrawn:Rs."+str(amount))
        print("Successfully withdrawn Rs.",amount)
    elif amount <= 0:
        print("Invalid withdrawl amount")
    else:
        print("Insufficient amount")


def check_balance():
    print("\nCurrent Account Balance:",balance)




def transaction_details():
    print("\n========== TRANSACTION HISTORY ==========")
    if len(transactions) == 0:
        print("No Transactions Available")
    else:
        for transaction in transactions:
            print(transaction)
    print("Current Balance: Rs.", balance)



while True:
    print("\n Banking Menu ")
    print("1. Display Account Details")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Account Balance")
    print("5. Display Transaction Details")
    print("6. Exit")
    print("==============End of Report=================")


    choice = int(input("Enter your choice:"))

    if choice == 1:
        display_details()

    elif choice == 2:
        amount = float(input("Enter Deposit amount:"))
        deposit(amount)
    elif choice == 3:
        amount = float(input("Enter withdrawl amount:"))
        withdraw(amount)
    elif choice == 4:
        check_balance()
    elif choice == 5:
        transaction_details()
    elif choice == 6:
        print("Thank You For Using Our Banking System!")
        break
    else:
        print("Invalid Choice! Please Try Again.")
        










        
