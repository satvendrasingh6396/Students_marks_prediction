
ACCOUNTS = {
    "1234567000": {"pin": "1234", "name": "Satvendra Singh", "balance": 51300.50},
    "1234567800": {"pin": "5678", "name": "Himanshu Tomar", "balance": 79400.70},
    "1234567890": {"pin": "1245", "name": "Random user", "balance": 79400.70}

}

# defining the login function

def login():
    
    print("Welcome to ATM Sir / Ma'am ☺️ ❤️\n")  

    account_no = input("Enter the Account Number : ")

    if account_no in ACCOUNTS:

        pin = input("Enter the PIN : ")
        
        if pin == ACCOUNTS[account_no]["pin"]:
            
            print(f"Hello, {ACCOUNTS[account_no]['name']}..\n")
            print("Login Successful 🥳\n")
            
            return account_no
        else:
            print("Invalid PIN 😔 Please try again.")
            return None
    else:
        print("Invalid Account Number 😕")
        return None


# defining the ATM menu function 


def atm_menu(account_no):

    while True:
        print("..... ATM MENU .....\n")
        print("1 : Check Balance")
        print("2 : Deposit Money")
        print("3 : Withdraw Money")
        print("4 : Exit\n")
        
        choice = input("Enter your choice : ")
        
        if choice == "1":
            
            print(f"Your current balance is :  ₹{ACCOUNTS[account_no]['balance']}\n")

        elif choice == "2":
           
            amount = float(input("Enter amount to deposit : ₹"))
            if amount > 0:

                ACCOUNTS[account_no]['balance'] += amount
                print(f"₹{amount} deposited successfully..")
                print(f"Updated Balance: ₹{ACCOUNTS[account_no]['balance']}")

            else:

                print("Invalid amount 😔 Deposit failed.")

        elif choice == "3":
            
            amount = float(input("Enter amount to withdraw: ₹\n"))

            if amount > 0:

                if amount <= ACCOUNTS[account_no]['balance']:
                    ACCOUNTS[account_no]['balance'] -= amount
                    print(f"₹{amount} withdrawn successfully 🥳")
                    print(f"New Balance is : ₹{ACCOUNTS[account_no]['balance']}\n")

                else:
                    print("Insufficient balance..")
            else:
                print("Invalid amount...")

        elif choice == "4":
            
            print("Thank you for using the ATM ☺️")
            break

        else:
            print("Invalid choice !! Please try again..")

# calling login function

user_account = login()

# ATM menu

if user_account:
    atm_menu(user_account)
    
